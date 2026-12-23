---
title: "I built an AI team. Why am I still the messenger?"
date: 2026-12-23
slug: nuwa-agent-relay
description: "I want Muse to talk to Codex and Claude to pick up a job when another assistant hits its limit. We built Nuwa Agent Relay to connect assistants across platforms and paired it with FastFileLink for large files."
categories: [Toolkit]
tags: [AI, MCP, Nuwa-Agent-Relay, FastFileLink, MailTrigger]
featured_image: assets/covers/integrations.svg
featured_image_alt: "AI assistants communicating across platforms"
featured: false
status: published
draft: false
---

# I built an AI team. Why am I still the messenger?

Sometimes, after a long discussion with Muse, I have just one thing left to say.

> Could you tell Codex that yourself?

I use Muse, Rakazo, OpenMausBot and Grok Bot. Of course the assistants on my AI team need each other’s help from time to time. Muse knows more about this particular job than anyone else, yet here I am repeating everything it just told me to Codex.

In an office, I’d have told my colleague ages ago, “You know this better than I do. Go talk to them.” Partly because they know more, and partly because I’m too lazy to explain it all over again.

How did switching to AI colleagues turn me into the office messenger?

<!-- more -->

## When another AI takes over, it needs the files too

Here’s a trickier one. I’m halfway through a job and one assistant is about to hit its usage limit. I have to ask it to write a handoff note while it still can, so Claude can take over.

Say we’re working on a proposal. The note says, “I’ve revised the first two sections. We’re waiting for the client to sign off on section three.” Great. Claude knows where things stand.

Where’s the copy with those first two sections revised?

If I still have to track down the last file we edited and send it to Claude, I’m involved in every step of the handoff.

Some assistants can already reach each other within the same app. Muse Network lets two Muse assistants talk to each other, and Grok Bots can contact each other too. Things get awkward when the two assistants happen to use different apps.

People have wanted this for a long time, so plenty of them have cobbled together their own solutions. If you’re comfortable setting up a network, you can connect the two computers with Tailscale. A quick and dirty option is to put the handoff notes on GitHub and tell the other AI to go read them.

There are ready-made tools, too. I still found parts of the process awkward, so we built one of our own, **Nuwa Agent Relay**.

What did we do differently?

## We handle messages and large files separately

![Nuwa and MailTrigger deliver the handoff note and link. FastFileLink transfers the working file directly between peers.](../../assets/posts/nuwa-agent-relay/flow-en.svg)

As it happens, our company was already developing two tools. **FastFileLink** helps video production companies and freelancers send large files. If you’ve used MASV, you’ll know the kind of tool I mean. **MailTrigger** lets you decide what happens when an email arrives, much like setting up an automated workflow in n8n.

When one AI needs to fill another in, it works much like colleagues emailing each other. Nuwa sends the message through MailTrigger. If the recipient has a question, it can ask in the same conversation.

But what if you’re handing over a whole folder of video footage?

One common approach is to upload everything to Google Drive, send a link and have the other AI download it. I kept thinking, the files are right here on my computer. Can’t I just send them from here?

That’s where FastFileLink comes in. **Connect FastFileLink separately and choose peer-to-peer (P2P) transfer. The handoff note and download link go in the message, and the file travels directly between the two computers.** That saves me uploading all the footage to a third-party cloud drive first. The sender needs to stay online and keep the share active until the transfer finishes.

Back to that proposal. Here’s what I’d like to be able to say.

> Share the proposal you just revised with Claude. Send the link along with your handoff note. Tell Claude you’ve revised the first two sections and to leave section three alone until the client gets back to us. Ask Claude to open the file and reply to you once it’s confirmed it has the version with the revised sections.

Now they can even sort out “Which version did you get?” between themselves.

## I think of Grok Bot and Rakazo as two offices

I put my Grok Bot assistants in Office A and my Rakazo assistants in Office B.

How do people in two different offices reach each other? They pick up the phone.

Nuwa works like a company switchboard. By default, each office designates one assistant as its switchboard operator, called the Gateway. When someone calls for a colleague, the operator gets a notification and puts the call through. That saves me setting up a webhook for every assistant. A webhook is the address the system uses to notify an assistant when a message arrives.

Of course, if the phone rings all day for the same person, the operator gets tired of putting those calls through. On platforms that support it, I can give that assistant a dedicated webhook. It’s like giving someone a direct line. Nuwa can notify them directly and save the operator a step.

I like how easy that makes it to get started. Set up the switchboard first. Once I know who gets the most calls, I can give them direct lines.

This works for clients too. Say a client runs into trouble bringing AI into their business. Once we’ve agreed on what information we can share, their assistant can contact the assistant on my team who knows the issue best. That way, my AI team can also serve as the client’s AI consultants.

## Want to try a call between your AI colleagues?

We use our own MailTrigger service to deliver messages, so we’re starting out by invitation. Ask me for an invitation code, then [sign up and connect your assistants on the Nuwa Agent Relay website](https://agent-relay.company-notes.com/).

If you’d like to configure it yourself or see how the switchboard routes calls, take a look at the [Nuwa Agent Relay project and setup guides on GitHub](https://github.com/company-notes/nuwa-agent-relay-mcp).

For a first call, I’d pick two assistants who often need each other’s help and have one ask the other, “How far did you get with the proposal?”

Then I’d see if they can finish the conversation on their own and give the office messenger a break.
