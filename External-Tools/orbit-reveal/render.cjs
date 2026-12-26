const fs=require('node:fs'),path=require('node:path'),http=require('node:http'),{spawn,spawnSync}=require('node:child_process'),{randomUUID}=require('node:crypto');
const root=path.join(__dirname,'assets'), out=path.resolve(process.argv[2]||'demo.mp4');
const cfg=JSON.parse(fs.readFileSync(process.argv[3]||path.join(__dirname,'demo.json'),'utf8').replace(/^\uFEFF/,''));
const subject=process.argv[4]?path.resolve(process.argv[4]):path.join(root,'subject.png');
if(!fs.existsSync(subject)||!subject.toLowerCase().endsWith('.png'))throw Error('Supply a local transparent PNG');
for(const [key,limits] of Object.entries({lead:[8,8,10],detail:[16,14,6,8],answer:[14,14],quote:[22,22,22,22,22,22],upper:[25],lower:[19],credit:[32]})){
 const items=limits.length===1?[cfg[key]]:cfg[key];
 if(!Array.isArray(items)||items.length!==limits.length||items.some((v,i)=>typeof v!=='string'||!v.trim()||v.length>limits[i]))throw Error('Check '+key+' in JSON');
}
if(fs.existsSync(out))throw Error('Choose an unused output filename');
const chrome=[process.env.CHROME_PATH,...['ProgramFiles','ProgramFiles(x86)','LOCALAPPDATA'].flatMap(k=>['Google/Chrome/Application/chrome.exe','Microsoft/Edge/Application/msedge.exe'].map(s=>path.join(process.env[k]||'',s))),'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','/usr/bin/google-chrome','/usr/bin/chromium'].find(p=>p&&fs.existsSync(p));
if(!chrome||spawnSync('ffmpeg',['-version']).status!==0)throw Error('Need Chrome (or CHROME_PATH) and FFmpeg on PATH');
const token='/'+randomUUID()+'/', profile=fs.mkdtempSync(path.join(require('os').tmpdir(),'orbit-'));
let browser,enc,timer,n=0;
function finish(code,msg){clearTimeout(timer);browser?.kill();if(code)enc?.kill();server.close();server.closeAllConnections();if(msg)console.error(msg);process.exitCode=code;}
function watch(){clearTimeout(timer);timer=setTimeout(()=>finish(1,'Browser timed out. Check WebGL and Chrome.'),120000)}
const server=http.createServer(async(req,res)=>{
 if(!req.url.startsWith(token))return res.writeHead(404).end();
 const file=req.url.slice(token.length);
 if(req.method==='POST'){
  const chunks=[];for await(const c of req)chunks.push(c);
  const data=Buffer.concat(chunks);
  if(file==='error'){res.end();return finish(1,data.toString())}
  if(file!==String(n)||n>=240)return res.writeHead(400).end();
  watch();enc.stdin.write(data,()=>{n++;res.end();if(n%100===0)console.log(n,'/ 240');if(n===240)enc.stdin.end()});return;
 }
 if(file==='subject.png'){res.setHeader('Content-Type','image/png');return res.end(fs.readFileSync(subject))}
 if(file==='config.json')return res.end(JSON.stringify(cfg));
 if(!/^[a-zA-Z0-9_./-]+$/.test(file)||file.includes('..')||!fs.existsSync(path.join(root,file)))return res.writeHead(404).end();
 res.setHeader('Content-Type',({js:'text/javascript',html:'text/html',webp:'image/webp',jpg:'image/jpeg',ttf:'font/ttf',json:'application/json'})[file.split('.').pop()]||'application/octet-stream');
 fs.createReadStream(path.join(root,file)).on('error',()=>res.destroy()).pipe(res);
});
server.listen(0,'127.0.0.1',()=>{
 watch();
 enc=spawn('ffmpeg',['-n','-loglevel','error','-f','image2pipe','-framerate','30','-vcodec','mjpeg','-i','pipe:0','-i',path.join(root,'sound.m4a'),'-c:v','libx264','-threads','4','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',out],{stdio:['pipe','ignore','inherit']});
 enc.stdin.on('error',e=>finish(1,e.message));
 enc.on('exit',c=>finish(c===0&&n===240?0:1,c===0&&n===240?out:'Encoding failed'));
 browser=spawn(chrome,['--headless','--disable-accelerated-2d-canvas','--no-first-run','--disable-background-networking','--disable-crash-reporter','--enable-unsafe-swiftshader','--use-angle=swiftshader','--ignore-gpu-blocklist','--user-data-dir='+profile,'http://127.0.0.1:'+server.address().port+token+'index.html'],{stdio:['ignore','ignore','inherit']});
 browser.on('error',e=>finish(1,e.message));
 browser.on('exit',()=>{if(n<240)finish(1,'Chrome closed early')});
});

