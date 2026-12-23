---
title: "我都组了 AI 团队，怎么还是我在当传话筒？"
date: 2026-12-23
slug: nuwa-agent-relay
description: "我想让 Muse 直接找 Codex，也想在额度用完时把工作交给 Claude。我们做了 Nuwa Agent Relay，让不同平台的 AI 助手互相联系，再搭配 FastFileLink 传大文件。"
categories: [Toolkit]
tags: [AI, MCP, Nuwa-Agent-Relay, FastFileLink, MailTrigger]
featured_image: assets/covers/integrations.svg
featured_image_alt: "不同平台的 AI 助手互相联系"
featured: false
status: published
draft: false
---

# 我都组了 AI 团队，怎么还是我在当传话筒？

有时候我跟 Muse 讨论了半天，最后只想跟它说一句话。

> 这个你直接跟 Codex 说就好了。

我自己用的 AI 助手有 Muse、Rakazo、OpenMausBot，还有 Grok Bot。组一个 AI 团队，碰到要互相帮忙的时候很正常嘛。偏偏最了解这件事的是 Muse，结果我要把它刚刚跟我说的话，拿去跟 Codex 再说一遍。

在办公室里，我大概早就跟同事说“这件事你比较清楚，你去跟他说”。一方面他知道得比较多，一方面我也懒得再说一遍。

怎么换成 AI 同事，反倒变成我在当传话筒？

<!-- more -->

## 换一个 AI 接手，连文件也要一起交过去

还有一种情况更麻烦。工作做到一半，某个 AI 的额度快用完了，我就得赶快请它写一份交接文档，让 Claude 接着做。

假设我们在剪一条 30 秒的广告片，交接文档写着“客户选了第二版，只要换掉片尾的产品照，配乐不变”。Claude 一看就知道要改哪里。

那第二版的剪辑工程文件呢？原始视频和新的产品照又在哪儿？

广告片只有 30 秒，拍回来的素材可就不止 30 秒了。要是还得我去翻文件夹、找对版本，再把几十 GB 的素材传给 Claude，这个交接我还是得从头跟到尾。

同一款软件里，有些助手本来就能互相联系。像我用的 Muse 有 Muse Network，可以让两个 Muse 互相沟通。Grok Bot 之间也能互相联系。比较麻烦的是，两个助手用的偏偏是不同的软件。

这一直是个刚需，所以大家也自己写了不少工具。懂网络配置的人，可以用 Tailscale 把两边的电脑连起来。用个土办法，就把交接文档放到 GitHub，让另一个 AI 自己去看。

不想自己搭建的人，当然也有现成的工具可以用。只是我用起来，总觉得还有些地方不太方便。于是我们也做了一个，叫 **Nuwa Agent Relay**。

那我们做的有什么不一样？

## 交代事情跟传大文件，我们分开处理

![交接摘要和链接经由 Nuwa Relay 与 MailTrigger 发送，剪辑工程文件和素材由 FastFileLink 点对点传输](../../assets/posts/nuwa-agent-relay/flow-zh-hans.svg)

刚好我们公司本来就在开发两个工具。

一个是 [FastFileLink（快文链接）](https://fastfilelink.com/)，给影视公司和自由职业者传大文件用的。如果你用过 MASV，大概就知道我说的是哪一类工具。MASV 通过云端中转文件，FastFileLink 则可以选用**点对点（Peer-to-Peer，P2P）传输**，让对方直接从我的电脑下载，不用先把整套素材上传到第三方云端。

另一个是 [MailTrigger](https://www.mailtrigger.app/)，可以让你像用 n8n 设置自动化流程一样，安排收到一封邮件之后要做哪些事。

两个 AI 要交代几句话，就像同事互发邮件。Nuwa Relay 通过 MailTrigger 发送消息，对方有问题，还可以在同一段对话里接着问。

那刚才那条广告片的几十 GB 素材怎么办？

一个常见的做法是先上传到 Google Drive，把链接发过去，再让另一个 AI 下载。我就想，文件已经在我这台电脑上了，能不能直接从这里传给对方？

另外接入 FastFileLink，选择 P2P 模式，助手就可以把下载链接跟交接摘要一起发过去。对方通过链接直接从我的电脑下载文件。传完以前，我的电脑要保持在线，分享也得开着。

要是换我来交代，我就会这么说。

> 请把广告片第二版的剪辑工程文件、原始视频、配乐和新的产品照一起分享给 Claude。告诉它，客户只要求换掉片尾那张产品照，配乐别动。请它先确认收到的是第二版，素材也都齐了，再回复你。

这样一来，连“你拿到的是哪一版？”都可以让它们自己去确认。

## 我把 Grok Bot 跟 Rakazo 当成两间办公室

我自己用的时候，会把 Grok Bot 的助手们当成办公室 A，把 Rakazo 的助手们当成办公室 B。

两间办公室的同事怎么联系？打电话啊。

Nuwa Relay 就像公司的电话总机。默认的做法是每间办公室先找一位助手当总机（Gateway）。有人打来找哪位同事，总机接到通知，就帮忙转给那位同事。这样我就不用给每个助手都设置一次 Webhook，也就是有新消息时，系统用来通知助手的网址。

当然，如果一天到晚都有人打来找同一个人，每次都叫总机转，也挺麻烦的。只要平台支持，就可以给那位助手单独设置 Webhook。好比给他一部直拨电话，Nuwa Relay 可以直接通知他，省掉总机转接这一步。

我觉得这样很方便。刚开始先设总机就好，等到知道哪些人最常被找，再给他们装直拨电话。

这也可以用在客户身上。比如客户在引入 AI 时碰到问题，双方约好哪些资料可以分享之后，客户的助手就可以直接来找我们团队里熟悉这个问题的助手。这样，我的 AI 团队也能当客户的 AI 顾问。

## 想让你的 AI 同事试着通个电话吗？

目前我们用自家的 MailTrigger 传递消息，初期采用邀请制。想试试的朋友，可以发邮件到 [service@nuwainfo.com](mailto:service@nuwainfo.com)，或通过 [LINE](https://line.me/ti/p/dQdCsw9Tz5) 找我要邀请码。

拿到邀请码后，再到 [Nuwa Agent Relay 官网注册并接入助手](https://agent-relay.company-notes.com/)。

首次登录并创建 Agent Address 时，记得在「注册密钥」这一栏填入你收到的邀请码。

如果你想自己动手配置，或想知道总机怎么转接，可以看 [GitHub 上的 Nuwa Agent Relay 项目与配置文档](https://github.com/company-notes/nuwa-agent-relay-mcp)。

第一次试，我会先挑两个平常就得互相帮忙的助手，请其中一个问另一个“客户最后选的是哪一版广告片？”

然后看看它们能不能自己把话说完，让我这个传话筒休息一下。
