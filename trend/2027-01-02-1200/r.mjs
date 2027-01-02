import {createRequire} from 'module';import {spawn} from 'child_process';import http from 'http';import fs from 'fs';
const {chromium}=createRequire('/opt/npm-tools/')('playwright');
const [,,mode,a,b,out]=process.argv;
const sv=http.createServer((q,r)=>{const p='.'+q.url.split('?')[0];fs.readFile(p,(e,d)=>{r.writeHead(e?404:200,{'content-type':p.endsWith('js')?'text/javascript':'text/html'});r.end(d||'')})}).listen(0);
const br=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-sandbox']});
const pg=await br.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>console.log('ERR',e.message));pg.on('console',m=>m.type()=='error'&&console.log(m.text()));
await pg.goto(`http://localhost:${sv.address().port}/index.html?l=${process.env.L||"cs"}`);await pg.waitForFunction('window.ready',null,{timeout:60000});
const g=async t=>Buffer.from((await pg.evaluate(t=>shot(t),t)).split(',')[1],'base64');
if(mode=='s'){let i=0;for(const t of a.split(',')){const s=Date.now();fs.writeFileSync(`${process.env.L||"cs"}_${String(i++).padStart(2,'0')}.jpg`,await g(+t));console.log(t,Date.now()-s,'ms')}}
else{const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','18','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out+'.tmp.mp4'],{stdio:['pipe','inherit','inherit']});
for(let f=+a;f<+b;f++){if(!ff.stdin.write(await g(f/30)))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();const c=await new Promise(r=>ff.on('close',r));if(!c)fs.renameSync(out+'.tmp.mp4',out);console.log('done',c)}
await br.close();sv.close();
