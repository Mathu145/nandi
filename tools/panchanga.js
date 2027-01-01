/* Pañcāṅgam für Nandi: Sonnenaufgang (NOAA/Almanac), Sonne & Mond (Meeus, gekürzt), Lahiri-Ayanāṃśa. */
const PN=(()=>{
const R=Math.PI/180,sin=x=>Math.sin(x*R),cos=x=>Math.cos(x*R),n360=x=>((x%360)+360)%360;
function sunrise(y,m,d,lat,lon,set){ // Stunden UTC oder null
  const N=Math.floor(275*m/9)-Math.floor((m+9)/12)*(1+Math.floor((y-4*Math.floor(y/4)+2)/3))+d-30,lh=lon/15,t=N+(((set?18:6)-lh)/24);
  const M=0.9856*t-3.289;let L=n360(M+1.916*sin(M)+0.020*sin(2*M)+282.634);
  let RA=n360(Math.atan(0.91764*Math.tan(L*R))/R);RA=(RA+Math.floor(L/90)*90-Math.floor(RA/90)*90)/15;
  const sd=0.39782*sin(L),cd=Math.cos(Math.asin(sd)),ch=(cos(90.833)-sd*sin(lat))/(cd*cos(lat));
  if(ch>1||ch<-1)return null;
  const H=(set?Math.acos(ch)/R:360-Math.acos(ch)/R)/15,T=H+RA-0.06571*t-6.622;return((T-lh)%24+24)%24}
function sunLon(T){const L0=280.46646+36000.76983*T,M=357.52911+35999.05029*T,C=(1.914602-0.004817*T)*sin(M)+(0.019993-0.000101*T)*sin(2*M)+0.000289*sin(3*M);
  return n360(L0+C-0.00569-0.00478*sin(125.04-1934.136*T))}
const MT=[[0,0,1,0,6288774],[2,0,-1,0,1274027],[2,0,0,0,658314],[0,0,2,0,213618],[0,1,0,0,-185116],[0,0,0,2,-114332],[2,0,-2,0,58793],[2,-1,-1,0,57066],[2,0,1,0,53322],[2,-1,0,0,45758],[0,1,-1,0,-40923],[1,0,0,0,-34720],[0,1,1,0,-30383],[2,0,0,-2,15327],[0,0,1,2,-12528],[0,0,1,-2,10980],[4,0,-1,0,10675],[0,0,3,0,10034],[4,0,-2,0,8548],[2,1,-1,0,-7888],[2,1,0,0,-6766],[1,0,-1,0,-5163],[1,1,0,0,4987],[2,-1,1,0,4036],[2,0,2,0,3994],[4,0,0,0,3861],[2,0,-3,0,3665],[0,1,-2,0,-2689],[2,0,-1,2,-2602],[2,-1,-2,0,2390],[1,0,1,0,-2348],[2,-2,0,0,2236],[0,1,2,0,-2120],[0,2,0,0,-2069]];
function moonLon(T){const Lp=218.3164477+481267.88123421*T,D=297.8501921+445267.1114034*T,M=357.5291092+35999.0502909*T,Mp=134.9633964+477198.8675055*T,F=93.2720950+483202.0175233*T,E=1-0.002516*T;
  let s=0;for(const[d,m,mp,f,c]of MT){s+=c*Math.pow(E,Math.abs(m))*sin(d*D+m*M+mp*Mp+f*F)}
  s+=3958*sin(119.75+131.849*T)+1962*sin(Lp-F)+318*sin(53.09+479264.29*T);
  return n360(Lp+s/1e6-0.00478*sin(125.04-1934.136*T))}
const ayan=jd=>23.8572+0.0139688*(jd-2451545)/365.25;
const ymd=(z,date)=>{const p=new Intl.DateTimeFormat("en-CA",{timeZone:z,year:"numeric",month:"2-digit",day:"2-digit"}).format(date).split("-").map(Number);return p};
/* Vākya-Pañcāṅgam (klassisches Verfahren, Vākyakaraṇa): Tage seit Kali-Beginn (Sonnenaufgang),
   Mond über Khaṇḍa/Dhruva und die 248 Candravākyas, Sonne über die Vākya-Jahreslänge 210389/576 Tage
   und die Sonnen-Vākyas in 10-Tage-Schritten. Tabellenwerte und Konstanten nach github.com/coderganesh/tamil-astrology-rasi-chart.
   Nicht gegen ein gedrucktes Vākya-Pañcāṅgam geprüft. */
const CV=[723, 1449, 2182, 2924, 3679, 4449, 5233, 6033, 6849, 7678, 8518, 9368, 10225, 11084, 11942, 12795, 13642, 14477, 15301, 16109, 16902, 17680, 18443, 19192, 19930, 20659, 21384, 506, 1230, 1958, 2695, 3443, 4204, 4980, 5772, 6579, 7401, 8235, 9080, 9933, 10791, 11650, 12507, 13357, 14199, 15030, 15847, 16649, 17435, 18206, 18962, 19706, 20440, 21166, 289, 1012, 1738, 2470, 3211, 3965, 4732, 5515, 6314, 7127, 7955, 8794, 9644, 10499, 11358, 12216, 13071, 13918, 14755, 15580, 16390, 17185, 17964, 18728, 19479, 20218, 20948, 73, 795, 1519, 2247, 2983, 3730, 4489, 5263, 6053, 6858, 7678, 8512, 9356, 10208, 11066, 11925, 12782, 13633, 14477, 15308, 16127, 16930, 17718, 18491, 19248, 19994, 20728, 21456, 579, 1301, 2026, 2758, 3498, 4250, 5016, 5797, 6594, 7406, 8232, 9071, 9919, 10774, 11632, 12490, 13345, 14193, 15032, 15858, 16670, 17467, 18248, 19014, 19766, 20506, 21238, 363, 1085, 1808, 2536, 3270, 4016, 4773, 5546, 6334, 7137, 7956, 8777, 9631, 10482, 11339, 12198, 13056, 13908, 14752, 15586, 16406, 17211, 18001, 18775, 19534, 20281, 21017, 145, 869, 1591, 2316, 3046, 3785, 4536, 5300, 6079, 6874, 7684, 8509, 9346, 10193, 11048, 11906, 12765, 13620, 14470, 15309, 16137, 16950, 17749, 18532, 19299, 20053, 20794, 21526, 652, 1375, 2098, 2824, 3558, 4302, 5058, 5829, 6615, 7417, 8234, 9065, 9907, 10757, 11614, 12473, 13331, 14184, 15029, 15863, 16685, 17492, 18284, 19060, 19821, 20569, 21306, 434, 1158, 1880, 2605, 3334, 4072, 4821, 5584, 6362, 7155, 7963, 8787, 9622, 10469, 11322, 12180, 13039, 13896, 14746, 15586, 16415, 17231, 18031, 18815, 19585, 20340, 21082, 215, 941, 1664],SV=[0,14,32,54,78,105,133,163,194,224,254,284,311,335,358,376,391,403,411,415,416,412,406,398,386,374,361,347,334,322,311,303,297,295,296,301,309,322];
const dm=(d,m,s)=>d+m/60+s/3600;
function vMoon(A){const q1=Math.floor((A-1600984)/12372),r1=A-1600984-q1*12372,q2=Math.floor(r1/3031),r2=r1-q2*3031,q3=Math.floor(r2/248),r3=r2-q3*248;
  const dh=dm(297,48,10)*q1+dm(337,31,1)*q2+dm(27,44,6)*q3+dm(212,0,7);let k=Math.floor(r3);const f=r3-k;if(k===0&&f===0)k=248;
  const v=k?CV[k-1]/60:0,dd=k>0&&k<248?n360(CV[k]/60-CV[k-1]/60):dm(12,3,0);
  return n360(dh+v+f*dd+(dd-dm(13,11,0))*(q3*32-q2*8)/3600)}
function vSun(A){let g=Math.floor((A*576-652415052)/210389)+1,S;for(;;g--){S=(210389*g+652415052)/576;if(S<=A)break}
  const d=A-S,i=Math.floor(d/10),c=SV[i]||0,cn=SV[i+1]!=null?SV[i+1]:c;return n360(d-(c+(cn-c)*(d-10*i)/10)/60)}
function compute(z,lat,lon,now=new Date(),sys="drk"){
  const[y,m,d]=ymd(z,now);let ut=lat==null?null:sunrise(y,m,d,lat,lon),inst,approx=false;
  if(ut==null){approx=true;// 6:00 Ortszeit
    const g=Date.UTC(y,m-1,d,6),pt=new Intl.DateTimeFormat("en-US",{timeZone:z,hourCycle:"h23",year:"numeric",month:"numeric",day:"numeric",hour:"numeric",minute:"numeric"}).formatToParts(new Date(g)),v=k=>+pt.find(x=>x.type===k).value;
    const asLocal=Date.UTC(v("year"),v("month")-1,v("day"),v("hour"),v("minute"));inst=new Date(g-(asLocal-g))}
  else{inst=new Date(Date.UTC(y,m-1,d)+ut*36e5);for(const k of[-1,1]){const q=ymd(z,inst);if(q[2]!==d){const c=new Date(inst.getTime()+k*864e5);if(ymd(z,c)[2]===d)inst=c}}}
  const toInst=ut=>{if(ut==null)return null;let x=new Date(Date.UTC(y,m-1,d)+ut*36e5);for(const k of[-1,1]){if(ymd(z,x)[2]!==d){const c=new Date(x.getTime()+k*864e5);if(ymd(z,c)[2]===d)x=c}}return x};
  const rise=approx?null:inst,sset=lat==null?null:toInst(sunrise(y,m,d,lat,lon,true)),noon=rise&&sset?new Date((rise.getTime()+sset.getTime())/2):null;
  const jd=inst.getTime()/864e5+2440587.5,T=(jd-2451545)/36525,a=ayan(jd);
  let s=sunLon(T),mo=moonLon(T),ss=n360(s-a),ms=n360(mo-a);
  if(sys==="vakya"){const A=Math.round(Date.UTC(y,m-1,d)/864e5+2440588)-588466;const Ai=A+(inst-Date.UTC(y,m-1,d))/864e5;ss=vSun(Ai);ms=vMoon(Ai)}
  const el=n360(ms-ss);
  const ti=Math.floor(el/12),rasi=Math.floor(ss/30),wd=new Date(Date.UTC(y,m-1,d)).getUTCDay();
  const yr=y-((m<=4&&rasi>=8)?1:0);// Januar bis Mēṣa (Mitte April) gehört noch zum Vorjahr; am 1. Januar steht die Sonne in Dhanus (8)
  const yg=Math.floor(n360(ss+ms)/(360/27)),kn=Math.floor(el/6),kar=kn===0?10:kn>=57?kn-50:(kn-1)%7,cr=Math.floor(ms/30);
  const ascAt=t=>{const jn=t.getTime()/864e5+2440587.5,ra=n360(280.46061837+360.98564736629*(jn-2451545)+lon)*Math.PI/180,ep=23.4393*Math.PI/180,ph=lat*Math.PI/180;
    return n360(n360(Math.atan2(Math.cos(ra),-(Math.sin(ra)*Math.cos(ep)+Math.tan(ph)*Math.sin(ep)))*180/Math.PI)-ayan(jn))};
  const lg=lat!=null?Math.floor(ascAt(now)/30):null;
  // Positionen zu beliebiger Zeit im gewählten System
  const A0=Math.round(Date.UTC(y,m-1,d)/864e5+2440588)-588466;
  const pos=t=>{if(sys==="vakya"){const A=A0+(t-Date.UTC(y,m-1,d))/864e5;return[vSun(A),vMoon(A)]}
    const j=t.getTime()/864e5+2440587.5,TT=(j-2451545)/36525,aa=ayan(j);return[n360(sunLon(TT)-aa),n360(moonLon(TT)-aa)]};
  // nächster Wechsel: Grösse fn (0–360°, wachsend) erreicht die nächste Grenze im Abstand w
  const nextB=(fn,w,t0,stepH,maxD)=>{const q0=fn(t0),tg=(Math.floor(q0/w+1e-9)+1)*w;let a=t0.getTime(),acc=q0,qa=q0;const lim=a+maxD*864e5;
    while(a<lim){const b=a+stepH*36e5,qb=fn(new Date(b)),acb=acc+n360(qb-qa);
      if(acb>=tg){let lo=a,hi=b,alo=acc;for(let i=0;i<40&&hi-lo>500;i++){const mid=(lo+hi)/2,am=alo+n360(fn(new Date(mid))-fn(new Date(lo)));if(am>=tg)hi=mid;else{lo=mid;alo=am}}return new Date(hi)}
      a=b;qa=qb;acc=acb}return null};
  const S=t=>pos(t)[0],Mo=t=>pos(t)[1],E=t=>{const[p,q]=pos(t);return n360(q-p)},Y=t=>{const[p,q]=pos(t);return n360(p+q)};
  let nxt=null;try{nxt=new Date(Date.UTC(y,m-1,d)+36*36e5);const[ny,nm,nd]=ymd(z,nxt);const u2=lat==null?null:sunrise(ny,nm,nd,lat,lon);nxt=u2==null?new Date(inst.getTime()+864e5):(()=>{let x=new Date(Date.UTC(ny,nm-1,nd)+u2*36e5);for(const k of[-1,1]){if(ymd(z,x)[2]!==nd){const c=new Date(x.getTime()+k*864e5);if(ymd(z,c)[2]===nd)x=c}}return x})()}catch(e){}
  const end={yi:nextB(S,360,inst,24,370),ay:nextB(t=>n360(S(t)-270),180,inst,24,190),rtu:nextB(S,60,inst,24,70),masa:nextB(S,30,inst,6,33),
    pk:nextB(E,180,inst,2,17),ti:nextB(E,12,inst,1,3),wd:nxt,nk:nextB(Mo,360/27,inst,1,3),yg:nextB(Y,360/27,inst,1,3),kar:nextB(E,6,inst,0.5,2),cr:nextB(Mo,30,inst,2,4),
    lg:lat!=null?nextB(ascAt,30,now,1/6,1):null};
  return{inst,approx,rise,noon,sset,yi:((yr-1987)%60+60)%60,ay:(rasi>=9||rasi<=2)?0:1,rtu:Math.floor(((rasi+12)%12)/2),masa:rasi,pk:ti<15?0:1,ti,wd,nk:Math.floor(ms/(360/27)),yg,kar,cr,lg,now,end,sun:ss,moon:ms}}
return{compute,sunrise,sunLon,moonLon,vSun,vMoon};
})();
