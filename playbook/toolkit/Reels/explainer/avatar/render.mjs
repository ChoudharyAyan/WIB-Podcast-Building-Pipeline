// node render.mjs frames.json outdir w h [from] [to]
import fs from 'fs';import {createRequire} from 'module';import os from 'os';
const H=os.homedir();const N=H+'/.npm/_npx/';const nd=fs.readdirSync(N).find(d=>fs.existsSync(N+d+'/node_modules/puppeteer-core'));if(!nd)throw 'run any npx --yes hyperframes@0.10.9 command first';const pp=createRequire(N+nd+'/node_modules/')('puppeteer-core');
const [,,fj,out,w,h,a,b]=process.argv;const F=JSON.parse(fs.readFileSync(fj));fs.mkdirSync(out,{recursive:true});
const br=await pp.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',args:['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--no-sandbox'],protocolTimeout:600000});
const p=await br.newPage();await p.goto('file://'+process.cwd()+'/r.html');console.log(await p.evaluate((s,w,h)=>{try{return init(s,w,h)}catch(e){return 'ERR '+e}},fs.readFileSync('hero.frag','utf8'),+w,+h));
const t0=Date.now();let n=0;for(let i=+(a||0);i<Math.min(F.length,+(b||1e9));i++){const f=`${out}/${String(i).padStart(4,'0')}.png`;if(a!==undefined&&fs.existsSync(f))continue;const d=await p.evaluate(f=>draw(f),F[i]);fs.writeFileSync(f,Buffer.from(d.split(',')[1],'base64'));n++;if(n%50==0)console.log(i,((Date.now()-t0)/n/1000).toFixed(2)+'s/frame')}
console.log('done',n,((Date.now()-t0)/Math.max(n,1)/1000).toFixed(2)+'s/frame');await br.close();
