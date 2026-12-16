# Company Notes｜文章編輯與發布指南

## 1. 專案目的與整體流程

[Company Notes](https://company-notes.com/) 記錄一個人與 AI 團隊共同營運公司的真實經驗、方法與工具。文章以人的實務經驗及判斷為基礎，讓讀者理解一個問題、掌握解法，並能將可重用的方法應用到自己的工作。

作者提供繁體中文原稿或明確的寫作素材；AI 協助精修、整理、查證、翻譯與發布。網站將同一篇文章提供給繁體中文、英文與簡體中文讀者，並自動生成文章頁、首頁推薦、分類索引及 RSS 訂閱來源。

Markdown 是以純文字撰寫標題、段落、表格及連結的格式。[Nuwa CMS](https://github.com/nuwainfo/nuwa-cms) 是共用的文章解析、驗證及靜態網站發布框架；Company Notes 負責自己的內容規則、網站版型及部署。MkDocs Material 是將 Markdown 轉成網站 HTML 的工具，GitHub Pages 則負責對外提供生成的網站。

```mermaid
flowchart TD
    A["作者原稿與可信來源"] --> B["繁中定稿：結構、事實與口吻"]
    B --> C["英文與簡中在地化"]
    C --> D["三語 Markdown + 共用素材"]
    D --> E["Nuwa CMS：驗證文章與發布狀態"]
    E --> F["網站建置：HTML、首頁、分類、RSS、SEO"]
    F --> G["Pull Request：完整自動驗收"]
    G --> H["合併 main：GitHub Pages 部署"]
    H --> I["線上確認文章與導覽"]
```

本文件是 Company Notes 發文與編輯規範的單一維護來源。技術環境、建置與測試指令集中於 [README](../README.md#test-and-deploy)；共用框架的實作契約見 [Nuwa CMS README](https://github.com/nuwainfo/nuwa-cms/blob/main/README.md)。

## 2. 文章寫作與精修

先確立文章要解決的問題、目標讀者、主要結論與可信來源。作者已提供完整親筆稿時，以原稿的觀點、第一人稱、口語、幽默、經驗及原有論述順序為主，精修標點、斷句、錯別字、空格、專有名詞大小寫及 Markdown 排版。需要大幅調整論述或補充作者未提供的經驗時，先取得作者同意。

以下原則也適用於專案說明、交接文件與技術文章：

| 原則 | 執行方式 |
| --- | --- |
| 專案目的優先 | 開頭說明要解決什麼問題、服務誰，以及整體如何運作。 |
| 名詞先定義 | 非通用名詞第一次出現時，簡述它是什麼、負責什麼，以及和當前問題的關係；縮寫先給全名與中文解釋。 |
| 由上而下 | 依整體架構、主要流程、各元件職責、操作細節的順序說明。 |
| 視覺化 | 架構與流程優先搭配圖示，再用文字解釋各階段。 |
| 正向敘述 | 直接描述正確做法及理想狀態。重要安全限制或容易誤解的例外才使用明確警示。 |
| 標準作業流程 | 描述接下來採用的唯一標準流程；尚未實現的目標與需要保留的現況由作者確認後再記載。 |
| 可長期維護 | 保留必須記住的規則、操作要點與踩過的坑。過程中的修訂紀錄、畫面證明及已淘汰做法交由 Git commit 和 Pull Request 保存。 |
| 單一事實來源（DRY） | 規則、指令及可維護資料各自保留一份，其他文件直接連結至權威來源。 |
| 事實與作者聲音 | 清楚區分實測結果、公開資料、推論及尚待驗證的事項，保留作者經驗、限制、警語與結論。 |

標題忠實反映文章內容；description 是用於首頁、搜尋與 RSS 的短摘要，取自本文核心內容。專案、工具和參考資料使用已確認的真實連結。撰寫涉及特定專案的文章時，先閱讀該專案的原始碼、README 或其他權威文件，確認術語、功能及使用方式。

## 3. 準備三語文章

繁體中文定稿是翻譯來源。三語版本使用相同檔名，保留全文、段落、小標、連結、圖片意義、警語和結論。

| 語系 | 文章來源目錄 | 網址前綴 | 編輯原則 |
| --- | --- | --- | --- |
| 繁體中文 | `content/zh-hant/blog/posts/` | `/` | 台灣用語，保留作者原稿口吻 |
| English | `content/en/blog/posts/` | `/en/` | 自然忠實的英文，保留第一人稱與幽默 |
| 简体中文 | `content/zh-hans/blog/posts/` | `/zh-hans/` | 使用中國大陸慣用語，如文件、文件夹、脚本、助手、数据库、工作空间、代码、备份校验 |

檔名統一為 `YYYY-MM-DD-slug.md`。slug 是文章永久網址的識別字，例如 `grok-bot-backup`；日期與 slug 一經發布即保持穩定，後續修訂更新原檔。

### 文章資料（frontmatter）

Frontmatter 是 Markdown 檔案開頭兩條 `---` 之間的 YAML 結構化資料。網站以這些欄位產生文章路徑、推薦、分類與摘要。

```yaml
---
title: "文章標題"
date: 2026-12-16
slug: example-article
description: "忠實概括本文目的與主要內容。"
categories: [Playbooks]
tags: [AI, workflow]
featured_image: assets/covers/integrations.svg
featured_image_alt: "文章主題的插畫說明"
featured: false
status: review
draft: true
---
```

此範例是準備中的私人工作稿設定。正式公開前依下方發布狀態表調整。

| 欄位 | 規則 |
| --- | --- |
| `title`、`description` | 必填且非空白，各語系在地化 |
| `date`、`slug` | 三語一致；日期為 YYYY-MM-DD，slug 由小寫英文字母、數字及單一連字號組成，語系內唯一 |
| `categories` | 必填清單，選一個分類：`Field Notes`（實戰經驗）、`Playbooks`（方法與流程）、`Toolkit`（工具與整合） |
| `tags` | 必填清單，使用一致的主題標籤 |
| `featured_image` | 必填，使用存在於 `shared/assets/covers/` 的 SVG、PNG、JPEG 或 WebP，欄位值以 `assets/covers/` 開頭 |
| `featured_image_alt` | 建議填寫各語系的圖片替代文字 |
| `featured`、`featured_order` | 選填；精選為布林值，順位為正整數，越小越優先；預設非精選，未填順位為 9999 |
| `status`、`draft` | 依下方狀態表設定；draft 為布林值，預設 false |

除標題、摘要、圖片替代文字與正文外，三語檔名及上述共用欄位保持一致。驗證程式會比對檔案及核心共用欄位；標籤一致性、譯文完整性與語意由編輯驗收確認。每個 YAML 欄位只出現一次。

### 發布狀態

| 使用情境 | 設定 | 網站行為 |
| --- | --- | --- |
| 私人工作稿 | `status: review`、`draft: true` | 排除於公開網站、首頁及 RSS |
| 公開待審稿 | `status: review`、`draft: false` | 公開可見，標示待人工校稿，搜尋引擎 noindex（不收錄），排除於 RSS |
| 正式發文 | `status: published`、`draft: false` | 作者已確認內容及公開發布，正常顯示並進入 RSS 與 Sitemap（搜尋引擎用的網站網址清單） |

私人工作稿的公開限制僅適用於生成的網站；Company Notes 原始碼 Repository 是公開的，任何提交到其分支的內容都可能被外部讀取。未獲准公開的內容保留於適當的私人工作區，直到作者確認。

### 正文、圖片與圖示

正文包含 Markdown 標題、開頭段落及 `<!-- more -->` 摘要分隔符，後續依文章結構撰寫。流程或架構圖先放在相關段落的開頭，圖下說明重要關係與操作細節。

文章插圖統一放在 `shared/assets/posts/<slug>/`，建置會複製至各語系資源目錄；在文章中使用相對連結 `../../assets/posts/<slug>/<filename>.svg`。優先使用可縮放、可維護的 SVG；截圖及照片可用 PNG 或 WebP。SVG 應有 viewBox、title、desc，圖片替代文字依語系翻譯；含文字的圖示提供各語系版本。GitHub Markdown 文件可使用 Mermaid 流程圖，純文字環境使用 ASCII 圖。網站文章以已確認可正常渲染的 SVG/PNG 為標準。

公開素材使用有權發布且已清除敏感資料的版本。

## 4. 首頁與分類如何更新

文章資料是首頁、分類及 RSS 的單一事實來源。建置流程自動生成各語系的 `index.md`、`playbooks/index.md`、`toolkit/index.md`，以及 Blog 分類、標籤及分頁。

首頁最新文章依日期排序，取前六篇可見文章；精選區依 `featured` 和 `featured_order` 選取。首頁「從這三件事開始」的三篇導讀由 [home_guides.json](../templates/home_guides.json) 的三個不同、可見文章 slug 及其順序決定，和精選順位獨立。新增文章通常只需修改三語 Markdown 及共用素材。

工具箱的外部可用工具（例如可直接匯入的助理或開源專案）集中於 [toolkit_resources.json](../templates/toolkit_resources.json)。三語提供對應的名稱、說明、欄位標題、連結及圖片替代文字，插畫放在 `shared/assets/toolkit/`。工具箱表格與下方分類文章均自動生成。現有資源資料就是欄位範例。

RSS 的永久識別及多語訂閱規則見 [README：RSS subscriptions](../README.md#rss-subscriptions)。

## 5. 標準發布流程

1. **確認內容。** 取得作者原稿或明確的主題與可信來源，依第 2 節完成繁中定稿；確認公開狀態。
2. **翻譯及備稿。** 依第 3 節建立三語文章與圖片，檢查共用欄位、語意、連結、圖示與公開權限。
3. **建立發布分支。** 以最新 main 建立分支，將三語文章及新增素材一併提交。首頁、分類、靜態輸出由建置產生。
4. **驗證。** 依 [README 的建置及測試指令](../README.md#test-and-deploy) 執行完整驗收；建立 Pull Request（PR，合併變更的審查請求），確認 GitHub Actions 的網站驗收成功。
5. **合併與部署。** 作者已授權正式發布且驗收成功時合併 main；GitHub Pages 在 main 的驗收成功後自動部署。
6. **線上確認。** 檢查三語文章、首頁與適用分類、圖片及語系切換。正式發布文章也檢查各語系 RSS 與 Sitemap。確認 main 的驗收與部署成功，再回報文章網址與 PR。

更新已發布文章時，沿用同一組檔名、slug、發表日期與發布流程。由網站自動更新首頁摘要、RSS 及 SEO（搜尋引擎最佳化）資料。

## 6. 發布完成條件

- [ ] 作者原意、事實、資料來源及公開狀態已確認。
- [ ] 三語正文、標題、摘要、圖片和連結已完整核對。
- [ ] 共同欄位、分類、封面及永久路徑正確。
- [ ] PR 的完整驗收成功，合併後的 main 驗收與 GitHub Pages 部署成功。
- [ ] 線上三語文章及相關導覽可讀，正式發布文章已進入訂閱與搜尋索引來源。

交付時提供三語網址、PR 連結及實際驗收部署狀態。這份指南記錄長期有效的工作方式；單篇文章的修改紀錄保留於該次 PR。
