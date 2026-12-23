---
title: "我都組了 AI 團隊，怎麼還是我在當傳話筒？"
date: 2026-12-23
slug: nuwa-agent-relay
description: "我想讓 Muse 直接找 Codex，也想在額度用完時把工作交給 Claude。我們做了 Nuwa Agent Relay，讓不同平台的 AI 助理互相聯絡，再搭配 FastFileLink 傳大檔。"
categories: [Toolkit]
tags: [AI, MCP, Nuwa-Agent-Relay, FastFileLink, MailTrigger]
featured_image: assets/covers/integrations.svg
featured_image_alt: "不同平台的 AI 助理互相聯絡"
featured: false
status: published
draft: false
---

# 我都組了 AI 團隊，怎麼還是我在當傳話筒？

有時候我跟 Muse 討論了半天，最後只想跟它講一句話。

> 這個你直接跟 Codex 講就好了。

我自己用的 AI 助理有 Muse、Rakazo、OpenMausBot，還有 Grok Bot。組一個 AI 團隊，碰到要互相幫忙的時候很正常嘛。偏偏最了解這件事的是 Muse，結果我要把它剛剛跟我講的話，拿去跟 Codex 再講一遍。

在辦公室裡，我大概早就跟同事說「這件事你比較清楚，你去跟他講」。一方面他知道得比較多，一方面我也懶得再講一遍。

怎麼換成 AI 同事，反而變成我在當傳話筒？

<!-- more -->

## 換一個 AI 接手，連檔案也要一起交過去

還有一種情況更麻煩。工作做到一半，某個 AI 的額度快用完了，我就得趕快請它寫一份交接文件，讓 Claude 接著做。

假設我們在剪一支 30 秒的廣告片，交接文件寫著「客戶選了第二版，只要換掉片尾的產品照，配樂照舊」。Claude 一看就知道要改哪裡。

那第二版的剪輯專案檔呢？原始影片跟新的產品照又在哪裡？

廣告片只有 30 秒，拍回來的素材可就不只 30 秒了。要是還得我去翻資料夾、找對版本，再把幾十 GB 的素材傳給 Claude，這個交接我還是得從頭跟到尾。

同一套軟體裡，有些助理本來就能互相聯絡。像我用的 Muse 有 Muse Network，可以讓兩個 Muse 互相溝通。Grok Bot 之間也能互相聯絡。比較麻煩的是，兩個助理用的偏偏是不同的軟體。

這一直是個剛需，所以大家也自己刻了不少解法。懂網路設定的人，可以用 Tailscale 把兩邊的電腦連起來。土炮一點的做法，就把交接文件放到 GitHub，請另一個 AI 自己去看。

不想自己架的人，當然也有現成的工具可以用。只是我用起來，總覺得還有些地方不太方便。於是我們也做了一個，叫做 **Nuwa Agent Relay**。

那我們做的有什麼不一樣？

## 交代事情跟傳大檔，我們分開處理

![交接摘要和連結經由 Nuwa Relay 與 MailTrigger 傳送，剪輯專案檔與素材由 FastFileLink 點對點傳輸](../../assets/posts/nuwa-agent-relay/flow-zh-hant.svg)

剛好我們公司本來就在開發兩個工具。

一個是 [FastFileLink（快檔連結）](https://fastfilelink.com/)，給影音公司和接案的人傳大檔用的。如果你用過 MASV，大概就知道我說的是哪一類工具。MASV 透過雲端中轉檔案，FastFileLink 則可以選用**點對點（Peer-to-Peer，P2P）傳輸**，讓對方直接從我的電腦下載，不必先把整包素材上傳到第三方雲端。

另一個是 [MailTrigger](https://www.mailtrigger.app/)，可以讓你像用 n8n 設定自動化流程一樣，安排收到一封信之後要做哪些事。

兩個 AI 要交代幾句話，就像同事互寄電子郵件。Nuwa Relay 透過 MailTrigger 傳送訊息，對方有問題，還可以在同一段對話裡接著問。

那剛剛那支廣告片的幾十 GB 素材怎麼辦？

一個常見的做法是先上傳到 Google Drive，把連結傳過去，再讓另一個 AI 下載。我就想，檔案已經在我這台電腦上了，能不能直接從這裡傳給對方？

另外接上 FastFileLink，選用 P2P 模式，助理就可以把下載連結跟交接摘要一起傳過去。對方透過連結直接從我的電腦下載檔案。傳完以前，我的電腦要保持上線，分享也得開著。

要是換我來交代，我就會這樣講。

> 請把廣告片第二版的剪輯專案檔、原始影片、配樂跟新的產品照一起分享給 Claude。告訴它，客戶只要換掉片尾那張產品照，配樂別動。請它先確認收到的是第二版，素材也都齊了，再回覆你。

這樣一來，連「你拿到的是哪一版？」都可以讓它們自己去確認。

## 我把 Grok Bot 跟 Rakazo 當成兩間辦公室

我自己用的時候，會把 Grok Bot 的助理們當成辦公室 A，把 Rakazo 的助理們當成辦公室 B。

兩間辦公室的同事怎麼聯絡？打電話啊。

Nuwa Relay 就像公司的電話總機。預設的做法是每間辦公室先找一位助理當總機（Gateway）。有人打來找哪位同事，總機接到通知，就幫忙轉給那位同事。這樣我就不用幫每個助理都設定一次 Webhook，也就是有新訊息時，系統用來通知助理的網址。

當然，如果一天到晚都有人打來找同一個人，每次都叫總機轉，也挺麻煩的。只要平台支援，就可以幫那位助理單獨設定 Webhook。好比給他一支直撥電話，Nuwa Relay 可以直接通知他，省掉總機轉接這一步。

我覺得這樣很方便。剛開始先設總機就好，等到知道哪些人最常被找，再幫他們裝直撥電話。

這也可以用在客戶身上。譬如客戶在導入 AI 時碰到問題，雙方約好哪些資料可以分享之後，客戶的助理就可以直接來找我們團隊裡熟悉這個問題的助理。這樣，我的 AI 團隊也能當客戶的 AI 顧問。

## 想讓你的 AI 同事試著通個電話嗎？

目前我們用自家的 MailTrigger 傳遞訊息，初期採邀請制。想試試看的朋友，可以寄信到 [service@nuwainfo.com](mailto:service@nuwainfo.com)，或透過 [LINE](https://line.me/ti/p/dQdCsw9Tz5) 跟我索取邀請碼。

拿到邀請碼後，再到 [Nuwa Agent Relay 官網註冊並接入助理](https://agent-relay.company-notes.com/)。

第一次登入、建立 Agent Address 時，記得在「註冊金鑰」這一欄填入你收到的邀請碼。

如果你想自己動手設定，或想知道總機怎麼轉接，可以看 [GitHub 上的 Nuwa Agent Relay 專案與設定文件](https://github.com/company-notes/nuwa-agent-relay-mcp)。

第一次試，我會先挑兩個平常就得互相幫忙的助理，請其中一個問另一個「客戶最後選的是哪一版廣告片？」

然後看看它們能不能自己把話講完，讓我這個傳話筒休息一下。
