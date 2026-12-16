---
title: "不再分心，让 AI 当我的工作健身教练"
date: 2026-12-16
slug: desktop-intervention
description: "同时指挥多个 AI 助手，反而让我的注意力变得碎片化。我做了一个能让 AI 通过 MCP 介入 Windows 桌面的工具，帮助自己持续专注于最重要的工作。"
categories: [Toolkit]
tags: [AI, MCP, productivity, Windows, Desktop-Intervention]
featured: false
featured_image: assets/covers/operations.svg
featured_image_alt: "AI 工作教练与桌面提醒工具"
status: published
---

# 不再分心，让 AI 当我的工作健身教练

要怎么让 AI 来监督我、督促我，就好像工作的时候旁边有一个健身教练一样，让我持续地回到正轨呢？

我给了它一些强大的工具，让它可以不断地监督我，把我拉回正轨。如果你也需要这样的工具，这篇正适合你。

![Desktop Intervention 在 GitHub 页面上显示居中提醒，请我回到文章写作并完成第一节草稿](../../assets/posts/desktop-intervention/banner-overlay.webp)

*实际效果：AI 助手在我的屏幕上提醒我，现在是写文章的专注时段，今天的目标是完成第一节草稿，请我先回到文章，写完这一段再休息。*

## AI 时代的生产力大爆发，却也让我更容易分心

在 AI 的时代里，生产力大爆发，但也导致了很多问题。比如我在工作的时候，同时开了好多条支线。

一下子做文档，一下子做项目，一下子写代码，然后可能有三四个 AI 助手正在做事情，每个做完以后都等着我审核。这是一个快乐但又痛苦的日子。

很快我就发现了一件事情。这些 AI 助手在做完的时候都会等着我审核嘛，可问题是，我的注意力没办法这样随意地切换。比如，我可能还在跟 AI 讨论某个项目，得先把这一轮的事情谈清楚、交给它去做，才能把注意力切换到下一项工作。

<!-- more -->

这不像以前我们安排项目工作的时候，每一项工作都需要 100% 的专注力，所以可以分别安排时间段。今天这项工作 A 三个小时，我可能就专注在这三个小时里面，把事情做完、收尾，接着再切换到下一项工作，可能两个小时。我一天的工作方式是线性的。

可是现在通过 AI，我做一项工作、跟 AI 讨论，然后得等它。在这个等待的时间里，我很容易就可以切换到其他的工作。那我可能三四项工作都是这样子，讲几句话，确认一下，丢给它，接着就切回来。导致我在同一个时间段里面，比如同一个小时，其实是三四件事情一起做的。

这让我以前习惯的传统排期、时间预估等等技巧，在这样的工作方式下变得很难用。

但最重要的一件事情是，我会持续分心。比如，我最重要的事情可能是今天要产出某个项目的规划。但是因为其他工作里的 AI 一直需要我的注意力、需要我审核，它改的东西可能还需要我测试，所以我把很多时间分散到了其他可能不是我今天最重要的事情上面。我就是碎片化地一直切来切去。

然后当我回顾的时候，我发现重要的事情一直被往后推，一直做不完，所以我觉得这不是办法。

那应该怎么做呢？对我来说，这已经不只是规划的问题。就好像我们想去健身，我知道我每天都得去健身房运动，可是纯粹靠自己的自律性，这太困难了。

就算能做到也很短暂。所以我想把这个约束外部化，像是找一个健身教练。这时候我就想到了，那 AI 助手不就是能做这件事吗？

## 我需要一个干预策略

因此我设计了一个工具，叫做 **Desktop Intervention（桌面干预工具）**。我把这个工具通过 MCP（Model Context Protocol，模型上下文协议，也就是让 AI 助手连接外部工具的标准接口）交给 AI，让它能够在我的 Windows 电脑上产生有干扰性的提醒。

![AI 助手通过 MCP 调用桌面干预工具的监督循环](../../assets/posts/desktop-intervention/flow-zh-hans.svg)

而且它可以逐步加强干扰，比如把我的屏幕颜色全部变成黑白的，或者全部变成以红色为主。实际上我还是可以继续工作，这样遇到急事也能处理。

但是会让我很烦躁，所以我就可能需要去回应它。

那回应什么呢？它会持续地问我，今天最重要的工作有没有进展？我为什么没有进展？如果有进展，它就可以在下一个检查点再看看我是不是按照进度在做；如果没有，它就会要求我回到原本的工作上面，防止我分心。

![AI 助手小晴通过居中遮罩窗口询问我的实际工作进度](../../assets/posts/desktop-intervention/center-overlay.webp)

*这是实际使用的画面：我的 AI 助手小晴在检查点追问进度，提醒我回到原本的工作。背景已做模糊处理，以保护工作信息。*

这跟很多像 Stay Focused 这类专注工具的技巧有点像，只是这些程序可能更多是防止你一直去上 YouTube 或其他网站，而且规则比较固定。这个 AI 助手则像是个监督员一样，我给了它一个工具，让它能在我授权的范围内干预我的工作环境。

## Desktop Intervention：这个工具怎么用？

**项目源代码：[bear0330/desktop-intervention](https://github.com/bear0330/desktop-intervention)**

Desktop Intervention 是一个安装在 Windows 电脑上的后台服务。AI 助手负责记住我今天的目标、安排检查点、根据我的反馈决定如何干预；这个工具负责执行提醒、计时及恢复桌面。工具本身没有任务调度或判断我正在做什么的功能。

它使用三个 Windows 工具来执行不同的干预方式：NegativeScreen 用来改变屏幕颜色，NirCmd 用来发出声音及通知，AutoHotkey v2 用来显示暂时覆盖在屏幕上的文字窗口。这些工具由安装程序自动准备。

### 它能做哪些干扰？

| 能力 | 干预方式 |
| --- | --- |
| 屏幕色彩 | 黑白、反色或红色效果 |
| 提示音 | 可设置音高、时长及重复间隔 |
| 语音 | 用 Windows 语音引擎读出 AI 提供的文字 |
| 通知 | 在 Windows 显示通知标题与消息 |
| 对话框 | 显示更醒目的置顶提示窗口 |
| 屏幕遮罩 | 顶部横幅、居中面板或全屏文字，可设置颜色、透明度、显示器与鼠标穿透 |

这些能力可以组合使用。比如先发一条通知，接着用语音提醒，再视情况短暂地把屏幕变成黑白，同时显示一个文字横幅。AI 可以通过 MCP 的 `listCapabilities` 查询当前可用的能力及参数。

![强度较高的红色全屏遮罩测试](../../assets/posts/desktop-intervention/strong-overlay.webp)

*强度较高的干预测试：红色全屏遮罩让提醒更醒目，底部保留紧急暂停快捷键。背景已做模糊处理。*

我希望的是能够持续提醒自己，所以每次干扰都设置明确的期限，保留处理紧急工作的能力。项目目前的屏幕色彩和声音／通知类提醒最长为 15 分钟，屏幕遮罩最长为 60 秒；遮罩可设置鼠标穿透。这是可供 AI 选择的能力，干预的时机及强度由 AI 按照我和它约定的策略决定。

### 安装与连接 MCP

1. 到 [GitHub Releases](https://github.com/bear0330/desktop-intervention/releases) 下载 Windows 安装程序，这里介绍的版本是 [v0.3.1](https://github.com/bear0330/desktop-intervention/releases/tag/v0.3.1)，可以直接下载 [desktop-intervention-setup.exe](https://github.com/bear0330/desktop-intervention/releases/download/v0.3.1/desktop-intervention-setup.exe)。
2. 运行安装程序，按照默认设置一路点击“下一步”即可。它会自动准备所需工具，并在你登录 Windows 时启动后台服务。安装包目前没有数字签名，请确认是从项目官方 Release 下载的。
3. 在能够操作本地电脑、支持本地 MCP 的 AI 助手中（例如桌面版 ChatGPT、Claude、Codex、Claude CLI〔Claude Code〕、[OpenMausBot](https://github.com/milind-soni/OpenMausBot)、Rakazo 等具备相应本地连接能力的版本），把项目网址交给它，请它自己阅读[安装与使用文档](https://github.com/bear0330/desktop-intervention/blob/v0.3.1/README.md)，帮你连接 MCP。

支持本地 HTTP MCP 的 AI 助手（例如能够直接访问这台 Windows 电脑上的服务、且已允许本地端点的 [Rakazo](https://github.com/elie222/rakazo/blob/main/docs/self-host-integrations.md)）可以使用下面的连接信息。Token（连接令牌）相当于这个工具的密码。

- MCP 地址：`http://127.0.0.1:8765/mcp/`
- Token 默认文件位置：`%LOCALAPPDATA%\Programs\desktop-intervention\api-token.txt`（可直接粘贴到 Windows 文件资源管理器的地址栏打开）

我会直接跟 AI 助手这样说：

> 请阅读 https://github.com/bear0330/desktop-intervention 的安装与 MCP 文档，帮我把电脑上已安装的 Desktop Intervention 连接到你目前使用的 AI 客户端。如果使用本地 HTTP MCP，请自己读取上述默认路径的 api-token.txt（或实际安装位置），并将 Token 填入客户端的 Bearer 认证配置。请将令牌保存在适当的本地凭证配置中，不要把它粘贴到对话或日志里。完成后确认能调用 listCapabilities，经我同意后做一次短暂的通知测试。

就这样！让有本地操作能力的 AI 助手按照文档帮你处理配置；普通用户只需要在必要时确认授权或根据界面提示操作。

如果你使用 Codex、Claude Code 等 Coding Agent（能够执行软件开发任务的 AI 助手），也可以请 AI 通过 [mcp-install](https://github.com/nuwainfo/mcp-install) 协助注册，详细方式见该项目文档。桌面版 ChatGPT 需要使用支持本地 MCP 的[插件方式](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)；从云端连接的[自定义 MCP](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt) 需要另外配置受支持的连接通道。

### 连好之后，怎么请 AI 监督我？

这里最重要的是跟 AI 说清楚，我今天最重要的事情是什么、什么叫做完成，以及什么时候要回来检查。能够主动定时执行任务的 AI 助手，可以利用自己的调度能力来安排检查点。

比如我可以给它下面这样的指示：

> 你今天是我的工作教练。今天最重要的任务是完成某个项目的规划，完成条件是产出可供审阅的规划文档。请先跟我确认检查点，通过你的调度能力定时询问我的实际进展，并以我的反馈判断是否需要调整。
>
> 我有进展时，请记录已完成的部分及下一个检查点；我偏离目标时，先用 Desktop Intervention 给我简短的通知，必要时再使用短暂的语音、色彩效果或文字横幅。干预前先确认可用能力，使用合适的强度和期限，让我可以继续处理紧急工作。我回到原本的工作或要求停止时，请立即清除干预效果。
>
> 今天的任务完成后，跟我确认结果并停止这次监督。

这个工具是我主动授权给 AI 的。开始菜单里的 Desktop Intervention → **Pause all interventions** 可以随时清除干扰并暂停新的干预；我自己选择 **Resume interventions** 才会恢复。屏幕遮罩出现时，默认按 Esc 可以关闭这一次的遮罩窗口；无论遮罩是否允许 Esc 关闭，按 **Ctrl+Shift+F12** 都可以立即解除遮罩并暂停所有干预。更详细的操作、限制及安全设计请见[项目文档](https://github.com/bear0330/desktop-intervention/blob/v0.3.1/README.md#local-override-and-safety)。

我实际使用起来感觉非常舒服。就像前面小晴提醒我的那张图，它会在检查点追问我项目规划的进展，问我拆出了几项、有没有卡住。这样我就会把注意力拉回今天最重要的工作，重要的事情也比较不会一直被往后推。

## 下一步：让云端 AI 助手也能干预我的电脑

你可能会发现一件事情，就是这个是本地的。因为它是要控制你的电脑，所以安装完以后，服务默认只提供本地连接。但是，如果我要使用像 [Grok Bot](https://x.ai/bot)、[Meta Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) 或 [OpenAI dots](https://openai.com/index/introducing-dots/) 这样的云端 AI 助手来控制的话，应该怎么做呢？

这就要提到我们下一篇的工具了：让本地 MCP 可以有一个受认证保护的正式 HTTPS 地址，好让支持这种连接方式的不同 AI 助手可以接入。届时会另外介绍连接与权限配置。

大家可以试试这个干扰工具，对我来说非常好用。

**未完待续。**
