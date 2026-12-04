/* Company Notes: accessible, reusable qualitative radar comparison.
 * A null score means that the criterion has not been sufficiently assessed.
 * Both article charts use the same dataset, without third-party requests. */
(function () {
  'use strict';
  const series = [
    { name: 'Grok Bot', values: [5,1,4,2,2,5], color: '#2466aa' },
    { name: 'Rakazo', values: [4,5,5,3,2,2], color: '#16836b' },
    { name: 'OpenMausBot', values: [3,4,3,5,5,3], color: '#a45d16' },
    { name: 'Hermes Agent', values: [2,5,null,4,3,2], color: '#8554a3' },
    { name: 'OpenClaw', values: [2,5,null,5,3,1], color: '#c13b57' },
    { name: 'Paperclip', values: [2,5,3,3,null,2], color: '#596b86' },
    { name: 'Nightly OpenBot', values: [4,2,3,5,4,3], color: '#9748ab' },
    { name: 'LobeHub', values: [4,3,4,5,4,2], color: '#00798c' },
    { name: 'Sumus', values: [4,1,5,4,null,5], color: '#9b6b24' },
    { name: 'AstrBot', values: [3,5,null,3,null,2], color: '#536b2e' }
  ];
  const translations = {
    'zh-hant': { axes: ['容易上手','自主控制','團隊共享','本機執行彈性','工作對話控制','省維護'], title:'AI 助理平台六角比較', legend:'選擇要比較的工具', main:'主要三套', all:'全部顯示', none:'全部隱藏', partial:'部分面向未評估', missing:'未評估', details:'查看評估資料', empty:'請選擇要比較的工具', tool:'工具' },
    'zh-hans': { axes: ['容易上手','自主控制','团队共享','本地执行灵活性','工作对话控制','省维护'], title:'AI 助手平台雷达比较', legend:'选择要比较的工具', main:'主要三款', all:'全部显示', none:'全部隐藏', partial:'部分维度未评估', missing:'未评估', details:'查看评估数据', empty:'请选择要比较的工具', tool:'工具' },
    en: { axes:['Ease of use','Platform control','Team sharing','Local execution','Thread control','Low upkeep'], title:'AI assistant platform radar comparison', legend:'Choose platforms to compare', main:'Main three', all:'Show all', none:'Hide all', partial:'Some criteria unassessed', missing:'Unassessed', details:'View assessment data', empty:'Select a platform to compare', tool:'Tool' }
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
  function incomplete(item) { return item.values.some(v => v === null); }
  function mount(root) {
    if (root.dataset.cnRadarReady === 'true') return;
    const t = translations[root.dataset.cnLocale] || translations.en;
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
    const toggles = new Map();
    function render() {
      layer.replaceChildren(); tbody.replaceChildren();
      items.forEach(item => {
        const selected = active.has(item.name), button = toggles.get(item.name);
        button.setAttribute('aria-pressed',String(selected));
        if (!selected) return;
        const group = svgEl('g',{'data-cn-radar-series':item.name});
        group.append(svgEl('title',{},item.name + (incomplete(item) ? ' — ' + t.partial : '')));
        const points = item.values.map((v,i)=>v===null?null:point(i,v));
        if (!incomplete(item)) {
          group.append(svgEl('polygon',{points:points.map(coords).join(' '),fill:item.color,'fill-opacity':'.13',stroke:item.color,'stroke-width':'2.6','stroke-linejoin':'round'}));
        } else {
          points.forEach((p,i) => {
            const next = points[(i+1)%6];
            if (p && next) group.append(svgEl('line',{x1:p[0],y1:p[1],x2:next[0],y2:next[1],stroke:item.color,'stroke-width':'2.6','stroke-dasharray':'6 4'}));
          });
        }
        points.forEach((p,i) => {
          if (!p) return;
          const dot=svgEl('circle',{cx:p[0],cy:p[1],r:4,fill:item.color,stroke:'#fff','stroke-width':'1'});
          dot.append(svgEl('title',{},item.name+' · '+t.axes[i]+': '+item.values[i]+'/5'));group.append(dot);
        });
        layer.append(group);
        const row=el('tr'), name=el('th','',item.name);name.setAttribute('scope','row');row.append(name);
        item.values.forEach(value=>row.append(el('td','',value===null?t.missing:String(value)+'/5')));
        tbody.append(row);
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
      if(incomplete(item)) { button.append(el('span','cn-radar-partial','*'));button.title=t.partial; }
      button.addEventListener('click',()=>{if(active.has(item.name))active.delete(item.name);else active.add(item.name);render();});
      toggles.set(item.name,button);legend.append(button);
    });
    const partial = el('p','cn-radar-hint','* '+t.partial);
    partial.hidden = !items.some(incomplete);
    root.append(controls,legend,plot,empty,partial,details);
    root.dataset.cnRadarReady='true';
    render();
  }
  function boot(){ document.querySelectorAll('[data-cn-radar]').forEach(mount); }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot,{once:true});else boot();
})();
