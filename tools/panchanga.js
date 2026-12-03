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
function compute(z,lat,lon,now=new Date()){
  const[y,m,d]=ymd(z,now);let ut=lat==null?null:sunrise(y,m,d,lat,lon),inst,approx=false;
  if(ut==null){approx=true;// 6:00 Ortszeit
    const g=Date.UTC(y,m-1,d,6),pt=new Intl.DateTimeFormat("en-US",{timeZone:z,hourCycle:"h23",year:"numeric",month:"numeric",day:"numeric",hour:"numeric",minute:"numeric"}).formatToParts(new Date(g)),v=k=>+pt.find(x=>x.type===k).value;
    const asLocal=Date.UTC(v("year"),v("month")-1,v("day"),v("hour"),v("minute"));inst=new Date(g-(asLocal-g))}
  else{inst=new Date(Date.UTC(y,m-1,d)+ut*36e5);for(const k of[-1,1]){const q=ymd(z,inst);if(q[2]!==d){const c=new Date(inst.getTime()+k*864e5);if(ymd(z,c)[2]===d)inst=c}}}
  const toInst=ut=>{if(ut==null)return null;let x=new Date(Date.UTC(y,m-1,d)+ut*36e5);for(const k of[-1,1]){if(ymd(z,x)[2]!==d){const c=new Date(x.getTime()+k*864e5);if(ymd(z,c)[2]===d)x=c}}return x};
  const rise=approx?null:inst,sset=lat==null?null:toInst(sunrise(y,m,d,lat,lon,true)),noon=rise&&sset?new Date((rise.getTime()+sset.getTime())/2):null;
  const jd=inst.getTime()/864e5+2440587.5,T=(jd-2451545)/36525,a=ayan(jd);
  const s=sunLon(T),mo=moonLon(T),ss=n360(s-a),ms=n360(mo-a),el=n360(mo-s);
  const ti=Math.floor(el/12),rasi=Math.floor(ss/30),wd=new Date(Date.UTC(y,m-1,d)).getUTCDay();
  const yr=y-((m<=4&&rasi>=9)?1:0);
  const yg=Math.floor(n360(ss+ms)/(360/27)),kn=Math.floor(el/6),kar=kn===0?10:kn>=57?kn-50:(kn-1)%7,cr=Math.floor(ms/30);
  let lg=null;if(lat!=null){const jn=now.getTime()/864e5+2440587.5,ra=n360(280.46061837+360.98564736629*(jn-2451545)+lon)*Math.PI/180,ep=23.4393*Math.PI/180,ph=lat*Math.PI/180;
    const asc=n360(Math.atan2(Math.cos(ra),-(Math.sin(ra)*Math.cos(ep)+Math.tan(ph)*Math.sin(ep)))*180/Math.PI);lg=Math.floor(n360(asc-ayan(jn))/30)}
  return{inst,approx,rise,noon,sset,yi:((yr-1987)%60+60)%60,ay:(rasi>=9||rasi<=2)?0:1,rtu:Math.floor(((rasi+12)%12)/2),masa:rasi,pk:ti<15?0:1,ti,wd,nk:Math.floor(ms/(360/27)),yg,kar,cr,lg,now,sun:ss,moon:ms}}
return{compute,sunrise,sunLon,moonLon};
})();
