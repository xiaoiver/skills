#!/usr/bin/env node
// Render a local GeoJSON map and its marker positions together. Dependencies live in the project.
const fs = require('node:fs')
const path = require('node:path')
const { createRequire } = require('node:module')
const assert = require('node:assert/strict')
const [scene, dest, ...samples] = process.argv.slice(2)
if (!scene || !dest) throw Error('node map_frames.cjs scene.json output-directory [frame ...]')
const read = name => JSON.parse(fs.readFileSync(name, 'utf8'))
const {width, height, frames, fps, camera, marks, geojson, credit, focus, layers} = read(scene)
const positive = v => Number.isInteger(v) && v > 0
assert([width,height,frames].every(positive) && Number.isFinite(fps) && fps>0, 'Invalid size or duration')
assert(typeof credit === 'string' && credit.trim(), 'Record the source credit for the compositor')
const coord = p => Array.isArray(p) && p.length === 2 && p.every(Number.isFinite)
  && Math.abs(p[0]) <= 180 && Math.abs(p[1]) <= 85.051129
assert(Object.keys(marks).length && Object.values(marks).every(coord), 'Check marker [longitude,latitude]')
assert(camera[0].frame === 0, 'Start camera at frame 0')
for (const [i,k] of camera.entries()) {
  assert(Number.isInteger(k.frame) && k.frame < frames && (!i || k.frame>camera[i-1].frame), 'Check camera frame order')
  assert(coord(k.center) && Number.isFinite(k.zoom) && k.zoom>=0 && k.zoom<=22, 'Check camera center and zoom')
  k.offset ??= [0,0]
  assert(Array.isArray(k.offset) && k.offset.length===2 && k.offset.every(Number.isFinite)
    && 2*Math.abs(k.offset[0])<width && 2*Math.abs(k.offset[1])<height, 'Camera offset outside viewport')
}
const sequence = samples.length ? samples.map(Number) : Array.from({length:frames}, (_,i)=>i)
assert(sequence.every(i=>Number.isInteger(i) && i>=0 && i<frames), 'Frame outside shot')
const geo = read(path.resolve(path.dirname(scene),geojson))
assert(geo.type==='FeatureCollection' && geo.features.length, 'Empty GeoJSON')
if (layers === undefined) {
  const kinds = new Set(['region','city','area','park','minor','major','cross','target'])
  assert(geo.features.every(f=>kinds.has(f.properties?.kind)), 'Set properties.kind or provide custom layers')
}
const project = createRequire(path.resolve('package.json'))
const {chromium} = project('playwright-core')
const dist = path.dirname(project.resolve('maplibre-gl'))
function pose(frame) {
  const a = camera.findLast(k=>k.frame<=frame)
  const b = camera.find(k=>k.frame>frame) || a
  const u = a===b ? 0 : (1-Math.cos(Math.PI*(frame-a.frame)/(b.frame-a.frame)))/2
  const mix = (x,y)=>x+(y-x)*u
  const pair = name=>a[name].map((v,j)=>mix(v,b[name][j]))
  const [x,y] = pair('offset')
  return {center:pair('center'), zoom:mix(a.zoom,b.zoom),padding:{
    left:Math.max(2*x,0), right:Math.max(-2*x,0), top:Math.max(2*y,0), bottom:Math.max(-2*y,0)
  }}
}
async function render() {
  const browser = await chromium.launch({executablePath:process.env.CHROME_PATH || undefined})
  try {
    const page = await browser.newPage({viewport:{width,height},deviceScaleFactor:1})
    const origin = 'http://localhost/'
    await page.route('**/*', route => route.request().url()===origin
      ? route.fulfill({contentType:'text/html',body:'<!doctype html><style>body{margin:0}#map{width:100vw;height:100vh}</style><div id="map"></div>'})
      : route.abort())
    await page.goto(origin)
    await page.addStyleTag({path:path.join(dist,'maplibre-gl.css')})
    await page.addScriptTag({path:path.join(dist,'maplibre-gl.js')})
    await page.evaluate(async ({geo,marks,focus,layers,initial})=>{
      const ramp = (...values)=>['interpolate',['linear'],['zoom'],...values]
      const style = [{id:'sea',type:'background',paint:{'background-color':'#284974'}}]
      function add(kind,type,paint) {
        style.push({id:kind+'-'+type,source:'local',type,filter:['==',['get','kind'],kind],paint})
      }
      add('region','fill',{'fill-color':'#8196b0'})
      add('city','fill',{'fill-color':['match',['get','name'],focus||'','#f0cc7c','#ccd6e1']})
      add('city','line',{'line-color':'#324563','line-width':1.6})
      add('area','fill',{'fill-color':'#f7b53e','fill-opacity':ramp(11,0,12.4,1,15.4,0)})
      add('park','fill',{'fill-color':'#6d9073','fill-opacity':ramp(10.6,0,11.6,1)})
      for (const [kind,size,color] of [['minor',1,'#fff1d2'],['major',1.5,'#fff1d2'],
        ['cross',1.25,'#ffffff'],['target',1.6,'#bd4531']]) {
        add(kind,'line',{'line-width':ramp(12,.2,14,1.6*size,15,4*size,16,11*size),
          'line-color':color,'line-opacity':ramp(12,0,13,.42,14,1)})
      }
      const map = new maplibregl.Map({container:'map',interactive:false,attributionControl:false,
        fadeDuration:0,canvasContextAttributes:{preserveDrawingBuffer:true,antialias:true},
        style:{version:8,sources:{local:{type:'geojson',data:geo,maxzoom:18,tolerance:.13}},
          layers:layers||style,transition:{duration:0,delay:0}}, ...initial})
      const errors=[]
      map.on('error',e=>errors.push(e.error?.message || 'MapLibre error'))
      const idle = ()=>new Promise((resolve,reject)=>{
        const timer=setTimeout(()=>reject(Error(errors.join(', ')||'Map did not become idle')),20000)
        map.once('idle',()=>{clearTimeout(timer); errors.length ? reject(Error(errors.join(', '))) : resolve()})
      })
      await idle()
      window.capture=async pose=>{
        const ready=idle()
        map.jumpTo(pose)
        map.triggerRepaint()
        await ready
        const points=Object.fromEntries(Object.entries(marks).map(([id,p])=>{
          const {x,y}=map.project(p)
          if (!Number.isFinite(x+y)) throw Error('Invalid projected point '+id)
          return [id,[x,y]]
        }))
        return {points,png:map.getCanvas().toDataURL('image/png').split(',')[1]}
      }
    },{geo,marks,focus,layers,initial:pose(0)})
    fs.mkdirSync(dest,{recursive:true})
    const index={width,height,fps,frames,credit,byFrame:{}}, cache=new Map()
    for (const i of sequence) {
      const p=pose(i), id=JSON.stringify(p)
      if (!cache.has(id)) {
        const {points,png}=await page.evaluate(c=>window.capture(c),p)
        const file=i+'.png'
        fs.writeFileSync(path.join(dest,file),Buffer.from(png,'base64'))
        cache.set(id,{file,points})
      }
      index.byFrame[i]=cache.get(id)
    }
    const name=samples.length?'sample.json':'camera.json'
    fs.writeFileSync(path.join(dest,name),JSON.stringify(index))
    console.log(name,sequence.length,'frames,',cache.size,'unique images')
  } finally { await browser.close() }
}
render().catch(err=>{console.error(err);process.exitCode=1})
