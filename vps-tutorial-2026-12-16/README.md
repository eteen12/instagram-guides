# VPS maxxing: the setup guide

By [@ebreitk.dev](https://www.instagram.com/ebreitk.dev/) · Dec 16, 2026

## Why move your work to a server

Rent a server, put your agents, Docker containers and builds on it, and your laptop becomes a window into it. My laptop was pinned at 100% CPU running 2 to 3 projects with agents on every core. After the move it stays cool, the box does the heavy work, and I can check on sessions from my phone.

What you get:

- **More compute.** My box has 24 threads and 32 GB of RAM, about double what my laptop could give agents.
- **Sessions that keep running.** Close the laptop, lose Wi-Fi, board a plane: the agents keep going.
- **Work from anywhere.** SSH in from your laptop, Claude Code or your phone.
- **Same files everywhere.** Mutagen keeps a folder on your laptop and the server in sync both ways.

This guide is written for your agent. You do about 10 minutes of clicking (the parts that need your accounts and your card), then paste one prompt into Claude Code and it builds the box for you.

## What you need

| Piece | What I use | What it does |
| --- | --- | --- |
| Server | OVHcloud, AMD Ryzen 9 5900X (12 cores, 24 threads), 32 GB RAM, ~470 GB disk, Ubuntu 24.04 | Runs everything heavy |
| Private network | Tailscale (free for personal use) | Lets your laptop and phone reach the server without exposing it to the internet |
| File sync | Mutagen | Keeps folders the same on laptop and server |
| Always-on sessions | Claude Code Remote Control, T3 Code | Agent sessions you can pick up from any device |
| SSH key | An ed25519 key on your laptop | Logs you in without a password |

**VPS or dedicated server.** A VPS is a slice of a shared machine: cheaper and fine to start. A dedicated server is the whole machine: more cores for the money once you run several agents at once. Mine is dedicated. Either works with this guide.

**Sizing.** For 2 to 3 projects with agents and Docker, aim for 8+ cores, 16 GB+ RAM and 200 GB+ of NVMe disk. Pick the data centre closest to you so typing over SSH feels instant. Check OVHcloud for current prices, they change often.

## Your part (about 10 minutes)

These need your accounts or your card, so your agent can't do them:

1. **Order the server** on OVHcloud with **Ubuntu 24.04**, in the data centre closest to you. Ask Claude Code on your laptop to make you an SSH key (`ssh-keygen -t ed25519`) and paste the public key into the order form.
2. **Make a free Tailscale account** and install Tailscale on your laptop and phone.
3. **Install Claude Code** on your laptop if you haven't.
4. **Paste the prompt below** into Claude Code with the server IP and username from OVHcloud's welcome email. When it shows you a Tailscale or Claude login link, open it and approve.

## The prompt for your agent

Copy the whole block into Claude Code on your laptop and fill in the four values at the top. It describes the finished box, so your agent can check its own work.

```text
Set up my new server as a remote dev box called "box" for heavy agent work.
Do every step yourself over SSH and check that each one worked. Only stop to
ask me when I need to log in to something or approve it.

Server public IP: <SERVER_IP>
First login user (from the provider's email): <FIRST_USER, e.g. ubuntu>
My username on the box: <MY_USER>
Folders to sync from my laptop: <e.g. ~/repos/work>

FINISHED STATE

1. Access and security
- A sudo user <MY_USER> with my laptop's ~/.ssh/id_ed25519.pub in authorized_keys.
- sshd: PasswordAuthentication no, PermitRootLogin no, PubkeyAuthentication yes.
  Test a fresh login before closing the old session.
- System upgraded, unattended-upgrades on for security updates,
  fail2ban installed and active.

2. Private network
- Tailscale installed on the box and joined to my tailnet (show me the login link).
- ufw: deny incoming, allow outgoing; allow 22/tcp only on tailscale0;
  allow 41641/udp for Tailscale direct connections. Prove SSH works over the
  Tailscale IP before turning ufw on.
- On my laptop, a "Host box" entry in ~/.ssh/config: the box's Tailscale IP,
  my user and key, ServerAliveInterval 30, ServerAliveCountMax 4,
  ControlMaster auto, ControlPath ~/.ssh/cm-%r@%h:%p, ControlPersist 10m.
  "ssh box" must work.

3. Tools on the box
- git, gh, tmux, build-essential.
- Docker Engine from Docker's official install, my user in the docker group.
- nvm with the current Node LTS.
- Claude Code (native installer) in ~/.local/bin, logged in (give me the link).

4. File sync with Mutagen
- Mutagen installed on my laptop, its daemon registered to start at login.
- One two-way-safe sync per folder above, laptop path <-> the same path on box,
  ignoring: node_modules, .next, .venv, __pycache__, .pytest_cache, .ruff_cache,
  .turbo, test-results, playwright-report.

5. Always-on sessions
- loginctl enable-linger for my user, so user services run while I'm logged out.
- A systemd user service claude-rc.service: runs
  "claude remote-control --spawn same-dir" in my main synced folder,
  Restart=always, enabled at boot. Then I can start and continue sessions
  from the Claude app on my phone or desktop.
- If I use more than one Claude account: one service per account, each with its
  own CLAUDE_CONFIG_DIR.
- Ask me whether I want T3 Code too. If yes: a user service, its port allowed
  only on tailscale0 in ufw, never public.

6. Check and report
- From my laptop: "ssh box" works, the public IP refuses SSH,
  "docker run hello-world" works on the box, a file made in a synced folder shows
  up on the other side, and claude-rc is active.
- Then give me a short summary: the box's Tailscale IP, what's running, and how
  I reach each thing.
```

## What you end up with

![Your devices reach the box only over Tailscale](setup.png)

Your laptop and phone reach the box only through Tailscale. The public internet can't even open an SSH connection.

## Using it every day

Edit wherever you like; run anything heavy on the box. Mutagen keeps the files the same, so it doesn't matter which side you're on.

| From | How you get in |
| --- | --- |
| Laptop terminal | `ssh box` |
| Claude Code desktop | Start a session on the SSH host `box` |
| Claude app on your phone | Your Remote Control sessions show up there, named after the box |
| T3 Code | `http://<box-tailscale-ip>:<port>` in a browser, with Tailscale on |
| Any other device | Install Tailscale, log in, then SSH or open the address above |

A standing instruction for your agent, so it stops using your laptop for heavy work. Put it in your `CLAUDE.md`:

```text
Run tests, builds, dev servers, Docker and Playwright on the box (ssh box),
not on this laptop. Edit files locally; Mutagen syncs them.
```

Client VPNs live on the box too, so connecting to a client's network never slows your laptop.

## When something goes wrong

Paste the problem into Claude Code; these are the usual causes.

| Problem | Fix |
| --- | --- |
| `ssh box` hangs | Tailscale is off on your laptop. Turn it on. |
| Locked out after a firewall change | Use the web console (KVM or rescue mode) in OVHcloud's control panel, then fix ufw. |
| Files not syncing | `mutagen sync list` shows the session and any conflicts. `mutagen sync flush` forces a sync. |
| Sync is slow or huge | A build folder isn't ignored. Add it to the Mutagen ignores (like `node_modules`). |
| Phone can't see sessions | `systemctl --user status claude-rc` on the box. If it's not running, check lingering is on. |
| Box running out of disk | `docker system prune` clears old images and containers. |
