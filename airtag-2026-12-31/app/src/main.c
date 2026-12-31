/*
 * OpenHaystack Zephyr firmware - Track your personal Bluetooth devices via
 * Apple's Find My network
 *
 * Copyright (c) 2021 Koen Vervloesem <koen@vervloesem.eu>
 *
 * SPDX-License-Identifier: MIT
 */

#include <bluetooth/addr.h>
#include <bluetooth/bluetooth.h>
#include <bluetooth/hci.h>
#include <stddef.h>
#include <zephyr.h>
#include <drivers/adc.h>
#include <hal/nrf_saadc.h>
#include <usb/usb_device.h>
#include <drivers/uart/cdc_acm.h>
#include <nrf.h>
#include <sys/printk.h>
#include <sys/util.h>
#include <zephyr/types.h>

#include "openhaystack.h"

#ifdef CONFIG_USB_UART_CONSOLE
#include "debug.h"
#endif

// Don't make `const`, so we can replace the key in the compiled bin file
static char public_key[28] = "OFFLINEFINDINGPUBLICKEYHERE!";

static bt_addr_le_t device_address = { BT_ADDR_LE_RANDOM,
				       { 0xFF, 0xBB, 0xCC, 0xDD, 0xEE, 0xFF } };

static K_SEM_DEFINE(uf2_request, 0, 1);

static void on_usb_rate(const struct device *dev, uint32_t rate)
{
    ARG_UNUSED(dev);
    if (rate == 1200) k_sem_give(&uf2_request);
}

void main(void)
{
	int err, bt_id;

	printk("Starting OpenHaystack firmware...\n");

	// Set advertisement data
	of_set_manufacturer_data_from_key(of_manufacturer_data, public_key);

	// Set default address
	of_set_address_from_key(&device_address, public_key);
	bt_id = bt_id_create(&device_address, NULL);
	if (bt_id < 0) {
		printk("Can't create new identity (err %d)\n", bt_id);
		return;
	} else {
		printk("Created new identity %d\n", bt_id);
	}

	// Initialize the Bluetooth subsystem
	err = bt_enable(NULL);
	if (err) {
		printk("Bluetooth init failed (err %d)\n", err);
	}

	printk("Bluetooth initialized\n");

	// Start advertising
	of_adv_param.id = 0;
	err = bt_le_adv_start(&of_adv_param, of_advertising_data, ARRAY_SIZE(of_advertising_data), NULL, 0);
	if (err) {
		printk("Advertising failed to start (err %d)\n", err);
		return;
	}

    const struct device *cdc = device_get_binding("CDC_ACM_0");
    if (cdc && cdc_acm_dte_rate_callback_set(cdc, on_usb_rate) == 0)
        usb_enable(NULL);

    const struct device *adc = DEVICE_DT_GET(DT_NODELABEL(adc));
    const struct adc_channel_cfg channel = {
        .gain = ADC_GAIN_1_2, .reference = ADC_REF_INTERNAL,
        .acquisition_time = ADC_ACQ_TIME(ADC_ACQ_TIME_MICROSECONDS, 40),
        .channel_id = 0, .input_positive = NRF_SAADC_INPUT_VDDHDIV5,
    };
    int16_t raw;
    struct adc_sequence seq = {
        .channels = 1, .buffer = &raw, .buffer_size = sizeof(raw), .resolution = 12,
    };
    /* Only VDDH-powered boards expose the cell on this channel.
     * On a VDD-powered clone, report unknown instead of regulator voltage. */
    bool ready = (NRF_POWER->MAINREGSTATUS & POWER_MAINREGSTATUS_MAINREGSTATUS_Msk)
                 == POWER_MAINREGSTATUS_MAINREGSTATUS_High &&
                 device_is_ready(adc) && adc_channel_setup(adc, &channel) == 0;
    while (1) {
        uint8_t status = 0;
        if (ready && !adc_read(adc, &seq)) {
            int mv = (raw * 6000 + 2048) / 4096;
            if (mv >= 2500 && mv <= 4300)
                status = 0x20 | (mv < 3450 ? 0xc0 : mv < 3650 ? 0x80 : mv < 3850 ? 0x40 : 0);
        }
        if (status != of_manufacturer_data[4]) {
            uint8_t previous = of_manufacturer_data[4];
            of_manufacturer_data[4] = status;
            if (bt_le_adv_update_data(of_advertising_data, ARRAY_SIZE(of_advertising_data), NULL, 0))
                of_manufacturer_data[4] = previous;
        }
        if (k_sem_take(&uf2_request, K_MINUTES(1)) == 0) {
            /* Allow SET_LINE_CODING to complete before resetting into UF2. */
            k_sleep(K_MSEC(150));
            NRF_POWER->GPREGRET = 0x57;
            NVIC_SystemReset();
        }
    }
}

#ifdef CONFIG_USB_UART_CONSOLE
// Task for starting up the USB console
K_THREAD_DEFINE(console_id, STACKSIZE, console_init, NULL, NULL, NULL, PRIORITY - 2, 0, 0);
#endif
