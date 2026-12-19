# San Francisco Winamp skin

By [@ebreitk.dev](https://www.instagram.com/ebreitk.dev/) · Dec 19, 2026

<p align="center">
  <img src="preview.png" width="480" alt="The San Francisco skin: main window and equalizer" />
</p>

## What it is

A classic Winamp skin of San Francisco at sunset. The seek bar is the Golden Gate Bridge deck, and a cable car rides along it as the song plays. The towers and cables are International Orange, with fog over the bay and the skyline (Transamerica Pyramid, Salesforce Tower, Coit Tower) behind the equalizer.

## Use it

- **In your browser:** download [`SanFrancisco.wsz`](SanFrancisco.wsz) and drag it onto [webamp.org](https://webamp.org).
- **In Winamp:** put the `.wsz` in Winamp's `Skins` folder, then pick it under Options → Skins.

## Make your own

A `.wsz` is just a zip of BMP images, one per part of the player. [`make_skin.py`](make_skin.py) draws every image with Pillow and zips them up, so you can change the colours, the title text or the scene and rebuild it:

```bash
pip install pillow
python3 make_skin.py
```

Or hand the script to Claude Code and say "make me one of Tokyo".
