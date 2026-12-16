---
title: "Let AI be my work coach: getting back on track with Desktop Intervention"
date: 2026-12-16
slug: desktop-intervention
description: "Managing several AI assistants at once fragmented my attention. I built a tool that lets an AI use MCP to intervene on my Windows desktop and help me stay focused on my most important work."
categories: [Toolkit]
tags: [AI, MCP, productivity, Windows, Desktop-Intervention]
featured: false
featured_image: assets/covers/operations.svg
featured_image_alt: "AI work coach and desktop reminders"
status: published
---

# Let AI be my work coach: getting back on track with Desktop Intervention

How can I get AI to supervise me and push me, as if I had a fitness coach sitting next to me while I work, so I keep getting back on track?

I gave it some powerful tools so it can keep checking on me and pull me back on track. If you need something like this too, what I'm talking about here might be just the thing for you.

## The AI productivity explosion also makes it easier for me to get distracted

In the age of AI, productivity has exploded, but it has also created a lot of problems. For instance, when I'm working, I have so many threads open at once.

One moment I'm working on documents, the next I'm working on a project, then I'm writing code. I might have three or four AI assistants working at the same time, each waiting for me to review its work when it's done. These are happy but painful days.

I soon realized something. All these AI assistants wait for my review when they're done, right? The problem is that I can't switch my attention that freely. I might still be focused on a discussion about one project, working with that AI. Only after I hand that piece of work over to the AI can I switch to the next thing.

<!-- more -->

This is different from how I used to schedule project work. Each task required 100% of my attention, so I could assign it a separate time slot. If task A took three hours, I would spend those three hours focusing on it, finishing it and wrapping it up. Then I would move to the next task, which might take two hours. My workday was linear.

But now, when I work with AI, I discuss a task with it and then have to wait. While I'm waiting, it's easy to switch to another task. I might do that with three or four different tasks: say a few things, confirm something, hand it over, and switch back. As a result, within the same period of time, say a single hour, I'm actually working on three or four things at once.

The traditional scheduling and time-estimation techniques I used to rely on have become difficult to apply to this way of working.

Most importantly, I keep getting distracted. My most important task today might be producing a project plan. But the AIs on my other tasks keep demanding my attention and asking for reviews. I might also need to test what they changed. So I spend a lot of time on things that may not be my most important task today, switching back and forth in little fragments.

When I look back, I find that the important things keep getting pushed back and never get finished. I don't think this is sustainable.

So what should I do? For me, this has become more than a planning problem. It's like going to the gym. I know I need to exercise every day, but relying entirely on my own self-discipline is too difficult.

Even when I manage it, it doesn't last long. So I wanted to externalize that constraint, like getting a fitness coach. And then it occurred to me: isn't this exactly something an AI assistant could do?

## I need an intervention strategy

So I designed a tool called **Desktop Intervention**. I made it available to an AI through MCP (Model Context Protocol, a standard interface for AI assistants to connect to external tools), allowing it to produce intrusive reminders on my Windows computer.

![The supervision loop in which an AI calls the desktop intervention tool through MCP](../../assets/posts/desktop-intervention/flow-en.svg)

It can gradually increase the level of interruption, for example by turning my screen entirely grayscale or predominantly red. I can still keep working, so I can deal with urgent things when necessary.

But it makes me feel sufficiently bothered that I'm likely to respond.

Respond to what? It keeps asking whether I've made progress on my most important task today, and why I haven't made progress. If I have, it can check again at the next checkpoint to see whether I'm following through. If I haven't, it can ask me to return to my original task, helping prevent me from getting distracted.

This is a little like the techniques used by focus tools such as Stay Focused, except that those programs tend to prevent you from repeatedly visiting YouTube or other websites, with relatively fixed rules. This AI assistant acts more like a supervisor. I've given it a tool to intervene in my work environment within the bounds I've authorized.

## Desktop Intervention: how do I use it?

**Project source code: [bear0330/desktop-intervention](https://github.com/bear0330/desktop-intervention)**

Desktop Intervention is a background service installed on a Windows computer. The AI assistant remembers my goals, sets checkpoints and decides how to intervene based on my reports. The tool executes reminders, manages their duration and restores the desktop. The tool itself has no task scheduling or ability to determine what I am working on.

It uses three Windows tools for different kinds of intervention: NegativeScreen changes display colors, NirCmd produces audio and notifications, and AutoHotkey v2 displays temporary text windows over the screen. The installer automatically prepares these tools.

### What kinds of interruption can it produce?

| Capability | Intervention |
| --- | --- |
| Display color | Grayscale, inversion or red effects |
| Beep | Configurable pitch, length and repetition interval |
| Speech | Read text supplied by the AI using the Windows speech engine |
| Notification | Show a Windows notification with a title and message |
| Dialog | Display a more noticeable topmost prompt window |
| Screen overlay | Top banner, centered panel or full-screen text, with configurable colors, opacity, monitor and mouse click-through |

These capabilities can be combined. For example, start with a notification, follow with speech, and then, if appropriate, briefly turn the screen grayscale while displaying a text banner. The AI can call the MCP tool `listCapabilities` to discover available capabilities and parameters.

I want ongoing reminders, so each interruption has an explicit duration and leaves room to handle urgent work. The project's current maximum is 15 minutes for display color and audio/notification alerts, and 60 seconds for an overlay; mouse click-through is configurable for overlays. These are capabilities the AI can choose from. The timing and intensity are determined by the strategy I agree on with the AI.

### Install and connect MCP

1. Download the Windows installer from [GitHub Releases](https://github.com/bear0330/desktop-intervention/releases). The release at the time of writing is [v0.3.0](https://github.com/bear0330/desktop-intervention/releases/tag/v0.3.0); you can download [desktop-intervention-setup.exe](https://github.com/bear0330/desktop-intervention/releases/download/v0.3.0/desktop-intervention-setup.exe) directly.
2. Run the installer on your own Windows computer. It prepares the required tools and creates a background service that starts at user logon. The installer is currently unsigned, so verify that it comes from the project's official release.
3. Give the project URL to an AI assistant that can operate the local computer and supports local MCP. Ask it to register the MCP server with the selected AI client according to the [project installation and usage documentation](https://github.com/bear0330/desktop-intervention/blob/v0.3.0/README.md).

I would simply tell the AI:

> Please read the installation and MCP documentation at https://github.com/bear0330/desktop-intervention. Connect the installed Desktop Intervention service to my current local AI assistant. Configure only the client I select. Confirm that you can call listCapabilities, and ask me for approval before performing a brief notification test.

The installer starts the local HTTP service; the user chooses which MCP clients to register. For Claude Desktop, for example, you can run the executable from the installation directory:

```powershell
& "$env:LOCALAPPDATA\Programs\desktop-intervention\desktop-intervention.exe" install --target claude-desktop
```

For local clients such as Claude Code, Codex, Grok Build, OpenMausBot and OpenCode, see the [mcp-install support list](https://github.com/nuwainfo/mcp-install#supported-backends). This is a reusable installer that registers MCP tools with AI clients. After registration, reload or restart the client as required and confirm that the tools can be called.

A client that supports local HTTP MCP can also connect to `http://127.0.0.1:8765/mcp/`, using the private token in `api-token.txt` in the installation directory for Bearer authentication. Let the client read the token through its secure local configuration and protect the connection credential.

### Once it's connected, how do I ask AI to supervise me?

The most important thing is to explain to the AI what my most important task is today, what counts as completion, and when it should check in again. An AI assistant that can proactively run scheduled tasks can use its own scheduling features to arrange checkpoints.

For example, I could give it these instructions:

> You're my work coach today. My most important task is to complete a project plan. Completion means producing a planning document ready for review. Agree on checkpoints with me first, use your scheduling capabilities to periodically ask about my actual progress, and base any intervention on my reports.
>
> When I make progress, record what I've completed and the next checkpoint. When I drift from my goal, start with a short Desktop Intervention notification, and use brief speech, color effects or a text banner if necessary. Discover available capabilities first. Choose an appropriate intensity and duration so I can still deal with urgent work. Clear the interventions immediately when I return to the original task or ask you to stop.
>
> When today's task is finished, confirm the result with me and end this supervision session.

I've deliberately authorized the AI to use this tool. In the Start menu, Desktop Intervention → **Pause all interventions** clears active interruptions and prevents new ones. Only I can select **Resume interventions** to resume. Pressing Esc while an overlay is visible also pauses interventions. See the [project documentation](https://github.com/bear0330/desktop-intervention/blob/v0.3.0/README.md#local-override-and-safety) for more details about controls, limits and safety.

In actual use, this feels very comfortable to me. It solves my distraction problem.

## Next: letting cloud AI assistants intervene on my computer too

You might notice something: this is local. Because it needs to control your computer, the installed service accepts local connections by default. But what if I want to control it using cloud AI assistants like Grok Bot, Muse or Dots?

That brings us to the tool in our next article: giving a local MCP service an authenticated HTTPS address so different AI assistants that support that connection method can connect. I'll cover the connection and permission setup separately.

**To be continued.**

Give this interruption tool a try. It's been very useful for me.
