const test = require('node:test')
const assert = require('node:assert/strict')
const {measure,compareMobile} = require('./responsive.cjs')

function layout(x,y) {
  global.HTMLElement = class {}
  global.CSS = {escape: String}
  global.getComputedStyle = e => e
  function box(id,left,top,width,height,children=[]) {
    return Object.assign(new HTMLElement(), {
      id,children,getAttribute:()=>null,tagName:'DIV',display:'block',offsetWidth:width,offsetHeight:height,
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

test('hierarchy samples rank visible candidates, preserve zero and omit text',()=>{
  const {hierarchy}=require('./responsive.cjs')
  global.innerWidth=390
  global.innerHeight=812
  global.getComputedStyle=e=>e
  const item=(value,y,size,tag='span',opacity='1')=>({
    childNodes:[{nodeType:3,nodeValue:value}],localName:tag,
    matches:selector=>selector.split(',').includes(tag),
    getBoundingClientRect:()=>({width:100,height:20,left:10,right:110,top:y,bottom:y+20}),
    fontSize:size+'px',visibility:'visible',opacity
  })
  global.document={querySelectorAll:()=>[
    item('Private 99123',900,54),item('0%',100,24),item('hidden 2',40,48,'span','0'),
    item('Title',10,32,'h1'),item('Continue',140,16,'button'),item('−٣',60,18)
  ]}
  const data=hierarchy()
  assert.deepEqual(data.counts,{number:3,heading:1,control:1})
  assert.deepEqual(data.groups.number.map(n=>n.size),[24,18,54])
  assert.ok(!JSON.stringify(data).includes('99123'))
})

test('different alignment contracts do not imply a shifted peer',()=>{
  const {b}=layout(8,60)
  b.alignSelf='end'
  assert.deepEqual(measure().issues,[])
  const pair=layout(8,60)
  pair.a.getAttribute=()=>'status'
  assert.deepEqual(measure().issues,[])
})
