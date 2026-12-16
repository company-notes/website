---
title: "不再分心，讓 AI 當我的工作健身教練"
date: 2026-12-16
slug: desktop-intervention
description: "同時指揮多個 AI 助理，反而讓我的注意力變得零碎。我做了一個能讓 AI 透過 MCP 介入 Windows 桌面的工具，協助自己持續專注於最重要的工作。"
categories: [Toolkit]
tags: [AI, MCP, productivity, Windows, Desktop-Intervention]
featured: false
featured_image: assets/covers/operations.svg
featured_image_alt: "AI 工作教練與桌面提醒工具"
status: published
---

# 不再分心，讓 AI 當我的工作健身教練

要怎麼讓 AI 來監督我、強制我，就好像在工作旁邊有一個健身教練一樣，讓我持續地進入正軌呢？

我給了它一些強大的工具，讓它可以不斷地監督我，把我拉回正軌。如果你也需要這樣的工具，這篇正適合你。

![Desktop Intervention 在 GitHub 頁面上顯示中央提醒，請我回到文章寫作並完成第一節草稿](../../assets/posts/desktop-intervention/banner-overlay.webp)

*實際效果：AI 助理在我的畫面上提醒我，現在是寫文章的專注時段，今天的目標是完成第一節草稿，請我先回到文章，寫完這一段再休息。*

## AI 時代的生產力大爆發，卻也讓我更容易分心

在 AI 的時代裡，生產力大爆發，但卻也導致了很多問題。例如，像我在工作的時候，同時開了好多支線。

一下子做文件，一下子做專案，一下子寫 Code，然後可能有三四個 AI 助理正在做事情，每個做完以後都等著我審核。這是一個快樂但又痛苦的日子。

很快地我就發現了一件事情。這些 AI 助理在做完的時候都會等著我審核嘛，可是問題是，我的注意力沒有辦法這樣隨意地切換。例如，我可能還在跟 AI 討論某個專案，得先把這一輪的事情談清楚、交給它去做，才能把注意力切換到下一項工作。

<!-- more -->

這不像以前我們在排專案工作的時候，每一項工作都需要 100% 的專注力，所以可以分別安排時段。今天這個工作 A 三小時，我可能就是專注在這三小時裡面，把東西做完、收尾，接著再切換到下一個工作，可能兩個小時。我一天的工作方式是線性的。

可是現在透過 AI，我做一個工作、跟 AI 討論，然後得等它。在這個等待的時間，我很容易就可以切換到其他的工作。那我可能三四個工作都是這樣子，講幾句話，確認一下，丟給它，接著就切回來。導致我在同一個時間段裡面，例如同一個小時，其實是三四件工作一起做的。

這讓我以前習慣的傳統排程、時間預估等等技巧，在這樣的工作方式下變得很難用。

但最重要的一件事情是，我會持續性地分心。例如，我最重要的事情可能是今天要產出某個專案的規劃。但是因為其他工作裡的 AI 一直需要我的注意力、需要我審核，它改的東西可能還需要我測試，所以我把很多時間分散到了其他可能不是我今天最重要的事情上面。我就是零碎地一直切來切去。

然後當我回顧的時候，我發現重要的事情一直被往後延，一直做不完，所以我覺得這不是辦法。

那應該要怎麼做呢？對我來說，這已經不只是規劃的問題。就好像我們想要去健身，我知道我每天都得去健身房運動，可是純粹靠自己的自律性，這太困難了。

就算能做到也很短暫。所以我想把這個約束外部化，像是找一個健身教練。這時候我就想到了，那 AI 助理不就是能做這件事情嗎？

## 我需要一個介入策略

因此我設計了一個工具，叫做 **Desktop Intervention（桌面介入工具）**。我把這個工具透過 MCP（Model Context Protocol，模型上下文協定，也就是讓 AI 助理連接外部工具的標準介面）交給 AI，讓它能夠在我的 Windows 電腦上產生干擾性的提醒。

![AI 助理透過 MCP 呼叫桌面介入工具的監督循環](../../assets/posts/desktop-intervention/flow-zh-hant.svg)

而且它可以逐步加強干擾，例如把我的畫面顏色全部變成黑白的，或是全部變成以紅色為主。實際上我還是可以繼續工作，這樣遇到急事也能處理。

但是會讓我很阿雜，所以我就可能需要去回應它。

那回應什麼呢？它會持續地問我，今天最重要的工作有沒有進度？我為什麼沒有進度？如果有進度，它就可以在下一個檢查點再看看我是不是有照著進度做；如果沒有，它就會要求我回到原本的內容上面，來防止我分心。

![AI 助理小晴透過中央覆蓋視窗詢問我實際工作進度](../../assets/posts/desktop-intervention/center-overlay.webp)

*這是實際使用的畫面：我的 AI 助理小晴在檢查點追問進度，提醒我回到原本的工作。背景已模糊處理，以保護工作資料。*

這跟很多像 Stay Focused 這類專注工具的技巧有點像，只是這些程式可能比較多是防止你一直去上 YouTube 或其他網站，而且規則比較固定。這個 AI 助理則像是個監督員一樣，我給了它一個工具，讓它能在我授權的範圍內介入我的工作環境。

## Desktop Intervention：這個工具怎麼用？

**專案原始碼：[bear0330/desktop-intervention](https://github.com/bear0330/desktop-intervention)**

Desktop Intervention 是一個安裝在 Windows 電腦上的背景服務。AI 助理負責記住我今天的目標、安排檢查點、根據我的回報決定如何介入；這個工具負責執行提醒、計時及恢復桌面。工具本身沒有工作排程或判斷我正在做什麼的功能。

它使用三個 Windows 工具來執行不同的介入方式：NegativeScreen 用來改變螢幕色彩，NirCmd 用來發出聲音及通知，AutoHotkey v2 用來顯示暫時覆蓋在螢幕上的文字視窗。這些工具由安裝程式自動準備。

### 它能做哪些干擾？

| 能力 | 介入方式 |
| --- | --- |
| 螢幕色彩 | 黑白、反相或紅色效果 |
| 提示音 | 可設定音高、長度及重複間隔 |
| 語音 | 用 Windows 語音引擎唸出 AI 提供的文字 |
| 通知 | 在 Windows 顯示通知標題與訊息 |
| 對話框 | 顯示較醒目的置頂提示視窗 |
| 螢幕覆蓋 | 上方橫幅、中央面板或全螢幕文字，可設定顏色、透明度、螢幕與滑鼠穿透 |

這些能力可以組合使用。例如先發一則通知，接著用語音提醒，再視情況短暫地把畫面變成黑白，同時顯示一個文字橫幅。AI 可以透過 MCP 的 `listCapabilities` 查詢目前可用的能力及參數。

![強度較高的紅色全螢幕覆蓋測試](../../assets/posts/desktop-intervention/strong-overlay.webp)

*強度較高的介入測試：紅色全螢幕覆蓋讓提醒更醒目，底部保留緊急暫停快捷鍵。背景已模糊處理。*

我希望的是能夠持續提醒自己，所以每次干擾都設定明確的期限，維持急事處理的能力。專案目前的螢幕色彩與聲音／通知類提醒最長為 15 分鐘，螢幕覆蓋最長為 60 秒；覆蓋可設定滑鼠穿透。這是可供 AI 選擇的能力，介入的時機及強度由 AI 依照我和它約定的策略決定。

### 安裝與連接 MCP

1. 到 [GitHub Releases](https://github.com/bear0330/desktop-intervention/releases) 下載 Windows 安裝程式，目前介紹的版本是 [v0.3.1](https://github.com/bear0330/desktop-intervention/releases/tag/v0.3.1)，可以直接下載 [desktop-intervention-setup.exe](https://github.com/bear0330/desktop-intervention/releases/download/v0.3.1/desktop-intervention-setup.exe)。
2. 執行安裝程式，照預設設定一路按「下一步」即可。它會自動準備所需工具，並在你登入 Windows 時啟動背景服務。安裝包目前未做數位簽章，請確認是從專案官方 Release 下載的。
3. 在能操作本機電腦、支援本機 MCP 的 AI 助理中（例如桌面版 ChatGPT、Claude、Codex、Claude CLI〔Claude Code〕、[OpenMausBot](https://github.com/milind-soni/OpenMausBot)、Rakazo 等具備相應本機連線能力的版本），把專案網址交給它，請它自己閱讀[安裝與使用文件](https://github.com/bear0330/desktop-intervention/blob/v0.3.1/README.md)，幫你連接 MCP。

支援本機 HTTP MCP 的 AI 助理（例如能直接存取這台 Windows 電腦上服務、且已允許本機端點的 [Rakazo](https://github.com/elie222/rakazo/blob/main/docs/self-host-integrations.md)）可以使用下面的連線資訊。Token（連線權杖）相當於這個工具的密碼。

- MCP 網址：`http://127.0.0.1:8765/mcp/`
- Token 預設檔案位置：`%LOCALAPPDATA%\Programs\desktop-intervention\api-token.txt`（可直接貼到 Windows 檔案總管的網址列開啟）

我會直接跟 AI 助理這樣說：

> 請閱讀 https://github.com/bear0330/desktop-intervention 的安裝與 MCP 文件，幫我把電腦上已安裝的 Desktop Intervention 連接到你目前使用的 AI 客戶端。若使用本機 HTTP MCP，請自己讀取上述預設路徑的 api-token.txt（或實際安裝位置），並將 Token 填入客戶端的 Bearer 驗證設定。請將權杖保存在適當的本機憑證設定中，不要把它貼到對話或日誌裡。完成後確認能呼叫 listCapabilities，經我同意後做一次短暫的通知測試。

就這樣！讓有本機操作能力的 AI 助理按照文件幫你處理設定；一般使用者在需要時只要確認授權或依畫面指示操作。

如果你使用 Codex、Claude Code 等 Coding Agent（能執行程式開發工作的 AI 助理），也可以請 AI 透過 [mcp-install](https://github.com/nuwainfo/mcp-install) 協助註冊，詳細方式見該專案文件。桌面版 ChatGPT 須使用支援本機 MCP 的[外掛方式](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)；從雲端連接的[自訂 MCP](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt) 需要另外建立受支援的連線通道。

### 連好之後，怎麼請 AI 監督我？

這裡最重要的是跟 AI 說清楚，我今天最重要的事情是什麼、什麼叫做完成，以及什麼時候要回來檢查。能主動定時執行工作的 AI 助理，可以利用自己的排程能力來安排檢查點。

例如我可以給它下面這樣的指示：

> 你今天是我的工作教練。今天最重要的任務是完成某個專案的規劃，完成條件是產出可供審閱的規劃文件。請先跟我確認檢查點，透過你的排程能力定時詢問我的實際進度，並以我的回報判斷是否需要調整。
>
> 我有進度時，請記錄已完成的部分及下一個檢查點；我偏離目標時，先用 Desktop Intervention 給我簡短的通知，必要時再使用短暫的語音、色彩效果或文字橫幅。介入前先確認可用能力，使用合適的強度和期限，讓我可以繼續處理緊急工作。我回到原本的工作或要求停止時，請立即清除介入效果。
>
> 今天的任務完成後，跟我確認結果並停止這次監督。

這個工具是我主動授權給 AI 的。開始功能表裡的 Desktop Intervention → **Pause all interventions** 可以隨時清除干擾並暫停新介入；我自己選擇 **Resume interventions** 才會恢復。螢幕覆蓋出現時，預設按 Esc 可以關閉這一次的覆蓋視窗；不論覆蓋是否允許 Esc 關閉，按 **Ctrl+Shift+F12** 都可以立即解除覆蓋並暫停所有介入。更詳細的操作、限制及安全設計請見 [專案文件](https://github.com/bear0330/desktop-intervention/blob/v0.3.1/README.md#local-override-and-safety)。

我實際使用起來感覺非常舒服。像是前面小晴提醒我的那張圖，它會在檢查點追問我專案規劃的進度，問我拆出了幾項、有沒有卡住。這樣我就會把注意力拉回今天最重要的工作，重要的事情也比較不會一直被往後延。

## 下一步：讓雲端 AI 助理也能介入我的電腦

你可能會發現一件事情，就是這個是本機的。因為它是要控制你的電腦，所以安裝完以後，服務預設只提供本機連線。但是，如果我要使用像 [Grok Bot](https://x.ai/bot)、[Meta Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) 或 [OpenAI dots](https://openai.com/index/introducing-dots/) 這樣的雲端 AI 助理來控制的話，應該怎麼做呢？

這就要提到我們下一篇的工具了：讓本機的 MCP 可以有一個受驗證保護的正式 HTTPS 網址，好讓支援該連線方式的不同 AI 助理可以串接。屆時會另外介紹連線與權限設定。

大家可以試試看這個干擾工具，對我來說非常好用。

**未完待續。**
