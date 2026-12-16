// Invoke from task_review.py. Resolve the browser dependency in the target project.
const fs = require('node:fs')
const path = require('node:path')
const project = require('node:module').createRequire(path.resolve('package.json'))
const [out, extra, ...urls] = process.argv.slice(2)
const defaultWidths = [320,360,375,390,414,430,768,1024,1440]

function measure() {
  const issues = []
  const boxes = {}
  const id = el => el.id ? '#' + CSS.escape(el.id) :
    el.parentElement ? id(el.parentElement) + ' > ' + el.localName + ':nth-child(' +
      (Array.from(el.parentElement.children).indexOf(el)+1) + ')' : el.localName
  const width = document.documentElement.clientWidth
  const delta = document.documentElement.scrollWidth - width
  if (delta > 2) issues.push(['page-overflow','html',delta])
  for (const el of document.querySelectorAll('body,body *')) {
    const s = getComputedStyle(el)
    const r = el.getBoundingClientRect()
    if (!r.width || !r.height || s.visibility === 'hidden' || !(el instanceof HTMLElement)) continue
    for (const axis of ['X','Y']) {
      const dim = axis === 'X' ? 'Width' : 'Height'
      const excess = el['scroll'+dim] - el['client'+dim]
      if (el['client'+dim] && excess > 2 && ['hidden','clip'].includes(s['overflow'+axis]))
        issues.push(['clipped-'+axis,id(el),excess])
    }
    if (s.display === 'block' || s.display.includes('flex') || s.display.includes('grid')) {
      if (r.width >= width * .6 && r.width <= width && r.left >= 0)
        boxes[id(el)] = [r.left,width-r.right]
    }
    const children = Array.from(el.children).filter(c => {
      const style = getComputedStyle(c)
      return !['fixed','absolute'].includes(style.position) && style.visibility !== 'hidden' && c.offsetWidth && c.offsetHeight
    })
    if (children.length < 2 || children.length > 100) continue
    const peers = children.map(c=>c.getBoundingClientRect())
    for (let i=1;i<peers.length;i++) {
      const a=peers[i-1], b=peers[i]
      const dx=Math.min(a.right,b.right)-Math.max(a.left,b.left)
      const dy=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)
      if (dx>3 && dy>3) issues.push(['overlap',id(children[i-1]),id(children[i])])
      if (children[i].tagName !== children[i-1].tagName) continue
      // Distinct roles and explicit self-alignment often indicate deliberate asymmetry.
      const current=children[i], previous=children[i-1]
      if (current.getAttribute('role') !== previous.getAttribute('role')) continue
      const cs=getComputedStyle(current), ps=getComputedStyle(previous)
      if (cs.alignSelf !== ps.alignSelf || cs.justifySelf !== ps.justifySelf) continue
      const offset = b.left-a.left
      if (dy<=0 && dx>0 && Math.abs(a.width-b.width)<3 && a.width>r.width*.55 && Math.abs(offset)>3)
        issues.push(['column-offset',id(children[i]),offset])
      if (dy>0 && dx<=0 && Math.abs(a.height-b.height)<3 && Math.abs(b.top-a.top)>3)
        issues.push(['row-offset',id(children[i]),b.top-a.top])
    }
  }
  return {issues,boxes}
}

function compareMobile(samples) {
  for (let i=1;i<samples.length-1;i++) {
    const [a,b,c]=samples.slice(i-1,i+2)
    if (c.width>767) continue
    for (const [selector,gutters] of Object.entries(b.boxes)) {
      const left=a.boxes[selector], right=c.boxes[selector]
      if (!left || !right) continue
      if (gutters.some((v,k)=>Math.abs(left[k]-right[k])<=2 && Math.abs(v-left[k])>5))
        b.issues.push(['mobile-gutter-jump',selector,left,gutters,right])
    }
  }
}

// Sample candidates for visual review without copying UI text into JSON.
function hierarchy() {
  const groups = {heading:[],control:[],number:[]}
  const counts = {heading:0,control:0,number:0}
  for (const el of document.querySelectorAll('body *')) {
    const heading = el.matches('h1,h2,h3,h4,h5,h6,[role="heading"]')
    const control = el.matches('button,a[href],[role="button"],input[type="submit"]')
    const numeric = Array.from(el.childNodes).some(n => n.nodeType===3 && /\p{Nd}/u.test(n.nodeValue))
    if (!heading && !control && !numeric) continue
    const r = el.getBoundingClientRect()
    const s = getComputedStyle(el)
    if (!r.width || !r.height || s.visibility !== 'visible' || Number(s.opacity)===0 ||
        r.right<=0 || r.left>=innerWidth || r.bottom<=0) continue
    const item = {
      tag:el.localName, x:Math.round(r.left), y:Math.round(r.top),
      firstViewport:r.top<innerHeight, size:parseFloat(s.fontSize), weight:s.fontWeight,
      color:s.color, background:s.backgroundColor
    }
    for (const [role,match] of Object.entries({heading,control,number:numeric})) {
      if (!match) continue
      counts[role]++
      const list = groups[role]
      list.push(item)
      list.sort((a,b)=>Number(b.firstViewport)-Number(a.firstViewport) || b.size-a.size || a.y-b.y)
      if (list.length>12) list.pop()
    }
  }
  return {counts,groups}
}

module.exports = {measure,compareMobile,hierarchy}

async function run() {
  const widths = [...new Set([...defaultWidths,...JSON.parse(extra)])].sort((a,b)=>a-b)
  let chromium
  try { chromium = project('playwright').chromium }
  catch { chromium = project('@playwright/test').chromium }
  const browser = await chromium.launch({executablePath:process.env.UI_CHROMIUM || undefined})
  try {
    for (const [index,url] of urls.entries()) {
      if (!['http:','https:'].includes(new URL(url).protocol)) throw Error('Expected HTTP(S) preview')
      const samples=[]
      for (const width of widths) {
        const mobile=width<768
        const page=await browser.newPage({viewport:{width,height:mobile?812:960},isMobile:mobile,hasTouch:mobile,reducedMotion:'reduce'})
        const response=await page.goto(url,{waitUntil:'load',timeout:15000})
        if (!response?.ok()) throw Error('Preview HTTP '+response?.status())
        await page.evaluate(async()=>{await document.fonts.ready})
        await page.waitForTimeout(300)
        if (!await page.locator('body *:visible').count()) throw Error('Empty preview')
        const sample=await page.evaluate(measure)
        if (mobile && await page.evaluate(()=>innerWidth)>width+2)
          sample.issues.push(['mobile-viewport','html'])
        const file=index+'-'+width+'.png'
        const evidence = index+'-'+width+'-hierarchy.json'
        const visual = await page.evaluate(hierarchy)
        fs.writeFileSync(path.join(out,evidence),JSON.stringify(visual,null,2))
        await page.screenshot({path:path.join(out,file),fullPage:true,animations:'disabled'})
        samples.push({...sample,width,file,evidence})
        await page.close()
      }
      // Isolated gutter jumps between two matching layouts, not persistent breakpoint changes.
      compareMobile(samples)
      for (const {width,file,evidence,issues} of samples)
        console.log(JSON.stringify({route:index,width,file,evidence,issues}))
    }
  } finally { await browser.close() }
}
if (require.main === module) run().catch(e=>{console.error(e.message);process.exitCode=2})
