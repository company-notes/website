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
    const hermes=displayed().find(n=>n.attributes['data-cn-radar-series']==='Hermes Agent');
    assert.equal(all(hermes,n=>n.tag==='polygon').length,0);
    assert.ok(all(hermes,n=>n.attributes['stroke-dasharray']==='6 4').length>0);
    assert.equal(all(hermes,n=>n.tag==='circle').length,5);
    assert.equal(all(displayed()[0],n=>n.tag==='polygon').length,1);
    actions[0].click();assert.equal(displayed().length,3);
  }
  actions.at(-1).click();assert.equal(displayed().length,0);
  buttons[1].click();assert.equal(displayed().length,1);
  assert.equal(displayed()[0].attributes['data-cn-radar-series'],'Rakazo');
  assert.equal(all(root,n=>n.tag==='tbody')[0].children.length,1);
}
vm.runInNewContext(src,{document});
for(const root of roots)assert.equal(all(root,n=>n.className==='cn-radar-legend').length,1);
console.log('Interactive radar: 3 languages, 2 chart modes, toggles, show/hide all, missing dimensions, data table, idempotency passed.');
