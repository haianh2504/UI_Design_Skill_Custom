const test = require('node:test')
const assert = require('node:assert/strict')
const {measure,compareMobile} = require('./responsive.cjs')

function layout(x,y) {
  global.HTMLElement = class {}
  global.CSS = {escape: String}
  global.getComputedStyle = e => e
  function box(id,left,top,width,height,children=[]) {
    return Object.assign(new HTMLElement(), {
      id,children,tagName:'DIV',display:'block',offsetWidth:width,offsetHeight:height,
      clientWidth:width,clientHeight:height,scrollWidth:width,scrollHeight:height,
      getBoundingClientRect:()=>({left,top,width,height,right:left+width,bottom:top+height})
    })
  }
  const a=box('a',0,0,300,50), b=box('b',x,y,300,50)
  const root=box('root',0,0,340,200,[a,b])
  global.document={documentElement:root,querySelectorAll:()=>[root,a,b]}
  return {root,a,b}
}
test('aligned, shifted, overlapping and clipped siblings',()=>{
  layout(0,60)
  assert.deepEqual(measure().issues,[])
  layout(8,60)
  assert.equal(measure().issues[0][0],'column-offset')
  layout(0,40)
  assert.equal(measure().issues[0][0],'overlap')
  const {root,a}=layout(0,60)
  root.scrollWidth+=10
  a.overflowY='hidden'
  a.scrollHeight+=5
  assert.deepEqual(measure().issues.map(i=>i[0]),['page-overflow','clipped-Y'])
  layout(310,7)
  assert.equal(measure().issues[0][0],'row-offset')
})
test('isolated gutter shift vs deliberate breakpoint',()=>{
  for (const last of [16,28]) {
    const samples=[375,390,414].map((width,i)=>({width,issues:[],boxes:{card:[[16,28,last][i],16]}}))
    compareMobile(samples)
    assert.equal(samples[1].issues.length,last===16?1:0)
  }
})
