import p from '/home/claude/v3d/node_modules/puppeteer-core/lib/puppeteer/puppeteer-core.js';import http from 'http';import fs from 'fs';import path from 'path';
const [,,lista,puerto='8123',w='810',h='1440']=process.argv;const root=process.env.RAIZ||process.cwd();
const mt={'.js':'text/javascript','.mjs':'text/javascript','.html':'text/html','.png':'image/png','.ttf':'font/ttf'};
const srv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end();return}r.writeHead(200,{'content-type':mt[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(+puerto);
const J=JSON.parse(fs.readFileSync(lista));const b=await p.launch({executablePath:'/usr/bin/google-chrome',headless:true,protocolTimeout:600000,args:['--no-sandbox','--ignore-gpu-blocklist','--use-angle=swiftshader','--enable-unsafe-swiftshader','--hide-scrollbars']});
const g=await b.newPage();g.on('console',m=>{const s=m.text();if(!/GPU stall|deprecat/i.test(s))console.log('[js]',s.slice(0,600))});g.on('pageerror',e=>console.log('[err]',String(e).slice(0,600)));
await g.goto(`http://localhost:${puerto}/${process.env.PAG||"index.html"}?w=${w}&h=${h}`);await g.waitForFunction('window.listo===true',{timeout:120000});let t0=Date.now(),n=0;console.log('listo');
for(const [out,esc,t,d,o] of J){if(fs.existsSync(out)&&!process.env.FORZAR)continue;const s=await g.evaluate((e,t,d,o)=>{window.dibuja(e,t,d,o);return document.querySelector('canvas').toDataURL('image/jpeg',.96)},esc,t,d,o);fs.writeFileSync(out,Buffer.from(s.split(',')[1],'base64'));if(++n%20==0||n<3)console.log(n,J.length,((Date.now()-t0)/n/1000).toFixed(2)+' s/cuadro')}
await b.close();srv.close();console.log('LISTO',n);
