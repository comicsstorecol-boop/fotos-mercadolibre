// personaje.js — personaje 3D ORIGINAL articulado (narrador encapuchado de Comics Store). 31-dic-2026
// Técnicas: blockout con formas redondas (SDF), remesh en una sola piel (marching cubes), rigging con pesos suaves,
// ciclo de andar con pies clavados (IK), gestos (parpadeo, mirada, máscara LED con la voz), tela procedural y pelo a pelo (groom).
import * as T from 'three';
import {triTable} from 'three/addons/objects/MarchingCubes.js';
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k,ss=k=>{k=cl(k);return k*k*(3-2*k)};
const sm=(a,b,k)=>{const h=Math.max(k-Math.abs(a-b),0)/k;return Math.min(a,b)-h*h*k*.25};
const sx=(a,b,k)=>-sm(-a,-b,k);
const cap=(x,y,z,a,b,r1,r2)=>{const ux=b[0]-a[0],uy=b[1]-a[1],uz=b[2]-a[2],px=x-a[0],py=y-a[1],pz=z-a[2];const h=cl((px*ux+py*uy+pz*uz)/(ux*ux+uy*uy+uz*uz));return Math.hypot(px-ux*h,py-uy*h,pz-uz*h)-mix(r1,r2,h)};
const eli=(x,y,z,c,r)=>{const a=(x-c[0])/r[0],b=(y-c[1])/r[1],d=(z-c[2])/r[2],k=Math.hypot(a,b,d),k1=Math.hypot(a/r[0],b/r[1],d/r[2]);return k1<1e-6?-Math.min(...r):k*(k-1)/k1};
// --- esqueleto en reposo
export const HU={cad:[0,.80,0],pec:[0,1.02,0],cab:[0,1.26,0],
 hoI:[.17,1.17,0],coI:[.345,.985,0],muI:[.455,.785,.02],maI:[.50,.68,.03],hoD:[-.17,1.17,0],coD:[-.345,.985,0],muD:[-.455,.785,.02],maD:[-.50,.68,.03],
 piI:[.105,.78,0],roI:[.11,.44,.012],toI:[.11,.10,0],puI:[.115,.05,.16],piD:[-.105,.78,0],roD:[-.11,.44,.012],toD:[-.11,.10,0],puD:[-.115,.05,.16]};
const B=[['cadera',null,'cad','pec'],['pecho','cadera','pec','cab'],['cabeza','pecho','cab',[0,1.75,0]],
 ['brazoI','pecho','hoI','coI'],['anteI','brazoI','coI','muI'],['manoI','anteI','muI','maI'],['brazoD','pecho','hoD','coD'],['anteD','brazoD','coD','muD'],['manoD','anteD','muD','maD'],
 ['musloI','cadera','piI','roI'],['piernaI','musloI','roI','toI'],['pieI','piernaI','toI','puI'],['musloD','cadera','piD','roD'],['piernaD','musloD','roD','toD'],['pieD','piernaD','toD','puD']];
const P=n=>Array.isArray(n)?n:HU[n];
const PL=(x,y,z)=>Math.sin(x*31+Math.sin(y*23+z*9)*1.7)*Math.sin(y*37+x*8+Math.sin(z*21)*1.4); // pliegues
function sudadera(x,y,z){const X=Math.abs(x);
 let d=cap(x,y,z,[0,.86,0],[0,1.13,-.005],.205,.178);d=sm(d,cap(X,y,z,HU.hoI,HU.coI,.095,.083),.09);d=sm(d,cap(X,y,z,HU.coI,HU.muI,.083,.066),.05);
 d=sm(d,Math.hypot(Math.hypot(X-.452,z-.02)-.052,(y-.795)*.9)-.022,.02); // puño
 d+=PL(x,y,z)*(.0065+.008*Math.exp(-((X-.345)**2+(y-.985)**2)*160)+.006*Math.exp(-((y-.86)**2)*300));
 d=sm(d,Math.hypot(Math.hypot(x,z*1.03)-.192,y-.785)-.028,.022); // resorte de la cintura
 d=Math.max(d,.755-y);
 d=sm(d,cap(x,y,z,[-.115,.935,.17],[.115,.935,.17],.05,.05),.05); // bolsillo canguro
 let h=eli(x,y,z,[0,1.50,-.02],[.262,.318,.275]);h=sm(h,cap(x,y,z,[0,1.68,-.10],[0,1.66,-.27],.13,.045),.14);h+=Math.sin(y*26+z*20+Math.abs(x)*9)*.0045;
 d=sm(d,h,.075);d=sm(d,Math.hypot(Math.hypot(x,(z-.03)*1.1)-.165,(y-1.235)*1.1)-.04,.05); // cuello caído
 return sx(d,-eli(x,y,z,[0,1.475,.20],[.178,.222,.27]),.022)}
const pantalon=(x,y,z)=>{const X=Math.abs(x);let d=eli(x,y,z,[0,.80,0],[.168,.12,.135]);let l=cap(X,y,z,HU.piI,HU.roI,.096,.084);l=sm(l,cap(X,y,z,HU.roI,[.11,.12,0],.085,.078),.04);d=sm(d,l,.05);
 return Math.max(d+PL(x*1.2,y*1.1,z)*(.005+.007*Math.exp(-((y-.17)**2)*200)+.006*Math.exp(-((y-.45)**2)*300)),.085-y,y-.87)};
const tenis=(x,y,z)=>{const X=Math.abs(x)-.11;let d=eli(X,y,z,[0,.055,.055],[.082,.078,.155]);d=sm(d,cap(X,y,z,[0,.06,-.02],[0,.15,-.012],.075,.062),.05);d=sm(d,Math.max(eli(X,0,z,[0,0,.05],[.094,1,.17]),Math.abs(y-.018)-.02),.012);return Math.max(d,-y)};
const guante=(x,y,z)=>{const X=Math.abs(x);let d=eli(X,y,z,[.492,.70,.03],[.052,.066,.045]);for(let i=0;i<4;i++){const f=-.034+i*.0225;d=sm(d,cap(X,y,z,[.505,.665,.03+f],[.515,.618,.036+f],.0155,.014),.014);d=sm(d,cap(X,y,z,[.515,.618,.036+f],[.488,.596,.04+f],.014,.013),.008)}d=sm(d,cap(X,y,z,[.478,.70,.06],[.468,.645,.085],.019,.015),.02);return sm(d,Math.hypot(Math.hypot(X-.458,z-.02)-.042,y-.762)-.016,.012)};
// --- remesh
const CO=[[0,0,0],[1,0,0],[1,1,0],[0,1,0],[0,0,1],[1,0,1],[1,1,1],[0,1,1]],AR=[[0,1],[1,2],[2,3],[3,0],[4,5],[5,6],[6,7],[7,4],[0,4],[1,5],[2,6],[3,7]];
function malla(f,mn,mx,c){const n=[0,1,2].map(i=>Math.ceil((mx[i]-mn[i])/c)+1),V=new Float32Array(n[0]*n[1]*n[2]),id=(i,j,k)=>i+n[0]*(j+n[1]*k);
 for(let k=0;k<n[2];k++)for(let j=0;j<n[1];j++)for(let i=0;i<n[0];i++)V[id(i,j,k)]=f(mn[0]+i*c,mn[1]+j*c,mn[2]+k*c);
 const M=new Map(),p=[],ix=[];
 for(let k=0;k<n[2]-1;k++)for(let j=0;j<n[1]-1;j++)for(let i=0;i<n[0]-1;i++){let q=0;for(let a=0;a<8;a++)if(V[id(i+CO[a][0],j+CO[a][1],k+CO[a][2])]<0)q|=1<<a;if(!q||q==255)continue;
  for(let u=q*16;triTable[u]!=-1;u++){const [a,b]=AR[triTable[u]],A=CO[a],D=CO[b],ia=id(i+A[0],j+A[1],k+A[2]),ib=id(i+D[0],j+D[1],k+D[2]),key=Math.min(ia,ib)*8+(Math.abs(ia-ib)==1?0:Math.abs(ia-ib)==n[0]?1:2);let v=M.get(key);
   if(v===undefined){const w=V[ia]/(V[ia]-V[ib]);v=p.length/3;p.push(mn[0]+(i+mix(A[0],D[0],w))*c,mn[1]+(j+mix(A[1],D[1],w))*c,mn[2]+(k+mix(A[2],D[2],w))*c);M.set(key,v)}ix.push(v)}}
 const N=new Float32Array(p.length),e=c*.6;for(let i=0;i<p.length;i+=3){const x=p[i],y=p[i+1],z=p[i+2],a=f(x+e,y,z)-f(x-e,y,z),b=f(x,y+e,z)-f(x,y-e,z),d=f(x,y,z+e)-f(x,y,z-e),l=Math.hypot(a,b,d)||1;N[i]=a/l;N[i+1]=b/l;N[i+2]=d/l}
 let sg=0;for(let t=0;t<ix.length;t+=30){const [a,b,d]=[ix[t]*3,ix[t+1]*3,ix[t+2]*3],u=[0,1,2].map(q=>p[b+q]-p[a+q]),w=[0,1,2].map(q=>p[d+q]-p[a+q]);sg+=Math.sign((u[1]*w[2]-u[2]*w[1])*N[a]+(u[2]*w[0]-u[0]*w[2])*N[a+1]+(u[0]*w[1]-u[1]*w[0])*N[a+2])}
 if(sg<0)for(let t=0;t<ix.length;t+=3){const a=ix[t];ix[t]=ix[t+1];ix[t+1]=a}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('normal',new T.BufferAttribute(N,3));g.setAttribute('rp',new T.Float32BufferAttribute(p.slice(),3));g.setIndex(ix);return g}
// --- pesos suaves
function pesos(g,hue,ex=5){const p=g.attributes.position,I=new Uint16Array(p.count*4),Wt=new Float32Array(p.count*4),L=hue.map(n=>B.findIndex(b=>b[0]==n));
 for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),r=[];for(const b of L){const lado=B[b][0].slice(-1);if(lado=='I'&&x<-.01||lado=='D'&&x>.01)continue;r.push([b,1/Math.pow(cap(x,y,z,P(B[b][2]),P(B[b][3]),0,0)+.01,ex)])}r.sort((a,b)=>b[1]-a[1]);let s=0;for(let k=0;k<Math.min(4,r.length);k++)s+=r[k][1];for(let k=0;k<Math.min(4,r.length);k++){I[i*4+k]=r[k][0];Wt[i*4+k]=r[k][1]/s}}
 g.setAttribute('skinIndex',new T.BufferAttribute(I,4));g.setAttribute('skinWeight',new T.BufferAttribute(Wt,4));return g}
// tela: color por zona, trama/canalé y contraluz de fibras, todo por código
const TELA=`varying vec3 rq;uniform float moja;float hh(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.x+p.y)*p.z);}
float nn(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hh(i),hh(i+vec3(1,0,0)),f.x),mix(hh(i+vec3(0,1,0)),hh(i+vec3(1,1,0)),f.x),f.y),mix(mix(hh(i+vec3(0,0,1)),hh(i+vec3(1,0,1)),f.x),mix(hh(i+vec3(0,1,1)),hh(i+vec3(1,1,1)),f.x),f.y),f.z);}\n`;
function tela(o,color,relieve,U){const m=new T.MeshPhysicalMaterial({roughness:.82,sheen:.6,sheenRoughness:.5,...o});m.onBeforeCompile=s=>{s.uniforms.moja=U.moja;s.vertexShader='attribute vec3 rp;varying vec3 rq;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nrq=rp;');
 s.fragmentShader=TELA+`float RE(vec3 p){${relieve}}\n`+s.fragmentShader.replace('#include <color_fragment>',`{vec3 p=rq;vec3 c=diffuseColor.rgb;${color}diffuseColor.rgb=c*mix(1.,.55,moja);}`).replace('#include <roughnessmap_fragment>','float roughnessFactor=mix(roughness,roughness*.62,moja);')
 .replace('#include <normal_fragment_maps>','{vec3 dx=dFdx(-vViewPosition),dy=dFdy(-vViewPosition);float h=RE(rq),hx=dFdx(h),hy=dFdy(h);vec3 r1=cross(dy,normal),r2=cross(normal,dx);float de=dot(dx,r1);normal=normalize(abs(de)*normal-sign(de)*(hx*r1+hy*r2));}')};return m}
export function narrador(){
 const U={moja:{value:.5}},G=new T.Group(),bo=B.map(b=>{const q=new T.Bone();q.name=b[0];return q}),H={};
 B.forEach((b,i)=>{H[b[0]]=bo[i];const a=P(b[2]);if(b[1]){const pa=B.find(q=>q[0]==b[1]),c=P(pa[2]);bo[i].position.set(a[0]-c[0],a[1]-c[1],a[2]-c[2]);H[b[1]].add(bo[i])}else bo[i].position.set(...a)});
 G.add(bo[0]);G.updateMatrixWorld(true);const sk=new T.Skeleton(bo);
 const pon=(g,m)=>{const s=new T.SkinnedMesh(g,m);s.castShadow=s.receiveShadow=true;s.frustumCulled=false;G.add(s);s.bind(sk,new T.Matrix4());return s};
 const canale='float cu=max(smoothstep(.022,.012,abs(p.y-.785)),smoothstep(.03,.02,length(vec2(abs(p.x)-.452,p.z-.02))-.055)*smoothstep(.03,.02,abs(p.y-.795)));';
 const s1=pon(pesos(malla(sudadera,[-.60,.72,-.36],[.60,1.86,.32],.0098),['cadera','pecho','cabeza','brazoI','anteI','brazoD','anteD','musloI','musloD'],4.5),tela({color:0x15151b,sheenColor:new T.Color(.10,.11,.16)},
  `float ca=length((p-vec3(0.,1.475,.20))/vec3(.178,.222,.27));float fo=smoothstep(1.035,1.02,ca)*step(1.2,p.y);c=mix(c,vec3(.42,.012,.02),fo);float fr=smoothstep(.052,.049,abs(abs(p.x)-.0)-.0)*0.;c=mix(c,vec3(.45,.015,.02),smoothstep(.0035,.0022,abs(length(vec2(p.x*.9,(p.y-.985)))-.0)-.0)*0.);
   float hx=abs(p.x);float man=smoothstep(.0055,.004,abs((hx-.17)*.72+(p.y-1.17)*.69+.0-.0)*1.)*0.;float ray=smoothstep(.0125,.0105,abs(p.z+.0))*step(.26,hx)*step(p.y,1.16)*step(.82,p.y)*step(1.,1.);c=mix(c,vec3(.55,.02,.025),ray);c*=.86+.28*nn(p*38.);`,
  canale+`float tr=0.;float rib=(sin(atan(p.x,p.z)*110.)*.5+.5)*.0022;return mix(tr+nn(p*60.)*.0009,rib,cu);`,U));
 pon(pesos(malla(pantalon,[-.25,.07,-.22],[.25,.90,.22],.0088),['cadera','musloI','piernaI','musloD','piernaD'],7),tela({color:0x1b2c4c,sheenColor:new T.Color(.12,.16,.25)},
  `float co=smoothstep(.004,.002,abs(p.z))*step(.12,abs(p.x));c*=.72+.5*nn(vec3(p.x*20.,p.y*7.,p.z*20.));c=mix(c,vec3(.5,.28,.10),co*step(.5,fract(p.y*70.)));`,'return nn(p*45.)*.0012;',U));
 pon(pesos(malla(tenis,[-.23,-.01,-.13],[.23,.24,.24],.0068),['pieI','pieD','piernaI','piernaD'],6),tela({color:0xa80f16,roughness:.45,clearcoat:.5,clearcoatRoughness:.3,sheen:0},
  'float su=smoothstep(.041,.039,p.y);c=mix(c,vec3(.72,.70,.66),su);c=mix(c,vec3(.7,.68,.64),smoothstep(.172,.176,p.z)*(1.-su));float hx=abs(abs(p.x)-.11);float ag=smoothstep(.004,.0025,abs(fract((p.z-.02)*32.)-.5)*.031)*step(hx,.035)*step(.02,p.z)*step(p.z,.13)*step(.09,p.y);c=mix(c,vec3(.75),ag);','return nn(p*120.)*.0004;',U));
 pon(pesos(malla(guante,[-.56,.57,-.05],[.56,.81,.12],.0052),['manoI','anteI','manoD','anteD'],6),tela({color:0x0c0c0e,roughness:.38,clearcoat:.35,sheen:0},'c*=.8+.5*nn(p*90.);','return nn(p*160.)*.0010;',U));
 // cabeza: fondo oscuro, ojos y máscara LED (gestos)
 const cab=H.cabeza,oy=1.26,en=(o,x,y,z)=>{o.position.set(x,y-oy,z);cab.add(o);return o};
 const os=en(new T.Mesh(new T.SphereGeometry(1,48,32),new T.MeshStandardMaterial({color:0x050507,roughness:.75})),0,1.47,.0);os.scale.set(.165,.21,.155);
 const ojos=[-1,1].map(l=>{const g=new T.Group();en(g,l*.066,1.525,.150);const s=new T.Shape();s.moveTo(-.047,-.010);s.quadraticCurveTo(-.004,.004,.045,.030);s.quadraticCurveTo(.050,-.006,.020,-.024);s.quadraticCurveTo(-.020,-.038,-.047,-.010);const e=new T.Mesh(new T.ShapeGeometry(s,20),new T.MeshBasicMaterial({color:new T.Color(1.75,1.6,1.5),side:T.DoubleSide}));e.scale.x=l;const pu=new T.Mesh(new T.CircleGeometry(.0135,24),new T.MeshBasicMaterial({color:0x140204}));pu.position.z=.004;g.rotation.y=l*.36;g.add(e,pu);g.e=e;g.p=pu;return g});
 const leds=[],nx=13,ny=5;for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){const a=(i-(nx-1)/2)*.115,m=new T.Mesh(new T.BoxGeometry(.0125,.0125,.006),new T.MeshBasicMaterial());en(m,Math.sin(a)*.158,1.412+(j-(ny-1)/2)*.0185,Math.cos(a)*.152+.012);m.rotation.y=a;leds.push([m,i,j])}
 // cordones
 for(const l of [-1,1]){const c=new T.CatmullRomCurve3([[l*.075,1.262,.165],[l*.082,1.20,.205],[l*.076,1.12,.212],[l*.08,1.05,.212]].map(q=>new T.Vector3(q[0],q[1]-1.02,q[2]))),m=new T.Mesh(new T.TubeGeometry(c,24,.0062,8),new T.MeshStandardMaterial({color:0xb01018,roughness:.7}));m.castShadow=true;H.pecho.add(m)}
 // groom: ribete de pelo de la capucha, mechón a mechón
 const NP=9000,gp=new T.BufferGeometry(),pv=[],pn=[],pk=[],pc=[],pi=[];let sd=11;const rn=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
 for(let i=0;i<NP;i++){const a=rn()*6.28318,ba=.93+rn()*.17,x=Math.cos(a)*.180*ba,y=Math.sin(a)*.224*ba;let z=.20+.0;{ /* borde real de la capucha */let zz=.30;while(zz>-.05&&sudadera(x*1.05,1.475+y*1.05,zz)>0)zz-=.004;z=zz}
  const d=new T.Vector3(Math.cos(a)*(ba-.98)*9+(rn()-.5)*.9,Math.sin(a)*(ba-.98)*9+(rn()-.5)*.9-.25,1.0+rn()*.3).normalize(),lg=.030+rn()*.034,w=.0011+rn()*.0008,t=new T.Vector3(-Math.sin(a),Math.cos(a),(rn()-.5)).normalize(),o=new T.Vector3(x*1.05,1.475+y*1.05-oy,z-.004),b0=pv.length/3,r=rn();
  for(let s=0;s<4;s++){const u=s/3,q=o.clone().addScaledVector(d,lg*u);q.x+=Math.cos(a)*lg*.55*u*u;q.y+=Math.sin(a)*lg*.55*u*u-lg*.35*u*u;const ww=w*(1-u*.92);for(const k of[-1,1]){pv.push(q.x+t.x*ww*k,q.y+t.y*ww*k,q.z+t.z*ww*k);const nr=new T.Vector3(Math.cos(a)*.7,Math.sin(a)*.7,.7).addScaledVector(t,k*.5).normalize();pn.push(nr.x,nr.y,nr.z);pk.push(u,r,a);const c=mix(.010,.052,u*u)*(.6+.8*r);pc.push(c*1.12,c*.98,c*.90)}if(s<3){const v=b0+s*2;pi.push(v,v+1,v+2,v+1,v+3,v+2)}}}
 gp.setAttribute('position',new T.Float32BufferAttribute(pv,3));gp.setAttribute('normal',new T.Float32BufferAttribute(pn,3));gp.setAttribute('pk',new T.Float32BufferAttribute(pk,3));gp.setAttribute('color',new T.Float32BufferAttribute(pc,3));gp.setIndex(pi);
 const pU={t:{value:0},v:{value:1}},pm=new T.MeshStandardMaterial({vertexColors:true,roughness:.6,side:T.DoubleSide});pm.onBeforeCompile=s=>{s.uniforms.t=pU.t;s.uniforms.vi=pU.v;s.vertexShader='uniform float t,vi;attribute vec3 pk;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nfloat q=pk.x*pk.x*vi;transformed+=vec3(sin(t*5.+pk.z*3.+pk.y*4.)*.007,sin(t*4.1+pk.z*5.)*.004-.004,sin(t*6.3+pk.y*6.)*.003)*q;')};
 const pelo=new T.Mesh(gp,pm);pelo.castShadow=true;pelo.frustumCulled=false;cab.add(pelo);
 G.H=H;const v=new T.Vector3();
 // t: tiempo, z: avance; o:{vel,mira:[x,y],parp,boca,giro,alz}
 G.anda=(t,z0,o={})=>{const PE=.92,ve=o.vel??.95,K=o.anda??1,ph=t/PE,st=.60,am=ve*PE*st/2*K;G.position.z=z0+ve*t;pU.t.value=t;
  const w=Math.PI*2*ph;H.cadera.position.set(Math.sin(w)*.022*K,.80-.026+.020*Math.cos(2*w+.5)*K,0);H.cadera.rotation.set(.03*K,Math.sin(w+Math.PI/2)*-.13*K,Math.sin(w)*.045*K);
  H.pecho.rotation.set(.05*K+.012*Math.sin(t*1.7),Math.sin(w+Math.PI/2)*.24*K,Math.sin(w)*-.05*K);const mi=o.mira||[0,0];H.cabeza.rotation.set(-.06*K+mi[1]*-.5-.02*Math.cos(2*w)*K,Math.sin(w+Math.PI/2)*-.11*K+mi[0]*.55,o.lad??0);
  G.updateMatrixWorld(true);
  for(const [l,f] of [['I',0],['D',.5]]){const u=((ph+f)%1+1)%1;let fz,fy,pt;if(u<st){fz=mix(am,-am,u/st);fy=0;pt=u<.10?-.32*(1-u/.10):u>st-.16?.62*ss((u-st+.16)/.16):0}else{const q=(u-st)/(1-st),e=ss(q);fz=mix(-am,am,e);fy=.115*Math.sin(Math.PI*Math.pow(q,.85));pt=mix(.62,-.32,ss(q*1.15))}pt*=K;fy*=K;
   // tobillo a partir de la planta (rueda en punta o talón)
   const s=l=='I'?1:-1,ay=.10,ptz=pt>0?.13:-.06;let az=fz+(ptz-(ptz*Math.cos(pt)-ay*Math.sin(-pt)*-1))*1,yy=fy+(pt>0?ay*Math.cos(pt)+.13*Math.sin(pt):ay*Math.cos(pt)-.06*Math.sin(pt));
   H['muslo'+l].getWorldPosition(v);G.worldToLocal(v);const dy=yy-v.y,dz=az-v.z,A=.3403,Bb=.3402;let D=Math.min(Math.hypot(dy,dz),(A+Bb)*.9985);const al=Math.atan2(dz,-dy),be=Math.acos(cl((A*A+D*D-Bb*Bb)/(2*A*D),-1,1)),ga=Math.PI-Math.acos(cl((A*A+Bb*Bb-D*D)/(2*A*Bb),-1,1));
   const cx=H.cadera.rotation;H['muslo'+l].rotation.set(-(al+be)-cx.x,-cx.y*.9,-cx.z);H['pierna'+l].rotation.set(ga,0,0);H['pie'+l].rotation.set(pt+(al+be)-ga,0,0);
   const br=Math.sin(w+(l=='I'?-Math.PI/2:Math.PI/2)+Math.PI)*K,al2=(o.alz&&l==(o.lado||'D'))?ss(o.alz):0;H['brazo'+l].rotation.set(mix(br*.62+.05,-1.15,al2),mix(0,s*-.5,al2),mix(-s*.60,-s*.15,al2));H['ante'+l].rotation.set(mix(-.42-.24*Math.max(0,-br),-1.35,al2),mix(0,s*.1,al2),mix(-s*.10,0,al2));H['mano'+l].rotation.set(-.05,0,s*.05)}
  const pa=1-cl(o.parp??0);for(const g of ojos){g.e.scale.y=.06+.94*pa*(o.abre??1);g.p.scale.set(1,Math.max(.05,pa),1);g.p.position.set(mi[0]*.016,mi[1]*.012-.001,.004);g.p.visible=pa>.35}
  const bo_=o.boca??0;for(const [m,i,j] of leds){const c=Math.abs(i-6)/6,h=(.18+bo_*(1.15-.55*c)*(.75+.35*Math.sin(i*2.4+t*17)))*2.6,on=Math.abs(j-2)<=h?1:.05,hu=((i*.055+t*.35)%1+1)%1;m.material.color.setHSL(hu,1,.52).multiplyScalar(on>.5?1.7:.10)}
  G.updateMatrixWorld(true)};
 G.U=U;return G}
