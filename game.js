var mm=0,sf=1,gm=2;var Oa=1,xm=2,xo=3,Un=0,ln=1,at=2,gr=0,Ns=1,Ds=2,rf=3,of=4,Cc=5;var us=100,vm=101,ym=102,_m=103,Sm=104,Mm=200,Pc=201,bm=202,wm=203,af=204,za=205,Tm=206,Em=207,Am=208,Rm=209,Cm=210,Pm=211,Im=212,Lm=213,Nm=214,nc=0,ic=1,sc=2,jr=3,rc=4,oc=5,ac=6,lc=7,lf=0,Dm=1,Um=2,zi=0,cf=1,uf=2,hf=3,ff=4,df=5,pf=6,mf=7,Kh="attached",Fm="detached",gf=300,hs=301,Us=302,ka=303,Va=304,an=1e3,ci=1001,Qr=1002,Rt=1003,vo=1004;var Ha=1005;var Zt=1006,Ic=1007;var Xn=1008;var Tn=1009,xf=1010,vf=1011,yo=1012,Lc=1013,Ei=1014,Fn=1015,Ai=1016,Nc=1017,Dc=1018,xr=1020,yf=35902,_f=35899,Sf=1021,Mf=1022,di=1023,Ui=1026,ki=1027,Uc=1028,Fc=1029,Fs=1030,Bc=1031;var Oc=1033,Ga=33776,Wa=33777,Xa=33778,qa=33779,zc=35840,kc=35841,Vc=35842,Hc=35843,Gc=36196,Wc=37492,Xc=37496,qc=37488,Yc=37489,Ya=37490,Kc=37491,_o=37808,Zc=37809,Jc=37810,$c=37811,So=37812,jc=37813,Qc=37814,Mo=37815,eu=37816,tu=37817,nu=37818,iu=37819,su=37820,ru=37821,ou=36492,au=36494,lu=36495,cu=36283,uu=36284,Ka=36285,hu=36286,fu=2200,Bm=2201,Om=2202,ir=2300,sr=2301,ec=2302,Zh=2303,tr=2400,nr=2401,fa=2402,du=2500,zm=2501,bf=0,Za=1,bo=2,km=3200;var pu=0,Vm=1,Bn="",sn="srgb",In="srgb-linear",da="linear",xt="srgb";var tc=7680;var Hm=519,Gm=512,Wm=513,Xm=514,wf=515,qm=516,Ym=517,Tf=518,Ef=519,Af=35044;var Rf="300 es",ui=2e3,eo=2001;function bx(s){for(let e=s.length-1;e>=0;--e)if(s[e]>=65535)return!0;return!1}var wx={Int8Array,Uint8Array,Uint8ClampedArray,Int16Array,Uint16Array,Int32Array,Uint32Array,Float32Array,Float64Array};typeof Float16Array<"u"&&(wx.Float16Array=Float16Array);function Tx(s){return ArrayBuffer.isView(s)&&!(s instanceof DataView)}function to(s){return document.createElementNS("http://www.w3.org/1999/xhtml",s)}function Km(){let s=to("canvas");return s.style.display="block",s}var Tp={},no=null;function pa(...s){let e="THREE."+s.shift();no?no("log",e,...s):console.log(e,...s)}function Zm(s){let e=s[0];if(typeof e=="string"&&e.startsWith("TSL:")){let t=s[1];t&&t.isStackTrace?s[0]+=" "+t.getLocation():s[1]='Stack trace not available. Enable "THREE.Node.captureStackTrace" to capture stack traces.'}return s}function Ie(...s){s=Zm(s);let e="THREE."+s.shift();if(no)no("warn",e,...s);else{let t=s[0];t&&t.isStackTrace?console.warn(t.getError(e)):console.warn(e,...s)}}function ze(...s){s=Zm(s);let e="THREE."+s.shift();if(no)no("error",e,...s);else{let t=s[0];t&&t.isStackTrace?console.error(t.getError(e)):console.error(e,...s)}}function hi(...s){let e=s.join(" ");e in Tp||(Tp[e]=!0,Ie(...s))}function Jm(s,e,t){return new Promise(function(n,i){function r(){switch(s.clientWaitSync(e,s.SYNC_FLUSH_COMMANDS_BIT,0)){case s.WAIT_FAILED:i();break;case s.TIMEOUT_EXPIRED:setTimeout(r,t);break;default:n()}}setTimeout(r,t)})}var $m={[nc]:nc,[sc]:ac,[rc]:rc,[jr]:oc,[ic]:ic,[ac]:sc,[lc]:lc,[oc]:jr},wi=class{addEventListener(e,t){this._listeners===void 0&&(this._listeners={});let n=this._listeners;n[e]===void 0&&(n[e]=[]),n[e].indexOf(t)===-1&&n[e].push(t)}hasEventListener(e,t){let n=this._listeners;return n===void 0?!1:n[e]!==void 0&&n[e].indexOf(t)!==-1}removeEventListener(e,t){let n=this._listeners;if(n===void 0)return;let i=n[e];if(i!==void 0){let r=i.indexOf(t);r!==-1&&i.splice(r,1)}}dispatchEvent(e){let t=this._listeners;if(t===void 0)return;let n=t[e.type];if(n!==void 0){e.target=this;let i=n.slice(0);for(let r=0,o=i.length;r<o;r++)i[r].call(this,e);e.target=null}}},Mn=["00","01","02","03","04","05","06","07","08","09","0a","0b","0c","0d","0e","0f","10","11","12","13","14","15","16","17","18","19","1a","1b","1c","1d","1e","1f","20","21","22","23","24","25","26","27","28","29","2a","2b","2c","2d","2e","2f","30","31","32","33","34","35","36","37","38","39","3a","3b","3c","3d","3e","3f","40","41","42","43","44","45","46","47","48","49","4a","4b","4c","4d","4e","4f","50","51","52","53","54","55","56","57","58","59","5a","5b","5c","5d","5e","5f","60","61","62","63","64","65","66","67","68","69","6a","6b","6c","6d","6e","6f","70","71","72","73","74","75","76","77","78","79","7a","7b","7c","7d","7e","7f","80","81","82","83","84","85","86","87","88","89","8a","8b","8c","8d","8e","8f","90","91","92","93","94","95","96","97","98","99","9a","9b","9c","9d","9e","9f","a0","a1","a2","a3","a4","a5","a6","a7","a8","a9","aa","ab","ac","ad","ae","af","b0","b1","b2","b3","b4","b5","b6","b7","b8","b9","ba","bb","bc","bd","be","bf","c0","c1","c2","c3","c4","c5","c6","c7","c8","c9","ca","cb","cc","cd","ce","cf","d0","d1","d2","d3","d4","d5","d6","d7","d8","d9","da","db","dc","dd","de","df","e0","e1","e2","e3","e4","e5","e6","e7","e8","e9","ea","eb","ec","ed","ee","ef","f0","f1","f2","f3","f4","f5","f6","f7","f8","f9","fa","fb","fc","fd","fe","ff"],Ep=1234567,ua=Math.PI/180,rr=180/Math.PI;function Vi(){let s=Math.random()*4294967295|0,e=Math.random()*4294967295|0,t=Math.random()*4294967295|0,n=Math.random()*4294967295|0;return(Mn[s&255]+Mn[s>>8&255]+Mn[s>>16&255]+Mn[s>>24&255]+"-"+Mn[e&255]+Mn[e>>8&255]+"-"+Mn[e>>16&15|64]+Mn[e>>24&255]+"-"+Mn[t&63|128]+Mn[t>>8&255]+"-"+Mn[t>>16&255]+Mn[t>>24&255]+Mn[n&255]+Mn[n>>8&255]+Mn[n>>16&255]+Mn[n>>24&255]).toLowerCase()}function qe(s,e,t){return Math.max(e,Math.min(t,s))}function Cf(s,e){return(s%e+e)%e}function Ex(s,e,t,n,i){return n+(s-e)*(i-n)/(t-e)}function Ax(s,e,t){return s!==e?(t-s)/(e-s):0}function ha(s,e,t){return(1-t)*s+t*e}function Rx(s,e,t,n){return ha(s,e,1-Math.exp(-t*n))}function Cx(s,e=1){return e-Math.abs(Cf(s,e*2)-e)}function Px(s,e,t){return s<=e?0:s>=t?1:(s=(s-e)/(t-e),s*s*(3-2*s))}function Ix(s,e,t){return s<=e?0:s>=t?1:(s=(s-e)/(t-e),s*s*s*(s*(s*6-15)+10))}function Lx(s,e){return s+Math.floor(Math.random()*(e-s+1))}function Nx(s,e){return s+Math.random()*(e-s)}function Dx(s){return s*(.5-Math.random())}function Ux(s){s!==void 0&&(Ep=s);let e=Ep+=1831565813;return e=Math.imul(e^e>>>15,e|1),e^=e+Math.imul(e^e>>>7,e|61),((e^e>>>14)>>>0)/4294967296}function Fx(s){return s*ua}function Bx(s){return s*rr}function Ox(s){return s>0&&Number.isInteger(s)&&2**Math.round(Math.log2(s))===s}function zx(s){return Math.pow(2,Math.ceil(Math.log2(s)))}function Ja(s){return Math.pow(2,Math.floor(Math.log2(s)))}function kx(s,e,t,n,i){let r=Math.cos,o=Math.sin,a=r(t/2),l=o(t/2),c=r((e+n)/2),u=o((e+n)/2),h=r((e-n)/2),f=o((e-n)/2),d=r((n-e)/2),m=o((n-e)/2);switch(i){case"XYX":s.set(a*u,l*h,l*f,a*c);break;case"YZY":s.set(l*f,a*u,l*h,a*c);break;case"ZXZ":s.set(l*h,l*f,a*u,a*c);break;case"XZX":s.set(a*u,l*m,l*d,a*c);break;case"YXY":s.set(l*d,a*u,l*m,a*c);break;case"ZYZ":s.set(l*m,l*d,a*u,a*c);break;default:Ie("MathUtils: .setQuaternionFromProperEuler() encountered an unknown order: "+i)}}function mu(s){switch(s.constructor){case Uint32Array:return 4294967295;case Uint16Array:return 65535;case Uint8Array:case Uint8ClampedArray:return 255;case Int32Array:return 2147483647;case Int16Array:return 32767;case Int8Array:return 127;default:return}}function Pf(s,e){if(e.constructor===Float32Array||typeof Float16Array<"u"&&e.constructor===Float16Array)return s;let t=mu(e);if(t===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.max(s/t,-1)}function If(s,e){if(e.constructor===Float32Array||typeof Float16Array<"u"&&e.constructor===Float16Array)return s;let t=mu(e);if(t===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.round(s*t)}var fs={DEG2RAD:ua,RAD2DEG:rr,generateUUID:Vi,clamp:qe,euclideanModulo:Cf,mapLinear:Ex,inverseLerp:Ax,lerp:ha,damp:Rx,pingpong:Cx,smoothstep:Px,smootherstep:Ix,randInt:Lx,randFloat:Nx,randFloatSpread:Dx,seededRandom:Ux,degToRad:Fx,radToDeg:Bx,isPowerOfTwo:Ox,ceilPowerOfTwo:zx,floorPowerOfTwo:Ja,setQuaternionFromProperEuler:kx,normalize:If,denormalize:Pf},Ce=class{static{this.prototype.isVector2=!0}constructor(e=0,t=0){this.x=e,this.y=t}get width(){return this.x}set width(e){this.x=e}get height(){return this.y}set height(e){this.y=e}set(e,t){return this.x=e,this.y=t,this}setScalar(e){return this.x=e,this.y=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;default:throw new Error("THREE.Vector2: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;default:throw new Error("THREE.Vector2: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y)}copy(e){return this.x=e.x,this.y=e.y,this}add(e){return this.x+=e.x,this.y+=e.y,this}addScalar(e){return this.x+=e,this.y+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this}subScalar(e){return this.x-=e,this.y-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this}multiply(e){return this.x*=e.x,this.y*=e.y,this}multiplyScalar(e){return this.x*=e,this.y*=e,this}divide(e){return this.x/=e.x,this.y/=e.y,this}divideScalar(e){return this.multiplyScalar(1/e)}applyMatrix3(e){let t=this.x,n=this.y,i=e.elements;return this.x=i[0]*t+i[3]*n+i[6],this.y=i[1]*t+i[4]*n+i[7],this}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this}clamp(e,t){return this.x=qe(this.x,e.x,t.x),this.y=qe(this.y,e.y,t.y),this}clampScalar(e,t){return this.x=qe(this.x,e,t),this.y=qe(this.y,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(qe(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this}negate(){return this.x=-this.x,this.y=-this.y,this}dot(e){return this.x*e.x+this.y*e.y}cross(e){return this.x*e.y-this.y*e.x}lengthSq(){return this.x*this.x+this.y*this.y}length(){return Math.sqrt(this.x*this.x+this.y*this.y)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)}normalize(){return this.divideScalar(this.length()||1)}angle(){return Math.atan2(-this.y,-this.x)+Math.PI}angleTo(e){let t=Math.sqrt(this.lengthSq()*e.lengthSq());if(t===0)return Math.PI/2;let n=this.dot(e)/t;return Math.acos(qe(n,-1,1))}distanceTo(e){return Math.sqrt(this.distanceToSquared(e))}distanceToSquared(e){let t=this.x-e.x,n=this.y-e.y;return t*t+n*n}manhattanDistanceTo(e){return Math.abs(this.x-e.x)+Math.abs(this.y-e.y)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this}equals(e){return e.x===this.x&&e.y===this.y}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this}rotateAround(e,t){let n=Math.cos(t),i=Math.sin(t),r=this.x-e.x,o=this.y-e.y;return this.x=r*n-o*i+e.x,this.y=r*i+o*n+e.y,this}random(){return this.x=Math.random(),this.y=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y}},dt=class{constructor(e=0,t=0,n=0,i=1){this.isQuaternion=!0,this._x=e,this._y=t,this._z=n,this._w=i}static slerpFlat(e,t,n,i,r,o,a){let l=n[i+0],c=n[i+1],u=n[i+2],h=n[i+3],f=r[o+0],d=r[o+1],m=r[o+2],x=r[o+3];if(h!==x||l!==f||c!==d||u!==m){let p=l*f+c*d+u*m+h*x;p<0&&(f=-f,d=-d,m=-m,x=-x,p=-p);let g=1-a;if(p<.9995){let y=Math.acos(p),S=Math.sin(y);g=Math.sin(g*y)/S,a=Math.sin(a*y)/S,l=l*g+f*a,c=c*g+d*a,u=u*g+m*a,h=h*g+x*a}else{l=l*g+f*a,c=c*g+d*a,u=u*g+m*a,h=h*g+x*a;let y=1/Math.sqrt(l*l+c*c+u*u+h*h);l*=y,c*=y,u*=y,h*=y}}e[t]=l,e[t+1]=c,e[t+2]=u,e[t+3]=h}static multiplyQuaternionsFlat(e,t,n,i,r,o){let a=n[i],l=n[i+1],c=n[i+2],u=n[i+3],h=r[o],f=r[o+1],d=r[o+2],m=r[o+3];return e[t]=a*m+u*h+l*d-c*f,e[t+1]=l*m+u*f+c*h-a*d,e[t+2]=c*m+u*d+a*f-l*h,e[t+3]=u*m-a*h-l*f-c*d,e}get x(){return this._x}set x(e){this._x=e,this._onChangeCallback()}get y(){return this._y}set y(e){this._y=e,this._onChangeCallback()}get z(){return this._z}set z(e){this._z=e,this._onChangeCallback()}get w(){return this._w}set w(e){this._w=e,this._onChangeCallback()}set(e,t,n,i){return this._x=e,this._y=t,this._z=n,this._w=i,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._w)}copy(e){return this._x=e.x,this._y=e.y,this._z=e.z,this._w=e.w,this._onChangeCallback(),this}setFromEuler(e,t=!0){let n=e._x,i=e._y,r=e._z,o=e._order,a=Math.cos,l=Math.sin,c=a(n/2),u=a(i/2),h=a(r/2),f=l(n/2),d=l(i/2),m=l(r/2);switch(o){case"XYZ":this._x=f*u*h+c*d*m,this._y=c*d*h-f*u*m,this._z=c*u*m+f*d*h,this._w=c*u*h-f*d*m;break;case"YXZ":this._x=f*u*h+c*d*m,this._y=c*d*h-f*u*m,this._z=c*u*m-f*d*h,this._w=c*u*h+f*d*m;break;case"ZXY":this._x=f*u*h-c*d*m,this._y=c*d*h+f*u*m,this._z=c*u*m+f*d*h,this._w=c*u*h-f*d*m;break;case"ZYX":this._x=f*u*h-c*d*m,this._y=c*d*h+f*u*m,this._z=c*u*m-f*d*h,this._w=c*u*h+f*d*m;break;case"YZX":this._x=f*u*h+c*d*m,this._y=c*d*h+f*u*m,this._z=c*u*m-f*d*h,this._w=c*u*h-f*d*m;break;case"XZY":this._x=f*u*h-c*d*m,this._y=c*d*h-f*u*m,this._z=c*u*m+f*d*h,this._w=c*u*h+f*d*m;break;default:Ie("Quaternion: .setFromEuler() encountered an unknown order: "+o)}return t===!0&&this._onChangeCallback(),this}setFromAxisAngle(e,t){let n=t/2,i=Math.sin(n);return this._x=e.x*i,this._y=e.y*i,this._z=e.z*i,this._w=Math.cos(n),this._onChangeCallback(),this}setFromRotationMatrix(e){let t=e.elements,n=t[0],i=t[4],r=t[8],o=t[1],a=t[5],l=t[9],c=t[2],u=t[6],h=t[10],f=n+a+h;if(f>0){let d=.5/Math.sqrt(f+1);this._w=.25/d,this._x=(u-l)*d,this._y=(r-c)*d,this._z=(o-i)*d}else if(n>a&&n>h){let d=2*Math.sqrt(1+n-a-h);this._w=(u-l)/d,this._x=.25*d,this._y=(i+o)/d,this._z=(r+c)/d}else if(a>h){let d=2*Math.sqrt(1+a-n-h);this._w=(r-c)/d,this._x=(i+o)/d,this._y=.25*d,this._z=(l+u)/d}else{let d=2*Math.sqrt(1+h-n-a);this._w=(o-i)/d,this._x=(r+c)/d,this._y=(l+u)/d,this._z=.25*d}return this._onChangeCallback(),this}setFromUnitVectors(e,t){let n=e.dot(t)+1;return n<1e-8?(n=0,Math.abs(e.x)>Math.abs(e.z)?(this._x=-e.y,this._y=e.x,this._z=0,this._w=n):(this._x=0,this._y=-e.z,this._z=e.y,this._w=n)):(this._x=e.y*t.z-e.z*t.y,this._y=e.z*t.x-e.x*t.z,this._z=e.x*t.y-e.y*t.x,this._w=n),this.normalize()}angleTo(e){return 2*Math.acos(Math.abs(qe(this.dot(e),-1,1)))}rotateTowards(e,t){let n=this.angleTo(e);if(n===0)return this;let i=Math.min(1,t/n);return this.slerp(e,i),this}identity(){return this.set(0,0,0,1)}invert(){return this.conjugate()}conjugate(){return this._x*=-1,this._y*=-1,this._z*=-1,this._onChangeCallback(),this}dot(e){return this._x*e._x+this._y*e._y+this._z*e._z+this._w*e._w}lengthSq(){return this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w}length(){return Math.sqrt(this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w)}normalize(){let e=this.length();return e===0?(this._x=0,this._y=0,this._z=0,this._w=1):(e=1/e,this._x=this._x*e,this._y=this._y*e,this._z=this._z*e,this._w=this._w*e),this._onChangeCallback(),this}multiply(e){return this.multiplyQuaternions(this,e)}premultiply(e){return this.multiplyQuaternions(e,this)}multiplyQuaternions(e,t){let n=e._x,i=e._y,r=e._z,o=e._w,a=t._x,l=t._y,c=t._z,u=t._w;return this._x=n*u+o*a+i*c-r*l,this._y=i*u+o*l+r*a-n*c,this._z=r*u+o*c+n*l-i*a,this._w=o*u-n*a-i*l-r*c,this._onChangeCallback(),this}slerp(e,t){let n=e._x,i=e._y,r=e._z,o=e._w,a=this.dot(e);a<0&&(n=-n,i=-i,r=-r,o=-o,a=-a);let l=1-t;if(a<.9995){let c=Math.acos(a),u=Math.sin(c);l=Math.sin(l*c)/u,t=Math.sin(t*c)/u,this._x=this._x*l+n*t,this._y=this._y*l+i*t,this._z=this._z*l+r*t,this._w=this._w*l+o*t,this._onChangeCallback()}else this._x=this._x*l+n*t,this._y=this._y*l+i*t,this._z=this._z*l+r*t,this._w=this._w*l+o*t,this.normalize();return this}slerpQuaternions(e,t,n){return this.copy(e).slerp(t,n)}random(){let e=2*Math.PI*Math.random(),t=2*Math.PI*Math.random(),n=Math.random(),i=Math.sqrt(1-n),r=Math.sqrt(n);return this.set(i*Math.sin(e),i*Math.cos(e),r*Math.sin(t),r*Math.cos(t))}equals(e){return e._x===this._x&&e._y===this._y&&e._z===this._z&&e._w===this._w}fromArray(e,t=0){return this._x=e[t],this._y=e[t+1],this._z=e[t+2],this._w=e[t+3],this._onChangeCallback(),this}toArray(e=[],t=0){return e[t]=this._x,e[t+1]=this._y,e[t+2]=this._z,e[t+3]=this._w,e}fromBufferAttribute(e,t){return this._x=e.getX(t),this._y=e.getY(t),this._z=e.getZ(t),this._w=e.getW(t),this._onChangeCallback(),this}toJSON(){return this.toArray()}_onChange(e){return this._onChangeCallback=e,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._w}},N=class{static{this.prototype.isVector3=!0}constructor(e=0,t=0,n=0){this.x=e,this.y=t,this.z=n}set(e,t,n){return n===void 0&&(n=this.z),this.x=e,this.y=t,this.z=n,this}setScalar(e){return this.x=e,this.y=e,this.z=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setZ(e){return this.z=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;case 2:this.z=t;break;default:throw new Error("THREE.Vector3: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;case 2:return this.z;default:throw new Error("THREE.Vector3: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y,this.z)}copy(e){return this.x=e.x,this.y=e.y,this.z=e.z,this}add(e){return this.x+=e.x,this.y+=e.y,this.z+=e.z,this}addScalar(e){return this.x+=e,this.y+=e,this.z+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this.z=e.z+t.z,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this.z+=e.z*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this.z-=e.z,this}subScalar(e){return this.x-=e,this.y-=e,this.z-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this.z=e.z-t.z,this}multiply(e){return this.x*=e.x,this.y*=e.y,this.z*=e.z,this}multiplyScalar(e){return this.x*=e,this.y*=e,this.z*=e,this}multiplyVectors(e,t){return this.x=e.x*t.x,this.y=e.y*t.y,this.z=e.z*t.z,this}applyEuler(e){return this.applyQuaternion(Ap.setFromEuler(e))}applyAxisAngle(e,t){return this.applyQuaternion(Ap.setFromAxisAngle(e,t))}applyMatrix3(e){let t=this.x,n=this.y,i=this.z,r=e.elements;return this.x=r[0]*t+r[3]*n+r[6]*i,this.y=r[1]*t+r[4]*n+r[7]*i,this.z=r[2]*t+r[5]*n+r[8]*i,this}applyNormalMatrix(e){return this.applyMatrix3(e).normalize()}applyMatrix4(e){let t=this.x,n=this.y,i=this.z,r=e.elements,o=1/(r[3]*t+r[7]*n+r[11]*i+r[15]);return this.x=(r[0]*t+r[4]*n+r[8]*i+r[12])*o,this.y=(r[1]*t+r[5]*n+r[9]*i+r[13])*o,this.z=(r[2]*t+r[6]*n+r[10]*i+r[14])*o,this}applyQuaternion(e){let t=this.x,n=this.y,i=this.z,r=e.x,o=e.y,a=e.z,l=e.w,c=2*(o*i-a*n),u=2*(a*t-r*i),h=2*(r*n-o*t);return this.x=t+l*c+o*h-a*u,this.y=n+l*u+a*c-r*h,this.z=i+l*h+r*u-o*c,this}project(e){return this.applyMatrix4(e.matrixWorldInverse).applyMatrix4(e.projectionMatrix)}unproject(e){return this.applyMatrix4(e.projectionMatrixInverse).applyMatrix4(e.matrixWorld)}transformDirection(e){let t=this.x,n=this.y,i=this.z,r=e.elements;return this.x=r[0]*t+r[4]*n+r[8]*i,this.y=r[1]*t+r[5]*n+r[9]*i,this.z=r[2]*t+r[6]*n+r[10]*i,this.normalize()}divide(e){return this.x/=e.x,this.y/=e.y,this.z/=e.z,this}divideScalar(e){return this.multiplyScalar(1/e)}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this.z=Math.min(this.z,e.z),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this.z=Math.max(this.z,e.z),this}clamp(e,t){return this.x=qe(this.x,e.x,t.x),this.y=qe(this.y,e.y,t.y),this.z=qe(this.z,e.z,t.z),this}clampScalar(e,t){return this.x=qe(this.x,e,t),this.y=qe(this.y,e,t),this.z=qe(this.z,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(qe(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this}dot(e){return this.x*e.x+this.y*e.y+this.z*e.z}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)}normalize(){return this.divideScalar(this.length()||1)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this.z+=(e.z-this.z)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this.z=e.z+(t.z-e.z)*n,this}cross(e){return this.crossVectors(this,e)}crossVectors(e,t){let n=e.x,i=e.y,r=e.z,o=t.x,a=t.y,l=t.z;return this.x=i*l-r*a,this.y=r*o-n*l,this.z=n*a-i*o,this}projectOnVector(e){let t=e.lengthSq();if(t===0)return this.set(0,0,0);let n=e.dot(this)/t;return this.copy(e).multiplyScalar(n)}projectOnPlane(e){return Sh.copy(this).projectOnVector(e),this.sub(Sh)}reflect(e){return this.sub(Sh.copy(e).multiplyScalar(2*this.dot(e)))}angleTo(e){let t=Math.sqrt(this.lengthSq()*e.lengthSq());if(t===0)return Math.PI/2;let n=this.dot(e)/t;return Math.acos(qe(n,-1,1))}distanceTo(e){return Math.sqrt(this.distanceToSquared(e))}distanceToSquared(e){let t=this.x-e.x,n=this.y-e.y,i=this.z-e.z;return t*t+n*n+i*i}manhattanDistanceTo(e){return Math.abs(this.x-e.x)+Math.abs(this.y-e.y)+Math.abs(this.z-e.z)}setFromSpherical(e){return this.setFromSphericalCoords(e.radius,e.phi,e.theta)}setFromSphericalCoords(e,t,n){let i=Math.sin(t)*e;return this.x=i*Math.sin(n),this.y=Math.cos(t)*e,this.z=i*Math.cos(n),this}setFromCylindrical(e){return this.setFromCylindricalCoords(e.radius,e.theta,e.y)}setFromCylindricalCoords(e,t,n){return this.x=e*Math.sin(t),this.y=n,this.z=e*Math.cos(t),this}setFromMatrixPosition(e){let t=e.elements;return this.x=t[12],this.y=t[13],this.z=t[14],this}setFromMatrixScale(e){let t=this.setFromMatrixColumn(e,0).length(),n=this.setFromMatrixColumn(e,1).length(),i=this.setFromMatrixColumn(e,2).length();return this.x=t,this.y=n,this.z=i,this}setFromMatrixColumn(e,t){return this.fromArray(e.elements,t*4)}setFromMatrix3Column(e,t){return this.fromArray(e.elements,t*3)}setFromEuler(e){return this.x=e._x,this.y=e._y,this.z=e._z,this}setFromColor(e){return this.x=e.r,this.y=e.g,this.z=e.b,this}equals(e){return e.x===this.x&&e.y===this.y&&e.z===this.z}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this.z=e[t+2],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e[t+2]=this.z,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this.z=e.getZ(t),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this}randomDirection(){let e=Math.random()*Math.PI*2,t=Math.random()*2-1,n=Math.sqrt(1-t*t);return this.x=n*Math.cos(e),this.y=t,this.z=n*Math.sin(e),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z}},Sh=new N,Ap=new dt,Ge=class{static{this.prototype.isMatrix3=!0}constructor(e,t,n,i,r,o,a,l,c){this.elements=[1,0,0,0,1,0,0,0,1],e!==void 0&&this.set(e,t,n,i,r,o,a,l,c)}set(e,t,n,i,r,o,a,l,c){let u=this.elements;return u[0]=e,u[1]=i,u[2]=a,u[3]=t,u[4]=r,u[5]=l,u[6]=n,u[7]=o,u[8]=c,this}identity(){return this.set(1,0,0,0,1,0,0,0,1),this}copy(e){let t=this.elements,n=e.elements;return t[0]=n[0],t[1]=n[1],t[2]=n[2],t[3]=n[3],t[4]=n[4],t[5]=n[5],t[6]=n[6],t[7]=n[7],t[8]=n[8],this}extractBasis(e,t,n){return e.setFromMatrix3Column(this,0),t.setFromMatrix3Column(this,1),n.setFromMatrix3Column(this,2),this}setFromMatrix4(e){let t=e.elements;return this.set(t[0],t[4],t[8],t[1],t[5],t[9],t[2],t[6],t[10]),this}multiply(e){return this.multiplyMatrices(this,e)}premultiply(e){return this.multiplyMatrices(e,this)}multiplyMatrices(e,t){let n=e.elements,i=t.elements,r=this.elements,o=n[0],a=n[3],l=n[6],c=n[1],u=n[4],h=n[7],f=n[2],d=n[5],m=n[8],x=i[0],p=i[3],g=i[6],y=i[1],S=i[4],_=i[7],w=i[2],b=i[5],v=i[8];return r[0]=o*x+a*y+l*w,r[3]=o*p+a*S+l*b,r[6]=o*g+a*_+l*v,r[1]=c*x+u*y+h*w,r[4]=c*p+u*S+h*b,r[7]=c*g+u*_+h*v,r[2]=f*x+d*y+m*w,r[5]=f*p+d*S+m*b,r[8]=f*g+d*_+m*v,this}multiplyScalar(e){let t=this.elements;return t[0]*=e,t[3]*=e,t[6]*=e,t[1]*=e,t[4]*=e,t[7]*=e,t[2]*=e,t[5]*=e,t[8]*=e,this}determinant(){let e=this.elements,t=e[0],n=e[1],i=e[2],r=e[3],o=e[4],a=e[5],l=e[6],c=e[7],u=e[8];return t*o*u-t*a*c-n*r*u+n*a*l+i*r*c-i*o*l}invert(){let e=this.elements,t=e[0],n=e[1],i=e[2],r=e[3],o=e[4],a=e[5],l=e[6],c=e[7],u=e[8],h=u*o-a*c,f=a*l-u*r,d=c*r-o*l,m=t*h+n*f+i*d;if(m===0)return this.set(0,0,0,0,0,0,0,0,0);let x=1/m;return e[0]=h*x,e[1]=(i*c-u*n)*x,e[2]=(a*n-i*o)*x,e[3]=f*x,e[4]=(u*t-i*l)*x,e[5]=(i*r-a*t)*x,e[6]=d*x,e[7]=(n*l-c*t)*x,e[8]=(o*t-n*r)*x,this}transpose(){let e,t=this.elements;return e=t[1],t[1]=t[3],t[3]=e,e=t[2],t[2]=t[6],t[6]=e,e=t[5],t[5]=t[7],t[7]=e,this}getNormalMatrix(e){return this.setFromMatrix4(e).invert().transpose()}transposeIntoArray(e){let t=this.elements;return e[0]=t[0],e[1]=t[3],e[2]=t[6],e[3]=t[1],e[4]=t[4],e[5]=t[7],e[6]=t[2],e[7]=t[5],e[8]=t[8],this}setUvTransform(e,t,n,i,r,o,a){let l=Math.cos(r),c=Math.sin(r);return this.set(n*l,n*c,-n*(l*o+c*a)+o+e,-i*c,i*l,-i*(-c*o+l*a)+a+t,0,0,1),this}scale(e,t){return hi("Matrix3: .scale() is deprecated. Use .makeScale() instead."),this.premultiply(Mh.makeScale(e,t)),this}rotate(e){return hi("Matrix3: .rotate() is deprecated. Use .makeRotation() instead."),this.premultiply(Mh.makeRotation(-e)),this}translate(e,t){return hi("Matrix3: .translate() is deprecated. Use .makeTranslation() instead."),this.premultiply(Mh.makeTranslation(e,t)),this}makeTranslation(e,t){return e.isVector2?this.set(1,0,e.x,0,1,e.y,0,0,1):this.set(1,0,e,0,1,t,0,0,1),this}makeRotation(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,-n,0,n,t,0,0,0,1),this}makeScale(e,t){return this.set(e,0,0,0,t,0,0,0,1),this}equals(e){let t=this.elements,n=e.elements;for(let i=0;i<9;i++)if(t[i]!==n[i])return!1;return!0}fromArray(e,t=0){for(let n=0;n<9;n++)this.elements[n]=e[n+t];return this}toArray(e=[],t=0){let n=this.elements;return e[t]=n[0],e[t+1]=n[1],e[t+2]=n[2],e[t+3]=n[3],e[t+4]=n[4],e[t+5]=n[5],e[t+6]=n[6],e[t+7]=n[7],e[t+8]=n[8],e}clone(){return new this.constructor().fromArray(this.elements)}},Mh=new Ge,Rp=new Ge().set(.4123908,.3575843,.1804808,.212639,.7151687,.0721923,.0193308,.1191948,.9505322),Cp=new Ge().set(3.2409699,-1.5373832,-.4986108,-.9692436,1.8759675,.0415551,.0556301,-.203977,1.0569715);function Vx(){let s={enabled:!0,workingColorSpace:In,spaces:{},convert:function(i,r,o){return this.enabled===!1||r===o||!r||!o||(this.spaces[r].transfer===xt&&(i.r=ns(i.r),i.g=ns(i.g),i.b=ns(i.b)),this.spaces[r].primaries!==this.spaces[o].primaries&&(i.applyMatrix3(this.spaces[r].toXYZ),i.applyMatrix3(this.spaces[o].fromXYZ)),this.spaces[o].transfer===xt&&(i.r=$r(i.r),i.g=$r(i.g),i.b=$r(i.b))),i},workingToColorSpace:function(i,r){return this.convert(i,this.workingColorSpace,r)},colorSpaceToWorking:function(i,r){return this.convert(i,r,this.workingColorSpace)},getPrimaries:function(i){return this.spaces[i].primaries},getTransfer:function(i){return i===Bn?da:this.spaces[i].transfer},getToneMappingMode:function(i){return this.spaces[i].outputColorSpaceConfig.toneMappingMode||"standard"},getLuminanceCoefficients:function(i,r=this.workingColorSpace){return i.fromArray(this.spaces[r].luminanceCoefficients)},define:function(i){Object.assign(this.spaces,i)},_getMatrix:function(i,r,o){return i.copy(this.spaces[o].fromXYZ).multiply(this.spaces[r].toXYZ)},_getDrawingBufferColorSpace:function(i){return this.spaces[i].outputColorSpaceConfig.drawingBufferColorSpace},_getUnpackColorSpace:function(i=this.workingColorSpace){return this.spaces[i].workingColorSpaceConfig.unpackColorSpace}},e=[.64,.33,.3,.6,.15,.06],t=[.2126,.7152,.0722],n=[.3127,.329];return s.define({[In]:{primaries:e,whitePoint:n,transfer:da,toXYZ:Rp,fromXYZ:Cp,luminanceCoefficients:t,workingColorSpaceConfig:{unpackColorSpace:sn},outputColorSpaceConfig:{drawingBufferColorSpace:sn}},[sn]:{primaries:e,whitePoint:n,transfer:xt,toXYZ:Rp,fromXYZ:Cp,luminanceCoefficients:t,outputColorSpaceConfig:{drawingBufferColorSpace:sn}}}),s}var je=Vx();function ns(s){return s<.04045?s*.0773993808:Math.pow(s*.9478672986+.0521327014,2.4)}function $r(s){return s<.0031308?s*12.92:1.055*Math.pow(s,.41666)-.055}var Ur,cc=class{static getDataURL(e,t="image/png"){if(/^data:/i.test(e.src)||typeof HTMLCanvasElement>"u")return e.src;let n;if(e instanceof HTMLCanvasElement)n=e;else{Ur===void 0&&(Ur=to("canvas")),Ur.width=e.width,Ur.height=e.height;let i=Ur.getContext("2d");e instanceof ImageData?i.putImageData(e,0,0):i.drawImage(e,0,0,e.width,e.height),n=Ur}return n.toDataURL(t)}static sRGBToLinear(e){if(typeof HTMLImageElement<"u"&&e instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&e instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&e instanceof ImageBitmap){let t=to("canvas");t.width=e.width,t.height=e.height;let n=t.getContext("2d");n.drawImage(e,0,0,e.width,e.height);let i=n.getImageData(0,0,e.width,e.height),r=i.data;for(let o=0;o<r.length;o++)r[o]=ns(r[o]/255)*255;return n.putImageData(i,0,0),t}else if(e.data){let t=e.data.slice(0);for(let n=0;n<t.length;n++)t instanceof Uint8Array||t instanceof Uint8ClampedArray?t[n]=Math.floor(ns(t[n]/255)*255):t[n]=ns(t[n]);return{data:t,width:e.width,height:e.height}}else return Ie("ImageUtils.sRGBToLinear(): Unsupported image type. No color space conversion applied."),e}},Hx=0,io=class{constructor(e=null){this.isTextureSource=!0,Object.defineProperty(this,"id",{value:Hx++}),this.uuid=Vi(),this.data=e,this.dataReady=!0,this.version=0}getSize(e){let t=this.data;return typeof HTMLVideoElement<"u"&&t instanceof HTMLVideoElement?e.set(t.videoWidth,t.videoHeight,0):typeof VideoFrame<"u"&&t instanceof VideoFrame?e.set(t.displayWidth,t.displayHeight,0):t!==null?e.set(t.width||0,t.height||0,t.depth||0):e.set(0,0,0),e}set needsUpdate(e){e===!0&&this.version++}toJSON(e){let t=e===void 0||typeof e=="string";if(!t&&e.images[this.uuid]!==void 0)return e.images[this.uuid];let n={uuid:this.uuid,url:""},i=this.data;if(i!==null){let r;if(Array.isArray(i)){r=[];for(let o=0,a=i.length;o<a;o++)i[o].isDataTexture?r.push(bh(i[o].image)):r.push(bh(i[o]))}else r=bh(i);n.url=r}return t||(e.images[this.uuid]=n),n}};function bh(s){return typeof HTMLImageElement<"u"&&s instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&s instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&s instanceof ImageBitmap?cc.getDataURL(s):s.data?{data:Array.from(s.data),width:s.width,height:s.height,type:s.data.constructor.name}:(Ie("Texture: Unable to serialize Texture."),{})}var Gx=0,wh=new N,Wt=class s extends wi{constructor(e=s.DEFAULT_IMAGE,t=s.DEFAULT_MAPPING,n=ci,i=ci,r=Zt,o=Xn,a=di,l=Tn,c=s.DEFAULT_ANISOTROPY,u=Bn){super(),this.isTexture=!0,Object.defineProperty(this,"id",{value:Gx++}),this.uuid=Vi(),this.name="",this.source=new io(e),this.mipmaps=[],this.mapping=t,this.channel=0,this.wrapS=n,this.wrapT=i,this.magFilter=r,this.minFilter=o,this.anisotropy=c,this.format=a,this.internalFormat=null,this.type=l,this.offset=new Ce(0,0),this.repeat=new Ce(1,1),this.center=new Ce(0,0),this.rotation=0,this.matrixAutoUpdate=!0,this.matrix=new Ge,this.generateMipmaps=!0,this.mipmapsAutoUpdate=!0,this.premultiplyAlpha=!1,this.flipY=!0,this.unpackAlignment=4,this.colorSpace=u,this.userData={},this.updateRanges=[],this.version=0,this.onUpdate=null,this.renderTarget=null,this.isRenderTargetTexture=!1,this.isArrayTexture=!!(e&&e.depth&&e.depth>1),this.pmremVersion=0,this.isPMREMTexture=!1,this.normalized=!1}get width(){return this.source.getSize(wh).x}get height(){return this.source.getSize(wh).y}get depth(){return this.source.getSize(wh).z}get image(){return this.source.data}set image(e){this.source.data=e}updateMatrix(){this.matrix.setUvTransform(this.offset.x,this.offset.y,this.repeat.x,this.repeat.y,this.rotation,this.center.x,this.center.y)}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}clone(){return new this.constructor().copy(this)}copy(e){return this.name=e.name,this.source=e.source,this.mipmaps=e.mipmaps.slice(0),this.mapping=e.mapping,this.channel=e.channel,this.wrapS=e.wrapS,this.wrapT=e.wrapT,this.magFilter=e.magFilter,this.minFilter=e.minFilter,this.anisotropy=e.anisotropy,this.format=e.format,this.internalFormat=e.internalFormat,this.type=e.type,this.normalized=e.normalized,this.offset.copy(e.offset),this.repeat.copy(e.repeat),this.center.copy(e.center),this.rotation=e.rotation,this.matrixAutoUpdate=e.matrixAutoUpdate,this.matrix.copy(e.matrix),this.generateMipmaps=e.generateMipmaps,this.mipmapsAutoUpdate=e.mipmapsAutoUpdate,this.premultiplyAlpha=e.premultiplyAlpha,this.flipY=e.flipY,this.unpackAlignment=e.unpackAlignment,this.colorSpace=e.colorSpace,this.renderTarget=e.renderTarget,this.isRenderTargetTexture=e.isRenderTargetTexture,this.isPMREMTexture=e.isPMREMTexture,this.isArrayTexture=e.isArrayTexture,this.userData=JSON.parse(JSON.stringify(e.userData)),this.needsUpdate=!0,this}setValues(e){for(let t in e){let n=e[t];if(n===void 0){Ie(`Texture.setValues(): parameter '${t}' has value of undefined.`);continue}let i=this[t];if(i===void 0){Ie(`Texture.setValues(): property '${t}' does not exist.`);continue}i&&n&&i.isVector2&&n.isVector2||i&&n&&i.isVector3&&n.isVector3||i&&n&&i.isMatrix3&&n.isMatrix3?i.copy(n):this[t]=n}}toJSON(e){let t=e===void 0||typeof e=="string";if(!t&&e.textures[this.uuid]!==void 0)return e.textures[this.uuid];let n={metadata:{version:4.7,type:"Texture",generator:"Texture.toJSON"},uuid:this.uuid,name:this.name,image:this.source.toJSON(e).uuid,mapping:this.mapping,channel:this.channel,repeat:[this.repeat.x,this.repeat.y],offset:[this.offset.x,this.offset.y],center:[this.center.x,this.center.y],rotation:this.rotation,wrap:[this.wrapS,this.wrapT],format:this.format,internalFormat:this.internalFormat,type:this.type,normalized:this.normalized,colorSpace:this.colorSpace,minFilter:this.minFilter,magFilter:this.magFilter,anisotropy:this.anisotropy,flipY:this.flipY,generateMipmaps:this.generateMipmaps,mipmapsAutoUpdate:this.mipmapsAutoUpdate,premultiplyAlpha:this.premultiplyAlpha,unpackAlignment:this.unpackAlignment};return Object.keys(this.userData).length>0&&(n.userData=this.userData),t||(e.textures[this.uuid]=n),n}dispose(){this.dispatchEvent({type:"dispose"})}transformUv(e){if(this.mapping!==gf)return e;if(e.applyMatrix3(this.matrix),e.x<0||e.x>1)switch(this.wrapS){case an:e.x=e.x-Math.floor(e.x);break;case ci:e.x=e.x<0?0:1;break;case Qr:Math.abs(Math.floor(e.x)%2)===1?e.x=Math.ceil(e.x)-e.x:e.x=e.x-Math.floor(e.x);break}if(e.y<0||e.y>1)switch(this.wrapT){case an:e.y=e.y-Math.floor(e.y);break;case ci:e.y=e.y<0?0:1;break;case Qr:Math.abs(Math.floor(e.y)%2)===1?e.y=Math.ceil(e.y)-e.y:e.y=e.y-Math.floor(e.y);break}return this.flipY&&(e.y=1-e.y),e}set needsUpdate(e){e===!0&&(this.version++,this.source.needsUpdate=!0)}set needsPMREMUpdate(e){e===!0&&this.pmremVersion++}};Wt.DEFAULT_IMAGE=null;Wt.DEFAULT_MAPPING=gf;Wt.DEFAULT_ANISOTROPY=1;var tt=class{static{this.prototype.isVector4=!0}constructor(e=0,t=0,n=0,i=1){this.x=e,this.y=t,this.z=n,this.w=i}get width(){return this.z}set width(e){this.z=e}get height(){return this.w}set height(e){this.w=e}set(e,t,n,i){return this.x=e,this.y=t,this.z=n,this.w=i,this}setScalar(e){return this.x=e,this.y=e,this.z=e,this.w=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setZ(e){return this.z=e,this}setW(e){return this.w=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;case 2:this.z=t;break;case 3:this.w=t;break;default:throw new Error("THREE.Vector4: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;case 2:return this.z;case 3:return this.w;default:throw new Error("THREE.Vector4: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y,this.z,this.w)}copy(e){return this.x=e.x,this.y=e.y,this.z=e.z,this.w=e.w!==void 0?e.w:1,this}add(e){return this.x+=e.x,this.y+=e.y,this.z+=e.z,this.w+=e.w,this}addScalar(e){return this.x+=e,this.y+=e,this.z+=e,this.w+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this.z=e.z+t.z,this.w=e.w+t.w,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this.z+=e.z*t,this.w+=e.w*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this.z-=e.z,this.w-=e.w,this}subScalar(e){return this.x-=e,this.y-=e,this.z-=e,this.w-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this.z=e.z-t.z,this.w=e.w-t.w,this}multiply(e){return this.x*=e.x,this.y*=e.y,this.z*=e.z,this.w*=e.w,this}multiplyScalar(e){return this.x*=e,this.y*=e,this.z*=e,this.w*=e,this}applyMatrix4(e){let t=this.x,n=this.y,i=this.z,r=this.w,o=e.elements;return this.x=o[0]*t+o[4]*n+o[8]*i+o[12]*r,this.y=o[1]*t+o[5]*n+o[9]*i+o[13]*r,this.z=o[2]*t+o[6]*n+o[10]*i+o[14]*r,this.w=o[3]*t+o[7]*n+o[11]*i+o[15]*r,this}divide(e){return this.x/=e.x,this.y/=e.y,this.z/=e.z,this.w/=e.w,this}divideScalar(e){return this.multiplyScalar(1/e)}setAxisAngleFromQuaternion(e){let t=qe(e.w,-1,1);this.w=2*Math.acos(t);let n=Math.sqrt(1-t*t);return n<1e-4?(this.x=1,this.y=0,this.z=0):(this.x=e.x/n,this.y=e.y/n,this.z=e.z/n),this}setAxisAngleFromRotationMatrix(e){let t,n,i,r,l=e.elements,c=l[0],u=l[4],h=l[8],f=l[1],d=l[5],m=l[9],x=l[2],p=l[6],g=l[10];if(Math.abs(u-f)<.01&&Math.abs(h-x)<.01&&Math.abs(m-p)<.01){if(Math.abs(u+f)<.1&&Math.abs(h+x)<.1&&Math.abs(m+p)<.1&&Math.abs(c+d+g-3)<.1)return this.set(1,0,0,0),this;t=Math.PI;let S=(c+1)/2,_=(d+1)/2,w=(g+1)/2,b=(u+f)/4,v=(h+x)/4,M=(m+p)/4;return S>_&&S>w?S<.01?(n=0,i=.707106781,r=.707106781):(n=Math.sqrt(S),i=b/n,r=v/n):_>w?_<.01?(n=.707106781,i=0,r=.707106781):(i=Math.sqrt(_),n=b/i,r=M/i):w<.01?(n=.707106781,i=.707106781,r=0):(r=Math.sqrt(w),n=v/r,i=M/r),this.set(n,i,r,t),this}let y=Math.sqrt((p-m)*(p-m)+(h-x)*(h-x)+(f-u)*(f-u));return Math.abs(y)<.001&&(y=1),this.x=(p-m)/y,this.y=(h-x)/y,this.z=(f-u)/y,this.w=Math.acos((c+d+g-1)/2),this}setFromMatrixPosition(e){let t=e.elements;return this.x=t[12],this.y=t[13],this.z=t[14],this.w=t[15],this}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this.z=Math.min(this.z,e.z),this.w=Math.min(this.w,e.w),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this.z=Math.max(this.z,e.z),this.w=Math.max(this.w,e.w),this}clamp(e,t){return this.x=qe(this.x,e.x,t.x),this.y=qe(this.y,e.y,t.y),this.z=qe(this.z,e.z,t.z),this.w=qe(this.w,e.w,t.w),this}clampScalar(e,t){return this.x=qe(this.x,e,t),this.y=qe(this.y,e,t),this.z=qe(this.z,e,t),this.w=qe(this.w,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(qe(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this.w=Math.floor(this.w),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this.w=Math.ceil(this.w),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this.w=Math.round(this.w),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this.w=Math.trunc(this.w),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this.w=-this.w,this}dot(e){return this.x*e.x+this.y*e.y+this.z*e.z+this.w*e.w}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)+Math.abs(this.w)}normalize(){return this.divideScalar(this.length()||1)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this.z+=(e.z-this.z)*t,this.w+=(e.w-this.w)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this.z=e.z+(t.z-e.z)*n,this.w=e.w+(t.w-e.w)*n,this}equals(e){return e.x===this.x&&e.y===this.y&&e.z===this.z&&e.w===this.w}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this.z=e[t+2],this.w=e[t+3],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e[t+2]=this.z,e[t+3]=this.w,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this.z=e.getZ(t),this.w=e.getW(t),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this.w=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z,yield this.w}},uc=class extends wi{constructor(e=1,t=1,n={}){super(),n=Object.assign({generateMipmaps:!1,internalFormat:null,minFilter:Zt,depthBuffer:!0,stencilBuffer:!1,resolveColorBuffer:!0,resolveDepthBuffer:!0,resolveStencilBuffer:!0,storeMultisampledColorBuffer:!0,storeMultisampledDepthBuffer:!0,storeMultisampledStencilBuffer:!0,depthTexture:null,samples:0,count:1,depth:1,multiview:!1,useArrayDepthTexture:!1},n),this.isRenderTarget=!0,this.width=e,this.height=t,this.depth=n.depth,this.scissor=new tt(0,0,e,t),this.scissorTest=!1,this.viewport=new tt(0,0,e,t),this.textures=[];let i=n.count;for(let r=0;r<i;r++)this.textures[r]=new Wt({width:e,height:t,depth:n.depth}),this.textures[r].isRenderTargetTexture=!0,this.textures[r].renderTarget=this;this._setTextureOptions(n),this.depthBuffer=n.depthBuffer,this.stencilBuffer=n.stencilBuffer,this.resolveColorBuffer=n.resolveColorBuffer,this.resolveDepthBuffer=n.resolveDepthBuffer,this.resolveStencilBuffer=n.resolveStencilBuffer,this.storeMultisampledColorBuffer=n.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=n.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=n.storeMultisampledStencilBuffer,this._depthTexture=null,this.depthTexture=n.depthTexture,this.samples=n.samples,this.multiview=n.multiview,this.useArrayDepthTexture=n.useArrayDepthTexture}_setTextureOptions(e={}){let t={minFilter:Zt,generateMipmaps:!1,flipY:!1,internalFormat:null};e.mapping!==void 0&&(t.mapping=e.mapping),e.wrapS!==void 0&&(t.wrapS=e.wrapS),e.wrapT!==void 0&&(t.wrapT=e.wrapT),e.wrapR!==void 0&&(t.wrapR=e.wrapR),e.magFilter!==void 0&&(t.magFilter=e.magFilter),e.minFilter!==void 0&&(t.minFilter=e.minFilter),e.format!==void 0&&(t.format=e.format),e.type!==void 0&&(t.type=e.type),e.anisotropy!==void 0&&(t.anisotropy=e.anisotropy),e.colorSpace!==void 0&&(t.colorSpace=e.colorSpace),e.flipY!==void 0&&(t.flipY=e.flipY),e.generateMipmaps!==void 0&&(t.generateMipmaps=e.generateMipmaps),e.mipmapsAutoUpdate!==void 0&&(t.mipmapsAutoUpdate=e.mipmapsAutoUpdate),e.internalFormat!==void 0&&(t.internalFormat=e.internalFormat);for(let n=0;n<this.textures.length;n++)this.textures[n].setValues(t)}get texture(){return this.textures[0]}set texture(e){this.textures[0]=e}set depthTexture(e){this._depthTexture!==null&&this._depthTexture.renderTarget===this&&(this._depthTexture.renderTarget=null),e!==null&&e.renderTarget===null&&(e.renderTarget=this),this._depthTexture=e}get depthTexture(){return this._depthTexture}setSize(e,t,n=1){if(this.width!==e||this.height!==t||this.depth!==n){this.width=e,this.height=t,this.depth=n;for(let r=0,o=this.textures.length;r<o;r++){let a=this.textures[r],l=a.images?a.images[0]:a.image;l.width=e,l.height=t,l.depth=n,a.isData3DTexture!==!0&&(a.isArrayTexture=l.depth>1)}let i=this._depthTexture;this.textures.length===0&&i!==null&&i.renderTarget===this&&(i.image.width=e,i.image.height=t,i.image.depth=n),this.dispose()}this.viewport.set(0,0,e,t),this.scissor.set(0,0,e,t)}clone(){return new this.constructor().copy(this)}copy(e){this.width=e.width,this.height=e.height,this.depth=e.depth,this.scissor.copy(e.scissor),this.scissorTest=e.scissorTest,this.viewport.copy(e.viewport),this.textures.length=0;for(let t=0,n=e.textures.length;t<n;t++){this.textures[t]=e.textures[t].clone(),this.textures[t].isRenderTargetTexture=!0,this.textures[t].renderTarget=this;let i=Object.assign({},e.textures[t].image);this.textures[t].source=new io(i)}if(this.depthBuffer=e.depthBuffer,this.stencilBuffer=e.stencilBuffer,this.resolveColorBuffer=e.resolveColorBuffer,this.resolveDepthBuffer=e.resolveDepthBuffer,this.resolveStencilBuffer=e.resolveStencilBuffer,this.storeMultisampledColorBuffer=e.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=e.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=e.storeMultisampledStencilBuffer,e.depthTexture!==null)if(e.depthTexture.renderTarget===e){let t=e.depthTexture.clone();t.renderTarget=null,this.depthTexture=t}else this.depthTexture=e.depthTexture;else this.depthTexture=null;return this.samples=e.samples,this.multiview=e.multiview,this.useArrayDepthTexture=e.useArrayDepthTexture,this}dispose(){this.dispatchEvent({type:"dispose"})}},Ln=class extends uc{constructor(e=1,t=1,n={}){super(e,t,n),this.isWebGLRenderTarget=!0}},ma=class extends Wt{constructor(e=null,t=1,n=1,i=1){super(null),this.isDataArrayTexture=!0,this.image={data:e,width:t,height:n,depth:i},this.magFilter=Rt,this.minFilter=Rt,this.wrapR=ci,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1,this.layerUpdates=new Set}copy(e){return super.copy(e),this.wrapR=e.wrapR,this}addLayerUpdate(e){this.layerUpdates.add(e)}clearLayerUpdates(){this.layerUpdates.clear()}};var hc=class extends Wt{constructor(e=null,t=1,n=1,i=1){super(null),this.isData3DTexture=!0,this.image={data:e,width:t,height:n,depth:i},this.magFilter=Rt,this.minFilter=Rt,this.wrapR=ci,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}copy(e){return super.copy(e),this.wrapR=e.wrapR,this}};var Me=class s{static{this.prototype.isMatrix4=!0}constructor(e,t,n,i,r,o,a,l,c,u,h,f,d,m,x,p){this.elements=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],e!==void 0&&this.set(e,t,n,i,r,o,a,l,c,u,h,f,d,m,x,p)}set(e,t,n,i,r,o,a,l,c,u,h,f,d,m,x,p){let g=this.elements;return g[0]=e,g[4]=t,g[8]=n,g[12]=i,g[1]=r,g[5]=o,g[9]=a,g[13]=l,g[2]=c,g[6]=u,g[10]=h,g[14]=f,g[3]=d,g[7]=m,g[11]=x,g[15]=p,this}identity(){return this.set(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1),this}clone(){return new s().fromArray(this.elements)}copy(e){let t=this.elements,n=e.elements;return t[0]=n[0],t[1]=n[1],t[2]=n[2],t[3]=n[3],t[4]=n[4],t[5]=n[5],t[6]=n[6],t[7]=n[7],t[8]=n[8],t[9]=n[9],t[10]=n[10],t[11]=n[11],t[12]=n[12],t[13]=n[13],t[14]=n[14],t[15]=n[15],this}copyPosition(e){let t=this.elements,n=e.elements;return t[12]=n[12],t[13]=n[13],t[14]=n[14],this}setFromMatrix3(e){let t=e.elements;return this.set(t[0],t[3],t[6],0,t[1],t[4],t[7],0,t[2],t[5],t[8],0,0,0,0,1),this}extractBasis(e,t,n){return this.determinantAffine()===0?(e.set(1,0,0),t.set(0,1,0),n.set(0,0,1),this):(e.setFromMatrixColumn(this,0),t.setFromMatrixColumn(this,1),n.setFromMatrixColumn(this,2),this)}makeBasis(e,t,n){return this.set(e.x,t.x,n.x,0,e.y,t.y,n.y,0,e.z,t.z,n.z,0,0,0,0,1),this}extractRotation(e){if(e.determinantAffine()===0)return this.identity();let t=this.elements,n=e.elements,i=1/Fr.setFromMatrixColumn(e,0).length(),r=1/Fr.setFromMatrixColumn(e,1).length(),o=1/Fr.setFromMatrixColumn(e,2).length();return t[0]=n[0]*i,t[1]=n[1]*i,t[2]=n[2]*i,t[3]=0,t[4]=n[4]*r,t[5]=n[5]*r,t[6]=n[6]*r,t[7]=0,t[8]=n[8]*o,t[9]=n[9]*o,t[10]=n[10]*o,t[11]=0,t[12]=0,t[13]=0,t[14]=0,t[15]=1,this}makeRotationFromEuler(e){let t=this.elements,n=e.x,i=e.y,r=e.z,o=Math.cos(n),a=Math.sin(n),l=Math.cos(i),c=Math.sin(i),u=Math.cos(r),h=Math.sin(r);if(e.order==="XYZ"){let f=o*u,d=o*h,m=a*u,x=a*h;t[0]=l*u,t[4]=-l*h,t[8]=c,t[1]=d+m*c,t[5]=f-x*c,t[9]=-a*l,t[2]=x-f*c,t[6]=m+d*c,t[10]=o*l}else if(e.order==="YXZ"){let f=l*u,d=l*h,m=c*u,x=c*h;t[0]=f+x*a,t[4]=m*a-d,t[8]=o*c,t[1]=o*h,t[5]=o*u,t[9]=-a,t[2]=d*a-m,t[6]=x+f*a,t[10]=o*l}else if(e.order==="ZXY"){let f=l*u,d=l*h,m=c*u,x=c*h;t[0]=f-x*a,t[4]=-o*h,t[8]=m+d*a,t[1]=d+m*a,t[5]=o*u,t[9]=x-f*a,t[2]=-o*c,t[6]=a,t[10]=o*l}else if(e.order==="ZYX"){let f=o*u,d=o*h,m=a*u,x=a*h;t[0]=l*u,t[4]=m*c-d,t[8]=f*c+x,t[1]=l*h,t[5]=x*c+f,t[9]=d*c-m,t[2]=-c,t[6]=a*l,t[10]=o*l}else if(e.order==="YZX"){let f=o*l,d=o*c,m=a*l,x=a*c;t[0]=l*u,t[4]=x-f*h,t[8]=m*h+d,t[1]=h,t[5]=o*u,t[9]=-a*u,t[2]=-c*u,t[6]=d*h+m,t[10]=f-x*h}else if(e.order==="XZY"){let f=o*l,d=o*c,m=a*l,x=a*c;t[0]=l*u,t[4]=-h,t[8]=c*u,t[1]=f*h+x,t[5]=o*u,t[9]=d*h-m,t[2]=m*h-d,t[6]=a*u,t[10]=x*h+f}return t[3]=0,t[7]=0,t[11]=0,t[12]=0,t[13]=0,t[14]=0,t[15]=1,this}makeRotationFromQuaternion(e){return this.compose(Wx,e,Xx)}lookAt(e,t,n){let i=this.elements;return Zn.subVectors(e,t),Zn.lengthSq()===0&&(Zn.z=1),Zn.normalize(),Es.crossVectors(n,Zn),Es.lengthSq()===0&&(Math.abs(n.z)===1?Zn.x+=1e-4:Zn.z+=1e-4,Zn.normalize(),Es.crossVectors(n,Zn)),Es.normalize(),bl.crossVectors(Zn,Es),i[0]=Es.x,i[4]=bl.x,i[8]=Zn.x,i[1]=Es.y,i[5]=bl.y,i[9]=Zn.y,i[2]=Es.z,i[6]=bl.z,i[10]=Zn.z,this}multiply(e){return this.multiplyMatrices(this,e)}premultiply(e){return this.multiplyMatrices(e,this)}multiplyMatrices(e,t){let n=e.elements,i=t.elements,r=this.elements,o=n[0],a=n[4],l=n[8],c=n[12],u=n[1],h=n[5],f=n[9],d=n[13],m=n[2],x=n[6],p=n[10],g=n[14],y=n[3],S=n[7],_=n[11],w=n[15],b=i[0],v=i[4],M=i[8],A=i[12],T=i[1],C=i[5],P=i[9],I=i[13],D=i[2],B=i[6],k=i[10],V=i[14],Z=i[3],U=i[7],G=i[11],H=i[15];return r[0]=o*b+a*T+l*D+c*Z,r[4]=o*v+a*C+l*B+c*U,r[8]=o*M+a*P+l*k+c*G,r[12]=o*A+a*I+l*V+c*H,r[1]=u*b+h*T+f*D+d*Z,r[5]=u*v+h*C+f*B+d*U,r[9]=u*M+h*P+f*k+d*G,r[13]=u*A+h*I+f*V+d*H,r[2]=m*b+x*T+p*D+g*Z,r[6]=m*v+x*C+p*B+g*U,r[10]=m*M+x*P+p*k+g*G,r[14]=m*A+x*I+p*V+g*H,r[3]=y*b+S*T+_*D+w*Z,r[7]=y*v+S*C+_*B+w*U,r[11]=y*M+S*P+_*k+w*G,r[15]=y*A+S*I+_*V+w*H,this}multiplyScalar(e){let t=this.elements;return t[0]*=e,t[4]*=e,t[8]*=e,t[12]*=e,t[1]*=e,t[5]*=e,t[9]*=e,t[13]*=e,t[2]*=e,t[6]*=e,t[10]*=e,t[14]*=e,t[3]*=e,t[7]*=e,t[11]*=e,t[15]*=e,this}determinant(){let e=this.elements,t=e[0],n=e[4],i=e[8],r=e[12],o=e[1],a=e[5],l=e[9],c=e[13],u=e[2],h=e[6],f=e[10],d=e[14],m=e[3],x=e[7],p=e[11],g=e[15],y=l*d-c*f,S=a*d-c*h,_=a*f-l*h,w=o*d-c*u,b=o*f-l*u,v=o*h-a*u;return t*(x*y-p*S+g*_)-n*(m*y-p*w+g*b)+i*(m*S-x*w+g*v)-r*(m*_-x*b+p*v)}determinantAffine(){let e=this.elements,t=e[0],n=e[4],i=e[8],r=e[1],o=e[5],a=e[9],l=e[2],c=e[6],u=e[10];return t*(o*u-a*c)-n*(r*u-a*l)+i*(r*c-o*l)}transpose(){let e=this.elements,t;return t=e[1],e[1]=e[4],e[4]=t,t=e[2],e[2]=e[8],e[8]=t,t=e[6],e[6]=e[9],e[9]=t,t=e[3],e[3]=e[12],e[12]=t,t=e[7],e[7]=e[13],e[13]=t,t=e[11],e[11]=e[14],e[14]=t,this}setPosition(e,t,n){let i=this.elements;return e.isVector3?(i[12]=e.x,i[13]=e.y,i[14]=e.z):(i[12]=e,i[13]=t,i[14]=n),this}invert(){let e=this.elements,t=e[0],n=e[1],i=e[2],r=e[3],o=e[4],a=e[5],l=e[6],c=e[7],u=e[8],h=e[9],f=e[10],d=e[11],m=e[12],x=e[13],p=e[14],g=e[15],y=t*a-n*o,S=t*l-i*o,_=t*c-r*o,w=n*l-i*a,b=n*c-r*a,v=i*c-r*l,M=u*x-h*m,A=u*p-f*m,T=u*g-d*m,C=h*p-f*x,P=h*g-d*x,I=f*g-d*p,D=y*I-S*P+_*C+w*T-b*A+v*M;if(D===0)return this.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);let B=1/D;return e[0]=(a*I-l*P+c*C)*B,e[1]=(i*P-n*I-r*C)*B,e[2]=(x*v-p*b+g*w)*B,e[3]=(f*b-h*v-d*w)*B,e[4]=(l*T-o*I-c*A)*B,e[5]=(t*I-i*T+r*A)*B,e[6]=(p*_-m*v-g*S)*B,e[7]=(u*v-f*_+d*S)*B,e[8]=(o*P-a*T+c*M)*B,e[9]=(n*T-t*P-r*M)*B,e[10]=(m*b-x*_+g*y)*B,e[11]=(h*_-u*b-d*y)*B,e[12]=(a*A-o*C-l*M)*B,e[13]=(t*C-n*A+i*M)*B,e[14]=(x*S-m*w-p*y)*B,e[15]=(u*w-h*S+f*y)*B,this}scale(e){let t=this.elements,n=e.x,i=e.y,r=e.z;return t[0]*=n,t[4]*=i,t[8]*=r,t[1]*=n,t[5]*=i,t[9]*=r,t[2]*=n,t[6]*=i,t[10]*=r,t[3]*=n,t[7]*=i,t[11]*=r,this}getMaxScaleOnAxis(){let e=this.elements,t=e[0]*e[0]+e[1]*e[1]+e[2]*e[2],n=e[4]*e[4]+e[5]*e[5]+e[6]*e[6],i=e[8]*e[8]+e[9]*e[9]+e[10]*e[10];return Math.sqrt(Math.max(t,n,i))}makeTranslation(e,t,n){return e.isVector3?this.set(1,0,0,e.x,0,1,0,e.y,0,0,1,e.z,0,0,0,1):this.set(1,0,0,e,0,1,0,t,0,0,1,n,0,0,0,1),this}makeRotationX(e){let t=Math.cos(e),n=Math.sin(e);return this.set(1,0,0,0,0,t,-n,0,0,n,t,0,0,0,0,1),this}makeRotationY(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,0,n,0,0,1,0,0,-n,0,t,0,0,0,0,1),this}makeRotationZ(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,-n,0,0,n,t,0,0,0,0,1,0,0,0,0,1),this}makeRotationAxis(e,t){let n=Math.cos(t),i=Math.sin(t),r=1-n,o=e.x,a=e.y,l=e.z,c=r*o,u=r*a;return this.set(c*o+n,c*a-i*l,c*l+i*a,0,c*a+i*l,u*a+n,u*l-i*o,0,c*l-i*a,u*l+i*o,r*l*l+n,0,0,0,0,1),this}makeScale(e,t,n){return this.set(e,0,0,0,0,t,0,0,0,0,n,0,0,0,0,1),this}makeShear(e,t,n,i,r,o){return this.set(1,n,r,0,e,1,o,0,t,i,1,0,0,0,0,1),this}compose(e,t,n){let i=this.elements,r=t._x,o=t._y,a=t._z,l=t._w,c=r+r,u=o+o,h=a+a,f=r*c,d=r*u,m=r*h,x=o*u,p=o*h,g=a*h,y=l*c,S=l*u,_=l*h,w=n.x,b=n.y,v=n.z;return i[0]=(1-(x+g))*w,i[1]=(d+_)*w,i[2]=(m-S)*w,i[3]=0,i[4]=(d-_)*b,i[5]=(1-(f+g))*b,i[6]=(p+y)*b,i[7]=0,i[8]=(m+S)*v,i[9]=(p-y)*v,i[10]=(1-(f+x))*v,i[11]=0,i[12]=e.x,i[13]=e.y,i[14]=e.z,i[15]=1,this}decompose(e,t,n){let i=this.elements;e.x=i[12],e.y=i[13],e.z=i[14];let r=this.determinantAffine();if(r===0)return n.set(1,1,1),t.identity(),this;let o=Fr.set(i[0],i[1],i[2]).length(),a=Fr.set(i[4],i[5],i[6]).length(),l=Fr.set(i[8],i[9],i[10]).length();r<0&&(o=-o),_i.copy(this);let c=1/o,u=1/a,h=1/l;return _i.elements[0]*=c,_i.elements[1]*=c,_i.elements[2]*=c,_i.elements[4]*=u,_i.elements[5]*=u,_i.elements[6]*=u,_i.elements[8]*=h,_i.elements[9]*=h,_i.elements[10]*=h,t.setFromRotationMatrix(_i),n.x=o,n.y=a,n.z=l,this}makePerspective(e,t,n,i,r,o,a=ui,l=!1){let c=this.elements,u=2*r/(t-e),h=2*r/(n-i),f=(t+e)/(t-e),d=(n+i)/(n-i),m,x;if(l)m=r/(o-r),x=o*r/(o-r);else if(a===ui)m=-(o+r)/(o-r),x=-2*o*r/(o-r);else if(a===eo)m=-o/(o-r),x=-o*r/(o-r);else throw new Error("THREE.Matrix4.makePerspective(): Invalid coordinate system: "+a);return c[0]=u,c[4]=0,c[8]=f,c[12]=0,c[1]=0,c[5]=h,c[9]=d,c[13]=0,c[2]=0,c[6]=0,c[10]=m,c[14]=x,c[3]=0,c[7]=0,c[11]=-1,c[15]=0,this}makeOrthographic(e,t,n,i,r,o,a=ui,l=!1){let c=this.elements,u=2/(t-e),h=2/(n-i),f=-(t+e)/(t-e),d=-(n+i)/(n-i),m,x;if(l)m=1/(o-r),x=o/(o-r);else if(a===ui)m=-2/(o-r),x=-(o+r)/(o-r);else if(a===eo)m=-1/(o-r),x=-r/(o-r);else throw new Error("THREE.Matrix4.makeOrthographic(): Invalid coordinate system: "+a);return c[0]=u,c[4]=0,c[8]=0,c[12]=f,c[1]=0,c[5]=h,c[9]=0,c[13]=d,c[2]=0,c[6]=0,c[10]=m,c[14]=x,c[3]=0,c[7]=0,c[11]=0,c[15]=1,this}equals(e){let t=this.elements,n=e.elements;for(let i=0;i<16;i++)if(t[i]!==n[i])return!1;return!0}fromArray(e,t=0){for(let n=0;n<16;n++)this.elements[n]=e[n+t];return this}toArray(e=[],t=0){let n=this.elements;return e[t]=n[0],e[t+1]=n[1],e[t+2]=n[2],e[t+3]=n[3],e[t+4]=n[4],e[t+5]=n[5],e[t+6]=n[6],e[t+7]=n[7],e[t+8]=n[8],e[t+9]=n[9],e[t+10]=n[10],e[t+11]=n[11],e[t+12]=n[12],e[t+13]=n[13],e[t+14]=n[14],e[t+15]=n[15],e}},Fr=new N,_i=new Me,Wx=new N(0,0,0),Xx=new N(1,1,1),Es=new N,bl=new N,Zn=new N,Pp=new Me,Ip=new dt,$n=class s{constructor(e=0,t=0,n=0,i=s.DEFAULT_ORDER){this.isEuler=!0,this._x=e,this._y=t,this._z=n,this._order=i}get x(){return this._x}set x(e){this._x=e,this._onChangeCallback()}get y(){return this._y}set y(e){this._y=e,this._onChangeCallback()}get z(){return this._z}set z(e){this._z=e,this._onChangeCallback()}get order(){return this._order}set order(e){this._order=e,this._onChangeCallback()}set(e,t,n,i=this._order){return this._x=e,this._y=t,this._z=n,this._order=i,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._order)}copy(e){return this._x=e._x,this._y=e._y,this._z=e._z,this._order=e._order,this._onChangeCallback(),this}setFromRotationMatrix(e,t=this._order,n=!0){let i=e.elements,r=i[0],o=i[4],a=i[8],l=i[1],c=i[5],u=i[9],h=i[2],f=i[6],d=i[10];switch(t){case"XYZ":this._y=Math.asin(qe(a,-1,1)),Math.abs(a)<.9999999?(this._x=Math.atan2(-u,d),this._z=Math.atan2(-o,r)):(this._x=Math.atan2(f,c),this._z=0);break;case"YXZ":this._x=Math.asin(-qe(u,-1,1)),Math.abs(u)<.9999999?(this._y=Math.atan2(a,d),this._z=Math.atan2(l,c)):(this._y=Math.atan2(-h,r),this._z=0);break;case"ZXY":this._x=Math.asin(qe(f,-1,1)),Math.abs(f)<.9999999?(this._y=Math.atan2(-h,d),this._z=Math.atan2(-o,c)):(this._y=0,this._z=Math.atan2(l,r));break;case"ZYX":this._y=Math.asin(-qe(h,-1,1)),Math.abs(h)<.9999999?(this._x=Math.atan2(f,d),this._z=Math.atan2(l,r)):(this._x=0,this._z=Math.atan2(-o,c));break;case"YZX":this._z=Math.asin(qe(l,-1,1)),Math.abs(l)<.9999999?(this._x=Math.atan2(-u,c),this._y=Math.atan2(-h,r)):(this._x=0,this._y=Math.atan2(a,d));break;case"XZY":this._z=Math.asin(-qe(o,-1,1)),Math.abs(o)<.9999999?(this._x=Math.atan2(f,c),this._y=Math.atan2(a,r)):(this._x=Math.atan2(-u,d),this._y=0);break;default:Ie("Euler: .setFromRotationMatrix() encountered an unknown order: "+t)}return this._order=t,n===!0&&this._onChangeCallback(),this}setFromQuaternion(e,t,n){return Pp.makeRotationFromQuaternion(e),this.setFromRotationMatrix(Pp,t,n)}setFromVector3(e,t=this._order){return this.set(e.x,e.y,e.z,t)}reorder(e){return Ip.setFromEuler(this),this.setFromQuaternion(Ip,e)}equals(e){return e._x===this._x&&e._y===this._y&&e._z===this._z&&e._order===this._order}fromArray(e){return this._x=e[0],this._y=e[1],this._z=e[2],e[3]!==void 0&&(this._order=e[3]),this._onChangeCallback(),this}toArray(e=[],t=0){return e[t]=this._x,e[t+1]=this._y,e[t+2]=this._z,e[t+3]=this._order,e}_onChange(e){return this._onChangeCallback=e,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._order}};$n.DEFAULT_ORDER="XYZ";var ga=class{constructor(){this.mask=1}set(e){this.mask=(1<<e|0)>>>0}enable(e){this.mask|=1<<e|0}enableAll(){this.mask=-1}toggle(e){this.mask^=1<<e|0}disable(e){this.mask&=~(1<<e|0)}disableAll(){this.mask=0}test(e){return(this.mask&e.mask)!==0}isEnabled(e){return(this.mask&(1<<e|0))!==0}},qx=0,Lp=new N,Br=new dt,Ji=new Me,wl=new N,ea=new N,Yx=new N,Kx=new dt,Np=new N(1,0,0),Dp=new N(0,1,0),Up=new N(0,0,1),Fp={type:"added"},Zx={type:"removed"},Or={type:"childadded",child:null},Th={type:"childremoved",child:null},Eh=!0,Ah=!0,Xt=class s extends wi{constructor(){super(),this.isObject3D=!0,Object.defineProperty(this,"id",{value:qx++}),this.uuid=Vi(),this.name="",this.type="Object3D",this.parent=null,this.children=[],this.up=s.DEFAULT_UP.clone();let e=new N,t=new $n,n=new dt,i=new N(1,1,1);function r(){n.setFromEuler(t,!1)}function o(){t.setFromQuaternion(n,void 0,!1)}t._onChange(r),n._onChange(o),Object.defineProperties(this,{position:{configurable:!0,enumerable:!0,value:e},rotation:{configurable:!0,enumerable:!0,value:t},quaternion:{configurable:!0,enumerable:!0,value:n},scale:{configurable:!0,enumerable:!0,value:i},modelViewMatrix:{value:new Me},normalMatrix:{value:new Ge}}),this.matrix=new Me,this.matrixWorld=new Me,this.matrixAutoUpdate=Eh,this.matrixWorldAutoUpdate=Ah,this.matrixWorldNeedsUpdate=!1,this.layers=new ga,this.visible=!0,this.castShadow=!1,this.receiveShadow=!1,this.frustumCulled=!0,this.renderOrder=0,this.animations=[],this.customDepthMaterial=void 0,this.customDistanceMaterial=void 0,this.static=!1,this.userData={},this.pivot=null}onBeforeShadow(){}onAfterShadow(){}onBeforeRender(){}onAfterRender(){}applyMatrix4(e){this.matrixAutoUpdate&&this.updateMatrix(),this.matrix.premultiply(e),this.matrix.decompose(this.position,this.quaternion,this.scale),this.pivot!==null&&this.position.copy(this.pivot).applyMatrix4(this.matrix).sub(this.pivot)}applyQuaternion(e){return this.quaternion.premultiply(e),this}setRotationFromAxisAngle(e,t){this.quaternion.setFromAxisAngle(e,t)}setRotationFromEuler(e){this.quaternion.setFromEuler(e,!0)}setRotationFromMatrix(e){this.quaternion.setFromRotationMatrix(e)}setRotationFromQuaternion(e){this.quaternion.copy(e)}rotateOnAxis(e,t){return Br.setFromAxisAngle(e,t),this.quaternion.multiply(Br),this}rotateOnWorldAxis(e,t){return Br.setFromAxisAngle(e,t),this.quaternion.premultiply(Br),this}rotateX(e){return this.rotateOnAxis(Np,e)}rotateY(e){return this.rotateOnAxis(Dp,e)}rotateZ(e){return this.rotateOnAxis(Up,e)}translateOnAxis(e,t){return Lp.copy(e).applyQuaternion(this.quaternion),this.position.add(Lp.multiplyScalar(t)),this}translateX(e){return this.translateOnAxis(Np,e)}translateY(e){return this.translateOnAxis(Dp,e)}translateZ(e){return this.translateOnAxis(Up,e)}localToWorld(e){return this.updateWorldMatrix(!0,!1),e.applyMatrix4(this.matrixWorld)}worldToLocal(e){return this.updateWorldMatrix(!0,!1),e.applyMatrix4(Ji.copy(this.matrixWorld).invert())}lookAt(e,t,n){e.isVector3?wl.copy(e):wl.set(e,t,n);let i=this.parent;this.updateWorldMatrix(!0,!1),ea.setFromMatrixPosition(this.matrixWorld),this.isCamera||this.isLight?Ji.lookAt(ea,wl,this.up):Ji.lookAt(wl,ea,this.up),this.quaternion.setFromRotationMatrix(Ji),i&&(Ji.extractRotation(i.matrixWorld),Br.setFromRotationMatrix(Ji),this.quaternion.premultiply(Br.invert()))}add(e){if(arguments.length>1){for(let t=0;t<arguments.length;t++)this.add(arguments[t]);return this}return e===this?(ze("Object3D.add: object can't be added as a child of itself.",e),this):(e&&e.isObject3D?(e.removeFromParent(),e.parent=this,this.children.push(e),e.dispatchEvent(Fp),Or.child=e,this.dispatchEvent(Or),Or.child=null):ze("Object3D.add: object not an instance of THREE.Object3D.",e),this)}remove(e){if(arguments.length>1){for(let n=0;n<arguments.length;n++)this.remove(arguments[n]);return this}let t=this.children.indexOf(e);return t!==-1&&(e.parent=null,this.children.splice(t,1),e.dispatchEvent(Zx),Th.child=e,this.dispatchEvent(Th),Th.child=null),this}removeFromParent(){let e=this.parent;return e!==null&&e.remove(this),this}clear(){return this.remove(...this.children)}attach(e){return this.updateWorldMatrix(!0,!1),Ji.copy(this.matrixWorld).invert(),e.parent!==null&&(e.parent.updateWorldMatrix(!0,!1),Ji.multiply(e.parent.matrixWorld)),e.applyMatrix4(Ji),e.removeFromParent(),e.parent=this,this.children.push(e),e.updateWorldMatrix(!1,!0),e.dispatchEvent(Fp),Or.child=e,this.dispatchEvent(Or),Or.child=null,this}getObjectById(e){return this.getObjectByProperty("id",e)}getObjectByName(e){return this.getObjectByProperty("name",e)}getObjectByProperty(e,t){if(this[e]===t)return this;for(let n=0,i=this.children.length;n<i;n++){let o=this.children[n].getObjectByProperty(e,t);if(o!==void 0)return o}}getObjectsByProperty(e,t,n=[]){this[e]===t&&n.push(this);let i=this.children;for(let r=0,o=i.length;r<o;r++)i[r].getObjectsByProperty(e,t,n);return n}getWorldPosition(e){return this.updateWorldMatrix(!0,!1),e.setFromMatrixPosition(this.matrixWorld)}getWorldQuaternion(e){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(ea,e,Yx),e}getWorldScale(e){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(ea,Kx,e),e}getWorldDirection(e){this.updateWorldMatrix(!0,!1);let t=this.matrixWorld.elements;return e.set(t[8],t[9],t[10]).normalize()}raycast(){}intersectsFrustum(){return!0}traverse(e){e(this);let t=this.children;for(let n=0,i=t.length;n<i;n++)t[n].traverse(e)}traverseVisible(e){if(this.visible===!1)return;e(this);let t=this.children;for(let n=0,i=t.length;n<i;n++)t[n].traverseVisible(e)}traverseAncestors(e){let t=this.parent;t!==null&&(e(t),t.traverseAncestors(e))}updateMatrix(){this.matrix.compose(this.position,this.quaternion,this.scale);let e=this.pivot;if(e!==null){let t=e.x,n=e.y,i=e.z,r=this.matrix.elements;r[12]+=t-r[0]*t-r[4]*n-r[8]*i,r[13]+=n-r[1]*t-r[5]*n-r[9]*i,r[14]+=i-r[2]*t-r[6]*n-r[10]*i}this.matrixWorldNeedsUpdate=!0}updateMatrixWorld(e){this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||e)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,e=!0);let t=this.children;for(let n=0,i=t.length;n<i;n++)t[n].updateMatrixWorld(e)}updateWorldMatrix(e,t,n=!1){let i=this.parent;if(e===!0&&i!==null&&i.updateWorldMatrix(!0,!1)===!0&&(n=!0),this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||n)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,n=!0),t===!0){let r=this.children;for(let o=0,a=r.length;o<a;o++)r[o].updateWorldMatrix(!1,!0,n)}return n}toJSON(e){let t=e===void 0||typeof e=="string",n={};t&&(e={geometries:{},materials:{},textures:{},images:{},shapes:{},skeletons:{},animations:{},nodes:{}},n.metadata={version:4.7,type:"Object",generator:"Object3D.toJSON"});let i={};i.uuid=this.uuid,i.type=this.type,i.name=this.name,i.castShadow=this.castShadow,i.receiveShadow=this.receiveShadow,i.visible=this.visible,i.frustumCulled=this.frustumCulled,i.renderOrder=this.renderOrder,i.static=this.static,i.matrixAutoUpdate=this.matrixAutoUpdate,i.matrixWorldAutoUpdate=this.matrixWorldAutoUpdate,Object.keys(this.userData).length>0&&(i.userData=this.userData),i.layers=this.layers.mask,i.matrix=this.matrix.toArray(),i.up=this.up.toArray(),this.pivot!==null&&(i.pivot=this.pivot.toArray()),this.morphTargetDictionary!==void 0&&(i.morphTargetDictionary=Object.assign({},this.morphTargetDictionary)),this.morphTargetInfluences!==void 0&&(i.morphTargetInfluences=this.morphTargetInfluences.slice()),this.isMesh&&(i.count=this.count),this.isInstancedMesh&&(i.type="InstancedMesh",i.instanceMatrix=this.instanceMatrix.toJSON(),this.instanceColor!==null&&(i.instanceColor=this.instanceColor.toJSON()),this.morphTexture!==null&&(i.morphTexture=this.morphTexture.toJSON(e))),this.isBatchedMesh&&(i.type="BatchedMesh",i.perObjectFrustumCulled=this.perObjectFrustumCulled,i.sortObjects=this.sortObjects,i.drawRanges=this._drawRanges,i.reservedRanges=this._reservedRanges,i.geometryInfo=this._geometryInfo.map(a=>({...a,boundingBox:a.boundingBox?a.boundingBox.toJSON():void 0,boundingSphere:a.boundingSphere?a.boundingSphere.toJSON():void 0})),i.instanceInfo=this._instanceInfo.map(a=>({...a})),i.availableInstanceIds=this._availableInstanceIds.slice(),i.availableGeometryIds=this._availableGeometryIds.slice(),i.nextIndexStart=this._nextIndexStart,i.nextVertexStart=this._nextVertexStart,i.geometryCount=this._geometryCount,i.maxInstanceCount=this._maxInstanceCount,i.maxVertexCount=this._maxVertexCount,i.maxIndexCount=this._maxIndexCount,i.geometryInitialized=this._geometryInitialized,i.matricesTexture=this._matricesTexture.toJSON(e),i.indirectTexture=this._indirectTexture.toJSON(e),this._colorsTexture!==null&&(i.colorsTexture=this._colorsTexture.toJSON(e)),this.boundingSphere!==null&&(i.boundingSphere=this.boundingSphere.toJSON()),this.boundingBox!==null&&(i.boundingBox=this.boundingBox.toJSON()));function r(a,l){return a[l.uuid]===void 0&&(a[l.uuid]=l.toJSON(e)),l.uuid}if(this.isScene)this.background&&(this.background.isColor?i.background=this.background.toJSON():this.background.isTexture&&(i.background=this.background.toJSON(e).uuid)),this.environment&&this.environment.isTexture&&this.environment.isRenderTargetTexture!==!0&&(i.environment=this.environment.toJSON(e).uuid);else if(this.isMesh||this.isLine||this.isPoints){i.geometry=r(e.geometries,this.geometry);let a=this.geometry.parameters;if(a!==void 0&&a.shapes!==void 0){let l=a.shapes;if(Array.isArray(l))for(let c=0,u=l.length;c<u;c++){let h=l[c];r(e.shapes,h)}else r(e.shapes,l)}}if(this.isSkinnedMesh&&(i.bindMode=this.bindMode,i.bindMatrix=this.bindMatrix.toArray(),this.skeleton!==void 0&&(r(e.skeletons,this.skeleton),i.skeleton=this.skeleton.uuid)),this.material!==void 0)if(Array.isArray(this.material)){let a=[];for(let l=0,c=this.material.length;l<c;l++)a.push(r(e.materials,this.material[l]));i.material=a}else i.material=r(e.materials,this.material);if(this.children.length>0){i.children=[];for(let a=0;a<this.children.length;a++)i.children.push(this.children[a].toJSON(e).object)}if(this.animations.length>0){i.animations=[];for(let a=0;a<this.animations.length;a++){let l=this.animations[a];i.animations.push(r(e.animations,l))}}if(t){let a=o(e.geometries),l=o(e.materials),c=o(e.textures),u=o(e.images),h=o(e.shapes),f=o(e.skeletons),d=o(e.animations),m=o(e.nodes);a.length>0&&(n.geometries=a),l.length>0&&(n.materials=l),c.length>0&&(n.textures=c),u.length>0&&(n.images=u),h.length>0&&(n.shapes=h),f.length>0&&(n.skeletons=f),d.length>0&&(n.animations=d),m.length>0&&(n.nodes=m)}return n.object=i,n;function o(a){let l=[];for(let c in a){let u=a[c];delete u.metadata,l.push(u)}return l}}clone(e){return new this.constructor().copy(this,e)}copy(e,t=!0){if(this.name=e.name,this.up.copy(e.up),this.position.copy(e.position),this.rotation.order=e.rotation.order,this.quaternion.copy(e.quaternion),this.scale.copy(e.scale),this.pivot=e.pivot!==null?e.pivot.clone():null,this.matrix.copy(e.matrix),this.matrixWorld.copy(e.matrixWorld),this.matrixAutoUpdate=e.matrixAutoUpdate,this.matrixWorldAutoUpdate=e.matrixWorldAutoUpdate,this.matrixWorldNeedsUpdate=e.matrixWorldNeedsUpdate,this.layers.mask=e.layers.mask,this.visible=e.visible,this.castShadow=e.castShadow,this.receiveShadow=e.receiveShadow,this.frustumCulled=e.frustumCulled,this.renderOrder=e.renderOrder,this.static=e.static,this.animations=e.animations.slice(),this.userData=JSON.parse(JSON.stringify(e.userData)),t===!0)for(let n=0;n<e.children.length;n++){let i=e.children[n];this.add(i.clone())}return this}dispose(){this.dispatchEvent({type:"dispose"})}static get DEFAULT_MATRIX_AUTO_UPDATE(){return hi('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),Eh}static set DEFAULT_MATRIX_AUTO_UPDATE(e){hi('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),Eh=e}static get DEFAULT_MATRIX_WORLD_AUTO_UPDATE(){return hi('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),Ah}static set DEFAULT_MATRIX_WORLD_AUTO_UPDATE(e){hi('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),Ah=e}};Xt.DEFAULT_UP=new N(0,1,0);var on=class extends Xt{constructor(){super(),this.isGroup=!0,this.type="Group"}},Jx={type:"move"},so=class{constructor(){this._targetRay=null,this._grip=null,this._hand=null}getHandSpace(){return this._hand===null&&(this._hand=new on,this._hand.matrixAutoUpdate=!1,this._hand.visible=!1,this._hand.joints={},this._hand.inputState={pinching:!1}),this._hand}getTargetRaySpace(){return this._targetRay===null&&(this._targetRay=new on,this._targetRay.matrixAutoUpdate=!1,this._targetRay.visible=!1,this._targetRay.hasLinearVelocity=!1,this._targetRay.linearVelocity=new N,this._targetRay.hasAngularVelocity=!1,this._targetRay.angularVelocity=new N),this._targetRay}getGripSpace(){return this._grip===null&&(this._grip=new on,this._grip.matrixAutoUpdate=!1,this._grip.visible=!1,this._grip.hasLinearVelocity=!1,this._grip.linearVelocity=new N,this._grip.hasAngularVelocity=!1,this._grip.angularVelocity=new N,this._grip.eventsEnabled=!1),this._grip}dispatchEvent(e){return this._targetRay!==null&&this._targetRay.dispatchEvent(e),this._grip!==null&&this._grip.dispatchEvent(e),this._hand!==null&&this._hand.dispatchEvent(e),this}connect(e){if(e&&e.hand){let t=this._hand;if(t)for(let n of e.hand.values())this._getHandJoint(t,n)}return this.dispatchEvent({type:"connected",data:e}),this}disconnect(e){return this.dispatchEvent({type:"disconnected",data:e}),this._targetRay!==null&&(this._targetRay.visible=!1),this._grip!==null&&(this._grip.visible=!1),this._hand!==null&&(this._hand.visible=!1),this}update(e,t,n){let i=null,r=null,o=null,a=this._targetRay,l=this._grip,c=this._hand;if(e&&t.session.visibilityState!=="visible-blurred"){if(c&&e.hand){o=!0;for(let x of e.hand.values()){let p=t.getJointPose(x,n),g=this._getHandJoint(c,x);p!==null&&(g.matrix.fromArray(p.transform.matrix),g.matrix.decompose(g.position,g.quaternion,g.scale),g.matrixWorldNeedsUpdate=!0,g.jointRadius=p.radius),g.visible=p!==null}let u=c.joints["index-finger-tip"],h=c.joints["thumb-tip"],f=u.position.distanceTo(h.position),d=.02,m=.005;c.inputState.pinching&&f>d+m?(c.inputState.pinching=!1,this.dispatchEvent({type:"pinchend",handedness:e.handedness,target:this})):!c.inputState.pinching&&f<=d-m&&(c.inputState.pinching=!0,this.dispatchEvent({type:"pinchstart",handedness:e.handedness,target:this}))}else l!==null&&e.gripSpace&&(r=t.getPose(e.gripSpace,n),r!==null&&(l.matrix.fromArray(r.transform.matrix),l.matrix.decompose(l.position,l.quaternion,l.scale),l.matrixWorldNeedsUpdate=!0,r.linearVelocity?(l.hasLinearVelocity=!0,l.linearVelocity.copy(r.linearVelocity)):l.hasLinearVelocity=!1,r.angularVelocity?(l.hasAngularVelocity=!0,l.angularVelocity.copy(r.angularVelocity)):l.hasAngularVelocity=!1,l.eventsEnabled&&l.dispatchEvent({type:"gripUpdated",data:e,target:this})));a!==null&&(i=t.getPose(e.targetRaySpace,n),i===null&&r!==null&&(i=r),i!==null&&(a.matrix.fromArray(i.transform.matrix),a.matrix.decompose(a.position,a.quaternion,a.scale),a.matrixWorldNeedsUpdate=!0,i.linearVelocity?(a.hasLinearVelocity=!0,a.linearVelocity.copy(i.linearVelocity)):a.hasLinearVelocity=!1,i.angularVelocity?(a.hasAngularVelocity=!0,a.angularVelocity.copy(i.angularVelocity)):a.hasAngularVelocity=!1,this.dispatchEvent(Jx)))}return a!==null&&(a.visible=i!==null),l!==null&&(l.visible=r!==null),c!==null&&(c.visible=o!==null),this}_getHandJoint(e,t){if(e.joints[t.jointName]===void 0){let n=new on;n.matrixAutoUpdate=!1,n.visible=!1,e.joints[t.jointName]=n,e.add(n)}return e.joints[t.jointName]}},jm={aliceblue:15792383,antiquewhite:16444375,aqua:65535,aquamarine:8388564,azure:15794175,beige:16119260,bisque:16770244,black:0,blanchedalmond:16772045,blue:255,blueviolet:9055202,brown:10824234,burlywood:14596231,cadetblue:6266528,chartreuse:8388352,chocolate:13789470,coral:16744272,cornflowerblue:6591981,cornsilk:16775388,crimson:14423100,cyan:65535,darkblue:139,darkcyan:35723,darkgoldenrod:12092939,darkgray:11119017,darkgreen:25600,darkgrey:11119017,darkkhaki:12433259,darkmagenta:9109643,darkolivegreen:5597999,darkorange:16747520,darkorchid:10040012,darkred:9109504,darksalmon:15308410,darkseagreen:9419919,darkslateblue:4734347,darkslategray:3100495,darkslategrey:3100495,darkturquoise:52945,darkviolet:9699539,deeppink:16716947,deepskyblue:49151,dimgray:6908265,dimgrey:6908265,dodgerblue:2003199,firebrick:11674146,floralwhite:16775920,forestgreen:2263842,fuchsia:16711935,gainsboro:14474460,ghostwhite:16316671,gold:16766720,goldenrod:14329120,gray:8421504,green:32768,greenyellow:11403055,grey:8421504,honeydew:15794160,hotpink:16738740,indianred:13458524,indigo:4915330,ivory:16777200,khaki:15787660,lavender:15132410,lavenderblush:16773365,lawngreen:8190976,lemonchiffon:16775885,lightblue:11393254,lightcoral:15761536,lightcyan:14745599,lightgoldenrodyellow:16448210,lightgray:13882323,lightgreen:9498256,lightgrey:13882323,lightpink:16758465,lightsalmon:16752762,lightseagreen:2142890,lightskyblue:8900346,lightslategray:7833753,lightslategrey:7833753,lightsteelblue:11584734,lightyellow:16777184,lime:65280,limegreen:3329330,linen:16445670,magenta:16711935,maroon:8388608,mediumaquamarine:6737322,mediumblue:205,mediumorchid:12211667,mediumpurple:9662683,mediumseagreen:3978097,mediumslateblue:8087790,mediumspringgreen:64154,mediumturquoise:4772300,mediumvioletred:13047173,midnightblue:1644912,mintcream:16121850,mistyrose:16770273,moccasin:16770229,navajowhite:16768685,navy:128,oldlace:16643558,olive:8421376,olivedrab:7048739,orange:16753920,orangered:16729344,orchid:14315734,palegoldenrod:15657130,palegreen:10025880,paleturquoise:11529966,palevioletred:14381203,papayawhip:16773077,peachpuff:16767673,peru:13468991,pink:16761035,plum:14524637,powderblue:11591910,purple:8388736,rebeccapurple:6697881,red:16711680,rosybrown:12357519,royalblue:4286945,saddlebrown:9127187,salmon:16416882,sandybrown:16032864,seagreen:3050327,seashell:16774638,sienna:10506797,silver:12632256,skyblue:8900331,slateblue:6970061,slategray:7372944,slategrey:7372944,snow:16775930,springgreen:65407,steelblue:4620980,tan:13808780,teal:32896,thistle:14204888,tomato:16737095,turquoise:4251856,violet:15631086,wheat:16113331,white:16777215,whitesmoke:16119285,yellow:16776960,yellowgreen:10145074},Si={h:0,s:0,l:0},Js={h:0,s:0,l:0};function Rh(s,e,t){return t<0&&(t+=1),t>1&&(t-=1),t<1/6?s+(e-s)*6*t:t<1/2?e:t<2/3?s+(e-s)*6*(2/3-t):s}var Ne=class{constructor(e,t,n){return this.isColor=!0,this.r=1,this.g=1,this.b=1,this.set(e,t,n)}set(e,t,n){if(t===void 0&&n===void 0){let i=e;i&&i.isColor?this.copy(i):typeof i=="number"?this.setHex(i):typeof i=="string"&&this.setStyle(i)}else this.setRGB(e,t,n);return this}setScalar(e){return this.r=e,this.g=e,this.b=e,this}setHex(e,t=sn){return e=Math.floor(e),this.r=(e>>16&255)/255,this.g=(e>>8&255)/255,this.b=(e&255)/255,je.colorSpaceToWorking(this,t),this}setRGB(e,t,n,i=je.workingColorSpace){return this.r=e,this.g=t,this.b=n,je.colorSpaceToWorking(this,i),this}setHSL(e,t,n,i=je.workingColorSpace){if(e=Cf(e,1),t=qe(t,0,1),n=qe(n,0,1),t===0)this.r=this.g=this.b=n;else{let r=n<=.5?n*(1+t):n+t-n*t,o=2*n-r;this.r=Rh(o,r,e+1/3),this.g=Rh(o,r,e),this.b=Rh(o,r,e-1/3)}return je.colorSpaceToWorking(this,i),this}setStyle(e,t=sn){function n(r){r!==void 0&&parseFloat(r)<1&&Ie("Color: Alpha component of "+e+" will be ignored.")}let i;if(i=/^(\w+)\(([^\)]*)\)/.exec(e)){let r,o=i[1],a=i[2];switch(o){case"rgb":case"rgba":if(r=/^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(a))return n(r[4]),this.setRGB(Math.min(255,parseInt(r[1],10))/255,Math.min(255,parseInt(r[2],10))/255,Math.min(255,parseInt(r[3],10))/255,t);if(r=/^\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(a))return n(r[4]),this.setRGB(Math.min(100,parseFloat(r[1]))/100,Math.min(100,parseFloat(r[2]))/100,Math.min(100,parseFloat(r[3]))/100,t);break;case"hsl":case"hsla":if(r=/^\s*([+-]?(?:\d+(?:\.\d+)?|\.\d+))\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(a))return n(r[4]),this.setHSL(parseFloat(r[1])/360,parseFloat(r[2])/100,parseFloat(r[3])/100,t);break;default:Ie("Color: Unknown color model "+e)}}else if(i=/^\#([A-Fa-f\d]+)$/.exec(e)){let r=i[1],o=r.length;if(o===3)return this.setRGB(parseInt(r.charAt(0),16)/15,parseInt(r.charAt(1),16)/15,parseInt(r.charAt(2),16)/15,t);if(o===6)return this.setHex(parseInt(r,16),t);Ie("Color: Invalid hex color "+e)}else if(e&&e.length>0)return this.setColorName(e,t);return this}setColorName(e,t=sn){let n=jm[e.toLowerCase()];return n!==void 0?this.setHex(n,t):Ie("Color: Unknown color "+e),this}clone(){return new this.constructor(this.r,this.g,this.b)}copy(e){return this.r=e.r,this.g=e.g,this.b=e.b,this}copySRGBToLinear(e){return this.r=ns(e.r),this.g=ns(e.g),this.b=ns(e.b),this}copyLinearToSRGB(e){return this.r=$r(e.r),this.g=$r(e.g),this.b=$r(e.b),this}convertSRGBToLinear(){return this.copySRGBToLinear(this),this}convertLinearToSRGB(){return this.copyLinearToSRGB(this),this}getHex(e=sn){return je.workingToColorSpace(bn.copy(this),e),Math.round(qe(bn.r*255,0,255))*65536+Math.round(qe(bn.g*255,0,255))*256+Math.round(qe(bn.b*255,0,255))}getHexString(e=sn){return("000000"+this.getHex(e).toString(16)).slice(-6)}getHSL(e,t=je.workingColorSpace){je.workingToColorSpace(bn.copy(this),t);let n=bn.r,i=bn.g,r=bn.b,o=Math.max(n,i,r),a=Math.min(n,i,r),l,c,u=(a+o)/2;if(a===o)l=0,c=0;else{let h=o-a;switch(c=u<=.5?h/(o+a):h/(2-o-a),o){case n:l=(i-r)/h+(i<r?6:0);break;case i:l=(r-n)/h+2;break;case r:l=(n-i)/h+4;break}l/=6}return e.h=l,e.s=c,e.l=u,e}getRGB(e,t=je.workingColorSpace){return je.workingToColorSpace(bn.copy(this),t),e.r=bn.r,e.g=bn.g,e.b=bn.b,e}getStyle(e=sn){je.workingToColorSpace(bn.copy(this),e);let t=bn.r,n=bn.g,i=bn.b;return e!==sn?`color(${e} ${t.toFixed(3)} ${n.toFixed(3)} ${i.toFixed(3)})`:`rgb(${Math.round(t*255)},${Math.round(n*255)},${Math.round(i*255)})`}offsetHSL(e,t,n){return this.getHSL(Si),this.setHSL(Si.h+e,Si.s+t,Si.l+n)}add(e){return this.r+=e.r,this.g+=e.g,this.b+=e.b,this}addColors(e,t){return this.r=e.r+t.r,this.g=e.g+t.g,this.b=e.b+t.b,this}addScalar(e){return this.r+=e,this.g+=e,this.b+=e,this}sub(e){return this.r=Math.max(0,this.r-e.r),this.g=Math.max(0,this.g-e.g),this.b=Math.max(0,this.b-e.b),this}multiply(e){return this.r*=e.r,this.g*=e.g,this.b*=e.b,this}multiplyScalar(e){return this.r*=e,this.g*=e,this.b*=e,this}lerp(e,t){return this.r+=(e.r-this.r)*t,this.g+=(e.g-this.g)*t,this.b+=(e.b-this.b)*t,this}lerpColors(e,t,n){return this.r=e.r+(t.r-e.r)*n,this.g=e.g+(t.g-e.g)*n,this.b=e.b+(t.b-e.b)*n,this}lerpHSL(e,t){this.getHSL(Si),e.getHSL(Js),Si.s===0&&(Si.h=Js.h),Js.s===0&&(Js.h=Si.h);let n=ha(Si.h,Js.h,t),i=ha(Si.s,Js.s,t),r=ha(Si.l,Js.l,t);return this.setHSL(n,i,r),this}setFromVector3(e){return this.r=e.x,this.g=e.y,this.b=e.z,this}applyMatrix3(e){let t=this.r,n=this.g,i=this.b,r=e.elements;return this.r=r[0]*t+r[3]*n+r[6]*i,this.g=r[1]*t+r[4]*n+r[7]*i,this.b=r[2]*t+r[5]*n+r[8]*i,this}equals(e){return e.r===this.r&&e.g===this.g&&e.b===this.b}fromArray(e,t=0){return this.r=e[t],this.g=e[t+1],this.b=e[t+2],this}toArray(e=[],t=0){return e[t]=this.r,e[t+1]=this.g,e[t+2]=this.b,e}fromBufferAttribute(e,t){return this.r=e.getX(t),this.g=e.getY(t),this.b=e.getZ(t),this}toJSON(){return this.getHex()}*[Symbol.iterator](){yield this.r,yield this.g,yield this.b}},bn=new Ne;Ne.NAMES=jm;var Is=class extends Xt{constructor(){super(),this.isScene=!0,this.type="Scene",this.background=null,this.environment=null,this.fog=null,this.backgroundBlurriness=0,this.backgroundIntensity=1,this.backgroundRotation=new $n,this.environmentIntensity=1,this.environmentRotation=new $n,this.overrideMaterial=null,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}copy(e,t){return super.copy(e,t),this.background=e.background!==null?e.background.clone():null,this.environment=e.environment!==null?e.environment.clone():null,this.fog=e.fog!==null?e.fog.clone():null,this.backgroundBlurriness=e.backgroundBlurriness,this.backgroundIntensity=e.backgroundIntensity,this.backgroundRotation.copy(e.backgroundRotation),this.environmentIntensity=e.environmentIntensity,this.environmentRotation.copy(e.environmentRotation),this.overrideMaterial=e.overrideMaterial!==null?e.overrideMaterial.clone():null,this.matrixAutoUpdate=e.matrixAutoUpdate,this}toJSON(e){let t=super.toJSON(e);return this.fog!==null&&(t.object.fog=this.fog.toJSON()),t.object.backgroundBlurriness=this.backgroundBlurriness,t.object.backgroundIntensity=this.backgroundIntensity,t.object.backgroundRotation=this.backgroundRotation.toArray(),t.object.environmentIntensity=this.environmentIntensity,t.object.environmentRotation=this.environmentRotation.toArray(),t}},Mi=new N,$i=new N,Ch=new N,ji=new N,zr=new N,kr=new N,Bp=new N,Ph=new N,Ih=new N,Lh=new N,Nh=new tt,Dh=new tt,Uh=new tt,jn=class s{constructor(e=new N,t=new N,n=new N){this.a=e,this.b=t,this.c=n}static getNormal(e,t,n,i){i.subVectors(n,t),Mi.subVectors(e,t),i.cross(Mi);let r=i.lengthSq();return r>0?i.multiplyScalar(1/Math.sqrt(r)):i.set(0,0,0)}static getBarycoord(e,t,n,i,r){Mi.subVectors(i,t),$i.subVectors(n,t),Ch.subVectors(e,t);let o=Mi.dot(Mi),a=Mi.dot($i),l=Mi.dot(Ch),c=$i.dot($i),u=$i.dot(Ch),h=o*c-a*a;if(h===0)return r.set(0,0,0),null;let f=1/h,d=(c*l-a*u)*f,m=(o*u-a*l)*f;return r.set(1-d-m,m,d)}static containsPoint(e,t,n,i){return this.getBarycoord(e,t,n,i,ji)===null?!1:ji.x>=0&&ji.y>=0&&ji.x+ji.y<=1}static getInterpolation(e,t,n,i,r,o,a,l){return this.getBarycoord(e,t,n,i,ji)===null?(l.x=0,l.y=0,"z"in l&&(l.z=0),"w"in l&&(l.w=0),null):(l.setScalar(0),l.addScaledVector(r,ji.x),l.addScaledVector(o,ji.y),l.addScaledVector(a,ji.z),l)}static getInterpolatedAttribute(e,t,n,i,r,o){return Nh.setScalar(0),Dh.setScalar(0),Uh.setScalar(0),Nh.fromBufferAttribute(e,t),Dh.fromBufferAttribute(e,n),Uh.fromBufferAttribute(e,i),o.setScalar(0),o.addScaledVector(Nh,r.x),o.addScaledVector(Dh,r.y),o.addScaledVector(Uh,r.z),o}static isFrontFacing(e,t,n,i){return Mi.subVectors(n,t),$i.subVectors(e,t),Mi.cross($i).dot(i)<0}set(e,t,n){return this.a.copy(e),this.b.copy(t),this.c.copy(n),this}setFromPointsAndIndices(e,t,n,i){return this.a.copy(e[t]),this.b.copy(e[n]),this.c.copy(e[i]),this}setFromAttributeAndIndices(e,t,n,i){return this.a.fromBufferAttribute(e,t),this.b.fromBufferAttribute(e,n),this.c.fromBufferAttribute(e,i),this}clone(){return new this.constructor().copy(this)}copy(e){return this.a.copy(e.a),this.b.copy(e.b),this.c.copy(e.c),this}getArea(){return Mi.subVectors(this.c,this.b),$i.subVectors(this.a,this.b),Mi.cross($i).length()*.5}getMidpoint(e){return e.addVectors(this.a,this.b).add(this.c).multiplyScalar(1/3)}getNormal(e){return s.getNormal(this.a,this.b,this.c,e)}getPlane(e){return e.setFromCoplanarPoints(this.a,this.b,this.c)}getBarycoord(e,t){return s.getBarycoord(e,this.a,this.b,this.c,t)}getInterpolation(e,t,n,i,r){return s.getInterpolation(e,this.a,this.b,this.c,t,n,i,r)}containsPoint(e){return s.containsPoint(e,this.a,this.b,this.c)}isFrontFacing(e){return s.isFrontFacing(this.a,this.b,this.c,e)}intersectsBox(e){return e.intersectsTriangle(this)}closestPointToPoint(e,t){let n=this.a,i=this.b,r=this.c,o,a;zr.subVectors(i,n),kr.subVectors(r,n),Ph.subVectors(e,n);let l=zr.dot(Ph),c=kr.dot(Ph);if(l<=0&&c<=0)return t.copy(n);Ih.subVectors(e,i);let u=zr.dot(Ih),h=kr.dot(Ih);if(u>=0&&h<=u)return t.copy(i);let f=l*h-u*c;if(f<=0&&l>=0&&u<=0&&l-u>0)return o=l/(l-u),t.copy(n).addScaledVector(zr,o);Lh.subVectors(e,r);let d=zr.dot(Lh),m=kr.dot(Lh);if(m>=0&&d<=m)return t.copy(r);let x=d*c-l*m;if(x<=0&&c>=0&&m<=0)return a=c/(c-m),t.copy(n).addScaledVector(kr,a);let p=u*m-d*h;if(p<=0&&h-u>=0&&d-m>=0)return Bp.subVectors(r,i),a=(h-u)/(h-u+(d-m)),t.copy(i).addScaledVector(Bp,a);let g=1/(p+x+f);return o=x*g,a=f*g,t.copy(n).addScaledVector(zr,o).addScaledVector(kr,a)}equals(e){return e.a.equals(this.a)&&e.b.equals(this.b)&&e.c.equals(this.c)}},pt=class{constructor(e=new N(1/0,1/0,1/0),t=new N(-1/0,-1/0,-1/0)){this.isBox3=!0,this.min=e,this.max=t}set(e,t){return this.min.copy(e),this.max.copy(t),this}setFromArray(e){this.makeEmpty();for(let t=0,n=e.length;t<n;t+=3)this.expandByPoint(bi.fromArray(e,t));return this}setFromBufferAttribute(e){this.makeEmpty();for(let t=0,n=e.count;t<n;t++)this.expandByPoint(bi.fromBufferAttribute(e,t));return this}setFromPoints(e){this.makeEmpty();for(let t=0,n=e.length;t<n;t++)this.expandByPoint(e[t]);return this}setFromCenterAndSize(e,t){let n=bi.copy(t).multiplyScalar(.5);return this.min.copy(e).sub(n),this.max.copy(e).add(n),this}setFromObject(e,t=!1){return this.makeEmpty(),this.expandByObject(e,t)}clone(){return new this.constructor().copy(this)}copy(e){return this.min.copy(e.min),this.max.copy(e.max),this}makeEmpty(){return this.min.x=this.min.y=this.min.z=1/0,this.max.x=this.max.y=this.max.z=-1/0,this}isEmpty(){return this.max.x<this.min.x||this.max.y<this.min.y||this.max.z<this.min.z}getCenter(e){return this.isEmpty()?e.set(0,0,0):e.addVectors(this.min,this.max).multiplyScalar(.5)}getSize(e){return this.isEmpty()?e.set(0,0,0):e.subVectors(this.max,this.min)}expandByPoint(e){return this.min.min(e),this.max.max(e),this}expandByVector(e){return this.min.sub(e),this.max.add(e),this}expandByScalar(e){return this.min.addScalar(-e),this.max.addScalar(e),this}expandByObject(e,t=!1){e.updateWorldMatrix(!1,!1);let n=e.geometry;if(n!==void 0){let r=n.getAttribute("position");if(t===!0&&r!==void 0&&e.isInstancedMesh!==!0&&e.isBatchedMesh!==!0)for(let o=0,a=r.count;o<a;o++)e.isMesh===!0?e.getVertexPosition(o,bi):bi.fromBufferAttribute(r,o),bi.applyMatrix4(e.matrixWorld),this.expandByPoint(bi);else e.boundingBox!==void 0?(e.boundingBox===null&&e.computeBoundingBox(),Tl.copy(e.boundingBox)):(n.boundingBox===null&&n.computeBoundingBox(),Tl.copy(n.boundingBox)),Tl.applyMatrix4(e.matrixWorld),this.union(Tl)}let i=e.children;for(let r=0,o=i.length;r<o;r++)this.expandByObject(i[r],t);return this}containsPoint(e){return e.x>=this.min.x&&e.x<=this.max.x&&e.y>=this.min.y&&e.y<=this.max.y&&e.z>=this.min.z&&e.z<=this.max.z}containsBox(e){return this.min.x<=e.min.x&&e.max.x<=this.max.x&&this.min.y<=e.min.y&&e.max.y<=this.max.y&&this.min.z<=e.min.z&&e.max.z<=this.max.z}getParameter(e,t){return t.set((e.x-this.min.x)/(this.max.x-this.min.x),(e.y-this.min.y)/(this.max.y-this.min.y),(e.z-this.min.z)/(this.max.z-this.min.z))}intersectsBox(e){return e.max.x>=this.min.x&&e.min.x<=this.max.x&&e.max.y>=this.min.y&&e.min.y<=this.max.y&&e.max.z>=this.min.z&&e.min.z<=this.max.z}intersectsSphere(e){return e.isEmpty()?!1:(this.clampPoint(e.center,bi),bi.distanceToSquared(e.center)<=e.radius*e.radius)}intersectsPlane(e){let t,n;return e.normal.x>0?(t=e.normal.x*this.min.x,n=e.normal.x*this.max.x):(t=e.normal.x*this.max.x,n=e.normal.x*this.min.x),e.normal.y>0?(t+=e.normal.y*this.min.y,n+=e.normal.y*this.max.y):(t+=e.normal.y*this.max.y,n+=e.normal.y*this.min.y),e.normal.z>0?(t+=e.normal.z*this.min.z,n+=e.normal.z*this.max.z):(t+=e.normal.z*this.max.z,n+=e.normal.z*this.min.z),t<=-e.constant&&n>=-e.constant}intersectsTriangle(e){if(this.isEmpty()||(this.getCenter(ta),El.subVectors(this.max,ta),Vr.subVectors(e.a,ta),Hr.subVectors(e.b,ta),Gr.subVectors(e.c,ta),!Fh($x,Vr,Hr,Gr,El)))return!1;As.subVectors(Hr,Vr),Rs.subVectors(Gr,Hr),$s.subVectors(Vr,Gr);let t=[0,-As.z,As.y,0,-Rs.z,Rs.y,0,-$s.z,$s.y,As.z,0,-As.x,Rs.z,0,-Rs.x,$s.z,0,-$s.x,-As.y,As.x,0,-Rs.y,Rs.x,0,-$s.y,$s.x,0];return Fh(t,Vr,Hr,Gr,El)?(Al.crossVectors(As,Rs),t=[Al.x,Al.y,Al.z],Fh(t,Vr,Hr,Gr,El)):!1}clampPoint(e,t){return t.copy(e).clamp(this.min,this.max)}distanceToPoint(e){return this.clampPoint(e,bi).distanceTo(e)}getBoundingSphere(e){return this.isEmpty()?e.makeEmpty():(this.getCenter(e.center),e.radius=this.getSize(bi).length()*.5),e}intersect(e){return this.min.max(e.min),this.max.min(e.max),this.isEmpty()&&this.makeEmpty(),this}union(e){return this.min.min(e.min),this.max.max(e.max),this}applyMatrix4(e){return this.isEmpty()?this:(Qi[0].set(this.min.x,this.min.y,this.min.z).applyMatrix4(e),Qi[1].set(this.min.x,this.min.y,this.max.z).applyMatrix4(e),Qi[2].set(this.min.x,this.max.y,this.min.z).applyMatrix4(e),Qi[3].set(this.min.x,this.max.y,this.max.z).applyMatrix4(e),Qi[4].set(this.max.x,this.min.y,this.min.z).applyMatrix4(e),Qi[5].set(this.max.x,this.min.y,this.max.z).applyMatrix4(e),Qi[6].set(this.max.x,this.max.y,this.min.z).applyMatrix4(e),Qi[7].set(this.max.x,this.max.y,this.max.z).applyMatrix4(e),this.setFromPoints(Qi),this)}translate(e){return this.min.add(e),this.max.add(e),this}equals(e){return e.min.equals(this.min)&&e.max.equals(this.max)}toJSON(){return{min:this.min.toArray(),max:this.max.toArray()}}fromJSON(e){return this.min.fromArray(e.min),this.max.fromArray(e.max),this}},Qi=[new N,new N,new N,new N,new N,new N,new N,new N],bi=new N,Tl=new pt,Vr=new N,Hr=new N,Gr=new N,As=new N,Rs=new N,$s=new N,ta=new N,El=new N,Al=new N,js=new N,$x=[1,0,0,0,1,0,0,0,1];function Fh(s,e,t,n,i){for(let r=0,o=s.length-3;r<=o;r+=3){js.fromArray(s,r);let a=i.x*Math.abs(js.x)+i.y*Math.abs(js.y)+i.z*Math.abs(js.z),l=e.dot(js),c=t.dot(js),u=n.dot(js);if(Math.max(-Math.max(l,c,u),Math.min(l,c,u))>a)return!1}return!0}var en=new N,Rl=new Ce,jx=0,It=class extends wi{constructor(e,t,n=!1){if(super(),Array.isArray(e))throw new TypeError("THREE.BufferAttribute: array should be a Typed Array.");this.isBufferAttribute=!0,Object.defineProperty(this,"id",{value:jx++}),this.name="",this.array=e,this.itemSize=t,this.count=e!==void 0?e.length/t:0,this.normalized=n,this.usage=Af,this.updateRanges=[],this.gpuType=Fn,this.version=0,this._normalizationScale=e!==void 0?mu(e):void 0}onUploadCallback(){}set needsUpdate(e){e===!0&&this.version++}setUsage(e){return this.usage=e,this}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}copy(e){return this.name=e.name,this.array=new e.array.constructor(e.array),this.itemSize=e.itemSize,this.count=e.count,this.normalized=e.normalized,this.usage=e.usage,this.gpuType=e.gpuType,this._normalizationScale=e._normalizationScale,this}copyAt(e,t,n){e*=this.itemSize,n*=t.itemSize;for(let i=0,r=this.itemSize;i<r;i++)this.array[e+i]=t.array[n+i];return this}copyArray(e){return this.array.set(e),this}applyMatrix3(e){if(this.itemSize===2)for(let t=0,n=this.count;t<n;t++)Rl.fromBufferAttribute(this,t),Rl.applyMatrix3(e),this.setXY(t,Rl.x,Rl.y);else if(this.itemSize===3)for(let t=0,n=this.count;t<n;t++)en.fromBufferAttribute(this,t),en.applyMatrix3(e),this.setXYZ(t,en.x,en.y,en.z);return this}applyMatrix4(e){for(let t=0,n=this.count;t<n;t++)en.fromBufferAttribute(this,t),en.applyMatrix4(e),this.setXYZ(t,en.x,en.y,en.z);return this}applyNormalMatrix(e){for(let t=0,n=this.count;t<n;t++)en.fromBufferAttribute(this,t),en.applyNormalMatrix(e),this.setXYZ(t,en.x,en.y,en.z);return this}transformDirection(e){for(let t=0,n=this.count;t<n;t++)en.fromBufferAttribute(this,t),en.transformDirection(e),this.setXYZ(t,en.x,en.y,en.z);return this}set(e,t=0){return this.array.set(e,t),this}getComponent(e,t){let n=this.array[e*this.itemSize+t];return this.normalized&&(n=this._denormalize(n)),n}setComponent(e,t,n){return this.normalized&&(n=this._normalize(n)),this.array[e*this.itemSize+t]=n,this}getX(e){let t=this.array[e*this.itemSize];return this.normalized&&(t=this._denormalize(t)),t}setX(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize]=t,this}getY(e){let t=this.array[e*this.itemSize+1];return this.normalized&&(t=this._denormalize(t)),t}setY(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+1]=t,this}getZ(e){let t=this.array[e*this.itemSize+2];return this.normalized&&(t=this._denormalize(t)),t}setZ(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+2]=t,this}getW(e){let t=this.array[e*this.itemSize+3];return this.normalized&&(t=this._denormalize(t)),t}setW(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+3]=t,this}setXY(e,t,n){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n)),this.array[e+0]=t,this.array[e+1]=n,this}setXYZ(e,t,n,i){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n),i=this._normalize(i)),this.array[e+0]=t,this.array[e+1]=n,this.array[e+2]=i,this}setXYZW(e,t,n,i,r){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n),i=this._normalize(i),r=this._normalize(r)),this.array[e+0]=t,this.array[e+1]=n,this.array[e+2]=i,this.array[e+3]=r,this}onUpload(e){return this.onUploadCallback=e,this}clone(){return new this.constructor(this.array,this.itemSize).copy(this)}toJSON(){let e={itemSize:this.itemSize,type:this.array.constructor.name,array:Array.from(this.array),normalized:this.normalized};return e.name=this.name,e.usage=this.usage,e.gpuType=this.gpuType,e}dispose(){this.dispatchEvent({type:"dispose"})}_denormalize(e){let t=this._normalizationScale;return t!==void 0?Math.max(e/t,-1):Pf(e,this.array)}_normalize(e){let t=this._normalizationScale;return t!==void 0?Math.round(e*t):If(e,this.array)}};var ro=class extends It{constructor(e,t,n){super(new Uint16Array(e),t,n)}};var oo=class extends It{constructor(e,t,n){super(new Uint32Array(e),t,n)}};var Ye=class extends It{constructor(e,t,n){super(new Float32Array(e),t,n)}},Qx=new pt,na=new N,Bh=new N,dn=class{constructor(e=new N,t=-1){this.isSphere=!0,this.center=e,this.radius=t}set(e,t){return this.center.copy(e),this.radius=t,this}setFromPoints(e,t){let n=this.center;t!==void 0?n.copy(t):Qx.setFromPoints(e).getCenter(n);let i=0;for(let r=0,o=e.length;r<o;r++)i=Math.max(i,n.distanceToSquared(e[r]));return this.radius=Math.sqrt(i),this}copy(e){return this.center.copy(e.center),this.radius=e.radius,this}isEmpty(){return this.radius<0}makeEmpty(){return this.center.set(0,0,0),this.radius=-1,this}containsPoint(e){return this.radius>=0&&e.distanceToSquared(this.center)<=this.radius*this.radius}distanceToPoint(e){return e.distanceTo(this.center)-this.radius}intersectsSphere(e){if(this.isEmpty()||e.isEmpty())return!1;let t=this.radius+e.radius;return e.center.distanceToSquared(this.center)<=t*t}intersectsBox(e){return e.intersectsSphere(this)}intersectsPlane(e){return Math.abs(e.distanceToPoint(this.center))<=this.radius}clampPoint(e,t){let n=this.center.distanceToSquared(e);return t.copy(e),n>this.radius*this.radius&&(t.sub(this.center).normalize(),t.multiplyScalar(this.radius).add(this.center)),t}getBoundingBox(e){return this.isEmpty()?(e.makeEmpty(),e):(e.set(this.center,this.center),e.expandByScalar(this.radius),e)}applyMatrix4(e){return this.center.applyMatrix4(e),this.radius=this.radius*e.getMaxScaleOnAxis(),this}translate(e){return this.center.add(e),this}expandByPoint(e){if(this.isEmpty())return this.center.copy(e),this.radius=0,this;na.subVectors(e,this.center);let t=na.lengthSq();if(t>this.radius*this.radius){let n=Math.sqrt(t),i=(n-this.radius)*.5;this.center.addScaledVector(na,i/n),this.radius+=i}return this}union(e){return e.isEmpty()?this:this.isEmpty()?(this.copy(e),this):(this.center.equals(e.center)===!0?this.radius=Math.max(this.radius,e.radius):(Bh.subVectors(e.center,this.center).setLength(e.radius),this.expandByPoint(na.copy(e.center).add(Bh)),this.expandByPoint(na.copy(e.center).sub(Bh))),this)}equals(e){return e.center.equals(this.center)&&e.radius===this.radius}clone(){return new this.constructor().copy(this)}toJSON(){return{radius:this.radius,center:this.center.toArray()}}fromJSON(e){return this.radius=e.radius,this.center.fromArray(e.center),this}},ev=0,li=new Me,Oh=new Xt,Wr=new N,Jn=new pt,ia=new pt,Li=new N,Cl=new N,Pl=new N,_t=class s extends wi{constructor(){super(),this.isBufferGeometry=!0,Object.defineProperty(this,"id",{value:ev++}),this.uuid=Vi(),this.name="",this.type="BufferGeometry",this.index=null,this.indirect=null,this.indirectOffset=0,this.attributes={},this.morphAttributes={},this.morphTargetsRelative=!1,this.groups=[],this.boundingBox=null,this.boundingSphere=null,this.drawRange={start:0,count:1/0},this.userData={},this._transformed=!1}getIndex(){return this.index}setIndex(e){return Array.isArray(e)?this.index=new(bx(e)?oo:ro)(e,1):this.index=e,this}setIndirect(e,t=0){return this.indirect=e,this.indirectOffset=t,this}getIndirect(){return this.indirect}getAttribute(e){return this.attributes[e]}setAttribute(e,t){return this.attributes[e]=t,this}deleteAttribute(e){return delete this.attributes[e],this}hasAttribute(e){return this.attributes[e]!==void 0}addGroup(e,t,n=0){this.groups.push({start:e,count:t,materialIndex:n})}clearGroups(){this.groups=[]}setDrawRange(e,t){this.drawRange.start=e,this.drawRange.count=t}applyMatrix4(e){let t=this.attributes.position;t!==void 0&&(t.applyMatrix4(e),t.needsUpdate=!0);let n=this.attributes.normal;if(n!==void 0){let r=new Ge().getNormalMatrix(e);n.applyNormalMatrix(r),n.needsUpdate=!0}let i=this.attributes.tangent;return i!==void 0&&(i.transformDirection(e),i.needsUpdate=!0),this.boundingBox!==null&&this.computeBoundingBox(),this.boundingSphere!==null&&this.computeBoundingSphere(),this._transformed=!0,this}applyQuaternion(e){return li.makeRotationFromQuaternion(e),this.applyMatrix4(li),this}rotateX(e){return li.makeRotationX(e),this.applyMatrix4(li),this}rotateY(e){return li.makeRotationY(e),this.applyMatrix4(li),this}rotateZ(e){return li.makeRotationZ(e),this.applyMatrix4(li),this}translate(e,t,n){return li.makeTranslation(e,t,n),this.applyMatrix4(li),this}scale(e,t,n){return li.makeScale(e,t,n),this.applyMatrix4(li),this}lookAt(e){return Oh.lookAt(e),Oh.updateMatrix(),this.applyMatrix4(Oh.matrix),this}center(){return this.computeBoundingBox(),this.boundingBox.getCenter(Wr).negate(),this.translate(Wr.x,Wr.y,Wr.z),this}setFromPoints(e){let t=this.getAttribute("position");if(t===void 0){let n=[];for(let i=0,r=e.length;i<r;i++){let o=e[i];n.push(o.x,o.y,o.z||0)}this.setAttribute("position",new Ye(n,3))}else{let n=Math.min(e.length,t.count);for(let i=0;i<n;i++){let r=e[i];t.setXYZ(i,r.x,r.y,r.z||0)}e.length>t.count&&Ie("BufferGeometry: Buffer size too small for points data. Use .dispose() and create a new geometry."),t.needsUpdate=!0}return this}computeBoundingBox(){this.boundingBox===null&&(this.boundingBox=new pt);let e=this.attributes.position,t=this.morphAttributes.position;if(e&&e.isGLBufferAttribute){ze("BufferGeometry.computeBoundingBox(): GLBufferAttribute requires a manual bounding box.",this),this.boundingBox.set(new N(-1/0,-1/0,-1/0),new N(1/0,1/0,1/0));return}if(e!==void 0){if(this.boundingBox.setFromBufferAttribute(e),t)for(let n=0,i=t.length;n<i;n++){let r=t[n];Jn.setFromBufferAttribute(r),this.morphTargetsRelative?(Cl.addVectors(this.boundingBox.min,Jn.min),Pl.addVectors(this.boundingBox.max,Jn.max),this.boundingBox.expandByPoint(Cl),this.boundingBox.expandByPoint(Pl)):(this.boundingBox.expandByPoint(Jn.min),this.boundingBox.expandByPoint(Jn.max))}}else this.boundingBox.makeEmpty();(isNaN(this.boundingBox.min.x)||isNaN(this.boundingBox.min.y)||isNaN(this.boundingBox.min.z))&&ze('BufferGeometry.computeBoundingBox(): Computed min/max have NaN values. The "position" attribute is likely to have NaN values.',this)}computeBoundingSphere(){this.boundingSphere===null&&(this.boundingSphere=new dn);let e=this.attributes.position,t=this.morphAttributes.position;if(e&&e.isGLBufferAttribute){ze("BufferGeometry.computeBoundingSphere(): GLBufferAttribute requires a manual bounding sphere.",this),this.boundingSphere.set(new N,1/0);return}if(e){let n=this.boundingSphere.center;if(Jn.setFromBufferAttribute(e),t)for(let r=0,o=t.length;r<o;r++){let a=t[r];ia.setFromBufferAttribute(a),this.morphTargetsRelative?(Cl.addVectors(Jn.min,ia.min),Pl.addVectors(Jn.max,ia.max),Jn.expandByPoint(Cl),Jn.expandByPoint(Pl)):(Jn.expandByPoint(ia.min),Jn.expandByPoint(ia.max))}Jn.getCenter(n);let i=0;for(let r=0,o=e.count;r<o;r++)Li.fromBufferAttribute(e,r),i=Math.max(i,n.distanceToSquared(Li));if(t)for(let r=0,o=t.length;r<o;r++){let a=t[r],l=this.morphTargetsRelative;for(let c=0,u=a.count;c<u;c++)Li.fromBufferAttribute(a,c),l&&(Wr.fromBufferAttribute(e,c),Li.add(Wr)),i=Math.max(i,n.distanceToSquared(Li))}this.boundingSphere.radius=Math.sqrt(i),isNaN(this.boundingSphere.radius)&&ze('BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values.',this)}}computeTangents(){let e=this.index,t=this.attributes;if(e===null||t.position===void 0||t.normal===void 0||t.uv===void 0){ze("BufferGeometry: .computeTangents() failed. Missing required attributes (index, position, normal or uv)");return}let n=t.position,i=t.normal,r=t.uv,o=this.getAttribute("tangent");(o===void 0||o.count!==n.count)&&(o=new It(new Float32Array(4*n.count),4),this.setAttribute("tangent",o));let a=[],l=[],c=new Uint8Array(n.count);for(let A=0;A<n.count;A++)a[A]=new N,l[A]=new N;let u=new N,h=new N,f=new N,d=new Ce,m=new Ce,x=new Ce,p=new N,g=new N;function y(A,T,C){c[A]=c[T]=c[C]=1,u.fromBufferAttribute(n,A),h.fromBufferAttribute(n,T),f.fromBufferAttribute(n,C),d.fromBufferAttribute(r,A),m.fromBufferAttribute(r,T),x.fromBufferAttribute(r,C),h.sub(u),f.sub(u),m.sub(d),x.sub(d);let P=1/(m.x*x.y-x.x*m.y);isFinite(P)&&(p.copy(h).multiplyScalar(x.y).addScaledVector(f,-m.y).multiplyScalar(P),g.copy(f).multiplyScalar(m.x).addScaledVector(h,-x.x).multiplyScalar(P),a[A].add(p),a[T].add(p),a[C].add(p),l[A].add(g),l[T].add(g),l[C].add(g))}let S=this.groups;S.length===0&&(S=[{start:0,count:e.count}]);for(let A=0,T=S.length;A<T;++A){let C=S[A],P=C.start,I=C.count;for(let D=P,B=Math.min(e.count,P+I);D<B;D+=3)y(e.getX(D+0),e.getX(D+1),e.getX(D+2))}let _=new N,w=new N,b=new N,v=new N;function M(A){b.fromBufferAttribute(i,A),v.copy(b);let T=a[A];_.copy(T),_.sub(b.multiplyScalar(b.dot(T))).normalize(),_.lengthSq()===0&&(Math.abs(v.x)<.9?_.set(1,0,0):_.set(0,1,0),_.crossVectors(v,_).normalize()),w.crossVectors(v,T);let P=w.dot(l[A])<0?-1:1;o.setXYZW(A,_.x,_.y,_.z,P)}for(let A=0,T=n.count;A<T;++A)c[A]&&M(A);this._transformed=!0}computeVertexNormals(){let e=this.index,t=this.getAttribute("position");if(t!==void 0){let n=this.getAttribute("normal");if(n===void 0||n.count!==t.count)n=new It(new Float32Array(t.count*3),3),this.setAttribute("normal",n);else for(let f=0,d=n.count;f<d;f++)n.setXYZ(f,0,0,0);let i=new N,r=new N,o=new N,a=new N,l=new N,c=new N,u=new N,h=new N;if(e)for(let f=0,d=e.count;f<d;f+=3){let m=e.getX(f+0),x=e.getX(f+1),p=e.getX(f+2);i.fromBufferAttribute(t,m),r.fromBufferAttribute(t,x),o.fromBufferAttribute(t,p),u.subVectors(o,r),h.subVectors(i,r),u.cross(h),a.fromBufferAttribute(n,m),l.fromBufferAttribute(n,x),c.fromBufferAttribute(n,p),a.add(u),l.add(u),c.add(u),n.setXYZ(m,a.x,a.y,a.z),n.setXYZ(x,l.x,l.y,l.z),n.setXYZ(p,c.x,c.y,c.z)}else for(let f=0,d=t.count;f<d;f+=3)i.fromBufferAttribute(t,f+0),r.fromBufferAttribute(t,f+1),o.fromBufferAttribute(t,f+2),u.subVectors(o,r),h.subVectors(i,r),u.cross(h),n.setXYZ(f+0,u.x,u.y,u.z),n.setXYZ(f+1,u.x,u.y,u.z),n.setXYZ(f+2,u.x,u.y,u.z);this.normalizeNormals(),n.needsUpdate=!0}}normalizeNormals(){let e=this.attributes.normal;for(let t=0,n=e.count;t<n;t++)Li.fromBufferAttribute(e,t),Li.normalize(),e.setXYZ(t,Li.x,Li.y,Li.z)}toNonIndexed(){function e(a,l){let c=a.array,u=a.itemSize,h=a.normalized,f=new c.constructor(l.length*u),d=0,m=0;for(let x=0,p=l.length;x<p;x++){a.isInterleavedBufferAttribute?d=l[x]*a.data.stride+a.offset:d=l[x]*u;for(let g=0;g<u;g++)f[m++]=c[d++]}return new It(f,u,h)}if(this.index===null)return Ie("BufferGeometry.toNonIndexed(): BufferGeometry is already non-indexed."),this;let t=new s,n=this.index.array,i=this.attributes;for(let a in i){let l=i[a],c=e(l,n);t.setAttribute(a,c)}let r=this.morphAttributes;for(let a in r){let l=[],c=r[a];for(let u=0,h=c.length;u<h;u++){let f=c[u],d=e(f,n);l.push(d)}t.morphAttributes[a]=l}t.morphTargetsRelative=this.morphTargetsRelative;let o=this.groups;for(let a=0,l=o.length;a<l;a++){let c=o[a];t.addGroup(c.start,c.count,c.materialIndex)}return t}toJSON(){let e={metadata:{version:4.7,type:"BufferGeometry",generator:"BufferGeometry.toJSON"}};if(e.uuid=this.uuid,e.type=this.parameters!==void 0&&this._transformed===!0?"BufferGeometry":this.type,e.name=this.name,Object.keys(this.userData).length>0&&(e.userData=this.userData),this.parameters!==void 0&&this._transformed!==!0){let l=this.parameters;for(let c in l)l[c]!==void 0&&(e[c]=l[c]);return e}e.data={attributes:{}};let t=this.index;t!==null&&(e.data.index={type:t.array.constructor.name,array:Array.prototype.slice.call(t.array)});let n=this.attributes;for(let l in n){let c=n[l];e.data.attributes[l]=c.toJSON(e.data)}let i={},r=!1;for(let l in this.morphAttributes){let c=this.morphAttributes[l],u=[];for(let h=0,f=c.length;h<f;h++){let d=c[h];u.push(d.toJSON(e.data))}u.length>0&&(i[l]=u,r=!0)}r&&(e.data.morphAttributes=i,e.data.morphTargetsRelative=this.morphTargetsRelative);let o=this.groups;o.length>0&&(e.data.groups=JSON.parse(JSON.stringify(o)));let a=this.boundingSphere;return a!==null&&(e.data.boundingSphere=a.toJSON()),e}clone(){return new this.constructor().copy(this)}copy(e){this.index=null,this.attributes={},this.morphAttributes={},this.groups=[],this.boundingBox=null,this.boundingSphere=null;let t={};this.name=e.name;let n=e.index;n!==null&&this.setIndex(n.clone());let i=e.attributes;for(let c in i){let u=i[c];this.setAttribute(c,u.clone(t))}let r=e.morphAttributes;for(let c in r){let u=[],h=r[c];for(let f=0,d=h.length;f<d;f++)u.push(h[f].clone(t));this.morphAttributes[c]=u}this.morphTargetsRelative=e.morphTargetsRelative;let o=e.groups;for(let c=0,u=o.length;c<u;c++){let h=o[c];this.addGroup(h.start,h.count,h.materialIndex)}let a=e.boundingBox;a!==null&&(this.boundingBox=a.clone());let l=e.boundingSphere;return l!==null&&(this.boundingSphere=l.clone()),this.drawRange.start=e.drawRange.start,this.drawRange.count=e.drawRange.count,this.userData=e.userData,this._transformed=e._transformed,this}dispose(){this.dispatchEvent({type:"dispose"})}},ao=class{constructor(e,t){this.isInterleavedBuffer=!0,this.array=e,this.stride=t,this.count=e!==void 0?e.length/t:0,this.usage=Af,this.updateRanges=[],this.version=0,this.uuid=Vi()}onUploadCallback(){}set needsUpdate(e){e===!0&&this.version++}setUsage(e){return this.usage=e,this}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}copy(e){return this.array=new e.array.constructor(e.array),this.count=e.count,this.stride=e.stride,this.usage=e.usage,this}copyAt(e,t,n){e*=this.stride,n*=t.stride;for(let i=0,r=this.stride;i<r;i++)this.array[e+i]=t.array[n+i];return this}set(e,t=0){return this.array.set(e,t),this}clone(e){e.arrayBuffers===void 0&&(e.arrayBuffers={});let t=Op(this.array);e.arrayBuffers[t]===void 0&&(e.arrayBuffers[t]=this.array.slice(0).buffer);let n=new this.array.constructor(e.arrayBuffers[t]),i=new this.constructor(n,this.stride);return i.setUsage(this.usage),i}onUpload(e){return this.onUploadCallback=e,this}toJSON(e){e.arrayBuffers===void 0&&(e.arrayBuffers={});let t=Op(this.array);e.arrayBuffers[t]===void 0&&(e.arrayBuffers[t]=Array.from(new Uint32Array(this.array.slice(0).buffer)));let n={uuid:this.uuid,buffer:t,type:this.array.constructor.name,stride:this.stride};return n.usage=this.usage,n}};function Op(s){return s.buffer._uuid===void 0&&(s.buffer._uuid=Vi()),s.byteOffset===0&&s.byteLength===s.buffer.byteLength?s.buffer._uuid:s.buffer._uuid+":"+s.byteOffset+":"+s.byteLength}var Cn=new N,lo=class s{constructor(e,t,n,i=!1){this.isInterleavedBufferAttribute=!0,this.name="",this.data=e,this.itemSize=t,this.offset=n,this.normalized=i,this._normalizationScale=e!==void 0?mu(e.array):void 0}get count(){return this.data.count}get array(){return this.data.array}set needsUpdate(e){this.data.needsUpdate=e}applyMatrix4(e){for(let t=0,n=this.data.count;t<n;t++)Cn.fromBufferAttribute(this,t),Cn.applyMatrix4(e),this.setXYZ(t,Cn.x,Cn.y,Cn.z);return this}applyNormalMatrix(e){for(let t=0,n=this.count;t<n;t++)Cn.fromBufferAttribute(this,t),Cn.applyNormalMatrix(e),this.setXYZ(t,Cn.x,Cn.y,Cn.z);return this}transformDirection(e){for(let t=0,n=this.count;t<n;t++)Cn.fromBufferAttribute(this,t),Cn.transformDirection(e),this.setXYZ(t,Cn.x,Cn.y,Cn.z);return this}getComponent(e,t){let n=this.array[e*this.data.stride+this.offset+t];return this.normalized&&(n=this._denormalize(n)),n}setComponent(e,t,n){return this.normalized&&(n=this._normalize(n)),this.data.array[e*this.data.stride+this.offset+t]=n,this}setX(e,t){return this.normalized&&(t=this._normalize(t)),this.data.array[e*this.data.stride+this.offset]=t,this}setY(e,t){return this.normalized&&(t=this._normalize(t)),this.data.array[e*this.data.stride+this.offset+1]=t,this}setZ(e,t){return this.normalized&&(t=this._normalize(t)),this.data.array[e*this.data.stride+this.offset+2]=t,this}setW(e,t){return this.normalized&&(t=this._normalize(t)),this.data.array[e*this.data.stride+this.offset+3]=t,this}getX(e){let t=this.data.array[e*this.data.stride+this.offset];return this.normalized&&(t=this._denormalize(t)),t}getY(e){let t=this.data.array[e*this.data.stride+this.offset+1];return this.normalized&&(t=this._denormalize(t)),t}getZ(e){let t=this.data.array[e*this.data.stride+this.offset+2];return this.normalized&&(t=this._denormalize(t)),t}getW(e){let t=this.data.array[e*this.data.stride+this.offset+3];return this.normalized&&(t=this._denormalize(t)),t}setXY(e,t,n){return e=e*this.data.stride+this.offset,this.normalized&&(t=this._normalize(t),n=this._normalize(n)),this.data.array[e+0]=t,this.data.array[e+1]=n,this}setXYZ(e,t,n,i){return e=e*this.data.stride+this.offset,this.normalized&&(t=this._normalize(t),n=this._normalize(n),i=this._normalize(i)),this.data.array[e+0]=t,this.data.array[e+1]=n,this.data.array[e+2]=i,this}setXYZW(e,t,n,i,r){return e=e*this.data.stride+this.offset,this.normalized&&(t=this._normalize(t),n=this._normalize(n),i=this._normalize(i),r=this._normalize(r)),this.data.array[e+0]=t,this.data.array[e+1]=n,this.data.array[e+2]=i,this.data.array[e+3]=r,this}clone(e){if(e===void 0){pa("InterleavedBufferAttribute.clone(): Cloning an interleaved buffer attribute will de-interleave buffer data.");let t=[];for(let n=0;n<this.count;n++){let i=n*this.data.stride+this.offset;for(let r=0;r<this.itemSize;r++)t.push(this.data.array[i+r])}return new It(new this.array.constructor(t),this.itemSize,this.normalized)}else return e.interleavedBuffers===void 0&&(e.interleavedBuffers={}),e.interleavedBuffers[this.data.uuid]===void 0&&(e.interleavedBuffers[this.data.uuid]=this.data.clone(e)),new s(e.interleavedBuffers[this.data.uuid],this.itemSize,this.offset,this.normalized)}toJSON(e){if(e===void 0){pa("InterleavedBufferAttribute.toJSON(): Serializing an interleaved buffer attribute will de-interleave buffer data.");let t=[];for(let n=0;n<this.count;n++){let i=n*this.data.stride+this.offset;for(let r=0;r<this.itemSize;r++)t.push(this.data.array[i+r])}return{itemSize:this.itemSize,type:this.array.constructor.name,array:t,normalized:this.normalized}}else return e.interleavedBuffers===void 0&&(e.interleavedBuffers={}),e.interleavedBuffers[this.data.uuid]===void 0&&(e.interleavedBuffers[this.data.uuid]=this.data.toJSON(e)),{isInterleavedBufferAttribute:!0,itemSize:this.itemSize,data:this.data.uuid,offset:this.offset,normalized:this.normalized}}_denormalize(e){let t=this._normalizationScale;return t!==void 0?Math.max(e/t,-1):Pf(e,this.data.array)}_normalize(e){let t=this._normalizationScale;return t!==void 0?Math.round(e*t):If(e,this.data.array)}},zh=new N,tv=new N,nv=new Ge,Pn=class{constructor(e=new N(1,0,0),t=0){this.isPlane=!0,this.normal=e,this.constant=t}set(e,t){return this.normal.copy(e),this.constant=t,this}setComponents(e,t,n,i){return this.normal.set(e,t,n),this.constant=i,this}setFromNormalAndCoplanarPoint(e,t){return this.normal.copy(e),this.constant=-t.dot(this.normal),this}setFromCoplanarPoints(e,t,n){let i=zh.subVectors(n,t).cross(tv.subVectors(e,t)).normalize();return this.setFromNormalAndCoplanarPoint(i,e),this}copy(e){return this.normal.copy(e.normal),this.constant=e.constant,this}normalize(){let e=1/this.normal.length();return this.normal.multiplyScalar(e),this.constant*=e,this}negate(){return this.constant*=-1,this.normal.negate(),this}distanceToPoint(e){return this.normal.dot(e)+this.constant}distanceToSphere(e){return this.distanceToPoint(e.center)-e.radius}projectPoint(e,t){return t.copy(e).addScaledVector(this.normal,-this.distanceToPoint(e))}intersectLine(e,t,n=!0){let i=e.delta(zh),r=this.normal.dot(i);if(r===0)return this.distanceToPoint(e.start)===0?t.copy(e.start):null;let o=-(e.start.dot(this.normal)+this.constant)/r;return n===!0&&(o<0||o>1)?null:t.copy(e.start).addScaledVector(i,o)}intersectsLine(e){let t=this.distanceToPoint(e.start),n=this.distanceToPoint(e.end);return t<0&&n>0||n<0&&t>0}intersectsBox(e){return e.intersectsPlane(this)}intersectsSphere(e){return e.intersectsPlane(this)}coplanarPoint(e){return e.copy(this.normal).multiplyScalar(-this.constant)}applyMatrix4(e,t){let n=t||nv.getNormalMatrix(e),i=this.coplanarPoint(zh).applyMatrix4(e),r=this.normal.applyMatrix3(n).normalize();return this.constant=-i.dot(r),this}translate(e){return this.constant-=e.dot(this.normal),this}equals(e){return e.normal.equals(this.normal)&&e.constant===this.constant}clone(){return new this.constructor().copy(this)}toJSON(){return{normal:this.normal.toArray(),constant:this.constant}}fromJSON(e){return this.normal.fromArray(e.normal),this.constant=e.constant,this}},iv=0,Hn=class extends wi{constructor(){super(),this.isMaterial=!0,Object.defineProperty(this,"id",{value:iv++}),this.uuid=Vi(),this.name="",this.type="Material",this.blending=Ns,this.side=Un,this.vertexColors=!1,this.opacity=1,this.transparent=!1,this.alphaHash=!1,this.blendSrc=af,this.blendDst=za,this.blendEquation=us,this.blendSrcAlpha=null,this.blendDstAlpha=null,this.blendEquationAlpha=null,this.blendColor=new Ne(0,0,0),this.blendAlpha=0,this.depthFunc=jr,this.depthTest=!0,this.depthWrite=!0,this.stencilWriteMask=255,this.stencilFunc=Hm,this.stencilRef=0,this.stencilFuncMask=255,this.stencilFail=tc,this.stencilZFail=tc,this.stencilZPass=tc,this.stencilWrite=!1,this.clippingPlanes=null,this.clipIntersection=!1,this.clipShadows=!1,this.shadowSide=null,this.colorWrite=!0,this.precision=null,this.polygonOffset=!1,this.polygonOffsetFactor=0,this.polygonOffsetUnits=0,this.dithering=!1,this.alphaToCoverage=!1,this.premultipliedAlpha=!1,this.forceSinglePass=!1,this.allowOverride=!0,this.visible=!0,this.toneMapped=!0,this.userData={},this.version=0,this._alphaTest=0}get alphaTest(){return this._alphaTest}set alphaTest(e){this._alphaTest>0!=e>0&&this.version++,this._alphaTest=e}onBeforeRender(){}onBeforeCompile(){}customProgramCacheKey(){return this.onBeforeCompile.toString()}setValues(e){if(e!==void 0)for(let t in e){let n=e[t];if(n===void 0){Ie(`Material: parameter '${t}' has value of undefined.`);continue}let i=this[t];if(i===void 0){Ie(`Material: '${t}' is not a property of THREE.${this.type}.`);continue}i&&i.isColor?i.set(n):i&&i.isVector2&&n&&n.isVector2||i&&i.isEuler&&n&&n.isEuler||i&&i.isVector3&&n&&n.isVector3?i.copy(n):this[t]=n}}toJSON(e){let t=e===void 0||typeof e=="string";t&&(e={textures:{},images:{}});let n={metadata:{version:4.7,type:"Material",generator:"Material.toJSON"}};n.uuid=this.uuid,n.type=this.type,n.blending=this.blending,n.side=this.side,n.shadowSide=this.shadowSide,n.vertexColors=this.vertexColors,n.opacity=this.opacity,n.transparent=this.transparent,n.blendSrc=this.blendSrc,n.blendDst=this.blendDst,n.blendEquation=this.blendEquation,n.blendSrcAlpha=this.blendSrcAlpha,n.blendDstAlpha=this.blendDstAlpha,n.blendEquationAlpha=this.blendEquationAlpha,n.blendColor=this.blendColor.getHex(),n.blendAlpha=this.blendAlpha,n.depthFunc=this.depthFunc,n.depthTest=this.depthTest,n.depthWrite=this.depthWrite,n.colorWrite=this.colorWrite,n.clipIntersection=this.clipIntersection,n.clipShadows=this.clipShadows,n.stencilWriteMask=this.stencilWriteMask,n.stencilFunc=this.stencilFunc,n.stencilRef=this.stencilRef,n.stencilFuncMask=this.stencilFuncMask,n.stencilFail=this.stencilFail,n.stencilZFail=this.stencilZFail,n.stencilZPass=this.stencilZPass,n.stencilWrite=this.stencilWrite,n.polygonOffset=this.polygonOffset,n.polygonOffsetFactor=this.polygonOffsetFactor,n.polygonOffsetUnits=this.polygonOffsetUnits,n.dithering=this.dithering,n.alphaTest=this.alphaTest,n.alphaHash=this.alphaHash,n.alphaToCoverage=this.alphaToCoverage,n.premultipliedAlpha=this.premultipliedAlpha,n.forceSinglePass=this.forceSinglePass,n.allowOverride=this.allowOverride,n.visible=this.visible,n.toneMapped=this.toneMapped,n.name=this.name,this.color&&this.color.isColor&&(n.color=this.color.getHex()),this.roughness!==void 0&&(n.roughness=this.roughness),this.metalness!==void 0&&(n.metalness=this.metalness),this.sheen!==void 0&&(n.sheen=this.sheen),this.sheenColor&&this.sheenColor.isColor&&(n.sheenColor=this.sheenColor.getHex()),this.sheenRoughness!==void 0&&(n.sheenRoughness=this.sheenRoughness),this.emissive&&this.emissive.isColor&&(n.emissive=this.emissive.getHex()),this.emissiveIntensity!==void 0&&(n.emissiveIntensity=this.emissiveIntensity),this.specular&&this.specular.isColor&&(n.specular=this.specular.getHex()),this.specularIntensity!==void 0&&(n.specularIntensity=this.specularIntensity),this.specularColor&&this.specularColor.isColor&&(n.specularColor=this.specularColor.getHex()),this.shininess!==void 0&&(n.shininess=this.shininess),this.clearcoat!==void 0&&(n.clearcoat=this.clearcoat),this.clearcoatRoughness!==void 0&&(n.clearcoatRoughness=this.clearcoatRoughness),this.diffuseRoughness!==void 0&&(n.diffuseRoughness=this.diffuseRoughness),this.diffuseRoughnessMap&&this.diffuseRoughnessMap.isTexture&&(n.diffuseRoughnessMap=this.diffuseRoughnessMap.toJSON(e).uuid),this.clearcoatMap&&this.clearcoatMap.isTexture&&(n.clearcoatMap=this.clearcoatMap.toJSON(e).uuid),this.clearcoatRoughnessMap&&this.clearcoatRoughnessMap.isTexture&&(n.clearcoatRoughnessMap=this.clearcoatRoughnessMap.toJSON(e).uuid),this.clearcoatNormalMap&&this.clearcoatNormalMap.isTexture&&(n.clearcoatNormalMap=this.clearcoatNormalMap.toJSON(e).uuid,n.clearcoatNormalScale=this.clearcoatNormalScale.toArray()),this.sheenColorMap&&this.sheenColorMap.isTexture&&(n.sheenColorMap=this.sheenColorMap.toJSON(e).uuid),this.sheenRoughnessMap&&this.sheenRoughnessMap.isTexture&&(n.sheenRoughnessMap=this.sheenRoughnessMap.toJSON(e).uuid),this.dispersion!==void 0&&(n.dispersion=this.dispersion),this.retroreflectivity!==void 0&&(n.retroreflectivity=this.retroreflectivity),this.iridescence!==void 0&&(n.iridescence=this.iridescence),this.iridescenceIOR!==void 0&&(n.iridescenceIOR=this.iridescenceIOR),this.iridescenceThicknessMinimum!==void 0&&(n.iridescenceThicknessMinimum=this.iridescenceThicknessMinimum),this.iridescenceThicknessMaximum!==void 0&&(n.iridescenceThicknessMaximum=this.iridescenceThicknessMaximum),this.iridescenceMap&&this.iridescenceMap.isTexture&&(n.iridescenceMap=this.iridescenceMap.toJSON(e).uuid),this.iridescenceThicknessMap&&this.iridescenceThicknessMap.isTexture&&(n.iridescenceThicknessMap=this.iridescenceThicknessMap.toJSON(e).uuid),this.anisotropy!==void 0&&(n.anisotropy=this.anisotropy),this.anisotropyRotation!==void 0&&(n.anisotropyRotation=this.anisotropyRotation),this.anisotropyMap&&this.anisotropyMap.isTexture&&(n.anisotropyMap=this.anisotropyMap.toJSON(e).uuid),this.map&&this.map.isTexture&&(n.map=this.map.toJSON(e).uuid),this.matcap&&this.matcap.isTexture&&(n.matcap=this.matcap.toJSON(e).uuid),this.alphaMap&&this.alphaMap.isTexture&&(n.alphaMap=this.alphaMap.toJSON(e).uuid),this.lightMap&&this.lightMap.isTexture&&(n.lightMap=this.lightMap.toJSON(e).uuid,n.lightMapIntensity=this.lightMapIntensity),this.aoMap&&this.aoMap.isTexture&&(n.aoMap=this.aoMap.toJSON(e).uuid,n.aoMapIntensity=this.aoMapIntensity),this.bumpMap&&this.bumpMap.isTexture&&(n.bumpMap=this.bumpMap.toJSON(e).uuid,n.bumpScale=this.bumpScale),this.normalMap&&this.normalMap.isTexture&&(n.normalMap=this.normalMap.toJSON(e).uuid,n.normalMapType=this.normalMapType,n.normalScale=this.normalScale.toArray()),this.displacementMap&&this.displacementMap.isTexture&&(n.displacementMap=this.displacementMap.toJSON(e).uuid,n.displacementScale=this.displacementScale,n.displacementBias=this.displacementBias),this.roughnessMap&&this.roughnessMap.isTexture&&(n.roughnessMap=this.roughnessMap.toJSON(e).uuid),this.metalnessMap&&this.metalnessMap.isTexture&&(n.metalnessMap=this.metalnessMap.toJSON(e).uuid),this.emissiveMap&&this.emissiveMap.isTexture&&(n.emissiveMap=this.emissiveMap.toJSON(e).uuid),this.specularMap&&this.specularMap.isTexture&&(n.specularMap=this.specularMap.toJSON(e).uuid),this.specularIntensityMap&&this.specularIntensityMap.isTexture&&(n.specularIntensityMap=this.specularIntensityMap.toJSON(e).uuid),this.specularColorMap&&this.specularColorMap.isTexture&&(n.specularColorMap=this.specularColorMap.toJSON(e).uuid),this.envMap&&this.envMap.isTexture&&(n.envMap=this.envMap.toJSON(e).uuid,this.combine!==void 0&&(n.combine=this.combine)),this.envMapRotation!==void 0&&(n.envMapRotation=this.envMapRotation.toArray()),this.envMapIntensity!==void 0&&(n.envMapIntensity=this.envMapIntensity),this.reflectivity!==void 0&&(n.reflectivity=this.reflectivity),this.refractionRatio!==void 0&&(n.refractionRatio=this.refractionRatio),this.gradientMap&&this.gradientMap.isTexture&&(n.gradientMap=this.gradientMap.toJSON(e).uuid),this.transmission!==void 0&&(n.transmission=this.transmission),this.transmissionMap&&this.transmissionMap.isTexture&&(n.transmissionMap=this.transmissionMap.toJSON(e).uuid),this.thickness!==void 0&&(n.thickness=this.thickness),this.thicknessMap&&this.thicknessMap.isTexture&&(n.thicknessMap=this.thicknessMap.toJSON(e).uuid),this.attenuationDistance!==void 0&&(n.attenuationDistance=this.attenuationDistance),this.attenuationColor!==void 0&&(n.attenuationColor=this.attenuationColor.getHex()),this.size!==void 0&&(n.size=this.size),this.sizeAttenuation!==void 0&&(n.sizeAttenuation=this.sizeAttenuation),Array.isArray(this.clippingPlanes)&&this.clippingPlanes.length>0&&(n.clippingPlanes=this.clippingPlanes.map(r=>r.toJSON())),this.rotation!==void 0&&(n.rotation=this.rotation),this.depthPacking!==void 0&&(n.depthPacking=this.depthPacking),this.linewidth!==void 0&&(n.linewidth=this.linewidth),this.linecap!==void 0&&(n.linecap=this.linecap),this.linejoin!==void 0&&(n.linejoin=this.linejoin),this.dashSize!==void 0&&(n.dashSize=this.dashSize),this.gapSize!==void 0&&(n.gapSize=this.gapSize),this.scale!==void 0&&(n.scale=this.scale),this.wireframe!==void 0&&(n.wireframe=this.wireframe),this.wireframeLinewidth!==void 0&&(n.wireframeLinewidth=this.wireframeLinewidth),this.wireframeLinecap!==void 0&&(n.wireframeLinecap=this.wireframeLinecap),this.wireframeLinejoin!==void 0&&(n.wireframeLinejoin=this.wireframeLinejoin),this.flatShading!==void 0&&(n.flatShading=this.flatShading),this.fog!==void 0&&(n.fog=this.fog),Object.keys(this.userData).length>0&&(n.userData=this.userData);function i(r){let o=[];for(let a in r){let l=r[a];delete l.metadata,o.push(l)}return o}if(t){let r=i(e.textures),o=i(e.images);r.length>0&&(n.textures=r),o.length>0&&(n.images=o)}return n}fromJSON(e,t){if(e.uuid!==void 0&&(this.uuid=e.uuid),e.name!==void 0&&(this.name=e.name),e.color!==void 0&&this.color!==void 0&&this.color.setHex(e.color),e.roughness!==void 0&&(this.roughness=e.roughness),e.metalness!==void 0&&(this.metalness=e.metalness),e.sheen!==void 0&&(this.sheen=e.sheen),e.sheenColor!==void 0&&(this.sheenColor=new Ne().setHex(e.sheenColor)),e.sheenRoughness!==void 0&&(this.sheenRoughness=e.sheenRoughness),e.emissive!==void 0&&this.emissive!==void 0&&this.emissive.setHex(e.emissive),e.specular!==void 0&&this.specular!==void 0&&this.specular.setHex(e.specular),e.specularIntensity!==void 0&&(this.specularIntensity=e.specularIntensity),e.specularColor!==void 0&&this.specularColor!==void 0&&this.specularColor.setHex(e.specularColor),e.shininess!==void 0&&(this.shininess=e.shininess),e.clearcoat!==void 0&&(this.clearcoat=e.clearcoat),e.clearcoatRoughness!==void 0&&(this.clearcoatRoughness=e.clearcoatRoughness),e.diffuseRoughness!==void 0&&(this.diffuseRoughness=e.diffuseRoughness),e.dispersion!==void 0&&(this.dispersion=e.dispersion),e.retroreflectivity!==void 0&&(this.retroreflectivity=e.retroreflectivity),e.iridescence!==void 0&&(this.iridescence=e.iridescence),e.iridescenceIOR!==void 0&&(this.iridescenceIOR=e.iridescenceIOR),e.iridescenceThicknessMinimum!==void 0&&(this.iridescenceThicknessMinimum=e.iridescenceThicknessMinimum),e.iridescenceThicknessMaximum!==void 0&&(this.iridescenceThicknessMaximum=e.iridescenceThicknessMaximum),e.iridescenceThicknessRange!==void 0&&(this.iridescenceThicknessMinimum=e.iridescenceThicknessRange[0],this.iridescenceThicknessMaximum=e.iridescenceThicknessRange[1]),e.transmission!==void 0&&(this.transmission=e.transmission),e.thickness!==void 0&&(this.thickness=e.thickness),e.attenuationDistance!==void 0&&(this.attenuationDistance=e.attenuationDistance===null?1/0:e.attenuationDistance),e.attenuationColor!==void 0&&this.attenuationColor!==void 0&&this.attenuationColor.setHex(e.attenuationColor),e.anisotropy!==void 0&&(this.anisotropy=e.anisotropy),e.anisotropyRotation!==void 0&&(this.anisotropyRotation=e.anisotropyRotation),e.fog!==void 0&&(this.fog=e.fog),e.flatShading!==void 0&&(this.flatShading=e.flatShading),e.blending!==void 0&&(this.blending=e.blending),e.combine!==void 0&&(this.combine=e.combine),e.side!==void 0&&(this.side=e.side),e.shadowSide!==void 0&&(this.shadowSide=e.shadowSide),e.opacity!==void 0&&(this.opacity=e.opacity),e.transparent!==void 0&&(this.transparent=e.transparent),e.alphaTest!==void 0&&(this.alphaTest=e.alphaTest),e.alphaHash!==void 0&&(this.alphaHash=e.alphaHash),e.depthFunc!==void 0&&(this.depthFunc=e.depthFunc),e.depthTest!==void 0&&(this.depthTest=e.depthTest),e.depthWrite!==void 0&&(this.depthWrite=e.depthWrite),e.colorWrite!==void 0&&(this.colorWrite=e.colorWrite),e.clippingPlanes!==void 0&&(this.clippingPlanes=e.clippingPlanes.map(n=>new Pn().fromJSON(n))),e.clipIntersection!==void 0&&(this.clipIntersection=e.clipIntersection),e.clipShadows!==void 0&&(this.clipShadows=e.clipShadows),e.depthPacking!==void 0&&(this.depthPacking=e.depthPacking),e.blendSrc!==void 0&&(this.blendSrc=e.blendSrc),e.blendDst!==void 0&&(this.blendDst=e.blendDst),e.blendEquation!==void 0&&(this.blendEquation=e.blendEquation),e.blendSrcAlpha!==void 0&&(this.blendSrcAlpha=e.blendSrcAlpha),e.blendDstAlpha!==void 0&&(this.blendDstAlpha=e.blendDstAlpha),e.blendEquationAlpha!==void 0&&(this.blendEquationAlpha=e.blendEquationAlpha),e.blendColor!==void 0&&this.blendColor!==void 0&&this.blendColor.setHex(e.blendColor),e.blendAlpha!==void 0&&(this.blendAlpha=e.blendAlpha),e.stencilWriteMask!==void 0&&(this.stencilWriteMask=e.stencilWriteMask),e.stencilFunc!==void 0&&(this.stencilFunc=e.stencilFunc),e.stencilRef!==void 0&&(this.stencilRef=e.stencilRef),e.stencilFuncMask!==void 0&&(this.stencilFuncMask=e.stencilFuncMask),e.stencilFail!==void 0&&(this.stencilFail=e.stencilFail),e.stencilZFail!==void 0&&(this.stencilZFail=e.stencilZFail),e.stencilZPass!==void 0&&(this.stencilZPass=e.stencilZPass),e.stencilWrite!==void 0&&(this.stencilWrite=e.stencilWrite),e.wireframe!==void 0&&(this.wireframe=e.wireframe),e.wireframeLinewidth!==void 0&&(this.wireframeLinewidth=e.wireframeLinewidth),e.wireframeLinecap!==void 0&&(this.wireframeLinecap=e.wireframeLinecap),e.wireframeLinejoin!==void 0&&(this.wireframeLinejoin=e.wireframeLinejoin),e.rotation!==void 0&&(this.rotation=e.rotation),e.linewidth!==void 0&&(this.linewidth=e.linewidth),e.linecap!==void 0&&(this.linecap=e.linecap),e.linejoin!==void 0&&(this.linejoin=e.linejoin),e.dashSize!==void 0&&(this.dashSize=e.dashSize),e.gapSize!==void 0&&(this.gapSize=e.gapSize),e.scale!==void 0&&(this.scale=e.scale),e.polygonOffset!==void 0&&(this.polygonOffset=e.polygonOffset),e.polygonOffsetFactor!==void 0&&(this.polygonOffsetFactor=e.polygonOffsetFactor),e.polygonOffsetUnits!==void 0&&(this.polygonOffsetUnits=e.polygonOffsetUnits),e.dithering!==void 0&&(this.dithering=e.dithering),e.alphaToCoverage!==void 0&&(this.alphaToCoverage=e.alphaToCoverage),e.premultipliedAlpha!==void 0&&(this.premultipliedAlpha=e.premultipliedAlpha),e.forceSinglePass!==void 0&&(this.forceSinglePass=e.forceSinglePass),e.allowOverride!==void 0&&(this.allowOverride=e.allowOverride),e.visible!==void 0&&(this.visible=e.visible),e.toneMapped!==void 0&&(this.toneMapped=e.toneMapped),e.userData!==void 0&&(this.userData=e.userData),e.vertexColors!==void 0&&(typeof e.vertexColors=="number"?this.vertexColors=e.vertexColors>0:this.vertexColors=e.vertexColors),e.size!==void 0&&(this.size=e.size),e.sizeAttenuation!==void 0&&(this.sizeAttenuation=e.sizeAttenuation),e.map!==void 0&&(this.map=t[e.map]||null),e.matcap!==void 0&&(this.matcap=t[e.matcap]||null),e.alphaMap!==void 0&&(this.alphaMap=t[e.alphaMap]||null),e.bumpMap!==void 0&&(this.bumpMap=t[e.bumpMap]||null),e.bumpScale!==void 0&&(this.bumpScale=e.bumpScale),e.normalMap!==void 0&&(this.normalMap=t[e.normalMap]||null),e.normalMapType!==void 0&&(this.normalMapType=e.normalMapType),e.normalScale!==void 0){let n=e.normalScale;Array.isArray(n)===!1&&(n=[n,n]),this.normalScale=new Ce().fromArray(n)}return e.displacementMap!==void 0&&(this.displacementMap=t[e.displacementMap]||null),e.displacementScale!==void 0&&(this.displacementScale=e.displacementScale),e.displacementBias!==void 0&&(this.displacementBias=e.displacementBias),e.roughnessMap!==void 0&&(this.roughnessMap=t[e.roughnessMap]||null),e.metalnessMap!==void 0&&(this.metalnessMap=t[e.metalnessMap]||null),e.emissiveMap!==void 0&&(this.emissiveMap=t[e.emissiveMap]||null),e.emissiveIntensity!==void 0&&(this.emissiveIntensity=e.emissiveIntensity),e.specularMap!==void 0&&(this.specularMap=t[e.specularMap]||null),e.specularIntensityMap!==void 0&&(this.specularIntensityMap=t[e.specularIntensityMap]||null),e.specularColorMap!==void 0&&(this.specularColorMap=t[e.specularColorMap]||null),e.envMap!==void 0&&(this.envMap=t[e.envMap]||null),e.envMapRotation!==void 0&&this.envMapRotation.fromArray(e.envMapRotation),e.envMapIntensity!==void 0&&(this.envMapIntensity=e.envMapIntensity),e.reflectivity!==void 0&&(this.reflectivity=e.reflectivity),e.refractionRatio!==void 0&&(this.refractionRatio=e.refractionRatio),e.lightMap!==void 0&&(this.lightMap=t[e.lightMap]||null),e.lightMapIntensity!==void 0&&(this.lightMapIntensity=e.lightMapIntensity),e.aoMap!==void 0&&(this.aoMap=t[e.aoMap]||null),e.aoMapIntensity!==void 0&&(this.aoMapIntensity=e.aoMapIntensity),e.gradientMap!==void 0&&(this.gradientMap=t[e.gradientMap]||null),e.clearcoatMap!==void 0&&(this.clearcoatMap=t[e.clearcoatMap]||null),e.clearcoatRoughnessMap!==void 0&&(this.clearcoatRoughnessMap=t[e.clearcoatRoughnessMap]||null),e.clearcoatNormalMap!==void 0&&(this.clearcoatNormalMap=t[e.clearcoatNormalMap]||null),e.clearcoatNormalScale!==void 0&&(this.clearcoatNormalScale=new Ce().fromArray(e.clearcoatNormalScale)),e.diffuseRoughnessMap!==void 0&&(this.diffuseRoughnessMap=t[e.diffuseRoughnessMap]||null),e.iridescenceMap!==void 0&&(this.iridescenceMap=t[e.iridescenceMap]||null),e.iridescenceThicknessMap!==void 0&&(this.iridescenceThicknessMap=t[e.iridescenceThicknessMap]||null),e.transmissionMap!==void 0&&(this.transmissionMap=t[e.transmissionMap]||null),e.thicknessMap!==void 0&&(this.thicknessMap=t[e.thicknessMap]||null),e.anisotropyMap!==void 0&&(this.anisotropyMap=t[e.anisotropyMap]||null),e.sheenColorMap!==void 0&&(this.sheenColorMap=t[e.sheenColorMap]||null),e.sheenRoughnessMap!==void 0&&(this.sheenRoughnessMap=t[e.sheenRoughnessMap]||null),this}clone(){return new this.constructor().copy(this)}copy(e){this.name=e.name,this.blending=e.blending,this.side=e.side,this.vertexColors=e.vertexColors,this.opacity=e.opacity,this.transparent=e.transparent,this.blendSrc=e.blendSrc,this.blendDst=e.blendDst,this.blendEquation=e.blendEquation,this.blendSrcAlpha=e.blendSrcAlpha,this.blendDstAlpha=e.blendDstAlpha,this.blendEquationAlpha=e.blendEquationAlpha,this.blendColor.copy(e.blendColor),this.blendAlpha=e.blendAlpha,this.depthFunc=e.depthFunc,this.depthTest=e.depthTest,this.depthWrite=e.depthWrite,this.stencilWriteMask=e.stencilWriteMask,this.stencilFunc=e.stencilFunc,this.stencilRef=e.stencilRef,this.stencilFuncMask=e.stencilFuncMask,this.stencilFail=e.stencilFail,this.stencilZFail=e.stencilZFail,this.stencilZPass=e.stencilZPass,this.stencilWrite=e.stencilWrite;let t=e.clippingPlanes,n=null;if(t!==null){let i=t.length;n=new Array(i);for(let r=0;r!==i;++r)n[r]=t[r].clone()}return this.clippingPlanes=n,this.clipIntersection=e.clipIntersection,this.clipShadows=e.clipShadows,this.shadowSide=e.shadowSide,this.colorWrite=e.colorWrite,this.precision=e.precision,this.polygonOffset=e.polygonOffset,this.polygonOffsetFactor=e.polygonOffsetFactor,this.polygonOffsetUnits=e.polygonOffsetUnits,this.dithering=e.dithering,this.alphaTest=e.alphaTest,this.alphaHash=e.alphaHash,this.alphaToCoverage=e.alphaToCoverage,this.premultipliedAlpha=e.premultipliedAlpha,this.forceSinglePass=e.forceSinglePass,this.allowOverride=e.allowOverride,this.visible=e.visible,this.toneMapped=e.toneMapped,this.userData=JSON.parse(JSON.stringify(e.userData)),this}dispose(){this.dispatchEvent({type:"dispose"})}set needsUpdate(e){e===!0&&this.version++}};var es=new N,kh=new N,Il=new N,Ll=new N,Gn=class{constructor(e=new N,t=new N(0,0,-1)){this.origin=e,this.direction=t}set(e,t){return this.origin.copy(e),this.direction.copy(t),this}copy(e){return this.origin.copy(e.origin),this.direction.copy(e.direction),this}at(e,t){return t.copy(this.origin).addScaledVector(this.direction,e)}lookAt(e){return this.direction.copy(e).sub(this.origin).normalize(),this}recast(e){return this.origin.copy(this.at(e,es)),this}closestPointToPoint(e,t){t.subVectors(e,this.origin);let n=t.dot(this.direction);return n<0?t.copy(this.origin):t.copy(this.origin).addScaledVector(this.direction,n)}distanceToPoint(e){return Math.sqrt(this.distanceSqToPoint(e))}distanceSqToPoint(e){let t=es.subVectors(e,this.origin).dot(this.direction);return t<0?this.origin.distanceToSquared(e):(es.copy(this.origin).addScaledVector(this.direction,t),es.distanceToSquared(e))}distanceSqToSegment(e,t,n,i){kh.copy(e).add(t).multiplyScalar(.5),Il.copy(t).sub(e).normalize(),Ll.copy(this.origin).sub(kh);let r=e.distanceTo(t)*.5,o=-this.direction.dot(Il),a=Ll.dot(this.direction),l=-Ll.dot(Il),c=Ll.lengthSq(),u=Math.abs(1-o*o),h,f,d,m;if(u>0)if(h=o*l-a,f=o*a-l,m=r*u,h>=0)if(f>=-m)if(f<=m){let x=1/u;h*=x,f*=x,d=h*(h+o*f+2*a)+f*(o*h+f+2*l)+c}else f=r,h=Math.max(0,-(o*f+a)),d=-h*h+f*(f+2*l)+c;else f=-r,h=Math.max(0,-(o*f+a)),d=-h*h+f*(f+2*l)+c;else f<=-m?(h=Math.max(0,-(-o*r+a)),f=h>0?-r:Math.min(Math.max(-r,-l),r),d=-h*h+f*(f+2*l)+c):f<=m?(h=0,f=Math.min(Math.max(-r,-l),r),d=f*(f+2*l)+c):(h=Math.max(0,-(o*r+a)),f=h>0?r:Math.min(Math.max(-r,-l),r),d=-h*h+f*(f+2*l)+c);else f=o>0?-r:r,h=Math.max(0,-(o*f+a)),d=-h*h+f*(f+2*l)+c;return n&&n.copy(this.origin).addScaledVector(this.direction,h),i&&i.copy(kh).addScaledVector(Il,f),d}intersectSphere(e,t){if(e.radius<0)return null;es.subVectors(e.center,this.origin);let n=es.dot(this.direction),i=es.dot(es)-n*n,r=e.radius*e.radius;if(i>r)return null;let o=Math.sqrt(r-i),a=n-o,l=n+o;return l<0?null:a<0?this.at(l,t):this.at(a,t)}intersectsSphere(e){return e.radius<0?!1:this.distanceSqToPoint(e.center)<=e.radius*e.radius}distanceToPlane(e){let t=e.normal.dot(this.direction);if(t===0)return e.distanceToPoint(this.origin)===0?0:null;let n=-(this.origin.dot(e.normal)+e.constant)/t;return n>=0?n:null}intersectPlane(e,t){let n=this.distanceToPlane(e);return n===null?null:this.at(n,t)}intersectsPlane(e){let t=e.distanceToPoint(this.origin);return t===0||e.normal.dot(this.direction)*t<0}intersectBox(e,t){let n,i,r,o,a,l,c=1/this.direction.x,u=1/this.direction.y,h=1/this.direction.z,f=this.origin;return c>=0?(n=(e.min.x-f.x)*c,i=(e.max.x-f.x)*c):(n=(e.max.x-f.x)*c,i=(e.min.x-f.x)*c),u>=0?(r=(e.min.y-f.y)*u,o=(e.max.y-f.y)*u):(r=(e.max.y-f.y)*u,o=(e.min.y-f.y)*u),n>o||r>i||((r>n||isNaN(n))&&(n=r),(o<i||isNaN(i))&&(i=o),h>=0?(a=(e.min.z-f.z)*h,l=(e.max.z-f.z)*h):(a=(e.max.z-f.z)*h,l=(e.min.z-f.z)*h),n>l||a>i)||((a>n||n!==n)&&(n=a),(l<i||i!==i)&&(i=l),i<0)?null:this.at(n>=0?n:i,t)}intersectsBox(e){return this.intersectBox(e,es)!==null}intersectTriangle(e,t,n,i,r){let o=this.origin,a=this.direction,l=a.x,c=a.y,u=a.z,h=e.x-o.x,f=e.y-o.y,d=e.z-o.z,m=t.x-o.x,x=t.y-o.y,p=t.z-o.z,g=n.x-o.x,y=n.y-o.y,S=n.z-o.z,_=Math.abs(l),w=Math.abs(c),b=Math.abs(u),v,M,A,T,C,P,I,D,B,k,V,Z;if(_>=w&&_>=b?(A=l,P=h,B=m,Z=g,l>=0?(v=c,M=u,T=f,C=d,I=x,D=p,k=y,V=S):(v=u,M=c,T=d,C=f,I=p,D=x,k=S,V=y)):w>=b?(A=c,P=f,B=x,Z=y,c>=0?(v=u,M=l,T=d,C=h,I=p,D=m,k=S,V=g):(v=l,M=u,T=h,C=d,I=m,D=p,k=g,V=S)):(A=u,P=d,B=p,Z=S,u>=0?(v=l,M=c,T=h,C=f,I=m,D=x,k=g,V=y):(v=c,M=l,T=f,C=h,I=x,D=m,k=y,V=g)),A===0)return null;let U=v/A,G=M/A,H=1/A,J=T-U*P,oe=C-G*P,Y=I-U*B,ae=D-G*B,ge=k-U*Z,we=V-G*Z,ce=ge*ae-we*Y,Ve=J*we-oe*ge,Vt=Y*oe-ae*J;if(i){if(ce<0||Ve<0||Vt<0)return null}else if((ce<0||Ve<0||Vt<0)&&(ce>0||Ve>0||Vt>0))return null;let Ue=ce+Ve+Vt;if(Ue===0)return null;let ct=H*(ce*P+Ve*B+Vt*Z);return(Ue>0?ct<0:ct>0)?null:this.at(ct/Ue,r)}applyMatrix4(e){return this.origin.applyMatrix4(e),this.direction.transformDirection(e),this}equals(e){return e.origin.equals(this.origin)&&e.direction.equals(this.direction)}clone(){return new this.constructor().copy(this)}},fi=class extends Hn{constructor(e){super(),this.isMeshBasicMaterial=!0,this.type="MeshBasicMaterial",this.color=new Ne(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new $n,this.combine=lf,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.specularMap=e.specularMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapRotation.copy(e.envMapRotation),this.combine=e.combine,this.reflectivity=e.reflectivity,this.refractionRatio=e.refractionRatio,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.fog=e.fog,this}},zp=new Me,Qs=new Gn,Nl=new dn,kp=new N,Dl=new N,Ul=new N,Fl=new N,Vp=new N,Hp=new N,Gp=new N,Bl=new Ce,Ol=new Ce,zl=new Ce,Vh=new tt,kl=new tt,Wp=new N,Vl=new N,ot=class extends Xt{constructor(e=new _t,t=new fi){super(),this.isMesh=!0,this.type="Mesh",this.geometry=e,this.material=t,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.count=1,this.updateMorphTargets()}copy(e,t){return super.copy(e,t),e.morphTargetInfluences!==void 0?this.morphTargetInfluences=e.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,e.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},e.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(e.material)?e.material.slice():e.material,this.geometry=e.geometry,this.count=e.count,this}updateMorphTargets(){let t=this.geometry.morphAttributes,n=Object.keys(t);if(n.length>0){let i=t[n[0]];if(i!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,o=i.length;r<o;r++){let a=i[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[a]=r}}}}getVertexPosition(e,t){return this.getVertexAttribute("position",e,t)}getVertexAttribute(e,t,n){let i=this.geometry,r=i.attributes[e],o=i.morphAttributes[e],a=i.morphTargetsRelative;n.fromBufferAttribute(r,t);let l=this.morphTargetInfluences;if(o&&l){kl.setScalar(0);for(let c=0,u=o.length;c<u;c++){let h=l[c];h!==0&&(Vh.fromBufferAttribute(o[c],t),a?kl.addScaledVector(Vh,h):kl.addScaledVector(Vh.sub(n),h))}n.add(kl)}return n}intersectsFrustum(e){return e.intersectsObject(this)}raycast(e,t){let n=this.geometry,i=this.material,r=this.matrixWorld;i!==void 0&&(n.boundingSphere===null&&n.computeBoundingSphere(),Nl.copy(n.boundingSphere),Nl.applyMatrix4(r),Qs.copy(e.ray).recast(e.near),!(Nl.containsPoint(Qs.origin)===!1&&(Qs.intersectSphere(Nl,kp)===null||Qs.origin.distanceToSquared(kp)>(e.far-e.near)**2))&&(zp.copy(r).invert(),Qs.copy(e.ray).applyMatrix4(zp),!(n.boundingBox!==null&&Qs.intersectsBox(n.boundingBox)===!1)&&this._computeIntersections(e,t,Qs)))}_computeIntersections(e,t,n){let i,r=this.geometry,o=this.material,a=r.index,l=r.attributes.position,c=r.attributes.uv,u=r.attributes.uv1,h=r.attributes.normal,f=r.groups,d=r.drawRange;if(a!==null)if(Array.isArray(o))for(let m=0,x=f.length;m<x;m++){let p=f[m],g=o[p.materialIndex],y=Math.max(p.start,d.start),S=Math.min(a.count,Math.min(p.start+p.count,d.start+d.count));for(let _=y,w=S;_<w;_+=3){let b=a.getX(_),v=a.getX(_+1),M=a.getX(_+2);i=Hl(this,g,e,n,c,u,h,b,v,M),i&&(i.faceIndex=Math.floor(_/3),i.face.materialIndex=p.materialIndex,t.push(i))}}else{let m=Math.max(0,d.start),x=Math.min(a.count,d.start+d.count);for(let p=m,g=x;p<g;p+=3){let y=a.getX(p),S=a.getX(p+1),_=a.getX(p+2);i=Hl(this,o,e,n,c,u,h,y,S,_),i&&(i.faceIndex=Math.floor(p/3),t.push(i))}}else if(l!==void 0)if(Array.isArray(o))for(let m=0,x=f.length;m<x;m++){let p=f[m],g=o[p.materialIndex],y=Math.max(p.start,d.start),S=Math.min(l.count,Math.min(p.start+p.count,d.start+d.count));for(let _=y,w=S;_<w;_+=3){let b=_,v=_+1,M=_+2;i=Hl(this,g,e,n,c,u,h,b,v,M),i&&(i.faceIndex=Math.floor(_/3),i.face.materialIndex=p.materialIndex,t.push(i))}}else{let m=Math.max(0,d.start),x=Math.min(l.count,d.start+d.count);for(let p=m,g=x;p<g;p+=3){let y=p,S=p+1,_=p+2;i=Hl(this,o,e,n,c,u,h,y,S,_),i&&(i.faceIndex=Math.floor(p/3),t.push(i))}}}};function sv(s,e,t,n,i,r,o,a){let l;if(e.side===ln?l=n.intersectTriangle(o,r,i,!0,a):l=n.intersectTriangle(i,r,o,e.side===Un,a),l===null)return null;Vl.copy(a),Vl.applyMatrix4(s.matrixWorld);let c=t.ray.origin.distanceTo(Vl);return c<t.near||c>t.far?null:{distance:c,point:Vl.clone(),object:s}}function Hl(s,e,t,n,i,r,o,a,l,c){s.getVertexAttribute("position",a,Dl),s.getVertexAttribute("position",l,Ul),s.getVertexAttribute("position",c,Fl);let u=sv(s,e,t,n,Dl,Ul,Fl,Wp);if(u){let h=new N;jn.getBarycoord(Wp,Dl,Ul,Fl,h),i&&(s.getVertexAttribute("uv",a,Bl),s.getVertexAttribute("uv",l,Ol),s.getVertexAttribute("uv",c,zl),u.uv=new Ce().addScaledVector(Bl,h.x).addScaledVector(Ol,h.y).addScaledVector(zl,h.z)),r&&(s.getVertexAttribute("uv1",a,Bl),s.getVertexAttribute("uv1",l,Ol),s.getVertexAttribute("uv1",c,zl),u.uv1=new Ce().addScaledVector(Bl,h.x).addScaledVector(Ol,h.y).addScaledVector(zl,h.z)),o&&(s.getVertexAttribute("normal",a,Vp),s.getVertexAttribute("normal",l,Hp),s.getVertexAttribute("normal",c,Gp),u.normal=new N().addScaledVector(Vp,h.x).addScaledVector(Hp,h.y).addScaledVector(Gp,h.z),u.normal.dot(n.direction)>0&&u.normal.multiplyScalar(-1));let f={a,b:l,c,normal:new N,materialIndex:0};jn.getNormal(Dl,Ul,Fl,f.normal),u.face=f,u.barycoord=h}return u}var sa=new tt,Xp=new tt,qp=new tt,Yp=new tt,ra=new tt,Gl=new N,Hh=new dn,Kp=new Me,Gh=new Gn,xa=class extends ot{constructor(e,t){super(e,t),this.isSkinnedMesh=!0,this.type="SkinnedMesh",this.bindMode=Kh,this.bindMatrix=new Me,this.bindMatrixInverse=new Me,this.boundingBox=null,this.boundingSphere=null}computeBoundingBox(){let e=this.geometry;this.boundingBox===null&&(this.boundingBox=new pt),this.boundingBox.makeEmpty();let t=e.getAttribute("position");for(let n=0;n<t.count;n++)this.getVertexPosition(n,Gl),this.boundingBox.expandByPoint(Gl)}computeBoundingSphere(){let e=this.geometry;this.boundingSphere===null&&(this.boundingSphere=new dn),this.boundingSphere.makeEmpty();let t=e.getAttribute("position");for(let n=0;n<t.count;n++)this.getVertexPosition(n,Gl),this.boundingSphere.expandByPoint(Gl)}copy(e,t){return super.copy(e,t),this.bindMode=e.bindMode,this.bindMatrix.copy(e.bindMatrix),this.bindMatrixInverse.copy(e.bindMatrixInverse),this.skeleton=e.skeleton,this.boundingBox=e.boundingBox!==null?e.boundingBox.clone():null,this.boundingSphere=e.boundingSphere!==null?e.boundingSphere.clone():null,this}raycast(e,t){let n=this.material,i=this.matrixWorld;n!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),Hh.copy(this.boundingSphere),Hh.applyMatrix4(i),e.ray.intersectsSphere(Hh)!==!1&&(Kp.copy(i).invert(),Gh.copy(e.ray).applyMatrix4(Kp),!(this.boundingBox!==null&&Gh.intersectsBox(this.boundingBox)===!1)&&this._computeIntersections(e,t,Gh)))}getVertexAttribute(e,t,n){return super.getVertexAttribute(e,t,n),e==="position"?this.applyBoneTransform(t,n):(e==="normal"||e==="tangent")&&(ra.set(n.x,n.y,n.z,0),this.applyBoneTransform(t,ra),n.x=ra.x,n.y=ra.y,n.z=ra.z),n}bind(e,t){this.skeleton=e,t===void 0&&(this.updateMatrixWorld(!0),this.skeleton.calculateInverses(),t=this.matrixWorld),this.bindMatrix.copy(t),this.bindMatrixInverse.copy(t).invert()}pose(){this.skeleton.pose()}normalizeSkinWeights(){let e=new tt,t=this.geometry.attributes.skinWeight;for(let n=0,i=t.count;n<i;n++){e.fromBufferAttribute(t,n);let r=1/e.manhattanLength();r!==1/0?e.multiplyScalar(r):e.set(1,0,0,0),t.setXYZW(n,e.x,e.y,e.z,e.w)}}updateMatrixWorld(e){super.updateMatrixWorld(e),this.bindMode===Kh?this.bindMatrixInverse.copy(this.matrixWorld).invert():this.bindMode===Fm?this.bindMatrixInverse.copy(this.bindMatrix).invert():Ie("SkinnedMesh: Unrecognized bindMode: "+this.bindMode)}applyBoneTransform(e,t){let n=this.skeleton,i=this.geometry;Xp.fromBufferAttribute(i.attributes.skinIndex,e),qp.fromBufferAttribute(i.attributes.skinWeight,e),t.isVector4?(sa.copy(t),t.set(0,0,0,0)):(sa.set(t.x,t.y,t.z,1),t.set(0,0,0)),sa.applyMatrix4(this.bindMatrix);for(let r=0;r<4;r++){let o=qp.getComponent(r);if(o!==0){let a=Xp.getComponent(r);Yp.copy(sa).applyMatrix4(n.boneInverses[a]).applyMatrix4(n.bones[a].matrixWorld),t.addScaledVector(Yp,o)}}return t.isVector4&&(t.w=sa.w),t.applyMatrix4(this.bindMatrixInverse)}},co=class extends Xt{constructor(){super(),this.isBone=!0,this.type="Bone"}},Ti=class extends Wt{constructor(e=null,t=1,n=1,i,r,o,a,l,c=Rt,u=Rt,h,f){super(null,o,a,l,c,u,i,r,h,f),this.isDataTexture=!0,this.image={data:e,width:t,height:n},this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}},Zp=new Me,rv=new Me,va=class s{constructor(e=[],t=[]){this.uuid=Vi(),this.bones=e.slice(0),this.boneInverses=t,this.boneMatrices=null,this.previousBoneMatrices=null,this.boneTexture=null,this.previousBoneTexture=null,this.init()}init(){let e=this.bones,t=this.boneInverses;if(this.boneMatrices=new Float32Array(e.length*16),t.length===0)this.calculateInverses();else if(e.length!==t.length){Ie("Skeleton: Number of inverse bone matrices does not match amount of bones."),this.boneInverses=[];for(let n=0,i=this.bones.length;n<i;n++)this.boneInverses.push(new Me)}}calculateInverses(){this.boneInverses.length=0;for(let e=0,t=this.bones.length;e<t;e++){let n=new Me;this.bones[e]&&n.copy(this.bones[e].matrixWorld).invert(),this.boneInverses.push(n)}}pose(){for(let e=0,t=this.bones.length;e<t;e++){let n=this.bones[e];n&&n.matrixWorld.copy(this.boneInverses[e]).invert()}for(let e=0,t=this.bones.length;e<t;e++){let n=this.bones[e];n&&(n.parent&&n.parent.isBone?(n.matrix.copy(n.parent.matrixWorld).invert(),n.matrix.multiply(n.matrixWorld)):n.matrix.copy(n.matrixWorld),n.matrix.decompose(n.position,n.quaternion,n.scale))}}update(){let e=this.bones,t=this.boneInverses,n=this.boneMatrices,i=this.boneTexture;for(let r=0,o=e.length;r<o;r++){let a=e[r]?e[r].matrixWorld:rv;Zp.multiplyMatrices(a,t[r]),Zp.toArray(n,r*16)}i!==null&&(i.needsUpdate=!0)}clone(){return new s(this.bones,this.boneInverses)}computeBoneTexture(){let e=Math.sqrt(this.bones.length*4);e=Math.ceil(e/4)*4,e=Math.max(e,4);let t=new Float32Array(e*e*4);t.set(this.boneMatrices);let n=new Ti(t,e,e,di,Fn);return n.needsUpdate=!0,this.boneMatrices=t,this.boneTexture=n,this}getBoneByName(e){for(let t=0,n=this.bones.length;t<n;t++){let i=this.bones[t];if(i.name===e)return i}}dispose(){this.boneTexture!==null&&(this.boneTexture.dispose(),this.boneTexture=null),this.previousBoneTexture!==null&&(this.previousBoneTexture.dispose(),this.previousBoneTexture=null)}fromJSON(e,t){this.uuid=e.uuid;for(let n=0,i=e.bones.length;n<i;n++){let r=e.bones[n],o=t[r];o===void 0&&(Ie("Skeleton: No bone found with UUID:",r),o=new co),this.bones.push(o),this.boneInverses.push(new Me().fromArray(e.boneInverses[n]))}return this.init(),this}toJSON(){let e={metadata:{version:4.7,type:"Skeleton",generator:"Skeleton.toJSON"},bones:[],boneInverses:[]};e.uuid=this.uuid;let t=this.bones,n=this.boneInverses;for(let i=0,r=t.length;i<r;i++){let o=t[i];e.bones.push(o.uuid);let a=n[i];e.boneInverses.push(a.toArray())}return e}},wn=class extends It{constructor(e,t,n,i=1){super(e,t,n),this.isInstancedBufferAttribute=!0,this.meshPerAttribute=i}copy(e){return super.copy(e),this.meshPerAttribute=e.meshPerAttribute,this}toJSON(){let e=super.toJSON();return e.meshPerAttribute=this.meshPerAttribute,e.isInstancedBufferAttribute=!0,e}},Xr=new Me,Jp=new Me,Wl=[],$p=new pt,ov=new Me,oa=new ot,aa=new dn,Qn=class extends ot{constructor(e,t,n){super(e,t),this.isInstancedMesh=!0,this.instanceMatrix=new wn(new Float32Array(n*16),16),this.instanceColor=null,this.morphTexture=null,this.previousMorphTexture=null,this.count=n,this.boundingBox=null,this.boundingSphere=null;for(let i=0;i<n;i++)this.setMatrixAt(i,ov)}computeBoundingBox(){let e=this.geometry,t=this.count;this.boundingBox===null&&(this.boundingBox=new pt),e.boundingBox===null&&e.computeBoundingBox(),this.boundingBox.makeEmpty();for(let n=0;n<t;n++)this.getMatrixAt(n,Xr),$p.copy(e.boundingBox).applyMatrix4(Xr),this.boundingBox.union($p)}computeBoundingSphere(){let e=this.geometry,t=this.count;this.boundingSphere===null&&(this.boundingSphere=new dn),e.boundingSphere===null&&e.computeBoundingSphere(),this.boundingSphere.makeEmpty();for(let n=0;n<t;n++)this.getMatrixAt(n,Xr),aa.copy(e.boundingSphere).applyMatrix4(Xr),this.boundingSphere.union(aa)}copy(e,t){return super.copy(e,t),this.instanceMatrix.copy(e.instanceMatrix),this.morphTexture=e.morphTexture!==null?e.morphTexture.clone():null,this.instanceColor=e.instanceColor!==null?e.instanceColor.clone():null,this.count=e.count,this.boundingBox=e.boundingBox!==null?e.boundingBox.clone():null,this.boundingSphere=e.boundingSphere!==null?e.boundingSphere.clone():null,this}getColorAt(e,t){return this.instanceColor===null?t.setRGB(1,1,1):t.fromArray(this.instanceColor.array,e*3)}getMatrixAt(e,t){return t.fromArray(this.instanceMatrix.array,e*16)}getMorphAt(e,t){let n=t.morphTargetInfluences,i=this.morphTexture.source.data.data,r=n.length+1,o=e*r+1;for(let a=0;a<n.length;a++)n[a]=i[o+a]}raycast(e,t){let n=this.matrixWorld,i=this.count;if(oa.geometry=this.geometry,oa.material=this.material,oa.material!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),aa.copy(this.boundingSphere),aa.applyMatrix4(n),e.ray.intersectsSphere(aa)!==!1))for(let r=0;r<i;r++){this.getMatrixAt(r,Xr),Jp.multiplyMatrices(n,Xr),oa.matrixWorld=Jp,oa.raycast(e,Wl);for(let o=0,a=Wl.length;o<a;o++){let l=Wl[o];l.instanceId=r,l.object=this,t.push(l)}Wl.length=0}}setColorAt(e,t){return this.instanceColor===null&&(this.instanceColor=new wn(new Float32Array(this.instanceMatrix.count*3).fill(1),3)),t.toArray(this.instanceColor.array,e*3),this}setMatrixAt(e,t){return t.toArray(this.instanceMatrix.array,e*16),this}setMorphAt(e,t){let n=t.morphTargetInfluences,i=n.length+1;this.morphTexture===null&&(this.morphTexture=new Ti(new Float32Array(i*this.count),i,this.count,Uc,Fn));let r=this.morphTexture.source.data.data,o=0;for(let c=0;c<n.length;c++)o+=n[c];let a=this.geometry.morphTargetsRelative?1:1-o,l=i*e;return r[l]=a,r.set(n,l+1),this}updateMorphTargets(){}dispose(){super.dispose(),this.instanceMatrix.dispose(),this.instanceColor!==null&&this.instanceColor.dispose(),this.morphTexture!==null&&(this.morphTexture.dispose(),this.morphTexture=null),this.previousMorphTexture!==null&&(this.previousMorphTexture.dispose(),this.previousMorphTexture=null)}},er=new dn,av=new Ce(.5,.5),Xl=new N,Fi=class{constructor(e=new Pn,t=new Pn,n=new Pn,i=new Pn,r=new Pn,o=new Pn){this.planes=[e,t,n,i,r,o]}set(e,t,n,i,r,o){let a=this.planes;return a[0].copy(e),a[1].copy(t),a[2].copy(n),a[3].copy(i),a[4].copy(r),a[5].copy(o),this}copy(e){let t=this.planes;for(let n=0;n<6;n++)t[n].copy(e.planes[n]);return this}setFromProjectionMatrix(e,t=ui,n=!1){let i=this.planes,r=e.elements,o=r[0],a=r[1],l=r[2],c=r[3],u=r[4],h=r[5],f=r[6],d=r[7],m=r[8],x=r[9],p=r[10],g=r[11],y=r[12],S=r[13],_=r[14],w=r[15];if(i[0].setComponents(c-o,d-u,g-m,w-y).normalize(),i[1].setComponents(c+o,d+u,g+m,w+y).normalize(),i[2].setComponents(c+a,d+h,g+x,w+S).normalize(),i[3].setComponents(c-a,d-h,g-x,w-S).normalize(),n)i[4].setComponents(l,f,p,_).normalize(),i[5].setComponents(c-l,d-f,g-p,w-_).normalize();else if(i[4].setComponents(c-l,d-f,g-p,w-_).normalize(),t===ui)i[5].setComponents(c+l,d+f,g+p,w+_).normalize();else if(t===eo)i[5].setComponents(l,f,p,_).normalize();else throw new Error("THREE.Frustum.setFromProjectionMatrix(): Invalid coordinate system: "+t);return this}intersectsObject(e){if(e.boundingSphere!==void 0)e.boundingSphere===null&&e.computeBoundingSphere(),er.copy(e.boundingSphere).applyMatrix4(e.matrixWorld);else{let t=e.geometry;t.boundingSphere===null&&t.computeBoundingSphere(),er.copy(t.boundingSphere).applyMatrix4(e.matrixWorld)}return this.intersectsSphere(er)}intersectsSprite(e){er.center.set(0,0,0);let t=av.distanceTo(e.center);return er.radius=.7071067811865476+t,er.applyMatrix4(e.matrixWorld),this.intersectsSphere(er)}intersectsSphere(e){let t=this.planes,n=e.center,i=-e.radius;for(let r=0;r<6;r++)if(t[r].distanceToPoint(n)<i)return!1;return!0}intersectsBox(e){let t=this.planes;for(let n=0;n<6;n++){let i=t[n];if(Xl.x=i.normal.x>0?e.max.x:e.min.x,Xl.y=i.normal.y>0?e.max.y:e.min.y,Xl.z=i.normal.z>0?e.max.z:e.min.z,i.distanceToPoint(Xl)<0)return!1}return!0}containsPoint(e){let t=this.planes;for(let n=0;n<6;n++)if(t[n].distanceToPoint(e)<0)return!1;return!0}clone(){return new this.constructor().copy(this)}},jp=new Me,fc=class s{constructor(){this.coordinateSystem=ui,this._frustums=[],this._count=0}setFromArrayCamera(e){let t=e.cameras,n=this._frustums;for(let i=0;i<t.length;i++){let r=t[i];jp.multiplyMatrices(r.projectionMatrix,r.matrixWorldInverse),n[i]===void 0&&(n[i]=new Fi),n[i].setFromProjectionMatrix(jp,r.coordinateSystem,r.reversedDepth)}return this._count=t.length,this}getFrustum(e){return this._frustums[e]}intersectsObject(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsObject(e))return!0;return!1}intersectsSprite(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsSprite(e))return!0;return!1}intersectsSphere(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsSphere(e))return!0;return!1}intersectsBox(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsBox(e))return!0;return!1}containsPoint(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].containsPoint(e))return!0;return!1}copy(e){this.coordinateSystem=e.coordinateSystem;let t=this._frustums,n=e._frustums;for(let i=0;i<e._count;i++)t[i]===void 0&&(t[i]=new Fi),t[i].copy(n[i]);return this._count=e._count,this}clone(){return new s().copy(this)}};var uo=class extends Hn{constructor(e){super(),this.isLineBasicMaterial=!0,this.type="LineBasicMaterial",this.color=new Ne(16777215),this.map=null,this.linewidth=1,this.linecap="round",this.linejoin="round",this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.linewidth=e.linewidth,this.linecap=e.linecap,this.linejoin=e.linejoin,this.fog=e.fog,this}},dc=new N,pc=new N,Qp=new Me,la=new Gn,ql=new dn,Wh=new N,em=new N,or=class extends Xt{constructor(e=new _t,t=new uo){super(),this.isLine=!0,this.type="Line",this.geometry=e,this.material=t,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.updateMorphTargets()}copy(e,t){return super.copy(e,t),e.morphTargetInfluences!==void 0?this.morphTargetInfluences=e.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,e.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},e.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(e.material)?e.material.slice():e.material,this.geometry=e.geometry,this}computeLineDistances(){let e=this.geometry;if(e.index===null){let t=e.attributes.position,n=[0];for(let i=1,r=t.count;i<r;i++)dc.fromBufferAttribute(t,i-1),pc.fromBufferAttribute(t,i),n[i]=n[i-1],n[i]+=dc.distanceTo(pc);e.setAttribute("lineDistance",new Ye(n,1))}else Ie("Line.computeLineDistances(): Computation only possible with non-indexed BufferGeometry.");return this}intersectsFrustum(e){return e.intersectsObject(this)}raycast(e,t){let n=this.geometry,i=this.matrixWorld,r=e.params.Line.threshold,o=n.drawRange;if(n.boundingSphere===null&&n.computeBoundingSphere(),ql.copy(n.boundingSphere),ql.applyMatrix4(i),ql.radius+=r,e.ray.intersectsSphere(ql)===!1)return;Qp.copy(i).invert(),la.copy(e.ray).applyMatrix4(Qp);let a=r/i.getMaxScaleOnAxis(),l=a*a,c=this.isLineSegments?2:1,u=n.index,f=n.attributes.position;if(u!==null){let d=Math.max(0,o.start),m=Math.min(u.count,o.start+o.count);for(let x=d,p=m-1;x<p;x+=c){let g=u.getX(x),y=u.getX(x+1),S=Yl(this,e,la,l,g,y,x);S&&t.push(S)}if(this.isLineLoop){let x=u.getX(m-1),p=u.getX(d),g=Yl(this,e,la,l,x,p,m-1);g&&t.push(g)}}else{let d=Math.max(0,o.start),m=Math.min(f.count,o.start+o.count);for(let x=d,p=m-1;x<p;x+=c){let g=Yl(this,e,la,l,x,x+1,x);g&&t.push(g)}if(this.isLineLoop){let x=Yl(this,e,la,l,m-1,d,m-1);x&&t.push(x)}}}updateMorphTargets(){let t=this.geometry.morphAttributes,n=Object.keys(t);if(n.length>0){let i=t[n[0]];if(i!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,o=i.length;r<o;r++){let a=i[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[a]=r}}}}};function Yl(s,e,t,n,i,r,o){let a=s.geometry.attributes.position;if(dc.fromBufferAttribute(a,i),pc.fromBufferAttribute(a,r),t.distanceSqToSegment(dc,pc,Wh,em)>n)return;Wh.applyMatrix4(s.matrixWorld);let c=e.ray.origin.distanceTo(Wh);if(!(c<e.near||c>e.far))return{distance:c,point:em.clone().applyMatrix4(s.matrixWorld),index:o,face:null,faceIndex:null,barycoord:null,object:s}}var tm=new N,nm=new N,ya=class extends or{constructor(e,t){super(e,t),this.isLineSegments=!0,this.type="LineSegments"}computeLineDistances(){let e=this.geometry;if(e.index===null){let t=e.attributes.position,n=[];for(let i=0,r=t.count;i<r;i+=2)tm.fromBufferAttribute(t,i),nm.fromBufferAttribute(t,i+1),n[i]=i===0?0:n[i-1],n[i+1]=n[i]+tm.distanceTo(nm);e.setAttribute("lineDistance",new Ye(n,1))}else Ie("LineSegments.computeLineDistances(): Computation only possible with non-indexed BufferGeometry.");return this}},_a=class extends or{constructor(e,t){super(e,t),this.isLineLoop=!0,this.type="LineLoop"}},ho=class extends Hn{constructor(e){super(),this.isPointsMaterial=!0,this.type="PointsMaterial",this.color=new Ne(16777215),this.map=null,this.alphaMap=null,this.size=1,this.sizeAttenuation=!0,this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.alphaMap=e.alphaMap,this.size=e.size,this.sizeAttenuation=e.sizeAttenuation,this.fog=e.fog,this}},im=new Me,Jh=new Gn,Kl=new dn,Zl=new N,Sa=class extends Xt{constructor(e=new _t,t=new ho){super(),this.isPoints=!0,this.type="Points",this.geometry=e,this.material=t,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.updateMorphTargets()}copy(e,t){return super.copy(e,t),e.morphTargetInfluences!==void 0?this.morphTargetInfluences=e.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,e.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},e.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(e.material)?e.material.slice():e.material,this.geometry=e.geometry,this}intersectsFrustum(e){return e.intersectsObject(this)}raycast(e,t){let n=this.geometry,i=this.matrixWorld,r=e.params.Points.threshold,o=n.drawRange;if(n.boundingSphere===null&&n.computeBoundingSphere(),Kl.copy(n.boundingSphere),Kl.applyMatrix4(i),Kl.radius+=r,e.ray.intersectsSphere(Kl)===!1)return;im.copy(i).invert(),Jh.copy(e.ray).applyMatrix4(im);let a=r/i.getMaxScaleOnAxis(),l=a*a,c=n.index,h=n.attributes.position;if(c!==null){let f=Math.max(0,o.start),d=Math.min(c.count,o.start+o.count);for(let m=f,x=d;m<x;m++){let p=c.getX(m);Zl.fromBufferAttribute(h,p),sm(Zl,p,l,i,e,t,this)}}else{let f=Math.max(0,o.start),d=Math.min(h.count,o.start+o.count);for(let m=f,x=d;m<x;m++)Zl.fromBufferAttribute(h,m),sm(Zl,m,l,i,e,t,this)}}updateMorphTargets(){let t=this.geometry.morphAttributes,n=Object.keys(t);if(n.length>0){let i=t[n[0]];if(i!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,o=i.length;r<o;r++){let a=i[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[a]=r}}}}};function sm(s,e,t,n,i,r,o){let a=Jh.distanceSqToPoint(s);if(a<t){let l=new N;Jh.closestPointToPoint(s,l),l.applyMatrix4(n);let c=i.ray.origin.distanceTo(l);if(c<i.near||c>i.far)return;r.push({distance:c,distanceToRay:Math.sqrt(a),point:l,index:e,face:null,faceIndex:null,barycoord:null,object:o})}}var Ma=class extends Wt{constructor(e=[],t,n,i,r,o,a,l,c,u,h,f){super(null,o,a,l,c,u,i,r,h,f),this.isCompressedTexture=!0,this.image={width:t,height:n},this.mipmaps=e,this.flipY=!1,this.generateMipmaps=!1}};var ba=class extends Wt{constructor(e=[],t=hs,n,i,r,o,a,l,c,u){super(e,t,n,i,r,o,a,l,c,u),this.isCubeTexture=!0,this.flipY=!1}get images(){return this.image}set images(e){this.image=e}},wa=class extends Wt{constructor(e,t,n,i,r,o,a,l,c){super(e,t,n,i,r,o,a,l,c),this.isCanvasTexture=!0,this.needsUpdate=!0}};var is=class extends Wt{constructor(e,t,n=Ei,i,r,o,a=Rt,l=Rt,c,u=Ui,h=1){if(u!==Ui&&u!==ki)throw new Error("THREE.DepthTexture: format must be either THREE.DepthFormat or THREE.DepthStencilFormat");let f={width:e,height:t,depth:h};super(f,i,r,o,a,l,u,n,c),this.isDepthTexture=!0,this.flipY=!1,this.generateMipmaps=!1,this.compareFunction=null}copy(e){return super.copy(e),this.source=new io(Object.assign({},e.image)),this.compareFunction=e.compareFunction,this}toJSON(e){let t=super.toJSON(e);return t.compareFunction=this.compareFunction,t}},Ta=class extends is{constructor(e,t=Ei,n=hs,i,r,o=Rt,a=Rt,l,c=Ui){let u={width:e,height:e,depth:1},h=[u,u,u,u,u,u];super(e,e,t,n,i,r,o,a,l,c),this.image=h,this.isCubeDepthTexture=!0,this.isCubeTexture=!0}get images(){return this.image}set images(e){this.image=e}},Ea=class extends Wt{constructor(e=null){super(),this.sourceTexture=e,this.isExternalTexture=!0}copy(e){return super.copy(e),this.sourceTexture=e.sourceTexture,this}},fo=class s extends _t{constructor(e=1,t=1,n=1,i=1,r=1,o=1){super(),this.type="BoxGeometry",this.parameters={width:e,height:t,depth:n,widthSegments:i,heightSegments:r,depthSegments:o};let a=this;i=Math.floor(i),r=Math.floor(r),o=Math.floor(o);let l=[],c=[],u=[],h=[],f=0,d=0;m("z","y","x",-1,-1,n,t,e,o,r,0),m("z","y","x",1,-1,n,t,-e,o,r,1),m("x","z","y",1,1,e,n,t,i,o,2),m("x","z","y",1,-1,e,n,-t,i,o,3),m("x","y","z",1,-1,e,t,n,i,r,4),m("x","y","z",-1,-1,e,t,-n,i,r,5),this.setIndex(l),this.setAttribute("position",new Ye(c,3)),this.setAttribute("normal",new Ye(u,3)),this.setAttribute("uv",new Ye(h,2));function m(x,p,g,y,S,_,w,b,v,M,A){let T=_/v,C=w/M,P=_/2,I=w/2,D=b/2,B=v+1,k=M+1,V=0,Z=0,U=new N;for(let G=0;G<k;G++){let H=G*C-I;for(let J=0;J<B;J++){let oe=J*T-P;U[x]=oe*y,U[p]=H*S,U[g]=D,c.push(U.x,U.y,U.z),U[x]=0,U[p]=0,U[g]=b>0?1:-1,u.push(U.x,U.y,U.z),h.push(J/v),h.push(1-G/M),V+=1}}for(let G=0;G<M;G++)for(let H=0;H<v;H++){let J=f+H+B*G,oe=f+H+B*(G+1),Y=f+(H+1)+B*(G+1),ae=f+(H+1)+B*G;l.push(J,oe,ae),l.push(oe,Y,ae),Z+=6}a.addGroup(d,Z,A),d+=Z,f+=V}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new s(e.width,e.height,e.depth,e.widthSegments,e.heightSegments,e.depthSegments)}};var Aa=class s extends _t{constructor(e=1,t=32,n=0,i=Math.PI*2){super(),this.type="CircleGeometry",this.parameters={radius:e,segments:t,thetaStart:n,thetaLength:i},t=Math.max(3,t);let r=[],o=[],a=[],l=[],c=new N,u=new Ce;o.push(0,0,0),a.push(0,0,1),l.push(.5,.5);for(let h=0,f=3;h<=t;h++,f+=3){let d=n+h/t*i;c.x=e*Math.cos(d),c.y=e*Math.sin(d),o.push(c.x,c.y,c.z),a.push(0,0,1),u.x=(o[f]/e+1)/2,u.y=(o[f+1]/e+1)/2,l.push(u.x,u.y)}for(let h=1;h<=t;h++)r.push(h,h+1,0);this.setIndex(r),this.setAttribute("position",new Ye(o,3)),this.setAttribute("normal",new Ye(a,3)),this.setAttribute("uv",new Ye(l,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new s(e.radius,e.segments,e.thetaStart,e.thetaLength)}},mc=class s extends _t{constructor(e=1,t=1,n=1,i=32,r=1,o=!1,a=0,l=Math.PI*2){super(),this.type="CylinderGeometry",this.parameters={radiusTop:e,radiusBottom:t,height:n,radialSegments:i,heightSegments:r,openEnded:o,thetaStart:a,thetaLength:l};let c=this;i=Math.floor(i),r=Math.floor(r);let u=[],h=[],f=[],d=[],m=0,x=[],p=n/2,g=0;y(),o===!1&&(e>0&&S(!0),t>0&&S(!1)),this.setIndex(u),this.setAttribute("position",new Ye(h,3)),this.setAttribute("normal",new Ye(f,3)),this.setAttribute("uv",new Ye(d,2));function y(){let _=new N,w=new N,b=0,v=(t-e)/n;for(let M=0;M<=r;M++){let A=[],T=M/r,C=T*(t-e)+e;for(let P=0;P<=i;P++){let I=P/i,D=I*l+a,B=Math.sin(D),k=Math.cos(D);w.x=C*B,w.y=-T*n+p,w.z=C*k,h.push(w.x,w.y,w.z),_.set(B,v,k).normalize(),f.push(_.x,_.y,_.z),d.push(I,1-T),A.push(m++)}x.push(A)}for(let M=0;M<i;M++)for(let A=0;A<r;A++){let T=x[A][M],C=x[A+1][M],P=x[A+1][M+1],I=x[A][M+1];(e>0||A!==0)&&(u.push(T,C,I),b+=3),(t>0||A!==r-1)&&(u.push(C,P,I),b+=3)}c.addGroup(g,b,0),g+=b}function S(_){let w=m,b=new Ce,v=new N,M=0,A=_===!0?e:t,T=_===!0?1:-1;for(let P=1;P<=i;P++)h.push(0,p*T,0),f.push(0,T,0),d.push(.5,.5),m++;let C=m;for(let P=0;P<=i;P++){let D=P/i*l+a,B=Math.cos(D),k=Math.sin(D);v.x=A*k,v.y=p*T,v.z=A*B,h.push(v.x,v.y,v.z),f.push(0,T,0),b.x=B*.5+.5,b.y=k*.5*T+.5,d.push(b.x,b.y),m++}for(let P=0;P<i;P++){let I=w+P,D=C+P;_===!0?u.push(D,D+1,I):u.push(D+1,D,I),M+=3}c.addGroup(g,M,_===!0?1:2),g+=M}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new s(e.radiusTop,e.radiusBottom,e.height,e.radialSegments,e.heightSegments,e.openEnded,e.thetaStart,e.thetaLength)}},Ra=class s extends mc{constructor(e=1,t=1,n=32,i=1,r=!1,o=0,a=Math.PI*2){super(0,e,t,n,i,r,o,a),this.type="ConeGeometry",this.parameters={radius:e,height:t,radialSegments:n,heightSegments:i,openEnded:r,thetaStart:o,thetaLength:a}}static fromJSON(e){return new s(e.radius,e.height,e.radialSegments,e.heightSegments,e.openEnded,e.thetaStart,e.thetaLength)}},gc=class s extends _t{constructor(e=[],t=[],n=1,i=0){super(),this.type="PolyhedronGeometry",this.parameters={vertices:e,indices:t,radius:n,detail:i};let r=[],o=[];a(i),c(n),u(),this.setAttribute("position",new Ye(r,3)),this.setAttribute("normal",new Ye(r.slice(),3)),this.setAttribute("uv",new Ye(o,2)),i===0?this.computeVertexNormals():this.normalizeNormals();function a(y){let S=new N,_=new N,w=new N;for(let b=0;b<t.length;b+=3)d(t[b+0],S),d(t[b+1],_),d(t[b+2],w),l(S,_,w,y)}function l(y,S,_,w){let b=w+1,v=[];for(let M=0;M<=b;M++){v[M]=[];let A=y.clone().lerp(_,M/b),T=S.clone().lerp(_,M/b),C=b-M;for(let P=0;P<=C;P++)P===0&&M===b?v[M][P]=A:v[M][P]=A.clone().lerp(T,P/C)}for(let M=0;M<b;M++)for(let A=0;A<2*(b-M)-1;A++){let T=Math.floor(A/2);A%2===0?(f(v[M][T+1]),f(v[M+1][T]),f(v[M][T])):(f(v[M][T+1]),f(v[M+1][T+1]),f(v[M+1][T]))}}function c(y){let S=new N;for(let _=0;_<r.length;_+=3)S.x=r[_+0],S.y=r[_+1],S.z=r[_+2],S.normalize().multiplyScalar(y),r[_+0]=S.x,r[_+1]=S.y,r[_+2]=S.z}function u(){let y=new N;for(let S=0;S<r.length;S+=3){y.x=r[S+0],y.y=r[S+1],y.z=r[S+2];let _=p(y)/2/Math.PI+.5,w=g(y)/Math.PI+.5;o.push(_,1-w)}m(),h()}function h(){for(let y=0;y<o.length;y+=6){let S=o[y+0],_=o[y+2],w=o[y+4],b=Math.max(S,_,w),v=Math.min(S,_,w);b>.9&&v<.1&&(S<.2&&(o[y+0]+=1),_<.2&&(o[y+2]+=1),w<.2&&(o[y+4]+=1))}}function f(y){r.push(y.x,y.y,y.z)}function d(y,S){let _=y*3;S.x=e[_+0],S.y=e[_+1],S.z=e[_+2]}function m(){let y=new N,S=new N,_=new N,w=new N,b=new Ce,v=new Ce,M=new Ce;for(let A=0,T=0;A<r.length;A+=9,T+=6){y.set(r[A+0],r[A+1],r[A+2]),S.set(r[A+3],r[A+4],r[A+5]),_.set(r[A+6],r[A+7],r[A+8]),b.set(o[T+0],o[T+1]),v.set(o[T+2],o[T+3]),M.set(o[T+4],o[T+5]),w.copy(y).add(S).add(_).divideScalar(3);let C=p(w);x(b,T+0,y,C),x(v,T+2,S,C),x(M,T+4,_,C)}}function x(y,S,_,w){w<0&&y.x===1&&(o[S]=y.x-1),_.x===0&&_.z===0&&(o[S]=w/2/Math.PI+.5)}function p(y){return Math.atan2(y.z,-y.x)}function g(y){return Math.atan2(-y.y,Math.sqrt(y.x*y.x+y.z*y.z))}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new s(e.vertices,e.indices,e.radius,e.detail)}};var Ca=class s extends gc{constructor(e=1,t=0){let n=(1+Math.sqrt(5))/2,i=[-1,n,0,1,n,0,-1,-n,0,1,-n,0,0,-1,n,0,1,n,0,-1,-n,0,1,-n,n,0,-1,n,0,1,-n,0,-1,-n,0,1],r=[0,11,5,0,5,1,0,1,7,0,7,10,0,10,11,1,5,9,5,11,4,11,10,2,10,7,6,7,1,8,3,9,4,3,4,2,3,2,6,3,6,8,3,8,9,4,9,5,2,4,11,6,2,10,8,6,7,9,8,1];super(i,r,e,t),this.type="IcosahedronGeometry",this.parameters={radius:e,detail:t}}static fromJSON(e){return new s(e.radius,e.detail)}};var Jt=class s extends _t{constructor(e=1,t=1,n=1,i=1){super(),this.type="PlaneGeometry",this.parameters={width:e,height:t,widthSegments:n,heightSegments:i};let r=e/2,o=t/2,a=Math.floor(n),l=Math.floor(i),c=a+1,u=l+1,h=e/a,f=t/l,d=[],m=[],x=[],p=[];for(let g=0;g<u;g++){let y=g*f-o;for(let S=0;S<c;S++){let _=S*h-r;m.push(_,-y,0),x.push(0,0,1),p.push(S/a),p.push(1-g/l)}}for(let g=0;g<l;g++)for(let y=0;y<a;y++){let S=y+c*g,_=y+c*(g+1),w=y+1+c*(g+1),b=y+1+c*g;d.push(S,_,b),d.push(_,w,b)}this.setIndex(d),this.setAttribute("position",new Ye(m,3)),this.setAttribute("normal",new Ye(x,3)),this.setAttribute("uv",new Ye(p,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new s(e.width,e.height,e.widthSegments,e.heightSegments)}},Pa=class s extends _t{constructor(e=.5,t=1,n=32,i=1,r=0,o=Math.PI*2){super(),this.type="RingGeometry",this.parameters={innerRadius:e,outerRadius:t,thetaSegments:n,phiSegments:i,thetaStart:r,thetaLength:o},n=Math.max(3,n),i=Math.max(1,i);let a=[],l=[],c=[],u=[],h=e,f=(t-e)/i,d=new N,m=new Ce;for(let x=0;x<=i;x++){for(let p=0;p<=n;p++){let g=r+p/n*o;d.x=h*Math.cos(g),d.y=h*Math.sin(g),l.push(d.x,d.y,d.z),c.push(0,0,1),m.x=(d.x/t+1)/2,m.y=(d.y/t+1)/2,u.push(m.x,m.y)}h+=f}for(let x=0;x<i;x++){let p=x*(n+1);for(let g=0;g<n;g++){let y=g+p,S=y,_=y+n+1,w=y+n+2,b=y+1;a.push(S,_,b),a.push(_,w,b)}}this.setIndex(a),this.setAttribute("position",new Ye(l,3)),this.setAttribute("normal",new Ye(c,3)),this.setAttribute("uv",new Ye(u,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new s(e.innerRadius,e.outerRadius,e.thetaSegments,e.phiSegments,e.thetaStart,e.thetaLength)}};var ar=class s extends _t{constructor(e=1,t=32,n=16,i=0,r=Math.PI*2,o=0,a=Math.PI){super(),this.type="SphereGeometry",this.parameters={radius:e,widthSegments:t,heightSegments:n,phiStart:i,phiLength:r,thetaStart:o,thetaLength:a},t=Math.max(3,Math.floor(t)),n=Math.max(2,Math.floor(n));let l=Math.min(o+a,Math.PI),c=0,u=[],h=new N,f=new N,d=[],m=[],x=[],p=[];for(let g=0;g<=n;g++){let y=[],S=g/n,_=o+S*a,w=e*Math.cos(_),b=Math.sqrt(e*e-w*w),v=0;g===0&&o===0?v=.5/t:g===n&&l===Math.PI&&(v=-.5/t);for(let M=0;M<=t;M++){let A=M/t,T=i+A*r;h.x=-b*Math.cos(T),h.y=w,h.z=b*Math.sin(T),m.push(h.x,h.y,h.z),f.copy(h).normalize(),x.push(f.x,f.y,f.z),p.push(A+v,1-S),y.push(c++)}u.push(y)}for(let g=0;g<n;g++)for(let y=0;y<t;y++){let S=u[g][y+1],_=u[g][y],w=u[g+1][y],b=u[g+1][y+1];(g!==0||o>0)&&d.push(S,_,b),(g!==n-1||l<Math.PI)&&d.push(_,w,b)}this.setIndex(d),this.setAttribute("position",new Ye(m,3)),this.setAttribute("normal",new Ye(x,3)),this.setAttribute("uv",new Ye(p,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new s(e.radius,e.widthSegments,e.heightSegments,e.phiStart,e.phiLength,e.thetaStart,e.thetaLength)}};function vr(s){let e={};for(let t in s){e[t]={};for(let n in s[t]){let i=s[t][n];if(rm(i))i.isRenderTargetTexture?(Ie("UniformsUtils: Textures of render targets cannot be cloned via cloneUniforms() or mergeUniforms()."),e[t][n]=null):e[t][n]=i.clone();else if(Array.isArray(i))if(rm(i[0])){let r=[];for(let o=0,a=i.length;o<a;o++)r[o]=i[o].clone();e[t][n]=r}else e[t][n]=i.slice();else e[t][n]=i}}return e}function En(s){let e={};for(let t=0;t<s.length;t++){let n=vr(s[t]);for(let i in n)e[i]=n[i]}return e}function rm(s){return s&&(s.isColor||s.isMatrix3||s.isMatrix4||s.isVector2||s.isVector3||s.isVector4||s.isTexture||s.isQuaternion)}function lv(s){let e=[];for(let t=0;t<s.length;t++)e.push(s[t].clone());return e}function Lf(s){let e=s.getRenderTarget();return e===null?s.outputColorSpace:e.isXRRenderTarget===!0?e.texture.colorSpace:je.workingColorSpace}var Qm={clone:vr,merge:En},cv=`void main() {
	gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
}`,uv=`void main() {
	gl_FragColor = vec4( 1.0, 0.0, 0.0, 1.0 );
}`,nt=class extends Hn{constructor(e){super(),this.isShaderMaterial=!0,this.type="ShaderMaterial",this.defines={},this.uniforms={},this.uniformsGroups=[],this.vertexShader=cv,this.fragmentShader=uv,this.linewidth=1,this.wireframe=!1,this.wireframeLinewidth=1,this.fog=!1,this.lights=!1,this.clipping=!1,this.forceSinglePass=!0,this.extensions={clipCullDistance:!1,multiDraw:!1},this.defaultAttributeValues={color:[1,1,1],uv:[0,0],uv1:[0,0]},this.index0AttributeName=void 0,this.uniformsNeedUpdate=!1,this.glslVersion=null,e!==void 0&&this.setValues(e)}copy(e){return super.copy(e),this.fragmentShader=e.fragmentShader,this.vertexShader=e.vertexShader,this.uniforms=vr(e.uniforms),this.uniformsGroups=lv(e.uniformsGroups),this.defines=Object.assign({},e.defines),this.linewidth=e.linewidth,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.fog=e.fog,this.lights=e.lights,this.clipping=e.clipping,this.extensions=Object.assign({},e.extensions),this.glslVersion=e.glslVersion,this.defaultAttributeValues=Object.assign({},e.defaultAttributeValues),this.index0AttributeName=e.index0AttributeName,this.uniformsNeedUpdate=e.uniformsNeedUpdate,this}toJSON(e){let t=super.toJSON(e);t.glslVersion=this.glslVersion,t.uniforms={};for(let i in this.uniforms){let o=this.uniforms[i].value;o&&o.isTexture?t.uniforms[i]={type:"t",value:o.toJSON(e).uuid}:o&&o.isColor?t.uniforms[i]={type:"c",value:o.getHex()}:o&&o.isVector2?t.uniforms[i]={type:"v2",value:o.toArray()}:o&&o.isVector3?t.uniforms[i]={type:"v3",value:o.toArray()}:o&&o.isVector4?t.uniforms[i]={type:"v4",value:o.toArray()}:o&&o.isMatrix3?t.uniforms[i]={type:"m3",value:o.toArray()}:o&&o.isMatrix4?t.uniforms[i]={type:"m4",value:o.toArray()}:t.uniforms[i]={value:o}}Object.keys(this.defines).length>0&&(t.defines=this.defines),t.vertexShader=this.vertexShader,t.fragmentShader=this.fragmentShader,t.lights=this.lights,t.clipping=this.clipping;let n={};for(let i in this.extensions)this.extensions[i]===!0&&(n[i]=!0);return Object.keys(n).length>0&&(t.extensions=n),t}fromJSON(e,t){if(super.fromJSON(e,t),e.uniforms!==void 0)for(let n in e.uniforms){let i=e.uniforms[n];switch(this.uniforms[n]={},i.type){case"t":this.uniforms[n].value=t[i.value]||null;break;case"c":this.uniforms[n].value=new Ne().setHex(i.value);break;case"v2":this.uniforms[n].value=new Ce().fromArray(i.value);break;case"v3":this.uniforms[n].value=new N().fromArray(i.value);break;case"v4":this.uniforms[n].value=new tt().fromArray(i.value);break;case"m3":this.uniforms[n].value=new Ge().fromArray(i.value);break;case"m4":this.uniforms[n].value=new Me().fromArray(i.value);break;default:this.uniforms[n].value=i.value}}if(e.defines!==void 0&&(this.defines=e.defines),e.vertexShader!==void 0&&(this.vertexShader=e.vertexShader),e.fragmentShader!==void 0&&(this.fragmentShader=e.fragmentShader),e.glslVersion!==void 0&&(this.glslVersion=e.glslVersion),e.extensions!==void 0)for(let n in e.extensions)this.extensions[n]=e.extensions[n];return e.lights!==void 0&&(this.lights=e.lights),e.clipping!==void 0&&(this.clipping=e.clipping),this}},xc=class extends nt{constructor(e){super(e),this.isRawShaderMaterial=!0,this.type="RawShaderMaterial"}},ss=class extends Hn{constructor(e){super(),this.isMeshStandardMaterial=!0,this.type="MeshStandardMaterial",this.defines={STANDARD:""},this.color=new Ne(16777215),this.roughness=1,this.metalness=0,this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new Ne(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=pu,this.normalScale=new Ce(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.roughnessMap=null,this.metalnessMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new $n,this.envMapIntensity=1,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.defines={STANDARD:""},this.color.copy(e.color),this.roughness=e.roughness,this.metalness=e.metalness,this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.emissive.copy(e.emissive),this.emissiveMap=e.emissiveMap,this.emissiveIntensity=e.emissiveIntensity,this.bumpMap=e.bumpMap,this.bumpScale=e.bumpScale,this.normalMap=e.normalMap,this.normalMapType=e.normalMapType,this.normalScale.copy(e.normalScale),this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.roughnessMap=e.roughnessMap,this.metalnessMap=e.metalnessMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapRotation.copy(e.envMapRotation),this.envMapIntensity=e.envMapIntensity,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.flatShading=e.flatShading,this.fog=e.fog,this}},Nn=class extends ss{constructor(e){super(),this.isMeshPhysicalMaterial=!0,this.defines={STANDARD:"",PHYSICAL:""},this.type="MeshPhysicalMaterial",this.anisotropyRotation=0,this.anisotropyMap=null,this.clearcoatMap=null,this.clearcoatRoughness=0,this.clearcoatRoughnessMap=null,this.clearcoatNormalScale=new Ce(1,1),this.clearcoatNormalMap=null,this.diffuseRoughnessMap=null,this.ior=1.5,this.iridescenceMap=null,this.iridescenceIOR=1.3,this.iridescenceThicknessMinimum=100,this.iridescenceThicknessMaximum=400,this.iridescenceThicknessMap=null,this.sheenColor=new Ne(0),this.sheenColorMap=null,this.sheenRoughness=1,this.sheenRoughnessMap=null,this.transmissionMap=null,this.thickness=0,this.thicknessMap=null,this.attenuationDistance=1/0,this.attenuationColor=new Ne(1,1,1),this.specularIntensity=1,this.specularIntensityMap=null,this.specularColor=new Ne(1,1,1),this.specularColorMap=null,this._anisotropy=0,this._clearcoat=0,this._diffuseRoughness=0,this._dispersion=0,this._iridescence=0,this._retroreflectivity=0,this._sheen=0,this._transmission=0,this.setValues(e)}get anisotropy(){return this._anisotropy}set anisotropy(e){this._anisotropy>0!=e>0&&this.version++,this._anisotropy=e}get clearcoat(){return this._clearcoat}set clearcoat(e){this._clearcoat>0!=e>0&&this.version++,this._clearcoat=e}get diffuseRoughness(){return this._diffuseRoughness}set diffuseRoughness(e){this._diffuseRoughness>0!=e>0&&this.version++,this._diffuseRoughness=e}get iridescence(){return this._iridescence}set iridescence(e){this._iridescence>0!=e>0&&this.version++,this._iridescence=e}get dispersion(){return this._dispersion}set dispersion(e){this._dispersion>0!=e>0&&this.version++,this._dispersion=e}get reflectivity(){return qe(2.5*(this.ior-1)/(this.ior+1),0,1)}set reflectivity(e){this.ior=(1+.4*e)/(1-.4*e)}get retroreflectivity(){return this._retroreflectivity}set retroreflectivity(e){this._retroreflectivity>0!=e>0&&this.version++,this._retroreflectivity=e}get sheen(){return this._sheen}set sheen(e){this._sheen>0!=e>0&&this.version++,this._sheen=e}get transmission(){return this._transmission}set transmission(e){this._transmission>0!=e>0&&this.version++,this._transmission=e}get iridescenceThicknessRange(){return hi('MeshPhysicalMaterial: The "iridescenceThicknessRange" property has been replaced by "iridescenceThicknessMinimum" and "iridescenceThicknessMaximum".'),[this.iridescenceThicknessMinimum,this.iridescenceThicknessMaximum]}set iridescenceThicknessRange(e){hi('MeshPhysicalMaterial: The "iridescenceThicknessRange" property has been replaced by "iridescenceThicknessMinimum" and "iridescenceThicknessMaximum".'),this.iridescenceThicknessMinimum=e[0],this.iridescenceThicknessMaximum=e[1]}copy(e){return super.copy(e),this.defines={STANDARD:"",PHYSICAL:""},this.anisotropy=e.anisotropy,this.anisotropyRotation=e.anisotropyRotation,this.anisotropyMap=e.anisotropyMap,this.clearcoat=e.clearcoat,this.clearcoatMap=e.clearcoatMap,this.clearcoatRoughness=e.clearcoatRoughness,this.clearcoatRoughnessMap=e.clearcoatRoughnessMap,this.clearcoatNormalMap=e.clearcoatNormalMap,this.clearcoatNormalScale.copy(e.clearcoatNormalScale),this.diffuseRoughness=e.diffuseRoughness,this.diffuseRoughnessMap=e.diffuseRoughnessMap,this.dispersion=e.dispersion,this.ior=e.ior,this.iridescence=e.iridescence,this.iridescenceMap=e.iridescenceMap,this.iridescenceIOR=e.iridescenceIOR,this.iridescenceThicknessMinimum=e.iridescenceThicknessMinimum,this.iridescenceThicknessMaximum=e.iridescenceThicknessMaximum,this.iridescenceThicknessMap=e.iridescenceThicknessMap,this.retroreflectivity=e.retroreflectivity,this.sheen=e.sheen,this.sheenColor.copy(e.sheenColor),this.sheenColorMap=e.sheenColorMap,this.sheenRoughness=e.sheenRoughness,this.sheenRoughnessMap=e.sheenRoughnessMap,this.transmission=e.transmission,this.transmissionMap=e.transmissionMap,this.thickness=e.thickness,this.thicknessMap=e.thicknessMap,this.attenuationDistance=e.attenuationDistance,this.attenuationColor.copy(e.attenuationColor),this.specularIntensity=e.specularIntensity,this.specularIntensityMap=e.specularIntensityMap,this.specularColor.copy(e.specularColor),this.specularColorMap=e.specularColorMap,this}};var vc=class extends Hn{constructor(e){super(),this.isMeshDepthMaterial=!0,this.type="MeshDepthMaterial",this.depthPacking=km,this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.wireframe=!1,this.wireframeLinewidth=1,this.setValues(e)}copy(e){return super.copy(e),this.depthPacking=e.depthPacking,this.map=e.map,this.alphaMap=e.alphaMap,this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this}},yc=class extends Hn{constructor(e){super(),this.isMeshDistanceMaterial=!0,this.type="MeshDistanceMaterial",this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.setValues(e)}copy(e){return super.copy(e),this.map=e.map,this.alphaMap=e.alphaMap,this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this}};function Ps(s,e){return!s||s.constructor===e?s:typeof e.BYTES_PER_ELEMENT=="number"?new e(s):Array.prototype.slice.call(s)}function ca(s){return s!==void 0&&s.inTangents!==void 0&&s.outTangents!==void 0}function hv(s){function e(i,r){return s[i]-s[r]}let t=s.length,n=new Array(t);for(let i=0;i!==t;++i)n[i]=i;return n.sort(e),n}function om(s,e,t){let n=s.length,i=new s.constructor(n);for(let r=0,o=0;o!==n;++r){let a=t[r]*e;for(let l=0;l!==e;++l)i[o++]=s[a+l]}return i}function fv(s,e,t,n){let i=1,r=s[0];for(;r!==void 0&&r[n]===void 0;)r=s[i++];if(r===void 0)return;let o=r[n];if(o!==void 0)if(Array.isArray(o))do o=r[n],o!==void 0&&(e.push(r.time),t.push(...o)),r=s[i++];while(r!==void 0);else if(o.toArray!==void 0)do o=r[n],o!==void 0&&(e.push(r.time),o.toArray(t,t.length)),r=s[i++];while(r!==void 0);else do o=r[n],o!==void 0&&(e.push(r.time),t.push(o)),r=s[i++];while(r!==void 0)}var Bi=class{constructor(e,t,n,i){this.parameterPositions=e,this._cachedIndex=0,this.resultBuffer=i!==void 0?i:new t.constructor(n),this.sampleValues=t,this.valueSize=n,this.settings=null,this.DefaultSettings_={}}evaluate(e){let t=this.parameterPositions,n=this._cachedIndex,i=t[n],r=t[n-1];e:{t:{let o;n:{i:if(!(e<i)){for(let a=n+2;;){if(i===void 0){if(e<r)break i;return n=t.length,this._cachedIndex=n,this.copySampleValue_(n-1)}if(n===a)break;if(r=i,i=t[++n],e<i)break t}o=t.length;break n}if(!(e>=r)){let a=t[1];e<a&&(n=2,r=a);for(let l=n-2;;){if(r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(n===l)break;if(i=r,r=t[--n-1],e>=r)break t}o=n,n=0;break n}break e}for(;n<o;){let a=n+o>>>1;e<t[a]?o=a:n=a+1}if(i=t[n],r=t[n-1],r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(i===void 0)return n=t.length,this._cachedIndex=n,this.copySampleValue_(n-1)}this._cachedIndex=n,this.intervalChanged_(n,r,i)}return this.interpolate_(n,r,e,i)}getSettings_(){return this.settings||this.DefaultSettings_}copySampleValue_(e){let t=this.resultBuffer,n=this.sampleValues,i=this.valueSize,r=e*i;for(let o=0;o!==i;++o)t[o]=n[r+o];return t}interpolate_(){throw new Error("THREE.Interpolant: Call to abstract method.")}intervalChanged_(){}},_c=class extends Bi{constructor(e,t,n,i){super(e,t,n,i),this._weightPrev=-0,this._offsetPrev=-0,this._weightNext=-0,this._offsetNext=-0,this.DefaultSettings_={endingStart:tr,endingEnd:tr}}intervalChanged_(e,t,n){let i=this.parameterPositions,r=e-2,o=e+1,a=i[r],l=i[o];if(a===void 0)switch(this.getSettings_().endingStart){case nr:r=e,a=2*t-n;break;case fa:r=i.length-2,a=t+i[r]-i[r+1];break;default:r=e,a=n}if(l===void 0)switch(this.getSettings_().endingEnd){case nr:o=e,l=2*n-t;break;case fa:o=1,l=n+i[1]-i[0];break;default:o=e-1,l=t}let c=(n-t)*.5,u=this.valueSize;this._weightPrev=c/(t-a),this._weightNext=c/(l-n),this._offsetPrev=r*u,this._offsetNext=o*u}interpolate_(e,t,n,i){let r=this.resultBuffer,o=this.sampleValues,a=this.valueSize,l=e*a,c=l-a,u=this._offsetPrev,h=this._offsetNext,f=this._weightPrev,d=this._weightNext,m=(n-t)/(i-t),x=m*m,p=x*m,g=-f*p+2*f*x-f*m,y=(1+f)*p+(-1.5-2*f)*x+(-.5+f)*m+1,S=(-1-d)*p+(1.5+d)*x+.5*m,_=d*p-d*x;for(let w=0;w!==a;++w)r[w]=g*o[u+w]+y*o[c+w]+S*o[l+w]+_*o[h+w];return r}},Ia=class extends Bi{constructor(e,t,n,i){super(e,t,n,i)}interpolate_(e,t,n,i){let r=this.resultBuffer,o=this.sampleValues,a=this.valueSize,l=e*a,c=l-a,u=(n-t)/(i-t),h=1-u;for(let f=0;f!==a;++f)r[f]=o[c+f]*h+o[l+f]*u;return r}},Sc=class extends Bi{constructor(e,t,n,i){super(e,t,n,i)}interpolate_(e){return this.copySampleValue_(e-1)}},Mc=class extends Bi{interpolate_(e,t,n,i){let r=this.resultBuffer,o=this.sampleValues,a=this.valueSize,l=e*a,c=l-a,u=this.inTangents,h=this.outTangents;if(!u||!h){let m=(n-t)/(i-t),x=1-m;for(let p=0;p!==a;++p)r[p]=o[c+p]*x+o[l+p]*m;return r}let f=a*2,d=e-1;for(let m=0;m!==a;++m){let x=o[c+m],p=o[l+m],g=d*f+m*2,y=h[g],S=h[g+1],_=e*f+m*2,w=u[_],b=u[_+1],v=pv(n,t,y,w,i);r[m]=eg(v,x,S,b,p)}return r}};function eg(s,e,t,n,i){let r=1-s;return r*r*r*e+3*r*r*s*t+3*r*s*s*n+s*s*s*i}function dv(s,e,t,n,i){let r=1-s;return 3*r*r*(t-e)+6*r*s*(n-t)+3*s*s*(i-n)}function pv(s,e,t,n,i){let r=(s-e)/(i-e);for(let o=0;o<8;o++){let a=eg(r,e,t,n,i)-s;if(Math.abs(a)<1e-10)break;let l=dv(r,e,t,n,i);if(Math.abs(l)<1e-10)break;r=Math.max(0,Math.min(1,r-a/l))}return r}var Wn=class{constructor(e,t,n,i){if(e===void 0)throw new Error("THREE.KeyframeTrack: track name is undefined");if(t===void 0||t.length===0)throw new Error("THREE.KeyframeTrack: no keyframes in track named "+e);this.name=e,this.times=Ps(t,this.TimeBufferType),this.values=Ps(n,this.ValueBufferType),this.setInterpolation(i||this.DefaultInterpolation)}static toJSON(e){let t=e.constructor,n;if(t.toJSON!==this.toJSON)n=t.toJSON(e);else{n={name:e.name,times:Ps(e.times,Array),values:Ps(e.values,Array)};let i=e.getInterpolation();i!==e.DefaultInterpolation&&(n.interpolation=i),ca(e.settings)&&(n.settings={inTangents:Ps(e.settings.inTangents,Array),outTangents:Ps(e.settings.outTangents,Array)})}return n.type=e.ValueTypeName,n}InterpolantFactoryMethodDiscrete(e){return new Sc(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodLinear(e){return new Ia(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodSmooth(e){return new _c(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodBezier(e){let t=new Mc(this.times,this.values,this.getValueSize(),e);return this.settings&&(t.inTangents=this.settings.inTangents,t.outTangents=this.settings.outTangents),t}setInterpolation(e){let t;switch(e){case ir:t=this.InterpolantFactoryMethodDiscrete;break;case sr:t=this.InterpolantFactoryMethodLinear;break;case ec:t=this.InterpolantFactoryMethodSmooth;break;case Zh:t=this.InterpolantFactoryMethodBezier;break}if(t===void 0){let n="unsupported interpolation for "+this.ValueTypeName+" keyframe track named "+this.name;if(this.createInterpolant===void 0)if(e!==this.DefaultInterpolation)this.setInterpolation(this.DefaultInterpolation);else throw new Error(n);return Ie("KeyframeTrack:",n),this}return this.createInterpolant=t,this}getInterpolation(){switch(this.createInterpolant){case this.InterpolantFactoryMethodDiscrete:return ir;case this.InterpolantFactoryMethodLinear:return sr;case this.InterpolantFactoryMethodSmooth:return ec;case this.InterpolantFactoryMethodBezier:return Zh}}getValueSize(){return this.values.length/this.times.length}shift(e){if(e!==0){let t=this.times;for(let n=0,i=t.length;n!==i;++n)t[n]+=e;ca(this.settings)&&(am(this.settings.inTangents,e),am(this.settings.outTangents,e))}return this}scale(e){if(e!==1){let t=this.times;for(let n=0,i=t.length;n!==i;++n)t[n]*=e;ca(this.settings)&&(lm(this.settings.inTangents,e),lm(this.settings.outTangents,e))}return this}trim(e,t){let n=this.times,i=n.length,r=0,o=i-1;for(;r!==i&&n[r]<e;)++r;for(;o!==-1&&n[o]>t;)--o;if(++o,r!==0||o!==i){r>=o&&(o=Math.max(o,1),r=o-1);let a=this.getValueSize();this.times=n.slice(r,o),this.values=this.values.slice(r*a,o*a)}return this}validate(){let e=!0,t=this.getValueSize();t-Math.floor(t)!==0&&(ze("KeyframeTrack: Invalid value size in track.",this),e=!1);let n=this.times,i=this.values,r=n.length;r===0&&(ze("KeyframeTrack: Track is empty.",this),e=!1);let o=null;for(let a=0;a!==r;a++){let l=n[a];if(typeof l=="number"&&isNaN(l)){ze("KeyframeTrack: Time is not a valid number.",this,a,l),e=!1;break}if(o!==null&&o>l){ze("KeyframeTrack: Out of order keys.",this,a,l,o),e=!1;break}o=l}if(i!==void 0&&Tx(i))for(let a=0,l=i.length;a!==l;++a){let c=i[a];if(isNaN(c)){ze("KeyframeTrack: Value is not a valid number.",this,a,c),e=!1;break}}return e}optimize(){let e=this.times.slice(),t=this.values.slice(),n=this.getValueSize(),i=this.getInterpolation()===ec,r=e.length-1,o=1;for(let a=1;a<r;++a){let l=!1,c=e[a],u=e[a+1];if(c!==u&&(a!==1||c!==e[0]))if(i)l=!0;else{let h=a*n,f=h-n,d=h+n;for(let m=0;m!==n;++m){let x=t[h+m];if(x!==t[f+m]||x!==t[d+m]){l=!0;break}}}if(l){if(a!==o){e[o]=e[a];let h=a*n,f=o*n;for(let d=0;d!==n;++d)t[f+d]=t[h+d]}++o}}if(r>0){e[o]=e[r];for(let a=r*n,l=o*n,c=0;c!==n;++c)t[l+c]=t[a+c];++o}return o!==e.length?(this.times=e.slice(0,o),this.values=t.slice(0,o*n)):(this.times=e,this.values=t),this}clone(){let e=this.times.slice(),t=this.values.slice(),n=this.constructor,i=new n(this.name,e,t);return i.createInterpolant=this.createInterpolant,ca(this.settings)&&(i.settings={inTangents:this.settings.inTangents.slice(),outTangents:this.settings.outTangents.slice()}),i}};function am(s,e){for(let t=0,n=s.length;t!==n;t+=2)s[t]+=e}function lm(s,e){for(let t=0,n=s.length;t!==n;t+=2)s[t]*=e}Wn.prototype.ValueTypeName="";Wn.prototype.TimeBufferType=Float32Array;Wn.prototype.ValueBufferType=Float32Array;Wn.prototype.DefaultInterpolation=sr;var rs=class extends Wn{constructor(e,t,n){super(e,t,n)}};rs.prototype.ValueTypeName="bool";rs.prototype.ValueBufferType=Array;rs.prototype.DefaultInterpolation=ir;rs.prototype.InterpolantFactoryMethodLinear=void 0;rs.prototype.InterpolantFactoryMethodSmooth=void 0;var La=class extends Wn{constructor(e,t,n,i){super(e,t,n,i)}};La.prototype.ValueTypeName="color";var os=class extends Wn{constructor(e,t,n,i){super(e,t,n,i)}};os.prototype.ValueTypeName="number";var bc=class extends Bi{constructor(e,t,n,i){super(e,t,n,i)}interpolate_(e,t,n,i){let r=this.resultBuffer,o=this.sampleValues,a=this.valueSize,l=(n-t)/(i-t),c=e*a;for(let u=c+a;c!==u;c+=4)dt.slerpFlat(r,0,o,c-a,o,c,l);return r}},as=class extends Wn{constructor(e,t,n,i){super(e,t,n,i)}InterpolantFactoryMethodLinear(e){return new bc(this.times,this.values,this.getValueSize(),e)}};as.prototype.ValueTypeName="quaternion";as.prototype.InterpolantFactoryMethodSmooth=void 0;var ls=class extends Wn{constructor(e,t,n){super(e,t,n)}};ls.prototype.ValueTypeName="string";ls.prototype.ValueBufferType=Array;ls.prototype.DefaultInterpolation=ir;ls.prototype.InterpolantFactoryMethodLinear=void 0;ls.prototype.InterpolantFactoryMethodSmooth=void 0;var Ls=class extends Wn{constructor(e,t,n,i){super(e,t,n,i)}};Ls.prototype.ValueTypeName="vector";var lr=class{constructor(e="",t=-1,n=[],i=du){this.name=e,this.tracks=n,this.duration=t,this.blendMode=i,this.uuid=Vi(),this.userData={},this.duration<0&&this.resetDuration()}static parse(e){let t=[],n=e.tracks,i=1/(e.fps||1);for(let o=0,a=n.length;o!==a;++o)t.push(gv(n[o]).scale(i));let r=new this(e.name,e.duration,t,e.blendMode);return r.uuid=e.uuid,r.userData=JSON.parse(e.userData||"{}"),r}static toJSON(e){let t=[],n=e.tracks,i={name:e.name,duration:e.duration,tracks:t,uuid:e.uuid,blendMode:e.blendMode,userData:JSON.stringify(e.userData)};for(let r=0,o=n.length;r!==o;++r)t.push(Wn.toJSON(n[r]));return i}static CreateFromMorphTargetSequence(e,t,n,i){let r=t.length,o=[];for(let a=0;a<r;a++){let l=[],c=[];l.push((a+r-1)%r,a,(a+1)%r),c.push(0,1,0);let u=hv(l);l=om(l,1,u),c=om(c,1,u),!i&&l[0]===0&&(l.push(r),c.push(c[0])),o.push(new os(".morphTargetInfluences["+t[a].name+"]",l,c).scale(1/n))}return new this(e,-1,o)}static findByName(e,t){let n=e;if(!Array.isArray(e)){let i=e;n=i.geometry&&i.geometry.animations||i.animations}for(let i=0;i<n.length;i++)if(n[i].name===t)return n[i];return null}static CreateClipsFromMorphTargetSequences(e,t,n){let i={},r=/^([\w-]*?)([\d]+)$/;for(let a=0,l=e.length;a<l;a++){let c=e[a],u=c.name.match(r);if(u&&u.length>1){let h=u[1],f=i[h];f||(i[h]=f=[]),f.push(c)}}let o=[];for(let a in i)o.push(this.CreateFromMorphTargetSequence(a,i[a],t,n));return o}resetDuration(){let e=this.tracks,t=0;for(let n=0,i=e.length;n!==i;++n){let r=this.tracks[n];t=Math.max(t,r.times[r.times.length-1])}return this.duration=t,this}trim(){for(let e=0;e<this.tracks.length;e++)this.tracks[e].trim(0,this.duration);return this}validate(){let e=!0;for(let t=0;t<this.tracks.length;t++)e=e&&this.tracks[t].validate();return e}optimize(){for(let e=0;e<this.tracks.length;e++)this.tracks[e].optimize();return this}clone(){let e=[];for(let n=0;n<this.tracks.length;n++)e.push(this.tracks[n].clone());let t=new this.constructor(this.name,this.duration,e,this.blendMode);return t.userData=JSON.parse(JSON.stringify(this.userData)),t}toJSON(){return this.constructor.toJSON(this)}};function mv(s){switch(s.toLowerCase()){case"scalar":case"double":case"float":case"number":case"integer":return os;case"vector":case"vector2":case"vector3":case"vector4":return Ls;case"color":return La;case"quaternion":return as;case"bool":case"boolean":return rs;case"string":return ls}throw new Error("THREE.KeyframeTrack: Unsupported typeName: "+s)}function gv(s){if(s.type===void 0)throw new Error("THREE.KeyframeTrack: track type undefined, can not parse");let e=mv(s.type);if(s.times===void 0){let n=[],i=[];fv(s.keys,n,i,"value"),s.times=n,s.values=i}let t;return e.parse!==void 0?t=e.parse(s):t=new e(s.name,s.times,s.values,s.interpolation),ca(s.settings)&&(t.settings={inTangents:Ps(s.settings.inTangents,Float32Array),outTangents:Ps(s.settings.outTangents,Float32Array)}),t}var Di={enabled:!1,files:{},add:function(s,e){this.enabled!==!1&&(cm(s)||(this.files[s]=e))},get:function(s){if(this.enabled!==!1&&!cm(s))return this.files[s]},remove:function(s){delete this.files[s]},clear:function(){this.files={}}};function cm(s){try{let e=s.slice(s.indexOf(":")+1);return new URL(e).protocol==="blob:"}catch{return!1}}var wc=class{constructor(e,t,n){let i=this,r=!1,o=0,a=0,l,c=[];this.onStart=void 0,this.onLoad=e,this.onProgress=t,this.onError=n,this._abortController=null,this.itemStart=function(u){a++,r===!1&&i.onStart!==void 0&&i.onStart(u,o,a),r=!0},this.itemEnd=function(u){o++,i.onProgress!==void 0&&i.onProgress(u,o,a),o===a&&(r=!1,i.onLoad!==void 0&&i.onLoad())},this.itemError=function(u){i.onError!==void 0&&i.onError(u)},this.resolveURL=function(u){return u=u.normalize("NFC"),l?l(u):u},this.setURLModifier=function(u){return l=u,this},this.addHandler=function(u,h){return c.push(u,h),this},this.removeHandler=function(u){let h=c.indexOf(u);return h!==-1&&c.splice(h,2),this},this.getHandler=function(u){for(let h=0,f=c.length;h<f;h+=2){let d=c[h],m=c[h+1];if(d.global&&(d.lastIndex=0),d.test(u))return m}return null},this.abort=function(){return this.abortController.abort(),this._abortController=null,this}}get abortController(){return this._abortController||(this._abortController=new AbortController),this._abortController}},tg=new wc,Oi=class{constructor(e){this.manager=e!==void 0?e:tg,this.crossOrigin="anonymous",this.withCredentials=!1,this.path="",this.resourcePath="",this.requestHeader={},this.priority="auto",this.cache="default",typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}load(){}loadAsync(e,t){let n=this;return new Promise(function(i,r){n.load(e,i,t,r)})}parse(){}setCrossOrigin(e){return this.crossOrigin=e,this}setWithCredentials(e){return this.withCredentials=e,this}setPath(e){return this.path=e,this}setResourcePath(e){return this.resourcePath=e,this}setRequestHeader(e){return this.requestHeader=e,this}setPriority(e){return this.priority=e,this}setCache(e){return this.cache=e,this}abort(){return this}};Oi.DEFAULT_MATERIAL_NAME="__DEFAULT";var ts={},$h=class extends Error{constructor(e,t){super(e),this.response=t}},po=class extends Oi{constructor(e){super(e),this.mimeType="",this.responseType="",this._abortController=new AbortController}load(e,t,n,i){e===void 0&&(e=""),this.path!==void 0&&(e=this.path+e),e=this.manager.resolveURL(e);let r=Di.get(`file:${e}`);if(r!==void 0){this.manager.itemStart(e),setTimeout(()=>{t&&t(r),this.manager.itemEnd(e)},0);return}if(ts[e]!==void 0){ts[e].push({onLoad:t,onProgress:n,onError:i});return}ts[e]=[],ts[e].push({onLoad:t,onProgress:n,onError:i});let o=new Request(e,{headers:new Headers(this.requestHeader),credentials:this.withCredentials?"include":"same-origin",priority:this.priority,cache:this.cache,signal:typeof AbortSignal.any=="function"?AbortSignal.any([this._abortController.signal,this.manager.abortController.signal]):this._abortController.signal}),a=this.mimeType,l=this.responseType;fetch(o).then(c=>{if(c.status===200||c.status===0){if(c.status===0&&Ie("FileLoader: HTTP Status 0 received."),typeof ReadableStream>"u"||c.body===void 0||c.body.getReader===void 0)return c;let u=ts[e],h=c.body.getReader(),f=c.headers.get("X-File-Size")||c.headers.get("Content-Length"),d=f?parseInt(f):0,m=d!==0,x=0,p=new ReadableStream({start(g){y();function y(){h.read().then(({done:S,value:_})=>{if(S)g.close();else{x+=_.byteLength;let w=new ProgressEvent("progress",{lengthComputable:m,loaded:x,total:d});for(let b=0,v=u.length;b<v;b++){let M=u[b];M.onProgress&&M.onProgress(w)}g.enqueue(_),y()}},S=>{g.error(S)})}}});return new Response(p)}else throw new $h(`fetch for "${c.url}" responded with ${c.status}: ${c.statusText}`,c)}).then(c=>{switch(l){case"arraybuffer":return c.arrayBuffer();case"blob":return c.blob();case"document":return c.text().then(u=>new DOMParser().parseFromString(u,a));case"json":return c.json();default:if(a==="")return c.text();{let h=/charset="?([^;"\s]*)"?/i.exec(a),f=h&&h[1]?h[1].toLowerCase():void 0,d=new TextDecoder(f);return c.arrayBuffer().then(m=>d.decode(m))}}}).then(c=>{Di.add(`file:${e}`,c);let u=ts[e];delete ts[e];for(let h=0,f=u.length;h<f;h++){let d=u[h];d.onLoad&&d.onLoad(c)}}).catch(c=>{let u=ts[e];if(u===void 0)throw this.manager.itemError(e),c;delete ts[e];for(let h=0,f=u.length;h<f;h++){let d=u[h];d.onError&&d.onError(c)}this.manager.itemError(e)}).finally(()=>{this.manager.itemEnd(e)}),this.manager.itemStart(e)}setResponseType(e){return this.responseType=e,this}setMimeType(e){return this.mimeType=e,this}abort(){return this._abortController.abort(),this._abortController=new AbortController,this}};var qr=new WeakMap,Tc=class extends Oi{constructor(e){super(e)}load(e,t,n,i){this.path!==void 0&&(e=this.path+e),e=this.manager.resolveURL(e);let r=this,o=Di.get(`image:${e}`);if(o!==void 0){if(o.complete===!0)r.manager.itemStart(e),setTimeout(function(){t&&t(o),r.manager.itemEnd(e)},0);else{let h=qr.get(o);h===void 0&&(h=[],qr.set(o,h)),h.push({onLoad:t,onError:i})}return o}let a=to("img");function l(){u(),t&&t(this);let h=qr.get(this)||[];for(let f=0;f<h.length;f++){let d=h[f];d.onLoad&&d.onLoad(this)}qr.delete(this),r.manager.itemEnd(e)}function c(h){u(),i&&i(h),Di.remove(`image:${e}`);let f=qr.get(this)||[];for(let d=0;d<f.length;d++){let m=f[d];m.onError&&m.onError(h)}qr.delete(this),r.manager.itemError(e),r.manager.itemEnd(e)}function u(){a.removeEventListener("load",l,!1),a.removeEventListener("error",c,!1)}return a.addEventListener("load",l,!1),a.addEventListener("error",c,!1),e.slice(0,5)!=="data:"&&this.crossOrigin!==void 0&&(a.crossOrigin=this.crossOrigin),Di.add(`image:${e}`,a),r.manager.itemStart(e),a.fetchPriority=this.priority,a.src=e,a}};var cr=class extends Oi{constructor(e){super(e)}load(e,t,n,i){let r=new Wt,o=new Tc(this.manager);return o.setPriority(this.priority),o.setCache(this.cache),o.setCrossOrigin(this.crossOrigin),o.setPath(this.path),o.load(e,function(a){r.image=a,r.needsUpdate=!0,t!==void 0&&t(r)},n,i),r}},ur=class extends Xt{static registerNode(e){this.prototype._lightNode=e}constructor(e,t=1){super(),this.isLight=!0,this.type="Light",this.color=new Ne(e),this.intensity=t}copy(e,t){return super.copy(e,t),this.color.copy(e.color),this.intensity=e.intensity,this}toJSON(e){let t=super.toJSON(e);return t.object.color=this.color.getHex(),t.object.intensity=this.intensity,t}},Na=class extends ur{constructor(e,t,n){super(e,n),this.isHemisphereLight=!0,this.type="HemisphereLight",this.position.copy(Xt.DEFAULT_UP),this.updateMatrix(),this.groundColor=new Ne(t)}copy(e,t){return super.copy(e,t),this.groundColor.copy(e.groundColor),this}toJSON(e){let t=super.toJSON(e);return t.object.groundColor=this.groundColor.getHex(),t}},Xh=new Me,um=new N,hm=new N,mo=class{constructor(e){this.camera=e,this.intensity=1,this.bias=0,this.biasNode=null,this.filterNode=null,this.shadowNode=null,this.normalBias=0,this.radius=1,this.blurSamples=8,this.mapSize=new Ce(512,512),this.mapType=Tn,this.map=null,this.mapPass=null,this.matrix=new Me,this.autoUpdate=!0,this.needsUpdate=!1,this._frustum=new Fi,this._frameExtents=new Ce(1,1),this._viewportCount=1,this._viewports=[new tt(0,0,1,1)]}getViewportCount(){return this._viewportCount}getCamera(){return this.camera}getFrustum(){return this._frustum}updateMatrices(e){let t=this.camera;um.setFromMatrixPosition(e.matrixWorld),t.position.copy(um),hm.setFromMatrixPosition(e.target.matrixWorld),t.lookAt(hm),t.updateMatrixWorld(),this._updateMatrix(t,this.matrix,this._frustum)}_updateMatrix(e,t,n,i){Xh.multiplyMatrices(e.projectionMatrix,e.matrixWorldInverse),n.setFromProjectionMatrix(Xh,e.coordinateSystem,e.reversedDepth);let r=this._frameExtents,o=i?i.z/r.x:1,a=i?i.w/r.y:1,l=i?i.x/r.x:0,c=i?i.y/r.y:0;e.coordinateSystem===eo||e.reversedDepth?t.set(.5*o,0,0,.5*o+l,0,.5*a,0,.5*a+c,0,0,1,0,0,0,0,1):t.set(.5*o,0,0,.5*o+l,0,.5*a,0,.5*a+c,0,0,.5,.5,0,0,0,1),t.multiply(Xh)}getViewport(e){return this._viewports[e]}getFrameExtents(){return this._frameExtents}dispose(){this.map&&this.map.dispose(),this.mapPass&&this.mapPass.dispose()}copy(e){return this.camera=e.camera.clone(),this.intensity=e.intensity,this.bias=e.bias,this.radius=e.radius,this.autoUpdate=e.autoUpdate,this.needsUpdate=e.needsUpdate,this.normalBias=e.normalBias,this.blurSamples=e.blurSamples,this.mapSize.copy(e.mapSize),this.mapType=e.mapType,this.biasNode=e.biasNode,this.filterNode=e.filterNode,this}clone(){return new this.constructor().copy(this)}toJSON(){let e={};return e.intensity=this.intensity,e.bias=this.bias,e.normalBias=this.normalBias,e.radius=this.radius,e.autoUpdate=this.autoUpdate,e.blurSamples=this.blurSamples,e.mapSize=this.mapSize.toArray(),e.mapType=this.mapType,e.camera=this.camera.toJSON(!1).object,delete e.camera.matrix,e}},Jl=new N,$l=new dt,Ni=new N,hr=class extends Xt{constructor(){super(),this.isCamera=!0,this.type="Camera",this.matrixWorldInverse=new Me,this.projectionMatrix=new Me,this.projectionMatrixInverse=new Me,this.coordinateSystem=ui,this._reversedDepth=!1}get reversedDepth(){return this._reversedDepth}copy(e,t){return super.copy(e,t),this.matrixWorldInverse.copy(e.matrixWorldInverse),this.projectionMatrix.copy(e.projectionMatrix),this.projectionMatrixInverse.copy(e.projectionMatrixInverse),this.coordinateSystem=e.coordinateSystem,this}getWorldDirection(e){return super.getWorldDirection(e).negate()}updateMatrixWorld(e){super.updateMatrixWorld(e),this.matrixWorld.decompose(Jl,$l,Ni),Ni.x===1&&Ni.y===1&&Ni.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(Jl,$l,Ni.set(1,1,1)).invert()}updateWorldMatrix(e,t,n=!1){let i=super.updateWorldMatrix(e,t,n);return this.matrixWorld.decompose(Jl,$l,Ni),Ni.x===1&&Ni.y===1&&Ni.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(Jl,$l,Ni.set(1,1,1)).invert(),i}clone(){return new this.constructor().copy(this)}},Cs=new N,fm=new Ce,dm=new Ce,rn=class extends hr{constructor(e=50,t=1,n=.1,i=2e3){super(),this.isPerspectiveCamera=!0,this.type="PerspectiveCamera",this.fov=e,this.zoom=1,this.near=n,this.far=i,this.focus=10,this.aspect=t,this.view=null,this.filmGauge=35,this.filmOffset=0,this.updateProjectionMatrix()}copy(e,t){return super.copy(e,t),this.fov=e.fov,this.zoom=e.zoom,this.near=e.near,this.far=e.far,this.focus=e.focus,this.aspect=e.aspect,this.view=e.view===null?null:Object.assign({},e.view),this.filmGauge=e.filmGauge,this.filmOffset=e.filmOffset,this}setFocalLength(e){let t=.5*this.getFilmHeight()/e;this.fov=rr*2*Math.atan(t),this.updateProjectionMatrix()}getFocalLength(){let e=Math.tan(ua*.5*this.fov);return .5*this.getFilmHeight()/e}getEffectiveFOV(){return rr*2*Math.atan(Math.tan(ua*.5*this.fov)/this.zoom)}getFilmWidth(){return this.filmGauge*Math.min(this.aspect,1)}getFilmHeight(){return this.filmGauge/Math.max(this.aspect,1)}getViewBounds(e,t,n){Cs.set(-1,-1,.5).applyMatrix4(this.projectionMatrixInverse),t.set(Cs.x,Cs.y).multiplyScalar(-e/Cs.z),Cs.set(1,1,.5).applyMatrix4(this.projectionMatrixInverse),n.set(Cs.x,Cs.y).multiplyScalar(-e/Cs.z)}getViewSize(e,t){return this.getViewBounds(e,fm,dm),t.subVectors(dm,fm)}setViewOffset(e,t,n,i,r,o){this.aspect=e/t,this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=e,this.view.fullHeight=t,this.view.offsetX=n,this.view.offsetY=i,this.view.width=r,this.view.height=o,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let e=this.near,t=e*Math.tan(ua*.5*this.fov)/this.zoom,n=2*t,i=this.aspect*n,r=-.5*i,o=this.view;if(this.view!==null&&this.view.enabled){let l=o.fullWidth,c=o.fullHeight;r+=o.offsetX*i/l,t-=o.offsetY*n/c,i*=o.width/l,n*=o.height/c}let a=this.filmOffset;a!==0&&(r+=e*a/this.getFilmWidth()),this.projectionMatrix.makePerspective(r,r+i,t,t-n,e,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(e){let t=super.toJSON(e);return t.object.fov=this.fov,t.object.zoom=this.zoom,t.object.near=this.near,t.object.far=this.far,t.object.focus=this.focus,t.object.aspect=this.aspect,this.view!==null&&(t.object.view=Object.assign({},this.view)),t.object.filmGauge=this.filmGauge,t.object.filmOffset=this.filmOffset,t}},jh=class extends mo{constructor(){super(new rn(50,1,.5,500)),this.isSpotLightShadow=!0,this.focus=1,this.aspect=1}updateMatrices(e){let t=this.camera,n=rr*2*e.angle*this.focus,i=this.mapSize.width/this.mapSize.height*this.aspect,r=e.distance||t.far;(n!==t.fov||i!==t.aspect||r!==t.far)&&(t.fov=n,t.aspect=i,t.far=r,t.updateProjectionMatrix()),super.updateMatrices(e)}copy(e){return super.copy(e),this.focus=e.focus,this.aspect=e.aspect,this}toJSON(){let e=super.toJSON();return e.focus=this.focus,e.aspect=this.aspect,e}},Da=class extends ur{constructor(e,t,n=0,i=Math.PI/3,r=0,o=2){super(e,t),this.isSpotLight=!0,this.type="SpotLight",this.position.copy(Xt.DEFAULT_UP),this.updateMatrix(),this.target=new Xt,this.distance=n,this.angle=i,this.penumbra=r,this.decay=o,this.map=null,this.shadow=new jh}get power(){return this.intensity*Math.PI}set power(e){this.intensity=e/Math.PI}dispose(){super.dispose(),this.shadow.dispose()}copy(e,t){return super.copy(e,t),this.distance=e.distance,this.angle=e.angle,this.penumbra=e.penumbra,this.decay=e.decay,this.target=e.target.clone(),this.map=e.map,this.shadow=e.shadow.clone(),this}toJSON(e){let t=super.toJSON(e);return t.object.distance=this.distance,t.object.angle=this.angle,t.object.decay=this.decay,t.object.penumbra=this.penumbra,t.object.target=this.target.uuid,this.map&&this.map.isTexture&&(t.object.map=this.map.toJSON(e).uuid),t.object.shadow=this.shadow.toJSON(),t}},Qh=class extends mo{constructor(){super(new rn(90,1,.5,500)),this.isPointLightShadow=!0}},Ua=class extends ur{constructor(e,t,n=0,i=2){super(e,t),this.isPointLight=!0,this.type="PointLight",this.distance=n,this.decay=i,this.shadow=new Qh}get power(){return this.intensity*4*Math.PI}set power(e){this.intensity=e/(4*Math.PI)}dispose(){super.dispose(),this.shadow.dispose()}copy(e,t){return super.copy(e,t),this.distance=e.distance,this.decay=e.decay,this.shadow=e.shadow.clone(),this}toJSON(e){let t=super.toJSON(e);return t.object.distance=this.distance,t.object.decay=this.decay,t.object.shadow=this.shadow.toJSON(),t}},fr=class extends hr{constructor(e=-1,t=1,n=1,i=-1,r=.1,o=2e3){super(),this.isOrthographicCamera=!0,this.type="OrthographicCamera",this.zoom=1,this.view=null,this.left=e,this.right=t,this.top=n,this.bottom=i,this.near=r,this.far=o,this.updateProjectionMatrix()}copy(e,t){return super.copy(e,t),this.left=e.left,this.right=e.right,this.top=e.top,this.bottom=e.bottom,this.near=e.near,this.far=e.far,this.zoom=e.zoom,this.view=e.view===null?null:Object.assign({},e.view),this}setViewOffset(e,t,n,i,r,o){this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=e,this.view.fullHeight=t,this.view.offsetX=n,this.view.offsetY=i,this.view.width=r,this.view.height=o,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let e=(this.right-this.left)/(2*this.zoom),t=(this.top-this.bottom)/(2*this.zoom),n=(this.right+this.left)/2,i=(this.top+this.bottom)/2,r=n-e,o=n+e,a=i+t,l=i-t;if(this.view!==null&&this.view.enabled){let c=(this.right-this.left)/this.view.fullWidth/this.zoom,u=(this.top-this.bottom)/this.view.fullHeight/this.zoom;r+=c*this.view.offsetX,o=r+c*this.view.width,a-=u*this.view.offsetY,l=a-u*this.view.height}this.projectionMatrix.makeOrthographic(r,o,a,l,this.near,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(e){let t=super.toJSON(e);return t.object.zoom=this.zoom,t.object.left=this.left,t.object.right=this.right,t.object.top=this.top,t.object.bottom=this.bottom,t.object.near=this.near,t.object.far=this.far,this.view!==null&&(t.object.view=Object.assign({},this.view)),t}},ef=class extends mo{constructor(){super(new fr(-5,5,5,-5,.5,500)),this.isDirectionalLightShadow=!0}},dr=class extends ur{constructor(e,t){super(e,t),this.isDirectionalLight=!0,this.type="DirectionalLight",this.position.copy(Xt.DEFAULT_UP),this.updateMatrix(),this.target=new Xt,this.shadow=new ef}dispose(){super.dispose(),this.shadow.dispose()}copy(e,t){return super.copy(e,t),this.target=e.target.clone(),this.shadow=e.shadow.clone(),this}toJSON(e){let t=super.toJSON(e);return t.object.shadow=this.shadow.toJSON(),t.object.target=this.target.uuid,t}};var cs=class{static extractUrlBase(e){let t=e.lastIndexOf("/");return t===-1?"./":e.slice(0,t+1)}static resolveURL(e,t){return typeof e!="string"||e===""?"":(/^https?:\/\//i.test(t)&&/^\//.test(e)&&(t=t.replace(/(^https?:\/\/[^\/]+).*/i,"$1")),/^(https?:)?\/\//i.test(e)||/^data:.*,.*$/i.test(e)||/^blob:.*$/i.test(e)?e:t+e)}},pr=class extends _t{constructor(){super(),this.isInstancedBufferGeometry=!0,this.type="InstancedBufferGeometry",this.instanceCount=1/0}copy(e){return super.copy(e),this.instanceCount=e.instanceCount,this}toJSON(){let e=super.toJSON();return e.instanceCount=this.instanceCount,e.isInstancedBufferGeometry=!0,e}};var qh=new WeakMap,mr=class extends Oi{constructor(e){super(e),this.isImageBitmapLoader=!0,typeof createImageBitmap>"u"&&Ie("ImageBitmapLoader: createImageBitmap() not supported."),typeof fetch>"u"&&Ie("ImageBitmapLoader: fetch() not supported."),this.options={premultiplyAlpha:"none"},this._abortController=new AbortController}setOptions(e){return this.options=e,this}load(e,t,n,i){e===void 0&&(e=""),this.path!==void 0&&(e=this.path+e),e=this.manager.resolveURL(e);let r=this,o=Di.get(`image-bitmap:${e}`);if(o!==void 0){if(r.manager.itemStart(e),o.then){o.then(c=>{qh.has(o)===!0?(i&&i(qh.get(o)),r.manager.itemError(e),r.manager.itemEnd(e)):(t&&t(c),r.manager.itemEnd(e))});return}setTimeout(function(){t&&t(o),r.manager.itemEnd(e)},0);return}let a={};a.credentials=this.withCredentials||this.crossOrigin!=="anonymous"?"include":"same-origin",a.headers=this.requestHeader,a.priority=this.priority,a.cache=this.cache,a.signal=typeof AbortSignal.any=="function"?AbortSignal.any([this._abortController.signal,this.manager.abortController.signal]):this._abortController.signal;let l=fetch(e,a).then(function(c){return c.blob()}).then(function(c){return createImageBitmap(c,Object.assign({},r.options,{colorSpaceConversion:"none"}))}).then(function(c){return Di.add(`image-bitmap:${e}`,c),t&&t(c),r.manager.itemEnd(e),c}).catch(function(c){i&&i(c),qh.set(l,c),Di.remove(`image-bitmap:${e}`),r.manager.itemError(e),r.manager.itemEnd(e)});Di.add(`image-bitmap:${e}`,l),r.manager.itemStart(e)}abort(){return this._abortController.abort(),this._abortController=new AbortController,this}};var Yr=-90,Kr=1,go=class extends Xt{constructor(e,t,n){super(),this.type="CubeCamera",this.renderTarget=n,this.coordinateSystem=null,this.activeMipmapLevel=0;let i=new rn(Yr,Kr,e,t);i.layers=this.layers,this.add(i);let r=new rn(Yr,Kr,e,t);r.layers=this.layers,this.add(r);let o=new rn(Yr,Kr,e,t);o.layers=this.layers,this.add(o);let a=new rn(Yr,Kr,e,t);a.layers=this.layers,this.add(a);let l=new rn(Yr,Kr,e,t);l.layers=this.layers,this.add(l);let c=new rn(Yr,Kr,e,t);c.layers=this.layers,this.add(c)}updateCoordinateSystem(){let e=this.coordinateSystem,t=this.children.concat(),[n,i,r,o,a,l]=t;for(let c of t)this.remove(c);if(e===ui)n.up.set(0,1,0),n.lookAt(1,0,0),i.up.set(0,1,0),i.lookAt(-1,0,0),r.up.set(0,0,-1),r.lookAt(0,1,0),o.up.set(0,0,1),o.lookAt(0,-1,0),a.up.set(0,1,0),a.lookAt(0,0,1),l.up.set(0,1,0),l.lookAt(0,0,-1);else if(e===eo)n.up.set(0,-1,0),n.lookAt(-1,0,0),i.up.set(0,-1,0),i.lookAt(1,0,0),r.up.set(0,0,1),r.lookAt(0,1,0),o.up.set(0,0,-1),o.lookAt(0,-1,0),a.up.set(0,-1,0),a.lookAt(0,0,1),l.up.set(0,-1,0),l.lookAt(0,0,-1);else throw new Error("THREE.CubeCamera.updateCoordinateSystem(): Invalid coordinate system: "+e);for(let c of t)this.add(c),c.updateMatrixWorld()}update(e,t){this.parent===null&&this.updateMatrixWorld();let{renderTarget:n,activeMipmapLevel:i}=this;this.coordinateSystem!==e.coordinateSystem&&(this.coordinateSystem=e.coordinateSystem,this.updateCoordinateSystem());let[r,o,a,l,c,u]=this.children,h=e.getRenderTarget(),f=e.getActiveCubeFace(),d=e.getActiveMipmapLevel(),m=e.xr.enabled;e.xr.enabled=!1;let x=n.texture.mipmapsAutoUpdate;n.texture.mipmapsAutoUpdate=!1;let p=!1;e.isWebGLRenderer===!0?p=e.state.buffers.depth.getReversed():p=e.reversedDepthBuffer,e.setRenderTarget(n,0,i),p&&e.autoClear===!1&&e.clearDepth(),e.render(t,r),e.setRenderTarget(n,1,i),p&&e.autoClear===!1&&e.clearDepth(),e.render(t,o),e.setRenderTarget(n,2,i),p&&e.autoClear===!1&&e.clearDepth(),e.render(t,a),e.setRenderTarget(n,3,i),p&&e.autoClear===!1&&e.clearDepth(),e.render(t,l),e.setRenderTarget(n,4,i),p&&e.autoClear===!1&&e.clearDepth(),e.render(t,c),n.texture.mipmapsAutoUpdate=x,e.setRenderTarget(n,5,i),p&&e.autoClear===!1&&e.clearDepth(),e.render(t,u),e.setRenderTarget(h,f,d),e.xr.enabled=m,n.texture.needsPMREMUpdate=!0}},Ec=class extends rn{constructor(e=[]){super(),this.isArrayCamera=!0,this.isMultiViewCamera=!1,this.cameras=e,this.perCameraFrustumCulled=!1}},Fa=class{constructor(){this._previousTime=0,this._currentTime=0,this._startTime=performance.now(),this._delta=0,this._elapsed=0,this._timescale=1,this._document=null,this._pageVisibilityHandler=null}connect(e){this._document=e,e.hidden!==void 0&&(this._pageVisibilityHandler=xv.bind(this),e.addEventListener("visibilitychange",this._pageVisibilityHandler,!1))}disconnect(){this._pageVisibilityHandler!==null&&(this._document.removeEventListener("visibilitychange",this._pageVisibilityHandler),this._pageVisibilityHandler=null),this._document=null}getDelta(){return this._delta/1e3}getElapsed(){return this._elapsed/1e3}getTimescale(){return this._timescale}setTimescale(e){return this._timescale=e,this}reset(){return this._currentTime=performance.now()-this._startTime,this}dispose(){this.disconnect()}update(e){return this._pageVisibilityHandler!==null&&this._document.hidden===!0?this._delta=0:(this._previousTime=this._currentTime,this._currentTime=(e!==void 0?e:performance.now())-this._startTime,this._delta=(this._currentTime-this._previousTime)*this._timescale,this._elapsed+=this._delta),this}};function xv(){this._document.hidden===!1&&this.reset()}var Ac=class{constructor(e,t,n){this.binding=e,this.valueSize=n;let i,r,o;switch(t){case"quaternion":i=this._slerp,r=this._slerpAdditive,o=this._setAdditiveIdentityQuaternion,this.buffer=new Float64Array(n*6),this._workIndex=5;break;case"string":case"bool":i=this._select,r=this._select,o=this._setAdditiveIdentityOther,this.buffer=new Array(n*5);break;default:i=this._lerp,r=this._lerpAdditive,o=this._setAdditiveIdentityNumeric,this.buffer=new Float64Array(n*5)}this._mixBufferRegion=i,this._mixBufferRegionAdditive=r,this._setIdentity=o,this._origIndex=3,this._addIndex=4,this.cumulativeWeight=0,this.cumulativeWeightAdditive=0,this.useCount=0,this.referenceCount=0}accumulate(e,t){let n=this.buffer,i=this.valueSize,r=e*i+i,o=this.cumulativeWeight;if(o===0){for(let a=0;a!==i;++a)n[r+a]=n[a];o=t}else{o+=t;let a=t/o;this._mixBufferRegion(n,r,0,a,i)}this.cumulativeWeight=o}accumulateAdditive(e){let t=this.buffer,n=this.valueSize,i=n*this._addIndex;this.cumulativeWeightAdditive===0&&this._setIdentity(),this._mixBufferRegionAdditive(t,i,0,e,n),this.cumulativeWeightAdditive+=e}apply(e){let t=this.valueSize,n=this.buffer,i=e*t+t,r=this.cumulativeWeight,o=this.cumulativeWeightAdditive,a=this.binding;if(this.cumulativeWeight=0,this.cumulativeWeightAdditive=0,r<1){let l=t*this._origIndex;this._mixBufferRegion(n,i,l,1-r,t)}o>0&&this._mixBufferRegionAdditive(n,i,this._addIndex*t,1,t);for(let l=t,c=t+t;l!==c;++l)if(n[l]!==n[l+t]){a.setValue(n,i);break}}saveOriginalState(){let e=this.binding,t=this.buffer,n=this.valueSize,i=n*this._origIndex;e.getValue(t,i);for(let r=n,o=i;r!==o;++r)t[r]=t[i+r%n];this._setIdentity(),this.cumulativeWeight=0,this.cumulativeWeightAdditive=0}restoreOriginalState(){let e=this.valueSize*3;this.binding.setValue(this.buffer,e)}_setAdditiveIdentityNumeric(){let e=this._addIndex*this.valueSize,t=e+this.valueSize;for(let n=e;n<t;n++)this.buffer[n]=0}_setAdditiveIdentityQuaternion(){this._setAdditiveIdentityNumeric(),this.buffer[this._addIndex*this.valueSize+3]=1}_setAdditiveIdentityOther(){let e=this._origIndex*this.valueSize,t=this._addIndex*this.valueSize;for(let n=0;n<this.valueSize;n++)this.buffer[t+n]=this.buffer[e+n]}_select(e,t,n,i,r){if(i>=.5)for(let o=0;o!==r;++o)e[t+o]=e[n+o]}_slerp(e,t,n,i){dt.slerpFlat(e,t,e,t,e,n,i)}_slerpAdditive(e,t,n,i,r){let o=this._workIndex*r;dt.multiplyQuaternionsFlat(e,o,e,t,e,n),dt.slerpFlat(e,t,e,t,e,o,i)}_lerp(e,t,n,i,r){let o=1-i;for(let a=0;a!==r;++a){let l=t+a;e[l]=e[l]*o+e[n+a]*i}}_lerpAdditive(e,t,n,i,r){for(let o=0;o!==r;++o){let a=t+o;e[a]=e[a]+e[n+o]*i}}},Nf="\\[\\]\\.:\\/",vv=new RegExp("["+Nf+"]","g"),Df="[^"+Nf+"]",yv="[^"+Nf.replace("\\.","")+"]",_v=/((?:WC+[\/:])*)/.source.replace("WC",Df),Sv=/(WCOD+)?/.source.replace("WCOD",yv),Mv=/(?:\.(WC+)(?:\[(.+)\])?)?/.source.replace("WC",Df),bv=/\.(WC+)(?:\[(.+)\])?/.source.replace("WC",Df),wv=new RegExp("^"+_v+Sv+Mv+bv+"$"),Tv=["material","materials","bones","map"],jl=["__proto__","constructor","prototype"],tf=class{constructor(e,t,n){let i=n||St.parseTrackName(t);this._targetGroup=e,this._bindings=e.subscribe_(t,i)}getValue(e,t){this.bind();let n=this._targetGroup.nCachedObjects_,i=this._bindings[n];i!==void 0&&i.getValue(e,t)}setValue(e,t){let n=this._bindings;for(let i=this._targetGroup.nCachedObjects_,r=n.length;i!==r;++i)n[i].setValue(e,t)}bind(){let e=this._bindings;for(let t=this._targetGroup.nCachedObjects_,n=e.length;t!==n;++t)e[t].bind()}unbind(){let e=this._bindings;for(let t=this._targetGroup.nCachedObjects_,n=e.length;t!==n;++t)e[t].unbind()}},St=class s{constructor(e,t,n){this.path=t,this.parsedPath=n||s.parseTrackName(t),this.node=s.findNode(e,this.parsedPath.nodeName),this.rootNode=e,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}static create(e,t,n){return e&&e.isAnimationObjectGroup?new s.Composite(e,t,n):new s(e,t,n)}static sanitizeNodeName(e){return e.replace(/\s/g,"_").replace(vv,"")}static parseTrackName(e){let t=wv.exec(e);if(t===null)throw new Error("THREE.PropertyBinding: Cannot parse trackName: "+e);let n={nodeName:t[2],objectName:t[3],objectIndex:t[4],propertyName:t[5],propertyIndex:t[6]},i=n.nodeName&&n.nodeName.lastIndexOf(".");if(i!==void 0&&i!==-1){let r=n.nodeName.substring(i+1);Tv.indexOf(r)!==-1&&(n.nodeName=n.nodeName.substring(0,i),n.objectName=r)}if(n.propertyName===null||n.propertyName.length===0)throw new Error("THREE.PropertyBinding: can not parse propertyName from trackName: "+e);return n}static findNode(e,t){if(t===void 0||t===""||t==="."||t===-1||t===e.name||t===e.uuid)return e;if(e.skeleton){let n=e.skeleton.getBoneByName(t);if(n!==void 0)return n}if(e.children){let n=function(r){for(let o=0;o<r.length;o++){let a=r[o];if(a.name===t||a.uuid===t)return a;let l=n(a.children);if(l)return l}return null},i=n(e.children);if(i)return i}return null}_getValue_unavailable(){}_setValue_unavailable(){}_getValue_direct(e,t){e[t]=this.targetObject[this.propertyName]}_getValue_array(e,t){let n=this.resolvedProperty;for(let i=0,r=n.length;i!==r;++i)e[t++]=n[i]}_getValue_arrayElement(e,t){e[t]=this.resolvedProperty[this.propertyIndex]}_getValue_toArray(e,t){this.resolvedProperty.toArray(e,t)}_setValue_direct(e,t){this.targetObject[this.propertyName]=e[t]}_setValue_direct_setNeedsUpdate(e,t){this.targetObject[this.propertyName]=e[t],this.targetObject.needsUpdate=!0}_setValue_direct_setMatrixWorldNeedsUpdate(e,t){this.targetObject[this.propertyName]=e[t],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_array(e,t){let n=this.resolvedProperty;for(let i=0,r=n.length;i!==r;++i)n[i]=e[t++]}_setValue_array_setNeedsUpdate(e,t){let n=this.resolvedProperty;for(let i=0,r=n.length;i!==r;++i)n[i]=e[t++];this.targetObject.needsUpdate=!0}_setValue_array_setMatrixWorldNeedsUpdate(e,t){let n=this.resolvedProperty;for(let i=0,r=n.length;i!==r;++i)n[i]=e[t++];this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_arrayElement(e,t){this.resolvedProperty[this.propertyIndex]=e[t]}_setValue_arrayElement_setNeedsUpdate(e,t){this.resolvedProperty[this.propertyIndex]=e[t],this.targetObject.needsUpdate=!0}_setValue_arrayElement_setMatrixWorldNeedsUpdate(e,t){this.resolvedProperty[this.propertyIndex]=e[t],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_fromArray(e,t){this.resolvedProperty.fromArray(e,t)}_setValue_fromArray_setNeedsUpdate(e,t){this.resolvedProperty.fromArray(e,t),this.targetObject.needsUpdate=!0}_setValue_fromArray_setMatrixWorldNeedsUpdate(e,t){this.resolvedProperty.fromArray(e,t),this.targetObject.matrixWorldNeedsUpdate=!0}_getValue_unbound(e,t){this.bind(),this.getValue(e,t)}_setValue_unbound(e,t){this.bind(),this.setValue(e,t)}bind(){let e=this.node,t=this.parsedPath,n=t.objectName,i=t.propertyName,r=t.propertyIndex;if(e||(e=s.findNode(this.rootNode,t.nodeName),this.node=e),this.getValue=this._getValue_unavailable,this.setValue=this._setValue_unavailable,!e){Ie("PropertyBinding: No target node found for track: "+this.path+".");return}if(jl.includes(n)||jl.includes(t.objectIndex)||jl.includes(i)||jl.includes(r)){ze("PropertyBinding: Can not bind to unsafe property for track: "+this.path+".");return}if(n){let c=t.objectIndex;switch(n){case"materials":if(!e.material){ze("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!e.material.materials){ze("PropertyBinding: Can not bind to material.materials as node.material does not have a materials array.",this);return}e=e.material.materials;break;case"bones":if(!e.skeleton){ze("PropertyBinding: Can not bind to bones as node does not have a skeleton.",this);return}e=e.skeleton.bones;for(let u=0;u<e.length;u++)if(e[u].name===c){c=u;break}break;case"map":if("map"in e){e=e.map;break}if(!e.material){ze("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!e.material.map){ze("PropertyBinding: Can not bind to material.map as node.material does not have a map.",this);return}e=e.material.map;break;default:if(e[n]===void 0){ze("PropertyBinding: Can not bind to objectName of node undefined.",this);return}e=e[n]}if(c!==void 0){if(e[c]===void 0){ze("PropertyBinding: Trying to bind to objectIndex of objectName, but is undefined.",this,e);return}e=e[c]}}let o=e[i];if(o===void 0){let c=t.nodeName;ze("PropertyBinding: Trying to update property for track: "+c+"."+i+" but it wasn't found.",e);return}let a=this.Versioning.None;this.targetObject=e,e.isMaterial===!0?a=this.Versioning.NeedsUpdate:e.isObject3D===!0&&(a=this.Versioning.MatrixWorldNeedsUpdate);let l=this.BindingType.Direct;if(r!==void 0){if(i==="morphTargetInfluences"){if(!e.geometry){ze("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.",this);return}if(!e.geometry.morphAttributes){ze("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.morphAttributes.",this);return}e.morphTargetDictionary[r]!==void 0&&(r=e.morphTargetDictionary[r])}if(o[r]===void 0){ze("PropertyBinding: Trying to update property index for track: "+this.path+" but it wasn't found.",e);return}l=this.BindingType.ArrayElement,this.resolvedProperty=o,this.propertyIndex=r}else o.fromArray!==void 0&&o.toArray!==void 0?(l=this.BindingType.HasFromToArray,this.resolvedProperty=o):Array.isArray(o)?(l=this.BindingType.EntireArray,this.resolvedProperty=o):this.propertyName=i;this.getValue=this.GetterByBindingType[l],this.setValue=this.SetterByBindingTypeAndVersioning[l][a]}unbind(){this.node=null,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}};St.Composite=tf;St.prototype.BindingType={Direct:0,EntireArray:1,ArrayElement:2,HasFromToArray:3};St.prototype.Versioning={None:0,NeedsUpdate:1,MatrixWorldNeedsUpdate:2};St.prototype.GetterByBindingType=[St.prototype._getValue_direct,St.prototype._getValue_array,St.prototype._getValue_arrayElement,St.prototype._getValue_toArray];St.prototype.SetterByBindingTypeAndVersioning=[[St.prototype._setValue_direct,St.prototype._setValue_direct_setNeedsUpdate,St.prototype._setValue_direct_setMatrixWorldNeedsUpdate],[St.prototype._setValue_array,St.prototype._setValue_array_setNeedsUpdate,St.prototype._setValue_array_setMatrixWorldNeedsUpdate],[St.prototype._setValue_arrayElement,St.prototype._setValue_arrayElement_setNeedsUpdate,St.prototype._setValue_arrayElement_setMatrixWorldNeedsUpdate],[St.prototype._setValue_fromArray,St.prototype._setValue_fromArray_setNeedsUpdate,St.prototype._setValue_fromArray_setMatrixWorldNeedsUpdate]];var Rc=class{constructor(e,t,n=null,i=t.blendMode){this._mixer=e,this._clip=t,this._localRoot=n,this.blendMode=i;let r=t.tracks,o=r.length,a=new Array(o),l={endingStart:tr,endingEnd:tr};for(let c=0;c!==o;++c){let u=r[c].createInterpolant(null);a[c]=u,u.settings=l}this._interpolantSettings=l,this._interpolants=a,this._propertyBindings=new Array(o),this._cacheIndex=null,this._byClipCacheIndex=null,this._timeScaleInterpolant=null,this._restoreTimeScale=null,this._weightInterpolant=null,this.loop=Bm,this._loopCount=-1,this._startTime=null,this.time=0,this.timeScale=1,this._effectiveTimeScale=1,this.weight=1,this._effectiveWeight=1,this.repetitions=1/0,this.paused=!1,this.enabled=!0,this.clampWhenFinished=!1,this.zeroSlopeAtStart=!0,this.zeroSlopeAtEnd=!0}play(){return this._mixer._activateAction(this),this}stop(){return this._mixer._deactivateAction(this),this.reset()}reset(){return this.paused=!1,this.enabled=!0,this.time=0,this._loopCount=-1,this._startTime=null,this.stopFading().stopWarping()}isRunning(){return this.enabled&&!this.paused&&this.timeScale!==0&&this._startTime===null&&this._mixer._isActiveAction(this)}isScheduled(){return this._mixer._isActiveAction(this)}startAt(e){return this._startTime=e,this}setLoop(e,t){return this.loop=e,this.repetitions=t,this}setEffectiveWeight(e){return this.weight=e,this._effectiveWeight=this.enabled?e:0,this.stopFading()}getEffectiveWeight(){return this._effectiveWeight}fadeIn(e){return this._scheduleFading(e,0,1)}fadeOut(e){return this._scheduleFading(e,1,0)}crossFadeFrom(e,t,n=!1){if(e.fadeOut(t),this.fadeIn(t),n===!0){let i=this._clip.duration,r=e._clip.duration,o=r/i,a=i/r;e._restoreTimeScale=e.timeScale,this._restoreTimeScale=this.timeScale,e.warp(1,o,t),this.warp(a,1,t)}return this}crossFadeTo(e,t,n=!1){return e.crossFadeFrom(this,t,n)}stopFading(){let e=this._weightInterpolant;return e!==null&&(this._weightInterpolant=null,this._mixer._takeBackControlInterpolant(e)),this}setEffectiveTimeScale(e){return this.timeScale=e,this._effectiveTimeScale=this.paused?0:e,this.stopWarping()}getEffectiveTimeScale(){return this._effectiveTimeScale}setDuration(e){return this.timeScale=this._clip.duration/e,this.stopWarping()}syncWith(e){return this.time=e.time,this.timeScale=e.timeScale,this.stopWarping()}halt(e){return this.warp(this._effectiveTimeScale,0,e)}warp(e,t,n){let i=this._mixer,r=i.time,o=this.timeScale,a=this._timeScaleInterpolant;a===null&&(a=i._lendControlInterpolant(),this._timeScaleInterpolant=a);let l=a.parameterPositions,c=a.sampleValues;return l[0]=r,l[1]=r+n,c[0]=e/o,c[1]=t/o,this}stopWarping(){let e=this._timeScaleInterpolant;return e!==null&&(this._timeScaleInterpolant=null,this._mixer._takeBackControlInterpolant(e)),this._restoreTimeScale=null,this}getMixer(){return this._mixer}getClip(){return this._clip}getRoot(){return this._localRoot||this._mixer._root}_update(e,t,n,i){if(!this.enabled){this._updateWeight(e);return}let r=this._startTime;if(r!==null){let l=(e-r)*n;l<0||n===0?t=0:(this._startTime=null,t=n*l)}t*=this._updateTimeScale(e);let o=this._updateTime(t),a=this._updateWeight(e);if(a>0){let l=this._interpolants,c=this._propertyBindings;switch(this.blendMode){case zm:for(let u=0,h=l.length;u!==h;++u)l[u].evaluate(o),c[u].accumulateAdditive(a);break;case du:default:for(let u=0,h=l.length;u!==h;++u)l[u].evaluate(o),c[u].accumulate(i,a)}}}_updateWeight(e){let t=0;if(this.enabled){t=this.weight;let n=this._weightInterpolant;if(n!==null){let i=n.evaluate(e)[0];t*=i,e>n.parameterPositions[1]&&(this.stopFading(),i===0&&(this.enabled=!1))}}return this._effectiveWeight=t,t}_updateTimeScale(e){let t=0;if(!this.paused){t=this.timeScale;let n=this._timeScaleInterpolant;if(n!==null){let i=n.evaluate(e)[0];t*=i,e>n.parameterPositions[1]&&(t===0?this.paused=!0:(this._restoreTimeScale!==null&&(t=this._restoreTimeScale),this.timeScale=t),this.stopWarping())}}return this._effectiveTimeScale=t,t}_updateTime(e){let t=this._clip.duration,n=this.loop,i=this.time+e,r=this._loopCount,o=n===Om;if(e===0)return r===-1?i:o&&(r&1)===1?t-i:i;if(n===fu){r===-1&&(this._loopCount=0,this._setEndings(!0,!0,!1));e:{if(i>=t)i=t;else if(i<0)i=0;else{this.time=i;break e}this.clampWhenFinished?this.paused=!0:this.enabled=!1,this.time=i,this._mixer.dispatchEvent({type:"finished",action:this,direction:e<0?-1:1})}}else{if(r===-1&&(e>=0?(r=0,this._setEndings(!0,this.repetitions===0,o)):this._setEndings(this.repetitions===0,!0,o)),i>=t||i<0){let a=Math.floor(i/t);i-=t*a,r+=Math.abs(a);let l=this.repetitions-r;if(l<=0)this.clampWhenFinished?this.paused=!0:this.enabled=!1,i=e>0?t:0,this.time=i,this._mixer.dispatchEvent({type:"finished",action:this,direction:e>0?1:-1});else{if(l===1){let c=e<0;this._setEndings(c,!c,o)}else this._setEndings(!1,!1,o);this._loopCount=r,this.time=i,this._mixer.dispatchEvent({type:"loop",action:this,loopDelta:a})}}else this._loopCount=r,this.time=i;if(o&&(r&1)===1)return t-i}return i}_setEndings(e,t,n){let i=this._interpolantSettings,r=i.endingStart,o=i.endingEnd;if(n?(i.endingStart=nr,i.endingEnd=nr):(e?i.endingStart=this.zeroSlopeAtStart?nr:tr:i.endingStart=fa,t?i.endingEnd=this.zeroSlopeAtEnd?nr:tr:i.endingEnd=fa),i.endingStart!==r||i.endingEnd!==o){let a=this._interpolants;for(let l=0,c=a.length;l!==c;++l)a[l]._cachedIndex=0}}_scheduleFading(e,t,n){let i=this._mixer,r=i.time,o=this._weightInterpolant;o===null&&(o=i._lendControlInterpolant(),this._weightInterpolant=o);let a=o.parameterPositions,l=o.sampleValues;return a[0]=r,l[0]=t,a[1]=r+e,l[1]=n,this}},Ev=new Float32Array(1),Ba=class extends wi{constructor(e){super(),this._root=e,this._initMemoryManager(),this._accuIndex=0,this.time=0,this.timeScale=1,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}_bindAction(e,t){let n=e._localRoot||this._root,i=e._clip.tracks,r=i.length,o=e._propertyBindings,a=e._interpolants,l=n.uuid,c=this._bindingsByRootAndName,u=c.get(l);u===void 0&&(u=new Map,c.set(l,u));for(let h=0;h!==r;++h){let f=i[h],d=f.name,m=u.get(d);if(m!==void 0)++m.referenceCount,o[h]=m;else{if(m=o[h],m!==void 0){m._cacheIndex===null&&(++m.referenceCount,this._addInactiveBinding(m,l,d));continue}let x=t&&t._propertyBindings[h].binding.parsedPath;m=new Ac(St.create(n,d,x),f.ValueTypeName,f.getValueSize()),++m.referenceCount,this._addInactiveBinding(m,l,d),o[h]=m}a[h].resultBuffer=m.buffer}}_activateAction(e){if(!this._isActiveAction(e)){if(e._cacheIndex===null){let n=(e._localRoot||this._root).uuid,i=e._clip.uuid,r=this._actionsByClip.get(i);this._bindAction(e,r&&r.knownActions[0]),this._addInactiveAction(e,i,n)}let t=e._propertyBindings;for(let n=0,i=t.length;n!==i;++n){let r=t[n];r.useCount++===0&&(this._lendBinding(r),r.saveOriginalState())}this._lendAction(e)}}_deactivateAction(e){if(this._isActiveAction(e)){let t=e._propertyBindings;for(let n=0,i=t.length;n!==i;++n){let r=t[n];--r.useCount===0&&(r.restoreOriginalState(),this._takeBackBinding(r))}this._takeBackAction(e)}}_initMemoryManager(){this._actions=[],this._nActiveActions=0,this._actionsByClip=new Map,this._bindings=[],this._nActiveBindings=0,this._bindingsByRootAndName=new Map,this._controlInterpolants=[],this._nActiveControlInterpolants=0;let e=this;this.stats={actions:{get total(){return e._actions.length},get inUse(){return e._nActiveActions}},bindings:{get total(){return e._bindings.length},get inUse(){return e._nActiveBindings}},controlInterpolants:{get total(){return e._controlInterpolants.length},get inUse(){return e._nActiveControlInterpolants}}}}_isActiveAction(e){let t=e._cacheIndex;return t!==null&&t<this._nActiveActions}_addInactiveAction(e,t,n){let i=this._actions,r=this._actionsByClip,o=r.get(t);if(o===void 0)o={knownActions:[e],actionByRoot:new Map},e._byClipCacheIndex=0,r.set(t,o);else{let a=o.knownActions;e._byClipCacheIndex=a.length,a.push(e)}e._cacheIndex=i.length,i.push(e),o.actionByRoot.set(n,e)}_removeInactiveAction(e){let t=this._actions,n=t[t.length-1],i=e._cacheIndex;n._cacheIndex=i,t[i]=n,t.pop(),e._cacheIndex=null;let r=e._clip.uuid,o=this._actionsByClip,a=o.get(r),l=a.knownActions,c=l[l.length-1],u=e._byClipCacheIndex;c._byClipCacheIndex=u,l[u]=c,l.pop(),e._byClipCacheIndex=null;let h=a.actionByRoot,f=(e._localRoot||this._root).uuid;h.delete(f),l.length===0&&o.delete(r),this._removeInactiveBindingsForAction(e)}_removeInactiveBindingsForAction(e){let t=e._propertyBindings;for(let n=0,i=t.length;n!==i;++n){let r=t[n];--r.referenceCount===0&&this._removeInactiveBinding(r)}}_lendAction(e){let t=this._actions,n=e._cacheIndex,i=this._nActiveActions++,r=t[i];e._cacheIndex=i,t[i]=e,r._cacheIndex=n,t[n]=r}_takeBackAction(e){let t=this._actions,n=e._cacheIndex,i=--this._nActiveActions,r=t[i];e._cacheIndex=i,t[i]=e,r._cacheIndex=n,t[n]=r}_addInactiveBinding(e,t,n){let i=this._bindingsByRootAndName,r=this._bindings,o=i.get(t);o===void 0&&(o=new Map,i.set(t,o)),o.set(n,e),e._cacheIndex=r.length,r.push(e)}_removeInactiveBinding(e){let t=this._bindings,n=e.binding,i=n.rootNode.uuid,r=n.path,o=this._bindingsByRootAndName,a=o.get(i),l=t[t.length-1],c=e._cacheIndex;l._cacheIndex=c,t[c]=l,t.pop(),a.delete(r),a.size===0&&o.delete(i)}_lendBinding(e){let t=this._bindings,n=e._cacheIndex,i=this._nActiveBindings++,r=t[i];e._cacheIndex=i,t[i]=e,r._cacheIndex=n,t[n]=r}_takeBackBinding(e){let t=this._bindings,n=e._cacheIndex,i=--this._nActiveBindings,r=t[i];e._cacheIndex=i,t[i]=e,r._cacheIndex=n,t[n]=r}_lendControlInterpolant(){let e=this._controlInterpolants,t=this._nActiveControlInterpolants++,n=e[t];return n===void 0&&(n=new Ia(new Float32Array(2),new Float32Array(2),1,Ev),n.__cacheIndex=t,e[t]=n),n}_takeBackControlInterpolant(e){let t=this._controlInterpolants,n=e.__cacheIndex,i=--this._nActiveControlInterpolants,r=t[i];e.__cacheIndex=i,t[i]=e,r.__cacheIndex=n,t[n]=r}clipAction(e,t,n){let i=t||this._root,r=i.uuid,o=typeof e=="string"?lr.findByName(i,e):e,a=o!==null?o.uuid:e,l=this._actionsByClip.get(a),c=null;if(n===void 0&&(o!==null?n=o.blendMode:n=du),l!==void 0){let h=l.actionByRoot.get(r);if(h!==void 0&&h.blendMode===n)return h;c=l.knownActions[0],o===null&&(o=c._clip)}if(o===null)return null;let u=new Rc(this,o,t,n);return this._bindAction(u,c),this._addInactiveAction(u,a,r),u}existingAction(e,t){let n=t||this._root,i=n.uuid,r=typeof e=="string"?lr.findByName(n,e):e,o=r?r.uuid:e,a=this._actionsByClip.get(o);return a!==void 0&&a.actionByRoot.get(i)||null}stopAllAction(){let e=this._actions,t=this._nActiveActions;for(let n=t-1;n>=0;--n)e[n].stop();return this}update(e){e*=this.timeScale;let t=this._actions,n=this._nActiveActions,i=this.time+=e,r=Math.sign(e),o=this._accuIndex^=1;for(let c=0;c!==n;++c)t[c]._update(i,e,r,o);let a=this._bindings,l=this._nActiveBindings;for(let c=0;c!==l;++c)a[c].apply(o);return this}setTime(e){this.time=0;for(let t=0;t<this._actions.length;t++)this._actions[t].time=0,this._actions[t]._loopCount=-1;return this.update(e)}getRoot(){return this._root}uncacheClip(e){let t=this._actions,n=e.uuid,i=this._actionsByClip,r=i.get(n);if(r!==void 0){let o=r.knownActions;for(let a=0,l=o.length;a!==l;++a){let c=o[a];this._deactivateAction(c);let u=c._cacheIndex,h=t[t.length-1];c._cacheIndex=null,c._byClipCacheIndex=null,h._cacheIndex=u,t[u]=h,t.pop(),this._removeInactiveBindingsForAction(c)}i.delete(n)}}uncacheRoot(e){let t=e.uuid,n=this._actionsByClip;for(let o of n.values()){let a=o.actionByRoot.get(t);a!==void 0&&(this._deactivateAction(a),this._removeInactiveAction(a))}let i=this._bindingsByRootAndName,r=i.get(t);if(r!==void 0)for(let o of r.values())o.restoreOriginalState(),this._removeInactiveBinding(o)}uncacheAction(e,t){let n=this.existingAction(e,t);n!==null&&(this._deactivateAction(n),this._removeInactiveAction(n))}};var nf=class{static{this.prototype.isMatrix2=!0}constructor(e,t,n,i){this.elements=[1,0,0,1],e!==void 0&&this.set(e,t,n,i)}identity(){return this.set(1,0,0,1),this}fromArray(e,t=0){for(let n=0;n<4;n++)this.elements[n]=e[n+t];return this}set(e,t,n,i){let r=this.elements;return r[0]=e,r[2]=t,r[1]=n,r[3]=i,this}};var pm=new N,Ql=new N,Zr=new N,Jr=new N,Yh=new N,Av=new N,Rv=new N,Dn=class{constructor(e=new N,t=new N){this.start=e,this.end=t}set(e,t){return this.start.copy(e),this.end.copy(t),this}copy(e){return this.start.copy(e.start),this.end.copy(e.end),this}getCenter(e){return e.addVectors(this.start,this.end).multiplyScalar(.5)}delta(e){return e.subVectors(this.end,this.start)}distanceSq(){return this.start.distanceToSquared(this.end)}distance(){return this.start.distanceTo(this.end)}at(e,t){return this.delta(t).multiplyScalar(e).add(this.start)}closestPointToPointParameter(e,t){pm.subVectors(e,this.start),Ql.subVectors(this.end,this.start);let n=Ql.dot(Ql);if(n===0)return 0;let r=Ql.dot(pm)/n;return t&&(r=qe(r,0,1)),r}closestPointToPoint(e,t,n){let i=this.closestPointToPointParameter(e,t);return this.delta(n).multiplyScalar(i).add(this.start)}distanceSqToLine3(e,t=Av,n=Rv){let i=10000000000000001e-32,r,o,a=this.start,l=e.start,c=this.end,u=e.end;Zr.subVectors(c,a),Jr.subVectors(u,l),Yh.subVectors(a,l);let h=Zr.dot(Zr),f=Jr.dot(Jr),d=Jr.dot(Yh);if(h<=i&&f<=i)return t.copy(a),n.copy(l),t.distanceToSquared(n);if(h<=i)r=0,o=d/f,o=qe(o,0,1);else{let m=Zr.dot(Yh);if(f<=i)o=0,r=qe(-m/h,0,1);else{let x=Zr.dot(Jr),p=h*f-x*x;p!==0?r=qe((x*d-m*f)/p,0,1):r=0,o=(x*r+d)/f,o<0?(o=0,r=qe(-m/h,0,1)):o>1&&(o=1,r=qe((x-m)/h,0,1))}}return t.copy(a).addScaledVector(Zr,r),n.copy(l).addScaledVector(Jr,o),t.distanceToSquared(n)}applyMatrix4(e){return this.start.applyMatrix4(e),this.end.applyMatrix4(e),this}equals(e){return e.start.equals(this.start)&&e.end.equals(this.end)}clone(){return new this.constructor().copy(this)}};function Uf(s,e,t,n){let i=Cv(n);switch(t){case Sf:return s*e;case Uc:return s*e/i.components*i.byteLength;case Fc:return s*e/i.components*i.byteLength;case Fs:return s*e*2/i.components*i.byteLength;case Bc:return s*e*2/i.components*i.byteLength;case Mf:return s*e*3/i.components*i.byteLength;case di:return s*e*4/i.components*i.byteLength;case Oc:return s*e*4/i.components*i.byteLength;case Ga:case Wa:return Math.floor((s+3)/4)*Math.floor((e+3)/4)*8;case Xa:case qa:return Math.floor((s+3)/4)*Math.floor((e+3)/4)*16;case kc:case Hc:return Math.max(s,16)*Math.max(e,8)/4;case zc:case Vc:return Math.max(s,8)*Math.max(e,8)/2;case Gc:case Wc:case qc:case Yc:return Math.floor((s+3)/4)*Math.floor((e+3)/4)*8;case Xc:case Ya:case Kc:return Math.floor((s+3)/4)*Math.floor((e+3)/4)*16;case _o:return Math.floor((s+3)/4)*Math.floor((e+3)/4)*16;case Zc:return Math.floor((s+4)/5)*Math.floor((e+3)/4)*16;case Jc:return Math.floor((s+4)/5)*Math.floor((e+4)/5)*16;case $c:return Math.floor((s+5)/6)*Math.floor((e+4)/5)*16;case So:return Math.floor((s+5)/6)*Math.floor((e+5)/6)*16;case jc:return Math.floor((s+7)/8)*Math.floor((e+4)/5)*16;case Qc:return Math.floor((s+7)/8)*Math.floor((e+5)/6)*16;case Mo:return Math.floor((s+7)/8)*Math.floor((e+7)/8)*16;case eu:return Math.floor((s+9)/10)*Math.floor((e+4)/5)*16;case tu:return Math.floor((s+9)/10)*Math.floor((e+5)/6)*16;case nu:return Math.floor((s+9)/10)*Math.floor((e+7)/8)*16;case iu:return Math.floor((s+9)/10)*Math.floor((e+9)/10)*16;case su:return Math.floor((s+11)/12)*Math.floor((e+9)/10)*16;case ru:return Math.floor((s+11)/12)*Math.floor((e+11)/12)*16;case ou:case au:case lu:return Math.ceil(s/4)*Math.ceil(e/4)*16;case cu:case uu:return Math.ceil(s/4)*Math.ceil(e/4)*8;case Ka:case hu:return Math.ceil(s/4)*Math.ceil(e/4)*16}throw new Error(`Unable to determine texture byte length for ${t} format.`)}function Cv(s){switch(s){case Tn:case xf:return{byteLength:1,components:1};case yo:case vf:case Ai:return{byteLength:2,components:1};case Nc:case Dc:return{byteLength:2,components:4};case Ei:case Lc:case Fn:return{byteLength:4,components:1};case yf:case _f:return{byteLength:4,components:3}}throw new Error(`THREE.TextureUtils: Unknown texture type ${s}.`)}typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("register",{detail:{revision:"188"}}));typeof window<"u"&&(window.__THREE__?Ie("WARNING: Multiple instances of Three.js being imported."):window.__THREE__="188");function bg(){let s=null,e=!1,t=null,n=null;function i(r,o){n=s.requestAnimationFrame(i),t(r,o)}return{start:function(){e!==!0&&t!==null&&s!==null&&(n=s.requestAnimationFrame(i),e=!0)},stop:function(){s!==null&&s.cancelAnimationFrame(n),e=!1},setAnimationLoop:function(r){t=r},setContext:function(r){s=r}}}function Pv(s){let e=new WeakMap;function t(l,c){let u=l.array,h=l.usage,f=u.byteLength,d=s.createBuffer();s.bindBuffer(c,d),s.bufferData(c,u,h),l.onUploadCallback();let m;if(u instanceof Float32Array)m=s.FLOAT;else if(typeof Float16Array<"u"&&u instanceof Float16Array)m=s.HALF_FLOAT;else if(u instanceof Uint16Array)m=s.UNSIGNED_SHORT;else if(u instanceof Int16Array)m=s.SHORT;else if(u instanceof Uint32Array)m=s.UNSIGNED_INT;else if(u instanceof Int32Array)m=s.INT;else if(u instanceof Int8Array)m=s.BYTE;else if(u instanceof Uint8Array)m=s.UNSIGNED_BYTE;else if(u instanceof Uint8ClampedArray)m=s.UNSIGNED_BYTE;else throw new Error("THREE.WebGLAttributes: Unsupported buffer data format: "+u);return{buffer:d,type:m,bytesPerElement:u.BYTES_PER_ELEMENT,version:l.version,size:f}}function n(l,c,u){let h=c.array,f=c.updateRanges;if(s.bindBuffer(u,l),f.length===0)s.bufferSubData(u,0,h);else{f.sort(i);let d=0;for(let m=1;m<f.length;m++){let x=f[d],p=f[m];p.start<=x.start+x.count+1?x.count=Math.max(x.count,p.start+p.count-x.start):(++d,f[d]=p)}f.length=d+1;for(let m=0,x=f.length;m<x;m++){let p=f[m];s.bufferSubData(u,p.start*h.BYTES_PER_ELEMENT,h,p.start,p.count)}c.clearUpdateRanges()}c.onUploadCallback()}function i(l,c){return l.start-c.start}function r(l){return l.isInterleavedBufferAttribute&&(l=l.data),e.get(l)}function o(l){l.isInterleavedBufferAttribute&&(l=l.data);let c=e.get(l);c&&(s.deleteBuffer(c.buffer),e.delete(l))}function a(l,c){if(l.isInterleavedBufferAttribute&&(l=l.data),l.isGLBufferAttribute){let h=e.get(l);(!h||h.version<l.version)&&e.set(l,{buffer:l.buffer,type:l.type,bytesPerElement:l.elementSize,version:l.version});return}let u=e.get(l);if(u===void 0)e.set(l,t(l,c));else if(u.version<l.version){if(u.size!==l.array.byteLength)throw new Error("THREE.WebGLAttributes: The size of the buffer attribute's array buffer does not match the original size. Resizing buffer attributes is not supported.");n(u.buffer,l,c),u.version=l.version}}return{get:r,remove:o,update:a}}var Iv=`#ifdef USE_ALPHAHASH
	if ( diffuseColor.a < getAlphaHashThreshold( vPosition ) ) discard;
#endif`,Lv=`#ifdef USE_ALPHAHASH
	const float ALPHA_HASH_SCALE = 0.05;
	float hash2D( vec2 value ) {
		return fract( 1.0e4 * sin( 17.0 * value.x + 0.1 * value.y ) * ( 0.1 + abs( sin( 13.0 * value.y + value.x ) ) ) );
	}
	float hash3D( vec3 value ) {
		return hash2D( vec2( hash2D( value.xy ), value.z ) );
	}
	float getAlphaHashThreshold( vec3 position ) {
		float maxDeriv = max(
			length( dFdx( position.xyz ) ),
			length( dFdy( position.xyz ) )
		);
		float pixScale = 1.0 / ( ALPHA_HASH_SCALE * maxDeriv );
		vec2 pixScales = vec2(
			exp2( floor( log2( pixScale ) ) ),
			exp2( ceil( log2( pixScale ) ) )
		);
		vec2 alpha = vec2(
			hash3D( floor( pixScales.x * position.xyz ) ),
			hash3D( floor( pixScales.y * position.xyz ) )
		);
		float lerpFactor = fract( log2( pixScale ) );
		float x = ( 1.0 - lerpFactor ) * alpha.x + lerpFactor * alpha.y;
		float a = min( lerpFactor, 1.0 - lerpFactor );
		vec3 cases = vec3(
			x * x / ( 2.0 * a * ( 1.0 - a ) ),
			( x - 0.5 * a ) / ( 1.0 - a ),
			1.0 - ( ( 1.0 - x ) * ( 1.0 - x ) / ( 2.0 * a * ( 1.0 - a ) ) )
		);
		float threshold = ( x < ( 1.0 - a ) )
			? ( ( x < a ) ? cases.x : cases.y )
			: cases.z;
		return clamp( threshold , 1.0e-6, 1.0 );
	}
#endif`,Nv=`#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, vAlphaMapUv ).g;
#endif`,Dv=`#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,Uv=`#ifdef USE_ALPHATEST
	#ifdef ALPHA_TO_COVERAGE
	diffuseColor.a = smoothstep( alphaTest, alphaTest + fwidth( diffuseColor.a ), diffuseColor.a );
	if ( diffuseColor.a == 0.0 ) discard;
	#else
	if ( diffuseColor.a < alphaTest ) discard;
	#endif
#endif`,Fv=`#ifdef USE_ALPHATEST
	uniform float alphaTest;
#endif`,Bv=`#ifdef USE_AOMAP
	float ambientOcclusion = ( texture2D( aoMap, vAoMapUv ).r - 1.0 ) * aoMapIntensity + 1.0;
	#if defined( STANDARD )
		reflectedLight.indirectDiffuse *= computeMultiBounceOcclusion( ambientOcclusion, material.diffuseContribution );
	#else
		reflectedLight.indirectDiffuse *= ambientOcclusion;
	#endif
	#if defined( USE_CLEARCOAT ) 
		clearcoatSpecularIndirect *= computeSpecularOcclusion( saturate( dot( geometryClearcoatNormal, geometryViewDir ) ), ambientOcclusion, material.clearcoatRoughness );
	#endif
	#if defined( USE_SHEEN ) 
		sheenSpecularIndirect *= ambientOcclusion;
	#endif
	#if defined( STANDARD )
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		float specularOcclusion = computeSpecularOcclusion( dotNV, ambientOcclusion, material.roughness );
		reflectedLight.indirectSpecular *= computeMultiBounceOcclusion( specularOcclusion, material.specularColorBlended );
	#endif
#endif`,Ov=`#ifdef USE_AOMAP
	uniform sampler2D aoMap;
	uniform float aoMapIntensity;
#endif`,zv=`#ifdef USE_BATCHING
	#if ! defined( GL_ANGLE_multi_draw )
	#define gl_DrawID _gl_DrawID
	uniform int _gl_DrawID;
	#endif
	uniform highp sampler2D batchingTexture;
	uniform highp usampler2D batchingIdTexture;
	mat4 getBatchingMatrix( const in float i ) {
		int size = textureSize( batchingTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( batchingTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( batchingTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( batchingTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( batchingTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
	float getIndirectIndex( const in int i ) {
		int size = textureSize( batchingIdTexture, 0 ).x;
		int x = i % size;
		int y = i / size;
		return float( texelFetch( batchingIdTexture, ivec2( x, y ), 0 ).r );
	}
#endif
#ifdef USE_BATCHING_COLOR
	uniform sampler2D batchingColorTexture;
	vec4 getBatchingColor( const in float i ) {
		int size = textureSize( batchingColorTexture, 0 ).x;
		int j = int( i );
		int x = j % size;
		int y = j / size;
		return texelFetch( batchingColorTexture, ivec2( x, y ), 0 );
	}
#endif`,kv=`#ifdef USE_BATCHING
	mat4 batchingMatrix = getBatchingMatrix( getIndirectIndex( gl_DrawID ) );
#endif`,Vv=`vec3 transformed = vec3( position );
#ifdef USE_ALPHAHASH
	vPosition = vec3( position );
#endif`,Hv=`vec3 objectNormal = vec3( normal );
#ifdef USE_TANGENT
	vec3 objectTangent = vec3( tangent.xyz );
#endif`,Gv=`float G_BlinnPhong_Implicit( ) {
	return 0.25;
}
float D_BlinnPhong( const in float shininess, const in float dotNH ) {
	return RECIPROCAL_PI * ( shininess * 0.5 + 1.0 ) * pow( dotNH, shininess );
}
vec3 BRDF_BlinnPhong( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 specularColor, const in float shininess ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( specularColor, 1.0, dotVH );
	float G = G_BlinnPhong_Implicit( );
	float D = D_BlinnPhong( shininess, dotNH );
	return F * ( G * D );
} // validated`,Wv=`#ifdef USE_IRIDESCENCE
	const mat3 XYZ_TO_REC709 = mat3(
		 3.2404542, -0.9692660,  0.0556434,
		-1.5371385,  1.8760108, -0.2040259,
		-0.4985314,  0.0415560,  1.0572252
	);
	vec3 Fresnel0ToIor( vec3 fresnel0 ) {
		vec3 sqrtF0 = sqrt( fresnel0 );
		return ( vec3( 1.0 ) + sqrtF0 ) / ( vec3( 1.0 ) - sqrtF0 );
	}
	vec3 IorToFresnel0( vec3 transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - vec3( incidentIor ) ) / ( transmittedIor + vec3( incidentIor ) ) );
	}
	float IorToFresnel0( float transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - incidentIor ) / ( transmittedIor + incidentIor ));
	}
	vec3 evalSensitivity( float OPD, vec3 shift ) {
		float phase = 2.0 * PI * OPD * 1.0e-9;
		vec3 val = vec3( 5.4856e-13, 4.4201e-13, 5.2481e-13 );
		vec3 pos = vec3( 1.6810e+06, 1.7953e+06, 2.2084e+06 );
		vec3 var = vec3( 4.3278e+09, 9.3046e+09, 6.6121e+09 );
		vec3 xyz = val * sqrt( 2.0 * PI * var ) * cos( pos * phase + shift ) * exp( - pow2( phase ) * var );
		xyz.x += 9.7470e-14 * sqrt( 2.0 * PI * 4.5282e+09 ) * cos( 2.2399e+06 * phase + shift[ 0 ] ) * exp( - 4.5282e+09 * pow2( phase ) );
		xyz /= 1.0685e-7;
		vec3 rgb = XYZ_TO_REC709 * xyz;
		return rgb;
	}
	vec3 evalIridescence( float outsideIOR, float eta2, float cosTheta1, float thinFilmThickness, vec3 baseF0 ) {
		vec3 I;
		float iridescenceIOR = mix( outsideIOR, eta2, smoothstep( 0.0, 0.03, thinFilmThickness ) );
		float sinTheta2Sq = pow2( outsideIOR / iridescenceIOR ) * ( 1.0 - pow2( cosTheta1 ) );
		float cosTheta2Sq = 1.0 - sinTheta2Sq;
		if ( cosTheta2Sq < 0.0 ) {
			return vec3( 1.0 );
		}
		float cosTheta2 = sqrt( cosTheta2Sq );
		float R0 = IorToFresnel0( iridescenceIOR, outsideIOR );
		float R12 = F_Schlick( R0, 1.0, cosTheta1 );
		float T121 = 1.0 - R12;
		float phi12 = 0.0;
		if ( iridescenceIOR < outsideIOR ) phi12 = PI;
		float phi21 = PI - phi12;
		vec3 baseIOR = Fresnel0ToIor( clamp( baseF0, 0.0, 0.9999 ) );		vec3 R1 = IorToFresnel0( baseIOR, iridescenceIOR );
		vec3 R23 = F_Schlick( R1, 1.0, cosTheta2 );
		vec3 phi23 = vec3( 0.0 );
		if ( baseIOR[ 0 ] < iridescenceIOR ) phi23[ 0 ] = PI;
		if ( baseIOR[ 1 ] < iridescenceIOR ) phi23[ 1 ] = PI;
		if ( baseIOR[ 2 ] < iridescenceIOR ) phi23[ 2 ] = PI;
		float OPD = 2.0 * iridescenceIOR * thinFilmThickness * cosTheta2;
		vec3 phi = vec3( phi21 ) + phi23;
		vec3 R123 = clamp( R12 * R23, 1e-5, 0.9999 );
		vec3 r123 = sqrt( R123 );
		vec3 Rs = pow2( T121 ) * R23 / ( vec3( 1.0 ) - R123 );
		vec3 C0 = R12 + Rs;
		I = C0;
		vec3 Cm = Rs - T121;
		for ( int m = 1; m <= 2; ++ m ) {
			Cm *= r123;
			vec3 Sm = 2.0 * evalSensitivity( float( m ) * OPD, float( m ) * phi );
			I += Cm * Sm;
		}
		return max( I, vec3( 0.0 ) );
	}
#endif`,Xv=`#ifdef USE_BUMPMAP
	uniform sampler2D bumpMap;
	uniform float bumpScale;
	vec2 dHdxy_fwd() {
		vec2 dSTdx = dFdx( vBumpMapUv );
		vec2 dSTdy = dFdy( vBumpMapUv );
		float Hll = bumpScale * texture2D( bumpMap, vBumpMapUv ).x;
		float dBx = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdx ).x - Hll;
		float dBy = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdy ).x - Hll;
		return vec2( dBx, dBy );
	}
	vec3 perturbNormalArb( vec3 surf_pos, vec3 surf_norm, vec2 dHdxy, float faceDirection ) {
		vec3 vSigmaX = normalize( dFdx( surf_pos.xyz ) );
		vec3 vSigmaY = normalize( dFdy( surf_pos.xyz ) );
		vec3 vN = surf_norm;
		vec3 R1 = cross( vSigmaY, vN );
		vec3 R2 = cross( vN, vSigmaX );
		float fDet = dot( vSigmaX, R1 ) * faceDirection;
		vec3 vGrad = sign( fDet ) * ( dHdxy.x * R1 + dHdxy.y * R2 );
		return normalize( abs( fDet ) * surf_norm - vGrad );
	}
#endif`,qv=`#if NUM_CLIPPING_PLANES > 0
	vec4 plane;
	#ifdef ALPHA_TO_COVERAGE
		float distanceToPlane, distanceGradient;
		float clipOpacity = 1.0;
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
			distanceGradient = fwidth( distanceToPlane ) / 2.0;
			clipOpacity *= smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			if ( clipOpacity == 0.0 ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			float unionClipOpacity = 1.0;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
				distanceGradient = fwidth( distanceToPlane ) / 2.0;
				unionClipOpacity *= 1.0 - smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			}
			#pragma unroll_loop_end
			clipOpacity *= 1.0 - unionClipOpacity;
		#endif
		diffuseColor.a *= clipOpacity;
		if ( diffuseColor.a == 0.0 ) discard;
	#else
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			if ( dot( vClipPosition, plane.xyz ) > plane.w ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			bool clipped = true;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				clipped = ( dot( vClipPosition, plane.xyz ) > plane.w ) && clipped;
			}
			#pragma unroll_loop_end
			if ( clipped ) discard;
		#endif
	#endif
#endif`,Yv=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
	uniform vec4 clippingPlanes[ NUM_CLIPPING_PLANES ];
#endif`,Kv=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
#endif`,Zv=`#if NUM_CLIPPING_PLANES > 0
	vClipPosition = - mvPosition.xyz;
#endif`,Jv=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	diffuseColor *= vColor;
#endif`,$v=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#endif`,jv=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	varying vec4 vColor;
#endif`,Qv=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	vColor = vec4( 1.0 );
#endif
#ifdef USE_COLOR_ALPHA
	vColor *= color;
#elif defined( USE_COLOR )
	vColor.rgb *= color;
#endif
#ifdef USE_INSTANCING_COLOR
	vColor.rgb *= instanceColor.rgb;
#endif
#ifdef USE_BATCHING_COLOR
	vColor *= getBatchingColor( getIndirectIndex( gl_DrawID ) );
#endif`,ey=`#define PI 3.141592653589793
#define PI2 6.283185307179586
#define PI_HALF 1.5707963267948966
#define RECIPROCAL_PI 0.3183098861837907
#define RECIPROCAL_PI2 0.15915494309189535
#define EPSILON 1e-6
#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
#define whiteComplement( a ) ( 1.0 - saturate( a ) )
float pow2( const in float x ) { return x*x; }
vec3 pow2( const in vec3 x ) { return x*x; }
float pow3( const in float x ) { return x*x*x; }
float pow4( const in float x ) { float x2 = x*x; return x2*x2; }
float max3( const in vec3 v ) { return max( max( v.x, v.y ), v.z ); }
float average( const in vec3 v ) { return dot( v, vec3( 0.3333333 ) ); }
highp float rand( const in vec2 uv ) {
	const highp float a = 12.9898, b = 78.233, c = 43758.5453;
	highp float dt = dot( uv.xy, vec2( a,b ) ), sn = mod( dt, PI );
	return fract( sin( sn ) * c );
}
#ifdef HIGH_PRECISION
	float precisionSafeLength( vec3 v ) { return length( v ); }
#else
	float precisionSafeLength( vec3 v ) {
		float maxComponent = max3( abs( v ) );
		return length( v / maxComponent ) * maxComponent;
	}
#endif
struct IncidentLight {
	vec3 color;
	vec3 direction;
	bool visible;
};
struct ReflectedLight {
	vec3 directDiffuse;
	vec3 directSpecular;
	vec3 indirectDiffuse;
	vec3 indirectSpecular;
};
#ifdef USE_ALPHAHASH
	varying vec3 vPosition;
#endif
vec3 transformDirection( in vec3 dir, in mat4 matrix ) {
	return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );
}
#define inverseTransformDirection transformDirectionByInverseViewMatrix
vec3 transformNormalByInverseViewMatrix( in vec3 normal, in mat4 viewMatrix ) {
	return normalize( ( vec4( normal, 0.0 ) * viewMatrix ).xyz );
}
vec3 transformDirectionByInverseViewMatrix( in vec3 dir, in mat4 viewMatrix ) {
	return normalize( ( vec4( dir, 0.0 ) * viewMatrix ).xyz );
}
bool isPerspectiveMatrix( mat4 m ) {
	return m[ 2 ][ 3 ] == - 1.0;
}
vec2 equirectUv( in vec3 dir ) {
	float u = atan( dir.z, dir.x ) * RECIPROCAL_PI2 + 0.5;
	float v = asin( clamp( dir.y, - 1.0, 1.0 ) ) * RECIPROCAL_PI + 0.5;
	return vec2( u, v );
}
vec3 BRDF_Lambert( const in vec3 diffuseColor ) {
	return RECIPROCAL_PI * diffuseColor;
}
vec3 F_Schlick( const in vec3 f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
}
float F_Schlick( const in float f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
} // validated`,ty=`vec3 transformedNormal = objectNormal;
#ifdef USE_TANGENT
	vec3 transformedTangent = objectTangent;
#endif
#ifdef USE_BATCHING
	mat3 bm = mat3( batchingMatrix );
	transformedNormal /= vec3( dot( bm[ 0 ], bm[ 0 ] ), dot( bm[ 1 ], bm[ 1 ] ), dot( bm[ 2 ], bm[ 2 ] ) );
	transformedNormal = bm * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = bm * transformedTangent;
	#endif
#endif
#ifdef USE_INSTANCING
	mat3 im = mat3( instanceMatrix );
	transformedNormal /= vec3( dot( im[ 0 ], im[ 0 ] ), dot( im[ 1 ], im[ 1 ] ), dot( im[ 2 ], im[ 2 ] ) );
	transformedNormal = im * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = im * transformedTangent;
	#endif
#endif
transformedNormal = normalMatrix * transformedNormal;
#ifdef FLIP_SIDED
	transformedNormal = - transformedNormal;
#endif
#ifdef USE_TANGENT
	transformedTangent = ( modelViewMatrix * vec4( transformedTangent, 0.0 ) ).xyz;
#endif`,ny=`#ifdef USE_DISPLACEMENTMAP
	uniform sampler2D displacementMap;
	uniform float displacementScale;
	uniform float displacementBias;
#endif`,iy=`#ifdef USE_DISPLACEMENTMAP
	transformed += normalize( objectNormal ) * ( texture2D( displacementMap, vDisplacementMapUv ).x * displacementScale + displacementBias );
#endif`,sy=`#ifdef USE_EMISSIVEMAP
	vec4 emissiveColor = texture2D( emissiveMap, vEmissiveMapUv );
	#ifdef DECODE_VIDEO_TEXTURE_EMISSIVE
		emissiveColor = sRGBTransferEOTF( emissiveColor );
	#endif
	totalEmissiveRadiance *= emissiveColor.rgb;
#endif`,ry=`#ifdef USE_EMISSIVEMAP
	uniform sampler2D emissiveMap;
#endif`,oy="gl_FragColor = linearToOutputTexel( gl_FragColor );",ay=`vec4 LinearTransferOETF( in vec4 value ) {
	return value;
}
vec4 sRGBTransferEOTF( in vec4 value ) {
	return vec4( mix( pow( value.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), value.rgb * 0.0773993808, vec3( lessThanEqual( value.rgb, vec3( 0.04045 ) ) ) ), value.a );
}
vec4 sRGBTransferOETF( in vec4 value ) {
	return vec4( mix( pow( value.rgb, vec3( 0.41666 ) ) * 1.055 - vec3( 0.055 ), value.rgb * 12.92, vec3( lessThanEqual( value.rgb, vec3( 0.0031308 ) ) ) ), value.a );
}`,ly=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vec3 cameraToFrag;
		if ( isOrthographic ) {
			cameraToFrag = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToFrag = normalize( vWorldPosition - cameraPosition );
		}
		vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vec3 reflectVec = reflect( cameraToFrag, worldNormal );
		#else
			vec3 reflectVec = refract( cameraToFrag, worldNormal, refractionRatio );
		#endif
	#else
		vec3 reflectVec = vReflect;
	#endif
	#ifdef ENVMAP_TYPE_CUBE
		vec4 envColor = textureCube( envMap, envMapRotation * reflectVec );
		#ifdef ENVMAP_BLENDING_MULTIPLY
			outgoingLight = mix( outgoingLight, outgoingLight * envColor.xyz, specularStrength * reflectivity );
		#elif defined( ENVMAP_BLENDING_MIX )
			outgoingLight = mix( outgoingLight, envColor.xyz, specularStrength * reflectivity );
		#elif defined( ENVMAP_BLENDING_ADD )
			outgoingLight += envColor.xyz * specularStrength * reflectivity;
		#endif
	#endif
#endif`,cy=`#ifdef USE_ENVMAP
	uniform float envMapIntensity;
	uniform mat3 envMapRotation;
	uniform samplerCube envMap;
	#ifdef ENVMAP_TYPE_PMREM
		float roughnessToMip( const in float roughness ) {
			float r = clamp( roughness, 0.0, 1.0 );
			return ENVMAP_MAX_LOD * r * ( 2.0 - r );
		}
	#endif
#endif`,uy=`#ifdef USE_ENVMAP
	uniform float reflectivity;
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		varying vec3 vWorldPosition;
		uniform float refractionRatio;
	#else
		varying vec3 vReflect;
	#endif
#endif`,hy=`#ifdef USE_ENVMAP
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		
		varying vec3 vWorldPosition;
	#else
		varying vec3 vReflect;
		uniform float refractionRatio;
	#endif
#endif`,fy=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vWorldPosition = worldPosition.xyz;
	#else
		vec3 cameraToVertex;
		if ( isOrthographic ) {
			cameraToVertex = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToVertex = normalize( worldPosition.xyz - cameraPosition );
		}
		vec3 worldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vReflect = reflect( cameraToVertex, worldNormal );
		#else
			vReflect = refract( cameraToVertex, worldNormal, refractionRatio );
		#endif
	#endif
#endif`,dy=`#ifdef USE_FOG
	vFogDepth = - mvPosition.z;
#endif`,py=`#ifdef USE_FOG
	varying float vFogDepth;
#endif`,my=`#ifdef USE_FOG
	#ifdef FOG_EXP2
		float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );
	#else
		float fogFactor = smoothstep( fogNear, fogFar, vFogDepth );
	#endif
	gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );
#endif`,gy=`#ifdef USE_FOG
	uniform vec3 fogColor;
	varying float vFogDepth;
	#ifdef FOG_EXP2
		uniform float fogDensity;
	#else
		uniform float fogNear;
		uniform float fogFar;
	#endif
#endif`,xy=`#ifdef USE_GRADIENTMAP
	uniform sampler2D gradientMap;
#endif
vec3 getGradientIrradiance( vec3 normal, vec3 lightDirection ) {
	float dotNL = dot( normal, lightDirection );
	vec2 coord = vec2( dotNL * 0.5 + 0.5, 0.0 );
	#ifdef USE_GRADIENTMAP
		return vec3( textureLod( gradientMap, coord, 0.0 ).r );
	#else
		vec2 fw = fwidth( coord ) * 0.5;
		return mix( vec3( 0.7 ), vec3( 1.0 ), smoothstep( 0.7 - fw.x, 0.7 + fw.x, coord.x ) );
	#endif
}`,vy=`#ifdef USE_LIGHTMAP
	uniform sampler2D lightMap;
	uniform float lightMapIntensity;
#endif`,yy=`LambertMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularStrength = specularStrength;`,_y=`varying vec3 vViewPosition;
struct LambertMaterial {
	vec3 diffuseColor;
	float specularStrength;
};
void RE_Direct_Lambert( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Lambert( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Lambert
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Lambert`,Sy=`uniform bool receiveShadow;
uniform vec3 ambientLightColor;
vec3 getAmbientLightIrradiance( const in vec3 ambientLightColor ) {
	vec3 irradiance = ambientLightColor;
	return irradiance;
}
float getDistanceAttenuation( const in float lightDistance, const in float cutoffDistance, const in float decayExponent ) {
	float distanceFalloff = 1.0 / max( pow( lightDistance, decayExponent ), 0.01 );
	if ( cutoffDistance > 0.0 ) {
		distanceFalloff *= pow2( saturate( 1.0 - pow4( lightDistance / cutoffDistance ) ) );
	}
	return distanceFalloff;
}
float getSpotAttenuation( const in float coneCosine, const in float penumbraCosine, const in float angleCosine ) {
	return smoothstep( coneCosine, penumbraCosine, angleCosine );
}
#if NUM_SUN_LIGHTS > 0
	struct SunLight {
		vec3 direction;
		vec3 color;
	};
	uniform SunLight sunLights[ NUM_SUN_LIGHTS ];
	void getSunLightInfo( const in SunLight sunLight, out IncidentLight light ) {
		light.color = sunLight.color;
		light.direction = sunLight.direction;
		light.visible = true;
	}
#endif
#if NUM_DIR_LIGHTS > 0
	struct DirectionalLight {
		vec3 direction;
		vec3 color;
	};
	uniform DirectionalLight directionalLights[ NUM_DIR_LIGHTS ];
	void getDirectionalLightInfo( const in DirectionalLight directionalLight, out IncidentLight light ) {
		light.color = directionalLight.color;
		light.direction = directionalLight.direction;
		light.visible = true;
	}
#endif
#if NUM_POINT_LIGHTS > 0
	struct PointLight {
		vec3 position;
		vec3 color;
		float distance;
		float decay;
	};
	uniform PointLight pointLights[ NUM_POINT_LIGHTS ];
	void getPointLightInfo( const in PointLight pointLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = pointLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float lightDistance = length( lVector );
		light.color = pointLight.color;
		light.color *= getDistanceAttenuation( lightDistance, pointLight.distance, pointLight.decay );
		light.visible = ( light.color != vec3( 0.0 ) );
	}
#endif
#if NUM_SPOT_LIGHTS > 0
	struct SpotLight {
		vec3 position;
		vec3 direction;
		vec3 color;
		float distance;
		float decay;
		float coneCos;
		float penumbraCos;
	};
	uniform SpotLight spotLights[ NUM_SPOT_LIGHTS ];
	void getSpotLightInfo( const in SpotLight spotLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = spotLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float angleCos = dot( light.direction, spotLight.direction );
		float spotAttenuation = getSpotAttenuation( spotLight.coneCos, spotLight.penumbraCos, angleCos );
		if ( spotAttenuation > 0.0 ) {
			float lightDistance = length( lVector );
			light.color = spotLight.color * spotAttenuation;
			light.color *= getDistanceAttenuation( lightDistance, spotLight.distance, spotLight.decay );
			light.visible = ( light.color != vec3( 0.0 ) );
		} else {
			light.color = vec3( 0.0 );
			light.visible = false;
		}
	}
#endif
#if NUM_RECT_AREA_LIGHTS > 0
	struct RectAreaLight {
		vec3 color;
		vec3 position;
		vec3 halfWidth;
		vec3 halfHeight;
	};
	uniform sampler2D ltc_1;	uniform sampler2D ltc_2;
	uniform RectAreaLight rectAreaLights[ NUM_RECT_AREA_LIGHTS ];
#endif
#if NUM_HEMI_LIGHTS > 0
	struct HemisphereLight {
		vec3 direction;
		vec3 skyColor;
		vec3 groundColor;
	};
	uniform HemisphereLight hemisphereLights[ NUM_HEMI_LIGHTS ];
	vec3 getHemisphereLightIrradiance( const in HemisphereLight hemiLight, const in vec3 normal ) {
		float dotNL = dot( normal, hemiLight.direction );
		float hemiDiffuseWeight = 0.5 * dotNL + 0.5;
		vec3 irradiance = mix( hemiLight.groundColor, hemiLight.skyColor, hemiDiffuseWeight );
		return irradiance;
	}
	vec3 getHemisphereLightRadiance( const in HemisphereLight hemiLight, const in vec3 radianceVec, const in float roughness ) {
		float alpha = pow2( roughness );
		float t = 2.0 * alpha / ( 1.0 + alpha );
		float dotRL = dot( radianceVec, hemiLight.direction );
		float pixelHalfWidth = 0.5 * length( vec2( dFdx( dotRL ), dFdy( dotRL ) ) );
		float lobeWidth2 = pow2( t ) * ( 1.0 - pow2( dotRL ) );
		float upper = sqrt( pow2( dotRL + pixelHalfWidth ) + lobeWidth2 );
		float lower = sqrt( pow2( dotRL - pixelHalfWidth ) + lobeWidth2 );
		float hemiSpecularWeight = saturate( dotRL / max( upper + lower, 2e-4 ) + 0.5 );
		return mix( hemiLight.groundColor, hemiLight.skyColor, hemiSpecularWeight ) * RECIPROCAL_PI;
	}
#endif
vec3 getIndirectLightRadiance( const in vec3 lookupVec, const in vec3 lookupNormal, const in float roughness ) {
	vec3 radiance = getAmbientLightIrradiance( ambientLightColor ) * RECIPROCAL_PI;
	#if ( NUM_HEMI_LIGHTS > 0 )
		vec3 radianceVec = normalize( mix( lookupVec, lookupNormal, pow4( roughness ) ) );
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			radiance += getHemisphereLightRadiance( hemisphereLights[ i ], radianceVec, roughness );
		}
		#pragma unroll_loop_end
	#endif
	return radiance;
}
#include <lightprobes_pars_fragment>`,My=`#ifdef USE_ANISOTROPY
	vec3 getAnisotropyBentNormal( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
		vec3 bentNormal = cross( bitangent, viewDir );
		bentNormal = normalize( cross( bentNormal, bitangent ) );
		return normalize( mix( bentNormal, normal, pow2( pow2( 1.0 - anisotropy * ( 1.0 - roughness ) ) ) ) );
	}
#endif
#ifdef USE_ENVMAP
	vec3 getIBLIrradiance( const in vec3 normal ) {
		#ifdef ENVMAP_TYPE_PMREM
			vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
			vec4 envMapColor = textureLod( envMap, envMapRotation * worldNormal, ENVMAP_MAX_LOD );
			return PI * envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	vec3 getIBLRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
		#ifdef ENVMAP_TYPE_PMREM
			vec3 reflectVec = reflect( - viewDir, normal );
			reflectVec = normalize( mix( reflectVec, normal, pow4( roughness ) ) );
			reflectVec = transformDirectionByInverseViewMatrix( reflectVec, viewMatrix );
			vec4 envMapColor = textureLod( envMap, envMapRotation * reflectVec, roughnessToMip( roughness ) );
			return envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	#ifdef USE_RETROREFLECTION
		vec3 getIBLRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
			#ifdef ENVMAP_TYPE_PMREM
				vec3 retroVec = normalize( mix( viewDir, normal, pow4( roughness ) ) );
				retroVec = transformDirectionByInverseViewMatrix( retroVec, viewMatrix );
				vec4 envMapColor = textureLod( envMap, envMapRotation * retroVec, roughnessToMip( roughness ) );
				return envMapColor.rgb * envMapIntensity;
			#else
				return vec3( 0.0 );
			#endif
		}
	#endif
	#ifdef USE_ANISOTROPY
		vec3 getIBLAnisotropyRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
			#ifdef ENVMAP_TYPE_PMREM
				return getIBLRadiance( viewDir, getAnisotropyBentNormal( viewDir, normal, roughness, bitangent, anisotropy ), roughness );
			#else
				return vec3( 0.0 );
			#endif
		}
		#ifdef USE_RETROREFLECTION
			vec3 getIBLAnisotropyRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
				#ifdef ENVMAP_TYPE_PMREM
					return getIBLRetroRadiance( viewDir, getAnisotropyBentNormal( viewDir, normal, roughness, bitangent, anisotropy ), roughness );
				#else
					return vec3( 0.0 );
				#endif
			}
		#endif
	#endif
#endif`,by=`ToonMaterial material;
material.diffuseColor = diffuseColor.rgb;`,wy=`varying vec3 vViewPosition;
struct ToonMaterial {
	vec3 diffuseColor;
};
void RE_Direct_Toon( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 irradiance = getGradientIrradiance( geometryNormal, directLight.direction ) * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Toon( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Toon
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Toon`,Ty=`BlinnPhongMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularColor = specular;
material.specularShininess = shininess;
material.specularStrength = specularStrength;`,Ey=`varying vec3 vViewPosition;
struct BlinnPhongMaterial {
	vec3 diffuseColor;
	vec3 specularColor;
	float specularShininess;
	float specularStrength;
};
void RE_Direct_BlinnPhong( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
	reflectedLight.directSpecular += irradiance * BRDF_BlinnPhong( directLight.direction, geometryViewDir, geometryNormal, material.specularColor, material.specularShininess ) * material.specularStrength;
}
void RE_IndirectDiffuse_BlinnPhong( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_BlinnPhong
#define RE_IndirectDiffuse		RE_IndirectDiffuse_BlinnPhong`,Ay=`PhysicalMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.diffuseContribution = diffuseColor.rgb * ( 1.0 - metalnessFactor );
material.metalness = metalnessFactor;
vec3 dxy = max( abs( dFdx( nonPerturbedNormal ) ), abs( dFdy( nonPerturbedNormal ) ) );
float geometryRoughness = max( max( dxy.x, dxy.y ), dxy.z );
material.roughness = max( roughnessFactor, 0.045 );
material.roughness += geometryRoughness;
material.roughness = min( material.roughness, 1.0 );
#ifdef USE_DIFFUSE_ROUGHNESS
	float diffuseRoughnessFactor = diffuseRoughness;
	#ifdef USE_DIFFUSE_ROUGHNESSMAP
		diffuseRoughnessFactor *= texture2D( diffuseRoughnessMap, vDiffuseRoughnessMapUv ).r;
	#endif
	material.diffuseRoughness = saturate( diffuseRoughnessFactor );
#endif
#ifdef IOR
	material.ior = ior;
	#ifdef USE_SPECULAR
		float specularIntensityFactor = specularIntensity;
		vec3 specularColorFactor = specularColor;
		#ifdef USE_SPECULAR_COLORMAP
			specularColorFactor *= texture2D( specularColorMap, vSpecularColorMapUv ).rgb;
		#endif
		#ifdef USE_SPECULAR_INTENSITYMAP
			specularIntensityFactor *= texture2D( specularIntensityMap, vSpecularIntensityMapUv ).a;
		#endif
		material.specularF90 = mix( specularIntensityFactor, 1.0, metalnessFactor );
	#else
		float specularIntensityFactor = 1.0;
		vec3 specularColorFactor = vec3( 1.0 );
		material.specularF90 = 1.0;
	#endif
	material.specularColor = min( pow2( ( material.ior - 1.0 ) / ( material.ior + 1.0 ) ) * specularColorFactor, vec3( 1.0 ) ) * specularIntensityFactor;
	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );
#else
	material.specularColor = vec3( 0.04 );
	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );
	material.specularF90 = 1.0;
#endif
#ifdef USE_CLEARCOAT
	material.clearcoat = clearcoat;
	material.clearcoatRoughness = clearcoatRoughness;
	material.clearcoatF0 = vec3( 0.04 );
	material.clearcoatF90 = 1.0;
	#ifdef USE_CLEARCOATMAP
		material.clearcoat *= texture2D( clearcoatMap, vClearcoatMapUv ).x;
	#endif
	#ifdef USE_CLEARCOAT_ROUGHNESSMAP
		material.clearcoatRoughness *= texture2D( clearcoatRoughnessMap, vClearcoatRoughnessMapUv ).y;
	#endif
	material.clearcoat = saturate( material.clearcoat );	material.clearcoatRoughness = max( material.clearcoatRoughness, 0.045 );
	material.clearcoatRoughness += geometryRoughness;
	material.clearcoatRoughness = min( material.clearcoatRoughness, 1.0 );
#endif
#ifdef USE_DISPERSION
	material.dispersion = dispersion;
#endif
#ifdef USE_RETROREFLECTION
	material.retroreflectivity = retroreflectivity;
#endif
#ifdef USE_IRIDESCENCE
	material.iridescence = iridescence;
	material.iridescenceIOR = iridescenceIOR;
	#ifdef USE_IRIDESCENCEMAP
		material.iridescence *= texture2D( iridescenceMap, vIridescenceMapUv ).r;
	#endif
	#ifdef USE_IRIDESCENCE_THICKNESSMAP
		material.iridescenceThickness = (iridescenceThicknessMaximum - iridescenceThicknessMinimum) * texture2D( iridescenceThicknessMap, vIridescenceThicknessMapUv ).g + iridescenceThicknessMinimum;
	#else
		material.iridescenceThickness = iridescenceThicknessMaximum;
	#endif
#endif
#ifdef USE_SHEEN
	material.sheenColor = sheenColor;
	#ifdef USE_SHEEN_COLORMAP
		material.sheenColor *= texture2D( sheenColorMap, vSheenColorMapUv ).rgb;
	#endif
	material.sheenRoughness = clamp( sheenRoughness, 0.0001, 1.0 );
	#ifdef USE_SHEEN_ROUGHNESSMAP
		material.sheenRoughness *= texture2D( sheenRoughnessMap, vSheenRoughnessMapUv ).a;
	#endif
#endif
#ifdef USE_ANISOTROPY
	#ifdef USE_ANISOTROPYMAP
		mat2 anisotropyMat = mat2( anisotropyVector.x, anisotropyVector.y, - anisotropyVector.y, anisotropyVector.x );
		vec3 anisotropyPolar = texture2D( anisotropyMap, vAnisotropyMapUv ).rgb;
		vec2 anisotropyV = anisotropyMat * normalize( 2.0 * anisotropyPolar.rg - vec2( 1.0 ) ) * anisotropyPolar.b;
	#else
		vec2 anisotropyV = anisotropyVector;
	#endif
	material.anisotropy = length( anisotropyV );
	if( material.anisotropy == 0.0 ) {
		anisotropyV = vec2( 1.0, 0.0 );
	} else {
		anisotropyV /= material.anisotropy;
		material.anisotropy = saturate( material.anisotropy );
	}
	material.alphaT = mix( pow2( material.roughness ), 1.0, pow2( material.anisotropy ) );
	material.anisotropyT = tbn[ 0 ] * anisotropyV.x + tbn[ 1 ] * anisotropyV.y;
	material.anisotropyB = tbn[ 1 ] * anisotropyV.x - tbn[ 0 ] * anisotropyV.y;
#endif`,Ry=`uniform sampler2D dfgLUT;
struct PhysicalMaterial {
	vec3 diffuseColor;
	vec3 diffuseContribution;
	vec3 specularColor;
	vec3 specularColorBlended;
	float roughness;
	float metalness;
	float specularF90;
	float dispersion;
	vec2 dfg;
	vec3 multiScatteringCompensation;
	#ifdef USE_DIFFUSE_ROUGHNESS
		float diffuseRoughness;
	#endif
	#ifdef USE_RETROREFLECTION
		float retroreflectivity;
	#endif
	#ifdef USE_CLEARCOAT
		float clearcoat;
		float clearcoatRoughness;
		vec3 clearcoatF0;
		float clearcoatF90;
	#endif
	#ifdef USE_IRIDESCENCE
		float iridescence;
		float iridescenceIOR;
		float iridescenceThickness;
		vec3 iridescenceFresnel;
		vec3 iridescenceF0Dielectric;
		vec3 iridescenceF0Metallic;
	#endif
	#ifdef USE_SHEEN
		vec3 sheenColor;
		float sheenRoughness;
	#endif
	#ifdef IOR
		float ior;
	#endif
	#ifdef USE_TRANSMISSION
		float transmission;
		float transmissionAlpha;
		float thickness;
		float attenuationDistance;
		vec3 attenuationColor;
	#endif
	#ifdef USE_ANISOTROPY
		float anisotropy;
		float alphaT;
		vec3 anisotropyT;
		vec3 anisotropyB;
	#endif
};
vec3 clearcoatSpecularDirect = vec3( 0.0 );
vec3 clearcoatSpecularIndirect = vec3( 0.0 );
vec3 sheenSpecularDirect = vec3( 0.0 );
vec3 sheenSpecularIndirect = vec3(0.0 );
vec3 Schlick_to_F0( const in vec3 f, const in float f90, const in float dotVH ) {
    float x = clamp( 1.0 - dotVH, 0.0, 1.0 );
    float x2 = x * x;
    float x5 = clamp( x * x2 * x2, 0.0, 0.9999 );
    return ( f - vec3( f90 ) * x5 ) / ( 1.0 - x5 );
}
#ifdef USE_DIFFUSE_ROUGHNESS
	const float EON_EPSILON = 1e-7;
	float FON_DirectionalAlbedo( const in float mu, const in float roughness, const in float A ) {
		float muComp = 1.0 - mu;
		float gOverPi = muComp * ( 0.0571085289 + muComp * ( 0.491881867 + muComp * ( - 0.332181442 + muComp * 0.0714429953 ) ) );
		return A * ( 1.0 + roughness * gOverPi );
	}
	vec3 BRDF_EON( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 diffuseColor, const in float roughness ) {
		vec3 rho = saturate( diffuseColor );
		if ( roughness <= EON_EPSILON ) return BRDF_Lambert( rho );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float s = dot( lightDir, viewDir ) - dotNL * dotNV;
		float sOverT = ( s > 0.0 ) ? s / max( max( dotNL, dotNV ), EON_EPSILON ) : s;
		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );
		vec3 singleScatter = rho * RECIPROCAL_PI * A * ( 1.0 + roughness * sOverT );
		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );
		float albedoV = FON_DirectionalAlbedo( dotNV, roughness, A );
		float albedoL = FON_DirectionalAlbedo( dotNL, roughness, A );
		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );
		vec3 multiScatter = rhoMultiScatter * RECIPROCAL_PI
			* max( EON_EPSILON, 1.0 - albedoV )
			* max( EON_EPSILON, 1.0 - albedoL )
			/ max( EON_EPSILON, 1.0 - averageAlbedo );
		return singleScatter + multiScatter;
	}
	vec3 EON_DirectionalAlbedo( const in vec3 diffuseColor, const in float roughness, const in float dotNV ) {
		vec3 rho = saturate( diffuseColor );
		if ( roughness <= EON_EPSILON ) return rho;
		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );
		float directionalAlbedo = FON_DirectionalAlbedo( dotNV, roughness, A );
		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );
		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );
		return rho * directionalAlbedo + rhoMultiScatter * ( 1.0 - directionalAlbedo );
	}
#endif
float V_GGX_SmithCorrelated( const in float alpha, const in float dotNL, const in float dotNV ) {
	float a2 = pow2( alpha );
	float gv = dotNL * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNV ) );
	float gl = dotNV * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNL ) );
	return 0.5 / max( gv + gl, EPSILON );
}
float D_GGX( const in float alpha, const in float dotNH ) {
	float a2 = pow2( alpha );
	float denom = pow2( dotNH ) * ( a2 - 1.0 ) + 1.0;
	return RECIPROCAL_PI * a2 / pow2( denom );
}
#ifdef USE_ANISOTROPY
	float V_GGX_SmithCorrelated_Anisotropic( const in float alphaT, const in float alphaB, const in float dotTV, const in float dotBV, const in float dotTL, const in float dotBL, const in float dotNV, const in float dotNL ) {
		float gv = dotNL * length( vec3( alphaT * dotTV, alphaB * dotBV, dotNV ) );
		float gl = dotNV * length( vec3( alphaT * dotTL, alphaB * dotBL, dotNL ) );
		return 0.5 / max( gv + gl, EPSILON );
	}
	float D_GGX_Anisotropic( const in float alphaT, const in float alphaB, const in float dotNH, const in float dotTH, const in float dotBH ) {
		float a2 = alphaT * alphaB;
		highp vec3 v = vec3( alphaB * dotTH, alphaT * dotBH, a2 * dotNH );
		highp float v2 = dot( v, v );
		float w2 = a2 / v2;
		return RECIPROCAL_PI * a2 * pow2 ( w2 );
	}
#endif
#ifdef USE_CLEARCOAT
	vec3 BRDF_GGX_Clearcoat( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material) {
		vec3 f0 = material.clearcoatF0;
		float f90 = material.clearcoatF90;
		float roughness = max( material.clearcoatRoughness, 0.045 );
		float alpha = pow2( roughness );
		vec3 halfDir = normalize( lightDir + viewDir );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float dotNH = saturate( dot( normal, halfDir ) );
		float dotVH = saturate( dot( viewDir, halfDir ) );
		vec3 F = F_Schlick( f0, f90, dotVH );
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
		return F * ( V * D );
	}
#endif
vec3 BRDF_GGX( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material ) {
	vec3 f0 = material.specularColorBlended;
	float f90 = material.specularF90;
	float roughness = max( material.roughness, 0.045 );
	float alpha = pow2( roughness );
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( f0, f90, dotVH );
	#ifdef USE_IRIDESCENCE
		F = mix( F, material.iridescenceFresnel, material.iridescence );
	#endif
	#ifdef USE_ANISOTROPY
		float dotTL = dot( material.anisotropyT, lightDir );
		float dotTV = dot( material.anisotropyT, viewDir );
		float dotTH = dot( material.anisotropyT, halfDir );
		float dotBL = dot( material.anisotropyB, lightDir );
		float dotBV = dot( material.anisotropyB, viewDir );
		float dotBH = dot( material.anisotropyB, halfDir );
		float alphaT = max( material.alphaT, alpha );
		float V = V_GGX_SmithCorrelated_Anisotropic( alphaT, alpha, dotTV, dotBV, dotTL, dotBL, dotNV, dotNL );
		float D = D_GGX_Anisotropic( alphaT, alpha, dotNH, dotTH, dotBH );
	#else
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
	#endif
	return F * ( V * D );
}
vec2 LTC_Uv( const in vec3 N, const in vec3 V, const in float roughness ) {
	const float LUT_SIZE = 64.0;
	const float LUT_SCALE = ( LUT_SIZE - 1.0 ) / LUT_SIZE;
	const float LUT_BIAS = 0.5 / LUT_SIZE;
	float dotNV = saturate( dot( N, V ) );
	vec2 uv = vec2( roughness, sqrt( 1.0 - dotNV ) );
	uv = uv * LUT_SCALE + LUT_BIAS;
	return uv;
}
float LTC_ClippedSphereFormFactor( const in vec3 f ) {
	float l = length( f );
	return max( ( l * l + f.z ) / ( l + 1.0 ), 0.0 );
}
vec3 LTC_EdgeVectorFormFactor( const in vec3 v1, const in vec3 v2 ) {
	float x = dot( v1, v2 );
	float y = abs( x );
	float a = 0.8543985 + ( 0.4965155 + 0.0145206 * y ) * y;
	float b = 3.4175940 + ( 4.1616724 + y ) * y;
	float v = a / b;
	float theta_sintheta = ( x > 0.0 ) ? v : 0.5 * inversesqrt( max( 1.0 - x * x, 1e-7 ) ) - v;
	return cross( v1, v2 ) * theta_sintheta;
}
vec3 LTC_Evaluate( const in vec3 N, const in vec3 V, const in vec3 P, const in mat3 mInv, const in vec3 rectCoords[ 4 ] ) {
	vec3 v1 = rectCoords[ 1 ] - rectCoords[ 0 ];
	vec3 v2 = rectCoords[ 3 ] - rectCoords[ 0 ];
	vec3 lightNormal = cross( v1, v2 );
	if( dot( lightNormal, P - rectCoords[ 0 ] ) < 0.0 ) return vec3( 0.0 );
	vec3 T1, T2;
	T1 = normalize( V - N * dot( V, N ) );
	T2 = - cross( N, T1 );
	mat3 mat = mInv * transpose( mat3( T1, T2, N ) );
	vec3 coords[ 4 ];
	coords[ 0 ] = mat * ( rectCoords[ 0 ] - P );
	coords[ 1 ] = mat * ( rectCoords[ 1 ] - P );
	coords[ 2 ] = mat * ( rectCoords[ 2 ] - P );
	coords[ 3 ] = mat * ( rectCoords[ 3 ] - P );
	coords[ 0 ] = normalize( coords[ 0 ] );
	coords[ 1 ] = normalize( coords[ 1 ] );
	coords[ 2 ] = normalize( coords[ 2 ] );
	coords[ 3 ] = normalize( coords[ 3 ] );
	vec3 vectorFormFactor = vec3( 0.0 );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 0 ], coords[ 1 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 1 ], coords[ 2 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 2 ], coords[ 3 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 3 ], coords[ 0 ] );
	float result = LTC_ClippedSphereFormFactor( vectorFormFactor );
	return vec3( result );
}
#if defined( USE_SHEEN )
float D_Charlie( float roughness, float dotNH ) {
	float alpha = pow2( roughness );
	float invAlpha = 1.0 / alpha;
	float cos2h = dotNH * dotNH;
	float sin2h = max( 1.0 - cos2h, 0.0078125 );
	return ( 2.0 + invAlpha ) * pow( sin2h, invAlpha * 0.5 ) / ( 2.0 * PI );
}
float V_Neubelt( float dotNV, float dotNL ) {
	return saturate( 1.0 / ( 4.0 * ( dotNL + dotNV - dotNL * dotNV ) ) );
}
vec3 BRDF_Sheen( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, vec3 sheenColor, const in float sheenRoughness ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float D = D_Charlie( sheenRoughness, dotNH );
	float V = V_Neubelt( dotNV, dotNL );
	return sheenColor * ( D * V );
}
#endif
float IBLSheenBRDF( const in vec3 normal, const in vec3 viewDir, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	float r2 = roughness * roughness;
	float rInv = 1.0 / ( roughness + 0.1 );
	float a = -1.9362 + 1.0678 * roughness + 0.4573 * r2 - 0.8469 * rInv;
	float b = -0.6014 + 0.5538 * roughness - 0.4670 * r2 - 0.1255 * rInv;
	float DG = exp( a * dotNV + b );
	return saturate( DG );
}
vec3 EnvironmentBRDF( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	vec2 fab = textureLod( dfgLUT, vec2( roughness, dotNV ), 0.0 ).rg;
	return specularColor * fab.x + specularF90 * fab.y;
}
#ifdef USE_IRIDESCENCE
void computeMultiscatteringIridescence( const in vec2 fab, const in vec3 specularColor, const in float specularF90, const in float iridescence, const in vec3 iridescenceF0, inout vec3 singleScatter, inout vec3 multiScatter ) {
#else
void computeMultiscattering( const in vec2 fab, const in vec3 specularColor, const in float specularF90, inout vec3 singleScatter, inout vec3 multiScatter ) {
#endif
	#ifdef USE_IRIDESCENCE
		vec3 Fr = mix( specularColor, iridescenceF0, iridescence );
	#else
		vec3 Fr = specularColor;
	#endif
	vec3 FssEss = Fr * fab.x + specularF90 * fab.y;
	float Ess = fab.x + fab.y;
	float Ems = 1.0 - Ess;
	vec3 Favg = Fr + ( 1.0 - Fr ) * 0.047619;	vec3 Fms = FssEss * Favg / ( 1.0 - Ems * Favg );
	singleScatter += FssEss;
	multiScatter += Fms * Ems;
}
#if NUM_RECT_AREA_LIGHTS > 0
	void RE_Direct_RectArea_Physical( const in RectAreaLight rectAreaLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
		vec3 normal = geometryNormal;
		vec3 viewDir = geometryViewDir;
		vec3 position = geometryPosition;
		vec3 lightPos = rectAreaLight.position;
		vec3 halfWidth = rectAreaLight.halfWidth;
		vec3 halfHeight = rectAreaLight.halfHeight;
		vec3 lightColor = rectAreaLight.color;
		float roughness = material.roughness;
		vec3 rectCoords[ 4 ];
		rectCoords[ 0 ] = lightPos + halfWidth - halfHeight;		rectCoords[ 1 ] = lightPos - halfWidth - halfHeight;
		rectCoords[ 2 ] = lightPos - halfWidth + halfHeight;
		rectCoords[ 3 ] = lightPos + halfWidth + halfHeight;
		vec2 uv = LTC_Uv( normal, viewDir, roughness );
		vec4 t1 = textureLod( ltc_1, uv, 0.0 );
		vec4 t2 = textureLod( ltc_2, uv, 0.0 );
		mat3 mInv = mat3(
			vec3( t1.x, 0, t1.y ),
			vec3(    0, 1,    0 ),
			vec3( t1.z, 0, t1.w )
		);
		vec3 fresnel = ( material.specularColorBlended * t2.x + ( material.specularF90 - material.specularColorBlended ) * t2.y );
		reflectedLight.directSpecular += lightColor * fresnel * LTC_Evaluate( normal, viewDir, position, mInv, rectCoords );
		reflectedLight.directDiffuse += lightColor * material.diffuseContribution * LTC_Evaluate( normal, viewDir, position, mat3( 1.0 ), rectCoords );
		#ifdef USE_CLEARCOAT
			vec3 Ncc = geometryClearcoatNormal;
			vec2 uvClearcoat = LTC_Uv( Ncc, viewDir, material.clearcoatRoughness );
			vec4 t1Clearcoat = textureLod( ltc_1, uvClearcoat, 0.0 );
			vec4 t2Clearcoat = textureLod( ltc_2, uvClearcoat, 0.0 );
			mat3 mInvClearcoat = mat3(
				vec3( t1Clearcoat.x, 0, t1Clearcoat.y ),
				vec3(             0, 1,             0 ),
				vec3( t1Clearcoat.z, 0, t1Clearcoat.w )
			);
			vec3 fresnelClearcoat = material.clearcoatF0 * t2Clearcoat.x + ( material.clearcoatF90 - material.clearcoatF0 ) * t2Clearcoat.y;
			clearcoatSpecularDirect += lightColor * fresnelClearcoat * LTC_Evaluate( Ncc, viewDir, position, mInvClearcoat, rectCoords );
		#endif
	}
#endif
void RE_Direct_Physical( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	#ifdef USE_CLEARCOAT
		float dotNLcc = saturate( dot( geometryClearcoatNormal, directLight.direction ) );
		vec3 ccIrradiance = dotNLcc * directLight.color;
		clearcoatSpecularDirect += ccIrradiance * BRDF_GGX_Clearcoat( directLight.direction, geometryViewDir, geometryClearcoatNormal, material );
	#endif
	#ifdef USE_SHEEN
 
 		sheenSpecularDirect += irradiance * BRDF_Sheen( directLight.direction, geometryViewDir, geometryNormal, material.sheenColor, material.sheenRoughness );
 
 		float sheenAlbedoV = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
 		float sheenAlbedoL = IBLSheenBRDF( geometryNormal, directLight.direction, material.sheenRoughness );
 
 		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * max( sheenAlbedoV, sheenAlbedoL );
 
 		irradiance *= sheenEnergyComp;
 
 	#endif
	vec3 specularBRDF = BRDF_GGX( directLight.direction, geometryViewDir, geometryNormal, material );
	#ifdef USE_RETROREFLECTION
		vec3 retroViewDir = reflect( - geometryViewDir, geometryNormal );
		vec3 retroSpecularBRDF = BRDF_GGX( directLight.direction, retroViewDir, geometryNormal, material );
		specularBRDF = mix( specularBRDF, retroSpecularBRDF, saturate( material.retroreflectivity ) );
	#endif
	reflectedLight.directSpecular += irradiance * specularBRDF * material.multiScatteringCompensation;
	vec3 halfDir = normalize( directLight.direction + geometryViewDir );
	float dotVH = saturate( dot( geometryViewDir, halfDir ) );
	vec3 F = F_Schlick( material.specularColor, material.specularF90, dotVH );
	#ifdef USE_RETROREFLECTION
		vec3 retroHalfDir = normalize( directLight.direction + retroViewDir );
		float dotRetroVH = saturate( dot( retroViewDir, retroHalfDir ) );
		vec3 retroF = F_Schlick( material.specularColor, material.specularF90, dotRetroVH );
		F = mix( F, retroF, saturate( material.retroreflectivity ) );
	#endif
	#ifdef USE_DIFFUSE_ROUGHNESS
		vec3 diffuseBRDF = BRDF_EON( directLight.direction, geometryViewDir, geometryNormal, material.diffuseColor, material.diffuseRoughness ) * ( 1.0 - material.metalness );
	#else
		vec3 diffuseBRDF = BRDF_Lambert( material.diffuseContribution );
	#endif
	reflectedLight.directDiffuse += irradiance * diffuseBRDF * ( 1.0 - F );
}
void RE_IndirectDiffuse_Physical( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 singleScattering = vec3( 0.0 );
	vec3 multiScattering = vec3( 0.0 );
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScattering, multiScattering );
	#else
		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScattering, multiScattering );
	#endif
	#ifdef USE_DIFFUSE_ROUGHNESS
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		vec3 diffuseAlbedo = EON_DirectionalAlbedo( material.diffuseColor, material.diffuseRoughness, dotNV ) * ( 1.0 - material.metalness );
		vec3 diffuse = irradiance * RECIPROCAL_PI * diffuseAlbedo * ( 1.0 - singleScattering - multiScattering );
	#else
		vec3 diffuse = irradiance * BRDF_Lambert( material.diffuseContribution ) * ( 1.0 - singleScattering - multiScattering );
	#endif
	#ifdef USE_SHEEN
		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
		sheenSpecularIndirect += irradiance * material.sheenColor * sheenAlbedo * RECIPROCAL_PI;
		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;
		diffuse *= sheenEnergyComp;
	#endif
	reflectedLight.indirectDiffuse += diffuse;
}
void RE_IndirectSpecular_Physical( const in vec3 radiance, const in vec3 clearcoatRadiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight) {
	#ifdef USE_CLEARCOAT
		clearcoatSpecularIndirect += clearcoatRadiance * EnvironmentBRDF( geometryClearcoatNormal, geometryViewDir, material.clearcoatF0, material.clearcoatF90, material.clearcoatRoughness );
	#endif
	vec3 singleScatteringDielectric = vec3( 0.0 );
	vec3 multiScatteringDielectric = vec3( 0.0 );
	vec3 singleScatteringMetallic = vec3( 0.0 );
	vec3 multiScatteringMetallic = vec3( 0.0 );
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScatteringDielectric, multiScatteringDielectric );
		computeMultiscatteringIridescence( material.dfg, material.diffuseColor, material.specularF90, material.iridescence, material.iridescenceF0Metallic, singleScatteringMetallic, multiScatteringMetallic );
	#else
		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScatteringDielectric, multiScatteringDielectric );
		computeMultiscattering( material.dfg, material.diffuseColor, material.specularF90, singleScatteringMetallic, multiScatteringMetallic );
	#endif
	vec3 singleScattering = mix( singleScatteringDielectric, singleScatteringMetallic, material.metalness );
	vec3 multiScattering = mix( multiScatteringDielectric, multiScatteringMetallic, material.metalness );
	vec3 indirectSpecular = radiance * ( singleScattering + multiScattering );
	#ifdef USE_SHEEN
		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;
		indirectSpecular *= sheenEnergyComp;
	#endif
	reflectedLight.indirectSpecular += indirectSpecular;
}
#define RE_Direct				RE_Direct_Physical
#define RE_Direct_RectArea		RE_Direct_RectArea_Physical
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Physical
#define RE_IndirectSpecular		RE_IndirectSpecular_Physical
float computeSpecularOcclusion( const in float dotNV, const in float ambientOcclusion, const in float roughness ) {
	return saturate( pow( dotNV + ambientOcclusion, exp2( - 16.0 * roughness - 1.0 ) ) - 1.0 + ambientOcclusion );
}
vec3 computeMultiBounceOcclusion( const in float visibility, const in vec3 albedo ) {
	vec3 a = 2.0404 * albedo - 0.3324;
	vec3 b = - 4.7951 * albedo + 0.6417;
	vec3 c = 2.7552 * albedo + 0.6903;
	return max( vec3( visibility ), ( ( visibility * a + b ) * visibility + c ) * visibility );
}`,Cy=`
vec3 geometryPosition = - vViewPosition;
vec3 geometryNormal = normal;
vec3 geometryViewDir = ( isOrthographic ) ? vec3( 0, 0, 1 ) : normalize( vViewPosition );
vec3 geometryClearcoatNormal = vec3( 0.0 );
#ifdef USE_CLEARCOAT
	geometryClearcoatNormal = clearcoatNormal;
#endif
#ifdef USE_IRIDESCENCE
	float dotNVi = saturate( dot( normal, geometryViewDir ) );
	if ( material.iridescenceThickness == 0.0 ) {
		material.iridescence = 0.0;
	} else {
		material.iridescence = saturate( material.iridescence );
	}
	if ( material.iridescence > 0.0 ) {
		vec3 iridescenceFresnelDielectric = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.specularColor );
		vec3 iridescenceFresnelMetallic = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.diffuseColor );
		material.iridescenceFresnel = mix( iridescenceFresnelDielectric, iridescenceFresnelMetallic, material.metalness );
		material.iridescenceF0Dielectric = Schlick_to_F0( iridescenceFresnelDielectric, 1.0, dotNVi );
		material.iridescenceF0Metallic = Schlick_to_F0( iridescenceFresnelMetallic, 1.0, dotNVi );
	}
#endif
#ifdef STANDARD
	float dotNVms = saturate( dot( geometryNormal, geometryViewDir ) );
	material.dfg = textureLod( dfgLUT, vec2( material.roughness, dotNVms ), 0.0 ).rg;
	#if ( NUM_SUN_LIGHTS > 0 || NUM_DIR_LIGHTS > 0 || NUM_POINT_LIGHTS > 0 || NUM_SPOT_LIGHTS > 0 )
		float EssMs = material.dfg.x + material.dfg.y;
		material.multiScatteringCompensation = 1.0 + material.specularColorBlended * ( 1.0 / EssMs - 1.0 );
	#endif
#endif
IncidentLight directLight;
#if ( NUM_POINT_LIGHTS > 0 ) && defined( RE_Direct )
	PointLight pointLight;
	#if defined( USE_SHADOWMAP ) && NUM_POINT_LIGHT_SHADOWS > 0
	PointLightShadow pointLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHTS; i ++ ) {
		pointLight = pointLights[ i ];
		getPointLightInfo( pointLight, geometryPosition, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_POINT_LIGHT_SHADOWS ) && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )
		pointLightShadow = pointLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getPointShadow( pointShadowMap[ i ], pointLightShadow.shadowMapSize, pointLightShadow.shadowIntensity, pointLightShadow.shadowBias, pointLightShadow.shadowRadius, vPointShadowCoord[ i ], pointLightShadow.shadowCameraNear, pointLightShadow.shadowCameraFar ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SPOT_LIGHTS > 0 ) && defined( RE_Direct )
	SpotLight spotLight;
	vec4 spotColor;
	vec3 spotLightCoord;
	bool inSpotLightMap;
	#if defined( USE_SHADOWMAP ) && NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHTS; i ++ ) {
		spotLight = spotLights[ i ];
		getSpotLightInfo( spotLight, geometryPosition, directLight );
		#if ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#define SPOT_LIGHT_MAP_INDEX UNROLLED_LOOP_INDEX
		#elif ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		#define SPOT_LIGHT_MAP_INDEX NUM_SPOT_LIGHT_MAPS
		#else
		#define SPOT_LIGHT_MAP_INDEX ( UNROLLED_LOOP_INDEX - NUM_SPOT_LIGHT_SHADOWS + NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#endif
		#if ( SPOT_LIGHT_MAP_INDEX < NUM_SPOT_LIGHT_MAPS )
			spotLightCoord = vSpotLightCoord[ i ].xyz / vSpotLightCoord[ i ].w;
			inSpotLightMap = all( lessThan( abs( spotLightCoord * 2. - 1. ), vec3( 1.0 ) ) );
			spotColor = texture2D( spotLightMap[ SPOT_LIGHT_MAP_INDEX ], spotLightCoord.xy );
			directLight.color = inSpotLightMap ? directLight.color * spotColor.rgb : directLight.color;
		#endif
		#undef SPOT_LIGHT_MAP_INDEX
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		spotLightShadow = spotLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( spotShadowMap[ i ], spotLightShadow.shadowMapSize, spotLightShadow.shadowIntensity, spotLightShadow.shadowBias, spotLightShadow.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SUN_LIGHTS > 0 ) && defined( RE_Direct )
	SunLight sunLight;
	#if defined( USE_SHADOWMAP ) && NUM_SUN_LIGHT_SHADOWS > 0
	SunLightShadow sunLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SUN_LIGHTS; i ++ ) {
		sunLight = sunLights[ i ];
		getSunLightInfo( sunLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SUN_LIGHT_SHADOWS )
		sunLightShadow = sunLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getSunShadow( sunShadowMap[ i ], sunLightShadow, UNROLLED_LOOP_INDEX ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_DIR_LIGHTS > 0 ) && defined( RE_Direct )
	DirectionalLight directionalLight;
	#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHTS; i ++ ) {
		directionalLight = directionalLights[ i ];
		getDirectionalLightInfo( directionalLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_DIR_LIGHT_SHADOWS )
		directionalLightShadow = directionalLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap[ i ], directionalLightShadow.shadowMapSize, directionalLightShadow.shadowIntensity, directionalLightShadow.shadowBias, directionalLightShadow.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_RECT_AREA_LIGHTS > 0 ) && defined( RE_Direct_RectArea )
	RectAreaLight rectAreaLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_RECT_AREA_LIGHTS; i ++ ) {
		rectAreaLight = rectAreaLights[ i ];
		RE_Direct_RectArea( rectAreaLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if defined( RE_IndirectDiffuse )
	vec3 irradiance = getAmbientLightIrradiance( ambientLightColor );
	#if ( NUM_HEMI_LIGHTS > 0 )
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			irradiance += getHemisphereLightIrradiance( hemisphereLights[ i ], geometryNormal );
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_LIGHT_PROBE_GRIDS > 0
		vec3 probeWorldPos = ( ( vec4( geometryPosition, 1.0 ) - viewMatrix[ 3 ] ) * viewMatrix ).xyz;
		vec3 probeWorldNormal = transformNormalByInverseViewMatrix( geometryNormal, viewMatrix );
		int probeGrid = - 1;
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {
			if ( isInsideLightProbeGrid( probeWorldPos, probeWorldNormal, probesMin[ i ], probesMax[ i ], probesResolution[ i ] ) ) probeGrid = UNROLLED_LOOP_INDEX;
		}
		#pragma unroll_loop_end
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {
			if ( probeGrid == UNROLLED_LOOP_INDEX ) irradiance += getLightProbeGridIrradiance( probesSH[ i ], probesMin[ i ], probesMax[ i ], probesResolution[ i ], probeWorldPos, probeWorldNormal ) * probesIntensity[ i ];
		}
		#pragma unroll_loop_end
	#endif
#endif
#if defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		vec3 radianceNormal = getAnisotropyBentNormal( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		vec3 radianceNormal = geometryNormal;
	#endif
	vec3 radiance = getIndirectLightRadiance( reflect( - geometryViewDir, radianceNormal ), radianceNormal, material.roughness );
	#ifdef USE_RETROREFLECTION
		radiance = mix( radiance, getIndirectLightRadiance( geometryViewDir, radianceNormal, material.roughness ), saturate( material.retroreflectivity ) );
	#endif
	vec3 clearcoatRadiance = vec3( 0.0 );
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIndirectLightRadiance( reflect( - geometryViewDir, geometryClearcoatNormal ), geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,Py=`#if defined( RE_IndirectDiffuse )
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;
		irradiance += lightMapIrradiance;
	#endif
	#if defined( USE_ENVMAP ) && defined( ENVMAP_TYPE_PMREM )
		#if defined( STANDARD ) || defined( LAMBERT ) || defined( PHONG )
			irradiance += getIBLIrradiance( geometryNormal );
		#endif
	#endif
#endif
#if defined( USE_ENVMAP ) && defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		vec3 iblRadiance = getIBLAnisotropyRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		vec3 iblRadiance = getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );
	#endif
	#ifdef USE_RETROREFLECTION
		#ifdef USE_ANISOTROPY
			vec3 retroIBLRadiance = getIBLAnisotropyRetroRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
		#else
			vec3 retroIBLRadiance = getIBLRetroRadiance( geometryViewDir, geometryNormal, material.roughness );
		#endif
		iblRadiance = mix( iblRadiance, retroIBLRadiance, saturate( material.retroreflectivity ) );
	#endif
	radiance += iblRadiance;
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIBLRadiance( geometryViewDir, geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,Iy=`#if defined( RE_IndirectDiffuse )
	RE_IndirectDiffuse( irradiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif
#if defined( RE_IndirectSpecular )
	RE_IndirectSpecular( radiance, clearcoatRadiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif`,Ly=`#if NUM_LIGHT_PROBE_GRIDS > 0
uniform highp sampler3D probesSH[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesMin[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesMax[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesResolution[ NUM_LIGHT_PROBE_GRIDS ];
uniform float probesIntensity[ NUM_LIGHT_PROBE_GRIDS ];
bool isInsideLightProbeGrid( vec3 worldPos, vec3 worldNormal, vec3 probesMin, vec3 probesMax, vec3 probesResolution ) {
	vec3 spacing = ( probesMax - probesMin ) / probesResolution;
	vec3 samplePos = worldPos + worldNormal * spacing * 0.5 * step( 1.5, probesResolution );
	vec3 margin = spacing * 0.01;
	return all( greaterThanEqual( samplePos, probesMin - margin ) ) && all( lessThanEqual( samplePos, probesMax + margin ) );
}
vec3 getLightProbeGridIrradiance( highp sampler3D probesSH, vec3 probesMin, vec3 probesMax, vec3 probesResolution, vec3 worldPos, vec3 worldNormal ) {
	vec3 res = probesResolution;
	vec3 gridRange = probesMax - probesMin;
	vec3 probeSpacing = gridRange / res;
	vec3 samplePos = worldPos + worldNormal * probeSpacing * 0.5;
	vec3 uvw = clamp( ( samplePos - probesMin ) / gridRange, 0.5 / res, 1.0 - 0.5 / res );
	float nz          = res.z;
	float paddedSlices = nz + 2.0;
	float atlasDepth  = 7.0 * paddedSlices;
	float uvZBase     = uvw.z * nz + 1.0;
	vec4 s0 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase                       ) / atlasDepth ), 0.0 );
	vec4 s1 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase +       paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s2 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 2.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s3 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 3.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s4 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 4.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s5 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 5.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s6 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 6.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec3 c0 = s0.xyz;
	vec3 c1 = vec3( s0.w, s1.xy );
	vec3 c2 = vec3( s1.zw, s2.x );
	vec3 c3 = s2.yzw;
	vec3 c4 = s3.xyz;
	vec3 c5 = vec3( s3.w, s4.xy );
	vec3 c6 = vec3( s4.zw, s5.x );
	vec3 c7 = s5.yzw;
	vec3 c8 = s6.xyz;
	float x = worldNormal.x, y = worldNormal.y, z = worldNormal.z;
	vec3 result = c0 * 0.886227;
	result += c1 * 2.0 * 0.511664 * y;
	result += c2 * 2.0 * 0.511664 * z;
	result += c3 * 2.0 * 0.511664 * x;
	result += c4 * 2.0 * 0.429043 * x * y;
	result += c5 * 2.0 * 0.429043 * y * z;
	result += c6 * ( 0.743125 * z * z - 0.247708 );
	result += c7 * 2.0 * 0.429043 * x * z;
	result += c8 * 0.429043 * ( x * x - y * y );
	return max( result, vec3( 0.0 ) );
}
#endif`,Ny=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	gl_FragDepth = vIsPerspective == 0.0 ? gl_FragCoord.z : log2( vFragDepth ) * logDepthBufFC * 0.5;
#endif`,Dy=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	uniform float logDepthBufFC;
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,Uy=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,Fy=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	vFragDepth = 1.0 + gl_Position.w;
	vIsPerspective = float( isPerspectiveMatrix( projectionMatrix ) );
#endif`,By=`#ifdef USE_MAP
	vec4 sampledDiffuseColor = texture2D( map, vMapUv );
	#ifdef DECODE_VIDEO_TEXTURE
		sampledDiffuseColor = sRGBTransferEOTF( sampledDiffuseColor );
	#endif
	diffuseColor *= sampledDiffuseColor;
#endif`,Oy=`#ifdef USE_MAP
	uniform sampler2D map;
#endif`,zy=`#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
	#if defined( USE_POINTS_UV )
		vec2 uv = vUv;
	#else
		vec2 uv = ( uvTransform * vec3( gl_PointCoord.x, 1.0 - gl_PointCoord.y, 1 ) ).xy;
	#endif
#endif
#ifdef USE_MAP
	diffuseColor *= texture2D( map, uv );
#endif
#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, uv ).g;
#endif`,ky=`#if defined( USE_POINTS_UV )
	varying vec2 vUv;
#else
	#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
		uniform mat3 uvTransform;
	#endif
#endif
#ifdef USE_MAP
	uniform sampler2D map;
#endif
#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,Vy=`float metalnessFactor = metalness;
#ifdef USE_METALNESSMAP
	vec4 texelMetalness = texture2D( metalnessMap, vMetalnessMapUv );
	metalnessFactor *= texelMetalness.b;
#endif`,Hy=`#ifdef USE_METALNESSMAP
	uniform sampler2D metalnessMap;
#endif`,Gy=`#ifdef USE_INSTANCING_MORPH
	float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	float morphTargetBaseInfluence = texelFetch( morphTexture, ivec2( 0, gl_InstanceID ), 0 ).r;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		morphTargetInfluences[i] =  texelFetch( morphTexture, ivec2( i + 1, gl_InstanceID ), 0 ).r;
	}
#endif`,Wy=`#if defined( USE_MORPHCOLORS )
	#if defined( USE_COLOR_ALPHA )
		vColor *= morphTargetBaseInfluence;
	#elif defined( USE_COLOR )
		vColor.rgb *= morphTargetBaseInfluence;
	#endif
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		#if defined( USE_COLOR_ALPHA )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ) * morphTargetInfluences[ i ];
		#elif defined( USE_COLOR )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor.rgb += getMorph( gl_VertexID, i, 2 ).rgb * morphTargetInfluences[ i ];
		#endif
	}
#endif`,Xy=`#ifdef USE_MORPHNORMALS
	objectNormal *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) objectNormal += getMorph( gl_VertexID, i, 1 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,qy=`#ifdef USE_MORPHTARGETS
	#ifndef USE_INSTANCING_MORPH
		uniform float morphTargetBaseInfluence;
		uniform float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	#endif
	uniform sampler2DArray morphTargetsTexture;
	uniform ivec2 morphTargetsTextureSize;
	vec4 getMorph( const in int vertexIndex, const in int morphTargetIndex, const in int offset ) {
		int texelIndex = vertexIndex * MORPHTARGETS_TEXTURE_STRIDE + offset;
		int y = texelIndex / morphTargetsTextureSize.x;
		int x = texelIndex - y * morphTargetsTextureSize.x;
		ivec3 morphUV = ivec3( x, y, morphTargetIndex );
		return texelFetch( morphTargetsTexture, morphUV, 0 );
	}
#endif`,Yy=`#ifdef USE_MORPHTARGETS
	transformed *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) transformed += getMorph( gl_VertexID, i, 0 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,Ky=`float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;
#ifdef FLAT_SHADED
	vec3 fdx = dFdx( vViewPosition );
	vec3 fdy = dFdy( vViewPosition );
	vec3 normal = normalize( cross( fdx, fdy ) );
#else
	vec3 normal = normalize( vNormal );
	#ifdef DOUBLE_SIDED
		normal *= faceDirection;
	#endif
#endif
#if defined( USE_NORMALMAP_TANGENTSPACE ) || defined( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY )
	#ifdef USE_TANGENT
		mat3 tbn = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn = getTangentFrame( - vViewPosition, normal,
		#if defined( USE_NORMALMAP )
			vNormalMapUv
		#elif defined( USE_CLEARCOAT_NORMALMAP )
			vClearcoatNormalMapUv
		#else
			vUv
		#endif
		);
	#endif
	#ifdef DOUBLE_SIDED
		tbn[0] *= faceDirection;
		tbn[1] *= faceDirection;
	#endif
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	#ifdef USE_TANGENT
		mat3 tbn2 = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn2 = getTangentFrame( - vViewPosition, normal, vClearcoatNormalMapUv );
	#endif
	#ifdef DOUBLE_SIDED
		tbn2[0] *= faceDirection;
		tbn2[1] *= faceDirection;
	#endif
#endif
vec3 nonPerturbedNormal = normal;`,Zy=`#ifdef USE_NORMALMAP_OBJECTSPACE
	normal = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#ifdef FLIP_SIDED
		normal = - normal;
	#endif
	#ifdef DOUBLE_SIDED
		normal = normal * faceDirection;
	#endif
	normal = normalize( normalMatrix * normal );
#elif defined( USE_NORMALMAP_TANGENTSPACE )
	vec3 mapN = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#if defined( USE_PACKED_NORMALMAP )
		mapN = vec3( mapN.xy, sqrt( saturate( 1.0 - dot( mapN.xy, mapN.xy ) ) ) );
	#endif
	mapN.xy *= normalScale;
	normal = normalize( tbn * mapN );
#elif defined( USE_BUMPMAP )
	normal = perturbNormalArb( - vViewPosition, normal, dHdxy_fwd(), faceDirection );
#endif`,Jy=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,$y=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,jy=`#ifndef FLAT_SHADED
	vNormal = normalize( transformedNormal );
	#ifdef USE_TANGENT
		vTangent = normalize( transformedTangent );
		vBitangent = normalize( cross( vNormal, vTangent ) * tangent.w );
		#ifdef FLIP_SIDED
			vBitangent = - vBitangent;
		#endif
	#endif
#endif`,Qy=`#ifdef USE_NORMALMAP
	uniform sampler2D normalMap;
	uniform vec2 normalScale;
#endif
#ifdef USE_NORMALMAP_OBJECTSPACE
	uniform mat3 normalMatrix;
#endif
#if ! defined ( USE_TANGENT ) && ( defined ( USE_NORMALMAP_TANGENTSPACE ) || defined ( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY ) )
	mat3 getTangentFrame( vec3 eye_pos, vec3 surf_norm, vec2 uv ) {
		vec3 q0 = dFdx( eye_pos.xyz );
		vec3 q1 = dFdy( eye_pos.xyz );
		vec2 st0 = dFdx( uv.st );
		vec2 st1 = dFdy( uv.st );
		vec3 N = surf_norm;
		vec3 q1perp = cross( q1, N );
		vec3 q0perp = cross( N, q0 );
		vec3 T = q1perp * st0.x + q0perp * st1.x;
		vec3 B = q1perp * st0.y + q0perp * st1.y;
		float det = max( dot( T, T ), dot( B, B ) );
		float scale = ( det == 0.0 ) ? 0.0 : inversesqrt( det );
		return mat3( T * scale, B * scale, N );
	}
#endif`,e_=`#ifdef USE_CLEARCOAT
	vec3 clearcoatNormal = nonPerturbedNormal;
#endif`,t_=`#ifdef USE_CLEARCOAT_NORMALMAP
	vec3 clearcoatMapN = texture2D( clearcoatNormalMap, vClearcoatNormalMapUv ).xyz * 2.0 - 1.0;
	clearcoatMapN.xy *= clearcoatNormalScale;
	clearcoatNormal = normalize( tbn2 * clearcoatMapN );
#endif`,n_=`#ifdef USE_CLEARCOATMAP
	uniform sampler2D clearcoatMap;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform sampler2D clearcoatNormalMap;
	uniform vec2 clearcoatNormalScale;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform sampler2D clearcoatRoughnessMap;
#endif`,i_=`#ifdef USE_IRIDESCENCEMAP
	uniform sampler2D iridescenceMap;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform sampler2D iridescenceThicknessMap;
#endif`,s_=`#ifdef OPAQUE
diffuseColor.a = 1.0;
#endif
#ifdef USE_TRANSMISSION
diffuseColor.a *= material.transmissionAlpha;
#endif
gl_FragColor = vec4( outgoingLight, diffuseColor.a );`,r_=`vec3 packNormalToRGB( const in vec3 normal ) {
	return normalize( normal ) * 0.5 + 0.5;
}
vec3 unpackRGBToNormal( const in vec3 rgb ) {
	return 2.0 * rgb.xyz - 1.0;
}
const float PackUpscale = 256. / 255.;const float UnpackDownscale = 255. / 256.;const float ShiftRight8 = 1. / 256.;
const float Inv255 = 1. / 255.;
const vec4 PackFactors = vec4( 1.0, 256.0, 256.0 * 256.0, 256.0 * 256.0 * 256.0 );
const vec2 UnpackFactors2 = vec2( UnpackDownscale, 1.0 / PackFactors.g );
const vec3 UnpackFactors3 = vec3( UnpackDownscale / PackFactors.rg, 1.0 / PackFactors.b );
const vec4 UnpackFactors4 = vec4( UnpackDownscale / PackFactors.rgb, 1.0 / PackFactors.a );
vec4 packDepthToRGBA( const in float v ) {
	if( v <= 0.0 )
		return vec4( 0., 0., 0., 0. );
	if( v >= 1.0 )
		return vec4( 1., 1., 1., 1. );
	float vuf;
	float af = modf( v * PackFactors.a, vuf );
	float bf = modf( vuf * ShiftRight8, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec4( vuf * Inv255, gf * PackUpscale, bf * PackUpscale, af );
}
vec3 packDepthToRGB( const in float v ) {
	if( v <= 0.0 )
		return vec3( 0., 0., 0. );
	if( v >= 1.0 )
		return vec3( 1., 1., 1. );
	float vuf;
	float bf = modf( v * PackFactors.b, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec3( vuf * Inv255, gf * PackUpscale, bf );
}
vec2 packDepthToRG( const in float v ) {
	if( v <= 0.0 )
		return vec2( 0., 0. );
	if( v >= 1.0 )
		return vec2( 1., 1. );
	float vuf;
	float gf = modf( v * 256., vuf );
	return vec2( vuf * Inv255, gf );
}
float unpackRGBAToDepth( const in vec4 v ) {
	return dot( v, UnpackFactors4 );
}
float unpackRGBToDepth( const in vec3 v ) {
	return dot( v, UnpackFactors3 );
}
float unpackRGToDepth( const in vec2 v ) {
	return v.r * UnpackFactors2.r + v.g * UnpackFactors2.g;
}
vec4 pack2HalfToRGBA( const in vec2 v ) {
	vec4 r = vec4( v.x, fract( v.x * 255.0 ), v.y, fract( v.y * 255.0 ) );
	return vec4( r.x - r.y / 255.0, r.y, r.z - r.w / 255.0, r.w );
}
vec2 unpackRGBATo2Half( const in vec4 v ) {
	return vec2( v.x + ( v.y / 255.0 ), v.z + ( v.w / 255.0 ) );
}
float viewZToOrthographicDepth( const in float viewZ, const in float near, const in float far ) {
	return ( viewZ + near ) / ( near - far );
}
float orthographicDepthToViewZ( const in float depth, const in float near, const in float far ) {
	#ifdef USE_REVERSED_DEPTH_BUFFER
	
		return depth * ( far - near ) - far;
	#else
		return depth * ( near - far ) - near;
	#endif
}
float viewZToPerspectiveDepth( const in float viewZ, const in float near, const in float far ) {
	return ( ( near + viewZ ) * far ) / ( ( far - near ) * viewZ );
}
float perspectiveDepthToViewZ( const in float depth, const in float near, const in float far ) {
	
	#ifdef USE_REVERSED_DEPTH_BUFFER
		return ( near * far ) / ( ( near - far ) * depth - near );
	#else
		return ( near * far ) / ( ( far - near ) * depth - far );
	#endif
}`,o_=`#ifdef PREMULTIPLIED_ALPHA
	gl_FragColor.rgb *= gl_FragColor.a;
#endif`,a_=`vec4 mvPosition = vec4( transformed, 1.0 );
#ifdef USE_BATCHING
	mvPosition = batchingMatrix * mvPosition;
#endif
#ifdef USE_INSTANCING
	mvPosition = instanceMatrix * mvPosition;
#endif
mvPosition = modelViewMatrix * mvPosition;
gl_Position = projectionMatrix * mvPosition;`,l_=`#ifdef DITHERING
	gl_FragColor.rgb = dithering( gl_FragColor.rgb );
#endif`,c_=`#ifdef DITHERING
	vec3 dithering( vec3 color ) {
		float grid_position = rand( gl_FragCoord.xy );
		vec3 dither_shift_RGB = vec3( 0.25 / 255.0, -0.25 / 255.0, 0.25 / 255.0 );
		dither_shift_RGB = mix( 2.0 * dither_shift_RGB, -2.0 * dither_shift_RGB, grid_position );
		return color + dither_shift_RGB;
	}
#endif`,u_=`float roughnessFactor = roughness;
#ifdef USE_ROUGHNESSMAP
	vec4 texelRoughness = texture2D( roughnessMap, vRoughnessMapUv );
	roughnessFactor *= texelRoughness.g;
#endif`,h_=`#ifdef USE_ROUGHNESSMAP
	uniform sampler2D roughnessMap;
#endif`,f_=`#if NUM_SPOT_LIGHT_COORDS > 0
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#if NUM_SPOT_LIGHT_MAPS > 0
	uniform sampler2D spotLightMap[ NUM_SPOT_LIGHT_MAPS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
		#define SUN_LIGHT_CASCADES 2
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];
		#else
			uniform sampler2D sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];
		#endif
		uniform mat4 sunShadowMatrix[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];
		uniform vec4 sunShadowCascade[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];
		varying vec4 vSunShadowWorldPosition;
		varying vec3 vSunShadowWorldNormal;
		struct SunLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SunLightShadow sunLightShadows[ NUM_SUN_LIGHT_SHADOWS ];
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		#else
			uniform sampler2D directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		#endif
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		#else
			uniform sampler2D spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		#endif
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform samplerCubeShadow pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		#elif defined( SHADOWMAP_TYPE_BASIC )
			uniform samplerCube pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		#endif
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
	#if defined( SHADOWMAP_TYPE_PCF )
		float interleavedGradientNoise( vec2 position ) {
			return fract( 52.9829189 * fract( dot( position, vec2( 0.06711056, 0.00583715 ) ) ) );
		}
		vec2 vogelDiskSample( int sampleIndex, int samplesCount, float phi ) {
			const float goldenAngle = 2.399963229728653;
			float r = sqrt( ( float( sampleIndex ) + 0.5 ) / float( samplesCount ) );
			float theta = float( sampleIndex ) * goldenAngle + phi;
			return vec2( cos( theta ), sin( theta ) ) * r;
		}
	#endif
	#if defined( SHADOWMAP_TYPE_PCF )
		float getShadow( sampler2DShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				vec2 texelSize = vec2( 1.0 ) / shadowMapSize;
				vec2 radius = shadowRadius * texelSize;
				float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;
				shadow = (
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 0, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 1, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 2, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 3, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 4, 5, phi ) * radius, shadowCoord.z ) )
				) * 0.2;
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#elif defined( SHADOWMAP_TYPE_VSM )
		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				vec2 distribution = textureLod( shadowMap, shadowCoord.xy, 0.0 ).rg;
				float mean = distribution.x;
				float variance = distribution.y * distribution.y;
				#ifdef USE_REVERSED_DEPTH_BUFFER
					float hard_shadow = step( mean, shadowCoord.z );
				#else
					float hard_shadow = step( shadowCoord.z, mean );
				#endif
				
				if ( hard_shadow == 1.0 ) {
					shadow = 1.0;
				} else {
					variance = max( variance, 0.0000001 );
					float d = shadowCoord.z - mean;
					float p_max = variance / ( variance + d * d );
					p_max = clamp( ( p_max - 0.3 ) / 0.65, 0.0, 1.0 );
					shadow = max( hard_shadow, p_max );
				}
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#else
		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				float depth = textureLod( shadowMap, shadowCoord.xy, 0.0 ).r;
				#ifdef USE_REVERSED_DEPTH_BUFFER
					shadow = step( depth, shadowCoord.z );
				#else
					shadow = step( shadowCoord.z, depth );
				#endif
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#endif
	#if NUM_SUN_LIGHT_SHADOWS > 0
		float getSunShadow(
			#if defined( SHADOWMAP_TYPE_PCF )
				sampler2DShadow shadowMap,
			#else
				sampler2D shadowMap,
			#endif
			SunLightShadow sunLightShadow,
			int shadowIndex
		) {
			vec4 shadowWorldPosition = vec4( vSunShadowWorldPosition.xyz + vSunShadowWorldNormal * sunLightShadow.shadowNormalBias, 1.0 );
			float viewDepth = vSunShadowWorldPosition.w;
			int cascadeOffset = shadowIndex * SUN_LIGHT_CASCADES;
			float shadow = 1.0;
			for ( int i = SUN_LIGHT_CASCADES - 1; i >= 0; i -- ) {
				vec4 cascade = sunShadowCascade[ cascadeOffset + i ];
				if ( viewDepth >= cascade.x && viewDepth < cascade.y ) {
					float cascadeShadow = getShadow(
						shadowMap,
						sunLightShadow.shadowMapSize,
						sunLightShadow.shadowIntensity,
						sunLightShadow.shadowBias,
						sunLightShadow.shadowRadius,
						sunShadowMatrix[ cascadeOffset + i ] * shadowWorldPosition
					);
					shadow = mix( cascadeShadow, shadow, smoothstep( cascade.z, cascade.y, viewDepth ) );
				}
			}
			return shadow;
		}
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
	#if defined( SHADOWMAP_TYPE_PCF )
	float getPointShadow( samplerCubeShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		vec3 bd3D = normalize( lightToPosition );
		vec3 absVec = abs( lightToPosition );
		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );
		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {
			float lightDistance = length( lightToPosition );
			float depthRange = shadowCameraFar - shadowCameraNear;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				float depthA = - shadowCameraNear / depthRange - shadowBias;
				float depthB = shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );
			#else
				float depthA = shadowCameraFar / depthRange + shadowBias;
				float depthB = - shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );
			#endif
			float texelSize = shadowRadius / shadowMapSize.x;
			vec3 absDir = abs( bd3D );
			vec3 tangent = absDir.x > absDir.z ? vec3( 0.0, 1.0, 0.0 ) : vec3( 1.0, 0.0, 0.0 );
			tangent = normalize( cross( bd3D, tangent ) );
			vec3 bitangent = cross( bd3D, tangent );
			float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;
			shadow = 0.0;
			for ( int i = 0; i < 5; i ++ ) {
				vec2 offset = vogelDiskSample( i, 5, phi );
				vec3 direction = bd3D + ( tangent * offset.x + bitangent * offset.y ) * texelSize;
				vec3 absDirection = abs( direction );
				float dp = depthA + depthB / max( max( absDirection.x, absDirection.y ), absDirection.z );
				shadow += texture( shadowMap, vec4( direction, dp ) );
			}
			shadow *= 0.2;
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	#elif defined( SHADOWMAP_TYPE_BASIC )
	float getPointShadow( samplerCube shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		vec3 absVec = abs( lightToPosition );
		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );
		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {
			float dp = ( shadowCameraFar * ( viewSpaceZ - shadowCameraNear ) ) / ( viewSpaceZ * ( shadowCameraFar - shadowCameraNear ) );
			dp += shadowBias;
			vec3 bd3D = normalize( lightToPosition );
			float depth = textureLod( shadowMap, bd3D, 0.0 ).r;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				depth = 1.0 - depth;
			#endif
			shadow = step( dp, depth );
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	#endif
	#endif
#endif`,d_=`#if NUM_SPOT_LIGHT_COORDS > 0
	uniform mat4 spotLightMatrix[ NUM_SPOT_LIGHT_COORDS ];
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
		varying vec4 vSunShadowWorldPosition;
		varying vec3 vSunShadowWorldNormal;
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		uniform mat4 directionalShadowMatrix[ NUM_DIR_LIGHT_SHADOWS ];
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		uniform mat4 pointShadowMatrix[ NUM_POINT_LIGHT_SHADOWS ];
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
#endif`,p_=`#if ( defined( USE_SHADOWMAP ) && ( NUM_DIR_LIGHT_SHADOWS > 0 || NUM_SUN_LIGHT_SHADOWS > 0 || NUM_POINT_LIGHT_SHADOWS > 0 ) ) || ( NUM_SPOT_LIGHT_COORDS > 0 )
	#ifdef HAS_NORMAL
		vec3 shadowWorldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );
	#else
		vec3 shadowWorldNormal = vec3( 0.0 );
	#endif
	vec4 shadowWorldPosition;
#endif
#if defined( USE_SHADOWMAP )
	#if NUM_SUN_LIGHT_SHADOWS > 0
		vSunShadowWorldPosition = vec4( worldPosition.xyz, - mvPosition.z );
		vSunShadowWorldNormal = shadowWorldNormal;
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * directionalLightShadows[ i ].shadowNormalBias, 0 );
			vDirectionalShadowCoord[ i ] = directionalShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * pointLightShadows[ i ].shadowNormalBias, 0 );
			vPointShadowCoord[ i ] = pointShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
#endif
#if NUM_SPOT_LIGHT_COORDS > 0
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_COORDS; i ++ ) {
		shadowWorldPosition = worldPosition;
		#if ( defined( USE_SHADOWMAP ) && UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
			shadowWorldPosition.xyz += shadowWorldNormal * spotLightShadows[ i ].shadowNormalBias;
		#endif
		vSpotLightCoord[ i ] = spotLightMatrix[ i ] * shadowWorldPosition;
	}
	#pragma unroll_loop_end
#endif`,m_=`float getShadowMask() {
	float shadow = 1.0;
	#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
	SunLightShadow sunLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SUN_LIGHT_SHADOWS; i ++ ) {
		sunLight = sunLightShadows[ i ];
		shadow *= receiveShadow ? getSunShadow( sunShadowMap[ i ], sunLight, UNROLLED_LOOP_INDEX ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
		directionalLight = directionalLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( directionalShadowMap[ i ], directionalLight.shadowMapSize, directionalLight.shadowIntensity, directionalLight.shadowBias, directionalLight.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_SHADOWS; i ++ ) {
		spotLight = spotLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( spotShadowMap[ i ], spotLight.shadowMapSize, spotLight.shadowIntensity, spotLight.shadowBias, spotLight.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0 && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )
	PointLightShadow pointLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
		pointLight = pointLightShadows[ i ];
		shadow *= receiveShadow ? getPointShadow( pointShadowMap[ i ], pointLight.shadowMapSize, pointLight.shadowIntensity, pointLight.shadowBias, pointLight.shadowRadius, vPointShadowCoord[ i ], pointLight.shadowCameraNear, pointLight.shadowCameraFar ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#endif
	return shadow;
}`,g_=`#ifdef USE_SKINNING
	mat4 boneMatX = getBoneMatrix( skinIndex.x );
	mat4 boneMatY = getBoneMatrix( skinIndex.y );
	mat4 boneMatZ = getBoneMatrix( skinIndex.z );
	mat4 boneMatW = getBoneMatrix( skinIndex.w );
#endif`,x_=`#ifdef USE_SKINNING
	uniform mat4 bindMatrix;
	uniform mat4 bindMatrixInverse;
	uniform highp sampler2D boneTexture;
	mat4 getBoneMatrix( const in float i ) {
		int size = textureSize( boneTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( boneTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( boneTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( boneTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( boneTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
#endif`,v_=`#ifdef USE_SKINNING
	vec4 skinVertex = bindMatrix * vec4( transformed, 1.0 );
	vec4 skinned = vec4( 0.0 );
	skinned += boneMatX * skinVertex * skinWeight.x;
	skinned += boneMatY * skinVertex * skinWeight.y;
	skinned += boneMatZ * skinVertex * skinWeight.z;
	skinned += boneMatW * skinVertex * skinWeight.w;
	transformed = ( bindMatrixInverse * skinned ).xyz;
#endif`,y_=`#ifdef USE_SKINNING
	mat4 skinMatrix = mat4( 0.0 );
	skinMatrix += skinWeight.x * boneMatX;
	skinMatrix += skinWeight.y * boneMatY;
	skinMatrix += skinWeight.z * boneMatZ;
	skinMatrix += skinWeight.w * boneMatW;
	skinMatrix = bindMatrixInverse * skinMatrix * bindMatrix;
	objectNormal = vec4( skinMatrix * vec4( objectNormal, 0.0 ) ).xyz;
	#ifdef USE_TANGENT
		objectTangent = vec4( skinMatrix * vec4( objectTangent, 0.0 ) ).xyz;
	#endif
#endif`,__=`float specularStrength;
#ifdef USE_SPECULARMAP
	vec4 texelSpecular = texture2D( specularMap, vSpecularMapUv );
	specularStrength = texelSpecular.r;
#else
	specularStrength = 1.0;
#endif`,S_=`#ifdef USE_SPECULARMAP
	uniform sampler2D specularMap;
#endif`,M_=`#if defined( TONE_MAPPING )
	gl_FragColor.rgb = toneMapping( gl_FragColor.rgb );
#endif`,b_=`#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
uniform float toneMappingExposure;
vec3 LinearToneMapping( vec3 color ) {
	return saturate( toneMappingExposure * color );
}
vec3 ReinhardToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	return saturate( color / ( vec3( 1.0 ) + color ) );
}
vec3 CineonToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	color = max( vec3( 0.0 ), color - 0.004 );
	return pow( ( color * ( 6.2 * color + 0.5 ) ) / ( color * ( 6.2 * color + 1.7 ) + 0.06 ), vec3( 2.2 ) );
}
vec3 RRTAndODTFit( vec3 v ) {
	vec3 a = v * ( v + 0.0245786 ) - 0.000090537;
	vec3 b = v * ( 0.983729 * v + 0.4329510 ) + 0.238081;
	return a / b;
}
vec3 ACESFilmicToneMapping( vec3 color ) {
	const mat3 ACESInputMat = mat3(
		vec3( 0.59719, 0.07600, 0.02840 ),		vec3( 0.35458, 0.90834, 0.13383 ),
		vec3( 0.04823, 0.01566, 0.83777 )
	);
	const mat3 ACESOutputMat = mat3(
		vec3(  1.60475, -0.10208, -0.00327 ),		vec3( -0.53108,  1.10813, -0.07276 ),
		vec3( -0.07367, -0.00605,  1.07602 )
	);
	color *= toneMappingExposure / 0.6;
	color = ACESInputMat * color;
	color = RRTAndODTFit( color );
	color = ACESOutputMat * color;
	return saturate( color );
}
const mat3 LINEAR_REC2020_TO_LINEAR_SRGB = mat3(
	vec3( 1.6605, - 0.1246, - 0.0182 ),
	vec3( - 0.5876, 1.1329, - 0.1006 ),
	vec3( - 0.0728, - 0.0083, 1.1187 )
);
const mat3 LINEAR_SRGB_TO_LINEAR_REC2020 = mat3(
	vec3( 0.6274, 0.0691, 0.0164 ),
	vec3( 0.3293, 0.9195, 0.0880 ),
	vec3( 0.0433, 0.0113, 0.8956 )
);
vec3 agxDefaultContrastApprox( vec3 x ) {
	vec3 x2 = x * x;
	vec3 x4 = x2 * x2;
	return + 15.5 * x4 * x2
		- 40.14 * x4 * x
		+ 31.96 * x4
		- 6.868 * x2 * x
		+ 0.4298 * x2
		+ 0.1191 * x
		- 0.00232;
}
vec3 AgXToneMapping( vec3 color ) {
	const mat3 AgXInsetMatrix = mat3(
		vec3( 0.856627153315983, 0.137318972929847, 0.11189821299995 ),
		vec3( 0.0951212405381588, 0.761241990602591, 0.0767994186031903 ),
		vec3( 0.0482516061458583, 0.101439036467562, 0.811302368396859 )
	);
	const mat3 AgXOutsetMatrix = mat3(
		vec3( 1.1271005818144368, - 0.1413297634984383, - 0.14132976349843826 ),
		vec3( - 0.11060664309660323, 1.157823702216272, - 0.11060664309660294 ),
		vec3( - 0.016493938717834573, - 0.016493938717834257, 1.2519364065950405 )
	);
	const float AgxMinEv = - 12.47393;	const float AgxMaxEv = 4.026069;
	color *= toneMappingExposure;
	color = LINEAR_SRGB_TO_LINEAR_REC2020 * color;
	color = AgXInsetMatrix * color;
	color = max( color, 1e-10 );	color = log2( color );
	color = ( color - AgxMinEv ) / ( AgxMaxEv - AgxMinEv );
	color = clamp( color, 0.0, 1.0 );
	color = agxDefaultContrastApprox( color );
	color = AgXOutsetMatrix * color;
	color = pow( max( vec3( 0.0 ), color ), vec3( 2.2 ) );
	color = LINEAR_REC2020_TO_LINEAR_SRGB * color;
	color = clamp( color, 0.0, 1.0 );
	return color;
}
vec3 NeutralToneMapping( vec3 color ) {
	const float StartCompression = 0.8 - 0.04;
	const float Desaturation = 0.15;
	color *= toneMappingExposure;
	float x = min( color.r, min( color.g, color.b ) );
	float offset = x < 0.08 ? x - 6.25 * x * x : 0.04;
	color -= offset;
	float peak = max( color.r, max( color.g, color.b ) );
	if ( peak < StartCompression ) return color;
	float d = 1. - StartCompression;
	float newPeak = 1. - d * d / ( peak + d - StartCompression );
	color *= newPeak / peak;
	float g = 1. - 1. / ( Desaturation * ( peak - newPeak ) + 1. );
	return mix( color, vec3( newPeak ), g );
}
vec3 CustomToneMapping( vec3 color ) { return color; }`,w_=`#ifdef USE_TRANSMISSION
	material.transmission = transmission;
	material.transmissionAlpha = 1.0;
	material.thickness = thickness;
	material.attenuationDistance = attenuationDistance;
	material.attenuationColor = attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		material.transmission *= texture2D( transmissionMap, vTransmissionMapUv ).r;
	#endif
	#ifdef USE_THICKNESSMAP
		material.thickness *= texture2D( thicknessMap, vThicknessMapUv ).g;
	#endif
	vec3 pos = vWorldPosition;
	vec3 v = normalize( cameraPosition - pos );
	vec3 n = transformNormalByInverseViewMatrix( normal, viewMatrix );
	vec4 transmitted = getIBLVolumeRefraction(
		n, v, material.roughness, material.diffuseContribution, material.specularColorBlended, material.specularF90,
		pos, modelMatrix, viewMatrix, projectionMatrix, material.dispersion, material.ior, material.thickness,
		material.attenuationColor, material.attenuationDistance );
	material.transmissionAlpha = mix( material.transmissionAlpha, transmitted.a, material.transmission );
	totalDiffuse = mix( totalDiffuse, transmitted.rgb, material.transmission );
#endif`,T_=`#ifdef USE_TRANSMISSION
	uniform float transmission;
	uniform float thickness;
	uniform float attenuationDistance;
	uniform vec3 attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		uniform sampler2D transmissionMap;
	#endif
	#ifdef USE_THICKNESSMAP
		uniform sampler2D thicknessMap;
	#endif
	uniform vec2 transmissionSamplerSize;
	uniform sampler2D transmissionSamplerMap;
	uniform mat4 modelMatrix;
	uniform mat4 projectionMatrix;
	varying vec3 vWorldPosition;
	float w0( float a ) {
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - a + 3.0 ) - 3.0 ) + 1.0 );
	}
	float w1( float a ) {
		return ( 1.0 / 6.0 ) * ( a *  a * ( 3.0 * a - 6.0 ) + 4.0 );
	}
	float w2( float a ){
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - 3.0 * a + 3.0 ) + 3.0 ) + 1.0 );
	}
	float w3( float a ) {
		return ( 1.0 / 6.0 ) * ( a * a * a );
	}
	float g0( float a ) {
		return w0( a ) + w1( a );
	}
	float g1( float a ) {
		return w2( a ) + w3( a );
	}
	float h0( float a ) {
		return - 1.0 + w1( a ) / ( w0( a ) + w1( a ) );
	}
	float h1( float a ) {
		return 1.0 + w3( a ) / ( w2( a ) + w3( a ) );
	}
	vec4 bicubic( sampler2D tex, vec2 uv, vec4 texelSize, float lod ) {
		uv = uv * texelSize.zw + 0.5;
		vec2 iuv = floor( uv );
		vec2 fuv = fract( uv );
		float g0x = g0( fuv.x );
		float g1x = g1( fuv.x );
		float h0x = h0( fuv.x );
		float h1x = h1( fuv.x );
		float h0y = h0( fuv.y );
		float h1y = h1( fuv.y );
		vec2 p0 = ( vec2( iuv.x + h0x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p1 = ( vec2( iuv.x + h1x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p2 = ( vec2( iuv.x + h0x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		vec2 p3 = ( vec2( iuv.x + h1x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		return g0( fuv.y ) * ( g0x * textureLod( tex, p0, lod ) + g1x * textureLod( tex, p1, lod ) ) +
			g1( fuv.y ) * ( g0x * textureLod( tex, p2, lod ) + g1x * textureLod( tex, p3, lod ) );
	}
	vec4 textureBicubic( sampler2D sampler, vec2 uv, float lod ) {
		vec2 fLodSize = vec2( textureSize( sampler, int( lod ) ) );
		vec2 cLodSize = vec2( textureSize( sampler, int( lod + 1.0 ) ) );
		vec2 fLodSizeInv = 1.0 / fLodSize;
		vec2 cLodSizeInv = 1.0 / cLodSize;
		vec4 fSample = bicubic( sampler, uv, vec4( fLodSizeInv, fLodSize ), floor( lod ) );
		vec4 cSample = bicubic( sampler, uv, vec4( cLodSizeInv, cLodSize ), ceil( lod ) );
		return mix( fSample, cSample, fract( lod ) );
	}
	vec3 getVolumeTransmissionRay( const in vec3 n, const in vec3 v, const in float thickness, const in float ior, const in mat4 modelMatrix ) {
		vec3 refractionVector = refract( - v, normalize( n ), 1.0 / ior );
		vec3 modelScale;
		modelScale.x = length( vec3( modelMatrix[ 0 ].xyz ) );
		modelScale.y = length( vec3( modelMatrix[ 1 ].xyz ) );
		modelScale.z = length( vec3( modelMatrix[ 2 ].xyz ) );
		return normalize( refractionVector ) * thickness * modelScale;
	}
	float applyIorToRoughness( const in float roughness, const in float ior ) {
		return roughness * clamp( ior * 2.0 - 2.0, 0.0, 1.0 );
	}
	vec4 getTransmissionSample( const in vec2 fragCoord, const in float roughness, const in float ior ) {
		float lod = log2( transmissionSamplerSize.x ) * applyIorToRoughness( roughness, ior );
		return textureBicubic( transmissionSamplerMap, fragCoord.xy, lod );
	}
	vec3 volumeAttenuation( const in float transmissionDistance, const in vec3 attenuationColor, const in float attenuationDistance ) {
		if ( isinf( attenuationDistance ) ) {
			return vec3( 1.0 );
		} else {
			vec3 attenuationCoefficient = -log( attenuationColor ) / attenuationDistance;
			vec3 transmittance = exp( - attenuationCoefficient * transmissionDistance );			return transmittance;
		}
	}
	vec4 getIBLVolumeRefraction( const in vec3 n, const in vec3 v, const in float roughness, const in vec3 diffuseColor,
		const in vec3 specularColor, const in float specularF90, const in vec3 position, const in mat4 modelMatrix,
		const in mat4 viewMatrix, const in mat4 projMatrix, const in float dispersion, const in float ior, const in float thickness,
		const in vec3 attenuationColor, const in float attenuationDistance ) {
		vec4 transmittedLight;
		vec3 transmittance;
		#ifdef USE_DISPERSION
			float halfSpread = ( ior - 1.0 ) * 0.025 * dispersion;
			vec3 iors = vec3( ior - halfSpread, ior, ior + halfSpread );
			for ( int i = 0; i < 3; i ++ ) {
				vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, iors[ i ], modelMatrix );
				vec3 refractedRayExit = position + transmissionRay;
				vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
				vec2 refractionCoords = ndcPos.xy / ndcPos.w;
				refractionCoords += 1.0;
				refractionCoords /= 2.0;
				vec4 transmissionSample = getTransmissionSample( refractionCoords, roughness, iors[ i ] );
				transmittedLight[ i ] = transmissionSample[ i ];
				transmittedLight.a += transmissionSample.a;
				transmittance[ i ] = diffuseColor[ i ] * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance )[ i ];
			}
			transmittedLight.a /= 3.0;
		#else
			vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, ior, modelMatrix );
			vec3 refractedRayExit = position + transmissionRay;
			vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
			vec2 refractionCoords = ndcPos.xy / ndcPos.w;
			refractionCoords += 1.0;
			refractionCoords /= 2.0;
			transmittedLight = getTransmissionSample( refractionCoords, roughness, ior );
			transmittance = diffuseColor * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance );
		#endif
		vec3 attenuatedColor = transmittance * transmittedLight.rgb;
		vec3 F = EnvironmentBRDF( n, v, specularColor, specularF90, roughness );
		float transmittanceFactor = ( transmittance.r + transmittance.g + transmittance.b ) / 3.0;
		return vec4( ( 1.0 - F ) * attenuatedColor, 1.0 - ( 1.0 - transmittedLight.a ) * transmittanceFactor );
	}
#endif`,E_=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	varying vec2 vDiffuseRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_SPECULARMAP
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,A_=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	uniform mat3 mapTransform;
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	uniform mat3 alphaMapTransform;
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	uniform mat3 lightMapTransform;
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	uniform mat3 aoMapTransform;
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	uniform mat3 bumpMapTransform;
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	uniform mat3 normalMapTransform;
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_DISPLACEMENTMAP
	uniform mat3 displacementMapTransform;
	varying vec2 vDisplacementMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	uniform mat3 emissiveMapTransform;
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	uniform mat3 metalnessMapTransform;
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	uniform mat3 roughnessMapTransform;
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	uniform mat3 diffuseRoughnessMapTransform;
	varying vec2 vDiffuseRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	uniform mat3 anisotropyMapTransform;
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	uniform mat3 clearcoatMapTransform;
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform mat3 clearcoatNormalMapTransform;
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform mat3 clearcoatRoughnessMapTransform;
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	uniform mat3 sheenColorMapTransform;
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	uniform mat3 sheenRoughnessMapTransform;
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	uniform mat3 iridescenceMapTransform;
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform mat3 iridescenceThicknessMapTransform;
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SPECULARMAP
	uniform mat3 specularMapTransform;
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	uniform mat3 specularColorMapTransform;
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	uniform mat3 specularIntensityMapTransform;
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,R_=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	vUv = vec3( uv, 1 ).xy;
#endif
#ifdef USE_MAP
	vMapUv = ( mapTransform * vec3( MAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ALPHAMAP
	vAlphaMapUv = ( alphaMapTransform * vec3( ALPHAMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_LIGHTMAP
	vLightMapUv = ( lightMapTransform * vec3( LIGHTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_AOMAP
	vAoMapUv = ( aoMapTransform * vec3( AOMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_BUMPMAP
	vBumpMapUv = ( bumpMapTransform * vec3( BUMPMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_NORMALMAP
	vNormalMapUv = ( normalMapTransform * vec3( NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DISPLACEMENTMAP
	vDisplacementMapUv = ( displacementMapTransform * vec3( DISPLACEMENTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_EMISSIVEMAP
	vEmissiveMapUv = ( emissiveMapTransform * vec3( EMISSIVEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_METALNESSMAP
	vMetalnessMapUv = ( metalnessMapTransform * vec3( METALNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ROUGHNESSMAP
	vRoughnessMapUv = ( roughnessMapTransform * vec3( ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	vDiffuseRoughnessMapUv = ( diffuseRoughnessMapTransform * vec3( DIFFUSE_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ANISOTROPYMAP
	vAnisotropyMapUv = ( anisotropyMapTransform * vec3( ANISOTROPYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOATMAP
	vClearcoatMapUv = ( clearcoatMapTransform * vec3( CLEARCOATMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	vClearcoatNormalMapUv = ( clearcoatNormalMapTransform * vec3( CLEARCOAT_NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	vClearcoatRoughnessMapUv = ( clearcoatRoughnessMapTransform * vec3( CLEARCOAT_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCEMAP
	vIridescenceMapUv = ( iridescenceMapTransform * vec3( IRIDESCENCEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	vIridescenceThicknessMapUv = ( iridescenceThicknessMapTransform * vec3( IRIDESCENCE_THICKNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_COLORMAP
	vSheenColorMapUv = ( sheenColorMapTransform * vec3( SHEEN_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	vSheenRoughnessMapUv = ( sheenRoughnessMapTransform * vec3( SHEEN_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULARMAP
	vSpecularMapUv = ( specularMapTransform * vec3( SPECULARMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_COLORMAP
	vSpecularColorMapUv = ( specularColorMapTransform * vec3( SPECULAR_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	vSpecularIntensityMapUv = ( specularIntensityMapTransform * vec3( SPECULAR_INTENSITYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_TRANSMISSIONMAP
	vTransmissionMapUv = ( transmissionMapTransform * vec3( TRANSMISSIONMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_THICKNESSMAP
	vThicknessMapUv = ( thicknessMapTransform * vec3( THICKNESSMAP_UV, 1 ) ).xy;
#endif`,C_=`#if defined( USE_ENVMAP ) || defined( DISTANCE ) || defined ( USE_SHADOWMAP ) || defined ( USE_TRANSMISSION ) || NUM_SPOT_LIGHT_COORDS > 0
	vec4 worldPosition = vec4( transformed, 1.0 );
	#ifdef USE_BATCHING
		worldPosition = batchingMatrix * worldPosition;
	#endif
	#ifdef USE_INSTANCING
		worldPosition = instanceMatrix * worldPosition;
	#endif
	worldPosition = modelMatrix * worldPosition;
#endif`,P_=`varying vec2 vUv;
uniform mat3 uvTransform;
void main() {
	vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	gl_Position = vec4( position.xy, 1.0, 1.0 );
}`,I_=`uniform sampler2D t2D;
uniform float backgroundIntensity;
varying vec2 vUv;
void main() {
	vec4 texColor = texture2D( t2D, vUv );
	#ifdef DECODE_VIDEO_TEXTURE
		texColor = vec4( mix( pow( texColor.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), texColor.rgb * 0.0773993808, vec3( lessThanEqual( texColor.rgb, vec3( 0.04045 ) ) ) ), texColor.w );
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,L_=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,N_=`uniform float backgroundBlurriness;
uniform float backgroundIntensity;
uniform mat3 backgroundRotation;
varying vec3 vWorldDirection;
#include <envmap_common_pars_fragment>
#ifndef ENVMAP_TYPE_PMREM
vec3 cubeDirection( int axis, float side, vec2 uv ) {
	vec3 d = vec3( 2.0 * uv - 1.0, side );
	return axis == 0 ? d.zxy : axis == 1 ? d.yzx : d;
}
vec4 sampleBlurred( vec3 direction ) {
	vec3 a = abs( direction );
	int axis = a.x > a.z && a.x > a.y ? 0 : a.z > a.y ? 2 : 1;
	vec3 d = direction / max( max( a.x, a.y ), a.z );
	float side = d[ axis ];
	vec2 uv = 0.5 * ( axis == 0 ? d.yz : axis == 1 ? d.zx : d.xy ) + 0.5;
	float size = float( textureSize( envMap, 0 ).x );
	vec2 p = uv * size - 0.5;
	vec2 i = floor( p );
	vec2 f = p - i;
	vec2 s1 = ( 1.0 + f * ( 3.0 + f * ( 3.0 - 2.0 * f ) ) ) / 6.0;
	vec2 s0 = 1.0 - s1;
	vec2 q = 1.0 - f;
	vec2 t0 = ( i + 0.5 - q * q * q / ( 6.0 * s0 ) ) / size;
	vec2 t1 = ( i + 1.5 + f * f * f / ( 6.0 * s1 ) ) / size;
	return mix(
		mix( textureCube( envMap, cubeDirection( axis, side, t0 ) ), textureCube( envMap, cubeDirection( axis, side, vec2( t1.x, t0.y ) ) ), s1.x ),
		mix( textureCube( envMap, cubeDirection( axis, side, vec2( t0.x, t1.y ) ) ), textureCube( envMap, cubeDirection( axis, side, t1 ) ), s1.x ),
		s1.y
	);
}
#endif
void main() {
	#ifdef ENVMAP_TYPE_PMREM
		vec4 texColor = textureLod( envMap, backgroundRotation * vWorldDirection, roughnessToMip( backgroundBlurriness ) );
	#else
		vec3 direction = backgroundRotation * vWorldDirection;
		vec4 texColor;
		if ( backgroundBlurriness > 0.0 ) {
			texColor = sampleBlurred( direction );
		} else {
			texColor = textureCube( envMap, direction );
		}
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,D_=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,U_=`uniform samplerCube tCube;
uniform float tFlip;
uniform float opacity;
varying vec3 vWorldDirection;
void main() {
	vec4 texColor = textureCube( tCube, vec3( tFlip * vWorldDirection.x, vWorldDirection.yz ) );
	gl_FragColor = texColor;
	gl_FragColor.a *= opacity;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,F_=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
varying vec2 vHighPrecisionZW;
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vHighPrecisionZW = gl_Position.zw;
}`,B_=`#if DEPTH_PACKING == 3200
	uniform float opacity;
#endif
#include <common>
#include <packing>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
varying vec2 vHighPrecisionZW;
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#if DEPTH_PACKING == 3200
		diffuseColor.a = opacity;
	#endif
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <logdepthbuf_fragment>
	#ifdef USE_REVERSED_DEPTH_BUFFER
		float fragCoordZ = vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ];
	#else
		float fragCoordZ = 0.5 * vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ] + 0.5;
	#endif
	#if DEPTH_PACKING == 3200
		gl_FragColor = vec4( vec3( 1.0 - fragCoordZ ), opacity );
	#elif DEPTH_PACKING == 3201
		gl_FragColor = packDepthToRGBA( fragCoordZ );
	#elif DEPTH_PACKING == 3202
		gl_FragColor = vec4( packDepthToRGB( fragCoordZ ), 1.0 );
	#elif DEPTH_PACKING == 3203
		gl_FragColor = vec4( packDepthToRG( fragCoordZ ), 0.0, 1.0 );
	#endif
}`,O_=`#define DISTANCE
varying vec3 vWorldPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <worldpos_vertex>
	#include <clipping_planes_vertex>
	vWorldPosition = worldPosition.xyz;
}`,z_=`#define DISTANCE
uniform vec3 referencePosition;
uniform float nearDistance;
uniform float farDistance;
varying vec3 vWorldPosition;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	float dist = length( vWorldPosition - referencePosition );
	dist = ( dist - nearDistance ) / ( farDistance - nearDistance );
	dist = saturate( dist );
	gl_FragColor = vec4( dist, 0.0, 0.0, 1.0 );
}`,k_=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
}`,V_=`uniform sampler2D tEquirect;
varying vec3 vWorldDirection;
#include <common>
void main() {
	vec3 direction = normalize( vWorldDirection );
	vec2 sampleUV = equirectUv( direction );
	gl_FragColor = texture2D( tEquirect, sampleUV );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,H_=`uniform float scale;
attribute float lineDistance;
varying float vLineDistance;
#include <common>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	vLineDistance = scale * lineDistance;
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,G_=`uniform vec3 diffuse;
uniform float opacity;
uniform float dashSize;
uniform float totalSize;
varying float vLineDistance;
#include <common>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	if ( mod( vLineDistance, totalSize ) > dashSize ) {
		discard;
	}
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,W_=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#if defined ( USE_ENVMAP ) || defined ( USE_SKINNING )
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinbase_vertex>
		#include <skinnormal_vertex>
		#include <defaultnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <fog_vertex>
}`,X_=`uniform vec3 diffuse;
uniform float opacity;
#ifndef FLAT_SHADED
	varying vec3 vNormal;
#endif
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		reflectedLight.indirectDiffuse += lightMapTexel.rgb * lightMapIntensity * RECIPROCAL_PI;
	#else
		reflectedLight.indirectDiffuse += vec3( 1.0 );
	#endif
	#include <aomap_fragment>
	reflectedLight.indirectDiffuse *= diffuseColor.rgb;
	vec3 outgoingLight = reflectedLight.indirectDiffuse;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,q_=`#define LAMBERT
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,Y_=`#define LAMBERT
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_lambert_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_lambert_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,K_=`#define MATCAP
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <displacementmap_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
	vViewPosition = - mvPosition.xyz;
}`,Z_=`#define MATCAP
uniform vec3 diffuse;
uniform float opacity;
uniform sampler2D matcap;
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	vec3 viewDir = normalize( vViewPosition );
	vec3 x = normalize( vec3( viewDir.z, 0.0, - viewDir.x ) );
	vec3 y = cross( viewDir, x );
	vec2 uv = vec2( dot( x, normal ), dot( y, normal ) ) * 0.495 + 0.5;
	#ifdef USE_MATCAP
		vec4 matcapColor = texture2D( matcap, uv );
	#else
		vec4 matcapColor = vec4( vec3( mix( 0.2, 0.8, uv.y ) ), 1.0 );
	#endif
	vec3 outgoingLight = diffuseColor.rgb * matcapColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,J_=`#define NORMAL
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	vViewPosition = - mvPosition.xyz;
#endif
}`,$_=`#define NORMAL
uniform float opacity;
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <uv_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 0.0, 0.0, 0.0, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	gl_FragColor = vec4( normalize( normal ) * 0.5 + 0.5, diffuseColor.a );
	#ifdef OPAQUE
		gl_FragColor.a = 1.0;
	#endif
}`,j_=`#define PHONG
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,Q_=`#define PHONG
uniform vec3 diffuse;
uniform vec3 emissive;
uniform vec3 specular;
uniform float shininess;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_phong_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_phong_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + reflectedLight.directSpecular + reflectedLight.indirectSpecular + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,eS=`#define STANDARD
varying vec3 vViewPosition;
#ifdef USE_TRANSMISSION
	varying vec3 vWorldPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
#ifdef USE_TRANSMISSION
	vWorldPosition = worldPosition.xyz;
#endif
}`,tS=`#define STANDARD
#ifdef PHYSICAL
	#define IOR
	#define USE_SPECULAR
#endif
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float roughness;
uniform float metalness;
uniform float opacity;
#ifdef IOR
	uniform float ior;
#endif
#ifdef USE_SPECULAR
	uniform float specularIntensity;
	uniform vec3 specularColor;
	#ifdef USE_SPECULAR_COLORMAP
		uniform sampler2D specularColorMap;
	#endif
	#ifdef USE_SPECULAR_INTENSITYMAP
		uniform sampler2D specularIntensityMap;
	#endif
#endif
#ifdef USE_CLEARCOAT
	uniform float clearcoat;
	uniform float clearcoatRoughness;
#endif
#ifdef USE_DIFFUSE_ROUGHNESS
	uniform float diffuseRoughness;
	#ifdef USE_DIFFUSE_ROUGHNESSMAP
		uniform sampler2D diffuseRoughnessMap;
	#endif
#endif
#ifdef USE_DISPERSION
	uniform float dispersion;
#endif
#ifdef USE_RETROREFLECTION
	uniform float retroreflectivity;
#endif
#ifdef USE_IRIDESCENCE
	uniform float iridescence;
	uniform float iridescenceIOR;
	uniform float iridescenceThicknessMinimum;
	uniform float iridescenceThicknessMaximum;
#endif
#ifdef USE_SHEEN
	uniform vec3 sheenColor;
	uniform float sheenRoughness;
	#ifdef USE_SHEEN_COLORMAP
		uniform sampler2D sheenColorMap;
	#endif
	#ifdef USE_SHEEN_ROUGHNESSMAP
		uniform sampler2D sheenRoughnessMap;
	#endif
#endif
#ifdef USE_ANISOTROPY
	uniform vec2 anisotropyVector;
	#ifdef USE_ANISOTROPYMAP
		uniform sampler2D anisotropyMap;
	#endif
#endif
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <iridescence_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_physical_pars_fragment>
#include <transmission_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <clearcoat_pars_fragment>
#include <iridescence_pars_fragment>
#include <roughnessmap_pars_fragment>
#include <metalnessmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <roughnessmap_fragment>
	#include <metalnessmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <clearcoat_normal_fragment_begin>
	#include <clearcoat_normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_physical_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 totalDiffuse = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse;
	vec3 totalSpecular = reflectedLight.directSpecular + reflectedLight.indirectSpecular;
	#include <transmission_fragment>
	vec3 outgoingLight = totalDiffuse + totalSpecular + totalEmissiveRadiance;
	#ifdef USE_SHEEN
 
		outgoingLight = outgoingLight + sheenSpecularDirect + sheenSpecularIndirect;
 
 	#endif
	#ifdef USE_CLEARCOAT
		float dotNVcc = saturate( dot( geometryClearcoatNormal, geometryViewDir ) );
		vec3 Fcc = F_Schlick( material.clearcoatF0, material.clearcoatF90, dotNVcc );
		outgoingLight = outgoingLight * ( 1.0 - material.clearcoat * Fcc ) + ( clearcoatSpecularDirect + clearcoatSpecularIndirect ) * material.clearcoat;
	#endif
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,nS=`#define TOON
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,iS=`#define TOON
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <gradientmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_toon_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_toon_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,sS=`uniform float size;
uniform float scale;
#include <common>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
#ifdef USE_POINTS_UV
	varying vec2 vUv;
	uniform mat3 uvTransform;
#endif
void main() {
	#ifdef USE_POINTS_UV
		vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	#endif
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	gl_PointSize = size;
	#ifdef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) gl_PointSize *= ( scale / - mvPosition.z );
	#endif
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <fog_vertex>
}`,rS=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <color_pars_fragment>
#include <map_particle_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_particle_fragment>
	#include <color_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,oS=`#include <common>
#include <batching_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <shadowmap_pars_vertex>
void main() {
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,aS=`uniform vec3 color;
uniform float opacity;
#include <common>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <logdepthbuf_pars_fragment>
#include <shadowmap_pars_fragment>
#include <shadowmask_pars_fragment>
void main() {
	#include <logdepthbuf_fragment>
	gl_FragColor = vec4( color, opacity * ( 1.0 - getShadowMask() ) );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,lS=`uniform float rotation;
uniform vec2 center;
#include <common>
#include <uv_pars_vertex>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	vec4 mvPosition = modelViewMatrix[ 3 ];
	vec2 scale = vec2( length( modelMatrix[ 0 ].xyz ), length( modelMatrix[ 1 ].xyz ) );
	#ifndef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) scale *= - mvPosition.z;
	#endif
	vec2 alignedPosition = ( position.xy - ( center - vec2( 0.5 ) ) ) * scale;
	vec2 rotatedPosition;
	rotatedPosition.x = cos( rotation ) * alignedPosition.x - sin( rotation ) * alignedPosition.y;
	rotatedPosition.y = sin( rotation ) * alignedPosition.x + cos( rotation ) * alignedPosition.y;
	mvPosition.xy += rotatedPosition;
	gl_Position = projectionMatrix * mvPosition;
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,cS=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
}`,$e={alphahash_fragment:Iv,alphahash_pars_fragment:Lv,alphamap_fragment:Nv,alphamap_pars_fragment:Dv,alphatest_fragment:Uv,alphatest_pars_fragment:Fv,aomap_fragment:Bv,aomap_pars_fragment:Ov,batching_pars_vertex:zv,batching_vertex:kv,begin_vertex:Vv,beginnormal_vertex:Hv,bsdfs:Gv,iridescence_fragment:Wv,bumpmap_pars_fragment:Xv,clipping_planes_fragment:qv,clipping_planes_pars_fragment:Yv,clipping_planes_pars_vertex:Kv,clipping_planes_vertex:Zv,color_fragment:Jv,color_pars_fragment:$v,color_pars_vertex:jv,color_vertex:Qv,common:ey,defaultnormal_vertex:ty,displacementmap_pars_vertex:ny,displacementmap_vertex:iy,emissivemap_fragment:sy,emissivemap_pars_fragment:ry,colorspace_fragment:oy,colorspace_pars_fragment:ay,envmap_fragment:ly,envmap_common_pars_fragment:cy,envmap_pars_fragment:uy,envmap_pars_vertex:hy,envmap_physical_pars_fragment:My,envmap_vertex:fy,fog_vertex:dy,fog_pars_vertex:py,fog_fragment:my,fog_pars_fragment:gy,gradientmap_pars_fragment:xy,lightmap_pars_fragment:vy,lights_lambert_fragment:yy,lights_lambert_pars_fragment:_y,lights_pars_begin:Sy,lights_toon_fragment:by,lights_toon_pars_fragment:wy,lights_phong_fragment:Ty,lights_phong_pars_fragment:Ey,lights_physical_fragment:Ay,lights_physical_pars_fragment:Ry,lights_fragment_begin:Cy,lights_fragment_maps:Py,lights_fragment_end:Iy,lightprobes_pars_fragment:Ly,logdepthbuf_fragment:Ny,logdepthbuf_pars_fragment:Dy,logdepthbuf_pars_vertex:Uy,logdepthbuf_vertex:Fy,map_fragment:By,map_pars_fragment:Oy,map_particle_fragment:zy,map_particle_pars_fragment:ky,metalnessmap_fragment:Vy,metalnessmap_pars_fragment:Hy,morphinstance_vertex:Gy,morphcolor_vertex:Wy,morphnormal_vertex:Xy,morphtarget_pars_vertex:qy,morphtarget_vertex:Yy,normal_fragment_begin:Ky,normal_fragment_maps:Zy,normal_pars_fragment:Jy,normal_pars_vertex:$y,normal_vertex:jy,normalmap_pars_fragment:Qy,clearcoat_normal_fragment_begin:e_,clearcoat_normal_fragment_maps:t_,clearcoat_pars_fragment:n_,iridescence_pars_fragment:i_,opaque_fragment:s_,packing:r_,premultiplied_alpha_fragment:o_,project_vertex:a_,dithering_fragment:l_,dithering_pars_fragment:c_,roughnessmap_fragment:u_,roughnessmap_pars_fragment:h_,shadowmap_pars_fragment:f_,shadowmap_pars_vertex:d_,shadowmap_vertex:p_,shadowmask_pars_fragment:m_,skinbase_vertex:g_,skinning_pars_vertex:x_,skinning_vertex:v_,skinnormal_vertex:y_,specularmap_fragment:__,specularmap_pars_fragment:S_,tonemapping_fragment:M_,tonemapping_pars_fragment:b_,transmission_fragment:w_,transmission_pars_fragment:T_,uv_pars_fragment:E_,uv_pars_vertex:A_,uv_vertex:R_,worldpos_vertex:C_,background_vert:P_,background_frag:I_,backgroundCube_vert:L_,backgroundCube_frag:N_,cube_vert:D_,cube_frag:U_,depth_vert:F_,depth_frag:B_,distance_vert:O_,distance_frag:z_,equirect_vert:k_,equirect_frag:V_,linedashed_vert:H_,linedashed_frag:G_,meshbasic_vert:W_,meshbasic_frag:X_,meshlambert_vert:q_,meshlambert_frag:Y_,meshmatcap_vert:K_,meshmatcap_frag:Z_,meshnormal_vert:J_,meshnormal_frag:$_,meshphong_vert:j_,meshphong_frag:Q_,meshphysical_vert:eS,meshphysical_frag:tS,meshtoon_vert:nS,meshtoon_frag:iS,points_vert:sS,points_frag:rS,shadow_vert:oS,shadow_frag:aS,sprite_vert:lS,sprite_frag:cS},Qa=class extends Ln{constructor(e=1,t={}){super(e,e,t),this.isWebGLCubeRenderTarget=!0;let n={width:e,height:e,depth:1},i=[n,n,n,n,n,n];this.texture=new ba(i),this._setTextureOptions(t),this.texture.isRenderTargetTexture=!0}fromEquirectangularTexture(e,t){this.texture.type=t.type,this.texture.colorSpace=t.colorSpace,this.texture.generateMipmaps=t.generateMipmaps,this.texture.minFilter=t.minFilter,this.texture.magFilter=t.magFilter;let n={uniforms:{tEquirect:{value:null}},vertexShader:`

				varying vec3 vWorldDirection;

				vec3 transformDirection( in vec3 dir, in mat4 matrix ) {

					return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );

				}

				void main() {

					vWorldDirection = transformDirection( position, modelMatrix );

					#include <begin_vertex>
					#include <project_vertex>

				}
			`,fragmentShader:`

				uniform sampler2D tEquirect;

				varying vec3 vWorldDirection;

				#include <common>

				void main() {

					vec3 direction = normalize( vWorldDirection );

					vec2 sampleUV = equirectUv( direction );

					gl_FragColor = texture2D( tEquirect, sampleUV );

				}
			`},i=new fo(5,5,5),r=new nt({name:"CubemapFromEquirect",uniforms:vr(n.uniforms),vertexShader:n.vertexShader,fragmentShader:n.fragmentShader,side:ln,blending:gr});r.uniforms.tEquirect.value=t;let o=new ot(i,r),a=t.minFilter;return t.minFilter===Xn&&(t.minFilter=Zt),new go(1,10,this).update(e,o),t.minFilter=a,o.geometry.dispose(),o.material.dispose(),this}clear(e,t=!0,n=!0,i=!0){let r=e.getRenderTarget();for(let o=0;o<6;o++)e.setRenderTarget(this,o),e.clear(t,n,i);e.setRenderTarget(r)}},vu=class{constructor(e,t){this._renderer=e,this._name=t,this._cubeCamera=new go(1,10,null),this._boxMesh=new ot(new fo(5,5,5),null),this._cubemapMaterial=null,this._equirectMaterial=null}fromTexture(e,t){let n;return e.mapping===hs||e.mapping===Us?(this._cubemapMaterial===null&&(this._cubemapMaterial=ig(this._name)),n=this._cubemapMaterial,n.uniforms.flipEnvMap.value=e.isRenderTargetTexture===!1?-1:1):(this._equirectMaterial===null&&(this._equirectMaterial=ng(this._name)),n=this._equirectMaterial),n.uniforms.envMap.value=e,this.render(t,0,n),t}render(e,t,n){let i=this._boxMesh,r=this._cubeCamera;i.material=n,r.renderTarget=e,r.activeMipmapLevel=t;let o=e.width>>t;e.viewport.set(0,0,o,o),r.update(this._renderer,i),e.viewport.set(0,0,e.width,e.height)}compileCubemapShader(){this._cubemapMaterial===null&&(this._cubemapMaterial=ig(this._name),this._compileMaterial(this._cubemapMaterial))}compileEquirectangularShader(){this._equirectMaterial===null&&(this._equirectMaterial=ng(this._name),this._compileMaterial(this._equirectMaterial))}dispose(){this._cubemapMaterial!==null&&this._cubemapMaterial.dispose(),this._equirectMaterial!==null&&this._equirectMaterial.dispose(),this._boxMesh.geometry.dispose()}_compileMaterial(e){this._boxMesh.material=e,this._renderer.compile(this._boxMesh,this._cubeCamera.children[0])}};function yu(s,e,t){return new Qa(s,{minFilter:Xn,generateMipmaps:e,type:Ai,colorSpace:In,depthBuffer:t})}function To(s,e,t){return new nt({name:s,uniforms:e,vertexShader:$e.cube_vert,fragmentShader:t,side:ln,blending:gr,depthTest:!1,depthWrite:!1})}function ng(s){return To(s+"EquirectangularToCubemap",{envMap:{value:null}},`

		varying vec3 vWorldDirection;

		uniform sampler2D envMap;

		#include <common>

		void main() {

			// Average four subpixel samples to preserve small, bright features.
			vec3 direction = normalize( vWorldDirection );
			vec3 dx = dFdx( direction ) * 0.25;
			vec3 dy = dFdy( direction ) * 0.25;

			vec3 color = textureLod( envMap, equirectUv( normalize( direction - dx - dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction + dx - dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction - dx + dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction + dx + dy ) ), 0.0 ).rgb;
			gl_FragColor = vec4( color * 0.25, 1.0 );

		}
	`)}function ig(s){return To(s+"CubemapToCubemap",{envMap:{value:null},flipEnvMap:{value:-1}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float flipEnvMap;

		void main() {

			gl_FragColor = vec4( textureLod( envMap, vec3( flipEnvMap * vWorldDirection.x, vWorldDirection.yz ), 0.0 ).rgb, 1.0 );

		}
	`)}var uS=256,sg=256,hS=512,Of=class{constructor(e){this._cubeMapGenerator=new vu(e,"BackgroundBlur"),this._sourceTarget=null,this._blurMaterial=null}fromTexture(e,t,n=null){let i=t*9-1,r=(i<0?Math.max(i+1,0):Math.pow(2,i))/64,o=Math.min(Math.max(Ja(6/r),16),uS),a=Math.min(2*o,sg),l=2/a,c=2/o,u=Math.max(Math.sqrt(Math.max(r*r-c*c/3-l*l/6,0)),.25*c);n!==null&&n.width!==o&&(n.dispose(),n=null),n===null&&(n=yu(o,!1,!1),n.texture.minFilter=Zt);let h=this._getSourceTarget(e);this._blurMaterial===null&&(this._blurMaterial=fS());let f=this._blurMaterial.uniforms;return f.envMap.value=h.texture,f.falloff.value=-.5/(u*u),f.level.value=Math.log2(h.width/a),f.sourceSize.value=a,f.radius.value=o>16?Math.ceil(4*u/l):0,this._cubeMapGenerator.render(n,0,this._blurMaterial),n}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._cubeMapGenerator.dispose()}_getSourceTarget(e){let t=e.image,i=e.mapping===hs||e.mapping===Us?t[0].width||t[0].image.width:t.width/8,r=Math.min(Math.max(Ja(i),sg),hS);return this._sourceTarget!==null&&this._sourceTarget.width!==r&&(this._sourceTarget.dispose(),this._sourceTarget=null),this._sourceTarget===null&&(this._sourceTarget=yu(r,!0,!1)),this._cubeMapGenerator.fromTexture(e,this._sourceTarget),this._sourceTarget}};function fS(){return To("BackgroundBlur",{envMap:{value:null},falloff:{value:0},level:{value:0},sourceSize:{value:0},radius:{value:0}},`

		#include <common>

		uniform samplerCube envMap;
		uniform float falloff;
		uniform float level;
		uniform int sourceSize;
		uniform int radius;

		varying vec3 vWorldDirection;

		// The texels of a cube map get smaller towards the edges of a face.
		// Taps read a coarser level there, so that they do not skip texels.
		vec3 sampleSource( vec3 tap ) {

			vec3 a = abs( tap );

			float m = max( a.x, max( a.y, a.z ) );

			return textureLod( envMap, tap, m < 1.0 ? level - 2.0 * log2( m ) : level ).rgb;

		}

		void main() {

			vec3 direction = normalize( vWorldDirection );
			float spacing = 2.0 / float( sourceSize );
			vec3 color = vec3( 0.0 );
			float weightSum = 0.0;

			if ( radius > 0 ) {

				vec3 up = abs( direction.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
				vec3 tangent = normalize( cross( up, direction ) );
				vec3 bitangent = cross( direction, tangent );

				// Weight tangent-plane taps by angular Gaussian and solid angle.
				// Uniform bounds prevent loop unrolling.
				int radius2 = radius * radius;

				for ( int i = - radius; i <= radius; i ++ ) {

					int jMax = int( sqrt( float( radius2 - i * i ) + 0.5 ) );
					float ox = float( i ) * spacing;
					vec3 row = direction + ox * tangent;

					for ( int j = 0; j <= jMax; j ++ ) {

						float oy = float( j ) * spacing;
						float r2 = ox * ox + oy * oy;
						float theta = atan( sqrt( r2 ) );
						float invR = inversesqrt( 1.0 + r2 );
						float weight = exp( falloff * theta * theta ) * invR * invR * invR;
						vec3 dy = oy * bitangent;

						color += weight * sampleSource( row + dy );
						weightSum += weight;

						// Mirrored taps share Gaussian and solid angle weights.
						if ( j > 0 ) {

							color += weight * sampleSource( row - dy );
							weightSum += weight;

						}

					}

				}

			} else {

				// Wide blurs pair every texel of the source with its antipode.
				for ( int axis = 0; axis < 3; axis ++ ) {

					for ( int y = 0; y < sourceSize; y ++ ) {

						for ( int x = 0; x < sourceSize; x ++ ) {

							vec2 st = ( vec2( float( x ), float( y ) ) + 0.5 ) * spacing - 1.0;

							vec3 d = axis == 0 ? vec3( 1.0, st ) : axis == 1 ? vec3( st.x, 1.0, st.y ) : vec3( st, 1.0 );
							float r2 = dot( d, d );
							float solidAngle = inversesqrt( r2 * r2 * r2 );
							float theta = acos( clamp( dot( direction, d * inversesqrt( r2 ) ), - 1.0, 1.0 ) );
							float weight = exp( falloff * theta * theta ) * solidAngle;

							color += weight * textureLod( envMap, d, level ).rgb;
							weightSum += weight;

							theta = PI - theta;
							weight = exp( falloff * theta * theta ) * solidAngle;

							color += weight * textureLod( envMap, - d, level ).rgb;
							weightSum += weight;

						}

					}

				}

			}

			gl_FragColor = vec4( color / weightSum, 1.0 );

		}
	`)}var _e={common:{diffuse:{value:new Ne(16777215)},opacity:{value:1},map:{value:null},mapTransform:{value:new Ge},alphaMap:{value:null},alphaMapTransform:{value:new Ge},alphaTest:{value:0}},specularmap:{specularMap:{value:null},specularMapTransform:{value:new Ge}},envmap:{envMap:{value:null},envMapRotation:{value:new Ge},reflectivity:{value:1},ior:{value:1.5},refractionRatio:{value:.98},dfgLUT:{value:null}},aomap:{aoMap:{value:null},aoMapIntensity:{value:1},aoMapTransform:{value:new Ge}},lightmap:{lightMap:{value:null},lightMapIntensity:{value:1},lightMapTransform:{value:new Ge}},bumpmap:{bumpMap:{value:null},bumpMapTransform:{value:new Ge},bumpScale:{value:1}},normalmap:{normalMap:{value:null},normalMapTransform:{value:new Ge},normalScale:{value:new Ce(1,1)}},displacementmap:{displacementMap:{value:null},displacementMapTransform:{value:new Ge},displacementScale:{value:1},displacementBias:{value:0}},emissivemap:{emissiveMap:{value:null},emissiveMapTransform:{value:new Ge}},metalnessmap:{metalnessMap:{value:null},metalnessMapTransform:{value:new Ge}},roughnessmap:{roughnessMap:{value:null},roughnessMapTransform:{value:new Ge}},gradientmap:{gradientMap:{value:null}},fog:{fogDensity:{value:25e-5},fogNear:{value:1},fogFar:{value:2e3},fogColor:{value:new Ne(16777215)}},lights:{ambientLightColor:{value:[]},sunLights:{value:[],properties:{direction:{},color:{}}},sunLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},sunShadowMatrix:{value:[]},sunShadowCascade:{value:[]},directionalLights:{value:[],properties:{direction:{},color:{}}},directionalLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},directionalShadowMatrix:{value:[]},spotLights:{value:[],properties:{color:{},position:{},direction:{},distance:{},coneCos:{},penumbraCos:{},decay:{}}},spotLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},spotLightMap:{value:[]},spotLightMatrix:{value:[]},pointLights:{value:[],properties:{color:{},position:{},decay:{},distance:{}}},pointLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{},shadowCameraNear:{},shadowCameraFar:{}}},pointShadowMatrix:{value:[]},hemisphereLights:{value:[],properties:{direction:{},skyColor:{},groundColor:{}}},rectAreaLights:{value:[],properties:{color:{},position:{},width:{},height:{}}},ltc_1:{value:null},ltc_2:{value:null},probesSH:{value:[]},probesMin:{value:[]},probesMax:{value:[]},probesResolution:{value:[]},probesIntensity:{value:[]}},points:{diffuse:{value:new Ne(16777215)},opacity:{value:1},size:{value:1},scale:{value:1},map:{value:null},alphaMap:{value:null},alphaMapTransform:{value:new Ge},alphaTest:{value:0},uvTransform:{value:new Ge}},sprite:{diffuse:{value:new Ne(16777215)},opacity:{value:1},center:{value:new Ce(.5,.5)},rotation:{value:0},map:{value:null},mapTransform:{value:new Ge},alphaMap:{value:null},alphaMapTransform:{value:new Ge},alphaTest:{value:0}}},Gi={basic:{uniforms:En([_e.common,_e.specularmap,_e.envmap,_e.aomap,_e.lightmap,_e.fog]),vertexShader:$e.meshbasic_vert,fragmentShader:$e.meshbasic_frag},lambert:{uniforms:En([_e.common,_e.specularmap,_e.envmap,_e.aomap,_e.lightmap,_e.emissivemap,_e.bumpmap,_e.normalmap,_e.displacementmap,_e.fog,_e.lights,{emissive:{value:new Ne(0)},envMapIntensity:{value:1}}]),vertexShader:$e.meshlambert_vert,fragmentShader:$e.meshlambert_frag},phong:{uniforms:En([_e.common,_e.specularmap,_e.envmap,_e.aomap,_e.lightmap,_e.emissivemap,_e.bumpmap,_e.normalmap,_e.displacementmap,_e.fog,_e.lights,{emissive:{value:new Ne(0)},specular:{value:new Ne(1118481)},shininess:{value:30},envMapIntensity:{value:1}}]),vertexShader:$e.meshphong_vert,fragmentShader:$e.meshphong_frag},standard:{uniforms:En([_e.common,_e.envmap,_e.aomap,_e.lightmap,_e.emissivemap,_e.bumpmap,_e.normalmap,_e.displacementmap,_e.roughnessmap,_e.metalnessmap,_e.fog,_e.lights,{emissive:{value:new Ne(0)},roughness:{value:1},metalness:{value:0},envMapIntensity:{value:1}}]),vertexShader:$e.meshphysical_vert,fragmentShader:$e.meshphysical_frag},toon:{uniforms:En([_e.common,_e.aomap,_e.lightmap,_e.emissivemap,_e.bumpmap,_e.normalmap,_e.displacementmap,_e.gradientmap,_e.fog,_e.lights,{emissive:{value:new Ne(0)}}]),vertexShader:$e.meshtoon_vert,fragmentShader:$e.meshtoon_frag},matcap:{uniforms:En([_e.common,_e.bumpmap,_e.normalmap,_e.displacementmap,_e.fog,{matcap:{value:null}}]),vertexShader:$e.meshmatcap_vert,fragmentShader:$e.meshmatcap_frag},points:{uniforms:En([_e.points,_e.fog]),vertexShader:$e.points_vert,fragmentShader:$e.points_frag},dashed:{uniforms:En([_e.common,_e.fog,{scale:{value:1},dashSize:{value:1},totalSize:{value:2}}]),vertexShader:$e.linedashed_vert,fragmentShader:$e.linedashed_frag},depth:{uniforms:En([_e.common,_e.displacementmap]),vertexShader:$e.depth_vert,fragmentShader:$e.depth_frag},normal:{uniforms:En([_e.common,_e.bumpmap,_e.normalmap,_e.displacementmap,{opacity:{value:1}}]),vertexShader:$e.meshnormal_vert,fragmentShader:$e.meshnormal_frag},sprite:{uniforms:En([_e.sprite,_e.fog]),vertexShader:$e.sprite_vert,fragmentShader:$e.sprite_frag},background:{uniforms:{uvTransform:{value:new Ge},t2D:{value:null},backgroundIntensity:{value:1}},vertexShader:$e.background_vert,fragmentShader:$e.background_frag},backgroundCube:{uniforms:{envMap:{value:null},backgroundBlurriness:{value:0},backgroundIntensity:{value:1},backgroundRotation:{value:new Ge}},vertexShader:$e.backgroundCube_vert,fragmentShader:$e.backgroundCube_frag},cube:{uniforms:{tCube:{value:null},tFlip:{value:-1},opacity:{value:1}},vertexShader:$e.cube_vert,fragmentShader:$e.cube_frag},equirect:{uniforms:{tEquirect:{value:null}},vertexShader:$e.equirect_vert,fragmentShader:$e.equirect_frag},distance:{uniforms:En([_e.common,_e.displacementmap,{referencePosition:{value:new N},nearDistance:{value:1},farDistance:{value:1e3}}]),vertexShader:$e.distance_vert,fragmentShader:$e.distance_frag},shadow:{uniforms:En([_e.lights,_e.fog,{color:{value:new Ne(0)},opacity:{value:1}}]),vertexShader:$e.shadow_vert,fragmentShader:$e.shadow_frag}};Gi.physical={uniforms:En([Gi.standard.uniforms,{clearcoat:{value:0},clearcoatMap:{value:null},clearcoatMapTransform:{value:new Ge},clearcoatNormalMap:{value:null},clearcoatNormalMapTransform:{value:new Ge},clearcoatNormalScale:{value:new Ce(1,1)},clearcoatRoughness:{value:0},clearcoatRoughnessMap:{value:null},clearcoatRoughnessMapTransform:{value:new Ge},diffuseRoughness:{value:0},diffuseRoughnessMap:{value:null},diffuseRoughnessMapTransform:{value:new Ge},dispersion:{value:0},retroreflectivity:{value:0},iridescence:{value:0},iridescenceMap:{value:null},iridescenceMapTransform:{value:new Ge},iridescenceIOR:{value:1.3},iridescenceThicknessMinimum:{value:100},iridescenceThicknessMaximum:{value:400},iridescenceThicknessMap:{value:null},iridescenceThicknessMapTransform:{value:new Ge},sheen:{value:0},sheenColor:{value:new Ne(0)},sheenColorMap:{value:null},sheenColorMapTransform:{value:new Ge},sheenRoughness:{value:1},sheenRoughnessMap:{value:null},sheenRoughnessMapTransform:{value:new Ge},transmission:{value:0},transmissionMap:{value:null},transmissionMapTransform:{value:new Ge},transmissionSamplerSize:{value:new Ce},transmissionSamplerMap:{value:null},thickness:{value:0},thicknessMap:{value:null},thicknessMapTransform:{value:new Ge},attenuationDistance:{value:0},attenuationColor:{value:new Ne(0)},specularColor:{value:new Ne(1,1,1)},specularColorMap:{value:null},specularColorMapTransform:{value:new Ge},specularIntensity:{value:1},specularIntensityMap:{value:null},specularIntensityMapTransform:{value:new Ge},anisotropyVector:{value:new Ce},anisotropyMap:{value:null},anisotropyMapTransform:{value:new Ge}}]),vertexShader:$e.meshphysical_vert,fragmentShader:$e.meshphysical_frag};var gu={r:0,b:0,g:0},dS=new Me,wg=new Ge;wg.set(-1,0,0,0,1,0,0,0,1);function pS(s,e,t,n,i,r){let o=new Ne(0),a=i===!0?0:1,l,c,u=null,h=0,f=null,d=new WeakMap,m=null;function x(w){let b=w.isScene===!0?w.background:null;if(b&&b.isTexture){let v=b.mapping;(v===hs||v===Us||v===ka||v===Va)&&w.backgroundBlurriness>0&&b.isPMREMTexture===!1?b=p(w):b=e.get(b)}return b}function p(w){let b=w.background,v=d.get(w);v===void 0&&(v={texture:null,version:0,blurriness:0,renderTarget:null,onTextureDispose:function(){v.texture.removeEventListener("dispose",v.onTextureDispose),v.texture=null,v.renderTarget.dispose(),v.renderTarget=null}},d.set(w,v));let M=w.backgroundBlurriness;if(v.texture!==b||v.version!==b.pmremVersion||v.blurriness!==M){let A=b.image;if(!(A&&(b.isCubeTexture===!0?A.length===6&&A.includes(void 0)===!1:A.height>0)))return null;m===null&&(m=new Of(s)),v.renderTarget=m.fromTexture(b,M,v.renderTarget),v.texture!==b&&(v.texture!==null&&v.texture.removeEventListener("dispose",v.onTextureDispose),b.addEventListener("dispose",v.onTextureDispose),v.texture=b),v.version=b.pmremVersion,v.blurriness=M}return v.renderTarget.texture}function g(w){let b=!1,v=x(w);v===null?S(o,a):v&&v.isColor&&(S(v,1),b=!0);let M=s.xr.getEnvironmentBlendMode();M==="additive"?t.buffers.color.setClear(0,0,0,1,r):M==="alpha-blend"&&t.buffers.color.setClear(0,0,0,0,r),(s.autoClear||b)&&(t.buffers.depth.setTest(!0),t.buffers.depth.setMask(!0),t.buffers.color.setMask(!0),s.clear(s.autoClearColor,s.autoClearDepth,s.autoClearStencil))}function y(w,b){let v=x(b);v&&v.isCubeTexture?(c===void 0&&(c=new ot(new fo(1,1,1),new nt({name:"BackgroundCubeMaterial",uniforms:vr(Gi.backgroundCube.uniforms),vertexShader:Gi.backgroundCube.vertexShader,fragmentShader:Gi.backgroundCube.fragmentShader,side:ln,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),c.geometry.deleteAttribute("normal"),c.geometry.deleteAttribute("uv"),c.onBeforeRender=function(M,A,T){this.matrixWorld.copyPosition(T.matrixWorld)},Object.defineProperty(c.material,"envMap",{get:function(){return this.uniforms.envMap.value}}),n.update(c)),c.material.uniforms.envMap.value=v,c.material.uniforms.backgroundBlurriness.value=b.backgroundBlurriness,c.material.uniforms.backgroundIntensity.value=b.backgroundIntensity,c.material.uniforms.backgroundRotation.value.setFromMatrix4(dS.makeRotationFromEuler(b.backgroundRotation)).transpose(),v.isRenderTargetTexture===!1&&c.material.uniforms.backgroundRotation.value.premultiply(wg),c.material.toneMapped=je.getTransfer(v.colorSpace)!==xt,(u!==v||h!==v.version||f!==s.toneMapping)&&(c.material.needsUpdate=!0,u=v,h=v.version,f=s.toneMapping),c.layers.enableAll(),w.unshift(c,c.geometry,c.material,0,0,null)):v&&v.isTexture&&(l===void 0&&(l=new ot(new Jt(2,2),new nt({name:"BackgroundMaterial",uniforms:vr(Gi.background.uniforms),vertexShader:Gi.background.vertexShader,fragmentShader:Gi.background.fragmentShader,side:Un,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),l.geometry.deleteAttribute("normal"),Object.defineProperty(l.material,"map",{get:function(){return this.uniforms.t2D.value}}),n.update(l)),l.material.uniforms.t2D.value=v,l.material.uniforms.backgroundIntensity.value=b.backgroundIntensity,l.material.toneMapped=je.getTransfer(v.colorSpace)!==xt,v.matrixAutoUpdate===!0&&v.updateMatrix(),l.material.uniforms.uvTransform.value.copy(v.matrix),(u!==v||h!==v.version||f!==s.toneMapping)&&(l.material.needsUpdate=!0,u=v,h=v.version,f=s.toneMapping),l.layers.enableAll(),w.unshift(l,l.geometry,l.material,0,0,null))}function S(w,b){w.getRGB(gu,Lf(s)),t.buffers.color.setClear(gu.r,gu.g,gu.b,b,r)}function _(){c!==void 0&&(c.geometry.dispose(),c.material.dispose(),c=void 0),l!==void 0&&(l.geometry.dispose(),l.material.dispose(),l=void 0),d=new WeakMap,m!==null&&(m.dispose(),m=null)}return{getClearColor:function(){return o},setClearColor:function(w,b=1){o.set(w),a=b,S(o,a)},getClearAlpha:function(){return a},setClearAlpha:function(w){a=w,S(o,a)},render:g,addToRenderList:y,dispose:_}}function mS(s,e){let t=s.getParameter(s.MAX_VERTEX_ATTRIBS),n={},i=f(null),r=i,o=!1;function a(C,P,I,D,B){let k=!1,V=h(C,D,I,P);r!==V&&(r=V,c(r.object)),k=d(C,D,I,B),k&&m(C,D,I,B),B!==null&&e.update(B,s.ELEMENT_ARRAY_BUFFER),(k||o)&&(o=!1,_(C,P,I,D),B!==null&&s.bindBuffer(s.ELEMENT_ARRAY_BUFFER,e.get(B).buffer))}function l(){return s.createVertexArray()}function c(C){return s.bindVertexArray(C)}function u(C){return s.deleteVertexArray(C)}function h(C,P,I,D){let B=D.wireframe===!0,k=n[P.id];k===void 0&&(k={},n[P.id]=k);let V=C.isInstancedMesh===!0?C.id:0,Z=k[V];Z===void 0&&(Z={},k[V]=Z);let U=Z[I.id];U===void 0&&(U={},Z[I.id]=U);let G=U[B];return G===void 0&&(G=f(l()),U[B]=G),G}function f(C){let P=[],I=[],D=[];for(let B=0;B<t;B++)P[B]=0,I[B]=0,D[B]=0;return{geometry:null,program:null,wireframe:!1,newAttributes:P,enabledAttributes:I,attributeDivisors:D,object:C,attributes:{},index:null}}function d(C,P,I,D){let B=r.attributes,k=P.attributes,V=0,Z=I.getAttributes();for(let U in Z)if(Z[U].location>=0){let H=B[U],J=k[U];if(J===void 0&&(U==="instanceMatrix"&&C.instanceMatrix&&(J=C.instanceMatrix),U==="instanceColor"&&C.instanceColor&&(J=C.instanceColor)),H===void 0||H.attribute!==J||J&&H.data!==J.data)return!0;V++}return r.attributesNum!==V||r.index!==D}function m(C,P,I,D){let B={},k=P.attributes,V=0,Z=I.getAttributes();for(let U in Z)if(Z[U].location>=0){let H=k[U];H===void 0&&(U==="instanceMatrix"&&C.instanceMatrix&&(H=C.instanceMatrix),U==="instanceColor"&&C.instanceColor&&(H=C.instanceColor));let J={};J.attribute=H,H&&H.data&&(J.data=H.data),B[U]=J,V++}r.attributes=B,r.attributesNum=V,r.index=D}function x(){let C=r.newAttributes;for(let P=0,I=C.length;P<I;P++)C[P]=0}function p(C){g(C,0)}function g(C,P){let I=r.newAttributes,D=r.enabledAttributes,B=r.attributeDivisors;I[C]=1,D[C]===0&&(s.enableVertexAttribArray(C),D[C]=1),B[C]!==P&&(s.vertexAttribDivisor(C,P),B[C]=P)}function y(){let C=r.newAttributes,P=r.enabledAttributes;for(let I=0,D=P.length;I<D;I++)P[I]!==C[I]&&(s.disableVertexAttribArray(I),P[I]=0)}function S(C,P,I,D,B,k,V){V===!0?s.vertexAttribIPointer(C,P,I,B,k):s.vertexAttribPointer(C,P,I,D,B,k)}function _(C,P,I,D){x();let B=D.attributes,k=I.getAttributes(),V=P.defaultAttributeValues;for(let Z in k){let U=k[Z];if(U.location>=0){let G=B[Z];if(G===void 0&&(Z==="instanceMatrix"&&C.instanceMatrix&&(G=C.instanceMatrix),Z==="instanceColor"&&C.instanceColor&&(G=C.instanceColor)),G!==void 0){let H=G.normalized,J=G.itemSize,oe=e.get(G);if(oe===void 0)continue;let Y=oe.buffer,ae=oe.type,ge=oe.bytesPerElement,we=ae===s.INT||ae===s.UNSIGNED_INT||G.gpuType===Lc;if(G.isInterleavedBufferAttribute){let ce=G.data,Ve=ce.isInterleavedBuffer===!0?ce.stride:ce.itemSize,Vt=G.offset;if(ce.isInstancedInterleavedBuffer||ce.isInstancedBufferAttribute){for(let Ue=0;Ue<U.locationSize;Ue++)g(U.location+Ue,ce.meshPerAttribute);C.isInstancedMesh!==!0&&D._maxInstanceCount===void 0&&(D._maxInstanceCount=ce.meshPerAttribute*ce.count)}else for(let Ue=0;Ue<U.locationSize;Ue++)p(U.location+Ue);s.bindBuffer(s.ARRAY_BUFFER,Y);for(let Ue=0;Ue<U.locationSize;Ue++)S(U.location+Ue,J/U.locationSize,ae,H,Ve*ge,(Vt+J/U.locationSize*Ue)*ge,we)}else{if(G.isInstancedBufferAttribute){for(let ce=0;ce<U.locationSize;ce++)g(U.location+ce,G.meshPerAttribute);C.isInstancedMesh!==!0&&D._maxInstanceCount===void 0&&(D._maxInstanceCount=G.meshPerAttribute*G.count)}else for(let ce=0;ce<U.locationSize;ce++)p(U.location+ce);s.bindBuffer(s.ARRAY_BUFFER,Y);for(let ce=0;ce<U.locationSize;ce++)S(U.location+ce,J/U.locationSize,ae,H,J*ge,J/U.locationSize*ce*ge,we)}}else if(V!==void 0){let H=V[Z];if(H!==void 0)switch(H.length){case 2:s.vertexAttrib2fv(U.location,H);break;case 3:s.vertexAttrib3fv(U.location,H);break;case 4:s.vertexAttrib4fv(U.location,H);break;default:s.vertexAttrib1fv(U.location,H)}}}}y()}function w(){A();for(let C in n){let P=n[C];for(let I in P){let D=P[I];for(let B in D){let k=D[B];for(let V in k)u(k[V].object),delete k[V];delete D[B]}}delete n[C]}}function b(C){if(n[C.id]===void 0)return;let P=n[C.id];for(let I in P){let D=P[I];for(let B in D){let k=D[B];for(let V in k)u(k[V].object),delete k[V];delete D[B]}}delete n[C.id]}function v(C){for(let P in n){let I=n[P];for(let D in I){let B=I[D];if(B[C.id]===void 0)continue;let k=B[C.id];for(let V in k)u(k[V].object),delete k[V];delete B[C.id]}}}function M(C){for(let P in n){let I=n[P],D=C.isInstancedMesh===!0?C.id:0,B=I[D];if(B!==void 0){for(let k in B){let V=B[k];for(let Z in V)u(V[Z].object),delete V[Z];delete B[k]}delete I[D],Object.keys(I).length===0&&delete n[P]}}}function A(){T(),o=!0,r!==i&&(r=i,c(r.object))}function T(){i.geometry=null,i.program=null,i.wireframe=!1}return{setup:a,reset:A,resetDefaultState:T,dispose:w,releaseStatesOfGeometry:b,releaseStatesOfObject:M,releaseStatesOfProgram:v,initAttributes:x,enableAttribute:p,disableUnusedAttributes:y}}function gS(s,e,t){let n;function i(l){n=l}function r(l,c){s.drawArrays(n,l,c),t.update(c,n,1)}function o(l,c,u){u!==0&&(s.drawArraysInstanced(n,l,c,u),t.update(c,n,u))}function a(l,c,u){if(u===0)return;e.get("WEBGL_multi_draw").multiDrawArraysWEBGL(n,l,0,c,0,u);let f=0;for(let d=0;d<u;d++)f+=c[d];t.update(f,n,1)}this.setMode=i,this.render=r,this.renderInstances=o,this.renderMultiDraw=a}function xS(s,e,t,n){let i;function r(){if(i!==void 0)return i;if(e.has("EXT_texture_filter_anisotropic")===!0){let v=e.get("EXT_texture_filter_anisotropic");i=s.getParameter(v.MAX_TEXTURE_MAX_ANISOTROPY_EXT)}else i=0;return i}function o(v){return!(v!==di&&n.convert(v)!==s.getParameter(s.IMPLEMENTATION_COLOR_READ_FORMAT))}function a(v){let M=v===Ai&&(e.has("EXT_color_buffer_half_float")||e.has("EXT_color_buffer_float"));return!(v!==Tn&&v!==Fn&&!M&&n.convert(v)!==s.getParameter(s.IMPLEMENTATION_COLOR_READ_TYPE))}function l(v){if(v==="highp"){if(s.getShaderPrecisionFormat(s.VERTEX_SHADER,s.HIGH_FLOAT).precision>0&&s.getShaderPrecisionFormat(s.FRAGMENT_SHADER,s.HIGH_FLOAT).precision>0)return"highp";v="mediump"}return v==="mediump"&&s.getShaderPrecisionFormat(s.VERTEX_SHADER,s.MEDIUM_FLOAT).precision>0&&s.getShaderPrecisionFormat(s.FRAGMENT_SHADER,s.MEDIUM_FLOAT).precision>0?"mediump":"lowp"}let c=t.precision!==void 0?t.precision:"highp",u=l(c);u!==c&&(Ie("WebGLRenderer:",c,"not supported, using",u,"instead."),c=u);let h=t.reversedDepthBuffer===!0&&e.has("EXT_clip_control"),f=t.logarithmicDepthBuffer===!0&&h===!1;t.reversedDepthBuffer===!0&&h===!1&&Ie("WebGLRenderer: Unable to use reversed depth buffer due to missing EXT_clip_control extension. Fallback to default depth buffer."),t.logarithmicDepthBuffer===!0&&h===!0&&Ie("WebGLRenderer: Logarithmic depth buffer is ignored when reversed depth buffer is enabled.");let d=s.getParameter(s.MAX_TEXTURE_IMAGE_UNITS),m=s.getParameter(s.MAX_VERTEX_TEXTURE_IMAGE_UNITS),x=s.getParameter(s.MAX_TEXTURE_SIZE),p=s.getParameter(s.MAX_CUBE_MAP_TEXTURE_SIZE),g=s.getParameter(s.MAX_VERTEX_ATTRIBS),y=s.getParameter(s.MAX_VERTEX_UNIFORM_VECTORS),S=s.getParameter(s.MAX_VARYING_VECTORS),_=s.getParameter(s.MAX_FRAGMENT_UNIFORM_VECTORS),w=s.getParameter(s.MAX_SAMPLES),b=s.getParameter(s.SAMPLES);return{isWebGL2:!0,getMaxAnisotropy:r,getMaxPrecision:l,textureFormatReadable:o,textureTypeReadable:a,precision:c,logarithmicDepthBuffer:f,reversedDepthBuffer:h,maxTextures:d,maxVertexTextures:m,maxTextureSize:x,maxCubemapSize:p,maxAttributes:g,maxVertexUniforms:y,maxVaryings:S,maxFragmentUniforms:_,maxSamples:w,samples:b}}function vS(s){let e=this,t=null,n=0,i=!1,r=!1,o=new Pn,a=new Ge,l={value:null,needsUpdate:!1};this.uniform=l,this.numPlanes=0,this.numIntersection=0,this.init=function(h,f){let d=h.length!==0||f||n!==0||i;return i=f,n=h.length,d},this.beginShadows=function(){r=!0,u(null)},this.endShadows=function(){r=!1},this.setGlobalState=function(h,f){t=u(h,f,0)},this.setState=function(h,f,d){let m=h.clippingPlanes,x=h.clipIntersection,p=h.clipShadows,g=s.get(h);if(!i||m===null||m.length===0||r&&!p)r?u(null):c();else{let y=r?0:n,S=y*4,_=g.clippingState||null;l.value=_,_=u(m,f,S,d);for(let w=0;w!==S;++w)_[w]=t[w];g.clippingState=_,this.numIntersection=x?this.numPlanes:0,this.numPlanes+=y}};function c(){l.value!==t&&(l.value=t,l.needsUpdate=n>0),e.numPlanes=n,e.numIntersection=0}function u(h,f,d,m){let x=h!==null?h.length:0,p=null;if(x!==0){if(p=l.value,m!==!0||p===null){let g=d+x*4,y=f.matrixWorldInverse;a.getNormalMatrix(y),(p===null||p.length<g)&&(p=new Float32Array(g));for(let S=0,_=d;S!==x;++S,_+=4)o.copy(h[S]).applyMatrix4(y,a),o.normal.toArray(p,_),p[_+3]=o.constant}l.value=p,l.needsUpdate=!0}return e.numPlanes=x,e.numIntersection=0,p}}var rg=256,yS=3,_S=20,Tg=256,Eg=16,SS=3,MS=new N,bS=new Ne,_u=class s{constructor(e){this._renderer=e,this._cubeSize=0,this._sourceTarget=null,this._cubeMapGenerator=new vu(e,"PMREM"),this._blurMaterial=null,this._ggxMaterial=null,this._integrationMaterial=null}fromScene(e,t=0,n=.1,i=100,r={}){let{size:o=256,position:a=MS}=r,l=this._renderer;this._setSize(o);let c=this._allocateTarget(),u=this._getSourceTarget(!0);t>0&&(u.texture.mipmapsAutoUpdate=!1);let h=l.autoClear,f=l.autoClearColor,d=l.autoClearDepth,m=l.autoClearStencil,x=e.background;l.autoClear=!0,l.autoClearColor=!0,l.autoClearDepth=!0,l.autoClearStencil=!0,x===null&&(e.background=l.getClearColor(bS));let p=new go(n,i,u);return p.position.copy(a),p.update(l,e),l.autoClear=h,l.autoClearColor=f,l.autoClearDepth=d,l.autoClearStencil=m,e.background=x,t>0&&(u.texture.mipmapsAutoUpdate=!0,this._blur(c,t)),this._applyPMREM(c),c}fromEquirectangular(e,t=null){return this._fromTexture(e,t)}fromCubemap(e,t=null){return this._fromTexture(e,t)}compileCubemapShader(){this._cubeMapGenerator.compileCubemapShader()}compileEquirectangularShader(){this._cubeMapGenerator.compileEquirectangularShader()}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._ggxMaterial!==null&&this._ggxMaterial.dispose(),this._integrationMaterial!==null&&this._integrationMaterial.dispose(),this._cubeMapGenerator.dispose()}static lodToRoughness(e,t){return t>0?1-Math.sqrt(1-e/t):0}_setSize(e){this._cubeSize=Math.max(rg,Ja(e))}_fromTexture(e,t){e.mapping===hs||e.mapping===Us?this._setSize(e.image.length===0?rg:e.image[0].width||e.image[0].image.width):this._setSize(e.image.width/4);let n=t||this._allocateTarget();return this._cubeMapGenerator.fromTexture(e,this._getSourceTarget()),this._applyPMREM(n),n}_allocateTarget(){let e=this._cubeSize,t=yu(e,!1,!1),n=Math.log2(e)-yS;for(let i=0;i<=n;i++)t.texture.mipmaps.push({width:e>>i,height:e>>i});return t.texture.name="PMREM",t.texture.isPMREMTexture=!0,t}_getSourceTarget(e=!1){let t=this._cubeSize,n=this._sourceTarget;return(n===null||n.width!==t||e&&n.depthBuffer===!1)&&(n!==null&&n.dispose(),this._sourceTarget=yu(t,!0,e)),this._sourceTarget}_applyPMREM(e){this._ggxMaterial===null&&(this._ggxMaterial=wS(),this._integrationMaterial=TS());let t=this._cubeSize,n=e.texture.mipmaps.length-1,i=this._ggxMaterial.uniforms;i.envMap.value=this._sourceTarget.texture;let r=this._integrationMaterial.uniforms;r.envMap.value=this._sourceTarget.texture,r.sourceLod.value=Math.log2(t/Eg);for(let o=0;o<=n;o++){let a=s.lodToRoughness(o,n);if(o>n-SS)r.roughness.value=a,this._cubeMapGenerator.render(e,o,this._integrationMaterial);else{let l=a>0?Math.log2(t)+.5*Math.log2(6/(Tg*Math.pow(a,4)))+.5:0;i.roughness.value=a,i.lodBias.value=l,this._cubeMapGenerator.render(e,o,this._ggxMaterial)}}}_blur(e,t){this._blurMaterial===null&&(this._blurMaterial=ES());let n=this._blurMaterial,i=n.uniforms,r=this._sourceTarget;i.sigma.value=Math.min(t,Math.PI)/Math.SQRT2,i.envMap.value=r.texture,this._cubeMapGenerator.render(e,0,n),i.envMap.value=e.texture,this._cubeMapGenerator.render(r,0,n)}};function wS(){return To("PMREMGGXConvolution",{envMap:{value:null},roughness:{value:0},lodBias:{value:0}},`

		#define GGX_SAMPLES ${Tg}u

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float roughness;
		uniform float lodBias;

		#include <common>

		// Van der Corput radical inverse
		float radicalInverse_VdC( uint bits ) {

			bits = ( bits << 16u ) | ( bits >> 16u );
			bits = ( ( bits & 0x55555555u ) << 1u ) | ( ( bits & 0xAAAAAAAAu ) >> 1u );
			bits = ( ( bits & 0x33333333u ) << 2u ) | ( ( bits & 0xCCCCCCCCu ) >> 2u );
			bits = ( ( bits & 0x0F0F0F0Fu ) << 4u ) | ( ( bits & 0xF0F0F0F0u ) >> 4u );
			bits = ( ( bits & 0x00FF00FFu ) << 8u ) | ( ( bits & 0xFF00FF00u ) >> 8u );
			return float( bits ) * 2.3283064365386963e-10; // / 0x100000000

		}

		// Hammersley sequence
		vec2 hammersley( uint i, uint N ) {

			return vec2( float( i ) / float( N ), radicalInverse_VdC( i ) );

		}

		void main() {

			vec3 N = normalize( vWorldDirection );

			// For very low roughness, just sample the environment directly
			if ( roughness < 0.001 ) {

				gl_FragColor = vec4( textureLod( envMap, N, 0.0 ).rgb, 1.0 );
				return;

			}

			float alpha = roughness * roughness;
			float alpha2 = alpha * alpha;

			// Tangent space basis for VNDF sampling
			vec3 up = abs( N.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
			vec3 tangent = normalize( cross( up, N ) );
			vec3 bitangent = cross( N, tangent );

			vec3 prefilteredColor = vec3( 0.0 );
			float totalWeight = 0.0;

			for ( uint i = 0u; i < GGX_SAMPLES; i ++ ) {

				vec2 Xi = hammersley( i, GGX_SAMPLES );

				// With V = N, sample the reflected direction directly.
				float invQ = 1.0 / ( 1.0 - Xi.x + alpha2 * Xi.x );
				float NdotL = ( 1.0 - Xi.x - alpha2 * Xi.x ) * invQ;

				if ( NdotL > 0.0 ) {

					float phi = 2.0 * PI * Xi.y;
					float sinTheta = 2.0 * alpha * sqrt( Xi.x * ( 1.0 - Xi.x ) ) * invQ;
					vec3 L = N * NdotL + ( tangent * cos( phi ) + bitangent * sin( phi ) ) * sinTheta;

					// Match the source mip to the sample's solid angle. The terms
					// independent of the sample are precomputed in lodBias.
					float d = alpha2 * invQ;
					float lod = max( log2( d ) + lodBias, 0.0 );

					// Weight by NdotL for the split-sum approximation
					prefilteredColor += textureLod( envMap, L, lod ).rgb * NdotL;
					totalWeight += NdotL;

				}

			}

			gl_FragColor = vec4( prefilteredColor / totalWeight, 1.0 );

		}
	`)}function TS(){return To("PMREMGGXIntegration",{envMap:{value:null},roughness:{value:0},sourceLod:{value:0},sourceSize:{value:Eg}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float roughness;
		uniform float sourceLod;
		uniform int sourceSize;

		void main() {

			vec3 N = normalize( vWorldDirection );

			float alpha = roughness * roughness;
			float alpha2 = alpha * alpha;

			float texelSize = 2.0 / float( sourceSize );

			vec3 prefilteredColor = vec3( 0.0 );
			float totalWeight = 0.0;

			// Pair opposite texels: only the one in N's hemisphere contributes.
			for ( int face = 0; face < 3; face ++ ) {

				for ( int y = 0; y < sourceSize; y ++ ) {

					for ( int x = 0; x < sourceSize; x ++ ) {

						vec2 uv = ( vec2( x, y ) + 0.5 ) * texelSize - 1.0;
						vec3 texelDirection = face == 0 ? vec3( 1.0, uv ) : ( face == 1 ? vec3( uv.x, 1.0, uv.y ) : vec3( uv, 1.0 ) );

						float invDistance = inversesqrt( 1.0 + dot( uv, uv ) );
						float NdotL = dot( N, texelDirection );
						texelDirection *= NdotL < 0.0 ? - 1.0 : 1.0;
						NdotL = abs( NdotL ) * invDistance;

						// With V = N, NdotH squared is ( 1 + NdotL ) / 2. Common factors
						// in the GGX distribution and texel solid angle cancel when normalized.
						float d = 1.0 + alpha2 + ( alpha2 - 1.0 ) * NdotL;
						float weight = NdotL * invDistance * invDistance * invDistance / ( d * d );

						prefilteredColor += textureLod( envMap, texelDirection, sourceLod ).rgb * weight;
						totalWeight += weight;

					}

				}

			}

			gl_FragColor = vec4( prefilteredColor / totalWeight, 1.0 );

		}
	`)}function ES(){return To("PMREMSphericalGaussianBlur",{envMap:{value:null},sigma:{value:0}},`

		#define SAMPLES ${_S}
		#define GOLDEN_ANGLE 2.39996322973

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float sigma;

		#include <common>

		void main() {

			vec3 outputDirection = normalize( vWorldDirection );

			vec3 up = abs( outputDirection.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
			vec3 tangent = normalize( cross( up, outputDirection ) );
			vec3 bitangent = cross( outputDirection, tangent );

			// Truncate the kernel at three standard deviations or at the antipode.
			float thetaMax = min( 3.0 * sigma, PI );
			float truncation = 1.0 - exp( - 0.5 * thetaMax * thetaMax / ( sigma * sigma ) );

			vec3 accumColor = vec3( 0.0 );
			float accumWeight = 0.0;

			for ( int i = 0; i < SAMPLES; i ++ ) {

				// Stratified inverse-CDF sampling of the Gaussian, placed on a golden-angle spiral.
				float stratum = ( float( i ) + 0.5 ) / float( SAMPLES );
				float theta = sigma * sqrt( - 2.0 * log( 1.0 - stratum * truncation ) );
				float phi = float( i ) * GOLDEN_ANGLE;

				vec3 offset = cos( phi ) * tangent + sin( phi ) * bitangent;
				vec3 sampleDirection = cos( theta ) * outputDirection + sin( theta ) * offset;

				// Correct the planar sample density to solid angle.
				float weight = sin( theta ) / theta;

				accumColor += weight * textureLod( envMap, sampleDirection, 0.0 ).rgb;
				accumWeight += weight;

			}

			gl_FragColor = vec4( accumColor / accumWeight, 1.0 );

		}
	`)}function AS(s){let e=new WeakMap,t=new WeakMap,n=null;function i(f,d=!1){return f==null?null:d?o(f):r(f)}function r(f){if(f&&f.isTexture){let d=f.mapping;if(d===ka||d===Va)if(e.has(f)){let m=e.get(f).texture;return a(m,f.mapping)}else{let m=f.image;if(m&&m.height>0){let x=new Qa(m.height);return x.fromEquirectangularTexture(s,f),e.set(f,x),f.addEventListener("dispose",c),a(x.texture,f.mapping)}else return null}}return f}function o(f){if(f&&f.isTexture&&f.isPMREMTexture!==!0){let d=f.mapping,m=d===ka||d===Va,x=d===hs||d===Us;if(m||x){let p=t.get(f),g=p!==void 0?p.texture.pmremVersion:0;if(f.isRenderTargetTexture&&f.pmremVersion!==g)return n===null&&(n=new _u(s)),p=m?n.fromEquirectangular(f,p):n.fromCubemap(f,p),p.texture.pmremVersion=f.pmremVersion,t.set(f,p),p.texture;if(p!==void 0)return p.texture;{let y=f.image;return m&&y&&y.height>0||x&&y&&l(y)?(n===null&&(n=new _u(s)),p=m?n.fromEquirectangular(f):n.fromCubemap(f),p.texture.pmremVersion=f.pmremVersion,t.set(f,p),f.addEventListener("dispose",u),p.texture):null}}}return f}function a(f,d){return d===ka?f.mapping=hs:d===Va&&(f.mapping=Us),f}function l(f){let d=0,m=6;for(let x=0;x<m;x++)f[x]!==void 0&&d++;return d===m}function c(f){let d=f.target;d.removeEventListener("dispose",c);let m=e.get(d);m!==void 0&&(e.delete(d),m.dispose())}function u(f){let d=f.target;d.removeEventListener("dispose",u);let m=t.get(d);m!==void 0&&(t.delete(d),m.dispose())}function h(){e=new WeakMap,t=new WeakMap,n!==null&&(n.dispose(),n=null)}return{get:i,dispose:h}}function RS(s){let e={};function t(n){if(e[n]!==void 0)return e[n];let i=s.getExtension(n);return e[n]=i,i}return{has:function(n){return t(n)!==null},init:function(){t("EXT_color_buffer_float"),t("WEBGL_clip_cull_distance"),t("OES_texture_float_linear"),t("EXT_color_buffer_half_float"),t("WEBGL_multisampled_render_to_texture"),t("WEBGL_render_shared_exponent")},get:function(n){let i=t(n);return i===null&&hi("WebGLRenderer: "+n+" extension not supported."),i}}}function CS(s,e,t,n){let i={},r=new WeakMap,o=new FinalizationRegistry(m=>delete i[m]);function a(m){l(m.target)}function l(m){m.index!==null&&e.remove(m.index);for(let p in m.attributes)e.remove(m.attributes[p]);m.removeEventListener("dispose",a),delete i[m.id],o.unregister(m);let x=r.get(m);x&&(e.remove(x),r.delete(m)),n.releaseStatesOfGeometry(m),m.isInstancedBufferGeometry===!0&&delete m._maxInstanceCount,t.memory.geometries--}function c(m,x){return i[x.id]!==void 0||(x.addEventListener("dispose",a),i[x.id]=new WeakRef(x),o.register(x,x.id,x),t.memory.geometries++),x}function u(m){let x=m.attributes;for(let p in x)e.update(x[p],s.ARRAY_BUFFER)}function h(m){let x=m.index,p=m.attributes.position,g=0;if(p===void 0)return;let y=x!==null?x.count:p.count-1,S=p.count>=65535?oo:ro,_=new S(Math.ceil(y/3)*6,1),w=_.array;if(x!==null){let v=x.array;g=x.version;for(let M=0,A=0;M<y;M+=3){let T=v[M+0],C=v[M+1],P=v[M+2];w[A++]=T,w[A++]=C,w[A++]=C,w[A++]=P,w[A++]=P,w[A++]=T}}else{g=p.version;for(let v=0,M=0;v<y;v+=3){let A=v+0,T=v+1,C=v+2;w[M++]=A,w[M++]=T,w[M++]=T,w[M++]=C,w[M++]=C,w[M++]=A}}_.version=g;let b=r.get(m);b&&e.remove(b),r.set(m,_)}function f(m){let x=r.get(m);if(x){let p=m.index;p!==null&&x.version<p.version&&h(m)}else h(m);return r.get(m)}function d(){for(let m in i){let x=i[m].deref();x!==void 0&&l(x)}}return{get:c,update:u,getWireframeAttribute:f,dispose:d}}function PS(s,e,t){let n;function i(h){n=h}let r,o;function a(h){r=h.type,o=h.bytesPerElement}function l(h,f){s.drawElements(n,f,r,h*o),t.update(f,n,1)}function c(h,f,d){d!==0&&(s.drawElementsInstanced(n,f,r,h*o,d),t.update(f,n,d))}function u(h,f,d){if(d===0)return;e.get("WEBGL_multi_draw").multiDrawElementsWEBGL(n,f,0,r,h,0,d);let x=0;for(let p=0;p<d;p++)x+=f[p];t.update(x,n,1)}this.setMode=i,this.setIndex=a,this.render=l,this.renderInstances=c,this.renderMultiDraw=u}function IS(s){let e={geometries:0,textures:0},t={frame:0,calls:0,triangles:0,points:0,lines:0};function n(r,o,a){switch(t.calls++,o){case s.TRIANGLES:t.triangles+=a*(r/3);break;case s.LINES:t.lines+=a*(r/2);break;case s.LINE_STRIP:t.lines+=a*(r-1);break;case s.LINE_LOOP:t.lines+=a*r;break;case s.POINTS:t.points+=a*r;break;default:ze("WebGLInfo: Unknown draw mode:",o);break}}function i(){t.calls=0,t.triangles=0,t.points=0,t.lines=0}return{memory:e,render:t,programs:null,autoReset:!0,reset:i,update:n}}function LS(s,e,t){let n=new WeakMap,i=new tt;function r(o,a,l){let c=o.morphTargetInfluences,u=a.morphAttributes.position||a.morphAttributes.normal||a.morphAttributes.color,h=u!==void 0?u.length:0,f=n.get(a);if(f===void 0||f.count!==h){let A=function(){v.dispose(),n.delete(a),a.removeEventListener("dispose",A)};f!==void 0&&f.texture.dispose();let d=a.morphAttributes.position!==void 0,m=a.morphAttributes.normal!==void 0,x=a.morphAttributes.color!==void 0,p=a.morphAttributes.position||[],g=a.morphAttributes.normal||[],y=a.morphAttributes.color||[],S=0;d===!0&&(S=1),m===!0&&(S=2),x===!0&&(S=3);let _=a.attributes.position.count*S,w=1;_>e.maxTextureSize&&(w=Math.ceil(_/e.maxTextureSize),_=e.maxTextureSize);let b=new Float32Array(_*w*4*h),v=new ma(b,_,w,h);v.type=Fn,v.needsUpdate=!0;let M=S*4;for(let T=0;T<h;T++){let C=p[T],P=g[T],I=y[T],D=_*w*4*T;for(let B=0;B<C.count;B++){let k=B*M;d===!0&&(i.fromBufferAttribute(C,B),b[D+k+0]=i.x,b[D+k+1]=i.y,b[D+k+2]=i.z,b[D+k+3]=0),m===!0&&(i.fromBufferAttribute(P,B),b[D+k+4]=i.x,b[D+k+5]=i.y,b[D+k+6]=i.z,b[D+k+7]=0),x===!0&&(i.fromBufferAttribute(I,B),b[D+k+8]=i.x,b[D+k+9]=i.y,b[D+k+10]=i.z,b[D+k+11]=I.itemSize===4?i.w:1)}}f={count:h,texture:v,size:new Ce(_,w)},n.set(a,f),a.addEventListener("dispose",A)}if(o.isInstancedMesh===!0&&o.morphTexture!==null)l.getUniforms().setValue(s,"morphTexture",o.morphTexture,t);else{let d=0;for(let x=0;x<c.length;x++)d+=c[x];let m=a.morphTargetsRelative?1:1-d;l.getUniforms().setValue(s,"morphTargetBaseInfluence",m),l.getUniforms().setValue(s,"morphTargetInfluences",c)}l.getUniforms().setValue(s,"morphTargetsTexture",f.texture,t),l.getUniforms().setValue(s,"morphTargetsTextureSize",f.size)}return{update:r}}function NS(s,e,t,n,i){let r=new WeakMap;function o(c){let u=i.render.frame,h=c.geometry,f=e.get(c,h);if(r.get(f)!==u&&(e.update(f),r.set(f,u)),c.isInstancedMesh&&(c.hasEventListener("dispose",l)===!1&&c.addEventListener("dispose",l),r.get(c)!==u&&(t.update(c.instanceMatrix,s.ARRAY_BUFFER),c.instanceColor!==null&&t.update(c.instanceColor,s.ARRAY_BUFFER),r.set(c,u))),c.isSkinnedMesh){let d=c.skeleton;r.get(d)!==u&&(d.update(),r.set(d,u))}return f}function a(){r=new WeakMap}function l(c){let u=c.target;u.removeEventListener("dispose",l),n.releaseStatesOfObject(u),t.remove(u.instanceMatrix),u.instanceColor!==null&&t.remove(u.instanceColor)}return{update:o,dispose:a}}var DS={[cf]:"LINEAR_TONE_MAPPING",[uf]:"REINHARD_TONE_MAPPING",[hf]:"CINEON_TONE_MAPPING",[ff]:"ACES_FILMIC_TONE_MAPPING",[pf]:"AGX_TONE_MAPPING",[mf]:"NEUTRAL_TONE_MAPPING",[df]:"CUSTOM_TONE_MAPPING"};function US(s,e,t,n,i,r){let o=new Ln(e,t,{type:s,depthBuffer:i,stencilBuffer:r,samples:n?4:0,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,resolveDepthBuffer:!1,resolveStencilBuffer:!1}),a=null,l=null,c=null,u=new _t;u.setAttribute("position",new Ye([-1,3,0,-1,-1,0,3,-1,0],3)),u.setAttribute("uv",new Ye([0,2,0,0,2,0],2));let h=new xc({uniforms:{tDiffuse:{value:null}},vertexShader:`
			precision highp float;

			uniform mat4 modelViewMatrix;
			uniform mat4 projectionMatrix;

			attribute vec3 position;
			attribute vec2 uv;

			varying vec2 vUv;

			void main() {
				vUv = uv;
				gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
			}`,fragmentShader:`
			precision highp float;

			uniform sampler2D tDiffuse;

			varying vec2 vUv;

			#include <tonemapping_pars_fragment>
			#include <colorspace_pars_fragment>

			void main() {
				gl_FragColor = texture2D( tDiffuse, vUv );

				#ifdef LINEAR_TONE_MAPPING
					gl_FragColor.rgb = LinearToneMapping( gl_FragColor.rgb );
				#elif defined( REINHARD_TONE_MAPPING )
					gl_FragColor.rgb = ReinhardToneMapping( gl_FragColor.rgb );
				#elif defined( CINEON_TONE_MAPPING )
					gl_FragColor.rgb = CineonToneMapping( gl_FragColor.rgb );
				#elif defined( ACES_FILMIC_TONE_MAPPING )
					gl_FragColor.rgb = ACESFilmicToneMapping( gl_FragColor.rgb );
				#elif defined( AGX_TONE_MAPPING )
					gl_FragColor.rgb = AgXToneMapping( gl_FragColor.rgb );
				#elif defined( NEUTRAL_TONE_MAPPING )
					gl_FragColor.rgb = NeutralToneMapping( gl_FragColor.rgb );
				#elif defined( CUSTOM_TONE_MAPPING )
					gl_FragColor.rgb = CustomToneMapping( gl_FragColor.rgb );
				#endif

				#ifdef SRGB_TRANSFER
					gl_FragColor = sRGBTransferOETF( gl_FragColor );
				#endif
			}`,depthTest:!1,depthWrite:!1}),f=new ot(u,h),d=new fr(-1,1,1,-1,0,1),m=null,x=null,p=!1,g,y=null,S=[],_=!1,w=performance.now();this.setSize=function(b,v){o.setSize(b,v),a!==null&&a.setSize(b,v),l!==null&&l.setSize(b,v);for(let M=0;M<S.length;M++){let A=S[M];A.setSize&&A.setSize(b,v)}},this.setEffects=function(b){S=b,_=S.length>0&&S[0].isRenderPass===!0;let v=o.width,M=o.height;S.length>0&&a===null&&(a=new Ln(v,M,{type:Ai,depthBuffer:!1,stencilBuffer:!1}),l=new Ln(v,M,{type:Ai,depthBuffer:!1,stencilBuffer:!1}));let A=i===!0&&S.some(T=>T.needsDepthTexture===!0);A!==(o.depthTexture!==null)&&(A===!0&&c===null&&(c=new is(v,M),r===!0&&(c.format=ki,c.type=xr)),o.dispose(),o.depthTexture=A?c:null,o.resolveDepthBuffer=A,o.storeMultisampledDepthBuffer=A);for(let T=0;T<S.length;T++){let C=S[T];C.setSize&&C.setSize(v,M),A&&C.needsDepthTexture===!0&&C.setDepthTexture&&C.setDepthTexture(c)}},this.begin=function(b,v){if(p||b.toneMapping===zi&&S.length===0)return!1;if(y=v,v!==null){let M=v.width,A=v.height;(o.width!==M||o.height!==A)&&this.setSize(M,A)}return _===!1&&b.setRenderTarget(o),g=b.toneMapping,b.toneMapping=zi,!0},this.hasRenderPass=function(){return _},this.end=function(b){b.toneMapping=g,p=!0;let v=performance.now(),M=(v-w)/1e3;w=v;let A=o,T=a;for(let C=0;C<S.length;C++){let P=S[C];P.enabled!==!1&&(P.render(b,T,A,M),P.needsSwap!==!1&&(A=T,T=T===a?l:a))}if(m!==b.outputColorSpace||x!==b.toneMapping){m=b.outputColorSpace,x=b.toneMapping,h.defines={},je.getTransfer(m)===xt&&(h.defines.SRGB_TRANSFER="");let C=DS[x];C&&(h.defines[C]=""),h.needsUpdate=!0}h.uniforms.tDiffuse.value=A.texture,b.setRenderTarget(y),b.render(f,d),y=null,p=!1},this.isCompositing=function(){return p},this.dispose=function(){o.dispose(),a!==null&&a.dispose(),l!==null&&l.dispose(),c!==null&&c.dispose(),u.dispose(),h.dispose()}}var Ag=new Wt,Rg=new is(1,1),Cg=new Ta(1),Pg=new ma,Ig=new hc,Lg=new ba,og=[],ag=[],lg=new Float32Array(16),cg=new Float32Array(9),ug=new Float32Array(4);function Eo(s,e,t){let n=s[0];if(n<=0||n>0)return s;let i=e*t,r=og[i];if(r===void 0&&(r=new Float32Array(i),og[i]=r),e!==0){n.toArray(r,0);for(let o=1,a=0;o!==e;++o)a+=t,s[o].toArray(r,a)}return r}function cn(s,e){if(s.length!==e.length)return!1;for(let t=0,n=s.length;t<n;t++)if(s[t]!==e[t])return!1;return!0}function un(s,e){for(let t=0,n=e.length;t<n;t++)s[t]=e[t]}function bu(s,e){let t=ag[e];t===void 0&&(t=new Int32Array(e),ag[e]=t);for(let n=0;n!==e;++n)t[n]=s.allocateTextureUnit();return t}function FS(s,e){let t=this.cache;t[0]!==e&&(s.uniform1f(this.addr,e),t[0]=e)}function BS(s,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(s.uniform2f(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(cn(t,e))return;s.uniform2fv(this.addr,e),un(t,e)}}function OS(s,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(s.uniform3f(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else if(e.r!==void 0)(t[0]!==e.r||t[1]!==e.g||t[2]!==e.b)&&(s.uniform3f(this.addr,e.r,e.g,e.b),t[0]=e.r,t[1]=e.g,t[2]=e.b);else{if(cn(t,e))return;s.uniform3fv(this.addr,e),un(t,e)}}function zS(s,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(s.uniform4f(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(cn(t,e))return;s.uniform4fv(this.addr,e),un(t,e)}}function kS(s,e){let t=this.cache,n=e.elements;if(n===void 0){if(cn(t,e))return;s.uniformMatrix2fv(this.addr,!1,e),un(t,e)}else{if(cn(t,n))return;ug.set(n),s.uniformMatrix2fv(this.addr,!1,ug),un(t,n)}}function VS(s,e){let t=this.cache,n=e.elements;if(n===void 0){if(cn(t,e))return;s.uniformMatrix3fv(this.addr,!1,e),un(t,e)}else{if(cn(t,n))return;cg.set(n),s.uniformMatrix3fv(this.addr,!1,cg),un(t,n)}}function HS(s,e){let t=this.cache,n=e.elements;if(n===void 0){if(cn(t,e))return;s.uniformMatrix4fv(this.addr,!1,e),un(t,e)}else{if(cn(t,n))return;lg.set(n),s.uniformMatrix4fv(this.addr,!1,lg),un(t,n)}}function GS(s,e){let t=this.cache;e=Number(e),t[0]!==e&&(s.uniform1i(this.addr,e),t[0]=e)}function WS(s,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(s.uniform2i(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(cn(t,e))return;s.uniform2iv(this.addr,e),un(t,e)}}function XS(s,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(s.uniform3i(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else{if(cn(t,e))return;s.uniform3iv(this.addr,e),un(t,e)}}function qS(s,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(s.uniform4i(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(cn(t,e))return;s.uniform4iv(this.addr,e),un(t,e)}}function YS(s,e){let t=this.cache;t[0]!==e&&(s.uniform1ui(this.addr,e),t[0]=e)}function KS(s,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(s.uniform2ui(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(cn(t,e))return;s.uniform2uiv(this.addr,e),un(t,e)}}function ZS(s,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(s.uniform3ui(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else{if(cn(t,e))return;s.uniform3uiv(this.addr,e),un(t,e)}}function JS(s,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(s.uniform4ui(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(cn(t,e))return;s.uniform4uiv(this.addr,e),un(t,e)}}function wu(s){return s.version===0&&(s.compareFunction=Ef,s.needsUpdate=!0),s}function $S(s,e,t){let n=this.cache,i=t.allocateTextureUnit();n[0]!==i&&(s.uniform1i(this.addr,i),n[0]=i);let r;this.type===s.SAMPLER_2D_SHADOW?r=wu(Rg):r=Ag,t.setTexture2D(e||r,i)}function jS(s,e,t){let n=this.cache,i=t.allocateTextureUnit();n[0]!==i&&(s.uniform1i(this.addr,i),n[0]=i),t.setTexture3D(e||Ig,i)}function QS(s,e,t){let n=this.cache,i=t.allocateTextureUnit();n[0]!==i&&(s.uniform1i(this.addr,i),n[0]=i);let r;this.type===s.SAMPLER_CUBE_SHADOW?r=wu(Cg):r=Lg,t.setTextureCube(e||r,i)}function eM(s,e,t){let n=this.cache,i=t.allocateTextureUnit();n[0]!==i&&(s.uniform1i(this.addr,i),n[0]=i),t.setTexture2DArray(e||Pg,i)}function tM(s){switch(s){case 5126:return FS;case 35664:return BS;case 35665:return OS;case 35666:return zS;case 35674:return kS;case 35675:return VS;case 35676:return HS;case 5124:case 35670:return GS;case 35667:case 35671:return WS;case 35668:case 35672:return XS;case 35669:case 35673:return qS;case 5125:return YS;case 36294:return KS;case 36295:return ZS;case 36296:return JS;case 35678:case 36198:case 36298:case 36306:case 35682:return $S;case 35679:case 36299:case 36307:return jS;case 35680:case 36300:case 36308:case 36293:return QS;case 36289:case 36303:case 36311:case 36292:return eM}}function nM(s,e){s.uniform1fv(this.addr,e)}function iM(s,e){let t=Eo(e,this.size,2);s.uniform2fv(this.addr,t)}function sM(s,e){let t=Eo(e,this.size,3);s.uniform3fv(this.addr,t)}function rM(s,e){let t=Eo(e,this.size,4);s.uniform4fv(this.addr,t)}function oM(s,e){let t=Eo(e,this.size,4);s.uniformMatrix2fv(this.addr,!1,t)}function aM(s,e){let t=Eo(e,this.size,9);s.uniformMatrix3fv(this.addr,!1,t)}function lM(s,e){let t=Eo(e,this.size,16);s.uniformMatrix4fv(this.addr,!1,t)}function cM(s,e){s.uniform1iv(this.addr,e)}function uM(s,e){s.uniform2iv(this.addr,e)}function hM(s,e){s.uniform3iv(this.addr,e)}function fM(s,e){s.uniform4iv(this.addr,e)}function dM(s,e){s.uniform1uiv(this.addr,e)}function pM(s,e){s.uniform2uiv(this.addr,e)}function mM(s,e){s.uniform3uiv(this.addr,e)}function gM(s,e){s.uniform4uiv(this.addr,e)}function xM(s,e,t){let n=this.cache,i=e.length,r=bu(t,i);cn(n,r)||(s.uniform1iv(this.addr,r),un(n,r));let o;this.type===s.SAMPLER_2D_SHADOW?o=wu(Rg):o=Ag;for(let a=0;a!==i;++a)t.setTexture2D(e[a]||o,r[a])}function vM(s,e,t){let n=this.cache,i=e.length,r=bu(t,i);cn(n,r)||(s.uniform1iv(this.addr,r),un(n,r));for(let o=0;o!==i;++o)t.setTexture3D(e[o]||Ig,r[o])}function yM(s,e,t){let n=this.cache,i=e.length,r=bu(t,i);cn(n,r)||(s.uniform1iv(this.addr,r),un(n,r));let o;this.type===s.SAMPLER_CUBE_SHADOW?o=wu(Cg):o=Lg;for(let a=0;a!==i;++a)t.setTextureCube(e[a]||o,r[a])}function _M(s,e,t){let n=this.cache,i=e.length,r=bu(t,i);cn(n,r)||(s.uniform1iv(this.addr,r),un(n,r));for(let o=0;o!==i;++o)t.setTexture2DArray(e[o]||Pg,r[o])}function SM(s){switch(s){case 5126:return nM;case 35664:return iM;case 35665:return sM;case 35666:return rM;case 35674:return oM;case 35675:return aM;case 35676:return lM;case 5124:case 35670:return cM;case 35667:case 35671:return uM;case 35668:case 35672:return hM;case 35669:case 35673:return fM;case 5125:return dM;case 36294:return pM;case 36295:return mM;case 36296:return gM;case 35678:case 36198:case 36298:case 36306:case 35682:return xM;case 35679:case 36299:case 36307:return vM;case 35680:case 36300:case 36308:case 36293:return yM;case 36289:case 36303:case 36311:case 36292:return _M}}var zf=class{constructor(e,t,n){this.id=e,this.addr=n,this.cache=[],this.type=t.type,this.setValue=tM(t.type)}},kf=class{constructor(e,t,n){this.id=e,this.addr=n,this.cache=[],this.type=t.type,this.size=t.size,this.setValue=SM(t.type)}},Vf=class{constructor(e){this.id=e,this.seq=[],this.map={}}setValue(e,t,n){let i=this.seq;for(let r=0,o=i.length;r!==o;++r){let a=i[r];a.setValue(e,t[a.id],n)}}},Ff=/(\w+)(\])?(\[|\.)?/g;function hg(s,e){s.seq.push(e),s.map[e.id]=e}function MM(s,e,t){let n=s.name,i=n.length;for(Ff.lastIndex=0;;){let r=Ff.exec(n),o=Ff.lastIndex,a=r[1],l=r[2]==="]",c=r[3];if(l&&(a=a|0),c===void 0||c==="["&&o+2===i){hg(t,c===void 0?new zf(a,s,e):new kf(a,s,e));break}else{let h=t.map[a];h===void 0&&(h=new Vf(a),hg(t,h)),t=h}}}var wo=class{constructor(e,t){this.seq=[],this.map={};let n=e.getProgramParameter(t,e.ACTIVE_UNIFORMS);for(let o=0;o<n;++o){let a=e.getActiveUniform(t,o),l=e.getUniformLocation(t,a.name);MM(a,l,this)}let i=[],r=[];for(let o of this.seq)o.type===e.SAMPLER_2D_SHADOW||o.type===e.SAMPLER_CUBE_SHADOW||o.type===e.SAMPLER_2D_ARRAY_SHADOW?i.push(o):r.push(o);i.length>0&&(this.seq=i.concat(r))}setValue(e,t,n,i){let r=this.map[t];r!==void 0&&r.setValue(e,n,i)}setOptional(e,t,n){let i=t[n];i!==void 0&&this.setValue(e,n,i)}static upload(e,t,n,i){for(let r=0,o=t.length;r!==o;++r){let a=t[r],l=n[a.id];l.needsUpdate!==!1&&a.setValue(e,l.value,i)}}static seqWithValue(e,t){let n=[];for(let i=0,r=e.length;i!==r;++i){let o=e[i];o.id in t&&n.push(o)}return n}};function fg(s,e,t){let n=s.createShader(e);return s.shaderSource(n,t),s.compileShader(n),n}var bM=37297,wM=0;function TM(s,e){let t=s.split(`
`),n=[],i=Math.max(e-6,0),r=Math.min(e+6,t.length);for(let o=i;o<r;o++){let a=o+1;n.push(`${a===e?">":" "} ${a}: ${t[o]}`)}return n.join(`
`)}var dg=new Ge;function EM(s){je._getMatrix(dg,je.workingColorSpace,s);let e=`mat3( ${dg.elements.map(t=>t.toFixed(4))} )`;switch(je.getTransfer(s)){case da:return[e,"LinearTransferOETF"];case xt:return[e,"sRGBTransferOETF"];default:return Ie("WebGLProgram: Unsupported color space: ",s),[e,"LinearTransferOETF"]}}function pg(s,e,t){let n=s.getShaderParameter(e,s.COMPILE_STATUS),r=(s.getShaderInfoLog(e)||"").trim();if(n&&r==="")return"";let o=/ERROR: 0:(\d+)/.exec(r);if(o){let a=parseInt(o[1]);return t.toUpperCase()+`

`+r+`

`+TM(s.getShaderSource(e),a)}else return r}function AM(s,e){let t=EM(e);return[`vec4 ${s}( vec4 value ) {`,`	return ${t[1]}( vec4( ${t[0]} * value.rgb, value.a ) );`,"}"].join(`
`)}var RM={[cf]:"Linear",[uf]:"Reinhard",[hf]:"Cineon",[ff]:"ACESFilmic",[pf]:"AgX",[mf]:"Neutral",[df]:"Custom"};function CM(s,e){let t=RM[e];return t===void 0?(Ie("WebGLProgram: Unsupported toneMapping:",e),"vec3 "+s+"( vec3 color ) { return LinearToneMapping( color ); }"):"vec3 "+s+"( vec3 color ) { return "+t+"ToneMapping( color ); }"}var xu=new N;function PM(){je.getLuminanceCoefficients(xu);let s=xu.x.toFixed(4),e=xu.y.toFixed(4),t=xu.z.toFixed(4);return["float luminance( const in vec3 rgb ) {",`	const vec3 weights = vec3( ${s}, ${e}, ${t} );`,"	return dot( weights, rgb );","}"].join(`
`)}function IM(s){return[s.extensionClipCullDistance?"#extension GL_ANGLE_clip_cull_distance : require":"",s.extensionMultiDraw?"#extension GL_ANGLE_multi_draw : require":""].filter(ja).join(`
`)}function LM(s){let e=[];for(let t in s){let n=s[t];n!==!1&&e.push("#define "+t+" "+n)}return e.join(`
`)}function NM(s,e){let t={},n=s.getProgramParameter(e,s.ACTIVE_ATTRIBUTES);for(let i=0;i<n;i++){let r=s.getActiveAttrib(e,i),o=r.name,a=1;r.type===s.FLOAT_MAT2&&(a=2),r.type===s.FLOAT_MAT3&&(a=3),r.type===s.FLOAT_MAT4&&(a=4),t[o]={type:r.type,location:s.getAttribLocation(e,o),locationSize:a}}return t}function ja(s){return s!==""}function mg(s,e){let t=e.numSpotLightShadows+e.numSpotLightMaps-e.numSpotLightShadowsWithMaps;return s.replace(/NUM_SUN_LIGHTS/g,e.numSunLights).replace(/NUM_DIR_LIGHTS/g,e.numDirLights).replace(/NUM_SPOT_LIGHTS/g,e.numSpotLights).replace(/NUM_SPOT_LIGHT_MAPS/g,e.numSpotLightMaps).replace(/NUM_SPOT_LIGHT_COORDS/g,t).replace(/NUM_RECT_AREA_LIGHTS/g,e.numRectAreaLights).replace(/NUM_POINT_LIGHTS/g,e.numPointLights).replace(/NUM_HEMI_LIGHTS/g,e.numHemiLights).replace(/NUM_SUN_LIGHT_SHADOWS/g,e.numSunLightShadows).replace(/NUM_DIR_LIGHT_SHADOWS/g,e.numDirLightShadows).replace(/NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS/g,e.numSpotLightShadowsWithMaps).replace(/NUM_SPOT_LIGHT_SHADOWS/g,e.numSpotLightShadows).replace(/NUM_POINT_LIGHT_SHADOWS/g,e.numPointLightShadows).replace(/NUM_LIGHT_PROBE_GRIDS/g,e.numLightProbeGrids)}function gg(s,e){return s.replace(/NUM_CLIPPING_PLANES/g,e.numClippingPlanes).replace(/UNION_CLIPPING_PLANES/g,e.numClippingPlanes-e.numClipIntersection)}var DM=/^[ \t]*#include +<([\w\d./]+)>/gm;function Hf(s){return s.replace(DM,UM)}function UM(s,e){let t=$e[e];if(t===void 0)throw new Error("THREE.WebGLProgram: Can not resolve #include <"+e+">");return Hf(t)}var FM=/#pragma unroll_loop_start\s+for\s*\(\s*int\s+i\s*=\s*(\d+)\s*;\s*i\s*<\s*(\d+)\s*;\s*i\s*\+\+\s*\)\s*{([\s\S]+?)}\s+#pragma unroll_loop_end/g;function xg(s){return s.replace(FM,BM)}function BM(s,e,t,n){let i="";for(let r=parseInt(e);r<parseInt(t);r++)i+=n.replace(/\[\s*i\s*\]/g,"[ "+r+" ]").replace(/UNROLLED_LOOP_INDEX/g,r);return i}function vg(s){let e=`precision ${s.precision} float;
	precision ${s.precision} int;
	precision ${s.precision} sampler2D;
	precision ${s.precision} samplerCube;
	precision ${s.precision} sampler3D;
	precision ${s.precision} sampler2DArray;
	precision ${s.precision} sampler2DShadow;
	precision ${s.precision} samplerCubeShadow;
	precision ${s.precision} sampler2DArrayShadow;
	precision ${s.precision} isampler2D;
	precision ${s.precision} isampler3D;
	precision ${s.precision} isamplerCube;
	precision ${s.precision} isampler2DArray;
	precision ${s.precision} usampler2D;
	precision ${s.precision} usampler3D;
	precision ${s.precision} usamplerCube;
	precision ${s.precision} usampler2DArray;
	`;return s.precision==="highp"?e+=`
#define HIGH_PRECISION`:s.precision==="mediump"?e+=`
#define MEDIUM_PRECISION`:s.precision==="lowp"&&(e+=`
#define LOW_PRECISION`),e}var OM={[Oa]:"SHADOWMAP_TYPE_PCF",[xo]:"SHADOWMAP_TYPE_VSM"};function zM(s){return OM[s.shadowMapType]||"SHADOWMAP_TYPE_BASIC"}var kM={[Us]:"ENVMAP_MODE_REFRACTION"};function VM(s){return s.envMap===!1?"ENVMAP_MODE_REFLECTION":kM[s.envMapMode]||"ENVMAP_MODE_REFLECTION"}var HM={[lf]:"ENVMAP_BLENDING_MULTIPLY",[Dm]:"ENVMAP_BLENDING_MIX",[Um]:"ENVMAP_BLENDING_ADD"};function GM(s){return s.envMap===!1?"ENVMAP_BLENDING_NONE":HM[s.combine]||"ENVMAP_BLENDING_NONE"}function WM(s,e,t,n){let i=s.getContext(),r=t.defines,o=t.vertexShader,a=t.fragmentShader,l=zM(t),c=t.envMapPMREM===!0?"ENVMAP_TYPE_PMREM":"ENVMAP_TYPE_CUBE",u=VM(t),h=GM(t),f=IM(t),d=LM(r),m=i.createProgram(),x,p,g=t.glslVersion?"#version "+t.glslVersion+`
`:"";t.isRawShaderMaterial?(x=["#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,d].filter(ja).join(`
`),x.length>0&&(x+=`
`),p=["#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,d].filter(ja).join(`
`),p.length>0&&(p+=`
`)):(x=[vg(t),"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,d,t.extensionClipCullDistance?"#define USE_CLIP_DISTANCE":"",t.batching?"#define USE_BATCHING":"",t.batchingColor?"#define USE_BATCHING_COLOR":"",t.instancing?"#define USE_INSTANCING":"",t.instancingColor?"#define USE_INSTANCING_COLOR":"",t.instancingMorph?"#define USE_INSTANCING_MORPH":"",t.useFog&&t.fog?"#define USE_FOG":"",t.useFog&&t.fogExp2?"#define FOG_EXP2":"",t.map?"#define USE_MAP":"",t.envMap?"#define USE_ENVMAP":"",t.envMap?"#define "+u:"",t.lightMap?"#define USE_LIGHTMAP":"",t.aoMap?"#define USE_AOMAP":"",t.bumpMap?"#define USE_BUMPMAP":"",t.normalMap?"#define USE_NORMALMAP":"",t.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",t.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",t.displacementMap?"#define USE_DISPLACEMENTMAP":"",t.emissiveMap?"#define USE_EMISSIVEMAP":"",t.anisotropy?"#define USE_ANISOTROPY":"",t.anisotropyMap?"#define USE_ANISOTROPYMAP":"",t.clearcoatMap?"#define USE_CLEARCOATMAP":"",t.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",t.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",t.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",t.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",t.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",t.specularMap?"#define USE_SPECULARMAP":"",t.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",t.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",t.roughnessMap?"#define USE_ROUGHNESSMAP":"",t.metalnessMap?"#define USE_METALNESSMAP":"",t.alphaMap?"#define USE_ALPHAMAP":"",t.alphaHash?"#define USE_ALPHAHASH":"",t.transmission?"#define USE_TRANSMISSION":"",t.transmissionMap?"#define USE_TRANSMISSIONMAP":"",t.thicknessMap?"#define USE_THICKNESSMAP":"",t.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",t.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",t.mapUv?"#define MAP_UV "+t.mapUv:"",t.alphaMapUv?"#define ALPHAMAP_UV "+t.alphaMapUv:"",t.lightMapUv?"#define LIGHTMAP_UV "+t.lightMapUv:"",t.aoMapUv?"#define AOMAP_UV "+t.aoMapUv:"",t.emissiveMapUv?"#define EMISSIVEMAP_UV "+t.emissiveMapUv:"",t.bumpMapUv?"#define BUMPMAP_UV "+t.bumpMapUv:"",t.normalMapUv?"#define NORMALMAP_UV "+t.normalMapUv:"",t.displacementMapUv?"#define DISPLACEMENTMAP_UV "+t.displacementMapUv:"",t.metalnessMapUv?"#define METALNESSMAP_UV "+t.metalnessMapUv:"",t.roughnessMapUv?"#define ROUGHNESSMAP_UV "+t.roughnessMapUv:"",t.anisotropyMapUv?"#define ANISOTROPYMAP_UV "+t.anisotropyMapUv:"",t.clearcoatMapUv?"#define CLEARCOATMAP_UV "+t.clearcoatMapUv:"",t.clearcoatNormalMapUv?"#define CLEARCOAT_NORMALMAP_UV "+t.clearcoatNormalMapUv:"",t.clearcoatRoughnessMapUv?"#define CLEARCOAT_ROUGHNESSMAP_UV "+t.clearcoatRoughnessMapUv:"",t.diffuseRoughnessMapUv?"#define DIFFUSE_ROUGHNESSMAP_UV "+t.diffuseRoughnessMapUv:"",t.iridescenceMapUv?"#define IRIDESCENCEMAP_UV "+t.iridescenceMapUv:"",t.iridescenceThicknessMapUv?"#define IRIDESCENCE_THICKNESSMAP_UV "+t.iridescenceThicknessMapUv:"",t.sheenColorMapUv?"#define SHEEN_COLORMAP_UV "+t.sheenColorMapUv:"",t.sheenRoughnessMapUv?"#define SHEEN_ROUGHNESSMAP_UV "+t.sheenRoughnessMapUv:"",t.specularMapUv?"#define SPECULARMAP_UV "+t.specularMapUv:"",t.specularColorMapUv?"#define SPECULAR_COLORMAP_UV "+t.specularColorMapUv:"",t.specularIntensityMapUv?"#define SPECULAR_INTENSITYMAP_UV "+t.specularIntensityMapUv:"",t.transmissionMapUv?"#define TRANSMISSIONMAP_UV "+t.transmissionMapUv:"",t.thicknessMapUv?"#define THICKNESSMAP_UV "+t.thicknessMapUv:"",t.vertexTangents&&t.flatShading===!1?"#define USE_TANGENT":"",t.vertexNormals?"#define HAS_NORMAL":"",t.vertexColors?"#define USE_COLOR":"",t.vertexAlphas?"#define USE_COLOR_ALPHA":"",t.vertexUv1s?"#define USE_UV1":"",t.vertexUv2s?"#define USE_UV2":"",t.vertexUv3s?"#define USE_UV3":"",t.pointsUvs?"#define USE_POINTS_UV":"",t.flatShading?"#define FLAT_SHADED":"",t.skinning?"#define USE_SKINNING":"",t.morphTargets?"#define USE_MORPHTARGETS":"",t.morphNormals&&t.flatShading===!1?"#define USE_MORPHNORMALS":"",t.morphColors?"#define USE_MORPHCOLORS":"",t.morphTargetsCount>0?"#define MORPHTARGETS_TEXTURE_STRIDE "+t.morphTextureStride:"",t.morphTargetsCount>0?"#define MORPHTARGETS_COUNT "+t.morphTargetsCount:"",t.doubleSided?"#define DOUBLE_SIDED":"",t.flipSided?"#define FLIP_SIDED":"",t.shadowMapEnabled?"#define USE_SHADOWMAP":"",t.shadowMapEnabled?"#define "+l:"",t.sizeAttenuation?"#define USE_SIZEATTENUATION":"",t.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",t.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 modelMatrix;","uniform mat4 modelViewMatrix;","uniform mat4 projectionMatrix;","uniform mat4 viewMatrix;","uniform mat3 normalMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;","#ifdef USE_INSTANCING","	attribute mat4 instanceMatrix;","#endif","#ifdef USE_INSTANCING_COLOR","	attribute vec3 instanceColor;","#endif","#ifdef USE_INSTANCING_MORPH","	uniform sampler2D morphTexture;","#endif","attribute vec3 position;","attribute vec3 normal;","attribute vec2 uv;","#ifdef USE_UV1","	attribute vec2 uv1;","#endif","#ifdef USE_UV2","	attribute vec2 uv2;","#endif","#ifdef USE_UV3","	attribute vec2 uv3;","#endif","#ifdef USE_TANGENT","	attribute vec4 tangent;","#endif","#if defined( USE_COLOR_ALPHA )","	attribute vec4 color;","#elif defined( USE_COLOR )","	attribute vec3 color;","#endif","#ifdef USE_SKINNING","	attribute vec4 skinIndex;","	attribute vec4 skinWeight;","#endif",`
`].filter(ja).join(`
`),p=[vg(t),"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,d,t.useFog&&t.fog?"#define USE_FOG":"",t.useFog&&t.fogExp2?"#define FOG_EXP2":"",t.alphaToCoverage?"#define ALPHA_TO_COVERAGE":"",t.map?"#define USE_MAP":"",t.matcap?"#define USE_MATCAP":"",t.envMap?"#define USE_ENVMAP":"",t.envMap?"#define "+c:"",t.envMap?"#define "+u:"",t.envMap?"#define "+h:"",t.envMapPMREM?"#define ENVMAP_MAX_LOD "+t.envMapMaxLod+".0":"",t.envMapPMREM?"#define ENVMAP_SIZE "+t.envMapSize+".0":"",t.lightMap?"#define USE_LIGHTMAP":"",t.aoMap?"#define USE_AOMAP":"",t.bumpMap?"#define USE_BUMPMAP":"",t.normalMap?"#define USE_NORMALMAP":"",t.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",t.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",t.packedNormalMap?"#define USE_PACKED_NORMALMAP":"",t.emissiveMap?"#define USE_EMISSIVEMAP":"",t.anisotropy?"#define USE_ANISOTROPY":"",t.anisotropyMap?"#define USE_ANISOTROPYMAP":"",t.clearcoat?"#define USE_CLEARCOAT":"",t.clearcoatMap?"#define USE_CLEARCOATMAP":"",t.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",t.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",t.diffuseRoughness?"#define USE_DIFFUSE_ROUGHNESS":"",t.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",t.dispersion?"#define USE_DISPERSION":"",t.retroreflection?"#define USE_RETROREFLECTION":"",t.iridescence?"#define USE_IRIDESCENCE":"",t.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",t.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",t.specularMap?"#define USE_SPECULARMAP":"",t.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",t.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",t.roughnessMap?"#define USE_ROUGHNESSMAP":"",t.metalnessMap?"#define USE_METALNESSMAP":"",t.alphaMap?"#define USE_ALPHAMAP":"",t.alphaTest?"#define USE_ALPHATEST":"",t.alphaHash?"#define USE_ALPHAHASH":"",t.sheen?"#define USE_SHEEN":"",t.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",t.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",t.transmission?"#define USE_TRANSMISSION":"",t.transmissionMap?"#define USE_TRANSMISSIONMAP":"",t.thicknessMap?"#define USE_THICKNESSMAP":"",t.vertexTangents&&t.flatShading===!1?"#define USE_TANGENT":"",t.vertexColors||t.instancingColor?"#define USE_COLOR":"",t.vertexAlphas||t.batchingColor?"#define USE_COLOR_ALPHA":"",t.vertexUv1s?"#define USE_UV1":"",t.vertexUv2s?"#define USE_UV2":"",t.vertexUv3s?"#define USE_UV3":"",t.pointsUvs?"#define USE_POINTS_UV":"",t.gradientMap?"#define USE_GRADIENTMAP":"",t.flatShading?"#define FLAT_SHADED":"",t.doubleSided?"#define DOUBLE_SIDED":"",t.flipSided?"#define FLIP_SIDED":"",t.shadowMapEnabled?"#define USE_SHADOWMAP":"",t.shadowMapEnabled?"#define "+l:"",t.premultipliedAlpha?"#define PREMULTIPLIED_ALPHA":"",t.decodeVideoTexture?"#define DECODE_VIDEO_TEXTURE":"",t.decodeVideoTextureEmissive?"#define DECODE_VIDEO_TEXTURE_EMISSIVE":"",t.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",t.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 viewMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;",t.toneMapping!==zi?"#define TONE_MAPPING":"",t.toneMapping!==zi?$e.tonemapping_pars_fragment:"",t.toneMapping!==zi?CM("toneMapping",t.toneMapping):"",t.dithering?"#define DITHERING":"",t.opaque?"#define OPAQUE":"",$e.colorspace_pars_fragment,AM("linearToOutputTexel",t.outputColorSpace),PM(),t.useDepthPacking?"#define DEPTH_PACKING "+t.depthPacking:"",`
`].filter(ja).join(`
`)),o=Hf(o),o=mg(o,t),o=gg(o,t),a=Hf(a),a=mg(a,t),a=gg(a,t),o=xg(o),a=xg(a),t.isRawShaderMaterial!==!0&&(g=`#version 300 es
`,x=[f,"#define attribute in","#define varying out","#define texture2D texture"].join(`
`)+`
`+x,p=["#define varying in",t.glslVersion===Rf?"":"layout(location = 0) out highp vec4 pc_fragColor;",t.glslVersion===Rf?"":"#define gl_FragColor pc_fragColor","#define gl_FragDepthEXT gl_FragDepth","#define texture2D texture","#define textureCube texture","#define texture2DProj textureProj","#define texture2DLodEXT textureLod","#define texture2DProjLodEXT textureProjLod","#define textureCubeLodEXT textureLod","#define texture2DGradEXT textureGrad","#define texture2DProjGradEXT textureProjGrad","#define textureCubeGradEXT textureGrad"].join(`
`)+`
`+p);let y=g+x+o,S=g+p+a,_=fg(i,i.VERTEX_SHADER,y),w=fg(i,i.FRAGMENT_SHADER,S);i.attachShader(m,_),i.attachShader(m,w),t.index0AttributeName!==void 0?i.bindAttribLocation(m,0,t.index0AttributeName):t.hasPositionAttribute===!0&&i.bindAttribLocation(m,0,"position"),i.linkProgram(m);function b(T){if(s.debug.checkShaderErrors){let C=i.getProgramInfoLog(m)||"",P=i.getShaderInfoLog(_)||"",I=i.getShaderInfoLog(w)||"",D=C.trim(),B=P.trim(),k=I.trim(),V=!0,Z=!0;if(i.getProgramParameter(m,i.LINK_STATUS)===!1)if(V=!1,typeof s.debug.onShaderError=="function")s.debug.onShaderError(i,m,_,w);else{let U=pg(i,_,"vertex"),G=pg(i,w,"fragment");ze("WebGLProgram: Shader Error "+i.getError()+" - VALIDATE_STATUS "+i.getProgramParameter(m,i.VALIDATE_STATUS)+`

Material Name: `+T.name+`
Material Type: `+T.type+`

Program Info Log: `+D+`
`+U+`
`+G)}else D!==""?Ie("WebGLProgram: Program Info Log:",D):(B===""||k==="")&&(Z=!1);Z&&(T.diagnostics={runnable:V,programLog:D,vertexShader:{log:B,prefix:x},fragmentShader:{log:k,prefix:p}})}i.deleteShader(_),i.deleteShader(w),v=new wo(i,m),M=NM(i,m)}let v;this.getUniforms=function(){return v===void 0&&b(this),v};let M;this.getAttributes=function(){return M===void 0&&b(this),M};let A=t.rendererExtensionParallelShaderCompile===!1;return this.isReady=function(){return A===!1&&(A=i.getProgramParameter(m,bM)),A},this.destroy=function(){n.releaseStatesOfProgram(this),i.deleteProgram(m),this.program=void 0},this.type=t.shaderType,this.name=t.shaderName,this.id=wM++,this.cacheKey=e,this.usedTimes=1,this.program=m,this.vertexShader=_,this.fragmentShader=w,this}var XM=0,Gf=class{constructor(){this.shaderCache=new Map,this.materialCache=new Map}update(e,t,n){let i=this._getShaderCacheForMaterial(e);return i.has(t)===!1&&(i.add(t),t.usedTimes++),i.has(n)===!1&&(i.add(n),n.usedTimes++),this}remove(e){let t=this.materialCache.get(e);for(let n of t)n.usedTimes--,n.usedTimes===0&&this.shaderCache.delete(n.code);return this.materialCache.delete(e),this}getVertexShaderStage(e){return this._getShaderStage(e.vertexShader)}getFragmentShaderStage(e){return this._getShaderStage(e.fragmentShader)}dispose(){this.shaderCache.clear(),this.materialCache.clear()}_getShaderCacheForMaterial(e){let t=this.materialCache,n=t.get(e);return n===void 0&&(n=new Set,t.set(e,n)),n}_getShaderStage(e){let t=this.shaderCache,n=t.get(e);return n===void 0&&(n=new Wf(e),t.set(e,n)),n}},Wf=class{constructor(e){this.id=XM++,this.code=e,this.usedTimes=0}};function qM(s){return s===Fs||s===Ya||s===Ka}function YM(s,e,t,n,i,r){let o=new ga,a=new Gf,l=new Set,c=[],u=new Map,h=n.logarithmicDepthBuffer,f={MeshDepthMaterial:"depth",MeshDistanceMaterial:"distance",MeshNormalMaterial:"normal",MeshBasicMaterial:"basic",MeshLambertMaterial:"lambert",MeshPhongMaterial:"phong",MeshToonMaterial:"toon",MeshStandardMaterial:"physical",MeshPhysicalMaterial:"physical",MeshMatcapMaterial:"matcap",LineBasicMaterial:"basic",LineDashedMaterial:"dashed",PointsMaterial:"points",ShadowMaterial:"shadow",SpriteMaterial:"sprite"};function d(v){return l.add(v),v===0?"uv":`uv${v}`}function m(v,M,A,T,C,P){let I=T.fog,D=C.geometry,B=v.isMeshStandardMaterial||v.isMeshLambertMaterial||v.isMeshPhongMaterial?T.environment:null,k=v.isMeshStandardMaterial||v.isMeshLambertMaterial&&!v.envMap||v.isMeshPhongMaterial&&!v.envMap,V=e.get(v.envMap||B,k),Z=f[v.type],U=n.precision;v.precision!==null&&(U=n.getMaxPrecision(v.precision),U!==v.precision&&Ie("WebGLProgram.getParameters:",v.precision,"not supported, using",U,"instead."));let G=D.morphAttributes.position||D.morphAttributes.normal||D.morphAttributes.color,H=G!==void 0?G.length:0,J=0;D.morphAttributes.position!==void 0&&(J=1),D.morphAttributes.normal!==void 0&&(J=2),D.morphAttributes.color!==void 0&&(J=3);let oe,Y,ae,ge;if(Z){let ye=Gi[Z];oe=ye.vertexShader,Y=ye.fragmentShader}else{oe=v.vertexShader,Y=v.fragmentShader;let ye=a.getVertexShaderStage(v),Je=a.getFragmentShaderStage(v);a.update(v,ye,Je),ae=ye.id,ge=Je.id}let we=s.getRenderTarget(),ce=s.state.buffers.depth.getReversed(),Ve=C.isInstancedMesh===!0,Vt=C.isBatchedMesh===!0,Ue=!!v.map,ct=!!v.matcap,Ut=!!V,st=Ut&&V.isPMREMTexture===!0,gn=!!v.aoMap,Ht=!!v.lightMap,si=!!v.bumpMap&&v.wireframe===!1,Ft=!!v.normalMap,xi=!!v.displacementMap,xn=!!v.emissiveMap,Kn=!!v.metalnessMap,ri=!!v.roughnessMap,oi=v.anisotropy>0,z=v.clearcoat>0,ai=v.diffuseRoughness>0,Bt=v.dispersion>0,Ot=v.retroreflectivity>0,fe=v.iridescence>0,tn=v.sheen>0,Be=v.transmission>0,Xe=oi&&!!v.anisotropyMap,L=z&&!!v.clearcoatMap,E=z&&!!v.clearcoatNormalMap,W=z&&!!v.clearcoatRoughnessMap,ie=ai&&!!v.diffuseRoughnessMap,ee=fe&&!!v.iridescenceMap,ue=fe&&!!v.iridescenceThicknessMap,de=tn&&!!v.sheenColorMap,j=tn&&!!v.sheenRoughnessMap,Q=!!v.specularMap,he=!!v.specularColorMap,be=!!v.specularIntensityMap,F=Be&&!!v.transmissionMap,$=Be&&!!v.thicknessMap,se=!!v.gradientMap,le=!!v.alphaMap,xe=v.alphaTest>0,ve=!!v.alphaHash,Oe=!!v.extensions,re=zi;v.toneMapped&&(we===null||we.isXRRenderTarget===!0)&&(re=s.toneMapping);let Ze=st?V.isCompressedCubeTexture?V.image[0].mipmaps:V.mipmaps:null,Re={shaderID:Z,shaderType:v.type,shaderName:v.name,vertexShader:oe,fragmentShader:Y,defines:v.defines,customVertexShaderID:ae,customFragmentShaderID:ge,isRawShaderMaterial:v.isRawShaderMaterial===!0,glslVersion:v.glslVersion,precision:U,batching:Vt,batchingColor:Vt&&C._colorsTexture!==null,instancing:Ve,instancingColor:Ve&&C.instanceColor!==null,instancingMorph:Ve&&C.morphTexture!==null,outputColorSpace:we===null?s.outputColorSpace:we.isXRRenderTarget===!0?we.texture.colorSpace:je.workingColorSpace,alphaToCoverage:!!v.alphaToCoverage,map:Ue,matcap:ct,envMap:Ut,envMapMode:Ut&&V.mapping,envMapPMREM:st,envMapMaxLod:st?Ze.length-1:null,envMapSize:st?Ze[0].width:null,aoMap:gn,lightMap:Ht,bumpMap:si,normalMap:Ft,displacementMap:xi,emissiveMap:xn,normalMapObjectSpace:Ft&&v.normalMapType===Vm,normalMapTangentSpace:Ft&&v.normalMapType===pu,packedNormalMap:Ft&&v.normalMapType===pu&&qM(v.normalMap.format),metalnessMap:Kn,roughnessMap:ri,anisotropy:oi,anisotropyMap:Xe,clearcoat:z,clearcoatMap:L,clearcoatNormalMap:E,clearcoatRoughnessMap:W,diffuseRoughness:ai,diffuseRoughnessMap:ie,dispersion:Bt,retroreflection:Ot,iridescence:fe,iridescenceMap:ee,iridescenceThicknessMap:ue,sheen:tn,sheenColorMap:de,sheenRoughnessMap:j,specularMap:Q,specularColorMap:he,specularIntensityMap:be,transmission:Be,transmissionMap:F,thicknessMap:$,gradientMap:se,opaque:v.transparent===!1&&v.blending===Ns&&v.alphaToCoverage===!1,alphaMap:le,alphaTest:xe,alphaHash:ve,combine:v.combine,mapUv:Ue&&d(v.map.channel),aoMapUv:gn&&d(v.aoMap.channel),lightMapUv:Ht&&d(v.lightMap.channel),bumpMapUv:si&&d(v.bumpMap.channel),normalMapUv:Ft&&d(v.normalMap.channel),displacementMapUv:xi&&d(v.displacementMap.channel),emissiveMapUv:xn&&d(v.emissiveMap.channel),metalnessMapUv:Kn&&d(v.metalnessMap.channel),roughnessMapUv:ri&&d(v.roughnessMap.channel),anisotropyMapUv:Xe&&d(v.anisotropyMap.channel),clearcoatMapUv:L&&d(v.clearcoatMap.channel),clearcoatNormalMapUv:E&&d(v.clearcoatNormalMap.channel),clearcoatRoughnessMapUv:W&&d(v.clearcoatRoughnessMap.channel),diffuseRoughnessMapUv:ie&&d(v.diffuseRoughnessMap.channel),iridescenceMapUv:ee&&d(v.iridescenceMap.channel),iridescenceThicknessMapUv:ue&&d(v.iridescenceThicknessMap.channel),sheenColorMapUv:de&&d(v.sheenColorMap.channel),sheenRoughnessMapUv:j&&d(v.sheenRoughnessMap.channel),specularMapUv:Q&&d(v.specularMap.channel),specularColorMapUv:he&&d(v.specularColorMap.channel),specularIntensityMapUv:be&&d(v.specularIntensityMap.channel),transmissionMapUv:F&&d(v.transmissionMap.channel),thicknessMapUv:$&&d(v.thicknessMap.channel),alphaMapUv:le&&d(v.alphaMap.channel),vertexTangents:!!D.attributes.tangent&&(Ft||oi),vertexNormals:!!D.attributes.normal,vertexColors:v.vertexColors,vertexAlphas:v.vertexColors===!0&&!!D.attributes.color&&D.attributes.color.itemSize===4,pointsUvs:C.isPoints===!0&&!!D.attributes.uv&&(Ue||le),fog:!!I,useFog:v.fog===!0,fogExp2:!!I&&I.isFogExp2,flatShading:v.wireframe===!1&&(v.flatShading===!0||D.attributes.normal===void 0&&Ft===!1&&(v.isMeshLambertMaterial||v.isMeshPhongMaterial||v.isMeshStandardMaterial||v.isMeshPhysicalMaterial)),sizeAttenuation:v.sizeAttenuation===!0,logarithmicDepthBuffer:h,reversedDepthBuffer:ce,skinning:C.isSkinnedMesh===!0,hasPositionAttribute:D.attributes.position!==void 0,morphTargets:D.morphAttributes.position!==void 0,morphNormals:D.morphAttributes.normal!==void 0,morphColors:D.morphAttributes.color!==void 0,morphTargetsCount:H,morphTextureStride:J,numSunLights:M.sun.length,numDirLights:M.directional.length,numPointLights:M.point.length,numSpotLights:M.spot.length,numSpotLightMaps:M.spotLightMap.length,numRectAreaLights:M.rectArea.length,numHemiLights:M.hemi.length,numSunLightShadows:M.sunShadowMap.length,numDirLightShadows:M.directionalShadowMap.length,numPointLightShadows:M.pointShadowMap.length,numSpotLightShadows:M.spotShadowMap.length,numSpotLightShadowsWithMaps:M.numSpotLightShadowsWithMaps,numLightProbeGrids:P.filter(ye=>ye.texture!==null).length,numClippingPlanes:r.numPlanes,numClipIntersection:r.numIntersection,dithering:v.dithering,shadowMapEnabled:s.shadowMap.enabled&&A.length>0,shadowMapType:s.shadowMap.type,toneMapping:re,decodeVideoTexture:Ue&&v.map.isVideoTexture===!0&&je.getTransfer(v.map.colorSpace)===xt,decodeVideoTextureEmissive:xn&&v.emissiveMap.isVideoTexture===!0&&je.getTransfer(v.emissiveMap.colorSpace)===xt,premultipliedAlpha:v.premultipliedAlpha,doubleSided:v.side===at,flipSided:v.side===ln,useDepthPacking:v.depthPacking>=0,depthPacking:v.depthPacking||0,index0AttributeName:v.index0AttributeName,extensionClipCullDistance:Oe&&v.extensions.clipCullDistance===!0&&t.has("WEBGL_clip_cull_distance"),extensionMultiDraw:(Oe&&v.extensions.multiDraw===!0||Vt)&&t.has("WEBGL_multi_draw"),rendererExtensionParallelShaderCompile:t.has("KHR_parallel_shader_compile"),customProgramCacheKey:v.customProgramCacheKey()};return Re.vertexUv1s=l.has(1),Re.vertexUv2s=l.has(2),Re.vertexUv3s=l.has(3),l.clear(),Re}function x(v){let M=[];if(v.shaderID?M.push(v.shaderID):(M.push(v.customVertexShaderID),M.push(v.customFragmentShaderID)),v.defines!==void 0)for(let A in v.defines)M.push(A),M.push(v.defines[A]);return v.isRawShaderMaterial===!1&&(p(M,v),g(M,v)),M.push(v.customProgramCacheKey),M.join()}function p(v,M){v.push(M.precision),v.push(M.outputColorSpace),v.push(M.envMapMode),v.push(M.envMapPMREM),v.push(M.envMapMaxLod),v.push(M.envMapSize),v.push(M.mapUv),v.push(M.alphaMapUv),v.push(M.lightMapUv),v.push(M.aoMapUv),v.push(M.bumpMapUv),v.push(M.normalMapUv),v.push(M.displacementMapUv),v.push(M.emissiveMapUv),v.push(M.metalnessMapUv),v.push(M.roughnessMapUv),v.push(M.anisotropyMapUv),v.push(M.clearcoatMapUv),v.push(M.clearcoatNormalMapUv),v.push(M.clearcoatRoughnessMapUv),v.push(M.diffuseRoughnessMapUv),v.push(M.iridescenceMapUv),v.push(M.iridescenceThicknessMapUv),v.push(M.sheenColorMapUv),v.push(M.sheenRoughnessMapUv),v.push(M.specularMapUv),v.push(M.specularColorMapUv),v.push(M.specularIntensityMapUv),v.push(M.transmissionMapUv),v.push(M.thicknessMapUv),v.push(M.combine),v.push(M.fogExp2),v.push(M.sizeAttenuation),v.push(M.morphTargetsCount),v.push(M.numSunLights),v.push(M.numDirLights),v.push(M.numPointLights),v.push(M.numSpotLights),v.push(M.numSpotLightMaps),v.push(M.numHemiLights),v.push(M.numRectAreaLights),v.push(M.numSunLightShadows),v.push(M.numDirLightShadows),v.push(M.numPointLightShadows),v.push(M.numSpotLightShadows),v.push(M.numSpotLightShadowsWithMaps),v.push(M.numLightProbeGrids),v.push(M.shadowMapType),v.push(M.toneMapping),v.push(M.numClippingPlanes),v.push(M.numClipIntersection),v.push(M.depthPacking)}function g(v,M){o.disableAll(),M.instancing&&o.enable(0),M.instancingColor&&o.enable(1),M.instancingMorph&&o.enable(2),M.matcap&&o.enable(3),M.envMap&&o.enable(4),M.normalMapObjectSpace&&o.enable(5),M.normalMapTangentSpace&&o.enable(6),M.clearcoat&&o.enable(7),M.iridescence&&o.enable(8),M.alphaTest&&o.enable(9),M.vertexColors&&o.enable(10),M.vertexAlphas&&o.enable(11),M.vertexUv1s&&o.enable(12),M.vertexUv2s&&o.enable(13),M.vertexUv3s&&o.enable(14),M.vertexTangents&&o.enable(15),M.anisotropy&&o.enable(16),M.alphaHash&&o.enable(17),M.batching&&o.enable(18),M.dispersion&&o.enable(19),M.retroreflection&&o.enable(24),M.diffuseRoughness&&o.enable(25),M.batchingColor&&o.enable(20),M.gradientMap&&o.enable(21),M.packedNormalMap&&o.enable(22),M.vertexNormals&&o.enable(23),v.push(o.mask),o.disableAll(),M.fog&&o.enable(0),M.useFog&&o.enable(1),M.flatShading&&o.enable(2),M.logarithmicDepthBuffer&&o.enable(3),M.reversedDepthBuffer&&o.enable(4),M.skinning&&o.enable(5),M.morphTargets&&o.enable(6),M.morphNormals&&o.enable(7),M.morphColors&&o.enable(8),M.premultipliedAlpha&&o.enable(9),M.shadowMapEnabled&&o.enable(10),M.doubleSided&&o.enable(11),M.flipSided&&o.enable(12),M.useDepthPacking&&o.enable(13),M.dithering&&o.enable(14),M.transmission&&o.enable(15),M.sheen&&o.enable(16),M.opaque&&o.enable(17),M.pointsUvs&&o.enable(18),M.decodeVideoTexture&&o.enable(19),M.decodeVideoTextureEmissive&&o.enable(20),M.alphaToCoverage&&o.enable(21),M.numLightProbeGrids>0&&o.enable(22),M.hasPositionAttribute&&o.enable(23),v.push(o.mask)}function y(v){let M=f[v.type],A;if(M){let T=Gi[M];A=Qm.clone(T.uniforms)}else A=v.uniforms;return A}function S(v,M){let A=u.get(M);return A!==void 0?++A.usedTimes:(A=new WM(s,M,v,i),c.push(A),u.set(M,A)),A}function _(v){if(--v.usedTimes===0){let M=c.indexOf(v);c[M]=c[c.length-1],c.pop(),u.delete(v.cacheKey),v.destroy()}}function w(v){a.remove(v)}function b(){a.dispose()}return{getParameters:m,getProgramCacheKey:x,getUniforms:y,acquireProgram:S,releaseProgram:_,releaseShaderCache:w,programs:c,dispose:b}}function KM(){let s=new WeakMap;function e(o){return s.has(o)}function t(o){let a=s.get(o);return a===void 0&&(a={},s.set(o,a)),a}function n(o){s.delete(o)}function i(o,a,l){s.get(o)[a]=l}function r(){s=new WeakMap}return{has:e,get:t,remove:n,update:i,dispose:r}}function ZM(s,e){return s.groupOrder!==e.groupOrder?s.groupOrder-e.groupOrder:s.renderOrder!==e.renderOrder?s.renderOrder-e.renderOrder:s.material.id!==e.material.id?s.material.id-e.material.id:s.materialVariant!==e.materialVariant?s.materialVariant-e.materialVariant:s.z!==e.z?s.z-e.z:s.id-e.id}function yg(s,e){return s.groupOrder!==e.groupOrder?s.groupOrder-e.groupOrder:s.renderOrder!==e.renderOrder?s.renderOrder-e.renderOrder:s.z!==e.z?e.z-s.z:s.id-e.id}function _g(){let s=[],e=0,t=[],n=[],i=[];function r(){e=0,t.length=0,n.length=0,i.length=0}function o(f){let d=0;return f.isInstancedMesh&&(d+=2),f.isSkinnedMesh&&(d+=1),d}function a(f,d,m,x,p,g){let y=s[e];return y===void 0?(y={id:f.id,object:f,geometry:d,material:m,materialVariant:o(f),groupOrder:x,renderOrder:f.renderOrder,z:p,group:g},s[e]=y):(y.id=f.id,y.object=f,y.geometry=d,y.material=m,y.materialVariant=o(f),y.groupOrder=x,y.renderOrder=f.renderOrder,y.z=p,y.group=g),e++,y}function l(f,d,m,x,p,g,y){y.reversedDepth===!0&&(p=-p);let S=a(f,d,m,x,p,g);m.transmission>0?n.push(S):m.transparent===!0?i.push(S):t.push(S)}function c(f,d,m,x,p,g){let y=a(f,d,m,x,p,g);m.transmission>0?n.unshift(y):m.transparent===!0?i.unshift(y):t.unshift(y)}function u(f,d){t.length>1&&t.sort(f||ZM),n.length>1&&n.sort(d||yg),i.length>1&&i.sort(d||yg)}function h(){for(let f=e,d=s.length;f<d;f++){let m=s[f];if(m.id===null)break;m.id=null,m.object=null,m.geometry=null,m.material=null,m.group=null}}return{opaque:t,transmissive:n,transparent:i,init:r,push:l,unshift:c,finish:h,sort:u}}function JM(){let s=new WeakMap;function e(n,i){let r=s.get(n),o;return r===void 0?(o=new _g,s.set(n,[o])):i>=r.length?(o=new _g,r.push(o)):o=r[i],o}function t(){s=new WeakMap}return{get:e,dispose:t}}function $M(){let s={};return{get:function(e){if(s[e.id]!==void 0)return s[e.id];let t;switch(e.type){case"SunLight":case"DirectionalLight":t={direction:new N,color:new Ne};break;case"SpotLight":t={position:new N,direction:new N,color:new Ne,distance:0,coneCos:0,penumbraCos:0,decay:0};break;case"PointLight":t={position:new N,color:new Ne,distance:0,decay:0};break;case"HemisphereLight":t={direction:new N,skyColor:new Ne,groundColor:new Ne};break;case"RectAreaLight":t={color:new Ne,position:new N,halfWidth:new N,halfHeight:new N};break}return s[e.id]=t,t}}}function jM(){let s={};return{get:function(e){if(s[e.id]!==void 0)return s[e.id];let t;switch(e.type){case"SunLight":case"DirectionalLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Ce};break;case"SpotLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Ce};break;case"PointLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Ce,shadowCameraNear:1,shadowCameraFar:1e3};break}return s[e.id]=t,t}}}var QM=0;function eb(s,e){return(e.castShadow?2:0)-(s.castShadow?2:0)+(e.map?1:0)-(s.map?1:0)}function tb(s){let e=new $M,t=jM(),n={version:0,hash:{sunLength:-1,directionalLength:-1,pointLength:-1,spotLength:-1,rectAreaLength:-1,hemiLength:-1,numSunShadows:-1,numDirectionalShadows:-1,numPointShadows:-1,numSpotShadows:-1,numSpotMaps:-1},ambient:[0,0,0],sun:[],sunShadow:[],sunShadowMap:[],sunShadowMatrix:[],sunShadowCascade:[],directional:[],directionalShadow:[],directionalShadowMap:[],directionalShadowMatrix:[],spot:[],spotLightMap:[],spotShadow:[],spotShadowMap:[],spotLightMatrix:[],rectArea:[],rectAreaLTC1:null,rectAreaLTC2:null,point:[],pointShadow:[],pointShadowMap:[],pointShadowMatrix:[],hemi:[],numSpotLightShadowsWithMaps:0},i=new N,r=new Me,o=new Me;function a(c){let u=0,h=0,f=0,d=0,m=0,x=0,p=0,g=0,y=0,S=0,_=0,w=0,b=0,v=0,M=0,A=0;c.sort(eb);for(let C=0,P=c.length;C<P;C++){let I=c[C],D=I.color,B=I.intensity,k=I.distance,V=null;if(I.shadow&&I.shadow.map&&(I.shadow.map.texture.format===Fs?V=I.shadow.map.texture:V=I.shadow.map.depthTexture||I.shadow.map.texture),I.isAmbientLight)u+=D.r*B,h+=D.g*B,f+=D.b*B;else if(I.isSunLight){let Z=e.get(I);if(Z.color.copy(I.color).multiplyScalar(I.intensity),I.castShadow){let U=I.shadow,G=t.get(I);G.shadowIntensity=U.intensity,G.shadowBias=U.bias,G.shadowNormalBias=U.normalBias,G.shadowRadius=U.radius,G.shadowMapSize.copy(U.mapSize).multiply(U.getFrameExtents()),n.sunShadow[m]=G,n.sunShadowMap[m]=V;let H=U.getViewportCount();for(let J=0;J<H;J++)n.sunShadowMatrix[x+J]=U.getMatrix(J),n.sunShadowCascade[x+J]=U._cascadeData[J];x+=H,m++}n.sun[d]=Z,d++}else if(I.isDirectionalLight){let Z=e.get(I);if(Z.color.copy(I.color).multiplyScalar(I.intensity),I.castShadow){let U=I.shadow,G=t.get(I);G.shadowIntensity=U.intensity,G.shadowBias=U.bias,G.shadowNormalBias=U.normalBias,G.shadowRadius=U.radius,G.shadowMapSize=U.mapSize,n.directionalShadow[p]=G,n.directionalShadowMap[p]=V,n.directionalShadowMatrix[p]=I.shadow.matrix,w++}n.directional[p]=Z,p++}else if(I.isSpotLight){let Z=e.get(I);Z.position.setFromMatrixPosition(I.matrixWorld),Z.color.copy(D).multiplyScalar(B),Z.distance=k,Z.coneCos=Math.cos(I.angle),Z.penumbraCos=Math.cos(I.angle*(1-I.penumbra)),Z.decay=I.decay,n.spot[y]=Z;let U=I.shadow;if(I.map&&(n.spotLightMap[M]=I.map,M++,U.updateMatrices(I),I.castShadow&&A++),n.spotLightMatrix[y]=U.matrix,I.castShadow){let G=t.get(I);G.shadowIntensity=U.intensity,G.shadowBias=U.bias,G.shadowNormalBias=U.normalBias,G.shadowRadius=U.radius,G.shadowMapSize=U.mapSize,n.spotShadow[y]=G,n.spotShadowMap[y]=V,v++}y++}else if(I.isRectAreaLight){let Z=e.get(I);Z.color.copy(D).multiplyScalar(B),Z.halfWidth.set(I.width*.5,0,0),Z.halfHeight.set(0,I.height*.5,0),n.rectArea[S]=Z,S++}else if(I.isPointLight){let Z=e.get(I);if(Z.color.copy(I.color).multiplyScalar(I.intensity),Z.distance=I.distance,Z.decay=I.decay,I.castShadow){let U=I.shadow,G=t.get(I);G.shadowIntensity=U.intensity,G.shadowBias=U.bias,G.shadowNormalBias=U.normalBias,G.shadowRadius=U.radius,G.shadowMapSize=U.mapSize,G.shadowCameraNear=U.camera.near,G.shadowCameraFar=U.camera.far,n.pointShadow[g]=G,n.pointShadowMap[g]=V,n.pointShadowMatrix[g]=I.shadow.matrix,b++}n.point[g]=Z,g++}else if(I.isHemisphereLight){let Z=e.get(I);Z.skyColor.copy(I.color).multiplyScalar(B),Z.groundColor.copy(I.groundColor).multiplyScalar(B),n.hemi[_]=Z,_++}}S>0&&(s.has("OES_texture_float_linear")===!0?(n.rectAreaLTC1=_e.LTC_FLOAT_1,n.rectAreaLTC2=_e.LTC_FLOAT_2):(n.rectAreaLTC1=_e.LTC_HALF_1,n.rectAreaLTC2=_e.LTC_HALF_2)),n.ambient[0]=u,n.ambient[1]=h,n.ambient[2]=f;let T=n.hash;(T.sunLength!==d||T.directionalLength!==p||T.pointLength!==g||T.spotLength!==y||T.rectAreaLength!==S||T.hemiLength!==_||T.numSunShadows!==m||T.numDirectionalShadows!==w||T.numPointShadows!==b||T.numSpotShadows!==v||T.numSpotMaps!==M)&&(n.sun.length=d,n.directional.length=p,n.spot.length=y,n.rectArea.length=S,n.point.length=g,n.hemi.length=_,n.sunShadow.length=m,n.sunShadowMap.length=m,n.sunShadowMatrix.length=x,n.sunShadowCascade.length=x,n.directionalShadow.length=w,n.directionalShadowMap.length=w,n.directionalShadowMatrix.length=w,n.pointShadow.length=b,n.pointShadowMap.length=b,n.pointShadowMatrix.length=b,n.spotShadow.length=v,n.spotShadowMap.length=v,n.spotLightMatrix.length=v+M-A,n.spotLightMap.length=M,n.numSpotLightShadowsWithMaps=A,T.sunLength=d,T.directionalLength=p,T.pointLength=g,T.spotLength=y,T.rectAreaLength=S,T.hemiLength=_,T.numSunShadows=m,T.numDirectionalShadows=w,T.numPointShadows=b,T.numSpotShadows=v,T.numSpotMaps=M,n.version=QM++)}function l(c,u){let h=0,f=0,d=0,m=0,x=0,p=0,g=u.matrixWorldInverse;for(let y=0,S=c.length;y<S;y++){let _=c[y];if(_.isSunLight){let w=n.sun[h];w.direction.setFromMatrixPosition(_.matrixWorld),w.direction.transformDirection(g),h++}else if(_.isDirectionalLight){let w=n.directional[f];w.direction.setFromMatrixPosition(_.matrixWorld),i.setFromMatrixPosition(_.target.matrixWorld),w.direction.sub(i),w.direction.transformDirection(g),f++}else if(_.isSpotLight){let w=n.spot[m];w.position.setFromMatrixPosition(_.matrixWorld),w.position.applyMatrix4(g),w.direction.setFromMatrixPosition(_.matrixWorld),i.setFromMatrixPosition(_.target.matrixWorld),w.direction.sub(i),w.direction.transformDirection(g),m++}else if(_.isRectAreaLight){let w=n.rectArea[x];w.position.setFromMatrixPosition(_.matrixWorld),w.position.applyMatrix4(g),o.identity(),r.copy(_.matrixWorld),r.premultiply(g),o.extractRotation(r),w.halfWidth.set(_.width*.5,0,0),w.halfHeight.set(0,_.height*.5,0),w.halfWidth.applyMatrix4(o),w.halfHeight.applyMatrix4(o),x++}else if(_.isPointLight){let w=n.point[d];w.position.setFromMatrixPosition(_.matrixWorld),w.position.applyMatrix4(g),d++}else if(_.isHemisphereLight){let w=n.hemi[p];w.direction.setFromMatrixPosition(_.matrixWorld),w.direction.transformDirection(g),p++}}}return{setup:a,setupView:l,state:n}}function Sg(s){let e=new tb(s),t=[],n=[],i=[];function r(h){u.camera=h,t.length=0,n.length=0,i.length=0}function o(h){h.isLightProbeGrid?i.push(h):t.push(h)}function a(h){n.push(h)}function l(){e.setup(t),i.sort((h,f)=>h.priority-f.priority||h.id-f.id)}function c(h){e.setupView(t,h)}let u={lightsArray:t,shadowsArray:n,lightProbeGridArray:i,camera:null,lights:e,transmissionRenderTarget:{},textureUnits:0};return{init:r,state:u,setupLights:l,setupLightsView:c,pushLight:o,pushShadow:a}}function nb(s){let e=new WeakMap;function t(i,r=0){let o=e.get(i),a;return o===void 0?(a=new Sg(s),e.set(i,[a])):r>=o.length?(a=new Sg(s),o.push(a)):a=o[r],a}function n(){e=new WeakMap}return{get:t,dispose:n}}var ib=`void main() {
	gl_Position = vec4( position, 1.0 );
}`,sb=`uniform sampler2D shadow_pass;
uniform vec2 resolution;
uniform float radius;
void main() {
	const float samples = float( VSM_SAMPLES );
	float mean = 0.0;
	float squared_mean = 0.0;
	float uvStride = samples <= 1.0 ? 0.0 : 2.0 / ( samples - 1.0 );
	float uvStart = samples <= 1.0 ? 0.0 : - 1.0;
	for ( float i = 0.0; i < samples; i ++ ) {
		float uvOffset = uvStart + i * uvStride;
		#ifdef HORIZONTAL_PASS
			vec2 distribution = textureLod( shadow_pass, ( gl_FragCoord.xy + vec2( uvOffset, 0.0 ) * radius ) / resolution, 0.0 ).rg;
			mean += distribution.x;
			squared_mean += distribution.y * distribution.y + distribution.x * distribution.x;
		#else
			float depth = textureLod( shadow_pass, ( gl_FragCoord.xy + vec2( 0.0, uvOffset ) * radius ) / resolution, 0.0 ).r;
			mean += depth;
			squared_mean += depth * depth;
		#endif
	}
	mean = mean / samples;
	squared_mean = squared_mean / samples;
	float std_dev = sqrt( max( 0.0, squared_mean - mean * mean ) );
	gl_FragColor = vec4( mean, std_dev, 0.0, 1.0 );
}`,rb=[new N(1,0,0),new N(-1,0,0),new N(0,1,0),new N(0,-1,0),new N(0,0,1),new N(0,0,-1)],ob=[new N(0,-1,0),new N(0,-1,0),new N(0,0,1),new N(0,0,-1),new N(0,-1,0),new N(0,-1,0)],Mg=new Me,$a=new N,Bf=new N;function ab(s,e,t){let n=new Fi,i=new Ce,r=new Ce,o=new tt,a=new vc,l=new yc,c={},u=t.maxTextureSize,h={[Un]:ln,[ln]:Un,[at]:at},f=new nt({defines:{VSM_SAMPLES:8},uniforms:{shadow_pass:{value:null},resolution:{value:new Ce},radius:{value:4}},vertexShader:ib,fragmentShader:sb}),d=f.clone();d.defines.HORIZONTAL_PASS=1;let m=new _t;m.setAttribute("position",new It(new Float32Array([-1,-1,.5,3,-1,.5,-1,3,.5]),3));let x=new ot(m,f),p=this;this.enabled=!1,this.autoUpdate=!0,this.needsUpdate=!1,this.type=Oa;let g=this.type;this.render=function(b,v,M){if(p.enabled===!1||p.autoUpdate===!1&&p.needsUpdate===!1||b.length===0)return;this.type===xm&&(Ie("WebGLShadowMap: PCFSoftShadowMap has been removed. Using PCFShadowMap instead."),this.type=Oa);let A=s.getRenderTarget(),T=s.getActiveCubeFace(),C=s.getActiveMipmapLevel(),P=s.state;P.setBlending(gr),P.buffers.depth.getReversed()===!0?P.buffers.color.setClear(0,0,0,0):P.buffers.color.setClear(1,1,1,1),P.buffers.depth.setTest(!0),P.setScissorTest(!1);let I=g!==this.type;I&&v.traverse(function(D){D.material&&(Array.isArray(D.material)?D.material.forEach(B=>B.needsUpdate=!0):D.material.needsUpdate=!0)});for(let D=0,B=b.length;D<B;D++){let k=b[D],V=k.shadow;if(V===void 0){Ie("WebGLShadowMap:",k,"has no shadow.");continue}if(V.autoUpdate===!1&&V.needsUpdate===!1)continue;i.copy(V.mapSize);let Z=V.getFrameExtents();i.multiply(Z),r.copy(V.mapSize),(i.x>u||i.y>u)&&(i.x>u&&(r.x=Math.floor(u/Z.x),i.x=r.x*Z.x,V.mapSize.x=r.x),i.y>u&&(r.y=Math.floor(u/Z.y),i.y=r.y*Z.y,V.mapSize.y=r.y));let U=s.state.buffers.depth.getReversed();if(V.camera._reversedDepth=U,V.map===null||I===!0){if(V.map!==null&&(V.map.depthTexture!==null&&(V.map.depthTexture.dispose(),V.map.depthTexture=null),V.map.dispose()),this.type===xo){if(k.isPointLight){Ie("WebGLShadowMap: VSM shadow maps are not supported for PointLights. Use PCF or BasicShadowMap instead.");continue}V.map=new Ln(i.x,i.y,{format:Fs,type:Ai,minFilter:Zt,magFilter:Zt,generateMipmaps:!1}),V.map.texture.name=k.name+".shadowMap",V.map.depthTexture=new is(i.x,i.y,Fn),V.map.depthTexture.name=k.name+".shadowMapDepth",V.map.depthTexture.format=Ui,V.map.depthTexture.compareFunction=null,V.map.depthTexture.minFilter=Rt,V.map.depthTexture.magFilter=Rt}else k.isPointLight?(V.map=new Qa(i.x),V.map.depthTexture=new Ta(i.x,Ei)):(V.map=new Ln(i.x,i.y),V.map.depthTexture=new is(i.x,i.y,Ei)),V.map.depthTexture.name=k.name+".shadowMap",V.map.depthTexture.format=Ui,this.type===Oa?(V.map.depthTexture.compareFunction=U?Tf:wf,V.map.depthTexture.minFilter=Zt,V.map.depthTexture.magFilter=Zt):(V.map.depthTexture.compareFunction=null,V.map.depthTexture.minFilter=Rt,V.map.depthTexture.magFilter=Rt);V.camera.updateProjectionMatrix()}V.map.isWebGLCubeRenderTarget!==!0&&(V.map.width!==i.x||V.map.height!==i.y)&&V.map.setSize(i.x,i.y);let G=V.map.isWebGLCubeRenderTarget?6:V.getViewportCount();k.isPointLight!==!0&&V.updateMatrices(k,M);let H=(V.camera.layers.mask&4294967294)!==0?V.camera.layers:M.layers;for(let J=0;J<G;J++){let oe=V.getCamera(J);if(k.isPointLight){let Y=V.camera,ae=V.matrix,ge=k.distance||Y.far;ge!==Y.far&&(Y.far=ge,Y.updateProjectionMatrix()),$a.setFromMatrixPosition(k.matrixWorld),Y.position.copy($a),Bf.copy(Y.position),Bf.add(rb[J]),Y.up.copy(ob[J]),Y.lookAt(Bf),Y.updateMatrixWorld(),ae.makeTranslation(-$a.x,-$a.y,-$a.z),Mg.multiplyMatrices(Y.projectionMatrix,Y.matrixWorldInverse),V._frustum.setFromProjectionMatrix(Mg,Y.coordinateSystem,Y.reversedDepth)}if(V.map.isWebGLCubeRenderTarget)s.setRenderTarget(V.map,J),s.clear();else{J===0&&(s.setRenderTarget(V.map),s.clear());let Y=V.getViewport(J);o.set(r.x*Y.x,r.y*Y.y,r.x*Y.z,r.y*Y.w),P.viewport(o)}n=V.getFrustum(J),_(v,M,oe,k,H,this.type)}V.isPointLightShadow!==!0&&this.type===xo&&y(V,M),V.needsUpdate=!1}g=this.type,p.needsUpdate=!1,s.setRenderTarget(A,T,C)};function y(b,v){let M=e.update(x);f.defines.VSM_SAMPLES!==b.blurSamples&&(f.defines.VSM_SAMPLES=b.blurSamples,d.defines.VSM_SAMPLES=b.blurSamples,f.needsUpdate=!0,d.needsUpdate=!0),b.mapPass===null?b.mapPass=new Ln(i.x,i.y,{format:Fs,type:Ai}):(b.mapPass.width!==b.map.width||b.mapPass.height!==b.map.height)&&b.mapPass.setSize(b.map.width,b.map.height),f.uniforms.shadow_pass.value=b.map.depthTexture,f.uniforms.resolution.value.set(b.map.width,b.map.height),f.uniforms.radius.value=b.radius,s.setRenderTarget(b.mapPass),s.clear(),s.renderBufferDirect(v,null,M,f,x,null),d.uniforms.shadow_pass.value=b.mapPass.texture,d.uniforms.resolution.value.set(b.map.width,b.map.height),d.uniforms.radius.value=b.radius,s.setRenderTarget(b.map),s.clear(),s.renderBufferDirect(v,null,M,d,x,null)}function S(b,v,M,A){let T=null,C=M.isPointLight===!0?b.customDistanceMaterial:b.customDepthMaterial;if(C!==void 0)T=C;else if(T=M.isPointLight===!0?l:a,s.localClippingEnabled&&v.clipShadows===!0&&Array.isArray(v.clippingPlanes)&&v.clippingPlanes.length!==0||v.displacementMap&&v.displacementScale!==0||v.alphaMap&&v.alphaTest>0||v.map&&v.alphaTest>0||v.alphaToCoverage===!0){let P=T.uuid,I=v.uuid,D=c[P];D===void 0&&(D={},c[P]=D);let B=D[I];B===void 0&&(B=T.clone(),D[I]=B,v.addEventListener("dispose",w)),T=B}if(T.visible=v.visible,T.wireframe=v.wireframe,A===xo?T.side=v.shadowSide!==null?v.shadowSide:v.side:T.side=v.shadowSide!==null?v.shadowSide:h[v.side],T.alphaMap=v.alphaMap,T.alphaTest=v.alphaToCoverage===!0?.5:v.alphaTest,T.map=v.map,T.clipShadows=v.clipShadows,T.clippingPlanes=v.clippingPlanes,T.clipIntersection=v.clipIntersection,T.displacementMap=v.displacementMap,T.displacementScale=v.displacementScale,T.displacementBias=v.displacementBias,T.wireframeLinewidth=v.wireframeLinewidth,T.linewidth=v.linewidth,M.isPointLight===!0&&T.isMeshDistanceMaterial===!0){let P=s.properties.get(T);P.light=M}return T}function _(b,v,M,A,T,C){if(b.visible===!1)return;if(b.layers.test(T)&&(b.isMesh||b.isLine||b.isPoints)&&(b.castShadow||b.receiveShadow&&C===xo)&&(!b.frustumCulled||b.intersectsFrustum(n))){b.modelViewMatrix.multiplyMatrices(M.matrixWorldInverse,b.matrixWorld);let D=e.update(b),B=b.material;if(Array.isArray(B)){let k=D.groups;for(let V=0,Z=k.length;V<Z;V++){let U=k[V],G=B[U.materialIndex];if(G&&G.visible){let H=S(b,G,A,C);b.onBeforeShadow(s,b,v,M,D,H,U),s.renderBufferDirect(M,null,D,H,b,U),b.onAfterShadow(s,b,v,M,D,H,U)}}}else if(B.visible){let k=S(b,B,A,C);b.onBeforeShadow(s,b,v,M,D,k,null),s.renderBufferDirect(M,null,D,k,b,null),b.onAfterShadow(s,b,v,M,D,k,null)}}let I=b.children;for(let D=0,B=I.length;D<B;D++)_(I[D],v,M,A,T,C)}function w(b){b.target.removeEventListener("dispose",w);for(let M in c){let A=c[M],T=b.target.uuid;T in A&&(A[T].dispose(),delete A[T])}}}function lb(s,e){function t(){let F=!1,$=new tt,se=null,le=new tt(0,0,0,0);return{setMask:function(xe){se!==xe&&!F&&(s.colorMask(xe,xe,xe,xe),se=xe)},setLocked:function(xe){F=xe},setClear:function(xe,ve,Oe,re,Ze){Ze===!0&&(xe*=re,ve*=re,Oe*=re),$.set(xe,ve,Oe,re),le.equals($)===!1&&(s.clearColor(xe,ve,Oe,re),le.copy($))},reset:function(){F=!1,se=null,le.set(-1,0,0,0)}}}function n(){let F=!1,$=!1,se=null,le=null,xe=null;return{setReversed:function(ve){if($!==ve){let Oe=e.get("EXT_clip_control");ve?Oe.clipControlEXT(Oe.LOWER_LEFT_EXT,Oe.ZERO_TO_ONE_EXT):Oe.clipControlEXT(Oe.LOWER_LEFT_EXT,Oe.NEGATIVE_ONE_TO_ONE_EXT),$=ve;let re=xe;xe=null,this.setClear(re)}},getReversed:function(){return $},setTest:function(ve){ve?ce(s.DEPTH_TEST):Ve(s.DEPTH_TEST)},setMask:function(ve){se!==ve&&!F&&(s.depthMask(ve),se=ve)},setFunc:function(ve){if($&&(ve=$m[ve]),le!==ve){switch(ve){case nc:s.depthFunc(s.NEVER);break;case ic:s.depthFunc(s.ALWAYS);break;case sc:s.depthFunc(s.LESS);break;case jr:s.depthFunc(s.LEQUAL);break;case rc:s.depthFunc(s.EQUAL);break;case oc:s.depthFunc(s.GEQUAL);break;case ac:s.depthFunc(s.GREATER);break;case lc:s.depthFunc(s.NOTEQUAL);break;default:s.depthFunc(s.LEQUAL)}le=ve}},setLocked:function(ve){F=ve},setClear:function(ve){xe!==ve&&(xe=ve,$&&(ve=1-ve),s.clearDepth(ve))},reset:function(){F=!1,se=null,le=null,xe=null,$=!1}}}function i(){let F=!1,$=null,se=null,le=null,xe=null,ve=null,Oe=null,re=null,Ze=null;return{setTest:function(Re){F||(Re?ce(s.STENCIL_TEST):Ve(s.STENCIL_TEST))},setMask:function(Re){$!==Re&&!F&&(s.stencilMask(Re),$=Re)},setFunc:function(Re,ye,Je){(se!==Re||le!==ye||xe!==Je)&&(s.stencilFunc(Re,ye,Je),se=Re,le=ye,xe=Je)},setOp:function(Re,ye,Je){(ve!==Re||Oe!==ye||re!==Je)&&(s.stencilOp(Re,ye,Je),ve=Re,Oe=ye,re=Je)},setLocked:function(Re){F=Re},setClear:function(Re){Ze!==Re&&(s.clearStencil(Re),Ze=Re)},reset:function(){F=!1,$=null,se=null,le=null,xe=null,ve=null,Oe=null,re=null,Ze=null}}}let r=new t,o=new n,a=new i,l={},c=new WeakMap,u={},h={},f={},d=new WeakMap,m=[],x=null,p=!1,g=null,y=null,S=null,_=null,w=null,b=null,v=null,M=new Ne(0,0,0),A=0,T=!1,C=null,P=null,I=null,D=null,B=null,k=s.getParameter(s.MAX_COMBINED_TEXTURE_IMAGE_UNITS),V=!1,Z=0,U=s.getParameter(s.VERSION);U.indexOf("WebGL")!==-1?(Z=parseFloat(/^WebGL (\d)/.exec(U)[1]),V=Z>=1):U.indexOf("OpenGL ES")!==-1&&(Z=parseFloat(/^OpenGL ES (\d)/.exec(U)[1]),V=Z>=2);let G=null,H={},J=s.getParameter(s.SCISSOR_BOX),oe=s.getParameter(s.VIEWPORT),Y=new tt().fromArray(J),ae=new tt().fromArray(oe);function ge(F,$,se,le){let xe=new Uint8Array(4),ve=s.createTexture();s.bindTexture(F,ve),s.texParameteri(F,s.TEXTURE_MIN_FILTER,s.NEAREST),s.texParameteri(F,s.TEXTURE_MAG_FILTER,s.NEAREST);for(let Oe=0;Oe<se;Oe++)F===s.TEXTURE_3D||F===s.TEXTURE_2D_ARRAY?s.texImage3D($,0,s.RGBA,1,1,le,0,s.RGBA,s.UNSIGNED_BYTE,xe):s.texImage2D($+Oe,0,s.RGBA,1,1,0,s.RGBA,s.UNSIGNED_BYTE,xe);return ve}let we={};we[s.TEXTURE_2D]=ge(s.TEXTURE_2D,s.TEXTURE_2D,1),we[s.TEXTURE_CUBE_MAP]=ge(s.TEXTURE_CUBE_MAP,s.TEXTURE_CUBE_MAP_POSITIVE_X,6),we[s.TEXTURE_2D_ARRAY]=ge(s.TEXTURE_2D_ARRAY,s.TEXTURE_2D_ARRAY,1,1),we[s.TEXTURE_3D]=ge(s.TEXTURE_3D,s.TEXTURE_3D,1,1),r.setClear(0,0,0,1),o.setClear(1),a.setClear(0),ce(s.DEPTH_TEST),o.setFunc(jr),Ft(!1),xi(sf),ce(s.CULL_FACE),Ht(gr);function ce(F){u[F]!==!0&&(s.enable(F),u[F]=!0)}function Ve(F){u[F]!==!1&&(s.disable(F),u[F]=!1)}function Vt(F,$){return F===s.FRAMEBUFFER?f[s.DRAW_FRAMEBUFFER]===$&&f[s.READ_FRAMEBUFFER]===$?!1:(s.bindFramebuffer(s.FRAMEBUFFER,$),f[s.DRAW_FRAMEBUFFER]=$,f[s.READ_FRAMEBUFFER]=$,!0):f[F]===$?!1:(s.bindFramebuffer(F,$),f[F]=$,!0)}function Ue(F){return F===s.FRAMEBUFFER&&(F=s.DRAW_FRAMEBUFFER),f[F]||null}function ct(F,$){let se=m,le=!1;if(F){se=d.get($),se===void 0&&(se=[],d.set($,se));let xe=F.textures;if(se.length!==xe.length||se[0]!==s.COLOR_ATTACHMENT0){for(let ve=0,Oe=xe.length;ve<Oe;ve++)se[ve]=s.COLOR_ATTACHMENT0+ve;se.length=xe.length,le=!0}}else se[0]!==s.BACK&&(se[0]=s.BACK,le=!0);le&&s.drawBuffers(se)}function Ut(F){return x!==F?(s.useProgram(F),x=F,!0):!1}let st={[us]:s.FUNC_ADD,[vm]:s.FUNC_SUBTRACT,[ym]:s.FUNC_REVERSE_SUBTRACT};st[_m]=s.MIN,st[Sm]=s.MAX;let gn={[Mm]:s.ZERO,[Pc]:s.ONE,[bm]:s.SRC_COLOR,[af]:s.SRC_ALPHA,[Cm]:s.SRC_ALPHA_SATURATE,[Am]:s.DST_COLOR,[Tm]:s.DST_ALPHA,[wm]:s.ONE_MINUS_SRC_COLOR,[za]:s.ONE_MINUS_SRC_ALPHA,[Rm]:s.ONE_MINUS_DST_COLOR,[Em]:s.ONE_MINUS_DST_ALPHA,[Pm]:s.CONSTANT_COLOR,[Im]:s.ONE_MINUS_CONSTANT_COLOR,[Lm]:s.CONSTANT_ALPHA,[Nm]:s.ONE_MINUS_CONSTANT_ALPHA};function Ht(F,$,se,le,xe,ve,Oe,re,Ze,Re){if(F===gr){p===!0&&(Ve(s.BLEND),p=!1);return}if(p===!1&&(ce(s.BLEND),p=!0),F!==Cc){if(F!==g||Re!==T){if((y!==us||w!==us)&&(s.blendEquation(s.FUNC_ADD),y=us,w=us),Re)switch(F){case Ns:s.blendFuncSeparate(s.ONE,s.ONE_MINUS_SRC_ALPHA,s.ONE,s.ONE_MINUS_SRC_ALPHA);break;case Ds:s.blendFunc(s.ONE,s.ONE);break;case rf:s.blendFuncSeparate(s.ZERO,s.ONE_MINUS_SRC_COLOR,s.ZERO,s.ONE);break;case of:s.blendFuncSeparate(s.DST_COLOR,s.ONE_MINUS_SRC_ALPHA,s.ZERO,s.ONE);break;default:ze("WebGLState: Invalid blending: ",F);break}else switch(F){case Ns:s.blendFuncSeparate(s.SRC_ALPHA,s.ONE_MINUS_SRC_ALPHA,s.ONE,s.ONE_MINUS_SRC_ALPHA);break;case Ds:s.blendFuncSeparate(s.SRC_ALPHA,s.ONE,s.ONE,s.ONE);break;case rf:ze("WebGLState: SubtractiveBlending requires material.premultipliedAlpha = true");break;case of:ze("WebGLState: MultiplyBlending requires material.premultipliedAlpha = true");break;default:ze("WebGLState: Invalid blending: ",F);break}S=null,_=null,b=null,v=null,M.set(0,0,0),A=0,g=F,T=Re}return}xe=xe||$,ve=ve||se,Oe=Oe||le,($!==y||xe!==w)&&(s.blendEquationSeparate(st[$],st[xe]),y=$,w=xe),(se!==S||le!==_||ve!==b||Oe!==v)&&(s.blendFuncSeparate(gn[se],gn[le],gn[ve],gn[Oe]),S=se,_=le,b=ve,v=Oe),(re.equals(M)===!1||Ze!==A)&&(s.blendColor(re.r,re.g,re.b,Ze),M.copy(re),A=Ze),g=F,T=!1}function si(F,$){F.side===at?Ve(s.CULL_FACE):ce(s.CULL_FACE);let se=F.side===ln;$&&(se=!se),Ft(se),F.blending===Ns&&F.transparent===!1?Ht(gr):Ht(F.blending,F.blendEquation,F.blendSrc,F.blendDst,F.blendEquationAlpha,F.blendSrcAlpha,F.blendDstAlpha,F.blendColor,F.blendAlpha,F.premultipliedAlpha),o.setFunc(F.depthFunc),o.setTest(F.depthTest),o.setMask(F.depthWrite),r.setMask(F.colorWrite);let le=F.stencilWrite;a.setTest(le),le&&(a.setMask(F.stencilWriteMask),a.setFunc(F.stencilFunc,F.stencilRef,F.stencilFuncMask),a.setOp(F.stencilFail,F.stencilZFail,F.stencilZPass)),Kn(F.polygonOffset,F.polygonOffsetFactor,F.polygonOffsetUnits),F.alphaToCoverage===!0?ce(s.SAMPLE_ALPHA_TO_COVERAGE):Ve(s.SAMPLE_ALPHA_TO_COVERAGE)}function Ft(F){C!==F&&(F?s.frontFace(s.CW):s.frontFace(s.CCW),C=F)}function xi(F){F!==mm?(ce(s.CULL_FACE),F!==P&&(F===sf?s.cullFace(s.BACK):F===gm?s.cullFace(s.FRONT):s.cullFace(s.FRONT_AND_BACK))):Ve(s.CULL_FACE),P=F}function xn(F){F!==I&&(V&&s.lineWidth(F),I=F)}function Kn(F,$,se){F?(ce(s.POLYGON_OFFSET_FILL),(D!==$||B!==se)&&(D=$,B=se,o.getReversed()&&($=-$,se=-se),s.polygonOffset($,se))):Ve(s.POLYGON_OFFSET_FILL)}function ri(F){F?ce(s.SCISSOR_TEST):Ve(s.SCISSOR_TEST)}function oi(F){F===void 0&&(F=s.TEXTURE0+k-1),G!==F&&(s.activeTexture(F),G=F)}function z(F,$,se){se===void 0&&(G===null?se=s.TEXTURE0+k-1:se=G);let le=H[se];le===void 0&&(le={type:void 0,texture:void 0},H[se]=le),(le.type!==F||le.texture!==$)&&(G!==se&&(s.activeTexture(se),G=se),s.bindTexture(F,$||we[F]),le.type=F,le.texture=$)}function ai(){let F=H[G];F!==void 0&&F.type!==void 0&&(s.bindTexture(F.type,null),F.type=void 0,F.texture=void 0)}function Bt(){try{s.compressedTexImage2D(...arguments)}catch(F){ze("WebGLState:",F)}}function Ot(){try{s.compressedTexImage3D(...arguments)}catch(F){ze("WebGLState:",F)}}function fe(){try{s.texSubImage2D(...arguments)}catch(F){ze("WebGLState:",F)}}function tn(){try{s.texSubImage3D(...arguments)}catch(F){ze("WebGLState:",F)}}function Be(){try{s.compressedTexSubImage2D(...arguments)}catch(F){ze("WebGLState:",F)}}function Xe(){try{s.compressedTexSubImage3D(...arguments)}catch(F){ze("WebGLState:",F)}}function L(){try{s.texStorage2D(...arguments)}catch(F){ze("WebGLState:",F)}}function E(){try{s.texStorage3D(...arguments)}catch(F){ze("WebGLState:",F)}}function W(){try{s.texImage2D(...arguments)}catch(F){ze("WebGLState:",F)}}function ie(){try{s.texImage3D(...arguments)}catch(F){ze("WebGLState:",F)}}function ee(F){return h[F]!==void 0?h[F]:s.getParameter(F)}function ue(F,$){h[F]!==$&&(s.pixelStorei(F,$),h[F]=$)}function de(F){Y.equals(F)===!1&&(s.scissor(F.x,F.y,F.z,F.w),Y.copy(F))}function j(F){ae.equals(F)===!1&&(s.viewport(F.x,F.y,F.z,F.w),ae.copy(F))}function Q(F,$){let se=c.get($);se===void 0&&(se=new WeakMap,c.set($,se));let le=se.get(F);le===void 0&&(le=s.getUniformBlockIndex($,F.name),s.uniformBlockBinding($,le,le),se.set(F,le))}function he(F,$,se){let xe=c.get($).get(F);l[xe]!==se&&(s.bindBufferBase(s.UNIFORM_BUFFER,xe,se),l[xe]=se)}function be(){s.disable(s.BLEND),s.disable(s.CULL_FACE),s.disable(s.DEPTH_TEST),s.disable(s.POLYGON_OFFSET_FILL),s.disable(s.SCISSOR_TEST),s.disable(s.STENCIL_TEST),s.disable(s.SAMPLE_ALPHA_TO_COVERAGE),s.blendEquation(s.FUNC_ADD),s.blendFunc(s.ONE,s.ZERO),s.blendFuncSeparate(s.ONE,s.ZERO,s.ONE,s.ZERO),s.blendColor(0,0,0,0),s.colorMask(!0,!0,!0,!0),s.clearColor(0,0,0,0),s.depthMask(!0),s.depthFunc(s.LESS),o.setReversed(!1),s.clearDepth(1),s.stencilMask(4294967295),s.stencilFunc(s.ALWAYS,0,4294967295),s.stencilOp(s.KEEP,s.KEEP,s.KEEP),s.clearStencil(0),s.cullFace(s.BACK),s.frontFace(s.CCW),s.polygonOffset(0,0),s.activeTexture(s.TEXTURE0),s.bindFramebuffer(s.FRAMEBUFFER,null),s.bindFramebuffer(s.DRAW_FRAMEBUFFER,null),s.bindFramebuffer(s.READ_FRAMEBUFFER,null),s.useProgram(null),s.lineWidth(1),s.scissor(0,0,s.canvas.width,s.canvas.height),s.viewport(0,0,s.canvas.width,s.canvas.height),s.pixelStorei(s.PACK_ALIGNMENT,4),s.pixelStorei(s.UNPACK_ALIGNMENT,4),s.pixelStorei(s.UNPACK_FLIP_Y_WEBGL,!1),s.pixelStorei(s.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!1),s.pixelStorei(s.UNPACK_COLORSPACE_CONVERSION_WEBGL,s.BROWSER_DEFAULT_WEBGL),s.pixelStorei(s.PACK_ROW_LENGTH,0),s.pixelStorei(s.PACK_SKIP_PIXELS,0),s.pixelStorei(s.PACK_SKIP_ROWS,0),s.pixelStorei(s.UNPACK_ROW_LENGTH,0),s.pixelStorei(s.UNPACK_IMAGE_HEIGHT,0),s.pixelStorei(s.UNPACK_SKIP_PIXELS,0),s.pixelStorei(s.UNPACK_SKIP_ROWS,0),s.pixelStorei(s.UNPACK_SKIP_IMAGES,0),u={},h={},G=null,H={},f={},l={},d=new WeakMap,m=[],x=null,p=!1,g=null,y=null,S=null,_=null,w=null,b=null,v=null,M=new Ne(0,0,0),A=0,T=!1,C=null,P=null,I=null,D=null,B=null,Y.set(0,0,s.canvas.width,s.canvas.height),ae.set(0,0,s.canvas.width,s.canvas.height),r.reset(),o.reset(),a.reset()}return{buffers:{color:r,depth:o,stencil:a},enable:ce,disable:Ve,bindFramebuffer:Vt,getBoundFramebuffer:Ue,drawBuffers:ct,useProgram:Ut,setBlending:Ht,setMaterial:si,setFlipSided:Ft,setCullFace:xi,setLineWidth:xn,setPolygonOffset:Kn,setScissorTest:ri,activeTexture:oi,bindTexture:z,unbindTexture:ai,compressedTexImage2D:Bt,compressedTexImage3D:Ot,texImage2D:W,texImage3D:ie,pixelStorei:ue,getParameter:ee,updateUBOMapping:Q,uniformBlockBinding:he,texStorage2D:L,texStorage3D:E,texSubImage2D:fe,texSubImage3D:tn,compressedTexSubImage2D:Be,compressedTexSubImage3D:Xe,scissor:de,viewport:j,reset:be}}function cb(s,e,t,n,i,r,o){let a=e.has("WEBGL_multisampled_render_to_texture")?e.get("WEBGL_multisampled_render_to_texture"):null,l=typeof navigator>"u"?!1:/OculusBrowser/g.test(navigator.userAgent),c=new Ce,u=new WeakMap,h=new Set,f,d=new WeakMap,m=new Set,x=new FinalizationRegistry(L=>m.delete(L)),p=!1;try{p=typeof OffscreenCanvas<"u"&&new OffscreenCanvas(1,1).getContext("2d")!==null}catch{}function g(L,E){return p?new OffscreenCanvas(L,E):to("canvas")}function y(L,E,W){let ie=1,ee=Xe(L);if((ee.width>W||ee.height>W)&&(ie=W/Math.max(ee.width,ee.height)),ie<1)if(typeof HTMLImageElement<"u"&&L instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&L instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&L instanceof ImageBitmap||typeof VideoFrame<"u"&&L instanceof VideoFrame){let ue=Math.floor(ie*ee.width),de=Math.floor(ie*ee.height);f===void 0&&(f=g(ue,de));let j=E?g(ue,de):f;return j.width=ue,j.height=de,j.getContext("2d").drawImage(L,0,0,ue,de),Ie("WebGLRenderer: Texture has been resized from ("+ee.width+"x"+ee.height+") to ("+ue+"x"+de+")."),j}else return"data"in L&&Ie("WebGLRenderer: Image in DataTexture is too big ("+ee.width+"x"+ee.height+")."),L;return L}function S(L){return L.type===Fn&&(e.has("OES_texture_float_linear")===!1||e.has("EXT_color_buffer_float")===!1)?!1:L.generateMipmaps}function _(L){s.generateMipmap(L)}function w(L){return L.isWebGLCubeRenderTarget?s.TEXTURE_CUBE_MAP:L.isWebGL3DRenderTarget?s.TEXTURE_3D:L.isWebGLArrayRenderTarget||L.isCompressedArrayTexture?s.TEXTURE_2D_ARRAY:s.TEXTURE_2D}function b(L,E,W,ie,ee,ue=!1){if(L!==null){if(s[L]!==void 0)return s[L];Ie("WebGLRenderer: Attempt to use non-existing WebGL internal format '"+L+"'")}let de;ie&&(de=e.get("EXT_texture_norm16"),de||Ie("WebGLRenderer: Unable to use normalized textures without EXT_texture_norm16 extension"));let j=E;if(E===s.RED&&(W===s.FLOAT&&(j=s.R32F),W===s.HALF_FLOAT&&(j=s.R16F),W===s.UNSIGNED_BYTE&&(j=s.R8),W===s.UNSIGNED_SHORT&&de&&(j=de.R16_EXT),W===s.SHORT&&de&&(j=de.R16_SNORM_EXT)),E===s.RED_INTEGER&&(W===s.UNSIGNED_BYTE&&(j=s.R8UI),W===s.UNSIGNED_SHORT&&(j=s.R16UI),W===s.UNSIGNED_INT&&(j=s.R32UI),W===s.BYTE&&(j=s.R8I),W===s.SHORT&&(j=s.R16I),W===s.INT&&(j=s.R32I)),E===s.RG&&(W===s.FLOAT&&(j=s.RG32F),W===s.HALF_FLOAT&&(j=s.RG16F),W===s.UNSIGNED_BYTE&&(j=s.RG8),W===s.UNSIGNED_SHORT&&de&&(j=de.RG16_EXT),W===s.SHORT&&de&&(j=de.RG16_SNORM_EXT)),E===s.RG_INTEGER&&(W===s.UNSIGNED_BYTE&&(j=s.RG8UI),W===s.UNSIGNED_SHORT&&(j=s.RG16UI),W===s.UNSIGNED_INT&&(j=s.RG32UI),W===s.BYTE&&(j=s.RG8I),W===s.SHORT&&(j=s.RG16I),W===s.INT&&(j=s.RG32I)),E===s.RGB_INTEGER&&(W===s.UNSIGNED_BYTE&&(j=s.RGB8UI),W===s.UNSIGNED_SHORT&&(j=s.RGB16UI),W===s.UNSIGNED_INT&&(j=s.RGB32UI),W===s.BYTE&&(j=s.RGB8I),W===s.SHORT&&(j=s.RGB16I),W===s.INT&&(j=s.RGB32I)),E===s.RGBA_INTEGER&&(W===s.UNSIGNED_BYTE&&(j=s.RGBA8UI),W===s.UNSIGNED_SHORT&&(j=s.RGBA16UI),W===s.UNSIGNED_INT&&(j=s.RGBA32UI),W===s.BYTE&&(j=s.RGBA8I),W===s.SHORT&&(j=s.RGBA16I),W===s.INT&&(j=s.RGBA32I)),E===s.RGB&&(W===s.UNSIGNED_SHORT&&de&&(j=de.RGB16_EXT),W===s.SHORT&&de&&(j=de.RGB16_SNORM_EXT),W===s.UNSIGNED_INT_5_9_9_9_REV&&(j=s.RGB9_E5),W===s.UNSIGNED_INT_10F_11F_11F_REV&&(j=s.R11F_G11F_B10F)),E===s.RGBA){let Q=ue?da:je.getTransfer(ee);W===s.FLOAT&&(j=s.RGBA32F),W===s.HALF_FLOAT&&(j=s.RGBA16F),W===s.UNSIGNED_BYTE&&(j=Q===xt?s.SRGB8_ALPHA8:s.RGBA8),W===s.UNSIGNED_SHORT&&de&&(j=de.RGBA16_EXT),W===s.SHORT&&de&&(j=de.RGBA16_SNORM_EXT),W===s.UNSIGNED_SHORT_4_4_4_4&&(j=s.RGBA4),W===s.UNSIGNED_SHORT_5_5_5_1&&(j=s.RGB5_A1)}return(j===s.R16F||j===s.R32F||j===s.RG16F||j===s.RG32F||j===s.RGBA16F||j===s.RGBA32F)&&e.get("EXT_color_buffer_float"),j}function v(L,E){let W;return L?E===null||E===Ei||E===xr?W=s.DEPTH24_STENCIL8:E===Fn?W=s.DEPTH32F_STENCIL8:E===yo&&(W=s.DEPTH24_STENCIL8,Ie("DepthTexture: 16 bit depth attachment is not supported with stencil. Using 24-bit attachment.")):E===null||E===Ei||E===xr?W=s.DEPTH_COMPONENT24:E===Fn?W=s.DEPTH_COMPONENT32F:E===yo&&(W=s.DEPTH_COMPONENT16),W}function M(L,E){return S(L)===!0||L.isFramebufferTexture&&L.minFilter!==Rt&&L.minFilter!==Zt?Math.log2(Math.max(E.width,E.height))+1:L.mipmaps.length>0?L.mipmaps.length:L.isCompressedTexture&&Array.isArray(L.image)?E.mipmaps.length:1}function A(L){let E=new WeakRef(L);n.get(L).__ref=E,m.add(E),x.register(L,E,E)}function T(L){let E=n.get(L).__ref;E!==void 0&&(m.delete(E),x.unregister(E))}function C(L){I(L.target)}function P(L){D(L.target)}function I(L){L.removeEventListener("dispose",C),T(L),k(L),L.isVideoTexture&&u.delete(L),L.isHTMLTexture&&h.delete(L)}function D(L){L.removeEventListener("dispose",P),T(L),Z(L)}function B(){for(let L of m){let E=L.deref();E!==void 0&&(E.isRenderTarget===!0?D(E):I(E))}m.clear(),h.clear()}function k(L){let E=n.get(L);if(E.__webglInit===void 0)return;let W=L.source,ie=d.get(W);if(ie){let ee=ie[E.__cacheKey];ee.usedTimes--,ee.usedTimes===0&&V(L),Object.keys(ie).length===0&&d.delete(W)}n.remove(L)}function V(L){let E=n.get(L);s.deleteTexture(E.__webglTexture);let W=L.source,ie=d.get(W);delete ie[E.__cacheKey],o.memory.textures--}function Z(L){let E=n.get(L);E.__depthDisposeCallback&&E.__depthDisposeCallback();let W=L.depthTexture;if(W&&W.renderTarget===L&&I(W),L.isWebGLCubeRenderTarget)for(let ee=0;ee<6;ee++){if(Array.isArray(E.__webglFramebuffer[ee]))for(let ue=0;ue<E.__webglFramebuffer[ee].length;ue++)s.deleteFramebuffer(E.__webglFramebuffer[ee][ue]);else s.deleteFramebuffer(E.__webglFramebuffer[ee]);E.__webglDepthbuffer&&s.deleteRenderbuffer(E.__webglDepthbuffer[ee])}else{if(Array.isArray(E.__webglFramebuffer))for(let ee=0;ee<E.__webglFramebuffer.length;ee++)s.deleteFramebuffer(E.__webglFramebuffer[ee]);else s.deleteFramebuffer(E.__webglFramebuffer);if(E.__webglDepthbuffer&&s.deleteRenderbuffer(E.__webglDepthbuffer),E.__webglMultisampledFramebuffer&&s.deleteFramebuffer(E.__webglMultisampledFramebuffer),E.__webglColorRenderbuffer)for(let ee=0;ee<E.__webglColorRenderbuffer.length;ee++)E.__webglColorRenderbuffer[ee]&&s.deleteRenderbuffer(E.__webglColorRenderbuffer[ee]);E.__webglDepthRenderbuffer&&s.deleteRenderbuffer(E.__webglDepthRenderbuffer)}let ie=L.textures;for(let ee=0,ue=ie.length;ee<ue;ee++){let de=n.get(ie[ee]);de.__webglTexture&&(s.deleteTexture(de.__webglTexture),o.memory.textures--),n.remove(ie[ee])}n.remove(L)}let U=0;function G(){U=0}function H(){return U}function J(L){U=L}function oe(){let L=U;return L>=i.maxTextures&&Ie("WebGLTextures: Trying to use "+(L+1)+" texture units while this GPU supports only "+i.maxTextures),U+=1,L}function Y(L){let E=[];return E.push(L.wrapS),E.push(L.wrapT),E.push(L.wrapR||0),E.push(L.magFilter),E.push(L.minFilter),E.push(L.anisotropy),E.push(L.internalFormat),E.push(L.format),E.push(L.type),E.push(L.generateMipmaps),E.push(L.mipmapsAutoUpdate),E.push(L.premultiplyAlpha),E.push(L.flipY),E.push(L.unpackAlignment),E.push(L.colorSpace),E.join()}function ae(L,E){let W=n.get(L);if(L.isVideoTexture&&tn(L),L.isRenderTargetTexture===!1&&L.isExternalTexture!==!0&&L.version>0&&W.__version!==L.version){let ie=L.image;if(ie===null)Ie("WebGLRenderer: Texture marked for update but no image data found.");else if(ie.complete===!1)Ie("WebGLRenderer: Texture marked for update but image is incomplete");else{Ht(W,L,E);return}}else L.isExternalTexture&&(W.__webglTexture=L.sourceTexture?L.sourceTexture:null);t.bindTexture(s.TEXTURE_2D,W.__webglTexture,s.TEXTURE0+E)}function ge(L,E){let W=n.get(L);if(L.isRenderTargetTexture===!1&&L.version>0&&W.__version!==L.version){Ht(W,L,E);return}else L.isExternalTexture&&(W.__webglTexture=L.sourceTexture?L.sourceTexture:null);t.bindTexture(s.TEXTURE_2D_ARRAY,W.__webglTexture,s.TEXTURE0+E)}function we(L,E){let W=n.get(L);if(L.isRenderTargetTexture===!1&&L.version>0&&W.__version!==L.version){Ht(W,L,E);return}t.bindTexture(s.TEXTURE_3D,W.__webglTexture,s.TEXTURE0+E)}function ce(L,E){let W=n.get(L);if(L.version>0&&W.__version!==L.version){si(W,L,E);return}t.bindTexture(s.TEXTURE_CUBE_MAP,W.__webglTexture,s.TEXTURE0+E)}let Ve={[an]:s.REPEAT,[ci]:s.CLAMP_TO_EDGE,[Qr]:s.MIRRORED_REPEAT},Vt={[Rt]:s.NEAREST,[vo]:s.NEAREST_MIPMAP_NEAREST,[Ha]:s.NEAREST_MIPMAP_LINEAR,[Zt]:s.LINEAR,[Ic]:s.LINEAR_MIPMAP_NEAREST,[Xn]:s.LINEAR_MIPMAP_LINEAR},Ue={[Gm]:s.NEVER,[Ef]:s.ALWAYS,[Wm]:s.LESS,[wf]:s.LEQUAL,[Xm]:s.EQUAL,[Tf]:s.GEQUAL,[qm]:s.GREATER,[Ym]:s.NOTEQUAL};function ct(L,E){let W=E.magFilter,ie=E.minFilter;if(E.type===Fn&&E.format!==Ui&&E.format!==ki&&e.has("OES_texture_float_linear")===!1&&((W!==Rt||ie!==Rt&&ie!==vo)&&hi("WebGLRenderer: Unable to use linear filtering with floating point textures. OES_texture_float_linear not supported on this device. Falling back to nearest filtering."),W=Rt,ie=ie!==Rt&&ie!==Zt&&E.mipmaps.length>0?vo:Rt),s.texParameteri(L,s.TEXTURE_WRAP_S,Ve[E.wrapS]),s.texParameteri(L,s.TEXTURE_WRAP_T,Ve[E.wrapT]),(L===s.TEXTURE_3D||L===s.TEXTURE_2D_ARRAY)&&s.texParameteri(L,s.TEXTURE_WRAP_R,Ve[E.wrapR]),s.texParameteri(L,s.TEXTURE_MAG_FILTER,Vt[W]),s.texParameteri(L,s.TEXTURE_MIN_FILTER,Vt[ie]),E.compareFunction&&(s.texParameteri(L,s.TEXTURE_COMPARE_MODE,s.COMPARE_REF_TO_TEXTURE),s.texParameteri(L,s.TEXTURE_COMPARE_FUNC,Ue[E.compareFunction])),e.has("EXT_texture_filter_anisotropic")===!0){if(E.magFilter===Rt||E.minFilter!==Ha&&E.minFilter!==Xn||E.type===Fn&&e.has("OES_texture_float_linear")===!1)return;if(E.anisotropy>1||n.get(E).__currentAnisotropy){let ee=e.get("EXT_texture_filter_anisotropic");s.texParameterf(L,ee.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(E.anisotropy,i.getMaxAnisotropy())),n.get(E).__currentAnisotropy=E.anisotropy}}}function Ut(L,E){let W=!1;L.__webglInit===void 0&&(L.__webglInit=!0,E.addEventListener("dispose",C),A(E));let ie=E.source,ee=d.get(ie);ee===void 0&&(ee={},d.set(ie,ee));let ue=Y(E);if(ue!==L.__cacheKey){ee[ue]===void 0&&(ee[ue]={texture:s.createTexture(),usedTimes:0},o.memory.textures++,W=!0),ee[ue].usedTimes++;let de=ee[L.__cacheKey];de!==void 0&&(ee[L.__cacheKey].usedTimes--,de.usedTimes===0&&V(E)),L.__cacheKey=ue,L.__webglTexture=ee[ue].texture}return W}function st(L,E,W){return Math.floor(Math.floor(L/W)/E)}function gn(L,E,W,ie){let ue=L.updateRanges;if(ue.length===0)t.texSubImage2D(s.TEXTURE_2D,0,0,0,E.width,E.height,W,ie,E.data);else{ue.sort((be,F)=>be.start-F.start);let de=0;for(let be=1;be<ue.length;be++){let F=ue[de],$=ue[be],se=F.start+F.count,le=st($.start,E.width,4),xe=st(F.start,E.width,4);$.start<=se+1&&le===xe&&st($.start+$.count-1,E.width,4)===le?F.count=Math.max(F.count,$.start+$.count-F.start):(++de,ue[de]=$)}ue.length=de+1;let j=t.getParameter(s.UNPACK_ROW_LENGTH),Q=t.getParameter(s.UNPACK_SKIP_PIXELS),he=t.getParameter(s.UNPACK_SKIP_ROWS);t.pixelStorei(s.UNPACK_ROW_LENGTH,E.width);for(let be=0,F=ue.length;be<F;be++){let $=ue[be],se=Math.floor($.start/4),le=Math.ceil($.count/4),xe=se%E.width,ve=Math.floor(se/E.width),Oe=le,re=1;t.pixelStorei(s.UNPACK_SKIP_PIXELS,xe),t.pixelStorei(s.UNPACK_SKIP_ROWS,ve),t.texSubImage2D(s.TEXTURE_2D,0,xe,ve,Oe,re,W,ie,E.data)}L.clearUpdateRanges(),t.pixelStorei(s.UNPACK_ROW_LENGTH,j),t.pixelStorei(s.UNPACK_SKIP_PIXELS,Q),t.pixelStorei(s.UNPACK_SKIP_ROWS,he)}}function Ht(L,E,W){let ie=s.TEXTURE_2D;(E.isDataArrayTexture||E.isCompressedArrayTexture)&&(ie=s.TEXTURE_2D_ARRAY),E.isData3DTexture&&(ie=s.TEXTURE_3D);let ee=Ut(L,E),ue=E.source;t.bindTexture(ie,L.__webglTexture,s.TEXTURE0+W);let de=n.get(ue);if(ue.version!==de.__version||ee===!0){if(t.activeTexture(s.TEXTURE0+W),(typeof ImageBitmap<"u"&&E.image instanceof ImageBitmap)===!1){let re=je.getPrimaries(je.workingColorSpace),Ze=E.colorSpace===Bn?null:je.getPrimaries(E.colorSpace),Re=E.colorSpace===Bn||re===Ze?s.NONE:s.BROWSER_DEFAULT_WEBGL;t.pixelStorei(s.UNPACK_FLIP_Y_WEBGL,E.flipY),t.pixelStorei(s.UNPACK_PREMULTIPLY_ALPHA_WEBGL,E.premultiplyAlpha),t.pixelStorei(s.UNPACK_COLORSPACE_CONVERSION_WEBGL,Re)}t.pixelStorei(s.UNPACK_ALIGNMENT,E.unpackAlignment);let Q=y(E.image,!1,i.maxTextureSize);Q=Be(E,Q);let he=r.convert(E.format,E.colorSpace),be=r.convert(E.type),F=b(E.internalFormat,he,be,E.normalized,E.colorSpace,E.isVideoTexture);ct(ie,E);let $,se=E.mipmaps,le=E.isVideoTexture!==!0,xe=de.__version===void 0||ee===!0,ve=ue.dataReady,Oe=M(E,Q);if(E.isDepthTexture)F=v(E.format===ki,E.type),xe&&(le?t.texStorage2D(s.TEXTURE_2D,1,F,Q.width,Q.height):t.texImage2D(s.TEXTURE_2D,0,F,Q.width,Q.height,0,he,be,null));else if(E.isDataTexture)if(se.length>0){le&&xe&&t.texStorage2D(s.TEXTURE_2D,Oe,F,se[0].width,se[0].height);for(let re=0,Ze=se.length;re<Ze;re++)$=se[re],le?ve&&t.texSubImage2D(s.TEXTURE_2D,re,0,0,$.width,$.height,he,be,$.data):t.texImage2D(s.TEXTURE_2D,re,F,$.width,$.height,0,he,be,$.data);E.generateMipmaps=!1}else le?(xe&&t.texStorage2D(s.TEXTURE_2D,Oe,F,Q.width,Q.height),ve&&gn(E,Q,he,be)):t.texImage2D(s.TEXTURE_2D,0,F,Q.width,Q.height,0,he,be,Q.data);else if(E.isCompressedTexture)if(E.isCompressedArrayTexture){le&&xe&&t.texStorage3D(s.TEXTURE_2D_ARRAY,Oe,F,se[0].width,se[0].height,Q.depth);for(let re=0,Ze=se.length;re<Ze;re++)if($=se[re],E.format!==di)if(he!==null)if(le){if(ve)if(E.layerUpdates.size>0){let Re=Uf($.width,$.height,E.format,E.type);for(let ye of E.layerUpdates){let Je=$.data.subarray(ye*Re/$.data.BYTES_PER_ELEMENT,(ye+1)*Re/$.data.BYTES_PER_ELEMENT);t.compressedTexSubImage3D(s.TEXTURE_2D_ARRAY,re,0,0,ye,$.width,$.height,1,he,Je)}}else t.compressedTexSubImage3D(s.TEXTURE_2D_ARRAY,re,0,0,0,$.width,$.height,Q.depth,he,$.data)}else t.compressedTexImage3D(s.TEXTURE_2D_ARRAY,re,F,$.width,$.height,Q.depth,0,$.data,0,0);else Ie("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()");else le?ve&&t.texSubImage3D(s.TEXTURE_2D_ARRAY,re,0,0,0,$.width,$.height,Q.depth,he,be,$.data):t.texImage3D(s.TEXTURE_2D_ARRAY,re,F,$.width,$.height,Q.depth,0,he,be,$.data);E.layerUpdates.size>0&&E.clearLayerUpdates()}else{le&&xe&&t.texStorage2D(s.TEXTURE_2D,Oe,F,se[0].width,se[0].height);for(let re=0,Ze=se.length;re<Ze;re++)$=se[re],E.format!==di?he!==null?le?ve&&t.compressedTexSubImage2D(s.TEXTURE_2D,re,0,0,$.width,$.height,he,$.data):t.compressedTexImage2D(s.TEXTURE_2D,re,F,$.width,$.height,0,$.data):Ie("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):le?ve&&t.texSubImage2D(s.TEXTURE_2D,re,0,0,$.width,$.height,he,be,$.data):t.texImage2D(s.TEXTURE_2D,re,F,$.width,$.height,0,he,be,$.data)}else if(E.isDataArrayTexture)if(le){if(xe&&t.texStorage3D(s.TEXTURE_2D_ARRAY,Oe,F,Q.width,Q.height,Q.depth),ve)if(E.layerUpdates.size>0){let re=Uf(Q.width,Q.height,E.format,E.type);for(let Ze of E.layerUpdates){let Re=Q.data.subarray(Ze*re/Q.data.BYTES_PER_ELEMENT,(Ze+1)*re/Q.data.BYTES_PER_ELEMENT);t.texSubImage3D(s.TEXTURE_2D_ARRAY,0,0,0,Ze,Q.width,Q.height,1,he,be,Re)}E.clearLayerUpdates()}else t.texSubImage3D(s.TEXTURE_2D_ARRAY,0,0,0,0,Q.width,Q.height,Q.depth,he,be,Q.data)}else t.texImage3D(s.TEXTURE_2D_ARRAY,0,F,Q.width,Q.height,Q.depth,0,he,be,Q.data);else if(E.isData3DTexture)le?(xe&&t.texStorage3D(s.TEXTURE_3D,Oe,F,Q.width,Q.height,Q.depth),ve&&t.texSubImage3D(s.TEXTURE_3D,0,0,0,0,Q.width,Q.height,Q.depth,he,be,Q.data)):t.texImage3D(s.TEXTURE_3D,0,F,Q.width,Q.height,Q.depth,0,he,be,Q.data);else if(E.isFramebufferTexture){if(xe)if(le)t.texStorage2D(s.TEXTURE_2D,Oe,F,Q.width,Q.height);else{let re=Q.width,Ze=Q.height;for(let Re=0;Re<Oe;Re++)t.texImage2D(s.TEXTURE_2D,Re,F,re,Ze,0,he,be,null),re>>=1,Ze>>=1}}else if(E.isHTMLTexture){if(typeof s.texElementSubImage2D=="function"){let re=s.canvas;if(re.getAttribute("content")!=="drawable"&&re.setAttribute("content","drawable"),Q.hasAttribute("drawable")||Q.setAttribute("drawable",""),Q.parentNode!==re){re.appendChild(Q),h.add(E),re.onpaint=Je=>{let Qt=Je.changedElements;for(let vi of h)Qt.includes(vi.image)&&(vi.needsUpdate=!0)},re.requestPaint();return}let Ze;try{Ze=re.getElementImageDefaultSize(Q)}catch(Je){if(Je.name!=="InvalidStateError")throw Je;re.requestPaint();return}let Re=Math.ceil(Ze.width),ye=Math.ceil(Ze.height);if(Re===0||ye===0)return;(xe||L.__width!==Re||L.__height!==ye)&&(t.texImage2D(s.TEXTURE_2D,0,s.RGBA8,Re,ye,0,s.RGBA,s.UNSIGNED_BYTE,null),L.__width=Re,L.__height=ye),s.texElementSubImage2D(s.TEXTURE_2D,0,0,0,Q,{width:Re,height:ye}),s.texParameteri(s.TEXTURE_2D,s.TEXTURE_MIN_FILTER,s.LINEAR),s.texParameteri(s.TEXTURE_2D,s.TEXTURE_WRAP_S,s.CLAMP_TO_EDGE),s.texParameteri(s.TEXTURE_2D,s.TEXTURE_WRAP_T,s.CLAMP_TO_EDGE)}}else if(se.length>0){if(le&&xe){let re=Xe(se[0]);t.texStorage2D(s.TEXTURE_2D,Oe,F,re.width,re.height)}for(let re=0,Ze=se.length;re<Ze;re++)$=se[re],le?ve&&t.texSubImage2D(s.TEXTURE_2D,re,0,0,he,be,$):t.texImage2D(s.TEXTURE_2D,re,F,he,be,$);E.generateMipmaps=!1}else if(le){if(xe){let re=Xe(Q);t.texStorage2D(s.TEXTURE_2D,Oe,F,re.width,re.height)}ve&&t.texSubImage2D(s.TEXTURE_2D,0,0,0,he,be,Q)}else t.texImage2D(s.TEXTURE_2D,0,F,he,be,Q);S(E)&&E.mipmapsAutoUpdate===!0&&_(ie),de.__version=ue.version,E.onUpdate&&E.onUpdate(E)}L.__version=E.version}function si(L,E,W){if(E.image.length!==6)return;let ie=Ut(L,E),ee=E.source;t.bindTexture(s.TEXTURE_CUBE_MAP,L.__webglTexture,s.TEXTURE0+W);let ue=n.get(ee);if(ee.version!==ue.__version||ie===!0){t.activeTexture(s.TEXTURE0+W);let de=je.getPrimaries(je.workingColorSpace),j=E.colorSpace===Bn?null:je.getPrimaries(E.colorSpace),Q=E.colorSpace===Bn||de===j?s.NONE:s.BROWSER_DEFAULT_WEBGL;t.pixelStorei(s.UNPACK_FLIP_Y_WEBGL,E.flipY),t.pixelStorei(s.UNPACK_PREMULTIPLY_ALPHA_WEBGL,E.premultiplyAlpha),t.pixelStorei(s.UNPACK_ALIGNMENT,E.unpackAlignment),t.pixelStorei(s.UNPACK_COLORSPACE_CONVERSION_WEBGL,Q);let he=E.isCompressedTexture||E.image[0].isCompressedTexture,be=E.image[0]&&E.image[0].isDataTexture,F=[];for(let ye=0;ye<6;ye++)!he&&!be?F[ye]=y(E.image[ye],!0,i.maxCubemapSize):F[ye]=be?E.image[ye].image:E.image[ye],F[ye]=Be(E,F[ye]);let $=F[0],se=r.convert(E.format,E.colorSpace),le=r.convert(E.type),xe=b(E.internalFormat,se,le,E.normalized,E.colorSpace),ve=E.isVideoTexture!==!0,Oe=ue.__version===void 0||ie===!0,re=ee.dataReady,Ze=M(E,$);ct(s.TEXTURE_CUBE_MAP,E);let Re;if(E.isDepthTexture){if(xe=v(E.format===ki,E.type),Oe)if(ve)t.texStorage2D(s.TEXTURE_CUBE_MAP,1,xe,$.width,$.height);else for(let ye=0;ye<6;ye++)t.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ye,0,xe,$.width,$.height,0,se,le,null)}else if(he){ve&&Oe&&t.texStorage2D(s.TEXTURE_CUBE_MAP,Ze,xe,$.width,$.height);for(let ye=0;ye<6;ye++){Re=F[ye].mipmaps;for(let Je=0;Je<Re.length;Je++){let Qt=Re[Je];E.format!==di?se!==null?ve?re&&t.compressedTexSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ye,Je,0,0,Qt.width,Qt.height,se,Qt.data):t.compressedTexImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ye,Je,xe,Qt.width,Qt.height,0,Qt.data):Ie("WebGLRenderer: Attempt to load unsupported compressed texture format in .setTextureCube()"):ve?re&&t.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ye,Je,0,0,Qt.width,Qt.height,se,le,Qt.data):t.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ye,Je,xe,Qt.width,Qt.height,0,se,le,Qt.data)}}}else{if(Re=E.mipmaps,ve&&Oe){Re.length>0&&Ze++;let ye=Xe(F[0]);t.texStorage2D(s.TEXTURE_CUBE_MAP,Ze,xe,ye.width,ye.height)}for(let ye=0;ye<6;ye++)if(be){ve?re&&t.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ye,0,0,0,F[ye].width,F[ye].height,se,le,F[ye].data):t.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ye,0,xe,F[ye].width,F[ye].height,0,se,le,F[ye].data);for(let Je=0;Je<Re.length;Je++){let vi=Re[Je].image[ye].image;ve?re&&t.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ye,Je+1,0,0,vi.width,vi.height,se,le,vi.data):t.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ye,Je+1,xe,vi.width,vi.height,0,se,le,vi.data)}}else{ve?re&&t.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ye,0,0,0,se,le,F[ye]):t.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ye,0,xe,se,le,F[ye]);for(let Je=0;Je<Re.length;Je++){let Qt=Re[Je];ve?re&&t.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ye,Je+1,0,0,se,le,Qt.image[ye]):t.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+ye,Je+1,xe,se,le,Qt.image[ye])}}}S(E)&&E.mipmapsAutoUpdate===!0&&_(s.TEXTURE_CUBE_MAP),ue.__version=ee.version,E.onUpdate&&E.onUpdate(E)}L.__version=E.version}function Ft(L,E,W,ie,ee,ue){let de=r.convert(W.format,W.colorSpace),j=r.convert(W.type),Q=b(W.internalFormat,de,j,W.normalized,W.colorSpace),he=n.get(E),be=n.get(W);if(be.__renderTarget=E,!he.__hasExternalTextures){let F=Math.max(1,E.width>>ue),$=Math.max(1,E.height>>ue);ee===s.TEXTURE_3D||ee===s.TEXTURE_2D_ARRAY?t.texImage3D(ee,ue,Q,F,$,E.depth,0,de,j,null):t.texImage2D(ee,ue,Q,F,$,0,de,j,null)}t.bindFramebuffer(s.FRAMEBUFFER,L),fe(E)?a.framebufferTexture2DMultisampleEXT(s.FRAMEBUFFER,ie,ee,be.__webglTexture,0,Ot(E)):(ee===s.TEXTURE_2D||ee>=s.TEXTURE_CUBE_MAP_POSITIVE_X&&ee<=s.TEXTURE_CUBE_MAP_NEGATIVE_Z)&&s.framebufferTexture2D(s.FRAMEBUFFER,ie,ee,be.__webglTexture,ue),t.bindFramebuffer(s.FRAMEBUFFER,null)}function xi(L,E,W){if(s.bindRenderbuffer(s.RENDERBUFFER,L),E.depthBuffer){let ie=E.depthTexture,ee=ie&&ie.isDepthTexture?ie.type:null,ue=v(E.stencilBuffer,ee),de=E.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT;fe(E)?a.renderbufferStorageMultisampleEXT(s.RENDERBUFFER,Ot(E),ue,E.width,E.height):W?s.renderbufferStorageMultisample(s.RENDERBUFFER,Ot(E),ue,E.width,E.height):s.renderbufferStorage(s.RENDERBUFFER,ue,E.width,E.height),s.framebufferRenderbuffer(s.FRAMEBUFFER,de,s.RENDERBUFFER,L)}else{let ie=E.textures;for(let ee=0;ee<ie.length;ee++){let ue=ie[ee],de=r.convert(ue.format,ue.colorSpace),j=r.convert(ue.type),Q=b(ue.internalFormat,de,j,ue.normalized,ue.colorSpace);fe(E)?a.renderbufferStorageMultisampleEXT(s.RENDERBUFFER,Ot(E),Q,E.width,E.height):W?s.renderbufferStorageMultisample(s.RENDERBUFFER,Ot(E),Q,E.width,E.height):s.renderbufferStorage(s.RENDERBUFFER,Q,E.width,E.height)}}s.bindRenderbuffer(s.RENDERBUFFER,null)}function xn(L,E,W){let ie=E.isWebGLCubeRenderTarget===!0;if(t.bindFramebuffer(s.FRAMEBUFFER,L),!(E.depthTexture&&E.depthTexture.isDepthTexture))throw new Error("THREE.WebGLTextures: renderTarget.depthTexture must be an instance of THREE.DepthTexture.");let ee=n.get(E.depthTexture);ee.__renderTarget=E;let ue=ie?E.depthTexture.image[0]:E.depthTexture.image;(!ee.__webglTexture||ue.width!==E.width||ue.height!==E.height)&&(ue.width=E.width,ue.height=E.height,E.depthTexture.needsUpdate=!0),ie?ce(E.depthTexture,0):ae(E.depthTexture,0);let de=ee.__webglTexture,j=Ot(E),Q=ie?s.TEXTURE_CUBE_MAP_POSITIVE_X+W:s.TEXTURE_2D,he=E.depthTexture.format===ki?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT;if(E.depthTexture.format===Ui)fe(E)?a.framebufferTexture2DMultisampleEXT(s.FRAMEBUFFER,he,Q,de,0,j):s.framebufferTexture2D(s.FRAMEBUFFER,he,Q,de,0);else if(E.depthTexture.format===ki)fe(E)?a.framebufferTexture2DMultisampleEXT(s.FRAMEBUFFER,he,Q,de,0,j):s.framebufferTexture2D(s.FRAMEBUFFER,he,Q,de,0);else throw new Error("THREE.WebGLTextures: Unknown depthTexture format.")}function Kn(L){let E=n.get(L),W=L.isWebGLCubeRenderTarget===!0;if(E.__boundDepthTexture!==L.depthTexture){let ie=L.depthTexture;if(E.__depthDisposeCallback&&E.__depthDisposeCallback(),ie){let ee=()=>{delete E.__boundDepthTexture,delete E.__depthDisposeCallback,ie.removeEventListener("dispose",ee)};ie.addEventListener("dispose",ee),E.__depthDisposeCallback=ee}E.__boundDepthTexture=ie}if(L.depthTexture&&!E.__autoAllocateDepthBuffer)if(W)for(let ie=0;ie<6;ie++)xn(E.__webglFramebuffer[ie],L,ie);else L.texture.mipmaps.length>0?xn(E.__webglFramebuffer[0],L,0):xn(E.__webglFramebuffer,L,0);else if(W){E.__webglDepthbuffer=[];for(let ie=0;ie<6;ie++)if(t.bindFramebuffer(s.FRAMEBUFFER,E.__webglFramebuffer[ie]),E.__webglDepthbuffer[ie]===void 0)E.__webglDepthbuffer[ie]=s.createRenderbuffer(),xi(E.__webglDepthbuffer[ie],L,!1);else{let ee=L.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT,ue=E.__webglDepthbuffer[ie];s.bindRenderbuffer(s.RENDERBUFFER,ue),s.framebufferRenderbuffer(s.FRAMEBUFFER,ee,s.RENDERBUFFER,ue)}}else if(L.texture.mipmaps.length>0?t.bindFramebuffer(s.FRAMEBUFFER,E.__webglFramebuffer[0]):t.bindFramebuffer(s.FRAMEBUFFER,E.__webglFramebuffer),E.__webglDepthbuffer===void 0)E.__webglDepthbuffer=s.createRenderbuffer(),xi(E.__webglDepthbuffer,L,!1);else{let ee=L.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT,ue=E.__webglDepthbuffer;s.bindRenderbuffer(s.RENDERBUFFER,ue),s.framebufferRenderbuffer(s.FRAMEBUFFER,ee,s.RENDERBUFFER,ue)}t.bindFramebuffer(s.FRAMEBUFFER,null)}function ri(L,E,W){let ie=n.get(L);E!==void 0&&Ft(ie.__webglFramebuffer,L,L.texture,s.COLOR_ATTACHMENT0,s.TEXTURE_2D,0),W!==void 0&&Kn(L)}function oi(L){let E=L.texture,W=n.get(L),ie=n.get(E);L.addEventListener("dispose",P),A(L);let ee=L.textures,ue=L.isWebGLCubeRenderTarget===!0,de=ee.length>1;if(de||(ie.__webglTexture===void 0&&(ie.__webglTexture=s.createTexture()),ie.__version=E.version,o.memory.textures++),ue){W.__webglFramebuffer=[];for(let j=0;j<6;j++)if(E.mipmaps.length>0){W.__webglFramebuffer[j]=[];for(let Q=0;Q<E.mipmaps.length;Q++)W.__webglFramebuffer[j][Q]=s.createFramebuffer()}else W.__webglFramebuffer[j]=s.createFramebuffer()}else{if(E.mipmaps.length>0){W.__webglFramebuffer=[];for(let j=0;j<E.mipmaps.length;j++)W.__webglFramebuffer[j]=s.createFramebuffer()}else W.__webglFramebuffer=s.createFramebuffer();if(de)for(let j=0,Q=ee.length;j<Q;j++){let he=n.get(ee[j]);he.__webglTexture===void 0&&(he.__webglTexture=s.createTexture(),o.memory.textures++)}if(L.samples>0&&fe(L)===!1){W.__webglMultisampledFramebuffer=s.createFramebuffer(),W.__webglColorRenderbuffer=[],t.bindFramebuffer(s.FRAMEBUFFER,W.__webglMultisampledFramebuffer);for(let j=0;j<ee.length;j++){let Q=ee[j];W.__webglColorRenderbuffer[j]=s.createRenderbuffer(),s.bindRenderbuffer(s.RENDERBUFFER,W.__webglColorRenderbuffer[j]);let he=r.convert(Q.format,Q.colorSpace),be=r.convert(Q.type),F=b(Q.internalFormat,he,be,Q.normalized,Q.colorSpace,L.isXRRenderTarget===!0),$=Ot(L);s.renderbufferStorageMultisample(s.RENDERBUFFER,$,F,L.width,L.height),s.framebufferRenderbuffer(s.FRAMEBUFFER,s.COLOR_ATTACHMENT0+j,s.RENDERBUFFER,W.__webglColorRenderbuffer[j])}s.bindRenderbuffer(s.RENDERBUFFER,null),L.depthBuffer&&(W.__webglDepthRenderbuffer=s.createRenderbuffer(),xi(W.__webglDepthRenderbuffer,L,!0)),t.bindFramebuffer(s.FRAMEBUFFER,null)}}if(ue){t.bindTexture(s.TEXTURE_CUBE_MAP,ie.__webglTexture),ct(s.TEXTURE_CUBE_MAP,E);for(let j=0;j<6;j++)if(E.mipmaps.length>0)for(let Q=0;Q<E.mipmaps.length;Q++)Ft(W.__webglFramebuffer[j][Q],L,E,s.COLOR_ATTACHMENT0,s.TEXTURE_CUBE_MAP_POSITIVE_X+j,Q);else Ft(W.__webglFramebuffer[j],L,E,s.COLOR_ATTACHMENT0,s.TEXTURE_CUBE_MAP_POSITIVE_X+j,0);S(E)?_(s.TEXTURE_CUBE_MAP):E.mipmaps.length>0&&s.texParameteri(s.TEXTURE_CUBE_MAP,s.TEXTURE_MAX_LEVEL,E.mipmaps.length-1),t.unbindTexture()}else if(de){for(let j=0,Q=ee.length;j<Q;j++){let he=ee[j],be=n.get(he),F=s.TEXTURE_2D;(L.isWebGL3DRenderTarget||L.isWebGLArrayRenderTarget)&&(F=L.isWebGL3DRenderTarget?s.TEXTURE_3D:s.TEXTURE_2D_ARRAY),t.bindTexture(F,be.__webglTexture),ct(F,he),Ft(W.__webglFramebuffer,L,he,s.COLOR_ATTACHMENT0+j,F,0),S(he)&&_(F)}t.unbindTexture()}else{let j=s.TEXTURE_2D;if((L.isWebGL3DRenderTarget||L.isWebGLArrayRenderTarget)&&(j=L.isWebGL3DRenderTarget?s.TEXTURE_3D:s.TEXTURE_2D_ARRAY),t.bindTexture(j,ie.__webglTexture),ct(j,E),E.mipmaps.length>0)for(let Q=0;Q<E.mipmaps.length;Q++)Ft(W.__webglFramebuffer[Q],L,E,s.COLOR_ATTACHMENT0,j,Q);else Ft(W.__webglFramebuffer,L,E,s.COLOR_ATTACHMENT0,j,0);S(E)?_(j):E.mipmaps.length>0&&s.texParameteri(j,s.TEXTURE_MAX_LEVEL,E.mipmaps.length-1),t.unbindTexture()}L.depthBuffer&&Kn(L)}function z(L){let E=L.textures;for(let W=0,ie=E.length;W<ie;W++){let ee=E[W];if(S(ee)&&ee.mipmapsAutoUpdate===!0){let ue=w(L),de=n.get(ee).__webglTexture;t.bindTexture(ue,de),_(ue),t.unbindTexture()}}}let ai=[];function Bt(L){if(L.samples>0){if(fe(L)===!1){let E=L.textures,W=L.width,ie=L.height,ee=s.COLOR_BUFFER_BIT,ue=L.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT,de=n.get(L),j=E.length>1;if(j)for(let he=0;he<E.length;he++)t.bindFramebuffer(s.FRAMEBUFFER,de.__webglMultisampledFramebuffer),s.framebufferRenderbuffer(s.FRAMEBUFFER,s.COLOR_ATTACHMENT0+he,s.RENDERBUFFER,null),t.bindFramebuffer(s.FRAMEBUFFER,de.__webglFramebuffer),s.framebufferTexture2D(s.DRAW_FRAMEBUFFER,s.COLOR_ATTACHMENT0+he,s.TEXTURE_2D,null,0);t.bindFramebuffer(s.READ_FRAMEBUFFER,de.__webglMultisampledFramebuffer),L.texture.mipmaps.length>0?t.bindFramebuffer(s.DRAW_FRAMEBUFFER,de.__webglFramebuffer[0]):t.bindFramebuffer(s.DRAW_FRAMEBUFFER,de.__webglFramebuffer);for(let he=0;he<E.length;he++){if(L.resolveDepthBuffer&&(L.depthBuffer&&(ee|=s.DEPTH_BUFFER_BIT),L.stencilBuffer&&L.resolveStencilBuffer&&(ee|=s.STENCIL_BUFFER_BIT)),j){s.framebufferRenderbuffer(s.READ_FRAMEBUFFER,s.COLOR_ATTACHMENT0,s.RENDERBUFFER,de.__webglColorRenderbuffer[he]);let be=n.get(E[he]).__webglTexture;s.framebufferTexture2D(s.DRAW_FRAMEBUFFER,s.COLOR_ATTACHMENT0,s.TEXTURE_2D,be,0)}s.blitFramebuffer(0,0,W,ie,0,0,W,ie,ee,s.NEAREST),l===!0&&(ai.length=0,ai.push(s.COLOR_ATTACHMENT0+he),L.depthBuffer&&L.storeMultisampledDepthBuffer===!1&&ai.push(ue),s.invalidateFramebuffer(s.READ_FRAMEBUFFER,ai))}if(t.bindFramebuffer(s.READ_FRAMEBUFFER,null),t.bindFramebuffer(s.DRAW_FRAMEBUFFER,null),j)for(let he=0;he<E.length;he++){t.bindFramebuffer(s.FRAMEBUFFER,de.__webglMultisampledFramebuffer),s.framebufferRenderbuffer(s.FRAMEBUFFER,s.COLOR_ATTACHMENT0+he,s.RENDERBUFFER,de.__webglColorRenderbuffer[he]);let be=n.get(E[he]).__webglTexture;t.bindFramebuffer(s.FRAMEBUFFER,de.__webglFramebuffer),s.framebufferTexture2D(s.DRAW_FRAMEBUFFER,s.COLOR_ATTACHMENT0+he,s.TEXTURE_2D,be,0)}t.bindFramebuffer(s.DRAW_FRAMEBUFFER,de.__webglMultisampledFramebuffer)}else if(L.depthBuffer&&L.storeMultisampledDepthBuffer===!1&&l){let E=L.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT;s.invalidateFramebuffer(s.DRAW_FRAMEBUFFER,[E])}}}function Ot(L){return Math.min(i.maxSamples,L.samples)}function fe(L){let E=n.get(L);return L.samples>0&&e.has("WEBGL_multisampled_render_to_texture")===!0&&E.__useRenderToTexture!==!1}function tn(L){let E=o.render.frame;u.get(L)!==E&&(u.set(L,E),L.update())}function Be(L,E){let W=L.colorSpace,ie=L.format,ee=L.type;return L.isCompressedTexture===!0||L.isVideoTexture===!0||W!==In&&W!==Bn&&(je.getTransfer(W)===xt?(ie!==di||ee!==Tn)&&Ie("WebGLTextures: sRGB encoded textures have to use RGBAFormat and UnsignedByteType."):ze("WebGLTextures: Unsupported texture color space:",W)),E}function Xe(L){return typeof HTMLImageElement<"u"&&L instanceof HTMLImageElement?(c.width=L.naturalWidth||L.width,c.height=L.naturalHeight||L.height):typeof VideoFrame<"u"&&L instanceof VideoFrame?(c.width=L.displayWidth,c.height=L.displayHeight):(c.width=L.width,c.height=L.height),c}this.allocateTextureUnit=oe,this.resetTextureUnits=G,this.getTextureUnits=H,this.setTextureUnits=J,this.setTexture2D=ae,this.setTexture2DArray=ge,this.setTexture3D=we,this.setTextureCube=ce,this.rebindTextures=ri,this.setupRenderTarget=oi,this.updateRenderTargetMipmap=z,this.updateMultisampleRenderTarget=Bt,this.setupDepthRenderbuffer=Kn,this.setupFrameBufferTexture=Ft,this.useMultisampledRTT=fe,this.dispose=B}function ub(s,e){function t(n,i=Bn){let r,o=je.getTransfer(i);if(n===Tn)return s.UNSIGNED_BYTE;if(n===Nc)return s.UNSIGNED_SHORT_4_4_4_4;if(n===Dc)return s.UNSIGNED_SHORT_5_5_5_1;if(n===yf)return s.UNSIGNED_INT_5_9_9_9_REV;if(n===_f)return s.UNSIGNED_INT_10F_11F_11F_REV;if(n===xf)return s.BYTE;if(n===vf)return s.SHORT;if(n===yo)return s.UNSIGNED_SHORT;if(n===Lc)return s.INT;if(n===Ei)return s.UNSIGNED_INT;if(n===Fn)return s.FLOAT;if(n===Ai)return s.HALF_FLOAT;if(n===Sf)return s.ALPHA;if(n===Mf)return s.RGB;if(n===di)return s.RGBA;if(n===Ui)return s.DEPTH_COMPONENT;if(n===ki)return s.DEPTH_STENCIL;if(n===Uc)return s.RED;if(n===Fc)return s.RED_INTEGER;if(n===Fs)return s.RG;if(n===Bc)return s.RG_INTEGER;if(n===Oc)return s.RGBA_INTEGER;if(n===Ga||n===Wa||n===Xa||n===qa)if(o===xt)if(r=e.get("WEBGL_compressed_texture_s3tc_srgb"),r!==null){if(n===Ga)return r.COMPRESSED_SRGB_S3TC_DXT1_EXT;if(n===Wa)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT;if(n===Xa)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT;if(n===qa)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT}else return null;else if(r=e.get("WEBGL_compressed_texture_s3tc"),r!==null){if(n===Ga)return r.COMPRESSED_RGB_S3TC_DXT1_EXT;if(n===Wa)return r.COMPRESSED_RGBA_S3TC_DXT1_EXT;if(n===Xa)return r.COMPRESSED_RGBA_S3TC_DXT3_EXT;if(n===qa)return r.COMPRESSED_RGBA_S3TC_DXT5_EXT}else return null;if(n===zc||n===kc||n===Vc||n===Hc)if(r=e.get("WEBGL_compressed_texture_pvrtc"),r!==null){if(n===zc)return r.COMPRESSED_RGB_PVRTC_4BPPV1_IMG;if(n===kc)return r.COMPRESSED_RGB_PVRTC_2BPPV1_IMG;if(n===Vc)return r.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG;if(n===Hc)return r.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG}else return null;if(n===Gc||n===Wc||n===Xc||n===qc||n===Yc||n===Ya||n===Kc)if(r=e.get("WEBGL_compressed_texture_etc"),r!==null){if(n===Gc||n===Wc)return o===xt?r.COMPRESSED_SRGB8_ETC2:r.COMPRESSED_RGB8_ETC2;if(n===Xc)return o===xt?r.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC:r.COMPRESSED_RGBA8_ETC2_EAC;if(n===qc)return r.COMPRESSED_R11_EAC;if(n===Yc)return r.COMPRESSED_SIGNED_R11_EAC;if(n===Ya)return r.COMPRESSED_RG11_EAC;if(n===Kc)return r.COMPRESSED_SIGNED_RG11_EAC}else return null;if(n===_o||n===Zc||n===Jc||n===$c||n===So||n===jc||n===Qc||n===Mo||n===eu||n===tu||n===nu||n===iu||n===su||n===ru)if(r=e.get("WEBGL_compressed_texture_astc"),r!==null){if(n===_o)return o===xt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR:r.COMPRESSED_RGBA_ASTC_4x4_KHR;if(n===Zc)return o===xt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR:r.COMPRESSED_RGBA_ASTC_5x4_KHR;if(n===Jc)return o===xt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR:r.COMPRESSED_RGBA_ASTC_5x5_KHR;if(n===$c)return o===xt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR:r.COMPRESSED_RGBA_ASTC_6x5_KHR;if(n===So)return o===xt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR:r.COMPRESSED_RGBA_ASTC_6x6_KHR;if(n===jc)return o===xt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR:r.COMPRESSED_RGBA_ASTC_8x5_KHR;if(n===Qc)return o===xt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR:r.COMPRESSED_RGBA_ASTC_8x6_KHR;if(n===Mo)return o===xt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR:r.COMPRESSED_RGBA_ASTC_8x8_KHR;if(n===eu)return o===xt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR:r.COMPRESSED_RGBA_ASTC_10x5_KHR;if(n===tu)return o===xt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR:r.COMPRESSED_RGBA_ASTC_10x6_KHR;if(n===nu)return o===xt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x8_KHR:r.COMPRESSED_RGBA_ASTC_10x8_KHR;if(n===iu)return o===xt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR:r.COMPRESSED_RGBA_ASTC_10x10_KHR;if(n===su)return o===xt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR:r.COMPRESSED_RGBA_ASTC_12x10_KHR;if(n===ru)return o===xt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR:r.COMPRESSED_RGBA_ASTC_12x12_KHR}else return null;if(n===ou||n===au||n===lu)if(r=e.get("EXT_texture_compression_bptc"),r!==null){if(n===ou)return o===xt?r.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT:r.COMPRESSED_RGBA_BPTC_UNORM_EXT;if(n===au)return r.COMPRESSED_RGB_BPTC_SIGNED_FLOAT_EXT;if(n===lu)return r.COMPRESSED_RGB_BPTC_UNSIGNED_FLOAT_EXT}else return null;if(n===cu||n===uu||n===Ka||n===hu)if(r=e.get("EXT_texture_compression_rgtc"),r!==null){if(n===cu)return r.COMPRESSED_RED_RGTC1_EXT;if(n===uu)return r.COMPRESSED_SIGNED_RED_RGTC1_EXT;if(n===Ka)return r.COMPRESSED_RED_GREEN_RGTC2_EXT;if(n===hu)return r.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT}else return null;return n===xr?s.UNSIGNED_INT_24_8:s[n]!==void 0?s[n]:null}return{convert:t}}var hb=`
void main() {

	gl_Position = vec4( position, 1.0 );

}`,fb=`
uniform sampler2DArray depthColor;
uniform float depthWidth;
uniform float depthHeight;

void main() {

	vec2 coord = vec2( gl_FragCoord.x / depthWidth, gl_FragCoord.y / depthHeight );

	if ( coord.x >= 1.0 ) {

		gl_FragDepth = texture( depthColor, vec3( coord.x - 1.0, coord.y, 1 ) ).r;

	} else {

		gl_FragDepth = texture( depthColor, vec3( coord.x, coord.y, 0 ) ).r;

	}

}`,Xf=class{constructor(){this.texture=null,this.mesh=null,this.depthNear=0,this.depthFar=0}init(e,t){if(this.texture===null){let n=new Ea(e.texture);(e.depthNear!==t.depthNear||e.depthFar!==t.depthFar)&&(this.depthNear=e.depthNear,this.depthFar=e.depthFar),this.texture=n}}getMesh(e){if(this.texture!==null&&this.mesh===null){let t=e.cameras[0].viewport,n=new nt({vertexShader:hb,fragmentShader:fb,uniforms:{depthColor:{value:this.texture},depthWidth:{value:t.z},depthHeight:{value:t.w}}});this.mesh=new ot(new Jt(20,20),n)}return this.mesh}reset(){this.texture=null,this.mesh=null}getDepthTexture(){return this.texture}},qf=class extends wi{constructor(e,t){super();let n=this,i=null,r=1,o=null,a="local-floor",l=1,c=null,u=null,h=null,f=null,d=null,m=null,x=typeof XRWebGLBinding<"u",p=new Xf,g={},y=t.getContextAttributes(),S=null,_=null,w=[],b=[],v=new Ce,M=null,A=null,T=new rn;T.viewport=new tt;let C=new rn;C.viewport=new tt;let P=[T,C],I=new Ec,D=null,B=null;this.cameraAutoUpdate=!0,this.enabled=!1,this.isPresenting=!1,this.getController=function(Y){let ae=w[Y];return ae===void 0&&(ae=new so,w[Y]=ae),ae.getTargetRaySpace()},this.getControllerGrip=function(Y){let ae=w[Y];return ae===void 0&&(ae=new so,w[Y]=ae),ae.getGripSpace()},this.getHand=function(Y){let ae=w[Y];return ae===void 0&&(ae=new so,w[Y]=ae),ae.getHandSpace()};function k(Y){let ae=b.indexOf(Y.inputSource);if(ae===-1)return;let ge=w[ae];ge!==void 0&&(ge.update(Y.inputSource,Y.frame,c||o),ge.dispatchEvent({type:Y.type,data:Y.inputSource}))}function V(){i.removeEventListener("select",k),i.removeEventListener("selectstart",k),i.removeEventListener("selectend",k),i.removeEventListener("squeeze",k),i.removeEventListener("squeezestart",k),i.removeEventListener("squeezeend",k),i.removeEventListener("end",V),i.removeEventListener("inputsourceschange",Z);for(let Y=0;Y<w.length;Y++){let ae=b[Y];ae!==null&&(b[Y]=null,w[Y].disconnect(ae))}D=null,B=null,p.reset();for(let Y in g)delete g[Y];if(e.setRenderTarget(S),d=null,f=null,h=null,i=null,_=null,oe.stop(),n.isPresenting=!1,e.setPixelRatio(M),e.setSize(v.width,v.height,!1),A!==null){let Y=A.camera;Y.fov=A.fov,Y.zoom=A.zoom,Y.updateProjectionMatrix(),A=null}n.dispatchEvent({type:"sessionend"})}this.setFramebufferScaleFactor=function(Y){r=Y,n.isPresenting===!0&&Ie("WebXRManager: Cannot change framebuffer scale while presenting.")},this.setReferenceSpaceType=function(Y){a=Y,n.isPresenting===!0&&Ie("WebXRManager: Cannot change reference space type while presenting.")},this.getReferenceSpace=function(){return c||o},this.setReferenceSpace=function(Y){c=Y},this.getBaseLayer=function(){return f!==null?f:d},this.getBinding=function(){return h===null&&x&&(h=new XRWebGLBinding(i,t)),h},this.getFrame=function(){return m},this.getSession=function(){return i},this.setSession=async function(Y){if(i=Y,i!==null){if(S=e.getRenderTarget(),i.addEventListener("select",k),i.addEventListener("selectstart",k),i.addEventListener("selectend",k),i.addEventListener("squeeze",k),i.addEventListener("squeezestart",k),i.addEventListener("squeezeend",k),i.addEventListener("end",V),i.addEventListener("inputsourceschange",Z),y.xrCompatible!==!0&&await t.makeXRCompatible(),M=e.getPixelRatio(),e.getSize(v),x&&"createProjectionLayer"in XRWebGLBinding.prototype){let ge=null,we=null,ce=null;y.depth&&(ce=y.stencil?t.DEPTH24_STENCIL8:t.DEPTH_COMPONENT24,ge=y.stencil?ki:Ui,we=y.stencil?xr:Ei);let Ve={colorFormat:t.RGBA8,depthFormat:ce,scaleFactor:r};h=this.getBinding(),f=h.createProjectionLayer(Ve),i.updateRenderState({layers:[f]}),e.setPixelRatio(1),e.setSize(f.textureWidth,f.textureHeight,!1),_=new Ln(f.textureWidth,f.textureHeight,{format:di,type:Tn,depthTexture:new is(f.textureWidth,f.textureHeight,we,void 0,void 0,void 0,void 0,void 0,void 0,ge),stencilBuffer:y.stencil,colorSpace:e.outputColorSpace,samples:y.antialias?4:0,resolveDepthBuffer:f.ignoreDepthValues===!1,resolveStencilBuffer:f.ignoreDepthValues===!1,storeMultisampledDepthBuffer:f.ignoreDepthValues===!1,storeMultisampledStencilBuffer:f.ignoreDepthValues===!1})}else{let ge={antialias:y.antialias,alpha:!0,depth:y.depth,stencil:y.stencil,framebufferScaleFactor:r};d=new XRWebGLLayer(i,t,ge),i.updateRenderState({baseLayer:d}),e.setPixelRatio(1),e.setSize(d.framebufferWidth,d.framebufferHeight,!1),_=new Ln(d.framebufferWidth,d.framebufferHeight,{format:di,type:Tn,colorSpace:e.outputColorSpace,stencilBuffer:y.stencil,resolveDepthBuffer:d.ignoreDepthValues===!1,resolveStencilBuffer:d.ignoreDepthValues===!1,storeMultisampledDepthBuffer:d.ignoreDepthValues===!1,storeMultisampledStencilBuffer:d.ignoreDepthValues===!1})}_.isXRRenderTarget=!0,this.setFoveation(l),c=null,o=await i.requestReferenceSpace(a),oe.setContext(i),oe.start(),n.isPresenting=!0,n.dispatchEvent({type:"sessionstart"})}},this.getEnvironmentBlendMode=function(){if(i!==null)return i.environmentBlendMode},this.getDepthTexture=function(){return p.getDepthTexture()};function Z(Y){for(let ae=0;ae<Y.removed.length;ae++){let ge=Y.removed[ae],we=b.indexOf(ge);we>=0&&(b[we]=null,w[we].disconnect(ge))}for(let ae=0;ae<Y.added.length;ae++){let ge=Y.added[ae],we=b.indexOf(ge);if(we===-1){for(let Ve=0;Ve<w.length;Ve++)if(Ve>=b.length){b.push(ge),we=Ve;break}else if(b[Ve]===null){b[Ve]=ge,we=Ve;break}if(we===-1)break}let ce=w[we];ce&&ce.connect(ge)}}function U(Y,ae){ae===null?Y.matrixWorld.copy(Y.matrix):Y.matrixWorld.multiplyMatrices(ae.matrixWorld,Y.matrix),Y.matrixWorldInverse.copy(Y.matrixWorld).invert()}this.updateCamera=function(Y){if(i===null)return;let ae=Y.near,ge=Y.far;p.texture!==null&&(p.depthNear>0&&(ae=p.depthNear),p.depthFar>0&&(ge=p.depthFar)),I.near=C.near=T.near=ae,I.far=C.far=T.far=ge,(D!==I.near||B!==I.far)&&(i.updateRenderState({depthNear:I.near,depthFar:I.far}),D=I.near,B=I.far),I.layers.mask=Y.layers.mask|6,T.layers.mask=I.layers.mask&-5,C.layers.mask=I.layers.mask&-3;let we=Y.parent,ce=I.cameras;U(I,we);for(let Ve=0;Ve<ce.length;Ve++)U(ce[Ve],we);I.projectionMatrix.copy(T.projectionMatrix),I.projectionMatrixInverse.copy(T.projectionMatrixInverse),A===null&&Y.isPerspectiveCamera&&(A={camera:Y,fov:Y.fov,zoom:Y.zoom}),G(Y,I,we)};function G(Y,ae,ge){ge===null?Y.matrix.copy(ae.matrixWorld):(Y.matrix.copy(ge.matrixWorld),Y.matrix.invert(),Y.matrix.multiply(ae.matrixWorld)),Y.matrix.decompose(Y.position,Y.quaternion,Y.scale),Y.updateMatrixWorld(!0),Y.projectionMatrix.copy(ae.projectionMatrix),Y.projectionMatrixInverse.copy(ae.projectionMatrixInverse),Y.isPerspectiveCamera&&(Y.fov=rr*2*Math.atan(1/Y.projectionMatrix.elements[5]),Y.zoom=1)}this.getCamera=function(){return I},this.getFoveation=function(){if(!(f===null&&d===null))return l},this.setFoveation=function(Y){l=Y,f!==null&&(f.fixedFoveation=Y),d!==null&&d.fixedFoveation!==void 0&&(d.fixedFoveation=Y)},this.hasDepthSensing=function(){return p.texture!==null},this.getDepthSensingMesh=function(){return p.getMesh(I)},this.getCameraTexture=function(Y){return g[Y]};let H=null;function J(Y,ae){if(u=ae.getViewerPose(c||o),m=ae,u!==null){let ge=u.views;d!==null&&(e.setRenderTargetFramebuffer(_,d.framebuffer),e.setRenderTarget(_));let we=!1;ge.length!==I.cameras.length&&(I.cameras.length=0,we=!0);for(let Ue=0;Ue<ge.length;Ue++){let ct=ge[Ue],Ut=null;if(d!==null)Ut=d.getViewport(ct);else{let gn=h.getViewSubImage(f,ct);Ut=gn.viewport,Ue===0&&(e.setRenderTargetTextures(_,gn.colorTexture,gn.depthStencilTexture),e.setRenderTarget(_))}let st=P[Ue];st===void 0&&(st=new rn,st.layers.enable(Ue),st.viewport=new tt,P[Ue]=st),st.matrix.fromArray(ct.transform.matrix),st.matrix.decompose(st.position,st.quaternion,st.scale),st.projectionMatrix.fromArray(ct.projectionMatrix),st.projectionMatrixInverse.copy(st.projectionMatrix).invert(),st.viewport.set(Ut.x,Ut.y,Ut.width,Ut.height),Ue===0&&(I.matrix.copy(st.matrix),I.matrix.decompose(I.position,I.quaternion,I.scale)),we===!0&&I.cameras.push(st)}let ce=i.enabledFeatures;if(ce&&ce.includes("depth-sensing")&&i.depthUsage=="gpu-optimized"&&x){h=n.getBinding();let Ue=h.getDepthInformation(ge[0]);Ue&&Ue.isValid&&Ue.texture&&p.init(Ue,i.renderState)}if(ce&&ce.includes("camera-access")&&x){e.state.unbindTexture(),h=n.getBinding();for(let Ue=0;Ue<ge.length;Ue++){let ct=ge[Ue].camera;if(ct){let Ut=g[ct];Ut||(Ut=new Ea,g[ct]=Ut);let st=h.getCameraImage(ct);Ut.sourceTexture=st}}}}for(let ge=0;ge<w.length;ge++){let we=b[ge],ce=w[ge];we!==null&&ce!==void 0&&ce.update(we,ae,c||o)}H&&H(Y,ae),ae.detectedPlanes&&n.dispatchEvent({type:"planesdetected",data:ae}),m=null}let oe=new bg;oe.setAnimationLoop(J),this.setAnimationLoop=function(Y){H=Y},this.dispose=function(){}}},db=new Me,Ng=new Ge;Ng.set(-1,0,0,0,1,0,0,0,1);function pb(s,e){function t(p,g){p.matrixAutoUpdate===!0&&p.updateMatrix(),g.value.copy(p.matrix)}function n(p,g){g.color.getRGB(p.fogColor.value,Lf(s)),g.isFog?(p.fogNear.value=g.near,p.fogFar.value=g.far):g.isFogExp2&&(p.fogDensity.value=g.density)}function i(p,g,y,S,_){g.isNodeMaterial?g.uniformsNeedUpdate=!1:g.isMeshBasicMaterial?r(p,g):g.isMeshLambertMaterial?(r(p,g),g.envMap&&(p.envMapIntensity.value=g.envMapIntensity)):g.isMeshToonMaterial?(r(p,g),h(p,g)):g.isMeshPhongMaterial?(r(p,g),u(p,g),g.envMap&&(p.envMapIntensity.value=g.envMapIntensity)):g.isMeshStandardMaterial?(r(p,g),f(p,g),g.isMeshPhysicalMaterial&&d(p,g,_)):g.isMeshMatcapMaterial?(r(p,g),m(p,g)):g.isMeshDepthMaterial?r(p,g):g.isMeshDistanceMaterial?(r(p,g),x(p,g)):g.isMeshNormalMaterial?r(p,g):g.isLineBasicMaterial?(o(p,g),g.isLineDashedMaterial&&a(p,g)):g.isPointsMaterial?l(p,g,y,S):g.isSpriteMaterial?c(p,g):g.isShadowMaterial?(p.color.value.copy(g.color),p.opacity.value=g.opacity):g.isShaderMaterial&&(g.uniformsNeedUpdate=!1)}function r(p,g){p.opacity.value=g.opacity,g.color&&p.diffuse.value.copy(g.color),g.emissive&&p.emissive.value.copy(g.emissive).multiplyScalar(g.emissiveIntensity),g.map&&(p.map.value=g.map,t(g.map,p.mapTransform)),g.alphaMap&&(p.alphaMap.value=g.alphaMap,t(g.alphaMap,p.alphaMapTransform)),g.bumpMap&&(p.bumpMap.value=g.bumpMap,t(g.bumpMap,p.bumpMapTransform),p.bumpScale.value=g.bumpScale,g.side===ln&&(p.bumpScale.value*=-1)),g.normalMap&&(p.normalMap.value=g.normalMap,t(g.normalMap,p.normalMapTransform),p.normalScale.value.copy(g.normalScale),g.side===ln&&p.normalScale.value.negate()),g.displacementMap&&(p.displacementMap.value=g.displacementMap,t(g.displacementMap,p.displacementMapTransform),p.displacementScale.value=g.displacementScale,p.displacementBias.value=g.displacementBias),g.emissiveMap&&(p.emissiveMap.value=g.emissiveMap,t(g.emissiveMap,p.emissiveMapTransform)),g.specularMap&&(p.specularMap.value=g.specularMap,t(g.specularMap,p.specularMapTransform)),g.alphaTest>0&&(p.alphaTest.value=g.alphaTest);let y=e.get(g),S=y.envMap,_=y.envMapRotation;S&&(p.envMap.value=S,p.envMapRotation.value.setFromMatrix4(db.makeRotationFromEuler(_)).transpose(),S.isCubeTexture&&S.isRenderTargetTexture===!1&&p.envMapRotation.value.premultiply(Ng),p.reflectivity.value=g.reflectivity,p.ior.value=g.ior,p.refractionRatio.value=g.refractionRatio),g.lightMap&&(p.lightMap.value=g.lightMap,p.lightMapIntensity.value=g.lightMapIntensity,t(g.lightMap,p.lightMapTransform)),g.aoMap&&(p.aoMap.value=g.aoMap,p.aoMapIntensity.value=g.aoMapIntensity,t(g.aoMap,p.aoMapTransform))}function o(p,g){p.diffuse.value.copy(g.color),p.opacity.value=g.opacity,g.map&&(p.map.value=g.map,t(g.map,p.mapTransform))}function a(p,g){p.dashSize.value=g.dashSize,p.totalSize.value=g.dashSize+g.gapSize,p.scale.value=g.scale}function l(p,g,y,S){p.diffuse.value.copy(g.color),p.opacity.value=g.opacity,p.size.value=g.size*y,p.scale.value=S*.5,g.map&&(p.map.value=g.map,t(g.map,p.uvTransform)),g.alphaMap&&(p.alphaMap.value=g.alphaMap,t(g.alphaMap,p.alphaMapTransform)),g.alphaTest>0&&(p.alphaTest.value=g.alphaTest)}function c(p,g){p.diffuse.value.copy(g.color),p.opacity.value=g.opacity,p.rotation.value=g.rotation,g.map&&(p.map.value=g.map,t(g.map,p.mapTransform)),g.alphaMap&&(p.alphaMap.value=g.alphaMap,t(g.alphaMap,p.alphaMapTransform)),g.alphaTest>0&&(p.alphaTest.value=g.alphaTest)}function u(p,g){p.specular.value.copy(g.specular),p.shininess.value=Math.max(g.shininess,1e-4)}function h(p,g){g.gradientMap&&(p.gradientMap.value=g.gradientMap)}function f(p,g){p.metalness.value=g.metalness,g.metalnessMap&&(p.metalnessMap.value=g.metalnessMap,t(g.metalnessMap,p.metalnessMapTransform)),p.roughness.value=g.roughness,g.roughnessMap&&(p.roughnessMap.value=g.roughnessMap,t(g.roughnessMap,p.roughnessMapTransform)),g.envMap&&(p.envMapIntensity.value=g.envMapIntensity)}function d(p,g,y){p.ior.value=g.ior,g.diffuseRoughness>0&&(p.diffuseRoughness.value=g.diffuseRoughness,g.diffuseRoughnessMap&&(p.diffuseRoughnessMap.value=g.diffuseRoughnessMap,t(g.diffuseRoughnessMap,p.diffuseRoughnessMapTransform))),g.sheen>0&&(p.sheenColor.value.copy(g.sheenColor).multiplyScalar(g.sheen),p.sheenRoughness.value=g.sheenRoughness,g.sheenColorMap&&(p.sheenColorMap.value=g.sheenColorMap,t(g.sheenColorMap,p.sheenColorMapTransform)),g.sheenRoughnessMap&&(p.sheenRoughnessMap.value=g.sheenRoughnessMap,t(g.sheenRoughnessMap,p.sheenRoughnessMapTransform))),g.clearcoat>0&&(p.clearcoat.value=g.clearcoat,p.clearcoatRoughness.value=g.clearcoatRoughness,g.clearcoatMap&&(p.clearcoatMap.value=g.clearcoatMap,t(g.clearcoatMap,p.clearcoatMapTransform)),g.clearcoatRoughnessMap&&(p.clearcoatRoughnessMap.value=g.clearcoatRoughnessMap,t(g.clearcoatRoughnessMap,p.clearcoatRoughnessMapTransform)),g.clearcoatNormalMap&&(p.clearcoatNormalMap.value=g.clearcoatNormalMap,t(g.clearcoatNormalMap,p.clearcoatNormalMapTransform),p.clearcoatNormalScale.value.copy(g.clearcoatNormalScale),g.side===ln&&p.clearcoatNormalScale.value.negate())),g.dispersion>0&&(p.dispersion.value=g.dispersion),g.retroreflectivity>0&&(p.retroreflectivity.value=g.retroreflectivity),g.iridescence>0&&(p.iridescence.value=g.iridescence,p.iridescenceIOR.value=g.iridescenceIOR,p.iridescenceThicknessMinimum.value=g.iridescenceThicknessMinimum,p.iridescenceThicknessMaximum.value=g.iridescenceThicknessMaximum,g.iridescenceMap&&(p.iridescenceMap.value=g.iridescenceMap,t(g.iridescenceMap,p.iridescenceMapTransform)),g.iridescenceThicknessMap&&(p.iridescenceThicknessMap.value=g.iridescenceThicknessMap,t(g.iridescenceThicknessMap,p.iridescenceThicknessMapTransform))),g.transmission>0&&(p.transmission.value=g.transmission,p.transmissionSamplerMap.value=y.texture,p.transmissionSamplerSize.value.set(y.width,y.height),g.transmissionMap&&(p.transmissionMap.value=g.transmissionMap,t(g.transmissionMap,p.transmissionMapTransform)),p.thickness.value=g.thickness,g.thicknessMap&&(p.thicknessMap.value=g.thicknessMap,t(g.thicknessMap,p.thicknessMapTransform)),p.attenuationDistance.value=g.attenuationDistance,p.attenuationColor.value.copy(g.attenuationColor)),g.anisotropy>0&&(p.anisotropyVector.value.set(g.anisotropy*Math.cos(g.anisotropyRotation),g.anisotropy*Math.sin(g.anisotropyRotation)),g.anisotropyMap&&(p.anisotropyMap.value=g.anisotropyMap,t(g.anisotropyMap,p.anisotropyMapTransform))),p.specularIntensity.value=g.specularIntensity,p.specularColor.value.copy(g.specularColor),g.specularColorMap&&(p.specularColorMap.value=g.specularColorMap,t(g.specularColorMap,p.specularColorMapTransform)),g.specularIntensityMap&&(p.specularIntensityMap.value=g.specularIntensityMap,t(g.specularIntensityMap,p.specularIntensityMapTransform))}function m(p,g){g.matcap&&(p.matcap.value=g.matcap)}function x(p,g){let y=e.get(g).light;p.referencePosition.value.setFromMatrixPosition(y.matrixWorld),p.nearDistance.value=y.shadow.camera.near,p.farDistance.value=y.shadow.camera.far}return{refreshFogUniforms:n,refreshMaterialUniforms:i}}function mb(s,e,t,n){let i={},r={};function o(y,S){let _=S.program;n.uniformBlockBinding(y,_,i[y.id])}function a(y,S){let _=i[y.id];_===void 0&&(m(y),_=l(y),i[y.id]=_,y.addEventListener("dispose",p));let w=S.program;n.updateUBOMapping(y,w);let b=e.render.frame;r[y.id]!==b&&(c(y),r[y.id]=b)}function l(y){let S=s.createBuffer(),_=y.__size,w=y.usage;return s.bindBuffer(s.UNIFORM_BUFFER,S),s.bufferData(s.UNIFORM_BUFFER,_,w),s.bindBuffer(s.UNIFORM_BUFFER,null),S}function c(y){let S=i[y.id],_=y.uniforms,w=y.__cache;s.bindBuffer(s.UNIFORM_BUFFER,S);for(let b=0,v=_.length;b<v;b++){let M=_[b];if(Array.isArray(M))for(let A=0,T=M.length;A<T;A++)u(M[A],b,A,w);else u(M,b,0,w)}s.bindBuffer(s.UNIFORM_BUFFER,null)}function u(y,S,_,w){if(f(y,S,_,w)===!0){let b=y.__offset,v=y.value;if(Array.isArray(v)){let M=0;for(let A=0;A<v.length;A++){let T=v[A],C=x(T,!0);h(T,y.__data,M),M+=C.storage/Float32Array.BYTES_PER_ELEMENT}}else h(v,y.__data,0);s.bufferSubData(s.UNIFORM_BUFFER,b,y.__data)}}function h(y,S,_){typeof y=="number"||typeof y=="boolean"?S[_]=y:y.isMatrix3?(S[_]=y.elements[0],S[_+1]=y.elements[1],S[_+2]=y.elements[2],S[_+3]=0,S[_+4]=y.elements[3],S[_+5]=y.elements[4],S[_+6]=y.elements[5],S[_+7]=0,S[_+8]=y.elements[6],S[_+9]=y.elements[7],S[_+10]=y.elements[8],S[_+11]=0):ArrayBuffer.isView(y)?S.set(y.subarray(0,S.length-_),_):y.toArray(S,_)}function f(y,S,_,w){let b=y.value,v=S+"_"+_;if(Array.isArray(b)){w[v]===void 0&&(w[v]=[]);let M=w[v],A=!1;for(let T=0;T<b.length;T++)d(b[T],M,T)===!0&&(A=!0);return A}return d(b,w,v)}function d(y,S,_){if(S[_]===void 0)return typeof y=="number"||typeof y=="boolean"?S[_]=y:ArrayBuffer.isView(y)?S[_]=y.slice():S[_]=y.clone(),!0;{let w=S[_];if(typeof y=="number"||typeof y=="boolean"){if(w!==y)return S[_]=y,!0}else{if(ArrayBuffer.isView(y))return!0;if(w.equals(y)===!1)return w.copy(y),!0}}return!1}function m(y){let S=y.uniforms,_=0,w=16;for(let v=0,M=S.length;v<M;v++){let A=Array.isArray(S[v])?S[v]:[S[v]];for(let T=0,C=A.length;T<C;T++){let P=A[T],I=Array.isArray(P.value)?P.value:[P.value],D=Array.isArray(S[v])||Array.isArray(P.value),B=_;for(let V=0,Z=I.length;V<Z;V++){let U=I[V],G=x(U,D),H=_%w,J=H%G.boundary,oe=H+J;_+=J,oe!==0&&w-oe<G.storage&&(_+=w-oe),V===0&&(B=_),_+=G.storage}let k=P.type==="int"?Int32Array:P.type==="uint"?Uint32Array:Float32Array;P.__data=new k((_-B)/Float32Array.BYTES_PER_ELEMENT),P.__offset=B}}let b=_%w;return b>0&&(_+=w-b),y.__size=_,y.__cache={},this}function x(y,S){let _={boundary:0,storage:0};return typeof y=="number"||typeof y=="boolean"?(_.boundary=4,_.storage=4):y.isVector2?(_.boundary=8,_.storage=8):y.isVector3||y.isColor?(_.boundary=16,_.storage=12):y.isVector4?(_.boundary=16,_.storage=16):y.isMatrix3?(_.boundary=16,_.storage=48):y.isMatrix4?(_.boundary=16,_.storage=64):y.isTexture?Ie("WebGLRenderer: Texture samplers can not be part of an uniforms group."):ArrayBuffer.isView(y)?(_.boundary=16,_.storage=y.byteLength):Ie("WebGLRenderer: Unsupported uniform value type.",y),S===!0&&(_.boundary=16,_.storage=Math.ceil(_.storage/16)*16),_}function p(y){let S=y.target;S.removeEventListener("dispose",p),s.deleteBuffer(i[S.id]),delete i[S.id],delete r[S.id]}function g(){for(let y in i)s.deleteBuffer(i[y]);i={},r={}}return{bind:o,update:a,dispose:g}}var gb=new Uint16Array([12469,15057,12620,14925,13266,14620,13807,14376,14323,13990,14545,13625,14713,13328,14840,12882,14931,12528,14996,12233,15039,11829,15066,11525,15080,11295,15085,10976,15082,10705,15073,10495,13880,14564,13898,14542,13977,14430,14158,14124,14393,13732,14556,13410,14702,12996,14814,12596,14891,12291,14937,11834,14957,11489,14958,11194,14943,10803,14921,10506,14893,10278,14858,9960,14484,14039,14487,14025,14499,13941,14524,13740,14574,13468,14654,13106,14743,12678,14818,12344,14867,11893,14889,11509,14893,11180,14881,10751,14852,10428,14812,10128,14765,9754,14712,9466,14764,13480,14764,13475,14766,13440,14766,13347,14769,13070,14786,12713,14816,12387,14844,11957,14860,11549,14868,11215,14855,10751,14825,10403,14782,10044,14729,9651,14666,9352,14599,9029,14967,12835,14966,12831,14963,12804,14954,12723,14936,12564,14917,12347,14900,11958,14886,11569,14878,11247,14859,10765,14828,10401,14784,10011,14727,9600,14660,9289,14586,8893,14508,8533,15111,12234,15110,12234,15104,12216,15092,12156,15067,12010,15028,11776,14981,11500,14942,11205,14902,10752,14861,10393,14812,9991,14752,9570,14682,9252,14603,8808,14519,8445,14431,8145,15209,11449,15208,11451,15202,11451,15190,11438,15163,11384,15117,11274,15055,10979,14994,10648,14932,10343,14871,9936,14803,9532,14729,9218,14645,8742,14556,8381,14461,8020,14365,7603,15273,10603,15272,10607,15267,10619,15256,10631,15231,10614,15182,10535,15118,10389,15042,10167,14963,9787,14883,9447,14800,9115,14710,8665,14615,8318,14514,7911,14411,7507,14279,7198,15314,9675,15313,9683,15309,9712,15298,9759,15277,9797,15229,9773,15166,9668,15084,9487,14995,9274,14898,8910,14800,8539,14697,8234,14590,7790,14479,7409,14367,7067,14178,6621,15337,8619,15337,8631,15333,8677,15325,8769,15305,8871,15264,8940,15202,8909,15119,8775,15022,8565,14916,8328,14804,8009,14688,7614,14569,7287,14448,6888,14321,6483,14088,6171,15350,7402,15350,7419,15347,7480,15340,7613,15322,7804,15287,7973,15229,8057,15148,8012,15046,7846,14933,7611,14810,7357,14682,7069,14552,6656,14421,6316,14251,5948,14007,5528,15356,5942,15356,5977,15353,6119,15348,6294,15332,6551,15302,6824,15249,7044,15171,7122,15070,7050,14949,6861,14818,6611,14679,6349,14538,6067,14398,5651,14189,5311,13935,4958,15359,4123,15359,4153,15356,4296,15353,4646,15338,5160,15311,5508,15263,5829,15188,6042,15088,6094,14966,6001,14826,5796,14678,5543,14527,5287,14377,4985,14133,4586,13869,4257,15360,1563,15360,1642,15358,2076,15354,2636,15341,3350,15317,4019,15273,4429,15203,4732,15105,4911,14981,4932,14836,4818,14679,4621,14517,4386,14359,4156,14083,3795,13808,3437,15360,122,15360,137,15358,285,15355,636,15344,1274,15322,2177,15281,2765,15215,3223,15120,3451,14995,3569,14846,3567,14681,3466,14511,3305,14344,3121,14037,2800,13753,2467,15360,0,15360,1,15359,21,15355,89,15346,253,15325,479,15287,796,15225,1148,15133,1492,15008,1749,14856,1882,14685,1886,14506,1783,14324,1608,13996,1398,13702,1183]),Hi=null;function xb(){return Hi===null&&(Hi=new Ti(gb,16,16,Fs,Ai),Hi.name="DFG_LUT",Hi.minFilter=Zt,Hi.magFilter=Zt,Hi.wrapS=ci,Hi.wrapT=ci,Hi.generateMipmaps=!1,Hi.needsUpdate=!0),Hi}var Su=class{constructor(e={}){let{canvas:t=Km(),context:n=null,depth:i=!0,stencil:r=!1,alpha:o=!1,antialias:a=!1,premultipliedAlpha:l=!0,preserveDrawingBuffer:c=!1,powerPreference:u="default",failIfMajorPerformanceCaveat:h=!1,reversedDepthBuffer:f=!1,outputBufferType:d=Tn}=e;this.isWebGLRenderer=!0;let m;if(n!==null){if(typeof WebGLRenderingContext<"u"&&n instanceof WebGLRenderingContext)throw new Error("THREE.WebGLRenderer: WebGL 1 is not supported since r163.");m=n.getContextAttributes().alpha}else m=o;let x=d,p=new Set([Oc,Bc,Fc]),g=new Set([Tn,Ei,yo,xr,Nc,Dc]),y=new Uint32Array(4),S=new Int32Array(4),_={textures:[],min:[],max:[],resolution:[],intensity:[]},w=null,b=null,v=[],M=[],A=null;this.domElement=t,this.debug={checkShaderErrors:!0,diagnostics:{keywords:!1},onShaderError:null},this.autoClear=!0,this.autoClearColor=!0,this.autoClearDepth=!0,this.autoClearStencil=!0,this.sortObjects=!0,this.clippingPlanes=[],this.localClippingEnabled=!1,this.toneMapping=zi,this.toneMappingExposure=1,this.transmissionResolutionScale=1;let T=this,C=!1,P=null,I=null,D=null,B=null;this._outputColorSpace=sn;let k=0,V=0,Z=null,U=-1,G=null,H=new tt,J=new tt,oe=null,Y=new Ne(0),ae=0,ge=t.width,we=t.height,ce=1,Ve=null,Vt=null,Ue=new tt(0,0,ge,we),ct=new tt(0,0,ge,we),Ut=!1,st=new Fi,gn=new fc,Ht=!1,si=!1,Ft=new Me,xi=new N,xn=new tt,Kn={background:null,fog:null,environment:null,overrideMaterial:null,isScene:!0},ri=!1;function oi(){return Z===null?ce:1}let z=n;function ai(R,O){return t.getContext(R,O)}let Bt,Ot,fe,tn,Be,Xe,L,E,W,ie,ee,ue,de,j,Q,he,be,F,$,se,le,xe,ve;try{let R={alpha:!0,depth:i,stencil:r,antialias:a,premultipliedAlpha:l,preserveDrawingBuffer:c,powerPreference:u,failIfMajorPerformanceCaveat:h};if("setAttribute"in t&&t.setAttribute("data-engine",`three.js r${"188"}`),t.addEventListener("webglcontextlost",Ze,!1),t.addEventListener("webglcontextrestored",Re,!1),t.addEventListener("webglcontextcreationerror",ye,!1),z===null){let O="webgl2";if(z=ai(O,R),z===null)throw ai(O)?new Error("THREE.WebGLRenderer: Error creating WebGL context with your selected attributes."):new Error("THREE.WebGLRenderer: Error creating WebGL context.")}Oe()}catch(R){throw t.removeEventListener("webglcontextlost",Ze,!1),t.removeEventListener("webglcontextrestored",Re,!1),t.removeEventListener("webglcontextcreationerror",ye,!1),ze("WebGLRenderer: "+R.message),R}function Oe(){Bt=new RS(z),Bt.init(),le=new ub(z,Bt),Ot=new xS(z,Bt,e,le),fe=new lb(z,Bt),Ot.reversedDepthBuffer&&f&&fe.buffers.depth.setReversed(!0),I=z.createFramebuffer(),D=z.createFramebuffer(),B=z.createFramebuffer(),tn=new IS(z),Be=new KM,Xe=new cb(z,Bt,fe,Be,Ot,le,tn),L=new AS(T),E=new Pv(z),xe=new mS(z,E),W=new CS(z,E,tn,xe),ie=new NS(z,W,E,xe,tn),F=new LS(z,Ot,Xe),Q=new vS(Be),ee=new YM(T,L,Bt,Ot,xe,Q),ue=new pb(T,Be),de=new JM,j=new nb(Bt),be=new pS(T,L,fe,ie,m,l),he=new ab(T,ie,Ot),ve=new mb(z,tn,Ot,fe),$=new gS(z,Bt,tn),se=new PS(z,Bt,tn),tn.programs=ee.programs,T.capabilities=Ot,T.extensions=Bt,T.properties=Be,T.renderLists=de,T.shadowMap=he,T.state=fe,T.info=tn}x!==Tn&&(A=new US(x,t.width,t.height,a,i,r));let re=new qf(T,z);this.xr=re,this.getContext=function(){return z},this.getContextAttributes=function(){return z.getContextAttributes()},this.forceContextLoss=function(){let R=Bt.get("WEBGL_lose_context");R&&R.loseContext()},this.forceContextRestore=function(){let R=Bt.get("WEBGL_lose_context");R&&R.restoreContext()},this.getPixelRatio=function(){return ce},this.setPixelRatio=function(R){R===void 0||R===ce||(ce=R,this.setSize(ge,we,!1))},this.getSize=function(R){return R.set(ge,we)},this.setSize=function(R,O,K=!0){if(re.isPresenting){Ie("WebGLRenderer: Can't change size while VR device is presenting.");return}ge=R,we=O,t.width=Math.floor(R*ce),t.height=Math.floor(O*ce),K===!0&&(t.style.width=R+"px",t.style.height=O+"px"),A!==null&&A.setSize(t.width,t.height),this.setViewport(0,0,R,O)},this.getDrawingBufferSize=function(R){return R.set(ge*ce,we*ce).floor()},this.setDrawingBufferSize=function(R,O,K){ge=R,we=O,ce=K,t.width=Math.floor(R*K),t.height=Math.floor(O*K),A!==null&&A.setSize(t.width,t.height),this.setViewport(0,0,R,O)},this.setEffects=function(R){if(x===Tn){ze("WebGLRenderer: setEffects() requires outputBufferType set to HalfFloatType or FloatType.");return}if(R){for(let O=0;O<R.length;O++)if(R[O].isOutputPass===!0){Ie("WebGLRenderer: OutputPass is not needed in setEffects(). Tone mapping and color space conversion are applied automatically.");break}}A.setEffects(R||[])},this.getCurrentViewport=function(R){return R.copy(H)},this.getViewport=function(R){return R.copy(Ue)},this.setViewport=function(R,O,K,X){R.isVector4?Ue.set(R.x,R.y,R.z,R.w):Ue.set(R,O,K,X),fe.viewport(H.copy(Ue).multiplyScalar(oi()).round())},this.getScissor=function(R){return R.copy(ct)},this.setScissor=function(R,O,K,X){R.isVector4?ct.set(R.x,R.y,R.z,R.w):ct.set(R,O,K,X),fe.scissor(J.copy(ct).multiplyScalar(oi()).round())},this.getScissorTest=function(){return Ut},this.setScissorTest=function(R){fe.setScissorTest(Ut=R)},this.setOpaqueSort=function(R){Ve=R},this.setTransparentSort=function(R){Vt=R},this.getClearColor=function(R){return R.copy(be.getClearColor())},this.setClearColor=function(){be.setClearColor(...arguments)},this.getClearAlpha=function(){return be.getClearAlpha()},this.setClearAlpha=function(){be.setClearAlpha(...arguments)},this.clear=function(R=!0,O=!0,K=!0){let X=0;if(R){let q=!1;if(Z!==null){let pe=Z.texture.format;q=p.has(pe)}if(q){let pe=Z.texture.type,Te=g.has(pe),me=be.getClearColor(),Se=be.getClearAlpha(),Le=me.r,He=me.g,rt=me.b;Te?(y[0]=Le,y[1]=He,y[2]=rt,y[3]=Se,z.clearBufferuiv(z.COLOR,0,y)):(S[0]=Le,S[1]=He,S[2]=rt,S[3]=Se,z.clearBufferiv(z.COLOR,0,S))}else X|=z.COLOR_BUFFER_BIT}O&&(X|=z.DEPTH_BUFFER_BIT,this.state.buffers.depth.setMask(!0)),K&&(X|=z.STENCIL_BUFFER_BIT,this.state.buffers.stencil.setMask(4294967295)),X!==0&&z.clear(X)},this.clearColor=function(){this.clear(!0,!1,!1)},this.clearDepth=function(){this.clear(!1,!0,!1)},this.clearStencil=function(){this.clear(!1,!1,!0)},this.setNodesHandler=function(R){R.setRenderer(this),P=R},this.dispose=function(){t.removeEventListener("webglcontextlost",Ze,!1),t.removeEventListener("webglcontextrestored",Re,!1),t.removeEventListener("webglcontextcreationerror",ye,!1),A!==null&&A.dispose(),be.dispose(),de.dispose(),j.dispose(),Xe.dispose(),Be.dispose(),L.dispose(),ie.dispose(),W.dispose(),xe.dispose(),ve.dispose(),ee.dispose(),re.dispose(),re.removeEventListener("sessionstart",mp),re.removeEventListener("sessionend",gp),Ys.stop()};function Ze(R){R.preventDefault(),pa("WebGLRenderer: Context Lost."),C=!0}function Re(){pa("WebGLRenderer: Context Restored."),C=!1;let R=tn.autoReset,O=he.enabled,K=he.autoUpdate,X=he.needsUpdate,q=he.type;Oe(),tn.autoReset=R,he.enabled=O,he.autoUpdate=K,he.needsUpdate=X,he.type=q}function ye(R){ze("WebGLRenderer: A WebGL context could not be created. Reason: ",R.statusMessage)}function Je(R){let O=R.target;O.removeEventListener("dispose",Je),Qt(O)}function Qt(R){vi(R),Be.remove(R)}function vi(R){let O=Be.get(R).programs;O!==void 0&&(O.forEach(function(K){ee.releaseProgram(K)}),(R.isShaderMaterial||R.isNodeMaterial)&&ee.releaseShaderCache(R))}this.renderBufferDirect=function(R,O,K,X,q,pe){O===null&&(O=Kn);let Te=q.isMesh&&q.matrixWorld.determinantAffine()<0,me=_x(R,O,K,X,q);fe.setMaterial(X,Te);let Se=K.index,Le=1;if(X.wireframe===!0){if(Se=W.getWireframeAttribute(K),Se===void 0)return;Le=2}let He=K.drawRange,rt=K.attributes.position,Ae=He.start*Le,et=(He.start+He.count)*Le;pe!==null&&(Ae=Math.max(Ae,pe.start*Le),et=Math.min(et,(pe.start+pe.count)*Le)),Se!==null?(Ae=Math.max(Ae,0),et=Math.min(et,Se.count)):rt!=null&&(Ae=Math.max(Ae,0),et=Math.min(et,rt.count));let Gt=et-Ae;if(Gt<0||Gt===1/0)return;xe.setup(q,X,me,K,Se);let At,wt=$;if(Se!==null&&(At=E.get(Se),wt=se,wt.setIndex(At)),q.isMesh)X.wireframe===!0?(fe.setLineWidth(X.wireframeLinewidth*oi()),wt.setMode(z.LINES)):wt.setMode(z.TRIANGLES);else if(q.isLine){let _n=X.linewidth;_n===void 0&&(_n=1),fe.setLineWidth(_n*oi()),q.isLineSegments?wt.setMode(z.LINES):q.isLineLoop?wt.setMode(z.LINE_LOOP):wt.setMode(z.LINE_STRIP)}else q.isPoints?wt.setMode(z.POINTS):q.isSprite&&wt.setMode(z.TRIANGLES);if(q.isBatchedMesh)if(Bt.get("WEBGL_multi_draw"))wt.renderMultiDraw(q._multiDrawStarts,q._multiDrawCounts,q._multiDrawCount);else{let _n=q._multiDrawStarts,Ee=q._multiDrawCounts,Rn=q._multiDrawCount,ft=Se?E.get(Se).bytesPerElement:1,Ks=Be.get(X).currentProgram.getUniforms();for(let Sn=0;Sn<Rn;Sn++)Ks.setValue(z,"_gl_DrawID",Sn),wt.render(_n[Sn]/ft,Ee[Sn])}else if(q.isInstancedMesh)wt.renderInstances(Ae,Gt,q.count);else if(K.isInstancedBufferGeometry){let _n=K._maxInstanceCount!==void 0?K._maxInstanceCount:1/0,Ee=Math.min(K.instanceCount,_n);wt.renderInstances(Ae,Gt,Ee)}else wt.render(Ae,Gt)};function pp(R,O,K,X){P!==null&&R.isNodeMaterial&&P.setObject(X,R),Ht===!0&&Q.setState(R,K,!1),R.transparent===!0&&R.side===at&&R.forceSinglePass===!1?(R.side=ln,R.needsUpdate=!0,Qo(R,O,X),R.side=Un,R.needsUpdate=!0,Qo(R,O,X),R.side=at):Qo(R,O,X)}this.compile=function(R,O,K=null){K===null&&(K=R),P!==null&&P.renderStart(R,O,K),b=j.get(K),b.init(O),M.push(b),K.traverseVisible(function(q){q.isLight&&q.layers.test(O.layers)&&(b.pushLight(q),q.castShadow&&b.pushShadow(q))}),R!==K&&R.traverseVisible(function(q){q.isLight&&q.layers.test(O.layers)&&(b.pushLight(q),q.castShadow&&b.pushShadow(q))}),b.setupLights(),P!==null&&P.updateLights(b.state.lightsArray),si=this.localClippingEnabled,Ht=Q.init(this.clippingPlanes,si),Ht===!0&&Q.setGlobalState(this.clippingPlanes,O),P!==null&&he.render(b.state.shadowsArray,K,O);let X=new Set;return R.traverse(function(q){if(!(q.isMesh||q.isPoints||q.isLine||q.isSprite))return;let pe=q.material;if(pe)if(Array.isArray(pe))for(let Te=0;Te<pe.length;Te++){let me=pe[Te];pp(me,K,O,q),X.add(me)}else pp(pe,K,O,q),X.add(pe)}),b=M.pop(),P!==null&&P.renderEnd(),X},this.compileAsync=function(R,O,K=null){let X=this.compile(R,O,K);return new Promise(q=>{function pe(){if(X.forEach(function(Te){let Se=Be.get(Te).currentProgram;(Se===void 0||Se.isReady())&&X.delete(Te)}),X.size===0){q(R);return}setTimeout(pe,10)}Bt.get("KHR_parallel_shader_compile")!==null?pe():setTimeout(pe,10)})};let yh=null;function vx(R){yh&&yh(R)}function mp(){Ys.stop()}function gp(){Ys.start()}let Ys=new bg;Ys.setAnimationLoop(vx),typeof self<"u"&&Ys.setContext(self),this.setAnimationLoop=function(R){yh=R,re.setAnimationLoop(R),R===null?Ys.stop():Ys.start()},re.addEventListener("sessionstart",mp),re.addEventListener("sessionend",gp),this.render=function(R,O){if(O!==void 0&&O.isCamera!==!0){ze("WebGLRenderer.render: camera is not an instance of THREE.Camera.");return}if(C===!0)return;P!==null&&P.renderStart(R,O);let K=re.enabled===!0&&re.isPresenting===!0,X=A!==null&&(Z===null||K)&&A.begin(T,Z);if(R.matrixWorldAutoUpdate===!0&&R.updateMatrixWorld(),O.parent===null&&O.matrixWorldAutoUpdate===!0&&O.updateMatrixWorld(),re.enabled===!0&&re.isPresenting===!0&&(A===null||A.isCompositing()===!1)&&(re.cameraAutoUpdate===!0&&re.updateCamera(O),O=re.getCamera()),R.isScene===!0&&R.onBeforeRender(T,R,O,Z),b=j.get(R,M.length),b.init(O),b.state.textureUnits=Xe.getTextureUnits(),M.push(b),Ft.multiplyMatrices(O.projectionMatrix,O.matrixWorldInverse),O.isArrayCamera?gn.setFromArrayCamera(O):st.setFromProjectionMatrix(Ft,ui,O.reversedDepth),si=this.localClippingEnabled,Ht=Q.init(this.clippingPlanes,si),w=de.get(R,v.length),w.init(),v.push(w),this.info.render.frame++,re.enabled===!0&&re.isPresenting===!0){let Te=T.xr.getDepthSensingMesh();Te!==null&&_h(Te,O,-1/0,T.sortObjects)}_h(R,O,0,T.sortObjects),w.finish(),P!==null&&P.updateLights(b.state.lightsArray),T.sortObjects===!0&&w.sort(Ve,Vt),ri=re.enabled===!1||re.isPresenting===!1||re.hasDepthSensing()===!1,ri&&be.addToRenderList(w,R),this.info.autoReset===!0&&this.info.reset(),Ht===!0&&Q.beginShadows();let q=b.state.shadowsArray;if(he.render(q,R,O),Ht===!0&&Q.endShadows(),(X&&A.hasRenderPass())===!1){let Te=w.opaque,me=w.transmissive;if(b.setupLights(),O.isArrayCamera){let Se=O.cameras;if(me.length>0)for(let Le=0,He=Se.length;Le<He;Le++){let rt=Se[Le];vp(Te,me,R,rt)}ri&&be.render(R);for(let Le=0,He=Se.length;Le<He;Le++){let rt=Se[Le];xp(w,R,rt,rt.viewport)}}else me.length>0&&vp(Te,me,R,O),ri&&be.render(R),xp(w,R,O)}Z!==null&&V===0&&(Xe.updateMultisampleRenderTarget(Z),Xe.updateRenderTargetMipmap(Z)),X&&A.end(T),R.isScene===!0&&R.onAfterRender(T,R,O),xe.resetDefaultState(),U=-1,G=null,M.pop(),M.length>0?(b=M[M.length-1],Xe.setTextureUnits(b.state.textureUnits),Ht===!0&&Q.setGlobalState(T.clippingPlanes,b.state.camera)):b=null,v.pop(),v.length>0?w=v[v.length-1]:w=null,P!==null&&P.renderEnd()};function _h(R,O,K,X){if(R.visible===!1)return;if(R.layers.test(O.layers)){if(R.isGroup)K=R.renderOrder;else if(R.isLOD)R.autoUpdate===!0&&R.update(O);else if(R.isLight)b.pushLight(R),R.castShadow&&b.pushShadow(R);else if(R.isSprite){let Te=O.isArrayCamera?gn:st;if(!R.frustumCulled||R.intersectsFrustum(Te)){X&&xn.setFromMatrixPosition(R.matrixWorld).applyMatrix4(Ft);let me=ie.update(R),Se=R.material;Se.visible&&w.push(R,me,Se,K,xn.z,null,O)}}else if(R.isMesh||R.isLine||R.isPoints){let Te=O.isArrayCamera?gn:st;if(!R.frustumCulled||R.intersectsFrustum(Te)){let me=ie.update(R),Se=R.material;if(X&&(R.boundingSphere!==void 0?(R.boundingSphere===null&&R.computeBoundingSphere(),xn.copy(R.boundingSphere.center)):(me.boundingSphere===null&&me.computeBoundingSphere(),xn.copy(me.boundingSphere.center)),xn.applyMatrix4(R.matrixWorld).applyMatrix4(Ft)),Array.isArray(Se)){let Le=me.groups;for(let He=0,rt=Le.length;He<rt;He++){let Ae=Le[He],et=Se[Ae.materialIndex];et&&et.visible&&w.push(R,me,et,K,xn.z,Ae,O)}}else Se.visible&&w.push(R,me,Se,K,xn.z,null,O)}}}let pe=R.children;for(let Te=0,me=pe.length;Te<me;Te++)_h(pe[Te],O,K,X)}function xp(R,O,K,X){let{opaque:q,transmissive:pe,transparent:Te}=R;b.setupLightsView(K),Ht===!0&&Q.setGlobalState(T.clippingPlanes,K),X&&fe.viewport(H.copy(X)),q.length>0&&Sl(q,O,K),pe.length>0&&Sl(pe,O,K),Te.length>0&&Sl(Te,O,K),fe.buffers.depth.setTest(!0),fe.buffers.depth.setMask(!0),fe.buffers.color.setMask(!0),fe.setPolygonOffset(!1)}function vp(R,O,K,X){if((K.isScene===!0?K.overrideMaterial:null)!==null)return;if(b.state.transmissionRenderTarget[X.id]===void 0){let Ae=Bt.has("EXT_color_buffer_half_float")||Bt.has("EXT_color_buffer_float");b.state.transmissionRenderTarget[X.id]=new Ln(1,1,{generateMipmaps:!0,type:Ae?Ai:Tn,minFilter:Xn,samples:Math.max(4,Ot.samples),stencilBuffer:r,resolveDepthBuffer:!1,resolveStencilBuffer:!1,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,colorSpace:je.workingColorSpace})}let pe=b.state.transmissionRenderTarget[X.id],Te=X.viewport||H;pe.setSize(Te.z*T.transmissionResolutionScale,Te.w*T.transmissionResolutionScale);let me=T.getRenderTarget(),Se=T.getActiveCubeFace(),Le=T.getActiveMipmapLevel();T.setRenderTarget(pe),T.getClearColor(Y),ae=T.getClearAlpha(),ae<1&&T.setClearColor(16777215,.5),T.clear(),ri&&be.render(K);let He=T.toneMapping;T.toneMapping=zi;let rt=X.viewport;if(X.viewport!==void 0&&(X.viewport=void 0),b.setupLightsView(X),Ht===!0&&Q.setGlobalState(T.clippingPlanes,X),Sl(R,K,X),Xe.updateMultisampleRenderTarget(pe),Xe.updateRenderTargetMipmap(pe),Bt.has("WEBGL_multisampled_render_to_texture")===!1){let Ae=!1;for(let et=0,Gt=O.length;et<Gt;et++){let At=O[et],{object:wt,geometry:_n,material:Ee,group:Rn}=At;if(Ee.side===at&&wt.layers.test(X.layers)){let ft=Ee.side;Ee.side=ln,Ee.needsUpdate=!0,yp(wt,K,X,_n,Ee,Rn),Ee.side=ft,Ee.needsUpdate=!0,Ae=!0}}Ae===!0&&(Xe.updateMultisampleRenderTarget(pe),Xe.updateRenderTargetMipmap(pe))}T.setRenderTarget(me,Se,Le),T.setClearColor(Y,ae),rt!==void 0&&(X.viewport=rt),T.toneMapping=He}function Sl(R,O,K){let X=O.isScene===!0?O.overrideMaterial:null;for(let q=0,pe=R.length;q<pe;q++){let Te=R[q],{object:me,geometry:Se,group:Le}=Te,He=Te.material;He.allowOverride===!0&&X!==null&&(He=X),me.layers.test(K.layers)&&yp(me,O,K,Se,He,Le)}}function yp(R,O,K,X,q,pe){P!==null&&q.isNodeMaterial&&P.setObject(R,q),R.onBeforeRender(T,O,K,X,q,pe),R.modelViewMatrix.multiplyMatrices(K.matrixWorldInverse,R.matrixWorld),R.normalMatrix.getNormalMatrix(R.modelViewMatrix),q.onBeforeRender(T,O,K,X,R,pe),q.transparent===!0&&q.side===at&&q.forceSinglePass===!1?(q.side=ln,q.needsUpdate=!0,T.renderBufferDirect(K,O,X,q,R,pe),q.side=Un,q.needsUpdate=!0,T.renderBufferDirect(K,O,X,q,R,pe),q.side=at):T.renderBufferDirect(K,O,X,q,R,pe),R.onAfterRender(T,O,K,X,q,pe)}function _p(R){let O=0;for(let K of R)K.texture!==null&&O++;return O}function Qo(R,O,K){O.isScene!==!0&&(O=Kn);let X=Be.get(R),q=b.state.lights,pe=b.state.shadowsArray,Te=q.state.version,me=ee.getParameters(R,q.state,pe,O,K,b.state.lightProbeGridArray),Se=ee.getProgramCacheKey(me),Le=X.programs;X.environment=R.isMeshStandardMaterial||R.isMeshLambertMaterial||R.isMeshPhongMaterial?O.environment:null,X.fog=O.fog;let He=R.isMeshStandardMaterial||R.isMeshLambertMaterial&&!R.envMap||R.isMeshPhongMaterial&&!R.envMap;X.envMap=L.get(R.envMap||X.environment,He),X.envMapRotation=X.environment!==null&&R.envMap===null?O.environmentRotation:R.envMapRotation,Le===void 0&&(R.addEventListener("dispose",Je),Le=new Map,X.programs=Le,X.programVariants=new Map);let rt=Le.get(Se);if(rt!==void 0){if(X.currentProgram===rt&&X.lightsStateVersion===Te)return Mp(R,me),rt}else me.uniforms=ee.getUniforms(R),P!==null&&R.isNodeMaterial&&P.build(R,K,me),R.onBeforeCompile(me,T),rt=ee.acquireProgram(me,Se),Le.set(Se,rt),X.uniforms=me.uniforms;let Ae=X.uniforms;return(!R.isShaderMaterial&&!R.isRawShaderMaterial||R.clipping===!0)&&(Ae.clippingPlanes=Q.uniform),Mp(R,me),X.needsLights=Mx(R),X.lightsStateVersion=Te,X.needsLights&&(Ae.ambientLightColor.value=q.state.ambient,Ae.sunLights.value=q.state.sun,Ae.sunLightShadows.value=q.state.sunShadow,Ae.directionalLights.value=q.state.directional,Ae.directionalLightShadows.value=q.state.directionalShadow,Ae.spotLights.value=q.state.spot,Ae.spotLightShadows.value=q.state.spotShadow,Ae.rectAreaLights.value=q.state.rectArea,Ae.ltc_1.value=q.state.rectAreaLTC1,Ae.ltc_2.value=q.state.rectAreaLTC2,Ae.pointLights.value=q.state.point,Ae.pointLightShadows.value=q.state.pointShadow,Ae.hemisphereLights.value=q.state.hemi,Ae.sunShadowMatrix.value=q.state.sunShadowMatrix,Ae.sunShadowCascade.value=q.state.sunShadowCascade,Ae.directionalShadowMatrix.value=q.state.directionalShadowMatrix,Ae.spotLightMatrix.value=q.state.spotLightMatrix,Ae.spotLightMap.value=q.state.spotLightMap,Ae.pointShadowMatrix.value=q.state.pointShadowMatrix),X.numLightProbeGrids=_p(b.state.lightProbeGridArray),X.currentProgram=rt,X.uniformsList=null,rt}function yx(R,O,K,X,q){let pe=Be.get(R),Te=pe.currentProgram.id+","+X+","+q,me=pe.programVariants.get(Te);return me===void 0?(me=Qo(R,O,K),pe.programVariants.set(Te,me)):(pe.currentProgram=me,pe.uniformsList=null,pe.outputColorSpace=X,pe.toneMapping=q),me}function Sp(R){if(R.uniformsList===null){let O=R.currentProgram.getUniforms();R.uniformsList=wo.seqWithValue(O.seq,R.uniforms)}return R.uniformsList}function Mp(R,O){let K=Be.get(R);K.outputColorSpace=O.outputColorSpace,K.batching=O.batching,K.batchingColor=O.batchingColor,K.instancing=O.instancing,K.instancingColor=O.instancingColor,K.instancingMorph=O.instancingMorph,K.skinning=O.skinning,K.morphTargets=O.morphTargets,K.morphNormals=O.morphNormals,K.morphColors=O.morphColors,K.morphTargetsCount=O.morphTargetsCount,K.numClippingPlanes=O.numClippingPlanes,K.numIntersection=O.numClipIntersection,K.vertexAlphas=O.vertexAlphas,K.vertexTangents=O.vertexTangents,K.toneMapping=O.toneMapping}function _x(R,O,K,X,q){O.isScene!==!0&&(O=Kn),Xe.resetTextureUnits();let pe=O.fog,Te=X.isMeshStandardMaterial||X.isMeshLambertMaterial||X.isMeshPhongMaterial?O.environment:null,me=Z===null?T.outputColorSpace:Z.isXRRenderTarget===!0?Z.texture.colorSpace:je.workingColorSpace,Se=X.isMeshStandardMaterial||X.isMeshLambertMaterial&&!X.envMap||X.isMeshPhongMaterial&&!X.envMap,Le=L.get(X.envMap||Te,Se),He=X.vertexColors===!0&&!!K.attributes.color&&K.attributes.color.itemSize===4,rt=!!K.attributes.tangent&&(!!X.normalMap||X.anisotropy>0),Ae=!!K.morphAttributes.position,et=!!K.morphAttributes.normal,Gt=!!K.morphAttributes.color,At=zi;X.toneMapped&&(Z===null||Z.isXRRenderTarget===!0)&&(At=T.toneMapping);let wt=K.morphAttributes.position||K.morphAttributes.normal||K.morphAttributes.color,_n=wt!==void 0?wt.length:0,Ee=Be.get(X),Rn=b.state.lights;if(Ht===!0&&(si===!0||R!==G)){let Pt=R===G&&X.id===U;Q.setState(X,R,Pt)}let ft=!1,Ks=!1;X.version===Ee.__version?Ee.needsLights&&Ee.lightsStateVersion!==Rn.state.version||q.isBatchedMesh&&Ee.batching===!1||!q.isBatchedMesh&&Ee.batching===!0||q.isBatchedMesh&&Ee.batchingColor===!0&&q._colorsTexture===null||q.isBatchedMesh&&Ee.batchingColor===!1&&q._colorsTexture!==null||q.isInstancedMesh&&Ee.instancing===!1||!q.isInstancedMesh&&Ee.instancing===!0||q.isSkinnedMesh&&Ee.skinning===!1||!q.isSkinnedMesh&&Ee.skinning===!0||q.isInstancedMesh&&Ee.instancingColor===!0&&q.instanceColor===null||q.isInstancedMesh&&Ee.instancingColor===!1&&q.instanceColor!==null||q.isInstancedMesh&&Ee.instancingMorph===!0&&q.morphTexture===null||q.isInstancedMesh&&Ee.instancingMorph===!1&&q.morphTexture!==null||Ee.envMap!==Le||X.fog===!0&&Ee.fog!==pe||Ee.numClippingPlanes!==void 0&&(Ee.numClippingPlanes!==Q.numPlanes||Ee.numIntersection!==Q.numIntersection)||Ee.vertexAlphas!==He||Ee.vertexTangents!==rt||Ee.morphTargets!==Ae||Ee.morphNormals!==et||Ee.morphColors!==Gt||Ee.morphTargetsCount!==_n||Ee.numLightProbeGrids!==_p(b.state.lightProbeGridArray)?ft=!0:(Ee.outputColorSpace!==me||Ee.toneMapping!==At)&&(Ks=!0):(ft=!0,Ee.__version=X.version);let Sn=Ee.currentProgram;(ft===!0||Ks===!0)&&(Sn=Ks===!0?yx(X,O,q,me,At):Qo(X,O,q),P&&X.isNodeMaterial&&P.onUpdateProgram(X,Sn,Ee));let Ml=!1,Ts=!1,Zs=!1,ut=Sn.getUniforms(),fn=Ee.uniforms;if(fe.useProgram(Sn.program)&&(Ml=!0,Ts=!0,Zs=!0),X.id!==U&&(U=X.id,Ts=!0),Ml||G!==R){fe.buffers.depth.getReversed()&&R.reversedDepth!==!0&&(R._reversedDepth=!0,R.updateProjectionMatrix()),ut.setValue(z,"projectionMatrix",R.projectionMatrix),ut.setValue(z,"viewMatrix",R.matrixWorldInverse);let nn=ut.map.cameraPosition;nn!==void 0&&nn.setValue(z,xi.setFromMatrixPosition(R.matrixWorld)),Ot.logarithmicDepthBuffer&&ut.setValue(z,"logDepthBufFC",2/(Math.log(R.far+1)/Math.LN2)),(X.isMeshPhongMaterial||X.isMeshToonMaterial||X.isMeshLambertMaterial||X.isMeshBasicMaterial||X.isMeshStandardMaterial||X.isShaderMaterial)&&ut.setValue(z,"isOrthographic",R.isOrthographicCamera===!0),G!==R&&(G=R,Ts=!0,Zs=!0)}if(Ee.needsLights&&(Rn.state.sunShadowMap.length>0&&ut.setValue(z,"sunShadowMap",Rn.state.sunShadowMap,Xe),Rn.state.directionalShadowMap.length>0&&ut.setValue(z,"directionalShadowMap",Rn.state.directionalShadowMap,Xe),Rn.state.spotShadowMap.length>0&&ut.setValue(z,"spotShadowMap",Rn.state.spotShadowMap,Xe),Rn.state.pointShadowMap.length>0&&ut.setValue(z,"pointShadowMap",Rn.state.pointShadowMap,Xe)),q.isSkinnedMesh){ut.setOptional(z,q,"bindMatrix"),ut.setOptional(z,q,"bindMatrixInverse");let Pt=q.skeleton;Pt&&(Pt.boneTexture===null&&Pt.computeBoneTexture(),ut.setValue(z,"boneTexture",Pt.boneTexture,Xe))}q.isBatchedMesh&&(ut.setOptional(z,q,"batchingTexture"),ut.setValue(z,"batchingTexture",q._matricesTexture,Xe),ut.setOptional(z,q,"batchingIdTexture"),ut.setValue(z,"batchingIdTexture",q._indirectTexture,Xe),ut.setOptional(z,q,"batchingColorTexture"),q._colorsTexture!==null&&ut.setValue(z,"batchingColorTexture",q._colorsTexture,Xe));let yi=K.morphAttributes;if((yi.position!==void 0||yi.normal!==void 0||yi.color!==void 0)&&F.update(q,K,Sn),(Ts||Ee.receiveShadow!==q.receiveShadow)&&(Ee.receiveShadow=q.receiveShadow,ut.setValue(z,"receiveShadow",q.receiveShadow)),(X.isMeshStandardMaterial||X.isMeshLambertMaterial||X.isMeshPhongMaterial)&&X.envMap===null&&O.environment!==null&&(fn.envMapIntensity.value=O.environmentIntensity),fn.dfgLUT!==void 0&&(fn.dfgLUT.value=xb()),Ts){if(ut.setValue(z,"toneMappingExposure",T.toneMappingExposure),Ee.needsLights&&Sx(fn,Zs),pe&&X.fog===!0&&ue.refreshFogUniforms(fn,pe),ue.refreshMaterialUniforms(fn,X,ce,we,b.state.transmissionRenderTarget[R.id]),Ee.needsLights&&Ee.numLightProbeGrids>0){let Pt=_,nn=0;for(let Ii of b.state.lightProbeGridArray)Ii.texture!==null&&(Pt.textures[nn]=Ii.texture,Pt.min[nn]=Ii.boundingBox.min,Pt.max[nn]=Ii.boundingBox.max,Pt.resolution[nn]=Ii.resolution,Pt.intensity[nn]=Ii.intensity,nn++);for(let Ii in Pt)Pt[Ii].length=nn;fn.probesSH.value=Pt.textures,fn.probesMin.value=Pt.min,fn.probesMax.value=Pt.max,fn.probesResolution.value=Pt.resolution,fn.probesIntensity.value=Pt.intensity}wo.upload(z,Sp(Ee),fn,Xe)}if(X.isShaderMaterial&&X.uniformsNeedUpdate===!0&&(wo.upload(z,Sp(Ee),fn,Xe),X.uniformsNeedUpdate=!1),X.isSpriteMaterial&&ut.setValue(z,"center",q.center),ut.setValue(z,"modelViewMatrix",q.modelViewMatrix),ut.setValue(z,"normalMatrix",q.normalMatrix),ut.setValue(z,"modelMatrix",q.matrixWorld),X.uniformsGroups!==void 0){let Pt=X.uniformsGroups;for(let nn=0,Ii=Pt.length;nn<Ii;nn++){let wp=Pt[nn];ve.update(wp,Sn),ve.bind(wp,Sn)}}return Sn}function Sx(R,O){R.ambientLightColor.needsUpdate=O,R.sunLights.needsUpdate=O,R.sunLightShadows.needsUpdate=O,R.directionalLights.needsUpdate=O,R.directionalLightShadows.needsUpdate=O,R.pointLights.needsUpdate=O,R.pointLightShadows.needsUpdate=O,R.spotLights.needsUpdate=O,R.spotLightShadows.needsUpdate=O,R.rectAreaLights.needsUpdate=O,R.hemisphereLights.needsUpdate=O}function Mx(R){return R.isMeshLambertMaterial||R.isMeshToonMaterial||R.isMeshPhongMaterial||R.isMeshStandardMaterial||R.isShadowMaterial||R.isShaderMaterial&&R.lights===!0}this.getActiveCubeFace=function(){return k},this.getActiveMipmapLevel=function(){return V},this.getRenderTarget=function(){return Z},this.setRenderTargetTextures=function(R,O,K){let X=Be.get(R);X.__autoAllocateDepthBuffer=R.resolveDepthBuffer===!1,X.__autoAllocateDepthBuffer===!1&&(X.__useRenderToTexture=!1),Be.get(R.texture).__webglTexture=O,Be.get(R.depthTexture).__webglTexture=X.__autoAllocateDepthBuffer?void 0:K,X.__hasExternalTextures=!0},this.setRenderTargetFramebuffer=function(R,O){let K=Be.get(R);K.__webglFramebuffer=O,K.__useDefaultFramebuffer=O===void 0},this.setRenderTarget=function(R,O=0,K=0){Z=R,k=O,V=K;let X=null,q=!1,pe=!1;if(R){let me=Be.get(R);if(me.__useDefaultFramebuffer!==void 0){fe.bindFramebuffer(z.FRAMEBUFFER,me.__webglFramebuffer),H.copy(R.viewport),J.copy(R.scissor),oe=R.scissorTest,fe.viewport(H),fe.scissor(J),fe.setScissorTest(oe),U=-1;return}else if(me.__webglFramebuffer===void 0)Xe.setupRenderTarget(R);else if(me.__hasExternalTextures)Xe.rebindTextures(R,Be.get(R.texture).__webglTexture,Be.get(R.depthTexture).__webglTexture);else if(R.depthBuffer){let He=R.depthTexture;if(me.__boundDepthTexture!==He){if(He!==null&&Be.has(He)&&(R.width!==He.image.width||R.height!==He.image.height))throw new Error("THREE.WebGLRenderer: Attached DepthTexture is initialized to the incorrect size.");Xe.setupDepthRenderbuffer(R)}}let Se=R.texture;(Se.isData3DTexture||Se.isDataArrayTexture||Se.isCompressedArrayTexture)&&(pe=!0);let Le=Be.get(R).__webglFramebuffer;R.isWebGLCubeRenderTarget?(Array.isArray(Le[O])?X=Le[O][K]:X=Le[O],q=!0):R.samples>0&&Xe.useMultisampledRTT(R)===!1?X=Be.get(R).__webglMultisampledFramebuffer:Array.isArray(Le)?X=Le[K]:X=Le,H.copy(R.viewport),J.copy(R.scissor),oe=R.scissorTest}else H.copy(Ue).multiplyScalar(ce).round(),J.copy(ct).multiplyScalar(ce).round(),oe=Ut;if(K!==0&&(X=I),fe.bindFramebuffer(z.FRAMEBUFFER,X)&&fe.drawBuffers(R,X),fe.viewport(H),fe.scissor(J),fe.setScissorTest(oe),q){let me=Be.get(R.texture);z.framebufferTexture2D(z.FRAMEBUFFER,z.COLOR_ATTACHMENT0,z.TEXTURE_CUBE_MAP_POSITIVE_X+O,me.__webglTexture,K)}else if(pe){let me=O;for(let Se=0;Se<R.textures.length;Se++){let Le=Be.get(R.textures[Se]);z.framebufferTextureLayer(z.FRAMEBUFFER,z.COLOR_ATTACHMENT0+Se,Le.__webglTexture,K,me)}}else if(R!==null&&K!==0){let me=Be.get(R.texture);z.framebufferTexture2D(z.FRAMEBUFFER,z.COLOR_ATTACHMENT0,z.TEXTURE_2D,me.__webglTexture,K)}U=-1};function bp(R){let O=Be.get(R);return(O.__readFormat!==R.format||O.__readType!==R.type)&&(O.__readFormat=R.format,O.__readType=R.type,O.__formatReadable=Ot.textureFormatReadable(R.format),O.__typeReadable=Ot.textureTypeReadable(R.type)),O}this.readRenderTargetPixels=function(R,O,K,X,q,pe,Te,me=0){if(!(R&&R.isWebGLRenderTarget)){ze("WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");return}let Se=Be.get(R).__webglFramebuffer;if(R.isWebGLCubeRenderTarget&&Te!==void 0&&(Se=Se[Te]),Array.isArray(Se)&&(Se=Se[0]),Se){let Le=fe.getBoundFramebuffer(z.READ_FRAMEBUFFER);fe.bindFramebuffer(z.READ_FRAMEBUFFER,Se);try{let He=R.textures[me],rt=He.format,Ae=He.type;R.textures.length>1&&z.readBuffer(z.COLOR_ATTACHMENT0+me);let et=bp(He);if(et.__formatReadable===!1){ze("WebGLRenderer.readRenderTargetPixels: renderTarget is not in RGBA or implementation defined format.");return}if(et.__typeReadable===!1){ze("WebGLRenderer.readRenderTargetPixels: renderTarget is not in UnsignedByteType or implementation defined type.");return}O>=0&&O<=R.width-X&&K>=0&&K<=R.height-q&&z.readPixels(O,K,X,q,le.convert(rt),le.convert(Ae),pe)}finally{fe.bindFramebuffer(z.READ_FRAMEBUFFER,Le)}}},this.readRenderTargetPixelsAsync=async function(R,O,K,X,q,pe,Te,me=0){if(!(R&&R.isWebGLRenderTarget))throw new Error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");let Se=Be.get(R).__webglFramebuffer;if(R.isWebGLCubeRenderTarget&&Te!==void 0&&(Se=Se[Te]),Array.isArray(Se)&&(Se=Se[0]),Se)if(O>=0&&O<=R.width-X&&K>=0&&K<=R.height-q){let Le=fe.getBoundFramebuffer(z.READ_FRAMEBUFFER);fe.bindFramebuffer(z.READ_FRAMEBUFFER,Se);let He=R.textures[me],rt=He.format,Ae=He.type;R.textures.length>1&&z.readBuffer(z.COLOR_ATTACHMENT0+me);let et=bp(He);if(et.__formatReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in RGBA or implementation defined format.");if(et.__typeReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in UnsignedByteType or implementation defined type.");let Gt=z.createBuffer();z.bindBuffer(z.PIXEL_PACK_BUFFER,Gt),z.bufferData(z.PIXEL_PACK_BUFFER,pe.byteLength,z.STREAM_READ),z.readPixels(O,K,X,q,le.convert(rt),le.convert(Ae),0),z.bindBuffer(z.PIXEL_PACK_BUFFER,null),fe.bindFramebuffer(z.READ_FRAMEBUFFER,Le);let At=z.fenceSync(z.SYNC_GPU_COMMANDS_COMPLETE,0);return z.flush(),await Jm(z,At,4),z.bindBuffer(z.PIXEL_PACK_BUFFER,Gt),z.getBufferSubData(z.PIXEL_PACK_BUFFER,0,pe),z.bindBuffer(z.PIXEL_PACK_BUFFER,null),z.deleteBuffer(Gt),z.deleteSync(At),pe}else throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: requested read bounds are out of range.")},this.copyFramebufferToTexture=function(R,O=null,K=0){let X=Math.pow(2,-K),q=Math.floor(R.image.width*X),pe=Math.floor(R.image.height*X),Te=O!==null?O.x:0,me=O!==null?O.y:0;Xe.setTexture2D(R,0),fe.activeTexture(z.TEXTURE0),z.copyTexSubImage2D(z.TEXTURE_2D,K,0,0,Te,me,q,pe),fe.unbindTexture()},this.copyTextureToTexture=function(R,O,K=null,X=null,q=0,pe=0){let Te,me,Se,Le,He,rt,Ae,et,Gt,At=R.isCompressedTexture?R.mipmaps[pe]:R.image;if(K!==null)Te=K.max.x-K.min.x,me=K.max.y-K.min.y,Se=K.isBox3?K.max.z-K.min.z:1,Le=K.min.x,He=K.min.y,rt=K.isBox3?K.min.z:0;else{let ut=Math.pow(2,-q);Te=Math.floor(R.width*ut),me=Math.floor(R.height*ut),R.isDataArrayTexture?Se=At.depth:R.isData3DTexture?Se=Math.floor(At.depth*ut):Se=1,Le=0,He=0,rt=0}X!==null?(Ae=X.x,et=X.y,Gt=X.z):(Ae=0,et=0,Gt=0);let wt=le.convert(O.format),_n=le.convert(O.type),Ee;O.isData3DTexture?(Xe.setTexture3D(O,0),Ee=z.TEXTURE_3D):O.isDataArrayTexture||O.isCompressedArrayTexture?(Xe.setTexture2DArray(O,0),Ee=z.TEXTURE_2D_ARRAY):(Xe.setTexture2D(O,0),Ee=z.TEXTURE_2D),fe.activeTexture(z.TEXTURE0),fe.pixelStorei(z.UNPACK_FLIP_Y_WEBGL,O.flipY),fe.pixelStorei(z.UNPACK_PREMULTIPLY_ALPHA_WEBGL,O.premultiplyAlpha),fe.pixelStorei(z.UNPACK_ALIGNMENT,O.unpackAlignment);let Rn=fe.getParameter(z.UNPACK_ROW_LENGTH),ft=fe.getParameter(z.UNPACK_IMAGE_HEIGHT),Ks=fe.getParameter(z.UNPACK_SKIP_PIXELS),Sn=fe.getParameter(z.UNPACK_SKIP_ROWS),Ml=fe.getParameter(z.UNPACK_SKIP_IMAGES);fe.pixelStorei(z.UNPACK_ROW_LENGTH,At.width),fe.pixelStorei(z.UNPACK_IMAGE_HEIGHT,At.height),fe.pixelStorei(z.UNPACK_SKIP_PIXELS,Le),fe.pixelStorei(z.UNPACK_SKIP_ROWS,He),fe.pixelStorei(z.UNPACK_SKIP_IMAGES,rt);let Ts=R.isDataArrayTexture||R.isData3DTexture,Zs=O.isDataArrayTexture||O.isData3DTexture;if(R.isDepthTexture){let ut=Be.get(R),fn=Be.get(O),yi=Be.get(ut.__renderTarget),Pt=Be.get(fn.__renderTarget);fe.bindFramebuffer(z.READ_FRAMEBUFFER,yi.__webglFramebuffer),fe.bindFramebuffer(z.DRAW_FRAMEBUFFER,Pt.__webglFramebuffer);for(let nn=0;nn<Se;nn++)Ts&&(z.framebufferTextureLayer(z.READ_FRAMEBUFFER,z.COLOR_ATTACHMENT0,Be.get(R).__webglTexture,q,rt+nn),z.framebufferTextureLayer(z.DRAW_FRAMEBUFFER,z.COLOR_ATTACHMENT0,Be.get(O).__webglTexture,pe,Gt+nn)),z.blitFramebuffer(Le,He,Le+Te,He+me,Ae,et,Ae+Te,et+me,z.DEPTH_BUFFER_BIT,z.NEAREST);fe.bindFramebuffer(z.READ_FRAMEBUFFER,null),fe.bindFramebuffer(z.DRAW_FRAMEBUFFER,null)}else if(q!==0||R.isRenderTargetTexture||Be.has(R)){let ut=Be.get(R),fn=Be.get(O);fe.bindFramebuffer(z.READ_FRAMEBUFFER,D),fe.bindFramebuffer(z.DRAW_FRAMEBUFFER,B);for(let yi=0;yi<Se;yi++)Ts?z.framebufferTextureLayer(z.READ_FRAMEBUFFER,z.COLOR_ATTACHMENT0,ut.__webglTexture,q,rt+yi):z.framebufferTexture2D(z.READ_FRAMEBUFFER,z.COLOR_ATTACHMENT0,z.TEXTURE_2D,ut.__webglTexture,q),Zs?z.framebufferTextureLayer(z.DRAW_FRAMEBUFFER,z.COLOR_ATTACHMENT0,fn.__webglTexture,pe,Gt+yi):z.framebufferTexture2D(z.DRAW_FRAMEBUFFER,z.COLOR_ATTACHMENT0,z.TEXTURE_2D,fn.__webglTexture,pe),q!==0?z.blitFramebuffer(Le,He,Le+Te,He+me,Ae,et,Ae+Te,et+me,z.COLOR_BUFFER_BIT,z.NEAREST):Zs?z.copyTexSubImage3D(Ee,pe,Ae,et,Gt+yi,Le,He,Te,me):z.copyTexSubImage2D(Ee,pe,Ae,et,Le,He,Te,me);fe.bindFramebuffer(z.READ_FRAMEBUFFER,null),fe.bindFramebuffer(z.DRAW_FRAMEBUFFER,null)}else Zs?R.isDataTexture||R.isData3DTexture?z.texSubImage3D(Ee,pe,Ae,et,Gt,Te,me,Se,wt,_n,At.data):O.isCompressedArrayTexture?z.compressedTexSubImage3D(Ee,pe,Ae,et,Gt,At.width,At.height,Se,wt,At.data):z.texSubImage3D(Ee,pe,Ae,et,Gt,Te,me,Se,wt,_n,At):R.isDataTexture?z.texSubImage2D(z.TEXTURE_2D,pe,Ae,et,Te,me,wt,_n,At.data):R.isCompressedTexture?z.compressedTexSubImage2D(z.TEXTURE_2D,pe,Ae,et,At.width,At.height,wt,At.data):z.texSubImage2D(z.TEXTURE_2D,pe,Ae,et,Te,me,wt,_n,At);fe.pixelStorei(z.UNPACK_ROW_LENGTH,Rn),fe.pixelStorei(z.UNPACK_IMAGE_HEIGHT,ft),fe.pixelStorei(z.UNPACK_SKIP_PIXELS,Ks),fe.pixelStorei(z.UNPACK_SKIP_ROWS,Sn),fe.pixelStorei(z.UNPACK_SKIP_IMAGES,Ml),pe===0&&O.generateMipmaps===!0&&O.mipmapsAutoUpdate===!0&&z.generateMipmap(Ee),fe.unbindTexture()},this.initRenderTarget=function(R){Be.get(R).__webglFramebuffer===void 0&&Xe.setupRenderTarget(R)},this.initTexture=function(R){R.isCubeTexture?Xe.setTextureCube(R,0):R.isData3DTexture?Xe.setTexture3D(R,0):R.isDataArrayTexture||R.isCompressedArrayTexture?Xe.setTexture2DArray(R,0):Xe.setTexture2D(R,0),fe.unbindTexture()},this.resetState=function(){k=0,V=0,Z=null,fe.reset(),xe.reset()},typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}get coordinateSystem(){return ui}get outputColorSpace(){return this._outputColorSpace}set outputColorSpace(e){this._outputColorSpace=e;let t=this.getContext();t.drawingBufferColorSpace=je._getDrawingBufferColorSpace(e),t.unpackColorSpace=je._getUnpackColorSpace()}};var vb=new Float64Array(1),CE=new Int32Array(vb.buffer);function Yf(s,e){if(e===bf)return console.warn("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Geometry already defined as triangles."),s;if(e===bo||e===Za){let t=s.getIndex();if(t===null){let r=[],o=s.getAttribute("position");if(o!==void 0){for(let a=0;a<o.count;a++)r.push(a);s.setIndex(r),t=s.getIndex()}else return console.error("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Undefined position attribute. Processing not possible."),s}let n=t.count-2,i=[];if(e===bo)for(let r=1;r<=n;r++)i.push(t.getX(0)),i.push(t.getX(r)),i.push(t.getX(r+1));else for(let r=0;r<n;r++)r%2===0?(i.push(t.getX(r)),i.push(t.getX(r+1)),i.push(t.getX(r+2))):(i.push(t.getX(r+2)),i.push(t.getX(r+1)),i.push(t.getX(r)));return i.length/3!==n&&console.error("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Unable to generate correct amount of triangles."),s.setIndex(i),s.clearGroups(),s}else return console.error("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Unknown draw mode:",e),s}function Dg(s){let e=new Map,t=new Map,n=s.clone();return Ug(s,n,function(i,r){e.set(r,i),t.set(i,r)}),n.traverse(function(i){if(!i.isSkinnedMesh)return;let r=i,o=e.get(i),a=o.skeleton.bones;r.skeleton=o.skeleton.clone(),r.bindMatrix.copy(o.bindMatrix),r.skeleton.bones=a.map(function(l){return t.get(l)}),r.bind(r.skeleton,r.bindMatrix)}),n}function Ug(s,e,t){t(s,e);for(let n=0;n<s.children.length;n++)Ug(s.children[n],e.children[n],t)}var Tu=class extends Oi{constructor(e){super(e),this.dracoLoader=null,this.ktx2Loader=null,this.meshoptDecoder=null,this.pluginCallbacks=[],this.register(function(t){return new ed(t)}),this.register(function(t){return new td(t)}),this.register(function(t){return new nd(t)}),this.register(function(t){return new hd(t)}),this.register(function(t){return new fd(t)}),this.register(function(t){return new dd(t)}),this.register(function(t){return new sd(t)}),this.register(function(t){return new rd(t)}),this.register(function(t){return new od(t)}),this.register(function(t){return new ad(t)}),this.register(function(t){return new Qf(t)}),this.register(function(t){return new ld(t)}),this.register(function(t){return new id(t)}),this.register(function(t){return new ud(t)}),this.register(function(t){return new cd(t)}),this.register(function(t){return new $f(t)}),this.register(function(t){return new Eu(t,Qe.EXT_MESHOPT_COMPRESSION)}),this.register(function(t){return new Eu(t,Qe.KHR_MESHOPT_COMPRESSION)}),this.register(function(t){return new pd(t)})}load(e,t,n,i){let r=this,o;if(this.resourcePath!=="")o=this.resourcePath;else if(this.path!==""){let c=cs.extractUrlBase(e);o=cs.resolveURL(c,this.path)}else o=cs.extractUrlBase(e);this.manager.itemStart(e);let a=function(c){i?i(c):console.error(c),r.manager.itemError(e),r.manager.itemEnd(e)},l=new po(this.manager);l.setPriority(this.priority),l.setCache(this.cache),l.setPath(this.path),l.setResponseType("arraybuffer"),l.setRequestHeader(this.requestHeader),l.setWithCredentials(this.withCredentials),l.load(e,function(c){try{r.parse(c,o,function(u){t(u),r.manager.itemEnd(e)},a)}catch(u){a(u)}},n,a)}setDRACOLoader(e){return this.dracoLoader=e,this}setKTX2Loader(e){return this.ktx2Loader=e,this}setMeshoptDecoder(e){return this.meshoptDecoder=e,this}register(e){return this.pluginCallbacks.indexOf(e)===-1&&this.pluginCallbacks.push(e),this}unregister(e){return this.pluginCallbacks.indexOf(e)!==-1&&this.pluginCallbacks.splice(this.pluginCallbacks.indexOf(e),1),this}parse(e,t,n,i){let r,o={},a={},l=new TextDecoder;if(typeof e=="string")r=JSON.parse(e);else if(e instanceof ArrayBuffer)if(l.decode(new Uint8Array(e,0,4))===kg){try{o[Qe.KHR_BINARY_GLTF]=new md(e)}catch(h){i&&i(h);return}r=JSON.parse(o[Qe.KHR_BINARY_GLTF].content)}else r=JSON.parse(l.decode(e));else r=e;if(r.asset===void 0||r.asset.version[0]<2){i&&i(new Error("THREE.GLTFLoader: Unsupported asset. glTF versions >=2.0 are supported."));return}let c=new Md(r,{path:t||this.resourcePath||"",crossOrigin:this.crossOrigin,priority:this.priority,cache:this.cache,withCredentials:this.withCredentials,requestHeader:this.requestHeader,manager:this.manager,ktx2Loader:this.ktx2Loader,meshoptDecoder:this.meshoptDecoder});c.fileLoader.setRequestHeader(this.requestHeader);for(let u=0;u<this.pluginCallbacks.length;u++){let h=this.pluginCallbacks[u](c);h.name||console.error("THREE.GLTFLoader: Invalid plugin found: missing name"),a[h.name]=h,o[h.name]=!0}if(r.extensionsUsed)for(let u=0;u<r.extensionsUsed.length;++u){let h=r.extensionsUsed[u],f=r.extensionsRequired||[];switch(h){case Qe.KHR_MATERIALS_UNLIT:o[h]=new jf;break;case Qe.KHR_DRACO_MESH_COMPRESSION:o[h]=new gd(r,this.dracoLoader);break;case Qe.KHR_TEXTURE_TRANSFORM:o[h]=new xd;break;case Qe.KHR_MESH_QUANTIZATION:o[h]=new vd;break;default:f.indexOf(h)>=0&&a[h]===void 0&&console.warn('THREE.GLTFLoader: Unknown extension "'+h+'".')}}c.setExtensions(o),c.setPlugins(a),c.parse(n,i)}parseAsync(e,t){let n=this;return new Promise(function(i,r){n.parse(e,t,i,r)})}};function yb(){let s={};return{get:function(e){return s[e]},add:function(e,t){s[e]=t},remove:function(e){delete s[e]},removeAll:function(){s={}}}}function zt(s,e,t){let n=s.json.materials[e];return n.extensions&&n.extensions[t]?n.extensions[t]:null}var Qe={KHR_BINARY_GLTF:"KHR_binary_glTF",KHR_DRACO_MESH_COMPRESSION:"KHR_draco_mesh_compression",KHR_LIGHTS_PUNCTUAL:"KHR_lights_punctual",KHR_MATERIALS_CLEARCOAT:"KHR_materials_clearcoat",KHR_MATERIALS_DIFFUSE_ROUGHNESS:"KHR_materials_diffuse_roughness",KHR_MATERIALS_DISPERSION:"KHR_materials_dispersion",KHR_MATERIALS_IOR:"KHR_materials_ior",KHR_MATERIALS_SHEEN:"KHR_materials_sheen",KHR_MATERIALS_SPECULAR:"KHR_materials_specular",KHR_MATERIALS_TRANSMISSION:"KHR_materials_transmission",KHR_MATERIALS_IRIDESCENCE:"KHR_materials_iridescence",KHR_MATERIALS_ANISOTROPY:"KHR_materials_anisotropy",KHR_MATERIALS_UNLIT:"KHR_materials_unlit",KHR_MATERIALS_VOLUME:"KHR_materials_volume",KHR_TEXTURE_BASISU:"KHR_texture_basisu",KHR_TEXTURE_TRANSFORM:"KHR_texture_transform",KHR_MESH_QUANTIZATION:"KHR_mesh_quantization",KHR_MATERIALS_EMISSIVE_STRENGTH:"KHR_materials_emissive_strength",EXT_MATERIALS_BUMP:"EXT_materials_bump",EXT_TEXTURE_WEBP:"EXT_texture_webp",EXT_TEXTURE_AVIF:"EXT_texture_avif",EXT_MESHOPT_COMPRESSION:"EXT_meshopt_compression",KHR_MESHOPT_COMPRESSION:"KHR_meshopt_compression",EXT_MESH_GPU_INSTANCING:"EXT_mesh_gpu_instancing"},$f=class{constructor(e){this.parser=e,this.name=Qe.KHR_LIGHTS_PUNCTUAL,this.cache={refs:{},uses:{}}}_markDefs(){let e=this.parser,t=this.parser.json.nodes||[];for(let n=0,i=t.length;n<i;n++){let r=t[n];r.extensions&&r.extensions[this.name]&&r.extensions[this.name].light!==void 0&&e._addNodeRef(this.cache,r.extensions[this.name].light)}}_loadLight(e){let t=this.parser,n="light:"+e,i=t.cache.get(n);if(i)return i;let r=t.json,l=((r.extensions&&r.extensions[this.name]||{}).lights||[])[e],c,u=new Ne(16777215);l.color!==void 0&&u.setRGB(l.color[0],l.color[1],l.color[2],In);let h=l.range!==void 0?l.range:0;switch(l.type){case"directional":c=new dr(u),c.target.position.set(0,0,-1),c.add(c.target);break;case"point":c=new Ua(u),c.distance=h;break;case"spot":c=new Da(u),c.distance=h,l.spot=l.spot||{},l.spot.innerConeAngle=l.spot.innerConeAngle!==void 0?l.spot.innerConeAngle:0,l.spot.outerConeAngle=l.spot.outerConeAngle!==void 0?l.spot.outerConeAngle:Math.PI/4,c.angle=l.spot.outerConeAngle,c.penumbra=1-l.spot.innerConeAngle/l.spot.outerConeAngle,c.target.position.set(0,0,-1),c.add(c.target);break;default:throw new Error("THREE.GLTFLoader: Unexpected light type: "+l.type)}return c.position.set(0,0,0),Wi(c,l),l.intensity!==void 0&&(c.intensity=l.intensity),c.name=t.createUniqueName(l.name||"light_"+e),i=Promise.resolve(c),t.cache.add(n,i),i}getDependency(e,t){if(e==="light")return this._loadLight(t)}createNodeAttachment(e){let t=this,n=this.parser,r=n.json.nodes[e],a=(r.extensions&&r.extensions[this.name]||{}).light;return a===void 0?null:this._loadLight(a).then(function(l){return n._getNodeRef(t.cache,a,l)})}},jf=class{constructor(){this.name=Qe.KHR_MATERIALS_UNLIT}getMaterialType(){return fi}extendParams(e,t,n){let i=[];e.color=new Ne(1,1,1),e.opacity=1;let r=t.pbrMetallicRoughness;if(r){if(Array.isArray(r.baseColorFactor)){let o=r.baseColorFactor;e.color.setRGB(o[0],o[1],o[2],In),e.opacity=o[3]}r.baseColorTexture!==void 0&&i.push(n.assignTexture(e,"map",r.baseColorTexture,sn))}return Promise.all(i)}},Qf=class{constructor(e){this.parser=e,this.name=Qe.KHR_MATERIALS_EMISSIVE_STRENGTH}extendMaterialParams(e,t){let n=zt(this.parser,e,this.name);return n===null||n.emissiveStrength!==void 0&&(t.emissiveIntensity=n.emissiveStrength),Promise.resolve()}},ed=class{constructor(e){this.parser=e,this.name=Qe.KHR_MATERIALS_CLEARCOAT}getMaterialType(e){return zt(this.parser,e,this.name)!==null?Nn:null}extendMaterialParams(e,t){let n=zt(this.parser,e,this.name);if(n===null)return Promise.resolve();let i=[];if(n.clearcoatFactor!==void 0&&(t.clearcoat=n.clearcoatFactor),n.clearcoatTexture!==void 0&&i.push(this.parser.assignTexture(t,"clearcoatMap",n.clearcoatTexture)),n.clearcoatRoughnessFactor!==void 0&&(t.clearcoatRoughness=n.clearcoatRoughnessFactor),n.clearcoatRoughnessTexture!==void 0&&i.push(this.parser.assignTexture(t,"clearcoatRoughnessMap",n.clearcoatRoughnessTexture)),n.clearcoatNormalTexture!==void 0&&(i.push(this.parser.assignTexture(t,"clearcoatNormalMap",n.clearcoatNormalTexture)),n.clearcoatNormalTexture.scale!==void 0)){let r=n.clearcoatNormalTexture.scale;t.clearcoatNormalScale=new Ce(r,r)}return Promise.all(i)}},td=class{constructor(e){this.parser=e,this.name=Qe.KHR_MATERIALS_DIFFUSE_ROUGHNESS}getMaterialType(e){return zt(this.parser,e,this.name)!==null?Nn:null}extendMaterialParams(e,t){let n=zt(this.parser,e,this.name);if(n===null)return Promise.resolve();let i=[];return t.diffuseRoughness=n.diffuseRoughnessFactor!==void 0?n.diffuseRoughnessFactor:0,n.diffuseRoughnessTexture!==void 0&&i.push(this.parser.assignTexture(t,"diffuseRoughnessMap",n.diffuseRoughnessTexture)),Promise.all(i)}},nd=class{constructor(e){this.parser=e,this.name=Qe.KHR_MATERIALS_DISPERSION}getMaterialType(e){return zt(this.parser,e,this.name)!==null?Nn:null}extendMaterialParams(e,t){let n=zt(this.parser,e,this.name);return n===null||(t.dispersion=n.dispersion!==void 0?n.dispersion:0),Promise.resolve()}},id=class{constructor(e){this.parser=e,this.name=Qe.KHR_MATERIALS_IRIDESCENCE}getMaterialType(e){return zt(this.parser,e,this.name)!==null?Nn:null}extendMaterialParams(e,t){let n=zt(this.parser,e,this.name);if(n===null)return Promise.resolve();let i=[];return n.iridescenceFactor!==void 0&&(t.iridescence=n.iridescenceFactor),n.iridescenceTexture!==void 0&&i.push(this.parser.assignTexture(t,"iridescenceMap",n.iridescenceTexture)),n.iridescenceIor!==void 0&&(t.iridescenceIOR=n.iridescenceIor),n.iridescenceThicknessMinimum!==void 0&&(t.iridescenceThicknessMinimum=n.iridescenceThicknessMinimum),n.iridescenceThicknessMaximum!==void 0&&(t.iridescenceThicknessMaximum=n.iridescenceThicknessMaximum),n.iridescenceThicknessTexture!==void 0&&i.push(this.parser.assignTexture(t,"iridescenceThicknessMap",n.iridescenceThicknessTexture)),Promise.all(i)}},sd=class{constructor(e){this.parser=e,this.name=Qe.KHR_MATERIALS_SHEEN}getMaterialType(e){return zt(this.parser,e,this.name)!==null?Nn:null}extendMaterialParams(e,t){let n=zt(this.parser,e,this.name);if(n===null)return Promise.resolve();let i=[];if(t.sheenColor=new Ne(0,0,0),t.sheenRoughness=0,t.sheen=1,n.sheenColorFactor!==void 0){let r=n.sheenColorFactor;t.sheenColor.setRGB(r[0],r[1],r[2],In)}return n.sheenRoughnessFactor!==void 0&&(t.sheenRoughness=n.sheenRoughnessFactor),n.sheenColorTexture!==void 0&&i.push(this.parser.assignTexture(t,"sheenColorMap",n.sheenColorTexture,sn)),n.sheenRoughnessTexture!==void 0&&i.push(this.parser.assignTexture(t,"sheenRoughnessMap",n.sheenRoughnessTexture)),Promise.all(i)}},rd=class{constructor(e){this.parser=e,this.name=Qe.KHR_MATERIALS_TRANSMISSION}getMaterialType(e){return zt(this.parser,e,this.name)!==null?Nn:null}extendMaterialParams(e,t){let n=zt(this.parser,e,this.name);if(n===null)return Promise.resolve();let i=[];return n.transmissionFactor!==void 0&&(t.transmission=n.transmissionFactor),n.transmissionTexture!==void 0&&i.push(this.parser.assignTexture(t,"transmissionMap",n.transmissionTexture)),Promise.all(i)}},od=class{constructor(e){this.parser=e,this.name=Qe.KHR_MATERIALS_VOLUME}getMaterialType(e){return zt(this.parser,e,this.name)!==null?Nn:null}extendMaterialParams(e,t){let n=zt(this.parser,e,this.name);if(n===null)return Promise.resolve();let i=[];t.thickness=n.thicknessFactor!==void 0?n.thicknessFactor:0,n.thicknessTexture!==void 0&&i.push(this.parser.assignTexture(t,"thicknessMap",n.thicknessTexture)),t.attenuationDistance=n.attenuationDistance||1/0;let r=n.attenuationColor||[1,1,1];return t.attenuationColor=new Ne().setRGB(r[0],r[1],r[2],In),Promise.all(i)}},ad=class{constructor(e){this.parser=e,this.name=Qe.KHR_MATERIALS_IOR}getMaterialType(e){return zt(this.parser,e,this.name)!==null?Nn:null}extendMaterialParams(e,t){let n=zt(this.parser,e,this.name);return n===null||(t.ior=n.ior!==void 0?n.ior:1.5,t.ior===0&&(t.ior=1e3)),Promise.resolve()}},ld=class{constructor(e){this.parser=e,this.name=Qe.KHR_MATERIALS_SPECULAR}getMaterialType(e){return zt(this.parser,e,this.name)!==null?Nn:null}extendMaterialParams(e,t){let n=zt(this.parser,e,this.name);if(n===null)return Promise.resolve();let i=[];t.specularIntensity=n.specularFactor!==void 0?n.specularFactor:1,n.specularTexture!==void 0&&i.push(this.parser.assignTexture(t,"specularIntensityMap",n.specularTexture));let r=n.specularColorFactor||[1,1,1];return t.specularColor=new Ne().setRGB(r[0],r[1],r[2],In),n.specularColorTexture!==void 0&&i.push(this.parser.assignTexture(t,"specularColorMap",n.specularColorTexture,sn)),Promise.all(i)}},cd=class{constructor(e){this.parser=e,this.name=Qe.EXT_MATERIALS_BUMP}getMaterialType(e){return zt(this.parser,e,this.name)!==null?Nn:null}extendMaterialParams(e,t){let n=zt(this.parser,e,this.name);if(n===null)return Promise.resolve();let i=[];return t.bumpScale=n.bumpFactor!==void 0?n.bumpFactor:1,n.bumpTexture!==void 0&&i.push(this.parser.assignTexture(t,"bumpMap",n.bumpTexture)),Promise.all(i)}},ud=class{constructor(e){this.parser=e,this.name=Qe.KHR_MATERIALS_ANISOTROPY}getMaterialType(e){return zt(this.parser,e,this.name)!==null?Nn:null}extendMaterialParams(e,t){let n=zt(this.parser,e,this.name);if(n===null)return Promise.resolve();let i=[];return n.anisotropyStrength!==void 0&&(t.anisotropy=n.anisotropyStrength),n.anisotropyRotation!==void 0&&(t.anisotropyRotation=n.anisotropyRotation),n.anisotropyTexture!==void 0&&i.push(this.parser.assignTexture(t,"anisotropyMap",n.anisotropyTexture)),Promise.all(i)}},hd=class{constructor(e){this.parser=e,this.name=Qe.KHR_TEXTURE_BASISU}loadTexture(e){let t=this.parser,n=t.json,i=n.textures[e];if(!i.extensions||!i.extensions[this.name])return null;let r=i.extensions[this.name],o=t.options.ktx2Loader;if(!o){if(n.extensionsRequired&&n.extensionsRequired.indexOf(this.name)>=0)throw new Error("THREE.GLTFLoader: setKTX2Loader must be called before loading KTX2 textures");return null}return t.loadTextureImage(e,r.source,o)}},fd=class{constructor(e){this.parser=e,this.name=Qe.EXT_TEXTURE_WEBP}loadTexture(e){let t=this.name,n=this.parser,i=n.json,r=i.textures[e];if(!r.extensions||!r.extensions[t])return null;let o=r.extensions[t],a=i.images[o.source],l=n.textureLoader;if(a.uri){let c=n.options.manager.getHandler(a.uri);c!==null&&(l=c)}return n.loadTextureImage(e,o.source,l)}},dd=class{constructor(e){this.parser=e,this.name=Qe.EXT_TEXTURE_AVIF}loadTexture(e){let t=this.name,n=this.parser,i=n.json,r=i.textures[e];if(!r.extensions||!r.extensions[t])return null;let o=r.extensions[t],a=i.images[o.source],l=n.textureLoader;if(a.uri){let c=n.options.manager.getHandler(a.uri);c!==null&&(l=c)}return n.loadTextureImage(e,o.source,l)}},Eu=class{constructor(e,t){this.name=t,this.parser=e}loadBufferView(e){let t=this.parser.json,n=t.bufferViews[e];if(n.extensions&&n.extensions[this.name]){let i=n.extensions[this.name],r=this.parser.getDependency("buffer",i.buffer),o=this.parser.options.meshoptDecoder;if(!o||!o.supported){if(t.extensionsRequired&&t.extensionsRequired.indexOf(this.name)>=0)throw new Error("THREE.GLTFLoader: setMeshoptDecoder must be called before loading compressed files");return null}return r.then(function(a){let l=i.byteOffset||0,c=i.byteLength||0,u=i.count,h=i.byteStride,f=new Uint8Array(a,l,c);return o.decodeGltfBufferAsync?o.decodeGltfBufferAsync(u,h,f,i.mode,i.filter).then(function(d){return d.buffer}):o.ready.then(function(){let d=new ArrayBuffer(u*h);return o.decodeGltfBuffer(new Uint8Array(d),u,h,f,i.mode,i.filter),d})})}else return null}},pd=class{constructor(e){this.name=Qe.EXT_MESH_GPU_INSTANCING,this.parser=e}createNodeMesh(e){let t=this.parser.json,n=t.nodes[e];if(!n.extensions||!n.extensions[this.name]||n.mesh===void 0)return null;let i=t.meshes[n.mesh];for(let c of i.primitives)if(c.mode!==pi.TRIANGLES&&c.mode!==pi.TRIANGLE_STRIP&&c.mode!==pi.TRIANGLE_FAN&&c.mode!==void 0)return null;let o=n.extensions[this.name].attributes,a=[],l={};for(let c in o)a.push(this.parser.getDependency("accessor",o[c]).then(u=>(l[c]=u,l[c])));return a.length<1?null:(a.push(this.parser.createNodeMesh(e)),Promise.all(a).then(c=>{let u=c.pop(),h=u.isGroup?u.children:[u],f=c[0].count,d=[];for(let m of h){let x=new Me,p=new N,g=new dt,y=new N(1,1,1),S=new Qn(m.geometry,m.material,f);for(let w=0;w<f;w++)l.TRANSLATION&&p.fromBufferAttribute(l.TRANSLATION,w),l.ROTATION&&g.fromBufferAttribute(l.ROTATION,w),l.SCALE&&y.fromBufferAttribute(l.SCALE,w),S.setMatrixAt(w,x.compose(p,g,y));let _=null;for(let w in l)if(w==="_COLOR_0"){let b=l[w];S.instanceColor=new wn(b.array,b.itemSize,b.normalized)}else if(w!=="TRANSLATION"&&w!=="ROTATION"&&w!=="SCALE"){if(_===null){let v=S.geometry;_=new _t,_.name=v.name;for(let M in v.attributes)_.setAttribute(M,v.attributes[M]);for(let M in v.morphAttributes)_.morphAttributes[M]=v.morphAttributes[M];v.index!==null&&_.setIndex(v.index),_.morphTargetsRelative=v.morphTargetsRelative;for(let M of v.groups)_.addGroup(M.start,M.count,M.materialIndex);v.boundingBox!==null&&(_.boundingBox=v.boundingBox.clone()),v.boundingSphere!==null&&(_.boundingSphere=v.boundingSphere.clone()),_.drawRange.start=v.drawRange.start,_.drawRange.count=v.drawRange.count,_.userData=Object.assign({},v.userData),S.geometry=_}let b=l[w];_.setAttribute(w,new wn(b.array,b.itemSize,b.normalized))}Xt.prototype.copy.call(S,m),this.parser.assignFinalMaterial(S),d.push(S)}return u.isGroup?(u.clear(),u.add(...d),u):d[0]}))}},kg="glTF",el=12,Fg={JSON:1313821514,BIN:5130562},md=class{constructor(e){this.name=Qe.KHR_BINARY_GLTF,this.content=null,this.body=null;let t=new DataView(e,0,el),n=new TextDecoder;if(this.header={magic:n.decode(new Uint8Array(e.slice(0,4))),version:t.getUint32(4,!0),length:t.getUint32(8,!0)},this.header.magic!==kg)throw new Error("THREE.GLTFLoader: Unsupported glTF-Binary header.");if(this.header.version<2)throw new Error("THREE.GLTFLoader: Legacy binary file detected.");let i=this.header.length-el,r=new DataView(e,el),o=0;for(;o<i;){let a=r.getUint32(o,!0);o+=4;let l=r.getUint32(o,!0);if(o+=4,l===Fg.JSON){let c=new Uint8Array(e,el+o,a);this.content=n.decode(c)}else if(l===Fg.BIN){let c=el+o;this.body=e.slice(c,c+a)}o+=a}if(this.content===null)throw new Error("THREE.GLTFLoader: JSON content not found.")}},gd=class{constructor(e,t){if(!t)throw new Error("THREE.GLTFLoader: No DRACOLoader instance provided.");this.name=Qe.KHR_DRACO_MESH_COMPRESSION,this.json=e,this.dracoLoader=t,this.dracoLoader.preload()}decodePrimitive(e,t){let n=this.json,i=this.dracoLoader,r=e.extensions[this.name].bufferView,o=e.extensions[this.name].attributes,a={},l={},c={};for(let u in o){let h=_d[u]||u.toLowerCase();a[h]=o[u]}for(let u in e.attributes){let h=_d[u]||u.toLowerCase();if(o[u]!==void 0){let f=n.accessors[e.attributes[u]],d=Ao[f.componentType];c[h]=d.name,l[h]=f.normalized===!0}}return t.getDependency("bufferView",r).then(function(u){return new Promise(function(h,f){i.decodeDracoFile(u,function(d){for(let m in d.attributes){let x=d.attributes[m],p=l[m];p!==void 0&&(x.normalized=p)}h(d)},a,c,In,f)})})}},xd=class{constructor(){this.name=Qe.KHR_TEXTURE_TRANSFORM}extendTexture(e,t){if((t.texCoord===void 0||t.texCoord===e.channel)&&t.offset===void 0&&t.rotation===void 0&&t.scale===void 0)return e;if(e=e.clone(),t.texCoord!==void 0&&(e.channel=t.texCoord),t.offset!==void 0&&e.offset.fromArray(t.offset),t.rotation!==void 0&&(e.rotation=t.rotation),t.scale!==void 0&&e.repeat.fromArray(t.scale),t.rotation!==void 0){let n=Math.cos(e.rotation),i=Math.sin(e.rotation);e.matrix.set(e.repeat.x*n,e.repeat.y*i,e.offset.x,-e.repeat.x*i,e.repeat.y*n,e.offset.y,0,0,1),e.matrixAutoUpdate=!1}return e.needsUpdate=!0,e}},vd=class{constructor(){this.name=Qe.KHR_MESH_QUANTIZATION}},Au=class extends Bi{constructor(e,t,n,i){super(e,t,n,i)}copySampleValue_(e){let t=this.resultBuffer,n=this.sampleValues,i=this.valueSize,r=e*i*3+i;for(let o=0;o!==i;o++)t[o]=n[r+o];return t}interpolate_(e,t,n,i){let r=this.resultBuffer,o=this.sampleValues,a=this.valueSize,l=a*2,c=a*3,u=i-t,h=(n-t)/u,f=h*h,d=f*h,m=e*c,x=m-c,p=-2*d+3*f,g=d-f,y=1-p,S=g-f+h;for(let _=0;_!==a;_++){let w=o[x+_+a],b=o[x+_+l]*u,v=o[m+_+a],M=o[m+_]*u;r[_]=y*w+S*b+p*v+g*M}return r}},_b=new dt,yd=class extends Au{interpolate_(e,t,n,i){let r=super.interpolate_(e,t,n,i);return _b.fromArray(r).normalize().toArray(r),r}},pi={FLOAT:5126,FLOAT_MAT3:35675,FLOAT_MAT4:35676,FLOAT_VEC2:35664,FLOAT_VEC3:35665,FLOAT_VEC4:35666,LINEAR:9729,REPEAT:10497,SAMPLER_2D:35678,POINTS:0,LINES:1,LINE_LOOP:2,LINE_STRIP:3,TRIANGLES:4,TRIANGLE_STRIP:5,TRIANGLE_FAN:6,UNSIGNED_BYTE:5121,UNSIGNED_SHORT:5123},Ao={5120:Int8Array,5121:Uint8Array,5122:Int16Array,5123:Uint16Array,5125:Uint32Array,5126:Float32Array},Bg={9728:Rt,9729:Zt,9984:vo,9985:Ic,9986:Ha,9987:Xn},Og={33071:ci,33648:Qr,10497:an},Kf={SCALAR:1,VEC2:2,VEC3:3,VEC4:4,MAT2:4,MAT3:9,MAT4:16},_d={POSITION:"position",NORMAL:"normal",TANGENT:"tangent",TEXCOORD_0:"uv",TEXCOORD_1:"uv1",TEXCOORD_2:"uv2",TEXCOORD_3:"uv3",COLOR_0:"color",WEIGHTS_0:"skinWeight",JOINTS_0:"skinIndex"},Bs={scale:"scale",translation:"position",rotation:"quaternion",weights:"morphTargetInfluences"},Sb={CUBICSPLINE:void 0,LINEAR:sr,STEP:ir},Zf={OPAQUE:"OPAQUE",MASK:"MASK",BLEND:"BLEND"};function Mb(s){return s.DefaultMaterial===void 0&&(s.DefaultMaterial=new ss({color:16777215,emissive:0,metalness:1,roughness:1,transparent:!1,depthTest:!0,side:Un})),s.DefaultMaterial}function yr(s,e,t){for(let n in t.extensions)s[n]===void 0&&(e.userData.gltfExtensions=e.userData.gltfExtensions||{},e.userData.gltfExtensions[n]=t.extensions[n])}function Wi(s,e){e.extras!==void 0&&(typeof e.extras=="object"?Object.assign(s.userData,e.extras):console.warn("THREE.GLTFLoader: Ignoring primitive type .extras, "+e.extras))}function bb(s,e,t){let n=!1,i=!1,r=!1;for(let c=0,u=e.length;c<u;c++){let h=e[c];if(h.POSITION!==void 0&&(n=!0),h.NORMAL!==void 0&&(i=!0),h.COLOR_0!==void 0&&(r=!0),n&&i&&r)break}if(!n&&!i&&!r)return Promise.resolve(s);let o=[],a=[],l=[];for(let c=0,u=e.length;c<u;c++){let h=e[c];if(n){let f=h.POSITION!==void 0?t.getDependency("accessor",h.POSITION):s.attributes.position;o.push(f)}if(i){let f=h.NORMAL!==void 0?t.getDependency("accessor",h.NORMAL):s.attributes.normal;a.push(f)}if(r){let f=h.COLOR_0!==void 0?t.getDependency("accessor",h.COLOR_0):s.attributes.color;l.push(f)}}return Promise.all([Promise.all(o),Promise.all(a),Promise.all(l)]).then(function(c){let u=c[0],h=c[1],f=c[2];return n&&(s.morphAttributes.position=u),i&&(s.morphAttributes.normal=h),r&&(s.morphAttributes.color=f),s.morphTargetsRelative=!0,s})}function wb(s,e){if(s.updateMorphTargets(),e.weights!==void 0)for(let t=0,n=e.weights.length;t<n;t++)s.morphTargetInfluences[t]=e.weights[t];if(e.extras&&Array.isArray(e.extras.targetNames)){let t=e.extras.targetNames;if(s.morphTargetInfluences.length===t.length){s.morphTargetDictionary={};for(let n=0,i=t.length;n<i;n++)s.morphTargetDictionary[t[n]]=n}else console.warn("THREE.GLTFLoader: Invalid extras.targetNames length. Ignoring names.")}}function Tb(s){let e,t=s.extensions&&s.extensions[Qe.KHR_DRACO_MESH_COMPRESSION];if(t?e="draco:"+t.bufferView+":"+t.indices+":"+Jf(t.attributes):e=s.indices+":"+Jf(s.attributes)+":"+s.mode,s.targets!==void 0)for(let n=0,i=s.targets.length;n<i;n++)e+=":"+Jf(s.targets[n]);return e}function Jf(s){let e="",t=Object.keys(s).sort();for(let n=0,i=t.length;n<i;n++)e+=t[n]+":"+s[t[n]]+";";return e}function Sd(s){switch(s){case Int8Array:return 1/127;case Uint8Array:return 1/255;case Int16Array:return 1/32767;case Uint16Array:return 1/65535;default:throw new Error("THREE.GLTFLoader: Unsupported normalized accessor component type.")}}function Eb(s){return s.search(/\.jpe?g($|\?)/i)>0||s.search(/^data\:image\/jpeg/)===0?"image/jpeg":s.search(/\.webp($|\?)/i)>0||s.search(/^data\:image\/webp/)===0?"image/webp":s.search(/\.ktx2($|\?)/i)>0||s.search(/^data\:image\/ktx2/)===0?"image/ktx2":"image/png"}var Ab=new Me,Md=class{constructor(e={},t={}){this.json=e,this.extensions={},this.plugins={},this.options=t,this.cache=new yb,this.associations=new Map,this.primitiveCache={},this.nodeCache={},this.meshCache={refs:{},uses:{}},this.cameraCache={refs:{},uses:{}},this.lightCache={refs:{},uses:{}},this.sourceCache={},this.textureCache={},this.nodeNamesUsed=new Map;let n=!1,i=-1,r=!1,o=-1;if(typeof navigator<"u"&&typeof navigator.userAgent<"u"){let a=navigator.userAgent;n=/^((?!chrome|android).)*safari/i.test(a)===!0;let l=a.match(/Version\/(\d+)/);i=n&&l?parseInt(l[1],10):-1,r=a.indexOf("Firefox")>-1,o=r?a.match(/Firefox\/([0-9]+)\./)[1]:-1}typeof createImageBitmap>"u"||n&&i<17||r&&o<98?(this.textureLoader=new cr(this.options.manager),this.textureLoader.setPriority(this.options.priority),this.textureLoader.setCache(this.options.cache)):(this.textureLoader=new mr(this.options.manager),this.textureLoader.setPriority(this.options.priority),this.textureLoader.setCache(this.options.cache)),this.textureLoader.setCrossOrigin(this.options.crossOrigin),this.textureLoader.setWithCredentials(this.options.withCredentials),this.textureLoader.setRequestHeader(this.options.requestHeader),this.fileLoader=new po(this.options.manager),this.fileLoader.setPriority(this.options.priority),this.fileLoader.setCache(this.options.cache),this.fileLoader.setResponseType("arraybuffer"),(this.options.withCredentials||this.options.crossOrigin==="use-credentials")&&this.fileLoader.setWithCredentials(!0)}setExtensions(e){this.extensions=e}setPlugins(e){this.plugins=e}parse(e,t){let n=this,i=this.json,r=this.extensions;this.cache.removeAll(),this.nodeCache={},this._invokeAll(function(o){return o._markDefs&&o._markDefs()}),Promise.all(this._invokeAll(function(o){return o.beforeRoot&&o.beforeRoot()})).then(function(){return Promise.all([n.getDependencies("scene"),n.getDependencies("animation"),n.getDependencies("camera")])}).then(function(o){let a={scene:o[0][i.scene||0],scenes:o[0],animations:o[1],cameras:o[2],asset:i.asset,parser:n,userData:{}};return yr(r,a,i),Wi(a,i),Promise.all(n._invokeAll(function(l){return l.afterRoot&&l.afterRoot(a)})).then(function(){for(let l of a.scenes)l.updateMatrixWorld();e(a)})}).catch(t)}_markDefs(){let e=this.json.nodes||[],t=this.json.skins||[],n=this.json.meshes||[];for(let i=0,r=t.length;i<r;i++){let o=t[i].joints;for(let a=0,l=o.length;a<l;a++)e[o[a]].isBone=!0}for(let i=0,r=e.length;i<r;i++){let o=e[i];o.mesh!==void 0&&(this._addNodeRef(this.meshCache,o.mesh),o.skin!==void 0&&(n[o.mesh].isSkinnedMesh=!0)),o.camera!==void 0&&this._addNodeRef(this.cameraCache,o.camera)}}_addNodeRef(e,t){t!==void 0&&(e.refs[t]===void 0&&(e.refs[t]=e.uses[t]=0),e.refs[t]++)}_getNodeRef(e,t,n){if(e.refs[t]<=1)return n;let i=n.clone(),r=(o,a)=>{let l=this.associations.get(o);l!=null&&this.associations.set(a,l);for(let[c,u]of o.children.entries())r(u,a.children[c])};return r(n,i),i.name+="_instance_"+e.uses[t]++,i}_invokeOne(e){let t=Object.values(this.plugins);t.push(this);for(let n=0;n<t.length;n++){let i=e(t[n]);if(i)return i}return null}_invokeAll(e){let t=Object.values(this.plugins);t.unshift(this);let n=[];for(let i=0;i<t.length;i++){let r=e(t[i]);r&&n.push(r)}return n}getDependency(e,t){let n=e+":"+t,i=this.cache.get(n);if(!i){switch(e){case"scene":i=this.loadScene(t);break;case"node":i=this._invokeOne(function(r){return r.loadNode&&r.loadNode(t)});break;case"mesh":i=this._invokeOne(function(r){return r.loadMesh&&r.loadMesh(t)});break;case"accessor":i=this.loadAccessor(t);break;case"bufferView":i=this._invokeOne(function(r){return r.loadBufferView&&r.loadBufferView(t)});break;case"buffer":i=this.loadBuffer(t);break;case"material":i=this._invokeOne(function(r){return r.loadMaterial&&r.loadMaterial(t)});break;case"texture":i=this._invokeOne(function(r){return r.loadTexture&&r.loadTexture(t)});break;case"skin":i=this.loadSkin(t);break;case"animation":i=this._invokeOne(function(r){return r.loadAnimation&&r.loadAnimation(t)});break;case"camera":i=this.loadCamera(t);break;default:if(i=this._invokeOne(function(r){return r!=this&&r.getDependency&&r.getDependency(e,t)}),!i)throw new Error("Unknown type: "+e);break}this.cache.add(n,i)}return i}getDependencies(e){let t=this.cache.get(e);if(!t){let n=this,i=this.json[e+(e==="mesh"?"es":"s")]||[];t=Promise.all(i.map(function(r,o){return n.getDependency(e,o)})),this.cache.add(e,t)}return t}loadBuffer(e){let t=this.json.buffers[e],n=this.fileLoader;if(t.type&&t.type!=="arraybuffer")throw new Error("THREE.GLTFLoader: "+t.type+" buffer type is not supported.");if(t.uri===void 0&&e===0)return Promise.resolve(this.extensions[Qe.KHR_BINARY_GLTF].body);let i=this.options;return new Promise(function(r,o){n.load(cs.resolveURL(t.uri,i.path),r,void 0,function(){o(new Error('THREE.GLTFLoader: Failed to load buffer "'+t.uri+'".'))})})}loadBufferView(e){let t=this.json.bufferViews[e];return this.getDependency("buffer",t.buffer).then(function(n){let i=t.byteLength||0,r=t.byteOffset||0;return n.slice(r,r+i)})}loadAccessor(e){let t=this,n=this.json,i=this.json.accessors[e];if(i.bufferView===void 0&&i.sparse===void 0){let o=Kf[i.type],a=Ao[i.componentType],l=i.normalized===!0,c=new a(i.count*o);return Promise.resolve(new It(c,o,l))}let r=[];return i.bufferView!==void 0?r.push(this.getDependency("bufferView",i.bufferView)):r.push(null),i.sparse!==void 0&&(r.push(this.getDependency("bufferView",i.sparse.indices.bufferView)),r.push(this.getDependency("bufferView",i.sparse.values.bufferView))),Promise.all(r).then(function(o){let a=o[0],l=Kf[i.type],c=Ao[i.componentType],u=c.BYTES_PER_ELEMENT,h=u*l,f=i.byteOffset||0,d=i.bufferView!==void 0?n.bufferViews[i.bufferView].byteStride:void 0,m=i.normalized===!0,x,p;if(d&&d!==h){let g=Math.floor(f/d),y="InterleavedBuffer:"+i.bufferView+":"+i.componentType+":"+g+":"+i.count,S=t.cache.get(y);S||(x=new c(a,g*d,i.count*d/u),S=new ao(x,d/u),t.cache.add(y,S)),p=new lo(S,l,f%d/u,m)}else a===null?x=new c(i.count*l):x=new c(a,f,i.count*l),p=new It(x,l,m);if(i.sparse!==void 0){let g=Kf.SCALAR,y=Ao[i.sparse.indices.componentType],S=i.sparse.indices.byteOffset||0,_=i.sparse.values.byteOffset||0,w=new y(o[1],S,i.sparse.count*g),b=new c(o[2],_,i.sparse.count*l);a!==null&&(p=new It(p.array.slice(),p.itemSize,p.normalized)),p.normalized=!1;for(let v=0,M=w.length;v<M;v++){let A=w[v];if(p.setX(A,b[v*l]),l>=2&&p.setY(A,b[v*l+1]),l>=3&&p.setZ(A,b[v*l+2]),l>=4&&p.setW(A,b[v*l+3]),l>=5)throw new Error("THREE.GLTFLoader: Unsupported itemSize in sparse BufferAttribute.")}p.normalized=m}return p})}loadTexture(e){let t=this.json,n=this.options,r=t.textures[e].source,o=t.images[r],a=this.textureLoader;if(o.uri){let l=n.manager.getHandler(o.uri);l!==null&&(a=l)}return this.loadTextureImage(e,r,a)}loadTextureImage(e,t,n){let i=this,r=this.json,o=r.textures[e],a=r.images[t],l=(a.uri||a.bufferView)+":"+o.sampler;if(this.textureCache[l])return this.textureCache[l];let c=this.loadImageSource(t,n).then(function(u){u.flipY=!1,u.name=o.name||a.name||"",u.name===""&&typeof a.uri=="string"&&a.uri.startsWith("data:image/")===!1&&(u.name=a.uri);let f=(r.samplers||{})[o.sampler]||{};return u.magFilter=Bg[f.magFilter]||Zt,u.minFilter=Bg[f.minFilter]||Xn,u.wrapS=Og[f.wrapS]||an,u.wrapT=Og[f.wrapT]||an,u.generateMipmaps=!u.isCompressedTexture&&u.minFilter!==Rt&&u.minFilter!==Zt,i.associations.set(u,{textures:e}),u}).catch(function(){return null});return this.textureCache[l]=c,c}loadImageSource(e,t){let n=this,i=this.json,r=this.options;if(this.sourceCache[e]!==void 0)return this.sourceCache[e].then(f=>f.clone());let o=i.images[e],a=self.URL||self.webkitURL,l=o.uri||"",c=!1,u;if(t.isKTX2Loader===!0&&o.bufferView!==void 0)u=n.getDependency("bufferView",o.bufferView).then(function(f){return new Promise(function(d,m){t.parse(f,d,m)})});else{if(o.bufferView!==void 0)l=n.getDependency("bufferView",o.bufferView).then(function(f){c=!0;let d=new Blob([f],{type:o.mimeType});return l=a.createObjectURL(d),l});else if(o.uri===void 0)throw new Error("THREE.GLTFLoader: Image "+e+" is missing URI and bufferView");u=Promise.resolve(l).then(function(f){return new Promise(function(d,m){let x=d;t.isImageBitmapLoader===!0&&(x=function(p){let g=new Wt(p);g.needsUpdate=!0,d(g)}),t.load(cs.resolveURL(f,r.path),x,void 0,m)})})}let h=u.then(function(f){return c===!0&&a.revokeObjectURL(l),Wi(f,o),f.userData.mimeType=o.mimeType||Eb(o.uri),f}).catch(function(f){throw console.error("THREE.GLTFLoader: Couldn't load texture",l),f});return this.sourceCache[e]=h,h}assignTexture(e,t,n,i){let r=this;return this.getDependency("texture",n.index).then(function(o){if(!o)return null;if(n.texCoord!==void 0&&n.texCoord>0&&(o=o.clone(),o.channel=n.texCoord),r.extensions[Qe.KHR_TEXTURE_TRANSFORM]){let a=n.extensions!==void 0?n.extensions[Qe.KHR_TEXTURE_TRANSFORM]:void 0;if(a){let l=r.associations.get(o);o=r.extensions[Qe.KHR_TEXTURE_TRANSFORM].extendTexture(o,a),r.associations.set(o,l)}}return i!==void 0&&(o.colorSpace=i),e[t]=o,o})}assignFinalMaterial(e){let t=e.geometry,n=e.material,i=t.attributes.tangent===void 0,r=t.attributes.color!==void 0,o=t.attributes.normal===void 0;if(e.isPoints){let a="PointsMaterial:"+n.uuid,l=this.cache.get(a);l||(l=new ho,Hn.prototype.copy.call(l,n),l.color.copy(n.color),l.map=n.map,l.sizeAttenuation=!1,this.cache.add(a,l)),n=l}else if(e.isLine){let a="LineBasicMaterial:"+n.uuid,l=this.cache.get(a);l||(l=new uo,Hn.prototype.copy.call(l,n),l.color.copy(n.color),l.map=n.map,this.cache.add(a,l)),n=l}if(i||r||o){let a="ClonedMaterial:"+n.uuid+":";i&&(a+="derivative-tangents:"),r&&(a+="vertex-colors:"),o&&(a+="flat-shading:");let l=this.cache.get(a);l||(l=n.clone(),r&&(l.vertexColors=!0),o&&(l.flatShading=!0),i&&(l.normalScale&&(l.normalScale.y*=-1),l.clearcoatNormalScale&&(l.clearcoatNormalScale.y*=-1)),this.cache.add(a,l),this.associations.set(l,this.associations.get(n))),n=l}e.material=n}getMaterialType(){return ss}loadMaterial(e){let t=this,n=this.json,i=this.extensions,r=n.materials[e],o,a={},l=r.extensions||{},c=[];if(l[Qe.KHR_MATERIALS_UNLIT]){let h=i[Qe.KHR_MATERIALS_UNLIT];o=h.getMaterialType(),c.push(h.extendParams(a,r,t))}else{let h=r.pbrMetallicRoughness||{};if(a.color=new Ne(1,1,1),a.opacity=1,Array.isArray(h.baseColorFactor)){let f=h.baseColorFactor;a.color.setRGB(f[0],f[1],f[2],In),a.opacity=f[3]}h.baseColorTexture!==void 0&&c.push(t.assignTexture(a,"map",h.baseColorTexture,sn)),a.metalness=h.metallicFactor!==void 0?h.metallicFactor:1,a.roughness=h.roughnessFactor!==void 0?h.roughnessFactor:1,h.metallicRoughnessTexture!==void 0&&(c.push(t.assignTexture(a,"metalnessMap",h.metallicRoughnessTexture)),c.push(t.assignTexture(a,"roughnessMap",h.metallicRoughnessTexture))),o=this._invokeOne(function(f){return f.getMaterialType&&f.getMaterialType(e)}),c.push(Promise.all(this._invokeAll(function(f){return f.extendMaterialParams&&f.extendMaterialParams(e,a)})))}r.doubleSided===!0&&(a.side=at);let u=r.alphaMode||Zf.OPAQUE;if(u===Zf.BLEND?(a.transparent=!0,a.depthWrite=!1):(a.transparent=!1,u===Zf.MASK&&(a.alphaTest=r.alphaCutoff!==void 0?r.alphaCutoff:.5)),r.normalTexture!==void 0&&o!==fi&&(c.push(t.assignTexture(a,"normalMap",r.normalTexture)),a.normalScale=new Ce(1,1),r.normalTexture.scale!==void 0)){let h=r.normalTexture.scale;a.normalScale.set(h,h)}if(r.occlusionTexture!==void 0&&o!==fi&&(c.push(t.assignTexture(a,"aoMap",r.occlusionTexture)),r.occlusionTexture.strength!==void 0&&(a.aoMapIntensity=r.occlusionTexture.strength)),r.emissiveFactor!==void 0&&o!==fi){let h=r.emissiveFactor;a.emissive=new Ne().setRGB(h[0],h[1],h[2],In)}return r.emissiveTexture!==void 0&&o!==fi&&c.push(t.assignTexture(a,"emissiveMap",r.emissiveTexture,sn)),Promise.all(c).then(function(){let h=new o(a);return r.name&&(h.name=r.name),Wi(h,r),t.associations.set(h,{materials:e}),r.extensions&&yr(i,h,r),h})}createUniqueName(e){let t=St.sanitizeNodeName(e||"");if(this.nodeNamesUsed.has(t)){let n=this.nodeNamesUsed.get(t)+1;return this.nodeNamesUsed.set(t,n),t+"_"+n}else return this.nodeNamesUsed.set(t,0),t}loadGeometries(e){let t=this,n=this.extensions,i=this.primitiveCache;function r(a){return n[Qe.KHR_DRACO_MESH_COMPRESSION].decodePrimitive(a,t).then(function(l){return zg(l,a,t)})}let o=[];for(let a=0,l=e.length;a<l;a++){let c=e[a],u=Tb(c),h=i[u];if(h)o.push(h.promise);else{let f;c.extensions&&c.extensions[Qe.KHR_DRACO_MESH_COMPRESSION]?f=r(c):f=zg(new _t,c,t),c.mode===pi.TRIANGLE_STRIP?f=f.then(d=>Yf(d,Za)):c.mode===pi.TRIANGLE_FAN&&(f=f.then(d=>Yf(d,bo))),i[u]={primitive:c,promise:f},o.push(f)}}return Promise.all(o)}loadMesh(e){let t=this,n=this.json,i=this.extensions,r=n.meshes[e],o=r.primitives,a=[];for(let l=0,c=o.length;l<c;l++){let u=o[l].material===void 0?Mb(this.cache):this.getDependency("material",o[l].material);a.push(u)}return a.push(t.loadGeometries(o)),Promise.all(a).then(async function(l){let c=l.slice(0,l.length-1),u=l[l.length-1],h=[];for(let d=0,m=u.length;d<m;d++){let x=u[d],p=o[d],g,y=c[d];if(p.mode===pi.TRIANGLES||p.mode===pi.TRIANGLE_STRIP||p.mode===pi.TRIANGLE_FAN||p.mode===void 0){let S=r.isSkinnedMesh===!0,_=x.hasAttribute("skinIndex")&&x.hasAttribute("skinWeight");S&&_===!1&&console.warn("THREE.GLTFLoader: Missing skinIndex or skinWeight attributes. Skinning disabled."),g=S&&_?new xa(x,y):new ot(x,y),g.isSkinnedMesh===!0&&g.normalizeSkinWeights()}else if(p.mode===pi.LINES)g=new ya(x,y);else if(p.mode===pi.LINE_STRIP)g=new or(x,y);else if(p.mode===pi.LINE_LOOP)g=new _a(x,y);else if(p.mode===pi.POINTS)g=new Sa(x,y);else throw new Error("THREE.GLTFLoader: Primitive mode unsupported: "+p.mode);Object.keys(g.geometry.morphAttributes).length>0&&wb(g,r),g.name=t.createUniqueName(r.name||"mesh_"+e),Wi(g,r),p.extensions&&yr(i,g,p),t.assignFinalMaterial(g),h.push(g)}for(let d=0,m=h.length;d<m;d++)t.associations.set(h[d],{meshes:e,primitives:d});if(h.length===1)return r.extensions&&yr(i,h[0],r),h[0];let f=new on;r.extensions&&yr(i,f,r),t.associations.set(f,{meshes:e});for(let d=0,m=h.length;d<m;d++)f.add(h[d]);return f})}loadCamera(e){let t,n=this.json.cameras[e],i=n[n.type];if(!i){console.warn("THREE.GLTFLoader: Missing camera parameters.");return}return n.type==="perspective"?t=new rn(fs.radToDeg(i.yfov),i.aspectRatio||1,i.znear||1,i.zfar||2e6):n.type==="orthographic"&&(t=new fr(-i.xmag,i.xmag,i.ymag,-i.ymag,i.znear,i.zfar)),n.name&&(t.name=this.createUniqueName(n.name)),Wi(t,n),Promise.resolve(t)}loadSkin(e){let t=this.json.skins[e],n=[];for(let i=0,r=t.joints.length;i<r;i++)n.push(this._loadNodeShallow(t.joints[i]));return t.inverseBindMatrices!==void 0?n.push(this.getDependency("accessor",t.inverseBindMatrices)):n.push(null),Promise.all(n).then(function(i){let r=i.pop(),o=i,a=[],l=[];for(let c=0,u=o.length;c<u;c++){let h=o[c];if(h){a.push(h);let f=new Me;r!==null&&f.fromArray(r.array,c*16),l.push(f)}else console.warn('THREE.GLTFLoader: Joint "%s" could not be found.',t.joints[c])}return new va(a,l)})}loadAnimation(e){let t=this.json,n=this,i=t.animations[e],r=i.name?i.name:"animation_"+e,o=[],a=[],l=[],c=[],u=[];for(let h=0,f=i.channels.length;h<f;h++){let d=i.channels[h],m=i.samplers[d.sampler],x=d.target,p=x.node,g=i.parameters!==void 0?i.parameters[m.input]:m.input,y=i.parameters!==void 0?i.parameters[m.output]:m.output;x.node!==void 0&&(o.push(this.getDependency("node",p)),a.push(this.getDependency("accessor",g)),l.push(this.getDependency("accessor",y)),c.push(m),u.push(x))}return Promise.all([Promise.all(o),Promise.all(a),Promise.all(l),Promise.all(c),Promise.all(u)]).then(function(h){let f=h[0],d=h[1],m=h[2],x=h[3],p=h[4],g=[];for(let S=0,_=f.length;S<_;S++){let w=f[S],b=d[S],v=m[S],M=x[S],A=p[S];if(w===void 0)continue;w.updateMatrix&&w.updateMatrix();let T=n._createAnimationTracks(w,b,v,M,A);if(T)for(let C=0;C<T.length;C++)g.push(T[C])}let y=new lr(r,void 0,g);return Wi(y,i),y})}createNodeMesh(e){let t=this.json,n=this,i=t.nodes[e];return i.mesh===void 0?null:n.getDependency("mesh",i.mesh).then(function(r){let o=n._getNodeRef(n.meshCache,i.mesh,r);return i.weights!==void 0&&o.traverse(function(a){if(a.isMesh)for(let l=0,c=i.weights.length;l<c;l++)a.morphTargetInfluences[l]=i.weights[l]}),o})}loadNode(e){let t=this.json,n=this,i=t.nodes[e],r=n._loadNodeShallow(e),o=[],a=i.children||[];for(let c=0,u=a.length;c<u;c++)o.push(n.getDependency("node",a[c]));let l=i.skin===void 0?Promise.resolve(null):n.getDependency("skin",i.skin);return Promise.all([r,Promise.all(o),l]).then(function(c){let u=c[0],h=c[1],f=c[2];f!==null&&u.traverse(function(d){d.isSkinnedMesh&&d.bind(f,Ab)});for(let d=0,m=h.length;d<m;d++)u.add(h[d]);if(u.userData.pivot!==void 0&&h.length>0){let d=u.userData.pivot,m=h[0];u.pivot=new N().fromArray(d),u.position.x-=d[0],u.position.y-=d[1],u.position.z-=d[2],m.position.set(0,0,0),delete u.userData.pivot}return u})}_loadNodeShallow(e){let t=this.json,n=this.extensions,i=this;if(this.nodeCache[e]!==void 0)return this.nodeCache[e];let r=t.nodes[e],o=r.name?i.createUniqueName(r.name):"",a=[],l=i._invokeOne(function(c){return c.createNodeMesh&&c.createNodeMesh(e)});return l&&a.push(l),r.camera!==void 0&&a.push(i.getDependency("camera",r.camera).then(function(c){return i._getNodeRef(i.cameraCache,r.camera,c)})),i._invokeAll(function(c){return c.createNodeAttachment&&c.createNodeAttachment(e)}).forEach(function(c){a.push(c)}),this.nodeCache[e]=Promise.all(a).then(function(c){let u;if(r.isBone===!0?u=new co:c.length>1?u=new on:c.length===1?u=c[0]:u=new Xt,u!==c[0])for(let h=0,f=c.length;h<f;h++)u.add(c[h]);if(r.name&&(u.userData.name=r.name,u.name=o),Wi(u,r),r.extensions&&yr(n,u,r),r.matrix!==void 0){let h=new Me;h.fromArray(r.matrix),u.applyMatrix4(h)}else r.translation!==void 0&&u.position.fromArray(r.translation),r.rotation!==void 0&&u.quaternion.fromArray(r.rotation),r.scale!==void 0&&u.scale.fromArray(r.scale);if(!i.associations.has(u))i.associations.set(u,{});else if(r.mesh!==void 0&&i.meshCache.refs[r.mesh]>1){let h=i.associations.get(u);i.associations.set(u,{...h})}return i.associations.get(u).nodes=e,u}),this.nodeCache[e]}loadScene(e){let t=this.extensions,n=this.json.scenes[e],i=this,r=new on;n.name&&(r.name=i.createUniqueName(n.name)),Wi(r,n),n.extensions&&yr(t,r,n);let o=n.nodes||[],a=[];for(let l=0,c=o.length;l<c;l++)a.push(i.getDependency("node",o[l]));return Promise.all(a).then(function(l){for(let u=0,h=l.length;u<h;u++){let f=l[u];f.parent!==null?r.add(Dg(f)):r.add(f)}let c=u=>{let h=new Map;for(let[f,d]of i.associations)(f instanceof Hn||f instanceof Wt)&&h.set(f,d);return u.traverse(f=>{let d=i.associations.get(f);d!=null&&h.set(f,d)}),h};return i.associations=c(r),r})}_createAnimationTracks(e,t,n,i,r){let o=[],a=e.name?e.name:e.uuid,l=[];function c(d){d.morphTargetInfluences&&l.push(d.name?d.name:d.uuid)}Bs[r.path]===Bs.weights?(c(e),e.isGroup&&e.children.forEach(c)):l.push(a);let u;switch(Bs[r.path]){case Bs.weights:u=os;break;case Bs.rotation:u=as;break;case Bs.translation:case Bs.scale:u=Ls;break;default:n.itemSize===1?u=os:u=Ls;break}let h=i.interpolation!==void 0?Sb[i.interpolation]:sr,f=this._getArrayFromAccessor(n);for(let d=0,m=l.length;d<m;d++){let x=new u(l[d]+"."+Bs[r.path],t.array,f,h);i.interpolation==="CUBICSPLINE"&&this._createCubicSplineTrackInterpolant(x),o.push(x)}return o}_getArrayFromAccessor(e){let t=e.array;if(e.normalized){let n=Sd(t.constructor),i=new Float32Array(t.length);for(let r=0,o=t.length;r<o;r++)i[r]=t[r]*n;t=i}return t}_createCubicSplineTrackInterpolant(e){e.createInterpolant=function(n){let i=this instanceof as?yd:Au;return new i(this.times,this.values,this.getValueSize()/3,n)},e.createInterpolant.isInterpolantFactoryMethodGLTFCubicSpline=!0}};function Rb(s,e,t){let n=e.attributes,i=new pt;if(n.POSITION!==void 0){let a=t.json.accessors[n.POSITION],l=a.min,c=a.max;if(l!==void 0&&c!==void 0){if(i.set(new N(l[0],l[1],l[2]),new N(c[0],c[1],c[2])),a.normalized){let u=Sd(Ao[a.componentType]);i.min.multiplyScalar(u),i.max.multiplyScalar(u)}}else{console.warn("THREE.GLTFLoader: Missing min/max properties for accessor POSITION.");return}}else return;let r=e.targets;if(r!==void 0){let a=new N,l=new N;for(let c=0,u=r.length;c<u;c++){let h=r[c];if(h.POSITION!==void 0){let f=t.json.accessors[h.POSITION],d=f.min,m=f.max;if(d!==void 0&&m!==void 0){if(l.setX(Math.max(Math.abs(d[0]),Math.abs(m[0]))),l.setY(Math.max(Math.abs(d[1]),Math.abs(m[1]))),l.setZ(Math.max(Math.abs(d[2]),Math.abs(m[2]))),f.normalized){let x=Sd(Ao[f.componentType]);l.multiplyScalar(x)}a.max(l)}else console.warn("THREE.GLTFLoader: Missing min/max properties for accessor POSITION.")}}i.expandByVector(a)}s.boundingBox=i;let o=new dn;i.getCenter(o.center),o.radius=i.min.distanceTo(i.max)/2,s.boundingSphere=o}function zg(s,e,t){let n=e.attributes,i=[];function r(o,a){return t.getDependency("accessor",o).then(function(l){s.setAttribute(a,l)})}for(let o in n){let a=_d[o]||o.toLowerCase();a in s.attributes||i.push(r(n[o],a))}if(e.indices!==void 0&&!s.index){let o=t.getDependency("accessor",e.indices).then(function(a){s.setIndex(a)});i.push(o)}return je.workingColorSpace!==In&&"COLOR_0"in n&&console.warn(`THREE.GLTFLoader: Converting vertex colors from "srgb-linear" to "${je.workingColorSpace}" not supported.`),Wi(s,e),Rb(s,e,t),Promise.all(i).then(function(){return e.targets!==void 0?bb(s,e.targets,t):s})}var Ro=Math.pow(2,-24),tl=Symbol("SKIP_GENERATION"),Ru={strategy:0,maxDepth:40,targetLeafSize:10,useSharedArrayBuffer:!1,setBoundingBox:!0,onProgress:null,indirect:!1,verbose:!0,range:null,[tl]:!1};function Tt(s,e,t){return t.min.x=e[s],t.min.y=e[s+1],t.min.z=e[s+2],t.max.x=e[s+3],t.max.y=e[s+4],t.max.z=e[s+5],t}function nl(s){let e=-1,t=-1/0;for(let n=0;n<3;n++){let i=s[n+3]-s[n];i>t&&(t=i,e=n)}return e}function bd(s,e,t){for(let n=0;n<3;n++){let i=e[s+2*n],r=e[s+2*n+1],o=i-r,a=i+r;o<t[n]&&(t[n]=o),a>t[n+3]&&(t[n+3]=a)}}function Cu(s){let e=s[3]-s[0],t=s[4]-s[1],n=s[5]-s[2];return 2*(e*t+t*n+n*e)}function lt(s,e){return e[s+15]===65535}function vt(s,e){return e[s+6]}function Mt(s,e){return e[s+14]}function mt(s){return s+8}function gt(s,e){let t=e[s+6];return s+t*8}function Co(s,e){return e[s+7]}function Pu(s,e,t,n,i){let r=1/0,o=1/0,a=1/0,l=-1/0,c=-1/0,u=-1/0,h=1/0,f=1/0,d=1/0,m=-1/0,x=-1/0,p=-1/0,g=s.offset||0;for(let y=(e-g)*6,S=(e+t-g)*6;y<S;y+=6){let _=s[y+0],w=s[y+1],b=_-w,v=_+w;b<r&&(r=b),v>l&&(l=v),_<h&&(h=_),_>m&&(m=_);let M=s[y+2],A=s[y+3],T=M-A,C=M+A;T<o&&(o=T),C>c&&(c=C),M<f&&(f=M),M>x&&(x=M);let P=s[y+4],I=s[y+5],D=P-I,B=P+I;D<a&&(a=D),B>u&&(u=B),P<d&&(d=P),P>p&&(p=P)}n[0]=r,n[1]=o,n[2]=a,n[3]=l,n[4]=c,n[5]=u,i[0]=h,i[1]=f,i[2]=d,i[3]=m,i[4]=x,i[5]=p}var qi=8,Td=8,wd=new Int32Array(qi),Xi=new Float32Array(qi*6),Po=new Float32Array(qi*6),Ri=new Float32Array(6),Iu=new Float32Array(6),Os=new Int32Array(Td),Hg=new Float32Array(Td*6);function Ib(s,e,t,n){for(let i=0;i<3;i++){let r=e[s+2*i],o=e[s+2*i+1],a=r-o,l=r+o;a<t[n+i]&&(t[n+i]=a),l>t[n+i+3]&&(t[n+i+3]=l)}}function Gg(s,e){let t=s[e+3]-s[e],n=s[e+4]-s[e+1],i=s[e+5]-s[e+2];return 2*(t*n+n*i+i*t)}function Wg(s,e,t,n,i,r){let o=-1,a=0;if(r===0)o=nl(e),o!==-1&&(a=(e[o]+e[o+3])/2);else if(r===1)o=nl(s),o!==-1&&(a=Lb(t,n,i,o));else if(r===2){let l=Cu(s),c=1.25*i,u=t.offset||0,h=(n-u)*6,f=(n+i-u)*6;for(let d=0;d<3;d++){let m=e[d],g=(e[d+3]-m)/qi;if(i<Td){for(let y=0;y<i;y++){let S=h+y*6,_=t[S+2*d],w=y;for(;w>0&&t[Os[w-1]+2*d]>_;)Os[w]=Os[w-1],w--;Os[w]=S}for(let y=0;y<3;y++)Ri[y]=1/0,Ri[y+3]=-1/0,Iu[y]=1/0,Iu[y+3]=-1/0;for(let y=i-1;y>=0;y--)bd(Os[y],t,Iu),Hg.set(Iu,y*6);for(let y=0;y<i-1;y++){bd(Os[y],t,Ri);let S=t[Os[y+1]+2*d];if(t[Os[y]+2*d]===S)continue;let _=y+1,w=i-_,b=Cu(Ri)/l,v=Gg(Hg,_*6)/l,M=1+1.25*(b*_+v*w);M<c&&(o=d,c=M,a=S)}}else{for(let _=0;_<qi;_++){wd[_]=0;for(let w=0;w<3;w++)Xi[_*6+w]=1/0,Xi[_*6+w+3]=-1/0}for(let _=h;_<f;_+=6){let v=~~((t[_+2*d]-m)/g);v>=qi&&(v=qi-1),wd[v]++,Ib(_,t,Xi,v*6)}let y=(qi-1)*6;for(let _=0;_<6;_++)Po[y+_]=Xi[y+_];for(let _=qi-2;_>=0;_--){let w=_*6,b=w+6;for(let v=0;v<3;v++)Po[w+v]=Math.min(Xi[w+v],Po[b+v]),Po[w+v+3]=Math.max(Xi[w+v+3],Po[b+v+3])}let S=0;for(let _=0;_<qi-1;_++){let w=_*6,b=wd[_];if(b!==0)for(let C=0;C<3;C++)S===0?(Ri[C]=Xi[w+C],Ri[C+3]=Xi[w+C+3]):(Ri[C]=Math.min(Ri[C],Xi[w+C]),Ri[C+3]=Math.max(Ri[C+3],Xi[w+C+3]));S+=b;let v=0,M=0;S!==0&&(v=Cu(Ri)/l);let A=i-S;A!==0&&(M=Gg(Po,w+6)/l);let T=1+1.25*(v*S+M*A);T<c&&(o=d,c=T,a=m+g+_*g)}}}}else typeof r=="function"?{axis:o,pos:a}=r(s,e,t,n,i,t.offset):console.warn(`BVH: Invalid build strategy value ${r} used.`);return{axis:o,pos:a}}function Lb(s,e,t,n){let i=0,r=s.offset;for(let o=e,a=e+t;o<a;o++)i+=s[(o-r)*6+n*2];return i/t}function Xg(s,e,t,n,i,r){let o=n,a=n+i-1,l=r.pos,c=r.axis*2,u=t.offset||0;for(;;){for(;o<=a&&t[(o-u)*6+c]<l;)o++;for(;o<=a&&t[(a-u)*6+c]>=l;)a--;if(o<a){for(let h=0;h<e;h++){let f=s[o*e+h];s[o*e+h]=s[a*e+h],s[a*e+h]=f}for(let h=0;h<6;h++){let f=o-u,d=a-u,m=t[f*6+h];t[f*6+h]=t[d*6+h],t[d*6+h]=m}o++,a--}else return o}}var Nb=Math.pow(2,32),Io=new Float32Array(6),Lu=new Float32Array(6);function Db(s,e,t,n,i,r){let{maxDepth:o,verbose:a,targetLeafSize:l,_strictLeafSize:c=1/0,strategy:u,onProgress:h,useSharedArrayBuffer:f=!1}=i,d=s.primitiveBuffer,m=s.primitiveBufferStride,x=f?SharedArrayBuffer:ArrayBuffer,p=new x(32*Math.max(1,2*Math.ceil(n)-1)),g=new Float32Array(p),y=new Uint32Array(p),S=new Uint16Array(p),_=0,w=!1;return Pu(e,t,n,Io,Lu),M(t,n,0),p.slice(0,_*32);function b(A){h&&h((A-r.offset)/r.count)}function v(A,T,C){let P=A*2;y[A+6]=T,S[P+14]=C,S[P+15]=65535,b(T+C)}function M(A,T,C){let P=_++,I=P*8;g.set(Io,I),!w&&C>=o&&(w=!0,a&&console.warn(`BVH: Max depth of ${o} reached when generating BVH. Consider increasing maxDepth.`));let D=T>c;if(T<=l&&!D||C>=o){v(I,A,T);return}let B=Wg(Io,Lu,e,A,T,u),k=B.axis===-1?-1:Xg(d,m,e,A,T,B);if(B.axis===-1||k===A||k===A+T){if(!D){v(I,A,T);return}B.axis=Math.max(0,nl(Io)),k=A+Math.max(1,Math.floor(T/2))}y[I+7]=B.axis;let V=k-A;Pu(e,A,V,Io,Lu),M(A,V,C+1);let Z=_-P;if(Z>Nb)throw new Error("MeshBVH: Cannot store relative child node offset greater than 32 bits.");y[I+6]=Z;let U=T-V;Pu(e,k,U,Io,Lu),M(k,U,C+1)}}function qg(s,e){let t=s.getRootRanges(e.range),n=t[0],i=t[t.length-1],r={offset:n.offset,count:i.offset+i.count-n.offset},o=new Float32Array(6*r.count);o.offset=r.offset,s.computePrimitiveBounds(r.offset,r.count,o),s._roots=t.map(a=>Db(s,o,a.offset,a.count,e,r))}var zs=class{constructor(e){this._getNewPrimitive=e,this._primitives=[]}getPrimitive(){let e=this._primitives;return e.length===0?this._getNewPrimitive():e.pop()}releasePrimitive(e){this._primitives.push(e)}};var Ed=class{constructor(){this.float32Array=null,this.uint16Array=null,this.uint32Array=null;let e=[],t=null;this.setBuffer=n=>{t&&e.push(t),t=n,this.float32Array=new Float32Array(n),this.uint16Array=new Uint16Array(n),this.uint32Array=new Uint32Array(n)},this.clearBuffer=()=>{t=null,this.float32Array=null,this.uint16Array=null,this.uint32Array=null,e.length!==0&&this.setBuffer(e.pop())}}},it=new Ed;var ks,No,Lo=[],Nu=new zs(()=>new pt);function Yg(s,e,t,n,i,r){ks=Nu.getPrimitive(),No=Nu.getPrimitive(),Lo.push(ks,No),it.setBuffer(s._roots[e]);let o=Ad(0,s.geometry,t,n,i,r);it.clearBuffer(),Nu.releasePrimitive(ks),Nu.releasePrimitive(No),Lo.pop(),Lo.pop();let a=Lo.length;return a>0&&(No=Lo[a-1],ks=Lo[a-2]),o}function Ad(s,e,t,n,i=null,r=0,o=0){let{float32Array:a,uint16Array:l,uint32Array:c}=it,u=s*2;if(lt(u,l)){let f=vt(s,c),d=Mt(u,l);return Tt(s,a,ks),n(f,d,!1,o,r+s/8,ks)}else{let T=function(P){let{uint16Array:I,uint32Array:D}=it,B=P*2;for(;!lt(B,I);)P=mt(P),B=P*2;return vt(P,D)},C=function(P){let{uint16Array:I,uint32Array:D}=it,B=P*2;for(;!lt(B,I);)P=gt(P,D),B=P*2;return vt(P,D)+Mt(B,I)},f=mt(s),d=gt(s,c),m=f,x=d,p,g,y,S;if(i&&(y=ks,S=No,Tt(m,a,y),Tt(x,a,S),p=i(y),g=i(S),g<p)){m=d,x=f;let P=p;p=g,g=P,y=S}y||(y=ks,Tt(m,a,y));let _=lt(m*2,l),w=t(y,_,p,o+1,r+m/8),b;if(w===2){let P=T(m),D=C(m)-P;b=n(P,D,!0,o+1,r+m/8,y)}else b=w&&Ad(m,e,t,n,i,r,o+1);if(b)return!0;S=No,Tt(x,a,S);let v=lt(x*2,l),M=t(S,v,g,o+1,r+x/8),A;if(M===2){let P=T(x),D=C(x)-P;A=n(P,D,!0,o+1,r+x/8,S)}else A=M&&Ad(x,e,t,n,i,r,o+1);return!!A}}var il=new it.constructor,Du=new it.constructor,Vs=new zs(()=>new pt),Do=new pt,Uo=new pt,Cd=new pt,Pd=new pt,Id=!1;function Kg(s,e,t,n){if(Id)throw new Error("MeshBVH: Recursive calls to bvhcast not supported.");Id=!0;let i=s._roots,r=e._roots,o,a=0,l=0,c=new Me().copy(t).invert();for(let u=0,h=i.length;u<h;u++){il.setBuffer(i[u]),l=0;let f=Vs.getPrimitive();Tt(0,il.float32Array,f),f.applyMatrix4(c);for(let d=0,m=r.length;d<m&&(Du.setBuffer(r[d]),o=Ci(0,0,t,c,n,a,l,0,0,f),Du.clearBuffer(),l+=r[d].byteLength/32,!o);d++);if(Vs.releasePrimitive(f),il.clearBuffer(),a+=i[u].byteLength/32,o)break}return Id=!1,o}function Ci(s,e,t,n,i,r=0,o=0,a=0,l=0,c=null,u=!1){let h,f;u?(h=Du,f=il):(h=il,f=Du);let d=h.float32Array,m=h.uint32Array,x=h.uint16Array,p=f.float32Array,g=f.uint32Array,y=f.uint16Array,S=s*2,_=e*2,w=lt(S,x),b=lt(_,y),v=!1;if(b&&w)u?v=i(vt(e,g),Mt(e*2,y),vt(s,m),Mt(s*2,x),l,o+e/8,a,r+s/8):v=i(vt(s,m),Mt(s*2,x),vt(e,g),Mt(e*2,y),a,r+s/8,l,o+e/8);else if(b){let M=Vs.getPrimitive();Tt(e,p,M),M.applyMatrix4(t);let A=mt(s),T=gt(s,m);Tt(A,d,Do),Tt(T,d,Uo);let C=M.intersectsBox(Do),P=M.intersectsBox(Uo);v=C&&Ci(e,A,n,t,i,o,r,l,a+1,M,!u)||P&&Ci(e,T,n,t,i,o,r,l,a+1,M,!u),Vs.releasePrimitive(M)}else{let M=mt(e),A=gt(e,g);Tt(M,p,Cd),Tt(A,p,Pd);let T=c.intersectsBox(Cd),C=c.intersectsBox(Pd);if(T&&C)v=Ci(s,M,t,n,i,r,o,a,l+1,c,u)||Ci(s,A,t,n,i,r,o,a,l+1,c,u);else if(T)if(w)v=Ci(s,M,t,n,i,r,o,a,l+1,c,u);else{let P=Vs.getPrimitive();P.copy(Cd).applyMatrix4(t);let I=mt(s),D=gt(s,m);Tt(I,d,Do),Tt(D,d,Uo);let B=P.intersectsBox(Do),k=P.intersectsBox(Uo);v=B&&Ci(M,I,n,t,i,o,r,l,a+1,P,!u)||k&&Ci(M,D,n,t,i,o,r,l,a+1,P,!u),Vs.releasePrimitive(P)}else if(C)if(w)v=Ci(s,A,t,n,i,r,o,a,l+1,c,u);else{let P=Vs.getPrimitive();P.copy(Pd).applyMatrix4(t);let I=mt(s),D=gt(s,m);Tt(I,d,Do),Tt(D,d,Uo);let B=P.intersectsBox(Do),k=P.intersectsBox(Uo);v=B&&Ci(A,I,n,t,i,o,r,l,a+1,P,!u)||k&&Ci(A,D,n,t,i,o,r,l,a+1,P,!u),Vs.releasePrimitive(P)}}return v}var Uu=new class{constructor(){let s=null,e=null,t=null,n=!1;this.root=null,this.buffer=null,this.uint32Array=null,this.uint16Array=null,this.setBVH=(r,o)=>{if(n)throw new Error("BVHTraversalHelper: cannot call setBVH during an active traversal.");this.root=o,this.buffer=s=r._roots[o],this.uint16Array=t=new Uint16Array(s),this.uint32Array=e=new Uint32Array(s)},this.reset=()=>{this.root=null,this.buffer=s=null,this.uint16Array=t=null,this.uint32Array=e=null},this.getRangeStart=r=>{let o=r*2;for(;!lt(o,t);)r=mt(r),o=r*2;return vt(r,e)},this.getRangeEnd=r=>{let o=r*2;for(;!lt(o,t);)r=gt(r,e),o=r*2;return vt(r,e)+Mt(o,t)};let i=(r,o,a)=>{let l=o*2,c=lt(l,t);if(!r(a,c,o)&&!c){let h=mt(o),f=gt(o,e);i(r,h,a+1),i(r,f,a+1)}};this.traverseBuffer=r=>{if(n)throw new Error("BVHTraversalHelper: cannot start a traversal during an active traversal.");n=!0;try{i(r,0,0)}finally{n=!1}},this.traverse=r=>{this.traverseBuffer((o,a,l)=>{if(a){let c=l*2,u=e[l+6],h=t[c+14];return r(o,a,new Float32Array(s,l*4,6),u,h)}else{let c=Co(l,e);return r(o,a,new Float32Array(s,l*4,6),c)}})}}};var Zg="0.10.1";var Jg=new pt,Fo=new Float32Array(6);typeof window<"u"&&(window.__THREE_MESH_BVH__?console.warn("three-mesh-bvh: Multiple instances of three-mesh-bvh being imported."):window.__THREE_MESH_BVH__=Zg);var Fu=class{constructor(){this._roots=null,this.primitiveBuffer=null,this.primitiveBufferStride=null}init(e){e={...Ru,...e},qg(this,e)}getRootRanges(){throw new Error("BVH: getRootRanges() not implemented")}writePrimitiveBounds(){throw new Error("BVH: writePrimitiveBounds() not implemented")}writePrimitiveRangeBounds(e,t,n,i){let r=1/0,o=1/0,a=1/0,l=-1/0,c=-1/0,u=-1/0;for(let h=e,f=e+t;h<f;h++){this.writePrimitiveBounds(h,Fo,0);let[d,m,x,p,g,y]=Fo;d<r&&(r=d),p>l&&(l=p),m<o&&(o=m),g>c&&(c=g),x<a&&(a=x),y>u&&(u=y)}return n[i+0]=r,n[i+1]=o,n[i+2]=a,n[i+3]=l,n[i+4]=c,n[i+5]=u,n}computePrimitiveBounds(e,t,n){let i=n.offset||0;for(let r=e,o=e+t;r<o;r++){this.writePrimitiveBounds(r,Fo,0);let[a,l,c,u,h,f]=Fo,d=(a+u)/2,m=(l+h)/2,x=(c+f)/2,p=(u-a)/2,g=(h-l)/2,y=(f-c)/2,S=(r-i)*6;n[S+0]=d,n[S+1]=p+(Math.abs(d)+p)*Ro,n[S+2]=m,n[S+3]=g+(Math.abs(m)+g)*Ro,n[S+4]=x,n[S+5]=y+(Math.abs(x)+y)*Ro}return n}shiftPrimitiveOffsets(e){let t=this._indirectBuffer;if(t){if(t.BYTES_PER_ELEMENT===2&&t.some(n=>n+e>=2**16)){let n=t.buffer.constructor;t=new Uint32Array(new n(4*t.length)),t.set(this._indirectBuffer),this._indirectBuffer=t}for(let n=0,i=t.length;n<i;n++)t[n]+=e}else{let n=this._roots;for(let i=0;i<n.length;i++){let r=n[i],o=new Uint32Array(r),a=new Uint16Array(r),l=r.byteLength/32;for(let c=0;c<l;c++){let u=8*c,h=2*u;lt(h,a)&&(o[u+6]+=e)}}}}traverse(e,t=0){Uu.setBVH(this,t),Uu.traverse(e),Uu.reset()}refit(){let e=this._roots;for(let t=0,n=e.length;t<n;t++){let i=e[t],r=new Uint32Array(i),o=new Uint16Array(i),a=new Float32Array(i),l=i.byteLength/32;for(let c=l-1;c>=0;c--){let u=c*8,h=u*2;if(lt(h,o)){let d=vt(u,r),m=Mt(h,o);this.writePrimitiveRangeBounds(d,m,Fo,0),a.set(Fo,u)}else{let d=mt(u),m=gt(u,r);for(let x=0;x<3;x++){let p=a[d+x],g=a[d+x+3],y=a[m+x],S=a[m+x+3];a[u+x]=p<y?p:y,a[u+x+3]=g>S?g:S}}}}}getBoundingBox(e){return e.makeEmpty(),this._roots.forEach(n=>{Tt(0,new Float32Array(n),Jg),e.union(Jg)}),e}shapecast(e){let{boundsTraverseOrder:t,intersectsBounds:n,intersectsRange:i,intersectsPrimitive:r,scratchPrimitive:o,iterate:a}=e;if(i&&r){let h=i;i=(f,d,m,x,p)=>h(f,d,m,x,p)?!0:a(f,d,this,r,m,x,o)}else i||(r?i=(h,f,d,m)=>a(h,f,this,r,d,m,o):i=(h,f,d)=>d);let l=!1,c=0,u=this._roots;for(let h=0,f=u.length;h<f;h++){let d=u[h];if(l=Yg(this,h,n,i,t,c),l)break;c+=d.byteLength/32}return l}bvhcast(e,t,n){let{intersectsRanges:i}=n;return Kg(this,e,t,i)}};function $g(){return typeof SharedArrayBuffer<"u"}function Ld(s){return s.index?s.index.count:s.attributes.position.count}function Hs(s){return Ld(s)/3}function Fb(s,e=ArrayBuffer){return s>65535?new Uint32Array(new e(4*s)):new Uint16Array(new e(2*s))}function jg(s,e){if(!s.index){let t=s.attributes.position.count,n=e.useSharedArrayBuffer?SharedArrayBuffer:ArrayBuffer,i=Fb(t,n);s.setIndex(new It(i,1));for(let r=0;r<t;r++)i[r]=r}}function Bb(s,e,t){let n=Ld(s)/t,i=e||s.drawRange,r=i.start/t,o=(i.start+i.count)/t,a=Math.max(0,r),l=Math.min(n,o)-a;return{offset:Math.floor(a),count:Math.floor(l)}}function Ob(s,e){return s.groups.map(t=>({offset:t.start/e,count:t.count/e}))}function Nd(s,e,t){let n=Bb(s,e,t),i=Ob(s,t);if(!i.length)return[n];let r=[],o=n.offset,a=n.offset+n.count,l=Ld(s)/t,c=[];for(let f of i){let{offset:d,count:m}=f,x=d,p=isFinite(m)?m:l-d,g=d+p;x<a&&g>o&&(c.push({pos:Math.max(o,x),isStart:!0}),c.push({pos:Math.min(a,g),isStart:!1}))}c.sort((f,d)=>f.pos!==d.pos?f.pos-d.pos:f.type==="end"?-1:1);let u=0,h=null;for(let f of c){let d=f.pos;u!==0&&d!==h&&r.push({offset:h,count:d-h}),u+=f.isStart?1:-1,h=d}return r}function zb(s,e){let t=s[s.length-1],n=t.offset+t.count>2**16,i=s.reduce((c,u)=>c+u.count,0),r=n?4:2,o=e?new SharedArrayBuffer(i*r):new ArrayBuffer(i*r),a=n?new Uint32Array(o):new Uint16Array(o),l=0;for(let c=0;c<s.length;c++){let{offset:u,count:h}=s[c];for(let f=0;f<h;f++)a[l+f]=u+f;l+=h}return a}var Bu=class extends Fu{get indirect(){return!!this._indirectBuffer}get primitiveStride(){return null}get primitiveBufferStride(){return this.indirect?1:this.primitiveStride}set primitiveBufferStride(e){}get primitiveBuffer(){return this.indirect?this._indirectBuffer:this.geometry.index.array}set primitiveBuffer(e){}constructor(e,t={}){if(e.isBufferGeometry){if(e.index&&e.index.isInterleavedBufferAttribute)throw new Error("BVH: InterleavedBufferAttribute is not supported for the index attribute.")}else throw new Error("BVH: Only BufferGeometries are supported.");if(t.useSharedArrayBuffer&&!$g())throw new Error("BVH: SharedArrayBuffer is not available.");super(),this.geometry=e,this.resolvePrimitiveIndex=t.indirect?n=>this._indirectBuffer[n]:n=>n,this.primitiveBuffer=null,this.primitiveBufferStride=null,this._indirectBuffer=null,t={...Ru,...t},t[tl]||this.init(t)}init(e){let{geometry:t,primitiveStride:n}=this;if(e.indirect){let i=Nd(t,e.range,n),r=zb(i,e.useSharedArrayBuffer);this._indirectBuffer=r}else jg(t,e);super.init(e),!t.boundingBox&&e.setBoundingBox&&(t.boundingBox=this.getBoundingBox(new pt))}getRootRanges(e){return this.indirect?[{offset:0,count:this._indirectBuffer.length}]:Nd(this.geometry,e,this.primitiveStride)}raycastObject3D(){throw new Error("BVH: raycastObject3D() not implemented")}};var ti=class{constructor(){this.min=1/0,this.max=-1/0}setFromPointsField(e,t){let n=1/0,i=-1/0;for(let r=0,o=e.length;r<o;r++){let l=e[r][t];n=l<n?l:n,i=l>i?l:i}this.min=n,this.max=i}setFromPoints(e,t){let n=1/0,i=-1/0;for(let r=0,o=t.length;r<o;r++){let a=t[r],l=e.dot(a);n=l<n?l:n,i=l>i?l:i}this.min=n,this.max=i}isSeparated(e){return this.min>e.max||e.min>this.max}};ti.prototype.setFromBox=(function(){let s=new N;return function(t,n){let i=n.min,r=n.max,o=1/0,a=-1/0;for(let l=0;l<=1;l++)for(let c=0;c<=1;c++)for(let u=0;u<=1;u++){s.x=i.x*l+r.x*(1-l),s.y=i.y*c+r.y*(1-c),s.z=i.z*u+r.z*(1-u);let h=t.dot(s);o=Math.min(h,o),a=Math.max(h,a)}this.min=o,this.max=a}})();var kb=(function(){let s=new N,e=new N,t=new N;return function(i,r,o){let a=i.start,l=s,c=r.start,u=e;t.subVectors(a,c),s.subVectors(i.end,i.start),e.subVectors(r.end,r.start);let h=t.dot(u),f=u.dot(l),d=u.dot(u),m=t.dot(l),p=l.dot(l)*d-f*f,g,y;p!==0?g=(h*f-m*d)/p:g=0,y=(h+g*f)/d,o.x=g,o.y=y}})(),sl=(function(){let s=new Ce,e=new N,t=new N;return function(i,r,o,a){kb(i,r,s);let l=s.x,c=s.y;if(l>=0&&l<=1&&c>=0&&c<=1){i.at(l,o),r.at(c,a);return}else if(l>=0&&l<=1){c<0?r.at(0,a):r.at(1,a),i.closestPointToPoint(a,!0,o);return}else if(c>=0&&c<=1){l<0?i.at(0,o):i.at(1,o),r.closestPointToPoint(o,!0,a);return}else{let u;l<0?u=i.start:u=i.end;let h;c<0?h=r.start:h=r.end;let f=e,d=t;if(i.closestPointToPoint(h,!0,e),r.closestPointToPoint(u,!0,t),f.distanceToSquared(h)<=d.distanceToSquared(u)){o.copy(f),a.copy(h);return}else{o.copy(u),a.copy(d);return}}}})(),Qg=(function(){let s=new N,e=new N,t=new Pn,n=new Dn;return function(r,o){let{radius:a,center:l}=r,{a:c,b:u,c:h}=o;if(n.start=c,n.end=u,n.closestPointToPoint(l,!0,s).distanceTo(l)<=a||(n.start=c,n.end=h,n.closestPointToPoint(l,!0,s).distanceTo(l)<=a)||(n.start=u,n.end=h,n.closestPointToPoint(l,!0,s).distanceTo(l)<=a))return!0;let x=o.getPlane(t);if(Math.abs(x.distanceToPoint(l))<=a){let g=x.projectPoint(l,e);if(o.containsPoint(g))return!0}return!1}})();var Vb=["x","y","z"],ps=1e-15,e0=ps*ps;function mi(s){return Math.abs(s)<ps}var vn=class extends jn{constructor(...e){super(...e),this.isExtendedTriangle=!0,this.satAxes=new Array(4).fill().map(()=>new N),this.satBounds=new Array(4).fill().map(()=>new ti),this.points=[this.a,this.b,this.c],this.plane=new Pn,this.isDegenerateIntoSegment=!1,this.isDegenerateIntoPoint=!1,this.degenerateSegment=new Dn,this.needsUpdate=!0}intersectsSphere(e){return Qg(e,this)}update(){let e=this.a,t=this.b,n=this.c,i=this.points,r=this.satAxes,o=this.satBounds,a=r[0],l=o[0];this.getNormal(a),l.setFromPoints(a,i);let c=r[1],u=o[1];c.subVectors(e,t),u.setFromPoints(c,i);let h=r[2],f=o[2];h.subVectors(t,n),f.setFromPoints(h,i);let d=r[3],m=o[3];d.subVectors(n,e),m.setFromPoints(d,i);let x=c.length(),p=h.length(),g=d.length();this.isDegenerateIntoPoint=!1,this.isDegenerateIntoSegment=!1,x<ps?p<ps||g<ps?this.isDegenerateIntoPoint=!0:(this.isDegenerateIntoSegment=!0,this.degenerateSegment.start.copy(e),this.degenerateSegment.end.copy(n)):p<ps?g<ps?this.isDegenerateIntoPoint=!0:(this.isDegenerateIntoSegment=!0,this.degenerateSegment.start.copy(t),this.degenerateSegment.end.copy(e)):g<ps&&(this.isDegenerateIntoSegment=!0,this.degenerateSegment.start.copy(n),this.degenerateSegment.end.copy(t)),this.plane.setFromNormalAndCoplanarPoint(a,e),this.needsUpdate=!1}};vn.prototype.closestPointToSegment=(function(){let s=new N,e=new N,t=new Dn;return function(i,r=null,o=null){this.needsUpdate&&this.update();let{start:a,end:l}=i,c=this.points,u,h=1/0,f=this.plane.distanceToPoint(a),d=this.plane.distanceToPoint(l);if(f*d<0&&this.plane.intersectLine(i,s)!==null&&this.containsPoint(s))return r&&r.copy(s),o&&o.copy(s),0;for(let m=0;m<3;m++){let x=(m+1)%3;t.start.copy(c[m]),t.end.copy(c[x]),sl(t,i,s,e),u=s.distanceToSquared(e),u<h&&(h=u,r&&r.copy(s),o&&o.copy(e))}return this.closestPointToPoint(a,s),u=a.distanceToSquared(s),u<h&&(h=u,r&&r.copy(s),o&&o.copy(a)),this.closestPointToPoint(l,s),u=l.distanceToSquared(s),u<h&&(h=u,r&&r.copy(s),o&&o.copy(l)),Math.sqrt(h)}})();vn.prototype.intersectsTriangle=(function(){let s=new vn,e=new ti,t=new ti,n=new N,i=new N,r=new N,o=new N,a=new Dn,l=new Dn,c=new N,u=new Ce,h=new Ce;function f(S,_,w,b){let v=n;!S.isDegenerateIntoPoint&&!S.isDegenerateIntoSegment?v.copy(S.plane.normal):v.copy(_.plane.normal);let M=S.satBounds,A=S.satAxes;for(let P=1;P<4;P++){let I=M[P],D=A[P];if(e.setFromPoints(D,_.points),I.isSeparated(e)||(o.copy(v).cross(D),e.setFromPoints(o,S.points),t.setFromPoints(o,_.points),e.isSeparated(t)))return!1}let T=_.satBounds,C=_.satAxes;for(let P=1;P<4;P++){let I=T[P],D=C[P];if(e.setFromPoints(D,S.points),I.isSeparated(e)||(o.crossVectors(v,D),e.setFromPoints(o,S.points),t.setFromPoints(o,_.points),e.isSeparated(t)))return!1}return w&&(b||console.warn("ExtendedTriangle.intersectsTriangle: Triangles are coplanar which does not support an output edge. Setting edge to 0, 0, 0."),w.start.set(0,0,0),w.end.set(0,0,0)),!0}function d(S,_,w,b,v,M,A,T,C,P,I){let D=A/(A-T);P.x=b+(v-b)*D,I.start.subVectors(_,S).multiplyScalar(D).add(S),D=A/(A-C),P.y=b+(M-b)*D,I.end.subVectors(w,S).multiplyScalar(D).add(S)}function m(S,_,w,b,v,M,A,T,C,P,I){if(v>0)d(S.c,S.a,S.b,b,_,w,C,A,T,P,I);else if(M>0)d(S.b,S.a,S.c,w,_,b,T,A,C,P,I);else if(T*C>0||A!=0)d(S.a,S.b,S.c,_,w,b,A,T,C,P,I);else if(T!=0)d(S.b,S.a,S.c,w,_,b,T,A,C,P,I);else if(C!=0)d(S.c,S.a,S.b,b,_,w,C,A,T,P,I);else return!0;return!1}function x(S,_,w,b){let v=_.degenerateSegment,M=S.plane.distanceToPoint(v.start),A=S.plane.distanceToPoint(v.end);return mi(M)?mi(A)?f(S,_,w,b):(w&&(w.start.copy(v.start),w.end.copy(v.start)),S.containsPoint(v.start)):mi(A)?(w&&(w.start.copy(v.end),w.end.copy(v.end)),S.containsPoint(v.end)):S.plane.intersectLine(v,n)!=null?(w&&(w.start.copy(n),w.end.copy(n)),S.containsPoint(n)):!1}function p(S,_,w){let b=_.a;return mi(S.plane.distanceToPoint(b))&&S.containsPoint(b)?(w&&(w.start.copy(b),w.end.copy(b)),!0):!1}function g(S,_,w){let b=S.degenerateSegment,v=_.a;return b.closestPointToPoint(v,!0,n),v.distanceToSquared(n)<e0?(w&&(w.start.copy(v),w.end.copy(v)),!0):!1}function y(S,_,w,b){if(S.isDegenerateIntoSegment)if(_.isDegenerateIntoSegment){let v=S.degenerateSegment,M=_.degenerateSegment,A=i,T=r;v.delta(A),M.delta(T);let C=n.subVectors(M.start,v.start),P=A.x*T.y-A.y*T.x;if(mi(P))return!1;let I=(C.x*T.y-C.y*T.x)/P,D=-(A.x*C.y-A.y*C.x)/P;if(I<0||I>1||D<0||D>1)return!1;let B=v.start.z+A.z*I,k=M.start.z+T.z*D;return mi(B-k)?(w&&(w.start.copy(v.start).addScaledVector(A,I),w.end.copy(v.start).addScaledVector(A,I)),!0):!1}else return _.isDegenerateIntoPoint?g(S,_,w):x(_,S,w,b);else{if(S.isDegenerateIntoPoint)return _.isDegenerateIntoPoint?_.a.distanceToSquared(S.a)<e0?(w&&(w.start.copy(S.a),w.end.copy(S.a)),!0):!1:_.isDegenerateIntoSegment?g(_,S,w):p(_,S,w);if(_.isDegenerateIntoPoint)return p(S,_,w);if(_.isDegenerateIntoSegment)return x(S,_,w,b)}}return function(_,w=null,b=!1){this.needsUpdate&&this.update(),_.isExtendedTriangle?_.needsUpdate&&_.update():(s.copy(_),s.update(),_=s);let v=y(this,_,w,b);if(v!==void 0)return v;let M=this.plane,A=_.plane,T=A.distanceToPoint(this.a),C=A.distanceToPoint(this.b),P=A.distanceToPoint(this.c);mi(T)&&(T=0),mi(C)&&(C=0),mi(P)&&(P=0);let I=T*C,D=T*P;if(I>0&&D>0)return!1;let B=M.distanceToPoint(_.a),k=M.distanceToPoint(_.b),V=M.distanceToPoint(_.c);mi(B)&&(B=0),mi(k)&&(k=0),mi(V)&&(V=0);let Z=B*k,U=B*V;if(Z>0&&U>0)return!1;i.copy(M.normal),r.copy(A.normal);let G=i.cross(r),H=0,J=Math.abs(G.x),oe=Math.abs(G.y);oe>J&&(J=oe,H=1),Math.abs(G.z)>J&&(H=2);let ae=Vb[H],ge=this.a[ae],we=this.b[ae],ce=this.c[ae],Ve=_.a[ae],Vt=_.b[ae],Ue=_.c[ae];if(m(this,ge,we,ce,I,D,T,C,P,u,a))return f(this,_,w,b);if(m(_,Ve,Vt,Ue,Z,U,B,k,V,h,l))return f(this,_,w,b);if(u.y<u.x){let ct=u.y;u.y=u.x,u.x=ct,c.copy(a.start),a.start.copy(a.end),a.end.copy(c)}if(h.y<h.x){let ct=h.y;h.y=h.x,h.x=ct,c.copy(l.start),l.start.copy(l.end),l.end.copy(c)}return u.y<h.x||h.y<u.x?!1:(w&&(h.x>u.x?w.start.copy(l.start):w.start.copy(a.start),h.y<u.y?w.end.copy(l.end):w.end.copy(a.end)),!0)}})();vn.prototype.distanceToPoint=(function(){let s=new N;return function(t){return this.closestPointToPoint(t,s),t.distanceTo(s)}})();vn.prototype.distanceToTriangle=(function(){let s=new N,e=new N,t=["a","b","c"],n=new Dn,i=new Dn;return function(o,a=null,l=null){let c=a||l?n:null;if(this.intersectsTriangle(o,c,!0))return(a||l)&&(a&&c.getCenter(a),l&&c.getCenter(l)),0;let u=1/0;for(let h=0;h<3;h++){let f,d=t[h],m=o[d];this.closestPointToPoint(m,s),f=m.distanceToSquared(s),f<u&&(u=f,a&&a.copy(s),l&&l.copy(m));let x=this[d];o.closestPointToPoint(x,s),f=x.distanceToSquared(s),f<u&&(u=f,a&&a.copy(x),l&&l.copy(s))}for(let h=0;h<3;h++){let f=t[h],d=t[(h+1)%3];n.set(this[f],this[d]);for(let m=0;m<3;m++){let x=t[m],p=t[(m+1)%3];i.set(o[x],o[p]),sl(n,i,s,e);let g=s.distanceToSquared(e);g<u&&(u=g,a&&a.copy(s),l&&l.copy(e))}}return Math.sqrt(u)}})();var qt=class{constructor(e,t,n){this.isOrientedBox=!0,this.min=new N,this.max=new N,this.matrix=new Me,this.invMatrix=new Me,this.points=new Array(8).fill().map(()=>new N),this.satAxes=new Array(3).fill().map(()=>new N),this.satBounds=new Array(3).fill().map(()=>new ti),this.alignedSatBounds=new Array(3).fill().map(()=>new ti),this.needsUpdate=!1,e&&this.min.copy(e),t&&this.max.copy(t),n&&this.matrix.copy(n)}set(e,t,n){this.min.copy(e),this.max.copy(t),this.matrix.copy(n),this.needsUpdate=!0}copy(e){this.min.copy(e.min),this.max.copy(e.max),this.matrix.copy(e.matrix),this.needsUpdate=!0}};qt.prototype.update=(function(){return function(){let e=this.matrix,t=this.min,n=this.max,i=this.points;for(let c=0;c<=1;c++)for(let u=0;u<=1;u++)for(let h=0;h<=1;h++){let f=1*c|2*u|4*h,d=i[f];d.x=c?n.x:t.x,d.y=u?n.y:t.y,d.z=h?n.z:t.z,d.applyMatrix4(e)}let r=this.satBounds,o=this.satAxes,a=i[0];for(let c=0;c<3;c++){let u=o[c],h=r[c],f=1<<c,d=i[f];u.subVectors(a,d),h.setFromPoints(u,i)}let l=this.alignedSatBounds;l[0].setFromPointsField(i,"x"),l[1].setFromPointsField(i,"y"),l[2].setFromPointsField(i,"z"),this.invMatrix.copy(this.matrix).invert(),this.needsUpdate=!1}})();qt.prototype.intersectsBox=(function(){let s=new ti;return function(t){this.needsUpdate&&this.update();let n=t.min,i=t.max,r=this.satBounds,o=this.satAxes,a=this.alignedSatBounds;if(s.min=n.x,s.max=i.x,a[0].isSeparated(s)||(s.min=n.y,s.max=i.y,a[1].isSeparated(s))||(s.min=n.z,s.max=i.z,a[2].isSeparated(s)))return!1;for(let l=0;l<3;l++){let c=o[l],u=r[l];if(s.setFromBox(c,t),u.isSeparated(s))return!1}return!0}})();qt.prototype.intersectsTriangle=(function(){let s=new vn,e=new Array(3),t=new ti,n=new ti,i=new N;return function(o){this.needsUpdate&&this.update(),o.isExtendedTriangle?o.needsUpdate&&o.update():(s.copy(o),s.update(),o=s);let a=this.satBounds,l=this.satAxes;e[0]=o.a,e[1]=o.b,e[2]=o.c;for(let f=0;f<3;f++){let d=a[f],m=l[f];if(t.setFromPoints(m,e),d.isSeparated(t))return!1}let c=o.satBounds,u=o.satAxes,h=this.points;for(let f=0;f<3;f++){let d=c[f],m=u[f];if(t.setFromPoints(m,h),d.isSeparated(t))return!1}for(let f=0;f<3;f++){let d=l[f];for(let m=0;m<4;m++){let x=u[m];if(i.crossVectors(d,x),t.setFromPoints(i,e),n.setFromPoints(i,h),t.isSeparated(n))return!1}}return!0}})();qt.prototype.closestPointToPoint=(function(){return function(e,t){return this.needsUpdate&&this.update(),t.copy(e).applyMatrix4(this.invMatrix).clamp(this.min,this.max).applyMatrix4(this.matrix),t}})();qt.prototype.distanceToPoint=(function(){let s=new N;return function(t){return this.closestPointToPoint(t,s),t.distanceTo(s)}})();qt.prototype.distanceToBox=(function(){let s=["x","y","z"],e=new Array(12).fill().map(()=>new Dn),t=new Array(12).fill().map(()=>new Dn),n=new N,i=new N;return function(o,a=0,l=null,c=null){if(this.needsUpdate&&this.update(),this.intersectsBox(o))return(l||c)&&(o.getCenter(i),this.closestPointToPoint(i,n),o.clampPoint(n,i),l&&l.copy(n),c&&c.copy(i)),0;let u=a*a,h=o.min,f=o.max,d=this.points,m=1/0;for(let p=0;p<8;p++){let g=d[p];i.copy(g).clamp(h,f);let y=g.distanceToSquared(i);if(y<m&&(m=y,l&&l.copy(g),c&&c.copy(i),y<u))return Math.sqrt(y)}let x=0;for(let p=0;p<3;p++)for(let g=0;g<=1;g++)for(let y=0;y<=1;y++){let S=(p+1)%3,_=(p+2)%3,w=g<<S|y<<_,b=1<<p|g<<S|y<<_,v=d[w],M=d[b];e[x].set(v,M);let T=s[p],C=s[S],P=s[_],I=t[x],D=I.start,B=I.end;D[T]=h[T],D[C]=g?h[C]:f[C],D[P]=y?h[P]:f[P],B[T]=f[T],B[C]=g?h[C]:f[C],B[P]=y?h[P]:f[P],x++}for(let p=0;p<=1;p++)for(let g=0;g<=1;g++)for(let y=0;y<=1;y++){i.x=p?f.x:h.x,i.y=g?f.y:h.y,i.z=y?f.z:h.z,this.closestPointToPoint(i,n);let S=i.distanceToSquared(n);if(S<m&&(m=S,l&&l.copy(n),c&&c.copy(i),S<u))return Math.sqrt(S)}for(let p=0;p<12;p++){let g=e[p];for(let y=0;y<12;y++){let S=t[y];sl(g,S,n,i);let _=n.distanceToSquared(i);if(_<m&&(m=_,l&&l.copy(n),c&&c.copy(i),_<u))return Math.sqrt(_)}}return Math.sqrt(m)}})();var Dd=class extends zs{constructor(){super(()=>new vn)}},On=new Dd;var rl=new N,Ud=new N;function t0(s,e,t={},n=0,i=1/0){let r=n*n,o=i*i,a=1/0,l=null;if(s.shapecast({boundsTraverseOrder:u=>(rl.copy(e).clamp(u.min,u.max),rl.distanceToSquared(e)),intersectsBounds:(u,h,f)=>f<a&&f<o,intersectsTriangle:(u,h)=>{u.closestPointToPoint(e,rl);let f=e.distanceToSquared(rl);return f<a&&(Ud.copy(rl),a=f,l=h),f<r}}),a===1/0)return null;let c=Math.sqrt(a);return t.point?t.point.copy(Ud):t.point=Ud.clone(),t.distance=c,t.faceIndex=l,t}var Ou=parseInt("188")>=169,Hb=parseInt("188")<=161,_r=new N,Sr=new N,Mr=new N,zu=new Ce,ku=new Ce,Vu=new Ce,n0=new N,i0=new N,s0=new N,ol=new N;function Gb(s,e,t,n,i,r,o,a){let l;if(r===ln?l=s.intersectTriangle(n,t,e,!0,i):l=s.intersectTriangle(e,t,n,r!==at,i),l===null)return null;let c=s.origin.distanceTo(i);return c<o||c>a?null:{distance:c,point:i.clone()}}function r0(s,e,t,n,i,r,o,a,l,c,u){_r.fromBufferAttribute(e,r),Sr.fromBufferAttribute(e,o),Mr.fromBufferAttribute(e,a);let h=Gb(s,_r,Sr,Mr,ol,l,c,u);if(h){if(n){zu.fromBufferAttribute(n,r),ku.fromBufferAttribute(n,o),Vu.fromBufferAttribute(n,a),h.uv=new Ce;let d=jn.getInterpolation(ol,_r,Sr,Mr,zu,ku,Vu,h.uv);Ou||(h.uv=d)}if(i){zu.fromBufferAttribute(i,r),ku.fromBufferAttribute(i,o),Vu.fromBufferAttribute(i,a),h.uv1=new Ce;let d=jn.getInterpolation(ol,_r,Sr,Mr,zu,ku,Vu,h.uv1);Ou||(h.uv1=d),Hb&&(h.uv2=h.uv1)}if(t){n0.fromBufferAttribute(t,r),i0.fromBufferAttribute(t,o),s0.fromBufferAttribute(t,a),h.normal=new N;let d=jn.getInterpolation(ol,_r,Sr,Mr,n0,i0,s0,h.normal);h.normal.dot(s.direction)>0&&h.normal.multiplyScalar(-1),Ou||(h.normal=d)}let f={a:r,b:o,c:a,normal:new N,materialIndex:0};if(jn.getNormal(_r,Sr,Mr,f.normal),h.face=f,h.faceIndex=r,Ou){let d=new N;jn.getBarycoord(ol,_r,Sr,Mr,d),h.barycoord=d}}return h}function o0(s){return s&&s.isMaterial?s.side:s}function Bo(s,e,t,n,i,r,o){let a=n*3,l=a+0,c=a+1,u=a+2,{index:h,groups:f}=s;s.index&&(l=h.getX(l),c=h.getX(c),u=h.getX(u));let{position:d,normal:m,uv:x,uv1:p}=s.attributes;if(Array.isArray(e)){let g=n*3;for(let y=0,S=f.length;y<S;y++){let{start:_,count:w,materialIndex:b}=f[y];if(g>=_&&g<_+w){let v=o0(e[b]),M=r0(t,d,m,x,p,l,c,u,v,r,o);if(M)if(M.faceIndex=n,M.face.materialIndex=b,i)i.push(M);else return M}}}else{let g=o0(e),y=r0(t,d,m,x,p,l,c,u,g,r,o);if(y)if(y.faceIndex=n,y.face.materialIndex=0,i)i.push(y);else return y}return null}function Lt(s,e,t,n){let i=s.a,r=s.b,o=s.c,a=e,l=e+1,c=e+2;t&&(a=t.getX(a),l=t.getX(l),c=t.getX(c)),i.x=n.getX(a),i.y=n.getY(a),i.z=n.getZ(a),r.x=n.getX(l),r.y=n.getY(l),r.z=n.getZ(l),o.x=n.getX(c),o.y=n.getY(c),o.z=n.getZ(c)}function a0(s,e,t,n,i,r,o,a){let{geometry:l,_indirectBuffer:c}=s;for(let u=n,h=n+i;u<h;u++)Bo(l,e,t,u,r,o,a)}function l0(s,e,t,n,i,r,o){let{geometry:a,_indirectBuffer:l}=s,c=1/0,u=null;for(let h=n,f=n+i;h<f;h++){let d;d=Bo(a,e,t,h,null,r,o),d&&d.distance<c&&(u=d,c=d.distance)}return u}function c0(s,e,t,n,i,r,o){let{geometry:a}=t,{index:l}=a,c=a.attributes.position;for(let u=s,h=e+s;u<h;u++){let f;if(f=u,Lt(o,f*3,l,c),o.needsUpdate=!0,n(o,f,i,r))return!0}return!1}function u0(s,e=null){e&&Array.isArray(e)&&(e=new Set(e));let t=s.geometry,n=t.index?t.index.array:null,i=t.attributes.position,r,o,a,l,c=0,u=s._roots;for(let f=0,d=u.length;f<d;f++)r=u[f],o=new Uint32Array(r),a=new Uint16Array(r),l=new Float32Array(r),h(0,c),c+=r.byteLength;function h(f,d,m=!1){let x=f*2;if(lt(x,a)){let p=vt(f,o),g=Mt(x,a),y=1/0,S=1/0,_=1/0,w=-1/0,b=-1/0,v=-1/0;for(let M=3*p,A=3*(p+g);M<A;M++){let T=n[M],C=i.getX(T),P=i.getY(T),I=i.getZ(T);C<y&&(y=C),C>w&&(w=C),P<S&&(S=P),P>b&&(b=P),I<_&&(_=I),I>v&&(v=I)}return l[f+0]!==y||l[f+1]!==S||l[f+2]!==_||l[f+3]!==w||l[f+4]!==b||l[f+5]!==v?(l[f+0]=y,l[f+1]=S,l[f+2]=_,l[f+3]=w,l[f+4]=b,l[f+5]=v,!0):!1}else{let p=mt(f),g=gt(f,o),y=m,S=!1,_=!1;if(e){if(!y){let T=p/8+d/32,C=g/8+d/32;S=e.has(T),_=e.has(C),y=!S&&!_}}else S=!0,_=!0;let w=y||S,b=y||_,v=!1;w&&(v=h(p,d,y));let M=!1;b&&(M=h(g,d,y));let A=v||M;if(A)for(let T=0;T<3;T++){let C=p+T,P=g+T,I=l[C],D=l[C+3],B=l[P],k=l[P+3];l[f+T]=I<B?I:B,l[f+T+3]=D>k?D:k}return A}}}function An(s,e,t,n,i){let r,o,a,l,c,u,h=1/t.direction.x,f=1/t.direction.y,d=1/t.direction.z,m=t.origin.x,x=t.origin.y,p=t.origin.z,g=e[s],y=e[s+3],S=e[s+1],_=e[s+3+1],w=e[s+2],b=e[s+3+2];return h>=0?(r=(g-m)*h,o=(y-m)*h):(r=(y-m)*h,o=(g-m)*h),f>=0?(a=(S-x)*f,l=(_-x)*f):(a=(_-x)*f,l=(S-x)*f),r>l||a>o||((a>r||isNaN(r))&&(r=a),(l<o||isNaN(o))&&(o=l),d>=0?(c=(w-p)*d,u=(b-p)*d):(c=(b-p)*d,u=(w-p)*d),r>u||c>o)?!1:((c>r||r!==r)&&(r=c),(u<o||o!==o)&&(o=u),r<=i&&o>=n)}function h0(s,e,t,n,i,r,o,a){let{geometry:l,_indirectBuffer:c}=s;for(let u=n,h=n+i;u<h;u++){let f=c?c[u]:u;Bo(l,e,t,f,r,o,a)}}function f0(s,e,t,n,i,r,o){let{geometry:a,_indirectBuffer:l}=s,c=1/0,u=null;for(let h=n,f=n+i;h<f;h++){let d;d=Bo(a,e,t,l?l[h]:h,null,r,o),d&&d.distance<c&&(u=d,c=d.distance)}return u}function d0(s,e,t,n,i,r,o){let{geometry:a}=t,{index:l}=a,c=a.attributes.position;for(let u=s,h=e+s;u<h;u++){let f;if(f=t.resolveTriangleIndex(u),Lt(o,f*3,l,c),o.needsUpdate=!0,n(o,f,i,r))return!0}return!1}function p0(s,e,t,n,i,r,o){it.setBuffer(s._roots[e]),An(0,it.float32Array,n,r,o)&&Fd(0,s,t,n,i,r,o),it.clearBuffer()}function Fd(s,e,t,n,i,r,o){let{float32Array:a,uint16Array:l,uint32Array:c}=it,u=s*2;if(lt(u,l)){let f=vt(s,c),d=Mt(u,l);a0(e,t,n,f,d,i,r,o)}else{let f=mt(s);An(f,a,n,r,o)&&Fd(f,e,t,n,i,r,o);let d=gt(s,c);An(d,a,n,r,o)&&Fd(d,e,t,n,i,r,o)}}var Wb=["x","y","z"];function m0(s,e,t,n,i,r){it.setBuffer(s._roots[e]);let o=null;return An(0,it.float32Array,n,i,r)&&(o=Bd(0,s,t,n,i,r)),it.clearBuffer(),o}function Bd(s,e,t,n,i,r){let{float32Array:o,uint16Array:a,uint32Array:l}=it,c=s*2;if(lt(c,a)){let h=vt(s,l),f=Mt(c,a);return l0(e,t,n,h,f,i,r)}else{let h=Co(s,l),f=Wb[h],m=n.direction[f]>=0,x,p;m?(x=mt(s),p=gt(s,l)):(x=gt(s,l),p=mt(s));let y=An(x,o,n,i,r)?Bd(x,e,t,n,i,r):null;if(y){let w=y.point[f];if(m?w<=o[p+h]:w>=o[p+h+3])return y}let _=An(p,o,n,i,r)?Bd(p,e,t,n,i,r):null;return y&&_?y.distance<=_.distance?y:_:y||_||null}}var Hu=new pt,Oo=new vn,zo=new vn,al=new Me,g0=new qt,Gu=new qt;function x0(s,e,t,n){it.setBuffer(s._roots[e]);let i=Od(0,s,t,n);return it.clearBuffer(),i}function Od(s,e,t,n,i=null){let{float32Array:r,uint16Array:o,uint32Array:a}=it,l=s*2;if(i===null&&(t.boundingBox||t.computeBoundingBox(),g0.set(t.boundingBox.min,t.boundingBox.max,n),i=g0),lt(l,o)){let u=e.geometry,h=u.index,f=u.attributes.position,d=t.index,m=t.attributes.position,x=vt(s,a),p=Mt(l,o);if(al.copy(n).invert(),t.boundsTree)return Tt(s,r,Gu),Gu.matrix.copy(al),Gu.needsUpdate=!0,t.boundsTree.shapecast({intersectsBounds:y=>Gu.intersectsBox(y),intersectsTriangle:y=>{y.a.applyMatrix4(n),y.b.applyMatrix4(n),y.c.applyMatrix4(n),y.needsUpdate=!0;for(let S=x*3,_=(p+x)*3;S<_;S+=3)if(Lt(zo,S,h,f),zo.needsUpdate=!0,y.intersectsTriangle(zo))return!0;return!1}});{let g=Hs(t);for(let y=x*3,S=(p+x)*3;y<S;y+=3){Lt(Oo,y,h,f),Oo.a.applyMatrix4(al),Oo.b.applyMatrix4(al),Oo.c.applyMatrix4(al),Oo.needsUpdate=!0;for(let _=0,w=g*3;_<w;_+=3)if(Lt(zo,_,d,m),zo.needsUpdate=!0,Oo.intersectsTriangle(zo))return!0}}}else{let u=mt(s),h=gt(s,a);return Tt(u,r,Hu),!!(i.intersectsBox(Hu)&&Od(u,e,t,n,i)||(Tt(h,r,Hu),i.intersectsBox(Hu)&&Od(h,e,t,n,i)))}}var Wu=new Me,zd=new qt,ll=new qt,Xb=new N,qb=new N,Yb=new N,Kb=new N;function v0(s,e,t,n={},i={},r=0,o=1/0){e.boundingBox||e.computeBoundingBox(),zd.set(e.boundingBox.min,e.boundingBox.max,t),zd.needsUpdate=!0;let a=s.geometry,l=a.attributes.position,c=a.index,u=e.attributes.position,h=e.index,f=On.getPrimitive(),d=On.getPrimitive(),m=Xb,x=qb,p=null,g=null;i&&(p=Yb,g=Kb);let y=1/0,S=null,_=null;return Wu.copy(t).invert(),ll.matrix.copy(Wu),s.shapecast({boundsTraverseOrder:w=>zd.distanceToBox(w),intersectsBounds:(w,b,v)=>v<y&&v<o?(b&&(ll.min.copy(w.min),ll.max.copy(w.max),ll.needsUpdate=!0),!0):!1,intersectsRange:(w,b)=>{if(e.boundsTree)return e.boundsTree.shapecast({boundsTraverseOrder:M=>ll.distanceToBox(M),intersectsBounds:(M,A,T)=>T<y&&T<o,intersectsRange:(M,A)=>{for(let T=M,C=M+A;T<C;T++){Lt(d,3*T,h,u),d.a.applyMatrix4(t),d.b.applyMatrix4(t),d.c.applyMatrix4(t),d.needsUpdate=!0;for(let P=w,I=w+b;P<I;P++){Lt(f,3*P,c,l),f.needsUpdate=!0;let D=f.distanceToTriangle(d,m,p);if(D<y&&(x.copy(m),g&&g.copy(p),y=D,S=P,_=T),D<r)return!0}}}});{let v=Hs(e);for(let M=0,A=v;M<A;M++){Lt(d,3*M,h,u),d.a.applyMatrix4(t),d.b.applyMatrix4(t),d.c.applyMatrix4(t),d.needsUpdate=!0;for(let T=w,C=w+b;T<C;T++){Lt(f,3*T,c,l),f.needsUpdate=!0;let P=f.distanceToTriangle(d,m,p);if(P<y&&(x.copy(m),g&&g.copy(p),y=P,S=T,_=M),P<r)return!0}}}}}),On.releasePrimitive(f),On.releasePrimitive(d),y===1/0?null:(n.point?n.point.copy(x):n.point=x.clone(),n.distance=y,n.faceIndex=S,i&&(i.point?i.point.copy(g):i.point=g.clone(),i.point.applyMatrix4(Wu),x.applyMatrix4(Wu),i.distance=x.sub(i.point).length(),i.faceIndex=_),n)}function y0(s,e=null){e&&Array.isArray(e)&&(e=new Set(e));let t=s.geometry,n=t.index?t.index.array:null,i=t.attributes.position,r,o,a,l,c=0,u=s._roots;for(let f=0,d=u.length;f<d;f++)r=u[f],o=new Uint32Array(r),a=new Uint16Array(r),l=new Float32Array(r),h(0,c),c+=r.byteLength;function h(f,d,m=!1){let x=f*2;if(lt(x,a)){let p=vt(f,o),g=Mt(x,a),y=1/0,S=1/0,_=1/0,w=-1/0,b=-1/0,v=-1/0;for(let M=p,A=p+g;M<A;M++){let T=3*s.resolveTriangleIndex(M);for(let C=0;C<3;C++){let P=T+C;P=n?n[P]:P;let I=i.getX(P),D=i.getY(P),B=i.getZ(P);I<y&&(y=I),I>w&&(w=I),D<S&&(S=D),D>b&&(b=D),B<_&&(_=B),B>v&&(v=B)}}return l[f+0]!==y||l[f+1]!==S||l[f+2]!==_||l[f+3]!==w||l[f+4]!==b||l[f+5]!==v?(l[f+0]=y,l[f+1]=S,l[f+2]=_,l[f+3]=w,l[f+4]=b,l[f+5]=v,!0):!1}else{let p=mt(f),g=gt(f,o),y=m,S=!1,_=!1;if(e){if(!y){let T=p/8+d/32,C=g/8+d/32;S=e.has(T),_=e.has(C),y=!S&&!_}}else S=!0,_=!0;let w=y||S,b=y||_,v=!1;w&&(v=h(p,d,y));let M=!1;b&&(M=h(g,d,y));let A=v||M;if(A)for(let T=0;T<3;T++){let C=p+T,P=g+T,I=l[C],D=l[C+3],B=l[P],k=l[P+3];l[f+T]=I<B?I:B,l[f+T+3]=D>k?D:k}return A}}}function _0(s,e,t,n,i,r,o){it.setBuffer(s._roots[e]),An(0,it.float32Array,n,r,o)&&kd(0,s,t,n,i,r,o),it.clearBuffer()}function kd(s,e,t,n,i,r,o){let{float32Array:a,uint16Array:l,uint32Array:c}=it,u=s*2;if(lt(u,l)){let f=vt(s,c),d=Mt(u,l);h0(e,t,n,f,d,i,r,o)}else{let f=mt(s);An(f,a,n,r,o)&&kd(f,e,t,n,i,r,o);let d=gt(s,c);An(d,a,n,r,o)&&kd(d,e,t,n,i,r,o)}}var Zb=["x","y","z"];function S0(s,e,t,n,i,r){it.setBuffer(s._roots[e]);let o=null;return An(0,it.float32Array,n,i,r)&&(o=Vd(0,s,t,n,i,r)),it.clearBuffer(),o}function Vd(s,e,t,n,i,r){let{float32Array:o,uint16Array:a,uint32Array:l}=it,c=s*2;if(lt(c,a)){let h=vt(s,l),f=Mt(c,a);return f0(e,t,n,h,f,i,r)}else{let h=Co(s,l),f=Zb[h],m=n.direction[f]>=0,x,p;m?(x=mt(s),p=gt(s,l)):(x=gt(s,l),p=mt(s));let y=An(x,o,n,i,r)?Vd(x,e,t,n,i,r):null;if(y){let w=y.point[f];if(m?w<=o[p+h]:w>=o[p+h+3])return y}let _=An(p,o,n,i,r)?Vd(p,e,t,n,i,r):null;return y&&_?y.distance<=_.distance?y:_:y||_||null}}var Xu=new pt,ko=new vn,Vo=new vn,cl=new Me,M0=new qt,qu=new qt;function b0(s,e,t,n){it.setBuffer(s._roots[e]);let i=Hd(0,s,t,n);return it.clearBuffer(),i}function Hd(s,e,t,n,i=null){let{float32Array:r,uint16Array:o,uint32Array:a}=it,l=s*2;if(i===null&&(t.boundingBox||t.computeBoundingBox(),M0.set(t.boundingBox.min,t.boundingBox.max,n),i=M0),lt(l,o)){let u=e.geometry,h=u.index,f=u.attributes.position,d=t.index,m=t.attributes.position,x=vt(s,a),p=Mt(l,o);if(cl.copy(n).invert(),t.boundsTree)return Tt(s,r,qu),qu.matrix.copy(cl),qu.needsUpdate=!0,t.boundsTree.shapecast({intersectsBounds:y=>qu.intersectsBox(y),intersectsTriangle:y=>{y.a.applyMatrix4(n),y.b.applyMatrix4(n),y.c.applyMatrix4(n),y.needsUpdate=!0;for(let S=x,_=p+x;S<_;S++)if(Lt(Vo,3*e.resolveTriangleIndex(S),h,f),Vo.needsUpdate=!0,y.intersectsTriangle(Vo))return!0;return!1}});{let g=Hs(t);for(let y=x,S=p+x;y<S;y++){let _=e.resolveTriangleIndex(y);Lt(ko,3*_,h,f),ko.a.applyMatrix4(cl),ko.b.applyMatrix4(cl),ko.c.applyMatrix4(cl),ko.needsUpdate=!0;for(let w=0,b=g*3;w<b;w+=3)if(Lt(Vo,w,d,m),Vo.needsUpdate=!0,ko.intersectsTriangle(Vo))return!0}}}else{let u=mt(s),h=gt(s,a);return Tt(u,r,Xu),!!(i.intersectsBox(Xu)&&Hd(u,e,t,n,i)||(Tt(h,r,Xu),i.intersectsBox(Xu)&&Hd(h,e,t,n,i)))}}var Yu=new Me,Gd=new qt,ul=new qt,Jb=new N,$b=new N,jb=new N,Qb=new N;function w0(s,e,t,n={},i={},r=0,o=1/0){e.boundingBox||e.computeBoundingBox(),Gd.set(e.boundingBox.min,e.boundingBox.max,t),Gd.needsUpdate=!0;let a=s.geometry,l=a.attributes.position,c=a.index,u=e.attributes.position,h=e.index,f=On.getPrimitive(),d=On.getPrimitive(),m=Jb,x=$b,p=null,g=null;i&&(p=jb,g=Qb);let y=1/0,S=null,_=null;return Yu.copy(t).invert(),ul.matrix.copy(Yu),s.shapecast({boundsTraverseOrder:w=>Gd.distanceToBox(w),intersectsBounds:(w,b,v)=>v<y&&v<o?(b&&(ul.min.copy(w.min),ul.max.copy(w.max),ul.needsUpdate=!0),!0):!1,intersectsRange:(w,b)=>{if(e.boundsTree){let v=e.boundsTree;return v.shapecast({boundsTraverseOrder:M=>ul.distanceToBox(M),intersectsBounds:(M,A,T)=>T<y&&T<o,intersectsRange:(M,A)=>{for(let T=M,C=M+A;T<C;T++){let P=v.resolveTriangleIndex(T);Lt(d,3*P,h,u),d.a.applyMatrix4(t),d.b.applyMatrix4(t),d.c.applyMatrix4(t),d.needsUpdate=!0;for(let I=w,D=w+b;I<D;I++){let B=s.resolveTriangleIndex(I);Lt(f,3*B,c,l),f.needsUpdate=!0;let k=f.distanceToTriangle(d,m,p);if(k<y&&(x.copy(m),g&&g.copy(p),y=k,S=I,_=T),k<r)return!0}}}})}else{let v=Hs(e);for(let M=0,A=v;M<A;M++){Lt(d,3*M,h,u),d.a.applyMatrix4(t),d.b.applyMatrix4(t),d.c.applyMatrix4(t),d.needsUpdate=!0;for(let T=w,C=w+b;T<C;T++){let P=s.resolveTriangleIndex(T);Lt(f,3*P,c,l),f.needsUpdate=!0;let I=f.distanceToTriangle(d,m,p);if(I<y&&(x.copy(m),g&&g.copy(p),y=I,S=T,_=M),I<r)return!0}}}}}),On.releasePrimitive(f),On.releasePrimitive(d),y===1/0?null:(n.point?n.point.copy(x):n.point=x.clone(),n.distance=y,n.faceIndex=S,i&&(i.point?i.point.copy(g):i.point=g.clone(),i.point.applyMatrix4(Yu),x.applyMatrix4(Yu),i.distance=x.sub(i.point).length(),i.faceIndex=_),n)}function Wd(s,e,t){return s===null?null:(s.point.applyMatrix4(e.matrixWorld),s.distance=s.point.distanceTo(t.ray.origin),s.object=e,s)}var Ku=new qt,Zu=new Gn,T0=new N,E0=new Me,A0=new N,Xd=["getX","getY","getZ"],Ju=class s extends Bu{static serialize(e,t={}){t={cloneBuffers:!0,...t};let n=e.geometry,i=e._roots,r=e._indirectBuffer,o=n.getIndex(),a={version:1,roots:null,index:null,indirectBuffer:null};return t.cloneBuffers?(a.roots=i.map(l=>l.slice()),a.index=o?o.array.slice():null,a.indirectBuffer=r?r.slice():null):(a.roots=i,a.index=o?o.array:null,a.indirectBuffer=r),a}static deserialize(e,t,n={}){n={setIndex:!0,indirect:!!e.indirectBuffer,...n};let{index:i,roots:r,indirectBuffer:o}=e;e.version||(console.warn("MeshBVH.deserialize: Serialization format has been changed and will be fixed up. It is recommended to regenerate any stored serialized data."),l(r));let a=new s(t,{...n,[tl]:!0});if(a._roots=r,a._indirectBuffer=o||null,n.setIndex){let c=t.getIndex();if(c===null){let u=new It(e.index,1,!1);t.setIndex(u)}else c.array!==i&&(c.array.set(i),c.needsUpdate=!0)}return a;function l(c){for(let u=0;u<c.length;u++){let h=c[u],f=new Uint32Array(h),d=new Uint16Array(h);for(let m=0,x=h.byteLength/32;m<x;m++){let p=8*m,g=2*p;lt(g,d)||(f[p+6]=f[p+6]/8-m)}}}}get primitiveStride(){return 3}get resolveTriangleIndex(){return this.resolvePrimitiveIndex}shiftTriangleOffsets(e){return super.shiftPrimitiveOffsets(e)}writePrimitiveBounds(e,t,n){let i=this.geometry,r=this._indirectBuffer,o=i.attributes.position,a=i.index?i.index.array:null,c=(r?r[e]:e)*3,u=c+0,h=c+1,f=c+2;a&&(u=a[u],h=a[h],f=a[f]);for(let d=0;d<3;d++){let m=o[Xd[d]](u),x=o[Xd[d]](h),p=o[Xd[d]](f),g=m;x<g&&(g=x),p<g&&(g=p);let y=m;x>y&&(y=x),p>y&&(y=p),t[n+d]=g,t[n+d+3]=y}return t}computePrimitiveBounds(e,t,n){let i=this.geometry,r=this._indirectBuffer,o=i.attributes.position,a=i.index?i.index.array:null,l=o.normalized;if(e<0||t+e-n.offset>n.length/6)throw new Error("MeshBVH: compute triangle bounds range is invalid.");let c=o.array,u=o.offset||0,h=3;o.isInterleavedBufferAttribute&&(h=o.data.stride);let f=["getX","getY","getZ"],d=n.offset;for(let m=e,x=e+t;m<x;m++){let g=(r?r[m]:m)*3,y=(m-d)*6,S=g+0,_=g+1,w=g+2;a&&(S=a[S],_=a[_],w=a[w]),l||(S=S*h+u,_=_*h+u,w=w*h+u);for(let b=0;b<3;b++){let v,M,A;l?(v=o[f[b]](S),M=o[f[b]](_),A=o[f[b]](w)):(v=c[S+b],M=c[_+b],A=c[w+b]);let T=v;M<T&&(T=M),A<T&&(T=A);let C=v;M>C&&(C=M),A>C&&(C=A);let P=(C-T)/2,I=b*2;n[y+I+0]=T+P,n[y+I+1]=P+(Math.abs(T)+P)*Ro}}return n}raycastObject3D(e,t,n=[]){let{material:i}=e;if(i===void 0)return;E0.copy(e.matrixWorld).invert(),Zu.copy(t.ray).applyMatrix4(E0),A0.setFromMatrixScale(e.matrixWorld),T0.copy(Zu.direction).multiply(A0);let r=T0.length(),o=t.near/r,a=t.far/r;if(t.firstHitOnly===!0){let l=this.raycastFirst(Zu,i,o,a);l=Wd(l,e,t),l&&n.push(l)}else{let l=this.raycast(Zu,i,o,a);for(let c=0,u=l.length;c<u;c++){let h=Wd(l[c],e,t);h&&n.push(h)}}return n}refit(e=null){return(this.indirect?y0:u0)(this,e)}raycast(e,t=Un,n=0,i=1/0){let r=this._roots,o=[],a=this.indirect?_0:p0;for(let l=0,c=r.length;l<c;l++)a(this,l,t,e,o,n,i);return o}raycastFirst(e,t=Un,n=0,i=1/0){let r=this._roots,o=null,a=this.indirect?S0:m0;for(let l=0,c=r.length;l<c;l++){let u=a(this,l,t,e,n,i);u!=null&&(o==null||u.distance<o.distance)&&(o=u)}return o}intersectsGeometry(e,t){let n=!1,i=this._roots,r=this.indirect?b0:x0;for(let o=0,a=i.length;o<a&&(n=r(this,o,e,t),!n);o++);return n}shapecast(e){let t=On.getPrimitive(),n=super.shapecast({...e,intersectsPrimitive:e.intersectsTriangle,scratchPrimitive:t,iterate:this.indirect?d0:c0});return On.releasePrimitive(t),n}bvhcast(e,t,n){let{intersectsRanges:i,intersectsTriangles:r}=n,o=On.getPrimitive(),a=this.geometry.index,l=this.geometry.attributes.position,c=On.getPrimitive(),u=e.geometry.index,h=e.geometry.attributes.position;if(r){if(!(e instanceof s))throw new Error('MeshBVH: "intersectsTriangles" callback can only be used with another MeshBVH.');let f=(d,m,x,p,g,y,S,_)=>{for(let w=x,b=x+p;w<b;w++){let v=e.resolveTriangleIndex(w);Lt(c,v*3,u,h),c.a.applyMatrix4(t),c.b.applyMatrix4(t),c.c.applyMatrix4(t),c.needsUpdate=!0;for(let M=d,A=d+m;M<A;M++){let T=this.resolveTriangleIndex(M);if(Lt(o,T*3,a,l),o.needsUpdate=!0,r(o,c,T,v,g,y,S,_))return!0}}return!1};if(i){let d=i;i=function(m,x,p,g,y,S,_,w){return d(m,x,p,g,y,S,_,w)?!0:f(m,x,p,g,y,S,_,w)}}else i=f}return super.bvhcast(e,t,{intersectsRanges:i})}intersectsBox(e,t){return Ku.set(e.min,e.max,t),Ku.needsUpdate=!0,this.shapecast({intersectsBounds:n=>Ku.intersectsBox(n),intersectsTriangle:n=>Ku.intersectsTriangle(n)})}intersectsSphere(e){return this.shapecast({intersectsBounds:t=>e.intersectsBox(t),intersectsTriangle:t=>t.intersectsSphere(e)})}closestPointToGeometry(e,t,n={},i={},r=0,o=1/0){return(this.indirect?w0:v0)(this,e,t,n,i,r,o)}closestPointToPoint(e,t={},n=0,i=1/0){return t0(this,e,t,n,i)}};var e1=[[0,0]],t1=[[0,0],[1,.6],[-1,.6],[0,-1]],L3=new Me,N3=new Me,D3=new dt,U3=new N,n1=new N(0,1,0),qd=new Gn,hl=new N,i1={point:new N,distance:0,faceIndex:0},fl=class{constructor(e,t,n){this.name=e,this.cave=n,this.bvh=new Ju(t,{maxLeafTris:6}),this.geo=t,t.computeBoundingSphere(),this.centre=t.boundingSphere.center.clone(),this.radius=t.boundingSphere.radius,this.rocks=[]}},$u=class{constructor(){this.rocks=[],this.near=[]}add(e,t,n){let i={kind:e,pos:t.clone(),scale:n,centre:e.centre.clone().multiplyScalar(n).add(t),radius:e.radius*n,line:null};if(e.cave){let r=e.cave.map(a=>a.clone().multiplyScalar(n).add(t)),o=9*n;r.unshift(r[0].clone().add(r[0].clone().sub(r[1]).normalize().multiplyScalar(o))),r.push(r[r.length-1].clone().add(r[r.length-1].clone().sub(r[r.length-2]).normalize().multiplyScalar(o))),i.line=r}return this.rocks.push(i),i}remove(e){let t=this.rocks.indexOf(e);t>=0&&this.rocks.splice(t,1)}gather(e,t){this.near=this.rocks.filter(n=>n.centre.distanceTo(e)<n.radius+t)}ray(e,t,n,i=this.rocks){let r=null,o=n;for(let a of i){hl.copy(a.centre).sub(e);let l=hl.dot(t);if(l<-a.radius||l-a.radius>o||hl.lengthSq()-l*l>a.radius*a.radius)continue;qd.origin.copy(e).sub(a.pos).divideScalar(a.scale),qd.direction.copy(t);let c=a.kind.bvh.raycastFirst(qd,at,0,o/a.scale);c&&c.distance*a.scale<o&&(o=c.distance*a.scale,r={dist:o,rock:a,normal:c.face.normal.clone()},r.normal.dot(t)>0&&r.normal.negate())}return r&&(r.point=e.clone().addScaledVector(t,o)),r}clear(e,t,n){let i=t.clone().sub(e),r=i.length();if(r<.01)return 1;i.divideScalar(r);let o=new N().crossVectors(i,Math.abs(i.y)>.9?new N(1,0,0):n1).normalize(),a=new N().crossVectors(i,o),l=r,c=new N;for(let[u,h]of n?t1:e1){c.copy(e).addScaledVector(o,u*n).addScaledVector(a,h*n);let f=this.ray(c,i,l+n,this.near);f&&(l=Math.max(0,Math.min(l,f.dist-n)))}return l/r}closest(e,t,n){hl.copy(t).sub(e.pos).divideScalar(e.scale);let i=e.kind.bvh.closestPointToPoint(hl,i1,0,n/e.scale);return i?{point:i.point.clone().multiplyScalar(e.scale).add(e.pos),dist:i.distance*e.scale}:null}};function Ho(s,e){let t=1e9,n=0,i=0,r=new N,o=new N;for(let a=0;a+1<s.length;a++){r.copy(s[a+1]).sub(s[a]);let l=r.length();r.divideScalar(l);let c=Math.min(l,Math.max(0,o.copy(e).sub(s[a]).dot(r))),u=o.copy(s[a]).addScaledVector(r,c).distanceTo(e);u<t&&(t=u,n=i+c),i+=l}return{at:n,away:t,long:i}}function dl(s,e){for(let t=0;t+1<s.length;t++){let n=s[t].distanceTo(s[t+1]);if(e<=n||t+2===s.length)return s[t].clone().lerp(s[t+1],Math.min(1,e/n));e-=n}}var Yt=N,Go=fs.clamp,Yd=fs.lerp,br=new Yt(0,1,0),Fe={range:60,assist:13,minRope:2.5,topSpeed:36,pull:40,steer:3.2,lift:.22,keep:15,letGoAt:.45,fling:1.1,flingUp:4.2,dodgeSeconds:.75,dodge:9,maxAccel:85,gravity:14,drag:.04,max:58,gasUse:30,boost:16,gasReel:1.2,emptyPull:.5,gasHook:1,stiff:110,damp:.65,progressive:1,stall:.2,caveSpeed:26,walk:4.5,jump:5.2,kick:9.5,kickUp:6.5,climb:3.8,mass:70},ju=(s,e)=>{let t=s.length();return t>e&&s.multiplyScalar(e/t),s},Qu=class{constructor(e){this.w=e,this.C=new Yt,this.V=new Yt,this.look=new Yt(1,0,0),this.move=new Yt,this.gas=100,this.grounded=!1,this.boost=!1,this.climbing=!1,this.wallTime=-9,this.wallN=new Yt,this.time=0,this.lead=0,this.hooks=[0,1].map(()=>({on:!1,anchor:new Yt,len:0,pass:new Yt,passed:!1,over:!1,vault:null,line:null,detour:!1,again:0,stalled:0,born:0,rock:null})),this.reel=[!0,!0],this.pulse=()=>{},this.event=()=>{},this.safe=new Yt,this.tension=[0,0],this.wantUp=!1,this.load=1,this.eyeUp=.78,this.posts=[]}aim(e,t){let n=this.w.ray(e,t,Fe.range);if(n)return n;let i=Math.cos(Fe.assist*Math.PI/180),r=null,o=new Yt;for(let a of this.w.rocks){o.copy(a.centre).sub(e);let l=o.length();if(l<1||l>Fe.range+a.radius)continue;o.divideScalar(l);let c=o.dot(t),u=Math.acos(Go(c,-1,1)),h=Math.asin(Math.min(1,a.radius*.55/l)),f=Math.cos(Math.max(0,u-h));if(f<=i)continue;let d=t.clone().multiplyScalar(l).sub(o.clone().multiplyScalar(l));ju(d,a.radius*.45);for(let m of[1,.5,0]){let x=a.centre.clone().addScaledVector(d,m).sub(e).normalize(),p=this.w.ray(e,x,Fe.range);if(p){i=f,r=p;break}}}return r}fire(e,t,n){let i=this.aim(t,n);if(!i)return this.pulse(e,.15),this.event("miss",e),!1;if(this.gas<Fe.gasHook)return this.pulse(e,.1),!1;this.gas-=Fe.gasHook;let r=this.hooks[e],o=this.C;if(Object.assign(r,{on:!0,was:null,anchor:i.point,len:Math.max(Fe.minRope,o.distanceTo(i.point)),passed:!1,over:!1,vault:null,line:null,detour:!1,again:0,stalled:0,tries:0,born:this.time,rock:i.rock,from:0}),i.point.y<o.y-1.5){let a=this.w.ray(i.point.clone().addScaledVector(br,15),new Yt(0,-1,0),15.6);if(a&&a.normal.y>.6&&a.point.y>i.point.y-.2){let l=a.point.clone().addScaledVector(br,1.25);this.w.clear(o,l,.4)>.9&&(r.vault=l)}}return this.pulse(e,.7),this.event("hook",e),r.vault||(this.choose(e,i.rock),r.from=r.pass.distanceTo(o),this.grounded&&(this.V.y=Math.max(this.V.y,5.5),this.grounded=!1)),this.lead=e,!0}caveAround(e){for(let t of this.w.rocks)if(t.line&&t.centre.distanceTo(e)<t.radius&&Ho(t.line,e).away<7.5*t.scale)return t;return null}aimCave(e,t){let n=Ho(e.line,t),i=n.at>.75*n.long;for(let u=Math.min(n.at+18,n.long);u>=Math.max(i?n.at+1.5:n.at-25,0);u-=2.5){let h=dl(e.line,u);if(this.w.clear(t,h,1.1)>.97)return e.pass.copy(h),e.detour=!1,!0}if(e.detour&&e.pass.distanceTo(t)>3)return!0;let r=n.at>.3*n.long,o=e.line[e.line.length-1],a=t.distanceTo(o),l=new Yt,c=1e9;for(let u of[5,10,20,32])if(!(u<6&&!i))for(let h=0;h<10;h++)for(let f of[-25,10,45]){let d=h*.628,m=f*.01745;if(l.set(Math.cos(d)*Math.cos(m),Math.sin(m),Math.sin(d)*Math.cos(m)).multiplyScalar(u).add(t),i&&l.distanceTo(o)>a+2||this.w.clear(t,l,1.1)<.97)continue;let x=3*Math.max(0,e.line[0].y-25-l.y),p=(r?0:300)+u*.35+l.distanceTo(o)+x;if(p<c&&(c=p,e.pass.copy(l),e.detour=!0),!r)for(let g=0;g<5;g++){let y=Go(n.at+15-g*10,0,n.long),S=dl(e.line,y),_=u+l.distanceTo(S)-y*.6+x;if(!(_>=c||this.w.clear(l,S,1.1)<.97)){c=_,e.pass.copy(l),e.detour=!0;break}}}return c<1e8}choose(e,t){let n=this.hooks[e],i=this.C,r=n.anchor.clone().sub(i),o=r.length();r.y=0,r.lengthSq()<1&&r.set(this.V.x,0,this.V.z),r.lengthSq()<1&&r.set(this.look.x,0,this.look.z),r.normalize();let a=new Yt(-r.z,0,r.x),l=this.V.clone().addScaledVector(this.move,6).dot(a),c=Go(.3*o,4.5,10);n.passed=!1,n.over=n.anchor.y<i.y-1,n.line=null,n.stalled=0;let u=t&&t.line?t:this.caveAround(i);if(u){let x=Ho(u.line,i);if(n.line=u.line,n.detour=!1,n.again=0,x.long-x.at>6&&this.aimCave(n,i))return;n.line=null}let h=new Yt,f=new Yt,d=[],m=-1e9;for(let x of[4.5,7,10,13.5])for(let p of[0,3,-3,6,-6,9,-9]){let g=n.anchor.clone().addScaledVector(br,n.over?x*.7:-x).addScaledVector(a,p).addScaledVector(r,1.2),y=-Math.abs(p)/7-Math.abs(x-c)/9+(p*l>0?.4:0);f.copy(g).addScaledVector(r,15).addScaledVector(br,3.5),d.push({p:g,taste:y,s:this.w.clear(i,g,0)*6+this.w.clear(g,f,0)*4+y})}d.sort((x,p)=>p.s-x.s);for(let x of d.slice(0,8)){f.copy(x.p).addScaledVector(r,15).addScaledVector(br,3.5);let p=this.w.clear(i,x.p,1.1)*6+this.w.clear(x.p,f,1.1)*4+x.taste;if(p>m&&(m=p,n.pass.copy(x.p)),p>9.6+x.taste)break}}letGo(e){let t=this.hooks[e];t.on&&t.passed&&!t.vault&&this.V.y>-2&&(this.V.multiplyScalar(Fe.fling),this.V.y+=Fe.flingUp,this.pulse(e,.35),this.event("fling",e)),this.release(e)}release(e){let t=this.hooks[e];t.on&&this.event("off",e),t.on=!1,t.vault=null,t.passed=!1}step(e){this.time+=e;let{V:t,C:n,hooks:i}=this,r=i[0].on||i[1].on;this.tension[0]=this.tension[1]=0;let o=[!1,!1];if(this.grounded&&!r){let x=Math.min(1,10*e);t.x+=(this.move.x*Fe.walk-t.x)*x,t.z+=(this.move.z*Fe.walk-t.z)*x,t.y=Math.max(t.y,0),this.gas=Math.min(100,this.gas+35*e)}else t.y-=Fe.gravity*e,t.multiplyScalar(1-Fe.drag*e),t.addScaledVector(this.move,3*e);let a=this.boost;if(!this.grounded&&this.time-this.wallTime<.25&&this.boost&&!r){this.climbing||this.pulse(2,.35),this.climbing=!0;let x=this.wallN,p=br.clone().addScaledVector(x,-x.y).normalize();t.copy(p).multiplyScalar(Fe.climb).addScaledVector(x,-.6),a=!1}else if(this.climbing){this.climbing=!1;let x=this.wallN;if(this.boost)t.copy(x).multiplyScalar(-3.8),t.y+=3.2;else{let p=new Yt(this.look.x,0,this.look.z).normalize();p.dot(x)<-.2&&p.set(0,0,0),t.copy(x).addScaledVector(p,.8).normalize().multiplyScalar(Fe.kick),t.y+=Fe.kickUp,this.pulse(2,.7)}}let c=t.clone();a&&this.gas>0&&!this.grounded&&(t.addScaledVector(this.look,Fe.boost*e),t.y+=Fe.gravity*.35*e,this.gas=Math.max(0,this.gas-Fe.gasUse*e));let u=this.gas>0?1:Fe.emptyPull;(i[0].on&&this.reel[0]||i[1].on&&this.reel[1])&&(this.gas=Math.max(0,this.gas-Fe.gasReel*e));for(let x=0;x<2;x++){let p=i[x];if(!p.on||!this.reel[x])continue;if(p.vault){let b=p.vault.clone().sub(n),v=b.length();if(p.stalled=t.lengthSq()<6?p.stalled+e:0,p.stalled>.45){o[x]=!0;continue}p.len=Math.max(p.len,p.vault.distanceTo(p.anchor));let M=b.normalize().multiplyScalar(Go(v*2.2,5,18));p.vault.y>n.y&&(M.y+=2.5),t.lerp(M.multiplyScalar(u),Math.min(1,4.5*e)),t.y+=Fe.gravity*e,v<1.1&&(o[x]=!0);continue}let g=n.clone().sub(p.anchor),y=g.length();if(x!==this.lead&&i[this.lead].on){p.len=Math.max(p.len,y);continue}if(p.line){p.again-=e,p.again<=0&&(p.again=.07,this.aimCave(p,n));let b=p.pass.clone().sub(n),v=b.length()<6;b.normalize();let M=t.dot(b),A=Math.max(7,Fe.caveSpeed*(v?.6:1)*Yd(.6,1,u));t.addScaledVector(b,Go((A-M)*2,-9,Fe.pull*u)*e);let T=t.dot(b);if(t.addScaledVector(t.clone().addScaledVector(b,-T),-Math.min(1,Fe.steer*1.6*e)),t.y+=Fe.gravity*e,p.len=Math.max(Fe.minRope,y),this.tension[x]+=.4,p.stalled=t.lengthSq()<4?p.stalled+e:0,p.stalled>.7){p.stalled=0,p.line=null,o[x]=!0;continue}n.distanceTo(p.line[p.line.length-1])<5?(p.passed=!0,o[x]=!0):g.clone().divideScalar(Math.max(y,.01)).dot(b)>.7&&(o[x]=!0);continue}let S=Math.max(5,p.pass.distanceTo(p.anchor)),_=p.pass.clone().sub(n),w=_.length();if(!p.passed&&(w<2.6||w<9&&_.dot(t)<0)&&(p.passed=!0,p.since=this.time),p.stalled=t.lengthSq()<9?p.stalled+e:0,p.stalled>.5){if(p.stalled=0,++p.tries>2){o[x]=!0;continue}let b=p.tries;this.choose(x,null),p.tries=b}if(p.passed){p.len=S;let b=g.clone().divideScalar(Math.max(y,.01)),v=t.clone().addScaledVector(b,-t.dot(b));v.length()<Fe.keep&&t.addScaledVector(v.normalize(),12*e);let M=new Yt(t.x,0,t.z).normalize();if(p.over||b.dot(M)>Fe.letGoAt&&t.y>0)o[x]=!0;else if(this.time-p.since>1.1){let A=new Yt(this.look.x,0,this.look.z).normalize();M.dot(A)>.8&&t.y>-3&&(o[x]=!0)}{let A=n.clone().sub(p.anchor).normalize();p.was?(p.turn.add(p.was.clone().cross(A)),p.was.copy(A)):(p.was=A,p.turn=new Yt),p.turn.length()>4.4&&(o[x]=!0)}}else{let b=_.divideScalar(Math.max(w,.01)),v=t.dot(b),M=Math.max(6,p.from),A=1-Math.min(1,w/M),T=Math.max(v*.985,Fe.topSpeed*Yd(.6,1,u)*Yd(.5,1,A*A*(3-2*A)));t.addScaledVector(b,Math.min((T-v)*4.5,Fe.pull*u)*e);let C=t.dot(b);t.addScaledVector(t.clone().addScaledVector(b,-C),-Math.min(1,Fe.steer*e)),t.y+=Fe.gravity*Fe.lift*e,p.len=Math.min(p.len,Math.max(y,S)),p.len=Math.max(p.len-3*e,Math.max(S,y-Fe.stall)),this.tension[x]+=.4}}let h=Math.sqrt(Fe.stiff),f=2*Fe.damp*h;for(let x=0;x<2;x++){let p=i[x];if(!p.on)continue;let g=n.clone().sub(p.anchor),y=g.length(),S=y-p.len;if(S>0&&y>.001){g.divideScalar(y);let _=Fe.stiff*(1+(S/Fe.progressive)**2)*S+f*t.dot(g);p.vault||(_=Math.min(_,52)),_>0&&(t.addScaledVector(g,-_*e),this.tension[x]+=_/60)}}if(r){let x=t.clone().sub(c);ju(x,Fe.maxAccel*e),t.copy(c).add(x)}let d=this.grounded?1:0;for(let x of i)if(x.on&&!x.vault){let p=x.anchor.clone().sub(n),g=Math.max(3,p.length());p.divideScalar(g);let y=t.dot(p),S=Math.max(0,t.lengthSq()-y*y)/g;d=Math.max(d,(S+Math.max(0,p.y)*Fe.gravity+t.clone().sub(c).length()/e*.35)/9.8)}this.load+=(Math.min(d,6)-this.load)*Math.min(1,e*11),this.dodge(e),ju(t,Fe.max);let m=n.clone().addScaledVector(t,e);for(let x of i){if(!x.on)continue;let p=m.clone().sub(x.anchor),g=p.length(),y=x.len+4;if(g>y){p.divideScalar(g),m.copy(x.anchor).addScaledVector(p,y);let S=t.dot(p);S>0&&t.addScaledVector(p,-S)}}for(let x=0;x<2;x++)o[x]&&(i[x].vault?(this.release(x),t.multiplyScalar(.25)):this.letGo(x));this.grounded&&r&&t.y>.3&&(this.grounded=!1),this.bump(m)}dodge(e){let t=this.V,n=t.length(),i=this.hooks[this.lead];if(this.grounded||this.climbing||n<3||this.hooks[0].vault&&this.hooks[0].on||this.hooks[1].vault&&this.hooks[1].on||i.on&&i.line)return;let r=t.clone().divideScalar(n),o=Go(n*Fe.dodgeSeconds,3.5,24);if(this._dt=(this._dt||0)-e,this._dt<=0){this._dt=.03;let d=this.w.ray(this.C,r,o,this.w.near);if(!d){let m=this.C.clone();m.y-=.7,d=this.w.ray(m,r,o,this.w.near)}this._hit=d}let a=this._hit;if(!a)return;let l=a.normal;if(l.y>.65||t.dot(l)>=0||this.boost&&this.look.dot(l)<-.8)return;let c=i.on&&!i.passed?i.pass.clone().sub(this.C).normalize():this.look,u=r.clone().addScaledVector(c,.6);u.addScaledVector(l,-u.dot(l)),u.lengthSq()<.02&&u.copy(br).addScaledVector(l,-l.y);let h=u.normalize().addScaledVector(l,.25).normalize().multiplyScalar(n).sub(t),f=1.3-a.dist/o;h.multiplyScalar(Math.min(1,Fe.dodge*e*f)),ju(h,Fe.maxAccel*(a.dist>2.5?1:1.8)*e),t.add(h).normalize().multiplyScalar(n)}bump(e){let t=this.C,n=this.V,i=.36,r=e.clone().sub(t),o=r.length();if(o>1e-4){r.divideScalar(o);let u=this.w.ray(t,r,o+i,this.w.near);u&&e.copy(t).addScaledVector(r,Math.max(0,u.dist-i))}let a=!1,l=new Yt,c=new Yt;for(let u=0;u<3;u++){let h=!1;for(let f of[-.49,0,.5,this.eyeUp])for(let d of this.w.near){if(l.copy(e),l.y+=f,l.distanceTo(d.centre)>d.radius+i)continue;let m=this.w.closest(d,l,i);if(!m||m.dist>=i||m.dist<1e-5)continue;c.copy(l).sub(m.point).divideScalar(m.dist),e.addScaledVector(c,i-m.dist+.002),h=!0;let x=n.dot(c);c.y>.65?(a=!0,n.y<0&&(n.y<-6&&this.event("land",-n.y),n.y=0)):(this.wallTime=this.time,this.wallN.copy(c),x<0&&(n.addScaledVector(c,-x*(x<-6?1.35:1)),x<-6&&(this.pulse(2,.5),this.event("bump",-x))))}if(!h)break}for(let u of this.posts){l.copy(e).sub(u.p);let h=Math.max(-.7,Math.min(.8,-l.y));l.y+=h;let f=l.length(),d=u.r+i*.8;if(f>=d||f<1e-4)continue;l.y*=.3,l.normalize(),e.addScaledVector(l,d-f);let m=n.dot(l);m<0&&(n.addScaledVector(l,-m*1.15),m<-6&&(this.pulse(2,.6),this.event("bump",-m)))}if(!a&&this.grounded&&n.y<=0){let u=e.clone(),h=this.w.ray(u,new Yt(0,-1,0),1.15,this.w.near);h&&h.normal.y>.6&&(e.y=h.point.y+.85,a=!0)}a?n.y<=.1&&(this.grounded||n.multiplyScalar(.6),this.grounded=!0,this.safe.copy(e)):this.grounded=!1,t.copy(e)}};var zn=N;function Kd(s){return()=>{s|=0,s=s+1831565813|0;let e=Math.imul(s^s>>>15,1|s);return e=e+Math.imul(e^e>>>7,61|e)^e,((e^e>>>14)>>>0)/4294967296}}var eh=class{constructor(e,t,n=7,i=0){this.first=i,this.borders=[],this.w=e,this.k=t,this.r=Kd(n),this.x=0,this.n=0,this.cans=[],this.onAdd=()=>{},this.onRemove=()=>{},this.far=[],this.start()}path(e){let t=Math.min(1,Math.max(0,e-20)/120);return new zn(e,(Math.sin(e*.0115)*9+Math.sin(e*.031+1)*4)*t,(Math.sin(e*.0092+.6)*24+Math.sin(e*.023)*8)*t)}put(e,t,n,i={}){let r=this.w.add(this.k[e],t,n);return i.scenery&&(r.line=null),Object.assign(r,i,{name:e}),this.onAdd(r),r}start(){this.home=this.put("hangB0",new zn(0,-1.2,0),1.7,{island:!0}),this.put("cragA0",new zn(-17,3,-16),1.5),this.put("cragB1",new zn(-14,4,19),1.4),this.x=26}biome(e){let t=0;for(;t<this.borders.length&&e>this.borders[t];)t++;return this.first+t}pick(e){return e[Math.floor(this.r()*e.length)]}grow(e){for(;this.x<e;){let t=this.r,n=this.path(this.x);if(this.n++,this.n%7===4){let o=(this.n/7|0)%2?"twist0":"arch0",a=o==="arch0"?1.75:1.7,l=(o==="arch0"?18:36)*a,c=this.path(this.x+l+14);o==="twist0"&&this.borders.push(c.x);let u=this.put(o,c,a);for(let m=0;m<3;m++)this.can(c.clone().add(new zn((m-1)*l*.45,o==="twist0"?(m-1)*4:0,0)));this.x+=l*2+34;let h=u.line[u.line.length-1],f=this.path(this.x+8),d=f.z>h.z?1:-1;this.put(this.pick(["hangA0","hangB0","hangC0"]),h.clone().add(new zn(10+t()*4,13+t()*3,d*5)),1.35),this.put(this.pick(["hangB1","hangA0","cragB0"]),h.clone().lerp(f,.6).add(new zn(8,11+t()*4,d*8)),1.3),this.put(this.pick(["hangB0","hangB1"]),h.clone().lerp(f,.5).add(new zn(4,-13-t()*3,0)),1.5,{island:!0});continue}let i=this.n%2?1:-1,r=1.1+t()*.75;if(this.put(this.pick(["hangA0","hangB0","hangB1","hangC0","cragA0","cragB0"]),n.clone().add(new zn(t()*6,9+t()*6,i*(7+t()*5))),r),t()<.75&&this.put(this.pick(["hangB0","hangA0","hangB1","cragA1"]),n.clone().add(new zn(8+t()*8,-9-t()*5,-i*(8+t()*8))),1.2+t()*.9,{island:t()<.6}),t()<.45&&this.put(this.pick(["cragA1","cragB1","cragA0","cragB0"]),n.clone().add(new zn(12+t()*8,2+t()*10,-i*(17+t()*12))),1.3+t()*.9),this.n%9===6&&this.k.ahue&&this.biome(this.x)%6===4&&this.put("ahue",n.clone().add(new zn(14,-13,-i*27)),.74),this.n%2===0&&this.can(n.clone().add(new zn(10,1+t()*3,i*(1+t()*2)))),this.n%6===1){let o=(this.n/6|0)%2?1:-1,a=t()<.3;this.giant(a?"arch0":this.pick(["cragA0","cragB1","cragA1","hangB0"]),n.clone().add(new zn(190,-40+t()*45,o*(a?190+t()*60:150+t()*110))),a?4.4+t()*1.6:9+t()*6)}for(let o of[1,-1])t()<.8&&this.scenery(n,o,t);this.x+=21+t()*7}}scenery(e,t,n){let i=this.pick(["cragA0","cragB0","hangB0","cragA1","hangA0","cragB1"]),r=e.clone().add(new zn(n()*40,-35+n()*75,t*(55+n()*130)));return this.put(i,r,2+n()*3.5,{scenery:!0})}giant(e,t,n){return this.put(e,t,n,{scenery:!0,giant:!0})}can(e){let t={pos:e,got:!1,phase:this.r()*6};this.cans.push(t),this.onCan&&this.onCan(t)}trim(e){for(let t of this.w.rocks.filter(n=>n!==this.home&&!n.kind.prop&&n.centre.x+n.radius<e-(n.giant?120:45)))this.w.remove(t),this.onRemove(t);for(let t of this.cans.filter(n=>n.pos.x<e-20))this.cans.splice(this.cans.indexOf(t),1),this.onCanGone&&this.onCanGone(t)}};var th=new N(-.5,.67,-.55).normalize(),nh=`
uniform vec3 uMist; uniform vec3 uMistSun; uniform vec3 uLow; uniform vec3 uSun; uniform float uDense;
vec3 mist(vec3 c, vec3 world, vec3 eye){
  vec3 v = world - eye; float d = length(v); vec3 dir = v / max(d, .001);
  float f = 1. - exp(-pow(d * uDense, 1.5));
  float low = smoothstep(-30., -84., world.y) * smoothstep(8., 60., d); f *= .90;
  vec3 air = mix(uMist, uMistSun, pow(max(dot(dir, uSun), 0.), 6.));
  c = mix(c, air, f); return mix(c, uLow, low);
}`,P0={value:new N(.8,.84,.89)},hn={uLow:P0,uMist:{value:new N(.6,.69,.81)},uMistSun:{value:new N(.86,.85,.84)},uSun:{value:th},uDense:{value:.004}},Pe=(s,e,t)=>new N(s,e,t),Ke=(s,e,t,n)=>new tt(s,e,t,n),yn=[{name:"The Open Sky",lit:Pe(1,1,1),shade:Pe(.92,.96,1.06),mist:Pe(.6,.69,.81),sun:Pe(.86,.85,.84),low:Pe(.8,.84,.89),sky:Pe(.96,.98,1),pull:0,leaf:Pe(1,1,1),stars:0,glow:0,light:2.4,amb:1.1,env:.55,dense:.004,blaze:0,sea:Pe(1,0,0),snow:0,heat:0,rock:[Ke(1,1,1,1),Ke(.4,.4,.4,0),Ke(0,0,0,0),Ke(.25,.62,.6,0),Ke(.62,.7,.69,1),Ke(0,0,0,0)],mote:null,gas:0},{name:"The Burning Sands",lit:Pe(1.14,1.02,.86),shade:Pe(1.02,.86,.74),mist:Pe(.84,.7,.52),sun:Pe(1,.9,.72),low:Pe(.86,.69,.47),sky:Pe(.98,.82,.58),pull:.7,leaf:Pe(1.05,.92,.66),stars:0,glow:0,light:3,amb:1.2,env:.62,dense:.0054,blaze:1,sea:Pe(0,0,1),snow:0,heat:1,rock:[Ke(1.3,.93,.62,.3),Ke(.9,.68,.42,1),Ke(0,1,0,1),Ke(1,.44,.12,0),Ke(.98,.66,.38,0),Ke(.34,.21,.09,0)],mote:{vel:Pe(8,.5,2.2),col:Ke(.96,.8,.55,.55),size:.055,long:3.2},gas:1},{name:"The Ember Reach",lit:Pe(.94,.86,.8),shade:Pe(.62,.58,.6),mist:Pe(.19,.1,.075),sun:Pe(.46,.22,.13),low:Pe(.36,.11,.045),sky:Pe(.33,.165,.115),pull:.94,leaf:Pe(.8,.74,.74),stars:0,glow:0,light:1.3,amb:.7,env:.34,dense:.005,blaze:0,sea:Pe(0,1,0),snow:0,heat:1,rock:[Ke(.58,.56,.61,.06),Ke(.2,.19,.205,.75),Ke(1,1,0,0),Ke(1,.2,.035,1),Ke(.42,.24,.2,0),Ke(.6,.125,.015,0)],mote:{vel:Pe(.7,2,.4),col:Ke(1,.36,.07,0),size:.042,long:1},gas:1},{name:"The Frost",lit:Pe(1.02,1.04,1.08),shade:Pe(.72,.84,1.04),mist:Pe(.66,.76,.86),sun:Pe(.9,.92,.95),low:Pe(.78,.86,.94),sky:Pe(.8,.9,1),pull:.5,leaf:Pe(.66,.84,.9),stars:0,glow:.2,light:2.1,amb:1.25,env:.55,dense:.0058,blaze:0,sea:Pe(1,0,0),snow:1,heat:0,rock:[Ke(.78,.88,1.02,.22),Ke(.76,.82,.9,1),Ke(0,0,1,0),Ke(.3,.66,1,0),Ke(.52,.74,.92,0),Ke(.05,.09,.13,0)],mote:{vel:Pe(1.6,-1.7,.7),col:Ke(1,1,1,.9),size:.05,long:1},gas:0},{name:"The Falls",lit:Pe(.88,.97,.9),shade:Pe(.62,.8,.79),mist:Pe(.45,.59,.6),sun:Pe(.7,.79,.75),low:Pe(.6,.71,.71),sky:Pe(.78,.89,.88),pull:.46,leaf:Pe(.8,.84,.74),stars:0,glow:.3,light:1.7,amb:1,env:.42,dense:.0048,blaze:0,sea:Pe(1,0,0),snow:0,heat:0,rock:[Ke(.74,.84,.76,.7),Ke(.17,.215,.09,.62),Ke(0,0,0,0),Ke(.25,.72,.62,0),Ke(.56,.72,.64,1),Ke(0,0,0,0)],mote:{vel:Pe(.6,-.35,.3),col:Ke(.85,.95,.95,.35),size:.035,long:1},gas:0},{name:"The Glowing Night",lit:Pe(.44,.55,.8),shade:Pe(.22,.3,.5),mist:Pe(.075,.115,.2),sun:Pe(.2,.28,.42),low:Pe(.1,.15,.26),sky:Pe(.115,.17,.3),pull:.93,leaf:Pe(.34,.62,.66),stars:1,glow:1,light:.9,amb:.55,env:.22,dense:.004,blaze:0,sea:Pe(1,0,0),snow:0,heat:0,rock:[Ke(1,1,1,.8),Ke(.14,.34,.36,0),Ke(0,0,0,0),Ke(.25,.85,.9,0),Ke(.4,.6,.74,.3),Ke(.02,.05,.07,0)],mote:{vel:Pe(.25,.18,.2),col:Ke(.35,.95,.85,0),size:.05,long:1},gas:0}],Kt={uLit:{value:Pe(1,1,1)},uShade:{value:Pe(1,1,1)},uLow:P0,uSky:{value:Pe(1,1,1)},uPull:{value:0},uLeaf:{value:Pe(1,1,1)},uStars:{value:0},uGlow:{value:0},uBlaze:{value:0},uSea:{value:Pe(1,0,0)},uSnow:{value:0},uHeat:{value:0}},pn={value:0},R0=()=>Array.from({length:6},()=>Ke(0,0,0,0)),Gs={uA:{value:R0()},uB:{value:R0()},uBorder:{value:1e6},uTime:pn};function I0(s,e,t){for(let n=0;n<6;n++)Gs.uA.value[n].copy(s.rock[n]),Gs.uB.value[n].copy(e.rock[n]);Gs.uBorder.value=t}var C0={};function L0(s,e,t){let n=(i,r)=>{i.value.lerpVectors?i.value.lerpVectors(s[r],e[r],t):i.value=s[r]+(e[r]-s[r])*t};for(let[i,r]of[["uLit","lit"],["uShade","shade"],["uLow","low"],["uSky","sky"],["uPull","pull"],["uLeaf","leaf"],["uStars","stars"],["uGlow","glow"],["uBlaze","blaze"],["uSea","sea"],["uSnow","snow"],["uHeat","heat"]])n(Kt[i],r);n(hn.uMist,"mist"),n(hn.uMistSun,"sun"),n(hn.uDense,"dense");for(let i of["light","amb","env"])C0[i]=s[i]+(e[i]-s[i])*t;return C0}var ih="vec3 hot(float h){ return vec3(1.15, .20, .02) * smoothstep(.0, .55, h) + vec3(.35, .42, .05) * smoothstep(.45, .95, h) + vec3(.1, .35, .30) * smoothstep(.85, 1.25, h); }",sh="uniform float uHeat, uTime; vec3 shiver(vec3 w, vec3 eye){ float d = distance(w, eye); float k = uHeat * smoothstep(22., 130., d) * .30; w.x += sin(w.y * 1.15 + uTime * 4.3 + w.z * .2) * k; w.z += sin(w.y * 1.6 - uTime * 5.1 + w.x * .2) * k; return w; }",Zd=new Ti(new Uint8Array([128,128,128,255]),1,1);Zd.needsUpdate=!0;var Jd={value:Zd},Wo={value:new Ti(new Uint8Array([128,128,137,140]),1,1)},pl={value:30},ml={value:Zd};Wo.value.needsUpdate=!0;function N0(){return new nt({side:at,vertexColors:!0,uniforms:{...hn,...Kt,...Gs,detail:Jd},vertexShader:`${sh} varying vec3 vC, vW, vN; varying vec2 vG; void main(){ vC = color.rgb; vG = uv; vN = normalize(mat3(instanceMatrix) * normal); float seen = instanceMatrix[0][3]; vec3 o = instanceMatrix[3].xyz, w = o + mat3(instanceMatrix) * position * (1. - smoothstep(seen * .88, seen, distance(o, cameraPosition))); if (uHeat > 0.) w = shiver(w, cameraPosition); vW = w; gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }`,fragmentShader:`uniform sampler2D detail; uniform vec3 uLit, uShade; uniform float uGlow, uTime, uBorder; uniform vec4 uA[6], uB[6]; varying vec3 vC, vW, vN; varying vec2 vG; ${nh}
    void main(){ vec3 n = normalize(vN); if (!gl_FrontFacing) n = -n; float side = step(uBorder, vW.x); vec4 K = mix(uA[1], uB[1], side), U = mix(uA[5], uB[5], side); vec3 v = normalize(cameraPosition - vW); float far = distance(vW, cameraPosition), stone = (1. - vG.y) * (1. - smoothstep(.02, .1, vG.x)); vec3 k = n, c = vC; float gr = .5;
      if (far < 60.) { vec3 w = abs(n); vec2 q = w.y > .7 ? vW.xz : w.x > w.z ? vW.zy : vW.xy; vec4 a = texture2D(detail, q * .31); float near = smoothstep(60., 15., far) * stone; vec3 T = w.x > w.z ? vec3(0., 0., 1.) : vec3(1., 0., 0.); k = normalize(n + (T * (a.r - .5) + (w.y > .7 ? vec3(0., 0., 1.) : vec3(0., 1., 0.)) * (a.g - .5)) * 1.1 * near); c *= mix(1., (.55 + .9 * a.b) * (a.a * .7 + .42), near); gr = a.b; }
      float s = max(dot(k, uSun), 0.); c *= uLit * s * 1.15 + uShade * (.42 + .22 * k.y);
      float cov = smoothstep(.55, .80, n.y + (gr - .5) * .6) * K.w * stone; c = mix(c, K.rgb * (uLit * s * .95 + uShade * .42), cov * .92); c += vC * U.rgb * (.5 - .5 * n.y) * 1.6;
      float rim = pow(1. - max(dot(v, n), 0.), 2.5), gl = pow(max(dot(reflect(-v, n), uSun), 0.), 36.); c += vG.y * (vec3(.5, .72, .92) * rim * .5 + uLit * gl * .9);
      c += vC * vG.x * mix(.35, 1.9, uGlow) * (.85 + .15 * sin(uTime * 1.3 + vW.x)); gl_FragColor = vec4(mist(c, vW, cameraPosition), 1.); }`})}function D0(){return new nt({transparent:!0,depthWrite:!1,blending:Ns,uniforms:{uTime:pn,uSize:{value:2.6},uSeed:{value:0},uFade:{value:1},uCool:{value:0}},vertexShader:"uniform float uSize; varying vec2 vP; void main(){ vP = position.xy * 2.; vec4 c = viewMatrix * modelMatrix * vec4(0., 0., 0., 1.); c.xy += position.xy * uSize * 1.6; gl_Position = projectionMatrix * c; }",fragmentShader:`uniform float uTime, uSeed, uFade, uCool; varying vec2 vP; float h(vec2 p){ return fract(sin(dot(p, vec2(41.3, 289.1)) + uSeed) * 43758.5); }
    void main(){ float r = length(vP); if (r > 1.) discard; float a = 0.; vec3 c = vec3(0.);
      for (int l = 0; l < 2; l++) { float z = 3.5 + float(l) * 2.5; float t = uTime * (.25 + .12 * float(l)) + uSeed; vec2 q = mat2(cos(t), -sin(t), sin(t), cos(t)) * vP * z; vec2 i = floor(q), f = fract(q) - .5; vec2 o = vec2(h(i), h(i + 7.)) - .5; float d = length(f - o * .6); float s = smoothstep(.17, .02, d) * step(.35, h(i + 3.)); s *= .6 + .4 * sin(uTime * 3. + h(i) * 20.); a += s; }
      float core = pow(1. - r, 2.2) * .62; a = min(1., a * smoothstep(1., .55, r)); c = mix(vec3(1., .62, .16), vec3(1., .93, .62), min(1., a + core)); c = mix(c, mix(vec3(.35, .72, 1.), vec3(.92, .98, 1.), min(1., a + core)), uCool); gl_FragColor = vec4(c, min(1., a * .95 + core * (1. + .35 * uCool)) * uFade); }`})}function U0(s){return new nt({side:ln,depthWrite:!1,depthTest:!0,uniforms:{...hn,...Kt,map:{value:s},ground:ml,uTime:pn},vertexShader:"varying vec3 vD; void main(){ vD = position; vec4 p = projectionMatrix * mat4(mat3(viewMatrix)) * vec4(position, 1.); gl_Position = p.xyww; }",fragmentShader:`varying vec3 vD; uniform sampler2D map; uniform vec3 uSky; uniform float uPull, uStars, uTime, uBlaze; uniform vec3 uSea; uniform sampler2D ground; ${nh} ${ih}
    float h3(vec3 p){ return fract(sin(dot(p, vec3(41.3, 289.1, 97.7))) * 43758.5); }
    void main(){ vec3 d = normalize(vD); float u = atan(d.z, d.x) / 6.2831853 + .5; float v = asin(clamp(d.y, -1., 1.)) / 3.14159265 + .5;
      vec3 c = textureGrad(map, vec2(u, v), vec2(0.), vec2(0.)).rgb; float lum = dot(c, vec3(.30, .55, .15)); float white = smoothstep(.45, .80, lum); c = mix(c, uSky * (.30 + .85 * lum), uPull); c = mix(c, c * c * (3. - 2. * c), .25); if (uStars > .01 && d.y > .02) { vec3 q = d * 210.; vec3 i = floor(q); float s = h3(i); vec3 f = fract(q) - .5; c += uStars * (1. - white) * smoothstep(.16, .0, length(f)) * step(.9965, s) * (.6 + .4 * sin(uTime * 2. + s * 900.)) * smoothstep(.02, .3, d.y); }
      if (d.y < 0.) { float k = smoothstep(0., -.35, d.y); c = mix(c, pow(c, vec3(1.9)) * vec3(.96, 1., 1.06), .75 * k); }
      c = mix(c, mix(vec3(1., .90, .70), vec3(.90, .74, .50), smoothstep(.0, .75, d.y)) * (.92 + .16 * lum), uBlaze * mix(.86, .62, smoothstep(.1, .8, d.y)) * step(0., d.y)); c += uSea.y * vec3(.62, .13, .02) * pow(1. - clamp(d.y, 0., 1.), 7.) * (.55 + .9 * lum) * step(0., d.y);
      float mu = max(dot(d, uSun), 0.); c += uBlaze * (vec3(.30, .20, .08) * pow(mu, 4.) + vec3(.7, .6, .42) * pow(mu, 40.) + vec3(2.) * pow(mu, 900.));
      if (d.y < -.012 && uSea.x < .99) {
        float t = (-118. - cameraPosition.y) / d.y; vec2 p = cameraPosition.xz + d.xz * t; float gone = 1. - exp(-pow(t * .0021, 1.6)); vec3 s = vec3(0.);
        if (uSea.y > .01) { vec2 fl = vec2(uTime * .0035, uTime * .002); vec4 g1 = texture2D(ground, p * .0052 + fl), g2 = texture2D(ground, p * .019 - fl * 1.6), g3 = texture2D(ground, p * .0011 + .2); float h = g1.r * 1.0 + g2.r * .42 * (.4 + g1.r) + g3.r * .30; s += uSea.y * (vec3(.085, .05, .045) * (.35 + g2.g) + hot(h * (.92 + .10 * sin(uTime * .7 + p.x * .02)))); }
        if (uSea.z > .01) { float g = texture2D(ground, p * .0026).b * .72 + texture2D(ground, p * .011 + .4).b * .28; s += uSea.z * mix(vec3(.60, .38, .22), vec3(1.0, .82, .56), g); }
        c = mix(c, mix(s / max(.001, uSea.y + uSea.z), uLow, gone), (uSea.y + uSea.z)); }
      vec3 air = mix(uMist, uLow, .6);
      c = mix(air, c, smoothstep(.0, d.y > 0. ? .07 : .03, abs(d.y))); gl_FragColor = vec4(c, 1.); }`})}function F0(){let t=[],n=[];for(let a=0;a<=20;a++)for(let l=0;l<6;l++)t.push(a/20,l/6*Math.PI*2,0);for(let a=0;a<20;a++)for(let l=0;l<6;l++){let c=a*6+l,u=a*6+(l+1)%6;n.push(c,c+6,u,u,c+6,u+6)}let i=new _t;i.setAttribute("position",new Ye(t,3)),i.setIndex(n);let r=new nt({side:at,uniforms:{...hn,uSea:Kt.uSea,a:{value:new N},b:{value:new N},sag:{value:0},hum:{value:0},uTime:pn,thick:{value:.0065}},vertexShader:`uniform vec3 a, b; uniform float sag, hum, thick, uTime; varying vec3 vW; varying vec3 vN; varying float vT; varying float vA;
    vec3 at(float t){ vec3 p = mix(a, b, t); float k = 4. * t * (1. - t); p.y -= sag * k; vec3 d = normalize(b - a); vec3 s = normalize(cross(d, vec3(.13, 1., .07))); p += s * sin(uTime * 70. + t * 22.) * hum * k; return p; }
    void main(){ float t = position.x; vec3 p = at(t); vec3 d = normalize(at(t + .01) - at(t - .01)); vec3 s = normalize(cross(d, vec3(.13, 1., .07))); vec3 u = cross(s, d); vec3 n = s * cos(position.y) + u * sin(position.y);
      float far = distance(p, cameraPosition); p += n * max(thick, far * .0009); vW = p; vN = n; vT = t * distance(a, b); vA = position.y; gl_Position = projectionMatrix * viewMatrix * vec4(p, 1.); }`,fragmentShader:`varying vec3 vW; varying vec3 vN; varying float vT; varying float vA; uniform vec3 uSea; ${nh}
    void main(){ float fine = smoothstep(.30, .02, fwidth(vT * 34.)); float s1 = sin(vT * 210. + vA * 3.), s2 = sin(vT * 210. - vA * 3.); float weave = mix(.82, .58 + .42 * max(smoothstep(-.3, .6, s1), smoothstep(-.3, .6, s2) * .8), fine);
      float l = (.50 + .62 * max(dot(normalize(vN), uSun), 0.) + .15 * normalize(vN).y) * weave; vec3 c = mix(vec3(.80, .27, .03), vec3(1., .62, .14), clamp(l, 0., 1.)) * (l * 1.25 + .08); c = mix(c, vec3(.74, .90, 1.) * (l * .95 + .22), uSea.y); gl_FragColor = vec4(mist(c, vW, cameraPosition), 1.); }`}),o=new ot(i,r);return o.frustumCulled=!1,o.visible=!1,o}function B0(){let s=new _t;s.setAttribute("position",new Ye([-1,-1,0,3,-1,0,-1,3,0],3));let e=new nt({transparent:!0,depthTest:!1,depthWrite:!1,uniforms:{amount:{value:0},fade:{value:0},tint:hn.uMist},vertexShader:"varying vec2 vS; void main(){ vec4 c = vec4(position.xy, 0., 1.); vS = vec2((position.x + projectionMatrix[2][0]) / projectionMatrix[0][0], (position.y + projectionMatrix[2][1]) / projectionMatrix[1][1]); gl_Position = c; }",fragmentShader:`uniform float amount, fade; uniform vec3 tint; varying vec2 vS;
    void main(){ float r = atan(length(vS)); float a = smoothstep(mix(1.1, .48, amount), mix(1.3, .86, amount), r) * min(1., amount * 3.) * .92; vec3 c = mix(vec3(.02, .025, .04), tint, fade); gl_FragColor = vec4(c, max(a, fade)); }`}),t=new ot(s,e);return t.frustumCulled=!1,t.renderOrder=999,t.visible=!1,t}function $d(s,e,t,n){let i=document.createElement("canvas");i.width=s,i.height=e;let r=new wa(i);r.colorSpace=Bn,r.generateMipmaps=!0,r.minFilter=Xn,r.anisotropy=4;let o=new ot(new Jt(t,t*e/s),new nt({transparent:!0,uniforms:{map:{value:r}},vertexShader:"varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }",fragmentShader:"uniform sampler2D map; varying vec2 vUv; void main(){ gl_FragColor = texture2D(map, vUv); if (gl_FragColor.a < .02) discard; }"}));return o.redraw=(...a)=>{let l=i.getContext("2d");l.clearRect(0,0,s,e),n(l,s,e,...a),r.needsUpdate=!0},o}function jd(s,e){return new nt({transparent:!0,depthWrite:!1,side:e?at:Un,uniforms:{map:{value:s},uSun:{value:th}},vertexShader:"varying vec2 vUv; varying vec3 vN; void main(){ vUv = uv; vN = normalize(mat3(modelMatrix) * normal); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }",fragmentShader:`uniform sampler2D map; uniform vec3 uSun; varying vec2 vUv; varying vec3 vN; void main(){ vec4 t = texture2D(map, vUv); ${e?"float l = .85; float a = t.a * .55;":"float l = smoothstep(-.12, .75, dot(normalize(vN), uSun)); float a = smoothstep(-.02, .5, l) * .80;"} vec3 k = mix(vec3(dot(t.rgb, vec3(.33))), t.rgb, .45); gl_FragColor = vec4(mix(vec3(.40, .53, .74), k * .92, .46) * (.45 + .62 * l), a * .86); }`})}function O0(){return new nt({transparent:!0,depthWrite:!1,polygonOffset:!0,polygonOffsetFactor:-2,polygonOffsetUnits:-4,vertexShader:"varying vec2 vUv; void main(){ vUv = uv * 2. - 1.; gl_Position = projectionMatrix * viewMatrix * modelMatrix * instanceMatrix * vec4(position, 1.); }",fragmentShader:"varying vec2 vUv; void main(){ float r = length(vUv); gl_FragColor = vec4(.03, .05, .04, .62 * smoothstep(1., .1, r)); }"})}function z0(){return new nt({side:at,uniforms:{...hn,uTime:pn},vertexShader:"uniform float uTime; varying vec3 vW; varying float vL; void main(){ vec3 p = position; float ph = instanceMatrix[3].x * 2.3 + instanceMatrix[3].y * 1.7; float beat = sin(uTime * 9. + ph) * smoothstep(-.4, .5, sin(uTime * .9 + ph)); p.y += abs(p.z) * beat * .75; vec4 w = modelMatrix * instanceMatrix * vec4(p, 1.); vW = w.xyz; vL = .72 + .28 * beat * sign(p.z); gl_Position = projectionMatrix * viewMatrix * w; }",fragmentShader:`varying vec3 vW; varying float vL; ${nh} void main(){ gl_FragColor = vec4(mist(vec3(.93, .92, .90) * vL, vW, cameraPosition), 1.); }`})}function k0(){return new nt({transparent:!0,depthWrite:!1,side:at,uniforms:{k:{value:0}},vertexShader:"varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * viewMatrix * instanceMatrix * vec4(position, 1.); }",fragmentShader:"uniform float k; varying vec2 vUv; void main(){ float a = smoothstep(0., .35, vUv.x) * smoothstep(1., .5, vUv.x) * (1. - abs(vUv.y * 2. - 1.)); gl_FragColor = vec4(1., 1., 1., a * k * .5); }"})}function V0(){return new nt({transparent:!0,depthWrite:!1,blending:Ds,uniforms:{uTime:pn,uGlow:Kt.uGlow},vertexShader:"uniform float uTime; varying vec2 vP; varying float vS; void main(){ vP = position.xy * 2.; vec4 c = modelMatrix * instanceMatrix * vec4(0., 0., 0., 1.); vS = fract(c.x * 1.37 + c.z * 2.11); c.y += .25 + .35 * sin(uTime * .7 + vS * 20.) + vS * .8; c.x += .4 * sin(uTime * .5 + vS * 31.); c = viewMatrix * c; c.xy += position.xy * (.34 + .55 * vS); gl_Position = projectionMatrix * c; }",fragmentShader:"uniform float uGlow, uTime; varying vec2 vP; varying float vS; void main(){ float r = length(vP); if (r > 1.) discard; float a = pow(1. - r, 3.) + smoothstep(.16, .05, r); vec3 c = mix(vec3(.25, .95, .85), vec3(.55, .60, 1.), step(.6, vS)); gl_FragColor = vec4(c * a * uGlow * 1.5 * (.65 + .35 * sin(uTime * 1.6 + vS * 40.)), 1.); }"})}function H0(){return new nt({transparent:!0,depthWrite:!1,blending:Cc,blendEquation:us,blendSrc:Pc,blendDst:za,uniforms:{uTime:pn,vel:{value:new N},col:{value:new tt},size:{value:.05},streak:{value:1},amount:{value:0}},vertexShader:"attribute vec4 seed; uniform float uTime, size, streak; uniform vec3 vel; varying vec2 vP; varying float vA; void main(){ vP = position.xy * 2.; vec3 b = vec3(34., 22., 34.); vec3 wob = vec3(sin(uTime * 1.3 + seed.w * 40.), sin(uTime * 1.1 + seed.w * 70.), cos(uTime * .9 + seed.w * 50.)) * .5; vec3 p = mod(seed.xyz * b + vel * (.6 + .8 * seed.w) * uTime + wob - cameraPosition, b) - b * .5 + cameraPosition; vec4 c = viewMatrix * vec4(p, 1.); float d = -c.z; vA = smoothstep(17., 9., length(p - cameraPosition)) * smoothstep(.4, 1.6, d); float s = size * (.5 + seed.w); c.xy += position.xy * vec2(s * streak, s); gl_Position = projectionMatrix * c; }",fragmentShader:"uniform vec4 col; uniform float amount; varying vec2 vP; varying float vA; void main(){ float r = dot(vP, vP); if (r > 1.) discard; float a = (1. - r) * (1. - r) * vA * amount; gl_FragColor = vec4(col.rgb * a * mix(1.6, col.a, step(.01, col.a)), a * col.a); }"})}function G0(){return new nt({transparent:!0,depthWrite:!1,side:at,blending:Ds,uniforms:{uTime:pn,uBlaze:Kt.uBlaze},vertexShader:"varying vec2 vUv; varying vec3 vW; void main(){ vUv = uv; vec4 w = modelMatrix * instanceMatrix * vec4(position, 1.); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }",fragmentShader:"uniform float uTime, uBlaze; varying vec2 vUv; varying vec3 vW; void main(){ float x = abs(vUv.x * 2. - 1.); float a = pow(1. - x, 1.6) * smoothstep(0., .25, vUv.y) * smoothstep(1., .9, vUv.y) * (.8 + .2 * sin(uTime * .6 + vW.x)) * (.75 + .25 * sin(vUv.x * 30. + uTime * .2)); gl_FragColor = vec4(vec3(1., .74, .40) * a * .34 * uBlaze, 1.); }"})}var mn=(s,e,t,n)=>new tt(s,e,t,n),ms=`uniform vec3 uMist, uMistSun, uLow, uSun; uniform float uDense;
vec4 air(vec3 w, vec3 eye){ vec3 v = w - eye; float d = length(v); float f = (1. - exp(-pow(d * uDense, 1.5))) * .9; float low = smoothstep(-30., -84., w.y) * smoothstep(8., 60., d); vec3 a = mix(uMist, uMistSun, pow(max(dot(v / max(d, .001), uSun), 0.), 6.)); return vec4(a * f * (1. - low) + uLow * low, (1. - f) * (1. - low)); }`;function W0(s,e,t,{far:n=!1,cave:i=!1}={}){let r={};return n&&(r.FAR=1),i&&(r.CAVE=1),r.NEAR=i?"1.":".62",new nt({defines:r,uniforms:{...hn,...Kt,uTime:pn,map:s,nmap:e,chips:Wo,uClose:pl,ground:ml,...i?{uA:Gs.uA,uB:Gs.uB,uBorder:Gs.uBorder}:{uR:{value:yn[t].rock}}},vertexShader:`${sh} ${ms} varying vec2 vUv; varying vec3 vW, vN; varying vec4 vF; varying float vBig;
    void main(){ vUv = uv; vN = normal; vBig = clamp(length(instanceMatrix[0].xyz), 1., 4.); vec4 w = modelMatrix * instanceMatrix * vec4(position, 1.); if (uHeat > 0.) w.xyz = shiver(w.xyz, cameraPosition); vW = w.xyz; vF = air(vW, cameraPosition); gl_Position = projectionMatrix * viewMatrix * w; }`,fragmentShader:`uniform sampler2D map, nmap, chips, ground; uniform float uGlow, uTime, uClose; uniform vec3 uLit, uShade, uSun, uMist; varying vec2 vUv; varying vec3 vW, vN; varying vec4 vF; varying float vBig; ${ih}
    #ifdef CAVE
      uniform vec4 uA[6], uB[6]; uniform float uBorder;
    #else
      uniform vec4 uR[6];
    #endif
    void main(){
      vec4 A = texture2D(map, vUv); vec3 c = A.rgb; float L0 = dot(c, vec3(.33));
      #ifdef FAR
        vec3 k = normalize(vN); float hi = .6;
      #else
        vec4 B = texture2D(nmap, vUv); vec3 k = normalize(B.rgb * 2. - 1.); float hi = B.a;
      #endif
      vec3 eye = cameraPosition - vW; float far = length(eye); vec3 v = eye / far;
      vec3 Wx = dFdx(vW), Wy = dFdy(vW);
      #ifdef CAVE
        float side = smoothstep(-14., 14., vW.x - uBorder + sin(vW.y * .7) * 3. + sin(vW.z * .5 + vW.y * .3) * 4.);          // which biome does this bit of stone stand in?
        vec4 R = mix(uA[0], uB[0], side), K = mix(uA[1], uB[1], side), F = mix(uA[2], uB[2], side), G = mix(uA[3], uB[3], side), D = mix(uA[4], uB[4], side), U = mix(uA[5], uB[5], side);
        float inside = smoothstep(.42, .10, L0), teal = smoothstep(.02, .14, min(c.g, c.b) - c.r); c = mix(c, vec3(L0), teal * .9);
      #else
        vec4 R = uR[0], K = uR[1], F = uR[2], G = uR[3], D = uR[4], U = uR[5]; const float inside = 0., teal = 0.;
      #endif
      float moss = smoothstep(.02, .09, c.g - max(c.r, c.b)); vec3 stone = mix(vec3(L0), c, R.w) * R.rgb; c = mix(stone, mix(K.rgb * (.25 + 1.7 * L0), c, D.w), moss);          // the stone's own colour; moss stays only where it can live
      #ifdef FAR
        float near = vBig > 1.3 ? 300. : 0.;          // far away only the giants need it
      #else
        float near = uClose * NEAR * vBig;
      #endif
        if (far < near) {          // close up: broken stone laid over the sculpted shape, from whichever side faces it best
          vec3 a = abs(vN); a.x += (hi - .5) * .14; vec2 q, qx, qy; vec3 T = vec3(1., 0., 0.), U2 = vec3(0., 1., 0.); if (a.y > max(a.x, a.z)) { q = vW.xz; qx = Wx.xz; qy = Wy.xz; U2 = vec3(0., 0., 1.); } else if (a.x > a.z) { q = vW.zy; qx = Wx.zy; qy = Wy.zy; T = vec3(0., 0., 1.); } else { q = vW.xy; qx = Wx.xy; qy = Wy.xy; }
          float fit = .112 / vBig; q *= fit; qx *= fit; qy *= fit; vec3 o = vW / vBig; float t = 9. + 1.9 * (sin(o.x * .31 + o.z * .17) + sin(o.y * .37 - o.z * .29 + 1.3) + sin(o.z * .23 + o.x * .13 + 4.)), i = floor(t), fr = t - i; vec2 o0 = fract(i * vec2(.731, .427)), o1 = fract((i + 1.) * vec2(.731, .427));          // the picture jumps to another spot every few metres, so it never repeats
          vec4 s; if (fr < .32) s = textureGrad(chips, q + o0, qx, qy); else if (fr > .68) s = textureGrad(chips, q + o1, qx, qy); else { vec4 s0 = textureGrad(chips, q + o0, qx, qy), s1 = textureGrad(chips, q + o1, qx, qy); s = mix(s0, s1, smoothstep(.40, .60, fr + (s1.a - s0.a) * .22)); }
          float worn = sin(o.x * .83 + sin(o.y * .61) * 2.) * sin(o.z * .71 + sin(o.x * .47) * 2.) * sin(o.y * .93 + 1.) + (s.b - .53) * 1.6, m = smoothstep(near, near * .5, far) * mix(.34, 1., smoothstep(-.28, .22, worn)); vec3 k0 = k;          // some of it is broken, some of it is worn smooth
          k = normalize(k + (T * (s.r - .5) + U2 * (s.g - .5)) * 2.1 * m);
          c *= mix(1., (.40 + 1.1 * s.a) * (.70 + .56 * s.b), m * .9); c *= clamp((.60 + .75 * max(dot(k, uSun), 0.) + .12 * k.y) / (.60 + .75 * max(dot(k0, uSun), 0.) + .12 * k0.y), .55, 1.6); hi = mix(hi, hi * .6 + s.a * .4, m); }
      #ifdef CAVE
        c = mix(c, sqrt(max(c, 0.)) * D.rgb, inside * .74); float relief = .50 + .62 * max(dot(k, v), 0.) + .22 * k.y; c *= mix(1., relief * mix(.62, 1.22, smoothstep(.25, .75, hi)) * (1. - .45 * A.a), inside);          // no black holes inside caves: your eyes get used to the dark. Bumps catch the light from where you look
      #endif
      float cover = smoothstep(.38, .70, k.y + (.55 - hi) * .55) * K.w;          // sand, ash and snow gather on ledges and in hollows
      if (F.w > .01) c *= 1. + F.w * (1. - cover) * (sin(vW.y * 1.7 + L0 * 5.) * .6 + sin(vW.y * 5.3 + hi * 4.) * .4) * vec3(.10, .15, .19);
      c = mix(c, K.rgb * (.34 + 1.35 * sqrt(L0)), cover);
      float day = smoothstep(.16, .50, dot(c, vec3(.33))), lit = smoothstep(.20, .50, L0); c *= mix(mix(uShade, uLit, day), vec3(1.), inside * .5);
      // the glint: sun off the edges, sky off the slopes that turn away from you
      float gl = pow(max(dot(normalize(v + uSun), k), 0.), mix(14., 46., F.z)) * lit * mix(.20, .55, F.z), rim = pow(1. - max(dot(v, k), 0.), 4.); c += uLit * gl * (1. - .5 * cover) + uMist * rim * (.05 + .22 * L0) * (1. - .7 * inside);
      if (F.z > .01) { float ice = F.z * (1. - cover) * smoothstep(.75, .1, k.y); c = mix(c, vec3(.36, .60, .80) * (.35 + 1.3 * L0), ice * .45) + ice * vec3(.45, .70, .90) * rim * .6; }
      float beat = .82 + .18 * sin(uTime * .9 + vW.x * .13 + vW.y * .21); c += U.rgb * (.18 + .82 * smoothstep(.25, -.75, k.y)) * (.30 + 1.1 * L0) * (1. - .6 * inside);          // light thrown up from what lies below
      #ifdef CAVE
        c += G.rgb * inside * (.03 + .22 * smoothstep(.2, -.8, k.y) * mix(.5, 1.3, hi) + .45 * teal) * mix(1., beat, F.y) * mix(.6, 1.15, F.y + uGlow * .4);
      #endif
      if (F.x > .01) {          // lava shows in the deepest cracks, most of it low down
        float low = mix(.10, 1., smoothstep(22., -16., vW.y + 9. * sin(vW.x * .11 + vW.z * .07)) * .85 + .15 * inside), h = smoothstep(.22, .9, A.a) * low + smoothstep(.42, .12, hi) * low * .5;
        c *= 1. - .35 * F.x * smoothstep(.0, .5, h); c += hot(h) * F.x * beat * (1. - cover * .4) * smoothstep(300., 60., far); }
      #ifdef CAVE
      if (G.w > .01) { float floorK = smoothstep(.50, .72, vN.y) * smoothstep(.56, .34, dot(texture2D(map, vUv, 4.5).rgb, vec3(.33))) * G.w;          // a cave floor that runs with lava: darker than the sea below, so you can see where the island ends
        if (floorK > .01) { vec2 p = vW.xz * .055; vec2 fl = vec2(uTime * .012, sin(uTime * .05) * .03); vec4 g1 = texture2D(ground, p + fl), g2 = texture2D(ground, p * 2.7 - fl * 1.7 + .3); float h = g1.r * .62 + g2.r * .30; c = mix(c, vec3(.15, .125, .12) * (.35 + g2.g) + hot(h * beat), floorK); } }
      #endif
      c = mix(c, .72 + .30 * (1. - exp(-(c - .72) * 3.)), step(.72, c));          // bright stone levels off softly instead of burning out to white
      gl_FragColor = vec4(c * vF.a + vF.rgb, 1.); }`})}function wr(s,{leaf:e=!1,sway:t=1,card:n=!1}={}){let i={};return e&&(i.LEAF=1),n&&(i.CARD=1),new nt({defines:i,side:at,vertexColors:!0,uniforms:{...hn,...Kt,uTime:pn,map:s,uSway:{value:t},uDark:{value:yn.map(r=>r.rock[5])}},vertexShader:`${sh} ${ms} uniform float uSway, uGlow; uniform vec3 uLit, uShade; uniform vec4 uDark[6]; varying vec2 vUv; varying vec3 vL, vG; varying vec4 vF;
    #ifdef HOLES
      attribute vec4 holeA; attribute vec3 holeB;
    #endif
    void main(){ vUv = uv; float seen = instanceMatrix[0][3]; int b = int(instanceMatrix[1][3] + .5); mat3 M = mat3(instanceMatrix); vec3 o = instanceMatrix[3].xyz, toO = o - cameraPosition; float d0 = length(toO);
      vec3 p = M * position * (1. - smoothstep(seen * .86, seen, d0)), N = normalize(M * normal);          // it grows as you come closer, instead of popping up
      float h = max(p.y, 0.); p.x += sin(uTime * 1.1 + o.x * .3 + o.z * .2) * .0022 * h * h * uSway; p.z += cos(uTime * .8 + o.z * .3) * .0016 * h * h * uSway;
      #ifdef LEAF
        p += vec3(sin(uTime * 4.3 + p.x * 2. + o.z), sin(uTime * 3.7 + p.z * 2.), cos(uTime * 4. + p.y * 2.)) * .018 * uSway;
      #endif
      vec3 w = o + p; if (uHeat > 0.) w = shiver(w, cameraPosition);
      #ifdef LEAF
        float s = dot(N, uSun) * .5 + .5; vec3 L = uLit * (s * s * 1.45 + .25 * pow(max(dot(normalize(w - cameraPosition), uSun), 0.), 4.)) + uShade * (.50 + .14 * N.y); vL = mix(color.rgb, vec3(1.), .26) * L * 1.35;
      #else
        vec3 L = uLit * max(dot(N, uSun), 0.) * 1.15 + uShade * (.52 + .20 * N.y); vL = mix(color.rgb, vec3(1.), .18) * (L + uDark[b].rgb * max(-N.y + .15, 0.) * .9) * 1.15;
      #endif
      #ifdef CARD
        vL = uLit * 1.15 + uShade * .70;
      #endif
      vG = color.a * (.10 + 1.7 * uGlow) * vec3(.34, .72, 1.) * (.85 + .15 * sin(uTime * 1.2 + o.x)); vF = air(w, cameraPosition); gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.);
      #ifdef HOLES
        if (holeA.w > 0.) { vec3 ab = holeB - holeA.xyz; float t = clamp(dot(w - holeA.xyz, ab) / max(dot(ab, ab), .0001), 0., 1.); if (distance(w, holeA.xyz + ab * t) < holeA.w) gl_Position = vec4(0. / 0.); }          // the hole you tore through the crown
      #endif
    }`,fragmentShader:`uniform sampler2D map; uniform float uGlow; varying vec2 vUv; varying vec3 vL, vG; varying vec4 vF;
    void main(){ vec4 t = texture2D(map, vUv);
      #ifdef LEAF
        if (t.a < .36) discard;
      #endif
      vec3 c = t.rgb * vL + vG * (.25 + dot(t.rgb, vec3(.45)));
      #ifdef CARD
        float pale = smoothstep(.30, .80, dot(t.rgb, vec3(.33))); c *= mix(1.25, .46, pale);          // far trees: leaves a little lighter, pale bark much darker, so they match the near ones
      #endif
      c = mix(c, .66 + .30 * (1. - exp(-(c - .66) * 3.)), step(.66, c)); gl_FragColor = vec4(c * vF.a + vF.rgb, 1.); }`})}var s1=[[mn(.13,.19,.06,1),mn(.52,.6,.22,1),mn(.78,.5,.56,1)],[mn(.34,.25,.13,1),mn(.86,.7,.4,1),mn(.98,.88,.66,1)],[mn(.1,.09,.09,1),mn(.3,.24,.22,1),mn(.6,.2,.1,1)],[mn(.5,.55,.6,1),mn(.8,.88,.95,1),mn(1,1,1,1)],[mn(.06,.13,.05,1),mn(.3,.5,.17,1),mn(.62,.72,.36,1)],[mn(.03,.07,.09,1),mn(.13,.34,.36,1),mn(.3,.75,.8,1)]];function Qd(s,e,t,n,i){let r=[],o=[],a=[],l=i,c=()=>(l=l*16807%2147483647)/2147483647;for(let h=0;h<s;h++){let f=c()*6.283,d=Math.sqrt(c())*.62,m=Math.cos(f)*d,x=Math.sin(f)*d,p=c()*6.283,g=t*(.55+c()*.6)*(1-d*.35),y=e*(.7+c()*.6),S=.25+c()*.5,_=Math.cos(p),w=Math.sin(p),b=r.length/3,v=c()<n?1:0;for(let[M,A]of[[0,1],[.5,v?.35:.8]]){let T=S*M*M*g;r.push(m+_*T-w*y*A,g*M,x+w*T+_*y*A,m+_*T+w*y*A,g*M,x+w*T-_*y*A),o.push(M,v,M,v)}if(r.push(m+_*S*g,g*.96,x+w*S*g),o.push(1,v),a.push(b,b+1,b+2,b+1,b+3,b+2,b+2,b+3,b+4),v){let M=r.length/3,A=m+_*S*g*.8,T=x+w*S*g*.8;r.push(A-w*y*.95,g*.92,T+_*y*.95,A+w*y*.95,g*.92,T-_*y*.95,A+_*.1,g*1.28,T+w*.1,A,g*.66,T),o.push(1,2,1,2,1,2,1,2),a.push(M,M+1,M+2,M,M+3,M+1)}}let u=new _t;return u.setAttribute("position",new Ye(r,3)),u.setAttribute("blade",new Ye(o,2)),u.setIndex(a),u}function X0(){return new nt({side:at,uniforms:{...hn,...Kt,uTime:pn,uC:{value:s1.flat()},uYou:{value:new N}},vertexShader:`${ms} uniform float uTime, uGlow; uniform vec3 uLit, uShade, uYou; uniform vec4 uC[18]; attribute vec2 blade; varying vec3 vC; varying vec4 vF;
    void main(){ float seen = instanceMatrix[0][3]; int b = int(instanceMatrix[1][3] + .5) * 3; vec3 o = instanceMatrix[3].xyz; float d0 = distance(o, cameraPosition); vec3 p = mat3(instanceMatrix) * position * (1. - smoothstep(seen * .8, seen, d0)), w = o + p; float t = blade.x, k = t * t;
      float gust = sin(uTime * 1.5 + w.x * .22 + w.z * .13) * .5 + sin(uTime * 2.7 + w.x * .6) * .25 + .35; w.x += gust * .16 * k; w.z += cos(uTime * 1.9 + w.z * .5) * .06 * k;
      vec3 away = w - uYou; float near = smoothstep(1.6, .2, length(away)); w.xz += normalize(away.xz + .001) * near * .5 * k; w.y -= near * .25 * k;          // it bends out of your way
      float v = fract(sin(dot(o.xz, vec2(12.9, 78.2))) * 437.5); vec3 c = mix(uC[b].rgb, uC[b + 1].rgb, t * (.75 + .5 * v)); c = mix(c, uC[b + 2].rgb, step(1.5, blade.y) * (.6 + .4 * v)); c *= mix(vec3(1.08, 1., .86), vec3(.90, 1.02, 1.05), v);
      vC = c * (uLit * (.50 + .35 * t) + uShade * (.30 + .12 * t)) * (.82 + .36 * gust * t) + c * uGlow * step(1.5, blade.y) * .9; vF = air(w, cameraPosition); gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }`,fragmentShader:"varying vec3 vC; varying vec4 vF; void main(){ gl_FragColor = vec4(vC * vF.a + vF.rgb, 1.); }"})}function q0(s){let e=[],t=[],n=[];for(let a=0;a<s;a++)for(let l=0;l<=20;l++)for(let c=0;c<=6;c++)if(e.push(c/6-.5,-Math.pow(l/20,1.5),a),t.push(c/6,Math.pow(l/20,1.5)),c<6&&l<20){let u=a*7*21+l*7+c;n.push(u,u+6+1,u+1,u+1,u+6+1,u+6+2)}let o=new _t;return o.setAttribute("position",new Ye(e,3)),o.setAttribute("uv",new Ye(t,2)),o.setIndex(n),o}function Y0(s,e){return new nt({defines:{KIND:e},transparent:!0,depthWrite:e===1,side:at,uniforms:{...hn,...Kt,uTime:pn,map:s},vertexShader:`${ms} uniform float uTime; varying vec2 vUv; varying vec4 vF; varying vec3 vS; varying float vLay, vEdge; void main(){ vec3 sx = instanceMatrix[0].xyz, sy = instanceMatrix[1].xyz, sz = instanceMatrix[2].xyz, o = instanceMatrix[3].xyz; float W = length(sx), L = length(sy), l = position.z, d = uv.y * L, seed = fract(sin(dot(o.xz, vec2(12.9, 78.2))) * 437.5);
      #if KIND == 1
        float out_ = .35 * sqrt(d) * smoothstep(0., 3., d) + .55 * cos((uv.x - .5) * 3.14159) * (1. - .35 * uv.y), fan = 1. - .30 * smoothstep(0., .5, uv.y) + .09 * sin(d * .35 + uTime * .4 + seed * 9.) + .05 * sin(d * .9); float T = d * .11;
      #else
        float out_ = (.62 - .14 * l) * sqrt(d) + l * .18, fan = (1. + .022 * d) * (1. - .22 * l); float T = sqrt(d * .22);
      #endif
      vec3 w = o + sx * position.x * fan + sy / L * (-d) + sz / max(length(sz), .001) * out_; w += sx / W * sin(d * .25 + seed * 20. + l * 2.) * .03 * d * .3; vUv = vec2(uv.x * W * .24 + seed * 7. + l * .37, T); vS = vec3(uv.x, uv.y, d); vLay = l; vF = air(w, cameraPosition); gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }`,fragmentShader:`uniform sampler2D map; uniform vec3 uLit, uShade; uniform float uTime; varying vec2 vUv; varying vec4 vF; varying vec3 vS; varying float vLay; ${ih}
    void main(){ float ex = min(vS.x, 1. - vS.x) * 2.;
      #if KIND == 0
        float t = vUv.y - uTime * .46, sw = sin(t * 4. + vS.x * 3.) * .015; vec4 a = texture2D(map, vec2(vUv.x * 1.1 + sw, t * 2.2)), f = texture2D(map, vec2(vUv.x * .9 + .13 + sw, t * .55 + .5)), b = texture2D(map, vec2(vUv.x * 2.1 + .31, t * .95 + .2));
        float body = f.g * .46 + b.g * .26 + a.r * .28, tear = f.b * .6 + b.b * .4, e = smoothstep(.0, .46, ex + (tear - .5) * .6), thin = mix(.22, .60, vS.y), al = e * smoothstep(thin - .22, thin + .20, body * .75 + tear * .30) * (1. - smoothstep(.70, 1., vS.y)) * mix(.45, .94, smoothstep(0., 3., vS.z));
        vec3 w = mix(vec3(.66, .78, .82), vec3(1.), smoothstep(.34, .60, body)), L = uLit * .80 + uShade * .26; L = mix(vec3(dot(L, vec3(.33))), L, .55); gl_FragColor = vec4(w * L * vF.a + vF.rgb, al * (1. - .25 * vLay));
      #elif KIND == 1
        float t = vUv.y - uTime * .085; vec4 a = texture2D(map, vec2(vUv.x * .7 + sin(t * 5.) * .02, t * .34)), b = texture2D(map, vec2(vUv.x * 1.6 + .4, t * .62 + .3)); float crust = smoothstep(.47, .30, a.g * .6 + b.g * .4) * .9 + .5 * smoothstep(.30, .0, ex), h = (.66 + .50 * smoothstep(.1, 1., ex)) * (1. - .72 * min(crust, 1.)) + (b.r - .5) * .35;
        vec3 c = mix(vec3(.13, .07, .06), hot(clamp(h, 0., 1.25)), smoothstep(.08, .40, h)); gl_FragColor = vec4(c * max(vF.a, .55) + vF.rgb * .6, 1.);
      #else
        float t = vUv.y - uTime * .5; vec4 a = texture2D(map, vec2(vUv.x * 1.6, t)), b = texture2D(map, vec2(vUv.x * 3.7 + .31, t * 1.7 + .2)); float body = a.r * .5 + b.r * .5, e = smoothstep(.0, .5, ex + (a.b - .5) * .5); gl_FragColor = vec4(mix(vec3(.70, .48, .27), vec3(1., .86, .60), body) * uLit * vF.a + vF.rgb, e * smoothstep(.30, .72, body + a.b * .25) * (1. - smoothstep(.6, 1., vS.y)) * .78);
      #endif
    }`})}function K0(){return new nt({transparent:!0,depthWrite:!1,uniforms:{...hn,...Kt,uTime:pn},vertexShader:`${ms} uniform float uTime; varying vec2 vP; varying vec4 vF; varying float vK, vA; void main(){ vec3 o = instanceMatrix[3].xyz; float s = length(instanceMatrix[0].xyz), t = fract(uTime * .16 + fract(o.x * .37 + o.z * .71)); vK = instanceMatrix[1][3]; vP = position.xy * 2.; vec4 c = viewMatrix * vec4(o + vec3(0., (vK > .5 ? 0. : -t * s * .5), 0.), 1.); c.xy += position.xy * s * (vK > .5 ? 1. : .6 + t * .8); vA = vK > .5 ? .30 : sin(t * 3.14) * .34; vF = air(o, cameraPosition); gl_Position = projectionMatrix * c; }`,fragmentShader:"uniform vec3 uLit; varying vec2 vP; varying vec4 vF; varying float vK, vA; void main(){ float r = dot(vP, vP); if (r > 1.) discard; float a = (1. - r) * (1. - r) * vA; vec3 c = vK > .5 ? vec3(1., .33, .05) : vec3(.95, .98, 1.) * uLit; gl_FragColor = vec4(c * vF.a + vF.rgb * (vK > .5 ? .2 : 1.), a); }"})}function Z0(s,e){return new nt({uniforms:{...hn,...Kt,a:s,b:e},vertexShader:"varying vec2 vUv; varying vec3 vN, vW; void main(){ vUv = uv; vec4 w = modelMatrix * vec4(position, 1.); vW = w.xyz; vN = normalize(mat3(modelMatrix) * normal) * sign(determinant(mat3(modelMatrix))); gl_Position = projectionMatrix * viewMatrix * w; }",side:at,fragmentShader:`uniform sampler2D a, b; uniform vec3 uLit, uShade, uSky, uLow, uSun, uMist, uSea; varying vec2 vUv; varying vec3 vN, vW;
    void main(){ vec4 A = texture2D(a, vUv), B = texture2D(b, vUv); vec3 v = normalize(cameraPosition - vW), n = normalize(vN); if (dot(n, v) < 0.) n = -n; vec3 q0 = dFdx(vW), q1 = dFdy(vW); vec2 s0 = dFdx(vUv), s1 = dFdy(vUv); vec3 c1 = cross(q1, n), c0 = cross(n, q0), T = c1 * s0.x + c0 * s1.x, Bt = c1 * s0.y + c0 * s1.y; float d = max(dot(T, T), dot(Bt, Bt)), sc = d == 0. ? 0. : inversesqrt(d); vec2 m = B.xy * 2. - 1.; n = normalize(T * sc * m.x + Bt * sc * m.y + n * .9);
      float rough = A.a, metal = B.b, ao = B.a, sun = max(dot(n, uSun), 0.), nh = max(dot(normalize(v + uSun), n), 0.), p = mix(220., 6., rough); vec3 R = reflect(-v, n), up = mix(uMist, uSky, smoothstep(.0, .6, R.y)), env = mix(uLow * (.35 + .9 * uSea.y), up, smoothstep(-.12, .10, R.y)) * mix(.62, 1.15, smoothstep(.0, .18, abs(R.y - .05))); vec3 f0 = mix(vec3(.05), A.rgb * 1.5, metal);
      float fr = pow(1. - max(dot(n, v), 0.), 5.); vec3 c = A.rgb * (1. - metal * .9) * (uLit * sun * .95 + uShade * (.42 + .20 * n.y)) + (f0 + fr * .35 * (1. - rough)) * env * mix(1., .45, rough) + f0 * uLit * pow(nh, p) * (p + 8.) * .018 * sun; gl_FragColor = vec4(c * ao, 1.); }`})}var De=N,gs=dt,Tr=new De(0,1,0),Vn=(s,e,t)=>Math.min(t,Math.max(e,s)),rh=(s,e,t)=>s+(e-s)*t,Er=(s,e,t)=>{let n=Vn((t-s)/(e-s),0,1);return n*n*(3-2*n)},kn=(s,e)=>s+Math.random()*(e-s),Ct={closeGap:3.8,slowGap:9,fastGap:42,calm:7,first:600,every:600,rest:9,topSpeed:42,strength:42,runFor:2.6,rockLove:.85,closing:2.2,openBefore:.5,openAfter:.18,keepAway:2,gas:30},ep=[["SideBite","head",1.167,2.167,[13.63,3.28,-1.93],4.03],["RisingBite","head",1.292,2.292,[-.84,17.59,-.96],3.95],["DropBite","head",1.25,2.25,[3.4,.33,-8.06],4.24],["ClawRake","handL",1.125,2.083,[-5.55,1.45,.61],3.38],["ClawSlam","handR",1.333,2.458,[2.14,.33,-2.3],3.8],["HornScythe","head",1.208,2.208,[-12.23,4.19,-3.83],3.84],["TailWhip","bell",1.333,2.417,[18.52,3.73,36.13],4.42],["BellHammer","bell",1.542,2.75,[-4.92,13.66,8.92],3.08],["WingSlash","wingHandR",1.208,2.208,[10,-3.6,1.78],4.47],["RoarBlast","head",1.458,2.667,[-4.12,4.81,-14.1],6.5],["CoilTrap","bell",1.667,2.833,[-1.6,8.31,11.52],4.71],["CorkDrill","head",1.417,2.5,[-3.61,4.1,-13.62],3.71]].map(([s,e,t,n,i,r])=>({name:s,joint:e,hit:t,long:n,you:new De(...i),atHit:r})),Yi=new De(0,3.5,5.12),tp=12.6,np=.35,ip=5,Ar={uLamp:{value:new De},uLampC:{value:new De},uFill:{value:0}};function r1(s,e,t,n){return new nt({defines:n?{HAIR:1}:{},side:at,uniforms:{...hn,...Kt,...Ar,uTime:pn,map:s,nmap:e,wing:t},vertexShader:`${ms}
    #include <skinning_pars_vertex>
    varying vec2 vUv; varying vec3 vW, vN; varying vec4 vF; varying float vNew;
    #ifndef HAIR
      attribute vec4 _part;
    #endif
    void main(){ vUv = uv; vNew = 0.;
      #ifndef HAIR
        vNew = _part.x;
      #endif
      // each point is pulled by up to four joints. The joints already know where they are in the world
      mat4 B = skinWeight.x * getBoneMatrix(skinIndex.x) + skinWeight.y * getBoneMatrix(skinIndex.y) + skinWeight.z * getBoneMatrix(skinIndex.z) + skinWeight.w * getBoneMatrix(skinIndex.w);
      vec3 w = (B * vec4(position, 1.)).xyz; vW = w; vN = mat3(B) * normal; vF = air(w, cameraPosition); gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }`,fragmentShader:`uniform sampler2D map, nmap, wing; uniform vec3 uLit, uShade, uSun, uMist, uLamp, uLampC; uniform float uGlow, uFill; varying vec2 vUv; varying vec3 vW, vN; varying vec4 vF; varying float vNew;
    void main(){ vec3 N = normalize(vN), v = normalize(cameraPosition - vW), L;
      #ifdef HAIR
        vec4 t = texture2D(map, vUv); if (t.a < .38) discard; vec3 c = t.rgb * 1.12; float through = .35; if (dot(N, v) < 0.) N = -N;
      #else
        vec2 dx = dFdx(vUv), dy = dFdy(vUv); vec3 px = dFdx(vW), py = dFdy(vW); vec3 c; float through = 0.;
        if (vNew > .5) { c = texture2D(wing, vUv).rgb; through = vUv.y < .625 ? .85 : 0.; if (!gl_FrontFacing) N = -N; }
        else { c = texture2D(map, vUv).rgb; if (!gl_FrontFacing) N = -N; vec3 b = texture2D(nmap, vUv).xyz * 2. - 1.;          // the fine bumps: scales, creases, fur
          float d = dx.x * dy.y - dx.y * dy.x; if (abs(d) > 1e-12) { vec3 T = (px * dy.y - py * dx.y) / d, B = (py * dx.x - px * dy.x) / d; T = normalize(T - N * dot(N, T)); B = normalize(B - N * dot(N, B)); N = normalize(N * b.z + T * b.x + B * b.y); } }
      #endif
      float s = dot(N, uSun), lit = max(s, 0.) + through * max(-s, 0.) * .75;          // thin skin and hair let the sun through from behind
      L = uLit * (lit * 1.02 + .08) + uShade * (.52 + .24 * N.y) + uFill * vec3(.16, .18, .21) * max(dot(N, v), 0.);
      if (through > .5) c *= mix(vec3(1.), vec3(1.06, .90, .84), step(s, 0.) * .8);
      vec3 l = uLamp - vW; float far = length(l); L += uLampC * (.35 + .65 * max(dot(N, l / far), 0.)) * exp(-far * .42);
      c *= L; c += uLit * pow(1. - abs(dot(N, v)), 4.) * .14; c = mix(c, .74 + .26 * (1. - exp(-(c - .74) * 3.5)), step(.74, c));          // white fur levels off softly instead of burning out
      gl_FragColor = vec4(c * vF.a + vF.rgb, 1.); }`})}function o1(s){let e=new pr().copy(new Jt(1,1)),t=new wn(new Float32Array(s*4),4),n=new wn(new Float32Array(s*4),4);e.setAttribute("at",t),e.setAttribute("tint",n),e.instanceCount=0;let i=new ot(e,new nt({transparent:!0,depthWrite:!1,uniforms:{...hn,...Kt},vertexShader:`${ms} attribute vec4 at, tint; varying vec2 q; varying vec4 vT, vF; varying float vS; uniform vec3 uLit, uShade; void main(){ q = uv * 2. - 1.; vS = fract(tint.a * 7.3); float a = vS * 6.28 + tint.a; vec2 o = mat2(cos(a), sin(a), -sin(a), cos(a)) * position.xy * at.w; vec3 r = vec3(viewMatrix[0][0], viewMatrix[1][0], viewMatrix[2][0]), u = vec3(viewMatrix[0][1], viewMatrix[1][1], viewMatrix[2][1]); vec3 w = at.xyz + r * o.x + u * o.y; vF = air(w, cameraPosition); vT = vec4(tint.rgb * (uLit * .55 + uShade * .6), fract(tint.a)); gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }`,fragmentShader:"varying vec2 q; varying vec4 vT, vF; varying float vS; void main(){ float r = length(q); float lump = sin(q.x * 5. + vS * 20.) * sin(q.y * 6. + vS * 9.) * .13 + sin(q.x * 11. - q.y * 9. + vS * 5.) * .05; float a = smoothstep(1., .15, r + lump) * vT.a; if (a < .01) discard; gl_FragColor = vec4(vT.rgb * vF.a + vF.rgb, a); }"}));return i.frustumCulled=!1,i.renderOrder=54,i}function a1(){let s=new ot(new Jt(1,1),new nt({transparent:!0,depthWrite:!1,depthTest:!1,blending:Ds,uniforms:{uC:{value:new De(1,.1,.05)},uK:{value:0},uOpen:{value:0}},vertexShader:"varying vec2 q; void main(){ q = uv * 2. - 1.; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }",fragmentShader:"varying vec2 q; uniform vec3 uC; uniform float uK, uOpen; void main(){ float r = length(q), at = mix(.94, .34, uK), w = fwidth(r) * 1.5; float ring = smoothstep(.035 + w, .035 - w, abs(r - at)), still = smoothstep(.022 + w, .022 - w, abs(r - .34)), glow = exp(-r * r * 9.) * mix(.16, .22, uOpen); gl_FragColor = vec4(uC * (ring * (1. - uOpen) + still + glow), 1.); }"}));return s.visible=!1,s.renderOrder=61,s.frustumCulled=!1,s}var oh=class{constructor(e,t){Object.assign(this,{scene:e,sound:t,on:!0,ready:!1,state:"waiting",gap:999,safe:!1,beaten:0,caught:0,nearest:99,note:[],landings:0,footfalls:0})}async load(e,t,n,i){let[r,o,a,l]=["halfsong_c","halfsong_n","halfsong_w","halfsong_h"].map(m=>t(e,m)),[c]=await Promise.all([n(i,"halfsong"),r.ready,o.ready,a.ready,l.ready]),u=this.root=c.scene;u.matrixAutoUpdate=!1,this.bones=[],this.meshes=[],u.traverse(m=>{m.isBone&&this.bones.push(m),m.isSkinnedMesh&&(m.frustumCulled=!1,m.material=r1(m.name.includes("hair")?l:r,o,a,m.name.includes("hair")),this.meshes.push(m))}),this.skeleton=this.meshes[0].skeleton;for(let m of this.meshes)m.skeleton=this.skeleton,m.bindMatrix.identity(),m.bindMatrixInverse.identity(),m.bindMode="detached";u.matrixWorldAutoUpdate=!1,this.joint={},this.bones.forEach((m,x)=>{m.index=x,this.joint[m.name]=m});let h=new Map;u.updateMatrixWorld(!0);for(let m of this.bones)h.set(m,new De().setFromMatrixPosition(m.matrixWorld).z);this.info=this.bones.map(m=>({b:m,up:m.parent?.isBone?m.parent.index:-1,s:/^(neck|back|head|bell)/.test(m.name)?Yi.z-h.get(m):null,base:new gs,turn:new gs})),this.hard=this.bones.filter(m=>!/whisker|Origin/.test(m.name)),this.mixer=new Ba(u),this.clips={};for(let m of c.animations)this.clips[m.name]=this.mixer.clipAction(m);for(let m of ep){let x=this.clips[m.name];x&&(x.setLoop(fu,1),x.clampWhenFinished=!0)}u.visible=!1,this.scene.add(u),this.puffs=o1(30),this.ring=a1(),this.scene.add(this.puffs,this.ring),this.puff=Array.from({length:30},()=>({at:new De,go:new De,withYou:new De,age:9,life:1})),this.nextPuff=0;let f=new Ca(1,0),d=new nt({uniforms:{...hn,...Kt},vertexShader:`${ms} uniform vec3 uLit, uShade; varying vec3 vC; varying vec4 vF; void main(){ vec3 n = normalize(mat3(instanceMatrix) * normal), w = (instanceMatrix * vec4(position, 1.)).xyz; vC = vec3(.46, .39, .33) * (uLit * max(dot(n, uSun), 0.) + uShade * .5); vF = air(w, cameraPosition); gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }`,fragmentShader:"varying vec3 vC; varying vec4 vF; void main(){ gl_FragColor = vec4(vC * vF.a + vF.rgb, 1.); }"});this.stones=new Qn(f,d,24),this.stones.frustumCulled=!1,this.stones.count=0,this.scene.add(this.stones),this.stone=Array.from({length:24},()=>({at:new De,go:new De,spin:new De,size:new De,age:9})),this.nextStone=0,Object.assign(this,{P:new De,V:new De,nose:new De(1,0,0),top:Tr.clone(),travel:new De(1,0,0),eyes:new De,shove:new De,from:new De,fromTurn:new gs,stand:new De,aim:new De,aimTop:new De,aimV:new De,leapP:new De,leapV:new De,leapTop:new De,look:new De(0,0,-1),path:[],trail:Array.from({length:58},()=>new De(0,0,-1)),pos:new De,turn:new gs,lastGoing:new De,feet:[0,1,2,3].map(()=>({last:99,was:99,wait:0}))}),this.ready=!0,this.reset()}reset(){if(this.ready){this.state="waiting",this.clock=0,this.root.visible=this.ring.visible=!1,Ar.uLampC.value.setScalar(0),Ar.uFill.value=0,this.pack=[],this.close=this.pounce=!1,this.gap=999;for(let e of this.puff)e.age=9;for(let e of this.stone)e.age=9;this.sound.song?.(0),this.travel.set(1,0,0),this.startX=null}}play(e,{fade:t=.3,speed:n=1,at:i=0}={}){let r=this.clips[e];r&&(r.reset(),r.time=i,r.setEffectiveTimeScale(n).setEffectiveWeight(1).play(),this.now&&this.now!==r&&this.now.crossFadeTo(r,t,!1),this.now=r)}at(e,t=new De){return t.setFromMatrixPosition(this.joint[e].matrixWorld)}part(){return this.at(this.move.joint,this._part||=new De)}until(){return this.state==="attacking"?this.move.hit-this.clock:99}open(){let e=this.until();return e<Ct.openBefore&&e>-Ct.openAfter}get busy(){return this.state==="closing"||this.state==="attacking"}free(e,t,n=0){let i=t.clone().sub(e),r=i.length();if(r<.1)return!0;if(i.divideScalar(r),this.w.ray(e,i,r))return!1;if(!n)return!0;let o=new De().crossVectors(i,Math.abs(i.y)>.9?new De(1,0,0):Tr).normalize().multiplyScalar(n);return!this.w.ray(e.clone().add(o),i,r)&&!this.w.ray(e.clone().sub(o),i,r)}facing(e,t,n){let i=e.clone().negate(),r=new De().crossVectors(e,t).normalize(),o=new De().crossVectors(i,r);return n.setFromRotationMatrix(new Me().makeBasis(r,o,i))}say(e,t,n=1,i=1){this.sound.from?.("hs_"+e,t,n,i*kn(.94,1.06))}stumble(e){if(!(this.state!=="hunting"||this.sinceStumble<1.5)){if(this.sinceStumble=0,this.calm=0,this.stumbles++,this.note.push(e),this.close&&this.closeFor>1.5&&this.rest<=0){this.pounce=!0;return}this.close||(this.close=!0,this.closeFor=0),this.spot="behind",this.spotFor=0,this.say("snap",this.at("head"))}}hunt(e,t){let n=this.rig,i=n.V,r=i.length();if(this.sinceStumble+=e,this.rest-=e,this.yourSpeed+=(i.x-this.yourSpeed)*Math.min(1,e*.7),e<.06&&this.lastGoing.length()>13&&this.lastGoing.length()-r>7.5&&!n.hooks.some(a=>a.on&&a.vault)&&this.stumble("you hit a rock"),this.lastGoing.copy(i),this.landed=n.grounded?this.landed+e:0,this.landed>1.2&&(this.stumble("you stand about"),this.landed=-1.5),this.slow=this.yourSpeed<6.5?this.slow+e:0,this.slow>2.5&&(this.stumble("you are too slow"),this.slow=0),this.closeFor+=e,this.calm=this.yourSpeed>9.5&&this.landed<=0?this.calm+e:0,this.close&&!this.pounce&&this.calm>Ct.calm&&(this.close=!1),t>this.nextPounce&&this.rest<=0&&(this.pounce=!0),!this.pounce){this.patience=0;return}if(this.close=!0,this.patience+=e,this.gap>34||n.grounded&&this.patience<5||n.caveAround(n.C)||(this.tryDraw-=e,this.tryDraw>0))return;this.tryDraw=.2;let o=this.draw(this.patience>9);o&&(this.pounce=!1,this.move=this.lastMove=o,this.nextPounce=t+rh(Ct.every,350,Vn(t/3e3,0,1))*kn(.8,1.2),this.go("closing"))}way(e=new gs){return this.facing(this.travel,Tr,e)}blocked(e){let t=this.way(),n=e.you.clone().negate().add(Yi),i=0;for(let r of[-11,0,17,30]){let o=n.clone();o.z+=r,o.applyQuaternion(t).add(this.eyes),this.free(o,o.clone().addScaledVector(this.travel,this.rig.V.length()*1.6))||i++}return i/4}draw(e){if(this.forced){let i=this.forced;return!e&&this.blocked(i)>.3?null:(this.forced=null,i)}if(!this.pack.length){this.pack=ep.filter(i=>this.clips[i.name]);for(let i=this.pack.length-1;i>0;i--){let r=Math.floor(Math.random()*(i+1));[this.pack[i],this.pack[r]]=[this.pack[r],this.pack[i]]}this.pack[0]===this.lastMove&&this.pack.push(this.pack.shift())}let t=-1,n=e?2:.3;for(let i=0;i<this.pack.length;i++){let r=this.blocked(this.pack[i]);if(r<n&&(n=r,t=i,!r))break}return t<0?null:this.pack.splice(t,1)[0]}go(e){if(this.state=e,this.clock=0,e==="closing"){let t=this.way().invert();this.from.copy(this.pos).sub(this.eyes).applyQuaternion(t),this.fromTurn.copy(this.turn),this.stand.copy(this.move.you).negate(),this.shove.set(0,0,0),this.play("Swim",{fade:.4,at:(ip*2-Ct.closing)%ip}),this.say("roar",this.at("head"));let n=this.stand.x<0?0:1;for(let i=0;i<3;i++)setTimeout(()=>this.rig.pulse(n,.9),i*190)}e==="attacking"&&(this.play(this.move.name,{fade:.15}),this.growled=!1)}slash(e,t){if(!this.ready||!this.open())return!1;let n=this.part(),i=t.clone().sub(e),r=Vn(n.clone().sub(e).dot(i)/Math.max(.001,i.lengthSq()),0,1),o=e.clone().addScaledVector(i,r).distanceTo(n)<Math.max(1.65,this.move.atHit-.55),a=t.clone().sub(this.eyes).normalize().dot(n.sub(this.eyes).normalize())>.55;return!o&&!a?!1:(this.beat(),!0)}beat(){this.beaten++,this.rig.gas=Math.min(100,this.rig.gas+Ct.gas),this.rig.pulse(2,1);let e=this.P.clone().sub(this.eyes).normalize();this.V.copy(this.rig.V).multiplyScalar(.45).addScaledVector(e,11),this.say("roar",this.at("head"),.9,1.25),this.say("snap",this.part(),1,.8);for(let t=0;t<5;t++)this.addPuff(this.part(),new De().randomDirection().multiplyScalar(5),.7,.5,2.4,.6,[1,.97,.9],this.rig.V.clone().multiplyScalar(.7));this.mind="fly",this.mindFor=0,this.spot="behind",this.spotFor=0,this.close=this.pounce=!1,this.rest=Ct.rest,this.state="falling"}goal(){let e=this.way(),t=this.close?Ct.closeGap:rh(Ct.slowGap,Ct.fastGap,Vn((this.yourSpeed-7)/16,0,1)),n=new De;return this.spot==="left"||this.spot==="right"?n.set((this.spot==="left"?-1:1)*(19+Math.abs(this.side)),this.high,-5-this.high):this.spot==="above"?n.set(this.side*.5,17,-7):n.set(this.side*(this.close?.5:1),(this.close?2.6:5)+this.high,t+tp),n.applyQuaternion(e).add(this.eyes)}think(e){this.spotFor+=e;let t=this.rig.caveAround(this.rig.C);if(this.spotFor>this.spotTime||t&&this.spot!=="behind"){this.spotFor=0;let r=Math.random();this.spot=this.close||t||this.state!=="hunting"||this.rest>3||r<.38?"behind":r<.63?"left":r<.88?"right":"above",this.spotTime=this.close?kn(1.4,2.6):this.spot==="above"?3:kn(3.5,6.5),this.side=kn(-8,8)*(t?.2:1),this.high=kn(-2.5,3.5)*(t?.2:1)}let n=this.goal();if(this.mindFor+=e,this.mind==="fly")this.fly(e,n),this.lookAgain-=e,this.state==="hunting"&&this.mindFor>.5&&this.lookAgain<=0&&(this.lookAgain=.25,Math.random()<Ct.rockLove&&this.pickRock(n));else if(this.mind==="leap"){let r=Math.min(1,this.mindFor/this.leapTime),o=this.leapTime,a=this.P.clone(),l=r*r,c=l*r;this.P.set(0,0,0).addScaledVector(this.leapP,2*c-3*l+1).addScaledVector(this.leapV,(c-2*l+r)*o).addScaledVector(this.aim,3*l-2*c).addScaledVector(this.aimV,(c-l)*o),e>1e-4&&this.V.copy(this.P).sub(a).divideScalar(e),this.top.copy(this.leapTop).lerp(this.aimTop,Er(.25,.95,r)).normalize(),r>=1&&(this.V.copy(this.aimV),this.top.copy(this.aimTop),this.mind="run",this.mindFor=0,this.landings++,this.thump(this.P.clone().addScaledVector(this.top,-Yi.y),this.top,1),this.play("Gallop",{fade:.22,speed:.6}))}else this.run(e,n);let i=this.P.distanceTo(this.eyes);this.hidden=i>140?this.hidden+e:0,this.hidden>1&&this.P.clone().sub(this.eyes).dot(this.rig.look)<0&&this.appear(70,15,this.rig.V)}appear(e,t,n){this.P.copy(this.eyes).addScaledVector(this.travel,-e),this.P.y+=t,this.V.copy(n),this.nose.copy(this.travel),this.top.copy(Tr),this.path.length=0,this.mind="fly",this.mindFor=this.hidden=0,this.play("Swim",{fade:.05})}fly(e,t){let n=this.rig,i=n.V.length(),r=n.V.clone().multiplyScalar(.85).addScaledVector(t.clone().sub(this.P),this.close?1.5:.95);r.clampLength(0,Math.max(Ct.topSpeed,i+15));let o=r.dot(this.travel);if(o<5&&r.addScaledVector(this.travel,5-o),this.feel-=e,this.feel<=0){this.feel=.05;let u=r.clone().normalize(),h=Math.max(15,this.V.length()*.9)+tp*.5;if(this.bend=null,!this.free(this.P,this.P.clone().addScaledVector(u,h),2.6)){let f=new De().crossVectors(u,Tr).normalize(),d=new De().crossVectors(f,u),m=this.V.clone().normalize(),x=1e9;this.bend=u.clone().addScaledVector(d,1.5).normalize();for(let p of[.35,.8,1.6]){for(let g=0;g<8;g++){let y=g*Math.PI/4,S=u.clone().addScaledVector(f,Math.cos(y)*p).addScaledVector(d,Math.sin(y)*p).normalize(),_=p-.6*S.dot(m)-.15*S.y;_<x&&this.free(this.P,this.P.clone().addScaledVector(S,h))&&(x=_,this.bend.copy(S))}if(x<1e8)break}}}this.bend&&r.copy(this.bend).multiplyScalar(Math.max(8,r.length()));let a=r.sub(this.V).clampLength(0,Ct.strength*e);this.V.add(a),this.P.addScaledVector(this.V,e);let l=a.divideScalar(Math.max(1e-4,e)),c=this.V.clone().normalize();l.addScaledVector(c,-l.dot(c)),this.top.lerp(new De(l.x/38,1,l.z/38).normalize(),Math.min(1,e*2.5)).normalize()}pickRock(e){let t=this.way(),n=this.V.length(),i=1e9,r=1;for(let o=0;o<9;o++){let a=this.P.clone().addScaledVector(this.V,kn(.35,1.1));a.y+=5;let l=kn(-2.3,2.3),c=new De(Math.sin(l),-Math.cos(l),-kn(0,.9)).normalize().applyQuaternion(t),u=this.w.ray(a,c,38);if(!u||u.normal.y<-.35)continue;let h=u.point.clone().addScaledVector(u.normal,Yi.y),f=h.clone().sub(this.P),d=f.length();if(d<9||d>52||f.dot(this.V)<.25*d*n||h.distanceTo(this.eyes)<15)continue;let m=Vn(d/Math.max(19,n*1.05),.45,1.7),x=h.distanceTo(e.clone().addScaledVector(this.rig.V,m))+(u.normal.y<.4?5:0);if(x>42||x>=i||!this.free(this.P,h.clone().addScaledVector(u.normal,.6)))continue;i=x,r=m,this.aim.copy(h),this.aimTop.copy(u.normal);let p=this.rig.V.clone().normalize().add(this.travel);p.addScaledVector(u.normal,-p.dot(u.normal)).normalize(),this.aimV.copy(p).multiplyScalar(Vn(this.rig.V.length(),11,30))}i>1e8||(this.leapP.copy(this.P),this.leapV.copy(this.V),this.leapTop.copy(this.top),this.leapTime=r,this.mind="leap",this.mindFor=0,this.say("wingbeat",this.P,1,.9))}run(e,t){let n=t.clone().addScaledVector(this.rig.V,.5).sub(this.P),i=h=>h.addScaledVector(this.top,-h.dot(this.top)),r=i(n.clone().normalize().addScaledVector(this.travel,1.2)).normalize(),o=Vn(this.rig.V.length()+n.dot(this.travel)*.8,10,Ct.topSpeed*.9);this.V.add(r.multiplyScalar(o).sub(this.V).clampLength(0,Ct.strength*1.3*e)),i(this.V);let a=this.P.clone().addScaledVector(this.V,e),l=this.top.clone().negate(),c=this.w.ray(a.clone().addScaledVector(this.top,1.5),l,Yi.y+5.7),u=this.w.ray(this.P,this.V.clone().normalize(),7);if(!c||u||c.normal.dot(this.top)<.3||this.mindFor>Ct.runFor||this.state!=="hunting"){this.thump(this.P.clone().addScaledVector(this.top,-Yi.y),this.top,.7),this.V.addScaledVector(this.top,u?18:9).addScaledVector(this.travel,2.5),this.mind="fly",this.mindFor=0,this.lookAgain=.1,this.play("Swim",{fade:.35,at:kn(0,4)}),this.say("wingbeat",this.P),this.wing=.9;return}this.top.lerp(c.normal,Math.min(1,e*7)).normalize(),this.P.copy(a).lerp(c.point.clone().addScaledVector(this.top,Yi.y),Math.min(1,e*12)),this.now?.setEffectiveTimeScale(Vn(this.V.length()/27,.45,1.05))}put(e){if(this.state==="hunting"||this.state==="falling"){this.nose.lerp(this.V.clone().normalize(),Math.min(1,e*5)).normalize(),this.facing(this.nose,this.top,this.turn),this.pos.copy(Yi).applyQuaternion(this.turn).negate().add(this.P).add(this.shove);return}let t=this.way(),n=this.stand.clone();if(this.turn.copy(t),this.state==="closing"){let r=Er(0,1,this.clock/Ct.closing),o=Math.abs(this.stand.x)>.5?Math.sign(this.stand.x):1,a=Math.sin(r*Math.PI)*11;n.copy(this.from).lerp(this.stand,r),n.x+=o*a,this.stand.y<-4&&(n.y-=a*.4),this.turn.copy(this.fromTurn).slerp(t,Er(0,.8,r))}this.pos.copy(n).applyQuaternion(t).add(this.eyes).add(this.shove);let i=this.P.clone();this.P.copy(Yi).applyQuaternion(this.turn).add(this.pos),e>1e-4&&this.V.copy(this.P).sub(i).divideScalar(e),this.nose.set(0,0,-1).applyQuaternion(this.turn),this.top.copy(Tr).applyQuaternion(this.turn)}pose(e){let t=this.path;if(!t.length)for(let m=0;m<124;m++)t.push(this.P.clone().addScaledVector(this.nose,-np*m));let n=0;for(;this.P.distanceTo(t[0])>np&&n++<130;){let m=t.pop();m.copy(this.P).sub(t[0]).normalize().multiplyScalar(np).add(t[0]),t.unshift(m)}let i=this.state==="hunting"||this.state==="falling"||this.state==="closing"&&this.clock<Ct.closing*.45,r=(m,x,p)=>m+Vn(x-m,-p*e,p*e);this.trailOn=r(this.trailOn,i?1:0,i?.9:1.1),this.lookOn=r(this.lookOn,this.state==="hunting"&&this.gap<70?.8:0,1.3);let o=this.turn.clone().invert();for(let m=0;m<this.trail.length;m++){let x=Math.min(m*2,t.length-5);this.trail[m].copy(t[Math.max(0,x-2)]).sub(t[x+3]).normalize().applyQuaternion(o)}this.mixer.update(e);let a=this.eyes.clone().sub(this.at("neck10")).normalize().applyQuaternion(o);a.z>.17&&(a.z=.17,a.normalize()),this.look.lerp(a,Math.min(1,e*3.5)).normalize();let l=this._f||=new De(0,0,-1),c=new gs().setFromUnitVectors(l,this.look),u=new gs,h=Er(0,1,this.trailOn),f=new De;for(let m of this.info){let x=m.up>=0?this.info[m.up]:null;if(m.base.copy(m.b.quaternion),x&&m.base.premultiply(x.base),m.s===null){x?m.turn.copy(x.turn):m.turn.identity();continue}if(m.s>=0)m.turn.copy(u).slerp(c,this.lookOn*Er(0,12.6,m.s));else{let g=Vn(-m.s/.7,0,this.trail.length-1.001),y=Math.floor(g);f.copy(this.trail[y]).lerp(this.trail[y+1],g-y).normalize(),m.turn.setFromUnitVectors(l,f),h<.999&&m.turn.slerp(u,1-h)}let p=x?x.turn.clone().multiply(x.base):new gs;m.b.quaternion.copy(p.invert().multiply(m.turn).multiply(m.base))}if(this.settle(),this.P.distanceTo(this.eyes)>62)return;this.shove.multiplyScalar(Math.exp(-1.2*e));let d=new De;for(let m=0;m<4;m++){let x=1e9,p=null;for(let y of this.hard){d.setFromMatrixPosition(y.matrixWorld);let S=d.distanceTo(this.eyes);S<x&&(x=S,p=d.clone())}if(x>=Ct.keepAway||m===3){this.nearest=Math.min(this.nearest,x);break}let g=p.sub(this.eyes);g.lengthSq()<1e-4&&g.copy(Tr),g.normalize().multiplyScalar(Ct.keepAway-x+.01),this.shove.add(g),this.pos.add(g),this.settle()}}settle(){this.root.matrix.compose(this.pos,this.turn,this._one||=new De(1,1,1)),this.root.matrixWorld.copy(this.root.matrix);for(let e of this.root.children)e.updateMatrixWorld(!0)}addPuff(e,t,n,i,r,o,a,l){let c=this.puff[this.nextPuff];this.nextPuff=(this.nextPuff+1)%this.puff.length,c.at.copy(e),c.go.copy(t),l?c.withYou.copy(l):c.withYou.set(0,0,0),Object.assign(c,{age:0,life:n,small:i,big:r,thick:o,tint:a,spin:Math.random()})}addStones(e,t,n,i){for(let r=0;r<n;r++){let o=this.stone[this.nextStone];this.nextStone=(this.nextStone+1)%this.stone.length;let a=kn(.1,.42);o.size.set(a,a*kn(.6,1.1),a*kn(.6,1)),o.at.copy(e).add(new De().randomDirection().multiplyScalar(1.4)),o.go.randomDirection().multiplyScalar(.9).add(t).normalize().multiplyScalar(i*kn(.3,1)),o.spin.randomDirection().multiplyScalar(kn(1.5,7)),o.age=0}}thump(e,t,n){let i=e.distanceTo(this.eyes);this.say(n>.85?"land":"stomp",e,.55+.45*n,n>.85?1:1.1-.2*n),n>.85&&this.say("rubble",e,.7);let r=(1-Vn(i/45,0,1))**2*(.35+.6*n);if(r>.05&&this.rig.pulse(2,r),i>110)return;let o=new De().crossVectors(t,new De().randomDirection()).normalize(),a=n>.6?6:2;for(let l=0;l<a;l++){let c=o.clone().applyAxisAngle(t,l*2*Math.PI/a);this.addPuff(e.clone().addScaledVector(c,.9).addScaledVector(t,.5),c.multiplyScalar(5.2*n).addScaledVector(t,1.3),1.1+.7*n,1.3+1.3*n,3+4.2*n,.5,[.62,.53,.43])}n>.6&&this.addStones(e.clone().addScaledVector(t,.3),t,n>.85?8:4,9)}senses(e){let t=this.at("head"),n=t.clone().sub(this.at("neck20")).normalize(),i=t.clone().addScaledVector(n,1.6);this.breath-=e*(this.close?1.15:.85),this.breath<=0&&(this.out=!this.out,this.breath=this.out?1.8:1.2,this.gap<60&&this.say(this.out?"breathout":"breathin",i,this.out?1:.6,.95),this.out&&this.gap<13&&this.rig.pulse(2,.28*(1-this.gap/13)+.08)),this.puffWait-=e,this.out&&this.breath>.7&&this.puffWait<=0&&this.gap<50&&(this.puffWait=.13,this.addPuff(i,n.multiplyScalar(11.5).add(new De().randomDirection().multiplyScalar(1.9)),1.6,.45,2.3,.42,[1,1,1.02],this.rig.V.clone().multiplyScalar(.96))),this.wing-=e,this.mind!=="run"&&this.wing<=0&&(this.wing=1.05,this.gap<90&&this.say("wingbeat",this.at("neck05"),.8)),["handL","handR","ankleL","ankleR"].forEach((r,o)=>{let a=this.feet[o],l=this.at(r),c=l.clone().sub(this.P).dot(this.top)+Yi.y;a.wait-=e,this.mind==="run"&&this.state==="hunting"&&a.wait<=0&&a.was<a.last&&c>a.was&&a.was<2.6&&(a.wait=.3,this.footfalls++,this.thump(l.addScaledVector(this.top,-.8),this.top,o<2?.5:.4)),a.last=a.was,a.was=c}),this.sound.song?.(this.close?.35:.7,i)}drift(e){let t=this.puffs.geometry.attributes,n=t.at.array,i=t.tint.array,r=0;for(let u of this.puff){if(u.age>=u.life)continue;u.age+=e,u.go.multiplyScalar(Math.exp(-1.6*e)),u.at.addScaledVector(u.go,e).addScaledVector(u.withYou,e);let h=u.at.clone().sub(this.eyes),f=h.length();f<1.2&&u.at.copy(this.eyes).addScaledVector(h.divideScalar(f||1),1.2);let d=Vn(u.age/u.life,0,1),m=u.thick*Er(0,.12,d)*(1-d)*Er(1,3.6,f);n.set([u.at.x,u.at.y,u.at.z,rh(u.small,u.big,Math.sqrt(d))],r*4),i.set([...u.tint,Math.floor(u.spin*50)+Math.min(.98,m)],r*4),r++}this.puffs.geometry.instanceCount=r,this.puffs.visible=r>0,t.at.needsUpdate=t.tint.needsUpdate=r>0;let o=0,a=new Me,l=new gs,c=new $n;for(let u of this.stone)u.age>3||(u.age+=e,u.go.y-=9.8*e,u.at.addScaledVector(u.go,e),this.stones.setMatrixAt(o++,a.compose(u.at,l.setFromEuler(c.set(u.spin.x*u.age,u.spin.y*u.age,u.spin.z*u.age)),u.size)));this.stones.count=o,this.stones.visible=o>0,o&&(this.stones.instanceMatrix.needsUpdate=!0)}update(e,{rig:t,world:n,eyes:i,running:r,lose:o}){if(!this.ready||e<=0)return;if(this.rig=t,this.w=n,this.eyes.copy(i),!this.on||!r){this.state!=="waiting"&&!r&&this.root.visible&&(this.put(e),this.pose(e)),this.drift(e),this.ring.visible=!1,!this.on&&this.root.visible&&this.reset();return}this.startX===null&&(this.startX=i.x);let a=i.x-this.startX,l=t.V,c=l.length()>3?l.clone().normalize():this.travel.clone();if(c.y=Vn(c.y,-.25,.25),this.travel.lerp(c.normalize(),Math.min(1,e*(this.state==="attacking"?.7:1.2))).normalize(),this.clock+=e,this.state==="waiting")if(a>7)Object.assign(this,{close:!0,closeFor:0,calm:0,sinceStumble:0,slow:0,landed:0,rest:6,yourSpeed:15,nextPounce:Ct.first,patience:0,tryDraw:0,stumbles:0,spot:"behind",spotFor:0,spotTime:3,side:0,high:0,trailOn:1,lookOn:0,lookAgain:.5,feel:0,bend:null,hidden:0,breath:.2,out:!1,puffWait:0,wing:0,beatT:0}),this.shove.set(0,0,0),this.appear(42+tp,14,l.clone().addScaledVector(this.travel,17)),this.state="hunting",this.clock=0,this.root.visible=!0,this.say("roar",this.P);else{this.drift(e);return}if(this.state==="hunting"?(this.think(e),this.hunt(e,a)):this.state==="closing"?this.clock>=Ct.closing&&this.go("attacking"):this.state==="attacking"?(!this.growled&&this.until()<.75&&(this.growled=!0,this.say("strike",this.part())),this.safe&&this.until()<.15?this.beat():this.until()<-Ct.openAfter&&(this.caught++,this.say("snap",this.at("head")),t.pulse(2,1),this.state="won",this.clock=0,o?.(this.move.name))):this.state==="falling"&&(this.think(e),this.clock>=this.move.long&&(this.play("Swim",{fade:.4,at:this.move.long%ip}),this.state="hunting",this.clock=0)),this.put(e),this.pose(e),this.gap=this.at("head").distanceTo(i),this.senses(e),this.drift(e),this.state==="hunting"&&this.gap<20){let f=1-this.gap/20;this.beatT-=e,this.beatT<=0&&(this.beatT=rh(1.1,.5,f),t.pulse(2,.08+.16*f))}let u=this.state==="attacking"&&this.until()>-Ct.openAfter,h=this.ring;if(h.visible=u,Ar.uFill.value=this.gap<40?1:0,u){let f=this.part(),d=this.open(),m=Vn(1-(this.until()-Ct.openBefore)/(this.move.hit-Ct.openBefore),0,1);h.material.uniforms.uK.value=d?1:m,h.material.uniforms.uOpen.value=d?1:0,h.material.uniforms.uC.value.set(1,d?.95:.1,d?.88:.04),h.position.copy(f).lerp(i,.12),h.scale.setScalar(5+.06*f.distanceTo(i)),Ar.uLamp.value.copy(f).add(i.clone().sub(f).normalize().multiplyScalar(1.5)),Ar.uLampC.value.set(...d?[1.1,1.05,1]:[1.5,.1,.04]).multiplyScalar(Vn(this.clock/.5,0,1))}else Ar.uLampC.value.setScalar(0)}show(e,t){if(!this.ready||!this.root.visible)return;this.ring.quaternion.copy(t);let n=this._s||=new dn,i=!1;for(let r of["head","root","back20","bell"])if(this.at(r,n.center),n.radius=14,e.intersectsSphere(n)){i=!0;break}if(!i){for(let r of["wingMiddle7L","wingMiddle7R"])if(this.at(r,n.center),n.radius=10,e.intersectsSphere(n)){i=!0;break}}for(let r of this.meshes)r.visible=i}test(e){this.forced=ep.find(t=>t.name===e),this.pounce=!0,this.patience=10,this.nextPounce=1e9,this.rest=0}report(){return{state:this.state,mind:this.mind,gap:+this.gap.toFixed(1),close:this.close,stumbles:this.stumbles,beaten:this.beaten,caught:this.caught,landings:this.landings,footfalls:this.footfalls,nearest:+this.nearest.toFixed(2),last:this.note.slice(-4)}}};var ah=class{async load(e){try{this.raw=await(await fetch(e)).arrayBuffer()}catch{this.raw=null}}async start(){if(this.c){this.c.resume();return}let e=this.c=new(window.AudioContext||window.webkitAudioContext);this.out=e.createGain(),this.out.gain.value=.8,this.out.connect(e.destination);let t=e.createBuffer(1,e.sampleRate*2,e.sampleRate),n=t.getChannelData(0);for(let o=0;o<n.length;o++)n[o]=Math.random()*2-1;this.noise=t;let i=(o,a,l)=>{let c=e.createBufferSource();c.buffer=o,c.loop=!0;let u=e.createBiquadFilter();u.type=a,u.frequency.value=l;let h=e.createGain();return h.gain.value=0,c.connect(u).connect(h).connect(this.out),c.start(),{s:c,b:u,g:h}};this.gasS=i(t,"bandpass",2600);let r=t;if(this.raw)try{r=await e.decodeAudioData(this.raw)}catch{}this.wind=i(r,"lowpass",900),this.deep=i(t,"lowpass",85),this.rope=i(t,"bandpass",340),this.rope.b.Q.value=9}air(e,t,n=1){if(!this.wind)return;let i=this.c.currentTime,r=Math.min(1,e/32);this.wind.g.gain.setTargetAtTime(.1+r*r*1.1,i,.12),this.wind.b.frequency.setTargetAtTime(500+r*5200,i,.12),this.wind.s.playbackRate.setTargetAtTime(.85+r*.5,i,.2),this.gasS.g.gain.setTargetAtTime(t?.22:0,i,.04);let o=Math.max(0,Math.min(1,(n-1.1)/4));this.deep.g.gain.setTargetAtTime(o*1.9,i,.06),this.rope.g.gain.setTargetAtTime(o*o*.55,i,.05),this.rope.b.frequency.setTargetAtTime(230+o*260,i,.08)}place(e,t){if(!this.wind)return;if(!this.low){let i=this.c,r=(o,a,l)=>{let c=i.createBufferSource();c.buffer=this.noise,c.loop=!0;let u=i.createBiquadFilter();u.type=o,u.frequency.value=a,u.Q.value=l;let h=i.createGain();return h.gain.value=0,c.connect(u).connect(h).connect(this.out),c.start(),{b:u,g:h}};this.low=r("lowpass",58,3),this.hiss=r("bandpass",3400,.7)}let n=this.c.currentTime;this.low.g.gain.setTargetAtTime(t*1.5*(.7+.3*Math.sin(n*1.7)*Math.sin(n*.6)),n,.3),this.hiss.g.gain.setTargetAtTime(e*.045,n,.4)}burn(){this.burst("highpass",5200,1400,.7,.6),this.tone(90,40,.3,.6)}burst(e,t,n,i,r,o=1){if(!this.c)return;let a=this.c,l=a.currentTime,c=a.createBufferSource();c.buffer=this.noise;let u=a.createBiquadFilter();u.type=e,u.Q.value=o,u.frequency.setValueAtTime(t,l),u.frequency.exponentialRampToValueAtTime(n,l+i);let h=a.createGain();h.gain.setValueAtTime(r,l),h.gain.exponentialRampToValueAtTime(.001,l+i),c.connect(u).connect(h).connect(this.out),c.start(l,Math.random()),c.stop(l+i)}tone(e,t,n,i,r="sine"){if(!this.c)return;let o=this.c,a=o.currentTime,l=o.createOscillator(),c=o.createGain();l.type=r,l.frequency.setValueAtTime(e,a),l.frequency.exponentialRampToValueAtTime(t,a+n),c.gain.setValueAtTime(i,a),c.gain.exponentialRampToValueAtTime(.001,a+n),l.connect(c).connect(this.out),l.start(a),l.stop(a+n)}fire(){this.burst("bandpass",900,4200,.22,.7,.8),this.tone(180,60,.12,.5,"triangle")}bite(){this.tone(1900,1500,.18,.16,"square"),this.burst("highpass",2500,900,.1,.6),this.tone(120,50,.16,.6)}miss(){this.tone(320,200,.09,.18,"triangle")}fling(){this.burst("bandpass",500,2200,.4,.5,.6)}snap(e){if(this.noise){for(let t=0;t<2+e*3;t++)setTimeout(()=>this.burst("bandpass",1500+Math.random()*2200,700,.045,.5*e,1.2),t*(22+Math.random()*40));this.burst("highpass",3200,1500,.45,.16*e)}}thud(e){this.tone(95,38,.25,e),this.burst("lowpass",700,120,.2,e*.8)}can(){this.tone(660,1320,.16,.22),this.tone(990,1980,.3,.14),this.burst("highpass",5e3,1500,.4,.25)}ear(e,t){this.eye=e,this.inv=t.clone().invert()}async clip(e){if(this.clips||={},!(e in this.clips)){this.clips[e]=null;try{this.clips[e]=await this.c.decodeAudioData(await(await fetch(`a/${e}.mp3`)).arrayBuffer())}catch{}}return this.clips[e]}ready(e){if(this.c)for(let t of e)this.clip(t)}spot(e){let t=this.c,n=t.createPanner(),i=t.createBiquadFilter();n.panningModel="HRTF",n.distanceModel="inverse",n.refDistance=8,n.maxDistance=400,i.type="lowpass",i.connect(n).connect(this.out);let r={f:i,p:n,move:l=>{let c=l.clone().sub(this.eye),u=c.length();c.applyQuaternion(this.inv);let h=t.currentTime;n.positionX.setTargetAtTime(c.x,h,.03),n.positionY.setTargetAtTime(c.y,h,.03),n.positionZ.setTargetAtTime(c.z,h,.03),i.frequency.setTargetAtTime(Math.max(700,16e3/(1+u/22)),h,.05)}},o=e.clone().sub(this.eye),a=o.length();return o.applyQuaternion(this.inv),n.positionX.value=o.x,n.positionY.value=o.y,n.positionZ.value=o.z,i.frequency.value=Math.max(700,16e3/(1+a/22)),r}from(e,t,n=1,i=1){if(!this.c||!this.eye||this.c.state!=="running")return;let r=this.clips?.[e];if(r===void 0){this.clip(e);return}if(!r||(this.busy||0)>9)return;let o=this.c.createBufferSource(),a=this.c.createGain(),l=this.spot(t);o.buffer=r,o.playbackRate.value=i,a.gain.value=n*1.3,o.connect(a).connect(l.f),this.busy=(this.busy||0)+1,o.onended=()=>{this.busy--,l.p.disconnect()},o.start()}song(e,t){if(!(!this.c||!this.eye)){if(!this.songS){let n=this.clips?.hs_song;if(n===void 0){this.clip("hs_song");return}if(!n||!t)return;let i=this.c.createBufferSource(),r=this.c.createGain(),o=this.spot(t);i.buffer=n,i.loop=!0,r.gain.value=0,i.connect(r).connect(o.f),i.start(),this.songS={g:r,o}}this.songS.g.gain.setTargetAtTime(e,this.c.currentTime,.4),t&&this.songS.o.move(t)}}};var l1={8:Mo,6:So,4:_o},xs=null,vs={kind:"?",waiting:0,bytes:0};function $0(s){return s.colorSpace=Bn,s.flipY=!1,s.anisotropy=2,s.wrapS=s.wrapT=an,s.needsUpdate=!0,s}function j0(s){let e=new DataView(s);if(e.getUint32(0)!==1196709937)throw new Error("not a GTX file");let t=e.getUint16(4,!0),n=e.getUint16(6,!0),i=e.getUint8(8),r=e.getUint8(9),o=[12,13,14,15].map(u=>e.getUint8(u)),a=[],l=16;for(let u=0;u<i;u++){let h=e.getUint32(l,!0);a.push({data:new Uint8Array(s,l+4,h),width:Math.max(1,t>>u),height:Math.max(1,n>>u)}),l+=4+h}let c=new Ma(a,t,n,l1[r],Tn);return $0(c),c.minFilter=Xn,c.magFilter=Zt,c.generateMipmaps=!1,c.userData.mid=o,c}function Q0(s,e){let t=s.xr.enabled;s.xr.enabled=!1;let n=new Ln(1,1),i=new Is,r=new hr,o=new ot(new Jt(2,2),new nt({uniforms:{t:{value:e}},vertexShader:"void main(){ gl_Position = vec4(position.xy, 0., 1.); }",fragmentShader:"uniform sampler2D t; void main(){ gl_FragColor = textureLod(t, vec2(.5), 20.); }",depthTest:!1}));o.frustumCulled=!1,i.add(o);let a=s.getRenderTarget();s.setRenderTarget(n),s.render(i,r);let l=new Uint8Array(4);return s.readRenderTargetPixels(n,0,0,1,1,l),s.setRenderTarget(a),s.xr.enabled=t,n.dispose(),o.geometry.dispose(),o.material.dispose(),e.userData.mid.every((c,u)=>Math.abs(c-l[u])<40)}var ex=async s=>{let e=await fetch(s);if(!e.ok)throw new Error(s+" "+e.status);return e.arrayBuffer()},J0=s=>new Promise((e,t)=>new mr().setOptions({premultiplyAlpha:"none",colorSpaceConversion:"none"}).load(s,n=>e($0(new Wt(n))),void 0,t)),Xo=[],sp=!1;async function c1(s){if(!sp){for(sp=!0;Xo.length;){let e=Xo.shift();try{await e()}catch(t){console.warn("picture: "+t.message)}await new Promise(t=>setTimeout(t,30)),vs.waiting=Xo.length}sp=!1}}var rp=!1;async function tx(s){if(xs=!!s.extensions.get("WEBGL_compressed_texture_astc"),vs.kind=xs?"ASTC":"webp",xs)try{let e=j0(await ex("a/probe.gtx"));if(s.initTexture(e),!Q0(s,e))throw new Error("came out wrong");rp=!0,e.dispose()}catch(e){xs=!1,vs.kind="webp ("+e.message+")"}}async function qo(s,e){let t=await fetch(`a/${e}.glb.gz`);if(!t.ok)throw new Error(e+" "+t.status);let n=await t.arrayBuffer();return new Uint8Array(n,0,2)[0]===31&&(n=await new Response(new Blob([n]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer()),new Promise((i,r)=>s.parse(n,"",i,r))}function Yo(s,e,{small:t=!1}={}){let n={value:null};xs===null&&(xs=!!s.extensions.get("WEBGL_compressed_texture_astc"),vs.kind=xs?"ASTC":"webp");let i=async()=>{if(xs)try{let o=await ex(`a/${e}.gtx`),a=j0(o);if(s.initTexture(a),!rp){if(!Q0(s,a))throw new Error("came out wrong");rp=!0}n.value=a,vs.bytes+=o.byteLength;return}catch(o){xs=!1,vs.kind="webp ("+o.message+")"}let r=await J0(`a/${e}.webp`);s.initTexture(r),n.value=r};return t?(n.ready=J0(`a/${e}s.webp`).then(r=>{n.value||=r}),i.rank=/^bible/.test(e)?0:/^(arms|blade)/.test(e)?1:/^(crag|hang).*_c/.test(e)?2:/^arch/.test(e)?3:/^twist/.test(e)?4:5,Xo.push(i),Xo.sort((r,o)=>r.rank-o.rank),vs.waiting=Xo.length):n.ready=i(),n}var nx=s=>c1(s);var ix={wrist:[-.0522,.0566,.0335],back:[-.9587,-.2772,.0636],fore:[-.1843,.7759,.6033]};var ke=N,gi=new ke(0,1,0),Ws=0,ys=1,Rr=2,lh=3,_s=4,sx=5,ch={bark:[3,28,10,90,.36,.66],rubber:[3,28,8,90,.34,.6],honey:[3,28,8,90,.36,.62],ahue:[1,75,2,420,.9,1.05],loom:[5,24,16,130,.75,1.15],mangrove:[4,26,12,130,.7,1.05],vanilla:[3,24,8,110,.5,.8],cacao:[5,26,16,130,.55,1],tea:[7,18,22,90,.9,1.5],kava:[6,18,22,90,.8,1.25],moon:[10,20,26,90,.9,1.5],marigold:[14,11,40,46,1.5,2.4],cactus:[7,24,26,150,.75,1.35],cactusN:[7,24,26,150,.75,1.35],agaveA:[9,20,26,100,.9,1.6],agaveB:[9,20,26,100,.9,1.6],ohia:[5,30,16,200,.8,1.25],bone:[5,30,16,200,.8,1.5]},gl={basalt:[18,220,.6,1.3],column:[10,200,.8,1.5],gate:[4,260,.9,1.4],icicle:[34,110,.7,1.9],crystal:[30,100,.6,1.8],salt:[36,48,.6,1.3]},Ss={bark:1,rubber:1,honey:1,ahue:1},rx=130,ox=110,ax=230,h1=[0,0,0,0],f1=[0,0,0],op=new Me,lx=s=>{op.fromArray(s.m);let e=op.elements;return e[3]=e[7]=e[11]=0,op},d1={twist0:[[-20,4,1],[7.5,9.8,1.7]],arch0:[[1.5,8,0]]},uh=class{constructor(e,t,n){Object.assign(this,{scene:e,gl:t,tex:n,puffs:new Map,rocks:new Map,sets:{},r:Kd(99),again:0,bursts:[],quality:1,todo:[],near:[],posts:[],trees:[]})}async load(e,t){let n=fetch("a/bible.json").then(C=>C.json()),[i,r,o,a,l,c,u]=await Promise.all([...["bible","hotplants","props","blade","arms"].map(C=>qo(this.gl,C)),this.tex("a/falls.webp",{wrapS:an,wrapT:an}),n]),h=C=>{C.scene.updateMatrixWorld(!0);let P={};return C.scene.traverse(I=>{I.isMesh&&(P[I.name]=I.geometry.clone().applyMatrix4(I.matrixWorld))}),P},f=this.G=h(i),d=h(r),m=h(o);for(let C of Object.values(d)){let P=C.attributes.position,I=C.attributes.color,D=new Float32Array(P.count*3),B=new Float32Array(P.count*4),k=new ke,V=new ke;C.computeBoundingBox(),C.boundingBox.getCenter(V),V.y*=.8;for(let Z=0;Z<P.count;Z++){k.fromBufferAttribute(P,Z).sub(V).normalize(),k.y+=.35,k.normalize().toArray(D,Z*3);for(let U=0;U<3;U++)B[Z*4+U]=Math.min(1,I.getComponent(Z,U)*1.15)}C.setAttribute("normal",new It(D,3)),C.setAttribute("color",new It(B,4))}let x=t(e,"bible_c",{small:!0}),p=t(e,"ohia_c",{small:!0});await Promise.all([x.ready,p.ready]),this.paint=x;let g=wr(x),y=wr(x,{leaf:!0}),S=wr(x,{leaf:!0});S.defines.HOLES=1;let _=wr(p,{leaf:!0,sway:.6}),w=wr(x,{leaf:!0,card:!0,sway:0}),b=wr(x,{leaf:!0,sway:0}),v=(C,P,I,D=0)=>{let B=new Qn(C,P,I);return B.frustumCulled=!1,B.count=0,B.visible=!1,B.renderOrder=D,this.scene.add(B),B},M=(C,P,I,D)=>this.sets[C]={list:P,max:I,seen:D,n:0,tris:P.reduce((B,k)=>B+k.geometry.index.count/3,0)};for(let[C,[P,,I,D]]of Object.entries(ch))for(let[B,k]of[["",P],["_far",I]]){let V=d[C+(B||"_near")];if(V){M(C+B,[v(V,_,k)],k,D);continue}let Z=[];f[C+B]&&Z.push(v(f[C+B],g,k));let U=f[C+B+"_L"];if(U){let G=Ss[C]&&!B,H=v(U,G?S:y,k,3);G&&(U.setAttribute("holeA",new wn(new Float32Array(k*4),4)),U.setAttribute("holeB",new wn(new Float32Array(k*3),3))),Z.push(H)}M(C+B,Z,k,D)}let A=N0();for(let[C,[P,I]]of Object.entries(gl))M(C,[v(m[C],A,P)],P,I);for(let[C,P]of Object.entries(u.cards)){let I=new _t,D=P.size/2,[B,k,V]=P.uv,Z=[],U=[],G=[];for(let H of[0,1]){let J=Z.length/3;for(let[oe,Y]of[[-1,0],[1,0],[1,2],[-1,2]])Z.push(H?0:oe*D,P.y+Y*D,H?oe*D:0),U.push(B+V*(oe+1)/2*.99+3e-4,1-(k+V*Y/2*.99+3e-4));G.push(J,J+1,J+2,J,J+2,J+3)}I.setAttribute("position",new Ye(Z,3)),I.setAttribute("uv",new Ye(U,2)),I.setAttribute("normal",new Ye(new Array(24).fill(0).map((H,J)=>J%3===1?1:0),3)),I.setAttribute("color",new Ye(new Array(32).fill(0).map((H,J)=>J%4===3?0:1),4)),I.setIndex(G),M(C+"_card",[v(I,w,rx,3)],rx,460)}this.grassM=X0(),M("grass",[v(Qd(46,.015,.62,.16,11),this.grassM,ox,2)],ox,30),M("grass_far",[v(Qd(13,.05,.66,.15,5),this.grassM,ax,2)],ax,85);for(let[C,P]of[["water",0],["lavafall",1],["sandfall",2]])M(C,[v(q0(P===0?2:1),Y0({value:c},P),12,56)],12,420);M("spray",[v(new Jt(1,1),K0(),40,57)],40,200),M("glow",[v(new Jt(1,1),V0(),110,57)],110,80),M("shade",[v(new Jt(2,2).rotateX(-Math.PI/2),O0(),50,5)],50,60);{let C=new Jt(1,1),P=C.clone().rotateY(Math.PI/2),I=C.clone(),D=B=>new It(new Float32Array([...C.attributes[B].array,...P.attributes[B].array]),B==="uv"?2:3);I.setAttribute("position",D("position")),I.setAttribute("uv",D("uv")),I.deleteAttribute("normal"),I.setIndex([...C.index.array,...[...C.index.array].map(B=>B+4)]),M("shaft",[v(I,G0(),8,58)],8,150)}for(let C of["glow","shade","shaft"])this.sets[C].plain=!0;this.bits={twig:{mesh:v(f.twig_L,b,26,3),list:[]},leaflet:{mesh:v(f.leaflet_L,b,70,3),list:[]}},this.trunk={},this.crown={};for(let C of Object.keys(ch)){let P=u[C];P&&(Ss[C]||C==="loom"||C==="vanilla"||C==="cactus"||C==="cactusN")&&(this.trunk[C]=P.trunk);let I=Ss[C]&&f[C+"_L"];if(I){let D=I.attributes.position,B=new ke,k=new ke,V=[];for(let Z=0;Z<D.count;Z++)B.add(k.fromBufferAttribute(D,Z));B.divideScalar(D.count);for(let Z=0;Z<D.count;Z+=3)V.push(k.fromBufferAttribute(D,Z).distanceTo(B));V.sort((Z,U)=>Z-U),this.crown[C]={c:B,r:V[V.length*.8|0]}}}this.trunk.ohia=[[0,.5,0,.22],[0,1.1,0,.2],[0,1.7,0,.18]],this.trunk.bone=[[0,.4,0,.2],[0,.9,0,.18]],this.trunk.cactusN=this.trunk.cactus=[[0,.4,0,.55],[0,1,0,.6],[0,1.6,0,.55]];let T=async C=>{let P=t(e,C+"_a",{small:!0}),I=t(e,C+"_b",{small:!0});return await Promise.all([P.ready,I.ready]),Z0(P,I)};[this.steel,this.armM]=await Promise.all([T("blade"),T("arms")]),this.bladeGeo=Object.values(h(a))[0];{let C=this.bladeGeo.attributes.position,P=new ke,I=new ke;for(let D=0;D<C.count;D++)P.fromBufferAttribute(C,D),P.set(P.y,-P.x,P.z-.03),P.lengthSq()>I.lengthSq()&&I.copy(P);this.blade=I}this.armG={},l.scene.traverse(C=>{C.isMesh&&(this.armG[C.name]=C.geometry)}),this.solidGeo={ahue:f.ahue_far,column:m.column,gate:m.gate,basalt:m.basalt},await this.life(),this.puffM=D0(),this.puffG=new Jt(1,1)}async life(){let[e,t,n,i]=await Promise.all(["vael","vael_ring","lun","iskra"].map(u=>this.tex(`a/planet_${u}.webp`)));this.sky=new on,this.scene.add(this.sky);let r=new ar(1,40,24),o=(u,h,f,d,m)=>{let x=new ot(r,jd(u));return x.position.set(h,f,d).normalize().multiplyScalar(390),x.scale.setScalar(m),x.renderOrder=51,x.frustumCulled=!1,this.sky.add(x),x},a=o(e,.8,.52,.42,46);a.rotation.set(.3,.4,.38);let l=new ot(new Jt(4.6,4.6),jd(t,!0));l.rotation.x=-1.28,l.renderOrder=52,l.frustumCulled=!1,a.add(l),o(n,.7,.62,-.52,13),o(i,.3,.55,.88,9);let c=new _t;c.setAttribute("position",new Ye([.25,0,0,-.25,0,.05,-.25,0,-.05,.1,.01,.04,-.1,.01,.04,-.02,.05,.4,-.02,.05,.4,-.1,.01,.04,-.16,.02,.74,.1,.01,.04,-.02,.05,.4,.06,.05,.4,.06,.05,.4,-.02,.05,.4,-.16,.02,.74,.1,.01,-.04,-.1,.01,-.04,-.02,.05,-.4,-.02,.05,-.4,-.1,.01,-.04,-.16,.02,-.74,.1,.01,-.04,-.02,.05,-.4,.06,.05,-.4,.06,.05,-.4,-.02,.05,-.4,-.16,.02,-.74],3)),this.birds=new Qn(c,z0(),42),this.birds.frustumCulled=!1,this.scene.add(this.birds),this.flock=[];for(let u=0;u<3;u++)for(let h=0;h<14;h++)this.flock.push({f:u,a:h/14*1.5+this.r()*.3,r:16+this.r()*9,y:this.r()*6,s:1.1+this.r()*.7});{let u=new pr,h=new Jt(1,1);u.index=h.index,u.setAttribute("position",h.attributes.position);let f=new Float32Array(260*4);for(let d=0;d<f.length;d++)f[d]=this.r();u.setAttribute("seed",new wn(f,4)),u.instanceCount=260,this.motes=new ot(u,H0()),this.motes.frustumCulled=!1,this.motes.renderOrder=59,this.scene.add(this.motes)}this.home=[new ke(70,26,-30),new ke(150,8,45),new ke(230,30,10)],this.wind=new Qn(new Jt(1,1),k0(),46),this.wind.frustumCulled=!1,this.wind.renderOrder=58,this.scene.add(this.wind),this.gust=Array.from({length:46},()=>({p:new ke(1e6,0,0),l:2+this.r()*4}))}air(e,t){let n=yn[e].mote,i=this.motes.material.uniforms;this.motes.visible=!!n&&t>.02,this.birds.visible=e!==Rr,n&&(i.vel.value.copy(n.vel),i.col.value.copy(n.col),i.size.value=n.size,i.streak.value=n.long,i.amount.value=t,this.motes.geometry.instanceCount=Math.round(260*Math.max(.4,this.quality)))}living(e,t,n,i){this.sky.position.copy(t);let r=new Me,o=new dt,a=new $n,l=new ke,c=new ke(1,1,1),u=n.V.length();for(let g of this.home)g.x<t.x-40&&(g.x+=260+this.r()*60,g.y=t.y+(this.r()-.3)*40,g.z=t.z+(this.r()-.5)*110);this.flock.forEach((g,y)=>{let S=this.home[g.f],_=g.a+i*(g.f%2?-.42:.42),w=g.f%2?-1:1;l.set(S.x+Math.cos(_)*g.r,S.y+g.y+Math.sin(i*.5+y)*1.2,S.z+Math.sin(_)*g.r),a.set(.35*w,-_-Math.PI/2*w,0,"YXZ"),this.birds.setMatrixAt(y,r.compose(l,o.setFromEuler(a),c.setScalar(g.s)))}),this.birds.instanceMatrix.needsUpdate=!0;let h=Math.min(1,Math.max(0,(u-15)/18));if(this.wind.material.uniforms.k.value=h,this.wind.visible=h>.01,!this.wind.visible)return;let f=n.V.clone().divideScalar(u),d=new ke().crossVectors(f,gi).normalize(),m=new ke().crossVectors(d,f),x=new ke,p=new ke;this.gust.forEach((g,y)=>{if(l.copy(g.p).sub(t),l.dot(f)<-6||l.lengthSq()>2600){let S=this.r()*6.28,_=2.2+this.r()*8;g.p.copy(t).addScaledVector(f,10+this.r()*32).addScaledVector(d,Math.cos(S)*_).addScaledVector(m,Math.sin(S)*_)}l.copy(g.p).sub(t),x.copy(f),p.crossVectors(x,l).normalize().cross(x).normalize(),p.crossVectors(x,l).normalize(),r.makeBasis(x.clone().multiplyScalar(g.l),p.clone().multiplyScalar(.018),new ke().crossVectors(x,p)).setPosition(g.p),this.wind.setMatrixAt(y,r)}),this.wind.instanceMatrix.needsUpdate=!0}arms(e,t,n,i,r){if(!this.armG)return;let o=this.T||={f:new ke,sh:new ke,w:new ke,d:new ke,e:new ke,x:new ke,y:new ke,z:new ke,q:new dt,m:new Me,yaw:null},a=.262,l=.275;o.f.set(0,0,-1).applyQuaternion(t);let c=Math.atan2(-o.f.x,-o.f.z);Math.abs(o.f.y)>.93&&o.yaw!==null&&(c=o.yaw),o.yaw===null&&(o.yaw=c);let u=c-o.yaw;u=Math.atan2(Math.sin(u),Math.cos(u)),o.yaw+=u*Math.min(1,i*7);let h=-Math.sin(o.yaw),f=-Math.cos(o.yaw),d=-f,m=h;for(let x of e){if(!x.gear)continue;let p=x.i?1:-1;if(!x.fist){let M=A=>{let T=new ot(this.armG[A],this.armM);return T.frustumCulled=!1,T};x.fist=M("fist"),x.fist.scale.x=x.i?-1:1,x.gear.add(x.fist),x.fore=M("forearm"),x.up=M("upper"),this.scene.add(x.fore,x.up),x.fore.matrixAutoUpdate=x.up.matrixAutoUpdate=!1}x.gear.updateWorldMatrix(!0,!1);let g=x.gear.matrixWorld,y=ix;o.w.set(x.i?-y.wrist[0]:y.wrist[0],y.wrist[1],y.wrist[2]),o.w.applyMatrix4(g),o.sh.set(n.x+d*p*.185-h*.05,n.y-.235,n.z+m*p*.185-f*.05),o.d.copy(o.sh).sub(o.w);let S=o.d.length();S>a+l-.01&&(o.sh.copy(o.w).addScaledVector(o.d,(a+l-.01)/S),o.d.copy(o.sh).sub(o.w),S=a+l-.01),S=Math.max(S,.08),o.d.divideScalar(S);let _=(S*S+a*a-l*l)/(2*S),w=Math.sqrt(Math.max(0,a*a-_*_));o.e.set(d*p*.55-h*.25,-1,m*p*.55-f*.25),o.e.addScaledVector(o.d,-o.e.dot(o.d)).normalize().multiplyScalar(w).addScaledVector(o.d,_).add(o.w);let b=(M,A,T,C)=>{o.z.copy(T).sub(A).normalize(),o.y.copy(C).addScaledVector(o.z,-C.dot(o.z)),o.y.lengthSq()<.01&&o.y.set(0,1,0).addScaledVector(o.z,-o.z.y),o.y.normalize(),o.x.crossVectors(o.y,o.z),M.matrix.makeBasis(o.x,o.y,o.z),x.i&&(M.matrix.elements[0]*=-1,M.matrix.elements[1]*=-1,M.matrix.elements[2]*=-1),M.matrix.setPosition(A),M.matrixWorldNeedsUpdate=!0},v=(o.bk||=new ke).set(x.i?-y.back[0]:y.back[0],y.back[1],y.back[2]).transformDirection(g);b(x.fore,o.w,o.e,v),b(x.up,o.e,o.sh,v),x.fore.visible=x.up.visible=r||!!x.demo}}gear(){let e=new on,t=new ot(this.bladeGeo,this.steel);return t.matrixAutoUpdate=!1,t.matrix.makeBasis(new ke(0,-1,0),new ke(1,0,0),new ke(0,0,1)).setPosition(0,0,-.03),e.add(t),e}spots(e){if(e.spots)return e.spots;let t=e.vis||e.geo,n=t.attributes.position,i=t.index,r=[],o=[],a=[],l=new ke,c=new ke,u=new ke,h=new ke,f=this.r,d=new pt().setFromBufferAttribute(n),m=d.max.y-d.min.y,x=[],p=0;for(let M=0;M<i.count;M+=3)l.fromBufferAttribute(n,i.getX(M)),c.fromBufferAttribute(n,i.getX(M+1)),u.fromBufferAttribute(n,i.getX(M+2)),h.copy(c).sub(l).cross(u.clone().sub(l)),p+=h.length(),x.push(p);for(let M=0;M<(e.cave?1700:1e3);M++){let A=f()*p,T=0,C=x.length-1;for(;T<C;){let V=T+C>>1;x[V]<A?T=V+1:C=V}let P=T*3;l.fromBufferAttribute(n,i.getX(P)),c.fromBufferAttribute(n,i.getX(P+1)),u.fromBufferAttribute(n,i.getX(P+2)),h.copy(c).sub(l).cross(u.clone().sub(l)).normalize();let I=f(),D=f();I+D>1&&(I=1-I,D=1-D);let B=l.clone().addScaledVector(c.sub(l),I).addScaledVector(u.sub(l),D),k=(B.y-d.min.y)/m;h.y<-.4&&a.push({p:B.clone(),n:h.clone(),h:k}),h.y>.8?r.push({p:B,n:h.clone(),h:k}):(e.cave?h.y<-.55||k>.7&&Math.abs(h.y)<.5:k>.5&&h.y<.35)&&o.push({p:B.addScaledVector(h,.1),n:h.clone(),h:k})}let g=new Gn(new ke,gi),y=M=>(g.origin.copy(M.p).addScaledVector(M.n,.15),!e.bvh.raycastFirst(g,at)),S=new Gn(new ke,new ke(0,-1,0)),_=(M,A)=>{let T=0;for(let C=0;C<6;C++){let P=C*1.047;S.origin.set(M.p.x+Math.cos(P)*A,M.p.y+1.2,M.p.z+Math.sin(P)*A);let I=e.bvh.raycastFirst(S,at);I&&Math.abs(I.distance-1.2)<.7&&T++}return T},w=[],b=[];for(let M of r){if(M.h<.5||M.n.y<.84||!y(M))continue;let A=_(M,.9);A>=5?w.push(M):A>=2&&A<=4&&b.push(M)}let v=[];if(e.cave)for(let M of a){S.origin.copy(M.p),S.origin.y-=.2;let A=e.bvh.raycastFirst(S,at);(!A||A.distance>4)&&v.push({p:M.p,n:M.n,h:M.h,L:A?A.distance+.3:26,open:!A})}return e.spots={top:r,side:o,flat:w,edge:b,under:a,drops:v}}dress(e){if(e.kind?.prop)return;let t=this.r,n=e.scale,i=[],r=[],o=new dt,a=new Me,l=new dt;e.things=i,e.lawn=r;let c=(U,G,H,J,oe,Y,ae,ge=0)=>{let we=new Float32Array(a.compose(G,H,new ke(J,oe,Y)).elements);we[7]=ge;let ce={k:U,p:G,m:we,size:ae,b:ge};return(U==="grass"?r:i).push(ce),ce};if(e.name==="ahue"){c("ahue",e.pos,o,n,n,n,30*n,_s),this.rocks.set(e,e);return}let u=this.spots(e.kind),{top:h,side:f,flat:d,edge:m,under:x,drops:p}=u,g=!!e.kind.cave,y=Math.abs(e.pos.x)<5,S=U=>U[t()*U.length|0],_=U=>U.p.clone().multiplyScalar(n).add(e.pos),w=U=>this.biomeAt(U.p.x*n+e.pos.x),b=u.high||=h.filter(U=>U.h>.45),v=(U,G,H,J,oe=t()*6.28,Y=0)=>{let ae=ch[U],[ge,we]=ae?[ae[4],ae[5]]:gl[U]?[gl[U][2],gl[U][3]]:[1,1],ce=(ge+t()*(we-ge))*J;o.setFromUnitVectors(gi,gi.clone().lerp(G.n,H).normalize()).multiply(l.setFromAxisAngle(gi,oe));let Ve=_(G);return Y&&Ve.addScaledVector(G.n,-Y*ce),c(U,Ve,o,ce,ce,ce,ce*(Ss[U]?14:5),w(G))},M=(U,G)=>v("shade",{p:U.p.clone().addScaledVector(U.n,.05/n),n:U.n},1,G),A=Math.min(1.15,.55+n*.32),T=U=>Math.atan2(-(U.p.z-e.kind.centre.z),U.p.x-e.kind.centre.x),C=(U,G,H)=>{let J=gl[U],oe=(J[2]+t()*(J[3]-J[2]))*H,Y=_(G);Y.y-=.25*oe,c(U,Y,o.identity(),oe,oe,oe,oe*5,w(G)),this.addSolid&&(e.extra||=[]).push(this.addSolid(U,Y,oe))};if(e.scenery){let U=e.giant?Math.min(1.6,n*.14):1;for(let G=0,H=Math.min(e.giant?26:13,d.length*.6);G<H;G++){let J=S(d),oe=w(J),Y=oe===Ws?"bark":oe===_s?S(["rubber","honey"]):oe===ys?S(["cactus","bone"]):oe===Rr?"ohia":null;Y&&(v(Y,J,.1,U*(Ss[Y]?.9:1.6),void 0,.01).only=Ss[Y]?"_card":"_far")}this.rocks.set(e,e);return}if(!y)for(let U=0,G=Math.min(7,Math.round(d.length/14+t()*2));U<G&&d.length;U++){let H=S(d),J=w(H),oe=t();J===Ws?oe<.62?(v("bark",H,.08,A,void 0,.01),M(H,3)):(v("loom",H,.1,A),M(H,1.6)):J===ys?oe<.38?(v("cactus",H,.06,A),M(H,1.3)):oe<.56?(v("bone",H,.1,1),M(H,1.2)):oe<.84?C("column",H,A):i.some(Y=>Y.k==="gate")||C("gate",H,A):J===Rr?oe<.5?(v("ohia",H,.12,A),M(H,1.8)):C("basalt",H,A):J===lh?v("crystal",H,.3,1.5):J===_s?(oe<.36?v("rubber",H,.08,A,void 0,.01):oe<.66?v("honey",H,.08,A,void 0,.01):oe<.82?v("vanilla",H,.1,A):v("loom",H,.1,A),M(H,2.6)):(oe<.6?v("cactusN",H,.06,A):v("kava",H,.1,A*1.4),M(H,1.3))}for(let U=0,G=m.length&&!y?Math.round(t()*3):0;U<G;U++){let H=S(m),J=w(H),oe=T(H)+(t()-.5)*.7;J===Ws?v("loom",H,.15,A*.9,oe):J===ys?v("bone",H,.3,.9,oe):J===Rr?v("ohia",H,.2,.85,oe):J===_s?v("mangrove",H,.15,A,oe):J===sx&&v("kava",H,.3,1,oe)}let P=g?[]:u.wall||=f.filter(U=>U.h>.55&&Math.abs(U.n.y)<.5);for(let U=0,G=P.length?1+t()*4:0;U<G;U++){let H=S(P),J=w(H);J===Ws||J===_s&&t()<.3?v("tea",H,.55,1.1):J===ys&&t()<.3&&v("agaveB",H,.6,.8)}for(let U=0,G=4+t()*6;U<G&&b.length;U++){let H=S(b),J=w(H);J===Ws?(v(t()<.5?"kava":"tea",H,.5,y?.7:.9),M(H,.9)):J===ys?(v("salt",H,.7,1),v(t()<.5?"agaveA":"salt",S(b),.6,.8)):J===Rr?(v("agaveA",H,.5,1),v("agaveB",S(b),.5,.9)):J===lh?v("crystal",H,.8,.8):J===_s?(v(t()<.6?"kava":"loom",H,.4,.9),M(H,.9)):(v("moon",H,.6,1.3),v("kava",S(b),.4,1))}if(b.length)for(let U=0,G=2+t()*9;U<G;U++){let H=S(b),J=w(H);(J===Ws||J===sx)&&v("marigold",H,.7,1)}for(let U=0;U<(g?20:8)&&h.length;U++){let G=S(h);yn[w(G)].glow&&v("glow",G,0,1)}if(b.length)for(let U=0,G=Math.min(190,b.length*1.1*n*n*.6);U<G;U++){let H=S(b),J=w(H);if(J===Rr||J===lh||Math.sin(H.p.x*1.3+e.pos.x)+Math.sin(H.p.z*1.7)<(J===ys?.8:-.9))continue;let oe=(.8+t()*.7)*(J===_s?1.1:J===ys?.8:1);o.setFromUnitVectors(gi,gi.clone().lerp(H.n,.8).normalize()).multiply(l.setFromAxisAngle(gi,t()*6.28)),c("grass",_(H),o,oe*1.15,oe,oe*1.15,1,J)}let I=u.hang||=g?x:f.filter(U=>U.h>.6);if(I.length)for(let U=0,G=g?9:t()*3;U<G;U++){let H=S(I);w(H)===_s&&v("cacao",{p:H.p,n:gi},0,1,g?void 0:Math.atan2(H.n.x,H.n.z))}if(x.length)for(let U=0,G=g?30:9;U<G;U++){let H=S(x);w(H)===lh&&v("icicle",{p:H.p,n:gi},0,g?1.25:1)}let D={[Ws]:["water",.3],[ys]:["sandfall",.5],[Rr]:["lavafall",.55],[_s]:["water",.7]},B=g?[]:u.rim||=f.filter(U=>U.h>.78&&Math.abs(U.n.y)<.3),k=new dt,V=(U,G,H,J,oe,Y)=>{if(c(U,G,k.setFromAxisAngle(gi,oe),H,J,1,J,Y),U==="sandfall")return;let ae=U==="water"?3:1;for(let ge=0;ge<ae;ge++){let we=U==="water"?H*1.5+1.5+ge:H*3.2,ce=c("spray",U==="water"?G.clone().add(new ke(Math.sin(oe)*(ge?2.6:.5),ge?-J*(.5+ge*.2):-.4,Math.cos(oe)*(ge?2.6:.5))):G.clone().add(new ke(0,-2.5,0)),o.identity(),we,we,we,we,Y);ce.m[7]=U==="water"?0:1}};if(!y&&B.length){let U=S(B),G=w(U),[H,J]=D[G]||["",0];if(t()<J){let oe=_(U);V(H,oe,(H==="lavafall"?2.8:2.6)+t()*2.8,H==="lavafall"?Math.max(20,oe.y+112):24+t()*22,Math.atan2(U.n.x,U.n.z),G)}}let Z=g?u.deep||=p.filter(U=>U.open):[];if(g&&p.length)for(let U=0;U<6;U++){let G=S(U<4&&Z.length?Z:p),H=w(G),J=D[H];if(!J||H===Ws)continue;let oe=_(G);V(J[0],oe,(J[0]==="lavafall"?1.5:1)+t()*1.6,G.open&&J[0]==="lavafall"?oe.y+112:G.L*n,t()*6.28,H)}for(let[U,G,H]of d1[e.name]||[]){let J=26*n,oe=new ke(U,G,H).multiplyScalar(n).add(e.pos);if(this.biomeAt(oe.x)===ys)for(let Y=0;Y<2;Y++)c("shaft",oe.clone().add(new ke(t()*2,4*n,t()*2)),o.setFromUnitVectors(gi,new ke(-.3,1,-.3).normalize()),3.4-Y,J,3.2-Y,J)}this.rocks.set(e,e)}undress(e){this.rocks.delete(e);let t=this.todo.indexOf(e);t>=0&&this.todo.splice(t,1);for(let n of e.extra||[])this.dropSolid(n);e.extra=null}later(e){this.todo.push(e)}finish(){for(;this.todo.length;)this.dress(this.todo.shift())}clear(){for(let e of this.puffs.values())this.scene.remove(e);this.puffs.clear(),this.rocks.clear(),this.todo.length=0;for(let e of Object.values(this.bits||{}))e.list.length=0;for(let e of this.bursts)this.scene.remove(e.m);this.bursts.length=0}can(e){let t=new ot(this.puffG,this.puffM.clone());t.material.uniforms.uSeed.value=e.phase,t.material.uniforms.uCool.value=yn[this.biomeAt(e.pos.x)].gas,t.position.copy(e.pos),t.renderOrder=55,this.scene.add(t),this.puffs.set(e,t)}canGone(e){let t=this.puffs.get(e);t&&this.scene.remove(t),this.puffs.delete(e)}canTaken(e){let t=this.puffs.get(e);t&&(this.puffs.delete(e),this.bursts.push({m:t,t:0}))}frame(e,t,n,i,r){this.living(e,n,i,performance.now()/1e3);for(let[d,m]of this.puffs)m.visible=d.pos.distanceTo(n)<170,m.position.y=d.pos.y+Math.sin(performance.now()/900+d.phase)*.3,m.material.uniforms.uSize.value=2.6;for(let d of[...this.bursts])d.t+=e*1.6,d.m.material.uniforms.uSize.value=2.6+d.t*6,d.m.material.uniforms.uFade.value=Math.max(0,1-d.t),d.t>1&&(this.scene.remove(d.m),this.bursts.splice(this.bursts.indexOf(d),1));if(this.todo.length&&this.dress(this.todo.shift()),this.fallBits(e),this.grassM.uniforms.uYou.value.copy(i.C),this.again-=e,this.again>0)return;this.again=.075,this.turn=!this.turn;let o=this.quality,a=new ke,l=i.C,c=this.sets,u=this.turn||this.first!==2;this.first=2;for(let[d,m]of Object.entries(c))(u||!d.startsWith("grass"))&&(m.n=0);let h=this.near=[];for(let d of this.rocks.keys()){let m=d.centre.distanceTo(n)-d.radius;m<(d.giant?460:300)&&h.push([m,d])}h.sort((d,m)=>d[0]-m[0]),this.trees.length=0,this.posts.length=0;let f=(d,m,x)=>{let p=c[d];if(!p||p.n>=p.max)return!1;for(let g of p.list){let y=p.n*16,S=g.instanceMatrix.array;S.set(m.m,y),p.plain?S[y+7]=0:S[y+3]=x;let _=g.geometry.attributes.holeA;_&&(_.array.set(m.holeA||h1,p.n*4),g.geometry.attributes.holeB.array.set(m.holeB||f1,p.n*3))}return p.n++,!0};for(let[d,m]of h){if(d<16&&!m.scenery)for(let x of m.things){let p=this.trunk[x.k];p&&x.p.distanceTo(l)<x.size+4&&(Ss[x.k]&&x.k!=="ahue"&&this.trees.push(x),x.k!=="ahue"&&this.posts.push(...x.balls||=p.map(([g,y,S,_])=>({p:new ke(g,y,S).applyMatrix4(lx(x)),r:_*Math.hypot(x.m[0],x.m[1],x.m[2])*.92}))))}for(let x of m.things){a.copy(x.p).sub(n);let p=a.length();if(p>9&&a.dot(r)<p*.12-x.size*1.6)continue;let g=ch[x.k];if(!g){let S=c[x.k];p<S.seen*(S.seen>150?1:o)&&f(x.k,x,S.seen);continue}let y=g[3]*(Ss[x.k]?1:.6+.4*o);if(x.only==="_card"||Ss[x.k]&&p>y*.9){f(x.k+"_card",x,460);continue}p>y||p<g[1]*(.5+.5*o)&&!x.only&&f(x.k,x,y)||f(x.k+"_far",x,x.only?260:y)}if(u&&d<80){let x=85*(.5+.5*o);for(let p of m.lawn){a.copy(p.p).sub(n);let g=a.length();g>x||g>5&&a.dot(r)<g*.15-1||g<15&&f("grass",p,200)||f("grass_far",p,x)}}}this.tris=0;for(let[d,m]of Object.entries(c))if(this.tris+=m.n*m.tris,!(!u&&d.startsWith("grass"))){for(let x of m.list)if(x.count=m.n,x.visible=m.n>0,m.n){x.instanceMatrix.clearUpdateRanges(),x.instanceMatrix.addUpdateRange(0,m.n*16),x.instanceMatrix.needsUpdate=!0;let p=x.geometry.attributes.holeA;p&&(p.needsUpdate=!0,x.geometry.attributes.holeB.needsUpdate=!0)}}}brush(e,t,n){let i=e.C,r=e.V.length();for(let o of this.trees){let a=this.crown[o.k];if(!a)continue;let l=Math.hypot(o.m[0],o.m[1],o.m[2]);if(!((o.heart||=a.c.clone().applyMatrix4(lx(o))).distanceTo(i)<a.r*l*.95&&r>4)){o.in=!1;continue}o.in?(o.acc+=r*t,o.acc>1.3&&(o.acc=0,this.snap(i,e.V,2,6),n(.45))):(o.in=!0,o.acc=0,o.holeA=[i.x,i.y,i.z,1.05],e.V.multiplyScalar(.95),n(1),this.snap(i,e.V,5,12)),o.holeB=[i.x,i.y,i.z]}}snap(e,t,n,i){let r=this.r,o=(a,l,c)=>{a.list.length>=l&&a.list.shift(),a.list.push({p:new ke(e.x+(r()-.5)*1.5,e.y+(r()-.3)*1.5,e.z+(r()-.5)*1.5).addScaledVector(t,.03),v:t.clone().multiplyScalar(.25+r()*.45).add(new ke((r()-.5)*c,r()*c*.7,(r()-.5)*c)),q:new dt(r()-.5,r()-.5,r()-.5,r()-.5).normalize(),w:new ke((r()-.5)*9,(r()-.5)*9,(r()-.5)*9),t:0,s:.55+r()*.8})};for(let a=0;a<n;a++)o(this.bits.twig,26,5);for(let a=0;a<i;a++)o(this.bits.leaflet,70,7)}fallBits(e){let t=new Me,n=new dt,i=new ke;for(let[r,o]of Object.entries(this.bits)){let a=r==="leaflet",l=a?4.5:3.5;o.list=o.list.filter(c=>(c.t+=e)<l),o.list.forEach((c,u)=>{c.v.y-=(a?4.5:12)*e,c.v.multiplyScalar(Math.exp(-(a?2.2:.35)*e)),a&&(c.v.x+=Math.sin(c.t*5+u)*3*e,c.v.z+=Math.cos(c.t*4+u*2)*3*e),c.p.addScaledVector(c.v,e),n.set(c.w.x*e*.5,c.w.y*e*.5,c.w.z*e*.5,1).normalize(),c.q.premultiply(n);let h=c.s*(a?.8:1)*Math.min(1,(l-c.t)*2);t.compose(c.p,c.q,i.setScalar(h)),t.elements[3]=400,o.mesh.setMatrixAt(u,t)}),o.mesh.count=o.list.length,o.mesh.visible=o.list.length>0,o.mesh.instanceMatrix.needsUpdate=!0}}};var yt=N,bs=new URLSearchParams(location.search),jo=bs.has("auto"),Ir=s=>document.getElementById(s),ws=fs.clamp,We=new Su({antialias:!0,preserveDrawingBuffer:bs.has("auto"),powerPreference:"high-performance"});We.setPixelRatio(Math.min(2,devicePixelRatio));We.setSize(innerWidth,innerHeight);We.xr.enabled=!0;We.xr.setReferenceSpaceType("local-floor");var Ki=1;try{Ki=+localStorage.getItem("gr_sharp")||1}catch{}We.xr.setFramebufferScaleFactor(+(bs.get("res")||Ki));We.setClearColor(14014687);document.body.prepend(We.domElement);var Yn=new Is,kt=new rn(75,innerWidth/innerHeight,.05,900),ii=new on;ii.add(kt);Yn.add(ii);ii.rotation.y=-Math.PI/2;kt.position.y=1.6;addEventListener("resize",()=>{We.xr.isPresenting||(kt.aspect=innerWidth/innerHeight,kt.updateProjectionMatrix(),We.setSize(innerWidth,innerHeight))});var p1=["cragA0","cragB0","cragA1","cragB1","hangA0","hangB0","hangB1","hangC0","arch0","twist0"],cx={arch0:[[-9,0,0],[9,0,0]],twist0:[[-26,0,-3],[-14,-4,-1],[-3,3,2],[8,-3,4],[18,3,5],[26,0,6]]},ph=new Tu,m1=new cr,Xs={},Nr={},Dt,ni,ne,ht,g1,jt=new ah,qn=new oh(Yn,jt),hh=(s,e={})=>new Promise(t=>m1.load(s,n=>{n.colorSpace=Bn,n.flipY=!1,n.anisotropy=4,Object.assign(n,e),t(n)},void 0,()=>t(null))),ux=0,Cr=s=>s.then(e=>(ux++,Ir("bar").style.width=Math.min(100,ux/26*100)+"%",e));var x1=new Ti(new Uint8Array([104,90,70,255]),1,1);x1.needsUpdate=!0;async function v1(){await tx(We),await Promise.all([...p1.map(async n=>{let i=Yo(We,n+"_c",{small:!0}),r=Yo(We,n+"_n",{small:!0}),[o]=await Promise.all([Cr(qo(ph,n)),Cr(i.ready),r.ready]);o.scene.updateMatrixWorld(!0);let a,l;o.scene.traverse(c=>{if(!c.isMesh)return;let u=c.geometry.clone().applyMatrix4(c.matrixWorld);c.name.includes("_col")||c.parent?.name.includes("_col")?l=u:a=u});for(let c of Object.keys(l.attributes))c!=="position"&&l.deleteAttribute(c);Xs[n]=new fl(n,l,cx[n]?.map(([c,u,h])=>new yt(c,h,-u))),Xs[n].vis=a,Nr[n]={geo:a,c:i,b:r,cave:!!cx[n],list:[],slots:{},tris:a.index.count/3}}),Cr(hh("a/sky.jpg",{wrapS:an,flipY:!0})).then(n=>{if(!n)return;g1=n;let i=new ot(new ar(400,32,20),U0(n));i.frustumCulled=!1,i.renderOrder=50,Yn.add(i)}),Cr(hh("a/ground.webp",{wrapS:an,wrapT:an})).then(n=>{n&&(ml.value=n)}),Cr(hh("a/rock.webp",{wrapS:an,wrapT:an})).then(n=>{n&&(Jd.value=n)}),jt.load("a/wind.mp3")]);let s=Yo(We,"stone");s.ready.then(()=>{Wo.value=s.value}).catch(n=>console.warn("close-up stone: "+n.message));let e=await Cr(qo(ph,"far"));e.scene.updateMatrixWorld(!0),e.scene.traverse(n=>{if(!n.isMesh)return;let i=Nr[n.name.replace("_far","")];i&&(i.farGeo=n.geometry.clone().applyMatrix4(n.matrixWorld),i.farTris=i.farGeo.index.count/3)}),ht=new uh(Yn,ph,hh),await Cr(ht.load(We,Yo));let t=n=>{let i=n.clone();for(let r of Object.keys(i.attributes))r!=="position"&&i.deleteAttribute(r);return i};for(let[n,i]of Object.entries(ht.solidGeo))Xs[n]=new fl(n,t(i)),Xs[n].prop=n!=="ahue";for(let n of Object.values(Xs))!n.prop&&n.name!=="ahue"&&(ht.spots(n),await new Promise(i=>setTimeout(i,0)))}function y1(s,e,t){let n=(s.cave?9:e)+(t?"f":"");if(s.slots[n])return s.slots[n];let i=s.cave?9:t?40:20,r=new Qn(t&&s.farGeo||s.geo,W0(s.c,s.b,e,{far:t,cave:s.cave}),i);return r.frustumCulled=!1,r.count=0,Yn.add(r),s.slots[n]={m:r,max:i,tris:t&&s.farTris||s.tris,n:0}}var fC=new Is;Yn.environmentIntensity=1.1;var mh=new dr(16773340,2.6);mh.position.copy(th).multiplyScalar(50);var hp=new Na(12374783,9276040,1.1),_1=new Ne(9276040),S1=new Ne(1.6,.34,.08);Yn.add(mh,hp);var Et=[0,1].map(s=>({i:s,ray:new on,grip:new on,src:null,trig:0,was:!1,tried:0,grab:!1,A:!1,B:!1,x:0,y:0,rope:F0(),from:new yt,dir:new yt(1,0,0),target:null,tip:1})),M1=new Pa(.55,1,28),b1=new Aa(.28,16);for(let s of Et){Yn.add(s.rope);let e=t=>new ot(t,new fi({color:s.i?16753183:3528447,transparent:!0,opacity:.95,depthTest:!1,toneMapped:!1}));s.dot=new on,s.dot.add(e(M1),e(b1)),s.dot.visible=!1,s.dot.renderOrder=60,Yn.add(s.dot),s.claw=new ot(new Ra(.07,.26,6),new ss({color:9146520,metalness:.9,roughness:.35})),s.claw.visible=!1,Yn.add(s.claw),ii.add(s.grip)}for(let s of[0,1]){let e=We.xr.getController(s),t=We.xr.getControllerGrip(s);ii.add(e,t),e.addEventListener("connected",n=>{let i=n.data;if(!i.gamepad||i.hand)return;let r=Et[i.handedness==="left"?0:1];r.src=i,r.ray=e,r.gear&&t.add(r.gear),r.xr=t}),e.addEventListener("disconnected",n=>{for(let i of Et)i.src===n.data&&(i.src=null,i.trig=0,ne?.release(i.i))})}var Zo=s=>Math.round(s).toLocaleString("en-GB"),Pr=$d(512,224,.17,(s,e,t,n)=>{s.fillStyle="rgba(6,9,14,.86)",s.beginPath(),s.roundRect(4,4,e-8,t-8,26),s.fill(),s.strokeStyle="rgba(255,255,255,.14)",s.lineWidth=3,s.stroke(),s.fillStyle="#9fb0c4",s.font="600 26px system-ui",s.fillText("GAS",30,48),s.textAlign="center",s.fillStyle="#35d6ff",s.fillText(n.region.toUpperCase(),e/2,48),s.fillStyle="#9fb0c4",s.textAlign="right",s.fillText(Math.round(n.gas)+"%",e-30,48),s.textAlign="left",s.fillStyle="rgba(255,255,255,.14)",s.fillRect(30,62,e-60,20),s.fillStyle=n.gas<25?"#ff5a3c":"#ffa21f",s.fillRect(30,62,(e-60)*n.gas/100,20),s.fillStyle="#fff",s.font="700 64px system-ui",s.fillText(Zo(n.dist)+" m",30,152),s.textAlign="right",s.font="600 34px system-ui",s.fillText(Math.round(n.speed*3.6)+" km/h",e-30,148),s.textAlign="left",s.fillStyle="#9fb0c4",s.font="600 24px system-ui",s.fillText("BEST "+Zo(n.best)+" m",30,196),s.textAlign="right",s.fillStyle=n.fps<68?"#ff5a3c":"#7ee0a0",s.font="800 40px system-ui",s.fillText(n.fps+" fps",e-30,200),s.textAlign="left"}),Ms=$d(1024,716,2.3,(s,e,t,n)=>{s.fillStyle="rgba(6,9,14,.84)",s.beginPath(),s.roundRect(6,6,e-12,t-12,44),s.fill(),s.fillStyle="#ffa21f",s.font="800 54px system-ui",s.fillText(n.title,60,96),s.fillStyle="#fff",s.font="600 38px system-ui",n.lines.forEach((i,r)=>{let o=176+r*73;Array.isArray(i)?(s.fillStyle="#35d6ff",s.fillText(i[0],60,o),s.fillStyle="#fff",s.fillText(i[1],330,o)):(s.fillStyle="#c9d4e2",s.fillText(i,60,o))})});Yn.add(Ms);Ms.visible=!1;var w1=[["Trigger","point at a rock and hold: rope"],["Let go","on the way up, to fling"],["A or X","gas boost where you look"],["Grip","rope stops pulling, just swing"],["Sticks","left walks, right turns"],["Y","jump to the next biome"],["Halfsong","hunts you. White ring? Slash it!"]],fp=B0();kt.add(fp);var te={first:bs.has("region")?+bs.get("region")%yn.length:0,best:0,dist:0,state:"ready",fade:0,fps:0,startX:0};try{te.best=+localStorage.getItem("gr_best")||0}catch{}var Ko=new yt,Jo=new dt,Pi=new yt,Dr=new yt,gh=!1,$o=0;function Lr(){for(let e of Object.values(Nr))e.list.length=0;ht.clear(),ni=new $u,ne=new Qu(ni),ne.pulse=(e,t)=>{for(let n of Et)(e===2||n.i===e)&&n.src?.gamepad?.hapticActuators?.[0]?.pulse?.(t,t>.5?70:35)},ne.event=T1,Dt=new eh(ni,Xs,bs.get("seed")?+bs.get("seed"):7+$o,te.first),ht.biomeAt=e=>Dt.biome(e)%yn.length,$o++,ne.posts=ht.posts,ht.addSolid=(e,t,n)=>ni.add(Xs[e],t,n),ht.dropSolid=e=>ni.remove(e),Dt.onAdd=e=>{Nr[e.name]?.list.push(e),ht.later(e)},Dt.onRemove=e=>{let t=Nr[e.name]?.list;t&&t.splice(t.indexOf(e),1),ht.undress(e)},Dt.onCan=e=>ht.can(e),Dt.onCanGone=e=>ht.canGone(e);for(let e of[...ni.rocks])Dt.onAdd(e);Dt.grow(330),ht.finish();let s=ni.ray(new yt(1.5,30,0),new yt(0,-1,0),60);ne.C.set(1.5,s.point.y+.9,0),ne.safe.copy(ne.C),te.startX=1.5,te.dist=0,te.state="run",te.fade=1,te.ending=0,Nt.next=1.2,Nt.held=[0,0],Ms.redraw({title:te.why?`${te.why}   \xB7   ${Zo(te.last)} m`:$o>1?`${Zo(te.last)} m   \xB7   best ${Zo(te.best)} m`:"HOOK, SWING, LET GO",lines:w1}),Ms.visible=!0,Ms.position.set(4.6,ne.C.y+.75,-2.7),Ms.rotation.y=-Math.PI/2+.5;for(let e of Et)e.rope.visible=e.claw.visible=!1,e.was=!1,e.tip0=null;te.why="",qn.reset(),dp()}function T1(s,e){let t=Et[e];s==="hook"?(t.tip=0,t.shot=t.from.clone(),jt.fire(),setTimeout(()=>jt.bite(),60)):s==="miss"?jt.miss():s==="fling"?jt.fling():s==="land"?jt.thud(.5):s==="bump"&&jt.thud(.8)}function E1(){let s=We.xr.isPresenting?We.xr.getCamera():kt;kt.updateMatrixWorld();let e=(We.xr.isPresenting,kt.matrix);Ko.setFromMatrixPosition(e).applyAxisAngle(new yt(0,1,0),ii.rotation.y),Jo.setFromRotationMatrix(e).premultiply(ii.quaternion),Pi.set(0,0,-1).applyQuaternion(Jo),gh&&(ne.C.x+=ws(Ko.x-Dr.x,-.3,.3),ne.C.z+=ws(Ko.z-Dr.z,-.3,.3)),Dr.copy(Ko),gh=!0}function dp(){ii.position.set(ne.C.x-Dr.x,ne.C.y-.85+(te.dip||0),ne.C.z-Dr.z),ii.updateMatrixWorld(!0)}function A1(s){ii.rotation.y+=s,R1(),dp()}function R1(){Ko.setFromMatrixPosition(kt.matrix).applyAxisAngle(new yt(0,1,0),ii.rotation.y),Dr.copy(Ko)}var bt={yaw:0,pitch:0,keys:{},b:[0,0]},Nt={next:1,held:[0,0],hand:0},Zi=!1;We.domElement.addEventListener("mousedown",s=>{Zi&&(document.pointerLockElement!==We.domElement&&We.domElement.requestPointerLock?.(),bt.b[s.button===2?1:0]=1)});addEventListener("mouseup",s=>bt.b[s.button===2?1:0]=0);addEventListener("contextmenu",s=>s.preventDefault());addEventListener("mousemove",s=>{document.pointerLockElement&&(bt.yaw-=s.movementX*.0022,bt.pitch=ws(bt.pitch-s.movementY*.0022,-1.4,1.4))});addEventListener("keydown",s=>bt.keys[s.code]=1);addEventListener("keyup",s=>bt.keys[s.code]=0);function C1(s){let e=We.xr.isPresenting;ne.look.copy(Pi),ne.move.set(0,0,0),ne.eyeUp=e?ws(Dr.y-.85,.3,1.05):.78;let t=!1,n=Et.some(a=>a.A);if(e&&!jo)for(let a of Et){let l=a.src?.gamepad;if(!l){a.trig=0;continue}a.ray.updateMatrixWorld(),a.from.setFromMatrixPosition(a.ray.matrixWorld),a.dir.set(0,0,-1).transformDirection(a.ray.matrixWorld),a.trig=l.buttons[0]?.value||0,a.grab=!!l.buttons[1]?.pressed,a.A=!!l.buttons[4]?.pressed;let c=!!l.buttons[5]?.pressed;c&&!a.B&&a.i===1&&te.state==="run"&&te.dist>5&&xh(),c&&!a.B&&a.i===0&&te.state==="run"&&(te.first=(te.region+1)%yn.length,xh(),te.ending=.1),a.B=c,a.x=l.axes[2]||0,a.y=l.axes[3]||0}else for(let a of Et){let l=a.i?1:-1,c=new yt(-Pi.z,0,Pi.x).normalize();a.from.copy(ne.C).addScaledVector(c,l*.25).add(new yt(0,.35,0)).addScaledVector(Pi,.3);let u=ne.C.clone().add(new yt(0,.75,0)).addScaledVector(Pi,40);a.dir.copy(u).sub(a.from).normalize(),a.trig=bt.b[a.i],a.grab=!!bt.keys.ControlLeft,a.A=a.i===1&&!!bt.keys.Space,a.x=a.y=0,a.i===0&&(a.x=(bt.keys.KeyD||0)-(bt.keys.KeyA||0),a.y=(bt.keys.KeyS||0)-(bt.keys.KeyW||0))}(jo||!Zi)&&P1(s);let i=Et[0],r=new yt(Pi.x,0,Pi.z).normalize();Math.hypot(i.x,i.y)>.18&&ne.move.addScaledVector(r,-i.y).addScaledVector(new yt(-r.z,0,r.x),i.x),ne.move.length()>1&&ne.move.normalize();let o=Et[1];Math.abs(o.x)>.7&&!o.turned?(o.turned=!0,A1(-Math.sign(o.x)*Math.PI/6)):Math.abs(o.x)<.3&&(o.turned=!1);for(let a of Et){t||=a.A,ne.reel[a.i]=!a.grab;let l=a.was?a.trig>.35:a.trig>.6;l&&!a.was&&(a.tried=.35),l&&a.tried>0&&!ne.hooks[a.i].on&&(a.tried-=s,a.target=ne.aim(a.from,a.dir),a.target?(ne.fire(a.i,a.from,a.dir),a.tried=0):a.tried<=0&&(ne.pulse(a.i,.15),jt.miss())),!l&&a.was&&(a.tried=0,ne.letGo(a.i)),a.was=l}t&&!n&&ne.grounded&&(ne.V.y=Fe.jump,ne.grounded=!1,jt.fling()),ne.boost=t&&!ne.grounded,te.boosting=t&&ne.gas>0&&!ne.grounded}function P1(s){let e=ne.C,t=ne.V,n=Dt.path(e.x+30),i=n.sub(e).normalize();if(!We.xr.isPresenting){let d=Math.atan2(-i.x,-i.z)+Math.PI/2,m=Math.asin(ws(i.y*.5+.06,-1,1));bt.yaw+=(d-bt.yaw)*Math.min(1,s*1.5),bt.pitch+=(m-bt.pitch)*Math.min(1,s*1.5)}for(let d of Et)d.trig=0,d.A=!1;Et[0].y=ne.grounded?-1:0,Nt.next-=s;let r=ne.hooks.findIndex(d=>d.on),o=Dt.path(e.x).y-8;if(Nt.at||=e.clone(),Nt.at.distanceTo(e)>4?(Nt.at.copy(e),Nt.stuck=0):Nt.stuck=(Nt.stuck||0)+s,Nt.stuck>3){Nt.stuck=0,Nt.at.copy(e),ne.release(0),ne.release(1),Nt.hops=Nt.last&&Nt.last.distanceTo(e)<15?Nt.hops+1:0,Nt.last=e.clone(),t.set(-i.x*7,Fe.jump+7,Math.sign(Dt.path(e.x).z-e.z||1)*(Nt.hops%2?-1:1)*(6+5*Math.min(Nt.hops,4))),ne.grounded=!1,Nt.next=.9;return}if(r>=0){Et[r].trig=1;return}if(e.y<o&&t.y<-6&&(Et[1].A=!0),Nt.next>0||(Nt.next=.06,!ne.grounded&&t.y>1.5&&e.y>o&&Math.abs(e.z-Dt.path(e.x).z)<20))return;let a=-1e9,l=null,c=new yt(i.x,0,i.z).normalize(),u=new yt(-c.z,0,c.x),h=new yt,f=ne.caveAround(e);if(f){let d=Ho(f.line,e);if(d.long-d.at>8)for(let m of[.55,.35,.8,.15,1.2])for(let x of[22,14,30]){let p=dl(f.line,Math.min(d.at+x,d.long)).sub(e).normalize();p.y+=m,p.normalize();let g=ni.ray(e,p,Fe.range);if(!g||g.point.distanceTo(e)<5)continue;let y=-Math.abs(g.dist-20)/20-Math.abs(m-.5)+(g.point.clone().sub(e).dot(c)>4?1:-2);y>a&&(a=y,l=p.clone())}}if(!l){for(let d of ni.rocks)if(!(d.centre.distanceTo(e)-d.radius>50||d.centre.x+d.radius*.5<e.x+8||d===Dt.home||d.scenery))for(let[x,p]of[[0,0],[0,.5],[.5,.2],[-.5,.2],[0,-.4],[0,.9]]){h.copy(d.centre).addScaledVector(u,x*d.radius*.6).addScaledVector(c,-d.radius*.2),h.y+=p*d.radius*.6;let g=h.sub(e).normalize();if(g.dot(c)<.25)continue;let y=ni.ray(e,g,Fe.range);if(!y||y.dist<5)continue;let S=y.point.x-e.x,_=y.point.y-e.y,w=Dt.path(y.point.x).y+10,b=-Math.abs(S-30)/20-Math.abs(y.point.y-w)/14-Math.abs(y.point.z-Dt.path(y.point.x).z)/20;_<1&&(b-=2.5),S<9&&(b-=3),d.line&&(b+=1.2),b>a&&(a=b,l=g.clone())}}if(l){Nt.hand^=1;let d=Et[Nt.hand];d.from.copy(e),d.dir.copy(l),d.was=!1,d.trig=1,Nt.next=.2}else!ne.grounded&&t.y<-5&&(Et[1].A=!0)}function xh(){if(te.state==="run"){if(te.state="over",te.last=te.dist,te.dist>te.best&&!jo&&Zi){te.best=te.dist;try{localStorage.setItem("gr_best",Math.round(te.best))}catch{}}te.ending=.7,ne.release(0),ne.release(1)}}Yn.add(Pr);var fh=new yt,hx=new Fa,xl=0,ap=0,dh=0,vl=0,vh=new Fi,fx=new Me,dx=new dn,I1=new Me,L1=new dt,N1=new yt,qs=new yt,yl=new yt;function gx(s){pn.value+=s,We.xr.isPresenting||kt.rotation.set(bt.pitch,bt.yaw,0,"YXZ"),kt.updateMatrix(),E1(),ni.gather(ne.C,62),C1(s),xl+=s;let e=0;for(;xl>=1/120&&e++<7;)xl-=1/120,te.state==="run"?ne.step(1/120):(ne.V.y-=9.8/120,ne.C.addScaledVector(ne.V,1/120));xl>.05&&(xl=0),te.state==="run"&&ne.grounded&&yn[Dt.biome(ne.C.x)%yn.length].rock[3].w>.5&&ne.caveAround(ne.C)&&(ne.V.y=11,ne.V.x+=4,ne.grounded=!1,ne.gas=Math.max(0,ne.gas-8),ne.pulse(2,1),jt.burn());{let t=-ws((ne.load-1)*.009,-.006,.038);if(te.dipV=(te.dipV||0)+((t-(te.dip||0))*90-(te.dipV||0)*13)*s,te.dip=(te.dip||0)+te.dipV*s,te.shake=(te.shake||0)-s,te.shake<=0){te.shake=.045;let n=ws((ne.load-1.15)/4.2,0,1);if(n>.03)for(let i of Et){let r=ne.hooks[i.i].on&&ne.lead===i.i,o=r?.15+.85*n:.35*n*n;o>.04&&i.src?.gamepad?.hapticActuators?.[0]?.pulse?.(o,60)}}}dp(),D1(s),te.dist=Math.max(te.dist,ne.C.x-te.startX),Dt.grow(ne.C.x+330),Dt.trim(ne.C.x);for(let t of Dt.cans)!t.got&&t.pos.distanceTo(ne.C)<2.6&&(t.got=!0,ne.gas=Math.min(100,ne.gas+40),ne.pulse(2,.6),jt.can(),ht.canTaken(t));te.state==="run"&&ne.C.y<Dt.path(ne.C.x).y-62&&xh(),te.state==="over"?(te.ending-=s,te.fade=Math.min(1,te.fade+s*2.2),te.ending<=0&&te.fade>=1&&Lr()):te.fade=Math.max(0,te.fade-s*1.4),Ms.visible&&ne.C.distanceTo(Ms.position)>45&&(Ms.visible=!1)}var lp=new yt,px=new yt,cp=new yt,up=new yt;function D1(s){lp.copy(ne.C),lp.y+=ne.eyeUp,qn.safe=(jo||!Zi)&&!te.hold,qn.update(s,{rig:ne,world:ni,eyes:lp,running:te.state==="run",lose:()=>{te.why="HALFSONG GOT YOU",xh()}});for(let e of Et){if(!e.gear||!ht.blade)continue;e.gear.updateWorldMatrix(!0,!1),px.setFromMatrixPosition(e.gear.matrixWorld),cp.copy(ht.blade).applyMatrix4(e.gear.matrixWorld),ii.worldToLocal(up.copy(cp));let t=e.tip0?up.distanceTo(e.tip0)/Math.max(s,.001):0;(e.tip0||=new yt).copy(up),(t>2.6||!We.xr.isPresenting&&bt.keys.KeyE)&&qn.slash(px,cp)&&jt.snap(1)}}function mx(s){hx.update(s);let e=hx.getDelta(),t=Math.min(.05,e);if(dh++,vl+=e,vl>1&&(te.fps=Math.round(dh/vl),We.xr.isPresenting&&(te.secs=(te.secs||0)+1,te.secs>8&&(te.allT=(te.allT||0)+vl,te.allN=(te.allN||0)+dh)),dh=vl=0,ht&&We.xr.isPresenting&&!window.__xr)){let o=We.xr.getSession()?.frameRate||72;te.fps<o-4?te.fov<1?(te.fov=Math.min(1,te.fov+.25),We.xr.setFoveation(te.fov)):ht.quality=Math.max(.3,ht.quality-.15):te.fps>o-2&&(ht.quality=Math.min(1,ht.quality+.03)),pl.value=30*ht.quality}if(!Dt)return;gx(t);{let o=Dt.borders,a=ne.C.x,l=yn.length,c=x=>yn[(Dt.first+x)%l],u=0;for(;u<o.length&&o[u]<a-130;)u++;I0(c(u),c(u+1),o[u]??1e6);let h=0;for(;h<o.length&&o[h]+42<a;)h++;let f=o[h]===void 0?0:ws((a-o[h]+42)/84,0,1);f=f*f*(3-2*f);let d=L0(c(h),c(h+1),f),m=f>.5?h+1:h;te.region=(Dt.first+m)%l,ht.air(te.region,Math.abs(2*f-1)),jt.place(Kt.uHeat.value,Kt.uSea.value.y),mh.intensity=d.light,hp.intensity=d.amb,mh.color.setRGB(...Kt.uLit.value.toArray().map(x=>Math.min(1.2,x))),hp.groundColor.copy(_1).lerp(S1,Kt.uSea.value.y)}let n=ne.V.length(),i=fp.material.uniforms,r=We.xr.isPresenting?ws((n-18)/34,0,.7):0;i.amount.value+=(r-i.amount.value)*Math.min(1,t*5),i.fade.value=te.fade,fp.visible=i.amount.value>.03||te.fade>.005;for(let o of Et)U1(o,t);if(jt.air(n,te.boosting,ne.load),ap-=t,ap<=0&&(ap=.2,Pr.redraw({gas:ne.gas,dist:te.dist,speed:n,best:te.best,fps:te.fps,region:yn[te.region||0].name}),We.xr.isPresenting||(Ir("hud").textContent=Zi||jo?`${Zo(te.dist)} m   ${Math.round(n*3.6)} km/h   gas ${Math.round(ne.gas)}%`:"")),We.xr.isPresenting)for(let o of Et)o.gear&&o.xr&&o.gear.parent!==o.xr&&(o.xr.add(o.gear),o.gear.position.set(0,0,0),o.gear.rotation.set(0,0,0));else for(let o of Et){if(!o.gear)continue;o.gear.parent!==kt&&kt.add(o.gear);let a=o.i?1:-1;o.gear.position.set(a*.34,-.34,-.45),o.gear.rotation.set(.75,a*.22,0)}{let o=Et[0];o.gear.updateWorldMatrix(!0,!1),fh.setFromMatrixPosition(o.gear.matrixWorld),Pr.position.copy(fh),fh.sub(qs).normalize(),Pr.position.addScaledVector(fh,-.07),Pr.position.y-=.1,Pr.lookAt(qs),Pr.visible=We.xr.isPresenting}ht.arms(Et,Jo,qs,t,We.xr.isPresenting),F1(),jt.ear(qs,Jo),qn.show(vh,Jo),te.state==="run"&&ht.brush(ne,t,o=>{jt.snap(o),ne.pulse(2,.25+o*.5)}),ht.frame(t,vh,qs,ne,Pi),te.all=te.tris+(ht.tris||0),We.render(Yn,kt)}function U1(s,e){let t=ne.hooks[s.i],n=!t.on&&te.state==="run"&&(Zi||jo);if(s.aimT=(s.aimT||0)-e,n&&s.aimT<=0&&(s.aimT=.04,s.target=ne.aim(s.from,s.dir)),s.dot.visible=n&&!!s.target&&Zi,s.dot.visible){let i=s.target.point.distanceTo(qs);s.dot.position.copy(s.target.point).addScaledVector(s.target.normal,.05),s.dot.quaternion.copy(Jo),s.dot.scale.setScalar(i*.014+.03)}if(t.on){s.tip=Math.min(1,s.tip+e*150/Math.max(5,t.anchor.distanceTo(ne.C)));let i=new yt(Pi.x,0,Pi.z).normalize();yl.copy(ne.C).addScaledVector(new yt(-i.z,0,i.x),s.i?.2:-.2),yl.y+=.08;let r=s.rope.material.uniforms;r.a.value.copy(yl),r.b.value.copy(yl).lerp(t.anchor,s.tip);let o=Math.max(0,t.len-t.anchor.distanceTo(ne.C));r.sag.value=s.tip<1?.3:Math.min(5,.12+Math.sqrt(o)*.8)*(ne.lead===s.i?.35:1),r.hum.value=s.tip<1?.02:Math.min(.006,ne.tension[s.i]*.004),s.rope.visible=!0,s.claw.visible=!0,s.claw.position.copy(r.b.value),s.claw.quaternion.setFromUnitVectors(new yt(0,1,0),t.anchor.clone().sub(yl).normalize())}else if(s.rope.visible)if(s.tip-=e*5,s.tip<=0)s.rope.visible=s.claw.visible=!1;else{let i=s.rope.material.uniforms;i.a.value.copy(ne.C),i.b.value.lerp(ne.C,Math.min(1,e*14)),i.sag.value=1.2,s.claw.position.copy(i.b.value)}}function F1(){let s=We.xr.isPresenting?We.xr.getCamera():kt;kt.updateMatrixWorld(!0),qs.setFromMatrixPosition(kt.matrixWorld);let e=We.xr.isPresenting&&s.projectionMatrix.elements[0]?s.projectionMatrix:kt.projectionMatrix;fx.copy(kt.matrixWorld).invert().premultiply(e),vh.setFromProjectionMatrix(fx),te.tris=0;for(let[t,n]of Object.entries(Nr)){let i=Xs[t];for(let r of Object.values(n.slots))r.n=0;for(let r of n.list){let o=r.scale;dx.set(r.centre,i.radius*o*1.05+1.5),r.d=r.centre.distanceTo(qs),r.v=vh.intersectsSphere(dx)&&r.d<(r.giant?620:420),r.bio===void 0&&(r.bio=ht.biomeAt(r.centre.x))}n.list.sort((r,o)=>r.d-o.d);for(let r of n.list){if(!r.v)continue;let o=r.d-i.radius*r.scale<(r.giant?70:n.cave?60:r.scenery?14:26)*(.5+.5*ht.quality),a=y1(n,r.bio,!o);a.n>=a.max||a.m.setMatrixAt(a.n++,I1.compose(r.pos,L1,N1.setScalar(r.scale)))}for(let r of Object.values(n.slots))r.m.count=r.n,r.m.visible=r.n>0,r.n&&(r.m.instanceMatrix.needsUpdate=!0),te.tris+=r.n*r.tris}}var _l=s=>Ir("say").textContent=s;function B1(s){if(!te.allT||te.allT<15)return;let e=te.allN/te.allT,t=Ki;e>s-2&&ht.quality>.9&&te.fov<.6?Ki=Math.min(1.3,Ki+.1):e<s-6&&(Ki=Math.max(.7,Ki-.12));try{localStorage.setItem("gr_sharp",Ki.toFixed(2))}catch{}setTimeout(()=>{try{We.xr.setFramebufferScaleFactor(+(bs.get("res")||Ki))}catch{}},400),_l(`Last run: ${Math.round(e)} pictures a second at ${Math.round(t*100)}% sharpness. Next run: ${Math.round(Ki*100)}%.`)}var xx=["roar","strike","snap","breathout","breathin","stomp","land","rubble","wingbeat","song"].map(s=>"hs_"+s);async function O1(){try{jt.start().then(()=>jt.ready(xx));let s=await navigator.xr.requestSession("immersive-vr",{requiredFeatures:["local-floor"],optionalFeatures:["bounded-floor"]});bt.yaw=bt.pitch=0,Zi=!0,await We.xr.setSession(s),te.fov=.35,We.xr.setFoveation(te.fov),te.secs=te.allT=te.allN=0;try{let e=s.supportedFrameRates;e&&s.updateTargetFrameRate&&await s.updateTargetFrameRate([...e].includes(72)?72:e[0])}catch{}document.body.classList.add("in"),gh=!1,$o=0,Lr(),s.addEventListener("end",()=>{B1(s.frameRate||72),Zi=!1,gh=!1,kt.position.set(0,1.6,0),document.body.classList.remove("in"),Lr()})}catch(s){_l("The headset said no: "+s.message)}}(async()=>{let s=navigator.xr&&await navigator.xr.isSessionSupported("immersive-vr").catch(()=>!1);try{await v1()}catch(i){throw _l("Something did not load: "+i.message),i}Et.forEach(i=>{i.gear=ht.gear(i.i),i.xr&&i.xr.add(i.gear)}),Lr(),We.setAnimationLoop(mx),Ir("load").remove(),nx(We);try{qn.on=bs.get("dragon")!=="0"&&localStorage.getItem("gr_dragon")!=="0"}catch{}let e=Ir("dragon"),t=()=>{e.textContent=`Halfsong hunts you: ${qn.on?"yes":"no"}`,e.setAttribute("aria-pressed",qn.on)};t(),e.hidden=!1,e.onclick=()=>{qn.on=!qn.on;try{localStorage.setItem("gr_dragon",qn.on?"1":"0")}catch{}t(),qn.reset()},qn.load(We,Yo,qo,ph).catch(i=>console.warn("Halfsong did not load: "+i.message));let n=Ir("go");n.hidden=!1,s?(n.textContent="Enter VR",n.onclick=O1,_l("Put both controllers in your hands first.")):(n.textContent="Play with a mouse",n.onclick=()=>{Zi=!0,jt.start().then(()=>jt.ready(xx)),bt.yaw=bt.pitch=0,document.body.classList.add("in"),$o=0,Lr()},_l("To play in VR, open this same page in the Browser app on your Quest.")),document.querySelectorAll("#pick button").forEach((i,r)=>{i.textContent=yn[r].name.replace("The ","");let o=()=>document.querySelectorAll("#pick button").forEach((a,l)=>a.setAttribute("aria-pressed",l===te.first));o(),i.onclick=()=>{te.first=r,o(),$o=0,Lr()}}),Ir("pick").hidden=!1,window.GR={S:te,beast:qn,pix:vs,stone:Wo,close:pl,drawn:Nr,get rig(){return ne},get level(){return Dt},get world(){return ni},renderer:We,hands:Et,newRun:Lr,scene:Yn,mouse:bt,camera:kt,dolly:ii,decor:ht,ready:!0,draw:()=>mx(performance.now()),sim(i,r){let o={runs:[],gas:[],worst:0,slow:0},a=0,l=0,c=0,u=0,h=0,f=0,d=i*72;for(let m=0;m<d;m++){let x=performance.now();kt.rotation.set(bt.pitch,bt.yaw,0,"YXZ"),gx(1/72);let p=performance.now()-x;f+=p,o.worst=Math.max(o.worst,p),p>4&&o.slow++,h=Math.max(h,ne.V.length());let g=ne.hooks.some(y=>y.on);g&&!u&&c++,u=g,te.state==="over"&&a>=0&&(o.runs.push(Math.round(te.dist)+"m@"+Math.round(m/72)+"s "+[ne.C.x,ne.C.y,ne.C.z].map(Math.round)),a=-1),te.state==="run"&&(a=te.dist),m%720===0&&o.gas.push(Math.round(ne.gas))}return o.now=Math.round(te.dist),o.hooks=c,o.top=Math.round(h),o.mean=+(f/d).toFixed(2),o.worst=Math.round(o.worst),o}}})();
/*! Bundled license information:

three/build/three.core.js:
three/build/three.module.js:
  (**
   * @license
   * Copyright 2010-2026 Three.js Authors
   * SPDX-License-Identifier: MIT
   *)
*/
