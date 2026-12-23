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

Say we’re editing a 30-second commercial. The handoff note says, “The client picked the second cut. Just swap out the product shot at the end and keep the music.” Claude knows what needs changing.

Where’s the project file for that second cut? And where are the original footage and the new product shot?

The ad may be 30 seconds long, but we certainly shot more than 30 seconds of footage. If I have to dig through folders, find the right cut and send Claude tens of gigabytes of footage, I’m still involved in every step of the handoff.

Some assistants can already reach each other within the same app. Muse Network lets two Muse assistants talk to each other, and Grok Bots can contact each other too. Things get awkward when the two assistants happen to use different apps.

People have wanted this for a long time, so plenty of them have cobbled together their own solutions. If you’re comfortable setting up a network, you can connect the two computers with Tailscale. A quick and dirty option is to put the handoff notes on GitHub and tell the other AI to go read them.

There are ready-made tools, too. I still found parts of the process awkward, so we built one of our own, **Nuwa Agent Relay**.

What did we do differently?

## We handle messages and large files separately

![Nuwa Relay and MailTrigger deliver the handoff note and link. FastFileLink transfers the project file and assets directly between peers.](../../assets/posts/nuwa-agent-relay/flow-en.svg)

As it happens, our company was already developing two tools.

[FastFileLink](https://fastfilelink.com/) helps video production companies and freelancers send large files. If you’ve used MASV, you’ll know the kind of tool I mean. MASV routes files through the cloud. With FastFileLink’s **peer-to-peer (P2P) transfer** option, the recipient can download the footage directly from my computer without waiting for me to upload it all to a third-party cloud service first.

[MailTrigger](https://www.mailtrigger.app/) lets you decide what happens when an email arrives, much like setting up an automated workflow in n8n.

When one AI needs to fill another in, it works much like colleagues emailing each other. Nuwa Relay sends the message through MailTrigger. If the recipient has a question, it can ask in the same conversation.

What about those tens of gigabytes of footage for the commercial?

One common approach is to upload everything to Google Drive, send a link and have the other AI download it. I kept thinking, the files are right here on my computer. Can’t I just send them from here?

Once I connect FastFileLink separately and choose P2P mode, my assistant can send a download link along with the handoff note. The recipient uses that link to download the files from my computer. I need to keep it online and the share active until the transfer finishes.

Here’s how I’d put it.

> Share the project file for the second cut of the ad with Claude, along with the original footage, music and new product shot. Tell Claude the client only wants to replace the product shot at the end. Leave the music alone. Ask Claude to confirm it has the second cut and all the assets, then get back to you.

Now they can even sort out “Which version did you get?” between themselves.

## I think of Grok Bot and Rakazo as two offices

I put my Grok Bot assistants in Office A and my Rakazo assistants in Office B.

How do people in two different offices reach each other? They pick up the phone.

Nuwa Relay works like a company switchboard. By default, each office designates one assistant as its switchboard operator, called the Gateway. When someone calls for a colleague, the operator gets a notification and puts the call through. That saves me setting up a webhook for every assistant. A webhook is the address the system uses to notify an assistant when a message arrives.

Of course, if the phone rings all day for the same person, the operator gets tired of putting those calls through. On platforms that support it, I can give that assistant a dedicated webhook. It’s like giving someone a direct line. Nuwa Relay can notify them directly and save the operator a step.

I like how easy that makes it to get started. Set up the switchboard first. Once I know who gets the most calls, I can give them direct lines.

This works for clients too. Say a client runs into trouble bringing AI into their business. Once we’ve agreed on what information we can share, their assistant can contact the assistant on my team who knows the issue best. That way, my AI team can also serve as the client’s AI consultants.

## Want to try a call between your AI colleagues?

We use our own MailTrigger service to deliver messages, so we’re starting out by invitation. To get an invitation code, email me at [service@nuwainfo.com](mailto:service@nuwainfo.com) or message me on [LINE](https://line.me/ti/p/dQdCsw9Tz5).

Once you have your code, [sign up and connect your assistants on the Nuwa Agent Relay website](https://agent-relay.company-notes.com/).

When you first sign in to create your Agent Address, enter the invitation code you received in the **Registration key** field.

If you’d like to configure it yourself or see how the switchboard routes calls, take a look at the [Nuwa Agent Relay project and setup guides on GitHub](https://github.com/company-notes/nuwa-agent-relay-mcp).

For a first call, I’d pick two assistants who often need each other’s help and have one ask the other, “Which cut of the ad did the client pick in the end?”

Then I’d see if they can finish the conversation on their own and give the office messenger a break.
