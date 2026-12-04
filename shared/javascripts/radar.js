/* Company Notes: accessible, reusable qualitative radar comparison.
 * Six ordinal scores per platform; localized rationale and documentation accompany them.
 * Both article charts use the same dataset, without third-party requests. */
(function () {
  'use strict';
  const series = [
  {
    "name": "Grok Bot",
    "values": [
      5,
      2,
      4,
      1,
      2,
      5
    ],
    "color": "#2466aa",
    "sources": [
      "https://x.ai/news/grok-bot-1-0",
      "https://x.ai/news/team-bots"
    ],
    "notes": {
      "zh-hant": "直接聊天即可工作；可設定助理和工具，但平台與模型由原廠掌握；Team Bots 可共享助理及檔案；主要使用原廠電腦；工作脈絡的細部控制較少；原廠負責平台維護。",
      "en": "Ready-to-use chat; configurable bots and tools within vendor platform and models; Team Bots share assistants and files; primarily vendor-hosted computers; limited fine-grained control of work contexts; vendor maintains the platform.",
      "zh-hans": "直接聊天即可工作；可配置助手和工具，但平台与模型由官方掌握；Team Bots 可共享助手和文件；主要使用官方电脑；工作上下文的细粒度控制较少；官方负责平台维护。"
    }
  },
  {
    "name": "Rakazo",
    "values": [
      4,
      5,
      5,
      5,
      3,
      2
    ],
    "color": "#16836b",
    "sources": [
      "https://github.com/elie222/rakazo",
      "https://github.com/elie222/rakazo/blob/main/docs/self-host.md",
      "https://github.com/elie222/rakazo/blob/main/docs/spaces.md"
    ],
    "notes": {
      "zh-hant": "聊天介面接近 Grok Bot，部署由管理者負責；開源、可自選模型與工具；私人和共享 Spaces 及團隊電腦，需留意共享登入；可本機部署、Docker 或遠端電腦；有獨立聊天及群組，進階工作分流仍需整合；自架需維護 API、資料庫和執行環境。",
      "en": "Familiar chat after administrator setup; open source with selectable models and tools; private/shared Spaces and team computers, with shared sign-in caveats; local, Docker or remote computers; separate chats and groups, advanced task routing needs integration; self-hosted API, database and runtimes require upkeep.",
      "zh-hans": "聊天界面接近 Grok Bot，部署由管理员负责；开源，可自选模型和工具；私人及共享 Spaces 与团队电脑，需注意共享登录；可本地部署、Docker 或远程电脑；有独立聊天及群组，进阶工作分流仍需集成；自建需维护 API、数据库和执行环境。"
    }
  },
  {
    "name": "OpenMausBot",
    "values": [
      3,
      4,
      3,
      5,
      5,
      3
    ],
    "color": "#a45d16",
    "sources": [
      "https://github.com/OpenMausBot/OpenMausBot",
      "https://github.com/OpenMausBot/OpenMausBot/blob/main/docs/memory.md"
    ],
    "notes": {
      "zh-hant": "有桌面安裝程式，但需配置 Agent CLI；開源核心及自選引擎，部分企業功能另有授權；團隊能力依版本與授權，主要以本機助理為中心；本機 CLI、虛擬機與雲端電腦，主機控制依作業系統而異；每個助理可分開多個 Thread 及管理記憶；桌面安裝較省事，仍需維護 CLI 與登入。",
      "en": "Packaged desktop but requires agent CLI setup; open core and selectable engines, separately licensed enterprise features; team features depend on edition, local-assistant focus; local CLIs, VMs and cloud computers, host control varies by OS; separate threads per assistant and memory management; desktop packaging reduces upkeep but CLIs and credentials remain.",
      "zh-hans": "有桌面安装程序，但需配置 Agent CLI；开源核心及自选引擎，部分企业功能另有许可；团队能力取决于版本和许可，主要以本地助手为中心；本地 CLI、虚拟机与云端电脑，主机控制随操作系统而异；每个助手可分开多个 Thread 并管理记忆；桌面安装较省事，仍需维护 CLI 和登录。"
    }
  },
  {
    "name": "Hermes Agent",
    "values": [
      1,
      5,
      2,
      5,
      5,
      1
    ],
    "color": "#8554a3",
    "sources": [
      "https://hermes-agent.nousresearch.com/docs/user-guide/configuration",
      "https://hermes-agent.nousresearch.com/docs/user-guide/profiles",
      "https://hermes-agent.nousresearch.com/docs/user-guide/sessions",
      "https://hermes-agent.nousresearch.com/docs/user-guide/multi-connection-desktop",
      "https://github.com/NousResearch/hermes-agent"
    ],
    "notes": {
      "zh-hant": "雖有 Desktop，Profile（獨立設定）、Gateway（連線服務）、模型及權限配置仍偏工程師；MIT 開源，可細調模型、技能、工具及學習機制；可隔離多個 Agent 並接通訊入口，企業共享與成員權限需自行規劃；支援本機、Docker、SSH 與多種沙箱；Session 可搜尋、續接及用 CLI 操控；需管理服務、憑證、設定與安全。",
      "en": "Desktop exists, but profiles, gateway services, models and permissions are technical; MIT source with granular model, skill, tool and learning control; isolated agents and messaging access, company sharing/member permissions need design; local, Docker, SSH and sandbox backends; searchable, resumable sessions with CLI controls; services, credentials, configuration and security require upkeep.",
      "zh-hans": "虽然有 Desktop，Profile（独立配置）、Gateway（连接服务）、模型及权限配置仍偏工程师；MIT 开源，可细调模型、技能、工具及学习机制；可隔离多个 Agent 并接通信入口，企业共享与成员权限需自行规划；支持本地、Docker、SSH 与多种沙箱；Session 可搜索、续接及用 CLI 控制；需管理服务、凭据、配置与安全。"
    }
  },
  {
    "name": "OpenClaw",
    "values": [
      2,
      5,
      4,
      5,
      5,
      2
    ],
    "color": "#c13b57",
    "sources": [
      "https://docs.openclaw.ai/help/faq/what-is-openclaw",
      "https://docs.openclaw.ai/concepts/multi-user",
      "https://docs.openclaw.ai/gateway/security/trust-model",
      "https://docs.openclaw.ai/gateway/sandboxing/modes-scope-and-backend"
    ],
    "notes": {
      "zh-hant": "有安裝精靈但通訊和權限設定較多；開源、模型與引擎可替換；支援多人模式及共享 Session，須配置安全邊界；本機、伺服器及多種沙箱；Session 建立、查詢、可見性及分流控制細緻；自行維護 Gateway、通訊及安全設定。",
      "en": "Onboarding helps, but channels and permissions require setup; open source, swappable models and engines; multi-user mode and shared sessions with trust boundaries to configure; local/server execution and sandbox options; granular session creation, lookup, visibility and routing; operator maintains gateway, channels and security.",
      "zh-hans": "有安装向导但通信和权限设置较多；开源、模型与引擎可替换；支持多人模式及共享 Session，须配置安全边界；本地、服务器及多种沙箱；Session 创建、查询、可见性和分流控制细致；自行维护 Gateway、通信及安全设置。"
    }
  },
  {
    "name": "Paperclip",
    "values": [
      2,
      5,
      4,
      4,
      4,
      2
    ],
    "color": "#596b86",
    "sources": [
      "https://github.com/paperclipai/paperclip",
      "https://docs.paperclip.ing/reference/adapters/overview/",
      "https://docs.paperclip.ing/reference/adapters/claude-code/"
    ],
    "notes": {
      "zh-hant": "介面偏組織及任務管理，需先接好 Agent；MIT 開源、可選模型及執行介面；集中管理組織、任務、預算與治理，共享方式不同於日常聊天；可接本機 CLI 或其他執行環境；任務歷史及 Session 續接依 Adapter（執行介面）支援；自架服務及各 Agent 皆須維護。",
      "en": "Organization/task UI requires agent setup; MIT source with model and runtime choices; centralized organization, tasks, budgets and governance, distinct from everyday chat sharing; local CLI and other runtimes; task history and session resumption depend on the adapter; self-hosted service and agents require maintenance.",
      "zh-hans": "界面偏组织及任务管理，需先接好 Agent；MIT 开源，可选模型和执行接口；集中管理组织、任务、预算与治理，共享方式不同于日常聊天；可接本地 CLI 或其他执行环境；任务历史及 Session 续接取决于 Adapter（执行接口）支持；自建服务及各 Agent 均需维护。"
    }
  },
  {
    "name": "Nightly OpenBot",
    "values": [
      3,
      3,
      4,
      5,
      4,
      3
    ],
    "color": "#9748ab",
    "sources": [
      "https://openbot.run/",
      "https://openbot.run/commercial-license",
      "https://openbot.run/news/run-the-team-server-yourself",
      "https://openbot.run/changelog"
    ],
    "notes": {
      "zh-hant": "桌面工作區仍需配置 Agent；可選 CLI 與本機模型，商用授權限制平台自主性；有團隊工作區與商業方案；原生本機 Agent、相容引擎及自架選項；有主對話及獨立 Thread；桌面較易維護，自架團隊仍須管理伺服器。",
      "en": "Desktop workspace needs agent configuration; choice of CLI and local models, commercial licensing limits platform autonomy; team workspace and commercial plans; native local agents, compatible engines and self-hosting; main chat and separate threads; desktop upkeep is easier, self-hosted teams maintain a server.",
      "zh-hans": "桌面工作空间仍需配置 Agent；可选 CLI 和本地模型，商用许可限制平台自主性；有团队工作空间及商业方案；原生本地 Agent、兼容引擎及自建选项；有主对话及独立 Thread；桌面较易维护，自建团队仍须管理服务器。"
    }
  },
  {
    "name": "LobeHub",
    "values": [
      4,
      3,
      4,
      4,
      4,
      3
    ],
    "color": "#00798c",
    "sources": [
      "https://lobehub.com/pricing",
      "https://lobehub.com/solutions/self-hosted-ai-workspace/",
      "https://github.com/lobehub/lobehub"
    ],
    "notes": {
      "zh-hant": "完整網頁與桌面介面；可自架、接模型及外部 Agent，企業授權限制深度客製；有群組協作，進階權限及稽核屬企業方案；桌面可串接本機執行工具；可分聊天主題及多 Agent 群聊；雲端較省事，自架仍需維護。",
      "en": "Full web and desktop UI; self-hosting, model and external agent options with enterprise licensing constraints; group collaboration, advanced permissions and audit in enterprise edition; desktop connects local execution tools; chat topics and multi-agent group chats; cloud is easier, self-hosting needs upkeep.",
      "zh-hans": "完整网页与桌面界面；可自建、接模型及外部 Agent，企业许可限制深度定制；有群组协作，进阶权限和审计属于企业方案；桌面可连接本地执行工具；可分聊天主题及多 Agent 群聊；云端较省事，自建仍需维护。"
    }
  },
  {
    "name": "Sumus",
    "values": [
      5,
      2,
      5,
      3,
      4,
      5
    ],
    "color": "#9b6b24",
    "sources": [
      "https://sumus.ai/docs",
      "https://sumus.ai/ai-employee",
      "https://sumus.ai/privacy-policy",
      "https://sumus.ai/pricing"
    ],
    "notes": {
      "zh-hant": "雲端聊天即可開始；可選模型、角色及部分本機 Agent，平台與計費由原廠掌握；人與 AI 同群協作、共用額度；可連接本機 Coding Agent，但平台協調和對話仍在雲端；有工作 Thread 和長任務；原廠管理平台，本機連接工具仍需自行維護。",
      "en": "Ready-to-use cloud chat; choice of models, roles and some local agents within vendor platform and billing; human/AI group collaboration and shared credits; connects local coding agents, but orchestration and chat remain cloud-based; work threads and long-running tasks; vendor maintains the platform, connected local tools still need upkeep.",
      "zh-hans": "云端聊天即可开始；可选模型、角色及部分本地 Agent，平台与计费由官方掌握；人与 AI 同群协作、共享额度；可连接本地 Coding Agent，但平台协调和对话仍在云端；有工作 Thread 和长任务；官方管理平台，本地连接工具仍需自行维护。"
    }
  },
  {
    "name": "AstrBot",
    "values": [
      3,
      5,
      3,
      4,
      4,
      2
    ],
    "color": "#536b2e",
    "sources": [
      "https://github.com/AstrBotDevs/AstrBot",
      "https://docs.astrbot.app/en/use/webui.html",
      "https://docs.astrbot.app/en/use/custom-rules.html",
      "https://docs.astrbot.app/use/computer.html"
    ],
    "notes": {
      "zh-hant": "有 WebUI，但需配置通訊渠道與模型；AGPL 開源、可換模型、插件及技能；有群聊、管理員和存取控制，企業共享工作區需自行規劃；可本機執行技能及整合沙箱；可切換對話歷史、設定 Session 規則與模型；自架需維護通訊、插件、模型及執行環境。",
      "en": "Web UI, but channels and models need setup; AGPL source with model, plugin and skill choices; group chat, admins and access controls, company workspaces need design; local skills and sandbox integrations; conversation history switching and session rules/models; self-hosted channels, plugins, models and runtimes require upkeep.",
      "zh-hans": "有 WebUI，但需配置通信渠道与模型；AGPL 开源、可换模型、插件及技能；有群聊、管理员和访问控制，企业共享工作空间需自行规划；可本地执行技能及集成沙箱；可切换对话历史、设置 Session 规则与模型；自建需维护通信、插件、模型及执行环境。"
    }
  }
];
  const translations = {
    'zh-hant': { axes: ['容易上手','自主控制','團隊共享','本機執行彈性','工作對話控制','省維護'], title:'AI 助理平台六角比較', legend:'選擇要比較的工具', main:'主要三套', all:'全部顯示', none:'全部隱藏', details:'查看評估資料', empty:'請選擇要比較的工具', tool:'工具' },
    'zh-hans': { axes: ['容易上手','自主控制','团队共享','本地执行灵活性','工作对话控制','省维护'], title:'AI 助手平台雷达比较', legend:'选择要比较的工具', main:'主要三款', all:'全部显示', none:'全部隐藏', details:'查看评估数据', empty:'请选择要比较的工具', tool:'工具' },
    en: { axes:['Ease of use','Platform control','Team sharing','Local execution','Thread control','Low upkeep'], title:'AI assistant platform radar comparison', legend:'Choose platforms to compare', main:'Main three', all:'Show all', none:'Hide all', details:'View assessment data', empty:'Select a platform to compare', tool:'Tool' }
  };
  const SVG = 'http://www.w3.org/2000/svg';
  const center = [300,198], radius = 126;
  function point(i, value) {
    const a = i * Math.PI / 3, r = radius * value / 5;
    return [center[0] + Math.sin(a) * r, center[1] - Math.cos(a) * r];
  }
  function coords(p) { return p.map(n => n.toFixed(2)).join(','); }
  function svgEl(tag, attrs, text) {
    const node = document.createElementNS(SVG, tag);
    Object.entries(attrs || {}).forEach(([k,v]) => node.setAttribute(k,String(v)));
    if (text !== undefined) node.textContent = text;
    return node;
  }
  function el(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  }
  function mount(root) {
    if (root.dataset.cnRadarReady === 'true') return;
    const locale = translations[root.dataset.cnLocale] ? root.dataset.cnLocale : 'en';
    const t = translations[locale];
    const items = root.dataset.cnRadar === 'main' ? series.slice(0,3) : series;
    const active = new Set(items.slice(0,3).map(item => item.name));
    const controls = el('div','cn-radar-controls');
    controls.setAttribute('role','group'); controls.setAttribute('aria-label',t.legend);
    const legend = el('div','cn-radar-legend');
    const plot = svgEl('svg',{viewBox:'0 0 600 394',role:'img','aria-label':t.title,class:'cn-radar-plot'});
    const title = svgEl('title',{},t.title); plot.append(title);
    const grid = svgEl('g',{'aria-hidden':'true'});
    for (let level=1;level<=5;level++) {
      grid.append(svgEl('polygon',{points:Array.from({length:6},(_,i)=>coords(point(i,level))).join(' '),class:'cn-radar-grid'}));
    }
    const labels = [[300,45,'middle'],[426,115,'start'],[426,280,'start'],[300,355,'middle'],[174,280,'end'],[174,115,'end']];
    t.axes.forEach((label,i) => {
      const p = point(i,5);
      grid.append(svgEl('line',{x1:center[0],y1:center[1],x2:p[0],y2:p[1],class:'cn-radar-grid'}));
      const [x,y,anchor] = labels[i];
      grid.append(svgEl('text',{x,y,'text-anchor':anchor,class:'cn-radar-label'},label));
    });
    plot.append(grid);
    const layer = svgEl('g',{class:'cn-radar-series'}); plot.append(layer);
    const empty = el('p','cn-radar-empty',t.empty);
    empty.setAttribute('aria-live','polite');
    const details = el('details','cn-radar-details');
    details.append(el('summary','',t.details));
    const scroll = el('div','cn-radar-table-scroll'), table = el('table','cn-radar-table');
    const thead = el('thead'), hr = el('tr');
    [t.tool,...t.axes].forEach(label => {const th=el('th','',label);th.setAttribute('scope','col');hr.append(th);});
    thead.append(hr);const tbody=el('tbody');table.append(thead,tbody);scroll.append(table);details.append(scroll);
    const rationale = el('div','cn-radar-rationale');
    details.append(rationale);
    const toggles = new Map();
    function render() {
      layer.replaceChildren(); tbody.replaceChildren(); rationale.replaceChildren();
      items.forEach(item => {
        const selected = active.has(item.name), button = toggles.get(item.name);
        button.setAttribute('aria-pressed',String(selected));
        if (!selected) return;
        const group = svgEl('g',{'data-cn-radar-series':item.name});
        group.append(svgEl('title',{},item.name));
        const points = item.values.map((v,i)=>point(i,v));
        group.append(svgEl('polygon',{points:points.map(coords).join(' '),fill:item.color,'fill-opacity':'.13',stroke:item.color,'stroke-width':'2.6','stroke-linejoin':'round'}));
        points.forEach((p,i) => {
          const dot=svgEl('circle',{cx:p[0],cy:p[1],r:4,fill:item.color,stroke:'#fff','stroke-width':'1'});
          dot.append(svgEl('title',{},item.name+' · '+t.axes[i]+': '+item.values[i]+'/5'));group.append(dot);
        });
        layer.append(group);
        const row=el('tr'), name=el('th','',item.name);name.setAttribute('scope','row');row.append(name);
        item.values.forEach(value=>row.append(el('td','',String(value)+'/5')));
        tbody.append(row);
        const block=el('div','cn-radar-reason');
        block.append(el('strong','',item.name),el('p','',item.notes[locale]));
        const sources=el('p','cn-radar-sources');
        item.sources.forEach((url,i)=>{
          const link=el('a','',url.split('/')[2]+' '+(i+1));
          link.setAttribute('href',url);
          link.setAttribute('rel','noopener noreferrer');
          link.setAttribute('title',url);
          sources.append(link);
        });
        block.append(sources); rationale.append(block);
      });
      empty.hidden = active.size !== 0;
      details.hidden = active.size === 0;
    }
    function setActive(next) { active.clear(); next.forEach(item=>active.add(item.name)); render(); }
    function action(label, handler) { const b=el('button','cn-radar-action',label);b.type='button';b.addEventListener('click',handler);return b; }
    if (items.length>3) controls.append(action(t.main,()=>setActive(items.slice(0,3))),action(t.all,()=>setActive(items)));
    controls.append(action(t.none,()=>setActive([])));
    items.forEach(item=>{
      const button=el('button','cn-radar-toggle');button.type='button';
      const swatch=el('span','cn-radar-swatch');swatch.style.backgroundColor=item.color;
      button.append(swatch,el('span','',item.name));
      button.addEventListener('click',()=>{if(active.has(item.name))active.delete(item.name);else active.add(item.name);render();});
      toggles.set(item.name,button);legend.append(button);
    });
    root.append(controls,legend,plot,empty,details);
    root.dataset.cnRadarReady='true';
    render();
  }
  function boot(){ document.querySelectorAll('[data-cn-radar]').forEach(mount); }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot,{once:true});else boot();
})();
