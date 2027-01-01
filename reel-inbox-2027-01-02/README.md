# Send Instagram reels to your AI agent

Found a coding reel you want to try later? Connect your agent once, then send the reel to [@ebreitk.dev](https://www.instagram.com/ebreitk.dev/) on Instagram. You can ask your agent to pull it up when you're back at your computer.

## 1. Connect your agent

Paste this into an agent that can configure MCP servers.

```text
Please connect to this MCP server and name it reel-inbox.

https://ebreitk-reels.vercel.app/mcp

Open the sign-in page for me. Once I’m connected, list my pending reels so I can verify it worked. Leave the queue unchanged.
```

If your app has a custom connector menu, add **Reel Inbox** with this URL and choose Connect.

```text
https://ebreitk-reels.vercel.app/mcp
```

<details>
<summary>Using Claude Code or Codex in a terminal?</summary>

**Claude Code** — run this in your project. Start a new Claude Code session, enter `/mcp`, choose `reel-inbox` and authenticate.

```sh
claude mcp add --transport http reel-inbox https://ebreitk-reels.vercel.app/mcp
```

**Codex CLI** — run these commands, then start a new session.

```sh
codex mcp add reel-inbox --url https://ebreitk-reels.vercel.app/mcp
codex mcp login reel-inbox
```

</details>

## 2. Pair your Instagram account

Follow [@ebreitk.dev](https://www.instagram.com/ebreitk.dev/) on Instagram. Your agent's sign-in page will show **INBOX followed by eight digits**. Tap **Copy** and send that whole message to [@ebreitk.dev by Instagram DM](https://ig.me/m/ebreitk.dev). Keep the sign-in page open until it confirms.

The public comment **INBOX** gets you this guide. The private message with your code links your account. Never post the digits in a comment or send a code someone else gave you. Codes expire after 10 minutes.

## 3. Send your first reel

Open a public reel on Instagram, tap Share, and send it to **@ebreitk.dev**. Give it up to five minutes, then ask your agent:

```text
Show me the most recent reel in my Reel Inbox. Include the original Instagram link.
```

If you can see the link, you're connected. Now try this in your project.

```text
Analyze the last reel I sent you. Tell me what the creator demonstrated, which parts would work in this project, and the smallest change worth trying. Show me the plan before editing anything.
```

## Good to know

- Only reels and posts you send after pairing go into your inbox. Your Instagram Saved folder stays separate.
- Reel Inbox is free. You need an AI app that supports remote MCP and sign-in. Your AI provider's own plan and usage limits still apply.
- The connector shares links and analysis instructions. For full video analysis your agent needs access to the video and media tools. If it can't open the reel, you can give it a video you have permission to share. Agents with local tools can use FFmpeg and faster-whisper without a separate transcription subscription.
- To disconnect and erase your saved links, DM **INBOX DELETE** to @ebreitk.dev. This won't remove your Instagram messages or files already saved by your agent.

[Reel Inbox](https://ebreitk-reels.vercel.app/) · [Privacy & terms](https://ebreitk-reels.vercel.app/privacy) · [Source code](https://github.com/eteen12/reel-inbox)
