// Mundo 3D de la Fábrica (31-dic-2026). Técnicas: cielo HDR procedural, olas de Gerstner, reflejo planar, mallas esculpidas,
// mapas de normales, sombras suaves, simulación de tela, partículas, dispersión interna, niebla con luz, resplandor y mapeo tonal.
import * as T from 'three';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
import {TTFLoader} from 'three/addons/loaders/TTFLoader.js';
import {Font} from 'three/addons/loaders/FontLoader.js';
import {TextGeometry} from 'three/addons/geometries/TextGeometry.js';
const q=new URLSearchParams(location.search),W=+(q.get('w')||810),H=+(q.get('h')||1440);
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H);document.body.appendChild(R.domElement);
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k,ss=k=>{k=cl(k);return k*k*(3-2*k)},eo=k=>1-Math.pow(1-cl(k),3);
let sd=7;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
const GL=`
float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;mat2 m=mat2(1.6,1.2,-1.2,1.6);for(int i=0;i<5;i++){s+=a*n2(p);p=m*p;a*=.5;}return s;}`;
// ruido 3D en CPU para esculpir
const HN=(x,y,z)=>{let n=Math.sin(x*127.1+y*311.7+z*74.7)*43758.5453;return n-Math.floor(n)};
const N3=(x,y,z)=>{const X=Math.floor(x),Y=Math.floor(y),Z=Math.floor(z);let a=x-X,b=y-Y,c=z-Z;a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c);const L=mix;return L(L(L(HN(X,Y,Z),HN(X+1,Y,Z),a),L(HN(X,Y+1,Z),HN(X+1,Y+1,Z),a),b),L(L(HN(X,Y,Z+1),HN(X+1,Y,Z+1),a),L(HN(X,Y+1,Z+1),HN(X+1,Y+1,Z+1),a),b),c)};
const FB=(x,y,z,o=5)=>{let a=.5,s=0;for(let i=0;i<o;i++){s+=a*N3(x,y,z);x=x*2.03+11;y=y*2.03+5;z=z*2.03+3;a*=.5}return s};
const RG=(x,y,z,o=5)=>{let a=.5,s=0;for(let i=0;i<o;i++){s+=a*(1-Math.abs(N3(x,y,z)*2-1));x=x*2.1+7;y=y*2.1+3;z=z*2.1+9;a*=.5}return s};
const TL=new T.TextureLoader(),tx=(n,srgb)=>new Promise(r=>TL.load('/img/'+n+'.png',t=>{if(srgb)t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;r(t)}));
const [thA,thN,maA,maN]=await Promise.all([tx('thor',1),tx('thor_n'),tx('mart',1),tx('mart_n')]);
const tU={t:{value:0}};
// figura = FOTO REAL sin deformar: mira siempre a la cámara, bordes suaves, y solo se le ajusta la luz (tinte, lado iluminado y contraluz)
function figura(A,N,alto,capa){
  const w=alto*A.image.width/A.image.height,g=new T.PlaneGeometry(w,alto,90,110),p=g.attributes.position,cp=new Float32Array(p.count);
  if(capa)for(let i=0;i<p.count;i++){const u=g.attributes.uv.getX(i),v=g.attributes.uv.getY(i);cp[i]=ss((.50-v)*2.6)*ss((.36-u)*5)}
  g.setAttribute('cp',new T.BufferAttribute(cp,1));g.translate(0,alto/2-alto*24/A.image.height,0);
  const U={map:{value:A},nm:{value:N},t:tU.t,luz:{value:new T.Vector3(-1,.4,0)},ti:{value:new T.Vector3(1,1,1)},so:{value:.6},bo:{value:new T.Vector3(0,0,0)},ex:{value:1},fc:{value:new T.Color(0,0,0)},fd:{value:0}};
  const vs='attribute float cp;uniform float t;varying vec2 v;varying float dz;void main(){v=uv;vec3 p=position;p.x-=cp*(.05+.055*sin(position.y*2.4-t*3.2)+.02*sin(position.y*6.-t*5.));p.y+=cp*.03*sin(position.x*4.+t*3.);vec4 m=modelViewMatrix*vec4(p,1.);dz=-m.z;gl_Position=projectionMatrix*m;}';
  const m=new T.ShaderMaterial({uniforms:U,vertexShader:vs,transparent:true,side:T.DoubleSide,fragmentShader:`uniform sampler2D map,nm;uniform vec3 luz,ti,bo,fc;uniform float so,ex,fd;varying vec2 v;varying float dz;void main(){vec4 c=texture2D(map,v);if(c.a<.02)discard;vec3 q=texture2D(nm,v).xyz;vec2 n=q.xy*2.-1.;float l=dot(n,normalize(luz.xy));
   vec3 o=c.rgb*ti*mix(so,1.,smoothstep(-.75,.35,l))*ex;o+=bo*pow(clamp(l,0.,1.),2.)*(.25+c.rgb*1.6);o=mix(o,fc,1.-exp(-dz*dz*fd));gl_FragColor=vec4(o,c.a);}`});
  const M=new T.Mesh(g,m);M.castShadow=true;M.U=U;M.renderOrder=5;M.customDepthMaterial=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,map:A,alphaTest:.5,side:T.DoubleSide});M.mira=()=>{M.rotation.y=Math.atan2(cam.position.x-M.position.x,cam.position.z-M.position.z)};return M}
// ---------------------------------------------------------------- MUNDO 1: mar con tormenta
const SK=GL+`uniform float t,flash;uniform vec3 fd,sd;
vec3 cielo(vec3 d){float y=max(d.y,.0);vec2 p=d.xz/(y+.16);float a=fbm(p*.75+vec2(t*.035,t*.02)),b=fbm(p*1.9+a*2.2-vec2(t*.05,0.));float c=smoothstep(.25,.95,a*.55+b*.6);
 vec3 lo=vec3(.012,.022,.034),hi=vec3(.10,.145,.17);vec3 col=mix(lo,hi,c)*(.35+.9*b);float s=max(dot(d,sd),0.);
 col+=vec3(.55,.50,.38)*pow(s,7.)*.55*(.4+c)+vec3(1.,.86,.6)*pow(s,60.)*.9*(1.-c*.7);col=mix(vec3(.17,.23,.25)*(.6+.8*pow(s,3.)),col,smoothstep(-.02,.30,d.y));
 float f=max(dot(d,fd),0.);col+=flash*vec3(.45,.62,1.)*(pow(f,9.)*.42*(.2+b*1.6)+.04*b);return col;}`;
const sU={t:tU.t,flash:{value:0},fd:{value:new T.Vector3(.1,.35,-1).normalize()},sd:{value:new T.Vector3(.35,.10,-1).normalize()}};
const mar=new T.Scene();{const m=new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:sU,vertexShader:'varying vec3 d;void main(){d=position;vec4 p=projectionMatrix*mat4(mat3(modelViewMatrix))*vec4(position,1.);gl_Position=p.xyww;}',fragmentShader:SK+'varying vec3 d;void main(){gl_FragColor=vec4(cielo(normalize(d)),1.);}'});const s=new T.Mesh(new T.SphereGeometry(10,48,32),m);s.frustumCulled=false;s.renderOrder=-10;mar.add(s)}
const FC=new T.Color(.085,.115,.125);mar.fog=new T.FogExp2(FC,.017);
// roca esculpida
function roca(r,s,sx,sy,sz,det=90){const g=new T.IcosahedronGeometry(1,det),p=g.attributes.position,co=new Float32Array(p.count*3);
 for(let i=0;i<p.count;i++){let x=p.getX(i),y=p.getY(i),z=p.getZ(i);let k=.62+.55*RG(x*1.3+s,y*1.3,z*1.3)+.16*RG(x*4+s,y*5,z*4)+.05*FB(x*16,y*18+s,z*16,3);let Y=y*k;if(Y>.55)Y=.55+(Y-.55)*.22;p.setXYZ(i,x*k*r*sx,Y*r*sy,z*k*r*sz);const w=.5+.5*FB(x*7,y*7,z*7+s,3),h=cl((Y+.05)*2.4);const c=.035+.075*w*h;co.set([c*1.02,c,c*.96],i*3)}
 g.setAttribute('color',new T.BufferAttribute(co,3));g.deleteAttribute('uv');g.computeVertexNormals();
 // icosaedro sin índice: suavizar normales por posición
 const mp=new Map(),n=g.attributes.normal;for(let i=0;i<p.count;i++){const k=(p.getX(i)*500|0)+','+(p.getY(i)*500|0)+','+(p.getZ(i)*500|0);let a=mp.get(k);if(!a)mp.set(k,a=[0,0,0,[]]);a[0]+=n.getX(i);a[1]+=n.getY(i);a[2]+=n.getZ(i);a[3].push(i)}for(const a of mp.values()){const l=Math.hypot(a[0],a[1],a[2])||1;for(const i of a[3])n.setXYZ(i,a[0]/l,a[1]/l,a[2]/l)}
 const m=new T.Mesh(g,new T.MeshPhysicalMaterial({vertexColors:true,roughness:.42,metalness:.02,clearcoat:.7,clearcoatRoughness:.28}));m.castShadow=m.receiveShadow=true;return m}
const r0=roca(3.2,3.1,1.25,.95,1.);r0.position.set(0,.1,0);mar.add(r0);
[[-9,-1.4,-13,4,1.6],[11,-1.2,-20,5,1.9],[-19,-1,-34,8,2.2],[7,-1.6,-5,2,.9],[-5.2,-1.2,-3.5,1.5,.8],[24,-1,-46,10,2.4]].forEach((a,i)=>{const m=roca(a[3],i*5.3+1,1,a[4],1,38);m.position.set(a[0],a[1],a[2]);mar.add(m)});
const thor=figura(thA,thN,3.6,true);thor.position.set(-.1,1.72,.55);mar.add(thor);
const amb=new T.HemisphereLight(0x7f9db0,0x0a1214,.75);mar.add(amb);
const key=new T.DirectionalLight(0xffdfb0,1.5);key.position.set(6,5,-7);mar.add(key);
const fr=new T.DirectionalLight(0xa8c4e0,1.15);fr.position.set(-5,6,9);fr.castShadow=true;fr.shadow.mapSize.set(2048,2048);Object.assign(fr.shadow.camera,{left:-7,right:7,top:8,bottom:-5,near:1,far:30});fr.shadow.bias=-.0008;fr.shadow.normalBias=.03;fr.shadow.radius=5;mar.add(fr);
const ray=new T.PointLight(0x9cc4ff,0,60,1.4);mar.add(ray);
// rayos
const punta=new T.Vector3();function rayo(a,b,ancho,des,prof=0,out=[]){const P=[a.clone(),b.clone()];let d=a.distanceTo(b)*des;for(let k=0;k<7;k++){for(let i=P.length-1;i>0;i--){const m=P[i].clone().add(P[i-1]).multiplyScalar(.5);m.x+=(rnd()-.5)*d;m.y+=(rnd()-.5)*d*.5;m.z+=(rnd()-.5)*d*.5;P.splice(i,0,m)}d*=.52}
 out.push([P,ancho]);if(prof<2)for(let i=8;i<P.length-8;i+=prof?30:13)if(rnd()<.55){const e=P[i].clone().add(new T.Vector3((rnd()-.5)*5,-rnd()*4,(rnd()-.5)*2).multiplyScalar(prof?.35:.8));rayo(P[i],e,ancho*.45,des,prof+1,out)}return out}
const rG=new T.Group();mar.add(rG);const rM=new T.MeshBasicMaterial({color:new T.Color(5,7.5,14),side:T.DoubleSide,transparent:true,blending:T.AdditiveBlending,depthWrite:false,fog:false});
function pintaRayos(cam,lista,k){rG.clear();if(k<=.01)return;const v=[];for(const [P,w] of lista)for(let i=1;i<P.length;i++){const a=P[i-1],b=P[i],n=b.clone().sub(a).cross(a.clone().sub(cam.position)).normalize().multiplyScalar(w*(1-.6*i/P.length));v.push(...[a.x-n.x,a.y-n.y,a.z-n.z,a.x+n.x,a.y+n.y,a.z+n.z,b.x+n.x,b.y+n.y,b.z+n.z,a.x-n.x,a.y-n.y,a.z-n.z,b.x+n.x,b.y+n.y,b.z+n.z,b.x-n.x,b.y-n.y,b.z-n.z])}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));const m=new T.Mesh(g,rM);rM.opacity=k;m.frustumCulled=false;rG.add(m)}
// mar: Gerstner + reflejo planar + espuma + dispersión interna
const rRT=new T.WebGLRenderTarget(W/2,H/2,{type:T.HalfFloatType}),rCam=new T.PerspectiveCamera(),tMat=new T.Matrix4();
const oU={...sU,rt:{value:rRT.texture},tm:{value:tMat},cam:{value:new T.Vector3()},fc:{value:FC},amp:{value:1},rl:{value:new T.Vector3()},rk:{value:0}};
const oG=(()=>{const N=300,Mm=420,v=[],ix=[];for(let i=0;i<=N;i++){const r=.4*Math.pow(520/.4,i/N);for(let j=0;j<Mm;j++){const a=j/Mm*6.28318;v.push(Math.cos(a)*r,0,Math.sin(a)*r)}}for(let i=0;i<N;i++)for(let j=0;j<Mm;j++){const a=i*Mm+j,b=i*Mm+(j+1)%Mm;ix.push(a,b,a+Mm,b,b+Mm,a+Mm)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setIndex(ix);return g})();
const oM=new T.ShaderMaterial({uniforms:oU,side:T.DoubleSide,vertexShader:`uniform float t,amp;uniform mat4 tm;uniform vec3 cam;varying vec3 wp,nn;varying vec4 rp;varying float cr;
 void g(vec2 d,float L,float s,float A,vec2 x,inout vec3 p,inout vec3 tx,inout vec3 tz,inout float j){d=normalize(d);float k=6.28318/L,c=sqrt(9.8/k),f=k*(dot(d,x)-c*t*.75);float a=A*amp,q=s;float S=sin(f),C=cos(f);p+=vec3(d.x*q*a*C,a*S,d.y*q*a*C);tx+=vec3(-d.x*d.x*q*a*k*S,d.x*a*k*C,-d.x*d.y*q*a*k*S);tz+=vec3(-d.x*d.y*q*a*k*S,d.y*a*k*C,-d.y*d.y*q*a*k*S);j+=q*a*k*S;}
 void main(){vec2 x=position.xz+cam.xz;vec3 p=vec3(x.x,0.,x.y),a=vec3(1,0,0),b=vec3(0,0,1);float j=0.;float fa=1.-smoothstep(60.,260.,length(position.xz));
 g(vec2(.6,1.),21.,.9,.78*fa,x,p,a,b,j);g(vec2(-.4,1.),13.,.9,.46*fa,x,p,a,b,j);g(vec2(1.,.45),8.3,.95,.26*fa,x,p,a,b,j);g(vec2(-.9,.7),5.1,.95,.15*fa,x,p,a,b,j);g(vec2(.2,1.),3.1,.9,.085*fa,x,p,a,b,j);g(vec2(1.,-.3),1.9,.8,.045*fa,x,p,a,b,j);
 nn=normalize(cross(b,a));wp=p;cr=j;rp=tm*vec4(p.x,0.,p.z,1.);gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
 fragmentShader:SK+`uniform sampler2D rt;uniform vec3 cam,fc,rl;uniform float rk;varying vec3 wp,nn;varying vec4 rp;varying float cr;
 void main(){vec3 V=normalize(cam-wp);float D=length(cam-wp);vec2 u=wp.xz;float e=.06;float lod=exp(-D*.035);
 #define ALT(p) (fbm((p)*1.6+vec2(t*.55,t*.3))*.5+fbm((p)*4.3-vec2(t*.8,-t*.5))*.2)
 float h0=ALT(u),hx=ALT(u+vec2(e,0.)),hz=ALT(u+vec2(0.,e));vec3 n=normalize(nn+vec3(-(hx-h0)/e,0.,-(hz-h0)/e)*.34*lod);if(dot(n,V)<0.)n=reflect(n,V);
 float F=.02+.98*pow(1.-max(dot(n,V),0.),5.);F=min(F,.9);vec3 rd=reflect(-V,n);rd.y=abs(rd.y);vec3 sky=cielo(rd);
 vec2 ru=rp.xy/rp.w+n.xz*vec2(.07,.10);vec4 pr=texture2D(rt,ru);float dentro=step(0.,ru.x)*step(ru.x,1.)*step(0.,ru.y)*step(ru.y,1.);vec3 rf=mix(sky,pr.rgb,pr.a*dentro);
 float cresta=smoothstep(.1,1.6,wp.y);float at=pow(max(dot(-V,normalize(sd+vec3(0.,.25,0.))),0.),3.);
 vec3 agua=mix(vec3(.002,.012,.016),vec3(.012,.055,.058),cresta)+vec3(.03,.21,.18)*cresta*(at*1.6+.10)+vec3(.02,.09,.12)*flash*.5*(.4+cresta);
 vec3 Ls=normalize(sd+vec3(0.,.12,0.)),Hh=normalize(Ls+V);vec3 c=mix(agua,rf,F)+vec3(1.,.82,.55)*pow(max(dot(n,Hh),0.),260.)*1.3;
 vec3 rL=rl-wp;float rd2=length(rL);vec3 rH=normalize(rL/rd2+V);c+=rk*vec3(.5,.7,1.)*(pow(max(dot(n,rH),0.),120.)*3.+.06*max(dot(n,rL/rd2),0.))/(1.+rd2*rd2*.02);
 float rr=length(wp.xz*vec2(.8,1.))-4.1;float orilla=exp(-abs(rr)*1.1)*(.6+.4*sin(rr*3.+t*2.));
 float es=smoothstep(.42,.95,cr*1.05+fbm(u*2.4+t*.15)*.62-.16+orilla*.75)*smoothstep(.32,.66,fbm(u*5.5-t*.22)+.10*cr+orilla*.2);
 c=mix(c,(vec3(.30,.35,.36)+vec3(.35,.28,.18)*at+flash*vec3(.12,.17,.26)),es*.85);
 float fg=1.-exp(-D*D*.017*.017*1.2);c=mix(c,fc*(1.+1.6*pow(max(dot(-V,sd),0.),4.))+flash*vec3(.02,.03,.05),fg);gl_FragColor=vec4(c,1.);}`});
const agua=new T.Mesh(oG,oM);agua.frustumCulled=false;mar.add(agua);
// lluvia y salpicaduras
const lG=new T.BufferGeometry(),NL=2600,lS=[];for(let i=0;i<NL;i++)lS.push([rnd(),rnd(),rnd(),.7+rnd()*.6]);const lM=new T.LineBasicMaterial({color:0x9fb6c4,transparent:true,opacity:.22,blending:T.AdditiveBlending,depthWrite:false});const llu=new T.LineSegments(lG,lM);llu.frustumCulled=false;mar.add(llu);
const pt=(n,size,op,tex)=>{const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(new Float32Array(n*3),3));g.setAttribute('color',new T.BufferAttribute(new Float32Array(n*4),4));const m=new T.Points(g,new T.PointsMaterial({size,map:tex,vertexColors:true,transparent:true,opacity:op,depthWrite:false}));m.frustumCulled=false;return m};
const sof=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),g=x.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.4,'rgba(255,255,255,.45)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,64,64);return new T.CanvasTexture(c)})();
const spN=1500,sp=pt(spN,.085,.9,sof),brN=130,br=pt(brN,1.5,.075,sof);mar.add(sp,br);const spS=[];for(let i=0;i<spN;i++)spS.push([rnd(),rnd(),rnd(),rnd(),rnd()]);
function salpica(t){for(const [m,n,k] of [[sp,spN,1],[br,brN,.55]]){const p=m.geometry.attributes.position,c=m.geometry.attributes.color;for(let i=0;i<n;i++){const [a,b,d,e,f]=spS[i],T0=1.5+b*.7,g=Math.floor((t+T0*a)/T0+e*3),u=((t+T0*a)/T0+e*3)%1,s=u*T0,an=mix(.15,2.99,HN(g%3+e*.0,Math.floor(e*4),1)*.8+d*.2),r=3.7+f*.5;const vx=Math.cos(an)*(1.1+f),vy=(3.2+4.2*d)*k*(.6+.6*HN(g,Math.floor(e*4),2)),vz=Math.sin(an)*(1.1+f);p.setXYZ(i,Math.cos(an)*r+vx*s*k,-.3+vy*s-4.6*s*s*(k<1?.55:1),Math.sin(an)*r*.8+vz*s*k);const al=cl(u*8)*cl((1-u)*2.2)*cl((Math.hypot(p.getX(i)-cam.position.x,p.getZ(i)-cam.position.z)-3.2)*.5);const L=.6+sU.flash.value*1.1;c.setXYZW(i,.72*L,.82*L,.88*L,al)}p.needsUpdate=c.needsUpdate=true}}
function lluvia(t,cam,k,vel){const v=new Float32Array(NL*6);for(let i=0;i<NL;i++){const [a,b,c,s]=lS[i];const x=cam.position.x+(a-.5)*26,z=cam.position.z+(c-.5)*30-9,y=cam.position.y+11-((b*22+t*24*s)%22);v.set([x,y,z,x+.10*s,y+.62*s*Math.max(.12,vel),z+.03],i*6)}lG.setAttribute('position',new T.BufferAttribute(v,3));lM.opacity=.20*k+.35*sU.flash.value*k}
// ---------------------------------------------------------------- MUNDO 2: la Luna
const luna=new T.Scene();const crat=[];for(let i=0;i<70;i++){const r=Math.pow(rnd(),3)*7+.35;crat.push([(rnd()-.5)*90,-rnd()*80+14,r])}for(let i=0;i<420;i++)crat.push([(rnd()-.5)*34,-rnd()*36+10,.06+Math.pow(rnd(),2.5)*.5]);
const alt=(x,z)=>{let h=(FB(x*.11+3,z*.11,1,5)-.5)*1.7+(FB(x*1.5,z*1.5,4,4)-.5)*.13;const lej=cl((-z-22)/35);h+=lej*lej*9*RG(x*.045+2,z*.045,2,5);for(const [a,b,r] of crat){const dx=x-a,dz=z-b;if(Math.abs(dx)>r*1.9||Math.abs(dz)>r*1.9)continue;const d=Math.hypot(dx,dz)/r;if(d<1)h+=r*.26*(d*d-1);if(d>.75&&d<1.9)h+=r*.09*Math.exp(-Math.pow((d-1.02)/.26,2))}const c=Math.hypot(x,z);return mix(h,h*.25-.02,cl(1.35-c/3.4))};
{const mk=(w,d,nx,nz,ox,oz,dy)=>{const g=new T.PlaneGeometry(w,d,nx,nz);g.rotateX(-Math.PI/2);g.translate(ox,0,oz);const p=g.attributes.position,co=new Float32Array(p.count*3);for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);p.setY(i,alt(x,z)-(dy?(Math.abs(x)<11.4&&z>-16.4&&z<10.4?.7:.05):0));const c=.17+.10*FB(x*.6,z*.6,7,4)+.05*HN(x*9|0,z*9|0,2);co.set([c*1.02,c,c*.97],i*3)}g.setAttribute('color',new T.BufferAttribute(co,3));g.computeVertexNormals();const m=new T.Mesh(g,new T.MeshStandardMaterial({vertexColors:true,roughness:.97,metalness:0}));
 m.material.onBeforeCompile=s=>{s.vertexShader='varying vec3 wq;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nwq=position;');s.fragmentShader=GL+'varying vec3 wq;\n'+s.fragmentShader.replace('#include <normal_fragment_maps>','#include <normal_fragment_maps>\nfloat ee=.012;float a0=fbm(wq.xz*13.)+.5*fbm(wq.xz*41.);vec3 gn=vec3(-(fbm((wq.xz+vec2(ee,0.))*13.)+.5*fbm((wq.xz+vec2(ee,0.))*41.)-a0)/ee,0.,-(fbm((wq.xz+vec2(0.,ee))*13.)+.5*fbm((wq.xz+vec2(0.,ee))*41.)-a0)/ee)*.020*exp(-length(vViewPosition)*.10);normal=normalize(normal+(viewMatrix*vec4(gn,0.)).xyz);')};
 m.receiveShadow=true;luna.add(m)};mk(26,30,420,480,0,-3,0);mk(150,110,300,220,0,-44,-.10)}
// piedras lunares
for(let i=0;i<46;i++){const s=.05+Math.pow(rnd(),3)*.55,m=roca(s,i*3.7,1,.8,1,7),x=(rnd()-.5)*18,z=-rnd()*17+7;if(Math.hypot(x,z)<2.2)continue;m.material=new T.MeshStandardMaterial({color:0x4c4a47,roughness:.95});m.position.set(x,alt(x,z)+s*.15,z);luna.add(m)}
const sol=new T.DirectionalLight(0xfff3df,5.2);sol.position.set(-9,4.4,2.5);sol.castShadow=true;sol.shadow.mapSize.set(4096,4096);Object.assign(sol.shadow.camera,{left:-11,right:11,top:11,bottom:-11,near:.5,far:40});sol.shadow.bias=-.0004;sol.shadow.normalBias=.02;sol.shadow.radius=2.5;luna.add(sol);
const reb=new T.HemisphereLight(0x3a5a8a,0x2a2724,.42);luna.add(reb);const tl=new T.DirectionalLight(0x6fa4ff,.55);tl.position.set(5,6,-9);luna.add(tl);
{const n=2600,v=[],c=[];for(let i=0;i<n;i++){const z=rnd()*2-1,a=rnd()*6.283,r=Math.sqrt(1-z*z);v.push(r*Math.cos(a)*400,Math.abs(z)*400-20,r*Math.sin(a)*400);const b=Math.pow(rnd(),5)*2.6+.12;c.push(b,b*.97,b*(.9+rnd()*.25))}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setAttribute('color',new T.Float32BufferAttribute(c,3));luna.add(new T.Points(g,new T.PointsMaterial({size:1.9,vertexColors:true,sizeAttenuation:false})))}
const tie=new T.Mesh(new T.SphereGeometry(1,96,64),new T.ShaderMaterial({uniforms:{t:tU.t,s:{value:new T.Vector3(-.75,.38,.52).normalize()}},vertexShader:'varying vec3 n,o,v;void main(){o=position;n=normalize(mat3(modelMatrix)*normal);vec4 w=modelMatrix*vec4(position,1.);v=normalize(cameraPosition-w.xyz);gl_Position=projectionMatrix*viewMatrix*w;}',fragmentShader:GL+`uniform float t;uniform vec3 s;varying vec3 n,o,v;float f3(vec3 p){return (fbm(p.xy*1.+p.z)+fbm(p.yz*1.+p.x*1.3)+fbm(p.zx*1.-p.y))/3.;}
 void main(){vec3 p=o*2.1+4.;float l=smoothstep(.50,.545,f3(p*1.25));vec3 tr=mix(vec3(.05,.10,.03),vec3(.26,.19,.10),smoothstep(.4,.62,f3(p*3.1)));float hi=smoothstep(.80,.92,abs(o.y));vec3 c=mix(vec3(.008,.035,.11),tr,l);c=mix(c,vec3(.7),hi);float nb=smoothstep(.47,.66,f3(p*2.+vec3(f3(p*3.)*2.2,t*.01,0.)));c=mix(c,vec3(.85),nb*.9);
 float d=max(dot(n,s),0.);float fr=pow(1.-max(dot(n,v),0.),3.);vec3 h=normalize(s+v);c=c*d*2.2+vec3(1.,.9,.7)*pow(max(dot(n,h),0.),60.)*(1.-l)*(1.-nb)*.7+vec3(.18,.42,1.)*fr*(.15+d)*1.9;gl_FragColor=vec4(c,1.);}`}));tie.position.set(26,34,-120);tie.scale.setScalar(17);luna.add(tie);
const atm=new T.Mesh(new T.SphereGeometry(1,64,48),new T.ShaderMaterial({side:T.BackSide,transparent:true,blending:T.AdditiveBlending,depthWrite:false,uniforms:{s:{value:new T.Vector3(-.75,.38,.52).normalize()}},vertexShader:'varying vec3 n,v;void main(){n=normalize(mat3(modelMatrix)*normal);vec4 w=modelMatrix*vec4(position,1.);v=normalize(cameraPosition-w.xyz);gl_Position=projectionMatrix*viewMatrix*w;}',fragmentShader:'uniform vec3 s;varying vec3 n,v;void main(){float f=pow(max(dot(-n,v),0.),3.2);gl_FragColor=vec4(vec3(.16,.4,1.)*f*6.*(max(dot(n,s),0.)+.06),1.);}'}));atm.position.copy(tie.position);atm.scale.setScalar(19.2);luna.add(atm);
const thL=figura(thA,thN,3.2,false);luna.add(thL);const mart=figura(maA,maN,1.5,false);mart.geometry.translate(0,-.75+1.5*24/maA.image.height,0);luna.add(mart);
const poN=2600,po=pt(poN,.028,.75,sof),poS=[];for(let i=0;i<poN;i++)poS.push([rnd()*6.283,rnd(),rnd(),rnd()]);luna.add(po);const hu=pt(110,1.0,.13,sof);luna.add(hu);
function polvo(s){for(const [m,n,k] of [[po,poN,1],[hu,110,.55]]){const p=m.geometry.attributes.position,c=m.geometry.attributes.color;for(let i=0;i<n;i++){const [a,b,d,e]=poS[i];if(s<=0){c.setW(i,0);continue}const vr=(.5+2.9*b)*k,vy=(.6+2.6*d*(1-b*.5))*k,x=Math.cos(a)*vr*s,z=Math.sin(a)*vr*s,y=vy*s-.81*s*s*.9;p.setXYZ(i,x+Math.cos(a)*.2,Math.max(.02,y)+.05,z+Math.sin(a)*.2);const L=.26+.24*e;c.setXYZW(i,L*1.03,L,L*.94,cl((2.6-s)*.8)*(y>0?1:.35)*(k<1?cl(1.7-s):1))}p.needsUpdate=c.needsUpdate=true}}
// letras de piedra
const fnt=new Font(await new Promise(r=>new TTFLoader().load('/anton.ttf',r)));const lt=new T.Group();luna.add(lt);['GORR','TENÍA','RAZÓN'].forEach((s,i)=>{const g=new TextGeometry(s,{font:fnt,size:[1.62,1.0,1.0][i],depth:.7,curveSegments:8,bevelEnabled:true,bevelThickness:.035,bevelSize:.022,bevelSegments:3});g.computeBoundingBox();const b=g.boundingBox;g.translate(-(b.min.x+b.max.x)/2,0,-.35);const m=new T.Mesh(g,new T.MeshStandardMaterial({color:i==0?0xb3170f:0xc9c3b8,roughness:.6,metalness:.1}));m.position.set(0,[3.75,1.95,.1][i],0);m.castShadow=m.receiveShadow=true;lt.add(m)});
// ---------------------------------------------------------------- cámara y acabado
const cam=new T.PerspectiveCamera(42,W/H,.05,1200);const comp=new EffectComposer(R,new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,samples:4}));const rp=new RenderPass(mar,cam);comp.addPass(rp);
const god=new ShaderPass({uniforms:{tDiffuse:{value:null},c:{value:new T.Vector2(.5,.7)},k:{value:0},col:{value:new T.Vector3(1,.85,.6)}},vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`uniform sampler2D tDiffuse;uniform vec2 c;uniform float k;uniform vec3 col;varying vec2 v;float h(vec2 p){return fract(sin(dot(p,vec2(12.9,78.2)))*43758.5);}void main(){vec4 o=texture2D(tDiffuse,v);if(k>.001){vec2 d=(c-v)/26.;vec2 p=v+d*h(v*999.);float s=0.,w=1.;for(int i=0;i<26;i++){vec3 q=texture2D(tDiffuse,clamp(p,0.,1.)).rgb;s+=max(dot(q,vec3(.33))-.22,0.)*w;w*=.955;p+=d;}o.rgb+=col*min(s/26.,1.2)*k;}gl_FragColor=o;}`});comp.addPass(god);
const blo=new UnrealBloomPass(new T.Vector2(W/2,H/2),.45,.75,.85);comp.addPass(blo);comp.addPass(new OutputPass());
const look=new T.Vector3();function cm(px,py,pz,lx,ly,lz,f){cam.fov=f;cam.position.set(px,py,pz);look.set(lx,ly,lz);cam.updateProjectionMatrix();cam.lookAt(look);cam.updateMatrixWorld()}
function reflejo(){const n=new T.Vector3(0,1,0);rCam.copy(cam,false);rCam.position.copy(cam.position);rCam.position.y*=-1;rCam.up.set(0,-1,0);rCam.lookAt(look.x,-look.y,look.z);rCam.updateMatrixWorld();rCam.projectionMatrix.copy(cam.projectionMatrix);tMat.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(rCam.projectionMatrix).multiply(rCam.matrixWorldInverse);
 agua.visible=llu.visible=false;const pl=new T.Plane(n,.15);R.clippingPlanes=[pl];const cc=R.getClearAlpha(),sky=mar.children[0];sky.visible=false;R.setClearColor(0,0);const tn=R.toneMapping;R.toneMapping=T.NoToneMapping;R.setRenderTarget(rRT);R.clear();R.render(mar,rCam);R.setRenderTarget(null);R.toneMapping=tn;R.setClearColor(0,1);R.clippingPlanes=[];sky.visible=true;agua.visible=llu.visible=true}
const bolts=[];for(let i=0;i<6;i++){bolts.push(rayo(new T.Vector3(2+(rnd()-.5)*9,24,-9),new T.Vector3(-.02,4.86,.85),.03,.13))}
// golpes: [tiempo, fuerza]
window.dibuja=(esc,t,d,o={})=>{const vu=esc=='mv';if(vu)esc='m2';const tw=o.tw??t;tU.t.value=tw+4;const k=cl(t/d),s=Math.sin;
 if(esc=='m0'||esc=='m2'){
  let fl=0,ib=0;for(const [a,f] of (o.rayos||[])){const s=t-a;if(s>=0&&s<.9){const v=f*(s<.09?1:s<.15?.5:s<.24?.85:Math.exp(-(s-.24)*7)*.75);if(v>fl){fl=v;ib=Math.floor(a*7)%6}}}
  sU.flash.value=fl;ray.intensity=fl*42;ray.position.set(0,5.2,1.7);oU.rl.value.set(0,4.9,.8);oU.rk.value=fl;oU.amp.value=o.amp??1;amb.intensity=.8+fl*.5;
  if(esc=='m0'){const e=ss(k),e2=ss((t-.2)/(d-.2));cm(mix(-5.2,.75,e),mix(3.1,3.35,e)+.10*s(t*1.5)*(1-e),mix(16.5,6.3,e2),mix(0,.02,e),mix(2.55,3.95,e),.55,mix(44,39,e))}
  else{const e=ss(k);cm(mix(1.4,2.2,e),mix(3.2,3.6,e)+.05*s(t),mix(8.4,13.5,e),0,mix(3.3,3.0,e),.5,42)}
  if(vu){thor.visible=r0.visible=sp.visible=br.visible=false;cm(...o.cam)}
  thor.mira();const u=thor.U;u.ti.value.set(.74+.10*fl,.80+.22*fl,.86+.42*fl);u.so.value=.62;u.luz.value.set(.55,.8,0);u.bo.value.set(.42+.6*fl,.40+.9*fl,.36+1.5*fl);u.fc.value.copy(FC);u.fd.value=.00028;u.ex.value=1.12;
  lluvia(tw+3,cam,o.lluvia??1,o.vel??1);salpica(tw+5);pintaRayos(cam,bolts[ib],fl);reflejo();oU.cam.value.copy(cam.position);rp.scene=mar;rp.camera=cam;
  const c=new T.Vector3().copy(cam.position).addScaledVector(sU.sd.value,100).project(cam);god.uniforms.c.value.set(c.x*.5+.5,c.y*.5+.5);god.uniforms.k.value=.22;god.uniforms.col.value.set(1,.88,.68);
  blo.strength=.26+fl*.10;blo.threshold=.9;R.toneMappingExposure=1.12}
 else{
  thL.visible=esc=='l0';mart.visible=esc=='l2';lt.visible=esc=='l4';po.visible=hu.visible=esc!='l0';sol.position.set(-7,4.6,5.5);R.toneMappingExposure=1.0;god.uniforms.k.value=0;reb.intensity=.42;const y0=alt(0,0);
  if(esc=='l0'){ // una sola toma: de plano general a primer plano, sin cortes
   thL.position.set(0,y0-.04,0);const a=ss(t/1.9),b=ss((t-1.7)/(d-1.7));cm(mix(mix(-4.4,-2.6,a),.42,b),mix(mix(1.0,1.5,a),2.42,b),mix(mix(12.2,9.6,a),3.55,b),mix(mix(1.2,.7,a),.06,b),mix(mix(3.0,2.6,a),2.34,b),0,mix(44,38,b));
   thL.mira();const u=thL.U;u.ti.value.set(1.02,.98,.93);u.so.value=.55;u.luz.value.set(-1,.45,0);u.bo.value.set(.20,.17,.13);u.ex.value=1.25}
  if(esc=='l2'){ // caída lenta (gravedad lunar), golpe y acercamiento, todo seguido
   const ti=o.imp,s2=t-ti,c1=cl((t+.05)/(ti+.05)),y=s2<0?2.2*(1-c1*c1):0;let j=0;for(const a of (o.jalon||[])){const u=t-a;if(u>0&&u<.5)j=s(u*50)*.014*Math.pow(1-u/.5,1.5)}
   mart.position.set(j-(-0.110),y0+0.355+y,0);mart.rotation.set(0,0,0);const e=ss((t-ti*.5)/(d-ti*.5)),q=s2>0?Math.exp(-s2*5)*.035:0;cm(mix(-.9,.75,e)+s(t*61)*q,mix(.95,.85,e)+s(t*73)*q,mix(5.0,2.75,e),0,mix(1.30,.74,ss(t/(ti+.5))),0,39);
   mart.mira();mart.rotation.z=mix(.55,-.68,c1*c1)+j*.6;const u=mart.U;u.ti.value.set(1.05,1.02,.98);u.so.value=.5;u.luz.value.set(-1,.5,0);u.bo.value.set(.3,.27,.22);u.ex.value=1.35*(1-.55*ss((t-(d-1.2))/1.1));sol.intensity=5.2*(1-.72*ss((t-(d-1.2))/1.1));polvo(s2)}
  else sol.intensity=5.2;
  if(esc=='l4'){lt.position.y=mix(-5.9,0,ss(t/1.5));polvo(cl(t,0,1.4)*.9+Math.max(0,t-1.4)*.6);const e=ss(k),q=t<1.5?.012:0;cm(mix(-2.6,-1.3,e)+s(t*47)*q,mix(.8,1.1,e)+s(t*53)*q,mix(10.4,11.2,e),0,mix(2.75,2.95,e),0,44);sol.position.set(-7,4.6,7.5)}
  rp.scene=luna;rp.camera=cam;blo.strength=.16;blo.threshold=1.0}
 comp.render();R.getContext().finish()};
window.listo=true;
