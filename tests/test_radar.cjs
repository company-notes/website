// Exercise the actual browser widget without network or third-party dependencies.
const assert = require('node:assert/strict');
const vm = require('node:vm');
const fs = require('node:fs');
const path = require('node:path');
class Node {
  constructor(tag) { this.tag=tag;this.children=[];this.attributes={};this.dataset={};this.style={};this.events={};this.hidden=false;this.textContent=''; }
  setAttribute(k,v){this.attributes[k]=String(v);}
  append(...nodes){this.children.push(...nodes);}
  replaceChildren(...nodes){this.children=nodes;}
  addEventListener(name,fn){this.events[name]=fn;}
  click(){this.events.click();}
}
function all(node, predicate){return [node,...node.children.flatMap(n=>all(n,predicate))].filter(predicate);}
const roots = ['zh-hant','en','zh-hans'].flatMap(locale=>['main','all'].map(mode=>{const n=new Node('div');n.dataset.cnLocale=locale;n.dataset.cnRadar=mode;return n;}));
const document={readyState:'complete',createElement:t=>new Node(t),createElementNS:(_,t)=>new Node(t),querySelectorAll:()=>roots};
const src=fs.readFileSync(path.join(__dirname,'../shared/javascripts/radar.js'),'utf8');
vm.runInNewContext(src,{document});
for(const root of roots){
  const full=root.dataset.cnRadar==='all';
  const buttons=all(root,n=>n.className==='cn-radar-toggle');
  const displayed=()=>all(root,n=>Object.hasOwn(n.attributes,'data-cn-radar-series'));
  const actions=all(root,n=>n.className==='cn-radar-action');
  assert.equal(buttons.length,full?10:3);
  assert.equal(displayed().length,3);
  assert.equal(buttons[0].attributes['aria-pressed'],'true');
  buttons[0].click();assert.equal(displayed().length,2);assert.equal(buttons[0].attributes['aria-pressed'],'false');
  buttons[0].click();assert.equal(displayed().length,3);
  if(full){
    actions[1].click();assert.equal(displayed().length,10);
    for(const platform of displayed()){
      const polygon=all(platform,n=>n.tag==='polygon');
      assert.equal(polygon.length,1);
      assert.equal(polygon[0].attributes.points.split(' ').length,6);
      assert.notEqual(polygon[0].attributes.fill,'none');
      assert.equal(all(platform,n=>n.tag==='circle').length,6);
    }
    assert.equal(all(root,n=>n.className==='cn-radar-reason').length,10);
    assert.equal(all(root,n=>n.className==='cn-radar-partial').length,0);
    assert.equal(all(root,n=>n.className==='cn-radar-hint').length,0);
    const rows=all(root,n=>n.tag==='tbody')[0].children;
    for(const row of rows)assert.ok(row.children.slice(1).every(cell=>/^[1-5]\/5$/.test(cell.textContent)));
    const values=name=>rows.find(row=>row.children[0].textContent===name).children.slice(1).map(cell=>Number(cell.textContent[0]));
    const hermes=values('Hermes Agent'),maus=values('OpenMausBot');
    assert.ok(hermes[0]<maus[0] && hermes[1]>maus[1] && hermes[5]<maus[5]);
    assert.ok(all(root,n=>n.tag==='a').every(n=>n.attributes.href.startsWith('https://')));
    actions[0].click();assert.equal(displayed().length,3);
  }
  actions.at(-1).click();assert.equal(displayed().length,0);
  buttons[1].click();assert.equal(displayed().length,1);
  assert.equal(displayed()[0].attributes['data-cn-radar-series'],'Rakazo');
  assert.equal(all(root,n=>n.tag==='tbody')[0].children.length,1);
}
vm.runInNewContext(src,{document});
for(const root of roots)assert.equal(all(root,n=>n.className==='cn-radar-legend').length,1);
console.log('Interactive radar: 3 languages, 2 chart modes, toggles, show/hide all, all six scores and source rationale, data table, idempotency passed.');
