// Draw only from the requested frame. No accumulated play state.
(() => {
  const plan = window.episode;
  const g = document.querySelector("#film").getContext("2d", {alpha: false});
  const W = 1080, H = 1920, tau = 2 * Math.PI;
  const ink = "#101526", white = "#f1eee5", blue = "#808fff", gold = "#deb552";
  const family = '"Noto Sans SC Variable",sans-serif';
  const photos = new Map();
  const ease = x => 1 - (1 - Math.min(1, Math.max(0, x))) ** 3;
  const chance = i => (Math.sin(i * 23.465) * 4392.44 + 5000) % 1;
  const type = (size, weight = 900) => { g.font = weight + " " + size + "px " + family; };

  function at(x, y, angle, scale, draw) {
    g.save(); g.translate(x, y); g.rotate(angle); g.scale(scale, scale);
    draw(); g.restore();
  }

  function circle(x, y, r, color) {
    g.fillStyle = color; g.beginPath(); g.arc(x, y, r, 0, tau); g.fill();
  }

  function paper(w, h, color, rough = 7) {
    const edge = new Path2D();
    edge.moveTo(-w/2, -h/2);
    for (const [x, y, dx, dy] of [[-w/2,-h/2,w,0],[w/2,-h/2,0,h],[w/2,h/2,-w,0],[-w/2,h/2,0,-h]]) {
      const len = Math.abs(dx + dy);
      for (let i = 0; i < len; i += 3) {
        const f = rough * (chance(i+x) - .5 + .49 * Math.sin(i/14));
        edge.lineTo(x + (i*dx - f*dy)/len, y + (i*dy + f*dx)/len);
      }
    }
    edge.closePath();
    g.fillStyle = color; g.fill(edge);
    return edge;
  }

  function strip(text, x, y, tilt) {
    at(x, y, tilt, 1, () => {
      type(62);
      const w = Math.min(604, g.measureText(text).width + 73);
      paper(w, 102, gold);
      g.fillStyle = ink; g.textAlign = "center";
      g.fillText(text, 0, 23, w - 38);
    });
  }

  function headline(text, y, frame, color) {
    type(153);
    const chars = Array.from(text);
    const factor = Math.min(1, 925 / g.measureText(text).width);
    at(78, y, 0, factor, () => {
      g.beginPath(); g.rect(-10, -166, 970/factor, 197); g.clip();
      g.fillStyle = color; g.textAlign = "left";
      for (const [i, ch] of chars.entries()) {
        g.fillText(ch, 0, 202 * (1 - ease((frame - i*1.4)/14)));
        g.translate(g.measureText(ch).width, 0);
      }
    });
  }

  const bg = document.createElement("canvas");
  bg.width = W; bg.height = H;
  const b = bg.getContext("2d");
  b.fillStyle = "#10121e"; b.fillRect(0, 0, W, H);
  b.fillStyle = "#c6d1ff11";
  for (let x = 0; x < W; x += 40) b.fillRect(x, 0, 1, H);
  for (let y = 0; y < H; y += 40) b.fillRect(0, y, W, 1);
  const grain = document.createElement("canvas");
  grain.width = W/2; grain.height = H/2;
  const ng = grain.getContext("2d"), px = ng.createImageData(W/2, H/2);
  for (let i = 0; i < px.data.length; i += 4) {
    px.data[i] = px.data[i+1] = px.data[i+2] = 255*chance(i); px.data[i+3] = 255;
  }
  ng.putImageData(px, 0, 0);

  function record(scene, f) {
    // Highlights stay fixed relative to the light. Only label details turn.
    at(543, 1060 + 630*(1-ease(f/21)), 0, 1, () => {
      at(-44, 0, -.105, 1, () => paper(774, 716, "#45679e", 13));
      circle(296, -190, 219, "#bf5a40");
      circle(0, 0, 381, "#494859");
      const l = g.createConicGradient(-.5 + Math.sin(f/32)*.16, 0, 0);
      for (let i=0;i<4;i++) {
        l.addColorStop(i/4, "#73727a"); l.addColorStop(i/4+.065, "#1a1920");
        l.addColorStop(i/4+.14, "#08090e"); l.addColorStop(i/4+.204, "#1a1920");
      }
      circle(0, 0, 376, l);
      g.lineWidth=1.3; g.strokeStyle="#02020788";
      for (let r=145;r<376;r+=2.8) {
        g.beginPath(); g.arc(0,0,r,0,tau); g.stroke();
      }
      at(0, 0, (f/30)*2.8, 1, () => {
        circle(0,0,136,white); circle(0,0,127,gold);
        g.fillStyle=ink; g.textAlign="center"; type(47);
        g.fillText(scene.tag,0,-38,188);
        for (let j=0;j<3;j++) g.fillRect(-66,46+j*9,132,3);
        circle(0,0,16,ink);circle(0,0,9,white);
      });
      strip(scene.tag, -195, 333, -.071);
    });
  }

  function photo(scene, f) {
    const im = photos.get(scene.src);
    const k = Math.min(887/im.width,740/im.height);
    const w=im.width*k, h=im.height*k;
    at(540+880*(1-ease(f/18)),1050,-.05,1,()=>{
      at(0,0,.109,1,()=>paper(w+47,h+48,"#bf5a40",14));
      paper(w+27,h+28,white,11);
      g.save(); g.clip(paper(w,h,white));
      g.drawImage(im,-w/2,-h/2,w,h); g.restore();
      strip(scene.tag,-130,h/2,.08);
    });
  }

  function beats(scene, f) {
    // Measured cues, not a simulated waveform or a tempo estimate.
    const i = scene.beats.findLastIndex(t => t <= f);
    const first = (scene.first || 1) - 1;
    const marks = scene.accents || [];
    const extra = marks.length > 0;
    const onset = marks.findLast(t=>t<=f);
    const closest = onset === undefined ? -1 : scene.beats.reduce((k,t,j)=>
      Math.abs(t-onset) < Math.abs(scene.beats[k]-onset) ? j : k, 0);
    const pulse = i < 0 ? 0 : 1-ease((f - scene.beats[i])/12);
    at(540, 1080, 0, .85+.15*ease(f/19), () => {
      at(0,0,-.042,1,()=>paper(1130,551,"#365789",12));
      if(extra){
        g.translate(0,-62);
        type(37,720);g.fillStyle=white;g.textAlign="left";
        g.fillText("拍子",-514,-34);g.fillText("重音",-514,227);
      }
      g.beginPath(); g.moveTo(-378, -5); g.quadraticCurveTo(0,-188,378,-5);
      g.strokeStyle="#b0bcfa";g.lineWidth=4;g.stroke();
      for(let j=0;j<4;j++){
        const x=244*(j-1.5), y=-97+92*(x/378)**2;
        const a=(i>=0 && (i+first)%4===j)?pulse:0;
        circle(x,y,47+a*33,a>0?gold:"#8495ff");
        circle(x,y,21+a*9,white);
        type(78); g.textAlign="center";g.fillStyle=white;
        g.fillText(j+1,x,135);
        if(extra){
          const k=closest>=0 && (closest+first)%4===j ? 1-ease((f-onset)/12) : 0;
          circle(x,213,26+33*k,k>0?gold:"#7285a5");
          circle(x,213,13,k>0?white:ink);
        }
      }
      strip(scene.tag,0,extra?372:282,-.072);
    });
  }

  function subtitle(cue, f) {
    const k = cue.focus && f >= cue.at ? cue.text.indexOf(cue.focus) : -1;
    const chunks = k < 0 ? [cue.text] : [cue.text.slice(0,k),cue.focus,cue.text.slice(k+cue.focus.length)];
    type(58,720);
    const width = chunks.reduce((acc, s) => acc + g.measureText(s).width, 0);
    at(540,1732,0,Math.min(1,760/width),()=>{
      g.textAlign="left"; g.lineJoin="round"; g.strokeStyle="#070811"; g.lineWidth=7;
      let x=-width/2;
      chunks.forEach((s,i)=>{
        g.fillStyle=i===1?"#90a0ff":white;
        g.strokeText(s,x,0); g.fillText(s,x,0); x+=g.measureText(s).width;
      });
    });
  }

  const art = {record, photo, beats};
  let ready = false;
  function draw(time) {
    if(!ready) return;
    const f = Math.min(plan.frames-1, Math.max(0,Math.round(time*30)));
    const scene = plan.scenes.find(s=>s.start<=f && f<s.start+s.frames);
    const local = f - scene.start;
    g.drawImage(bg,0,0);
    g.save(); g.beginPath();g.rect(0,80,W,1510);g.clip();
    art[scene.art](scene,local);
    g.restore();
    headline(scene.head,364,local+2,white);
    headline(scene.accent,552,local-4,blue);
    g.globalAlpha=.048;g.drawImage(grain,0,0,W,H);g.globalAlpha=1;
    const cue = plan.captions.find(r=>r.start<=f && f<r.end);
    if(cue) subtitle(cue,f);
  }

  const clock={sec:0}, tl=gsap.timeline({paused:true});
  tl.to(clock,{sec:plan.frames/30,duration:plan.frames/30,ease:"none",onUpdate:()=>draw(clock.sec)});
  window.__timelines = window.__timelines || {};
  window.__timelines.main = tl;
  window.addEventListener("hf-seek",e=>draw(e.detail.time));
  window.__hf=window.__hf||{};
  window.__hf.buildReady=window.__hf.buildReady||{};
  window.__hf.buildReady.film=(async()=>{
    for (const scene of plan.scenes) {
      if(!Object.hasOwn(art,scene.art)) throw Error("Unknown art: "+scene.art);
      if(scene.art==="photo" && !photos.has(scene.src)){
        const im=new Image(); im.src=scene.src;photos.set(scene.src,im);
      }
    }
    const words = "拍子重音1234"+JSON.stringify(plan);
    await Promise.all([document.fonts.load("900 100px "+family,words),
      document.fonts.load("720 58px "+family,words),...[...photos.values()].map(im=>im.decode())]);
    ready=true;draw(clock.sec);
  })();
})();
