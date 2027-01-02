var vm=0,of=1,_m=2;var Ba=1,Sm=2,vo=3,Yn=0,_n=1,pe=2,_r=0,ks=1,Vs=2,af=3,lf=4,Rc=5;var _s=100,Mm=101,bm=102,wm=103,Tm=104,Em=200,Cc=201,Am=202,Rm=203,cf=204,Oa=205,Cm=206,Pm=207,Im=208,Lm=209,Nm=210,Dm=211,Um=212,Fm=213,Bm=214,nc=0,ic=1,sc=2,to=3,rc=4,oc=5,ac=6,lc=7,uf=0,Om=1,zm=2,Yi=0,hf=1,ff=2,df=3,pf=4,mf=5,gf=6,xf=7,Yh="attached",km="detached",yf=300,Ss=301,Hs=302,za=303,ka=304,vn=1e3,vi=1001,eo=1002,Ve=1003,_o=1004;var Va=1005;var cn=1006,Pc=1007;var ni=1008;var Fn=1009,vf=1010,_f=1011,So=1012,Ic=1013,Li=1014,An=1015,Ni=1016,Lc=1017,Nc=1018,Sr=1020,Sf=35902,Mf=35899,bf=1021,wf=1022,ii=1023,Hi=1026,Ki=1027,Dc=1028,Uc=1029,Gs=1030,Fc=1031;var Bc=1033,Ha=33776,Ga=33777,Wa=33778,Xa=33779,Oc=35840,zc=35841,kc=35842,Vc=35843,Hc=36196,Gc=37492,Wc=37496,Xc=37488,qc=37489,qa=37490,Yc=37491,Mo=37808,Kc=37809,Zc=37810,Jc=37811,bo=37812,$c=37813,jc=37814,wo=37815,Qc=37816,tu=37817,eu=37818,nu=37819,iu=37820,su=37821,ru=36492,ou=36494,au=36495,lu=36283,cu=36284,Ya=36285,uu=36286;var lr=2300,cr=2301,tc=2302,Kh=2303,Zh=2400,Jh=2401,$h=2402,Vm=2500;var Tf=0,Ka=1,To=2,Hm=3200;var hu=0,Gm=1,Kn="",gn="srgb",Gn="srgb-linear",da="linear",Ae="srgb";var ec=7680;var Wm=519,Xm=512,qm=513,Ym=514,Ef=515,Km=516,Zm=517,Af=518,Rf=519,Cf=35044;var Pf="300 es",_i=2e3,no=2001;function Cx(s){for(let t=s.length-1;t>=0;--t)if(s[t]>=65535)return!0;return!1}var Px={Int8Array,Uint8Array,Uint8ClampedArray,Int16Array,Uint16Array,Int32Array,Uint32Array,Float32Array,Float64Array};typeof Float16Array<"u"&&(Px.Float16Array=Float16Array);function Ix(s){return ArrayBuffer.isView(s)&&!(s instanceof DataView)}function io(s){return document.createElementNS("http://www.w3.org/1999/xhtml",s)}function Jm(){let s=io("canvas");return s.style.display="block",s}var Cp={},so=null;function pa(...s){let t="THREE."+s.shift();so?so("log",t,...s):console.log(t,...s)}function $m(s){let t=s[0];if(typeof t=="string"&&t.startsWith("TSL:")){let e=s[1];e&&e.isStackTrace?s[0]+=" "+e.getLocation():s[1]='Stack trace not available. Enable "THREE.Node.captureStackTrace" to capture stack traces.'}return s}function Ft(...s){s=$m(s);let t="THREE."+s.shift();if(so)so("warn",t,...s);else{let e=s[0];e&&e.isStackTrace?console.warn(e.getError(t)):console.warn(t,...s)}}function Gt(...s){s=$m(s);let t="THREE."+s.shift();if(so)so("error",t,...s);else{let e=s[0];e&&e.isStackTrace?console.error(e.getError(t)):console.error(t,...s)}}function Si(...s){let t=s.join(" ");t in Cp||(Cp[t]=!0,Ft(...s))}function jm(s,t,e){return new Promise(function(n,i){function r(){switch(s.clientWaitSync(t,s.SYNC_FLUSH_COMMANDS_BIT,0)){case s.WAIT_FAILED:i();break;case s.TIMEOUT_EXPIRED:setTimeout(r,e);break;default:n()}}setTimeout(r,e)})}var Qm={[nc]:nc,[sc]:ac,[rc]:rc,[to]:oc,[ic]:ic,[ac]:sc,[lc]:lc,[oc]:to},Gi=class{addEventListener(t,e){this._listeners===void 0&&(this._listeners={});let n=this._listeners;n[t]===void 0&&(n[t]=[]),n[t].indexOf(e)===-1&&n[t].push(e)}hasEventListener(t,e){let n=this._listeners;return n===void 0?!1:n[t]!==void 0&&n[t].indexOf(e)!==-1}removeEventListener(t,e){let n=this._listeners;if(n===void 0)return;let i=n[t];if(i!==void 0){let r=i.indexOf(e);r!==-1&&i.splice(r,1)}}dispatchEvent(t){let e=this._listeners;if(e===void 0)return;let n=e[t.type];if(n!==void 0){t.target=this;let i=n.slice(0);for(let r=0,o=i.length;r<o;r++)i[r].call(this,t);t.target=null}}},Nn=["00","01","02","03","04","05","06","07","08","09","0a","0b","0c","0d","0e","0f","10","11","12","13","14","15","16","17","18","19","1a","1b","1c","1d","1e","1f","20","21","22","23","24","25","26","27","28","29","2a","2b","2c","2d","2e","2f","30","31","32","33","34","35","36","37","38","39","3a","3b","3c","3d","3e","3f","40","41","42","43","44","45","46","47","48","49","4a","4b","4c","4d","4e","4f","50","51","52","53","54","55","56","57","58","59","5a","5b","5c","5d","5e","5f","60","61","62","63","64","65","66","67","68","69","6a","6b","6c","6d","6e","6f","70","71","72","73","74","75","76","77","78","79","7a","7b","7c","7d","7e","7f","80","81","82","83","84","85","86","87","88","89","8a","8b","8c","8d","8e","8f","90","91","92","93","94","95","96","97","98","99","9a","9b","9c","9d","9e","9f","a0","a1","a2","a3","a4","a5","a6","a7","a8","a9","aa","ab","ac","ad","ae","af","b0","b1","b2","b3","b4","b5","b6","b7","b8","b9","ba","bb","bc","bd","be","bf","c0","c1","c2","c3","c4","c5","c6","c7","c8","c9","ca","cb","cc","cd","ce","cf","d0","d1","d2","d3","d4","d5","d6","d7","d8","d9","da","db","dc","dd","de","df","e0","e1","e2","e3","e4","e5","e6","e7","e8","e9","ea","eb","ec","ed","ee","ef","f0","f1","f2","f3","f4","f5","f6","f7","f8","f9","fa","fb","fc","fd","fe","ff"],Pp=1234567,ha=Math.PI/180,ur=180/Math.PI;function Zi(){let s=Math.random()*4294967295|0,t=Math.random()*4294967295|0,e=Math.random()*4294967295|0,n=Math.random()*4294967295|0;return(Nn[s&255]+Nn[s>>8&255]+Nn[s>>16&255]+Nn[s>>24&255]+"-"+Nn[t&255]+Nn[t>>8&255]+"-"+Nn[t>>16&15|64]+Nn[t>>24&255]+"-"+Nn[e&63|128]+Nn[e>>8&255]+"-"+Nn[e>>16&255]+Nn[e>>24&255]+Nn[n&255]+Nn[n>>8&255]+Nn[n>>16&255]+Nn[n>>24&255]).toLowerCase()}function $t(s,t,e){return Math.max(t,Math.min(e,s))}function If(s,t){return(s%t+t)%t}function Lx(s,t,e,n,i){return n+(s-t)*(i-n)/(e-t)}function Nx(s,t,e){return s!==t?(e-s)/(t-s):0}function fa(s,t,e){return(1-e)*s+e*t}function Dx(s,t,e,n){return fa(s,t,1-Math.exp(-e*n))}function Ux(s,t=1){return t-Math.abs(If(s,t*2)-t)}function Fx(s,t,e){return s<=t?0:s>=e?1:(s=(s-t)/(e-t),s*s*(3-2*s))}function Bx(s,t,e){return s<=t?0:s>=e?1:(s=(s-t)/(e-t),s*s*s*(s*(s*6-15)+10))}function Ox(s,t){return s+Math.floor(Math.random()*(t-s+1))}function zx(s,t){return s+Math.random()*(t-s)}function kx(s){return s*(.5-Math.random())}function Vx(s){s!==void 0&&(Pp=s);let t=Pp+=1831565813;return t=Math.imul(t^t>>>15,t|1),t^=t+Math.imul(t^t>>>7,t|61),((t^t>>>14)>>>0)/4294967296}function Hx(s){return s*ha}function Gx(s){return s*ur}function Wx(s){return s>0&&Number.isInteger(s)&&2**Math.round(Math.log2(s))===s}function Xx(s){return Math.pow(2,Math.ceil(Math.log2(s)))}function Za(s){return Math.pow(2,Math.floor(Math.log2(s)))}function qx(s,t,e,n,i){let r=Math.cos,o=Math.sin,a=r(e/2),l=o(e/2),c=r((t+n)/2),u=o((t+n)/2),f=r((t-n)/2),h=o((t-n)/2),d=r((n-t)/2),g=o((n-t)/2);switch(i){case"XYX":s.set(a*u,l*f,l*h,a*c);break;case"YZY":s.set(l*h,a*u,l*f,a*c);break;case"ZXZ":s.set(l*f,l*h,a*u,a*c);break;case"XZX":s.set(a*u,l*g,l*d,a*c);break;case"YXY":s.set(l*d,a*u,l*g,a*c);break;case"ZYZ":s.set(l*g,l*d,a*u,a*c);break;default:Ft("MathUtils: .setQuaternionFromProperEuler() encountered an unknown order: "+i)}}function fu(s){switch(s.constructor){case Uint32Array:return 4294967295;case Uint16Array:return 65535;case Uint8Array:case Uint8ClampedArray:return 255;case Int32Array:return 2147483647;case Int16Array:return 32767;case Int8Array:return 127;default:return}}function Lf(s,t){if(t.constructor===Float32Array||typeof Float16Array<"u"&&t.constructor===Float16Array)return s;let e=fu(t);if(e===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.max(s/e,-1)}function Nf(s,t){if(t.constructor===Float32Array||typeof Float16Array<"u"&&t.constructor===Float16Array)return s;let e=fu(t);if(e===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.round(s*e)}var Ms={DEG2RAD:ha,RAD2DEG:ur,generateUUID:Zi,clamp:$t,euclideanModulo:If,mapLinear:Lx,inverseLerp:Nx,lerp:fa,damp:Dx,pingpong:Ux,smoothstep:Fx,smootherstep:Bx,randInt:Ox,randFloat:zx,randFloatSpread:kx,seededRandom:Vx,degToRad:Hx,radToDeg:Gx,isPowerOfTwo:Wx,ceilPowerOfTwo:Xx,floorPowerOfTwo:Za,setQuaternionFromProperEuler:qx,normalize:Nf,denormalize:Lf},Dt=class{static{this.prototype.isVector2=!0}constructor(t=0,e=0){this.x=t,this.y=e}get width(){return this.x}set width(t){this.x=t}get height(){return this.y}set height(t){this.y=t}set(t,e){return this.x=t,this.y=e,this}setScalar(t){return this.x=t,this.y=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;default:throw new Error("THREE.Vector2: index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;default:throw new Error("THREE.Vector2: index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y)}copy(t){return this.x=t.x,this.y=t.y,this}add(t){return this.x+=t.x,this.y+=t.y,this}addScalar(t){return this.x+=t,this.y+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this}subScalar(t){return this.x-=t,this.y-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this}multiply(t){return this.x*=t.x,this.y*=t.y,this}multiplyScalar(t){return this.x*=t,this.y*=t,this}divide(t){return this.x/=t.x,this.y/=t.y,this}divideScalar(t){return this.multiplyScalar(1/t)}applyMatrix3(t){let e=this.x,n=this.y,i=t.elements;return this.x=i[0]*e+i[3]*n+i[6],this.y=i[1]*e+i[4]*n+i[7],this}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this}clamp(t,e){return this.x=$t(this.x,t.x,e.x),this.y=$t(this.y,t.y,e.y),this}clampScalar(t,e){return this.x=$t(this.x,t,e),this.y=$t(this.y,t,e),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar($t(n,t,e))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this}negate(){return this.x=-this.x,this.y=-this.y,this}dot(t){return this.x*t.x+this.y*t.y}cross(t){return this.x*t.y-this.y*t.x}lengthSq(){return this.x*this.x+this.y*this.y}length(){return Math.sqrt(this.x*this.x+this.y*this.y)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)}normalize(){return this.divideScalar(this.length()||1)}angle(){return Math.atan2(-this.y,-this.x)+Math.PI}angleTo(t){let e=Math.sqrt(this.lengthSq()*t.lengthSq());if(e===0)return Math.PI/2;let n=this.dot(t)/e;return Math.acos($t(n,-1,1))}distanceTo(t){return Math.sqrt(this.distanceToSquared(t))}distanceToSquared(t){let e=this.x-t.x,n=this.y-t.y;return e*e+n*n}manhattanDistanceTo(t){return Math.abs(this.x-t.x)+Math.abs(this.y-t.y)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this}equals(t){return t.x===this.x&&t.y===this.y}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this}rotateAround(t,e){let n=Math.cos(e),i=Math.sin(e),r=this.x-t.x,o=this.y-t.y;return this.x=r*n-o*i+t.x,this.y=r*i+o*n+t.y,this}random(){return this.x=Math.random(),this.y=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y}},Re=class{constructor(t=0,e=0,n=0,i=1){this.isQuaternion=!0,this._x=t,this._y=e,this._z=n,this._w=i}static slerpFlat(t,e,n,i,r,o,a){let l=n[i+0],c=n[i+1],u=n[i+2],f=n[i+3],h=r[o+0],d=r[o+1],g=r[o+2],x=r[o+3];if(f!==x||l!==h||c!==d||u!==g){let p=l*h+c*d+u*g+f*x;p<0&&(h=-h,d=-d,g=-g,x=-x,p=-p);let m=1-a;if(p<.9995){let v=Math.acos(p),S=Math.sin(v);m=Math.sin(m*v)/S,a=Math.sin(a*v)/S,l=l*m+h*a,c=c*m+d*a,u=u*m+g*a,f=f*m+x*a}else{l=l*m+h*a,c=c*m+d*a,u=u*m+g*a,f=f*m+x*a;let v=1/Math.sqrt(l*l+c*c+u*u+f*f);l*=v,c*=v,u*=v,f*=v}}t[e]=l,t[e+1]=c,t[e+2]=u,t[e+3]=f}static multiplyQuaternionsFlat(t,e,n,i,r,o){let a=n[i],l=n[i+1],c=n[i+2],u=n[i+3],f=r[o],h=r[o+1],d=r[o+2],g=r[o+3];return t[e]=a*g+u*f+l*d-c*h,t[e+1]=l*g+u*h+c*f-a*d,t[e+2]=c*g+u*d+a*h-l*f,t[e+3]=u*g-a*f-l*h-c*d,t}get x(){return this._x}set x(t){this._x=t,this._onChangeCallback()}get y(){return this._y}set y(t){this._y=t,this._onChangeCallback()}get z(){return this._z}set z(t){this._z=t,this._onChangeCallback()}get w(){return this._w}set w(t){this._w=t,this._onChangeCallback()}set(t,e,n,i){return this._x=t,this._y=e,this._z=n,this._w=i,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._w)}copy(t){return this._x=t.x,this._y=t.y,this._z=t.z,this._w=t.w,this._onChangeCallback(),this}setFromEuler(t,e=!0){let n=t._x,i=t._y,r=t._z,o=t._order,a=Math.cos,l=Math.sin,c=a(n/2),u=a(i/2),f=a(r/2),h=l(n/2),d=l(i/2),g=l(r/2);switch(o){case"XYZ":this._x=h*u*f+c*d*g,this._y=c*d*f-h*u*g,this._z=c*u*g+h*d*f,this._w=c*u*f-h*d*g;break;case"YXZ":this._x=h*u*f+c*d*g,this._y=c*d*f-h*u*g,this._z=c*u*g-h*d*f,this._w=c*u*f+h*d*g;break;case"ZXY":this._x=h*u*f-c*d*g,this._y=c*d*f+h*u*g,this._z=c*u*g+h*d*f,this._w=c*u*f-h*d*g;break;case"ZYX":this._x=h*u*f-c*d*g,this._y=c*d*f+h*u*g,this._z=c*u*g-h*d*f,this._w=c*u*f+h*d*g;break;case"YZX":this._x=h*u*f+c*d*g,this._y=c*d*f+h*u*g,this._z=c*u*g-h*d*f,this._w=c*u*f-h*d*g;break;case"XZY":this._x=h*u*f-c*d*g,this._y=c*d*f-h*u*g,this._z=c*u*g+h*d*f,this._w=c*u*f+h*d*g;break;default:Ft("Quaternion: .setFromEuler() encountered an unknown order: "+o)}return e===!0&&this._onChangeCallback(),this}setFromAxisAngle(t,e){let n=e/2,i=Math.sin(n);return this._x=t.x*i,this._y=t.y*i,this._z=t.z*i,this._w=Math.cos(n),this._onChangeCallback(),this}setFromRotationMatrix(t){let e=t.elements,n=e[0],i=e[4],r=e[8],o=e[1],a=e[5],l=e[9],c=e[2],u=e[6],f=e[10],h=n+a+f;if(h>0){let d=.5/Math.sqrt(h+1);this._w=.25/d,this._x=(u-l)*d,this._y=(r-c)*d,this._z=(o-i)*d}else if(n>a&&n>f){let d=2*Math.sqrt(1+n-a-f);this._w=(u-l)/d,this._x=.25*d,this._y=(i+o)/d,this._z=(r+c)/d}else if(a>f){let d=2*Math.sqrt(1+a-n-f);this._w=(r-c)/d,this._x=(i+o)/d,this._y=.25*d,this._z=(l+u)/d}else{let d=2*Math.sqrt(1+f-n-a);this._w=(o-i)/d,this._x=(r+c)/d,this._y=(l+u)/d,this._z=.25*d}return this._onChangeCallback(),this}setFromUnitVectors(t,e){let n=t.dot(e)+1;return n<1e-8?(n=0,Math.abs(t.x)>Math.abs(t.z)?(this._x=-t.y,this._y=t.x,this._z=0,this._w=n):(this._x=0,this._y=-t.z,this._z=t.y,this._w=n)):(this._x=t.y*e.z-t.z*e.y,this._y=t.z*e.x-t.x*e.z,this._z=t.x*e.y-t.y*e.x,this._w=n),this.normalize()}angleTo(t){return 2*Math.acos(Math.abs($t(this.dot(t),-1,1)))}rotateTowards(t,e){let n=this.angleTo(t);if(n===0)return this;let i=Math.min(1,e/n);return this.slerp(t,i),this}identity(){return this.set(0,0,0,1)}invert(){return this.conjugate()}conjugate(){return this._x*=-1,this._y*=-1,this._z*=-1,this._onChangeCallback(),this}dot(t){return this._x*t._x+this._y*t._y+this._z*t._z+this._w*t._w}lengthSq(){return this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w}length(){return Math.sqrt(this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w)}normalize(){let t=this.length();return t===0?(this._x=0,this._y=0,this._z=0,this._w=1):(t=1/t,this._x=this._x*t,this._y=this._y*t,this._z=this._z*t,this._w=this._w*t),this._onChangeCallback(),this}multiply(t){return this.multiplyQuaternions(this,t)}premultiply(t){return this.multiplyQuaternions(t,this)}multiplyQuaternions(t,e){let n=t._x,i=t._y,r=t._z,o=t._w,a=e._x,l=e._y,c=e._z,u=e._w;return this._x=n*u+o*a+i*c-r*l,this._y=i*u+o*l+r*a-n*c,this._z=r*u+o*c+n*l-i*a,this._w=o*u-n*a-i*l-r*c,this._onChangeCallback(),this}slerp(t,e){let n=t._x,i=t._y,r=t._z,o=t._w,a=this.dot(t);a<0&&(n=-n,i=-i,r=-r,o=-o,a=-a);let l=1-e;if(a<.9995){let c=Math.acos(a),u=Math.sin(c);l=Math.sin(l*c)/u,e=Math.sin(e*c)/u,this._x=this._x*l+n*e,this._y=this._y*l+i*e,this._z=this._z*l+r*e,this._w=this._w*l+o*e,this._onChangeCallback()}else this._x=this._x*l+n*e,this._y=this._y*l+i*e,this._z=this._z*l+r*e,this._w=this._w*l+o*e,this.normalize();return this}slerpQuaternions(t,e,n){return this.copy(t).slerp(e,n)}random(){let t=2*Math.PI*Math.random(),e=2*Math.PI*Math.random(),n=Math.random(),i=Math.sqrt(1-n),r=Math.sqrt(n);return this.set(i*Math.sin(t),i*Math.cos(t),r*Math.sin(e),r*Math.cos(e))}equals(t){return t._x===this._x&&t._y===this._y&&t._z===this._z&&t._w===this._w}fromArray(t,e=0){return this._x=t[e],this._y=t[e+1],this._z=t[e+2],this._w=t[e+3],this._onChangeCallback(),this}toArray(t=[],e=0){return t[e]=this._x,t[e+1]=this._y,t[e+2]=this._z,t[e+3]=this._w,t}fromBufferAttribute(t,e){return this._x=t.getX(e),this._y=t.getY(e),this._z=t.getZ(e),this._w=t.getW(e),this._onChangeCallback(),this}toJSON(){return this.toArray()}_onChange(t){return this._onChangeCallback=t,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._w}},D=class{static{this.prototype.isVector3=!0}constructor(t=0,e=0,n=0){this.x=t,this.y=e,this.z=n}set(t,e,n){return n===void 0&&(n=this.z),this.x=t,this.y=e,this.z=n,this}setScalar(t){return this.x=t,this.y=t,this.z=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setZ(t){return this.z=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;case 2:this.z=e;break;default:throw new Error("THREE.Vector3: index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;case 2:return this.z;default:throw new Error("THREE.Vector3: index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y,this.z)}copy(t){return this.x=t.x,this.y=t.y,this.z=t.z,this}add(t){return this.x+=t.x,this.y+=t.y,this.z+=t.z,this}addScalar(t){return this.x+=t,this.y+=t,this.z+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this.z=t.z+e.z,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this.z+=t.z*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this.z-=t.z,this}subScalar(t){return this.x-=t,this.y-=t,this.z-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this.z=t.z-e.z,this}multiply(t){return this.x*=t.x,this.y*=t.y,this.z*=t.z,this}multiplyScalar(t){return this.x*=t,this.y*=t,this.z*=t,this}multiplyVectors(t,e){return this.x=t.x*e.x,this.y=t.y*e.y,this.z=t.z*e.z,this}applyEuler(t){return this.applyQuaternion(Ip.setFromEuler(t))}applyAxisAngle(t,e){return this.applyQuaternion(Ip.setFromAxisAngle(t,e))}applyMatrix3(t){let e=this.x,n=this.y,i=this.z,r=t.elements;return this.x=r[0]*e+r[3]*n+r[6]*i,this.y=r[1]*e+r[4]*n+r[7]*i,this.z=r[2]*e+r[5]*n+r[8]*i,this}applyNormalMatrix(t){return this.applyMatrix3(t).normalize()}applyMatrix4(t){let e=this.x,n=this.y,i=this.z,r=t.elements,o=1/(r[3]*e+r[7]*n+r[11]*i+r[15]);return this.x=(r[0]*e+r[4]*n+r[8]*i+r[12])*o,this.y=(r[1]*e+r[5]*n+r[9]*i+r[13])*o,this.z=(r[2]*e+r[6]*n+r[10]*i+r[14])*o,this}applyQuaternion(t){let e=this.x,n=this.y,i=this.z,r=t.x,o=t.y,a=t.z,l=t.w,c=2*(o*i-a*n),u=2*(a*e-r*i),f=2*(r*n-o*e);return this.x=e+l*c+o*f-a*u,this.y=n+l*u+a*c-r*f,this.z=i+l*f+r*u-o*c,this}project(t){return this.applyMatrix4(t.matrixWorldInverse).applyMatrix4(t.projectionMatrix)}unproject(t){return this.applyMatrix4(t.projectionMatrixInverse).applyMatrix4(t.matrixWorld)}transformDirection(t){let e=this.x,n=this.y,i=this.z,r=t.elements;return this.x=r[0]*e+r[4]*n+r[8]*i,this.y=r[1]*e+r[5]*n+r[9]*i,this.z=r[2]*e+r[6]*n+r[10]*i,this.normalize()}divide(t){return this.x/=t.x,this.y/=t.y,this.z/=t.z,this}divideScalar(t){return this.multiplyScalar(1/t)}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this.z=Math.min(this.z,t.z),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this.z=Math.max(this.z,t.z),this}clamp(t,e){return this.x=$t(this.x,t.x,e.x),this.y=$t(this.y,t.y,e.y),this.z=$t(this.z,t.z,e.z),this}clampScalar(t,e){return this.x=$t(this.x,t,e),this.y=$t(this.y,t,e),this.z=$t(this.z,t,e),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar($t(n,t,e))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this}dot(t){return this.x*t.x+this.y*t.y+this.z*t.z}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)}normalize(){return this.divideScalar(this.length()||1)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this.z+=(t.z-this.z)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this.z=t.z+(e.z-t.z)*n,this}cross(t){return this.crossVectors(this,t)}crossVectors(t,e){let n=t.x,i=t.y,r=t.z,o=e.x,a=e.y,l=e.z;return this.x=i*l-r*a,this.y=r*o-n*l,this.z=n*a-i*o,this}projectOnVector(t){let e=t.lengthSq();if(e===0)return this.set(0,0,0);let n=t.dot(this)/e;return this.copy(t).multiplyScalar(n)}projectOnPlane(t){return _h.copy(this).projectOnVector(t),this.sub(_h)}reflect(t){return this.sub(_h.copy(t).multiplyScalar(2*this.dot(t)))}angleTo(t){let e=Math.sqrt(this.lengthSq()*t.lengthSq());if(e===0)return Math.PI/2;let n=this.dot(t)/e;return Math.acos($t(n,-1,1))}distanceTo(t){return Math.sqrt(this.distanceToSquared(t))}distanceToSquared(t){let e=this.x-t.x,n=this.y-t.y,i=this.z-t.z;return e*e+n*n+i*i}manhattanDistanceTo(t){return Math.abs(this.x-t.x)+Math.abs(this.y-t.y)+Math.abs(this.z-t.z)}setFromSpherical(t){return this.setFromSphericalCoords(t.radius,t.phi,t.theta)}setFromSphericalCoords(t,e,n){let i=Math.sin(e)*t;return this.x=i*Math.sin(n),this.y=Math.cos(e)*t,this.z=i*Math.cos(n),this}setFromCylindrical(t){return this.setFromCylindricalCoords(t.radius,t.theta,t.y)}setFromCylindricalCoords(t,e,n){return this.x=t*Math.sin(e),this.y=n,this.z=t*Math.cos(e),this}setFromMatrixPosition(t){let e=t.elements;return this.x=e[12],this.y=e[13],this.z=e[14],this}setFromMatrixScale(t){let e=this.setFromMatrixColumn(t,0).length(),n=this.setFromMatrixColumn(t,1).length(),i=this.setFromMatrixColumn(t,2).length();return this.x=e,this.y=n,this.z=i,this}setFromMatrixColumn(t,e){return this.fromArray(t.elements,e*4)}setFromMatrix3Column(t,e){return this.fromArray(t.elements,e*3)}setFromEuler(t){return this.x=t._x,this.y=t._y,this.z=t._z,this}setFromColor(t){return this.x=t.r,this.y=t.g,this.z=t.b,this}equals(t){return t.x===this.x&&t.y===this.y&&t.z===this.z}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this.z=t[e+2],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t[e+2]=this.z,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this.z=t.getZ(e),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this}randomDirection(){let t=Math.random()*Math.PI*2,e=Math.random()*2-1,n=Math.sqrt(1-e*e);return this.x=n*Math.cos(t),this.y=e,this.z=n*Math.sin(t),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z}},_h=new D,Ip=new Re,Yt=class{static{this.prototype.isMatrix3=!0}constructor(t,e,n,i,r,o,a,l,c){this.elements=[1,0,0,0,1,0,0,0,1],t!==void 0&&this.set(t,e,n,i,r,o,a,l,c)}set(t,e,n,i,r,o,a,l,c){let u=this.elements;return u[0]=t,u[1]=i,u[2]=a,u[3]=e,u[4]=r,u[5]=l,u[6]=n,u[7]=o,u[8]=c,this}identity(){return this.set(1,0,0,0,1,0,0,0,1),this}copy(t){let e=this.elements,n=t.elements;return e[0]=n[0],e[1]=n[1],e[2]=n[2],e[3]=n[3],e[4]=n[4],e[5]=n[5],e[6]=n[6],e[7]=n[7],e[8]=n[8],this}extractBasis(t,e,n){return t.setFromMatrix3Column(this,0),e.setFromMatrix3Column(this,1),n.setFromMatrix3Column(this,2),this}setFromMatrix4(t){let e=t.elements;return this.set(e[0],e[4],e[8],e[1],e[5],e[9],e[2],e[6],e[10]),this}multiply(t){return this.multiplyMatrices(this,t)}premultiply(t){return this.multiplyMatrices(t,this)}multiplyMatrices(t,e){let n=t.elements,i=e.elements,r=this.elements,o=n[0],a=n[3],l=n[6],c=n[1],u=n[4],f=n[7],h=n[2],d=n[5],g=n[8],x=i[0],p=i[3],m=i[6],v=i[1],S=i[4],_=i[7],b=i[2],w=i[5],y=i[8];return r[0]=o*x+a*v+l*b,r[3]=o*p+a*S+l*w,r[6]=o*m+a*_+l*y,r[1]=c*x+u*v+f*b,r[4]=c*p+u*S+f*w,r[7]=c*m+u*_+f*y,r[2]=h*x+d*v+g*b,r[5]=h*p+d*S+g*w,r[8]=h*m+d*_+g*y,this}multiplyScalar(t){let e=this.elements;return e[0]*=t,e[3]*=t,e[6]*=t,e[1]*=t,e[4]*=t,e[7]*=t,e[2]*=t,e[5]*=t,e[8]*=t,this}determinant(){let t=this.elements,e=t[0],n=t[1],i=t[2],r=t[3],o=t[4],a=t[5],l=t[6],c=t[7],u=t[8];return e*o*u-e*a*c-n*r*u+n*a*l+i*r*c-i*o*l}invert(){let t=this.elements,e=t[0],n=t[1],i=t[2],r=t[3],o=t[4],a=t[5],l=t[6],c=t[7],u=t[8],f=u*o-a*c,h=a*l-u*r,d=c*r-o*l,g=e*f+n*h+i*d;if(g===0)return this.set(0,0,0,0,0,0,0,0,0);let x=1/g;return t[0]=f*x,t[1]=(i*c-u*n)*x,t[2]=(a*n-i*o)*x,t[3]=h*x,t[4]=(u*e-i*l)*x,t[5]=(i*r-a*e)*x,t[6]=d*x,t[7]=(n*l-c*e)*x,t[8]=(o*e-n*r)*x,this}transpose(){let t,e=this.elements;return t=e[1],e[1]=e[3],e[3]=t,t=e[2],e[2]=e[6],e[6]=t,t=e[5],e[5]=e[7],e[7]=t,this}getNormalMatrix(t){return this.setFromMatrix4(t).invert().transpose()}transposeIntoArray(t){let e=this.elements;return t[0]=e[0],t[1]=e[3],t[2]=e[6],t[3]=e[1],t[4]=e[4],t[5]=e[7],t[6]=e[2],t[7]=e[5],t[8]=e[8],this}setUvTransform(t,e,n,i,r,o,a){let l=Math.cos(r),c=Math.sin(r);return this.set(n*l,n*c,-n*(l*o+c*a)+o+t,-i*c,i*l,-i*(-c*o+l*a)+a+e,0,0,1),this}scale(t,e){return Si("Matrix3: .scale() is deprecated. Use .makeScale() instead."),this.premultiply(Sh.makeScale(t,e)),this}rotate(t){return Si("Matrix3: .rotate() is deprecated. Use .makeRotation() instead."),this.premultiply(Sh.makeRotation(-t)),this}translate(t,e){return Si("Matrix3: .translate() is deprecated. Use .makeTranslation() instead."),this.premultiply(Sh.makeTranslation(t,e)),this}makeTranslation(t,e){return t.isVector2?this.set(1,0,t.x,0,1,t.y,0,0,1):this.set(1,0,t,0,1,e,0,0,1),this}makeRotation(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,-n,0,n,e,0,0,0,1),this}makeScale(t,e){return this.set(t,0,0,0,e,0,0,0,1),this}equals(t){let e=this.elements,n=t.elements;for(let i=0;i<9;i++)if(e[i]!==n[i])return!1;return!0}fromArray(t,e=0){for(let n=0;n<9;n++)this.elements[n]=t[n+e];return this}toArray(t=[],e=0){let n=this.elements;return t[e]=n[0],t[e+1]=n[1],t[e+2]=n[2],t[e+3]=n[3],t[e+4]=n[4],t[e+5]=n[5],t[e+6]=n[6],t[e+7]=n[7],t[e+8]=n[8],t}clone(){return new this.constructor().fromArray(this.elements)}},Sh=new Yt,Lp=new Yt().set(.4123908,.3575843,.1804808,.212639,.7151687,.0721923,.0193308,.1191948,.9505322),Np=new Yt().set(3.2409699,-1.5373832,-.4986108,-.9692436,1.8759675,.0415551,.0556301,-.203977,1.0569715);function Yx(){let s={enabled:!0,workingColorSpace:Gn,spaces:{},convert:function(i,r,o){return this.enabled===!1||r===o||!r||!o||(this.spaces[r].transfer===Ae&&(i.r=fs(i.r),i.g=fs(i.g),i.b=fs(i.b)),this.spaces[r].primaries!==this.spaces[o].primaries&&(i.applyMatrix3(this.spaces[r].toXYZ),i.applyMatrix3(this.spaces[o].fromXYZ)),this.spaces[o].transfer===Ae&&(i.r=Qr(i.r),i.g=Qr(i.g),i.b=Qr(i.b))),i},workingToColorSpace:function(i,r){return this.convert(i,this.workingColorSpace,r)},colorSpaceToWorking:function(i,r){return this.convert(i,r,this.workingColorSpace)},getPrimaries:function(i){return this.spaces[i].primaries},getTransfer:function(i){return i===Kn?da:this.spaces[i].transfer},getToneMappingMode:function(i){return this.spaces[i].outputColorSpaceConfig.toneMappingMode||"standard"},getLuminanceCoefficients:function(i,r=this.workingColorSpace){return i.fromArray(this.spaces[r].luminanceCoefficients)},define:function(i){Object.assign(this.spaces,i)},_getMatrix:function(i,r,o){return i.copy(this.spaces[o].fromXYZ).multiply(this.spaces[r].toXYZ)},_getDrawingBufferColorSpace:function(i){return this.spaces[i].outputColorSpaceConfig.drawingBufferColorSpace},_getUnpackColorSpace:function(i=this.workingColorSpace){return this.spaces[i].workingColorSpaceConfig.unpackColorSpace}},t=[.64,.33,.3,.6,.15,.06],e=[.2126,.7152,.0722],n=[.3127,.329];return s.define({[Gn]:{primaries:t,whitePoint:n,transfer:da,toXYZ:Lp,fromXYZ:Np,luminanceCoefficients:e,workingColorSpaceConfig:{unpackColorSpace:gn},outputColorSpaceConfig:{drawingBufferColorSpace:gn}},[gn]:{primaries:t,whitePoint:n,transfer:Ae,toXYZ:Lp,fromXYZ:Np,luminanceCoefficients:e,outputColorSpaceConfig:{drawingBufferColorSpace:gn}}}),s}var oe=Yx();function fs(s){return s<.04045?s*.0773993808:Math.pow(s*.9478672986+.0521327014,2.4)}function Qr(s){return s<.0031308?s*12.92:1.055*Math.pow(s,.41666)-.055}var Br,cc=class{static getDataURL(t,e="image/png"){if(/^data:/i.test(t.src)||typeof HTMLCanvasElement>"u")return t.src;let n;if(t instanceof HTMLCanvasElement)n=t;else{Br===void 0&&(Br=io("canvas")),Br.width=t.width,Br.height=t.height;let i=Br.getContext("2d");t instanceof ImageData?i.putImageData(t,0,0):i.drawImage(t,0,0,t.width,t.height),n=Br}return n.toDataURL(e)}static sRGBToLinear(t){if(typeof HTMLImageElement<"u"&&t instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&t instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&t instanceof ImageBitmap){let e=io("canvas");e.width=t.width,e.height=t.height;let n=e.getContext("2d");n.drawImage(t,0,0,t.width,t.height);let i=n.getImageData(0,0,t.width,t.height),r=i.data;for(let o=0;o<r.length;o++)r[o]=fs(r[o]/255)*255;return n.putImageData(i,0,0),e}else if(t.data){let e=t.data.slice(0);for(let n=0;n<e.length;n++)e instanceof Uint8Array||e instanceof Uint8ClampedArray?e[n]=Math.floor(fs(e[n]/255)*255):e[n]=fs(e[n]);return{data:e,width:t.width,height:t.height}}else return Ft("ImageUtils.sRGBToLinear(): Unsupported image type. No color space conversion applied."),t}},Kx=0,ro=class{constructor(t=null){this.isTextureSource=!0,Object.defineProperty(this,"id",{value:Kx++}),this.uuid=Zi(),this.data=t,this.dataReady=!0,this.version=0}getSize(t){let e=this.data;return typeof HTMLVideoElement<"u"&&e instanceof HTMLVideoElement?t.set(e.videoWidth,e.videoHeight,0):typeof VideoFrame<"u"&&e instanceof VideoFrame?t.set(e.displayWidth,e.displayHeight,0):e!==null?t.set(e.width||0,e.height||0,e.depth||0):t.set(0,0,0),t}set needsUpdate(t){t===!0&&this.version++}toJSON(t){let e=t===void 0||typeof t=="string";if(!e&&t.images[this.uuid]!==void 0)return t.images[this.uuid];let n={uuid:this.uuid,url:""},i=this.data;if(i!==null){let r;if(Array.isArray(i)){r=[];for(let o=0,a=i.length;o<a;o++)i[o].isDataTexture?r.push(Mh(i[o].image)):r.push(Mh(i[o]))}else r=Mh(i);n.url=r}return e||(t.images[this.uuid]=n),n}};function Mh(s){return typeof HTMLImageElement<"u"&&s instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&s instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&s instanceof ImageBitmap?cc.getDataURL(s):s.data?{data:Array.from(s.data),width:s.width,height:s.height,type:s.data.constructor.name}:(Ft("Texture: Unable to serialize Texture."),{})}var Zx=0,bh=new D,$e=class s extends Gi{constructor(t=s.DEFAULT_IMAGE,e=s.DEFAULT_MAPPING,n=vi,i=vi,r=cn,o=ni,a=ii,l=Fn,c=s.DEFAULT_ANISOTROPY,u=Kn){super(),this.isTexture=!0,Object.defineProperty(this,"id",{value:Zx++}),this.uuid=Zi(),this.name="",this.source=new ro(t),this.mipmaps=[],this.mapping=e,this.channel=0,this.wrapS=n,this.wrapT=i,this.magFilter=r,this.minFilter=o,this.anisotropy=c,this.format=a,this.internalFormat=null,this.type=l,this.offset=new Dt(0,0),this.repeat=new Dt(1,1),this.center=new Dt(0,0),this.rotation=0,this.matrixAutoUpdate=!0,this.matrix=new Yt,this.generateMipmaps=!0,this.mipmapsAutoUpdate=!0,this.premultiplyAlpha=!1,this.flipY=!0,this.unpackAlignment=4,this.colorSpace=u,this.userData={},this.updateRanges=[],this.version=0,this.onUpdate=null,this.renderTarget=null,this.isRenderTargetTexture=!1,this.isArrayTexture=!!(t&&t.depth&&t.depth>1),this.pmremVersion=0,this.isPMREMTexture=!1,this.normalized=!1}get width(){return this.source.getSize(bh).x}get height(){return this.source.getSize(bh).y}get depth(){return this.source.getSize(bh).z}get image(){return this.source.data}set image(t){this.source.data=t}updateMatrix(){this.matrix.setUvTransform(this.offset.x,this.offset.y,this.repeat.x,this.repeat.y,this.rotation,this.center.x,this.center.y)}addUpdateRange(t,e){this.updateRanges.push({start:t,count:e})}clearUpdateRanges(){this.updateRanges.length=0}clone(){return new this.constructor().copy(this)}copy(t){return this.name=t.name,this.source=t.source,this.mipmaps=t.mipmaps.slice(0),this.mapping=t.mapping,this.channel=t.channel,this.wrapS=t.wrapS,this.wrapT=t.wrapT,this.magFilter=t.magFilter,this.minFilter=t.minFilter,this.anisotropy=t.anisotropy,this.format=t.format,this.internalFormat=t.internalFormat,this.type=t.type,this.normalized=t.normalized,this.offset.copy(t.offset),this.repeat.copy(t.repeat),this.center.copy(t.center),this.rotation=t.rotation,this.matrixAutoUpdate=t.matrixAutoUpdate,this.matrix.copy(t.matrix),this.generateMipmaps=t.generateMipmaps,this.mipmapsAutoUpdate=t.mipmapsAutoUpdate,this.premultiplyAlpha=t.premultiplyAlpha,this.flipY=t.flipY,this.unpackAlignment=t.unpackAlignment,this.colorSpace=t.colorSpace,this.renderTarget=t.renderTarget,this.isRenderTargetTexture=t.isRenderTargetTexture,this.isPMREMTexture=t.isPMREMTexture,this.isArrayTexture=t.isArrayTexture,this.userData=JSON.parse(JSON.stringify(t.userData)),this.needsUpdate=!0,this}setValues(t){for(let e in t){let n=t[e];if(n===void 0){Ft(`Texture.setValues(): parameter '${e}' has value of undefined.`);continue}let i=this[e];if(i===void 0){Ft(`Texture.setValues(): property '${e}' does not exist.`);continue}i&&n&&i.isVector2&&n.isVector2||i&&n&&i.isVector3&&n.isVector3||i&&n&&i.isMatrix3&&n.isMatrix3?i.copy(n):this[e]=n}}toJSON(t){let e=t===void 0||typeof t=="string";if(!e&&t.textures[this.uuid]!==void 0)return t.textures[this.uuid];let n={metadata:{version:4.7,type:"Texture",generator:"Texture.toJSON"},uuid:this.uuid,name:this.name,image:this.source.toJSON(t).uuid,mapping:this.mapping,channel:this.channel,repeat:[this.repeat.x,this.repeat.y],offset:[this.offset.x,this.offset.y],center:[this.center.x,this.center.y],rotation:this.rotation,wrap:[this.wrapS,this.wrapT],format:this.format,internalFormat:this.internalFormat,type:this.type,normalized:this.normalized,colorSpace:this.colorSpace,minFilter:this.minFilter,magFilter:this.magFilter,anisotropy:this.anisotropy,flipY:this.flipY,generateMipmaps:this.generateMipmaps,mipmapsAutoUpdate:this.mipmapsAutoUpdate,premultiplyAlpha:this.premultiplyAlpha,unpackAlignment:this.unpackAlignment};return Object.keys(this.userData).length>0&&(n.userData=this.userData),e||(t.textures[this.uuid]=n),n}dispose(){this.dispatchEvent({type:"dispose"})}transformUv(t){if(this.mapping!==yf)return t;if(t.applyMatrix3(this.matrix),t.x<0||t.x>1)switch(this.wrapS){case vn:t.x=t.x-Math.floor(t.x);break;case vi:t.x=t.x<0?0:1;break;case eo:Math.abs(Math.floor(t.x)%2)===1?t.x=Math.ceil(t.x)-t.x:t.x=t.x-Math.floor(t.x);break}if(t.y<0||t.y>1)switch(this.wrapT){case vn:t.y=t.y-Math.floor(t.y);break;case vi:t.y=t.y<0?0:1;break;case eo:Math.abs(Math.floor(t.y)%2)===1?t.y=Math.ceil(t.y)-t.y:t.y=t.y-Math.floor(t.y);break}return this.flipY&&(t.y=1-t.y),t}set needsUpdate(t){t===!0&&(this.version++,this.source.needsUpdate=!0)}set needsPMREMUpdate(t){t===!0&&this.pmremVersion++}};$e.DEFAULT_IMAGE=null;$e.DEFAULT_MAPPING=yf;$e.DEFAULT_ANISOTROPY=1;var ce=class{static{this.prototype.isVector4=!0}constructor(t=0,e=0,n=0,i=1){this.x=t,this.y=e,this.z=n,this.w=i}get width(){return this.z}set width(t){this.z=t}get height(){return this.w}set height(t){this.w=t}set(t,e,n,i){return this.x=t,this.y=e,this.z=n,this.w=i,this}setScalar(t){return this.x=t,this.y=t,this.z=t,this.w=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setZ(t){return this.z=t,this}setW(t){return this.w=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;case 2:this.z=e;break;case 3:this.w=e;break;default:throw new Error("THREE.Vector4: index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;case 2:return this.z;case 3:return this.w;default:throw new Error("THREE.Vector4: index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y,this.z,this.w)}copy(t){return this.x=t.x,this.y=t.y,this.z=t.z,this.w=t.w!==void 0?t.w:1,this}add(t){return this.x+=t.x,this.y+=t.y,this.z+=t.z,this.w+=t.w,this}addScalar(t){return this.x+=t,this.y+=t,this.z+=t,this.w+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this.z=t.z+e.z,this.w=t.w+e.w,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this.z+=t.z*e,this.w+=t.w*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this.z-=t.z,this.w-=t.w,this}subScalar(t){return this.x-=t,this.y-=t,this.z-=t,this.w-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this.z=t.z-e.z,this.w=t.w-e.w,this}multiply(t){return this.x*=t.x,this.y*=t.y,this.z*=t.z,this.w*=t.w,this}multiplyScalar(t){return this.x*=t,this.y*=t,this.z*=t,this.w*=t,this}applyMatrix4(t){let e=this.x,n=this.y,i=this.z,r=this.w,o=t.elements;return this.x=o[0]*e+o[4]*n+o[8]*i+o[12]*r,this.y=o[1]*e+o[5]*n+o[9]*i+o[13]*r,this.z=o[2]*e+o[6]*n+o[10]*i+o[14]*r,this.w=o[3]*e+o[7]*n+o[11]*i+o[15]*r,this}divide(t){return this.x/=t.x,this.y/=t.y,this.z/=t.z,this.w/=t.w,this}divideScalar(t){return this.multiplyScalar(1/t)}setAxisAngleFromQuaternion(t){let e=$t(t.w,-1,1);this.w=2*Math.acos(e);let n=Math.sqrt(1-e*e);return n<1e-4?(this.x=1,this.y=0,this.z=0):(this.x=t.x/n,this.y=t.y/n,this.z=t.z/n),this}setAxisAngleFromRotationMatrix(t){let e,n,i,r,l=t.elements,c=l[0],u=l[4],f=l[8],h=l[1],d=l[5],g=l[9],x=l[2],p=l[6],m=l[10];if(Math.abs(u-h)<.01&&Math.abs(f-x)<.01&&Math.abs(g-p)<.01){if(Math.abs(u+h)<.1&&Math.abs(f+x)<.1&&Math.abs(g+p)<.1&&Math.abs(c+d+m-3)<.1)return this.set(1,0,0,0),this;e=Math.PI;let S=(c+1)/2,_=(d+1)/2,b=(m+1)/2,w=(u+h)/4,y=(f+x)/4,M=(g+p)/4;return S>_&&S>b?S<.01?(n=0,i=.707106781,r=.707106781):(n=Math.sqrt(S),i=w/n,r=y/n):_>b?_<.01?(n=.707106781,i=0,r=.707106781):(i=Math.sqrt(_),n=w/i,r=M/i):b<.01?(n=.707106781,i=.707106781,r=0):(r=Math.sqrt(b),n=y/r,i=M/r),this.set(n,i,r,e),this}let v=Math.sqrt((p-g)*(p-g)+(f-x)*(f-x)+(h-u)*(h-u));return Math.abs(v)<.001&&(v=1),this.x=(p-g)/v,this.y=(f-x)/v,this.z=(h-u)/v,this.w=Math.acos((c+d+m-1)/2),this}setFromMatrixPosition(t){let e=t.elements;return this.x=e[12],this.y=e[13],this.z=e[14],this.w=e[15],this}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this.z=Math.min(this.z,t.z),this.w=Math.min(this.w,t.w),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this.z=Math.max(this.z,t.z),this.w=Math.max(this.w,t.w),this}clamp(t,e){return this.x=$t(this.x,t.x,e.x),this.y=$t(this.y,t.y,e.y),this.z=$t(this.z,t.z,e.z),this.w=$t(this.w,t.w,e.w),this}clampScalar(t,e){return this.x=$t(this.x,t,e),this.y=$t(this.y,t,e),this.z=$t(this.z,t,e),this.w=$t(this.w,t,e),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar($t(n,t,e))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this.w=Math.floor(this.w),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this.w=Math.ceil(this.w),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this.w=Math.round(this.w),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this.w=Math.trunc(this.w),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this.w=-this.w,this}dot(t){return this.x*t.x+this.y*t.y+this.z*t.z+this.w*t.w}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)+Math.abs(this.w)}normalize(){return this.divideScalar(this.length()||1)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this.z+=(t.z-this.z)*e,this.w+=(t.w-this.w)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this.z=t.z+(e.z-t.z)*n,this.w=t.w+(e.w-t.w)*n,this}equals(t){return t.x===this.x&&t.y===this.y&&t.z===this.z&&t.w===this.w}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this.z=t[e+2],this.w=t[e+3],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t[e+2]=this.z,t[e+3]=this.w,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this.z=t.getZ(e),this.w=t.getW(e),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this.w=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z,yield this.w}},uc=class extends Gi{constructor(t=1,e=1,n={}){super(),n=Object.assign({generateMipmaps:!1,internalFormat:null,minFilter:cn,depthBuffer:!0,stencilBuffer:!1,resolveColorBuffer:!0,resolveDepthBuffer:!0,resolveStencilBuffer:!0,storeMultisampledColorBuffer:!0,storeMultisampledDepthBuffer:!0,storeMultisampledStencilBuffer:!0,depthTexture:null,samples:0,count:1,depth:1,multiview:!1,useArrayDepthTexture:!1},n),this.isRenderTarget=!0,this.width=t,this.height=e,this.depth=n.depth,this.scissor=new ce(0,0,t,e),this.scissorTest=!1,this.viewport=new ce(0,0,t,e),this.textures=[];let i=n.count;for(let r=0;r<i;r++)this.textures[r]=new $e({width:t,height:e,depth:n.depth}),this.textures[r].isRenderTargetTexture=!0,this.textures[r].renderTarget=this;this._setTextureOptions(n),this.depthBuffer=n.depthBuffer,this.stencilBuffer=n.stencilBuffer,this.resolveColorBuffer=n.resolveColorBuffer,this.resolveDepthBuffer=n.resolveDepthBuffer,this.resolveStencilBuffer=n.resolveStencilBuffer,this.storeMultisampledColorBuffer=n.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=n.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=n.storeMultisampledStencilBuffer,this._depthTexture=null,this.depthTexture=n.depthTexture,this.samples=n.samples,this.multiview=n.multiview,this.useArrayDepthTexture=n.useArrayDepthTexture}_setTextureOptions(t={}){let e={minFilter:cn,generateMipmaps:!1,flipY:!1,internalFormat:null};t.mapping!==void 0&&(e.mapping=t.mapping),t.wrapS!==void 0&&(e.wrapS=t.wrapS),t.wrapT!==void 0&&(e.wrapT=t.wrapT),t.wrapR!==void 0&&(e.wrapR=t.wrapR),t.magFilter!==void 0&&(e.magFilter=t.magFilter),t.minFilter!==void 0&&(e.minFilter=t.minFilter),t.format!==void 0&&(e.format=t.format),t.type!==void 0&&(e.type=t.type),t.anisotropy!==void 0&&(e.anisotropy=t.anisotropy),t.colorSpace!==void 0&&(e.colorSpace=t.colorSpace),t.flipY!==void 0&&(e.flipY=t.flipY),t.generateMipmaps!==void 0&&(e.generateMipmaps=t.generateMipmaps),t.mipmapsAutoUpdate!==void 0&&(e.mipmapsAutoUpdate=t.mipmapsAutoUpdate),t.internalFormat!==void 0&&(e.internalFormat=t.internalFormat);for(let n=0;n<this.textures.length;n++)this.textures[n].setValues(e)}get texture(){return this.textures[0]}set texture(t){this.textures[0]=t}set depthTexture(t){this._depthTexture!==null&&this._depthTexture.renderTarget===this&&(this._depthTexture.renderTarget=null),t!==null&&t.renderTarget===null&&(t.renderTarget=this),this._depthTexture=t}get depthTexture(){return this._depthTexture}setSize(t,e,n=1){if(this.width!==t||this.height!==e||this.depth!==n){this.width=t,this.height=e,this.depth=n;for(let r=0,o=this.textures.length;r<o;r++){let a=this.textures[r],l=a.images?a.images[0]:a.image;l.width=t,l.height=e,l.depth=n,a.isData3DTexture!==!0&&(a.isArrayTexture=l.depth>1)}let i=this._depthTexture;this.textures.length===0&&i!==null&&i.renderTarget===this&&(i.image.width=t,i.image.height=e,i.image.depth=n),this.dispose()}this.viewport.set(0,0,t,e),this.scissor.set(0,0,t,e)}clone(){return new this.constructor().copy(this)}copy(t){this.width=t.width,this.height=t.height,this.depth=t.depth,this.scissor.copy(t.scissor),this.scissorTest=t.scissorTest,this.viewport.copy(t.viewport),this.textures.length=0;for(let e=0,n=t.textures.length;e<n;e++){this.textures[e]=t.textures[e].clone(),this.textures[e].isRenderTargetTexture=!0,this.textures[e].renderTarget=this;let i=Object.assign({},t.textures[e].image);this.textures[e].source=new ro(i)}if(this.depthBuffer=t.depthBuffer,this.stencilBuffer=t.stencilBuffer,this.resolveColorBuffer=t.resolveColorBuffer,this.resolveDepthBuffer=t.resolveDepthBuffer,this.resolveStencilBuffer=t.resolveStencilBuffer,this.storeMultisampledColorBuffer=t.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=t.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=t.storeMultisampledStencilBuffer,t.depthTexture!==null)if(t.depthTexture.renderTarget===t){let e=t.depthTexture.clone();e.renderTarget=null,this.depthTexture=e}else this.depthTexture=t.depthTexture;else this.depthTexture=null;return this.samples=t.samples,this.multiview=t.multiview,this.useArrayDepthTexture=t.useArrayDepthTexture,this}dispose(){this.dispatchEvent({type:"dispose"})}},Wn=class extends uc{constructor(t=1,e=1,n={}){super(t,e,n),this.isWebGLRenderTarget=!0}},ma=class extends $e{constructor(t=null,e=1,n=1,i=1){super(null),this.isDataArrayTexture=!0,this.image={data:t,width:e,height:n,depth:i},this.magFilter=Ve,this.minFilter=Ve,this.wrapR=vi,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1,this.layerUpdates=new Set}copy(t){return super.copy(t),this.wrapR=t.wrapR,this}addLayerUpdate(t){this.layerUpdates.add(t)}clearLayerUpdates(){this.layerUpdates.clear()}};var hc=class extends $e{constructor(t=null,e=1,n=1,i=1){super(null),this.isData3DTexture=!0,this.image={data:t,width:e,height:n,depth:i},this.magFilter=Ve,this.minFilter=Ve,this.wrapR=vi,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}copy(t){return super.copy(t),this.wrapR=t.wrapR,this}};var wt=class s{static{this.prototype.isMatrix4=!0}constructor(t,e,n,i,r,o,a,l,c,u,f,h,d,g,x,p){this.elements=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],t!==void 0&&this.set(t,e,n,i,r,o,a,l,c,u,f,h,d,g,x,p)}set(t,e,n,i,r,o,a,l,c,u,f,h,d,g,x,p){let m=this.elements;return m[0]=t,m[4]=e,m[8]=n,m[12]=i,m[1]=r,m[5]=o,m[9]=a,m[13]=l,m[2]=c,m[6]=u,m[10]=f,m[14]=h,m[3]=d,m[7]=g,m[11]=x,m[15]=p,this}identity(){return this.set(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1),this}clone(){return new s().fromArray(this.elements)}copy(t){let e=this.elements,n=t.elements;return e[0]=n[0],e[1]=n[1],e[2]=n[2],e[3]=n[3],e[4]=n[4],e[5]=n[5],e[6]=n[6],e[7]=n[7],e[8]=n[8],e[9]=n[9],e[10]=n[10],e[11]=n[11],e[12]=n[12],e[13]=n[13],e[14]=n[14],e[15]=n[15],this}copyPosition(t){let e=this.elements,n=t.elements;return e[12]=n[12],e[13]=n[13],e[14]=n[14],this}setFromMatrix3(t){let e=t.elements;return this.set(e[0],e[3],e[6],0,e[1],e[4],e[7],0,e[2],e[5],e[8],0,0,0,0,1),this}extractBasis(t,e,n){return this.determinantAffine()===0?(t.set(1,0,0),e.set(0,1,0),n.set(0,0,1),this):(t.setFromMatrixColumn(this,0),e.setFromMatrixColumn(this,1),n.setFromMatrixColumn(this,2),this)}makeBasis(t,e,n){return this.set(t.x,e.x,n.x,0,t.y,e.y,n.y,0,t.z,e.z,n.z,0,0,0,0,1),this}extractRotation(t){if(t.determinantAffine()===0)return this.identity();let e=this.elements,n=t.elements,i=1/Or.setFromMatrixColumn(t,0).length(),r=1/Or.setFromMatrixColumn(t,1).length(),o=1/Or.setFromMatrixColumn(t,2).length();return e[0]=n[0]*i,e[1]=n[1]*i,e[2]=n[2]*i,e[3]=0,e[4]=n[4]*r,e[5]=n[5]*r,e[6]=n[6]*r,e[7]=0,e[8]=n[8]*o,e[9]=n[9]*o,e[10]=n[10]*o,e[11]=0,e[12]=0,e[13]=0,e[14]=0,e[15]=1,this}makeRotationFromEuler(t){let e=this.elements,n=t.x,i=t.y,r=t.z,o=Math.cos(n),a=Math.sin(n),l=Math.cos(i),c=Math.sin(i),u=Math.cos(r),f=Math.sin(r);if(t.order==="XYZ"){let h=o*u,d=o*f,g=a*u,x=a*f;e[0]=l*u,e[4]=-l*f,e[8]=c,e[1]=d+g*c,e[5]=h-x*c,e[9]=-a*l,e[2]=x-h*c,e[6]=g+d*c,e[10]=o*l}else if(t.order==="YXZ"){let h=l*u,d=l*f,g=c*u,x=c*f;e[0]=h+x*a,e[4]=g*a-d,e[8]=o*c,e[1]=o*f,e[5]=o*u,e[9]=-a,e[2]=d*a-g,e[6]=x+h*a,e[10]=o*l}else if(t.order==="ZXY"){let h=l*u,d=l*f,g=c*u,x=c*f;e[0]=h-x*a,e[4]=-o*f,e[8]=g+d*a,e[1]=d+g*a,e[5]=o*u,e[9]=x-h*a,e[2]=-o*c,e[6]=a,e[10]=o*l}else if(t.order==="ZYX"){let h=o*u,d=o*f,g=a*u,x=a*f;e[0]=l*u,e[4]=g*c-d,e[8]=h*c+x,e[1]=l*f,e[5]=x*c+h,e[9]=d*c-g,e[2]=-c,e[6]=a*l,e[10]=o*l}else if(t.order==="YZX"){let h=o*l,d=o*c,g=a*l,x=a*c;e[0]=l*u,e[4]=x-h*f,e[8]=g*f+d,e[1]=f,e[5]=o*u,e[9]=-a*u,e[2]=-c*u,e[6]=d*f+g,e[10]=h-x*f}else if(t.order==="XZY"){let h=o*l,d=o*c,g=a*l,x=a*c;e[0]=l*u,e[4]=-f,e[8]=c*u,e[1]=h*f+x,e[5]=o*u,e[9]=d*f-g,e[2]=g*f-d,e[6]=a*u,e[10]=x*f+h}return e[3]=0,e[7]=0,e[11]=0,e[12]=0,e[13]=0,e[14]=0,e[15]=1,this}makeRotationFromQuaternion(t){return this.compose(Jx,t,$x)}lookAt(t,e,n){let i=this.elements;return ai.subVectors(t,e),ai.lengthSq()===0&&(ai.z=1),ai.normalize(),Ns.crossVectors(n,ai),Ns.lengthSq()===0&&(Math.abs(n.z)===1?ai.x+=1e-4:ai.z+=1e-4,ai.normalize(),Ns.crossVectors(n,ai)),Ns.normalize(),bl.crossVectors(ai,Ns),i[0]=Ns.x,i[4]=bl.x,i[8]=ai.x,i[1]=Ns.y,i[5]=bl.y,i[9]=ai.y,i[2]=Ns.z,i[6]=bl.z,i[10]=ai.z,this}multiply(t){return this.multiplyMatrices(this,t)}premultiply(t){return this.multiplyMatrices(t,this)}multiplyMatrices(t,e){let n=t.elements,i=e.elements,r=this.elements,o=n[0],a=n[4],l=n[8],c=n[12],u=n[1],f=n[5],h=n[9],d=n[13],g=n[2],x=n[6],p=n[10],m=n[14],v=n[3],S=n[7],_=n[11],b=n[15],w=i[0],y=i[4],M=i[8],E=i[12],T=i[1],C=i[5],P=i[9],I=i[13],L=i[2],F=i[6],k=i[10],G=i[14],X=i[3],U=i[7],V=i[11],W=i[15];return r[0]=o*w+a*T+l*L+c*X,r[4]=o*y+a*C+l*F+c*U,r[8]=o*M+a*P+l*k+c*V,r[12]=o*E+a*I+l*G+c*W,r[1]=u*w+f*T+h*L+d*X,r[5]=u*y+f*C+h*F+d*U,r[9]=u*M+f*P+h*k+d*V,r[13]=u*E+f*I+h*G+d*W,r[2]=g*w+x*T+p*L+m*X,r[6]=g*y+x*C+p*F+m*U,r[10]=g*M+x*P+p*k+m*V,r[14]=g*E+x*I+p*G+m*W,r[3]=v*w+S*T+_*L+b*X,r[7]=v*y+S*C+_*F+b*U,r[11]=v*M+S*P+_*k+b*V,r[15]=v*E+S*I+_*G+b*W,this}multiplyScalar(t){let e=this.elements;return e[0]*=t,e[4]*=t,e[8]*=t,e[12]*=t,e[1]*=t,e[5]*=t,e[9]*=t,e[13]*=t,e[2]*=t,e[6]*=t,e[10]*=t,e[14]*=t,e[3]*=t,e[7]*=t,e[11]*=t,e[15]*=t,this}determinant(){let t=this.elements,e=t[0],n=t[4],i=t[8],r=t[12],o=t[1],a=t[5],l=t[9],c=t[13],u=t[2],f=t[6],h=t[10],d=t[14],g=t[3],x=t[7],p=t[11],m=t[15],v=l*d-c*h,S=a*d-c*f,_=a*h-l*f,b=o*d-c*u,w=o*h-l*u,y=o*f-a*u;return e*(x*v-p*S+m*_)-n*(g*v-p*b+m*w)+i*(g*S-x*b+m*y)-r*(g*_-x*w+p*y)}determinantAffine(){let t=this.elements,e=t[0],n=t[4],i=t[8],r=t[1],o=t[5],a=t[9],l=t[2],c=t[6],u=t[10];return e*(o*u-a*c)-n*(r*u-a*l)+i*(r*c-o*l)}transpose(){let t=this.elements,e;return e=t[1],t[1]=t[4],t[4]=e,e=t[2],t[2]=t[8],t[8]=e,e=t[6],t[6]=t[9],t[9]=e,e=t[3],t[3]=t[12],t[12]=e,e=t[7],t[7]=t[13],t[13]=e,e=t[11],t[11]=t[14],t[14]=e,this}setPosition(t,e,n){let i=this.elements;return t.isVector3?(i[12]=t.x,i[13]=t.y,i[14]=t.z):(i[12]=t,i[13]=e,i[14]=n),this}invert(){let t=this.elements,e=t[0],n=t[1],i=t[2],r=t[3],o=t[4],a=t[5],l=t[6],c=t[7],u=t[8],f=t[9],h=t[10],d=t[11],g=t[12],x=t[13],p=t[14],m=t[15],v=e*a-n*o,S=e*l-i*o,_=e*c-r*o,b=n*l-i*a,w=n*c-r*a,y=i*c-r*l,M=u*x-f*g,E=u*p-h*g,T=u*m-d*g,C=f*p-h*x,P=f*m-d*x,I=h*m-d*p,L=v*I-S*P+_*C+b*T-w*E+y*M;if(L===0)return this.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);let F=1/L;return t[0]=(a*I-l*P+c*C)*F,t[1]=(i*P-n*I-r*C)*F,t[2]=(x*y-p*w+m*b)*F,t[3]=(h*w-f*y-d*b)*F,t[4]=(l*T-o*I-c*E)*F,t[5]=(e*I-i*T+r*E)*F,t[6]=(p*_-g*y-m*S)*F,t[7]=(u*y-h*_+d*S)*F,t[8]=(o*P-a*T+c*M)*F,t[9]=(n*T-e*P-r*M)*F,t[10]=(g*w-x*_+m*v)*F,t[11]=(f*_-u*w-d*v)*F,t[12]=(a*E-o*C-l*M)*F,t[13]=(e*C-n*E+i*M)*F,t[14]=(x*S-g*b-p*v)*F,t[15]=(u*b-f*S+h*v)*F,this}scale(t){let e=this.elements,n=t.x,i=t.y,r=t.z;return e[0]*=n,e[4]*=i,e[8]*=r,e[1]*=n,e[5]*=i,e[9]*=r,e[2]*=n,e[6]*=i,e[10]*=r,e[3]*=n,e[7]*=i,e[11]*=r,this}getMaxScaleOnAxis(){let t=this.elements,e=t[0]*t[0]+t[1]*t[1]+t[2]*t[2],n=t[4]*t[4]+t[5]*t[5]+t[6]*t[6],i=t[8]*t[8]+t[9]*t[9]+t[10]*t[10];return Math.sqrt(Math.max(e,n,i))}makeTranslation(t,e,n){return t.isVector3?this.set(1,0,0,t.x,0,1,0,t.y,0,0,1,t.z,0,0,0,1):this.set(1,0,0,t,0,1,0,e,0,0,1,n,0,0,0,1),this}makeRotationX(t){let e=Math.cos(t),n=Math.sin(t);return this.set(1,0,0,0,0,e,-n,0,0,n,e,0,0,0,0,1),this}makeRotationY(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,0,n,0,0,1,0,0,-n,0,e,0,0,0,0,1),this}makeRotationZ(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,-n,0,0,n,e,0,0,0,0,1,0,0,0,0,1),this}makeRotationAxis(t,e){let n=Math.cos(e),i=Math.sin(e),r=1-n,o=t.x,a=t.y,l=t.z,c=r*o,u=r*a;return this.set(c*o+n,c*a-i*l,c*l+i*a,0,c*a+i*l,u*a+n,u*l-i*o,0,c*l-i*a,u*l+i*o,r*l*l+n,0,0,0,0,1),this}makeScale(t,e,n){return this.set(t,0,0,0,0,e,0,0,0,0,n,0,0,0,0,1),this}makeShear(t,e,n,i,r,o){return this.set(1,n,r,0,t,1,o,0,e,i,1,0,0,0,0,1),this}compose(t,e,n){let i=this.elements,r=e._x,o=e._y,a=e._z,l=e._w,c=r+r,u=o+o,f=a+a,h=r*c,d=r*u,g=r*f,x=o*u,p=o*f,m=a*f,v=l*c,S=l*u,_=l*f,b=n.x,w=n.y,y=n.z;return i[0]=(1-(x+m))*b,i[1]=(d+_)*b,i[2]=(g-S)*b,i[3]=0,i[4]=(d-_)*w,i[5]=(1-(h+m))*w,i[6]=(p+v)*w,i[7]=0,i[8]=(g+S)*y,i[9]=(p-v)*y,i[10]=(1-(h+x))*y,i[11]=0,i[12]=t.x,i[13]=t.y,i[14]=t.z,i[15]=1,this}decompose(t,e,n){let i=this.elements;t.x=i[12],t.y=i[13],t.z=i[14];let r=this.determinantAffine();if(r===0)return n.set(1,1,1),e.identity(),this;let o=Or.set(i[0],i[1],i[2]).length(),a=Or.set(i[4],i[5],i[6]).length(),l=Or.set(i[8],i[9],i[10]).length();r<0&&(o=-o),Ri.copy(this);let c=1/o,u=1/a,f=1/l;return Ri.elements[0]*=c,Ri.elements[1]*=c,Ri.elements[2]*=c,Ri.elements[4]*=u,Ri.elements[5]*=u,Ri.elements[6]*=u,Ri.elements[8]*=f,Ri.elements[9]*=f,Ri.elements[10]*=f,e.setFromRotationMatrix(Ri),n.x=o,n.y=a,n.z=l,this}makePerspective(t,e,n,i,r,o,a=_i,l=!1){let c=this.elements,u=2*r/(e-t),f=2*r/(n-i),h=(e+t)/(e-t),d=(n+i)/(n-i),g,x;if(l)g=r/(o-r),x=o*r/(o-r);else if(a===_i)g=-(o+r)/(o-r),x=-2*o*r/(o-r);else if(a===no)g=-o/(o-r),x=-o*r/(o-r);else throw new Error("THREE.Matrix4.makePerspective(): Invalid coordinate system: "+a);return c[0]=u,c[4]=0,c[8]=h,c[12]=0,c[1]=0,c[5]=f,c[9]=d,c[13]=0,c[2]=0,c[6]=0,c[10]=g,c[14]=x,c[3]=0,c[7]=0,c[11]=-1,c[15]=0,this}makeOrthographic(t,e,n,i,r,o,a=_i,l=!1){let c=this.elements,u=2/(e-t),f=2/(n-i),h=-(e+t)/(e-t),d=-(n+i)/(n-i),g,x;if(l)g=1/(o-r),x=o/(o-r);else if(a===_i)g=-2/(o-r),x=-(o+r)/(o-r);else if(a===no)g=-1/(o-r),x=-r/(o-r);else throw new Error("THREE.Matrix4.makeOrthographic(): Invalid coordinate system: "+a);return c[0]=u,c[4]=0,c[8]=0,c[12]=h,c[1]=0,c[5]=f,c[9]=0,c[13]=d,c[2]=0,c[6]=0,c[10]=g,c[14]=x,c[3]=0,c[7]=0,c[11]=0,c[15]=1,this}equals(t){let e=this.elements,n=t.elements;for(let i=0;i<16;i++)if(e[i]!==n[i])return!1;return!0}fromArray(t,e=0){for(let n=0;n<16;n++)this.elements[n]=t[n+e];return this}toArray(t=[],e=0){let n=this.elements;return t[e]=n[0],t[e+1]=n[1],t[e+2]=n[2],t[e+3]=n[3],t[e+4]=n[4],t[e+5]=n[5],t[e+6]=n[6],t[e+7]=n[7],t[e+8]=n[8],t[e+9]=n[9],t[e+10]=n[10],t[e+11]=n[11],t[e+12]=n[12],t[e+13]=n[13],t[e+14]=n[14],t[e+15]=n[15],t}},Or=new D,Ri=new wt,Jx=new D(0,0,0),$x=new D(1,1,1),Ns=new D,bl=new D,ai=new D,Dp=new wt,Up=new Re,ci=class s{constructor(t=0,e=0,n=0,i=s.DEFAULT_ORDER){this.isEuler=!0,this._x=t,this._y=e,this._z=n,this._order=i}get x(){return this._x}set x(t){this._x=t,this._onChangeCallback()}get y(){return this._y}set y(t){this._y=t,this._onChangeCallback()}get z(){return this._z}set z(t){this._z=t,this._onChangeCallback()}get order(){return this._order}set order(t){this._order=t,this._onChangeCallback()}set(t,e,n,i=this._order){return this._x=t,this._y=e,this._z=n,this._order=i,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._order)}copy(t){return this._x=t._x,this._y=t._y,this._z=t._z,this._order=t._order,this._onChangeCallback(),this}setFromRotationMatrix(t,e=this._order,n=!0){let i=t.elements,r=i[0],o=i[4],a=i[8],l=i[1],c=i[5],u=i[9],f=i[2],h=i[6],d=i[10];switch(e){case"XYZ":this._y=Math.asin($t(a,-1,1)),Math.abs(a)<.9999999?(this._x=Math.atan2(-u,d),this._z=Math.atan2(-o,r)):(this._x=Math.atan2(h,c),this._z=0);break;case"YXZ":this._x=Math.asin(-$t(u,-1,1)),Math.abs(u)<.9999999?(this._y=Math.atan2(a,d),this._z=Math.atan2(l,c)):(this._y=Math.atan2(-f,r),this._z=0);break;case"ZXY":this._x=Math.asin($t(h,-1,1)),Math.abs(h)<.9999999?(this._y=Math.atan2(-f,d),this._z=Math.atan2(-o,c)):(this._y=0,this._z=Math.atan2(l,r));break;case"ZYX":this._y=Math.asin(-$t(f,-1,1)),Math.abs(f)<.9999999?(this._x=Math.atan2(h,d),this._z=Math.atan2(l,r)):(this._x=0,this._z=Math.atan2(-o,c));break;case"YZX":this._z=Math.asin($t(l,-1,1)),Math.abs(l)<.9999999?(this._x=Math.atan2(-u,c),this._y=Math.atan2(-f,r)):(this._x=0,this._y=Math.atan2(a,d));break;case"XZY":this._z=Math.asin(-$t(o,-1,1)),Math.abs(o)<.9999999?(this._x=Math.atan2(h,c),this._y=Math.atan2(a,r)):(this._x=Math.atan2(-u,d),this._y=0);break;default:Ft("Euler: .setFromRotationMatrix() encountered an unknown order: "+e)}return this._order=e,n===!0&&this._onChangeCallback(),this}setFromQuaternion(t,e,n){return Dp.makeRotationFromQuaternion(t),this.setFromRotationMatrix(Dp,e,n)}setFromVector3(t,e=this._order){return this.set(t.x,t.y,t.z,e)}reorder(t){return Up.setFromEuler(this),this.setFromQuaternion(Up,t)}equals(t){return t._x===this._x&&t._y===this._y&&t._z===this._z&&t._order===this._order}fromArray(t){return this._x=t[0],this._y=t[1],this._z=t[2],t[3]!==void 0&&(this._order=t[3]),this._onChangeCallback(),this}toArray(t=[],e=0){return t[e]=this._x,t[e+1]=this._y,t[e+2]=this._z,t[e+3]=this._order,t}_onChange(t){return this._onChangeCallback=t,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._order}};ci.DEFAULT_ORDER="XYZ";var ga=class{constructor(){this.mask=1}set(t){this.mask=(1<<t|0)>>>0}enable(t){this.mask|=1<<t|0}enableAll(){this.mask=-1}toggle(t){this.mask^=1<<t|0}disable(t){this.mask&=~(1<<t|0)}disableAll(){this.mask=0}test(t){return(this.mask&t.mask)!==0}isEnabled(t){return(this.mask&(1<<t|0))!==0}},jx=0,Fp=new D,zr=new Re,os=new wt,wl=new D,ea=new D,Qx=new D,ty=new Re,Bp=new D(1,0,0),Op=new D(0,1,0),zp=new D(0,0,1),kp={type:"added"},ey={type:"removed"},kr={type:"childadded",child:null},wh={type:"childremoved",child:null},Th=!0,Eh=!0,je=class s extends Gi{constructor(){super(),this.isObject3D=!0,Object.defineProperty(this,"id",{value:jx++}),this.uuid=Zi(),this.name="",this.type="Object3D",this.parent=null,this.children=[],this.up=s.DEFAULT_UP.clone();let t=new D,e=new ci,n=new Re,i=new D(1,1,1);function r(){n.setFromEuler(e,!1)}function o(){e.setFromQuaternion(n,void 0,!1)}e._onChange(r),n._onChange(o),Object.defineProperties(this,{position:{configurable:!0,enumerable:!0,value:t},rotation:{configurable:!0,enumerable:!0,value:e},quaternion:{configurable:!0,enumerable:!0,value:n},scale:{configurable:!0,enumerable:!0,value:i},modelViewMatrix:{value:new wt},normalMatrix:{value:new Yt}}),this.matrix=new wt,this.matrixWorld=new wt,this.matrixAutoUpdate=Th,this.matrixWorldAutoUpdate=Eh,this.matrixWorldNeedsUpdate=!1,this.layers=new ga,this.visible=!0,this.castShadow=!1,this.receiveShadow=!1,this.frustumCulled=!0,this.renderOrder=0,this.animations=[],this.customDepthMaterial=void 0,this.customDistanceMaterial=void 0,this.static=!1,this.userData={},this.pivot=null}onBeforeShadow(){}onAfterShadow(){}onBeforeRender(){}onAfterRender(){}applyMatrix4(t){this.matrixAutoUpdate&&this.updateMatrix(),this.matrix.premultiply(t),this.matrix.decompose(this.position,this.quaternion,this.scale),this.pivot!==null&&this.position.copy(this.pivot).applyMatrix4(this.matrix).sub(this.pivot)}applyQuaternion(t){return this.quaternion.premultiply(t),this}setRotationFromAxisAngle(t,e){this.quaternion.setFromAxisAngle(t,e)}setRotationFromEuler(t){this.quaternion.setFromEuler(t,!0)}setRotationFromMatrix(t){this.quaternion.setFromRotationMatrix(t)}setRotationFromQuaternion(t){this.quaternion.copy(t)}rotateOnAxis(t,e){return zr.setFromAxisAngle(t,e),this.quaternion.multiply(zr),this}rotateOnWorldAxis(t,e){return zr.setFromAxisAngle(t,e),this.quaternion.premultiply(zr),this}rotateX(t){return this.rotateOnAxis(Bp,t)}rotateY(t){return this.rotateOnAxis(Op,t)}rotateZ(t){return this.rotateOnAxis(zp,t)}translateOnAxis(t,e){return Fp.copy(t).applyQuaternion(this.quaternion),this.position.add(Fp.multiplyScalar(e)),this}translateX(t){return this.translateOnAxis(Bp,t)}translateY(t){return this.translateOnAxis(Op,t)}translateZ(t){return this.translateOnAxis(zp,t)}localToWorld(t){return this.updateWorldMatrix(!0,!1),t.applyMatrix4(this.matrixWorld)}worldToLocal(t){return this.updateWorldMatrix(!0,!1),t.applyMatrix4(os.copy(this.matrixWorld).invert())}lookAt(t,e,n){t.isVector3?wl.copy(t):wl.set(t,e,n);let i=this.parent;this.updateWorldMatrix(!0,!1),ea.setFromMatrixPosition(this.matrixWorld),this.isCamera||this.isLight?os.lookAt(ea,wl,this.up):os.lookAt(wl,ea,this.up),this.quaternion.setFromRotationMatrix(os),i&&(os.extractRotation(i.matrixWorld),zr.setFromRotationMatrix(os),this.quaternion.premultiply(zr.invert()))}add(t){if(arguments.length>1){for(let e=0;e<arguments.length;e++)this.add(arguments[e]);return this}return t===this?(Gt("Object3D.add: object can't be added as a child of itself.",t),this):(t&&t.isObject3D?(t.removeFromParent(),t.parent=this,this.children.push(t),t.dispatchEvent(kp),kr.child=t,this.dispatchEvent(kr),kr.child=null):Gt("Object3D.add: object not an instance of THREE.Object3D.",t),this)}remove(t){if(arguments.length>1){for(let n=0;n<arguments.length;n++)this.remove(arguments[n]);return this}let e=this.children.indexOf(t);return e!==-1&&(t.parent=null,this.children.splice(e,1),t.dispatchEvent(ey),wh.child=t,this.dispatchEvent(wh),wh.child=null),this}removeFromParent(){let t=this.parent;return t!==null&&t.remove(this),this}clear(){return this.remove(...this.children)}attach(t){return this.updateWorldMatrix(!0,!1),os.copy(this.matrixWorld).invert(),t.parent!==null&&(t.parent.updateWorldMatrix(!0,!1),os.multiply(t.parent.matrixWorld)),t.applyMatrix4(os),t.removeFromParent(),t.parent=this,this.children.push(t),t.updateWorldMatrix(!1,!0),t.dispatchEvent(kp),kr.child=t,this.dispatchEvent(kr),kr.child=null,this}getObjectById(t){return this.getObjectByProperty("id",t)}getObjectByName(t){return this.getObjectByProperty("name",t)}getObjectByProperty(t,e){if(this[t]===e)return this;for(let n=0,i=this.children.length;n<i;n++){let o=this.children[n].getObjectByProperty(t,e);if(o!==void 0)return o}}getObjectsByProperty(t,e,n=[]){this[t]===e&&n.push(this);let i=this.children;for(let r=0,o=i.length;r<o;r++)i[r].getObjectsByProperty(t,e,n);return n}getWorldPosition(t){return this.updateWorldMatrix(!0,!1),t.setFromMatrixPosition(this.matrixWorld)}getWorldQuaternion(t){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(ea,t,Qx),t}getWorldScale(t){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(ea,ty,t),t}getWorldDirection(t){this.updateWorldMatrix(!0,!1);let e=this.matrixWorld.elements;return t.set(e[8],e[9],e[10]).normalize()}raycast(){}intersectsFrustum(){return!0}traverse(t){t(this);let e=this.children;for(let n=0,i=e.length;n<i;n++)e[n].traverse(t)}traverseVisible(t){if(this.visible===!1)return;t(this);let e=this.children;for(let n=0,i=e.length;n<i;n++)e[n].traverseVisible(t)}traverseAncestors(t){let e=this.parent;e!==null&&(t(e),e.traverseAncestors(t))}updateMatrix(){this.matrix.compose(this.position,this.quaternion,this.scale);let t=this.pivot;if(t!==null){let e=t.x,n=t.y,i=t.z,r=this.matrix.elements;r[12]+=e-r[0]*e-r[4]*n-r[8]*i,r[13]+=n-r[1]*e-r[5]*n-r[9]*i,r[14]+=i-r[2]*e-r[6]*n-r[10]*i}this.matrixWorldNeedsUpdate=!0}updateMatrixWorld(t){this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||t)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,t=!0);let e=this.children;for(let n=0,i=e.length;n<i;n++)e[n].updateMatrixWorld(t)}updateWorldMatrix(t,e,n=!1){let i=this.parent;if(t===!0&&i!==null&&i.updateWorldMatrix(!0,!1)===!0&&(n=!0),this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||n)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,n=!0),e===!0){let r=this.children;for(let o=0,a=r.length;o<a;o++)r[o].updateWorldMatrix(!1,!0,n)}return n}toJSON(t){let e=t===void 0||typeof t=="string",n={};e&&(t={geometries:{},materials:{},textures:{},images:{},shapes:{},skeletons:{},animations:{},nodes:{}},n.metadata={version:4.7,type:"Object",generator:"Object3D.toJSON"});let i={};i.uuid=this.uuid,i.type=this.type,i.name=this.name,i.castShadow=this.castShadow,i.receiveShadow=this.receiveShadow,i.visible=this.visible,i.frustumCulled=this.frustumCulled,i.renderOrder=this.renderOrder,i.static=this.static,i.matrixAutoUpdate=this.matrixAutoUpdate,i.matrixWorldAutoUpdate=this.matrixWorldAutoUpdate,Object.keys(this.userData).length>0&&(i.userData=this.userData),i.layers=this.layers.mask,i.matrix=this.matrix.toArray(),i.up=this.up.toArray(),this.pivot!==null&&(i.pivot=this.pivot.toArray()),this.morphTargetDictionary!==void 0&&(i.morphTargetDictionary=Object.assign({},this.morphTargetDictionary)),this.morphTargetInfluences!==void 0&&(i.morphTargetInfluences=this.morphTargetInfluences.slice()),this.isMesh&&(i.count=this.count),this.isInstancedMesh&&(i.type="InstancedMesh",i.instanceMatrix=this.instanceMatrix.toJSON(),this.instanceColor!==null&&(i.instanceColor=this.instanceColor.toJSON()),this.morphTexture!==null&&(i.morphTexture=this.morphTexture.toJSON(t))),this.isBatchedMesh&&(i.type="BatchedMesh",i.perObjectFrustumCulled=this.perObjectFrustumCulled,i.sortObjects=this.sortObjects,i.drawRanges=this._drawRanges,i.reservedRanges=this._reservedRanges,i.geometryInfo=this._geometryInfo.map(a=>({...a,boundingBox:a.boundingBox?a.boundingBox.toJSON():void 0,boundingSphere:a.boundingSphere?a.boundingSphere.toJSON():void 0})),i.instanceInfo=this._instanceInfo.map(a=>({...a})),i.availableInstanceIds=this._availableInstanceIds.slice(),i.availableGeometryIds=this._availableGeometryIds.slice(),i.nextIndexStart=this._nextIndexStart,i.nextVertexStart=this._nextVertexStart,i.geometryCount=this._geometryCount,i.maxInstanceCount=this._maxInstanceCount,i.maxVertexCount=this._maxVertexCount,i.maxIndexCount=this._maxIndexCount,i.geometryInitialized=this._geometryInitialized,i.matricesTexture=this._matricesTexture.toJSON(t),i.indirectTexture=this._indirectTexture.toJSON(t),this._colorsTexture!==null&&(i.colorsTexture=this._colorsTexture.toJSON(t)),this.boundingSphere!==null&&(i.boundingSphere=this.boundingSphere.toJSON()),this.boundingBox!==null&&(i.boundingBox=this.boundingBox.toJSON()));function r(a,l){return a[l.uuid]===void 0&&(a[l.uuid]=l.toJSON(t)),l.uuid}if(this.isScene)this.background&&(this.background.isColor?i.background=this.background.toJSON():this.background.isTexture&&(i.background=this.background.toJSON(t).uuid)),this.environment&&this.environment.isTexture&&this.environment.isRenderTargetTexture!==!0&&(i.environment=this.environment.toJSON(t).uuid);else if(this.isMesh||this.isLine||this.isPoints){i.geometry=r(t.geometries,this.geometry);let a=this.geometry.parameters;if(a!==void 0&&a.shapes!==void 0){let l=a.shapes;if(Array.isArray(l))for(let c=0,u=l.length;c<u;c++){let f=l[c];r(t.shapes,f)}else r(t.shapes,l)}}if(this.isSkinnedMesh&&(i.bindMode=this.bindMode,i.bindMatrix=this.bindMatrix.toArray(),this.skeleton!==void 0&&(r(t.skeletons,this.skeleton),i.skeleton=this.skeleton.uuid)),this.material!==void 0)if(Array.isArray(this.material)){let a=[];for(let l=0,c=this.material.length;l<c;l++)a.push(r(t.materials,this.material[l]));i.material=a}else i.material=r(t.materials,this.material);if(this.children.length>0){i.children=[];for(let a=0;a<this.children.length;a++)i.children.push(this.children[a].toJSON(t).object)}if(this.animations.length>0){i.animations=[];for(let a=0;a<this.animations.length;a++){let l=this.animations[a];i.animations.push(r(t.animations,l))}}if(e){let a=o(t.geometries),l=o(t.materials),c=o(t.textures),u=o(t.images),f=o(t.shapes),h=o(t.skeletons),d=o(t.animations),g=o(t.nodes);a.length>0&&(n.geometries=a),l.length>0&&(n.materials=l),c.length>0&&(n.textures=c),u.length>0&&(n.images=u),f.length>0&&(n.shapes=f),h.length>0&&(n.skeletons=h),d.length>0&&(n.animations=d),g.length>0&&(n.nodes=g)}return n.object=i,n;function o(a){let l=[];for(let c in a){let u=a[c];delete u.metadata,l.push(u)}return l}}clone(t){return new this.constructor().copy(this,t)}copy(t,e=!0){if(this.name=t.name,this.up.copy(t.up),this.position.copy(t.position),this.rotation.order=t.rotation.order,this.quaternion.copy(t.quaternion),this.scale.copy(t.scale),this.pivot=t.pivot!==null?t.pivot.clone():null,this.matrix.copy(t.matrix),this.matrixWorld.copy(t.matrixWorld),this.matrixAutoUpdate=t.matrixAutoUpdate,this.matrixWorldAutoUpdate=t.matrixWorldAutoUpdate,this.matrixWorldNeedsUpdate=t.matrixWorldNeedsUpdate,this.layers.mask=t.layers.mask,this.visible=t.visible,this.castShadow=t.castShadow,this.receiveShadow=t.receiveShadow,this.frustumCulled=t.frustumCulled,this.renderOrder=t.renderOrder,this.static=t.static,this.animations=t.animations.slice(),this.userData=JSON.parse(JSON.stringify(t.userData)),e===!0)for(let n=0;n<t.children.length;n++){let i=t.children[n];this.add(i.clone())}return this}dispose(){this.dispatchEvent({type:"dispose"})}static get DEFAULT_MATRIX_AUTO_UPDATE(){return Si('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),Th}static set DEFAULT_MATRIX_AUTO_UPDATE(t){Si('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),Th=t}static get DEFAULT_MATRIX_WORLD_AUTO_UPDATE(){return Si('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),Eh}static set DEFAULT_MATRIX_WORLD_AUTO_UPDATE(t){Si('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),Eh=t}};je.DEFAULT_UP=new D(0,1,0);var yn=class extends je{constructor(){super(),this.isGroup=!0,this.type="Group"}},ny={type:"move"},oo=class{constructor(){this._targetRay=null,this._grip=null,this._hand=null}getHandSpace(){return this._hand===null&&(this._hand=new yn,this._hand.matrixAutoUpdate=!1,this._hand.visible=!1,this._hand.joints={},this._hand.inputState={pinching:!1}),this._hand}getTargetRaySpace(){return this._targetRay===null&&(this._targetRay=new yn,this._targetRay.matrixAutoUpdate=!1,this._targetRay.visible=!1,this._targetRay.hasLinearVelocity=!1,this._targetRay.linearVelocity=new D,this._targetRay.hasAngularVelocity=!1,this._targetRay.angularVelocity=new D),this._targetRay}getGripSpace(){return this._grip===null&&(this._grip=new yn,this._grip.matrixAutoUpdate=!1,this._grip.visible=!1,this._grip.hasLinearVelocity=!1,this._grip.linearVelocity=new D,this._grip.hasAngularVelocity=!1,this._grip.angularVelocity=new D,this._grip.eventsEnabled=!1),this._grip}dispatchEvent(t){return this._targetRay!==null&&this._targetRay.dispatchEvent(t),this._grip!==null&&this._grip.dispatchEvent(t),this._hand!==null&&this._hand.dispatchEvent(t),this}connect(t){if(t&&t.hand){let e=this._hand;if(e)for(let n of t.hand.values())this._getHandJoint(e,n)}return this.dispatchEvent({type:"connected",data:t}),this}disconnect(t){return this.dispatchEvent({type:"disconnected",data:t}),this._targetRay!==null&&(this._targetRay.visible=!1),this._grip!==null&&(this._grip.visible=!1),this._hand!==null&&(this._hand.visible=!1),this}update(t,e,n){let i=null,r=null,o=null,a=this._targetRay,l=this._grip,c=this._hand;if(t&&e.session.visibilityState!=="visible-blurred"){if(c&&t.hand){o=!0;for(let x of t.hand.values()){let p=e.getJointPose(x,n),m=this._getHandJoint(c,x);p!==null&&(m.matrix.fromArray(p.transform.matrix),m.matrix.decompose(m.position,m.quaternion,m.scale),m.matrixWorldNeedsUpdate=!0,m.jointRadius=p.radius),m.visible=p!==null}let u=c.joints["index-finger-tip"],f=c.joints["thumb-tip"],h=u.position.distanceTo(f.position),d=.02,g=.005;c.inputState.pinching&&h>d+g?(c.inputState.pinching=!1,this.dispatchEvent({type:"pinchend",handedness:t.handedness,target:this})):!c.inputState.pinching&&h<=d-g&&(c.inputState.pinching=!0,this.dispatchEvent({type:"pinchstart",handedness:t.handedness,target:this}))}else l!==null&&t.gripSpace&&(r=e.getPose(t.gripSpace,n),r!==null&&(l.matrix.fromArray(r.transform.matrix),l.matrix.decompose(l.position,l.quaternion,l.scale),l.matrixWorldNeedsUpdate=!0,r.linearVelocity?(l.hasLinearVelocity=!0,l.linearVelocity.copy(r.linearVelocity)):l.hasLinearVelocity=!1,r.angularVelocity?(l.hasAngularVelocity=!0,l.angularVelocity.copy(r.angularVelocity)):l.hasAngularVelocity=!1,l.eventsEnabled&&l.dispatchEvent({type:"gripUpdated",data:t,target:this})));a!==null&&(i=e.getPose(t.targetRaySpace,n),i===null&&r!==null&&(i=r),i!==null&&(a.matrix.fromArray(i.transform.matrix),a.matrix.decompose(a.position,a.quaternion,a.scale),a.matrixWorldNeedsUpdate=!0,i.linearVelocity?(a.hasLinearVelocity=!0,a.linearVelocity.copy(i.linearVelocity)):a.hasLinearVelocity=!1,i.angularVelocity?(a.hasAngularVelocity=!0,a.angularVelocity.copy(i.angularVelocity)):a.hasAngularVelocity=!1,this.dispatchEvent(ny)))}return a!==null&&(a.visible=i!==null),l!==null&&(l.visible=r!==null),c!==null&&(c.visible=o!==null),this}_getHandJoint(t,e){if(t.joints[e.jointName]===void 0){let n=new yn;n.matrixAutoUpdate=!1,n.visible=!1,t.joints[e.jointName]=n,t.add(n)}return t.joints[e.jointName]}},tg={aliceblue:15792383,antiquewhite:16444375,aqua:65535,aquamarine:8388564,azure:15794175,beige:16119260,bisque:16770244,black:0,blanchedalmond:16772045,blue:255,blueviolet:9055202,brown:10824234,burlywood:14596231,cadetblue:6266528,chartreuse:8388352,chocolate:13789470,coral:16744272,cornflowerblue:6591981,cornsilk:16775388,crimson:14423100,cyan:65535,darkblue:139,darkcyan:35723,darkgoldenrod:12092939,darkgray:11119017,darkgreen:25600,darkgrey:11119017,darkkhaki:12433259,darkmagenta:9109643,darkolivegreen:5597999,darkorange:16747520,darkorchid:10040012,darkred:9109504,darksalmon:15308410,darkseagreen:9419919,darkslateblue:4734347,darkslategray:3100495,darkslategrey:3100495,darkturquoise:52945,darkviolet:9699539,deeppink:16716947,deepskyblue:49151,dimgray:6908265,dimgrey:6908265,dodgerblue:2003199,firebrick:11674146,floralwhite:16775920,forestgreen:2263842,fuchsia:16711935,gainsboro:14474460,ghostwhite:16316671,gold:16766720,goldenrod:14329120,gray:8421504,green:32768,greenyellow:11403055,grey:8421504,honeydew:15794160,hotpink:16738740,indianred:13458524,indigo:4915330,ivory:16777200,khaki:15787660,lavender:15132410,lavenderblush:16773365,lawngreen:8190976,lemonchiffon:16775885,lightblue:11393254,lightcoral:15761536,lightcyan:14745599,lightgoldenrodyellow:16448210,lightgray:13882323,lightgreen:9498256,lightgrey:13882323,lightpink:16758465,lightsalmon:16752762,lightseagreen:2142890,lightskyblue:8900346,lightslategray:7833753,lightslategrey:7833753,lightsteelblue:11584734,lightyellow:16777184,lime:65280,limegreen:3329330,linen:16445670,magenta:16711935,maroon:8388608,mediumaquamarine:6737322,mediumblue:205,mediumorchid:12211667,mediumpurple:9662683,mediumseagreen:3978097,mediumslateblue:8087790,mediumspringgreen:64154,mediumturquoise:4772300,mediumvioletred:13047173,midnightblue:1644912,mintcream:16121850,mistyrose:16770273,moccasin:16770229,navajowhite:16768685,navy:128,oldlace:16643558,olive:8421376,olivedrab:7048739,orange:16753920,orangered:16729344,orchid:14315734,palegoldenrod:15657130,palegreen:10025880,paleturquoise:11529966,palevioletred:14381203,papayawhip:16773077,peachpuff:16767673,peru:13468991,pink:16761035,plum:14524637,powderblue:11591910,purple:8388736,rebeccapurple:6697881,red:16711680,rosybrown:12357519,royalblue:4286945,saddlebrown:9127187,salmon:16416882,sandybrown:16032864,seagreen:3050327,seashell:16774638,sienna:10506797,silver:12632256,skyblue:8900331,slateblue:6970061,slategray:7372944,slategrey:7372944,snow:16775930,springgreen:65407,steelblue:4620980,tan:13808780,teal:32896,thistle:14204888,tomato:16737095,turquoise:4251856,violet:15631086,wheat:16113331,white:16777215,whitesmoke:16119285,yellow:16776960,yellowgreen:10145074},Ci={h:0,s:0,l:0},ir={h:0,s:0,l:0};function Ah(s,t,e){return e<0&&(e+=1),e>1&&(e-=1),e<1/6?s+(t-s)*6*e:e<1/2?t:e<2/3?s+(t-s)*6*(2/3-e):s}var Ot=class{constructor(t,e,n){return this.isColor=!0,this.r=1,this.g=1,this.b=1,this.set(t,e,n)}set(t,e,n){if(e===void 0&&n===void 0){let i=t;i&&i.isColor?this.copy(i):typeof i=="number"?this.setHex(i):typeof i=="string"&&this.setStyle(i)}else this.setRGB(t,e,n);return this}setScalar(t){return this.r=t,this.g=t,this.b=t,this}setHex(t,e=gn){return t=Math.floor(t),this.r=(t>>16&255)/255,this.g=(t>>8&255)/255,this.b=(t&255)/255,oe.colorSpaceToWorking(this,e),this}setRGB(t,e,n,i=oe.workingColorSpace){return this.r=t,this.g=e,this.b=n,oe.colorSpaceToWorking(this,i),this}setHSL(t,e,n,i=oe.workingColorSpace){if(t=If(t,1),e=$t(e,0,1),n=$t(n,0,1),e===0)this.r=this.g=this.b=n;else{let r=n<=.5?n*(1+e):n+e-n*e,o=2*n-r;this.r=Ah(o,r,t+1/3),this.g=Ah(o,r,t),this.b=Ah(o,r,t-1/3)}return oe.colorSpaceToWorking(this,i),this}setStyle(t,e=gn){function n(r){r!==void 0&&parseFloat(r)<1&&Ft("Color: Alpha component of "+t+" will be ignored.")}let i;if(i=/^(\w+)\(([^\)]*)\)/.exec(t)){let r,o=i[1],a=i[2];switch(o){case"rgb":case"rgba":if(r=/^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(a))return n(r[4]),this.setRGB(Math.min(255,parseInt(r[1],10))/255,Math.min(255,parseInt(r[2],10))/255,Math.min(255,parseInt(r[3],10))/255,e);if(r=/^\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(a))return n(r[4]),this.setRGB(Math.min(100,parseFloat(r[1]))/100,Math.min(100,parseFloat(r[2]))/100,Math.min(100,parseFloat(r[3]))/100,e);break;case"hsl":case"hsla":if(r=/^\s*([+-]?(?:\d+(?:\.\d+)?|\.\d+))\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(a))return n(r[4]),this.setHSL(parseFloat(r[1])/360,parseFloat(r[2])/100,parseFloat(r[3])/100,e);break;default:Ft("Color: Unknown color model "+t)}}else if(i=/^\#([A-Fa-f\d]+)$/.exec(t)){let r=i[1],o=r.length;if(o===3)return this.setRGB(parseInt(r.charAt(0),16)/15,parseInt(r.charAt(1),16)/15,parseInt(r.charAt(2),16)/15,e);if(o===6)return this.setHex(parseInt(r,16),e);Ft("Color: Invalid hex color "+t)}else if(t&&t.length>0)return this.setColorName(t,e);return this}setColorName(t,e=gn){let n=tg[t.toLowerCase()];return n!==void 0?this.setHex(n,e):Ft("Color: Unknown color "+t),this}clone(){return new this.constructor(this.r,this.g,this.b)}copy(t){return this.r=t.r,this.g=t.g,this.b=t.b,this}copySRGBToLinear(t){return this.r=fs(t.r),this.g=fs(t.g),this.b=fs(t.b),this}copyLinearToSRGB(t){return this.r=Qr(t.r),this.g=Qr(t.g),this.b=Qr(t.b),this}convertSRGBToLinear(){return this.copySRGBToLinear(this),this}convertLinearToSRGB(){return this.copyLinearToSRGB(this),this}getHex(t=gn){return oe.workingToColorSpace(Dn.copy(this),t),Math.round($t(Dn.r*255,0,255))*65536+Math.round($t(Dn.g*255,0,255))*256+Math.round($t(Dn.b*255,0,255))}getHexString(t=gn){return("000000"+this.getHex(t).toString(16)).slice(-6)}getHSL(t,e=oe.workingColorSpace){oe.workingToColorSpace(Dn.copy(this),e);let n=Dn.r,i=Dn.g,r=Dn.b,o=Math.max(n,i,r),a=Math.min(n,i,r),l,c,u=(a+o)/2;if(a===o)l=0,c=0;else{let f=o-a;switch(c=u<=.5?f/(o+a):f/(2-o-a),o){case n:l=(i-r)/f+(i<r?6:0);break;case i:l=(r-n)/f+2;break;case r:l=(n-i)/f+4;break}l/=6}return t.h=l,t.s=c,t.l=u,t}getRGB(t,e=oe.workingColorSpace){return oe.workingToColorSpace(Dn.copy(this),e),t.r=Dn.r,t.g=Dn.g,t.b=Dn.b,t}getStyle(t=gn){oe.workingToColorSpace(Dn.copy(this),t);let e=Dn.r,n=Dn.g,i=Dn.b;return t!==gn?`color(${t} ${e.toFixed(3)} ${n.toFixed(3)} ${i.toFixed(3)})`:`rgb(${Math.round(e*255)},${Math.round(n*255)},${Math.round(i*255)})`}offsetHSL(t,e,n){return this.getHSL(Ci),this.setHSL(Ci.h+t,Ci.s+e,Ci.l+n)}add(t){return this.r+=t.r,this.g+=t.g,this.b+=t.b,this}addColors(t,e){return this.r=t.r+e.r,this.g=t.g+e.g,this.b=t.b+e.b,this}addScalar(t){return this.r+=t,this.g+=t,this.b+=t,this}sub(t){return this.r=Math.max(0,this.r-t.r),this.g=Math.max(0,this.g-t.g),this.b=Math.max(0,this.b-t.b),this}multiply(t){return this.r*=t.r,this.g*=t.g,this.b*=t.b,this}multiplyScalar(t){return this.r*=t,this.g*=t,this.b*=t,this}lerp(t,e){return this.r+=(t.r-this.r)*e,this.g+=(t.g-this.g)*e,this.b+=(t.b-this.b)*e,this}lerpColors(t,e,n){return this.r=t.r+(e.r-t.r)*n,this.g=t.g+(e.g-t.g)*n,this.b=t.b+(e.b-t.b)*n,this}lerpHSL(t,e){this.getHSL(Ci),t.getHSL(ir),Ci.s===0&&(Ci.h=ir.h),ir.s===0&&(ir.h=Ci.h);let n=fa(Ci.h,ir.h,e),i=fa(Ci.s,ir.s,e),r=fa(Ci.l,ir.l,e);return this.setHSL(n,i,r),this}setFromVector3(t){return this.r=t.x,this.g=t.y,this.b=t.z,this}applyMatrix3(t){let e=this.r,n=this.g,i=this.b,r=t.elements;return this.r=r[0]*e+r[3]*n+r[6]*i,this.g=r[1]*e+r[4]*n+r[7]*i,this.b=r[2]*e+r[5]*n+r[8]*i,this}equals(t){return t.r===this.r&&t.g===this.g&&t.b===this.b}fromArray(t,e=0){return this.r=t[e],this.g=t[e+1],this.b=t[e+2],this}toArray(t=[],e=0){return t[e]=this.r,t[e+1]=this.g,t[e+2]=this.b,t}fromBufferAttribute(t,e){return this.r=t.getX(e),this.g=t.getY(e),this.b=t.getZ(e),this}toJSON(){return this.getHex()}*[Symbol.iterator](){yield this.r,yield this.g,yield this.b}},Dn=new Ot;Ot.NAMES=tg;var Os=class extends je{constructor(){super(),this.isScene=!0,this.type="Scene",this.background=null,this.environment=null,this.fog=null,this.backgroundBlurriness=0,this.backgroundIntensity=1,this.backgroundRotation=new ci,this.environmentIntensity=1,this.environmentRotation=new ci,this.overrideMaterial=null,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}copy(t,e){return super.copy(t,e),this.background=t.background!==null?t.background.clone():null,this.environment=t.environment!==null?t.environment.clone():null,this.fog=t.fog!==null?t.fog.clone():null,this.backgroundBlurriness=t.backgroundBlurriness,this.backgroundIntensity=t.backgroundIntensity,this.backgroundRotation.copy(t.backgroundRotation),this.environmentIntensity=t.environmentIntensity,this.environmentRotation.copy(t.environmentRotation),this.overrideMaterial=t.overrideMaterial!==null?t.overrideMaterial.clone():null,this.matrixAutoUpdate=t.matrixAutoUpdate,this}toJSON(t){let e=super.toJSON(t);return this.fog!==null&&(e.object.fog=this.fog.toJSON()),e.object.backgroundBlurriness=this.backgroundBlurriness,e.object.backgroundIntensity=this.backgroundIntensity,e.object.backgroundRotation=this.backgroundRotation.toArray(),e.object.environmentIntensity=this.environmentIntensity,e.object.environmentRotation=this.environmentRotation.toArray(),e}},Pi=new D,as=new D,Rh=new D,ls=new D,Vr=new D,Hr=new D,Vp=new D,Ch=new D,Ph=new D,Ih=new D,Lh=new ce,Nh=new ce,Dh=new ce,ui=class s{constructor(t=new D,e=new D,n=new D){this.a=t,this.b=e,this.c=n}static getNormal(t,e,n,i){i.subVectors(n,e),Pi.subVectors(t,e),i.cross(Pi);let r=i.lengthSq();return r>0?i.multiplyScalar(1/Math.sqrt(r)):i.set(0,0,0)}static getBarycoord(t,e,n,i,r){Pi.subVectors(i,e),as.subVectors(n,e),Rh.subVectors(t,e);let o=Pi.dot(Pi),a=Pi.dot(as),l=Pi.dot(Rh),c=as.dot(as),u=as.dot(Rh),f=o*c-a*a;if(f===0)return r.set(0,0,0),null;let h=1/f,d=(c*l-a*u)*h,g=(o*u-a*l)*h;return r.set(1-d-g,g,d)}static containsPoint(t,e,n,i){return this.getBarycoord(t,e,n,i,ls)===null?!1:ls.x>=0&&ls.y>=0&&ls.x+ls.y<=1}static getInterpolation(t,e,n,i,r,o,a,l){return this.getBarycoord(t,e,n,i,ls)===null?(l.x=0,l.y=0,"z"in l&&(l.z=0),"w"in l&&(l.w=0),null):(l.setScalar(0),l.addScaledVector(r,ls.x),l.addScaledVector(o,ls.y),l.addScaledVector(a,ls.z),l)}static getInterpolatedAttribute(t,e,n,i,r,o){return Lh.setScalar(0),Nh.setScalar(0),Dh.setScalar(0),Lh.fromBufferAttribute(t,e),Nh.fromBufferAttribute(t,n),Dh.fromBufferAttribute(t,i),o.setScalar(0),o.addScaledVector(Lh,r.x),o.addScaledVector(Nh,r.y),o.addScaledVector(Dh,r.z),o}static isFrontFacing(t,e,n,i){return Pi.subVectors(n,e),as.subVectors(t,e),Pi.cross(as).dot(i)<0}set(t,e,n){return this.a.copy(t),this.b.copy(e),this.c.copy(n),this}setFromPointsAndIndices(t,e,n,i){return this.a.copy(t[e]),this.b.copy(t[n]),this.c.copy(t[i]),this}setFromAttributeAndIndices(t,e,n,i){return this.a.fromBufferAttribute(t,e),this.b.fromBufferAttribute(t,n),this.c.fromBufferAttribute(t,i),this}clone(){return new this.constructor().copy(this)}copy(t){return this.a.copy(t.a),this.b.copy(t.b),this.c.copy(t.c),this}getArea(){return Pi.subVectors(this.c,this.b),as.subVectors(this.a,this.b),Pi.cross(as).length()*.5}getMidpoint(t){return t.addVectors(this.a,this.b).add(this.c).multiplyScalar(1/3)}getNormal(t){return s.getNormal(this.a,this.b,this.c,t)}getPlane(t){return t.setFromCoplanarPoints(this.a,this.b,this.c)}getBarycoord(t,e){return s.getBarycoord(t,this.a,this.b,this.c,e)}getInterpolation(t,e,n,i,r){return s.getInterpolation(t,this.a,this.b,this.c,e,n,i,r)}containsPoint(t){return s.containsPoint(t,this.a,this.b,this.c)}isFrontFacing(t){return s.isFrontFacing(this.a,this.b,this.c,t)}intersectsBox(t){return t.intersectsTriangle(this)}closestPointToPoint(t,e){let n=this.a,i=this.b,r=this.c,o,a;Vr.subVectors(i,n),Hr.subVectors(r,n),Ch.subVectors(t,n);let l=Vr.dot(Ch),c=Hr.dot(Ch);if(l<=0&&c<=0)return e.copy(n);Ph.subVectors(t,i);let u=Vr.dot(Ph),f=Hr.dot(Ph);if(u>=0&&f<=u)return e.copy(i);let h=l*f-u*c;if(h<=0&&l>=0&&u<=0&&l-u>0)return o=l/(l-u),e.copy(n).addScaledVector(Vr,o);Ih.subVectors(t,r);let d=Vr.dot(Ih),g=Hr.dot(Ih);if(g>=0&&d<=g)return e.copy(r);let x=d*c-l*g;if(x<=0&&c>=0&&g<=0)return a=c/(c-g),e.copy(n).addScaledVector(Hr,a);let p=u*g-d*f;if(p<=0&&f-u>=0&&d-g>=0)return Vp.subVectors(r,i),a=(f-u)/(f-u+(d-g)),e.copy(i).addScaledVector(Vp,a);let m=1/(p+x+h);return o=x*m,a=h*m,e.copy(n).addScaledVector(Vr,o).addScaledVector(Hr,a)}equals(t){return t.a.equals(this.a)&&t.b.equals(this.b)&&t.c.equals(this.c)}},ye=class{constructor(t=new D(1/0,1/0,1/0),e=new D(-1/0,-1/0,-1/0)){this.isBox3=!0,this.min=t,this.max=e}set(t,e){return this.min.copy(t),this.max.copy(e),this}setFromArray(t){this.makeEmpty();for(let e=0,n=t.length;e<n;e+=3)this.expandByPoint(Ii.fromArray(t,e));return this}setFromBufferAttribute(t){this.makeEmpty();for(let e=0,n=t.count;e<n;e++)this.expandByPoint(Ii.fromBufferAttribute(t,e));return this}setFromPoints(t){this.makeEmpty();for(let e=0,n=t.length;e<n;e++)this.expandByPoint(t[e]);return this}setFromCenterAndSize(t,e){let n=Ii.copy(e).multiplyScalar(.5);return this.min.copy(t).sub(n),this.max.copy(t).add(n),this}setFromObject(t,e=!1){return this.makeEmpty(),this.expandByObject(t,e)}clone(){return new this.constructor().copy(this)}copy(t){return this.min.copy(t.min),this.max.copy(t.max),this}makeEmpty(){return this.min.x=this.min.y=this.min.z=1/0,this.max.x=this.max.y=this.max.z=-1/0,this}isEmpty(){return this.max.x<this.min.x||this.max.y<this.min.y||this.max.z<this.min.z}getCenter(t){return this.isEmpty()?t.set(0,0,0):t.addVectors(this.min,this.max).multiplyScalar(.5)}getSize(t){return this.isEmpty()?t.set(0,0,0):t.subVectors(this.max,this.min)}expandByPoint(t){return this.min.min(t),this.max.max(t),this}expandByVector(t){return this.min.sub(t),this.max.add(t),this}expandByScalar(t){return this.min.addScalar(-t),this.max.addScalar(t),this}expandByObject(t,e=!1){t.updateWorldMatrix(!1,!1);let n=t.geometry;if(n!==void 0){let r=n.getAttribute("position");if(e===!0&&r!==void 0&&t.isInstancedMesh!==!0&&t.isBatchedMesh!==!0)for(let o=0,a=r.count;o<a;o++)t.isMesh===!0?t.getVertexPosition(o,Ii):Ii.fromBufferAttribute(r,o),Ii.applyMatrix4(t.matrixWorld),this.expandByPoint(Ii);else t.boundingBox!==void 0?(t.boundingBox===null&&t.computeBoundingBox(),Tl.copy(t.boundingBox)):(n.boundingBox===null&&n.computeBoundingBox(),Tl.copy(n.boundingBox)),Tl.applyMatrix4(t.matrixWorld),this.union(Tl)}let i=t.children;for(let r=0,o=i.length;r<o;r++)this.expandByObject(i[r],e);return this}containsPoint(t){return t.x>=this.min.x&&t.x<=this.max.x&&t.y>=this.min.y&&t.y<=this.max.y&&t.z>=this.min.z&&t.z<=this.max.z}containsBox(t){return this.min.x<=t.min.x&&t.max.x<=this.max.x&&this.min.y<=t.min.y&&t.max.y<=this.max.y&&this.min.z<=t.min.z&&t.max.z<=this.max.z}getParameter(t,e){return e.set((t.x-this.min.x)/(this.max.x-this.min.x),(t.y-this.min.y)/(this.max.y-this.min.y),(t.z-this.min.z)/(this.max.z-this.min.z))}intersectsBox(t){return t.max.x>=this.min.x&&t.min.x<=this.max.x&&t.max.y>=this.min.y&&t.min.y<=this.max.y&&t.max.z>=this.min.z&&t.min.z<=this.max.z}intersectsSphere(t){return t.isEmpty()?!1:(this.clampPoint(t.center,Ii),Ii.distanceToSquared(t.center)<=t.radius*t.radius)}intersectsPlane(t){let e,n;return t.normal.x>0?(e=t.normal.x*this.min.x,n=t.normal.x*this.max.x):(e=t.normal.x*this.max.x,n=t.normal.x*this.min.x),t.normal.y>0?(e+=t.normal.y*this.min.y,n+=t.normal.y*this.max.y):(e+=t.normal.y*this.max.y,n+=t.normal.y*this.min.y),t.normal.z>0?(e+=t.normal.z*this.min.z,n+=t.normal.z*this.max.z):(e+=t.normal.z*this.max.z,n+=t.normal.z*this.min.z),e<=-t.constant&&n>=-t.constant}intersectsTriangle(t){if(this.isEmpty()||(this.getCenter(na),El.subVectors(this.max,na),Gr.subVectors(t.a,na),Wr.subVectors(t.b,na),Xr.subVectors(t.c,na),!Uh(iy,Gr,Wr,Xr,El)))return!1;Ds.subVectors(Wr,Gr),Us.subVectors(Xr,Wr),sr.subVectors(Gr,Xr);let e=[0,-Ds.z,Ds.y,0,-Us.z,Us.y,0,-sr.z,sr.y,Ds.z,0,-Ds.x,Us.z,0,-Us.x,sr.z,0,-sr.x,-Ds.y,Ds.x,0,-Us.y,Us.x,0,-sr.y,sr.x,0];return Uh(e,Gr,Wr,Xr,El)?(Al.crossVectors(Ds,Us),e=[Al.x,Al.y,Al.z],Uh(e,Gr,Wr,Xr,El)):!1}clampPoint(t,e){return e.copy(t).clamp(this.min,this.max)}distanceToPoint(t){return this.clampPoint(t,Ii).distanceTo(t)}getBoundingSphere(t){return this.isEmpty()?t.makeEmpty():(this.getCenter(t.center),t.radius=this.getSize(Ii).length()*.5),t}intersect(t){return this.min.max(t.min),this.max.min(t.max),this.isEmpty()&&this.makeEmpty(),this}union(t){return this.min.min(t.min),this.max.max(t.max),this}applyMatrix4(t){return this.isEmpty()?this:(cs[0].set(this.min.x,this.min.y,this.min.z).applyMatrix4(t),cs[1].set(this.min.x,this.min.y,this.max.z).applyMatrix4(t),cs[2].set(this.min.x,this.max.y,this.min.z).applyMatrix4(t),cs[3].set(this.min.x,this.max.y,this.max.z).applyMatrix4(t),cs[4].set(this.max.x,this.min.y,this.min.z).applyMatrix4(t),cs[5].set(this.max.x,this.min.y,this.max.z).applyMatrix4(t),cs[6].set(this.max.x,this.max.y,this.min.z).applyMatrix4(t),cs[7].set(this.max.x,this.max.y,this.max.z).applyMatrix4(t),this.setFromPoints(cs),this)}translate(t){return this.min.add(t),this.max.add(t),this}equals(t){return t.min.equals(this.min)&&t.max.equals(this.max)}toJSON(){return{min:this.min.toArray(),max:this.max.toArray()}}fromJSON(t){return this.min.fromArray(t.min),this.max.fromArray(t.max),this}},cs=[new D,new D,new D,new D,new D,new D,new D,new D],Ii=new D,Tl=new ye,Gr=new D,Wr=new D,Xr=new D,Ds=new D,Us=new D,sr=new D,na=new D,El=new D,Al=new D,rr=new D,iy=[1,0,0,0,1,0,0,0,1];function Uh(s,t,e,n,i){for(let r=0,o=s.length-3;r<=o;r+=3){rr.fromArray(s,r);let a=i.x*Math.abs(rr.x)+i.y*Math.abs(rr.y)+i.z*Math.abs(rr.z),l=t.dot(rr),c=e.dot(rr),u=n.dot(rr);if(Math.max(-Math.max(l,c,u),Math.min(l,c,u))>a)return!1}return!0}var dn=new D,Rl=new Dt,sy=0,Ge=class extends Gi{constructor(t,e,n=!1){if(super(),Array.isArray(t))throw new TypeError("THREE.BufferAttribute: array should be a Typed Array.");this.isBufferAttribute=!0,Object.defineProperty(this,"id",{value:sy++}),this.name="",this.array=t,this.itemSize=e,this.count=t!==void 0?t.length/e:0,this.normalized=n,this.usage=Cf,this.updateRanges=[],this.gpuType=An,this.version=0,this._normalizationScale=t!==void 0?fu(t):void 0}onUploadCallback(){}set needsUpdate(t){t===!0&&this.version++}setUsage(t){return this.usage=t,this}addUpdateRange(t,e){this.updateRanges.push({start:t,count:e})}clearUpdateRanges(){this.updateRanges.length=0}copy(t){return this.name=t.name,this.array=new t.array.constructor(t.array),this.itemSize=t.itemSize,this.count=t.count,this.normalized=t.normalized,this.usage=t.usage,this.gpuType=t.gpuType,this._normalizationScale=t._normalizationScale,this}copyAt(t,e,n){t*=this.itemSize,n*=e.itemSize;for(let i=0,r=this.itemSize;i<r;i++)this.array[t+i]=e.array[n+i];return this}copyArray(t){return this.array.set(t),this}applyMatrix3(t){if(this.itemSize===2)for(let e=0,n=this.count;e<n;e++)Rl.fromBufferAttribute(this,e),Rl.applyMatrix3(t),this.setXY(e,Rl.x,Rl.y);else if(this.itemSize===3)for(let e=0,n=this.count;e<n;e++)dn.fromBufferAttribute(this,e),dn.applyMatrix3(t),this.setXYZ(e,dn.x,dn.y,dn.z);return this}applyMatrix4(t){for(let e=0,n=this.count;e<n;e++)dn.fromBufferAttribute(this,e),dn.applyMatrix4(t),this.setXYZ(e,dn.x,dn.y,dn.z);return this}applyNormalMatrix(t){for(let e=0,n=this.count;e<n;e++)dn.fromBufferAttribute(this,e),dn.applyNormalMatrix(t),this.setXYZ(e,dn.x,dn.y,dn.z);return this}transformDirection(t){for(let e=0,n=this.count;e<n;e++)dn.fromBufferAttribute(this,e),dn.transformDirection(t),this.setXYZ(e,dn.x,dn.y,dn.z);return this}set(t,e=0){return this.array.set(t,e),this}getComponent(t,e){let n=this.array[t*this.itemSize+e];return this.normalized&&(n=this._denormalize(n)),n}setComponent(t,e,n){return this.normalized&&(n=this._normalize(n)),this.array[t*this.itemSize+e]=n,this}getX(t){let e=this.array[t*this.itemSize];return this.normalized&&(e=this._denormalize(e)),e}setX(t,e){return this.normalized&&(e=this._normalize(e)),this.array[t*this.itemSize]=e,this}getY(t){let e=this.array[t*this.itemSize+1];return this.normalized&&(e=this._denormalize(e)),e}setY(t,e){return this.normalized&&(e=this._normalize(e)),this.array[t*this.itemSize+1]=e,this}getZ(t){let e=this.array[t*this.itemSize+2];return this.normalized&&(e=this._denormalize(e)),e}setZ(t,e){return this.normalized&&(e=this._normalize(e)),this.array[t*this.itemSize+2]=e,this}getW(t){let e=this.array[t*this.itemSize+3];return this.normalized&&(e=this._denormalize(e)),e}setW(t,e){return this.normalized&&(e=this._normalize(e)),this.array[t*this.itemSize+3]=e,this}setXY(t,e,n){return t*=this.itemSize,this.normalized&&(e=this._normalize(e),n=this._normalize(n)),this.array[t+0]=e,this.array[t+1]=n,this}setXYZ(t,e,n,i){return t*=this.itemSize,this.normalized&&(e=this._normalize(e),n=this._normalize(n),i=this._normalize(i)),this.array[t+0]=e,this.array[t+1]=n,this.array[t+2]=i,this}setXYZW(t,e,n,i,r){return t*=this.itemSize,this.normalized&&(e=this._normalize(e),n=this._normalize(n),i=this._normalize(i),r=this._normalize(r)),this.array[t+0]=e,this.array[t+1]=n,this.array[t+2]=i,this.array[t+3]=r,this}onUpload(t){return this.onUploadCallback=t,this}clone(){return new this.constructor(this.array,this.itemSize).copy(this)}toJSON(){let t={itemSize:this.itemSize,type:this.array.constructor.name,array:Array.from(this.array),normalized:this.normalized};return t.name=this.name,t.usage=this.usage,t.gpuType=this.gpuType,t}dispose(){this.dispatchEvent({type:"dispose"})}_denormalize(t){let e=this._normalizationScale;return e!==void 0?Math.max(t/e,-1):Lf(t,this.array)}_normalize(t){let e=this._normalizationScale;return e!==void 0?Math.round(t*e):Nf(t,this.array)}};var ao=class extends Ge{constructor(t,e,n){super(new Uint16Array(t),e,n)}};var lo=class extends Ge{constructor(t,e,n){super(new Uint32Array(t),e,n)}};var jt=class extends Ge{constructor(t,e,n){super(new Float32Array(t),e,n)}},ry=new ye,ia=new D,Fh=new D,Tn=class{constructor(t=new D,e=-1){this.isSphere=!0,this.center=t,this.radius=e}set(t,e){return this.center.copy(t),this.radius=e,this}setFromPoints(t,e){let n=this.center;e!==void 0?n.copy(e):ry.setFromPoints(t).getCenter(n);let i=0;for(let r=0,o=t.length;r<o;r++)i=Math.max(i,n.distanceToSquared(t[r]));return this.radius=Math.sqrt(i),this}copy(t){return this.center.copy(t.center),this.radius=t.radius,this}isEmpty(){return this.radius<0}makeEmpty(){return this.center.set(0,0,0),this.radius=-1,this}containsPoint(t){return this.radius>=0&&t.distanceToSquared(this.center)<=this.radius*this.radius}distanceToPoint(t){return t.distanceTo(this.center)-this.radius}intersectsSphere(t){if(this.isEmpty()||t.isEmpty())return!1;let e=this.radius+t.radius;return t.center.distanceToSquared(this.center)<=e*e}intersectsBox(t){return t.intersectsSphere(this)}intersectsPlane(t){return Math.abs(t.distanceToPoint(this.center))<=this.radius}clampPoint(t,e){let n=this.center.distanceToSquared(t);return e.copy(t),n>this.radius*this.radius&&(e.sub(this.center).normalize(),e.multiplyScalar(this.radius).add(this.center)),e}getBoundingBox(t){return this.isEmpty()?(t.makeEmpty(),t):(t.set(this.center,this.center),t.expandByScalar(this.radius),t)}applyMatrix4(t){return this.center.applyMatrix4(t),this.radius=this.radius*t.getMaxScaleOnAxis(),this}translate(t){return this.center.add(t),this}expandByPoint(t){if(this.isEmpty())return this.center.copy(t),this.radius=0,this;ia.subVectors(t,this.center);let e=ia.lengthSq();if(e>this.radius*this.radius){let n=Math.sqrt(e),i=(n-this.radius)*.5;this.center.addScaledVector(ia,i/n),this.radius+=i}return this}union(t){return t.isEmpty()?this:this.isEmpty()?(this.copy(t),this):(this.center.equals(t.center)===!0?this.radius=Math.max(this.radius,t.radius):(Fh.subVectors(t.center,this.center).setLength(t.radius),this.expandByPoint(ia.copy(t.center).add(Fh)),this.expandByPoint(ia.copy(t.center).sub(Fh))),this)}equals(t){return t.center.equals(this.center)&&t.radius===this.radius}clone(){return new this.constructor().copy(this)}toJSON(){return{radius:this.radius,center:this.center.toArray()}}fromJSON(t){return this.radius=t.radius,this.center.fromArray(t.center),this}},oy=0,yi=new wt,Bh=new je,qr=new D,li=new ye,sa=new ye,zi=new D,Cl=new D,Pl=new D,Pe=class s extends Gi{constructor(){super(),this.isBufferGeometry=!0,Object.defineProperty(this,"id",{value:oy++}),this.uuid=Zi(),this.name="",this.type="BufferGeometry",this.index=null,this.indirect=null,this.indirectOffset=0,this.attributes={},this.morphAttributes={},this.morphTargetsRelative=!1,this.groups=[],this.boundingBox=null,this.boundingSphere=null,this.drawRange={start:0,count:1/0},this.userData={},this._transformed=!1}getIndex(){return this.index}setIndex(t){return Array.isArray(t)?this.index=new(Cx(t)?lo:ao)(t,1):this.index=t,this}setIndirect(t,e=0){return this.indirect=t,this.indirectOffset=e,this}getIndirect(){return this.indirect}getAttribute(t){return this.attributes[t]}setAttribute(t,e){return this.attributes[t]=e,this}deleteAttribute(t){return delete this.attributes[t],this}hasAttribute(t){return this.attributes[t]!==void 0}addGroup(t,e,n=0){this.groups.push({start:t,count:e,materialIndex:n})}clearGroups(){this.groups=[]}setDrawRange(t,e){this.drawRange.start=t,this.drawRange.count=e}applyMatrix4(t){let e=this.attributes.position;e!==void 0&&(e.applyMatrix4(t),e.needsUpdate=!0);let n=this.attributes.normal;if(n!==void 0){let r=new Yt().getNormalMatrix(t);n.applyNormalMatrix(r),n.needsUpdate=!0}let i=this.attributes.tangent;return i!==void 0&&(i.transformDirection(t),i.needsUpdate=!0),this.boundingBox!==null&&this.computeBoundingBox(),this.boundingSphere!==null&&this.computeBoundingSphere(),this._transformed=!0,this}applyQuaternion(t){return yi.makeRotationFromQuaternion(t),this.applyMatrix4(yi),this}rotateX(t){return yi.makeRotationX(t),this.applyMatrix4(yi),this}rotateY(t){return yi.makeRotationY(t),this.applyMatrix4(yi),this}rotateZ(t){return yi.makeRotationZ(t),this.applyMatrix4(yi),this}translate(t,e,n){return yi.makeTranslation(t,e,n),this.applyMatrix4(yi),this}scale(t,e,n){return yi.makeScale(t,e,n),this.applyMatrix4(yi),this}lookAt(t){return Bh.lookAt(t),Bh.updateMatrix(),this.applyMatrix4(Bh.matrix),this}center(){return this.computeBoundingBox(),this.boundingBox.getCenter(qr).negate(),this.translate(qr.x,qr.y,qr.z),this}setFromPoints(t){let e=this.getAttribute("position");if(e===void 0){let n=[];for(let i=0,r=t.length;i<r;i++){let o=t[i];n.push(o.x,o.y,o.z||0)}this.setAttribute("position",new jt(n,3))}else{let n=Math.min(t.length,e.count);for(let i=0;i<n;i++){let r=t[i];e.setXYZ(i,r.x,r.y,r.z||0)}t.length>e.count&&Ft("BufferGeometry: Buffer size too small for points data. Use .dispose() and create a new geometry."),e.needsUpdate=!0}return this}computeBoundingBox(){this.boundingBox===null&&(this.boundingBox=new ye);let t=this.attributes.position,e=this.morphAttributes.position;if(t&&t.isGLBufferAttribute){Gt("BufferGeometry.computeBoundingBox(): GLBufferAttribute requires a manual bounding box.",this),this.boundingBox.set(new D(-1/0,-1/0,-1/0),new D(1/0,1/0,1/0));return}if(t!==void 0){if(this.boundingBox.setFromBufferAttribute(t),e)for(let n=0,i=e.length;n<i;n++){let r=e[n];li.setFromBufferAttribute(r),this.morphTargetsRelative?(Cl.addVectors(this.boundingBox.min,li.min),Pl.addVectors(this.boundingBox.max,li.max),this.boundingBox.expandByPoint(Cl),this.boundingBox.expandByPoint(Pl)):(this.boundingBox.expandByPoint(li.min),this.boundingBox.expandByPoint(li.max))}}else this.boundingBox.makeEmpty();(isNaN(this.boundingBox.min.x)||isNaN(this.boundingBox.min.y)||isNaN(this.boundingBox.min.z))&&Gt('BufferGeometry.computeBoundingBox(): Computed min/max have NaN values. The "position" attribute is likely to have NaN values.',this)}computeBoundingSphere(){this.boundingSphere===null&&(this.boundingSphere=new Tn);let t=this.attributes.position,e=this.morphAttributes.position;if(t&&t.isGLBufferAttribute){Gt("BufferGeometry.computeBoundingSphere(): GLBufferAttribute requires a manual bounding sphere.",this),this.boundingSphere.set(new D,1/0);return}if(t){let n=this.boundingSphere.center;if(li.setFromBufferAttribute(t),e)for(let r=0,o=e.length;r<o;r++){let a=e[r];sa.setFromBufferAttribute(a),this.morphTargetsRelative?(Cl.addVectors(li.min,sa.min),Pl.addVectors(li.max,sa.max),li.expandByPoint(Cl),li.expandByPoint(Pl)):(li.expandByPoint(sa.min),li.expandByPoint(sa.max))}li.getCenter(n);let i=0;for(let r=0,o=t.count;r<o;r++)zi.fromBufferAttribute(t,r),i=Math.max(i,n.distanceToSquared(zi));if(e)for(let r=0,o=e.length;r<o;r++){let a=e[r],l=this.morphTargetsRelative;for(let c=0,u=a.count;c<u;c++)zi.fromBufferAttribute(a,c),l&&(qr.fromBufferAttribute(t,c),zi.add(qr)),i=Math.max(i,n.distanceToSquared(zi))}this.boundingSphere.radius=Math.sqrt(i),isNaN(this.boundingSphere.radius)&&Gt('BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values.',this)}}computeTangents(){let t=this.index,e=this.attributes;if(t===null||e.position===void 0||e.normal===void 0||e.uv===void 0){Gt("BufferGeometry: .computeTangents() failed. Missing required attributes (index, position, normal or uv)");return}let n=e.position,i=e.normal,r=e.uv,o=this.getAttribute("tangent");(o===void 0||o.count!==n.count)&&(o=new Ge(new Float32Array(4*n.count),4),this.setAttribute("tangent",o));let a=[],l=[],c=new Uint8Array(n.count);for(let E=0;E<n.count;E++)a[E]=new D,l[E]=new D;let u=new D,f=new D,h=new D,d=new Dt,g=new Dt,x=new Dt,p=new D,m=new D;function v(E,T,C){c[E]=c[T]=c[C]=1,u.fromBufferAttribute(n,E),f.fromBufferAttribute(n,T),h.fromBufferAttribute(n,C),d.fromBufferAttribute(r,E),g.fromBufferAttribute(r,T),x.fromBufferAttribute(r,C),f.sub(u),h.sub(u),g.sub(d),x.sub(d);let P=1/(g.x*x.y-x.x*g.y);isFinite(P)&&(p.copy(f).multiplyScalar(x.y).addScaledVector(h,-g.y).multiplyScalar(P),m.copy(h).multiplyScalar(g.x).addScaledVector(f,-x.x).multiplyScalar(P),a[E].add(p),a[T].add(p),a[C].add(p),l[E].add(m),l[T].add(m),l[C].add(m))}let S=this.groups;S.length===0&&(S=[{start:0,count:t.count}]);for(let E=0,T=S.length;E<T;++E){let C=S[E],P=C.start,I=C.count;for(let L=P,F=Math.min(t.count,P+I);L<F;L+=3)v(t.getX(L+0),t.getX(L+1),t.getX(L+2))}let _=new D,b=new D,w=new D,y=new D;function M(E){w.fromBufferAttribute(i,E),y.copy(w);let T=a[E];_.copy(T),_.sub(w.multiplyScalar(w.dot(T))).normalize(),_.lengthSq()===0&&(Math.abs(y.x)<.9?_.set(1,0,0):_.set(0,1,0),_.crossVectors(y,_).normalize()),b.crossVectors(y,T);let P=b.dot(l[E])<0?-1:1;o.setXYZW(E,_.x,_.y,_.z,P)}for(let E=0,T=n.count;E<T;++E)c[E]&&M(E);this._transformed=!0}computeVertexNormals(){let t=this.index,e=this.getAttribute("position");if(e!==void 0){let n=this.getAttribute("normal");if(n===void 0||n.count!==e.count)n=new Ge(new Float32Array(e.count*3),3),this.setAttribute("normal",n);else for(let h=0,d=n.count;h<d;h++)n.setXYZ(h,0,0,0);let i=new D,r=new D,o=new D,a=new D,l=new D,c=new D,u=new D,f=new D;if(t)for(let h=0,d=t.count;h<d;h+=3){let g=t.getX(h+0),x=t.getX(h+1),p=t.getX(h+2);i.fromBufferAttribute(e,g),r.fromBufferAttribute(e,x),o.fromBufferAttribute(e,p),u.subVectors(o,r),f.subVectors(i,r),u.cross(f),a.fromBufferAttribute(n,g),l.fromBufferAttribute(n,x),c.fromBufferAttribute(n,p),a.add(u),l.add(u),c.add(u),n.setXYZ(g,a.x,a.y,a.z),n.setXYZ(x,l.x,l.y,l.z),n.setXYZ(p,c.x,c.y,c.z)}else for(let h=0,d=e.count;h<d;h+=3)i.fromBufferAttribute(e,h+0),r.fromBufferAttribute(e,h+1),o.fromBufferAttribute(e,h+2),u.subVectors(o,r),f.subVectors(i,r),u.cross(f),n.setXYZ(h+0,u.x,u.y,u.z),n.setXYZ(h+1,u.x,u.y,u.z),n.setXYZ(h+2,u.x,u.y,u.z);this.normalizeNormals(),n.needsUpdate=!0}}normalizeNormals(){let t=this.attributes.normal;for(let e=0,n=t.count;e<n;e++)zi.fromBufferAttribute(t,e),zi.normalize(),t.setXYZ(e,zi.x,zi.y,zi.z)}toNonIndexed(){function t(a,l){let c=a.array,u=a.itemSize,f=a.normalized,h=new c.constructor(l.length*u),d=0,g=0;for(let x=0,p=l.length;x<p;x++){a.isInterleavedBufferAttribute?d=l[x]*a.data.stride+a.offset:d=l[x]*u;for(let m=0;m<u;m++)h[g++]=c[d++]}return new Ge(h,u,f)}if(this.index===null)return Ft("BufferGeometry.toNonIndexed(): BufferGeometry is already non-indexed."),this;let e=new s,n=this.index.array,i=this.attributes;for(let a in i){let l=i[a],c=t(l,n);e.setAttribute(a,c)}let r=this.morphAttributes;for(let a in r){let l=[],c=r[a];for(let u=0,f=c.length;u<f;u++){let h=c[u],d=t(h,n);l.push(d)}e.morphAttributes[a]=l}e.morphTargetsRelative=this.morphTargetsRelative;let o=this.groups;for(let a=0,l=o.length;a<l;a++){let c=o[a];e.addGroup(c.start,c.count,c.materialIndex)}return e}toJSON(){let t={metadata:{version:4.7,type:"BufferGeometry",generator:"BufferGeometry.toJSON"}};if(t.uuid=this.uuid,t.type=this.parameters!==void 0&&this._transformed===!0?"BufferGeometry":this.type,t.name=this.name,Object.keys(this.userData).length>0&&(t.userData=this.userData),this.parameters!==void 0&&this._transformed!==!0){let l=this.parameters;for(let c in l)l[c]!==void 0&&(t[c]=l[c]);return t}t.data={attributes:{}};let e=this.index;e!==null&&(t.data.index={type:e.array.constructor.name,array:Array.prototype.slice.call(e.array)});let n=this.attributes;for(let l in n){let c=n[l];t.data.attributes[l]=c.toJSON(t.data)}let i={},r=!1;for(let l in this.morphAttributes){let c=this.morphAttributes[l],u=[];for(let f=0,h=c.length;f<h;f++){let d=c[f];u.push(d.toJSON(t.data))}u.length>0&&(i[l]=u,r=!0)}r&&(t.data.morphAttributes=i,t.data.morphTargetsRelative=this.morphTargetsRelative);let o=this.groups;o.length>0&&(t.data.groups=JSON.parse(JSON.stringify(o)));let a=this.boundingSphere;return a!==null&&(t.data.boundingSphere=a.toJSON()),t}clone(){return new this.constructor().copy(this)}copy(t){this.index=null,this.attributes={},this.morphAttributes={},this.groups=[],this.boundingBox=null,this.boundingSphere=null;let e={};this.name=t.name;let n=t.index;n!==null&&this.setIndex(n.clone());let i=t.attributes;for(let c in i){let u=i[c];this.setAttribute(c,u.clone(e))}let r=t.morphAttributes;for(let c in r){let u=[],f=r[c];for(let h=0,d=f.length;h<d;h++)u.push(f[h].clone(e));this.morphAttributes[c]=u}this.morphTargetsRelative=t.morphTargetsRelative;let o=t.groups;for(let c=0,u=o.length;c<u;c++){let f=o[c];this.addGroup(f.start,f.count,f.materialIndex)}let a=t.boundingBox;a!==null&&(this.boundingBox=a.clone());let l=t.boundingSphere;return l!==null&&(this.boundingSphere=l.clone()),this.drawRange.start=t.drawRange.start,this.drawRange.count=t.drawRange.count,this.userData=t.userData,this._transformed=t._transformed,this}dispose(){this.dispatchEvent({type:"dispose"})}},co=class{constructor(t,e){this.isInterleavedBuffer=!0,this.array=t,this.stride=e,this.count=t!==void 0?t.length/e:0,this.usage=Cf,this.updateRanges=[],this.version=0,this.uuid=Zi()}onUploadCallback(){}set needsUpdate(t){t===!0&&this.version++}setUsage(t){return this.usage=t,this}addUpdateRange(t,e){this.updateRanges.push({start:t,count:e})}clearUpdateRanges(){this.updateRanges.length=0}copy(t){return this.array=new t.array.constructor(t.array),this.count=t.count,this.stride=t.stride,this.usage=t.usage,this}copyAt(t,e,n){t*=this.stride,n*=e.stride;for(let i=0,r=this.stride;i<r;i++)this.array[t+i]=e.array[n+i];return this}set(t,e=0){return this.array.set(t,e),this}clone(t){t.arrayBuffers===void 0&&(t.arrayBuffers={});let e=Hp(this.array);t.arrayBuffers[e]===void 0&&(t.arrayBuffers[e]=this.array.slice(0).buffer);let n=new this.array.constructor(t.arrayBuffers[e]),i=new this.constructor(n,this.stride);return i.setUsage(this.usage),i}onUpload(t){return this.onUploadCallback=t,this}toJSON(t){t.arrayBuffers===void 0&&(t.arrayBuffers={});let e=Hp(this.array);t.arrayBuffers[e]===void 0&&(t.arrayBuffers[e]=Array.from(new Uint32Array(this.array.slice(0).buffer)));let n={uuid:this.uuid,buffer:e,type:this.array.constructor.name,stride:this.stride};return n.usage=this.usage,n}};function Hp(s){return s.buffer._uuid===void 0&&(s.buffer._uuid=Zi()),s.byteOffset===0&&s.byteLength===s.buffer.byteLength?s.buffer._uuid:s.buffer._uuid+":"+s.byteOffset+":"+s.byteLength}var Vn=new D,uo=class s{constructor(t,e,n,i=!1){this.isInterleavedBufferAttribute=!0,this.name="",this.data=t,this.itemSize=e,this.offset=n,this.normalized=i,this._normalizationScale=t!==void 0?fu(t.array):void 0}get count(){return this.data.count}get array(){return this.data.array}set needsUpdate(t){this.data.needsUpdate=t}applyMatrix4(t){for(let e=0,n=this.data.count;e<n;e++)Vn.fromBufferAttribute(this,e),Vn.applyMatrix4(t),this.setXYZ(e,Vn.x,Vn.y,Vn.z);return this}applyNormalMatrix(t){for(let e=0,n=this.count;e<n;e++)Vn.fromBufferAttribute(this,e),Vn.applyNormalMatrix(t),this.setXYZ(e,Vn.x,Vn.y,Vn.z);return this}transformDirection(t){for(let e=0,n=this.count;e<n;e++)Vn.fromBufferAttribute(this,e),Vn.transformDirection(t),this.setXYZ(e,Vn.x,Vn.y,Vn.z);return this}getComponent(t,e){let n=this.array[t*this.data.stride+this.offset+e];return this.normalized&&(n=this._denormalize(n)),n}setComponent(t,e,n){return this.normalized&&(n=this._normalize(n)),this.data.array[t*this.data.stride+this.offset+e]=n,this}setX(t,e){return this.normalized&&(e=this._normalize(e)),this.data.array[t*this.data.stride+this.offset]=e,this}setY(t,e){return this.normalized&&(e=this._normalize(e)),this.data.array[t*this.data.stride+this.offset+1]=e,this}setZ(t,e){return this.normalized&&(e=this._normalize(e)),this.data.array[t*this.data.stride+this.offset+2]=e,this}setW(t,e){return this.normalized&&(e=this._normalize(e)),this.data.array[t*this.data.stride+this.offset+3]=e,this}getX(t){let e=this.data.array[t*this.data.stride+this.offset];return this.normalized&&(e=this._denormalize(e)),e}getY(t){let e=this.data.array[t*this.data.stride+this.offset+1];return this.normalized&&(e=this._denormalize(e)),e}getZ(t){let e=this.data.array[t*this.data.stride+this.offset+2];return this.normalized&&(e=this._denormalize(e)),e}getW(t){let e=this.data.array[t*this.data.stride+this.offset+3];return this.normalized&&(e=this._denormalize(e)),e}setXY(t,e,n){return t=t*this.data.stride+this.offset,this.normalized&&(e=this._normalize(e),n=this._normalize(n)),this.data.array[t+0]=e,this.data.array[t+1]=n,this}setXYZ(t,e,n,i){return t=t*this.data.stride+this.offset,this.normalized&&(e=this._normalize(e),n=this._normalize(n),i=this._normalize(i)),this.data.array[t+0]=e,this.data.array[t+1]=n,this.data.array[t+2]=i,this}setXYZW(t,e,n,i,r){return t=t*this.data.stride+this.offset,this.normalized&&(e=this._normalize(e),n=this._normalize(n),i=this._normalize(i),r=this._normalize(r)),this.data.array[t+0]=e,this.data.array[t+1]=n,this.data.array[t+2]=i,this.data.array[t+3]=r,this}clone(t){if(t===void 0){pa("InterleavedBufferAttribute.clone(): Cloning an interleaved buffer attribute will de-interleave buffer data.");let e=[];for(let n=0;n<this.count;n++){let i=n*this.data.stride+this.offset;for(let r=0;r<this.itemSize;r++)e.push(this.data.array[i+r])}return new Ge(new this.array.constructor(e),this.itemSize,this.normalized)}else return t.interleavedBuffers===void 0&&(t.interleavedBuffers={}),t.interleavedBuffers[this.data.uuid]===void 0&&(t.interleavedBuffers[this.data.uuid]=this.data.clone(t)),new s(t.interleavedBuffers[this.data.uuid],this.itemSize,this.offset,this.normalized)}toJSON(t){if(t===void 0){pa("InterleavedBufferAttribute.toJSON(): Serializing an interleaved buffer attribute will de-interleave buffer data.");let e=[];for(let n=0;n<this.count;n++){let i=n*this.data.stride+this.offset;for(let r=0;r<this.itemSize;r++)e.push(this.data.array[i+r])}return{itemSize:this.itemSize,type:this.array.constructor.name,array:e,normalized:this.normalized}}else return t.interleavedBuffers===void 0&&(t.interleavedBuffers={}),t.interleavedBuffers[this.data.uuid]===void 0&&(t.interleavedBuffers[this.data.uuid]=this.data.toJSON(t)),{isInterleavedBufferAttribute:!0,itemSize:this.itemSize,data:this.data.uuid,offset:this.offset,normalized:this.normalized}}_denormalize(t){let e=this._normalizationScale;return e!==void 0?Math.max(t/e,-1):Lf(t,this.data.array)}_normalize(t){let e=this._normalizationScale;return e!==void 0?Math.round(t*e):Nf(t,this.data.array)}},Oh=new D,ay=new D,ly=new Yt,Hn=class{constructor(t=new D(1,0,0),e=0){this.isPlane=!0,this.normal=t,this.constant=e}set(t,e){return this.normal.copy(t),this.constant=e,this}setComponents(t,e,n,i){return this.normal.set(t,e,n),this.constant=i,this}setFromNormalAndCoplanarPoint(t,e){return this.normal.copy(t),this.constant=-e.dot(this.normal),this}setFromCoplanarPoints(t,e,n){let i=Oh.subVectors(n,e).cross(ay.subVectors(t,e)).normalize();return this.setFromNormalAndCoplanarPoint(i,t),this}copy(t){return this.normal.copy(t.normal),this.constant=t.constant,this}normalize(){let t=1/this.normal.length();return this.normal.multiplyScalar(t),this.constant*=t,this}negate(){return this.constant*=-1,this.normal.negate(),this}distanceToPoint(t){return this.normal.dot(t)+this.constant}distanceToSphere(t){return this.distanceToPoint(t.center)-t.radius}projectPoint(t,e){return e.copy(t).addScaledVector(this.normal,-this.distanceToPoint(t))}intersectLine(t,e,n=!0){let i=t.delta(Oh),r=this.normal.dot(i);if(r===0)return this.distanceToPoint(t.start)===0?e.copy(t.start):null;let o=-(t.start.dot(this.normal)+this.constant)/r;return n===!0&&(o<0||o>1)?null:e.copy(t.start).addScaledVector(i,o)}intersectsLine(t){let e=this.distanceToPoint(t.start),n=this.distanceToPoint(t.end);return e<0&&n>0||n<0&&e>0}intersectsBox(t){return t.intersectsPlane(this)}intersectsSphere(t){return t.intersectsPlane(this)}coplanarPoint(t){return t.copy(this.normal).multiplyScalar(-this.constant)}applyMatrix4(t,e){let n=e||ly.getNormalMatrix(t),i=this.coplanarPoint(Oh).applyMatrix4(t),r=this.normal.applyMatrix3(n).normalize();return this.constant=-i.dot(r),this}translate(t){return this.constant-=t.dot(this.normal),this}equals(t){return t.normal.equals(this.normal)&&t.constant===this.constant}clone(){return new this.constructor().copy(this)}toJSON(){return{normal:this.normal.toArray(),constant:this.constant}}fromJSON(t){return this.normal.fromArray(t.normal),this.constant=t.constant,this}},cy=0,Qn=class extends Gi{constructor(){super(),this.isMaterial=!0,Object.defineProperty(this,"id",{value:cy++}),this.uuid=Zi(),this.name="",this.type="Material",this.blending=ks,this.side=Yn,this.vertexColors=!1,this.opacity=1,this.transparent=!1,this.alphaHash=!1,this.blendSrc=cf,this.blendDst=Oa,this.blendEquation=_s,this.blendSrcAlpha=null,this.blendDstAlpha=null,this.blendEquationAlpha=null,this.blendColor=new Ot(0,0,0),this.blendAlpha=0,this.depthFunc=to,this.depthTest=!0,this.depthWrite=!0,this.stencilWriteMask=255,this.stencilFunc=Wm,this.stencilRef=0,this.stencilFuncMask=255,this.stencilFail=ec,this.stencilZFail=ec,this.stencilZPass=ec,this.stencilWrite=!1,this.clippingPlanes=null,this.clipIntersection=!1,this.clipShadows=!1,this.shadowSide=null,this.colorWrite=!0,this.precision=null,this.polygonOffset=!1,this.polygonOffsetFactor=0,this.polygonOffsetUnits=0,this.dithering=!1,this.alphaToCoverage=!1,this.premultipliedAlpha=!1,this.forceSinglePass=!1,this.allowOverride=!0,this.visible=!0,this.toneMapped=!0,this.userData={},this.version=0,this._alphaTest=0}get alphaTest(){return this._alphaTest}set alphaTest(t){this._alphaTest>0!=t>0&&this.version++,this._alphaTest=t}onBeforeRender(){}onBeforeCompile(){}customProgramCacheKey(){return this.onBeforeCompile.toString()}setValues(t){if(t!==void 0)for(let e in t){let n=t[e];if(n===void 0){Ft(`Material: parameter '${e}' has value of undefined.`);continue}let i=this[e];if(i===void 0){Ft(`Material: '${e}' is not a property of THREE.${this.type}.`);continue}i&&i.isColor?i.set(n):i&&i.isVector2&&n&&n.isVector2||i&&i.isEuler&&n&&n.isEuler||i&&i.isVector3&&n&&n.isVector3?i.copy(n):this[e]=n}}toJSON(t){let e=t===void 0||typeof t=="string";e&&(t={textures:{},images:{}});let n={metadata:{version:4.7,type:"Material",generator:"Material.toJSON"}};n.uuid=this.uuid,n.type=this.type,n.blending=this.blending,n.side=this.side,n.shadowSide=this.shadowSide,n.vertexColors=this.vertexColors,n.opacity=this.opacity,n.transparent=this.transparent,n.blendSrc=this.blendSrc,n.blendDst=this.blendDst,n.blendEquation=this.blendEquation,n.blendSrcAlpha=this.blendSrcAlpha,n.blendDstAlpha=this.blendDstAlpha,n.blendEquationAlpha=this.blendEquationAlpha,n.blendColor=this.blendColor.getHex(),n.blendAlpha=this.blendAlpha,n.depthFunc=this.depthFunc,n.depthTest=this.depthTest,n.depthWrite=this.depthWrite,n.colorWrite=this.colorWrite,n.clipIntersection=this.clipIntersection,n.clipShadows=this.clipShadows,n.stencilWriteMask=this.stencilWriteMask,n.stencilFunc=this.stencilFunc,n.stencilRef=this.stencilRef,n.stencilFuncMask=this.stencilFuncMask,n.stencilFail=this.stencilFail,n.stencilZFail=this.stencilZFail,n.stencilZPass=this.stencilZPass,n.stencilWrite=this.stencilWrite,n.polygonOffset=this.polygonOffset,n.polygonOffsetFactor=this.polygonOffsetFactor,n.polygonOffsetUnits=this.polygonOffsetUnits,n.dithering=this.dithering,n.alphaTest=this.alphaTest,n.alphaHash=this.alphaHash,n.alphaToCoverage=this.alphaToCoverage,n.premultipliedAlpha=this.premultipliedAlpha,n.forceSinglePass=this.forceSinglePass,n.allowOverride=this.allowOverride,n.visible=this.visible,n.toneMapped=this.toneMapped,n.name=this.name,this.color&&this.color.isColor&&(n.color=this.color.getHex()),this.roughness!==void 0&&(n.roughness=this.roughness),this.metalness!==void 0&&(n.metalness=this.metalness),this.sheen!==void 0&&(n.sheen=this.sheen),this.sheenColor&&this.sheenColor.isColor&&(n.sheenColor=this.sheenColor.getHex()),this.sheenRoughness!==void 0&&(n.sheenRoughness=this.sheenRoughness),this.emissive&&this.emissive.isColor&&(n.emissive=this.emissive.getHex()),this.emissiveIntensity!==void 0&&(n.emissiveIntensity=this.emissiveIntensity),this.specular&&this.specular.isColor&&(n.specular=this.specular.getHex()),this.specularIntensity!==void 0&&(n.specularIntensity=this.specularIntensity),this.specularColor&&this.specularColor.isColor&&(n.specularColor=this.specularColor.getHex()),this.shininess!==void 0&&(n.shininess=this.shininess),this.clearcoat!==void 0&&(n.clearcoat=this.clearcoat),this.clearcoatRoughness!==void 0&&(n.clearcoatRoughness=this.clearcoatRoughness),this.diffuseRoughness!==void 0&&(n.diffuseRoughness=this.diffuseRoughness),this.diffuseRoughnessMap&&this.diffuseRoughnessMap.isTexture&&(n.diffuseRoughnessMap=this.diffuseRoughnessMap.toJSON(t).uuid),this.clearcoatMap&&this.clearcoatMap.isTexture&&(n.clearcoatMap=this.clearcoatMap.toJSON(t).uuid),this.clearcoatRoughnessMap&&this.clearcoatRoughnessMap.isTexture&&(n.clearcoatRoughnessMap=this.clearcoatRoughnessMap.toJSON(t).uuid),this.clearcoatNormalMap&&this.clearcoatNormalMap.isTexture&&(n.clearcoatNormalMap=this.clearcoatNormalMap.toJSON(t).uuid,n.clearcoatNormalScale=this.clearcoatNormalScale.toArray()),this.sheenColorMap&&this.sheenColorMap.isTexture&&(n.sheenColorMap=this.sheenColorMap.toJSON(t).uuid),this.sheenRoughnessMap&&this.sheenRoughnessMap.isTexture&&(n.sheenRoughnessMap=this.sheenRoughnessMap.toJSON(t).uuid),this.dispersion!==void 0&&(n.dispersion=this.dispersion),this.retroreflectivity!==void 0&&(n.retroreflectivity=this.retroreflectivity),this.iridescence!==void 0&&(n.iridescence=this.iridescence),this.iridescenceIOR!==void 0&&(n.iridescenceIOR=this.iridescenceIOR),this.iridescenceThicknessMinimum!==void 0&&(n.iridescenceThicknessMinimum=this.iridescenceThicknessMinimum),this.iridescenceThicknessMaximum!==void 0&&(n.iridescenceThicknessMaximum=this.iridescenceThicknessMaximum),this.iridescenceMap&&this.iridescenceMap.isTexture&&(n.iridescenceMap=this.iridescenceMap.toJSON(t).uuid),this.iridescenceThicknessMap&&this.iridescenceThicknessMap.isTexture&&(n.iridescenceThicknessMap=this.iridescenceThicknessMap.toJSON(t).uuid),this.anisotropy!==void 0&&(n.anisotropy=this.anisotropy),this.anisotropyRotation!==void 0&&(n.anisotropyRotation=this.anisotropyRotation),this.anisotropyMap&&this.anisotropyMap.isTexture&&(n.anisotropyMap=this.anisotropyMap.toJSON(t).uuid),this.map&&this.map.isTexture&&(n.map=this.map.toJSON(t).uuid),this.matcap&&this.matcap.isTexture&&(n.matcap=this.matcap.toJSON(t).uuid),this.alphaMap&&this.alphaMap.isTexture&&(n.alphaMap=this.alphaMap.toJSON(t).uuid),this.lightMap&&this.lightMap.isTexture&&(n.lightMap=this.lightMap.toJSON(t).uuid,n.lightMapIntensity=this.lightMapIntensity),this.aoMap&&this.aoMap.isTexture&&(n.aoMap=this.aoMap.toJSON(t).uuid,n.aoMapIntensity=this.aoMapIntensity),this.bumpMap&&this.bumpMap.isTexture&&(n.bumpMap=this.bumpMap.toJSON(t).uuid,n.bumpScale=this.bumpScale),this.normalMap&&this.normalMap.isTexture&&(n.normalMap=this.normalMap.toJSON(t).uuid,n.normalMapType=this.normalMapType,n.normalScale=this.normalScale.toArray()),this.displacementMap&&this.displacementMap.isTexture&&(n.displacementMap=this.displacementMap.toJSON(t).uuid,n.displacementScale=this.displacementScale,n.displacementBias=this.displacementBias),this.roughnessMap&&this.roughnessMap.isTexture&&(n.roughnessMap=this.roughnessMap.toJSON(t).uuid),this.metalnessMap&&this.metalnessMap.isTexture&&(n.metalnessMap=this.metalnessMap.toJSON(t).uuid),this.emissiveMap&&this.emissiveMap.isTexture&&(n.emissiveMap=this.emissiveMap.toJSON(t).uuid),this.specularMap&&this.specularMap.isTexture&&(n.specularMap=this.specularMap.toJSON(t).uuid),this.specularIntensityMap&&this.specularIntensityMap.isTexture&&(n.specularIntensityMap=this.specularIntensityMap.toJSON(t).uuid),this.specularColorMap&&this.specularColorMap.isTexture&&(n.specularColorMap=this.specularColorMap.toJSON(t).uuid),this.envMap&&this.envMap.isTexture&&(n.envMap=this.envMap.toJSON(t).uuid,this.combine!==void 0&&(n.combine=this.combine)),this.envMapRotation!==void 0&&(n.envMapRotation=this.envMapRotation.toArray()),this.envMapIntensity!==void 0&&(n.envMapIntensity=this.envMapIntensity),this.reflectivity!==void 0&&(n.reflectivity=this.reflectivity),this.refractionRatio!==void 0&&(n.refractionRatio=this.refractionRatio),this.gradientMap&&this.gradientMap.isTexture&&(n.gradientMap=this.gradientMap.toJSON(t).uuid),this.transmission!==void 0&&(n.transmission=this.transmission),this.transmissionMap&&this.transmissionMap.isTexture&&(n.transmissionMap=this.transmissionMap.toJSON(t).uuid),this.thickness!==void 0&&(n.thickness=this.thickness),this.thicknessMap&&this.thicknessMap.isTexture&&(n.thicknessMap=this.thicknessMap.toJSON(t).uuid),this.attenuationDistance!==void 0&&(n.attenuationDistance=this.attenuationDistance),this.attenuationColor!==void 0&&(n.attenuationColor=this.attenuationColor.getHex()),this.size!==void 0&&(n.size=this.size),this.sizeAttenuation!==void 0&&(n.sizeAttenuation=this.sizeAttenuation),Array.isArray(this.clippingPlanes)&&this.clippingPlanes.length>0&&(n.clippingPlanes=this.clippingPlanes.map(r=>r.toJSON())),this.rotation!==void 0&&(n.rotation=this.rotation),this.depthPacking!==void 0&&(n.depthPacking=this.depthPacking),this.linewidth!==void 0&&(n.linewidth=this.linewidth),this.linecap!==void 0&&(n.linecap=this.linecap),this.linejoin!==void 0&&(n.linejoin=this.linejoin),this.dashSize!==void 0&&(n.dashSize=this.dashSize),this.gapSize!==void 0&&(n.gapSize=this.gapSize),this.scale!==void 0&&(n.scale=this.scale),this.wireframe!==void 0&&(n.wireframe=this.wireframe),this.wireframeLinewidth!==void 0&&(n.wireframeLinewidth=this.wireframeLinewidth),this.wireframeLinecap!==void 0&&(n.wireframeLinecap=this.wireframeLinecap),this.wireframeLinejoin!==void 0&&(n.wireframeLinejoin=this.wireframeLinejoin),this.flatShading!==void 0&&(n.flatShading=this.flatShading),this.fog!==void 0&&(n.fog=this.fog),Object.keys(this.userData).length>0&&(n.userData=this.userData);function i(r){let o=[];for(let a in r){let l=r[a];delete l.metadata,o.push(l)}return o}if(e){let r=i(t.textures),o=i(t.images);r.length>0&&(n.textures=r),o.length>0&&(n.images=o)}return n}fromJSON(t,e){if(t.uuid!==void 0&&(this.uuid=t.uuid),t.name!==void 0&&(this.name=t.name),t.color!==void 0&&this.color!==void 0&&this.color.setHex(t.color),t.roughness!==void 0&&(this.roughness=t.roughness),t.metalness!==void 0&&(this.metalness=t.metalness),t.sheen!==void 0&&(this.sheen=t.sheen),t.sheenColor!==void 0&&(this.sheenColor=new Ot().setHex(t.sheenColor)),t.sheenRoughness!==void 0&&(this.sheenRoughness=t.sheenRoughness),t.emissive!==void 0&&this.emissive!==void 0&&this.emissive.setHex(t.emissive),t.specular!==void 0&&this.specular!==void 0&&this.specular.setHex(t.specular),t.specularIntensity!==void 0&&(this.specularIntensity=t.specularIntensity),t.specularColor!==void 0&&this.specularColor!==void 0&&this.specularColor.setHex(t.specularColor),t.shininess!==void 0&&(this.shininess=t.shininess),t.clearcoat!==void 0&&(this.clearcoat=t.clearcoat),t.clearcoatRoughness!==void 0&&(this.clearcoatRoughness=t.clearcoatRoughness),t.diffuseRoughness!==void 0&&(this.diffuseRoughness=t.diffuseRoughness),t.dispersion!==void 0&&(this.dispersion=t.dispersion),t.retroreflectivity!==void 0&&(this.retroreflectivity=t.retroreflectivity),t.iridescence!==void 0&&(this.iridescence=t.iridescence),t.iridescenceIOR!==void 0&&(this.iridescenceIOR=t.iridescenceIOR),t.iridescenceThicknessMinimum!==void 0&&(this.iridescenceThicknessMinimum=t.iridescenceThicknessMinimum),t.iridescenceThicknessMaximum!==void 0&&(this.iridescenceThicknessMaximum=t.iridescenceThicknessMaximum),t.iridescenceThicknessRange!==void 0&&(this.iridescenceThicknessMinimum=t.iridescenceThicknessRange[0],this.iridescenceThicknessMaximum=t.iridescenceThicknessRange[1]),t.transmission!==void 0&&(this.transmission=t.transmission),t.thickness!==void 0&&(this.thickness=t.thickness),t.attenuationDistance!==void 0&&(this.attenuationDistance=t.attenuationDistance===null?1/0:t.attenuationDistance),t.attenuationColor!==void 0&&this.attenuationColor!==void 0&&this.attenuationColor.setHex(t.attenuationColor),t.anisotropy!==void 0&&(this.anisotropy=t.anisotropy),t.anisotropyRotation!==void 0&&(this.anisotropyRotation=t.anisotropyRotation),t.fog!==void 0&&(this.fog=t.fog),t.flatShading!==void 0&&(this.flatShading=t.flatShading),t.blending!==void 0&&(this.blending=t.blending),t.combine!==void 0&&(this.combine=t.combine),t.side!==void 0&&(this.side=t.side),t.shadowSide!==void 0&&(this.shadowSide=t.shadowSide),t.opacity!==void 0&&(this.opacity=t.opacity),t.transparent!==void 0&&(this.transparent=t.transparent),t.alphaTest!==void 0&&(this.alphaTest=t.alphaTest),t.alphaHash!==void 0&&(this.alphaHash=t.alphaHash),t.depthFunc!==void 0&&(this.depthFunc=t.depthFunc),t.depthTest!==void 0&&(this.depthTest=t.depthTest),t.depthWrite!==void 0&&(this.depthWrite=t.depthWrite),t.colorWrite!==void 0&&(this.colorWrite=t.colorWrite),t.clippingPlanes!==void 0&&(this.clippingPlanes=t.clippingPlanes.map(n=>new Hn().fromJSON(n))),t.clipIntersection!==void 0&&(this.clipIntersection=t.clipIntersection),t.clipShadows!==void 0&&(this.clipShadows=t.clipShadows),t.depthPacking!==void 0&&(this.depthPacking=t.depthPacking),t.blendSrc!==void 0&&(this.blendSrc=t.blendSrc),t.blendDst!==void 0&&(this.blendDst=t.blendDst),t.blendEquation!==void 0&&(this.blendEquation=t.blendEquation),t.blendSrcAlpha!==void 0&&(this.blendSrcAlpha=t.blendSrcAlpha),t.blendDstAlpha!==void 0&&(this.blendDstAlpha=t.blendDstAlpha),t.blendEquationAlpha!==void 0&&(this.blendEquationAlpha=t.blendEquationAlpha),t.blendColor!==void 0&&this.blendColor!==void 0&&this.blendColor.setHex(t.blendColor),t.blendAlpha!==void 0&&(this.blendAlpha=t.blendAlpha),t.stencilWriteMask!==void 0&&(this.stencilWriteMask=t.stencilWriteMask),t.stencilFunc!==void 0&&(this.stencilFunc=t.stencilFunc),t.stencilRef!==void 0&&(this.stencilRef=t.stencilRef),t.stencilFuncMask!==void 0&&(this.stencilFuncMask=t.stencilFuncMask),t.stencilFail!==void 0&&(this.stencilFail=t.stencilFail),t.stencilZFail!==void 0&&(this.stencilZFail=t.stencilZFail),t.stencilZPass!==void 0&&(this.stencilZPass=t.stencilZPass),t.stencilWrite!==void 0&&(this.stencilWrite=t.stencilWrite),t.wireframe!==void 0&&(this.wireframe=t.wireframe),t.wireframeLinewidth!==void 0&&(this.wireframeLinewidth=t.wireframeLinewidth),t.wireframeLinecap!==void 0&&(this.wireframeLinecap=t.wireframeLinecap),t.wireframeLinejoin!==void 0&&(this.wireframeLinejoin=t.wireframeLinejoin),t.rotation!==void 0&&(this.rotation=t.rotation),t.linewidth!==void 0&&(this.linewidth=t.linewidth),t.linecap!==void 0&&(this.linecap=t.linecap),t.linejoin!==void 0&&(this.linejoin=t.linejoin),t.dashSize!==void 0&&(this.dashSize=t.dashSize),t.gapSize!==void 0&&(this.gapSize=t.gapSize),t.scale!==void 0&&(this.scale=t.scale),t.polygonOffset!==void 0&&(this.polygonOffset=t.polygonOffset),t.polygonOffsetFactor!==void 0&&(this.polygonOffsetFactor=t.polygonOffsetFactor),t.polygonOffsetUnits!==void 0&&(this.polygonOffsetUnits=t.polygonOffsetUnits),t.dithering!==void 0&&(this.dithering=t.dithering),t.alphaToCoverage!==void 0&&(this.alphaToCoverage=t.alphaToCoverage),t.premultipliedAlpha!==void 0&&(this.premultipliedAlpha=t.premultipliedAlpha),t.forceSinglePass!==void 0&&(this.forceSinglePass=t.forceSinglePass),t.allowOverride!==void 0&&(this.allowOverride=t.allowOverride),t.visible!==void 0&&(this.visible=t.visible),t.toneMapped!==void 0&&(this.toneMapped=t.toneMapped),t.userData!==void 0&&(this.userData=t.userData),t.vertexColors!==void 0&&(typeof t.vertexColors=="number"?this.vertexColors=t.vertexColors>0:this.vertexColors=t.vertexColors),t.size!==void 0&&(this.size=t.size),t.sizeAttenuation!==void 0&&(this.sizeAttenuation=t.sizeAttenuation),t.map!==void 0&&(this.map=e[t.map]||null),t.matcap!==void 0&&(this.matcap=e[t.matcap]||null),t.alphaMap!==void 0&&(this.alphaMap=e[t.alphaMap]||null),t.bumpMap!==void 0&&(this.bumpMap=e[t.bumpMap]||null),t.bumpScale!==void 0&&(this.bumpScale=t.bumpScale),t.normalMap!==void 0&&(this.normalMap=e[t.normalMap]||null),t.normalMapType!==void 0&&(this.normalMapType=t.normalMapType),t.normalScale!==void 0){let n=t.normalScale;Array.isArray(n)===!1&&(n=[n,n]),this.normalScale=new Dt().fromArray(n)}return t.displacementMap!==void 0&&(this.displacementMap=e[t.displacementMap]||null),t.displacementScale!==void 0&&(this.displacementScale=t.displacementScale),t.displacementBias!==void 0&&(this.displacementBias=t.displacementBias),t.roughnessMap!==void 0&&(this.roughnessMap=e[t.roughnessMap]||null),t.metalnessMap!==void 0&&(this.metalnessMap=e[t.metalnessMap]||null),t.emissiveMap!==void 0&&(this.emissiveMap=e[t.emissiveMap]||null),t.emissiveIntensity!==void 0&&(this.emissiveIntensity=t.emissiveIntensity),t.specularMap!==void 0&&(this.specularMap=e[t.specularMap]||null),t.specularIntensityMap!==void 0&&(this.specularIntensityMap=e[t.specularIntensityMap]||null),t.specularColorMap!==void 0&&(this.specularColorMap=e[t.specularColorMap]||null),t.envMap!==void 0&&(this.envMap=e[t.envMap]||null),t.envMapRotation!==void 0&&this.envMapRotation.fromArray(t.envMapRotation),t.envMapIntensity!==void 0&&(this.envMapIntensity=t.envMapIntensity),t.reflectivity!==void 0&&(this.reflectivity=t.reflectivity),t.refractionRatio!==void 0&&(this.refractionRatio=t.refractionRatio),t.lightMap!==void 0&&(this.lightMap=e[t.lightMap]||null),t.lightMapIntensity!==void 0&&(this.lightMapIntensity=t.lightMapIntensity),t.aoMap!==void 0&&(this.aoMap=e[t.aoMap]||null),t.aoMapIntensity!==void 0&&(this.aoMapIntensity=t.aoMapIntensity),t.gradientMap!==void 0&&(this.gradientMap=e[t.gradientMap]||null),t.clearcoatMap!==void 0&&(this.clearcoatMap=e[t.clearcoatMap]||null),t.clearcoatRoughnessMap!==void 0&&(this.clearcoatRoughnessMap=e[t.clearcoatRoughnessMap]||null),t.clearcoatNormalMap!==void 0&&(this.clearcoatNormalMap=e[t.clearcoatNormalMap]||null),t.clearcoatNormalScale!==void 0&&(this.clearcoatNormalScale=new Dt().fromArray(t.clearcoatNormalScale)),t.diffuseRoughnessMap!==void 0&&(this.diffuseRoughnessMap=e[t.diffuseRoughnessMap]||null),t.iridescenceMap!==void 0&&(this.iridescenceMap=e[t.iridescenceMap]||null),t.iridescenceThicknessMap!==void 0&&(this.iridescenceThicknessMap=e[t.iridescenceThicknessMap]||null),t.transmissionMap!==void 0&&(this.transmissionMap=e[t.transmissionMap]||null),t.thicknessMap!==void 0&&(this.thicknessMap=e[t.thicknessMap]||null),t.anisotropyMap!==void 0&&(this.anisotropyMap=e[t.anisotropyMap]||null),t.sheenColorMap!==void 0&&(this.sheenColorMap=e[t.sheenColorMap]||null),t.sheenRoughnessMap!==void 0&&(this.sheenRoughnessMap=e[t.sheenRoughnessMap]||null),this}clone(){return new this.constructor().copy(this)}copy(t){this.name=t.name,this.blending=t.blending,this.side=t.side,this.vertexColors=t.vertexColors,this.opacity=t.opacity,this.transparent=t.transparent,this.blendSrc=t.blendSrc,this.blendDst=t.blendDst,this.blendEquation=t.blendEquation,this.blendSrcAlpha=t.blendSrcAlpha,this.blendDstAlpha=t.blendDstAlpha,this.blendEquationAlpha=t.blendEquationAlpha,this.blendColor.copy(t.blendColor),this.blendAlpha=t.blendAlpha,this.depthFunc=t.depthFunc,this.depthTest=t.depthTest,this.depthWrite=t.depthWrite,this.stencilWriteMask=t.stencilWriteMask,this.stencilFunc=t.stencilFunc,this.stencilRef=t.stencilRef,this.stencilFuncMask=t.stencilFuncMask,this.stencilFail=t.stencilFail,this.stencilZFail=t.stencilZFail,this.stencilZPass=t.stencilZPass,this.stencilWrite=t.stencilWrite;let e=t.clippingPlanes,n=null;if(e!==null){let i=e.length;n=new Array(i);for(let r=0;r!==i;++r)n[r]=e[r].clone()}return this.clippingPlanes=n,this.clipIntersection=t.clipIntersection,this.clipShadows=t.clipShadows,this.shadowSide=t.shadowSide,this.colorWrite=t.colorWrite,this.precision=t.precision,this.polygonOffset=t.polygonOffset,this.polygonOffsetFactor=t.polygonOffsetFactor,this.polygonOffsetUnits=t.polygonOffsetUnits,this.dithering=t.dithering,this.alphaTest=t.alphaTest,this.alphaHash=t.alphaHash,this.alphaToCoverage=t.alphaToCoverage,this.premultipliedAlpha=t.premultipliedAlpha,this.forceSinglePass=t.forceSinglePass,this.allowOverride=t.allowOverride,this.visible=t.visible,this.toneMapped=t.toneMapped,this.userData=JSON.parse(JSON.stringify(t.userData)),this}dispose(){this.dispatchEvent({type:"dispose"})}set needsUpdate(t){t===!0&&this.version++}};var us=new D,zh=new D,Il=new D,Ll=new D,ti=class{constructor(t=new D,e=new D(0,0,-1)){this.origin=t,this.direction=e}set(t,e){return this.origin.copy(t),this.direction.copy(e),this}copy(t){return this.origin.copy(t.origin),this.direction.copy(t.direction),this}at(t,e){return e.copy(this.origin).addScaledVector(this.direction,t)}lookAt(t){return this.direction.copy(t).sub(this.origin).normalize(),this}recast(t){return this.origin.copy(this.at(t,us)),this}closestPointToPoint(t,e){e.subVectors(t,this.origin);let n=e.dot(this.direction);return n<0?e.copy(this.origin):e.copy(this.origin).addScaledVector(this.direction,n)}distanceToPoint(t){return Math.sqrt(this.distanceSqToPoint(t))}distanceSqToPoint(t){let e=us.subVectors(t,this.origin).dot(this.direction);return e<0?this.origin.distanceToSquared(t):(us.copy(this.origin).addScaledVector(this.direction,e),us.distanceToSquared(t))}distanceSqToSegment(t,e,n,i){zh.copy(t).add(e).multiplyScalar(.5),Il.copy(e).sub(t).normalize(),Ll.copy(this.origin).sub(zh);let r=t.distanceTo(e)*.5,o=-this.direction.dot(Il),a=Ll.dot(this.direction),l=-Ll.dot(Il),c=Ll.lengthSq(),u=Math.abs(1-o*o),f,h,d,g;if(u>0)if(f=o*l-a,h=o*a-l,g=r*u,f>=0)if(h>=-g)if(h<=g){let x=1/u;f*=x,h*=x,d=f*(f+o*h+2*a)+h*(o*f+h+2*l)+c}else h=r,f=Math.max(0,-(o*h+a)),d=-f*f+h*(h+2*l)+c;else h=-r,f=Math.max(0,-(o*h+a)),d=-f*f+h*(h+2*l)+c;else h<=-g?(f=Math.max(0,-(-o*r+a)),h=f>0?-r:Math.min(Math.max(-r,-l),r),d=-f*f+h*(h+2*l)+c):h<=g?(f=0,h=Math.min(Math.max(-r,-l),r),d=h*(h+2*l)+c):(f=Math.max(0,-(o*r+a)),h=f>0?r:Math.min(Math.max(-r,-l),r),d=-f*f+h*(h+2*l)+c);else h=o>0?-r:r,f=Math.max(0,-(o*h+a)),d=-f*f+h*(h+2*l)+c;return n&&n.copy(this.origin).addScaledVector(this.direction,f),i&&i.copy(zh).addScaledVector(Il,h),d}intersectSphere(t,e){if(t.radius<0)return null;us.subVectors(t.center,this.origin);let n=us.dot(this.direction),i=us.dot(us)-n*n,r=t.radius*t.radius;if(i>r)return null;let o=Math.sqrt(r-i),a=n-o,l=n+o;return l<0?null:a<0?this.at(l,e):this.at(a,e)}intersectsSphere(t){return t.radius<0?!1:this.distanceSqToPoint(t.center)<=t.radius*t.radius}distanceToPlane(t){let e=t.normal.dot(this.direction);if(e===0)return t.distanceToPoint(this.origin)===0?0:null;let n=-(this.origin.dot(t.normal)+t.constant)/e;return n>=0?n:null}intersectPlane(t,e){let n=this.distanceToPlane(t);return n===null?null:this.at(n,e)}intersectsPlane(t){let e=t.distanceToPoint(this.origin);return e===0||t.normal.dot(this.direction)*e<0}intersectBox(t,e){let n,i,r,o,a,l,c=1/this.direction.x,u=1/this.direction.y,f=1/this.direction.z,h=this.origin;return c>=0?(n=(t.min.x-h.x)*c,i=(t.max.x-h.x)*c):(n=(t.max.x-h.x)*c,i=(t.min.x-h.x)*c),u>=0?(r=(t.min.y-h.y)*u,o=(t.max.y-h.y)*u):(r=(t.max.y-h.y)*u,o=(t.min.y-h.y)*u),n>o||r>i||((r>n||isNaN(n))&&(n=r),(o<i||isNaN(i))&&(i=o),f>=0?(a=(t.min.z-h.z)*f,l=(t.max.z-h.z)*f):(a=(t.max.z-h.z)*f,l=(t.min.z-h.z)*f),n>l||a>i)||((a>n||n!==n)&&(n=a),(l<i||i!==i)&&(i=l),i<0)?null:this.at(n>=0?n:i,e)}intersectsBox(t){return this.intersectBox(t,us)!==null}intersectTriangle(t,e,n,i,r){let o=this.origin,a=this.direction,l=a.x,c=a.y,u=a.z,f=t.x-o.x,h=t.y-o.y,d=t.z-o.z,g=e.x-o.x,x=e.y-o.y,p=e.z-o.z,m=n.x-o.x,v=n.y-o.y,S=n.z-o.z,_=Math.abs(l),b=Math.abs(c),w=Math.abs(u),y,M,E,T,C,P,I,L,F,k,G,X;if(_>=b&&_>=w?(E=l,P=f,F=g,X=m,l>=0?(y=c,M=u,T=h,C=d,I=x,L=p,k=v,G=S):(y=u,M=c,T=d,C=h,I=p,L=x,k=S,G=v)):b>=w?(E=c,P=h,F=x,X=v,c>=0?(y=u,M=l,T=d,C=f,I=p,L=g,k=S,G=m):(y=l,M=u,T=f,C=d,I=g,L=p,k=m,G=S)):(E=u,P=d,F=p,X=S,u>=0?(y=l,M=c,T=f,C=h,I=g,L=x,k=m,G=v):(y=c,M=l,T=h,C=f,I=x,L=g,k=v,G=m)),E===0)return null;let U=y/E,V=M/E,W=1/E,J=T-U*P,at=C-V*P,Z=I-U*F,ut=L-V*F,dt=k-U*X,Et=G-V*X,rt=dt*ut-Et*Z,Rt=J*Et-at*dt,Zt=Z*at-ut*J;if(i){if(rt<0||Rt<0||Zt<0)return null}else if((rt<0||Rt<0||Zt<0)&&(rt>0||Rt>0||Zt>0))return null;let H=rt+Rt+Zt;if(H===0)return null;let st=W*(rt*P+Rt*F+Zt*X);return(H>0?st<0:st>0)?null:this.at(st/H,r)}applyMatrix4(t){return this.origin.applyMatrix4(t),this.direction.transformDirection(t),this}equals(t){return t.origin.equals(this.origin)&&t.direction.equals(this.direction)}clone(){return new this.constructor().copy(this)}},Mi=class extends Qn{constructor(t){super(),this.isMeshBasicMaterial=!0,this.type="MeshBasicMaterial",this.color=new Ot(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new ci,this.combine=uf,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.color.copy(t.color),this.map=t.map,this.lightMap=t.lightMap,this.lightMapIntensity=t.lightMapIntensity,this.aoMap=t.aoMap,this.aoMapIntensity=t.aoMapIntensity,this.specularMap=t.specularMap,this.alphaMap=t.alphaMap,this.envMap=t.envMap,this.envMapRotation.copy(t.envMapRotation),this.combine=t.combine,this.reflectivity=t.reflectivity,this.refractionRatio=t.refractionRatio,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.wireframeLinecap=t.wireframeLinecap,this.wireframeLinejoin=t.wireframeLinejoin,this.fog=t.fog,this}},Gp=new wt,or=new ti,Nl=new Tn,Wp=new D,Dl=new D,Ul=new D,Fl=new D,Xp=new D,qp=new D,Yp=new D,Bl=new Dt,Ol=new Dt,zl=new Dt,kh=new ce,kl=new ce,Kp=new D,Vl=new D,de=class extends je{constructor(t=new Pe,e=new Mi){super(),this.isMesh=!0,this.type="Mesh",this.geometry=t,this.material=e,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.count=1,this.updateMorphTargets()}copy(t,e){return super.copy(t,e),t.morphTargetInfluences!==void 0?this.morphTargetInfluences=t.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,t.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},t.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(t.material)?t.material.slice():t.material,this.geometry=t.geometry,this.count=t.count,this}updateMorphTargets(){let e=this.geometry.morphAttributes,n=Object.keys(e);if(n.length>0){let i=e[n[0]];if(i!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,o=i.length;r<o;r++){let a=i[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[a]=r}}}}getVertexPosition(t,e){return this.getVertexAttribute("position",t,e)}getVertexAttribute(t,e,n){let i=this.geometry,r=i.attributes[t],o=i.morphAttributes[t],a=i.morphTargetsRelative;n.fromBufferAttribute(r,e);let l=this.morphTargetInfluences;if(o&&l){kl.setScalar(0);for(let c=0,u=o.length;c<u;c++){let f=l[c];f!==0&&(kh.fromBufferAttribute(o[c],e),a?kl.addScaledVector(kh,f):kl.addScaledVector(kh.sub(n),f))}n.add(kl)}return n}intersectsFrustum(t){return t.intersectsObject(this)}raycast(t,e){let n=this.geometry,i=this.material,r=this.matrixWorld;i!==void 0&&(n.boundingSphere===null&&n.computeBoundingSphere(),Nl.copy(n.boundingSphere),Nl.applyMatrix4(r),or.copy(t.ray).recast(t.near),!(Nl.containsPoint(or.origin)===!1&&(or.intersectSphere(Nl,Wp)===null||or.origin.distanceToSquared(Wp)>(t.far-t.near)**2))&&(Gp.copy(r).invert(),or.copy(t.ray).applyMatrix4(Gp),!(n.boundingBox!==null&&or.intersectsBox(n.boundingBox)===!1)&&this._computeIntersections(t,e,or)))}_computeIntersections(t,e,n){let i,r=this.geometry,o=this.material,a=r.index,l=r.attributes.position,c=r.attributes.uv,u=r.attributes.uv1,f=r.attributes.normal,h=r.groups,d=r.drawRange;if(a!==null)if(Array.isArray(o))for(let g=0,x=h.length;g<x;g++){let p=h[g],m=o[p.materialIndex],v=Math.max(p.start,d.start),S=Math.min(a.count,Math.min(p.start+p.count,d.start+d.count));for(let _=v,b=S;_<b;_+=3){let w=a.getX(_),y=a.getX(_+1),M=a.getX(_+2);i=Hl(this,m,t,n,c,u,f,w,y,M),i&&(i.faceIndex=Math.floor(_/3),i.face.materialIndex=p.materialIndex,e.push(i))}}else{let g=Math.max(0,d.start),x=Math.min(a.count,d.start+d.count);for(let p=g,m=x;p<m;p+=3){let v=a.getX(p),S=a.getX(p+1),_=a.getX(p+2);i=Hl(this,o,t,n,c,u,f,v,S,_),i&&(i.faceIndex=Math.floor(p/3),e.push(i))}}else if(l!==void 0)if(Array.isArray(o))for(let g=0,x=h.length;g<x;g++){let p=h[g],m=o[p.materialIndex],v=Math.max(p.start,d.start),S=Math.min(l.count,Math.min(p.start+p.count,d.start+d.count));for(let _=v,b=S;_<b;_+=3){let w=_,y=_+1,M=_+2;i=Hl(this,m,t,n,c,u,f,w,y,M),i&&(i.faceIndex=Math.floor(_/3),i.face.materialIndex=p.materialIndex,e.push(i))}}else{let g=Math.max(0,d.start),x=Math.min(l.count,d.start+d.count);for(let p=g,m=x;p<m;p+=3){let v=p,S=p+1,_=p+2;i=Hl(this,o,t,n,c,u,f,v,S,_),i&&(i.faceIndex=Math.floor(p/3),e.push(i))}}}};function uy(s,t,e,n,i,r,o,a){let l;if(t.side===_n?l=n.intersectTriangle(o,r,i,!0,a):l=n.intersectTriangle(i,r,o,t.side===Yn,a),l===null)return null;Vl.copy(a),Vl.applyMatrix4(s.matrixWorld);let c=e.ray.origin.distanceTo(Vl);return c<e.near||c>e.far?null:{distance:c,point:Vl.clone(),object:s}}function Hl(s,t,e,n,i,r,o,a,l,c){s.getVertexAttribute("position",a,Dl),s.getVertexAttribute("position",l,Ul),s.getVertexAttribute("position",c,Fl);let u=uy(s,t,e,n,Dl,Ul,Fl,Kp);if(u){let f=new D;ui.getBarycoord(Kp,Dl,Ul,Fl,f),i&&(s.getVertexAttribute("uv",a,Bl),s.getVertexAttribute("uv",l,Ol),s.getVertexAttribute("uv",c,zl),u.uv=new Dt().addScaledVector(Bl,f.x).addScaledVector(Ol,f.y).addScaledVector(zl,f.z)),r&&(s.getVertexAttribute("uv1",a,Bl),s.getVertexAttribute("uv1",l,Ol),s.getVertexAttribute("uv1",c,zl),u.uv1=new Dt().addScaledVector(Bl,f.x).addScaledVector(Ol,f.y).addScaledVector(zl,f.z)),o&&(s.getVertexAttribute("normal",a,Xp),s.getVertexAttribute("normal",l,qp),s.getVertexAttribute("normal",c,Yp),u.normal=new D().addScaledVector(Xp,f.x).addScaledVector(qp,f.y).addScaledVector(Yp,f.z),u.normal.dot(n.direction)>0&&u.normal.multiplyScalar(-1));let h={a,b:l,c,normal:new D,materialIndex:0};ui.getNormal(Dl,Ul,Fl,h.normal),u.face=h,u.barycoord=f}return u}var ra=new ce,Zp=new ce,Jp=new ce,$p=new ce,oa=new ce,Gl=new D,Vh=new Tn,jp=new wt,Hh=new ti,xa=class extends de{constructor(t,e){super(t,e),this.isSkinnedMesh=!0,this.type="SkinnedMesh",this.bindMode=Yh,this.bindMatrix=new wt,this.bindMatrixInverse=new wt,this.boundingBox=null,this.boundingSphere=null}computeBoundingBox(){let t=this.geometry;this.boundingBox===null&&(this.boundingBox=new ye),this.boundingBox.makeEmpty();let e=t.getAttribute("position");for(let n=0;n<e.count;n++)this.getVertexPosition(n,Gl),this.boundingBox.expandByPoint(Gl)}computeBoundingSphere(){let t=this.geometry;this.boundingSphere===null&&(this.boundingSphere=new Tn),this.boundingSphere.makeEmpty();let e=t.getAttribute("position");for(let n=0;n<e.count;n++)this.getVertexPosition(n,Gl),this.boundingSphere.expandByPoint(Gl)}copy(t,e){return super.copy(t,e),this.bindMode=t.bindMode,this.bindMatrix.copy(t.bindMatrix),this.bindMatrixInverse.copy(t.bindMatrixInverse),this.skeleton=t.skeleton,this.boundingBox=t.boundingBox!==null?t.boundingBox.clone():null,this.boundingSphere=t.boundingSphere!==null?t.boundingSphere.clone():null,this}raycast(t,e){let n=this.material,i=this.matrixWorld;n!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),Vh.copy(this.boundingSphere),Vh.applyMatrix4(i),t.ray.intersectsSphere(Vh)!==!1&&(jp.copy(i).invert(),Hh.copy(t.ray).applyMatrix4(jp),!(this.boundingBox!==null&&Hh.intersectsBox(this.boundingBox)===!1)&&this._computeIntersections(t,e,Hh)))}getVertexAttribute(t,e,n){return super.getVertexAttribute(t,e,n),t==="position"?this.applyBoneTransform(e,n):(t==="normal"||t==="tangent")&&(oa.set(n.x,n.y,n.z,0),this.applyBoneTransform(e,oa),n.x=oa.x,n.y=oa.y,n.z=oa.z),n}bind(t,e){this.skeleton=t,e===void 0&&(this.updateMatrixWorld(!0),this.skeleton.calculateInverses(),e=this.matrixWorld),this.bindMatrix.copy(e),this.bindMatrixInverse.copy(e).invert()}pose(){this.skeleton.pose()}normalizeSkinWeights(){let t=new ce,e=this.geometry.attributes.skinWeight;for(let n=0,i=e.count;n<i;n++){t.fromBufferAttribute(e,n);let r=1/t.manhattanLength();r!==1/0?t.multiplyScalar(r):t.set(1,0,0,0),e.setXYZW(n,t.x,t.y,t.z,t.w)}}updateMatrixWorld(t){super.updateMatrixWorld(t),this.bindMode===Yh?this.bindMatrixInverse.copy(this.matrixWorld).invert():this.bindMode===km?this.bindMatrixInverse.copy(this.bindMatrix).invert():Ft("SkinnedMesh: Unrecognized bindMode: "+this.bindMode)}applyBoneTransform(t,e){let n=this.skeleton,i=this.geometry;Zp.fromBufferAttribute(i.attributes.skinIndex,t),Jp.fromBufferAttribute(i.attributes.skinWeight,t),e.isVector4?(ra.copy(e),e.set(0,0,0,0)):(ra.set(e.x,e.y,e.z,1),e.set(0,0,0)),ra.applyMatrix4(this.bindMatrix);for(let r=0;r<4;r++){let o=Jp.getComponent(r);if(o!==0){let a=Zp.getComponent(r);$p.copy(ra).applyMatrix4(n.boneInverses[a]).applyMatrix4(n.bones[a].matrixWorld),e.addScaledVector($p,o)}}return e.isVector4&&(e.w=ra.w),e.applyMatrix4(this.bindMatrixInverse)}},ho=class extends je{constructor(){super(),this.isBone=!0,this.type="Bone"}},hi=class extends $e{constructor(t=null,e=1,n=1,i,r,o,a,l,c=Ve,u=Ve,f,h){super(null,o,a,l,c,u,i,r,f,h),this.isDataTexture=!0,this.image={data:t,width:e,height:n},this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}},Qp=new wt,hy=new wt,ya=class s{constructor(t=[],e=[]){this.uuid=Zi(),this.bones=t.slice(0),this.boneInverses=e,this.boneMatrices=null,this.previousBoneMatrices=null,this.boneTexture=null,this.previousBoneTexture=null,this.init()}init(){let t=this.bones,e=this.boneInverses;if(this.boneMatrices=new Float32Array(t.length*16),e.length===0)this.calculateInverses();else if(t.length!==e.length){Ft("Skeleton: Number of inverse bone matrices does not match amount of bones."),this.boneInverses=[];for(let n=0,i=this.bones.length;n<i;n++)this.boneInverses.push(new wt)}}calculateInverses(){this.boneInverses.length=0;for(let t=0,e=this.bones.length;t<e;t++){let n=new wt;this.bones[t]&&n.copy(this.bones[t].matrixWorld).invert(),this.boneInverses.push(n)}}pose(){for(let t=0,e=this.bones.length;t<e;t++){let n=this.bones[t];n&&n.matrixWorld.copy(this.boneInverses[t]).invert()}for(let t=0,e=this.bones.length;t<e;t++){let n=this.bones[t];n&&(n.parent&&n.parent.isBone?(n.matrix.copy(n.parent.matrixWorld).invert(),n.matrix.multiply(n.matrixWorld)):n.matrix.copy(n.matrixWorld),n.matrix.decompose(n.position,n.quaternion,n.scale))}}update(){let t=this.bones,e=this.boneInverses,n=this.boneMatrices,i=this.boneTexture;for(let r=0,o=t.length;r<o;r++){let a=t[r]?t[r].matrixWorld:hy;Qp.multiplyMatrices(a,e[r]),Qp.toArray(n,r*16)}i!==null&&(i.needsUpdate=!0)}clone(){return new s(this.bones,this.boneInverses)}computeBoneTexture(){let t=Math.sqrt(this.bones.length*4);t=Math.ceil(t/4)*4,t=Math.max(t,4);let e=new Float32Array(t*t*4);e.set(this.boneMatrices);let n=new hi(e,t,t,ii,An);return n.needsUpdate=!0,this.boneMatrices=e,this.boneTexture=n,this}getBoneByName(t){for(let e=0,n=this.bones.length;e<n;e++){let i=this.bones[e];if(i.name===t)return i}}dispose(){this.boneTexture!==null&&(this.boneTexture.dispose(),this.boneTexture=null),this.previousBoneTexture!==null&&(this.previousBoneTexture.dispose(),this.previousBoneTexture=null)}fromJSON(t,e){this.uuid=t.uuid;for(let n=0,i=t.bones.length;n<i;n++){let r=t.bones[n],o=e[r];o===void 0&&(Ft("Skeleton: No bone found with UUID:",r),o=new ho),this.bones.push(o),this.boneInverses.push(new wt().fromArray(t.boneInverses[n]))}return this.init(),this}toJSON(){let t={metadata:{version:4.7,type:"Skeleton",generator:"Skeleton.toJSON"},bones:[],boneInverses:[]};t.uuid=this.uuid;let e=this.bones,n=this.boneInverses;for(let i=0,r=e.length;i<r;i++){let o=e[i];t.bones.push(o.uuid);let a=n[i];t.boneInverses.push(a.toArray())}return t}},Un=class extends Ge{constructor(t,e,n,i=1){super(t,e,n),this.isInstancedBufferAttribute=!0,this.meshPerAttribute=i}copy(t){return super.copy(t),this.meshPerAttribute=t.meshPerAttribute,this}toJSON(){let t=super.toJSON();return t.meshPerAttribute=this.meshPerAttribute,t.isInstancedBufferAttribute=!0,t}},Yr=new wt,tm=new wt,Wl=[],em=new ye,fy=new wt,aa=new de,la=new Tn,fi=class extends de{constructor(t,e,n){super(t,e),this.isInstancedMesh=!0,this.instanceMatrix=new Un(new Float32Array(n*16),16),this.instanceColor=null,this.morphTexture=null,this.previousMorphTexture=null,this.count=n,this.boundingBox=null,this.boundingSphere=null;for(let i=0;i<n;i++)this.setMatrixAt(i,fy)}computeBoundingBox(){let t=this.geometry,e=this.count;this.boundingBox===null&&(this.boundingBox=new ye),t.boundingBox===null&&t.computeBoundingBox(),this.boundingBox.makeEmpty();for(let n=0;n<e;n++)this.getMatrixAt(n,Yr),em.copy(t.boundingBox).applyMatrix4(Yr),this.boundingBox.union(em)}computeBoundingSphere(){let t=this.geometry,e=this.count;this.boundingSphere===null&&(this.boundingSphere=new Tn),t.boundingSphere===null&&t.computeBoundingSphere(),this.boundingSphere.makeEmpty();for(let n=0;n<e;n++)this.getMatrixAt(n,Yr),la.copy(t.boundingSphere).applyMatrix4(Yr),this.boundingSphere.union(la)}copy(t,e){return super.copy(t,e),this.instanceMatrix.copy(t.instanceMatrix),this.morphTexture=t.morphTexture!==null?t.morphTexture.clone():null,this.instanceColor=t.instanceColor!==null?t.instanceColor.clone():null,this.count=t.count,this.boundingBox=t.boundingBox!==null?t.boundingBox.clone():null,this.boundingSphere=t.boundingSphere!==null?t.boundingSphere.clone():null,this}getColorAt(t,e){return this.instanceColor===null?e.setRGB(1,1,1):e.fromArray(this.instanceColor.array,t*3)}getMatrixAt(t,e){return e.fromArray(this.instanceMatrix.array,t*16)}getMorphAt(t,e){let n=e.morphTargetInfluences,i=this.morphTexture.source.data.data,r=n.length+1,o=t*r+1;for(let a=0;a<n.length;a++)n[a]=i[o+a]}raycast(t,e){let n=this.matrixWorld,i=this.count;if(aa.geometry=this.geometry,aa.material=this.material,aa.material!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),la.copy(this.boundingSphere),la.applyMatrix4(n),t.ray.intersectsSphere(la)!==!1))for(let r=0;r<i;r++){this.getMatrixAt(r,Yr),tm.multiplyMatrices(n,Yr),aa.matrixWorld=tm,aa.raycast(t,Wl);for(let o=0,a=Wl.length;o<a;o++){let l=Wl[o];l.instanceId=r,l.object=this,e.push(l)}Wl.length=0}}setColorAt(t,e){return this.instanceColor===null&&(this.instanceColor=new Un(new Float32Array(this.instanceMatrix.count*3).fill(1),3)),e.toArray(this.instanceColor.array,t*3),this}setMatrixAt(t,e){return e.toArray(this.instanceMatrix.array,t*16),this}setMorphAt(t,e){let n=e.morphTargetInfluences,i=n.length+1;this.morphTexture===null&&(this.morphTexture=new hi(new Float32Array(i*this.count),i,this.count,Dc,An));let r=this.morphTexture.source.data.data,o=0;for(let c=0;c<n.length;c++)o+=n[c];let a=this.geometry.morphTargetsRelative?1:1-o,l=i*t;return r[l]=a,r.set(n,l+1),this}updateMorphTargets(){}dispose(){super.dispose(),this.instanceMatrix.dispose(),this.instanceColor!==null&&this.instanceColor.dispose(),this.morphTexture!==null&&(this.morphTexture.dispose(),this.morphTexture=null),this.previousMorphTexture!==null&&(this.previousMorphTexture.dispose(),this.previousMorphTexture=null)}},ar=new Tn,dy=new Dt(.5,.5),Xl=new D,Wi=class{constructor(t=new Hn,e=new Hn,n=new Hn,i=new Hn,r=new Hn,o=new Hn){this.planes=[t,e,n,i,r,o]}set(t,e,n,i,r,o){let a=this.planes;return a[0].copy(t),a[1].copy(e),a[2].copy(n),a[3].copy(i),a[4].copy(r),a[5].copy(o),this}copy(t){let e=this.planes;for(let n=0;n<6;n++)e[n].copy(t.planes[n]);return this}setFromProjectionMatrix(t,e=_i,n=!1){let i=this.planes,r=t.elements,o=r[0],a=r[1],l=r[2],c=r[3],u=r[4],f=r[5],h=r[6],d=r[7],g=r[8],x=r[9],p=r[10],m=r[11],v=r[12],S=r[13],_=r[14],b=r[15];if(i[0].setComponents(c-o,d-u,m-g,b-v).normalize(),i[1].setComponents(c+o,d+u,m+g,b+v).normalize(),i[2].setComponents(c+a,d+f,m+x,b+S).normalize(),i[3].setComponents(c-a,d-f,m-x,b-S).normalize(),n)i[4].setComponents(l,h,p,_).normalize(),i[5].setComponents(c-l,d-h,m-p,b-_).normalize();else if(i[4].setComponents(c-l,d-h,m-p,b-_).normalize(),e===_i)i[5].setComponents(c+l,d+h,m+p,b+_).normalize();else if(e===no)i[5].setComponents(l,h,p,_).normalize();else throw new Error("THREE.Frustum.setFromProjectionMatrix(): Invalid coordinate system: "+e);return this}intersectsObject(t){if(t.boundingSphere!==void 0)t.boundingSphere===null&&t.computeBoundingSphere(),ar.copy(t.boundingSphere).applyMatrix4(t.matrixWorld);else{let e=t.geometry;e.boundingSphere===null&&e.computeBoundingSphere(),ar.copy(e.boundingSphere).applyMatrix4(t.matrixWorld)}return this.intersectsSphere(ar)}intersectsSprite(t){ar.center.set(0,0,0);let e=dy.distanceTo(t.center);return ar.radius=.7071067811865476+e,ar.applyMatrix4(t.matrixWorld),this.intersectsSphere(ar)}intersectsSphere(t){let e=this.planes,n=t.center,i=-t.radius;for(let r=0;r<6;r++)if(e[r].distanceToPoint(n)<i)return!1;return!0}intersectsBox(t){let e=this.planes;for(let n=0;n<6;n++){let i=e[n];if(Xl.x=i.normal.x>0?t.max.x:t.min.x,Xl.y=i.normal.y>0?t.max.y:t.min.y,Xl.z=i.normal.z>0?t.max.z:t.min.z,i.distanceToPoint(Xl)<0)return!1}return!0}containsPoint(t){let e=this.planes;for(let n=0;n<6;n++)if(e[n].distanceToPoint(t)<0)return!1;return!0}clone(){return new this.constructor().copy(this)}},nm=new wt,fc=class s{constructor(){this.coordinateSystem=_i,this._frustums=[],this._count=0}setFromArrayCamera(t){let e=t.cameras,n=this._frustums;for(let i=0;i<e.length;i++){let r=e[i];nm.multiplyMatrices(r.projectionMatrix,r.matrixWorldInverse),n[i]===void 0&&(n[i]=new Wi),n[i].setFromProjectionMatrix(nm,r.coordinateSystem,r.reversedDepth)}return this._count=e.length,this}getFrustum(t){return this._frustums[t]}intersectsObject(t){let e=this._frustums;for(let n=0;n<this._count;n++)if(e[n].intersectsObject(t))return!0;return!1}intersectsSprite(t){let e=this._frustums;for(let n=0;n<this._count;n++)if(e[n].intersectsSprite(t))return!0;return!1}intersectsSphere(t){let e=this._frustums;for(let n=0;n<this._count;n++)if(e[n].intersectsSphere(t))return!0;return!1}intersectsBox(t){let e=this._frustums;for(let n=0;n<this._count;n++)if(e[n].intersectsBox(t))return!0;return!1}containsPoint(t){let e=this._frustums;for(let n=0;n<this._count;n++)if(e[n].containsPoint(t))return!0;return!1}copy(t){this.coordinateSystem=t.coordinateSystem;let e=this._frustums,n=t._frustums;for(let i=0;i<t._count;i++)e[i]===void 0&&(e[i]=new Wi),e[i].copy(n[i]);return this._count=t._count,this}clone(){return new s().copy(this)}};var fo=class extends Qn{constructor(t){super(),this.isLineBasicMaterial=!0,this.type="LineBasicMaterial",this.color=new Ot(16777215),this.map=null,this.linewidth=1,this.linecap="round",this.linejoin="round",this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.color.copy(t.color),this.map=t.map,this.linewidth=t.linewidth,this.linecap=t.linecap,this.linejoin=t.linejoin,this.fog=t.fog,this}},dc=new D,pc=new D,im=new wt,ca=new ti,ql=new Tn,Gh=new D,sm=new D,hr=class extends je{constructor(t=new Pe,e=new fo){super(),this.isLine=!0,this.type="Line",this.geometry=t,this.material=e,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.updateMorphTargets()}copy(t,e){return super.copy(t,e),t.morphTargetInfluences!==void 0?this.morphTargetInfluences=t.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,t.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},t.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(t.material)?t.material.slice():t.material,this.geometry=t.geometry,this}computeLineDistances(){let t=this.geometry;if(t.index===null){let e=t.attributes.position,n=[0];for(let i=1,r=e.count;i<r;i++)dc.fromBufferAttribute(e,i-1),pc.fromBufferAttribute(e,i),n[i]=n[i-1],n[i]+=dc.distanceTo(pc);t.setAttribute("lineDistance",new jt(n,1))}else Ft("Line.computeLineDistances(): Computation only possible with non-indexed BufferGeometry.");return this}intersectsFrustum(t){return t.intersectsObject(this)}raycast(t,e){let n=this.geometry,i=this.matrixWorld,r=t.params.Line.threshold,o=n.drawRange;if(n.boundingSphere===null&&n.computeBoundingSphere(),ql.copy(n.boundingSphere),ql.applyMatrix4(i),ql.radius+=r,t.ray.intersectsSphere(ql)===!1)return;im.copy(i).invert(),ca.copy(t.ray).applyMatrix4(im);let a=r/i.getMaxScaleOnAxis(),l=a*a,c=this.isLineSegments?2:1,u=n.index,h=n.attributes.position;if(u!==null){let d=Math.max(0,o.start),g=Math.min(u.count,o.start+o.count);for(let x=d,p=g-1;x<p;x+=c){let m=u.getX(x),v=u.getX(x+1),S=Yl(this,t,ca,l,m,v,x);S&&e.push(S)}if(this.isLineLoop){let x=u.getX(g-1),p=u.getX(d),m=Yl(this,t,ca,l,x,p,g-1);m&&e.push(m)}}else{let d=Math.max(0,o.start),g=Math.min(h.count,o.start+o.count);for(let x=d,p=g-1;x<p;x+=c){let m=Yl(this,t,ca,l,x,x+1,x);m&&e.push(m)}if(this.isLineLoop){let x=Yl(this,t,ca,l,g-1,d,g-1);x&&e.push(x)}}}updateMorphTargets(){let e=this.geometry.morphAttributes,n=Object.keys(e);if(n.length>0){let i=e[n[0]];if(i!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,o=i.length;r<o;r++){let a=i[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[a]=r}}}}};function Yl(s,t,e,n,i,r,o){let a=s.geometry.attributes.position;if(dc.fromBufferAttribute(a,i),pc.fromBufferAttribute(a,r),e.distanceSqToSegment(dc,pc,Gh,sm)>n)return;Gh.applyMatrix4(s.matrixWorld);let c=t.ray.origin.distanceTo(Gh);if(!(c<t.near||c>t.far))return{distance:c,point:sm.clone().applyMatrix4(s.matrixWorld),index:o,face:null,faceIndex:null,barycoord:null,object:s}}var rm=new D,om=new D,va=class extends hr{constructor(t,e){super(t,e),this.isLineSegments=!0,this.type="LineSegments"}computeLineDistances(){let t=this.geometry;if(t.index===null){let e=t.attributes.position,n=[];for(let i=0,r=e.count;i<r;i+=2)rm.fromBufferAttribute(e,i),om.fromBufferAttribute(e,i+1),n[i]=i===0?0:n[i-1],n[i+1]=n[i]+rm.distanceTo(om);t.setAttribute("lineDistance",new jt(n,1))}else Ft("LineSegments.computeLineDistances(): Computation only possible with non-indexed BufferGeometry.");return this}},_a=class extends hr{constructor(t,e){super(t,e),this.isLineLoop=!0,this.type="LineLoop"}},po=class extends Qn{constructor(t){super(),this.isPointsMaterial=!0,this.type="PointsMaterial",this.color=new Ot(16777215),this.map=null,this.alphaMap=null,this.size=1,this.sizeAttenuation=!0,this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.color.copy(t.color),this.map=t.map,this.alphaMap=t.alphaMap,this.size=t.size,this.sizeAttenuation=t.sizeAttenuation,this.fog=t.fog,this}},am=new wt,jh=new ti,Kl=new Tn,Zl=new D,Sa=class extends je{constructor(t=new Pe,e=new po){super(),this.isPoints=!0,this.type="Points",this.geometry=t,this.material=e,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.updateMorphTargets()}copy(t,e){return super.copy(t,e),t.morphTargetInfluences!==void 0?this.morphTargetInfluences=t.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,t.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},t.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(t.material)?t.material.slice():t.material,this.geometry=t.geometry,this}intersectsFrustum(t){return t.intersectsObject(this)}raycast(t,e){let n=this.geometry,i=this.matrixWorld,r=t.params.Points.threshold,o=n.drawRange;if(n.boundingSphere===null&&n.computeBoundingSphere(),Kl.copy(n.boundingSphere),Kl.applyMatrix4(i),Kl.radius+=r,t.ray.intersectsSphere(Kl)===!1)return;am.copy(i).invert(),jh.copy(t.ray).applyMatrix4(am);let a=r/i.getMaxScaleOnAxis(),l=a*a,c=n.index,f=n.attributes.position;if(c!==null){let h=Math.max(0,o.start),d=Math.min(c.count,o.start+o.count);for(let g=h,x=d;g<x;g++){let p=c.getX(g);Zl.fromBufferAttribute(f,p),lm(Zl,p,l,i,t,e,this)}}else{let h=Math.max(0,o.start),d=Math.min(f.count,o.start+o.count);for(let g=h,x=d;g<x;g++)Zl.fromBufferAttribute(f,g),lm(Zl,g,l,i,t,e,this)}}updateMorphTargets(){let e=this.geometry.morphAttributes,n=Object.keys(e);if(n.length>0){let i=e[n[0]];if(i!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,o=i.length;r<o;r++){let a=i[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[a]=r}}}}};function lm(s,t,e,n,i,r,o){let a=jh.distanceSqToPoint(s);if(a<e){let l=new D;jh.closestPointToPoint(s,l),l.applyMatrix4(n);let c=i.ray.origin.distanceTo(l);if(c<i.near||c>i.far)return;r.push({distance:c,distanceToRay:Math.sqrt(a),point:l,index:t,face:null,faceIndex:null,barycoord:null,object:o})}}var Ma=class extends $e{constructor(t=[],e,n,i,r,o,a,l,c,u,f,h){super(null,o,a,l,c,u,i,r,f,h),this.isCompressedTexture=!0,this.image={width:e,height:n},this.mipmaps=t,this.flipY=!1,this.generateMipmaps=!1}};var ba=class extends $e{constructor(t=[],e=Ss,n,i,r,o,a,l,c,u){super(t,e,n,i,r,o,a,l,c,u),this.isCubeTexture=!0,this.flipY=!1}get images(){return this.image}set images(t){this.image=t}},wa=class extends $e{constructor(t,e,n,i,r,o,a,l,c){super(t,e,n,i,r,o,a,l,c),this.isCanvasTexture=!0,this.needsUpdate=!0}};var ds=class extends $e{constructor(t,e,n=Li,i,r,o,a=Ve,l=Ve,c,u=Hi,f=1){if(u!==Hi&&u!==Ki)throw new Error("THREE.DepthTexture: format must be either THREE.DepthFormat or THREE.DepthStencilFormat");let h={width:t,height:e,depth:f};super(h,i,r,o,a,l,u,n,c),this.isDepthTexture=!0,this.flipY=!1,this.generateMipmaps=!1,this.compareFunction=null}copy(t){return super.copy(t),this.source=new ro(Object.assign({},t.image)),this.compareFunction=t.compareFunction,this}toJSON(t){let e=super.toJSON(t);return e.compareFunction=this.compareFunction,e}},Ta=class extends ds{constructor(t,e=Li,n=Ss,i,r,o=Ve,a=Ve,l,c=Hi){let u={width:t,height:t,depth:1},f=[u,u,u,u,u,u];super(t,t,e,n,i,r,o,a,l,c),this.image=f,this.isCubeDepthTexture=!0,this.isCubeTexture=!0}get images(){return this.image}set images(t){this.image=t}},Ea=class extends $e{constructor(t=null){super(),this.sourceTexture=t,this.isExternalTexture=!0}copy(t){return super.copy(t),this.sourceTexture=t.sourceTexture,this}},mo=class s extends Pe{constructor(t=1,e=1,n=1,i=1,r=1,o=1){super(),this.type="BoxGeometry",this.parameters={width:t,height:e,depth:n,widthSegments:i,heightSegments:r,depthSegments:o};let a=this;i=Math.floor(i),r=Math.floor(r),o=Math.floor(o);let l=[],c=[],u=[],f=[],h=0,d=0;g("z","y","x",-1,-1,n,e,t,o,r,0),g("z","y","x",1,-1,n,e,-t,o,r,1),g("x","z","y",1,1,t,n,e,i,o,2),g("x","z","y",1,-1,t,n,-e,i,o,3),g("x","y","z",1,-1,t,e,n,i,r,4),g("x","y","z",-1,-1,t,e,-n,i,r,5),this.setIndex(l),this.setAttribute("position",new jt(c,3)),this.setAttribute("normal",new jt(u,3)),this.setAttribute("uv",new jt(f,2));function g(x,p,m,v,S,_,b,w,y,M,E){let T=_/y,C=b/M,P=_/2,I=b/2,L=w/2,F=y+1,k=M+1,G=0,X=0,U=new D;for(let V=0;V<k;V++){let W=V*C-I;for(let J=0;J<F;J++){let at=J*T-P;U[x]=at*v,U[p]=W*S,U[m]=L,c.push(U.x,U.y,U.z),U[x]=0,U[p]=0,U[m]=w>0?1:-1,u.push(U.x,U.y,U.z),f.push(J/y),f.push(1-V/M),G+=1}}for(let V=0;V<M;V++)for(let W=0;W<y;W++){let J=h+W+F*V,at=h+W+F*(V+1),Z=h+(W+1)+F*(V+1),ut=h+(W+1)+F*V;l.push(J,at,ut),l.push(at,Z,ut),X+=6}a.addGroup(d,X,E),d+=X,h+=G}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new s(t.width,t.height,t.depth,t.widthSegments,t.heightSegments,t.depthSegments)}};var Aa=class s extends Pe{constructor(t=1,e=32,n=0,i=Math.PI*2){super(),this.type="CircleGeometry",this.parameters={radius:t,segments:e,thetaStart:n,thetaLength:i},e=Math.max(3,e);let r=[],o=[],a=[],l=[],c=new D,u=new Dt;o.push(0,0,0),a.push(0,0,1),l.push(.5,.5);for(let f=0,h=3;f<=e;f++,h+=3){let d=n+f/e*i;c.x=t*Math.cos(d),c.y=t*Math.sin(d),o.push(c.x,c.y,c.z),a.push(0,0,1),u.x=(o[h]/t+1)/2,u.y=(o[h+1]/t+1)/2,l.push(u.x,u.y)}for(let f=1;f<=e;f++)r.push(f,f+1,0);this.setIndex(r),this.setAttribute("position",new jt(o,3)),this.setAttribute("normal",new jt(a,3)),this.setAttribute("uv",new jt(l,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new s(t.radius,t.segments,t.thetaStart,t.thetaLength)}},mc=class s extends Pe{constructor(t=1,e=1,n=1,i=32,r=1,o=!1,a=0,l=Math.PI*2){super(),this.type="CylinderGeometry",this.parameters={radiusTop:t,radiusBottom:e,height:n,radialSegments:i,heightSegments:r,openEnded:o,thetaStart:a,thetaLength:l};let c=this;i=Math.floor(i),r=Math.floor(r);let u=[],f=[],h=[],d=[],g=0,x=[],p=n/2,m=0;v(),o===!1&&(t>0&&S(!0),e>0&&S(!1)),this.setIndex(u),this.setAttribute("position",new jt(f,3)),this.setAttribute("normal",new jt(h,3)),this.setAttribute("uv",new jt(d,2));function v(){let _=new D,b=new D,w=0,y=(e-t)/n;for(let M=0;M<=r;M++){let E=[],T=M/r,C=T*(e-t)+t;for(let P=0;P<=i;P++){let I=P/i,L=I*l+a,F=Math.sin(L),k=Math.cos(L);b.x=C*F,b.y=-T*n+p,b.z=C*k,f.push(b.x,b.y,b.z),_.set(F,y,k).normalize(),h.push(_.x,_.y,_.z),d.push(I,1-T),E.push(g++)}x.push(E)}for(let M=0;M<i;M++)for(let E=0;E<r;E++){let T=x[E][M],C=x[E+1][M],P=x[E+1][M+1],I=x[E][M+1];(t>0||E!==0)&&(u.push(T,C,I),w+=3),(e>0||E!==r-1)&&(u.push(C,P,I),w+=3)}c.addGroup(m,w,0),m+=w}function S(_){let b=g,w=new Dt,y=new D,M=0,E=_===!0?t:e,T=_===!0?1:-1;for(let P=1;P<=i;P++)f.push(0,p*T,0),h.push(0,T,0),d.push(.5,.5),g++;let C=g;for(let P=0;P<=i;P++){let L=P/i*l+a,F=Math.cos(L),k=Math.sin(L);y.x=E*k,y.y=p*T,y.z=E*F,f.push(y.x,y.y,y.z),h.push(0,T,0),w.x=F*.5+.5,w.y=k*.5*T+.5,d.push(w.x,w.y),g++}for(let P=0;P<i;P++){let I=b+P,L=C+P;_===!0?u.push(L,L+1,I):u.push(L+1,L,I),M+=3}c.addGroup(m,M,_===!0?1:2),m+=M}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new s(t.radiusTop,t.radiusBottom,t.height,t.radialSegments,t.heightSegments,t.openEnded,t.thetaStart,t.thetaLength)}},Ra=class s extends mc{constructor(t=1,e=1,n=32,i=1,r=!1,o=0,a=Math.PI*2){super(0,t,e,n,i,r,o,a),this.type="ConeGeometry",this.parameters={radius:t,height:e,radialSegments:n,heightSegments:i,openEnded:r,thetaStart:o,thetaLength:a}}static fromJSON(t){return new s(t.radius,t.height,t.radialSegments,t.heightSegments,t.openEnded,t.thetaStart,t.thetaLength)}},gc=class s extends Pe{constructor(t=[],e=[],n=1,i=0){super(),this.type="PolyhedronGeometry",this.parameters={vertices:t,indices:e,radius:n,detail:i};let r=[],o=[];a(i),c(n),u(),this.setAttribute("position",new jt(r,3)),this.setAttribute("normal",new jt(r.slice(),3)),this.setAttribute("uv",new jt(o,2)),i===0?this.computeVertexNormals():this.normalizeNormals();function a(v){let S=new D,_=new D,b=new D;for(let w=0;w<e.length;w+=3)d(e[w+0],S),d(e[w+1],_),d(e[w+2],b),l(S,_,b,v)}function l(v,S,_,b){let w=b+1,y=[];for(let M=0;M<=w;M++){y[M]=[];let E=v.clone().lerp(_,M/w),T=S.clone().lerp(_,M/w),C=w-M;for(let P=0;P<=C;P++)P===0&&M===w?y[M][P]=E:y[M][P]=E.clone().lerp(T,P/C)}for(let M=0;M<w;M++)for(let E=0;E<2*(w-M)-1;E++){let T=Math.floor(E/2);E%2===0?(h(y[M][T+1]),h(y[M+1][T]),h(y[M][T])):(h(y[M][T+1]),h(y[M+1][T+1]),h(y[M+1][T]))}}function c(v){let S=new D;for(let _=0;_<r.length;_+=3)S.x=r[_+0],S.y=r[_+1],S.z=r[_+2],S.normalize().multiplyScalar(v),r[_+0]=S.x,r[_+1]=S.y,r[_+2]=S.z}function u(){let v=new D;for(let S=0;S<r.length;S+=3){v.x=r[S+0],v.y=r[S+1],v.z=r[S+2];let _=p(v)/2/Math.PI+.5,b=m(v)/Math.PI+.5;o.push(_,1-b)}g(),f()}function f(){for(let v=0;v<o.length;v+=6){let S=o[v+0],_=o[v+2],b=o[v+4],w=Math.max(S,_,b),y=Math.min(S,_,b);w>.9&&y<.1&&(S<.2&&(o[v+0]+=1),_<.2&&(o[v+2]+=1),b<.2&&(o[v+4]+=1))}}function h(v){r.push(v.x,v.y,v.z)}function d(v,S){let _=v*3;S.x=t[_+0],S.y=t[_+1],S.z=t[_+2]}function g(){let v=new D,S=new D,_=new D,b=new D,w=new Dt,y=new Dt,M=new Dt;for(let E=0,T=0;E<r.length;E+=9,T+=6){v.set(r[E+0],r[E+1],r[E+2]),S.set(r[E+3],r[E+4],r[E+5]),_.set(r[E+6],r[E+7],r[E+8]),w.set(o[T+0],o[T+1]),y.set(o[T+2],o[T+3]),M.set(o[T+4],o[T+5]),b.copy(v).add(S).add(_).divideScalar(3);let C=p(b);x(w,T+0,v,C),x(y,T+2,S,C),x(M,T+4,_,C)}}function x(v,S,_,b){b<0&&v.x===1&&(o[S]=v.x-1),_.x===0&&_.z===0&&(o[S]=b/2/Math.PI+.5)}function p(v){return Math.atan2(v.z,-v.x)}function m(v){return Math.atan2(-v.y,Math.sqrt(v.x*v.x+v.z*v.z))}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new s(t.vertices,t.indices,t.radius,t.detail)}};var Ca=class s extends gc{constructor(t=1,e=0){let n=(1+Math.sqrt(5))/2,i=[-1,n,0,1,n,0,-1,-n,0,1,-n,0,0,-1,n,0,1,n,0,-1,-n,0,1,-n,n,0,-1,n,0,1,-n,0,-1,-n,0,1],r=[0,11,5,0,5,1,0,1,7,0,7,10,0,10,11,1,5,9,5,11,4,11,10,2,10,7,6,7,1,8,3,9,4,3,4,2,3,2,6,3,6,8,3,8,9,4,9,5,2,4,11,6,2,10,8,6,7,9,8,1];super(i,r,t,e),this.type="IcosahedronGeometry",this.parameters={radius:t,detail:e}}static fromJSON(t){return new s(t.radius,t.detail)}};var un=class s extends Pe{constructor(t=1,e=1,n=1,i=1){super(),this.type="PlaneGeometry",this.parameters={width:t,height:e,widthSegments:n,heightSegments:i};let r=t/2,o=e/2,a=Math.floor(n),l=Math.floor(i),c=a+1,u=l+1,f=t/a,h=e/l,d=[],g=[],x=[],p=[];for(let m=0;m<u;m++){let v=m*h-o;for(let S=0;S<c;S++){let _=S*f-r;g.push(_,-v,0),x.push(0,0,1),p.push(S/a),p.push(1-m/l)}}for(let m=0;m<l;m++)for(let v=0;v<a;v++){let S=v+c*m,_=v+c*(m+1),b=v+1+c*(m+1),w=v+1+c*m;d.push(S,_,w),d.push(_,b,w)}this.setIndex(d),this.setAttribute("position",new jt(g,3)),this.setAttribute("normal",new jt(x,3)),this.setAttribute("uv",new jt(p,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new s(t.width,t.height,t.widthSegments,t.heightSegments)}},Pa=class s extends Pe{constructor(t=.5,e=1,n=32,i=1,r=0,o=Math.PI*2){super(),this.type="RingGeometry",this.parameters={innerRadius:t,outerRadius:e,thetaSegments:n,phiSegments:i,thetaStart:r,thetaLength:o},n=Math.max(3,n),i=Math.max(1,i);let a=[],l=[],c=[],u=[],f=t,h=(e-t)/i,d=new D,g=new Dt;for(let x=0;x<=i;x++){for(let p=0;p<=n;p++){let m=r+p/n*o;d.x=f*Math.cos(m),d.y=f*Math.sin(m),l.push(d.x,d.y,d.z),c.push(0,0,1),g.x=(d.x/e+1)/2,g.y=(d.y/e+1)/2,u.push(g.x,g.y)}f+=h}for(let x=0;x<i;x++){let p=x*(n+1);for(let m=0;m<n;m++){let v=m+p,S=v,_=v+n+1,b=v+n+2,w=v+1;a.push(S,_,w),a.push(_,b,w)}}this.setIndex(a),this.setAttribute("position",new jt(l,3)),this.setAttribute("normal",new jt(c,3)),this.setAttribute("uv",new jt(u,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new s(t.innerRadius,t.outerRadius,t.thetaSegments,t.phiSegments,t.thetaStart,t.thetaLength)}};var fr=class s extends Pe{constructor(t=1,e=32,n=16,i=0,r=Math.PI*2,o=0,a=Math.PI){super(),this.type="SphereGeometry",this.parameters={radius:t,widthSegments:e,heightSegments:n,phiStart:i,phiLength:r,thetaStart:o,thetaLength:a},e=Math.max(3,Math.floor(e)),n=Math.max(2,Math.floor(n));let l=Math.min(o+a,Math.PI),c=0,u=[],f=new D,h=new D,d=[],g=[],x=[],p=[];for(let m=0;m<=n;m++){let v=[],S=m/n,_=o+S*a,b=t*Math.cos(_),w=Math.sqrt(t*t-b*b),y=0;m===0&&o===0?y=.5/e:m===n&&l===Math.PI&&(y=-.5/e);for(let M=0;M<=e;M++){let E=M/e,T=i+E*r;f.x=-w*Math.cos(T),f.y=b,f.z=w*Math.sin(T),g.push(f.x,f.y,f.z),h.copy(f).normalize(),x.push(h.x,h.y,h.z),p.push(E+y,1-S),v.push(c++)}u.push(v)}for(let m=0;m<n;m++)for(let v=0;v<e;v++){let S=u[m][v+1],_=u[m][v],b=u[m+1][v],w=u[m+1][v+1];(m!==0||o>0)&&d.push(S,_,w),(m!==n-1||l<Math.PI)&&d.push(_,b,w)}this.setIndex(d),this.setAttribute("position",new jt(g,3)),this.setAttribute("normal",new jt(x,3)),this.setAttribute("uv",new jt(p,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new s(t.radius,t.widthSegments,t.heightSegments,t.phiStart,t.phiLength,t.thetaStart,t.thetaLength)}};function Mr(s){let t={};for(let e in s){t[e]={};for(let n in s[e]){let i=s[e][n];if(cm(i))i.isRenderTargetTexture?(Ft("UniformsUtils: Textures of render targets cannot be cloned via cloneUniforms() or mergeUniforms()."),t[e][n]=null):t[e][n]=i.clone();else if(Array.isArray(i))if(cm(i[0])){let r=[];for(let o=0,a=i.length;o<a;o++)r[o]=i[o].clone();t[e][n]=r}else t[e][n]=i.slice();else t[e][n]=i}}return t}function Bn(s){let t={};for(let e=0;e<s.length;e++){let n=Mr(s[e]);for(let i in n)t[i]=n[i]}return t}function cm(s){return s&&(s.isColor||s.isMatrix3||s.isMatrix4||s.isVector2||s.isVector3||s.isVector4||s.isTexture||s.isQuaternion)}function py(s){let t=[];for(let e=0;e<s.length;e++)t.push(s[e].clone());return t}function Df(s){let t=s.getRenderTarget();return t===null?s.outputColorSpace:t.isXRRenderTarget===!0?t.texture.colorSpace:oe.workingColorSpace}var eg={clone:Mr,merge:Bn},my=`void main() {
	gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
}`,gy=`void main() {
	gl_FragColor = vec4( 1.0, 0.0, 0.0, 1.0 );
}`,ue=class extends Qn{constructor(t){super(),this.isShaderMaterial=!0,this.type="ShaderMaterial",this.defines={},this.uniforms={},this.uniformsGroups=[],this.vertexShader=my,this.fragmentShader=gy,this.linewidth=1,this.wireframe=!1,this.wireframeLinewidth=1,this.fog=!1,this.lights=!1,this.clipping=!1,this.forceSinglePass=!0,this.extensions={clipCullDistance:!1,multiDraw:!1},this.defaultAttributeValues={color:[1,1,1],uv:[0,0],uv1:[0,0]},this.index0AttributeName=void 0,this.uniformsNeedUpdate=!1,this.glslVersion=null,t!==void 0&&this.setValues(t)}copy(t){return super.copy(t),this.fragmentShader=t.fragmentShader,this.vertexShader=t.vertexShader,this.uniforms=Mr(t.uniforms),this.uniformsGroups=py(t.uniformsGroups),this.defines=Object.assign({},t.defines),this.linewidth=t.linewidth,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.fog=t.fog,this.lights=t.lights,this.clipping=t.clipping,this.extensions=Object.assign({},t.extensions),this.glslVersion=t.glslVersion,this.defaultAttributeValues=Object.assign({},t.defaultAttributeValues),this.index0AttributeName=t.index0AttributeName,this.uniformsNeedUpdate=t.uniformsNeedUpdate,this}toJSON(t){let e=super.toJSON(t);e.glslVersion=this.glslVersion,e.uniforms={};for(let i in this.uniforms){let o=this.uniforms[i].value;o&&o.isTexture?e.uniforms[i]={type:"t",value:o.toJSON(t).uuid}:o&&o.isColor?e.uniforms[i]={type:"c",value:o.getHex()}:o&&o.isVector2?e.uniforms[i]={type:"v2",value:o.toArray()}:o&&o.isVector3?e.uniforms[i]={type:"v3",value:o.toArray()}:o&&o.isVector4?e.uniforms[i]={type:"v4",value:o.toArray()}:o&&o.isMatrix3?e.uniforms[i]={type:"m3",value:o.toArray()}:o&&o.isMatrix4?e.uniforms[i]={type:"m4",value:o.toArray()}:e.uniforms[i]={value:o}}Object.keys(this.defines).length>0&&(e.defines=this.defines),e.vertexShader=this.vertexShader,e.fragmentShader=this.fragmentShader,e.lights=this.lights,e.clipping=this.clipping;let n={};for(let i in this.extensions)this.extensions[i]===!0&&(n[i]=!0);return Object.keys(n).length>0&&(e.extensions=n),e}fromJSON(t,e){if(super.fromJSON(t,e),t.uniforms!==void 0)for(let n in t.uniforms){let i=t.uniforms[n];switch(this.uniforms[n]={},i.type){case"t":this.uniforms[n].value=e[i.value]||null;break;case"c":this.uniforms[n].value=new Ot().setHex(i.value);break;case"v2":this.uniforms[n].value=new Dt().fromArray(i.value);break;case"v3":this.uniforms[n].value=new D().fromArray(i.value);break;case"v4":this.uniforms[n].value=new ce().fromArray(i.value);break;case"m3":this.uniforms[n].value=new Yt().fromArray(i.value);break;case"m4":this.uniforms[n].value=new wt().fromArray(i.value);break;default:this.uniforms[n].value=i.value}}if(t.defines!==void 0&&(this.defines=t.defines),t.vertexShader!==void 0&&(this.vertexShader=t.vertexShader),t.fragmentShader!==void 0&&(this.fragmentShader=t.fragmentShader),t.glslVersion!==void 0&&(this.glslVersion=t.glslVersion),t.extensions!==void 0)for(let n in t.extensions)this.extensions[n]=t.extensions[n];return t.lights!==void 0&&(this.lights=t.lights),t.clipping!==void 0&&(this.clipping=t.clipping),this}},xc=class extends ue{constructor(t){super(t),this.isRawShaderMaterial=!0,this.type="RawShaderMaterial"}},ps=class extends Qn{constructor(t){super(),this.isMeshStandardMaterial=!0,this.type="MeshStandardMaterial",this.defines={STANDARD:""},this.color=new Ot(16777215),this.roughness=1,this.metalness=0,this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new Ot(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=hu,this.normalScale=new Dt(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.roughnessMap=null,this.metalnessMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new ci,this.envMapIntensity=1,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.defines={STANDARD:""},this.color.copy(t.color),this.roughness=t.roughness,this.metalness=t.metalness,this.map=t.map,this.lightMap=t.lightMap,this.lightMapIntensity=t.lightMapIntensity,this.aoMap=t.aoMap,this.aoMapIntensity=t.aoMapIntensity,this.emissive.copy(t.emissive),this.emissiveMap=t.emissiveMap,this.emissiveIntensity=t.emissiveIntensity,this.bumpMap=t.bumpMap,this.bumpScale=t.bumpScale,this.normalMap=t.normalMap,this.normalMapType=t.normalMapType,this.normalScale.copy(t.normalScale),this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this.roughnessMap=t.roughnessMap,this.metalnessMap=t.metalnessMap,this.alphaMap=t.alphaMap,this.envMap=t.envMap,this.envMapRotation.copy(t.envMapRotation),this.envMapIntensity=t.envMapIntensity,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.wireframeLinecap=t.wireframeLinecap,this.wireframeLinejoin=t.wireframeLinejoin,this.flatShading=t.flatShading,this.fog=t.fog,this}},Xn=class extends ps{constructor(t){super(),this.isMeshPhysicalMaterial=!0,this.defines={STANDARD:"",PHYSICAL:""},this.type="MeshPhysicalMaterial",this.anisotropyRotation=0,this.anisotropyMap=null,this.clearcoatMap=null,this.clearcoatRoughness=0,this.clearcoatRoughnessMap=null,this.clearcoatNormalScale=new Dt(1,1),this.clearcoatNormalMap=null,this.diffuseRoughnessMap=null,this.ior=1.5,this.iridescenceMap=null,this.iridescenceIOR=1.3,this.iridescenceThicknessMinimum=100,this.iridescenceThicknessMaximum=400,this.iridescenceThicknessMap=null,this.sheenColor=new Ot(0),this.sheenColorMap=null,this.sheenRoughness=1,this.sheenRoughnessMap=null,this.transmissionMap=null,this.thickness=0,this.thicknessMap=null,this.attenuationDistance=1/0,this.attenuationColor=new Ot(1,1,1),this.specularIntensity=1,this.specularIntensityMap=null,this.specularColor=new Ot(1,1,1),this.specularColorMap=null,this._anisotropy=0,this._clearcoat=0,this._diffuseRoughness=0,this._dispersion=0,this._iridescence=0,this._retroreflectivity=0,this._sheen=0,this._transmission=0,this.setValues(t)}get anisotropy(){return this._anisotropy}set anisotropy(t){this._anisotropy>0!=t>0&&this.version++,this._anisotropy=t}get clearcoat(){return this._clearcoat}set clearcoat(t){this._clearcoat>0!=t>0&&this.version++,this._clearcoat=t}get diffuseRoughness(){return this._diffuseRoughness}set diffuseRoughness(t){this._diffuseRoughness>0!=t>0&&this.version++,this._diffuseRoughness=t}get iridescence(){return this._iridescence}set iridescence(t){this._iridescence>0!=t>0&&this.version++,this._iridescence=t}get dispersion(){return this._dispersion}set dispersion(t){this._dispersion>0!=t>0&&this.version++,this._dispersion=t}get reflectivity(){return $t(2.5*(this.ior-1)/(this.ior+1),0,1)}set reflectivity(t){this.ior=(1+.4*t)/(1-.4*t)}get retroreflectivity(){return this._retroreflectivity}set retroreflectivity(t){this._retroreflectivity>0!=t>0&&this.version++,this._retroreflectivity=t}get sheen(){return this._sheen}set sheen(t){this._sheen>0!=t>0&&this.version++,this._sheen=t}get transmission(){return this._transmission}set transmission(t){this._transmission>0!=t>0&&this.version++,this._transmission=t}get iridescenceThicknessRange(){return Si('MeshPhysicalMaterial: The "iridescenceThicknessRange" property has been replaced by "iridescenceThicknessMinimum" and "iridescenceThicknessMaximum".'),[this.iridescenceThicknessMinimum,this.iridescenceThicknessMaximum]}set iridescenceThicknessRange(t){Si('MeshPhysicalMaterial: The "iridescenceThicknessRange" property has been replaced by "iridescenceThicknessMinimum" and "iridescenceThicknessMaximum".'),this.iridescenceThicknessMinimum=t[0],this.iridescenceThicknessMaximum=t[1]}copy(t){return super.copy(t),this.defines={STANDARD:"",PHYSICAL:""},this.anisotropy=t.anisotropy,this.anisotropyRotation=t.anisotropyRotation,this.anisotropyMap=t.anisotropyMap,this.clearcoat=t.clearcoat,this.clearcoatMap=t.clearcoatMap,this.clearcoatRoughness=t.clearcoatRoughness,this.clearcoatRoughnessMap=t.clearcoatRoughnessMap,this.clearcoatNormalMap=t.clearcoatNormalMap,this.clearcoatNormalScale.copy(t.clearcoatNormalScale),this.diffuseRoughness=t.diffuseRoughness,this.diffuseRoughnessMap=t.diffuseRoughnessMap,this.dispersion=t.dispersion,this.ior=t.ior,this.iridescence=t.iridescence,this.iridescenceMap=t.iridescenceMap,this.iridescenceIOR=t.iridescenceIOR,this.iridescenceThicknessMinimum=t.iridescenceThicknessMinimum,this.iridescenceThicknessMaximum=t.iridescenceThicknessMaximum,this.iridescenceThicknessMap=t.iridescenceThicknessMap,this.retroreflectivity=t.retroreflectivity,this.sheen=t.sheen,this.sheenColor.copy(t.sheenColor),this.sheenColorMap=t.sheenColorMap,this.sheenRoughness=t.sheenRoughness,this.sheenRoughnessMap=t.sheenRoughnessMap,this.transmission=t.transmission,this.transmissionMap=t.transmissionMap,this.thickness=t.thickness,this.thicknessMap=t.thicknessMap,this.attenuationDistance=t.attenuationDistance,this.attenuationColor.copy(t.attenuationColor),this.specularIntensity=t.specularIntensity,this.specularIntensityMap=t.specularIntensityMap,this.specularColor.copy(t.specularColor),this.specularColorMap=t.specularColorMap,this}};var yc=class extends Qn{constructor(t){super(),this.isMeshDepthMaterial=!0,this.type="MeshDepthMaterial",this.depthPacking=Hm,this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.wireframe=!1,this.wireframeLinewidth=1,this.setValues(t)}copy(t){return super.copy(t),this.depthPacking=t.depthPacking,this.map=t.map,this.alphaMap=t.alphaMap,this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this}},vc=class extends Qn{constructor(t){super(),this.isMeshDistanceMaterial=!0,this.type="MeshDistanceMaterial",this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.setValues(t)}copy(t){return super.copy(t),this.map=t.map,this.alphaMap=t.alphaMap,this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this}};function Bs(s,t){return!s||s.constructor===t?s:typeof t.BYTES_PER_ELEMENT=="number"?new t(s):Array.prototype.slice.call(s)}function ua(s){return s!==void 0&&s.inTangents!==void 0&&s.outTangents!==void 0}function xy(s){function t(i,r){return s[i]-s[r]}let e=s.length,n=new Array(e);for(let i=0;i!==e;++i)n[i]=i;return n.sort(t),n}function um(s,t,e){let n=s.length,i=new s.constructor(n);for(let r=0,o=0;o!==n;++r){let a=e[r]*t;for(let l=0;l!==t;++l)i[o++]=s[a+l]}return i}function yy(s,t,e,n){let i=1,r=s[0];for(;r!==void 0&&r[n]===void 0;)r=s[i++];if(r===void 0)return;let o=r[n];if(o!==void 0)if(Array.isArray(o))do o=r[n],o!==void 0&&(t.push(r.time),e.push(...o)),r=s[i++];while(r!==void 0);else if(o.toArray!==void 0)do o=r[n],o!==void 0&&(t.push(r.time),o.toArray(e,e.length)),r=s[i++];while(r!==void 0);else do o=r[n],o!==void 0&&(t.push(r.time),e.push(o)),r=s[i++];while(r!==void 0)}var Xi=class{constructor(t,e,n,i){this.parameterPositions=t,this._cachedIndex=0,this.resultBuffer=i!==void 0?i:new e.constructor(n),this.sampleValues=e,this.valueSize=n,this.settings=null,this.DefaultSettings_={}}evaluate(t){let e=this.parameterPositions,n=this._cachedIndex,i=e[n],r=e[n-1];n:{t:{let o;e:{i:if(!(t<i)){for(let a=n+2;;){if(i===void 0){if(t<r)break i;return n=e.length,this._cachedIndex=n,this.copySampleValue_(n-1)}if(n===a)break;if(r=i,i=e[++n],t<i)break t}o=e.length;break e}if(!(t>=r)){let a=e[1];t<a&&(n=2,r=a);for(let l=n-2;;){if(r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(n===l)break;if(i=r,r=e[--n-1],t>=r)break t}o=n,n=0;break e}break n}for(;n<o;){let a=n+o>>>1;t<e[a]?o=a:n=a+1}if(i=e[n],r=e[n-1],r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(i===void 0)return n=e.length,this._cachedIndex=n,this.copySampleValue_(n-1)}this._cachedIndex=n,this.intervalChanged_(n,r,i)}return this.interpolate_(n,r,t,i)}getSettings_(){return this.settings||this.DefaultSettings_}copySampleValue_(t){let e=this.resultBuffer,n=this.sampleValues,i=this.valueSize,r=t*i;for(let o=0;o!==i;++o)e[o]=n[r+o];return e}interpolate_(){throw new Error("THREE.Interpolant: Call to abstract method.")}intervalChanged_(){}},_c=class extends Xi{constructor(t,e,n,i){super(t,e,n,i),this._weightPrev=-0,this._offsetPrev=-0,this._weightNext=-0,this._offsetNext=-0,this.DefaultSettings_={endingStart:Zh,endingEnd:Zh}}intervalChanged_(t,e,n){let i=this.parameterPositions,r=t-2,o=t+1,a=i[r],l=i[o];if(a===void 0)switch(this.getSettings_().endingStart){case Jh:r=t,a=2*e-n;break;case $h:r=i.length-2,a=e+i[r]-i[r+1];break;default:r=t,a=n}if(l===void 0)switch(this.getSettings_().endingEnd){case Jh:o=t,l=2*n-e;break;case $h:o=1,l=n+i[1]-i[0];break;default:o=t-1,l=e}let c=(n-e)*.5,u=this.valueSize;this._weightPrev=c/(e-a),this._weightNext=c/(l-n),this._offsetPrev=r*u,this._offsetNext=o*u}interpolate_(t,e,n,i){let r=this.resultBuffer,o=this.sampleValues,a=this.valueSize,l=t*a,c=l-a,u=this._offsetPrev,f=this._offsetNext,h=this._weightPrev,d=this._weightNext,g=(n-e)/(i-e),x=g*g,p=x*g,m=-h*p+2*h*x-h*g,v=(1+h)*p+(-1.5-2*h)*x+(-.5+h)*g+1,S=(-1-d)*p+(1.5+d)*x+.5*g,_=d*p-d*x;for(let b=0;b!==a;++b)r[b]=m*o[u+b]+v*o[c+b]+S*o[l+b]+_*o[f+b];return r}},Sc=class extends Xi{constructor(t,e,n,i){super(t,e,n,i)}interpolate_(t,e,n,i){let r=this.resultBuffer,o=this.sampleValues,a=this.valueSize,l=t*a,c=l-a,u=(n-e)/(i-e),f=1-u;for(let h=0;h!==a;++h)r[h]=o[c+h]*f+o[l+h]*u;return r}},Mc=class extends Xi{constructor(t,e,n,i){super(t,e,n,i)}interpolate_(t){return this.copySampleValue_(t-1)}},bc=class extends Xi{interpolate_(t,e,n,i){let r=this.resultBuffer,o=this.sampleValues,a=this.valueSize,l=t*a,c=l-a,u=this.inTangents,f=this.outTangents;if(!u||!f){let g=(n-e)/(i-e),x=1-g;for(let p=0;p!==a;++p)r[p]=o[c+p]*x+o[l+p]*g;return r}let h=a*2,d=t-1;for(let g=0;g!==a;++g){let x=o[c+g],p=o[l+g],m=d*h+g*2,v=f[m],S=f[m+1],_=t*h+g*2,b=u[_],w=u[_+1],y=_y(n,e,v,b,i);r[g]=ng(y,x,S,w,p)}return r}};function ng(s,t,e,n,i){let r=1-s;return r*r*r*t+3*r*r*s*e+3*r*s*s*n+s*s*s*i}function vy(s,t,e,n,i){let r=1-s;return 3*r*r*(e-t)+6*r*s*(n-e)+3*s*s*(i-n)}function _y(s,t,e,n,i){let r=(s-t)/(i-t);for(let o=0;o<8;o++){let a=ng(r,t,e,n,i)-s;if(Math.abs(a)<1e-10)break;let l=vy(r,t,e,n,i);if(Math.abs(l)<1e-10)break;r=Math.max(0,Math.min(1,r-a/l))}return r}var ei=class{constructor(t,e,n,i){if(t===void 0)throw new Error("THREE.KeyframeTrack: track name is undefined");if(e===void 0||e.length===0)throw new Error("THREE.KeyframeTrack: no keyframes in track named "+t);this.name=t,this.times=Bs(e,this.TimeBufferType),this.values=Bs(n,this.ValueBufferType),this.setInterpolation(i||this.DefaultInterpolation)}static toJSON(t){let e=t.constructor,n;if(e.toJSON!==this.toJSON)n=e.toJSON(t);else{n={name:t.name,times:Bs(t.times,Array),values:Bs(t.values,Array)};let i=t.getInterpolation();i!==t.DefaultInterpolation&&(n.interpolation=i),ua(t.settings)&&(n.settings={inTangents:Bs(t.settings.inTangents,Array),outTangents:Bs(t.settings.outTangents,Array)})}return n.type=t.ValueTypeName,n}InterpolantFactoryMethodDiscrete(t){return new Mc(this.times,this.values,this.getValueSize(),t)}InterpolantFactoryMethodLinear(t){return new Sc(this.times,this.values,this.getValueSize(),t)}InterpolantFactoryMethodSmooth(t){return new _c(this.times,this.values,this.getValueSize(),t)}InterpolantFactoryMethodBezier(t){let e=new bc(this.times,this.values,this.getValueSize(),t);return this.settings&&(e.inTangents=this.settings.inTangents,e.outTangents=this.settings.outTangents),e}setInterpolation(t){let e;switch(t){case lr:e=this.InterpolantFactoryMethodDiscrete;break;case cr:e=this.InterpolantFactoryMethodLinear;break;case tc:e=this.InterpolantFactoryMethodSmooth;break;case Kh:e=this.InterpolantFactoryMethodBezier;break}if(e===void 0){let n="unsupported interpolation for "+this.ValueTypeName+" keyframe track named "+this.name;if(this.createInterpolant===void 0)if(t!==this.DefaultInterpolation)this.setInterpolation(this.DefaultInterpolation);else throw new Error(n);return Ft("KeyframeTrack:",n),this}return this.createInterpolant=e,this}getInterpolation(){switch(this.createInterpolant){case this.InterpolantFactoryMethodDiscrete:return lr;case this.InterpolantFactoryMethodLinear:return cr;case this.InterpolantFactoryMethodSmooth:return tc;case this.InterpolantFactoryMethodBezier:return Kh}}getValueSize(){return this.values.length/this.times.length}shift(t){if(t!==0){let e=this.times;for(let n=0,i=e.length;n!==i;++n)e[n]+=t;ua(this.settings)&&(hm(this.settings.inTangents,t),hm(this.settings.outTangents,t))}return this}scale(t){if(t!==1){let e=this.times;for(let n=0,i=e.length;n!==i;++n)e[n]*=t;ua(this.settings)&&(fm(this.settings.inTangents,t),fm(this.settings.outTangents,t))}return this}trim(t,e){let n=this.times,i=n.length,r=0,o=i-1;for(;r!==i&&n[r]<t;)++r;for(;o!==-1&&n[o]>e;)--o;if(++o,r!==0||o!==i){r>=o&&(o=Math.max(o,1),r=o-1);let a=this.getValueSize();this.times=n.slice(r,o),this.values=this.values.slice(r*a,o*a)}return this}validate(){let t=!0,e=this.getValueSize();e-Math.floor(e)!==0&&(Gt("KeyframeTrack: Invalid value size in track.",this),t=!1);let n=this.times,i=this.values,r=n.length;r===0&&(Gt("KeyframeTrack: Track is empty.",this),t=!1);let o=null;for(let a=0;a!==r;a++){let l=n[a];if(typeof l=="number"&&isNaN(l)){Gt("KeyframeTrack: Time is not a valid number.",this,a,l),t=!1;break}if(o!==null&&o>l){Gt("KeyframeTrack: Out of order keys.",this,a,l,o),t=!1;break}o=l}if(i!==void 0&&Ix(i))for(let a=0,l=i.length;a!==l;++a){let c=i[a];if(isNaN(c)){Gt("KeyframeTrack: Value is not a valid number.",this,a,c),t=!1;break}}return t}optimize(){let t=this.times.slice(),e=this.values.slice(),n=this.getValueSize(),i=this.getInterpolation()===tc,r=t.length-1,o=1;for(let a=1;a<r;++a){let l=!1,c=t[a],u=t[a+1];if(c!==u&&(a!==1||c!==t[0]))if(i)l=!0;else{let f=a*n,h=f-n,d=f+n;for(let g=0;g!==n;++g){let x=e[f+g];if(x!==e[h+g]||x!==e[d+g]){l=!0;break}}}if(l){if(a!==o){t[o]=t[a];let f=a*n,h=o*n;for(let d=0;d!==n;++d)e[h+d]=e[f+d]}++o}}if(r>0){t[o]=t[r];for(let a=r*n,l=o*n,c=0;c!==n;++c)e[l+c]=e[a+c];++o}return o!==t.length?(this.times=t.slice(0,o),this.values=e.slice(0,o*n)):(this.times=t,this.values=e),this}clone(){let t=this.times.slice(),e=this.values.slice(),n=this.constructor,i=new n(this.name,t,e);return i.createInterpolant=this.createInterpolant,ua(this.settings)&&(i.settings={inTangents:this.settings.inTangents.slice(),outTangents:this.settings.outTangents.slice()}),i}};function hm(s,t){for(let e=0,n=s.length;e!==n;e+=2)s[e]+=t}function fm(s,t){for(let e=0,n=s.length;e!==n;e+=2)s[e]*=t}ei.prototype.ValueTypeName="";ei.prototype.TimeBufferType=Float32Array;ei.prototype.ValueBufferType=Float32Array;ei.prototype.DefaultInterpolation=cr;var ms=class extends ei{constructor(t,e,n){super(t,e,n)}};ms.prototype.ValueTypeName="bool";ms.prototype.ValueBufferType=Array;ms.prototype.DefaultInterpolation=lr;ms.prototype.InterpolantFactoryMethodLinear=void 0;ms.prototype.InterpolantFactoryMethodSmooth=void 0;var Ia=class extends ei{constructor(t,e,n,i){super(t,e,n,i)}};Ia.prototype.ValueTypeName="color";var gs=class extends ei{constructor(t,e,n,i){super(t,e,n,i)}};gs.prototype.ValueTypeName="number";var wc=class extends Xi{constructor(t,e,n,i){super(t,e,n,i)}interpolate_(t,e,n,i){let r=this.resultBuffer,o=this.sampleValues,a=this.valueSize,l=(n-e)/(i-e),c=t*a;for(let u=c+a;c!==u;c+=4)Re.slerpFlat(r,0,o,c-a,o,c,l);return r}},xs=class extends ei{constructor(t,e,n,i){super(t,e,n,i)}InterpolantFactoryMethodLinear(t){return new wc(this.times,this.values,this.getValueSize(),t)}};xs.prototype.ValueTypeName="quaternion";xs.prototype.InterpolantFactoryMethodSmooth=void 0;var ys=class extends ei{constructor(t,e,n){super(t,e,n)}};ys.prototype.ValueTypeName="string";ys.prototype.ValueBufferType=Array;ys.prototype.DefaultInterpolation=lr;ys.prototype.InterpolantFactoryMethodLinear=void 0;ys.prototype.InterpolantFactoryMethodSmooth=void 0;var zs=class extends ei{constructor(t,e,n,i){super(t,e,n,i)}};zs.prototype.ValueTypeName="vector";var La=class{constructor(t="",e=-1,n=[],i=Vm){this.name=t,this.tracks=n,this.duration=e,this.blendMode=i,this.uuid=Zi(),this.userData={},this.duration<0&&this.resetDuration()}static parse(t){let e=[],n=t.tracks,i=1/(t.fps||1);for(let o=0,a=n.length;o!==a;++o)e.push(My(n[o]).scale(i));let r=new this(t.name,t.duration,e,t.blendMode);return r.uuid=t.uuid,r.userData=JSON.parse(t.userData||"{}"),r}static toJSON(t){let e=[],n=t.tracks,i={name:t.name,duration:t.duration,tracks:e,uuid:t.uuid,blendMode:t.blendMode,userData:JSON.stringify(t.userData)};for(let r=0,o=n.length;r!==o;++r)e.push(ei.toJSON(n[r]));return i}static CreateFromMorphTargetSequence(t,e,n,i){let r=e.length,o=[];for(let a=0;a<r;a++){let l=[],c=[];l.push((a+r-1)%r,a,(a+1)%r),c.push(0,1,0);let u=xy(l);l=um(l,1,u),c=um(c,1,u),!i&&l[0]===0&&(l.push(r),c.push(c[0])),o.push(new gs(".morphTargetInfluences["+e[a].name+"]",l,c).scale(1/n))}return new this(t,-1,o)}static findByName(t,e){let n=t;if(!Array.isArray(t)){let i=t;n=i.geometry&&i.geometry.animations||i.animations}for(let i=0;i<n.length;i++)if(n[i].name===e)return n[i];return null}static CreateClipsFromMorphTargetSequences(t,e,n){let i={},r=/^([\w-]*?)([\d]+)$/;for(let a=0,l=t.length;a<l;a++){let c=t[a],u=c.name.match(r);if(u&&u.length>1){let f=u[1],h=i[f];h||(i[f]=h=[]),h.push(c)}}let o=[];for(let a in i)o.push(this.CreateFromMorphTargetSequence(a,i[a],e,n));return o}resetDuration(){let t=this.tracks,e=0;for(let n=0,i=t.length;n!==i;++n){let r=this.tracks[n];e=Math.max(e,r.times[r.times.length-1])}return this.duration=e,this}trim(){for(let t=0;t<this.tracks.length;t++)this.tracks[t].trim(0,this.duration);return this}validate(){let t=!0;for(let e=0;e<this.tracks.length;e++)t=t&&this.tracks[e].validate();return t}optimize(){for(let t=0;t<this.tracks.length;t++)this.tracks[t].optimize();return this}clone(){let t=[];for(let n=0;n<this.tracks.length;n++)t.push(this.tracks[n].clone());let e=new this.constructor(this.name,this.duration,t,this.blendMode);return e.userData=JSON.parse(JSON.stringify(this.userData)),e}toJSON(){return this.constructor.toJSON(this)}};function Sy(s){switch(s.toLowerCase()){case"scalar":case"double":case"float":case"number":case"integer":return gs;case"vector":case"vector2":case"vector3":case"vector4":return zs;case"color":return Ia;case"quaternion":return xs;case"bool":case"boolean":return ms;case"string":return ys}throw new Error("THREE.KeyframeTrack: Unsupported typeName: "+s)}function My(s){if(s.type===void 0)throw new Error("THREE.KeyframeTrack: track type undefined, can not parse");let t=Sy(s.type);if(s.times===void 0){let n=[],i=[];yy(s.keys,n,i,"value"),s.times=n,s.values=i}let e;return t.parse!==void 0?e=t.parse(s):e=new t(s.name,s.times,s.values,s.interpolation),ua(s.settings)&&(e.settings={inTangents:Bs(s.settings.inTangents,Float32Array),outTangents:Bs(s.settings.outTangents,Float32Array)}),e}var Vi={enabled:!1,files:{},add:function(s,t){this.enabled!==!1&&(dm(s)||(this.files[s]=t))},get:function(s){if(this.enabled!==!1&&!dm(s))return this.files[s]},remove:function(s){delete this.files[s]},clear:function(){this.files={}}};function dm(s){try{let t=s.slice(s.indexOf(":")+1);return new URL(t).protocol==="blob:"}catch{return!1}}var Tc=class{constructor(t,e,n){let i=this,r=!1,o=0,a=0,l,c=[];this.onStart=void 0,this.onLoad=t,this.onProgress=e,this.onError=n,this._abortController=null,this.itemStart=function(u){a++,r===!1&&i.onStart!==void 0&&i.onStart(u,o,a),r=!0},this.itemEnd=function(u){o++,i.onProgress!==void 0&&i.onProgress(u,o,a),o===a&&(r=!1,i.onLoad!==void 0&&i.onLoad())},this.itemError=function(u){i.onError!==void 0&&i.onError(u)},this.resolveURL=function(u){return u=u.normalize("NFC"),l?l(u):u},this.setURLModifier=function(u){return l=u,this},this.addHandler=function(u,f){return c.push(u,f),this},this.removeHandler=function(u){let f=c.indexOf(u);return f!==-1&&c.splice(f,2),this},this.getHandler=function(u){for(let f=0,h=c.length;f<h;f+=2){let d=c[f],g=c[f+1];if(d.global&&(d.lastIndex=0),d.test(u))return g}return null},this.abort=function(){return this.abortController.abort(),this._abortController=null,this}}get abortController(){return this._abortController||(this._abortController=new AbortController),this._abortController}},ig=new Tc,qi=class{constructor(t){this.manager=t!==void 0?t:ig,this.crossOrigin="anonymous",this.withCredentials=!1,this.path="",this.resourcePath="",this.requestHeader={},this.priority="auto",this.cache="default",typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}load(){}loadAsync(t,e){let n=this;return new Promise(function(i,r){n.load(t,i,e,r)})}parse(){}setCrossOrigin(t){return this.crossOrigin=t,this}setWithCredentials(t){return this.withCredentials=t,this}setPath(t){return this.path=t,this}setResourcePath(t){return this.resourcePath=t,this}setRequestHeader(t){return this.requestHeader=t,this}setPriority(t){return this.priority=t,this}setCache(t){return this.cache=t,this}abort(){return this}};qi.DEFAULT_MATERIAL_NAME="__DEFAULT";var hs={},Qh=class extends Error{constructor(t,e){super(t),this.response=e}},go=class extends qi{constructor(t){super(t),this.mimeType="",this.responseType="",this._abortController=new AbortController}load(t,e,n,i){t===void 0&&(t=""),this.path!==void 0&&(t=this.path+t),t=this.manager.resolveURL(t);let r=Vi.get(`file:${t}`);if(r!==void 0){this.manager.itemStart(t),setTimeout(()=>{e&&e(r),this.manager.itemEnd(t)},0);return}if(hs[t]!==void 0){hs[t].push({onLoad:e,onProgress:n,onError:i});return}hs[t]=[],hs[t].push({onLoad:e,onProgress:n,onError:i});let o=new Request(t,{headers:new Headers(this.requestHeader),credentials:this.withCredentials?"include":"same-origin",priority:this.priority,cache:this.cache,signal:typeof AbortSignal.any=="function"?AbortSignal.any([this._abortController.signal,this.manager.abortController.signal]):this._abortController.signal}),a=this.mimeType,l=this.responseType;fetch(o).then(c=>{if(c.status===200||c.status===0){if(c.status===0&&Ft("FileLoader: HTTP Status 0 received."),typeof ReadableStream>"u"||c.body===void 0||c.body.getReader===void 0)return c;let u=hs[t],f=c.body.getReader(),h=c.headers.get("X-File-Size")||c.headers.get("Content-Length"),d=h?parseInt(h):0,g=d!==0,x=0,p=new ReadableStream({start(m){v();function v(){f.read().then(({done:S,value:_})=>{if(S)m.close();else{x+=_.byteLength;let b=new ProgressEvent("progress",{lengthComputable:g,loaded:x,total:d});for(let w=0,y=u.length;w<y;w++){let M=u[w];M.onProgress&&M.onProgress(b)}m.enqueue(_),v()}},S=>{m.error(S)})}}});return new Response(p)}else throw new Qh(`fetch for "${c.url}" responded with ${c.status}: ${c.statusText}`,c)}).then(c=>{switch(l){case"arraybuffer":return c.arrayBuffer();case"blob":return c.blob();case"document":return c.text().then(u=>new DOMParser().parseFromString(u,a));case"json":return c.json();default:if(a==="")return c.text();{let f=/charset="?([^;"\s]*)"?/i.exec(a),h=f&&f[1]?f[1].toLowerCase():void 0,d=new TextDecoder(h);return c.arrayBuffer().then(g=>d.decode(g))}}}).then(c=>{Vi.add(`file:${t}`,c);let u=hs[t];delete hs[t];for(let f=0,h=u.length;f<h;f++){let d=u[f];d.onLoad&&d.onLoad(c)}}).catch(c=>{let u=hs[t];if(u===void 0)throw this.manager.itemError(t),c;delete hs[t];for(let f=0,h=u.length;f<h;f++){let d=u[f];d.onError&&d.onError(c)}this.manager.itemError(t)}).finally(()=>{this.manager.itemEnd(t)}),this.manager.itemStart(t)}setResponseType(t){return this.responseType=t,this}setMimeType(t){return this.mimeType=t,this}abort(){return this._abortController.abort(),this._abortController=new AbortController,this}};var Kr=new WeakMap,Ec=class extends qi{constructor(t){super(t)}load(t,e,n,i){this.path!==void 0&&(t=this.path+t),t=this.manager.resolveURL(t);let r=this,o=Vi.get(`image:${t}`);if(o!==void 0){if(o.complete===!0)r.manager.itemStart(t),setTimeout(function(){e&&e(o),r.manager.itemEnd(t)},0);else{let f=Kr.get(o);f===void 0&&(f=[],Kr.set(o,f)),f.push({onLoad:e,onError:i})}return o}let a=io("img");function l(){u(),e&&e(this);let f=Kr.get(this)||[];for(let h=0;h<f.length;h++){let d=f[h];d.onLoad&&d.onLoad(this)}Kr.delete(this),r.manager.itemEnd(t)}function c(f){u(),i&&i(f),Vi.remove(`image:${t}`);let h=Kr.get(this)||[];for(let d=0;d<h.length;d++){let g=h[d];g.onError&&g.onError(f)}Kr.delete(this),r.manager.itemError(t),r.manager.itemEnd(t)}function u(){a.removeEventListener("load",l,!1),a.removeEventListener("error",c,!1)}return a.addEventListener("load",l,!1),a.addEventListener("error",c,!1),t.slice(0,5)!=="data:"&&this.crossOrigin!==void 0&&(a.crossOrigin=this.crossOrigin),Vi.add(`image:${t}`,a),r.manager.itemStart(t),a.fetchPriority=this.priority,a.src=t,a}};var dr=class extends qi{constructor(t){super(t)}load(t,e,n,i){let r=new $e,o=new Ec(this.manager);return o.setPriority(this.priority),o.setCache(this.cache),o.setCrossOrigin(this.crossOrigin),o.setPath(this.path),o.load(t,function(a){r.image=a,r.needsUpdate=!0,e!==void 0&&e(r)},n,i),r}},pr=class extends je{static registerNode(t){this.prototype._lightNode=t}constructor(t,e=1){super(),this.isLight=!0,this.type="Light",this.color=new Ot(t),this.intensity=e}copy(t,e){return super.copy(t,e),this.color.copy(t.color),this.intensity=t.intensity,this}toJSON(t){let e=super.toJSON(t);return e.object.color=this.color.getHex(),e.object.intensity=this.intensity,e}},Na=class extends pr{constructor(t,e,n){super(t,n),this.isHemisphereLight=!0,this.type="HemisphereLight",this.position.copy(je.DEFAULT_UP),this.updateMatrix(),this.groundColor=new Ot(e)}copy(t,e){return super.copy(t,e),this.groundColor.copy(t.groundColor),this}toJSON(t){let e=super.toJSON(t);return e.object.groundColor=this.groundColor.getHex(),e}},Wh=new wt,pm=new D,mm=new D,xo=class{constructor(t){this.camera=t,this.intensity=1,this.bias=0,this.biasNode=null,this.filterNode=null,this.shadowNode=null,this.normalBias=0,this.radius=1,this.blurSamples=8,this.mapSize=new Dt(512,512),this.mapType=Fn,this.map=null,this.mapPass=null,this.matrix=new wt,this.autoUpdate=!0,this.needsUpdate=!1,this._frustum=new Wi,this._frameExtents=new Dt(1,1),this._viewportCount=1,this._viewports=[new ce(0,0,1,1)]}getViewportCount(){return this._viewportCount}getCamera(){return this.camera}getFrustum(){return this._frustum}updateMatrices(t){let e=this.camera;pm.setFromMatrixPosition(t.matrixWorld),e.position.copy(pm),mm.setFromMatrixPosition(t.target.matrixWorld),e.lookAt(mm),e.updateMatrixWorld(),this._updateMatrix(e,this.matrix,this._frustum)}_updateMatrix(t,e,n,i){Wh.multiplyMatrices(t.projectionMatrix,t.matrixWorldInverse),n.setFromProjectionMatrix(Wh,t.coordinateSystem,t.reversedDepth);let r=this._frameExtents,o=i?i.z/r.x:1,a=i?i.w/r.y:1,l=i?i.x/r.x:0,c=i?i.y/r.y:0;t.coordinateSystem===no||t.reversedDepth?e.set(.5*o,0,0,.5*o+l,0,.5*a,0,.5*a+c,0,0,1,0,0,0,0,1):e.set(.5*o,0,0,.5*o+l,0,.5*a,0,.5*a+c,0,0,.5,.5,0,0,0,1),e.multiply(Wh)}getViewport(t){return this._viewports[t]}getFrameExtents(){return this._frameExtents}dispose(){this.map&&this.map.dispose(),this.mapPass&&this.mapPass.dispose()}copy(t){return this.camera=t.camera.clone(),this.intensity=t.intensity,this.bias=t.bias,this.radius=t.radius,this.autoUpdate=t.autoUpdate,this.needsUpdate=t.needsUpdate,this.normalBias=t.normalBias,this.blurSamples=t.blurSamples,this.mapSize.copy(t.mapSize),this.mapType=t.mapType,this.biasNode=t.biasNode,this.filterNode=t.filterNode,this}clone(){return new this.constructor().copy(this)}toJSON(){let t={};return t.intensity=this.intensity,t.bias=this.bias,t.normalBias=this.normalBias,t.radius=this.radius,t.autoUpdate=this.autoUpdate,t.blurSamples=this.blurSamples,t.mapSize=this.mapSize.toArray(),t.mapType=this.mapType,t.camera=this.camera.toJSON(!1).object,delete t.camera.matrix,t}},Jl=new D,$l=new Re,ki=new D,mr=class extends je{constructor(){super(),this.isCamera=!0,this.type="Camera",this.matrixWorldInverse=new wt,this.projectionMatrix=new wt,this.projectionMatrixInverse=new wt,this.coordinateSystem=_i,this._reversedDepth=!1}get reversedDepth(){return this._reversedDepth}copy(t,e){return super.copy(t,e),this.matrixWorldInverse.copy(t.matrixWorldInverse),this.projectionMatrix.copy(t.projectionMatrix),this.projectionMatrixInverse.copy(t.projectionMatrixInverse),this.coordinateSystem=t.coordinateSystem,this}getWorldDirection(t){return super.getWorldDirection(t).negate()}updateMatrixWorld(t){super.updateMatrixWorld(t),this.matrixWorld.decompose(Jl,$l,ki),ki.x===1&&ki.y===1&&ki.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(Jl,$l,ki.set(1,1,1)).invert()}updateWorldMatrix(t,e,n=!1){let i=super.updateWorldMatrix(t,e,n);return this.matrixWorld.decompose(Jl,$l,ki),ki.x===1&&ki.y===1&&ki.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(Jl,$l,ki.set(1,1,1)).invert(),i}clone(){return new this.constructor().copy(this)}},Fs=new D,gm=new Dt,xm=new Dt,xn=class extends mr{constructor(t=50,e=1,n=.1,i=2e3){super(),this.isPerspectiveCamera=!0,this.type="PerspectiveCamera",this.fov=t,this.zoom=1,this.near=n,this.far=i,this.focus=10,this.aspect=e,this.view=null,this.filmGauge=35,this.filmOffset=0,this.updateProjectionMatrix()}copy(t,e){return super.copy(t,e),this.fov=t.fov,this.zoom=t.zoom,this.near=t.near,this.far=t.far,this.focus=t.focus,this.aspect=t.aspect,this.view=t.view===null?null:Object.assign({},t.view),this.filmGauge=t.filmGauge,this.filmOffset=t.filmOffset,this}setFocalLength(t){let e=.5*this.getFilmHeight()/t;this.fov=ur*2*Math.atan(e),this.updateProjectionMatrix()}getFocalLength(){let t=Math.tan(ha*.5*this.fov);return .5*this.getFilmHeight()/t}getEffectiveFOV(){return ur*2*Math.atan(Math.tan(ha*.5*this.fov)/this.zoom)}getFilmWidth(){return this.filmGauge*Math.min(this.aspect,1)}getFilmHeight(){return this.filmGauge/Math.max(this.aspect,1)}getViewBounds(t,e,n){Fs.set(-1,-1,.5).applyMatrix4(this.projectionMatrixInverse),e.set(Fs.x,Fs.y).multiplyScalar(-t/Fs.z),Fs.set(1,1,.5).applyMatrix4(this.projectionMatrixInverse),n.set(Fs.x,Fs.y).multiplyScalar(-t/Fs.z)}getViewSize(t,e){return this.getViewBounds(t,gm,xm),e.subVectors(xm,gm)}setViewOffset(t,e,n,i,r,o){this.aspect=t/e,this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=t,this.view.fullHeight=e,this.view.offsetX=n,this.view.offsetY=i,this.view.width=r,this.view.height=o,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let t=this.near,e=t*Math.tan(ha*.5*this.fov)/this.zoom,n=2*e,i=this.aspect*n,r=-.5*i,o=this.view;if(this.view!==null&&this.view.enabled){let l=o.fullWidth,c=o.fullHeight;r+=o.offsetX*i/l,e-=o.offsetY*n/c,i*=o.width/l,n*=o.height/c}let a=this.filmOffset;a!==0&&(r+=t*a/this.getFilmWidth()),this.projectionMatrix.makePerspective(r,r+i,e,e-n,t,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(t){let e=super.toJSON(t);return e.object.fov=this.fov,e.object.zoom=this.zoom,e.object.near=this.near,e.object.far=this.far,e.object.focus=this.focus,e.object.aspect=this.aspect,this.view!==null&&(e.object.view=Object.assign({},this.view)),e.object.filmGauge=this.filmGauge,e.object.filmOffset=this.filmOffset,e}},tf=class extends xo{constructor(){super(new xn(50,1,.5,500)),this.isSpotLightShadow=!0,this.focus=1,this.aspect=1}updateMatrices(t){let e=this.camera,n=ur*2*t.angle*this.focus,i=this.mapSize.width/this.mapSize.height*this.aspect,r=t.distance||e.far;(n!==e.fov||i!==e.aspect||r!==e.far)&&(e.fov=n,e.aspect=i,e.far=r,e.updateProjectionMatrix()),super.updateMatrices(t)}copy(t){return super.copy(t),this.focus=t.focus,this.aspect=t.aspect,this}toJSON(){let t=super.toJSON();return t.focus=this.focus,t.aspect=this.aspect,t}},Da=class extends pr{constructor(t,e,n=0,i=Math.PI/3,r=0,o=2){super(t,e),this.isSpotLight=!0,this.type="SpotLight",this.position.copy(je.DEFAULT_UP),this.updateMatrix(),this.target=new je,this.distance=n,this.angle=i,this.penumbra=r,this.decay=o,this.map=null,this.shadow=new tf}get power(){return this.intensity*Math.PI}set power(t){this.intensity=t/Math.PI}dispose(){super.dispose(),this.shadow.dispose()}copy(t,e){return super.copy(t,e),this.distance=t.distance,this.angle=t.angle,this.penumbra=t.penumbra,this.decay=t.decay,this.target=t.target.clone(),this.map=t.map,this.shadow=t.shadow.clone(),this}toJSON(t){let e=super.toJSON(t);return e.object.distance=this.distance,e.object.angle=this.angle,e.object.decay=this.decay,e.object.penumbra=this.penumbra,e.object.target=this.target.uuid,this.map&&this.map.isTexture&&(e.object.map=this.map.toJSON(t).uuid),e.object.shadow=this.shadow.toJSON(),e}},ef=class extends xo{constructor(){super(new xn(90,1,.5,500)),this.isPointLightShadow=!0}},Ua=class extends pr{constructor(t,e,n=0,i=2){super(t,e),this.isPointLight=!0,this.type="PointLight",this.distance=n,this.decay=i,this.shadow=new ef}get power(){return this.intensity*4*Math.PI}set power(t){this.intensity=t/(4*Math.PI)}dispose(){super.dispose(),this.shadow.dispose()}copy(t,e){return super.copy(t,e),this.distance=t.distance,this.decay=t.decay,this.shadow=t.shadow.clone(),this}toJSON(t){let e=super.toJSON(t);return e.object.distance=this.distance,e.object.decay=this.decay,e.object.shadow=this.shadow.toJSON(),e}},gr=class extends mr{constructor(t=-1,e=1,n=1,i=-1,r=.1,o=2e3){super(),this.isOrthographicCamera=!0,this.type="OrthographicCamera",this.zoom=1,this.view=null,this.left=t,this.right=e,this.top=n,this.bottom=i,this.near=r,this.far=o,this.updateProjectionMatrix()}copy(t,e){return super.copy(t,e),this.left=t.left,this.right=t.right,this.top=t.top,this.bottom=t.bottom,this.near=t.near,this.far=t.far,this.zoom=t.zoom,this.view=t.view===null?null:Object.assign({},t.view),this}setViewOffset(t,e,n,i,r,o){this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=t,this.view.fullHeight=e,this.view.offsetX=n,this.view.offsetY=i,this.view.width=r,this.view.height=o,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let t=(this.right-this.left)/(2*this.zoom),e=(this.top-this.bottom)/(2*this.zoom),n=(this.right+this.left)/2,i=(this.top+this.bottom)/2,r=n-t,o=n+t,a=i+e,l=i-e;if(this.view!==null&&this.view.enabled){let c=(this.right-this.left)/this.view.fullWidth/this.zoom,u=(this.top-this.bottom)/this.view.fullHeight/this.zoom;r+=c*this.view.offsetX,o=r+c*this.view.width,a-=u*this.view.offsetY,l=a-u*this.view.height}this.projectionMatrix.makeOrthographic(r,o,a,l,this.near,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(t){let e=super.toJSON(t);return e.object.zoom=this.zoom,e.object.left=this.left,e.object.right=this.right,e.object.top=this.top,e.object.bottom=this.bottom,e.object.near=this.near,e.object.far=this.far,this.view!==null&&(e.object.view=Object.assign({},this.view)),e}},nf=class extends xo{constructor(){super(new gr(-5,5,5,-5,.5,500)),this.isDirectionalLightShadow=!0}},xr=class extends pr{constructor(t,e){super(t,e),this.isDirectionalLight=!0,this.type="DirectionalLight",this.position.copy(je.DEFAULT_UP),this.updateMatrix(),this.target=new je,this.shadow=new nf}dispose(){super.dispose(),this.shadow.dispose()}copy(t,e){return super.copy(t,e),this.target=t.target.clone(),this.shadow=t.shadow.clone(),this}toJSON(t){let e=super.toJSON(t);return e.object.shadow=this.shadow.toJSON(),e.object.target=this.target.uuid,e}};var vs=class{static extractUrlBase(t){let e=t.lastIndexOf("/");return e===-1?"./":t.slice(0,e+1)}static resolveURL(t,e){return typeof t!="string"||t===""?"":(/^https?:\/\//i.test(e)&&/^\//.test(t)&&(e=e.replace(/(^https?:\/\/[^\/]+).*/i,"$1")),/^(https?:)?\/\//i.test(t)||/^data:.*,.*$/i.test(t)||/^blob:.*$/i.test(t)?t:e+t)}},yr=class extends Pe{constructor(){super(),this.isInstancedBufferGeometry=!0,this.type="InstancedBufferGeometry",this.instanceCount=1/0}copy(t){return super.copy(t),this.instanceCount=t.instanceCount,this}toJSON(){let t=super.toJSON();return t.instanceCount=this.instanceCount,t.isInstancedBufferGeometry=!0,t}};var Xh=new WeakMap,vr=class extends qi{constructor(t){super(t),this.isImageBitmapLoader=!0,typeof createImageBitmap>"u"&&Ft("ImageBitmapLoader: createImageBitmap() not supported."),typeof fetch>"u"&&Ft("ImageBitmapLoader: fetch() not supported."),this.options={premultiplyAlpha:"none"},this._abortController=new AbortController}setOptions(t){return this.options=t,this}load(t,e,n,i){t===void 0&&(t=""),this.path!==void 0&&(t=this.path+t),t=this.manager.resolveURL(t);let r=this,o=Vi.get(`image-bitmap:${t}`);if(o!==void 0){if(r.manager.itemStart(t),o.then){o.then(c=>{Xh.has(o)===!0?(i&&i(Xh.get(o)),r.manager.itemError(t),r.manager.itemEnd(t)):(e&&e(c),r.manager.itemEnd(t))});return}setTimeout(function(){e&&e(o),r.manager.itemEnd(t)},0);return}let a={};a.credentials=this.withCredentials||this.crossOrigin!=="anonymous"?"include":"same-origin",a.headers=this.requestHeader,a.priority=this.priority,a.cache=this.cache,a.signal=typeof AbortSignal.any=="function"?AbortSignal.any([this._abortController.signal,this.manager.abortController.signal]):this._abortController.signal;let l=fetch(t,a).then(function(c){return c.blob()}).then(function(c){return createImageBitmap(c,Object.assign({},r.options,{colorSpaceConversion:"none"}))}).then(function(c){return Vi.add(`image-bitmap:${t}`,c),e&&e(c),r.manager.itemEnd(t),c}).catch(function(c){i&&i(c),Xh.set(l,c),Vi.remove(`image-bitmap:${t}`),r.manager.itemError(t),r.manager.itemEnd(t)});Vi.add(`image-bitmap:${t}`,l),r.manager.itemStart(t)}abort(){return this._abortController.abort(),this._abortController=new AbortController,this}};var Zr=-90,Jr=1,yo=class extends je{constructor(t,e,n){super(),this.type="CubeCamera",this.renderTarget=n,this.coordinateSystem=null,this.activeMipmapLevel=0;let i=new xn(Zr,Jr,t,e);i.layers=this.layers,this.add(i);let r=new xn(Zr,Jr,t,e);r.layers=this.layers,this.add(r);let o=new xn(Zr,Jr,t,e);o.layers=this.layers,this.add(o);let a=new xn(Zr,Jr,t,e);a.layers=this.layers,this.add(a);let l=new xn(Zr,Jr,t,e);l.layers=this.layers,this.add(l);let c=new xn(Zr,Jr,t,e);c.layers=this.layers,this.add(c)}updateCoordinateSystem(){let t=this.coordinateSystem,e=this.children.concat(),[n,i,r,o,a,l]=e;for(let c of e)this.remove(c);if(t===_i)n.up.set(0,1,0),n.lookAt(1,0,0),i.up.set(0,1,0),i.lookAt(-1,0,0),r.up.set(0,0,-1),r.lookAt(0,1,0),o.up.set(0,0,1),o.lookAt(0,-1,0),a.up.set(0,1,0),a.lookAt(0,0,1),l.up.set(0,1,0),l.lookAt(0,0,-1);else if(t===no)n.up.set(0,-1,0),n.lookAt(-1,0,0),i.up.set(0,-1,0),i.lookAt(1,0,0),r.up.set(0,0,1),r.lookAt(0,1,0),o.up.set(0,0,-1),o.lookAt(0,-1,0),a.up.set(0,-1,0),a.lookAt(0,0,1),l.up.set(0,-1,0),l.lookAt(0,0,-1);else throw new Error("THREE.CubeCamera.updateCoordinateSystem(): Invalid coordinate system: "+t);for(let c of e)this.add(c),c.updateMatrixWorld()}update(t,e){this.parent===null&&this.updateMatrixWorld();let{renderTarget:n,activeMipmapLevel:i}=this;this.coordinateSystem!==t.coordinateSystem&&(this.coordinateSystem=t.coordinateSystem,this.updateCoordinateSystem());let[r,o,a,l,c,u]=this.children,f=t.getRenderTarget(),h=t.getActiveCubeFace(),d=t.getActiveMipmapLevel(),g=t.xr.enabled;t.xr.enabled=!1;let x=n.texture.mipmapsAutoUpdate;n.texture.mipmapsAutoUpdate=!1;let p=!1;t.isWebGLRenderer===!0?p=t.state.buffers.depth.getReversed():p=t.reversedDepthBuffer,t.setRenderTarget(n,0,i),p&&t.autoClear===!1&&t.clearDepth(),t.render(e,r),t.setRenderTarget(n,1,i),p&&t.autoClear===!1&&t.clearDepth(),t.render(e,o),t.setRenderTarget(n,2,i),p&&t.autoClear===!1&&t.clearDepth(),t.render(e,a),t.setRenderTarget(n,3,i),p&&t.autoClear===!1&&t.clearDepth(),t.render(e,l),t.setRenderTarget(n,4,i),p&&t.autoClear===!1&&t.clearDepth(),t.render(e,c),n.texture.mipmapsAutoUpdate=x,t.setRenderTarget(n,5,i),p&&t.autoClear===!1&&t.clearDepth(),t.render(e,u),t.setRenderTarget(f,h,d),t.xr.enabled=g,n.texture.needsPMREMUpdate=!0}},Ac=class extends xn{constructor(t=[]){super(),this.isArrayCamera=!0,this.isMultiViewCamera=!1,this.cameras=t,this.perCameraFrustumCulled=!1}},Fa=class{constructor(){this._previousTime=0,this._currentTime=0,this._startTime=performance.now(),this._delta=0,this._elapsed=0,this._timescale=1,this._document=null,this._pageVisibilityHandler=null}connect(t){this._document=t,t.hidden!==void 0&&(this._pageVisibilityHandler=by.bind(this),t.addEventListener("visibilitychange",this._pageVisibilityHandler,!1))}disconnect(){this._pageVisibilityHandler!==null&&(this._document.removeEventListener("visibilitychange",this._pageVisibilityHandler),this._pageVisibilityHandler=null),this._document=null}getDelta(){return this._delta/1e3}getElapsed(){return this._elapsed/1e3}getTimescale(){return this._timescale}setTimescale(t){return this._timescale=t,this}reset(){return this._currentTime=performance.now()-this._startTime,this}dispose(){this.disconnect()}update(t){return this._pageVisibilityHandler!==null&&this._document.hidden===!0?this._delta=0:(this._previousTime=this._currentTime,this._currentTime=(t!==void 0?t:performance.now())-this._startTime,this._delta=(this._currentTime-this._previousTime)*this._timescale,this._elapsed+=this._delta),this}};function by(){this._document.hidden===!1&&this.reset()}var Uf="\\[\\]\\.:\\/",wy=new RegExp("["+Uf+"]","g"),Ff="[^"+Uf+"]",Ty="[^"+Uf.replace("\\.","")+"]",Ey=/((?:WC+[\/:])*)/.source.replace("WC",Ff),Ay=/(WCOD+)?/.source.replace("WCOD",Ty),Ry=/(?:\.(WC+)(?:\[(.+)\])?)?/.source.replace("WC",Ff),Cy=/\.(WC+)(?:\[(.+)\])?/.source.replace("WC",Ff),Py=new RegExp("^"+Ey+Ay+Ry+Cy+"$"),Iy=["material","materials","bones","map"],jl=["__proto__","constructor","prototype"],sf=class{constructor(t,e,n){let i=n||Be.parseTrackName(e);this._targetGroup=t,this._bindings=t.subscribe_(e,i)}getValue(t,e){this.bind();let n=this._targetGroup.nCachedObjects_,i=this._bindings[n];i!==void 0&&i.getValue(t,e)}setValue(t,e){let n=this._bindings;for(let i=this._targetGroup.nCachedObjects_,r=n.length;i!==r;++i)n[i].setValue(t,e)}bind(){let t=this._bindings;for(let e=this._targetGroup.nCachedObjects_,n=t.length;e!==n;++e)t[e].bind()}unbind(){let t=this._bindings;for(let e=this._targetGroup.nCachedObjects_,n=t.length;e!==n;++e)t[e].unbind()}},Be=class s{constructor(t,e,n){this.path=e,this.parsedPath=n||s.parseTrackName(e),this.node=s.findNode(t,this.parsedPath.nodeName),this.rootNode=t,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}static create(t,e,n){return t&&t.isAnimationObjectGroup?new s.Composite(t,e,n):new s(t,e,n)}static sanitizeNodeName(t){return t.replace(/\s/g,"_").replace(wy,"")}static parseTrackName(t){let e=Py.exec(t);if(e===null)throw new Error("THREE.PropertyBinding: Cannot parse trackName: "+t);let n={nodeName:e[2],objectName:e[3],objectIndex:e[4],propertyName:e[5],propertyIndex:e[6]},i=n.nodeName&&n.nodeName.lastIndexOf(".");if(i!==void 0&&i!==-1){let r=n.nodeName.substring(i+1);Iy.indexOf(r)!==-1&&(n.nodeName=n.nodeName.substring(0,i),n.objectName=r)}if(n.propertyName===null||n.propertyName.length===0)throw new Error("THREE.PropertyBinding: can not parse propertyName from trackName: "+t);return n}static findNode(t,e){if(e===void 0||e===""||e==="."||e===-1||e===t.name||e===t.uuid)return t;if(t.skeleton){let n=t.skeleton.getBoneByName(e);if(n!==void 0)return n}if(t.children){let n=function(r){for(let o=0;o<r.length;o++){let a=r[o];if(a.name===e||a.uuid===e)return a;let l=n(a.children);if(l)return l}return null},i=n(t.children);if(i)return i}return null}_getValue_unavailable(){}_setValue_unavailable(){}_getValue_direct(t,e){t[e]=this.targetObject[this.propertyName]}_getValue_array(t,e){let n=this.resolvedProperty;for(let i=0,r=n.length;i!==r;++i)t[e++]=n[i]}_getValue_arrayElement(t,e){t[e]=this.resolvedProperty[this.propertyIndex]}_getValue_toArray(t,e){this.resolvedProperty.toArray(t,e)}_setValue_direct(t,e){this.targetObject[this.propertyName]=t[e]}_setValue_direct_setNeedsUpdate(t,e){this.targetObject[this.propertyName]=t[e],this.targetObject.needsUpdate=!0}_setValue_direct_setMatrixWorldNeedsUpdate(t,e){this.targetObject[this.propertyName]=t[e],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_array(t,e){let n=this.resolvedProperty;for(let i=0,r=n.length;i!==r;++i)n[i]=t[e++]}_setValue_array_setNeedsUpdate(t,e){let n=this.resolvedProperty;for(let i=0,r=n.length;i!==r;++i)n[i]=t[e++];this.targetObject.needsUpdate=!0}_setValue_array_setMatrixWorldNeedsUpdate(t,e){let n=this.resolvedProperty;for(let i=0,r=n.length;i!==r;++i)n[i]=t[e++];this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_arrayElement(t,e){this.resolvedProperty[this.propertyIndex]=t[e]}_setValue_arrayElement_setNeedsUpdate(t,e){this.resolvedProperty[this.propertyIndex]=t[e],this.targetObject.needsUpdate=!0}_setValue_arrayElement_setMatrixWorldNeedsUpdate(t,e){this.resolvedProperty[this.propertyIndex]=t[e],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_fromArray(t,e){this.resolvedProperty.fromArray(t,e)}_setValue_fromArray_setNeedsUpdate(t,e){this.resolvedProperty.fromArray(t,e),this.targetObject.needsUpdate=!0}_setValue_fromArray_setMatrixWorldNeedsUpdate(t,e){this.resolvedProperty.fromArray(t,e),this.targetObject.matrixWorldNeedsUpdate=!0}_getValue_unbound(t,e){this.bind(),this.getValue(t,e)}_setValue_unbound(t,e){this.bind(),this.setValue(t,e)}bind(){let t=this.node,e=this.parsedPath,n=e.objectName,i=e.propertyName,r=e.propertyIndex;if(t||(t=s.findNode(this.rootNode,e.nodeName),this.node=t),this.getValue=this._getValue_unavailable,this.setValue=this._setValue_unavailable,!t){Ft("PropertyBinding: No target node found for track: "+this.path+".");return}if(jl.includes(n)||jl.includes(e.objectIndex)||jl.includes(i)||jl.includes(r)){Gt("PropertyBinding: Can not bind to unsafe property for track: "+this.path+".");return}if(n){let c=e.objectIndex;switch(n){case"materials":if(!t.material){Gt("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!t.material.materials){Gt("PropertyBinding: Can not bind to material.materials as node.material does not have a materials array.",this);return}t=t.material.materials;break;case"bones":if(!t.skeleton){Gt("PropertyBinding: Can not bind to bones as node does not have a skeleton.",this);return}t=t.skeleton.bones;for(let u=0;u<t.length;u++)if(t[u].name===c){c=u;break}break;case"map":if("map"in t){t=t.map;break}if(!t.material){Gt("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!t.material.map){Gt("PropertyBinding: Can not bind to material.map as node.material does not have a map.",this);return}t=t.material.map;break;default:if(t[n]===void 0){Gt("PropertyBinding: Can not bind to objectName of node undefined.",this);return}t=t[n]}if(c!==void 0){if(t[c]===void 0){Gt("PropertyBinding: Trying to bind to objectIndex of objectName, but is undefined.",this,t);return}t=t[c]}}let o=t[i];if(o===void 0){let c=e.nodeName;Gt("PropertyBinding: Trying to update property for track: "+c+"."+i+" but it wasn't found.",t);return}let a=this.Versioning.None;this.targetObject=t,t.isMaterial===!0?a=this.Versioning.NeedsUpdate:t.isObject3D===!0&&(a=this.Versioning.MatrixWorldNeedsUpdate);let l=this.BindingType.Direct;if(r!==void 0){if(i==="morphTargetInfluences"){if(!t.geometry){Gt("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.",this);return}if(!t.geometry.morphAttributes){Gt("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.morphAttributes.",this);return}t.morphTargetDictionary[r]!==void 0&&(r=t.morphTargetDictionary[r])}if(o[r]===void 0){Gt("PropertyBinding: Trying to update property index for track: "+this.path+" but it wasn't found.",t);return}l=this.BindingType.ArrayElement,this.resolvedProperty=o,this.propertyIndex=r}else o.fromArray!==void 0&&o.toArray!==void 0?(l=this.BindingType.HasFromToArray,this.resolvedProperty=o):Array.isArray(o)?(l=this.BindingType.EntireArray,this.resolvedProperty=o):this.propertyName=i;this.getValue=this.GetterByBindingType[l],this.setValue=this.SetterByBindingTypeAndVersioning[l][a]}unbind(){this.node=null,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}};Be.Composite=sf;Be.prototype.BindingType={Direct:0,EntireArray:1,ArrayElement:2,HasFromToArray:3};Be.prototype.Versioning={None:0,NeedsUpdate:1,MatrixWorldNeedsUpdate:2};Be.prototype.GetterByBindingType=[Be.prototype._getValue_direct,Be.prototype._getValue_array,Be.prototype._getValue_arrayElement,Be.prototype._getValue_toArray];Be.prototype.SetterByBindingTypeAndVersioning=[[Be.prototype._setValue_direct,Be.prototype._setValue_direct_setNeedsUpdate,Be.prototype._setValue_direct_setMatrixWorldNeedsUpdate],[Be.prototype._setValue_array,Be.prototype._setValue_array_setNeedsUpdate,Be.prototype._setValue_array_setMatrixWorldNeedsUpdate],[Be.prototype._setValue_arrayElement,Be.prototype._setValue_arrayElement_setNeedsUpdate,Be.prototype._setValue_arrayElement_setMatrixWorldNeedsUpdate],[Be.prototype._setValue_fromArray,Be.prototype._setValue_fromArray_setNeedsUpdate,Be.prototype._setValue_fromArray_setMatrixWorldNeedsUpdate]];var $b=new Float32Array(1);var rf=class{static{this.prototype.isMatrix2=!0}constructor(t,e,n,i){this.elements=[1,0,0,1],t!==void 0&&this.set(t,e,n,i)}identity(){return this.set(1,0,0,1),this}fromArray(t,e=0){for(let n=0;n<4;n++)this.elements[n]=t[n+e];return this}set(t,e,n,i){let r=this.elements;return r[0]=t,r[2]=e,r[1]=n,r[3]=i,this}};var ym=new D,Ql=new D,$r=new D,jr=new D,qh=new D,Ly=new D,Ny=new D,qn=class{constructor(t=new D,e=new D){this.start=t,this.end=e}set(t,e){return this.start.copy(t),this.end.copy(e),this}copy(t){return this.start.copy(t.start),this.end.copy(t.end),this}getCenter(t){return t.addVectors(this.start,this.end).multiplyScalar(.5)}delta(t){return t.subVectors(this.end,this.start)}distanceSq(){return this.start.distanceToSquared(this.end)}distance(){return this.start.distanceTo(this.end)}at(t,e){return this.delta(e).multiplyScalar(t).add(this.start)}closestPointToPointParameter(t,e){ym.subVectors(t,this.start),Ql.subVectors(this.end,this.start);let n=Ql.dot(Ql);if(n===0)return 0;let r=Ql.dot(ym)/n;return e&&(r=$t(r,0,1)),r}closestPointToPoint(t,e,n){let i=this.closestPointToPointParameter(t,e);return this.delta(n).multiplyScalar(i).add(this.start)}distanceSqToLine3(t,e=Ly,n=Ny){let i=10000000000000001e-32,r,o,a=this.start,l=t.start,c=this.end,u=t.end;$r.subVectors(c,a),jr.subVectors(u,l),qh.subVectors(a,l);let f=$r.dot($r),h=jr.dot(jr),d=jr.dot(qh);if(f<=i&&h<=i)return e.copy(a),n.copy(l),e.distanceToSquared(n);if(f<=i)r=0,o=d/h,o=$t(o,0,1);else{let g=$r.dot(qh);if(h<=i)o=0,r=$t(-g/f,0,1);else{let x=$r.dot(jr),p=f*h-x*x;p!==0?r=$t((x*d-g*h)/p,0,1):r=0,o=(x*r+d)/h,o<0?(o=0,r=$t(-g/f,0,1)):o>1&&(o=1,r=$t((x-g)/f,0,1))}}return e.copy(a).addScaledVector($r,r),n.copy(l).addScaledVector(jr,o),e.distanceToSquared(n)}applyMatrix4(t){return this.start.applyMatrix4(t),this.end.applyMatrix4(t),this}equals(t){return t.start.equals(this.start)&&t.end.equals(this.end)}clone(){return new this.constructor().copy(this)}};function Bf(s,t,e,n){let i=Dy(n);switch(e){case bf:return s*t;case Dc:return s*t/i.components*i.byteLength;case Uc:return s*t/i.components*i.byteLength;case Gs:return s*t*2/i.components*i.byteLength;case Fc:return s*t*2/i.components*i.byteLength;case wf:return s*t*3/i.components*i.byteLength;case ii:return s*t*4/i.components*i.byteLength;case Bc:return s*t*4/i.components*i.byteLength;case Ha:case Ga:return Math.floor((s+3)/4)*Math.floor((t+3)/4)*8;case Wa:case Xa:return Math.floor((s+3)/4)*Math.floor((t+3)/4)*16;case zc:case Vc:return Math.max(s,16)*Math.max(t,8)/4;case Oc:case kc:return Math.max(s,8)*Math.max(t,8)/2;case Hc:case Gc:case Xc:case qc:return Math.floor((s+3)/4)*Math.floor((t+3)/4)*8;case Wc:case qa:case Yc:return Math.floor((s+3)/4)*Math.floor((t+3)/4)*16;case Mo:return Math.floor((s+3)/4)*Math.floor((t+3)/4)*16;case Kc:return Math.floor((s+4)/5)*Math.floor((t+3)/4)*16;case Zc:return Math.floor((s+4)/5)*Math.floor((t+4)/5)*16;case Jc:return Math.floor((s+5)/6)*Math.floor((t+4)/5)*16;case bo:return Math.floor((s+5)/6)*Math.floor((t+5)/6)*16;case $c:return Math.floor((s+7)/8)*Math.floor((t+4)/5)*16;case jc:return Math.floor((s+7)/8)*Math.floor((t+5)/6)*16;case wo:return Math.floor((s+7)/8)*Math.floor((t+7)/8)*16;case Qc:return Math.floor((s+9)/10)*Math.floor((t+4)/5)*16;case tu:return Math.floor((s+9)/10)*Math.floor((t+5)/6)*16;case eu:return Math.floor((s+9)/10)*Math.floor((t+7)/8)*16;case nu:return Math.floor((s+9)/10)*Math.floor((t+9)/10)*16;case iu:return Math.floor((s+11)/12)*Math.floor((t+9)/10)*16;case su:return Math.floor((s+11)/12)*Math.floor((t+11)/12)*16;case ru:case ou:case au:return Math.ceil(s/4)*Math.ceil(t/4)*16;case lu:case cu:return Math.ceil(s/4)*Math.ceil(t/4)*8;case Ya:case uu:return Math.ceil(s/4)*Math.ceil(t/4)*16}throw new Error(`Unable to determine texture byte length for ${e} format.`)}function Dy(s){switch(s){case Fn:case vf:return{byteLength:1,components:1};case So:case _f:case Ni:return{byteLength:2,components:1};case Lc:case Nc:return{byteLength:2,components:4};case Li:case Ic:case An:return{byteLength:4,components:1};case Sf:case Mf:return{byteLength:4,components:3}}throw new Error(`THREE.TextureUtils: Unknown texture type ${s}.`)}typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("register",{detail:{revision:"188"}}));typeof window<"u"&&(window.__THREE__?Ft("WARNING: Multiple instances of Three.js being imported."):window.__THREE__="188");function Tg(){let s=null,t=!1,e=null,n=null;function i(r,o){n=s.requestAnimationFrame(i),e(r,o)}return{start:function(){t!==!0&&e!==null&&s!==null&&(n=s.requestAnimationFrame(i),t=!0)},stop:function(){s!==null&&s.cancelAnimationFrame(n),t=!1},setAnimationLoop:function(r){e=r},setContext:function(r){s=r}}}function Uy(s){let t=new WeakMap;function e(l,c){let u=l.array,f=l.usage,h=u.byteLength,d=s.createBuffer();s.bindBuffer(c,d),s.bufferData(c,u,f),l.onUploadCallback();let g;if(u instanceof Float32Array)g=s.FLOAT;else if(typeof Float16Array<"u"&&u instanceof Float16Array)g=s.HALF_FLOAT;else if(u instanceof Uint16Array)g=s.UNSIGNED_SHORT;else if(u instanceof Int16Array)g=s.SHORT;else if(u instanceof Uint32Array)g=s.UNSIGNED_INT;else if(u instanceof Int32Array)g=s.INT;else if(u instanceof Int8Array)g=s.BYTE;else if(u instanceof Uint8Array)g=s.UNSIGNED_BYTE;else if(u instanceof Uint8ClampedArray)g=s.UNSIGNED_BYTE;else throw new Error("THREE.WebGLAttributes: Unsupported buffer data format: "+u);return{buffer:d,type:g,bytesPerElement:u.BYTES_PER_ELEMENT,version:l.version,size:h}}function n(l,c,u){let f=c.array,h=c.updateRanges;if(s.bindBuffer(u,l),h.length===0)s.bufferSubData(u,0,f);else{h.sort(i);let d=0;for(let g=1;g<h.length;g++){let x=h[d],p=h[g];p.start<=x.start+x.count+1?x.count=Math.max(x.count,p.start+p.count-x.start):(++d,h[d]=p)}h.length=d+1;for(let g=0,x=h.length;g<x;g++){let p=h[g];s.bufferSubData(u,p.start*f.BYTES_PER_ELEMENT,f,p.start,p.count)}c.clearUpdateRanges()}c.onUploadCallback()}function i(l,c){return l.start-c.start}function r(l){return l.isInterleavedBufferAttribute&&(l=l.data),t.get(l)}function o(l){l.isInterleavedBufferAttribute&&(l=l.data);let c=t.get(l);c&&(s.deleteBuffer(c.buffer),t.delete(l))}function a(l,c){if(l.isInterleavedBufferAttribute&&(l=l.data),l.isGLBufferAttribute){let f=t.get(l);(!f||f.version<l.version)&&t.set(l,{buffer:l.buffer,type:l.type,bytesPerElement:l.elementSize,version:l.version});return}let u=t.get(l);if(u===void 0)t.set(l,e(l,c));else if(u.version<l.version){if(u.size!==l.array.byteLength)throw new Error("THREE.WebGLAttributes: The size of the buffer attribute's array buffer does not match the original size. Resizing buffer attributes is not supported.");n(u.buffer,l,c),u.version=l.version}}return{get:r,remove:o,update:a}}var Fy=`#ifdef USE_ALPHAHASH
	if ( diffuseColor.a < getAlphaHashThreshold( vPosition ) ) discard;
#endif`,By=`#ifdef USE_ALPHAHASH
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
#endif`,Oy=`#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, vAlphaMapUv ).g;
#endif`,zy=`#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,ky=`#ifdef USE_ALPHATEST
	#ifdef ALPHA_TO_COVERAGE
	diffuseColor.a = smoothstep( alphaTest, alphaTest + fwidth( diffuseColor.a ), diffuseColor.a );
	if ( diffuseColor.a == 0.0 ) discard;
	#else
	if ( diffuseColor.a < alphaTest ) discard;
	#endif
#endif`,Vy=`#ifdef USE_ALPHATEST
	uniform float alphaTest;
#endif`,Hy=`#ifdef USE_AOMAP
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
#endif`,Gy=`#ifdef USE_AOMAP
	uniform sampler2D aoMap;
	uniform float aoMapIntensity;
#endif`,Wy=`#ifdef USE_BATCHING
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
#endif`,Xy=`#ifdef USE_BATCHING
	mat4 batchingMatrix = getBatchingMatrix( getIndirectIndex( gl_DrawID ) );
#endif`,qy=`vec3 transformed = vec3( position );
#ifdef USE_ALPHAHASH
	vPosition = vec3( position );
#endif`,Yy=`vec3 objectNormal = vec3( normal );
#ifdef USE_TANGENT
	vec3 objectTangent = vec3( tangent.xyz );
#endif`,Ky=`float G_BlinnPhong_Implicit( ) {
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
} // validated`,Zy=`#ifdef USE_IRIDESCENCE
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
#endif`,Jy=`#ifdef USE_BUMPMAP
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
#endif`,$y=`#if NUM_CLIPPING_PLANES > 0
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
#endif`,jy=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
	uniform vec4 clippingPlanes[ NUM_CLIPPING_PLANES ];
#endif`,Qy=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
#endif`,tv=`#if NUM_CLIPPING_PLANES > 0
	vClipPosition = - mvPosition.xyz;
#endif`,ev=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	diffuseColor *= vColor;
#endif`,nv=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#endif`,iv=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	varying vec4 vColor;
#endif`,sv=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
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
#endif`,rv=`#define PI 3.141592653589793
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
} // validated`,ov=`vec3 transformedNormal = objectNormal;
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
#endif`,av=`#ifdef USE_DISPLACEMENTMAP
	uniform sampler2D displacementMap;
	uniform float displacementScale;
	uniform float displacementBias;
#endif`,lv=`#ifdef USE_DISPLACEMENTMAP
	transformed += normalize( objectNormal ) * ( texture2D( displacementMap, vDisplacementMapUv ).x * displacementScale + displacementBias );
#endif`,cv=`#ifdef USE_EMISSIVEMAP
	vec4 emissiveColor = texture2D( emissiveMap, vEmissiveMapUv );
	#ifdef DECODE_VIDEO_TEXTURE_EMISSIVE
		emissiveColor = sRGBTransferEOTF( emissiveColor );
	#endif
	totalEmissiveRadiance *= emissiveColor.rgb;
#endif`,uv=`#ifdef USE_EMISSIVEMAP
	uniform sampler2D emissiveMap;
#endif`,hv="gl_FragColor = linearToOutputTexel( gl_FragColor );",fv=`vec4 LinearTransferOETF( in vec4 value ) {
	return value;
}
vec4 sRGBTransferEOTF( in vec4 value ) {
	return vec4( mix( pow( value.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), value.rgb * 0.0773993808, vec3( lessThanEqual( value.rgb, vec3( 0.04045 ) ) ) ), value.a );
}
vec4 sRGBTransferOETF( in vec4 value ) {
	return vec4( mix( pow( value.rgb, vec3( 0.41666 ) ) * 1.055 - vec3( 0.055 ), value.rgb * 12.92, vec3( lessThanEqual( value.rgb, vec3( 0.0031308 ) ) ) ), value.a );
}`,dv=`#ifdef USE_ENVMAP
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
#endif`,pv=`#ifdef USE_ENVMAP
	uniform float envMapIntensity;
	uniform mat3 envMapRotation;
	uniform samplerCube envMap;
	#ifdef ENVMAP_TYPE_PMREM
		float roughnessToMip( const in float roughness ) {
			float r = clamp( roughness, 0.0, 1.0 );
			return ENVMAP_MAX_LOD * r * ( 2.0 - r );
		}
	#endif
#endif`,mv=`#ifdef USE_ENVMAP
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
#endif`,gv=`#ifdef USE_ENVMAP
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		
		varying vec3 vWorldPosition;
	#else
		varying vec3 vReflect;
		uniform float refractionRatio;
	#endif
#endif`,xv=`#ifdef USE_ENVMAP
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
#endif`,yv=`#ifdef USE_FOG
	vFogDepth = - mvPosition.z;
#endif`,vv=`#ifdef USE_FOG
	varying float vFogDepth;
#endif`,_v=`#ifdef USE_FOG
	#ifdef FOG_EXP2
		float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );
	#else
		float fogFactor = smoothstep( fogNear, fogFar, vFogDepth );
	#endif
	gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );
#endif`,Sv=`#ifdef USE_FOG
	uniform vec3 fogColor;
	varying float vFogDepth;
	#ifdef FOG_EXP2
		uniform float fogDensity;
	#else
		uniform float fogNear;
		uniform float fogFar;
	#endif
#endif`,Mv=`#ifdef USE_GRADIENTMAP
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
}`,bv=`#ifdef USE_LIGHTMAP
	uniform sampler2D lightMap;
	uniform float lightMapIntensity;
#endif`,wv=`LambertMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularStrength = specularStrength;`,Tv=`varying vec3 vViewPosition;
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
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Lambert`,Ev=`uniform bool receiveShadow;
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
#include <lightprobes_pars_fragment>`,Av=`#ifdef USE_ANISOTROPY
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
#endif`,Rv=`ToonMaterial material;
material.diffuseColor = diffuseColor.rgb;`,Cv=`varying vec3 vViewPosition;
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
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Toon`,Pv=`BlinnPhongMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularColor = specular;
material.specularShininess = shininess;
material.specularStrength = specularStrength;`,Iv=`varying vec3 vViewPosition;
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
#define RE_IndirectDiffuse		RE_IndirectDiffuse_BlinnPhong`,Lv=`PhysicalMaterial material;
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
#endif`,Nv=`uniform sampler2D dfgLUT;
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
}`,Dv=`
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
#endif`,Uv=`#if defined( RE_IndirectDiffuse )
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
#endif`,Fv=`#if defined( RE_IndirectDiffuse )
	RE_IndirectDiffuse( irradiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif
#if defined( RE_IndirectSpecular )
	RE_IndirectSpecular( radiance, clearcoatRadiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif`,Bv=`#if NUM_LIGHT_PROBE_GRIDS > 0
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
#endif`,Ov=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	gl_FragDepth = vIsPerspective == 0.0 ? gl_FragCoord.z : log2( vFragDepth ) * logDepthBufFC * 0.5;
#endif`,zv=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	uniform float logDepthBufFC;
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,kv=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,Vv=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	vFragDepth = 1.0 + gl_Position.w;
	vIsPerspective = float( isPerspectiveMatrix( projectionMatrix ) );
#endif`,Hv=`#ifdef USE_MAP
	vec4 sampledDiffuseColor = texture2D( map, vMapUv );
	#ifdef DECODE_VIDEO_TEXTURE
		sampledDiffuseColor = sRGBTransferEOTF( sampledDiffuseColor );
	#endif
	diffuseColor *= sampledDiffuseColor;
#endif`,Gv=`#ifdef USE_MAP
	uniform sampler2D map;
#endif`,Wv=`#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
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
#endif`,Xv=`#if defined( USE_POINTS_UV )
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
#endif`,qv=`float metalnessFactor = metalness;
#ifdef USE_METALNESSMAP
	vec4 texelMetalness = texture2D( metalnessMap, vMetalnessMapUv );
	metalnessFactor *= texelMetalness.b;
#endif`,Yv=`#ifdef USE_METALNESSMAP
	uniform sampler2D metalnessMap;
#endif`,Kv=`#ifdef USE_INSTANCING_MORPH
	float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	float morphTargetBaseInfluence = texelFetch( morphTexture, ivec2( 0, gl_InstanceID ), 0 ).r;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		morphTargetInfluences[i] =  texelFetch( morphTexture, ivec2( i + 1, gl_InstanceID ), 0 ).r;
	}
#endif`,Zv=`#if defined( USE_MORPHCOLORS )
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
#endif`,Jv=`#ifdef USE_MORPHNORMALS
	objectNormal *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) objectNormal += getMorph( gl_VertexID, i, 1 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,$v=`#ifdef USE_MORPHTARGETS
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
#endif`,jv=`#ifdef USE_MORPHTARGETS
	transformed *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) transformed += getMorph( gl_VertexID, i, 0 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,Qv=`float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;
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
vec3 nonPerturbedNormal = normal;`,t_=`#ifdef USE_NORMALMAP_OBJECTSPACE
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
#endif`,e_=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,n_=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,i_=`#ifndef FLAT_SHADED
	vNormal = normalize( transformedNormal );
	#ifdef USE_TANGENT
		vTangent = normalize( transformedTangent );
		vBitangent = normalize( cross( vNormal, vTangent ) * tangent.w );
		#ifdef FLIP_SIDED
			vBitangent = - vBitangent;
		#endif
	#endif
#endif`,s_=`#ifdef USE_NORMALMAP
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
#endif`,r_=`#ifdef USE_CLEARCOAT
	vec3 clearcoatNormal = nonPerturbedNormal;
#endif`,o_=`#ifdef USE_CLEARCOAT_NORMALMAP
	vec3 clearcoatMapN = texture2D( clearcoatNormalMap, vClearcoatNormalMapUv ).xyz * 2.0 - 1.0;
	clearcoatMapN.xy *= clearcoatNormalScale;
	clearcoatNormal = normalize( tbn2 * clearcoatMapN );
#endif`,a_=`#ifdef USE_CLEARCOATMAP
	uniform sampler2D clearcoatMap;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform sampler2D clearcoatNormalMap;
	uniform vec2 clearcoatNormalScale;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform sampler2D clearcoatRoughnessMap;
#endif`,l_=`#ifdef USE_IRIDESCENCEMAP
	uniform sampler2D iridescenceMap;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform sampler2D iridescenceThicknessMap;
#endif`,c_=`#ifdef OPAQUE
diffuseColor.a = 1.0;
#endif
#ifdef USE_TRANSMISSION
diffuseColor.a *= material.transmissionAlpha;
#endif
gl_FragColor = vec4( outgoingLight, diffuseColor.a );`,u_=`vec3 packNormalToRGB( const in vec3 normal ) {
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
}`,h_=`#ifdef PREMULTIPLIED_ALPHA
	gl_FragColor.rgb *= gl_FragColor.a;
#endif`,f_=`vec4 mvPosition = vec4( transformed, 1.0 );
#ifdef USE_BATCHING
	mvPosition = batchingMatrix * mvPosition;
#endif
#ifdef USE_INSTANCING
	mvPosition = instanceMatrix * mvPosition;
#endif
mvPosition = modelViewMatrix * mvPosition;
gl_Position = projectionMatrix * mvPosition;`,d_=`#ifdef DITHERING
	gl_FragColor.rgb = dithering( gl_FragColor.rgb );
#endif`,p_=`#ifdef DITHERING
	vec3 dithering( vec3 color ) {
		float grid_position = rand( gl_FragCoord.xy );
		vec3 dither_shift_RGB = vec3( 0.25 / 255.0, -0.25 / 255.0, 0.25 / 255.0 );
		dither_shift_RGB = mix( 2.0 * dither_shift_RGB, -2.0 * dither_shift_RGB, grid_position );
		return color + dither_shift_RGB;
	}
#endif`,m_=`float roughnessFactor = roughness;
#ifdef USE_ROUGHNESSMAP
	vec4 texelRoughness = texture2D( roughnessMap, vRoughnessMapUv );
	roughnessFactor *= texelRoughness.g;
#endif`,g_=`#ifdef USE_ROUGHNESSMAP
	uniform sampler2D roughnessMap;
#endif`,x_=`#if NUM_SPOT_LIGHT_COORDS > 0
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
#endif`,y_=`#if NUM_SPOT_LIGHT_COORDS > 0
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
#endif`,v_=`#if ( defined( USE_SHADOWMAP ) && ( NUM_DIR_LIGHT_SHADOWS > 0 || NUM_SUN_LIGHT_SHADOWS > 0 || NUM_POINT_LIGHT_SHADOWS > 0 ) ) || ( NUM_SPOT_LIGHT_COORDS > 0 )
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
#endif`,__=`float getShadowMask() {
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
}`,S_=`#ifdef USE_SKINNING
	mat4 boneMatX = getBoneMatrix( skinIndex.x );
	mat4 boneMatY = getBoneMatrix( skinIndex.y );
	mat4 boneMatZ = getBoneMatrix( skinIndex.z );
	mat4 boneMatW = getBoneMatrix( skinIndex.w );
#endif`,M_=`#ifdef USE_SKINNING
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
#endif`,b_=`#ifdef USE_SKINNING
	vec4 skinVertex = bindMatrix * vec4( transformed, 1.0 );
	vec4 skinned = vec4( 0.0 );
	skinned += boneMatX * skinVertex * skinWeight.x;
	skinned += boneMatY * skinVertex * skinWeight.y;
	skinned += boneMatZ * skinVertex * skinWeight.z;
	skinned += boneMatW * skinVertex * skinWeight.w;
	transformed = ( bindMatrixInverse * skinned ).xyz;
#endif`,w_=`#ifdef USE_SKINNING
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
#endif`,T_=`float specularStrength;
#ifdef USE_SPECULARMAP
	vec4 texelSpecular = texture2D( specularMap, vSpecularMapUv );
	specularStrength = texelSpecular.r;
#else
	specularStrength = 1.0;
#endif`,E_=`#ifdef USE_SPECULARMAP
	uniform sampler2D specularMap;
#endif`,A_=`#if defined( TONE_MAPPING )
	gl_FragColor.rgb = toneMapping( gl_FragColor.rgb );
#endif`,R_=`#ifndef saturate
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
vec3 CustomToneMapping( vec3 color ) { return color; }`,C_=`#ifdef USE_TRANSMISSION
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
#endif`,P_=`#ifdef USE_TRANSMISSION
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
#endif`,I_=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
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
#endif`,L_=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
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
#endif`,N_=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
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
#endif`,D_=`#if defined( USE_ENVMAP ) || defined( DISTANCE ) || defined ( USE_SHADOWMAP ) || defined ( USE_TRANSMISSION ) || NUM_SPOT_LIGHT_COORDS > 0
	vec4 worldPosition = vec4( transformed, 1.0 );
	#ifdef USE_BATCHING
		worldPosition = batchingMatrix * worldPosition;
	#endif
	#ifdef USE_INSTANCING
		worldPosition = instanceMatrix * worldPosition;
	#endif
	worldPosition = modelMatrix * worldPosition;
#endif`,U_=`varying vec2 vUv;
uniform mat3 uvTransform;
void main() {
	vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	gl_Position = vec4( position.xy, 1.0, 1.0 );
}`,F_=`uniform sampler2D t2D;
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
}`,B_=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,O_=`uniform float backgroundBlurriness;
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
}`,z_=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,k_=`uniform samplerCube tCube;
uniform float tFlip;
uniform float opacity;
varying vec3 vWorldDirection;
void main() {
	vec4 texColor = textureCube( tCube, vec3( tFlip * vWorldDirection.x, vWorldDirection.yz ) );
	gl_FragColor = texColor;
	gl_FragColor.a *= opacity;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,V_=`#include <common>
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
}`,H_=`#if DEPTH_PACKING == 3200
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
}`,G_=`#define DISTANCE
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
}`,W_=`#define DISTANCE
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
}`,X_=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
}`,q_=`uniform sampler2D tEquirect;
varying vec3 vWorldDirection;
#include <common>
void main() {
	vec3 direction = normalize( vWorldDirection );
	vec2 sampleUV = equirectUv( direction );
	gl_FragColor = texture2D( tEquirect, sampleUV );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Y_=`uniform float scale;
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
}`,K_=`uniform vec3 diffuse;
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
}`,Z_=`#include <common>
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
}`,J_=`uniform vec3 diffuse;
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
}`,$_=`#define LAMBERT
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
}`,j_=`#define LAMBERT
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
}`,Q_=`#define MATCAP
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
}`,tS=`#define MATCAP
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
}`,eS=`#define NORMAL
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
}`,nS=`#define NORMAL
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
}`,iS=`#define PHONG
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
}`,sS=`#define PHONG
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
}`,rS=`#define STANDARD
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
}`,oS=`#define STANDARD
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
}`,aS=`#define TOON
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
}`,lS=`#define TOON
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
}`,cS=`uniform float size;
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
}`,uS=`uniform vec3 diffuse;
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
}`,hS=`#include <common>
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
}`,fS=`uniform vec3 color;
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
}`,dS=`uniform float rotation;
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
}`,pS=`uniform vec3 diffuse;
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
}`,se={alphahash_fragment:Fy,alphahash_pars_fragment:By,alphamap_fragment:Oy,alphamap_pars_fragment:zy,alphatest_fragment:ky,alphatest_pars_fragment:Vy,aomap_fragment:Hy,aomap_pars_fragment:Gy,batching_pars_vertex:Wy,batching_vertex:Xy,begin_vertex:qy,beginnormal_vertex:Yy,bsdfs:Ky,iridescence_fragment:Zy,bumpmap_pars_fragment:Jy,clipping_planes_fragment:$y,clipping_planes_pars_fragment:jy,clipping_planes_pars_vertex:Qy,clipping_planes_vertex:tv,color_fragment:ev,color_pars_fragment:nv,color_pars_vertex:iv,color_vertex:sv,common:rv,defaultnormal_vertex:ov,displacementmap_pars_vertex:av,displacementmap_vertex:lv,emissivemap_fragment:cv,emissivemap_pars_fragment:uv,colorspace_fragment:hv,colorspace_pars_fragment:fv,envmap_fragment:dv,envmap_common_pars_fragment:pv,envmap_pars_fragment:mv,envmap_pars_vertex:gv,envmap_physical_pars_fragment:Av,envmap_vertex:xv,fog_vertex:yv,fog_pars_vertex:vv,fog_fragment:_v,fog_pars_fragment:Sv,gradientmap_pars_fragment:Mv,lightmap_pars_fragment:bv,lights_lambert_fragment:wv,lights_lambert_pars_fragment:Tv,lights_pars_begin:Ev,lights_toon_fragment:Rv,lights_toon_pars_fragment:Cv,lights_phong_fragment:Pv,lights_phong_pars_fragment:Iv,lights_physical_fragment:Lv,lights_physical_pars_fragment:Nv,lights_fragment_begin:Dv,lights_fragment_maps:Uv,lights_fragment_end:Fv,lightprobes_pars_fragment:Bv,logdepthbuf_fragment:Ov,logdepthbuf_pars_fragment:zv,logdepthbuf_pars_vertex:kv,logdepthbuf_vertex:Vv,map_fragment:Hv,map_pars_fragment:Gv,map_particle_fragment:Wv,map_particle_pars_fragment:Xv,metalnessmap_fragment:qv,metalnessmap_pars_fragment:Yv,morphinstance_vertex:Kv,morphcolor_vertex:Zv,morphnormal_vertex:Jv,morphtarget_pars_vertex:$v,morphtarget_vertex:jv,normal_fragment_begin:Qv,normal_fragment_maps:t_,normal_pars_fragment:e_,normal_pars_vertex:n_,normal_vertex:i_,normalmap_pars_fragment:s_,clearcoat_normal_fragment_begin:r_,clearcoat_normal_fragment_maps:o_,clearcoat_pars_fragment:a_,iridescence_pars_fragment:l_,opaque_fragment:c_,packing:u_,premultiplied_alpha_fragment:h_,project_vertex:f_,dithering_fragment:d_,dithering_pars_fragment:p_,roughnessmap_fragment:m_,roughnessmap_pars_fragment:g_,shadowmap_pars_fragment:x_,shadowmap_pars_vertex:y_,shadowmap_vertex:v_,shadowmask_pars_fragment:__,skinbase_vertex:S_,skinning_pars_vertex:M_,skinning_vertex:b_,skinnormal_vertex:w_,specularmap_fragment:T_,specularmap_pars_fragment:E_,tonemapping_fragment:A_,tonemapping_pars_fragment:R_,transmission_fragment:C_,transmission_pars_fragment:P_,uv_pars_fragment:I_,uv_pars_vertex:L_,uv_vertex:N_,worldpos_vertex:D_,background_vert:U_,background_frag:F_,backgroundCube_vert:B_,backgroundCube_frag:O_,cube_vert:z_,cube_frag:k_,depth_vert:V_,depth_frag:H_,distance_vert:G_,distance_frag:W_,equirect_vert:X_,equirect_frag:q_,linedashed_vert:Y_,linedashed_frag:K_,meshbasic_vert:Z_,meshbasic_frag:J_,meshlambert_vert:$_,meshlambert_frag:j_,meshmatcap_vert:Q_,meshmatcap_frag:tS,meshnormal_vert:eS,meshnormal_frag:nS,meshphong_vert:iS,meshphong_frag:sS,meshphysical_vert:rS,meshphysical_frag:oS,meshtoon_vert:aS,meshtoon_frag:lS,points_vert:cS,points_frag:uS,shadow_vert:hS,shadow_frag:fS,sprite_vert:dS,sprite_frag:pS},ja=class extends Wn{constructor(t=1,e={}){super(t,t,e),this.isWebGLCubeRenderTarget=!0;let n={width:t,height:t,depth:1},i=[n,n,n,n,n,n];this.texture=new ba(i),this._setTextureOptions(e),this.texture.isRenderTargetTexture=!0}fromEquirectangularTexture(t,e){this.texture.type=e.type,this.texture.colorSpace=e.colorSpace,this.texture.generateMipmaps=e.generateMipmaps,this.texture.minFilter=e.minFilter,this.texture.magFilter=e.magFilter;let n={uniforms:{tEquirect:{value:null}},vertexShader:`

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
			`},i=new mo(5,5,5),r=new ue({name:"CubemapFromEquirect",uniforms:Mr(n.uniforms),vertexShader:n.vertexShader,fragmentShader:n.fragmentShader,side:_n,blending:_r});r.uniforms.tEquirect.value=e;let o=new de(i,r),a=e.minFilter;return e.minFilter===ni&&(e.minFilter=cn),new yo(1,10,this).update(t,o),e.minFilter=a,o.geometry.dispose(),o.material.dispose(),this}clear(t,e=!0,n=!0,i=!0){let r=t.getRenderTarget();for(let o=0;o<6;o++)t.setRenderTarget(this,o),t.clear(e,n,i);t.setRenderTarget(r)}},mu=class{constructor(t,e){this._renderer=t,this._name=e,this._cubeCamera=new yo(1,10,null),this._boxMesh=new de(new mo(5,5,5),null),this._cubemapMaterial=null,this._equirectMaterial=null}fromTexture(t,e){let n;return t.mapping===Ss||t.mapping===Hs?(this._cubemapMaterial===null&&(this._cubemapMaterial=rg(this._name)),n=this._cubemapMaterial,n.uniforms.flipEnvMap.value=t.isRenderTargetTexture===!1?-1:1):(this._equirectMaterial===null&&(this._equirectMaterial=sg(this._name)),n=this._equirectMaterial),n.uniforms.envMap.value=t,this.render(e,0,n),e}render(t,e,n){let i=this._boxMesh,r=this._cubeCamera;i.material=n,r.renderTarget=t,r.activeMipmapLevel=e;let o=t.width>>e;t.viewport.set(0,0,o,o),r.update(this._renderer,i),t.viewport.set(0,0,t.width,t.height)}compileCubemapShader(){this._cubemapMaterial===null&&(this._cubemapMaterial=rg(this._name),this._compileMaterial(this._cubemapMaterial))}compileEquirectangularShader(){this._equirectMaterial===null&&(this._equirectMaterial=sg(this._name),this._compileMaterial(this._equirectMaterial))}dispose(){this._cubemapMaterial!==null&&this._cubemapMaterial.dispose(),this._equirectMaterial!==null&&this._equirectMaterial.dispose(),this._boxMesh.geometry.dispose()}_compileMaterial(t){this._boxMesh.material=t,this._renderer.compile(this._boxMesh,this._cubeCamera.children[0])}};function gu(s,t,e){return new ja(s,{minFilter:ni,generateMipmaps:t,type:Ni,colorSpace:Gn,depthBuffer:e})}function Ao(s,t,e){return new ue({name:s,uniforms:t,vertexShader:se.cube_vert,fragmentShader:e,side:_n,blending:_r,depthTest:!1,depthWrite:!1})}function sg(s){return Ao(s+"EquirectangularToCubemap",{envMap:{value:null}},`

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
	`)}function rg(s){return Ao(s+"CubemapToCubemap",{envMap:{value:null},flipEnvMap:{value:-1}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float flipEnvMap;

		void main() {

			gl_FragColor = vec4( textureLod( envMap, vec3( flipEnvMap * vWorldDirection.x, vWorldDirection.yz ), 0.0 ).rgb, 1.0 );

		}
	`)}var mS=256,og=256,gS=512,kf=class{constructor(t){this._cubeMapGenerator=new mu(t,"BackgroundBlur"),this._sourceTarget=null,this._blurMaterial=null}fromTexture(t,e,n=null){let i=e*9-1,r=(i<0?Math.max(i+1,0):Math.pow(2,i))/64,o=Math.min(Math.max(Za(6/r),16),mS),a=Math.min(2*o,og),l=2/a,c=2/o,u=Math.max(Math.sqrt(Math.max(r*r-c*c/3-l*l/6,0)),.25*c);n!==null&&n.width!==o&&(n.dispose(),n=null),n===null&&(n=gu(o,!1,!1),n.texture.minFilter=cn);let f=this._getSourceTarget(t);this._blurMaterial===null&&(this._blurMaterial=xS());let h=this._blurMaterial.uniforms;return h.envMap.value=f.texture,h.falloff.value=-.5/(u*u),h.level.value=Math.log2(f.width/a),h.sourceSize.value=a,h.radius.value=o>16?Math.ceil(4*u/l):0,this._cubeMapGenerator.render(n,0,this._blurMaterial),n}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._cubeMapGenerator.dispose()}_getSourceTarget(t){let e=t.image,i=t.mapping===Ss||t.mapping===Hs?e[0].width||e[0].image.width:e.width/8,r=Math.min(Math.max(Za(i),og),gS);return this._sourceTarget!==null&&this._sourceTarget.width!==r&&(this._sourceTarget.dispose(),this._sourceTarget=null),this._sourceTarget===null&&(this._sourceTarget=gu(r,!0,!1)),this._cubeMapGenerator.fromTexture(t,this._sourceTarget),this._sourceTarget}};function xS(){return Ao("BackgroundBlur",{envMap:{value:null},falloff:{value:0},level:{value:0},sourceSize:{value:0},radius:{value:0}},`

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
	`)}var bt={common:{diffuse:{value:new Ot(16777215)},opacity:{value:1},map:{value:null},mapTransform:{value:new Yt},alphaMap:{value:null},alphaMapTransform:{value:new Yt},alphaTest:{value:0}},specularmap:{specularMap:{value:null},specularMapTransform:{value:new Yt}},envmap:{envMap:{value:null},envMapRotation:{value:new Yt},reflectivity:{value:1},ior:{value:1.5},refractionRatio:{value:.98},dfgLUT:{value:null}},aomap:{aoMap:{value:null},aoMapIntensity:{value:1},aoMapTransform:{value:new Yt}},lightmap:{lightMap:{value:null},lightMapIntensity:{value:1},lightMapTransform:{value:new Yt}},bumpmap:{bumpMap:{value:null},bumpMapTransform:{value:new Yt},bumpScale:{value:1}},normalmap:{normalMap:{value:null},normalMapTransform:{value:new Yt},normalScale:{value:new Dt(1,1)}},displacementmap:{displacementMap:{value:null},displacementMapTransform:{value:new Yt},displacementScale:{value:1},displacementBias:{value:0}},emissivemap:{emissiveMap:{value:null},emissiveMapTransform:{value:new Yt}},metalnessmap:{metalnessMap:{value:null},metalnessMapTransform:{value:new Yt}},roughnessmap:{roughnessMap:{value:null},roughnessMapTransform:{value:new Yt}},gradientmap:{gradientMap:{value:null}},fog:{fogDensity:{value:25e-5},fogNear:{value:1},fogFar:{value:2e3},fogColor:{value:new Ot(16777215)}},lights:{ambientLightColor:{value:[]},sunLights:{value:[],properties:{direction:{},color:{}}},sunLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},sunShadowMatrix:{value:[]},sunShadowCascade:{value:[]},directionalLights:{value:[],properties:{direction:{},color:{}}},directionalLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},directionalShadowMatrix:{value:[]},spotLights:{value:[],properties:{color:{},position:{},direction:{},distance:{},coneCos:{},penumbraCos:{},decay:{}}},spotLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},spotLightMap:{value:[]},spotLightMatrix:{value:[]},pointLights:{value:[],properties:{color:{},position:{},decay:{},distance:{}}},pointLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{},shadowCameraNear:{},shadowCameraFar:{}}},pointShadowMatrix:{value:[]},hemisphereLights:{value:[],properties:{direction:{},skyColor:{},groundColor:{}}},rectAreaLights:{value:[],properties:{color:{},position:{},width:{},height:{}}},ltc_1:{value:null},ltc_2:{value:null},probesSH:{value:[]},probesMin:{value:[]},probesMax:{value:[]},probesResolution:{value:[]},probesIntensity:{value:[]}},points:{diffuse:{value:new Ot(16777215)},opacity:{value:1},size:{value:1},scale:{value:1},map:{value:null},alphaMap:{value:null},alphaMapTransform:{value:new Yt},alphaTest:{value:0},uvTransform:{value:new Yt}},sprite:{diffuse:{value:new Ot(16777215)},opacity:{value:1},center:{value:new Dt(.5,.5)},rotation:{value:0},map:{value:null},mapTransform:{value:new Yt},alphaMap:{value:null},alphaMapTransform:{value:new Yt},alphaTest:{value:0}}},$i={basic:{uniforms:Bn([bt.common,bt.specularmap,bt.envmap,bt.aomap,bt.lightmap,bt.fog]),vertexShader:se.meshbasic_vert,fragmentShader:se.meshbasic_frag},lambert:{uniforms:Bn([bt.common,bt.specularmap,bt.envmap,bt.aomap,bt.lightmap,bt.emissivemap,bt.bumpmap,bt.normalmap,bt.displacementmap,bt.fog,bt.lights,{emissive:{value:new Ot(0)},envMapIntensity:{value:1}}]),vertexShader:se.meshlambert_vert,fragmentShader:se.meshlambert_frag},phong:{uniforms:Bn([bt.common,bt.specularmap,bt.envmap,bt.aomap,bt.lightmap,bt.emissivemap,bt.bumpmap,bt.normalmap,bt.displacementmap,bt.fog,bt.lights,{emissive:{value:new Ot(0)},specular:{value:new Ot(1118481)},shininess:{value:30},envMapIntensity:{value:1}}]),vertexShader:se.meshphong_vert,fragmentShader:se.meshphong_frag},standard:{uniforms:Bn([bt.common,bt.envmap,bt.aomap,bt.lightmap,bt.emissivemap,bt.bumpmap,bt.normalmap,bt.displacementmap,bt.roughnessmap,bt.metalnessmap,bt.fog,bt.lights,{emissive:{value:new Ot(0)},roughness:{value:1},metalness:{value:0},envMapIntensity:{value:1}}]),vertexShader:se.meshphysical_vert,fragmentShader:se.meshphysical_frag},toon:{uniforms:Bn([bt.common,bt.aomap,bt.lightmap,bt.emissivemap,bt.bumpmap,bt.normalmap,bt.displacementmap,bt.gradientmap,bt.fog,bt.lights,{emissive:{value:new Ot(0)}}]),vertexShader:se.meshtoon_vert,fragmentShader:se.meshtoon_frag},matcap:{uniforms:Bn([bt.common,bt.bumpmap,bt.normalmap,bt.displacementmap,bt.fog,{matcap:{value:null}}]),vertexShader:se.meshmatcap_vert,fragmentShader:se.meshmatcap_frag},points:{uniforms:Bn([bt.points,bt.fog]),vertexShader:se.points_vert,fragmentShader:se.points_frag},dashed:{uniforms:Bn([bt.common,bt.fog,{scale:{value:1},dashSize:{value:1},totalSize:{value:2}}]),vertexShader:se.linedashed_vert,fragmentShader:se.linedashed_frag},depth:{uniforms:Bn([bt.common,bt.displacementmap]),vertexShader:se.depth_vert,fragmentShader:se.depth_frag},normal:{uniforms:Bn([bt.common,bt.bumpmap,bt.normalmap,bt.displacementmap,{opacity:{value:1}}]),vertexShader:se.meshnormal_vert,fragmentShader:se.meshnormal_frag},sprite:{uniforms:Bn([bt.sprite,bt.fog]),vertexShader:se.sprite_vert,fragmentShader:se.sprite_frag},background:{uniforms:{uvTransform:{value:new Yt},t2D:{value:null},backgroundIntensity:{value:1}},vertexShader:se.background_vert,fragmentShader:se.background_frag},backgroundCube:{uniforms:{envMap:{value:null},backgroundBlurriness:{value:0},backgroundIntensity:{value:1},backgroundRotation:{value:new Yt}},vertexShader:se.backgroundCube_vert,fragmentShader:se.backgroundCube_frag},cube:{uniforms:{tCube:{value:null},tFlip:{value:-1},opacity:{value:1}},vertexShader:se.cube_vert,fragmentShader:se.cube_frag},equirect:{uniforms:{tEquirect:{value:null}},vertexShader:se.equirect_vert,fragmentShader:se.equirect_frag},distance:{uniforms:Bn([bt.common,bt.displacementmap,{referencePosition:{value:new D},nearDistance:{value:1},farDistance:{value:1e3}}]),vertexShader:se.distance_vert,fragmentShader:se.distance_frag},shadow:{uniforms:Bn([bt.lights,bt.fog,{color:{value:new Ot(0)},opacity:{value:1}}]),vertexShader:se.shadow_vert,fragmentShader:se.shadow_frag}};$i.physical={uniforms:Bn([$i.standard.uniforms,{clearcoat:{value:0},clearcoatMap:{value:null},clearcoatMapTransform:{value:new Yt},clearcoatNormalMap:{value:null},clearcoatNormalMapTransform:{value:new Yt},clearcoatNormalScale:{value:new Dt(1,1)},clearcoatRoughness:{value:0},clearcoatRoughnessMap:{value:null},clearcoatRoughnessMapTransform:{value:new Yt},diffuseRoughness:{value:0},diffuseRoughnessMap:{value:null},diffuseRoughnessMapTransform:{value:new Yt},dispersion:{value:0},retroreflectivity:{value:0},iridescence:{value:0},iridescenceMap:{value:null},iridescenceMapTransform:{value:new Yt},iridescenceIOR:{value:1.3},iridescenceThicknessMinimum:{value:100},iridescenceThicknessMaximum:{value:400},iridescenceThicknessMap:{value:null},iridescenceThicknessMapTransform:{value:new Yt},sheen:{value:0},sheenColor:{value:new Ot(0)},sheenColorMap:{value:null},sheenColorMapTransform:{value:new Yt},sheenRoughness:{value:1},sheenRoughnessMap:{value:null},sheenRoughnessMapTransform:{value:new Yt},transmission:{value:0},transmissionMap:{value:null},transmissionMapTransform:{value:new Yt},transmissionSamplerSize:{value:new Dt},transmissionSamplerMap:{value:null},thickness:{value:0},thicknessMap:{value:null},thicknessMapTransform:{value:new Yt},attenuationDistance:{value:0},attenuationColor:{value:new Ot(0)},specularColor:{value:new Ot(1,1,1)},specularColorMap:{value:null},specularColorMapTransform:{value:new Yt},specularIntensity:{value:1},specularIntensityMap:{value:null},specularIntensityMapTransform:{value:new Yt},anisotropyVector:{value:new Dt},anisotropyMap:{value:null},anisotropyMapTransform:{value:new Yt}}]),vertexShader:se.meshphysical_vert,fragmentShader:se.meshphysical_frag};var du={r:0,b:0,g:0},yS=new wt,Eg=new Yt;Eg.set(-1,0,0,0,1,0,0,0,1);function vS(s,t,e,n,i,r){let o=new Ot(0),a=i===!0?0:1,l,c,u=null,f=0,h=null,d=new WeakMap,g=null;function x(b){let w=b.isScene===!0?b.background:null;if(w&&w.isTexture){let y=w.mapping;(y===Ss||y===Hs||y===za||y===ka)&&b.backgroundBlurriness>0&&w.isPMREMTexture===!1?w=p(b):w=t.get(w)}return w}function p(b){let w=b.background,y=d.get(b);y===void 0&&(y={texture:null,version:0,blurriness:0,renderTarget:null,onTextureDispose:function(){y.texture.removeEventListener("dispose",y.onTextureDispose),y.texture=null,y.renderTarget.dispose(),y.renderTarget=null}},d.set(b,y));let M=b.backgroundBlurriness;if(y.texture!==w||y.version!==w.pmremVersion||y.blurriness!==M){let E=w.image;if(!(E&&(w.isCubeTexture===!0?E.length===6&&E.includes(void 0)===!1:E.height>0)))return null;g===null&&(g=new kf(s)),y.renderTarget=g.fromTexture(w,M,y.renderTarget),y.texture!==w&&(y.texture!==null&&y.texture.removeEventListener("dispose",y.onTextureDispose),w.addEventListener("dispose",y.onTextureDispose),y.texture=w),y.version=w.pmremVersion,y.blurriness=M}return y.renderTarget.texture}function m(b){let w=!1,y=x(b);y===null?S(o,a):y&&y.isColor&&(S(y,1),w=!0);let M=s.xr.getEnvironmentBlendMode();M==="additive"?e.buffers.color.setClear(0,0,0,1,r):M==="alpha-blend"&&e.buffers.color.setClear(0,0,0,0,r),(s.autoClear||w)&&(e.buffers.depth.setTest(!0),e.buffers.depth.setMask(!0),e.buffers.color.setMask(!0),s.clear(s.autoClearColor,s.autoClearDepth,s.autoClearStencil))}function v(b,w){let y=x(w);y&&y.isCubeTexture?(c===void 0&&(c=new de(new mo(1,1,1),new ue({name:"BackgroundCubeMaterial",uniforms:Mr($i.backgroundCube.uniforms),vertexShader:$i.backgroundCube.vertexShader,fragmentShader:$i.backgroundCube.fragmentShader,side:_n,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),c.geometry.deleteAttribute("normal"),c.geometry.deleteAttribute("uv"),c.onBeforeRender=function(M,E,T){this.matrixWorld.copyPosition(T.matrixWorld)},Object.defineProperty(c.material,"envMap",{get:function(){return this.uniforms.envMap.value}}),n.update(c)),c.material.uniforms.envMap.value=y,c.material.uniforms.backgroundBlurriness.value=w.backgroundBlurriness,c.material.uniforms.backgroundIntensity.value=w.backgroundIntensity,c.material.uniforms.backgroundRotation.value.setFromMatrix4(yS.makeRotationFromEuler(w.backgroundRotation)).transpose(),y.isRenderTargetTexture===!1&&c.material.uniforms.backgroundRotation.value.premultiply(Eg),c.material.toneMapped=oe.getTransfer(y.colorSpace)!==Ae,(u!==y||f!==y.version||h!==s.toneMapping)&&(c.material.needsUpdate=!0,u=y,f=y.version,h=s.toneMapping),c.layers.enableAll(),b.unshift(c,c.geometry,c.material,0,0,null)):y&&y.isTexture&&(l===void 0&&(l=new de(new un(2,2),new ue({name:"BackgroundMaterial",uniforms:Mr($i.background.uniforms),vertexShader:$i.background.vertexShader,fragmentShader:$i.background.fragmentShader,side:Yn,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),l.geometry.deleteAttribute("normal"),Object.defineProperty(l.material,"map",{get:function(){return this.uniforms.t2D.value}}),n.update(l)),l.material.uniforms.t2D.value=y,l.material.uniforms.backgroundIntensity.value=w.backgroundIntensity,l.material.toneMapped=oe.getTransfer(y.colorSpace)!==Ae,y.matrixAutoUpdate===!0&&y.updateMatrix(),l.material.uniforms.uvTransform.value.copy(y.matrix),(u!==y||f!==y.version||h!==s.toneMapping)&&(l.material.needsUpdate=!0,u=y,f=y.version,h=s.toneMapping),l.layers.enableAll(),b.unshift(l,l.geometry,l.material,0,0,null))}function S(b,w){b.getRGB(du,Df(s)),e.buffers.color.setClear(du.r,du.g,du.b,w,r)}function _(){c!==void 0&&(c.geometry.dispose(),c.material.dispose(),c=void 0),l!==void 0&&(l.geometry.dispose(),l.material.dispose(),l=void 0),d=new WeakMap,g!==null&&(g.dispose(),g=null)}return{getClearColor:function(){return o},setClearColor:function(b,w=1){o.set(b),a=w,S(o,a)},getClearAlpha:function(){return a},setClearAlpha:function(b){a=b,S(o,a)},render:m,addToRenderList:v,dispose:_}}function _S(s,t){let e=s.getParameter(s.MAX_VERTEX_ATTRIBS),n={},i=h(null),r=i,o=!1;function a(C,P,I,L,F){let k=!1,G=f(C,L,I,P);r!==G&&(r=G,c(r.object)),k=d(C,L,I,F),k&&g(C,L,I,F),F!==null&&t.update(F,s.ELEMENT_ARRAY_BUFFER),(k||o)&&(o=!1,_(C,P,I,L),F!==null&&s.bindBuffer(s.ELEMENT_ARRAY_BUFFER,t.get(F).buffer))}function l(){return s.createVertexArray()}function c(C){return s.bindVertexArray(C)}function u(C){return s.deleteVertexArray(C)}function f(C,P,I,L){let F=L.wireframe===!0,k=n[P.id];k===void 0&&(k={},n[P.id]=k);let G=C.isInstancedMesh===!0?C.id:0,X=k[G];X===void 0&&(X={},k[G]=X);let U=X[I.id];U===void 0&&(U={},X[I.id]=U);let V=U[F];return V===void 0&&(V=h(l()),U[F]=V),V}function h(C){let P=[],I=[],L=[];for(let F=0;F<e;F++)P[F]=0,I[F]=0,L[F]=0;return{geometry:null,program:null,wireframe:!1,newAttributes:P,enabledAttributes:I,attributeDivisors:L,object:C,attributes:{},index:null}}function d(C,P,I,L){let F=r.attributes,k=P.attributes,G=0,X=I.getAttributes();for(let U in X)if(X[U].location>=0){let W=F[U],J=k[U];if(J===void 0&&(U==="instanceMatrix"&&C.instanceMatrix&&(J=C.instanceMatrix),U==="instanceColor"&&C.instanceColor&&(J=C.instanceColor)),W===void 0||W.attribute!==J||J&&W.data!==J.data)return!0;G++}return r.attributesNum!==G||r.index!==L}function g(C,P,I,L){let F={},k=P.attributes,G=0,X=I.getAttributes();for(let U in X)if(X[U].location>=0){let W=k[U];W===void 0&&(U==="instanceMatrix"&&C.instanceMatrix&&(W=C.instanceMatrix),U==="instanceColor"&&C.instanceColor&&(W=C.instanceColor));let J={};J.attribute=W,W&&W.data&&(J.data=W.data),F[U]=J,G++}r.attributes=F,r.attributesNum=G,r.index=L}function x(){let C=r.newAttributes;for(let P=0,I=C.length;P<I;P++)C[P]=0}function p(C){m(C,0)}function m(C,P){let I=r.newAttributes,L=r.enabledAttributes,F=r.attributeDivisors;I[C]=1,L[C]===0&&(s.enableVertexAttribArray(C),L[C]=1),F[C]!==P&&(s.vertexAttribDivisor(C,P),F[C]=P)}function v(){let C=r.newAttributes,P=r.enabledAttributes;for(let I=0,L=P.length;I<L;I++)P[I]!==C[I]&&(s.disableVertexAttribArray(I),P[I]=0)}function S(C,P,I,L,F,k,G){G===!0?s.vertexAttribIPointer(C,P,I,F,k):s.vertexAttribPointer(C,P,I,L,F,k)}function _(C,P,I,L){x();let F=L.attributes,k=I.getAttributes(),G=P.defaultAttributeValues;for(let X in k){let U=k[X];if(U.location>=0){let V=F[X];if(V===void 0&&(X==="instanceMatrix"&&C.instanceMatrix&&(V=C.instanceMatrix),X==="instanceColor"&&C.instanceColor&&(V=C.instanceColor)),V!==void 0){let W=V.normalized,J=V.itemSize,at=t.get(V);if(at===void 0)continue;let Z=at.buffer,ut=at.type,dt=at.bytesPerElement,Et=ut===s.INT||ut===s.UNSIGNED_INT||V.gpuType===Ic;if(V.isInterleavedBufferAttribute){let rt=V.data,Rt=rt.isInterleavedBuffer===!0?rt.stride:rt.itemSize,Zt=V.offset;if(rt.isInstancedInterleavedBuffer||rt.isInstancedBufferAttribute){for(let H=0;H<U.locationSize;H++)m(U.location+H,rt.meshPerAttribute);C.isInstancedMesh!==!0&&L._maxInstanceCount===void 0&&(L._maxInstanceCount=rt.meshPerAttribute*rt.count)}else for(let H=0;H<U.locationSize;H++)p(U.location+H);s.bindBuffer(s.ARRAY_BUFFER,Z);for(let H=0;H<U.locationSize;H++)S(U.location+H,J/U.locationSize,ut,W,Rt*dt,(Zt+J/U.locationSize*H)*dt,Et)}else{if(V.isInstancedBufferAttribute){for(let rt=0;rt<U.locationSize;rt++)m(U.location+rt,V.meshPerAttribute);C.isInstancedMesh!==!0&&L._maxInstanceCount===void 0&&(L._maxInstanceCount=V.meshPerAttribute*V.count)}else for(let rt=0;rt<U.locationSize;rt++)p(U.location+rt);s.bindBuffer(s.ARRAY_BUFFER,Z);for(let rt=0;rt<U.locationSize;rt++)S(U.location+rt,J/U.locationSize,ut,W,J*dt,J/U.locationSize*rt*dt,Et)}}else if(G!==void 0){let W=G[X];if(W!==void 0)switch(W.length){case 2:s.vertexAttrib2fv(U.location,W);break;case 3:s.vertexAttrib3fv(U.location,W);break;case 4:s.vertexAttrib4fv(U.location,W);break;default:s.vertexAttrib1fv(U.location,W)}}}}v()}function b(){E();for(let C in n){let P=n[C];for(let I in P){let L=P[I];for(let F in L){let k=L[F];for(let G in k)u(k[G].object),delete k[G];delete L[F]}}delete n[C]}}function w(C){if(n[C.id]===void 0)return;let P=n[C.id];for(let I in P){let L=P[I];for(let F in L){let k=L[F];for(let G in k)u(k[G].object),delete k[G];delete L[F]}}delete n[C.id]}function y(C){for(let P in n){let I=n[P];for(let L in I){let F=I[L];if(F[C.id]===void 0)continue;let k=F[C.id];for(let G in k)u(k[G].object),delete k[G];delete F[C.id]}}}function M(C){for(let P in n){let I=n[P],L=C.isInstancedMesh===!0?C.id:0,F=I[L];if(F!==void 0){for(let k in F){let G=F[k];for(let X in G)u(G[X].object),delete G[X];delete F[k]}delete I[L],Object.keys(I).length===0&&delete n[P]}}}function E(){T(),o=!0,r!==i&&(r=i,c(r.object))}function T(){i.geometry=null,i.program=null,i.wireframe=!1}return{setup:a,reset:E,resetDefaultState:T,dispose:b,releaseStatesOfGeometry:w,releaseStatesOfObject:M,releaseStatesOfProgram:y,initAttributes:x,enableAttribute:p,disableUnusedAttributes:v}}function SS(s,t,e){let n;function i(l){n=l}function r(l,c){s.drawArrays(n,l,c),e.update(c,n,1)}function o(l,c,u){u!==0&&(s.drawArraysInstanced(n,l,c,u),e.update(c,n,u))}function a(l,c,u){if(u===0)return;t.get("WEBGL_multi_draw").multiDrawArraysWEBGL(n,l,0,c,0,u);let h=0;for(let d=0;d<u;d++)h+=c[d];e.update(h,n,1)}this.setMode=i,this.render=r,this.renderInstances=o,this.renderMultiDraw=a}function MS(s,t,e,n){let i;function r(){if(i!==void 0)return i;if(t.has("EXT_texture_filter_anisotropic")===!0){let y=t.get("EXT_texture_filter_anisotropic");i=s.getParameter(y.MAX_TEXTURE_MAX_ANISOTROPY_EXT)}else i=0;return i}function o(y){return!(y!==ii&&n.convert(y)!==s.getParameter(s.IMPLEMENTATION_COLOR_READ_FORMAT))}function a(y){let M=y===Ni&&(t.has("EXT_color_buffer_half_float")||t.has("EXT_color_buffer_float"));return!(y!==Fn&&y!==An&&!M&&n.convert(y)!==s.getParameter(s.IMPLEMENTATION_COLOR_READ_TYPE))}function l(y){if(y==="highp"){if(s.getShaderPrecisionFormat(s.VERTEX_SHADER,s.HIGH_FLOAT).precision>0&&s.getShaderPrecisionFormat(s.FRAGMENT_SHADER,s.HIGH_FLOAT).precision>0)return"highp";y="mediump"}return y==="mediump"&&s.getShaderPrecisionFormat(s.VERTEX_SHADER,s.MEDIUM_FLOAT).precision>0&&s.getShaderPrecisionFormat(s.FRAGMENT_SHADER,s.MEDIUM_FLOAT).precision>0?"mediump":"lowp"}let c=e.precision!==void 0?e.precision:"highp",u=l(c);u!==c&&(Ft("WebGLRenderer:",c,"not supported, using",u,"instead."),c=u);let f=e.reversedDepthBuffer===!0&&t.has("EXT_clip_control"),h=e.logarithmicDepthBuffer===!0&&f===!1;e.reversedDepthBuffer===!0&&f===!1&&Ft("WebGLRenderer: Unable to use reversed depth buffer due to missing EXT_clip_control extension. Fallback to default depth buffer."),e.logarithmicDepthBuffer===!0&&f===!0&&Ft("WebGLRenderer: Logarithmic depth buffer is ignored when reversed depth buffer is enabled.");let d=s.getParameter(s.MAX_TEXTURE_IMAGE_UNITS),g=s.getParameter(s.MAX_VERTEX_TEXTURE_IMAGE_UNITS),x=s.getParameter(s.MAX_TEXTURE_SIZE),p=s.getParameter(s.MAX_CUBE_MAP_TEXTURE_SIZE),m=s.getParameter(s.MAX_VERTEX_ATTRIBS),v=s.getParameter(s.MAX_VERTEX_UNIFORM_VECTORS),S=s.getParameter(s.MAX_VARYING_VECTORS),_=s.getParameter(s.MAX_FRAGMENT_UNIFORM_VECTORS),b=s.getParameter(s.MAX_SAMPLES),w=s.getParameter(s.SAMPLES);return{isWebGL2:!0,getMaxAnisotropy:r,getMaxPrecision:l,textureFormatReadable:o,textureTypeReadable:a,precision:c,logarithmicDepthBuffer:h,reversedDepthBuffer:f,maxTextures:d,maxVertexTextures:g,maxTextureSize:x,maxCubemapSize:p,maxAttributes:m,maxVertexUniforms:v,maxVaryings:S,maxFragmentUniforms:_,maxSamples:b,samples:w}}function bS(s){let t=this,e=null,n=0,i=!1,r=!1,o=new Hn,a=new Yt,l={value:null,needsUpdate:!1};this.uniform=l,this.numPlanes=0,this.numIntersection=0,this.init=function(f,h){let d=f.length!==0||h||n!==0||i;return i=h,n=f.length,d},this.beginShadows=function(){r=!0,u(null)},this.endShadows=function(){r=!1},this.setGlobalState=function(f,h){e=u(f,h,0)},this.setState=function(f,h,d){let g=f.clippingPlanes,x=f.clipIntersection,p=f.clipShadows,m=s.get(f);if(!i||g===null||g.length===0||r&&!p)r?u(null):c();else{let v=r?0:n,S=v*4,_=m.clippingState||null;l.value=_,_=u(g,h,S,d);for(let b=0;b!==S;++b)_[b]=e[b];m.clippingState=_,this.numIntersection=x?this.numPlanes:0,this.numPlanes+=v}};function c(){l.value!==e&&(l.value=e,l.needsUpdate=n>0),t.numPlanes=n,t.numIntersection=0}function u(f,h,d,g){let x=f!==null?f.length:0,p=null;if(x!==0){if(p=l.value,g!==!0||p===null){let m=d+x*4,v=h.matrixWorldInverse;a.getNormalMatrix(v),(p===null||p.length<m)&&(p=new Float32Array(m));for(let S=0,_=d;S!==x;++S,_+=4)o.copy(f[S]).applyMatrix4(v,a),o.normal.toArray(p,_),p[_+3]=o.constant}l.value=p,l.needsUpdate=!0}return t.numPlanes=x,t.numIntersection=0,p}}var ag=256,wS=3,TS=20,Ag=256,Rg=16,ES=3,AS=new D,RS=new Ot,xu=class s{constructor(t){this._renderer=t,this._cubeSize=0,this._sourceTarget=null,this._cubeMapGenerator=new mu(t,"PMREM"),this._blurMaterial=null,this._ggxMaterial=null,this._integrationMaterial=null}fromScene(t,e=0,n=.1,i=100,r={}){let{size:o=256,position:a=AS}=r,l=this._renderer;this._setSize(o);let c=this._allocateTarget(),u=this._getSourceTarget(!0);e>0&&(u.texture.mipmapsAutoUpdate=!1);let f=l.autoClear,h=l.autoClearColor,d=l.autoClearDepth,g=l.autoClearStencil,x=t.background;l.autoClear=!0,l.autoClearColor=!0,l.autoClearDepth=!0,l.autoClearStencil=!0,x===null&&(t.background=l.getClearColor(RS));let p=new yo(n,i,u);return p.position.copy(a),p.update(l,t),l.autoClear=f,l.autoClearColor=h,l.autoClearDepth=d,l.autoClearStencil=g,t.background=x,e>0&&(u.texture.mipmapsAutoUpdate=!0,this._blur(c,e)),this._applyPMREM(c),c}fromEquirectangular(t,e=null){return this._fromTexture(t,e)}fromCubemap(t,e=null){return this._fromTexture(t,e)}compileCubemapShader(){this._cubeMapGenerator.compileCubemapShader()}compileEquirectangularShader(){this._cubeMapGenerator.compileEquirectangularShader()}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._ggxMaterial!==null&&this._ggxMaterial.dispose(),this._integrationMaterial!==null&&this._integrationMaterial.dispose(),this._cubeMapGenerator.dispose()}static lodToRoughness(t,e){return e>0?1-Math.sqrt(1-t/e):0}_setSize(t){this._cubeSize=Math.max(ag,Za(t))}_fromTexture(t,e){t.mapping===Ss||t.mapping===Hs?this._setSize(t.image.length===0?ag:t.image[0].width||t.image[0].image.width):this._setSize(t.image.width/4);let n=e||this._allocateTarget();return this._cubeMapGenerator.fromTexture(t,this._getSourceTarget()),this._applyPMREM(n),n}_allocateTarget(){let t=this._cubeSize,e=gu(t,!1,!1),n=Math.log2(t)-wS;for(let i=0;i<=n;i++)e.texture.mipmaps.push({width:t>>i,height:t>>i});return e.texture.name="PMREM",e.texture.isPMREMTexture=!0,e}_getSourceTarget(t=!1){let e=this._cubeSize,n=this._sourceTarget;return(n===null||n.width!==e||t&&n.depthBuffer===!1)&&(n!==null&&n.dispose(),this._sourceTarget=gu(e,!0,t)),this._sourceTarget}_applyPMREM(t){this._ggxMaterial===null&&(this._ggxMaterial=CS(),this._integrationMaterial=PS());let e=this._cubeSize,n=t.texture.mipmaps.length-1,i=this._ggxMaterial.uniforms;i.envMap.value=this._sourceTarget.texture;let r=this._integrationMaterial.uniforms;r.envMap.value=this._sourceTarget.texture,r.sourceLod.value=Math.log2(e/Rg);for(let o=0;o<=n;o++){let a=s.lodToRoughness(o,n);if(o>n-ES)r.roughness.value=a,this._cubeMapGenerator.render(t,o,this._integrationMaterial);else{let l=a>0?Math.log2(e)+.5*Math.log2(6/(Ag*Math.pow(a,4)))+.5:0;i.roughness.value=a,i.lodBias.value=l,this._cubeMapGenerator.render(t,o,this._ggxMaterial)}}}_blur(t,e){this._blurMaterial===null&&(this._blurMaterial=IS());let n=this._blurMaterial,i=n.uniforms,r=this._sourceTarget;i.sigma.value=Math.min(e,Math.PI)/Math.SQRT2,i.envMap.value=r.texture,this._cubeMapGenerator.render(t,0,n),i.envMap.value=t.texture,this._cubeMapGenerator.render(r,0,n)}};function CS(){return Ao("PMREMGGXConvolution",{envMap:{value:null},roughness:{value:0},lodBias:{value:0}},`

		#define GGX_SAMPLES ${Ag}u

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
	`)}function PS(){return Ao("PMREMGGXIntegration",{envMap:{value:null},roughness:{value:0},sourceLod:{value:0},sourceSize:{value:Rg}},`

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
	`)}function IS(){return Ao("PMREMSphericalGaussianBlur",{envMap:{value:null},sigma:{value:0}},`

		#define SAMPLES ${TS}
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
	`)}function LS(s){let t=new WeakMap,e=new WeakMap,n=null;function i(h,d=!1){return h==null?null:d?o(h):r(h)}function r(h){if(h&&h.isTexture){let d=h.mapping;if(d===za||d===ka)if(t.has(h)){let g=t.get(h).texture;return a(g,h.mapping)}else{let g=h.image;if(g&&g.height>0){let x=new ja(g.height);return x.fromEquirectangularTexture(s,h),t.set(h,x),h.addEventListener("dispose",c),a(x.texture,h.mapping)}else return null}}return h}function o(h){if(h&&h.isTexture&&h.isPMREMTexture!==!0){let d=h.mapping,g=d===za||d===ka,x=d===Ss||d===Hs;if(g||x){let p=e.get(h),m=p!==void 0?p.texture.pmremVersion:0;if(h.isRenderTargetTexture&&h.pmremVersion!==m)return n===null&&(n=new xu(s)),p=g?n.fromEquirectangular(h,p):n.fromCubemap(h,p),p.texture.pmremVersion=h.pmremVersion,e.set(h,p),p.texture;if(p!==void 0)return p.texture;{let v=h.image;return g&&v&&v.height>0||x&&v&&l(v)?(n===null&&(n=new xu(s)),p=g?n.fromEquirectangular(h):n.fromCubemap(h),p.texture.pmremVersion=h.pmremVersion,e.set(h,p),h.addEventListener("dispose",u),p.texture):null}}}return h}function a(h,d){return d===za?h.mapping=Ss:d===ka&&(h.mapping=Hs),h}function l(h){let d=0,g=6;for(let x=0;x<g;x++)h[x]!==void 0&&d++;return d===g}function c(h){let d=h.target;d.removeEventListener("dispose",c);let g=t.get(d);g!==void 0&&(t.delete(d),g.dispose())}function u(h){let d=h.target;d.removeEventListener("dispose",u);let g=e.get(d);g!==void 0&&(e.delete(d),g.dispose())}function f(){t=new WeakMap,e=new WeakMap,n!==null&&(n.dispose(),n=null)}return{get:i,dispose:f}}function NS(s){let t={};function e(n){if(t[n]!==void 0)return t[n];let i=s.getExtension(n);return t[n]=i,i}return{has:function(n){return e(n)!==null},init:function(){e("EXT_color_buffer_float"),e("WEBGL_clip_cull_distance"),e("OES_texture_float_linear"),e("EXT_color_buffer_half_float"),e("WEBGL_multisampled_render_to_texture"),e("WEBGL_render_shared_exponent")},get:function(n){let i=e(n);return i===null&&Si("WebGLRenderer: "+n+" extension not supported."),i}}}function DS(s,t,e,n){let i={},r=new WeakMap,o=new FinalizationRegistry(g=>delete i[g]);function a(g){l(g.target)}function l(g){g.index!==null&&t.remove(g.index);for(let p in g.attributes)t.remove(g.attributes[p]);g.removeEventListener("dispose",a),delete i[g.id],o.unregister(g);let x=r.get(g);x&&(t.remove(x),r.delete(g)),n.releaseStatesOfGeometry(g),g.isInstancedBufferGeometry===!0&&delete g._maxInstanceCount,e.memory.geometries--}function c(g,x){return i[x.id]!==void 0||(x.addEventListener("dispose",a),i[x.id]=new WeakRef(x),o.register(x,x.id,x),e.memory.geometries++),x}function u(g){let x=g.attributes;for(let p in x)t.update(x[p],s.ARRAY_BUFFER)}function f(g){let x=g.index,p=g.attributes.position,m=0;if(p===void 0)return;let v=x!==null?x.count:p.count-1,S=p.count>=65535?lo:ao,_=new S(Math.ceil(v/3)*6,1),b=_.array;if(x!==null){let y=x.array;m=x.version;for(let M=0,E=0;M<v;M+=3){let T=y[M+0],C=y[M+1],P=y[M+2];b[E++]=T,b[E++]=C,b[E++]=C,b[E++]=P,b[E++]=P,b[E++]=T}}else{m=p.version;for(let y=0,M=0;y<v;y+=3){let E=y+0,T=y+1,C=y+2;b[M++]=E,b[M++]=T,b[M++]=T,b[M++]=C,b[M++]=C,b[M++]=E}}_.version=m;let w=r.get(g);w&&t.remove(w),r.set(g,_)}function h(g){let x=r.get(g);if(x){let p=g.index;p!==null&&x.version<p.version&&f(g)}else f(g);return r.get(g)}function d(){for(let g in i){let x=i[g].deref();x!==void 0&&l(x)}}return{get:c,update:u,getWireframeAttribute:h,dispose:d}}function US(s,t,e){let n;function i(f){n=f}let r,o;function a(f){r=f.type,o=f.bytesPerElement}function l(f,h){s.drawElements(n,h,r,f*o),e.update(h,n,1)}function c(f,h,d){d!==0&&(s.drawElementsInstanced(n,h,r,f*o,d),e.update(h,n,d))}function u(f,h,d){if(d===0)return;t.get("WEBGL_multi_draw").multiDrawElementsWEBGL(n,h,0,r,f,0,d);let x=0;for(let p=0;p<d;p++)x+=h[p];e.update(x,n,1)}this.setMode=i,this.setIndex=a,this.render=l,this.renderInstances=c,this.renderMultiDraw=u}function FS(s){let t={geometries:0,textures:0},e={frame:0,calls:0,triangles:0,points:0,lines:0};function n(r,o,a){switch(e.calls++,o){case s.TRIANGLES:e.triangles+=a*(r/3);break;case s.LINES:e.lines+=a*(r/2);break;case s.LINE_STRIP:e.lines+=a*(r-1);break;case s.LINE_LOOP:e.lines+=a*r;break;case s.POINTS:e.points+=a*r;break;default:Gt("WebGLInfo: Unknown draw mode:",o);break}}function i(){e.calls=0,e.triangles=0,e.points=0,e.lines=0}return{memory:t,render:e,programs:null,autoReset:!0,reset:i,update:n}}function BS(s,t,e){let n=new WeakMap,i=new ce;function r(o,a,l){let c=o.morphTargetInfluences,u=a.morphAttributes.position||a.morphAttributes.normal||a.morphAttributes.color,f=u!==void 0?u.length:0,h=n.get(a);if(h===void 0||h.count!==f){let E=function(){y.dispose(),n.delete(a),a.removeEventListener("dispose",E)};h!==void 0&&h.texture.dispose();let d=a.morphAttributes.position!==void 0,g=a.morphAttributes.normal!==void 0,x=a.morphAttributes.color!==void 0,p=a.morphAttributes.position||[],m=a.morphAttributes.normal||[],v=a.morphAttributes.color||[],S=0;d===!0&&(S=1),g===!0&&(S=2),x===!0&&(S=3);let _=a.attributes.position.count*S,b=1;_>t.maxTextureSize&&(b=Math.ceil(_/t.maxTextureSize),_=t.maxTextureSize);let w=new Float32Array(_*b*4*f),y=new ma(w,_,b,f);y.type=An,y.needsUpdate=!0;let M=S*4;for(let T=0;T<f;T++){let C=p[T],P=m[T],I=v[T],L=_*b*4*T;for(let F=0;F<C.count;F++){let k=F*M;d===!0&&(i.fromBufferAttribute(C,F),w[L+k+0]=i.x,w[L+k+1]=i.y,w[L+k+2]=i.z,w[L+k+3]=0),g===!0&&(i.fromBufferAttribute(P,F),w[L+k+4]=i.x,w[L+k+5]=i.y,w[L+k+6]=i.z,w[L+k+7]=0),x===!0&&(i.fromBufferAttribute(I,F),w[L+k+8]=i.x,w[L+k+9]=i.y,w[L+k+10]=i.z,w[L+k+11]=I.itemSize===4?i.w:1)}}h={count:f,texture:y,size:new Dt(_,b)},n.set(a,h),a.addEventListener("dispose",E)}if(o.isInstancedMesh===!0&&o.morphTexture!==null)l.getUniforms().setValue(s,"morphTexture",o.morphTexture,e);else{let d=0;for(let x=0;x<c.length;x++)d+=c[x];let g=a.morphTargetsRelative?1:1-d;l.getUniforms().setValue(s,"morphTargetBaseInfluence",g),l.getUniforms().setValue(s,"morphTargetInfluences",c)}l.getUniforms().setValue(s,"morphTargetsTexture",h.texture,e),l.getUniforms().setValue(s,"morphTargetsTextureSize",h.size)}return{update:r}}function OS(s,t,e,n,i){let r=new WeakMap;function o(c){let u=i.render.frame,f=c.geometry,h=t.get(c,f);if(r.get(h)!==u&&(t.update(h),r.set(h,u)),c.isInstancedMesh&&(c.hasEventListener("dispose",l)===!1&&c.addEventListener("dispose",l),r.get(c)!==u&&(e.update(c.instanceMatrix,s.ARRAY_BUFFER),c.instanceColor!==null&&e.update(c.instanceColor,s.ARRAY_BUFFER),r.set(c,u))),c.isSkinnedMesh){let d=c.skeleton;r.get(d)!==u&&(d.update(),r.set(d,u))}return h}function a(){r=new WeakMap}function l(c){let u=c.target;u.removeEventListener("dispose",l),n.releaseStatesOfObject(u),e.remove(u.instanceMatrix),u.instanceColor!==null&&e.remove(u.instanceColor)}return{update:o,dispose:a}}var zS={[hf]:"LINEAR_TONE_MAPPING",[ff]:"REINHARD_TONE_MAPPING",[df]:"CINEON_TONE_MAPPING",[pf]:"ACES_FILMIC_TONE_MAPPING",[gf]:"AGX_TONE_MAPPING",[xf]:"NEUTRAL_TONE_MAPPING",[mf]:"CUSTOM_TONE_MAPPING"};function kS(s,t,e,n,i,r){let o=new Wn(t,e,{type:s,depthBuffer:i,stencilBuffer:r,samples:n?4:0,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,resolveDepthBuffer:!1,resolveStencilBuffer:!1}),a=null,l=null,c=null,u=new Pe;u.setAttribute("position",new jt([-1,3,0,-1,-1,0,3,-1,0],3)),u.setAttribute("uv",new jt([0,2,0,0,2,0],2));let f=new xc({uniforms:{tDiffuse:{value:null}},vertexShader:`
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
			}`,depthTest:!1,depthWrite:!1}),h=new de(u,f),d=new gr(-1,1,1,-1,0,1),g=null,x=null,p=!1,m,v=null,S=[],_=!1,b=performance.now();this.setSize=function(w,y){o.setSize(w,y),a!==null&&a.setSize(w,y),l!==null&&l.setSize(w,y);for(let M=0;M<S.length;M++){let E=S[M];E.setSize&&E.setSize(w,y)}},this.setEffects=function(w){S=w,_=S.length>0&&S[0].isRenderPass===!0;let y=o.width,M=o.height;S.length>0&&a===null&&(a=new Wn(y,M,{type:Ni,depthBuffer:!1,stencilBuffer:!1}),l=new Wn(y,M,{type:Ni,depthBuffer:!1,stencilBuffer:!1}));let E=i===!0&&S.some(T=>T.needsDepthTexture===!0);E!==(o.depthTexture!==null)&&(E===!0&&c===null&&(c=new ds(y,M),r===!0&&(c.format=Ki,c.type=Sr)),o.dispose(),o.depthTexture=E?c:null,o.resolveDepthBuffer=E,o.storeMultisampledDepthBuffer=E);for(let T=0;T<S.length;T++){let C=S[T];C.setSize&&C.setSize(y,M),E&&C.needsDepthTexture===!0&&C.setDepthTexture&&C.setDepthTexture(c)}},this.begin=function(w,y){if(p||w.toneMapping===Yi&&S.length===0)return!1;if(v=y,y!==null){let M=y.width,E=y.height;(o.width!==M||o.height!==E)&&this.setSize(M,E)}return _===!1&&w.setRenderTarget(o),m=w.toneMapping,w.toneMapping=Yi,!0},this.hasRenderPass=function(){return _},this.end=function(w){w.toneMapping=m,p=!0;let y=performance.now(),M=(y-b)/1e3;b=y;let E=o,T=a;for(let C=0;C<S.length;C++){let P=S[C];P.enabled!==!1&&(P.render(w,T,E,M),P.needsSwap!==!1&&(E=T,T=T===a?l:a))}if(g!==w.outputColorSpace||x!==w.toneMapping){g=w.outputColorSpace,x=w.toneMapping,f.defines={},oe.getTransfer(g)===Ae&&(f.defines.SRGB_TRANSFER="");let C=zS[x];C&&(f.defines[C]=""),f.needsUpdate=!0}f.uniforms.tDiffuse.value=E.texture,w.setRenderTarget(v),w.render(h,d),v=null,p=!1},this.isCompositing=function(){return p},this.dispose=function(){o.dispose(),a!==null&&a.dispose(),l!==null&&l.dispose(),c!==null&&c.dispose(),u.dispose(),f.dispose()}}var Cg=new $e,Pg=new ds(1,1),Ig=new Ta(1),Lg=new ma,Ng=new hc,Dg=new ba,lg=[],cg=[],ug=new Float32Array(16),hg=new Float32Array(9),fg=new Float32Array(4);function Ro(s,t,e){let n=s[0];if(n<=0||n>0)return s;let i=t*e,r=lg[i];if(r===void 0&&(r=new Float32Array(i),lg[i]=r),t!==0){n.toArray(r,0);for(let o=1,a=0;o!==t;++o)a+=e,s[o].toArray(r,a)}return r}function Sn(s,t){if(s.length!==t.length)return!1;for(let e=0,n=s.length;e<n;e++)if(s[e]!==t[e])return!1;return!0}function Mn(s,t){for(let e=0,n=t.length;e<n;e++)s[e]=t[e]}function _u(s,t){let e=cg[t];e===void 0&&(e=new Int32Array(t),cg[t]=e);for(let n=0;n!==t;++n)e[n]=s.allocateTextureUnit();return e}function VS(s,t){let e=this.cache;e[0]!==t&&(s.uniform1f(this.addr,t),e[0]=t)}function HS(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(s.uniform2f(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(Sn(e,t))return;s.uniform2fv(this.addr,t),Mn(e,t)}}function GS(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(s.uniform3f(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else if(t.r!==void 0)(e[0]!==t.r||e[1]!==t.g||e[2]!==t.b)&&(s.uniform3f(this.addr,t.r,t.g,t.b),e[0]=t.r,e[1]=t.g,e[2]=t.b);else{if(Sn(e,t))return;s.uniform3fv(this.addr,t),Mn(e,t)}}function WS(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(s.uniform4f(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(Sn(e,t))return;s.uniform4fv(this.addr,t),Mn(e,t)}}function XS(s,t){let e=this.cache,n=t.elements;if(n===void 0){if(Sn(e,t))return;s.uniformMatrix2fv(this.addr,!1,t),Mn(e,t)}else{if(Sn(e,n))return;fg.set(n),s.uniformMatrix2fv(this.addr,!1,fg),Mn(e,n)}}function qS(s,t){let e=this.cache,n=t.elements;if(n===void 0){if(Sn(e,t))return;s.uniformMatrix3fv(this.addr,!1,t),Mn(e,t)}else{if(Sn(e,n))return;hg.set(n),s.uniformMatrix3fv(this.addr,!1,hg),Mn(e,n)}}function YS(s,t){let e=this.cache,n=t.elements;if(n===void 0){if(Sn(e,t))return;s.uniformMatrix4fv(this.addr,!1,t),Mn(e,t)}else{if(Sn(e,n))return;ug.set(n),s.uniformMatrix4fv(this.addr,!1,ug),Mn(e,n)}}function KS(s,t){let e=this.cache;t=Number(t),e[0]!==t&&(s.uniform1i(this.addr,t),e[0]=t)}function ZS(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(s.uniform2i(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(Sn(e,t))return;s.uniform2iv(this.addr,t),Mn(e,t)}}function JS(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(s.uniform3i(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else{if(Sn(e,t))return;s.uniform3iv(this.addr,t),Mn(e,t)}}function $S(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(s.uniform4i(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(Sn(e,t))return;s.uniform4iv(this.addr,t),Mn(e,t)}}function jS(s,t){let e=this.cache;e[0]!==t&&(s.uniform1ui(this.addr,t),e[0]=t)}function QS(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(s.uniform2ui(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(Sn(e,t))return;s.uniform2uiv(this.addr,t),Mn(e,t)}}function tM(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(s.uniform3ui(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else{if(Sn(e,t))return;s.uniform3uiv(this.addr,t),Mn(e,t)}}function eM(s,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(s.uniform4ui(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(Sn(e,t))return;s.uniform4uiv(this.addr,t),Mn(e,t)}}function Su(s){return s.version===0&&(s.compareFunction=Rf,s.needsUpdate=!0),s}function nM(s,t,e){let n=this.cache,i=e.allocateTextureUnit();n[0]!==i&&(s.uniform1i(this.addr,i),n[0]=i);let r;this.type===s.SAMPLER_2D_SHADOW?r=Su(Pg):r=Cg,e.setTexture2D(t||r,i)}function iM(s,t,e){let n=this.cache,i=e.allocateTextureUnit();n[0]!==i&&(s.uniform1i(this.addr,i),n[0]=i),e.setTexture3D(t||Ng,i)}function sM(s,t,e){let n=this.cache,i=e.allocateTextureUnit();n[0]!==i&&(s.uniform1i(this.addr,i),n[0]=i);let r;this.type===s.SAMPLER_CUBE_SHADOW?r=Su(Ig):r=Dg,e.setTextureCube(t||r,i)}function rM(s,t,e){let n=this.cache,i=e.allocateTextureUnit();n[0]!==i&&(s.uniform1i(this.addr,i),n[0]=i),e.setTexture2DArray(t||Lg,i)}function oM(s){switch(s){case 5126:return VS;case 35664:return HS;case 35665:return GS;case 35666:return WS;case 35674:return XS;case 35675:return qS;case 35676:return YS;case 5124:case 35670:return KS;case 35667:case 35671:return ZS;case 35668:case 35672:return JS;case 35669:case 35673:return $S;case 5125:return jS;case 36294:return QS;case 36295:return tM;case 36296:return eM;case 35678:case 36198:case 36298:case 36306:case 35682:return nM;case 35679:case 36299:case 36307:return iM;case 35680:case 36300:case 36308:case 36293:return sM;case 36289:case 36303:case 36311:case 36292:return rM}}function aM(s,t){s.uniform1fv(this.addr,t)}function lM(s,t){let e=Ro(t,this.size,2);s.uniform2fv(this.addr,e)}function cM(s,t){let e=Ro(t,this.size,3);s.uniform3fv(this.addr,e)}function uM(s,t){let e=Ro(t,this.size,4);s.uniform4fv(this.addr,e)}function hM(s,t){let e=Ro(t,this.size,4);s.uniformMatrix2fv(this.addr,!1,e)}function fM(s,t){let e=Ro(t,this.size,9);s.uniformMatrix3fv(this.addr,!1,e)}function dM(s,t){let e=Ro(t,this.size,16);s.uniformMatrix4fv(this.addr,!1,e)}function pM(s,t){s.uniform1iv(this.addr,t)}function mM(s,t){s.uniform2iv(this.addr,t)}function gM(s,t){s.uniform3iv(this.addr,t)}function xM(s,t){s.uniform4iv(this.addr,t)}function yM(s,t){s.uniform1uiv(this.addr,t)}function vM(s,t){s.uniform2uiv(this.addr,t)}function _M(s,t){s.uniform3uiv(this.addr,t)}function SM(s,t){s.uniform4uiv(this.addr,t)}function MM(s,t,e){let n=this.cache,i=t.length,r=_u(e,i);Sn(n,r)||(s.uniform1iv(this.addr,r),Mn(n,r));let o;this.type===s.SAMPLER_2D_SHADOW?o=Su(Pg):o=Cg;for(let a=0;a!==i;++a)e.setTexture2D(t[a]||o,r[a])}function bM(s,t,e){let n=this.cache,i=t.length,r=_u(e,i);Sn(n,r)||(s.uniform1iv(this.addr,r),Mn(n,r));for(let o=0;o!==i;++o)e.setTexture3D(t[o]||Ng,r[o])}function wM(s,t,e){let n=this.cache,i=t.length,r=_u(e,i);Sn(n,r)||(s.uniform1iv(this.addr,r),Mn(n,r));let o;this.type===s.SAMPLER_CUBE_SHADOW?o=Su(Ig):o=Dg;for(let a=0;a!==i;++a)e.setTextureCube(t[a]||o,r[a])}function TM(s,t,e){let n=this.cache,i=t.length,r=_u(e,i);Sn(n,r)||(s.uniform1iv(this.addr,r),Mn(n,r));for(let o=0;o!==i;++o)e.setTexture2DArray(t[o]||Lg,r[o])}function EM(s){switch(s){case 5126:return aM;case 35664:return lM;case 35665:return cM;case 35666:return uM;case 35674:return hM;case 35675:return fM;case 35676:return dM;case 5124:case 35670:return pM;case 35667:case 35671:return mM;case 35668:case 35672:return gM;case 35669:case 35673:return xM;case 5125:return yM;case 36294:return vM;case 36295:return _M;case 36296:return SM;case 35678:case 36198:case 36298:case 36306:case 35682:return MM;case 35679:case 36299:case 36307:return bM;case 35680:case 36300:case 36308:case 36293:return wM;case 36289:case 36303:case 36311:case 36292:return TM}}var Vf=class{constructor(t,e,n){this.id=t,this.addr=n,this.cache=[],this.type=e.type,this.setValue=oM(e.type)}},Hf=class{constructor(t,e,n){this.id=t,this.addr=n,this.cache=[],this.type=e.type,this.size=e.size,this.setValue=EM(e.type)}},Gf=class{constructor(t){this.id=t,this.seq=[],this.map={}}setValue(t,e,n){let i=this.seq;for(let r=0,o=i.length;r!==o;++r){let a=i[r];a.setValue(t,e[a.id],n)}}},Of=/(\w+)(\])?(\[|\.)?/g;function dg(s,t){s.seq.push(t),s.map[t.id]=t}function AM(s,t,e){let n=s.name,i=n.length;for(Of.lastIndex=0;;){let r=Of.exec(n),o=Of.lastIndex,a=r[1],l=r[2]==="]",c=r[3];if(l&&(a=a|0),c===void 0||c==="["&&o+2===i){dg(e,c===void 0?new Vf(a,s,t):new Hf(a,s,t));break}else{let f=e.map[a];f===void 0&&(f=new Gf(a),dg(e,f)),e=f}}}var Eo=class{constructor(t,e){this.seq=[],this.map={};let n=t.getProgramParameter(e,t.ACTIVE_UNIFORMS);for(let o=0;o<n;++o){let a=t.getActiveUniform(e,o),l=t.getUniformLocation(e,a.name);AM(a,l,this)}let i=[],r=[];for(let o of this.seq)o.type===t.SAMPLER_2D_SHADOW||o.type===t.SAMPLER_CUBE_SHADOW||o.type===t.SAMPLER_2D_ARRAY_SHADOW?i.push(o):r.push(o);i.length>0&&(this.seq=i.concat(r))}setValue(t,e,n,i){let r=this.map[e];r!==void 0&&r.setValue(t,n,i)}setOptional(t,e,n){let i=e[n];i!==void 0&&this.setValue(t,n,i)}static upload(t,e,n,i){for(let r=0,o=e.length;r!==o;++r){let a=e[r],l=n[a.id];l.needsUpdate!==!1&&a.setValue(t,l.value,i)}}static seqWithValue(t,e){let n=[];for(let i=0,r=t.length;i!==r;++i){let o=t[i];o.id in e&&n.push(o)}return n}};function pg(s,t,e){let n=s.createShader(t);return s.shaderSource(n,e),s.compileShader(n),n}var RM=37297,CM=0;function PM(s,t){let e=s.split(`
`),n=[],i=Math.max(t-6,0),r=Math.min(t+6,e.length);for(let o=i;o<r;o++){let a=o+1;n.push(`${a===t?">":" "} ${a}: ${e[o]}`)}return n.join(`
`)}var mg=new Yt;function IM(s){oe._getMatrix(mg,oe.workingColorSpace,s);let t=`mat3( ${mg.elements.map(e=>e.toFixed(4))} )`;switch(oe.getTransfer(s)){case da:return[t,"LinearTransferOETF"];case Ae:return[t,"sRGBTransferOETF"];default:return Ft("WebGLProgram: Unsupported color space: ",s),[t,"LinearTransferOETF"]}}function gg(s,t,e){let n=s.getShaderParameter(t,s.COMPILE_STATUS),r=(s.getShaderInfoLog(t)||"").trim();if(n&&r==="")return"";let o=/ERROR: 0:(\d+)/.exec(r);if(o){let a=parseInt(o[1]);return e.toUpperCase()+`

`+r+`

`+PM(s.getShaderSource(t),a)}else return r}function LM(s,t){let e=IM(t);return[`vec4 ${s}( vec4 value ) {`,`	return ${e[1]}( vec4( ${e[0]} * value.rgb, value.a ) );`,"}"].join(`
`)}var NM={[hf]:"Linear",[ff]:"Reinhard",[df]:"Cineon",[pf]:"ACESFilmic",[gf]:"AgX",[xf]:"Neutral",[mf]:"Custom"};function DM(s,t){let e=NM[t];return e===void 0?(Ft("WebGLProgram: Unsupported toneMapping:",t),"vec3 "+s+"( vec3 color ) { return LinearToneMapping( color ); }"):"vec3 "+s+"( vec3 color ) { return "+e+"ToneMapping( color ); }"}var pu=new D;function UM(){oe.getLuminanceCoefficients(pu);let s=pu.x.toFixed(4),t=pu.y.toFixed(4),e=pu.z.toFixed(4);return["float luminance( const in vec3 rgb ) {",`	const vec3 weights = vec3( ${s}, ${t}, ${e} );`,"	return dot( weights, rgb );","}"].join(`
`)}function FM(s){return[s.extensionClipCullDistance?"#extension GL_ANGLE_clip_cull_distance : require":"",s.extensionMultiDraw?"#extension GL_ANGLE_multi_draw : require":""].filter($a).join(`
`)}function BM(s){let t=[];for(let e in s){let n=s[e];n!==!1&&t.push("#define "+e+" "+n)}return t.join(`
`)}function OM(s,t){let e={},n=s.getProgramParameter(t,s.ACTIVE_ATTRIBUTES);for(let i=0;i<n;i++){let r=s.getActiveAttrib(t,i),o=r.name,a=1;r.type===s.FLOAT_MAT2&&(a=2),r.type===s.FLOAT_MAT3&&(a=3),r.type===s.FLOAT_MAT4&&(a=4),e[o]={type:r.type,location:s.getAttribLocation(t,o),locationSize:a}}return e}function $a(s){return s!==""}function xg(s,t){let e=t.numSpotLightShadows+t.numSpotLightMaps-t.numSpotLightShadowsWithMaps;return s.replace(/NUM_SUN_LIGHTS/g,t.numSunLights).replace(/NUM_DIR_LIGHTS/g,t.numDirLights).replace(/NUM_SPOT_LIGHTS/g,t.numSpotLights).replace(/NUM_SPOT_LIGHT_MAPS/g,t.numSpotLightMaps).replace(/NUM_SPOT_LIGHT_COORDS/g,e).replace(/NUM_RECT_AREA_LIGHTS/g,t.numRectAreaLights).replace(/NUM_POINT_LIGHTS/g,t.numPointLights).replace(/NUM_HEMI_LIGHTS/g,t.numHemiLights).replace(/NUM_SUN_LIGHT_SHADOWS/g,t.numSunLightShadows).replace(/NUM_DIR_LIGHT_SHADOWS/g,t.numDirLightShadows).replace(/NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS/g,t.numSpotLightShadowsWithMaps).replace(/NUM_SPOT_LIGHT_SHADOWS/g,t.numSpotLightShadows).replace(/NUM_POINT_LIGHT_SHADOWS/g,t.numPointLightShadows).replace(/NUM_LIGHT_PROBE_GRIDS/g,t.numLightProbeGrids)}function yg(s,t){return s.replace(/NUM_CLIPPING_PLANES/g,t.numClippingPlanes).replace(/UNION_CLIPPING_PLANES/g,t.numClippingPlanes-t.numClipIntersection)}var zM=/^[ \t]*#include +<([\w\d./]+)>/gm;function Wf(s){return s.replace(zM,kM)}function kM(s,t){let e=se[t];if(e===void 0)throw new Error("THREE.WebGLProgram: Can not resolve #include <"+t+">");return Wf(e)}var VM=/#pragma unroll_loop_start\s+for\s*\(\s*int\s+i\s*=\s*(\d+)\s*;\s*i\s*<\s*(\d+)\s*;\s*i\s*\+\+\s*\)\s*{([\s\S]+?)}\s+#pragma unroll_loop_end/g;function vg(s){return s.replace(VM,HM)}function HM(s,t,e,n){let i="";for(let r=parseInt(t);r<parseInt(e);r++)i+=n.replace(/\[\s*i\s*\]/g,"[ "+r+" ]").replace(/UNROLLED_LOOP_INDEX/g,r);return i}function _g(s){let t=`precision ${s.precision} float;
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
	`;return s.precision==="highp"?t+=`
#define HIGH_PRECISION`:s.precision==="mediump"?t+=`
#define MEDIUM_PRECISION`:s.precision==="lowp"&&(t+=`
#define LOW_PRECISION`),t}var GM={[Ba]:"SHADOWMAP_TYPE_PCF",[vo]:"SHADOWMAP_TYPE_VSM"};function WM(s){return GM[s.shadowMapType]||"SHADOWMAP_TYPE_BASIC"}var XM={[Hs]:"ENVMAP_MODE_REFRACTION"};function qM(s){return s.envMap===!1?"ENVMAP_MODE_REFLECTION":XM[s.envMapMode]||"ENVMAP_MODE_REFLECTION"}var YM={[uf]:"ENVMAP_BLENDING_MULTIPLY",[Om]:"ENVMAP_BLENDING_MIX",[zm]:"ENVMAP_BLENDING_ADD"};function KM(s){return s.envMap===!1?"ENVMAP_BLENDING_NONE":YM[s.combine]||"ENVMAP_BLENDING_NONE"}function ZM(s,t,e,n){let i=s.getContext(),r=e.defines,o=e.vertexShader,a=e.fragmentShader,l=WM(e),c=e.envMapPMREM===!0?"ENVMAP_TYPE_PMREM":"ENVMAP_TYPE_CUBE",u=qM(e),f=KM(e),h=FM(e),d=BM(r),g=i.createProgram(),x,p,m=e.glslVersion?"#version "+e.glslVersion+`
`:"";e.isRawShaderMaterial?(x=["#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,d].filter($a).join(`
`),x.length>0&&(x+=`
`),p=["#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,d].filter($a).join(`
`),p.length>0&&(p+=`
`)):(x=[_g(e),"#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,d,e.extensionClipCullDistance?"#define USE_CLIP_DISTANCE":"",e.batching?"#define USE_BATCHING":"",e.batchingColor?"#define USE_BATCHING_COLOR":"",e.instancing?"#define USE_INSTANCING":"",e.instancingColor?"#define USE_INSTANCING_COLOR":"",e.instancingMorph?"#define USE_INSTANCING_MORPH":"",e.useFog&&e.fog?"#define USE_FOG":"",e.useFog&&e.fogExp2?"#define FOG_EXP2":"",e.map?"#define USE_MAP":"",e.envMap?"#define USE_ENVMAP":"",e.envMap?"#define "+u:"",e.lightMap?"#define USE_LIGHTMAP":"",e.aoMap?"#define USE_AOMAP":"",e.bumpMap?"#define USE_BUMPMAP":"",e.normalMap?"#define USE_NORMALMAP":"",e.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",e.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",e.displacementMap?"#define USE_DISPLACEMENTMAP":"",e.emissiveMap?"#define USE_EMISSIVEMAP":"",e.anisotropy?"#define USE_ANISOTROPY":"",e.anisotropyMap?"#define USE_ANISOTROPYMAP":"",e.clearcoatMap?"#define USE_CLEARCOATMAP":"",e.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",e.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",e.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",e.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",e.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",e.specularMap?"#define USE_SPECULARMAP":"",e.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",e.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",e.roughnessMap?"#define USE_ROUGHNESSMAP":"",e.metalnessMap?"#define USE_METALNESSMAP":"",e.alphaMap?"#define USE_ALPHAMAP":"",e.alphaHash?"#define USE_ALPHAHASH":"",e.transmission?"#define USE_TRANSMISSION":"",e.transmissionMap?"#define USE_TRANSMISSIONMAP":"",e.thicknessMap?"#define USE_THICKNESSMAP":"",e.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",e.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",e.mapUv?"#define MAP_UV "+e.mapUv:"",e.alphaMapUv?"#define ALPHAMAP_UV "+e.alphaMapUv:"",e.lightMapUv?"#define LIGHTMAP_UV "+e.lightMapUv:"",e.aoMapUv?"#define AOMAP_UV "+e.aoMapUv:"",e.emissiveMapUv?"#define EMISSIVEMAP_UV "+e.emissiveMapUv:"",e.bumpMapUv?"#define BUMPMAP_UV "+e.bumpMapUv:"",e.normalMapUv?"#define NORMALMAP_UV "+e.normalMapUv:"",e.displacementMapUv?"#define DISPLACEMENTMAP_UV "+e.displacementMapUv:"",e.metalnessMapUv?"#define METALNESSMAP_UV "+e.metalnessMapUv:"",e.roughnessMapUv?"#define ROUGHNESSMAP_UV "+e.roughnessMapUv:"",e.anisotropyMapUv?"#define ANISOTROPYMAP_UV "+e.anisotropyMapUv:"",e.clearcoatMapUv?"#define CLEARCOATMAP_UV "+e.clearcoatMapUv:"",e.clearcoatNormalMapUv?"#define CLEARCOAT_NORMALMAP_UV "+e.clearcoatNormalMapUv:"",e.clearcoatRoughnessMapUv?"#define CLEARCOAT_ROUGHNESSMAP_UV "+e.clearcoatRoughnessMapUv:"",e.diffuseRoughnessMapUv?"#define DIFFUSE_ROUGHNESSMAP_UV "+e.diffuseRoughnessMapUv:"",e.iridescenceMapUv?"#define IRIDESCENCEMAP_UV "+e.iridescenceMapUv:"",e.iridescenceThicknessMapUv?"#define IRIDESCENCE_THICKNESSMAP_UV "+e.iridescenceThicknessMapUv:"",e.sheenColorMapUv?"#define SHEEN_COLORMAP_UV "+e.sheenColorMapUv:"",e.sheenRoughnessMapUv?"#define SHEEN_ROUGHNESSMAP_UV "+e.sheenRoughnessMapUv:"",e.specularMapUv?"#define SPECULARMAP_UV "+e.specularMapUv:"",e.specularColorMapUv?"#define SPECULAR_COLORMAP_UV "+e.specularColorMapUv:"",e.specularIntensityMapUv?"#define SPECULAR_INTENSITYMAP_UV "+e.specularIntensityMapUv:"",e.transmissionMapUv?"#define TRANSMISSIONMAP_UV "+e.transmissionMapUv:"",e.thicknessMapUv?"#define THICKNESSMAP_UV "+e.thicknessMapUv:"",e.vertexTangents&&e.flatShading===!1?"#define USE_TANGENT":"",e.vertexNormals?"#define HAS_NORMAL":"",e.vertexColors?"#define USE_COLOR":"",e.vertexAlphas?"#define USE_COLOR_ALPHA":"",e.vertexUv1s?"#define USE_UV1":"",e.vertexUv2s?"#define USE_UV2":"",e.vertexUv3s?"#define USE_UV3":"",e.pointsUvs?"#define USE_POINTS_UV":"",e.flatShading?"#define FLAT_SHADED":"",e.skinning?"#define USE_SKINNING":"",e.morphTargets?"#define USE_MORPHTARGETS":"",e.morphNormals&&e.flatShading===!1?"#define USE_MORPHNORMALS":"",e.morphColors?"#define USE_MORPHCOLORS":"",e.morphTargetsCount>0?"#define MORPHTARGETS_TEXTURE_STRIDE "+e.morphTextureStride:"",e.morphTargetsCount>0?"#define MORPHTARGETS_COUNT "+e.morphTargetsCount:"",e.doubleSided?"#define DOUBLE_SIDED":"",e.flipSided?"#define FLIP_SIDED":"",e.shadowMapEnabled?"#define USE_SHADOWMAP":"",e.shadowMapEnabled?"#define "+l:"",e.sizeAttenuation?"#define USE_SIZEATTENUATION":"",e.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",e.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 modelMatrix;","uniform mat4 modelViewMatrix;","uniform mat4 projectionMatrix;","uniform mat4 viewMatrix;","uniform mat3 normalMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;","#ifdef USE_INSTANCING","	attribute mat4 instanceMatrix;","#endif","#ifdef USE_INSTANCING_COLOR","	attribute vec3 instanceColor;","#endif","#ifdef USE_INSTANCING_MORPH","	uniform sampler2D morphTexture;","#endif","attribute vec3 position;","attribute vec3 normal;","attribute vec2 uv;","#ifdef USE_UV1","	attribute vec2 uv1;","#endif","#ifdef USE_UV2","	attribute vec2 uv2;","#endif","#ifdef USE_UV3","	attribute vec2 uv3;","#endif","#ifdef USE_TANGENT","	attribute vec4 tangent;","#endif","#if defined( USE_COLOR_ALPHA )","	attribute vec4 color;","#elif defined( USE_COLOR )","	attribute vec3 color;","#endif","#ifdef USE_SKINNING","	attribute vec4 skinIndex;","	attribute vec4 skinWeight;","#endif",`
`].filter($a).join(`
`),p=[_g(e),"#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,d,e.useFog&&e.fog?"#define USE_FOG":"",e.useFog&&e.fogExp2?"#define FOG_EXP2":"",e.alphaToCoverage?"#define ALPHA_TO_COVERAGE":"",e.map?"#define USE_MAP":"",e.matcap?"#define USE_MATCAP":"",e.envMap?"#define USE_ENVMAP":"",e.envMap?"#define "+c:"",e.envMap?"#define "+u:"",e.envMap?"#define "+f:"",e.envMapPMREM?"#define ENVMAP_MAX_LOD "+e.envMapMaxLod+".0":"",e.envMapPMREM?"#define ENVMAP_SIZE "+e.envMapSize+".0":"",e.lightMap?"#define USE_LIGHTMAP":"",e.aoMap?"#define USE_AOMAP":"",e.bumpMap?"#define USE_BUMPMAP":"",e.normalMap?"#define USE_NORMALMAP":"",e.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",e.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",e.packedNormalMap?"#define USE_PACKED_NORMALMAP":"",e.emissiveMap?"#define USE_EMISSIVEMAP":"",e.anisotropy?"#define USE_ANISOTROPY":"",e.anisotropyMap?"#define USE_ANISOTROPYMAP":"",e.clearcoat?"#define USE_CLEARCOAT":"",e.clearcoatMap?"#define USE_CLEARCOATMAP":"",e.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",e.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",e.diffuseRoughness?"#define USE_DIFFUSE_ROUGHNESS":"",e.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",e.dispersion?"#define USE_DISPERSION":"",e.retroreflection?"#define USE_RETROREFLECTION":"",e.iridescence?"#define USE_IRIDESCENCE":"",e.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",e.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",e.specularMap?"#define USE_SPECULARMAP":"",e.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",e.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",e.roughnessMap?"#define USE_ROUGHNESSMAP":"",e.metalnessMap?"#define USE_METALNESSMAP":"",e.alphaMap?"#define USE_ALPHAMAP":"",e.alphaTest?"#define USE_ALPHATEST":"",e.alphaHash?"#define USE_ALPHAHASH":"",e.sheen?"#define USE_SHEEN":"",e.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",e.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",e.transmission?"#define USE_TRANSMISSION":"",e.transmissionMap?"#define USE_TRANSMISSIONMAP":"",e.thicknessMap?"#define USE_THICKNESSMAP":"",e.vertexTangents&&e.flatShading===!1?"#define USE_TANGENT":"",e.vertexColors||e.instancingColor?"#define USE_COLOR":"",e.vertexAlphas||e.batchingColor?"#define USE_COLOR_ALPHA":"",e.vertexUv1s?"#define USE_UV1":"",e.vertexUv2s?"#define USE_UV2":"",e.vertexUv3s?"#define USE_UV3":"",e.pointsUvs?"#define USE_POINTS_UV":"",e.gradientMap?"#define USE_GRADIENTMAP":"",e.flatShading?"#define FLAT_SHADED":"",e.doubleSided?"#define DOUBLE_SIDED":"",e.flipSided?"#define FLIP_SIDED":"",e.shadowMapEnabled?"#define USE_SHADOWMAP":"",e.shadowMapEnabled?"#define "+l:"",e.premultipliedAlpha?"#define PREMULTIPLIED_ALPHA":"",e.decodeVideoTexture?"#define DECODE_VIDEO_TEXTURE":"",e.decodeVideoTextureEmissive?"#define DECODE_VIDEO_TEXTURE_EMISSIVE":"",e.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",e.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 viewMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;",e.toneMapping!==Yi?"#define TONE_MAPPING":"",e.toneMapping!==Yi?se.tonemapping_pars_fragment:"",e.toneMapping!==Yi?DM("toneMapping",e.toneMapping):"",e.dithering?"#define DITHERING":"",e.opaque?"#define OPAQUE":"",se.colorspace_pars_fragment,LM("linearToOutputTexel",e.outputColorSpace),UM(),e.useDepthPacking?"#define DEPTH_PACKING "+e.depthPacking:"",`
`].filter($a).join(`
`)),o=Wf(o),o=xg(o,e),o=yg(o,e),a=Wf(a),a=xg(a,e),a=yg(a,e),o=vg(o),a=vg(a),e.isRawShaderMaterial!==!0&&(m=`#version 300 es
`,x=[h,"#define attribute in","#define varying out","#define texture2D texture"].join(`
`)+`
`+x,p=["#define varying in",e.glslVersion===Pf?"":"layout(location = 0) out highp vec4 pc_fragColor;",e.glslVersion===Pf?"":"#define gl_FragColor pc_fragColor","#define gl_FragDepthEXT gl_FragDepth","#define texture2D texture","#define textureCube texture","#define texture2DProj textureProj","#define texture2DLodEXT textureLod","#define texture2DProjLodEXT textureProjLod","#define textureCubeLodEXT textureLod","#define texture2DGradEXT textureGrad","#define texture2DProjGradEXT textureProjGrad","#define textureCubeGradEXT textureGrad"].join(`
`)+`
`+p);let v=m+x+o,S=m+p+a,_=pg(i,i.VERTEX_SHADER,v),b=pg(i,i.FRAGMENT_SHADER,S);i.attachShader(g,_),i.attachShader(g,b),e.index0AttributeName!==void 0?i.bindAttribLocation(g,0,e.index0AttributeName):e.hasPositionAttribute===!0&&i.bindAttribLocation(g,0,"position"),i.linkProgram(g);function w(T){if(s.debug.checkShaderErrors){let C=i.getProgramInfoLog(g)||"",P=i.getShaderInfoLog(_)||"",I=i.getShaderInfoLog(b)||"",L=C.trim(),F=P.trim(),k=I.trim(),G=!0,X=!0;if(i.getProgramParameter(g,i.LINK_STATUS)===!1)if(G=!1,typeof s.debug.onShaderError=="function")s.debug.onShaderError(i,g,_,b);else{let U=gg(i,_,"vertex"),V=gg(i,b,"fragment");Gt("WebGLProgram: Shader Error "+i.getError()+" - VALIDATE_STATUS "+i.getProgramParameter(g,i.VALIDATE_STATUS)+`

Material Name: `+T.name+`
Material Type: `+T.type+`

Program Info Log: `+L+`
`+U+`
`+V)}else L!==""?Ft("WebGLProgram: Program Info Log:",L):(F===""||k==="")&&(X=!1);X&&(T.diagnostics={runnable:G,programLog:L,vertexShader:{log:F,prefix:x},fragmentShader:{log:k,prefix:p}})}i.deleteShader(_),i.deleteShader(b),y=new Eo(i,g),M=OM(i,g)}let y;this.getUniforms=function(){return y===void 0&&w(this),y};let M;this.getAttributes=function(){return M===void 0&&w(this),M};let E=e.rendererExtensionParallelShaderCompile===!1;return this.isReady=function(){return E===!1&&(E=i.getProgramParameter(g,RM)),E},this.destroy=function(){n.releaseStatesOfProgram(this),i.deleteProgram(g),this.program=void 0},this.type=e.shaderType,this.name=e.shaderName,this.id=CM++,this.cacheKey=t,this.usedTimes=1,this.program=g,this.vertexShader=_,this.fragmentShader=b,this}var JM=0,Xf=class{constructor(){this.shaderCache=new Map,this.materialCache=new Map}update(t,e,n){let i=this._getShaderCacheForMaterial(t);return i.has(e)===!1&&(i.add(e),e.usedTimes++),i.has(n)===!1&&(i.add(n),n.usedTimes++),this}remove(t){let e=this.materialCache.get(t);for(let n of e)n.usedTimes--,n.usedTimes===0&&this.shaderCache.delete(n.code);return this.materialCache.delete(t),this}getVertexShaderStage(t){return this._getShaderStage(t.vertexShader)}getFragmentShaderStage(t){return this._getShaderStage(t.fragmentShader)}dispose(){this.shaderCache.clear(),this.materialCache.clear()}_getShaderCacheForMaterial(t){let e=this.materialCache,n=e.get(t);return n===void 0&&(n=new Set,e.set(t,n)),n}_getShaderStage(t){let e=this.shaderCache,n=e.get(t);return n===void 0&&(n=new qf(t),e.set(t,n)),n}},qf=class{constructor(t){this.id=JM++,this.code=t,this.usedTimes=0}};function $M(s){return s===Gs||s===qa||s===Ya}function jM(s,t,e,n,i,r){let o=new ga,a=new Xf,l=new Set,c=[],u=new Map,f=n.logarithmicDepthBuffer,h={MeshDepthMaterial:"depth",MeshDistanceMaterial:"distance",MeshNormalMaterial:"normal",MeshBasicMaterial:"basic",MeshLambertMaterial:"lambert",MeshPhongMaterial:"phong",MeshToonMaterial:"toon",MeshStandardMaterial:"physical",MeshPhysicalMaterial:"physical",MeshMatcapMaterial:"matcap",LineBasicMaterial:"basic",LineDashedMaterial:"dashed",PointsMaterial:"points",ShadowMaterial:"shadow",SpriteMaterial:"sprite"};function d(y){return l.add(y),y===0?"uv":`uv${y}`}function g(y,M,E,T,C,P){let I=T.fog,L=C.geometry,F=y.isMeshStandardMaterial||y.isMeshLambertMaterial||y.isMeshPhongMaterial?T.environment:null,k=y.isMeshStandardMaterial||y.isMeshLambertMaterial&&!y.envMap||y.isMeshPhongMaterial&&!y.envMap,G=t.get(y.envMap||F,k),X=h[y.type],U=n.precision;y.precision!==null&&(U=n.getMaxPrecision(y.precision),U!==y.precision&&Ft("WebGLProgram.getParameters:",y.precision,"not supported, using",U,"instead."));let V=L.morphAttributes.position||L.morphAttributes.normal||L.morphAttributes.color,W=V!==void 0?V.length:0,J=0;L.morphAttributes.position!==void 0&&(J=1),L.morphAttributes.normal!==void 0&&(J=2),L.morphAttributes.color!==void 0&&(J=3);let at,Z,ut,dt;if(X){let Mt=$i[X];at=Mt.vertexShader,Z=Mt.fragmentShader}else{at=y.vertexShader,Z=y.fragmentShader;let Mt=a.getVertexShaderStage(y),ie=a.getFragmentShaderStage(y);a.update(y,Mt,ie),ut=Mt.id,dt=ie.id}let Et=s.getRenderTarget(),rt=s.state.buffers.depth.getReversed(),Rt=C.isInstancedMesh===!0,Zt=C.isBatchedMesh===!0,H=!!y.map,st=!!y.matcap,At=!!G,ht=At&&G.isPMREMTexture===!0,Vt=!!y.aoMap,Jt=!!y.lightMap,Qt=!!y.bumpMap&&y.wireframe===!1,re=!!y.normalMap,on=!!y.displacementMap,ze=!!y.emissiveMap,Le=!!y.metalnessMap,an=!!y.roughnessMap,ln=y.anisotropy>0,z=y.clearcoat>0,pn=y.diffuseRoughness>0,De=y.dispersion>0,Ue=y.retroreflectivity>0,ft=y.iridescence>0,Ze=y.sheen>0,zt=y.transmission>0,Xt=ln&&!!y.anisotropyMap,N=z&&!!y.clearcoatMap,A=z&&!!y.clearcoatNormalMap,q=z&&!!y.clearcoatRoughnessMap,ot=pn&&!!y.diffuseRoughnessMap,nt=ft&&!!y.iridescenceMap,mt=ft&&!!y.iridescenceThicknessMap,xt=Ze&&!!y.sheenColorMap,tt=Ze&&!!y.sheenRoughnessMap,et=!!y.specularMap,gt=!!y.specularColorMap,Ct=!!y.specularIntensityMap,B=zt&&!!y.transmissionMap,Q=zt&&!!y.thicknessMap,lt=!!y.gradientMap,pt=!!y.alphaMap,_t=y.alphaTest>0,St=!!y.alphaHash,Ht=!!y.extensions,ct=Yi;y.toneMapped&&(Et===null||Et.isXRRenderTarget===!0)&&(ct=s.toneMapping);let ne=ht?G.isCompressedCubeTexture?G.image[0].mipmaps:G.mipmaps:null,Nt={shaderID:X,shaderType:y.type,shaderName:y.name,vertexShader:at,fragmentShader:Z,defines:y.defines,customVertexShaderID:ut,customFragmentShaderID:dt,isRawShaderMaterial:y.isRawShaderMaterial===!0,glslVersion:y.glslVersion,precision:U,batching:Zt,batchingColor:Zt&&C._colorsTexture!==null,instancing:Rt,instancingColor:Rt&&C.instanceColor!==null,instancingMorph:Rt&&C.morphTexture!==null,outputColorSpace:Et===null?s.outputColorSpace:Et.isXRRenderTarget===!0?Et.texture.colorSpace:oe.workingColorSpace,alphaToCoverage:!!y.alphaToCoverage,map:H,matcap:st,envMap:At,envMapMode:At&&G.mapping,envMapPMREM:ht,envMapMaxLod:ht?ne.length-1:null,envMapSize:ht?ne[0].width:null,aoMap:Vt,lightMap:Jt,bumpMap:Qt,normalMap:re,displacementMap:on,emissiveMap:ze,normalMapObjectSpace:re&&y.normalMapType===Gm,normalMapTangentSpace:re&&y.normalMapType===hu,packedNormalMap:re&&y.normalMapType===hu&&$M(y.normalMap.format),metalnessMap:Le,roughnessMap:an,anisotropy:ln,anisotropyMap:Xt,clearcoat:z,clearcoatMap:N,clearcoatNormalMap:A,clearcoatRoughnessMap:q,diffuseRoughness:pn,diffuseRoughnessMap:ot,dispersion:De,retroreflection:Ue,iridescence:ft,iridescenceMap:nt,iridescenceThicknessMap:mt,sheen:Ze,sheenColorMap:xt,sheenRoughnessMap:tt,specularMap:et,specularColorMap:gt,specularIntensityMap:Ct,transmission:zt,transmissionMap:B,thicknessMap:Q,gradientMap:lt,opaque:y.transparent===!1&&y.blending===ks&&y.alphaToCoverage===!1,alphaMap:pt,alphaTest:_t,alphaHash:St,combine:y.combine,mapUv:H&&d(y.map.channel),aoMapUv:Vt&&d(y.aoMap.channel),lightMapUv:Jt&&d(y.lightMap.channel),bumpMapUv:Qt&&d(y.bumpMap.channel),normalMapUv:re&&d(y.normalMap.channel),displacementMapUv:on&&d(y.displacementMap.channel),emissiveMapUv:ze&&d(y.emissiveMap.channel),metalnessMapUv:Le&&d(y.metalnessMap.channel),roughnessMapUv:an&&d(y.roughnessMap.channel),anisotropyMapUv:Xt&&d(y.anisotropyMap.channel),clearcoatMapUv:N&&d(y.clearcoatMap.channel),clearcoatNormalMapUv:A&&d(y.clearcoatNormalMap.channel),clearcoatRoughnessMapUv:q&&d(y.clearcoatRoughnessMap.channel),diffuseRoughnessMapUv:ot&&d(y.diffuseRoughnessMap.channel),iridescenceMapUv:nt&&d(y.iridescenceMap.channel),iridescenceThicknessMapUv:mt&&d(y.iridescenceThicknessMap.channel),sheenColorMapUv:xt&&d(y.sheenColorMap.channel),sheenRoughnessMapUv:tt&&d(y.sheenRoughnessMap.channel),specularMapUv:et&&d(y.specularMap.channel),specularColorMapUv:gt&&d(y.specularColorMap.channel),specularIntensityMapUv:Ct&&d(y.specularIntensityMap.channel),transmissionMapUv:B&&d(y.transmissionMap.channel),thicknessMapUv:Q&&d(y.thicknessMap.channel),alphaMapUv:pt&&d(y.alphaMap.channel),vertexTangents:!!L.attributes.tangent&&(re||ln),vertexNormals:!!L.attributes.normal,vertexColors:y.vertexColors,vertexAlphas:y.vertexColors===!0&&!!L.attributes.color&&L.attributes.color.itemSize===4,pointsUvs:C.isPoints===!0&&!!L.attributes.uv&&(H||pt),fog:!!I,useFog:y.fog===!0,fogExp2:!!I&&I.isFogExp2,flatShading:y.wireframe===!1&&(y.flatShading===!0||L.attributes.normal===void 0&&re===!1&&(y.isMeshLambertMaterial||y.isMeshPhongMaterial||y.isMeshStandardMaterial||y.isMeshPhysicalMaterial)),sizeAttenuation:y.sizeAttenuation===!0,logarithmicDepthBuffer:f,reversedDepthBuffer:rt,skinning:C.isSkinnedMesh===!0,hasPositionAttribute:L.attributes.position!==void 0,morphTargets:L.morphAttributes.position!==void 0,morphNormals:L.morphAttributes.normal!==void 0,morphColors:L.morphAttributes.color!==void 0,morphTargetsCount:W,morphTextureStride:J,numSunLights:M.sun.length,numDirLights:M.directional.length,numPointLights:M.point.length,numSpotLights:M.spot.length,numSpotLightMaps:M.spotLightMap.length,numRectAreaLights:M.rectArea.length,numHemiLights:M.hemi.length,numSunLightShadows:M.sunShadowMap.length,numDirLightShadows:M.directionalShadowMap.length,numPointLightShadows:M.pointShadowMap.length,numSpotLightShadows:M.spotShadowMap.length,numSpotLightShadowsWithMaps:M.numSpotLightShadowsWithMaps,numLightProbeGrids:P.filter(Mt=>Mt.texture!==null).length,numClippingPlanes:r.numPlanes,numClipIntersection:r.numIntersection,dithering:y.dithering,shadowMapEnabled:s.shadowMap.enabled&&E.length>0,shadowMapType:s.shadowMap.type,toneMapping:ct,decodeVideoTexture:H&&y.map.isVideoTexture===!0&&oe.getTransfer(y.map.colorSpace)===Ae,decodeVideoTextureEmissive:ze&&y.emissiveMap.isVideoTexture===!0&&oe.getTransfer(y.emissiveMap.colorSpace)===Ae,premultipliedAlpha:y.premultipliedAlpha,doubleSided:y.side===pe,flipSided:y.side===_n,useDepthPacking:y.depthPacking>=0,depthPacking:y.depthPacking||0,index0AttributeName:y.index0AttributeName,extensionClipCullDistance:Ht&&y.extensions.clipCullDistance===!0&&e.has("WEBGL_clip_cull_distance"),extensionMultiDraw:(Ht&&y.extensions.multiDraw===!0||Zt)&&e.has("WEBGL_multi_draw"),rendererExtensionParallelShaderCompile:e.has("KHR_parallel_shader_compile"),customProgramCacheKey:y.customProgramCacheKey()};return Nt.vertexUv1s=l.has(1),Nt.vertexUv2s=l.has(2),Nt.vertexUv3s=l.has(3),l.clear(),Nt}function x(y){let M=[];if(y.shaderID?M.push(y.shaderID):(M.push(y.customVertexShaderID),M.push(y.customFragmentShaderID)),y.defines!==void 0)for(let E in y.defines)M.push(E),M.push(y.defines[E]);return y.isRawShaderMaterial===!1&&(p(M,y),m(M,y)),M.push(y.customProgramCacheKey),M.join()}function p(y,M){y.push(M.precision),y.push(M.outputColorSpace),y.push(M.envMapMode),y.push(M.envMapPMREM),y.push(M.envMapMaxLod),y.push(M.envMapSize),y.push(M.mapUv),y.push(M.alphaMapUv),y.push(M.lightMapUv),y.push(M.aoMapUv),y.push(M.bumpMapUv),y.push(M.normalMapUv),y.push(M.displacementMapUv),y.push(M.emissiveMapUv),y.push(M.metalnessMapUv),y.push(M.roughnessMapUv),y.push(M.anisotropyMapUv),y.push(M.clearcoatMapUv),y.push(M.clearcoatNormalMapUv),y.push(M.clearcoatRoughnessMapUv),y.push(M.diffuseRoughnessMapUv),y.push(M.iridescenceMapUv),y.push(M.iridescenceThicknessMapUv),y.push(M.sheenColorMapUv),y.push(M.sheenRoughnessMapUv),y.push(M.specularMapUv),y.push(M.specularColorMapUv),y.push(M.specularIntensityMapUv),y.push(M.transmissionMapUv),y.push(M.thicknessMapUv),y.push(M.combine),y.push(M.fogExp2),y.push(M.sizeAttenuation),y.push(M.morphTargetsCount),y.push(M.numSunLights),y.push(M.numDirLights),y.push(M.numPointLights),y.push(M.numSpotLights),y.push(M.numSpotLightMaps),y.push(M.numHemiLights),y.push(M.numRectAreaLights),y.push(M.numSunLightShadows),y.push(M.numDirLightShadows),y.push(M.numPointLightShadows),y.push(M.numSpotLightShadows),y.push(M.numSpotLightShadowsWithMaps),y.push(M.numLightProbeGrids),y.push(M.shadowMapType),y.push(M.toneMapping),y.push(M.numClippingPlanes),y.push(M.numClipIntersection),y.push(M.depthPacking)}function m(y,M){o.disableAll(),M.instancing&&o.enable(0),M.instancingColor&&o.enable(1),M.instancingMorph&&o.enable(2),M.matcap&&o.enable(3),M.envMap&&o.enable(4),M.normalMapObjectSpace&&o.enable(5),M.normalMapTangentSpace&&o.enable(6),M.clearcoat&&o.enable(7),M.iridescence&&o.enable(8),M.alphaTest&&o.enable(9),M.vertexColors&&o.enable(10),M.vertexAlphas&&o.enable(11),M.vertexUv1s&&o.enable(12),M.vertexUv2s&&o.enable(13),M.vertexUv3s&&o.enable(14),M.vertexTangents&&o.enable(15),M.anisotropy&&o.enable(16),M.alphaHash&&o.enable(17),M.batching&&o.enable(18),M.dispersion&&o.enable(19),M.retroreflection&&o.enable(24),M.diffuseRoughness&&o.enable(25),M.batchingColor&&o.enable(20),M.gradientMap&&o.enable(21),M.packedNormalMap&&o.enable(22),M.vertexNormals&&o.enable(23),y.push(o.mask),o.disableAll(),M.fog&&o.enable(0),M.useFog&&o.enable(1),M.flatShading&&o.enable(2),M.logarithmicDepthBuffer&&o.enable(3),M.reversedDepthBuffer&&o.enable(4),M.skinning&&o.enable(5),M.morphTargets&&o.enable(6),M.morphNormals&&o.enable(7),M.morphColors&&o.enable(8),M.premultipliedAlpha&&o.enable(9),M.shadowMapEnabled&&o.enable(10),M.doubleSided&&o.enable(11),M.flipSided&&o.enable(12),M.useDepthPacking&&o.enable(13),M.dithering&&o.enable(14),M.transmission&&o.enable(15),M.sheen&&o.enable(16),M.opaque&&o.enable(17),M.pointsUvs&&o.enable(18),M.decodeVideoTexture&&o.enable(19),M.decodeVideoTextureEmissive&&o.enable(20),M.alphaToCoverage&&o.enable(21),M.numLightProbeGrids>0&&o.enable(22),M.hasPositionAttribute&&o.enable(23),y.push(o.mask)}function v(y){let M=h[y.type],E;if(M){let T=$i[M];E=eg.clone(T.uniforms)}else E=y.uniforms;return E}function S(y,M){let E=u.get(M);return E!==void 0?++E.usedTimes:(E=new ZM(s,M,y,i),c.push(E),u.set(M,E)),E}function _(y){if(--y.usedTimes===0){let M=c.indexOf(y);c[M]=c[c.length-1],c.pop(),u.delete(y.cacheKey),y.destroy()}}function b(y){a.remove(y)}function w(){a.dispose()}return{getParameters:g,getProgramCacheKey:x,getUniforms:v,acquireProgram:S,releaseProgram:_,releaseShaderCache:b,programs:c,dispose:w}}function QM(){let s=new WeakMap;function t(o){return s.has(o)}function e(o){let a=s.get(o);return a===void 0&&(a={},s.set(o,a)),a}function n(o){s.delete(o)}function i(o,a,l){s.get(o)[a]=l}function r(){s=new WeakMap}return{has:t,get:e,remove:n,update:i,dispose:r}}function t1(s,t){return s.groupOrder!==t.groupOrder?s.groupOrder-t.groupOrder:s.renderOrder!==t.renderOrder?s.renderOrder-t.renderOrder:s.material.id!==t.material.id?s.material.id-t.material.id:s.materialVariant!==t.materialVariant?s.materialVariant-t.materialVariant:s.z!==t.z?s.z-t.z:s.id-t.id}function Sg(s,t){return s.groupOrder!==t.groupOrder?s.groupOrder-t.groupOrder:s.renderOrder!==t.renderOrder?s.renderOrder-t.renderOrder:s.z!==t.z?t.z-s.z:s.id-t.id}function Mg(){let s=[],t=0,e=[],n=[],i=[];function r(){t=0,e.length=0,n.length=0,i.length=0}function o(h){let d=0;return h.isInstancedMesh&&(d+=2),h.isSkinnedMesh&&(d+=1),d}function a(h,d,g,x,p,m){let v=s[t];return v===void 0?(v={id:h.id,object:h,geometry:d,material:g,materialVariant:o(h),groupOrder:x,renderOrder:h.renderOrder,z:p,group:m},s[t]=v):(v.id=h.id,v.object=h,v.geometry=d,v.material=g,v.materialVariant=o(h),v.groupOrder=x,v.renderOrder=h.renderOrder,v.z=p,v.group=m),t++,v}function l(h,d,g,x,p,m,v){v.reversedDepth===!0&&(p=-p);let S=a(h,d,g,x,p,m);g.transmission>0?n.push(S):g.transparent===!0?i.push(S):e.push(S)}function c(h,d,g,x,p,m){let v=a(h,d,g,x,p,m);g.transmission>0?n.unshift(v):g.transparent===!0?i.unshift(v):e.unshift(v)}function u(h,d){e.length>1&&e.sort(h||t1),n.length>1&&n.sort(d||Sg),i.length>1&&i.sort(d||Sg)}function f(){for(let h=t,d=s.length;h<d;h++){let g=s[h];if(g.id===null)break;g.id=null,g.object=null,g.geometry=null,g.material=null,g.group=null}}return{opaque:e,transmissive:n,transparent:i,init:r,push:l,unshift:c,finish:f,sort:u}}function e1(){let s=new WeakMap;function t(n,i){let r=s.get(n),o;return r===void 0?(o=new Mg,s.set(n,[o])):i>=r.length?(o=new Mg,r.push(o)):o=r[i],o}function e(){s=new WeakMap}return{get:t,dispose:e}}function n1(){let s={};return{get:function(t){if(s[t.id]!==void 0)return s[t.id];let e;switch(t.type){case"SunLight":case"DirectionalLight":e={direction:new D,color:new Ot};break;case"SpotLight":e={position:new D,direction:new D,color:new Ot,distance:0,coneCos:0,penumbraCos:0,decay:0};break;case"PointLight":e={position:new D,color:new Ot,distance:0,decay:0};break;case"HemisphereLight":e={direction:new D,skyColor:new Ot,groundColor:new Ot};break;case"RectAreaLight":e={color:new Ot,position:new D,halfWidth:new D,halfHeight:new D};break}return s[t.id]=e,e}}}function i1(){let s={};return{get:function(t){if(s[t.id]!==void 0)return s[t.id];let e;switch(t.type){case"SunLight":case"DirectionalLight":e={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Dt};break;case"SpotLight":e={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Dt};break;case"PointLight":e={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Dt,shadowCameraNear:1,shadowCameraFar:1e3};break}return s[t.id]=e,e}}}var s1=0;function r1(s,t){return(t.castShadow?2:0)-(s.castShadow?2:0)+(t.map?1:0)-(s.map?1:0)}function o1(s){let t=new n1,e=i1(),n={version:0,hash:{sunLength:-1,directionalLength:-1,pointLength:-1,spotLength:-1,rectAreaLength:-1,hemiLength:-1,numSunShadows:-1,numDirectionalShadows:-1,numPointShadows:-1,numSpotShadows:-1,numSpotMaps:-1},ambient:[0,0,0],sun:[],sunShadow:[],sunShadowMap:[],sunShadowMatrix:[],sunShadowCascade:[],directional:[],directionalShadow:[],directionalShadowMap:[],directionalShadowMatrix:[],spot:[],spotLightMap:[],spotShadow:[],spotShadowMap:[],spotLightMatrix:[],rectArea:[],rectAreaLTC1:null,rectAreaLTC2:null,point:[],pointShadow:[],pointShadowMap:[],pointShadowMatrix:[],hemi:[],numSpotLightShadowsWithMaps:0},i=new D,r=new wt,o=new wt;function a(c){let u=0,f=0,h=0,d=0,g=0,x=0,p=0,m=0,v=0,S=0,_=0,b=0,w=0,y=0,M=0,E=0;c.sort(r1);for(let C=0,P=c.length;C<P;C++){let I=c[C],L=I.color,F=I.intensity,k=I.distance,G=null;if(I.shadow&&I.shadow.map&&(I.shadow.map.texture.format===Gs?G=I.shadow.map.texture:G=I.shadow.map.depthTexture||I.shadow.map.texture),I.isAmbientLight)u+=L.r*F,f+=L.g*F,h+=L.b*F;else if(I.isSunLight){let X=t.get(I);if(X.color.copy(I.color).multiplyScalar(I.intensity),I.castShadow){let U=I.shadow,V=e.get(I);V.shadowIntensity=U.intensity,V.shadowBias=U.bias,V.shadowNormalBias=U.normalBias,V.shadowRadius=U.radius,V.shadowMapSize.copy(U.mapSize).multiply(U.getFrameExtents()),n.sunShadow[g]=V,n.sunShadowMap[g]=G;let W=U.getViewportCount();for(let J=0;J<W;J++)n.sunShadowMatrix[x+J]=U.getMatrix(J),n.sunShadowCascade[x+J]=U._cascadeData[J];x+=W,g++}n.sun[d]=X,d++}else if(I.isDirectionalLight){let X=t.get(I);if(X.color.copy(I.color).multiplyScalar(I.intensity),I.castShadow){let U=I.shadow,V=e.get(I);V.shadowIntensity=U.intensity,V.shadowBias=U.bias,V.shadowNormalBias=U.normalBias,V.shadowRadius=U.radius,V.shadowMapSize=U.mapSize,n.directionalShadow[p]=V,n.directionalShadowMap[p]=G,n.directionalShadowMatrix[p]=I.shadow.matrix,b++}n.directional[p]=X,p++}else if(I.isSpotLight){let X=t.get(I);X.position.setFromMatrixPosition(I.matrixWorld),X.color.copy(L).multiplyScalar(F),X.distance=k,X.coneCos=Math.cos(I.angle),X.penumbraCos=Math.cos(I.angle*(1-I.penumbra)),X.decay=I.decay,n.spot[v]=X;let U=I.shadow;if(I.map&&(n.spotLightMap[M]=I.map,M++,U.updateMatrices(I),I.castShadow&&E++),n.spotLightMatrix[v]=U.matrix,I.castShadow){let V=e.get(I);V.shadowIntensity=U.intensity,V.shadowBias=U.bias,V.shadowNormalBias=U.normalBias,V.shadowRadius=U.radius,V.shadowMapSize=U.mapSize,n.spotShadow[v]=V,n.spotShadowMap[v]=G,y++}v++}else if(I.isRectAreaLight){let X=t.get(I);X.color.copy(L).multiplyScalar(F),X.halfWidth.set(I.width*.5,0,0),X.halfHeight.set(0,I.height*.5,0),n.rectArea[S]=X,S++}else if(I.isPointLight){let X=t.get(I);if(X.color.copy(I.color).multiplyScalar(I.intensity),X.distance=I.distance,X.decay=I.decay,I.castShadow){let U=I.shadow,V=e.get(I);V.shadowIntensity=U.intensity,V.shadowBias=U.bias,V.shadowNormalBias=U.normalBias,V.shadowRadius=U.radius,V.shadowMapSize=U.mapSize,V.shadowCameraNear=U.camera.near,V.shadowCameraFar=U.camera.far,n.pointShadow[m]=V,n.pointShadowMap[m]=G,n.pointShadowMatrix[m]=I.shadow.matrix,w++}n.point[m]=X,m++}else if(I.isHemisphereLight){let X=t.get(I);X.skyColor.copy(I.color).multiplyScalar(F),X.groundColor.copy(I.groundColor).multiplyScalar(F),n.hemi[_]=X,_++}}S>0&&(s.has("OES_texture_float_linear")===!0?(n.rectAreaLTC1=bt.LTC_FLOAT_1,n.rectAreaLTC2=bt.LTC_FLOAT_2):(n.rectAreaLTC1=bt.LTC_HALF_1,n.rectAreaLTC2=bt.LTC_HALF_2)),n.ambient[0]=u,n.ambient[1]=f,n.ambient[2]=h;let T=n.hash;(T.sunLength!==d||T.directionalLength!==p||T.pointLength!==m||T.spotLength!==v||T.rectAreaLength!==S||T.hemiLength!==_||T.numSunShadows!==g||T.numDirectionalShadows!==b||T.numPointShadows!==w||T.numSpotShadows!==y||T.numSpotMaps!==M)&&(n.sun.length=d,n.directional.length=p,n.spot.length=v,n.rectArea.length=S,n.point.length=m,n.hemi.length=_,n.sunShadow.length=g,n.sunShadowMap.length=g,n.sunShadowMatrix.length=x,n.sunShadowCascade.length=x,n.directionalShadow.length=b,n.directionalShadowMap.length=b,n.directionalShadowMatrix.length=b,n.pointShadow.length=w,n.pointShadowMap.length=w,n.pointShadowMatrix.length=w,n.spotShadow.length=y,n.spotShadowMap.length=y,n.spotLightMatrix.length=y+M-E,n.spotLightMap.length=M,n.numSpotLightShadowsWithMaps=E,T.sunLength=d,T.directionalLength=p,T.pointLength=m,T.spotLength=v,T.rectAreaLength=S,T.hemiLength=_,T.numSunShadows=g,T.numDirectionalShadows=b,T.numPointShadows=w,T.numSpotShadows=y,T.numSpotMaps=M,n.version=s1++)}function l(c,u){let f=0,h=0,d=0,g=0,x=0,p=0,m=u.matrixWorldInverse;for(let v=0,S=c.length;v<S;v++){let _=c[v];if(_.isSunLight){let b=n.sun[f];b.direction.setFromMatrixPosition(_.matrixWorld),b.direction.transformDirection(m),f++}else if(_.isDirectionalLight){let b=n.directional[h];b.direction.setFromMatrixPosition(_.matrixWorld),i.setFromMatrixPosition(_.target.matrixWorld),b.direction.sub(i),b.direction.transformDirection(m),h++}else if(_.isSpotLight){let b=n.spot[g];b.position.setFromMatrixPosition(_.matrixWorld),b.position.applyMatrix4(m),b.direction.setFromMatrixPosition(_.matrixWorld),i.setFromMatrixPosition(_.target.matrixWorld),b.direction.sub(i),b.direction.transformDirection(m),g++}else if(_.isRectAreaLight){let b=n.rectArea[x];b.position.setFromMatrixPosition(_.matrixWorld),b.position.applyMatrix4(m),o.identity(),r.copy(_.matrixWorld),r.premultiply(m),o.extractRotation(r),b.halfWidth.set(_.width*.5,0,0),b.halfHeight.set(0,_.height*.5,0),b.halfWidth.applyMatrix4(o),b.halfHeight.applyMatrix4(o),x++}else if(_.isPointLight){let b=n.point[d];b.position.setFromMatrixPosition(_.matrixWorld),b.position.applyMatrix4(m),d++}else if(_.isHemisphereLight){let b=n.hemi[p];b.direction.setFromMatrixPosition(_.matrixWorld),b.direction.transformDirection(m),p++}}}return{setup:a,setupView:l,state:n}}function bg(s){let t=new o1(s),e=[],n=[],i=[];function r(f){u.camera=f,e.length=0,n.length=0,i.length=0}function o(f){f.isLightProbeGrid?i.push(f):e.push(f)}function a(f){n.push(f)}function l(){t.setup(e),i.sort((f,h)=>f.priority-h.priority||f.id-h.id)}function c(f){t.setupView(e,f)}let u={lightsArray:e,shadowsArray:n,lightProbeGridArray:i,camera:null,lights:t,transmissionRenderTarget:{},textureUnits:0};return{init:r,state:u,setupLights:l,setupLightsView:c,pushLight:o,pushShadow:a}}function a1(s){let t=new WeakMap;function e(i,r=0){let o=t.get(i),a;return o===void 0?(a=new bg(s),t.set(i,[a])):r>=o.length?(a=new bg(s),o.push(a)):a=o[r],a}function n(){t=new WeakMap}return{get:e,dispose:n}}var l1=`void main() {
	gl_Position = vec4( position, 1.0 );
}`,c1=`uniform sampler2D shadow_pass;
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
}`,u1=[new D(1,0,0),new D(-1,0,0),new D(0,1,0),new D(0,-1,0),new D(0,0,1),new D(0,0,-1)],h1=[new D(0,-1,0),new D(0,-1,0),new D(0,0,1),new D(0,0,-1),new D(0,-1,0),new D(0,-1,0)],wg=new wt,Ja=new D,zf=new D;function f1(s,t,e){let n=new Wi,i=new Dt,r=new Dt,o=new ce,a=new yc,l=new vc,c={},u=e.maxTextureSize,f={[Yn]:_n,[_n]:Yn,[pe]:pe},h=new ue({defines:{VSM_SAMPLES:8},uniforms:{shadow_pass:{value:null},resolution:{value:new Dt},radius:{value:4}},vertexShader:l1,fragmentShader:c1}),d=h.clone();d.defines.HORIZONTAL_PASS=1;let g=new Pe;g.setAttribute("position",new Ge(new Float32Array([-1,-1,.5,3,-1,.5,-1,3,.5]),3));let x=new de(g,h),p=this;this.enabled=!1,this.autoUpdate=!0,this.needsUpdate=!1,this.type=Ba;let m=this.type;this.render=function(w,y,M){if(p.enabled===!1||p.autoUpdate===!1&&p.needsUpdate===!1||w.length===0)return;this.type===Sm&&(Ft("WebGLShadowMap: PCFSoftShadowMap has been removed. Using PCFShadowMap instead."),this.type=Ba);let E=s.getRenderTarget(),T=s.getActiveCubeFace(),C=s.getActiveMipmapLevel(),P=s.state;P.setBlending(_r),P.buffers.depth.getReversed()===!0?P.buffers.color.setClear(0,0,0,0):P.buffers.color.setClear(1,1,1,1),P.buffers.depth.setTest(!0),P.setScissorTest(!1);let I=m!==this.type;I&&y.traverse(function(L){L.material&&(Array.isArray(L.material)?L.material.forEach(F=>F.needsUpdate=!0):L.material.needsUpdate=!0)});for(let L=0,F=w.length;L<F;L++){let k=w[L],G=k.shadow;if(G===void 0){Ft("WebGLShadowMap:",k,"has no shadow.");continue}if(G.autoUpdate===!1&&G.needsUpdate===!1)continue;i.copy(G.mapSize);let X=G.getFrameExtents();i.multiply(X),r.copy(G.mapSize),(i.x>u||i.y>u)&&(i.x>u&&(r.x=Math.floor(u/X.x),i.x=r.x*X.x,G.mapSize.x=r.x),i.y>u&&(r.y=Math.floor(u/X.y),i.y=r.y*X.y,G.mapSize.y=r.y));let U=s.state.buffers.depth.getReversed();if(G.camera._reversedDepth=U,G.map===null||I===!0){if(G.map!==null&&(G.map.depthTexture!==null&&(G.map.depthTexture.dispose(),G.map.depthTexture=null),G.map.dispose()),this.type===vo){if(k.isPointLight){Ft("WebGLShadowMap: VSM shadow maps are not supported for PointLights. Use PCF or BasicShadowMap instead.");continue}G.map=new Wn(i.x,i.y,{format:Gs,type:Ni,minFilter:cn,magFilter:cn,generateMipmaps:!1}),G.map.texture.name=k.name+".shadowMap",G.map.depthTexture=new ds(i.x,i.y,An),G.map.depthTexture.name=k.name+".shadowMapDepth",G.map.depthTexture.format=Hi,G.map.depthTexture.compareFunction=null,G.map.depthTexture.minFilter=Ve,G.map.depthTexture.magFilter=Ve}else k.isPointLight?(G.map=new ja(i.x),G.map.depthTexture=new Ta(i.x,Li)):(G.map=new Wn(i.x,i.y),G.map.depthTexture=new ds(i.x,i.y,Li)),G.map.depthTexture.name=k.name+".shadowMap",G.map.depthTexture.format=Hi,this.type===Ba?(G.map.depthTexture.compareFunction=U?Af:Ef,G.map.depthTexture.minFilter=cn,G.map.depthTexture.magFilter=cn):(G.map.depthTexture.compareFunction=null,G.map.depthTexture.minFilter=Ve,G.map.depthTexture.magFilter=Ve);G.camera.updateProjectionMatrix()}G.map.isWebGLCubeRenderTarget!==!0&&(G.map.width!==i.x||G.map.height!==i.y)&&G.map.setSize(i.x,i.y);let V=G.map.isWebGLCubeRenderTarget?6:G.getViewportCount();k.isPointLight!==!0&&G.updateMatrices(k,M);let W=(G.camera.layers.mask&4294967294)!==0?G.camera.layers:M.layers;for(let J=0;J<V;J++){let at=G.getCamera(J);if(k.isPointLight){let Z=G.camera,ut=G.matrix,dt=k.distance||Z.far;dt!==Z.far&&(Z.far=dt,Z.updateProjectionMatrix()),Ja.setFromMatrixPosition(k.matrixWorld),Z.position.copy(Ja),zf.copy(Z.position),zf.add(u1[J]),Z.up.copy(h1[J]),Z.lookAt(zf),Z.updateMatrixWorld(),ut.makeTranslation(-Ja.x,-Ja.y,-Ja.z),wg.multiplyMatrices(Z.projectionMatrix,Z.matrixWorldInverse),G._frustum.setFromProjectionMatrix(wg,Z.coordinateSystem,Z.reversedDepth)}if(G.map.isWebGLCubeRenderTarget)s.setRenderTarget(G.map,J),s.clear();else{J===0&&(s.setRenderTarget(G.map),s.clear());let Z=G.getViewport(J);o.set(r.x*Z.x,r.y*Z.y,r.x*Z.z,r.y*Z.w),P.viewport(o)}n=G.getFrustum(J),_(y,M,at,k,W,this.type)}G.isPointLightShadow!==!0&&this.type===vo&&v(G,M),G.needsUpdate=!1}m=this.type,p.needsUpdate=!1,s.setRenderTarget(E,T,C)};function v(w,y){let M=t.update(x);h.defines.VSM_SAMPLES!==w.blurSamples&&(h.defines.VSM_SAMPLES=w.blurSamples,d.defines.VSM_SAMPLES=w.blurSamples,h.needsUpdate=!0,d.needsUpdate=!0),w.mapPass===null?w.mapPass=new Wn(i.x,i.y,{format:Gs,type:Ni}):(w.mapPass.width!==w.map.width||w.mapPass.height!==w.map.height)&&w.mapPass.setSize(w.map.width,w.map.height),h.uniforms.shadow_pass.value=w.map.depthTexture,h.uniforms.resolution.value.set(w.map.width,w.map.height),h.uniforms.radius.value=w.radius,s.setRenderTarget(w.mapPass),s.clear(),s.renderBufferDirect(y,null,M,h,x,null),d.uniforms.shadow_pass.value=w.mapPass.texture,d.uniforms.resolution.value.set(w.map.width,w.map.height),d.uniforms.radius.value=w.radius,s.setRenderTarget(w.map),s.clear(),s.renderBufferDirect(y,null,M,d,x,null)}function S(w,y,M,E){let T=null,C=M.isPointLight===!0?w.customDistanceMaterial:w.customDepthMaterial;if(C!==void 0)T=C;else if(T=M.isPointLight===!0?l:a,s.localClippingEnabled&&y.clipShadows===!0&&Array.isArray(y.clippingPlanes)&&y.clippingPlanes.length!==0||y.displacementMap&&y.displacementScale!==0||y.alphaMap&&y.alphaTest>0||y.map&&y.alphaTest>0||y.alphaToCoverage===!0){let P=T.uuid,I=y.uuid,L=c[P];L===void 0&&(L={},c[P]=L);let F=L[I];F===void 0&&(F=T.clone(),L[I]=F,y.addEventListener("dispose",b)),T=F}if(T.visible=y.visible,T.wireframe=y.wireframe,E===vo?T.side=y.shadowSide!==null?y.shadowSide:y.side:T.side=y.shadowSide!==null?y.shadowSide:f[y.side],T.alphaMap=y.alphaMap,T.alphaTest=y.alphaToCoverage===!0?.5:y.alphaTest,T.map=y.map,T.clipShadows=y.clipShadows,T.clippingPlanes=y.clippingPlanes,T.clipIntersection=y.clipIntersection,T.displacementMap=y.displacementMap,T.displacementScale=y.displacementScale,T.displacementBias=y.displacementBias,T.wireframeLinewidth=y.wireframeLinewidth,T.linewidth=y.linewidth,M.isPointLight===!0&&T.isMeshDistanceMaterial===!0){let P=s.properties.get(T);P.light=M}return T}function _(w,y,M,E,T,C){if(w.visible===!1)return;if(w.layers.test(T)&&(w.isMesh||w.isLine||w.isPoints)&&(w.castShadow||w.receiveShadow&&C===vo)&&(!w.frustumCulled||w.intersectsFrustum(n))){w.modelViewMatrix.multiplyMatrices(M.matrixWorldInverse,w.matrixWorld);let L=t.update(w),F=w.material;if(Array.isArray(F)){let k=L.groups;for(let G=0,X=k.length;G<X;G++){let U=k[G],V=F[U.materialIndex];if(V&&V.visible){let W=S(w,V,E,C);w.onBeforeShadow(s,w,y,M,L,W,U),s.renderBufferDirect(M,null,L,W,w,U),w.onAfterShadow(s,w,y,M,L,W,U)}}}else if(F.visible){let k=S(w,F,E,C);w.onBeforeShadow(s,w,y,M,L,k,null),s.renderBufferDirect(M,null,L,k,w,null),w.onAfterShadow(s,w,y,M,L,k,null)}}let I=w.children;for(let L=0,F=I.length;L<F;L++)_(I[L],y,M,E,T,C)}function b(w){w.target.removeEventListener("dispose",b);for(let M in c){let E=c[M],T=w.target.uuid;T in E&&(E[T].dispose(),delete E[T])}}}function d1(s,t){function e(){let B=!1,Q=new ce,lt=null,pt=new ce(0,0,0,0);return{setMask:function(_t){lt!==_t&&!B&&(s.colorMask(_t,_t,_t,_t),lt=_t)},setLocked:function(_t){B=_t},setClear:function(_t,St,Ht,ct,ne){ne===!0&&(_t*=ct,St*=ct,Ht*=ct),Q.set(_t,St,Ht,ct),pt.equals(Q)===!1&&(s.clearColor(_t,St,Ht,ct),pt.copy(Q))},reset:function(){B=!1,lt=null,pt.set(-1,0,0,0)}}}function n(){let B=!1,Q=!1,lt=null,pt=null,_t=null;return{setReversed:function(St){if(Q!==St){let Ht=t.get("EXT_clip_control");St?Ht.clipControlEXT(Ht.LOWER_LEFT_EXT,Ht.ZERO_TO_ONE_EXT):Ht.clipControlEXT(Ht.LOWER_LEFT_EXT,Ht.NEGATIVE_ONE_TO_ONE_EXT),Q=St;let ct=_t;_t=null,this.setClear(ct)}},getReversed:function(){return Q},setTest:function(St){St?rt(s.DEPTH_TEST):Rt(s.DEPTH_TEST)},setMask:function(St){lt!==St&&!B&&(s.depthMask(St),lt=St)},setFunc:function(St){if(Q&&(St=Qm[St]),pt!==St){switch(St){case nc:s.depthFunc(s.NEVER);break;case ic:s.depthFunc(s.ALWAYS);break;case sc:s.depthFunc(s.LESS);break;case to:s.depthFunc(s.LEQUAL);break;case rc:s.depthFunc(s.EQUAL);break;case oc:s.depthFunc(s.GEQUAL);break;case ac:s.depthFunc(s.GREATER);break;case lc:s.depthFunc(s.NOTEQUAL);break;default:s.depthFunc(s.LEQUAL)}pt=St}},setLocked:function(St){B=St},setClear:function(St){_t!==St&&(_t=St,Q&&(St=1-St),s.clearDepth(St))},reset:function(){B=!1,lt=null,pt=null,_t=null,Q=!1}}}function i(){let B=!1,Q=null,lt=null,pt=null,_t=null,St=null,Ht=null,ct=null,ne=null;return{setTest:function(Nt){B||(Nt?rt(s.STENCIL_TEST):Rt(s.STENCIL_TEST))},setMask:function(Nt){Q!==Nt&&!B&&(s.stencilMask(Nt),Q=Nt)},setFunc:function(Nt,Mt,ie){(lt!==Nt||pt!==Mt||_t!==ie)&&(s.stencilFunc(Nt,Mt,ie),lt=Nt,pt=Mt,_t=ie)},setOp:function(Nt,Mt,ie){(St!==Nt||Ht!==Mt||ct!==ie)&&(s.stencilOp(Nt,Mt,ie),St=Nt,Ht=Mt,ct=ie)},setLocked:function(Nt){B=Nt},setClear:function(Nt){ne!==Nt&&(s.clearStencil(Nt),ne=Nt)},reset:function(){B=!1,Q=null,lt=null,pt=null,_t=null,St=null,Ht=null,ct=null,ne=null}}}let r=new e,o=new n,a=new i,l={},c=new WeakMap,u={},f={},h={},d=new WeakMap,g=[],x=null,p=!1,m=null,v=null,S=null,_=null,b=null,w=null,y=null,M=new Ot(0,0,0),E=0,T=!1,C=null,P=null,I=null,L=null,F=null,k=s.getParameter(s.MAX_COMBINED_TEXTURE_IMAGE_UNITS),G=!1,X=0,U=s.getParameter(s.VERSION);U.indexOf("WebGL")!==-1?(X=parseFloat(/^WebGL (\d)/.exec(U)[1]),G=X>=1):U.indexOf("OpenGL ES")!==-1&&(X=parseFloat(/^OpenGL ES (\d)/.exec(U)[1]),G=X>=2);let V=null,W={},J=s.getParameter(s.SCISSOR_BOX),at=s.getParameter(s.VIEWPORT),Z=new ce().fromArray(J),ut=new ce().fromArray(at);function dt(B,Q,lt,pt){let _t=new Uint8Array(4),St=s.createTexture();s.bindTexture(B,St),s.texParameteri(B,s.TEXTURE_MIN_FILTER,s.NEAREST),s.texParameteri(B,s.TEXTURE_MAG_FILTER,s.NEAREST);for(let Ht=0;Ht<lt;Ht++)B===s.TEXTURE_3D||B===s.TEXTURE_2D_ARRAY?s.texImage3D(Q,0,s.RGBA,1,1,pt,0,s.RGBA,s.UNSIGNED_BYTE,_t):s.texImage2D(Q+Ht,0,s.RGBA,1,1,0,s.RGBA,s.UNSIGNED_BYTE,_t);return St}let Et={};Et[s.TEXTURE_2D]=dt(s.TEXTURE_2D,s.TEXTURE_2D,1),Et[s.TEXTURE_CUBE_MAP]=dt(s.TEXTURE_CUBE_MAP,s.TEXTURE_CUBE_MAP_POSITIVE_X,6),Et[s.TEXTURE_2D_ARRAY]=dt(s.TEXTURE_2D_ARRAY,s.TEXTURE_2D_ARRAY,1,1),Et[s.TEXTURE_3D]=dt(s.TEXTURE_3D,s.TEXTURE_3D,1,1),r.setClear(0,0,0,1),o.setClear(1),a.setClear(0),rt(s.DEPTH_TEST),o.setFunc(to),re(!1),on(of),rt(s.CULL_FACE),Jt(_r);function rt(B){u[B]!==!0&&(s.enable(B),u[B]=!0)}function Rt(B){u[B]!==!1&&(s.disable(B),u[B]=!1)}function Zt(B,Q){return B===s.FRAMEBUFFER?h[s.DRAW_FRAMEBUFFER]===Q&&h[s.READ_FRAMEBUFFER]===Q?!1:(s.bindFramebuffer(s.FRAMEBUFFER,Q),h[s.DRAW_FRAMEBUFFER]=Q,h[s.READ_FRAMEBUFFER]=Q,!0):h[B]===Q?!1:(s.bindFramebuffer(B,Q),h[B]=Q,!0)}function H(B){return B===s.FRAMEBUFFER&&(B=s.DRAW_FRAMEBUFFER),h[B]||null}function st(B,Q){let lt=g,pt=!1;if(B){lt=d.get(Q),lt===void 0&&(lt=[],d.set(Q,lt));let _t=B.textures;if(lt.length!==_t.length||lt[0]!==s.COLOR_ATTACHMENT0){for(let St=0,Ht=_t.length;St<Ht;St++)lt[St]=s.COLOR_ATTACHMENT0+St;lt.length=_t.length,pt=!0}}else lt[0]!==s.BACK&&(lt[0]=s.BACK,pt=!0);pt&&s.drawBuffers(lt)}function At(B){return x!==B?(s.useProgram(B),x=B,!0):!1}let ht={[_s]:s.FUNC_ADD,[Mm]:s.FUNC_SUBTRACT,[bm]:s.FUNC_REVERSE_SUBTRACT};ht[wm]=s.MIN,ht[Tm]=s.MAX;let Vt={[Em]:s.ZERO,[Cc]:s.ONE,[Am]:s.SRC_COLOR,[cf]:s.SRC_ALPHA,[Nm]:s.SRC_ALPHA_SATURATE,[Im]:s.DST_COLOR,[Cm]:s.DST_ALPHA,[Rm]:s.ONE_MINUS_SRC_COLOR,[Oa]:s.ONE_MINUS_SRC_ALPHA,[Lm]:s.ONE_MINUS_DST_COLOR,[Pm]:s.ONE_MINUS_DST_ALPHA,[Dm]:s.CONSTANT_COLOR,[Um]:s.ONE_MINUS_CONSTANT_COLOR,[Fm]:s.CONSTANT_ALPHA,[Bm]:s.ONE_MINUS_CONSTANT_ALPHA};function Jt(B,Q,lt,pt,_t,St,Ht,ct,ne,Nt){if(B===_r){p===!0&&(Rt(s.BLEND),p=!1);return}if(p===!1&&(rt(s.BLEND),p=!0),B!==Rc){if(B!==m||Nt!==T){if((v!==_s||b!==_s)&&(s.blendEquation(s.FUNC_ADD),v=_s,b=_s),Nt)switch(B){case ks:s.blendFuncSeparate(s.ONE,s.ONE_MINUS_SRC_ALPHA,s.ONE,s.ONE_MINUS_SRC_ALPHA);break;case Vs:s.blendFunc(s.ONE,s.ONE);break;case af:s.blendFuncSeparate(s.ZERO,s.ONE_MINUS_SRC_COLOR,s.ZERO,s.ONE);break;case lf:s.blendFuncSeparate(s.DST_COLOR,s.ONE_MINUS_SRC_ALPHA,s.ZERO,s.ONE);break;default:Gt("WebGLState: Invalid blending: ",B);break}else switch(B){case ks:s.blendFuncSeparate(s.SRC_ALPHA,s.ONE_MINUS_SRC_ALPHA,s.ONE,s.ONE_MINUS_SRC_ALPHA);break;case Vs:s.blendFuncSeparate(s.SRC_ALPHA,s.ONE,s.ONE,s.ONE);break;case af:Gt("WebGLState: SubtractiveBlending requires material.premultipliedAlpha = true");break;case lf:Gt("WebGLState: MultiplyBlending requires material.premultipliedAlpha = true");break;default:Gt("WebGLState: Invalid blending: ",B);break}S=null,_=null,w=null,y=null,M.set(0,0,0),E=0,m=B,T=Nt}return}_t=_t||Q,St=St||lt,Ht=Ht||pt,(Q!==v||_t!==b)&&(s.blendEquationSeparate(ht[Q],ht[_t]),v=Q,b=_t),(lt!==S||pt!==_||St!==w||Ht!==y)&&(s.blendFuncSeparate(Vt[lt],Vt[pt],Vt[St],Vt[Ht]),S=lt,_=pt,w=St,y=Ht),(ct.equals(M)===!1||ne!==E)&&(s.blendColor(ct.r,ct.g,ct.b,ne),M.copy(ct),E=ne),m=B,T=!1}function Qt(B,Q){B.side===pe?Rt(s.CULL_FACE):rt(s.CULL_FACE);let lt=B.side===_n;Q&&(lt=!lt),re(lt),B.blending===ks&&B.transparent===!1?Jt(_r):Jt(B.blending,B.blendEquation,B.blendSrc,B.blendDst,B.blendEquationAlpha,B.blendSrcAlpha,B.blendDstAlpha,B.blendColor,B.blendAlpha,B.premultipliedAlpha),o.setFunc(B.depthFunc),o.setTest(B.depthTest),o.setMask(B.depthWrite),r.setMask(B.colorWrite);let pt=B.stencilWrite;a.setTest(pt),pt&&(a.setMask(B.stencilWriteMask),a.setFunc(B.stencilFunc,B.stencilRef,B.stencilFuncMask),a.setOp(B.stencilFail,B.stencilZFail,B.stencilZPass)),Le(B.polygonOffset,B.polygonOffsetFactor,B.polygonOffsetUnits),B.alphaToCoverage===!0?rt(s.SAMPLE_ALPHA_TO_COVERAGE):Rt(s.SAMPLE_ALPHA_TO_COVERAGE)}function re(B){C!==B&&(B?s.frontFace(s.CW):s.frontFace(s.CCW),C=B)}function on(B){B!==vm?(rt(s.CULL_FACE),B!==P&&(B===of?s.cullFace(s.BACK):B===_m?s.cullFace(s.FRONT):s.cullFace(s.FRONT_AND_BACK))):Rt(s.CULL_FACE),P=B}function ze(B){B!==I&&(G&&s.lineWidth(B),I=B)}function Le(B,Q,lt){B?(rt(s.POLYGON_OFFSET_FILL),(L!==Q||F!==lt)&&(L=Q,F=lt,o.getReversed()&&(Q=-Q,lt=-lt),s.polygonOffset(Q,lt))):Rt(s.POLYGON_OFFSET_FILL)}function an(B){B?rt(s.SCISSOR_TEST):Rt(s.SCISSOR_TEST)}function ln(B){B===void 0&&(B=s.TEXTURE0+k-1),V!==B&&(s.activeTexture(B),V=B)}function z(B,Q,lt){lt===void 0&&(V===null?lt=s.TEXTURE0+k-1:lt=V);let pt=W[lt];pt===void 0&&(pt={type:void 0,texture:void 0},W[lt]=pt),(pt.type!==B||pt.texture!==Q)&&(V!==lt&&(s.activeTexture(lt),V=lt),s.bindTexture(B,Q||Et[B]),pt.type=B,pt.texture=Q)}function pn(){let B=W[V];B!==void 0&&B.type!==void 0&&(s.bindTexture(B.type,null),B.type=void 0,B.texture=void 0)}function De(){try{s.compressedTexImage2D(...arguments)}catch(B){Gt("WebGLState:",B)}}function Ue(){try{s.compressedTexImage3D(...arguments)}catch(B){Gt("WebGLState:",B)}}function ft(){try{s.texSubImage2D(...arguments)}catch(B){Gt("WebGLState:",B)}}function Ze(){try{s.texSubImage3D(...arguments)}catch(B){Gt("WebGLState:",B)}}function zt(){try{s.compressedTexSubImage2D(...arguments)}catch(B){Gt("WebGLState:",B)}}function Xt(){try{s.compressedTexSubImage3D(...arguments)}catch(B){Gt("WebGLState:",B)}}function N(){try{s.texStorage2D(...arguments)}catch(B){Gt("WebGLState:",B)}}function A(){try{s.texStorage3D(...arguments)}catch(B){Gt("WebGLState:",B)}}function q(){try{s.texImage2D(...arguments)}catch(B){Gt("WebGLState:",B)}}function ot(){try{s.texImage3D(...arguments)}catch(B){Gt("WebGLState:",B)}}function nt(B){return f[B]!==void 0?f[B]:s.getParameter(B)}function mt(B,Q){f[B]!==Q&&(s.pixelStorei(B,Q),f[B]=Q)}function xt(B){Z.equals(B)===!1&&(s.scissor(B.x,B.y,B.z,B.w),Z.copy(B))}function tt(B){ut.equals(B)===!1&&(s.viewport(B.x,B.y,B.z,B.w),ut.copy(B))}function et(B,Q){let lt=c.get(Q);lt===void 0&&(lt=new WeakMap,c.set(Q,lt));let pt=lt.get(B);pt===void 0&&(pt=s.getUniformBlockIndex(Q,B.name),s.uniformBlockBinding(Q,pt,pt),lt.set(B,pt))}function gt(B,Q,lt){let _t=c.get(Q).get(B);l[_t]!==lt&&(s.bindBufferBase(s.UNIFORM_BUFFER,_t,lt),l[_t]=lt)}function Ct(){s.disable(s.BLEND),s.disable(s.CULL_FACE),s.disable(s.DEPTH_TEST),s.disable(s.POLYGON_OFFSET_FILL),s.disable(s.SCISSOR_TEST),s.disable(s.STENCIL_TEST),s.disable(s.SAMPLE_ALPHA_TO_COVERAGE),s.blendEquation(s.FUNC_ADD),s.blendFunc(s.ONE,s.ZERO),s.blendFuncSeparate(s.ONE,s.ZERO,s.ONE,s.ZERO),s.blendColor(0,0,0,0),s.colorMask(!0,!0,!0,!0),s.clearColor(0,0,0,0),s.depthMask(!0),s.depthFunc(s.LESS),o.setReversed(!1),s.clearDepth(1),s.stencilMask(4294967295),s.stencilFunc(s.ALWAYS,0,4294967295),s.stencilOp(s.KEEP,s.KEEP,s.KEEP),s.clearStencil(0),s.cullFace(s.BACK),s.frontFace(s.CCW),s.polygonOffset(0,0),s.activeTexture(s.TEXTURE0),s.bindFramebuffer(s.FRAMEBUFFER,null),s.bindFramebuffer(s.DRAW_FRAMEBUFFER,null),s.bindFramebuffer(s.READ_FRAMEBUFFER,null),s.useProgram(null),s.lineWidth(1),s.scissor(0,0,s.canvas.width,s.canvas.height),s.viewport(0,0,s.canvas.width,s.canvas.height),s.pixelStorei(s.PACK_ALIGNMENT,4),s.pixelStorei(s.UNPACK_ALIGNMENT,4),s.pixelStorei(s.UNPACK_FLIP_Y_WEBGL,!1),s.pixelStorei(s.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!1),s.pixelStorei(s.UNPACK_COLORSPACE_CONVERSION_WEBGL,s.BROWSER_DEFAULT_WEBGL),s.pixelStorei(s.PACK_ROW_LENGTH,0),s.pixelStorei(s.PACK_SKIP_PIXELS,0),s.pixelStorei(s.PACK_SKIP_ROWS,0),s.pixelStorei(s.UNPACK_ROW_LENGTH,0),s.pixelStorei(s.UNPACK_IMAGE_HEIGHT,0),s.pixelStorei(s.UNPACK_SKIP_PIXELS,0),s.pixelStorei(s.UNPACK_SKIP_ROWS,0),s.pixelStorei(s.UNPACK_SKIP_IMAGES,0),u={},f={},V=null,W={},h={},l={},d=new WeakMap,g=[],x=null,p=!1,m=null,v=null,S=null,_=null,b=null,w=null,y=null,M=new Ot(0,0,0),E=0,T=!1,C=null,P=null,I=null,L=null,F=null,Z.set(0,0,s.canvas.width,s.canvas.height),ut.set(0,0,s.canvas.width,s.canvas.height),r.reset(),o.reset(),a.reset()}return{buffers:{color:r,depth:o,stencil:a},enable:rt,disable:Rt,bindFramebuffer:Zt,getBoundFramebuffer:H,drawBuffers:st,useProgram:At,setBlending:Jt,setMaterial:Qt,setFlipSided:re,setCullFace:on,setLineWidth:ze,setPolygonOffset:Le,setScissorTest:an,activeTexture:ln,bindTexture:z,unbindTexture:pn,compressedTexImage2D:De,compressedTexImage3D:Ue,texImage2D:q,texImage3D:ot,pixelStorei:mt,getParameter:nt,updateUBOMapping:et,uniformBlockBinding:gt,texStorage2D:N,texStorage3D:A,texSubImage2D:ft,texSubImage3D:Ze,compressedTexSubImage2D:zt,compressedTexSubImage3D:Xt,scissor:xt,viewport:tt,reset:Ct}}function p1(s,t,e,n,i,r,o){let a=t.has("WEBGL_multisampled_render_to_texture")?t.get("WEBGL_multisampled_render_to_texture"):null,l=typeof navigator>"u"?!1:/OculusBrowser/g.test(navigator.userAgent),c=new Dt,u=new WeakMap,f=new Set,h,d=new WeakMap,g=new Set,x=new FinalizationRegistry(N=>g.delete(N)),p=!1;try{p=typeof OffscreenCanvas<"u"&&new OffscreenCanvas(1,1).getContext("2d")!==null}catch{}function m(N,A){return p?new OffscreenCanvas(N,A):io("canvas")}function v(N,A,q){let ot=1,nt=Xt(N);if((nt.width>q||nt.height>q)&&(ot=q/Math.max(nt.width,nt.height)),ot<1)if(typeof HTMLImageElement<"u"&&N instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&N instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&N instanceof ImageBitmap||typeof VideoFrame<"u"&&N instanceof VideoFrame){let mt=Math.floor(ot*nt.width),xt=Math.floor(ot*nt.height);h===void 0&&(h=m(mt,xt));let tt=A?m(mt,xt):h;return tt.width=mt,tt.height=xt,tt.getContext("2d").drawImage(N,0,0,mt,xt),Ft("WebGLRenderer: Texture has been resized from ("+nt.width+"x"+nt.height+") to ("+mt+"x"+xt+")."),tt}else return"data"in N&&Ft("WebGLRenderer: Image in DataTexture is too big ("+nt.width+"x"+nt.height+")."),N;return N}function S(N){return N.type===An&&(t.has("OES_texture_float_linear")===!1||t.has("EXT_color_buffer_float")===!1)?!1:N.generateMipmaps}function _(N){s.generateMipmap(N)}function b(N){return N.isWebGLCubeRenderTarget?s.TEXTURE_CUBE_MAP:N.isWebGL3DRenderTarget?s.TEXTURE_3D:N.isWebGLArrayRenderTarget||N.isCompressedArrayTexture?s.TEXTURE_2D_ARRAY:s.TEXTURE_2D}function w(N,A,q,ot,nt,mt=!1){if(N!==null){if(s[N]!==void 0)return s[N];Ft("WebGLRenderer: Attempt to use non-existing WebGL internal format '"+N+"'")}let xt;ot&&(xt=t.get("EXT_texture_norm16"),xt||Ft("WebGLRenderer: Unable to use normalized textures without EXT_texture_norm16 extension"));let tt=A;if(A===s.RED&&(q===s.FLOAT&&(tt=s.R32F),q===s.HALF_FLOAT&&(tt=s.R16F),q===s.UNSIGNED_BYTE&&(tt=s.R8),q===s.UNSIGNED_SHORT&&xt&&(tt=xt.R16_EXT),q===s.SHORT&&xt&&(tt=xt.R16_SNORM_EXT)),A===s.RED_INTEGER&&(q===s.UNSIGNED_BYTE&&(tt=s.R8UI),q===s.UNSIGNED_SHORT&&(tt=s.R16UI),q===s.UNSIGNED_INT&&(tt=s.R32UI),q===s.BYTE&&(tt=s.R8I),q===s.SHORT&&(tt=s.R16I),q===s.INT&&(tt=s.R32I)),A===s.RG&&(q===s.FLOAT&&(tt=s.RG32F),q===s.HALF_FLOAT&&(tt=s.RG16F),q===s.UNSIGNED_BYTE&&(tt=s.RG8),q===s.UNSIGNED_SHORT&&xt&&(tt=xt.RG16_EXT),q===s.SHORT&&xt&&(tt=xt.RG16_SNORM_EXT)),A===s.RG_INTEGER&&(q===s.UNSIGNED_BYTE&&(tt=s.RG8UI),q===s.UNSIGNED_SHORT&&(tt=s.RG16UI),q===s.UNSIGNED_INT&&(tt=s.RG32UI),q===s.BYTE&&(tt=s.RG8I),q===s.SHORT&&(tt=s.RG16I),q===s.INT&&(tt=s.RG32I)),A===s.RGB_INTEGER&&(q===s.UNSIGNED_BYTE&&(tt=s.RGB8UI),q===s.UNSIGNED_SHORT&&(tt=s.RGB16UI),q===s.UNSIGNED_INT&&(tt=s.RGB32UI),q===s.BYTE&&(tt=s.RGB8I),q===s.SHORT&&(tt=s.RGB16I),q===s.INT&&(tt=s.RGB32I)),A===s.RGBA_INTEGER&&(q===s.UNSIGNED_BYTE&&(tt=s.RGBA8UI),q===s.UNSIGNED_SHORT&&(tt=s.RGBA16UI),q===s.UNSIGNED_INT&&(tt=s.RGBA32UI),q===s.BYTE&&(tt=s.RGBA8I),q===s.SHORT&&(tt=s.RGBA16I),q===s.INT&&(tt=s.RGBA32I)),A===s.RGB&&(q===s.UNSIGNED_SHORT&&xt&&(tt=xt.RGB16_EXT),q===s.SHORT&&xt&&(tt=xt.RGB16_SNORM_EXT),q===s.UNSIGNED_INT_5_9_9_9_REV&&(tt=s.RGB9_E5),q===s.UNSIGNED_INT_10F_11F_11F_REV&&(tt=s.R11F_G11F_B10F)),A===s.RGBA){let et=mt?da:oe.getTransfer(nt);q===s.FLOAT&&(tt=s.RGBA32F),q===s.HALF_FLOAT&&(tt=s.RGBA16F),q===s.UNSIGNED_BYTE&&(tt=et===Ae?s.SRGB8_ALPHA8:s.RGBA8),q===s.UNSIGNED_SHORT&&xt&&(tt=xt.RGBA16_EXT),q===s.SHORT&&xt&&(tt=xt.RGBA16_SNORM_EXT),q===s.UNSIGNED_SHORT_4_4_4_4&&(tt=s.RGBA4),q===s.UNSIGNED_SHORT_5_5_5_1&&(tt=s.RGB5_A1)}return(tt===s.R16F||tt===s.R32F||tt===s.RG16F||tt===s.RG32F||tt===s.RGBA16F||tt===s.RGBA32F)&&t.get("EXT_color_buffer_float"),tt}function y(N,A){let q;return N?A===null||A===Li||A===Sr?q=s.DEPTH24_STENCIL8:A===An?q=s.DEPTH32F_STENCIL8:A===So&&(q=s.DEPTH24_STENCIL8,Ft("DepthTexture: 16 bit depth attachment is not supported with stencil. Using 24-bit attachment.")):A===null||A===Li||A===Sr?q=s.DEPTH_COMPONENT24:A===An?q=s.DEPTH_COMPONENT32F:A===So&&(q=s.DEPTH_COMPONENT16),q}function M(N,A){return S(N)===!0||N.isFramebufferTexture&&N.minFilter!==Ve&&N.minFilter!==cn?Math.log2(Math.max(A.width,A.height))+1:N.mipmaps.length>0?N.mipmaps.length:N.isCompressedTexture&&Array.isArray(N.image)?A.mipmaps.length:1}function E(N){let A=new WeakRef(N);n.get(N).__ref=A,g.add(A),x.register(N,A,A)}function T(N){let A=n.get(N).__ref;A!==void 0&&(g.delete(A),x.unregister(A))}function C(N){I(N.target)}function P(N){L(N.target)}function I(N){N.removeEventListener("dispose",C),T(N),k(N),N.isVideoTexture&&u.delete(N),N.isHTMLTexture&&f.delete(N)}function L(N){N.removeEventListener("dispose",P),T(N),X(N)}function F(){for(let N of g){let A=N.deref();A!==void 0&&(A.isRenderTarget===!0?L(A):I(A))}g.clear(),f.clear()}function k(N){let A=n.get(N);if(A.__webglInit===void 0)return;let q=N.source,ot=d.get(q);if(ot){let nt=ot[A.__cacheKey];nt.usedTimes--,nt.usedTimes===0&&G(N),Object.keys(ot).length===0&&d.delete(q)}n.remove(N)}function G(N){let A=n.get(N);s.deleteTexture(A.__webglTexture);let q=N.source,ot=d.get(q);delete ot[A.__cacheKey],o.memory.textures--}function X(N){let A=n.get(N);A.__depthDisposeCallback&&A.__depthDisposeCallback();let q=N.depthTexture;if(q&&q.renderTarget===N&&I(q),N.isWebGLCubeRenderTarget)for(let nt=0;nt<6;nt++){if(Array.isArray(A.__webglFramebuffer[nt]))for(let mt=0;mt<A.__webglFramebuffer[nt].length;mt++)s.deleteFramebuffer(A.__webglFramebuffer[nt][mt]);else s.deleteFramebuffer(A.__webglFramebuffer[nt]);A.__webglDepthbuffer&&s.deleteRenderbuffer(A.__webglDepthbuffer[nt])}else{if(Array.isArray(A.__webglFramebuffer))for(let nt=0;nt<A.__webglFramebuffer.length;nt++)s.deleteFramebuffer(A.__webglFramebuffer[nt]);else s.deleteFramebuffer(A.__webglFramebuffer);if(A.__webglDepthbuffer&&s.deleteRenderbuffer(A.__webglDepthbuffer),A.__webglMultisampledFramebuffer&&s.deleteFramebuffer(A.__webglMultisampledFramebuffer),A.__webglColorRenderbuffer)for(let nt=0;nt<A.__webglColorRenderbuffer.length;nt++)A.__webglColorRenderbuffer[nt]&&s.deleteRenderbuffer(A.__webglColorRenderbuffer[nt]);A.__webglDepthRenderbuffer&&s.deleteRenderbuffer(A.__webglDepthRenderbuffer)}let ot=N.textures;for(let nt=0,mt=ot.length;nt<mt;nt++){let xt=n.get(ot[nt]);xt.__webglTexture&&(s.deleteTexture(xt.__webglTexture),o.memory.textures--),n.remove(ot[nt])}n.remove(N)}let U=0;function V(){U=0}function W(){return U}function J(N){U=N}function at(){let N=U;return N>=i.maxTextures&&Ft("WebGLTextures: Trying to use "+(N+1)+" texture units while this GPU supports only "+i.maxTextures),U+=1,N}function Z(N){let A=[];return A.push(N.wrapS),A.push(N.wrapT),A.push(N.wrapR||0),A.push(N.magFilter),A.push(N.minFilter),A.push(N.anisotropy),A.push(N.internalFormat),A.push(N.format),A.push(N.type),A.push(N.generateMipmaps),A.push(N.mipmapsAutoUpdate),A.push(N.premultiplyAlpha),A.push(N.flipY),A.push(N.unpackAlignment),A.push(N.colorSpace),A.join()}function ut(N,A){let q=n.get(N);if(N.isVideoTexture&&Ze(N),N.isRenderTargetTexture===!1&&N.isExternalTexture!==!0&&N.version>0&&q.__version!==N.version){let ot=N.image;if(ot===null)Ft("WebGLRenderer: Texture marked for update but no image data found.");else if(ot.complete===!1)Ft("WebGLRenderer: Texture marked for update but image is incomplete");else{Jt(q,N,A);return}}else N.isExternalTexture&&(q.__webglTexture=N.sourceTexture?N.sourceTexture:null);e.bindTexture(s.TEXTURE_2D,q.__webglTexture,s.TEXTURE0+A)}function dt(N,A){let q=n.get(N);if(N.isRenderTargetTexture===!1&&N.version>0&&q.__version!==N.version){Jt(q,N,A);return}else N.isExternalTexture&&(q.__webglTexture=N.sourceTexture?N.sourceTexture:null);e.bindTexture(s.TEXTURE_2D_ARRAY,q.__webglTexture,s.TEXTURE0+A)}function Et(N,A){let q=n.get(N);if(N.isRenderTargetTexture===!1&&N.version>0&&q.__version!==N.version){Jt(q,N,A);return}e.bindTexture(s.TEXTURE_3D,q.__webglTexture,s.TEXTURE0+A)}function rt(N,A){let q=n.get(N);if(N.version>0&&q.__version!==N.version){Qt(q,N,A);return}e.bindTexture(s.TEXTURE_CUBE_MAP,q.__webglTexture,s.TEXTURE0+A)}let Rt={[vn]:s.REPEAT,[vi]:s.CLAMP_TO_EDGE,[eo]:s.MIRRORED_REPEAT},Zt={[Ve]:s.NEAREST,[_o]:s.NEAREST_MIPMAP_NEAREST,[Va]:s.NEAREST_MIPMAP_LINEAR,[cn]:s.LINEAR,[Pc]:s.LINEAR_MIPMAP_NEAREST,[ni]:s.LINEAR_MIPMAP_LINEAR},H={[Xm]:s.NEVER,[Rf]:s.ALWAYS,[qm]:s.LESS,[Ef]:s.LEQUAL,[Ym]:s.EQUAL,[Af]:s.GEQUAL,[Km]:s.GREATER,[Zm]:s.NOTEQUAL};function st(N,A){let q=A.magFilter,ot=A.minFilter;if(A.type===An&&A.format!==Hi&&A.format!==Ki&&t.has("OES_texture_float_linear")===!1&&((q!==Ve||ot!==Ve&&ot!==_o)&&Si("WebGLRenderer: Unable to use linear filtering with floating point textures. OES_texture_float_linear not supported on this device. Falling back to nearest filtering."),q=Ve,ot=ot!==Ve&&ot!==cn&&A.mipmaps.length>0?_o:Ve),s.texParameteri(N,s.TEXTURE_WRAP_S,Rt[A.wrapS]),s.texParameteri(N,s.TEXTURE_WRAP_T,Rt[A.wrapT]),(N===s.TEXTURE_3D||N===s.TEXTURE_2D_ARRAY)&&s.texParameteri(N,s.TEXTURE_WRAP_R,Rt[A.wrapR]),s.texParameteri(N,s.TEXTURE_MAG_FILTER,Zt[q]),s.texParameteri(N,s.TEXTURE_MIN_FILTER,Zt[ot]),A.compareFunction&&(s.texParameteri(N,s.TEXTURE_COMPARE_MODE,s.COMPARE_REF_TO_TEXTURE),s.texParameteri(N,s.TEXTURE_COMPARE_FUNC,H[A.compareFunction])),t.has("EXT_texture_filter_anisotropic")===!0){if(A.magFilter===Ve||A.minFilter!==Va&&A.minFilter!==ni||A.type===An&&t.has("OES_texture_float_linear")===!1)return;if(A.anisotropy>1||n.get(A).__currentAnisotropy){let nt=t.get("EXT_texture_filter_anisotropic");s.texParameterf(N,nt.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(A.anisotropy,i.getMaxAnisotropy())),n.get(A).__currentAnisotropy=A.anisotropy}}}function At(N,A){let q=!1;N.__webglInit===void 0&&(N.__webglInit=!0,A.addEventListener("dispose",C),E(A));let ot=A.source,nt=d.get(ot);nt===void 0&&(nt={},d.set(ot,nt));let mt=Z(A);if(mt!==N.__cacheKey){nt[mt]===void 0&&(nt[mt]={texture:s.createTexture(),usedTimes:0},o.memory.textures++,q=!0),nt[mt].usedTimes++;let xt=nt[N.__cacheKey];xt!==void 0&&(nt[N.__cacheKey].usedTimes--,xt.usedTimes===0&&G(A)),N.__cacheKey=mt,N.__webglTexture=nt[mt].texture}return q}function ht(N,A,q){return Math.floor(Math.floor(N/q)/A)}function Vt(N,A,q,ot){let mt=N.updateRanges;if(mt.length===0)e.texSubImage2D(s.TEXTURE_2D,0,0,0,A.width,A.height,q,ot,A.data);else{mt.sort((Ct,B)=>Ct.start-B.start);let xt=0;for(let Ct=1;Ct<mt.length;Ct++){let B=mt[xt],Q=mt[Ct],lt=B.start+B.count,pt=ht(Q.start,A.width,4),_t=ht(B.start,A.width,4);Q.start<=lt+1&&pt===_t&&ht(Q.start+Q.count-1,A.width,4)===pt?B.count=Math.max(B.count,Q.start+Q.count-B.start):(++xt,mt[xt]=Q)}mt.length=xt+1;let tt=e.getParameter(s.UNPACK_ROW_LENGTH),et=e.getParameter(s.UNPACK_SKIP_PIXELS),gt=e.getParameter(s.UNPACK_SKIP_ROWS);e.pixelStorei(s.UNPACK_ROW_LENGTH,A.width);for(let Ct=0,B=mt.length;Ct<B;Ct++){let Q=mt[Ct],lt=Math.floor(Q.start/4),pt=Math.ceil(Q.count/4),_t=lt%A.width,St=Math.floor(lt/A.width),Ht=pt,ct=1;e.pixelStorei(s.UNPACK_SKIP_PIXELS,_t),e.pixelStorei(s.UNPACK_SKIP_ROWS,St),e.texSubImage2D(s.TEXTURE_2D,0,_t,St,Ht,ct,q,ot,A.data)}N.clearUpdateRanges(),e.pixelStorei(s.UNPACK_ROW_LENGTH,tt),e.pixelStorei(s.UNPACK_SKIP_PIXELS,et),e.pixelStorei(s.UNPACK_SKIP_ROWS,gt)}}function Jt(N,A,q){let ot=s.TEXTURE_2D;(A.isDataArrayTexture||A.isCompressedArrayTexture)&&(ot=s.TEXTURE_2D_ARRAY),A.isData3DTexture&&(ot=s.TEXTURE_3D);let nt=At(N,A),mt=A.source;e.bindTexture(ot,N.__webglTexture,s.TEXTURE0+q);let xt=n.get(mt);if(mt.version!==xt.__version||nt===!0){if(e.activeTexture(s.TEXTURE0+q),(typeof ImageBitmap<"u"&&A.image instanceof ImageBitmap)===!1){let ct=oe.getPrimaries(oe.workingColorSpace),ne=A.colorSpace===Kn?null:oe.getPrimaries(A.colorSpace),Nt=A.colorSpace===Kn||ct===ne?s.NONE:s.BROWSER_DEFAULT_WEBGL;e.pixelStorei(s.UNPACK_FLIP_Y_WEBGL,A.flipY),e.pixelStorei(s.UNPACK_PREMULTIPLY_ALPHA_WEBGL,A.premultiplyAlpha),e.pixelStorei(s.UNPACK_COLORSPACE_CONVERSION_WEBGL,Nt)}e.pixelStorei(s.UNPACK_ALIGNMENT,A.unpackAlignment);let et=v(A.image,!1,i.maxTextureSize);et=zt(A,et);let gt=r.convert(A.format,A.colorSpace),Ct=r.convert(A.type),B=w(A.internalFormat,gt,Ct,A.normalized,A.colorSpace,A.isVideoTexture);st(ot,A);let Q,lt=A.mipmaps,pt=A.isVideoTexture!==!0,_t=xt.__version===void 0||nt===!0,St=mt.dataReady,Ht=M(A,et);if(A.isDepthTexture)B=y(A.format===Ki,A.type),_t&&(pt?e.texStorage2D(s.TEXTURE_2D,1,B,et.width,et.height):e.texImage2D(s.TEXTURE_2D,0,B,et.width,et.height,0,gt,Ct,null));else if(A.isDataTexture)if(lt.length>0){pt&&_t&&e.texStorage2D(s.TEXTURE_2D,Ht,B,lt[0].width,lt[0].height);for(let ct=0,ne=lt.length;ct<ne;ct++)Q=lt[ct],pt?St&&e.texSubImage2D(s.TEXTURE_2D,ct,0,0,Q.width,Q.height,gt,Ct,Q.data):e.texImage2D(s.TEXTURE_2D,ct,B,Q.width,Q.height,0,gt,Ct,Q.data);A.generateMipmaps=!1}else pt?(_t&&e.texStorage2D(s.TEXTURE_2D,Ht,B,et.width,et.height),St&&Vt(A,et,gt,Ct)):e.texImage2D(s.TEXTURE_2D,0,B,et.width,et.height,0,gt,Ct,et.data);else if(A.isCompressedTexture)if(A.isCompressedArrayTexture){pt&&_t&&e.texStorage3D(s.TEXTURE_2D_ARRAY,Ht,B,lt[0].width,lt[0].height,et.depth);for(let ct=0,ne=lt.length;ct<ne;ct++)if(Q=lt[ct],A.format!==ii)if(gt!==null)if(pt){if(St)if(A.layerUpdates.size>0){let Nt=Bf(Q.width,Q.height,A.format,A.type);for(let Mt of A.layerUpdates){let ie=Q.data.subarray(Mt*Nt/Q.data.BYTES_PER_ELEMENT,(Mt+1)*Nt/Q.data.BYTES_PER_ELEMENT);e.compressedTexSubImage3D(s.TEXTURE_2D_ARRAY,ct,0,0,Mt,Q.width,Q.height,1,gt,ie)}}else e.compressedTexSubImage3D(s.TEXTURE_2D_ARRAY,ct,0,0,0,Q.width,Q.height,et.depth,gt,Q.data)}else e.compressedTexImage3D(s.TEXTURE_2D_ARRAY,ct,B,Q.width,Q.height,et.depth,0,Q.data,0,0);else Ft("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()");else pt?St&&e.texSubImage3D(s.TEXTURE_2D_ARRAY,ct,0,0,0,Q.width,Q.height,et.depth,gt,Ct,Q.data):e.texImage3D(s.TEXTURE_2D_ARRAY,ct,B,Q.width,Q.height,et.depth,0,gt,Ct,Q.data);A.layerUpdates.size>0&&A.clearLayerUpdates()}else{pt&&_t&&e.texStorage2D(s.TEXTURE_2D,Ht,B,lt[0].width,lt[0].height);for(let ct=0,ne=lt.length;ct<ne;ct++)Q=lt[ct],A.format!==ii?gt!==null?pt?St&&e.compressedTexSubImage2D(s.TEXTURE_2D,ct,0,0,Q.width,Q.height,gt,Q.data):e.compressedTexImage2D(s.TEXTURE_2D,ct,B,Q.width,Q.height,0,Q.data):Ft("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):pt?St&&e.texSubImage2D(s.TEXTURE_2D,ct,0,0,Q.width,Q.height,gt,Ct,Q.data):e.texImage2D(s.TEXTURE_2D,ct,B,Q.width,Q.height,0,gt,Ct,Q.data)}else if(A.isDataArrayTexture)if(pt){if(_t&&e.texStorage3D(s.TEXTURE_2D_ARRAY,Ht,B,et.width,et.height,et.depth),St)if(A.layerUpdates.size>0){let ct=Bf(et.width,et.height,A.format,A.type);for(let ne of A.layerUpdates){let Nt=et.data.subarray(ne*ct/et.data.BYTES_PER_ELEMENT,(ne+1)*ct/et.data.BYTES_PER_ELEMENT);e.texSubImage3D(s.TEXTURE_2D_ARRAY,0,0,0,ne,et.width,et.height,1,gt,Ct,Nt)}A.clearLayerUpdates()}else e.texSubImage3D(s.TEXTURE_2D_ARRAY,0,0,0,0,et.width,et.height,et.depth,gt,Ct,et.data)}else e.texImage3D(s.TEXTURE_2D_ARRAY,0,B,et.width,et.height,et.depth,0,gt,Ct,et.data);else if(A.isData3DTexture)pt?(_t&&e.texStorage3D(s.TEXTURE_3D,Ht,B,et.width,et.height,et.depth),St&&e.texSubImage3D(s.TEXTURE_3D,0,0,0,0,et.width,et.height,et.depth,gt,Ct,et.data)):e.texImage3D(s.TEXTURE_3D,0,B,et.width,et.height,et.depth,0,gt,Ct,et.data);else if(A.isFramebufferTexture){if(_t)if(pt)e.texStorage2D(s.TEXTURE_2D,Ht,B,et.width,et.height);else{let ct=et.width,ne=et.height;for(let Nt=0;Nt<Ht;Nt++)e.texImage2D(s.TEXTURE_2D,Nt,B,ct,ne,0,gt,Ct,null),ct>>=1,ne>>=1}}else if(A.isHTMLTexture){if(typeof s.texElementSubImage2D=="function"){let ct=s.canvas;if(ct.getAttribute("content")!=="drawable"&&ct.setAttribute("content","drawable"),et.hasAttribute("drawable")||et.setAttribute("drawable",""),et.parentNode!==ct){ct.appendChild(et),f.add(A),ct.onpaint=ie=>{let fn=ie.changedElements;for(let Ei of f)fn.includes(Ei.image)&&(Ei.needsUpdate=!0)},ct.requestPaint();return}let ne;try{ne=ct.getElementImageDefaultSize(et)}catch(ie){if(ie.name!=="InvalidStateError")throw ie;ct.requestPaint();return}let Nt=Math.ceil(ne.width),Mt=Math.ceil(ne.height);if(Nt===0||Mt===0)return;(_t||N.__width!==Nt||N.__height!==Mt)&&(e.texImage2D(s.TEXTURE_2D,0,s.RGBA8,Nt,Mt,0,s.RGBA,s.UNSIGNED_BYTE,null),N.__width=Nt,N.__height=Mt),s.texElementSubImage2D(s.TEXTURE_2D,0,0,0,et,{width:Nt,height:Mt}),s.texParameteri(s.TEXTURE_2D,s.TEXTURE_MIN_FILTER,s.LINEAR),s.texParameteri(s.TEXTURE_2D,s.TEXTURE_WRAP_S,s.CLAMP_TO_EDGE),s.texParameteri(s.TEXTURE_2D,s.TEXTURE_WRAP_T,s.CLAMP_TO_EDGE)}}else if(lt.length>0){if(pt&&_t){let ct=Xt(lt[0]);e.texStorage2D(s.TEXTURE_2D,Ht,B,ct.width,ct.height)}for(let ct=0,ne=lt.length;ct<ne;ct++)Q=lt[ct],pt?St&&e.texSubImage2D(s.TEXTURE_2D,ct,0,0,gt,Ct,Q):e.texImage2D(s.TEXTURE_2D,ct,B,gt,Ct,Q);A.generateMipmaps=!1}else if(pt){if(_t){let ct=Xt(et);e.texStorage2D(s.TEXTURE_2D,Ht,B,ct.width,ct.height)}St&&e.texSubImage2D(s.TEXTURE_2D,0,0,0,gt,Ct,et)}else e.texImage2D(s.TEXTURE_2D,0,B,gt,Ct,et);S(A)&&A.mipmapsAutoUpdate===!0&&_(ot),xt.__version=mt.version,A.onUpdate&&A.onUpdate(A)}N.__version=A.version}function Qt(N,A,q){if(A.image.length!==6)return;let ot=At(N,A),nt=A.source;e.bindTexture(s.TEXTURE_CUBE_MAP,N.__webglTexture,s.TEXTURE0+q);let mt=n.get(nt);if(nt.version!==mt.__version||ot===!0){e.activeTexture(s.TEXTURE0+q);let xt=oe.getPrimaries(oe.workingColorSpace),tt=A.colorSpace===Kn?null:oe.getPrimaries(A.colorSpace),et=A.colorSpace===Kn||xt===tt?s.NONE:s.BROWSER_DEFAULT_WEBGL;e.pixelStorei(s.UNPACK_FLIP_Y_WEBGL,A.flipY),e.pixelStorei(s.UNPACK_PREMULTIPLY_ALPHA_WEBGL,A.premultiplyAlpha),e.pixelStorei(s.UNPACK_ALIGNMENT,A.unpackAlignment),e.pixelStorei(s.UNPACK_COLORSPACE_CONVERSION_WEBGL,et);let gt=A.isCompressedTexture||A.image[0].isCompressedTexture,Ct=A.image[0]&&A.image[0].isDataTexture,B=[];for(let Mt=0;Mt<6;Mt++)!gt&&!Ct?B[Mt]=v(A.image[Mt],!0,i.maxCubemapSize):B[Mt]=Ct?A.image[Mt].image:A.image[Mt],B[Mt]=zt(A,B[Mt]);let Q=B[0],lt=r.convert(A.format,A.colorSpace),pt=r.convert(A.type),_t=w(A.internalFormat,lt,pt,A.normalized,A.colorSpace),St=A.isVideoTexture!==!0,Ht=mt.__version===void 0||ot===!0,ct=nt.dataReady,ne=M(A,Q);st(s.TEXTURE_CUBE_MAP,A);let Nt;if(A.isDepthTexture){if(_t=y(A.format===Ki,A.type),Ht)if(St)e.texStorage2D(s.TEXTURE_CUBE_MAP,1,_t,Q.width,Q.height);else for(let Mt=0;Mt<6;Mt++)e.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Mt,0,_t,Q.width,Q.height,0,lt,pt,null)}else if(gt){St&&Ht&&e.texStorage2D(s.TEXTURE_CUBE_MAP,ne,_t,Q.width,Q.height);for(let Mt=0;Mt<6;Mt++){Nt=B[Mt].mipmaps;for(let ie=0;ie<Nt.length;ie++){let fn=Nt[ie];A.format!==ii?lt!==null?St?ct&&e.compressedTexSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Mt,ie,0,0,fn.width,fn.height,lt,fn.data):e.compressedTexImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Mt,ie,_t,fn.width,fn.height,0,fn.data):Ft("WebGLRenderer: Attempt to load unsupported compressed texture format in .setTextureCube()"):St?ct&&e.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Mt,ie,0,0,fn.width,fn.height,lt,pt,fn.data):e.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Mt,ie,_t,fn.width,fn.height,0,lt,pt,fn.data)}}}else{if(Nt=A.mipmaps,St&&Ht){Nt.length>0&&ne++;let Mt=Xt(B[0]);e.texStorage2D(s.TEXTURE_CUBE_MAP,ne,_t,Mt.width,Mt.height)}for(let Mt=0;Mt<6;Mt++)if(Ct){St?ct&&e.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Mt,0,0,0,B[Mt].width,B[Mt].height,lt,pt,B[Mt].data):e.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Mt,0,_t,B[Mt].width,B[Mt].height,0,lt,pt,B[Mt].data);for(let ie=0;ie<Nt.length;ie++){let Ei=Nt[ie].image[Mt].image;St?ct&&e.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Mt,ie+1,0,0,Ei.width,Ei.height,lt,pt,Ei.data):e.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Mt,ie+1,_t,Ei.width,Ei.height,0,lt,pt,Ei.data)}}else{St?ct&&e.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Mt,0,0,0,lt,pt,B[Mt]):e.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Mt,0,_t,lt,pt,B[Mt]);for(let ie=0;ie<Nt.length;ie++){let fn=Nt[ie];St?ct&&e.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Mt,ie+1,0,0,lt,pt,fn.image[Mt]):e.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Mt,ie+1,_t,lt,pt,fn.image[Mt])}}}S(A)&&A.mipmapsAutoUpdate===!0&&_(s.TEXTURE_CUBE_MAP),mt.__version=nt.version,A.onUpdate&&A.onUpdate(A)}N.__version=A.version}function re(N,A,q,ot,nt,mt){let xt=r.convert(q.format,q.colorSpace),tt=r.convert(q.type),et=w(q.internalFormat,xt,tt,q.normalized,q.colorSpace),gt=n.get(A),Ct=n.get(q);if(Ct.__renderTarget=A,!gt.__hasExternalTextures){let B=Math.max(1,A.width>>mt),Q=Math.max(1,A.height>>mt);nt===s.TEXTURE_3D||nt===s.TEXTURE_2D_ARRAY?e.texImage3D(nt,mt,et,B,Q,A.depth,0,xt,tt,null):e.texImage2D(nt,mt,et,B,Q,0,xt,tt,null)}e.bindFramebuffer(s.FRAMEBUFFER,N),ft(A)?a.framebufferTexture2DMultisampleEXT(s.FRAMEBUFFER,ot,nt,Ct.__webglTexture,0,Ue(A)):(nt===s.TEXTURE_2D||nt>=s.TEXTURE_CUBE_MAP_POSITIVE_X&&nt<=s.TEXTURE_CUBE_MAP_NEGATIVE_Z)&&s.framebufferTexture2D(s.FRAMEBUFFER,ot,nt,Ct.__webglTexture,mt),e.bindFramebuffer(s.FRAMEBUFFER,null)}function on(N,A,q){if(s.bindRenderbuffer(s.RENDERBUFFER,N),A.depthBuffer){let ot=A.depthTexture,nt=ot&&ot.isDepthTexture?ot.type:null,mt=y(A.stencilBuffer,nt),xt=A.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT;ft(A)?a.renderbufferStorageMultisampleEXT(s.RENDERBUFFER,Ue(A),mt,A.width,A.height):q?s.renderbufferStorageMultisample(s.RENDERBUFFER,Ue(A),mt,A.width,A.height):s.renderbufferStorage(s.RENDERBUFFER,mt,A.width,A.height),s.framebufferRenderbuffer(s.FRAMEBUFFER,xt,s.RENDERBUFFER,N)}else{let ot=A.textures;for(let nt=0;nt<ot.length;nt++){let mt=ot[nt],xt=r.convert(mt.format,mt.colorSpace),tt=r.convert(mt.type),et=w(mt.internalFormat,xt,tt,mt.normalized,mt.colorSpace);ft(A)?a.renderbufferStorageMultisampleEXT(s.RENDERBUFFER,Ue(A),et,A.width,A.height):q?s.renderbufferStorageMultisample(s.RENDERBUFFER,Ue(A),et,A.width,A.height):s.renderbufferStorage(s.RENDERBUFFER,et,A.width,A.height)}}s.bindRenderbuffer(s.RENDERBUFFER,null)}function ze(N,A,q){let ot=A.isWebGLCubeRenderTarget===!0;if(e.bindFramebuffer(s.FRAMEBUFFER,N),!(A.depthTexture&&A.depthTexture.isDepthTexture))throw new Error("THREE.WebGLTextures: renderTarget.depthTexture must be an instance of THREE.DepthTexture.");let nt=n.get(A.depthTexture);nt.__renderTarget=A;let mt=ot?A.depthTexture.image[0]:A.depthTexture.image;(!nt.__webglTexture||mt.width!==A.width||mt.height!==A.height)&&(mt.width=A.width,mt.height=A.height,A.depthTexture.needsUpdate=!0),ot?rt(A.depthTexture,0):ut(A.depthTexture,0);let xt=nt.__webglTexture,tt=Ue(A),et=ot?s.TEXTURE_CUBE_MAP_POSITIVE_X+q:s.TEXTURE_2D,gt=A.depthTexture.format===Ki?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT;if(A.depthTexture.format===Hi)ft(A)?a.framebufferTexture2DMultisampleEXT(s.FRAMEBUFFER,gt,et,xt,0,tt):s.framebufferTexture2D(s.FRAMEBUFFER,gt,et,xt,0);else if(A.depthTexture.format===Ki)ft(A)?a.framebufferTexture2DMultisampleEXT(s.FRAMEBUFFER,gt,et,xt,0,tt):s.framebufferTexture2D(s.FRAMEBUFFER,gt,et,xt,0);else throw new Error("THREE.WebGLTextures: Unknown depthTexture format.")}function Le(N){let A=n.get(N),q=N.isWebGLCubeRenderTarget===!0;if(A.__boundDepthTexture!==N.depthTexture){let ot=N.depthTexture;if(A.__depthDisposeCallback&&A.__depthDisposeCallback(),ot){let nt=()=>{delete A.__boundDepthTexture,delete A.__depthDisposeCallback,ot.removeEventListener("dispose",nt)};ot.addEventListener("dispose",nt),A.__depthDisposeCallback=nt}A.__boundDepthTexture=ot}if(N.depthTexture&&!A.__autoAllocateDepthBuffer)if(q)for(let ot=0;ot<6;ot++)ze(A.__webglFramebuffer[ot],N,ot);else N.texture.mipmaps.length>0?ze(A.__webglFramebuffer[0],N,0):ze(A.__webglFramebuffer,N,0);else if(q){A.__webglDepthbuffer=[];for(let ot=0;ot<6;ot++)if(e.bindFramebuffer(s.FRAMEBUFFER,A.__webglFramebuffer[ot]),A.__webglDepthbuffer[ot]===void 0)A.__webglDepthbuffer[ot]=s.createRenderbuffer(),on(A.__webglDepthbuffer[ot],N,!1);else{let nt=N.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT,mt=A.__webglDepthbuffer[ot];s.bindRenderbuffer(s.RENDERBUFFER,mt),s.framebufferRenderbuffer(s.FRAMEBUFFER,nt,s.RENDERBUFFER,mt)}}else if(N.texture.mipmaps.length>0?e.bindFramebuffer(s.FRAMEBUFFER,A.__webglFramebuffer[0]):e.bindFramebuffer(s.FRAMEBUFFER,A.__webglFramebuffer),A.__webglDepthbuffer===void 0)A.__webglDepthbuffer=s.createRenderbuffer(),on(A.__webglDepthbuffer,N,!1);else{let nt=N.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT,mt=A.__webglDepthbuffer;s.bindRenderbuffer(s.RENDERBUFFER,mt),s.framebufferRenderbuffer(s.FRAMEBUFFER,nt,s.RENDERBUFFER,mt)}e.bindFramebuffer(s.FRAMEBUFFER,null)}function an(N,A,q){let ot=n.get(N);A!==void 0&&re(ot.__webglFramebuffer,N,N.texture,s.COLOR_ATTACHMENT0,s.TEXTURE_2D,0),q!==void 0&&Le(N)}function ln(N){let A=N.texture,q=n.get(N),ot=n.get(A);N.addEventListener("dispose",P),E(N);let nt=N.textures,mt=N.isWebGLCubeRenderTarget===!0,xt=nt.length>1;if(xt||(ot.__webglTexture===void 0&&(ot.__webglTexture=s.createTexture()),ot.__version=A.version,o.memory.textures++),mt){q.__webglFramebuffer=[];for(let tt=0;tt<6;tt++)if(A.mipmaps.length>0){q.__webglFramebuffer[tt]=[];for(let et=0;et<A.mipmaps.length;et++)q.__webglFramebuffer[tt][et]=s.createFramebuffer()}else q.__webglFramebuffer[tt]=s.createFramebuffer()}else{if(A.mipmaps.length>0){q.__webglFramebuffer=[];for(let tt=0;tt<A.mipmaps.length;tt++)q.__webglFramebuffer[tt]=s.createFramebuffer()}else q.__webglFramebuffer=s.createFramebuffer();if(xt)for(let tt=0,et=nt.length;tt<et;tt++){let gt=n.get(nt[tt]);gt.__webglTexture===void 0&&(gt.__webglTexture=s.createTexture(),o.memory.textures++)}if(N.samples>0&&ft(N)===!1){q.__webglMultisampledFramebuffer=s.createFramebuffer(),q.__webglColorRenderbuffer=[],e.bindFramebuffer(s.FRAMEBUFFER,q.__webglMultisampledFramebuffer);for(let tt=0;tt<nt.length;tt++){let et=nt[tt];q.__webglColorRenderbuffer[tt]=s.createRenderbuffer(),s.bindRenderbuffer(s.RENDERBUFFER,q.__webglColorRenderbuffer[tt]);let gt=r.convert(et.format,et.colorSpace),Ct=r.convert(et.type),B=w(et.internalFormat,gt,Ct,et.normalized,et.colorSpace,N.isXRRenderTarget===!0),Q=Ue(N);s.renderbufferStorageMultisample(s.RENDERBUFFER,Q,B,N.width,N.height),s.framebufferRenderbuffer(s.FRAMEBUFFER,s.COLOR_ATTACHMENT0+tt,s.RENDERBUFFER,q.__webglColorRenderbuffer[tt])}s.bindRenderbuffer(s.RENDERBUFFER,null),N.depthBuffer&&(q.__webglDepthRenderbuffer=s.createRenderbuffer(),on(q.__webglDepthRenderbuffer,N,!0)),e.bindFramebuffer(s.FRAMEBUFFER,null)}}if(mt){e.bindTexture(s.TEXTURE_CUBE_MAP,ot.__webglTexture),st(s.TEXTURE_CUBE_MAP,A);for(let tt=0;tt<6;tt++)if(A.mipmaps.length>0)for(let et=0;et<A.mipmaps.length;et++)re(q.__webglFramebuffer[tt][et],N,A,s.COLOR_ATTACHMENT0,s.TEXTURE_CUBE_MAP_POSITIVE_X+tt,et);else re(q.__webglFramebuffer[tt],N,A,s.COLOR_ATTACHMENT0,s.TEXTURE_CUBE_MAP_POSITIVE_X+tt,0);S(A)?_(s.TEXTURE_CUBE_MAP):A.mipmaps.length>0&&s.texParameteri(s.TEXTURE_CUBE_MAP,s.TEXTURE_MAX_LEVEL,A.mipmaps.length-1),e.unbindTexture()}else if(xt){for(let tt=0,et=nt.length;tt<et;tt++){let gt=nt[tt],Ct=n.get(gt),B=s.TEXTURE_2D;(N.isWebGL3DRenderTarget||N.isWebGLArrayRenderTarget)&&(B=N.isWebGL3DRenderTarget?s.TEXTURE_3D:s.TEXTURE_2D_ARRAY),e.bindTexture(B,Ct.__webglTexture),st(B,gt),re(q.__webglFramebuffer,N,gt,s.COLOR_ATTACHMENT0+tt,B,0),S(gt)&&_(B)}e.unbindTexture()}else{let tt=s.TEXTURE_2D;if((N.isWebGL3DRenderTarget||N.isWebGLArrayRenderTarget)&&(tt=N.isWebGL3DRenderTarget?s.TEXTURE_3D:s.TEXTURE_2D_ARRAY),e.bindTexture(tt,ot.__webglTexture),st(tt,A),A.mipmaps.length>0)for(let et=0;et<A.mipmaps.length;et++)re(q.__webglFramebuffer[et],N,A,s.COLOR_ATTACHMENT0,tt,et);else re(q.__webglFramebuffer,N,A,s.COLOR_ATTACHMENT0,tt,0);S(A)?_(tt):A.mipmaps.length>0&&s.texParameteri(tt,s.TEXTURE_MAX_LEVEL,A.mipmaps.length-1),e.unbindTexture()}N.depthBuffer&&Le(N)}function z(N){let A=N.textures;for(let q=0,ot=A.length;q<ot;q++){let nt=A[q];if(S(nt)&&nt.mipmapsAutoUpdate===!0){let mt=b(N),xt=n.get(nt).__webglTexture;e.bindTexture(mt,xt),_(mt),e.unbindTexture()}}}let pn=[];function De(N){if(N.samples>0){if(ft(N)===!1){let A=N.textures,q=N.width,ot=N.height,nt=s.COLOR_BUFFER_BIT,mt=N.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT,xt=n.get(N),tt=A.length>1;if(tt)for(let gt=0;gt<A.length;gt++)e.bindFramebuffer(s.FRAMEBUFFER,xt.__webglMultisampledFramebuffer),s.framebufferRenderbuffer(s.FRAMEBUFFER,s.COLOR_ATTACHMENT0+gt,s.RENDERBUFFER,null),e.bindFramebuffer(s.FRAMEBUFFER,xt.__webglFramebuffer),s.framebufferTexture2D(s.DRAW_FRAMEBUFFER,s.COLOR_ATTACHMENT0+gt,s.TEXTURE_2D,null,0);e.bindFramebuffer(s.READ_FRAMEBUFFER,xt.__webglMultisampledFramebuffer),N.texture.mipmaps.length>0?e.bindFramebuffer(s.DRAW_FRAMEBUFFER,xt.__webglFramebuffer[0]):e.bindFramebuffer(s.DRAW_FRAMEBUFFER,xt.__webglFramebuffer);for(let gt=0;gt<A.length;gt++){if(N.resolveDepthBuffer&&(N.depthBuffer&&(nt|=s.DEPTH_BUFFER_BIT),N.stencilBuffer&&N.resolveStencilBuffer&&(nt|=s.STENCIL_BUFFER_BIT)),tt){s.framebufferRenderbuffer(s.READ_FRAMEBUFFER,s.COLOR_ATTACHMENT0,s.RENDERBUFFER,xt.__webglColorRenderbuffer[gt]);let Ct=n.get(A[gt]).__webglTexture;s.framebufferTexture2D(s.DRAW_FRAMEBUFFER,s.COLOR_ATTACHMENT0,s.TEXTURE_2D,Ct,0)}s.blitFramebuffer(0,0,q,ot,0,0,q,ot,nt,s.NEAREST),l===!0&&(pn.length=0,pn.push(s.COLOR_ATTACHMENT0+gt),N.depthBuffer&&N.storeMultisampledDepthBuffer===!1&&pn.push(mt),s.invalidateFramebuffer(s.READ_FRAMEBUFFER,pn))}if(e.bindFramebuffer(s.READ_FRAMEBUFFER,null),e.bindFramebuffer(s.DRAW_FRAMEBUFFER,null),tt)for(let gt=0;gt<A.length;gt++){e.bindFramebuffer(s.FRAMEBUFFER,xt.__webglMultisampledFramebuffer),s.framebufferRenderbuffer(s.FRAMEBUFFER,s.COLOR_ATTACHMENT0+gt,s.RENDERBUFFER,xt.__webglColorRenderbuffer[gt]);let Ct=n.get(A[gt]).__webglTexture;e.bindFramebuffer(s.FRAMEBUFFER,xt.__webglFramebuffer),s.framebufferTexture2D(s.DRAW_FRAMEBUFFER,s.COLOR_ATTACHMENT0+gt,s.TEXTURE_2D,Ct,0)}e.bindFramebuffer(s.DRAW_FRAMEBUFFER,xt.__webglMultisampledFramebuffer)}else if(N.depthBuffer&&N.storeMultisampledDepthBuffer===!1&&l){let A=N.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT;s.invalidateFramebuffer(s.DRAW_FRAMEBUFFER,[A])}}}function Ue(N){return Math.min(i.maxSamples,N.samples)}function ft(N){let A=n.get(N);return N.samples>0&&t.has("WEBGL_multisampled_render_to_texture")===!0&&A.__useRenderToTexture!==!1}function Ze(N){let A=o.render.frame;u.get(N)!==A&&(u.set(N,A),N.update())}function zt(N,A){let q=N.colorSpace,ot=N.format,nt=N.type;return N.isCompressedTexture===!0||N.isVideoTexture===!0||q!==Gn&&q!==Kn&&(oe.getTransfer(q)===Ae?(ot!==ii||nt!==Fn)&&Ft("WebGLTextures: sRGB encoded textures have to use RGBAFormat and UnsignedByteType."):Gt("WebGLTextures: Unsupported texture color space:",q)),A}function Xt(N){return typeof HTMLImageElement<"u"&&N instanceof HTMLImageElement?(c.width=N.naturalWidth||N.width,c.height=N.naturalHeight||N.height):typeof VideoFrame<"u"&&N instanceof VideoFrame?(c.width=N.displayWidth,c.height=N.displayHeight):(c.width=N.width,c.height=N.height),c}this.allocateTextureUnit=at,this.resetTextureUnits=V,this.getTextureUnits=W,this.setTextureUnits=J,this.setTexture2D=ut,this.setTexture2DArray=dt,this.setTexture3D=Et,this.setTextureCube=rt,this.rebindTextures=an,this.setupRenderTarget=ln,this.updateRenderTargetMipmap=z,this.updateMultisampleRenderTarget=De,this.setupDepthRenderbuffer=Le,this.setupFrameBufferTexture=re,this.useMultisampledRTT=ft,this.dispose=F}function m1(s,t){function e(n,i=Kn){let r,o=oe.getTransfer(i);if(n===Fn)return s.UNSIGNED_BYTE;if(n===Lc)return s.UNSIGNED_SHORT_4_4_4_4;if(n===Nc)return s.UNSIGNED_SHORT_5_5_5_1;if(n===Sf)return s.UNSIGNED_INT_5_9_9_9_REV;if(n===Mf)return s.UNSIGNED_INT_10F_11F_11F_REV;if(n===vf)return s.BYTE;if(n===_f)return s.SHORT;if(n===So)return s.UNSIGNED_SHORT;if(n===Ic)return s.INT;if(n===Li)return s.UNSIGNED_INT;if(n===An)return s.FLOAT;if(n===Ni)return s.HALF_FLOAT;if(n===bf)return s.ALPHA;if(n===wf)return s.RGB;if(n===ii)return s.RGBA;if(n===Hi)return s.DEPTH_COMPONENT;if(n===Ki)return s.DEPTH_STENCIL;if(n===Dc)return s.RED;if(n===Uc)return s.RED_INTEGER;if(n===Gs)return s.RG;if(n===Fc)return s.RG_INTEGER;if(n===Bc)return s.RGBA_INTEGER;if(n===Ha||n===Ga||n===Wa||n===Xa)if(o===Ae)if(r=t.get("WEBGL_compressed_texture_s3tc_srgb"),r!==null){if(n===Ha)return r.COMPRESSED_SRGB_S3TC_DXT1_EXT;if(n===Ga)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT;if(n===Wa)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT;if(n===Xa)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT}else return null;else if(r=t.get("WEBGL_compressed_texture_s3tc"),r!==null){if(n===Ha)return r.COMPRESSED_RGB_S3TC_DXT1_EXT;if(n===Ga)return r.COMPRESSED_RGBA_S3TC_DXT1_EXT;if(n===Wa)return r.COMPRESSED_RGBA_S3TC_DXT3_EXT;if(n===Xa)return r.COMPRESSED_RGBA_S3TC_DXT5_EXT}else return null;if(n===Oc||n===zc||n===kc||n===Vc)if(r=t.get("WEBGL_compressed_texture_pvrtc"),r!==null){if(n===Oc)return r.COMPRESSED_RGB_PVRTC_4BPPV1_IMG;if(n===zc)return r.COMPRESSED_RGB_PVRTC_2BPPV1_IMG;if(n===kc)return r.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG;if(n===Vc)return r.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG}else return null;if(n===Hc||n===Gc||n===Wc||n===Xc||n===qc||n===qa||n===Yc)if(r=t.get("WEBGL_compressed_texture_etc"),r!==null){if(n===Hc||n===Gc)return o===Ae?r.COMPRESSED_SRGB8_ETC2:r.COMPRESSED_RGB8_ETC2;if(n===Wc)return o===Ae?r.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC:r.COMPRESSED_RGBA8_ETC2_EAC;if(n===Xc)return r.COMPRESSED_R11_EAC;if(n===qc)return r.COMPRESSED_SIGNED_R11_EAC;if(n===qa)return r.COMPRESSED_RG11_EAC;if(n===Yc)return r.COMPRESSED_SIGNED_RG11_EAC}else return null;if(n===Mo||n===Kc||n===Zc||n===Jc||n===bo||n===$c||n===jc||n===wo||n===Qc||n===tu||n===eu||n===nu||n===iu||n===su)if(r=t.get("WEBGL_compressed_texture_astc"),r!==null){if(n===Mo)return o===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR:r.COMPRESSED_RGBA_ASTC_4x4_KHR;if(n===Kc)return o===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR:r.COMPRESSED_RGBA_ASTC_5x4_KHR;if(n===Zc)return o===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR:r.COMPRESSED_RGBA_ASTC_5x5_KHR;if(n===Jc)return o===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR:r.COMPRESSED_RGBA_ASTC_6x5_KHR;if(n===bo)return o===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR:r.COMPRESSED_RGBA_ASTC_6x6_KHR;if(n===$c)return o===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR:r.COMPRESSED_RGBA_ASTC_8x5_KHR;if(n===jc)return o===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR:r.COMPRESSED_RGBA_ASTC_8x6_KHR;if(n===wo)return o===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR:r.COMPRESSED_RGBA_ASTC_8x8_KHR;if(n===Qc)return o===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR:r.COMPRESSED_RGBA_ASTC_10x5_KHR;if(n===tu)return o===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR:r.COMPRESSED_RGBA_ASTC_10x6_KHR;if(n===eu)return o===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x8_KHR:r.COMPRESSED_RGBA_ASTC_10x8_KHR;if(n===nu)return o===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR:r.COMPRESSED_RGBA_ASTC_10x10_KHR;if(n===iu)return o===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR:r.COMPRESSED_RGBA_ASTC_12x10_KHR;if(n===su)return o===Ae?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR:r.COMPRESSED_RGBA_ASTC_12x12_KHR}else return null;if(n===ru||n===ou||n===au)if(r=t.get("EXT_texture_compression_bptc"),r!==null){if(n===ru)return o===Ae?r.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT:r.COMPRESSED_RGBA_BPTC_UNORM_EXT;if(n===ou)return r.COMPRESSED_RGB_BPTC_SIGNED_FLOAT_EXT;if(n===au)return r.COMPRESSED_RGB_BPTC_UNSIGNED_FLOAT_EXT}else return null;if(n===lu||n===cu||n===Ya||n===uu)if(r=t.get("EXT_texture_compression_rgtc"),r!==null){if(n===lu)return r.COMPRESSED_RED_RGTC1_EXT;if(n===cu)return r.COMPRESSED_SIGNED_RED_RGTC1_EXT;if(n===Ya)return r.COMPRESSED_RED_GREEN_RGTC2_EXT;if(n===uu)return r.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT}else return null;return n===Sr?s.UNSIGNED_INT_24_8:s[n]!==void 0?s[n]:null}return{convert:e}}var g1=`
void main() {

	gl_Position = vec4( position, 1.0 );

}`,x1=`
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

}`,Yf=class{constructor(){this.texture=null,this.mesh=null,this.depthNear=0,this.depthFar=0}init(t,e){if(this.texture===null){let n=new Ea(t.texture);(t.depthNear!==e.depthNear||t.depthFar!==e.depthFar)&&(this.depthNear=t.depthNear,this.depthFar=t.depthFar),this.texture=n}}getMesh(t){if(this.texture!==null&&this.mesh===null){let e=t.cameras[0].viewport,n=new ue({vertexShader:g1,fragmentShader:x1,uniforms:{depthColor:{value:this.texture},depthWidth:{value:e.z},depthHeight:{value:e.w}}});this.mesh=new de(new un(20,20),n)}return this.mesh}reset(){this.texture=null,this.mesh=null}getDepthTexture(){return this.texture}},Kf=class extends Gi{constructor(t,e){super();let n=this,i=null,r=1,o=null,a="local-floor",l=1,c=null,u=null,f=null,h=null,d=null,g=null,x=typeof XRWebGLBinding<"u",p=new Yf,m={},v=e.getContextAttributes(),S=null,_=null,b=[],w=[],y=new Dt,M=null,E=null,T=new xn;T.viewport=new ce;let C=new xn;C.viewport=new ce;let P=[T,C],I=new Ac,L=null,F=null;this.cameraAutoUpdate=!0,this.enabled=!1,this.isPresenting=!1,this.getController=function(Z){let ut=b[Z];return ut===void 0&&(ut=new oo,b[Z]=ut),ut.getTargetRaySpace()},this.getControllerGrip=function(Z){let ut=b[Z];return ut===void 0&&(ut=new oo,b[Z]=ut),ut.getGripSpace()},this.getHand=function(Z){let ut=b[Z];return ut===void 0&&(ut=new oo,b[Z]=ut),ut.getHandSpace()};function k(Z){let ut=w.indexOf(Z.inputSource);if(ut===-1)return;let dt=b[ut];dt!==void 0&&(dt.update(Z.inputSource,Z.frame,c||o),dt.dispatchEvent({type:Z.type,data:Z.inputSource}))}function G(){i.removeEventListener("select",k),i.removeEventListener("selectstart",k),i.removeEventListener("selectend",k),i.removeEventListener("squeeze",k),i.removeEventListener("squeezestart",k),i.removeEventListener("squeezeend",k),i.removeEventListener("end",G),i.removeEventListener("inputsourceschange",X);for(let Z=0;Z<b.length;Z++){let ut=w[Z];ut!==null&&(w[Z]=null,b[Z].disconnect(ut))}L=null,F=null,p.reset();for(let Z in m)delete m[Z];if(t.setRenderTarget(S),d=null,h=null,f=null,i=null,_=null,at.stop(),n.isPresenting=!1,t.setPixelRatio(M),t.setSize(y.width,y.height,!1),E!==null){let Z=E.camera;Z.fov=E.fov,Z.zoom=E.zoom,Z.updateProjectionMatrix(),E=null}n.dispatchEvent({type:"sessionend"})}this.setFramebufferScaleFactor=function(Z){r=Z,n.isPresenting===!0&&Ft("WebXRManager: Cannot change framebuffer scale while presenting.")},this.setReferenceSpaceType=function(Z){a=Z,n.isPresenting===!0&&Ft("WebXRManager: Cannot change reference space type while presenting.")},this.getReferenceSpace=function(){return c||o},this.setReferenceSpace=function(Z){c=Z},this.getBaseLayer=function(){return h!==null?h:d},this.getBinding=function(){return f===null&&x&&(f=new XRWebGLBinding(i,e)),f},this.getFrame=function(){return g},this.getSession=function(){return i},this.setSession=async function(Z){if(i=Z,i!==null){if(S=t.getRenderTarget(),i.addEventListener("select",k),i.addEventListener("selectstart",k),i.addEventListener("selectend",k),i.addEventListener("squeeze",k),i.addEventListener("squeezestart",k),i.addEventListener("squeezeend",k),i.addEventListener("end",G),i.addEventListener("inputsourceschange",X),v.xrCompatible!==!0&&await e.makeXRCompatible(),M=t.getPixelRatio(),t.getSize(y),x&&"createProjectionLayer"in XRWebGLBinding.prototype){let dt=null,Et=null,rt=null;v.depth&&(rt=v.stencil?e.DEPTH24_STENCIL8:e.DEPTH_COMPONENT24,dt=v.stencil?Ki:Hi,Et=v.stencil?Sr:Li);let Rt={colorFormat:e.RGBA8,depthFormat:rt,scaleFactor:r};f=this.getBinding(),h=f.createProjectionLayer(Rt),i.updateRenderState({layers:[h]}),t.setPixelRatio(1),t.setSize(h.textureWidth,h.textureHeight,!1),_=new Wn(h.textureWidth,h.textureHeight,{format:ii,type:Fn,depthTexture:new ds(h.textureWidth,h.textureHeight,Et,void 0,void 0,void 0,void 0,void 0,void 0,dt),stencilBuffer:v.stencil,colorSpace:t.outputColorSpace,samples:v.antialias?4:0,resolveDepthBuffer:h.ignoreDepthValues===!1,resolveStencilBuffer:h.ignoreDepthValues===!1,storeMultisampledDepthBuffer:h.ignoreDepthValues===!1,storeMultisampledStencilBuffer:h.ignoreDepthValues===!1})}else{let dt={antialias:v.antialias,alpha:!0,depth:v.depth,stencil:v.stencil,framebufferScaleFactor:r};d=new XRWebGLLayer(i,e,dt),i.updateRenderState({baseLayer:d}),t.setPixelRatio(1),t.setSize(d.framebufferWidth,d.framebufferHeight,!1),_=new Wn(d.framebufferWidth,d.framebufferHeight,{format:ii,type:Fn,colorSpace:t.outputColorSpace,stencilBuffer:v.stencil,resolveDepthBuffer:d.ignoreDepthValues===!1,resolveStencilBuffer:d.ignoreDepthValues===!1,storeMultisampledDepthBuffer:d.ignoreDepthValues===!1,storeMultisampledStencilBuffer:d.ignoreDepthValues===!1})}_.isXRRenderTarget=!0,this.setFoveation(l),c=null,o=await i.requestReferenceSpace(a),at.setContext(i),at.start(),n.isPresenting=!0,n.dispatchEvent({type:"sessionstart"})}},this.getEnvironmentBlendMode=function(){if(i!==null)return i.environmentBlendMode},this.getDepthTexture=function(){return p.getDepthTexture()};function X(Z){for(let ut=0;ut<Z.removed.length;ut++){let dt=Z.removed[ut],Et=w.indexOf(dt);Et>=0&&(w[Et]=null,b[Et].disconnect(dt))}for(let ut=0;ut<Z.added.length;ut++){let dt=Z.added[ut],Et=w.indexOf(dt);if(Et===-1){for(let Rt=0;Rt<b.length;Rt++)if(Rt>=w.length){w.push(dt),Et=Rt;break}else if(w[Rt]===null){w[Rt]=dt,Et=Rt;break}if(Et===-1)break}let rt=b[Et];rt&&rt.connect(dt)}}function U(Z,ut){ut===null?Z.matrixWorld.copy(Z.matrix):Z.matrixWorld.multiplyMatrices(ut.matrixWorld,Z.matrix),Z.matrixWorldInverse.copy(Z.matrixWorld).invert()}this.updateCamera=function(Z){if(i===null)return;let ut=Z.near,dt=Z.far;p.texture!==null&&(p.depthNear>0&&(ut=p.depthNear),p.depthFar>0&&(dt=p.depthFar)),I.near=C.near=T.near=ut,I.far=C.far=T.far=dt,(L!==I.near||F!==I.far)&&(i.updateRenderState({depthNear:I.near,depthFar:I.far}),L=I.near,F=I.far),I.layers.mask=Z.layers.mask|6,T.layers.mask=I.layers.mask&-5,C.layers.mask=I.layers.mask&-3;let Et=Z.parent,rt=I.cameras;U(I,Et);for(let Rt=0;Rt<rt.length;Rt++)U(rt[Rt],Et);I.projectionMatrix.copy(T.projectionMatrix),I.projectionMatrixInverse.copy(T.projectionMatrixInverse),E===null&&Z.isPerspectiveCamera&&(E={camera:Z,fov:Z.fov,zoom:Z.zoom}),V(Z,I,Et)};function V(Z,ut,dt){dt===null?Z.matrix.copy(ut.matrixWorld):(Z.matrix.copy(dt.matrixWorld),Z.matrix.invert(),Z.matrix.multiply(ut.matrixWorld)),Z.matrix.decompose(Z.position,Z.quaternion,Z.scale),Z.updateMatrixWorld(!0),Z.projectionMatrix.copy(ut.projectionMatrix),Z.projectionMatrixInverse.copy(ut.projectionMatrixInverse),Z.isPerspectiveCamera&&(Z.fov=ur*2*Math.atan(1/Z.projectionMatrix.elements[5]),Z.zoom=1)}this.getCamera=function(){return I},this.getFoveation=function(){if(!(h===null&&d===null))return l},this.setFoveation=function(Z){l=Z,h!==null&&(h.fixedFoveation=Z),d!==null&&d.fixedFoveation!==void 0&&(d.fixedFoveation=Z)},this.hasDepthSensing=function(){return p.texture!==null},this.getDepthSensingMesh=function(){return p.getMesh(I)},this.getCameraTexture=function(Z){return m[Z]};let W=null;function J(Z,ut){if(u=ut.getViewerPose(c||o),g=ut,u!==null){let dt=u.views;d!==null&&(t.setRenderTargetFramebuffer(_,d.framebuffer),t.setRenderTarget(_));let Et=!1;dt.length!==I.cameras.length&&(I.cameras.length=0,Et=!0);for(let H=0;H<dt.length;H++){let st=dt[H],At=null;if(d!==null)At=d.getViewport(st);else{let Vt=f.getViewSubImage(h,st);At=Vt.viewport,H===0&&(t.setRenderTargetTextures(_,Vt.colorTexture,Vt.depthStencilTexture),t.setRenderTarget(_))}let ht=P[H];ht===void 0&&(ht=new xn,ht.layers.enable(H),ht.viewport=new ce,P[H]=ht),ht.matrix.fromArray(st.transform.matrix),ht.matrix.decompose(ht.position,ht.quaternion,ht.scale),ht.projectionMatrix.fromArray(st.projectionMatrix),ht.projectionMatrixInverse.copy(ht.projectionMatrix).invert(),ht.viewport.set(At.x,At.y,At.width,At.height),H===0&&(I.matrix.copy(ht.matrix),I.matrix.decompose(I.position,I.quaternion,I.scale)),Et===!0&&I.cameras.push(ht)}let rt=i.enabledFeatures;if(rt&&rt.includes("depth-sensing")&&i.depthUsage=="gpu-optimized"&&x){f=n.getBinding();let H=f.getDepthInformation(dt[0]);H&&H.isValid&&H.texture&&p.init(H,i.renderState)}if(rt&&rt.includes("camera-access")&&x){t.state.unbindTexture(),f=n.getBinding();for(let H=0;H<dt.length;H++){let st=dt[H].camera;if(st){let At=m[st];At||(At=new Ea,m[st]=At);let ht=f.getCameraImage(st);At.sourceTexture=ht}}}}for(let dt=0;dt<b.length;dt++){let Et=w[dt],rt=b[dt];Et!==null&&rt!==void 0&&rt.update(Et,ut,c||o)}W&&W(Z,ut),ut.detectedPlanes&&n.dispatchEvent({type:"planesdetected",data:ut}),g=null}let at=new Tg;at.setAnimationLoop(J),this.setAnimationLoop=function(Z){W=Z},this.dispose=function(){}}},y1=new wt,Ug=new Yt;Ug.set(-1,0,0,0,1,0,0,0,1);function v1(s,t){function e(p,m){p.matrixAutoUpdate===!0&&p.updateMatrix(),m.value.copy(p.matrix)}function n(p,m){m.color.getRGB(p.fogColor.value,Df(s)),m.isFog?(p.fogNear.value=m.near,p.fogFar.value=m.far):m.isFogExp2&&(p.fogDensity.value=m.density)}function i(p,m,v,S,_){m.isNodeMaterial?m.uniformsNeedUpdate=!1:m.isMeshBasicMaterial?r(p,m):m.isMeshLambertMaterial?(r(p,m),m.envMap&&(p.envMapIntensity.value=m.envMapIntensity)):m.isMeshToonMaterial?(r(p,m),f(p,m)):m.isMeshPhongMaterial?(r(p,m),u(p,m),m.envMap&&(p.envMapIntensity.value=m.envMapIntensity)):m.isMeshStandardMaterial?(r(p,m),h(p,m),m.isMeshPhysicalMaterial&&d(p,m,_)):m.isMeshMatcapMaterial?(r(p,m),g(p,m)):m.isMeshDepthMaterial?r(p,m):m.isMeshDistanceMaterial?(r(p,m),x(p,m)):m.isMeshNormalMaterial?r(p,m):m.isLineBasicMaterial?(o(p,m),m.isLineDashedMaterial&&a(p,m)):m.isPointsMaterial?l(p,m,v,S):m.isSpriteMaterial?c(p,m):m.isShadowMaterial?(p.color.value.copy(m.color),p.opacity.value=m.opacity):m.isShaderMaterial&&(m.uniformsNeedUpdate=!1)}function r(p,m){p.opacity.value=m.opacity,m.color&&p.diffuse.value.copy(m.color),m.emissive&&p.emissive.value.copy(m.emissive).multiplyScalar(m.emissiveIntensity),m.map&&(p.map.value=m.map,e(m.map,p.mapTransform)),m.alphaMap&&(p.alphaMap.value=m.alphaMap,e(m.alphaMap,p.alphaMapTransform)),m.bumpMap&&(p.bumpMap.value=m.bumpMap,e(m.bumpMap,p.bumpMapTransform),p.bumpScale.value=m.bumpScale,m.side===_n&&(p.bumpScale.value*=-1)),m.normalMap&&(p.normalMap.value=m.normalMap,e(m.normalMap,p.normalMapTransform),p.normalScale.value.copy(m.normalScale),m.side===_n&&p.normalScale.value.negate()),m.displacementMap&&(p.displacementMap.value=m.displacementMap,e(m.displacementMap,p.displacementMapTransform),p.displacementScale.value=m.displacementScale,p.displacementBias.value=m.displacementBias),m.emissiveMap&&(p.emissiveMap.value=m.emissiveMap,e(m.emissiveMap,p.emissiveMapTransform)),m.specularMap&&(p.specularMap.value=m.specularMap,e(m.specularMap,p.specularMapTransform)),m.alphaTest>0&&(p.alphaTest.value=m.alphaTest);let v=t.get(m),S=v.envMap,_=v.envMapRotation;S&&(p.envMap.value=S,p.envMapRotation.value.setFromMatrix4(y1.makeRotationFromEuler(_)).transpose(),S.isCubeTexture&&S.isRenderTargetTexture===!1&&p.envMapRotation.value.premultiply(Ug),p.reflectivity.value=m.reflectivity,p.ior.value=m.ior,p.refractionRatio.value=m.refractionRatio),m.lightMap&&(p.lightMap.value=m.lightMap,p.lightMapIntensity.value=m.lightMapIntensity,e(m.lightMap,p.lightMapTransform)),m.aoMap&&(p.aoMap.value=m.aoMap,p.aoMapIntensity.value=m.aoMapIntensity,e(m.aoMap,p.aoMapTransform))}function o(p,m){p.diffuse.value.copy(m.color),p.opacity.value=m.opacity,m.map&&(p.map.value=m.map,e(m.map,p.mapTransform))}function a(p,m){p.dashSize.value=m.dashSize,p.totalSize.value=m.dashSize+m.gapSize,p.scale.value=m.scale}function l(p,m,v,S){p.diffuse.value.copy(m.color),p.opacity.value=m.opacity,p.size.value=m.size*v,p.scale.value=S*.5,m.map&&(p.map.value=m.map,e(m.map,p.uvTransform)),m.alphaMap&&(p.alphaMap.value=m.alphaMap,e(m.alphaMap,p.alphaMapTransform)),m.alphaTest>0&&(p.alphaTest.value=m.alphaTest)}function c(p,m){p.diffuse.value.copy(m.color),p.opacity.value=m.opacity,p.rotation.value=m.rotation,m.map&&(p.map.value=m.map,e(m.map,p.mapTransform)),m.alphaMap&&(p.alphaMap.value=m.alphaMap,e(m.alphaMap,p.alphaMapTransform)),m.alphaTest>0&&(p.alphaTest.value=m.alphaTest)}function u(p,m){p.specular.value.copy(m.specular),p.shininess.value=Math.max(m.shininess,1e-4)}function f(p,m){m.gradientMap&&(p.gradientMap.value=m.gradientMap)}function h(p,m){p.metalness.value=m.metalness,m.metalnessMap&&(p.metalnessMap.value=m.metalnessMap,e(m.metalnessMap,p.metalnessMapTransform)),p.roughness.value=m.roughness,m.roughnessMap&&(p.roughnessMap.value=m.roughnessMap,e(m.roughnessMap,p.roughnessMapTransform)),m.envMap&&(p.envMapIntensity.value=m.envMapIntensity)}function d(p,m,v){p.ior.value=m.ior,m.diffuseRoughness>0&&(p.diffuseRoughness.value=m.diffuseRoughness,m.diffuseRoughnessMap&&(p.diffuseRoughnessMap.value=m.diffuseRoughnessMap,e(m.diffuseRoughnessMap,p.diffuseRoughnessMapTransform))),m.sheen>0&&(p.sheenColor.value.copy(m.sheenColor).multiplyScalar(m.sheen),p.sheenRoughness.value=m.sheenRoughness,m.sheenColorMap&&(p.sheenColorMap.value=m.sheenColorMap,e(m.sheenColorMap,p.sheenColorMapTransform)),m.sheenRoughnessMap&&(p.sheenRoughnessMap.value=m.sheenRoughnessMap,e(m.sheenRoughnessMap,p.sheenRoughnessMapTransform))),m.clearcoat>0&&(p.clearcoat.value=m.clearcoat,p.clearcoatRoughness.value=m.clearcoatRoughness,m.clearcoatMap&&(p.clearcoatMap.value=m.clearcoatMap,e(m.clearcoatMap,p.clearcoatMapTransform)),m.clearcoatRoughnessMap&&(p.clearcoatRoughnessMap.value=m.clearcoatRoughnessMap,e(m.clearcoatRoughnessMap,p.clearcoatRoughnessMapTransform)),m.clearcoatNormalMap&&(p.clearcoatNormalMap.value=m.clearcoatNormalMap,e(m.clearcoatNormalMap,p.clearcoatNormalMapTransform),p.clearcoatNormalScale.value.copy(m.clearcoatNormalScale),m.side===_n&&p.clearcoatNormalScale.value.negate())),m.dispersion>0&&(p.dispersion.value=m.dispersion),m.retroreflectivity>0&&(p.retroreflectivity.value=m.retroreflectivity),m.iridescence>0&&(p.iridescence.value=m.iridescence,p.iridescenceIOR.value=m.iridescenceIOR,p.iridescenceThicknessMinimum.value=m.iridescenceThicknessMinimum,p.iridescenceThicknessMaximum.value=m.iridescenceThicknessMaximum,m.iridescenceMap&&(p.iridescenceMap.value=m.iridescenceMap,e(m.iridescenceMap,p.iridescenceMapTransform)),m.iridescenceThicknessMap&&(p.iridescenceThicknessMap.value=m.iridescenceThicknessMap,e(m.iridescenceThicknessMap,p.iridescenceThicknessMapTransform))),m.transmission>0&&(p.transmission.value=m.transmission,p.transmissionSamplerMap.value=v.texture,p.transmissionSamplerSize.value.set(v.width,v.height),m.transmissionMap&&(p.transmissionMap.value=m.transmissionMap,e(m.transmissionMap,p.transmissionMapTransform)),p.thickness.value=m.thickness,m.thicknessMap&&(p.thicknessMap.value=m.thicknessMap,e(m.thicknessMap,p.thicknessMapTransform)),p.attenuationDistance.value=m.attenuationDistance,p.attenuationColor.value.copy(m.attenuationColor)),m.anisotropy>0&&(p.anisotropyVector.value.set(m.anisotropy*Math.cos(m.anisotropyRotation),m.anisotropy*Math.sin(m.anisotropyRotation)),m.anisotropyMap&&(p.anisotropyMap.value=m.anisotropyMap,e(m.anisotropyMap,p.anisotropyMapTransform))),p.specularIntensity.value=m.specularIntensity,p.specularColor.value.copy(m.specularColor),m.specularColorMap&&(p.specularColorMap.value=m.specularColorMap,e(m.specularColorMap,p.specularColorMapTransform)),m.specularIntensityMap&&(p.specularIntensityMap.value=m.specularIntensityMap,e(m.specularIntensityMap,p.specularIntensityMapTransform))}function g(p,m){m.matcap&&(p.matcap.value=m.matcap)}function x(p,m){let v=t.get(m).light;p.referencePosition.value.setFromMatrixPosition(v.matrixWorld),p.nearDistance.value=v.shadow.camera.near,p.farDistance.value=v.shadow.camera.far}return{refreshFogUniforms:n,refreshMaterialUniforms:i}}function _1(s,t,e,n){let i={},r={};function o(v,S){let _=S.program;n.uniformBlockBinding(v,_,i[v.id])}function a(v,S){let _=i[v.id];_===void 0&&(g(v),_=l(v),i[v.id]=_,v.addEventListener("dispose",p));let b=S.program;n.updateUBOMapping(v,b);let w=t.render.frame;r[v.id]!==w&&(c(v),r[v.id]=w)}function l(v){let S=s.createBuffer(),_=v.__size,b=v.usage;return s.bindBuffer(s.UNIFORM_BUFFER,S),s.bufferData(s.UNIFORM_BUFFER,_,b),s.bindBuffer(s.UNIFORM_BUFFER,null),S}function c(v){let S=i[v.id],_=v.uniforms,b=v.__cache;s.bindBuffer(s.UNIFORM_BUFFER,S);for(let w=0,y=_.length;w<y;w++){let M=_[w];if(Array.isArray(M))for(let E=0,T=M.length;E<T;E++)u(M[E],w,E,b);else u(M,w,0,b)}s.bindBuffer(s.UNIFORM_BUFFER,null)}function u(v,S,_,b){if(h(v,S,_,b)===!0){let w=v.__offset,y=v.value;if(Array.isArray(y)){let M=0;for(let E=0;E<y.length;E++){let T=y[E],C=x(T,!0);f(T,v.__data,M),M+=C.storage/Float32Array.BYTES_PER_ELEMENT}}else f(y,v.__data,0);s.bufferSubData(s.UNIFORM_BUFFER,w,v.__data)}}function f(v,S,_){typeof v=="number"||typeof v=="boolean"?S[_]=v:v.isMatrix3?(S[_]=v.elements[0],S[_+1]=v.elements[1],S[_+2]=v.elements[2],S[_+3]=0,S[_+4]=v.elements[3],S[_+5]=v.elements[4],S[_+6]=v.elements[5],S[_+7]=0,S[_+8]=v.elements[6],S[_+9]=v.elements[7],S[_+10]=v.elements[8],S[_+11]=0):ArrayBuffer.isView(v)?S.set(v.subarray(0,S.length-_),_):v.toArray(S,_)}function h(v,S,_,b){let w=v.value,y=S+"_"+_;if(Array.isArray(w)){b[y]===void 0&&(b[y]=[]);let M=b[y],E=!1;for(let T=0;T<w.length;T++)d(w[T],M,T)===!0&&(E=!0);return E}return d(w,b,y)}function d(v,S,_){if(S[_]===void 0)return typeof v=="number"||typeof v=="boolean"?S[_]=v:ArrayBuffer.isView(v)?S[_]=v.slice():S[_]=v.clone(),!0;{let b=S[_];if(typeof v=="number"||typeof v=="boolean"){if(b!==v)return S[_]=v,!0}else{if(ArrayBuffer.isView(v))return!0;if(b.equals(v)===!1)return b.copy(v),!0}}return!1}function g(v){let S=v.uniforms,_=0,b=16;for(let y=0,M=S.length;y<M;y++){let E=Array.isArray(S[y])?S[y]:[S[y]];for(let T=0,C=E.length;T<C;T++){let P=E[T],I=Array.isArray(P.value)?P.value:[P.value],L=Array.isArray(S[y])||Array.isArray(P.value),F=_;for(let G=0,X=I.length;G<X;G++){let U=I[G],V=x(U,L),W=_%b,J=W%V.boundary,at=W+J;_+=J,at!==0&&b-at<V.storage&&(_+=b-at),G===0&&(F=_),_+=V.storage}let k=P.type==="int"?Int32Array:P.type==="uint"?Uint32Array:Float32Array;P.__data=new k((_-F)/Float32Array.BYTES_PER_ELEMENT),P.__offset=F}}let w=_%b;return w>0&&(_+=b-w),v.__size=_,v.__cache={},this}function x(v,S){let _={boundary:0,storage:0};return typeof v=="number"||typeof v=="boolean"?(_.boundary=4,_.storage=4):v.isVector2?(_.boundary=8,_.storage=8):v.isVector3||v.isColor?(_.boundary=16,_.storage=12):v.isVector4?(_.boundary=16,_.storage=16):v.isMatrix3?(_.boundary=16,_.storage=48):v.isMatrix4?(_.boundary=16,_.storage=64):v.isTexture?Ft("WebGLRenderer: Texture samplers can not be part of an uniforms group."):ArrayBuffer.isView(v)?(_.boundary=16,_.storage=v.byteLength):Ft("WebGLRenderer: Unsupported uniform value type.",v),S===!0&&(_.boundary=16,_.storage=Math.ceil(_.storage/16)*16),_}function p(v){let S=v.target;S.removeEventListener("dispose",p),s.deleteBuffer(i[S.id]),delete i[S.id],delete r[S.id]}function m(){for(let v in i)s.deleteBuffer(i[v]);i={},r={}}return{bind:o,update:a,dispose:m}}var S1=new Uint16Array([12469,15057,12620,14925,13266,14620,13807,14376,14323,13990,14545,13625,14713,13328,14840,12882,14931,12528,14996,12233,15039,11829,15066,11525,15080,11295,15085,10976,15082,10705,15073,10495,13880,14564,13898,14542,13977,14430,14158,14124,14393,13732,14556,13410,14702,12996,14814,12596,14891,12291,14937,11834,14957,11489,14958,11194,14943,10803,14921,10506,14893,10278,14858,9960,14484,14039,14487,14025,14499,13941,14524,13740,14574,13468,14654,13106,14743,12678,14818,12344,14867,11893,14889,11509,14893,11180,14881,10751,14852,10428,14812,10128,14765,9754,14712,9466,14764,13480,14764,13475,14766,13440,14766,13347,14769,13070,14786,12713,14816,12387,14844,11957,14860,11549,14868,11215,14855,10751,14825,10403,14782,10044,14729,9651,14666,9352,14599,9029,14967,12835,14966,12831,14963,12804,14954,12723,14936,12564,14917,12347,14900,11958,14886,11569,14878,11247,14859,10765,14828,10401,14784,10011,14727,9600,14660,9289,14586,8893,14508,8533,15111,12234,15110,12234,15104,12216,15092,12156,15067,12010,15028,11776,14981,11500,14942,11205,14902,10752,14861,10393,14812,9991,14752,9570,14682,9252,14603,8808,14519,8445,14431,8145,15209,11449,15208,11451,15202,11451,15190,11438,15163,11384,15117,11274,15055,10979,14994,10648,14932,10343,14871,9936,14803,9532,14729,9218,14645,8742,14556,8381,14461,8020,14365,7603,15273,10603,15272,10607,15267,10619,15256,10631,15231,10614,15182,10535,15118,10389,15042,10167,14963,9787,14883,9447,14800,9115,14710,8665,14615,8318,14514,7911,14411,7507,14279,7198,15314,9675,15313,9683,15309,9712,15298,9759,15277,9797,15229,9773,15166,9668,15084,9487,14995,9274,14898,8910,14800,8539,14697,8234,14590,7790,14479,7409,14367,7067,14178,6621,15337,8619,15337,8631,15333,8677,15325,8769,15305,8871,15264,8940,15202,8909,15119,8775,15022,8565,14916,8328,14804,8009,14688,7614,14569,7287,14448,6888,14321,6483,14088,6171,15350,7402,15350,7419,15347,7480,15340,7613,15322,7804,15287,7973,15229,8057,15148,8012,15046,7846,14933,7611,14810,7357,14682,7069,14552,6656,14421,6316,14251,5948,14007,5528,15356,5942,15356,5977,15353,6119,15348,6294,15332,6551,15302,6824,15249,7044,15171,7122,15070,7050,14949,6861,14818,6611,14679,6349,14538,6067,14398,5651,14189,5311,13935,4958,15359,4123,15359,4153,15356,4296,15353,4646,15338,5160,15311,5508,15263,5829,15188,6042,15088,6094,14966,6001,14826,5796,14678,5543,14527,5287,14377,4985,14133,4586,13869,4257,15360,1563,15360,1642,15358,2076,15354,2636,15341,3350,15317,4019,15273,4429,15203,4732,15105,4911,14981,4932,14836,4818,14679,4621,14517,4386,14359,4156,14083,3795,13808,3437,15360,122,15360,137,15358,285,15355,636,15344,1274,15322,2177,15281,2765,15215,3223,15120,3451,14995,3569,14846,3567,14681,3466,14511,3305,14344,3121,14037,2800,13753,2467,15360,0,15360,1,15359,21,15355,89,15346,253,15325,479,15287,796,15225,1148,15133,1492,15008,1749,14856,1882,14685,1886,14506,1783,14324,1608,13996,1398,13702,1183]),Ji=null;function M1(){return Ji===null&&(Ji=new hi(S1,16,16,Gs,Ni),Ji.name="DFG_LUT",Ji.minFilter=cn,Ji.magFilter=cn,Ji.wrapS=vi,Ji.wrapT=vi,Ji.generateMipmaps=!1,Ji.needsUpdate=!0),Ji}var yu=class{constructor(t={}){let{canvas:e=Jm(),context:n=null,depth:i=!0,stencil:r=!1,alpha:o=!1,antialias:a=!1,premultipliedAlpha:l=!0,preserveDrawingBuffer:c=!1,powerPreference:u="default",failIfMajorPerformanceCaveat:f=!1,reversedDepthBuffer:h=!1,outputBufferType:d=Fn}=t;this.isWebGLRenderer=!0;let g;if(n!==null){if(typeof WebGLRenderingContext<"u"&&n instanceof WebGLRenderingContext)throw new Error("THREE.WebGLRenderer: WebGL 1 is not supported since r163.");g=n.getContextAttributes().alpha}else g=o;let x=d,p=new Set([Bc,Fc,Uc]),m=new Set([Fn,Li,So,Sr,Lc,Nc]),v=new Uint32Array(4),S=new Int32Array(4),_={textures:[],min:[],max:[],resolution:[],intensity:[]},b=null,w=null,y=[],M=[],E=null;this.domElement=e,this.debug={checkShaderErrors:!0,diagnostics:{keywords:!1},onShaderError:null},this.autoClear=!0,this.autoClearColor=!0,this.autoClearDepth=!0,this.autoClearStencil=!0,this.sortObjects=!0,this.clippingPlanes=[],this.localClippingEnabled=!1,this.toneMapping=Yi,this.toneMappingExposure=1,this.transmissionResolutionScale=1;let T=this,C=!1,P=null,I=null,L=null,F=null;this._outputColorSpace=gn;let k=0,G=0,X=null,U=-1,V=null,W=new ce,J=new ce,at=null,Z=new Ot(0),ut=0,dt=e.width,Et=e.height,rt=1,Rt=null,Zt=null,H=new ce(0,0,dt,Et),st=new ce(0,0,dt,Et),At=!1,ht=new Wi,Vt=new fc,Jt=!1,Qt=!1,re=new wt,on=new D,ze=new ce,Le={background:null,fog:null,environment:null,overrideMaterial:null,isScene:!0},an=!1;function ln(){return X===null?rt:1}let z=n;function pn(R,O){return e.getContext(R,O)}let De,Ue,ft,Ze,zt,Xt,N,A,q,ot,nt,mt,xt,tt,et,gt,Ct,B,Q,lt,pt,_t,St;try{let R={alpha:!0,depth:i,stencil:r,antialias:a,premultipliedAlpha:l,preserveDrawingBuffer:c,powerPreference:u,failIfMajorPerformanceCaveat:f};if("setAttribute"in e&&e.setAttribute("data-engine",`three.js r${"188"}`),e.addEventListener("webglcontextlost",ne,!1),e.addEventListener("webglcontextrestored",Nt,!1),e.addEventListener("webglcontextcreationerror",Mt,!1),z===null){let O="webgl2";if(z=pn(O,R),z===null)throw pn(O)?new Error("THREE.WebGLRenderer: Error creating WebGL context with your selected attributes."):new Error("THREE.WebGLRenderer: Error creating WebGL context.")}Ht()}catch(R){throw e.removeEventListener("webglcontextlost",ne,!1),e.removeEventListener("webglcontextrestored",Nt,!1),e.removeEventListener("webglcontextcreationerror",Mt,!1),Gt("WebGLRenderer: "+R.message),R}function Ht(){De=new NS(z),De.init(),pt=new m1(z,De),Ue=new MS(z,De,t,pt),ft=new d1(z,De),Ue.reversedDepthBuffer&&h&&ft.buffers.depth.setReversed(!0),I=z.createFramebuffer(),L=z.createFramebuffer(),F=z.createFramebuffer(),Ze=new FS(z),zt=new QM,Xt=new p1(z,De,ft,zt,Ue,pt,Ze),N=new LS(T),A=new Uy(z),_t=new _S(z,A),q=new DS(z,A,Ze,_t),ot=new OS(z,q,A,_t,Ze),B=new BS(z,Ue,Xt),et=new bS(zt),nt=new jM(T,N,De,Ue,_t,et),mt=new v1(T,zt),xt=new e1,tt=new a1(De),Ct=new vS(T,N,ft,ot,g,l),gt=new f1(T,ot,Ue),St=new _1(z,Ze,Ue,ft),Q=new SS(z,De,Ze),lt=new US(z,De,Ze),Ze.programs=nt.programs,T.capabilities=Ue,T.extensions=De,T.properties=zt,T.renderLists=xt,T.shadowMap=gt,T.state=ft,T.info=Ze}x!==Fn&&(E=new kS(x,e.width,e.height,a,i,r));let ct=new Kf(T,z);this.xr=ct,this.getContext=function(){return z},this.getContextAttributes=function(){return z.getContextAttributes()},this.forceContextLoss=function(){let R=De.get("WEBGL_lose_context");R&&R.loseContext()},this.forceContextRestore=function(){let R=De.get("WEBGL_lose_context");R&&R.restoreContext()},this.getPixelRatio=function(){return rt},this.setPixelRatio=function(R){R===void 0||R===rt||(rt=R,this.setSize(dt,Et,!1))},this.getSize=function(R){return R.set(dt,Et)},this.setSize=function(R,O,$=!0){if(ct.isPresenting){Ft("WebGLRenderer: Can't change size while VR device is presenting.");return}dt=R,Et=O,e.width=Math.floor(R*rt),e.height=Math.floor(O*rt),$===!0&&(e.style.width=R+"px",e.style.height=O+"px"),E!==null&&E.setSize(e.width,e.height),this.setViewport(0,0,R,O)},this.getDrawingBufferSize=function(R){return R.set(dt*rt,Et*rt).floor()},this.setDrawingBufferSize=function(R,O,$){dt=R,Et=O,rt=$,e.width=Math.floor(R*$),e.height=Math.floor(O*$),E!==null&&E.setSize(e.width,e.height),this.setViewport(0,0,R,O)},this.setEffects=function(R){if(x===Fn){Gt("WebGLRenderer: setEffects() requires outputBufferType set to HalfFloatType or FloatType.");return}if(R){for(let O=0;O<R.length;O++)if(R[O].isOutputPass===!0){Ft("WebGLRenderer: OutputPass is not needed in setEffects(). Tone mapping and color space conversion are applied automatically.");break}}E.setEffects(R||[])},this.getCurrentViewport=function(R){return R.copy(W)},this.getViewport=function(R){return R.copy(H)},this.setViewport=function(R,O,$,Y){R.isVector4?H.set(R.x,R.y,R.z,R.w):H.set(R,O,$,Y),ft.viewport(W.copy(H).multiplyScalar(ln()).round())},this.getScissor=function(R){return R.copy(st)},this.setScissor=function(R,O,$,Y){R.isVector4?st.set(R.x,R.y,R.z,R.w):st.set(R,O,$,Y),ft.scissor(J.copy(st).multiplyScalar(ln()).round())},this.getScissorTest=function(){return At},this.setScissorTest=function(R){ft.setScissorTest(At=R)},this.setOpaqueSort=function(R){Rt=R},this.setTransparentSort=function(R){Zt=R},this.getClearColor=function(R){return R.copy(Ct.getClearColor())},this.setClearColor=function(){Ct.setClearColor(...arguments)},this.getClearAlpha=function(){return Ct.getClearAlpha()},this.setClearAlpha=function(){Ct.setClearAlpha(...arguments)},this.clear=function(R=!0,O=!0,$=!0){let Y=0;if(R){let K=!1;if(X!==null){let yt=X.texture.format;K=p.has(yt)}if(K){let yt=X.texture.type,Pt=m.has(yt),vt=Ct.getClearColor(),Tt=Ct.getClearAlpha(),Bt=vt.r,qt=vt.g,fe=vt.b;Pt?(v[0]=Bt,v[1]=qt,v[2]=fe,v[3]=Tt,z.clearBufferuiv(z.COLOR,0,v)):(S[0]=Bt,S[1]=qt,S[2]=fe,S[3]=Tt,z.clearBufferiv(z.COLOR,0,S))}else Y|=z.COLOR_BUFFER_BIT}O&&(Y|=z.DEPTH_BUFFER_BIT,this.state.buffers.depth.setMask(!0)),$&&(Y|=z.STENCIL_BUFFER_BIT,this.state.buffers.stencil.setMask(4294967295)),Y!==0&&z.clear(Y)},this.clearColor=function(){this.clear(!0,!1,!1)},this.clearDepth=function(){this.clear(!1,!0,!1)},this.clearStencil=function(){this.clear(!1,!1,!0)},this.setNodesHandler=function(R){R.setRenderer(this),P=R},this.dispose=function(){e.removeEventListener("webglcontextlost",ne,!1),e.removeEventListener("webglcontextrestored",Nt,!1),e.removeEventListener("webglcontextcreationerror",Mt,!1),E!==null&&E.dispose(),Ct.dispose(),xt.dispose(),tt.dispose(),Xt.dispose(),zt.dispose(),N.dispose(),ot.dispose(),q.dispose(),_t.dispose(),St.dispose(),nt.dispose(),ct.dispose(),ct.removeEventListener("sessionstart",vp),ct.removeEventListener("sessionend",_p),tr.stop()};function ne(R){R.preventDefault(),pa("WebGLRenderer: Context Lost."),C=!0}function Nt(){pa("WebGLRenderer: Context Restored."),C=!1;let R=Ze.autoReset,O=gt.enabled,$=gt.autoUpdate,Y=gt.needsUpdate,K=gt.type;Ht(),Ze.autoReset=R,gt.enabled=O,gt.autoUpdate=$,gt.needsUpdate=Y,gt.type=K}function Mt(R){Gt("WebGLRenderer: A WebGL context could not be created. Reason: ",R.statusMessage)}function ie(R){let O=R.target;O.removeEventListener("dispose",ie),fn(O)}function fn(R){Ei(R),zt.remove(R)}function Ei(R){let O=zt.get(R).programs;O!==void 0&&(O.forEach(function($){nt.releaseProgram($)}),(R.isShaderMaterial||R.isNodeMaterial)&&nt.releaseShaderCache(R))}this.renderBufferDirect=function(R,O,$,Y,K,yt){O===null&&(O=Le);let Pt=K.isMesh&&K.matrixWorld.determinantAffine()<0,vt=Ex(R,O,$,Y,K);ft.setMaterial(Y,Pt);let Tt=$.index,Bt=1;if(Y.wireframe===!0){if(Tt=q.getWireframeAttribute($),Tt===void 0)return;Bt=2}let qt=$.drawRange,fe=$.attributes.position,Lt=qt.start*Bt,le=(qt.start+qt.count)*Bt;yt!==null&&(Lt=Math.max(Lt,yt.start*Bt),le=Math.min(le,(yt.start+yt.count)*Bt)),Tt!==null?(Lt=Math.max(Lt,0),le=Math.min(le,Tt.count)):fe!=null&&(Lt=Math.max(Lt,0),le=Math.min(le,fe.count));let Je=le-Lt;if(Je<0||Je===1/0)return;_t.setup(K,Y,vt,$,Tt);let ke,Fe=Q;if(Tt!==null&&(ke=A.get(Tt),Fe=lt,Fe.setIndex(ke)),K.isMesh)Y.wireframe===!0?(ft.setLineWidth(Y.wireframeLinewidth*ln()),Fe.setMode(z.LINES)):Fe.setMode(z.TRIANGLES);else if(K.isLine){let In=Y.linewidth;In===void 0&&(In=1),ft.setLineWidth(In*ln()),K.isLineSegments?Fe.setMode(z.LINES):K.isLineLoop?Fe.setMode(z.LINE_LOOP):Fe.setMode(z.LINE_STRIP)}else K.isPoints?Fe.setMode(z.POINTS):K.isSprite&&Fe.setMode(z.TRIANGLES);if(K.isBatchedMesh)if(De.get("WEBGL_multi_draw"))Fe.renderMultiDraw(K._multiDrawStarts,K._multiDrawCounts,K._multiDrawCount);else{let In=K._multiDrawStarts,It=K._multiDrawCounts,kn=K._multiDrawCount,Me=Tt?A.get(Tt).bytesPerElement:1,er=zt.get(Y).currentProgram.getUniforms();for(let Ln=0;Ln<kn;Ln++)er.setValue(z,"_gl_DrawID",Ln),Fe.render(In[Ln]/Me,It[Ln])}else if(K.isInstancedMesh)Fe.renderInstances(Lt,Je,K.count);else if($.isInstancedBufferGeometry){let In=$._maxInstanceCount!==void 0?$._maxInstanceCount:1/0,It=Math.min($.instanceCount,In);Fe.renderInstances(Lt,Je,It)}else Fe.render(Lt,Je)};function yp(R,O,$,Y){P!==null&&R.isNodeMaterial&&P.setObject(Y,R),Jt===!0&&et.setState(R,$,!1),R.transparent===!0&&R.side===pe&&R.forceSinglePass===!1?(R.side=_n,R.needsUpdate=!0,ta(R,O,Y),R.side=Yn,R.needsUpdate=!0,ta(R,O,Y),R.side=pe):ta(R,O,Y)}this.compile=function(R,O,$=null){$===null&&($=R),P!==null&&P.renderStart(R,O,$),w=tt.get($),w.init(O),M.push(w),$.traverseVisible(function(K){K.isLight&&K.layers.test(O.layers)&&(w.pushLight(K),K.castShadow&&w.pushShadow(K))}),R!==$&&R.traverseVisible(function(K){K.isLight&&K.layers.test(O.layers)&&(w.pushLight(K),K.castShadow&&w.pushShadow(K))}),w.setupLights(),P!==null&&P.updateLights(w.state.lightsArray),Qt=this.localClippingEnabled,Jt=et.init(this.clippingPlanes,Qt),Jt===!0&&et.setGlobalState(this.clippingPlanes,O),P!==null&&gt.render(w.state.shadowsArray,$,O);let Y=new Set;return R.traverse(function(K){if(!(K.isMesh||K.isPoints||K.isLine||K.isSprite))return;let yt=K.material;if(yt)if(Array.isArray(yt))for(let Pt=0;Pt<yt.length;Pt++){let vt=yt[Pt];yp(vt,$,O,K),Y.add(vt)}else yp(yt,$,O,K),Y.add(yt)}),w=M.pop(),P!==null&&P.renderEnd(),Y},this.compileAsync=function(R,O,$=null){let Y=this.compile(R,O,$);return new Promise(K=>{function yt(){if(Y.forEach(function(Pt){let Tt=zt.get(Pt).currentProgram;(Tt===void 0||Tt.isReady())&&Y.delete(Pt)}),Y.size===0){K(R);return}setTimeout(yt,10)}De.get("KHR_parallel_shader_compile")!==null?yt():setTimeout(yt,10)})};let yh=null;function wx(R){yh&&yh(R)}function vp(){tr.stop()}function _p(){tr.start()}let tr=new Tg;tr.setAnimationLoop(wx),typeof self<"u"&&tr.setContext(self),this.setAnimationLoop=function(R){yh=R,ct.setAnimationLoop(R),R===null?tr.stop():tr.start()},ct.addEventListener("sessionstart",vp),ct.addEventListener("sessionend",_p),this.render=function(R,O){if(O!==void 0&&O.isCamera!==!0){Gt("WebGLRenderer.render: camera is not an instance of THREE.Camera.");return}if(C===!0)return;P!==null&&P.renderStart(R,O);let $=ct.enabled===!0&&ct.isPresenting===!0,Y=E!==null&&(X===null||$)&&E.begin(T,X);if(R.matrixWorldAutoUpdate===!0&&R.updateMatrixWorld(),O.parent===null&&O.matrixWorldAutoUpdate===!0&&O.updateMatrixWorld(),ct.enabled===!0&&ct.isPresenting===!0&&(E===null||E.isCompositing()===!1)&&(ct.cameraAutoUpdate===!0&&ct.updateCamera(O),O=ct.getCamera()),R.isScene===!0&&R.onBeforeRender(T,R,O,X),w=tt.get(R,M.length),w.init(O),w.state.textureUnits=Xt.getTextureUnits(),M.push(w),re.multiplyMatrices(O.projectionMatrix,O.matrixWorldInverse),O.isArrayCamera?Vt.setFromArrayCamera(O):ht.setFromProjectionMatrix(re,_i,O.reversedDepth),Qt=this.localClippingEnabled,Jt=et.init(this.clippingPlanes,Qt),b=xt.get(R,y.length),b.init(),y.push(b),this.info.render.frame++,ct.enabled===!0&&ct.isPresenting===!0){let Pt=T.xr.getDepthSensingMesh();Pt!==null&&vh(Pt,O,-1/0,T.sortObjects)}vh(R,O,0,T.sortObjects),b.finish(),P!==null&&P.updateLights(w.state.lightsArray),T.sortObjects===!0&&b.sort(Rt,Zt),an=ct.enabled===!1||ct.isPresenting===!1||ct.hasDepthSensing()===!1,an&&Ct.addToRenderList(b,R),this.info.autoReset===!0&&this.info.reset(),Jt===!0&&et.beginShadows();let K=w.state.shadowsArray;if(gt.render(K,R,O),Jt===!0&&et.endShadows(),(Y&&E.hasRenderPass())===!1){let Pt=b.opaque,vt=b.transmissive;if(w.setupLights(),O.isArrayCamera){let Tt=O.cameras;if(vt.length>0)for(let Bt=0,qt=Tt.length;Bt<qt;Bt++){let fe=Tt[Bt];Mp(Pt,vt,R,fe)}an&&Ct.render(R);for(let Bt=0,qt=Tt.length;Bt<qt;Bt++){let fe=Tt[Bt];Sp(b,R,fe,fe.viewport)}}else vt.length>0&&Mp(Pt,vt,R,O),an&&Ct.render(R),Sp(b,R,O)}X!==null&&G===0&&(Xt.updateMultisampleRenderTarget(X),Xt.updateRenderTargetMipmap(X)),Y&&E.end(T),R.isScene===!0&&R.onAfterRender(T,R,O),_t.resetDefaultState(),U=-1,V=null,M.pop(),M.length>0?(w=M[M.length-1],Xt.setTextureUnits(w.state.textureUnits),Jt===!0&&et.setGlobalState(T.clippingPlanes,w.state.camera)):w=null,y.pop(),y.length>0?b=y[y.length-1]:b=null,P!==null&&P.renderEnd()};function vh(R,O,$,Y){if(R.visible===!1)return;if(R.layers.test(O.layers)){if(R.isGroup)$=R.renderOrder;else if(R.isLOD)R.autoUpdate===!0&&R.update(O);else if(R.isLight)w.pushLight(R),R.castShadow&&w.pushShadow(R);else if(R.isSprite){let Pt=O.isArrayCamera?Vt:ht;if(!R.frustumCulled||R.intersectsFrustum(Pt)){Y&&ze.setFromMatrixPosition(R.matrixWorld).applyMatrix4(re);let vt=ot.update(R),Tt=R.material;Tt.visible&&b.push(R,vt,Tt,$,ze.z,null,O)}}else if(R.isMesh||R.isLine||R.isPoints){let Pt=O.isArrayCamera?Vt:ht;if(!R.frustumCulled||R.intersectsFrustum(Pt)){let vt=ot.update(R),Tt=R.material;if(Y&&(R.boundingSphere!==void 0?(R.boundingSphere===null&&R.computeBoundingSphere(),ze.copy(R.boundingSphere.center)):(vt.boundingSphere===null&&vt.computeBoundingSphere(),ze.copy(vt.boundingSphere.center)),ze.applyMatrix4(R.matrixWorld).applyMatrix4(re)),Array.isArray(Tt)){let Bt=vt.groups;for(let qt=0,fe=Bt.length;qt<fe;qt++){let Lt=Bt[qt],le=Tt[Lt.materialIndex];le&&le.visible&&b.push(R,vt,le,$,ze.z,Lt,O)}}else Tt.visible&&b.push(R,vt,Tt,$,ze.z,null,O)}}}let yt=R.children;for(let Pt=0,vt=yt.length;Pt<vt;Pt++)vh(yt[Pt],O,$,Y)}function Sp(R,O,$,Y){let{opaque:K,transmissive:yt,transparent:Pt}=R;w.setupLightsView($),Jt===!0&&et.setGlobalState(T.clippingPlanes,$),Y&&ft.viewport(W.copy(Y)),K.length>0&&Sl(K,O,$),yt.length>0&&Sl(yt,O,$),Pt.length>0&&Sl(Pt,O,$),ft.buffers.depth.setTest(!0),ft.buffers.depth.setMask(!0),ft.buffers.color.setMask(!0),ft.setPolygonOffset(!1)}function Mp(R,O,$,Y){if(($.isScene===!0?$.overrideMaterial:null)!==null)return;if(w.state.transmissionRenderTarget[Y.id]===void 0){let Lt=De.has("EXT_color_buffer_half_float")||De.has("EXT_color_buffer_float");w.state.transmissionRenderTarget[Y.id]=new Wn(1,1,{generateMipmaps:!0,type:Lt?Ni:Fn,minFilter:ni,samples:Math.max(4,Ue.samples),stencilBuffer:r,resolveDepthBuffer:!1,resolveStencilBuffer:!1,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,colorSpace:oe.workingColorSpace})}let yt=w.state.transmissionRenderTarget[Y.id],Pt=Y.viewport||W;yt.setSize(Pt.z*T.transmissionResolutionScale,Pt.w*T.transmissionResolutionScale);let vt=T.getRenderTarget(),Tt=T.getActiveCubeFace(),Bt=T.getActiveMipmapLevel();T.setRenderTarget(yt),T.getClearColor(Z),ut=T.getClearAlpha(),ut<1&&T.setClearColor(16777215,.5),T.clear(),an&&Ct.render($);let qt=T.toneMapping;T.toneMapping=Yi;let fe=Y.viewport;if(Y.viewport!==void 0&&(Y.viewport=void 0),w.setupLightsView(Y),Jt===!0&&et.setGlobalState(T.clippingPlanes,Y),Sl(R,$,Y),Xt.updateMultisampleRenderTarget(yt),Xt.updateRenderTargetMipmap(yt),De.has("WEBGL_multisampled_render_to_texture")===!1){let Lt=!1;for(let le=0,Je=O.length;le<Je;le++){let ke=O[le],{object:Fe,geometry:In,material:It,group:kn}=ke;if(It.side===pe&&Fe.layers.test(Y.layers)){let Me=It.side;It.side=_n,It.needsUpdate=!0,bp(Fe,$,Y,In,It,kn),It.side=Me,It.needsUpdate=!0,Lt=!0}}Lt===!0&&(Xt.updateMultisampleRenderTarget(yt),Xt.updateRenderTargetMipmap(yt))}T.setRenderTarget(vt,Tt,Bt),T.setClearColor(Z,ut),fe!==void 0&&(Y.viewport=fe),T.toneMapping=qt}function Sl(R,O,$){let Y=O.isScene===!0?O.overrideMaterial:null;for(let K=0,yt=R.length;K<yt;K++){let Pt=R[K],{object:vt,geometry:Tt,group:Bt}=Pt,qt=Pt.material;qt.allowOverride===!0&&Y!==null&&(qt=Y),vt.layers.test($.layers)&&bp(vt,O,$,Tt,qt,Bt)}}function bp(R,O,$,Y,K,yt){P!==null&&K.isNodeMaterial&&P.setObject(R,K),R.onBeforeRender(T,O,$,Y,K,yt),R.modelViewMatrix.multiplyMatrices($.matrixWorldInverse,R.matrixWorld),R.normalMatrix.getNormalMatrix(R.modelViewMatrix),K.onBeforeRender(T,O,$,Y,R,yt),K.transparent===!0&&K.side===pe&&K.forceSinglePass===!1?(K.side=_n,K.needsUpdate=!0,T.renderBufferDirect($,O,Y,K,R,yt),K.side=Yn,K.needsUpdate=!0,T.renderBufferDirect($,O,Y,K,R,yt),K.side=pe):T.renderBufferDirect($,O,Y,K,R,yt),R.onAfterRender(T,O,$,Y,K,yt)}function wp(R){let O=0;for(let $ of R)$.texture!==null&&O++;return O}function ta(R,O,$){O.isScene!==!0&&(O=Le);let Y=zt.get(R),K=w.state.lights,yt=w.state.shadowsArray,Pt=K.state.version,vt=nt.getParameters(R,K.state,yt,O,$,w.state.lightProbeGridArray),Tt=nt.getProgramCacheKey(vt),Bt=Y.programs;Y.environment=R.isMeshStandardMaterial||R.isMeshLambertMaterial||R.isMeshPhongMaterial?O.environment:null,Y.fog=O.fog;let qt=R.isMeshStandardMaterial||R.isMeshLambertMaterial&&!R.envMap||R.isMeshPhongMaterial&&!R.envMap;Y.envMap=N.get(R.envMap||Y.environment,qt),Y.envMapRotation=Y.environment!==null&&R.envMap===null?O.environmentRotation:R.envMapRotation,Bt===void 0&&(R.addEventListener("dispose",ie),Bt=new Map,Y.programs=Bt,Y.programVariants=new Map);let fe=Bt.get(Tt);if(fe!==void 0){if(Y.currentProgram===fe&&Y.lightsStateVersion===Pt)return Ep(R,vt),fe}else vt.uniforms=nt.getUniforms(R),P!==null&&R.isNodeMaterial&&P.build(R,$,vt),R.onBeforeCompile(vt,T),fe=nt.acquireProgram(vt,Tt),Bt.set(Tt,fe),Y.uniforms=vt.uniforms;let Lt=Y.uniforms;return(!R.isShaderMaterial&&!R.isRawShaderMaterial||R.clipping===!0)&&(Lt.clippingPlanes=et.uniform),Ep(R,vt),Y.needsLights=Rx(R),Y.lightsStateVersion=Pt,Y.needsLights&&(Lt.ambientLightColor.value=K.state.ambient,Lt.sunLights.value=K.state.sun,Lt.sunLightShadows.value=K.state.sunShadow,Lt.directionalLights.value=K.state.directional,Lt.directionalLightShadows.value=K.state.directionalShadow,Lt.spotLights.value=K.state.spot,Lt.spotLightShadows.value=K.state.spotShadow,Lt.rectAreaLights.value=K.state.rectArea,Lt.ltc_1.value=K.state.rectAreaLTC1,Lt.ltc_2.value=K.state.rectAreaLTC2,Lt.pointLights.value=K.state.point,Lt.pointLightShadows.value=K.state.pointShadow,Lt.hemisphereLights.value=K.state.hemi,Lt.sunShadowMatrix.value=K.state.sunShadowMatrix,Lt.sunShadowCascade.value=K.state.sunShadowCascade,Lt.directionalShadowMatrix.value=K.state.directionalShadowMatrix,Lt.spotLightMatrix.value=K.state.spotLightMatrix,Lt.spotLightMap.value=K.state.spotLightMap,Lt.pointShadowMatrix.value=K.state.pointShadowMatrix),Y.numLightProbeGrids=wp(w.state.lightProbeGridArray),Y.currentProgram=fe,Y.uniformsList=null,fe}function Tx(R,O,$,Y,K){let yt=zt.get(R),Pt=yt.currentProgram.id+","+Y+","+K,vt=yt.programVariants.get(Pt);return vt===void 0?(vt=ta(R,O,$),yt.programVariants.set(Pt,vt)):(yt.currentProgram=vt,yt.uniformsList=null,yt.outputColorSpace=Y,yt.toneMapping=K),vt}function Tp(R){if(R.uniformsList===null){let O=R.currentProgram.getUniforms();R.uniformsList=Eo.seqWithValue(O.seq,R.uniforms)}return R.uniformsList}function Ep(R,O){let $=zt.get(R);$.outputColorSpace=O.outputColorSpace,$.batching=O.batching,$.batchingColor=O.batchingColor,$.instancing=O.instancing,$.instancingColor=O.instancingColor,$.instancingMorph=O.instancingMorph,$.skinning=O.skinning,$.morphTargets=O.morphTargets,$.morphNormals=O.morphNormals,$.morphColors=O.morphColors,$.morphTargetsCount=O.morphTargetsCount,$.numClippingPlanes=O.numClippingPlanes,$.numIntersection=O.numClipIntersection,$.vertexAlphas=O.vertexAlphas,$.vertexTangents=O.vertexTangents,$.toneMapping=O.toneMapping}function Ex(R,O,$,Y,K){O.isScene!==!0&&(O=Le),Xt.resetTextureUnits();let yt=O.fog,Pt=Y.isMeshStandardMaterial||Y.isMeshLambertMaterial||Y.isMeshPhongMaterial?O.environment:null,vt=X===null?T.outputColorSpace:X.isXRRenderTarget===!0?X.texture.colorSpace:oe.workingColorSpace,Tt=Y.isMeshStandardMaterial||Y.isMeshLambertMaterial&&!Y.envMap||Y.isMeshPhongMaterial&&!Y.envMap,Bt=N.get(Y.envMap||Pt,Tt),qt=Y.vertexColors===!0&&!!$.attributes.color&&$.attributes.color.itemSize===4,fe=!!$.attributes.tangent&&(!!Y.normalMap||Y.anisotropy>0),Lt=!!$.morphAttributes.position,le=!!$.morphAttributes.normal,Je=!!$.morphAttributes.color,ke=Yi;Y.toneMapped&&(X===null||X.isXRRenderTarget===!0)&&(ke=T.toneMapping);let Fe=$.morphAttributes.position||$.morphAttributes.normal||$.morphAttributes.color,In=Fe!==void 0?Fe.length:0,It=zt.get(Y),kn=w.state.lights;if(Jt===!0&&(Qt===!0||R!==V)){let He=R===V&&Y.id===U;et.setState(Y,R,He)}let Me=!1,er=!1;Y.version===It.__version?It.needsLights&&It.lightsStateVersion!==kn.state.version||K.isBatchedMesh&&It.batching===!1||!K.isBatchedMesh&&It.batching===!0||K.isBatchedMesh&&It.batchingColor===!0&&K._colorsTexture===null||K.isBatchedMesh&&It.batchingColor===!1&&K._colorsTexture!==null||K.isInstancedMesh&&It.instancing===!1||!K.isInstancedMesh&&It.instancing===!0||K.isSkinnedMesh&&It.skinning===!1||!K.isSkinnedMesh&&It.skinning===!0||K.isInstancedMesh&&It.instancingColor===!0&&K.instanceColor===null||K.isInstancedMesh&&It.instancingColor===!1&&K.instanceColor!==null||K.isInstancedMesh&&It.instancingMorph===!0&&K.morphTexture===null||K.isInstancedMesh&&It.instancingMorph===!1&&K.morphTexture!==null||It.envMap!==Bt||Y.fog===!0&&It.fog!==yt||It.numClippingPlanes!==void 0&&(It.numClippingPlanes!==et.numPlanes||It.numIntersection!==et.numIntersection)||It.vertexAlphas!==qt||It.vertexTangents!==fe||It.morphTargets!==Lt||It.morphNormals!==le||It.morphColors!==Je||It.morphTargetsCount!==In||It.numLightProbeGrids!==wp(w.state.lightProbeGridArray)?Me=!0:(It.outputColorSpace!==vt||It.toneMapping!==ke)&&(er=!0):(Me=!0,It.__version=Y.version);let Ln=It.currentProgram;(Me===!0||er===!0)&&(Ln=er===!0?Tx(Y,O,K,vt,ke):ta(Y,O,K),P&&Y.isNodeMaterial&&P.onUpdateProgram(Y,Ln,It));let Ml=!1,Ls=!1,nr=!1,xe=Ln.getUniforms(),wn=It.uniforms;if(ft.useProgram(Ln.program)&&(Ml=!0,Ls=!0,nr=!0),Y.id!==U&&(U=Y.id,Ls=!0),Ml||V!==R){ft.buffers.depth.getReversed()&&R.reversedDepth!==!0&&(R._reversedDepth=!0,R.updateProjectionMatrix()),xe.setValue(z,"projectionMatrix",R.projectionMatrix),xe.setValue(z,"viewMatrix",R.matrixWorldInverse);let mn=xe.map.cameraPosition;mn!==void 0&&mn.setValue(z,on.setFromMatrixPosition(R.matrixWorld)),Ue.logarithmicDepthBuffer&&xe.setValue(z,"logDepthBufFC",2/(Math.log(R.far+1)/Math.LN2)),(Y.isMeshPhongMaterial||Y.isMeshToonMaterial||Y.isMeshLambertMaterial||Y.isMeshBasicMaterial||Y.isMeshStandardMaterial||Y.isShaderMaterial)&&xe.setValue(z,"isOrthographic",R.isOrthographicCamera===!0),V!==R&&(V=R,Ls=!0,nr=!0)}if(It.needsLights&&(kn.state.sunShadowMap.length>0&&xe.setValue(z,"sunShadowMap",kn.state.sunShadowMap,Xt),kn.state.directionalShadowMap.length>0&&xe.setValue(z,"directionalShadowMap",kn.state.directionalShadowMap,Xt),kn.state.spotShadowMap.length>0&&xe.setValue(z,"spotShadowMap",kn.state.spotShadowMap,Xt),kn.state.pointShadowMap.length>0&&xe.setValue(z,"pointShadowMap",kn.state.pointShadowMap,Xt)),K.isSkinnedMesh){xe.setOptional(z,K,"bindMatrix"),xe.setOptional(z,K,"bindMatrixInverse");let He=K.skeleton;He&&(He.boneTexture===null&&He.computeBoneTexture(),xe.setValue(z,"boneTexture",He.boneTexture,Xt))}K.isBatchedMesh&&(xe.setOptional(z,K,"batchingTexture"),xe.setValue(z,"batchingTexture",K._matricesTexture,Xt),xe.setOptional(z,K,"batchingIdTexture"),xe.setValue(z,"batchingIdTexture",K._indirectTexture,Xt),xe.setOptional(z,K,"batchingColorTexture"),K._colorsTexture!==null&&xe.setValue(z,"batchingColorTexture",K._colorsTexture,Xt));let Ai=$.morphAttributes;if((Ai.position!==void 0||Ai.normal!==void 0||Ai.color!==void 0)&&B.update(K,$,Ln),(Ls||It.receiveShadow!==K.receiveShadow)&&(It.receiveShadow=K.receiveShadow,xe.setValue(z,"receiveShadow",K.receiveShadow)),(Y.isMeshStandardMaterial||Y.isMeshLambertMaterial||Y.isMeshPhongMaterial)&&Y.envMap===null&&O.environment!==null&&(wn.envMapIntensity.value=O.environmentIntensity),wn.dfgLUT!==void 0&&(wn.dfgLUT.value=M1()),Ls){if(xe.setValue(z,"toneMappingExposure",T.toneMappingExposure),It.needsLights&&Ax(wn,nr),yt&&Y.fog===!0&&mt.refreshFogUniforms(wn,yt),mt.refreshMaterialUniforms(wn,Y,rt,Et,w.state.transmissionRenderTarget[R.id]),It.needsLights&&It.numLightProbeGrids>0){let He=_,mn=0;for(let Oi of w.state.lightProbeGridArray)Oi.texture!==null&&(He.textures[mn]=Oi.texture,He.min[mn]=Oi.boundingBox.min,He.max[mn]=Oi.boundingBox.max,He.resolution[mn]=Oi.resolution,He.intensity[mn]=Oi.intensity,mn++);for(let Oi in He)He[Oi].length=mn;wn.probesSH.value=He.textures,wn.probesMin.value=He.min,wn.probesMax.value=He.max,wn.probesResolution.value=He.resolution,wn.probesIntensity.value=He.intensity}Eo.upload(z,Tp(It),wn,Xt)}if(Y.isShaderMaterial&&Y.uniformsNeedUpdate===!0&&(Eo.upload(z,Tp(It),wn,Xt),Y.uniformsNeedUpdate=!1),Y.isSpriteMaterial&&xe.setValue(z,"center",K.center),xe.setValue(z,"modelViewMatrix",K.modelViewMatrix),xe.setValue(z,"normalMatrix",K.normalMatrix),xe.setValue(z,"modelMatrix",K.matrixWorld),Y.uniformsGroups!==void 0){let He=Y.uniformsGroups;for(let mn=0,Oi=He.length;mn<Oi;mn++){let Rp=He[mn];St.update(Rp,Ln),St.bind(Rp,Ln)}}return Ln}function Ax(R,O){R.ambientLightColor.needsUpdate=O,R.sunLights.needsUpdate=O,R.sunLightShadows.needsUpdate=O,R.directionalLights.needsUpdate=O,R.directionalLightShadows.needsUpdate=O,R.pointLights.needsUpdate=O,R.pointLightShadows.needsUpdate=O,R.spotLights.needsUpdate=O,R.spotLightShadows.needsUpdate=O,R.rectAreaLights.needsUpdate=O,R.hemisphereLights.needsUpdate=O}function Rx(R){return R.isMeshLambertMaterial||R.isMeshToonMaterial||R.isMeshPhongMaterial||R.isMeshStandardMaterial||R.isShadowMaterial||R.isShaderMaterial&&R.lights===!0}this.getActiveCubeFace=function(){return k},this.getActiveMipmapLevel=function(){return G},this.getRenderTarget=function(){return X},this.setRenderTargetTextures=function(R,O,$){let Y=zt.get(R);Y.__autoAllocateDepthBuffer=R.resolveDepthBuffer===!1,Y.__autoAllocateDepthBuffer===!1&&(Y.__useRenderToTexture=!1),zt.get(R.texture).__webglTexture=O,zt.get(R.depthTexture).__webglTexture=Y.__autoAllocateDepthBuffer?void 0:$,Y.__hasExternalTextures=!0},this.setRenderTargetFramebuffer=function(R,O){let $=zt.get(R);$.__webglFramebuffer=O,$.__useDefaultFramebuffer=O===void 0},this.setRenderTarget=function(R,O=0,$=0){X=R,k=O,G=$;let Y=null,K=!1,yt=!1;if(R){let vt=zt.get(R);if(vt.__useDefaultFramebuffer!==void 0){ft.bindFramebuffer(z.FRAMEBUFFER,vt.__webglFramebuffer),W.copy(R.viewport),J.copy(R.scissor),at=R.scissorTest,ft.viewport(W),ft.scissor(J),ft.setScissorTest(at),U=-1;return}else if(vt.__webglFramebuffer===void 0)Xt.setupRenderTarget(R);else if(vt.__hasExternalTextures)Xt.rebindTextures(R,zt.get(R.texture).__webglTexture,zt.get(R.depthTexture).__webglTexture);else if(R.depthBuffer){let qt=R.depthTexture;if(vt.__boundDepthTexture!==qt){if(qt!==null&&zt.has(qt)&&(R.width!==qt.image.width||R.height!==qt.image.height))throw new Error("THREE.WebGLRenderer: Attached DepthTexture is initialized to the incorrect size.");Xt.setupDepthRenderbuffer(R)}}let Tt=R.texture;(Tt.isData3DTexture||Tt.isDataArrayTexture||Tt.isCompressedArrayTexture)&&(yt=!0);let Bt=zt.get(R).__webglFramebuffer;R.isWebGLCubeRenderTarget?(Array.isArray(Bt[O])?Y=Bt[O][$]:Y=Bt[O],K=!0):R.samples>0&&Xt.useMultisampledRTT(R)===!1?Y=zt.get(R).__webglMultisampledFramebuffer:Array.isArray(Bt)?Y=Bt[$]:Y=Bt,W.copy(R.viewport),J.copy(R.scissor),at=R.scissorTest}else W.copy(H).multiplyScalar(rt).round(),J.copy(st).multiplyScalar(rt).round(),at=At;if($!==0&&(Y=I),ft.bindFramebuffer(z.FRAMEBUFFER,Y)&&ft.drawBuffers(R,Y),ft.viewport(W),ft.scissor(J),ft.setScissorTest(at),K){let vt=zt.get(R.texture);z.framebufferTexture2D(z.FRAMEBUFFER,z.COLOR_ATTACHMENT0,z.TEXTURE_CUBE_MAP_POSITIVE_X+O,vt.__webglTexture,$)}else if(yt){let vt=O;for(let Tt=0;Tt<R.textures.length;Tt++){let Bt=zt.get(R.textures[Tt]);z.framebufferTextureLayer(z.FRAMEBUFFER,z.COLOR_ATTACHMENT0+Tt,Bt.__webglTexture,$,vt)}}else if(R!==null&&$!==0){let vt=zt.get(R.texture);z.framebufferTexture2D(z.FRAMEBUFFER,z.COLOR_ATTACHMENT0,z.TEXTURE_2D,vt.__webglTexture,$)}U=-1};function Ap(R){let O=zt.get(R);return(O.__readFormat!==R.format||O.__readType!==R.type)&&(O.__readFormat=R.format,O.__readType=R.type,O.__formatReadable=Ue.textureFormatReadable(R.format),O.__typeReadable=Ue.textureTypeReadable(R.type)),O}this.readRenderTargetPixels=function(R,O,$,Y,K,yt,Pt,vt=0){if(!(R&&R.isWebGLRenderTarget)){Gt("WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");return}let Tt=zt.get(R).__webglFramebuffer;if(R.isWebGLCubeRenderTarget&&Pt!==void 0&&(Tt=Tt[Pt]),Array.isArray(Tt)&&(Tt=Tt[0]),Tt){let Bt=ft.getBoundFramebuffer(z.READ_FRAMEBUFFER);ft.bindFramebuffer(z.READ_FRAMEBUFFER,Tt);try{let qt=R.textures[vt],fe=qt.format,Lt=qt.type;R.textures.length>1&&z.readBuffer(z.COLOR_ATTACHMENT0+vt);let le=Ap(qt);if(le.__formatReadable===!1){Gt("WebGLRenderer.readRenderTargetPixels: renderTarget is not in RGBA or implementation defined format.");return}if(le.__typeReadable===!1){Gt("WebGLRenderer.readRenderTargetPixels: renderTarget is not in UnsignedByteType or implementation defined type.");return}O>=0&&O<=R.width-Y&&$>=0&&$<=R.height-K&&z.readPixels(O,$,Y,K,pt.convert(fe),pt.convert(Lt),yt)}finally{ft.bindFramebuffer(z.READ_FRAMEBUFFER,Bt)}}},this.readRenderTargetPixelsAsync=async function(R,O,$,Y,K,yt,Pt,vt=0){if(!(R&&R.isWebGLRenderTarget))throw new Error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");let Tt=zt.get(R).__webglFramebuffer;if(R.isWebGLCubeRenderTarget&&Pt!==void 0&&(Tt=Tt[Pt]),Array.isArray(Tt)&&(Tt=Tt[0]),Tt)if(O>=0&&O<=R.width-Y&&$>=0&&$<=R.height-K){let Bt=ft.getBoundFramebuffer(z.READ_FRAMEBUFFER);ft.bindFramebuffer(z.READ_FRAMEBUFFER,Tt);let qt=R.textures[vt],fe=qt.format,Lt=qt.type;R.textures.length>1&&z.readBuffer(z.COLOR_ATTACHMENT0+vt);let le=Ap(qt);if(le.__formatReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in RGBA or implementation defined format.");if(le.__typeReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in UnsignedByteType or implementation defined type.");let Je=z.createBuffer();z.bindBuffer(z.PIXEL_PACK_BUFFER,Je),z.bufferData(z.PIXEL_PACK_BUFFER,yt.byteLength,z.STREAM_READ),z.readPixels(O,$,Y,K,pt.convert(fe),pt.convert(Lt),0),z.bindBuffer(z.PIXEL_PACK_BUFFER,null),ft.bindFramebuffer(z.READ_FRAMEBUFFER,Bt);let ke=z.fenceSync(z.SYNC_GPU_COMMANDS_COMPLETE,0);return z.flush(),await jm(z,ke,4),z.bindBuffer(z.PIXEL_PACK_BUFFER,Je),z.getBufferSubData(z.PIXEL_PACK_BUFFER,0,yt),z.bindBuffer(z.PIXEL_PACK_BUFFER,null),z.deleteBuffer(Je),z.deleteSync(ke),yt}else throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: requested read bounds are out of range.")},this.copyFramebufferToTexture=function(R,O=null,$=0){let Y=Math.pow(2,-$),K=Math.floor(R.image.width*Y),yt=Math.floor(R.image.height*Y),Pt=O!==null?O.x:0,vt=O!==null?O.y:0;Xt.setTexture2D(R,0),ft.activeTexture(z.TEXTURE0),z.copyTexSubImage2D(z.TEXTURE_2D,$,0,0,Pt,vt,K,yt),ft.unbindTexture()},this.copyTextureToTexture=function(R,O,$=null,Y=null,K=0,yt=0){let Pt,vt,Tt,Bt,qt,fe,Lt,le,Je,ke=R.isCompressedTexture?R.mipmaps[yt]:R.image;if($!==null)Pt=$.max.x-$.min.x,vt=$.max.y-$.min.y,Tt=$.isBox3?$.max.z-$.min.z:1,Bt=$.min.x,qt=$.min.y,fe=$.isBox3?$.min.z:0;else{let xe=Math.pow(2,-K);Pt=Math.floor(R.width*xe),vt=Math.floor(R.height*xe),R.isDataArrayTexture?Tt=ke.depth:R.isData3DTexture?Tt=Math.floor(ke.depth*xe):Tt=1,Bt=0,qt=0,fe=0}Y!==null?(Lt=Y.x,le=Y.y,Je=Y.z):(Lt=0,le=0,Je=0);let Fe=pt.convert(O.format),In=pt.convert(O.type),It;O.isData3DTexture?(Xt.setTexture3D(O,0),It=z.TEXTURE_3D):O.isDataArrayTexture||O.isCompressedArrayTexture?(Xt.setTexture2DArray(O,0),It=z.TEXTURE_2D_ARRAY):(Xt.setTexture2D(O,0),It=z.TEXTURE_2D),ft.activeTexture(z.TEXTURE0),ft.pixelStorei(z.UNPACK_FLIP_Y_WEBGL,O.flipY),ft.pixelStorei(z.UNPACK_PREMULTIPLY_ALPHA_WEBGL,O.premultiplyAlpha),ft.pixelStorei(z.UNPACK_ALIGNMENT,O.unpackAlignment);let kn=ft.getParameter(z.UNPACK_ROW_LENGTH),Me=ft.getParameter(z.UNPACK_IMAGE_HEIGHT),er=ft.getParameter(z.UNPACK_SKIP_PIXELS),Ln=ft.getParameter(z.UNPACK_SKIP_ROWS),Ml=ft.getParameter(z.UNPACK_SKIP_IMAGES);ft.pixelStorei(z.UNPACK_ROW_LENGTH,ke.width),ft.pixelStorei(z.UNPACK_IMAGE_HEIGHT,ke.height),ft.pixelStorei(z.UNPACK_SKIP_PIXELS,Bt),ft.pixelStorei(z.UNPACK_SKIP_ROWS,qt),ft.pixelStorei(z.UNPACK_SKIP_IMAGES,fe);let Ls=R.isDataArrayTexture||R.isData3DTexture,nr=O.isDataArrayTexture||O.isData3DTexture;if(R.isDepthTexture){let xe=zt.get(R),wn=zt.get(O),Ai=zt.get(xe.__renderTarget),He=zt.get(wn.__renderTarget);ft.bindFramebuffer(z.READ_FRAMEBUFFER,Ai.__webglFramebuffer),ft.bindFramebuffer(z.DRAW_FRAMEBUFFER,He.__webglFramebuffer);for(let mn=0;mn<Tt;mn++)Ls&&(z.framebufferTextureLayer(z.READ_FRAMEBUFFER,z.COLOR_ATTACHMENT0,zt.get(R).__webglTexture,K,fe+mn),z.framebufferTextureLayer(z.DRAW_FRAMEBUFFER,z.COLOR_ATTACHMENT0,zt.get(O).__webglTexture,yt,Je+mn)),z.blitFramebuffer(Bt,qt,Bt+Pt,qt+vt,Lt,le,Lt+Pt,le+vt,z.DEPTH_BUFFER_BIT,z.NEAREST);ft.bindFramebuffer(z.READ_FRAMEBUFFER,null),ft.bindFramebuffer(z.DRAW_FRAMEBUFFER,null)}else if(K!==0||R.isRenderTargetTexture||zt.has(R)){let xe=zt.get(R),wn=zt.get(O);ft.bindFramebuffer(z.READ_FRAMEBUFFER,L),ft.bindFramebuffer(z.DRAW_FRAMEBUFFER,F);for(let Ai=0;Ai<Tt;Ai++)Ls?z.framebufferTextureLayer(z.READ_FRAMEBUFFER,z.COLOR_ATTACHMENT0,xe.__webglTexture,K,fe+Ai):z.framebufferTexture2D(z.READ_FRAMEBUFFER,z.COLOR_ATTACHMENT0,z.TEXTURE_2D,xe.__webglTexture,K),nr?z.framebufferTextureLayer(z.DRAW_FRAMEBUFFER,z.COLOR_ATTACHMENT0,wn.__webglTexture,yt,Je+Ai):z.framebufferTexture2D(z.DRAW_FRAMEBUFFER,z.COLOR_ATTACHMENT0,z.TEXTURE_2D,wn.__webglTexture,yt),K!==0?z.blitFramebuffer(Bt,qt,Bt+Pt,qt+vt,Lt,le,Lt+Pt,le+vt,z.COLOR_BUFFER_BIT,z.NEAREST):nr?z.copyTexSubImage3D(It,yt,Lt,le,Je+Ai,Bt,qt,Pt,vt):z.copyTexSubImage2D(It,yt,Lt,le,Bt,qt,Pt,vt);ft.bindFramebuffer(z.READ_FRAMEBUFFER,null),ft.bindFramebuffer(z.DRAW_FRAMEBUFFER,null)}else nr?R.isDataTexture||R.isData3DTexture?z.texSubImage3D(It,yt,Lt,le,Je,Pt,vt,Tt,Fe,In,ke.data):O.isCompressedArrayTexture?z.compressedTexSubImage3D(It,yt,Lt,le,Je,ke.width,ke.height,Tt,Fe,ke.data):z.texSubImage3D(It,yt,Lt,le,Je,Pt,vt,Tt,Fe,In,ke):R.isDataTexture?z.texSubImage2D(z.TEXTURE_2D,yt,Lt,le,Pt,vt,Fe,In,ke.data):R.isCompressedTexture?z.compressedTexSubImage2D(z.TEXTURE_2D,yt,Lt,le,ke.width,ke.height,Fe,ke.data):z.texSubImage2D(z.TEXTURE_2D,yt,Lt,le,Pt,vt,Fe,In,ke);ft.pixelStorei(z.UNPACK_ROW_LENGTH,kn),ft.pixelStorei(z.UNPACK_IMAGE_HEIGHT,Me),ft.pixelStorei(z.UNPACK_SKIP_PIXELS,er),ft.pixelStorei(z.UNPACK_SKIP_ROWS,Ln),ft.pixelStorei(z.UNPACK_SKIP_IMAGES,Ml),yt===0&&O.generateMipmaps===!0&&O.mipmapsAutoUpdate===!0&&z.generateMipmap(It),ft.unbindTexture()},this.initRenderTarget=function(R){zt.get(R).__webglFramebuffer===void 0&&Xt.setupRenderTarget(R)},this.initTexture=function(R){R.isCubeTexture?Xt.setTextureCube(R,0):R.isData3DTexture?Xt.setTexture3D(R,0):R.isDataArrayTexture||R.isCompressedArrayTexture?Xt.setTexture2DArray(R,0):Xt.setTexture2D(R,0),ft.unbindTexture()},this.resetState=function(){k=0,G=0,X=null,ft.reset(),_t.reset()},typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}get coordinateSystem(){return _i}get outputColorSpace(){return this._outputColorSpace}set outputColorSpace(t){this._outputColorSpace=t;let e=this.getContext();e.drawingBufferColorSpace=oe._getDrawingBufferColorSpace(t),e.unpackColorSpace=oe._getUnpackColorSpace()}};var b1=new Float64Array(1),ZE=new Int32Array(b1.buffer);function Zf(s,t){if(t===Tf)return console.warn("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Geometry already defined as triangles."),s;if(t===To||t===Ka){let e=s.getIndex();if(e===null){let r=[],o=s.getAttribute("position");if(o!==void 0){for(let a=0;a<o.count;a++)r.push(a);s.setIndex(r),e=s.getIndex()}else return console.error("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Undefined position attribute. Processing not possible."),s}let n=e.count-2,i=[];if(t===To)for(let r=1;r<=n;r++)i.push(e.getX(0)),i.push(e.getX(r)),i.push(e.getX(r+1));else for(let r=0;r<n;r++)r%2===0?(i.push(e.getX(r)),i.push(e.getX(r+1)),i.push(e.getX(r+2))):(i.push(e.getX(r+2)),i.push(e.getX(r+1)),i.push(e.getX(r)));return i.length/3!==n&&console.error("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Unable to generate correct amount of triangles."),s.setIndex(i),s.clearGroups(),s}else return console.error("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Unknown draw mode:",t),s}function Fg(s){let t=new Map,e=new Map,n=s.clone();return Bg(s,n,function(i,r){t.set(r,i),e.set(i,r)}),n.traverse(function(i){if(!i.isSkinnedMesh)return;let r=i,o=t.get(i),a=o.skeleton.bones;r.skeleton=o.skeleton.clone(),r.bindMatrix.copy(o.bindMatrix),r.skeleton.bones=a.map(function(l){return e.get(l)}),r.bind(r.skeleton,r.bindMatrix)}),n}function Bg(s,t,e){e(s,t);for(let n=0;n<s.children.length;n++)Bg(s.children[n],t.children[n],e)}var Mu=class extends qi{constructor(t){super(t),this.dracoLoader=null,this.ktx2Loader=null,this.meshoptDecoder=null,this.pluginCallbacks=[],this.register(function(e){return new nd(e)}),this.register(function(e){return new id(e)}),this.register(function(e){return new sd(e)}),this.register(function(e){return new dd(e)}),this.register(function(e){return new pd(e)}),this.register(function(e){return new md(e)}),this.register(function(e){return new od(e)}),this.register(function(e){return new ad(e)}),this.register(function(e){return new ld(e)}),this.register(function(e){return new cd(e)}),this.register(function(e){return new ed(e)}),this.register(function(e){return new ud(e)}),this.register(function(e){return new rd(e)}),this.register(function(e){return new fd(e)}),this.register(function(e){return new hd(e)}),this.register(function(e){return new Qf(e)}),this.register(function(e){return new bu(e,ae.EXT_MESHOPT_COMPRESSION)}),this.register(function(e){return new bu(e,ae.KHR_MESHOPT_COMPRESSION)}),this.register(function(e){return new gd(e)})}load(t,e,n,i){let r=this,o;if(this.resourcePath!=="")o=this.resourcePath;else if(this.path!==""){let c=vs.extractUrlBase(t);o=vs.resolveURL(c,this.path)}else o=vs.extractUrlBase(t);this.manager.itemStart(t);let a=function(c){i?i(c):console.error(c),r.manager.itemError(t),r.manager.itemEnd(t)},l=new go(this.manager);l.setPriority(this.priority),l.setCache(this.cache),l.setPath(this.path),l.setResponseType("arraybuffer"),l.setRequestHeader(this.requestHeader),l.setWithCredentials(this.withCredentials),l.load(t,function(c){try{r.parse(c,o,function(u){e(u),r.manager.itemEnd(t)},a)}catch(u){a(u)}},n,a)}setDRACOLoader(t){return this.dracoLoader=t,this}setKTX2Loader(t){return this.ktx2Loader=t,this}setMeshoptDecoder(t){return this.meshoptDecoder=t,this}register(t){return this.pluginCallbacks.indexOf(t)===-1&&this.pluginCallbacks.push(t),this}unregister(t){return this.pluginCallbacks.indexOf(t)!==-1&&this.pluginCallbacks.splice(this.pluginCallbacks.indexOf(t),1),this}parse(t,e,n,i){let r,o={},a={},l=new TextDecoder;if(typeof t=="string")r=JSON.parse(t);else if(t instanceof ArrayBuffer)if(l.decode(new Uint8Array(t,0,4))===Hg){try{o[ae.KHR_BINARY_GLTF]=new xd(t)}catch(f){i&&i(f);return}r=JSON.parse(o[ae.KHR_BINARY_GLTF].content)}else r=JSON.parse(l.decode(t));else r=t;if(r.asset===void 0||r.asset.version[0]<2){i&&i(new Error("THREE.GLTFLoader: Unsupported asset. glTF versions >=2.0 are supported."));return}let c=new wd(r,{path:e||this.resourcePath||"",crossOrigin:this.crossOrigin,priority:this.priority,cache:this.cache,withCredentials:this.withCredentials,requestHeader:this.requestHeader,manager:this.manager,ktx2Loader:this.ktx2Loader,meshoptDecoder:this.meshoptDecoder});c.fileLoader.setRequestHeader(this.requestHeader);for(let u=0;u<this.pluginCallbacks.length;u++){let f=this.pluginCallbacks[u](c);f.name||console.error("THREE.GLTFLoader: Invalid plugin found: missing name"),a[f.name]=f,o[f.name]=!0}if(r.extensionsUsed)for(let u=0;u<r.extensionsUsed.length;++u){let f=r.extensionsUsed[u],h=r.extensionsRequired||[];switch(f){case ae.KHR_MATERIALS_UNLIT:o[f]=new td;break;case ae.KHR_DRACO_MESH_COMPRESSION:o[f]=new yd(r,this.dracoLoader);break;case ae.KHR_TEXTURE_TRANSFORM:o[f]=new vd;break;case ae.KHR_MESH_QUANTIZATION:o[f]=new _d;break;default:h.indexOf(f)>=0&&a[f]===void 0&&console.warn('THREE.GLTFLoader: Unknown extension "'+f+'".')}}c.setExtensions(o),c.setPlugins(a),c.parse(n,i)}parseAsync(t,e){let n=this;return new Promise(function(i,r){n.parse(t,e,i,r)})}};function w1(){let s={};return{get:function(t){return s[t]},add:function(t,e){s[t]=e},remove:function(t){delete s[t]},removeAll:function(){s={}}}}function Ye(s,t,e){let n=s.json.materials[t];return n.extensions&&n.extensions[e]?n.extensions[e]:null}var ae={KHR_BINARY_GLTF:"KHR_binary_glTF",KHR_DRACO_MESH_COMPRESSION:"KHR_draco_mesh_compression",KHR_LIGHTS_PUNCTUAL:"KHR_lights_punctual",KHR_MATERIALS_CLEARCOAT:"KHR_materials_clearcoat",KHR_MATERIALS_DIFFUSE_ROUGHNESS:"KHR_materials_diffuse_roughness",KHR_MATERIALS_DISPERSION:"KHR_materials_dispersion",KHR_MATERIALS_IOR:"KHR_materials_ior",KHR_MATERIALS_SHEEN:"KHR_materials_sheen",KHR_MATERIALS_SPECULAR:"KHR_materials_specular",KHR_MATERIALS_TRANSMISSION:"KHR_materials_transmission",KHR_MATERIALS_IRIDESCENCE:"KHR_materials_iridescence",KHR_MATERIALS_ANISOTROPY:"KHR_materials_anisotropy",KHR_MATERIALS_UNLIT:"KHR_materials_unlit",KHR_MATERIALS_VOLUME:"KHR_materials_volume",KHR_TEXTURE_BASISU:"KHR_texture_basisu",KHR_TEXTURE_TRANSFORM:"KHR_texture_transform",KHR_MESH_QUANTIZATION:"KHR_mesh_quantization",KHR_MATERIALS_EMISSIVE_STRENGTH:"KHR_materials_emissive_strength",EXT_MATERIALS_BUMP:"EXT_materials_bump",EXT_TEXTURE_WEBP:"EXT_texture_webp",EXT_TEXTURE_AVIF:"EXT_texture_avif",EXT_MESHOPT_COMPRESSION:"EXT_meshopt_compression",KHR_MESHOPT_COMPRESSION:"KHR_meshopt_compression",EXT_MESH_GPU_INSTANCING:"EXT_mesh_gpu_instancing"},Qf=class{constructor(t){this.parser=t,this.name=ae.KHR_LIGHTS_PUNCTUAL,this.cache={refs:{},uses:{}}}_markDefs(){let t=this.parser,e=this.parser.json.nodes||[];for(let n=0,i=e.length;n<i;n++){let r=e[n];r.extensions&&r.extensions[this.name]&&r.extensions[this.name].light!==void 0&&t._addNodeRef(this.cache,r.extensions[this.name].light)}}_loadLight(t){let e=this.parser,n="light:"+t,i=e.cache.get(n);if(i)return i;let r=e.json,l=((r.extensions&&r.extensions[this.name]||{}).lights||[])[t],c,u=new Ot(16777215);l.color!==void 0&&u.setRGB(l.color[0],l.color[1],l.color[2],Gn);let f=l.range!==void 0?l.range:0;switch(l.type){case"directional":c=new xr(u),c.target.position.set(0,0,-1),c.add(c.target);break;case"point":c=new Ua(u),c.distance=f;break;case"spot":c=new Da(u),c.distance=f,l.spot=l.spot||{},l.spot.innerConeAngle=l.spot.innerConeAngle!==void 0?l.spot.innerConeAngle:0,l.spot.outerConeAngle=l.spot.outerConeAngle!==void 0?l.spot.outerConeAngle:Math.PI/4,c.angle=l.spot.outerConeAngle,c.penumbra=1-l.spot.innerConeAngle/l.spot.outerConeAngle,c.target.position.set(0,0,-1),c.add(c.target);break;default:throw new Error("THREE.GLTFLoader: Unexpected light type: "+l.type)}return c.position.set(0,0,0),Qi(c,l),l.intensity!==void 0&&(c.intensity=l.intensity),c.name=e.createUniqueName(l.name||"light_"+t),i=Promise.resolve(c),e.cache.add(n,i),i}getDependency(t,e){if(t==="light")return this._loadLight(e)}createNodeAttachment(t){let e=this,n=this.parser,r=n.json.nodes[t],a=(r.extensions&&r.extensions[this.name]||{}).light;return a===void 0?null:this._loadLight(a).then(function(l){return n._getNodeRef(e.cache,a,l)})}},td=class{constructor(){this.name=ae.KHR_MATERIALS_UNLIT}getMaterialType(){return Mi}extendParams(t,e,n){let i=[];t.color=new Ot(1,1,1),t.opacity=1;let r=e.pbrMetallicRoughness;if(r){if(Array.isArray(r.baseColorFactor)){let o=r.baseColorFactor;t.color.setRGB(o[0],o[1],o[2],Gn),t.opacity=o[3]}r.baseColorTexture!==void 0&&i.push(n.assignTexture(t,"map",r.baseColorTexture,gn))}return Promise.all(i)}},ed=class{constructor(t){this.parser=t,this.name=ae.KHR_MATERIALS_EMISSIVE_STRENGTH}extendMaterialParams(t,e){let n=Ye(this.parser,t,this.name);return n===null||n.emissiveStrength!==void 0&&(e.emissiveIntensity=n.emissiveStrength),Promise.resolve()}},nd=class{constructor(t){this.parser=t,this.name=ae.KHR_MATERIALS_CLEARCOAT}getMaterialType(t){return Ye(this.parser,t,this.name)!==null?Xn:null}extendMaterialParams(t,e){let n=Ye(this.parser,t,this.name);if(n===null)return Promise.resolve();let i=[];if(n.clearcoatFactor!==void 0&&(e.clearcoat=n.clearcoatFactor),n.clearcoatTexture!==void 0&&i.push(this.parser.assignTexture(e,"clearcoatMap",n.clearcoatTexture)),n.clearcoatRoughnessFactor!==void 0&&(e.clearcoatRoughness=n.clearcoatRoughnessFactor),n.clearcoatRoughnessTexture!==void 0&&i.push(this.parser.assignTexture(e,"clearcoatRoughnessMap",n.clearcoatRoughnessTexture)),n.clearcoatNormalTexture!==void 0&&(i.push(this.parser.assignTexture(e,"clearcoatNormalMap",n.clearcoatNormalTexture)),n.clearcoatNormalTexture.scale!==void 0)){let r=n.clearcoatNormalTexture.scale;e.clearcoatNormalScale=new Dt(r,r)}return Promise.all(i)}},id=class{constructor(t){this.parser=t,this.name=ae.KHR_MATERIALS_DIFFUSE_ROUGHNESS}getMaterialType(t){return Ye(this.parser,t,this.name)!==null?Xn:null}extendMaterialParams(t,e){let n=Ye(this.parser,t,this.name);if(n===null)return Promise.resolve();let i=[];return e.diffuseRoughness=n.diffuseRoughnessFactor!==void 0?n.diffuseRoughnessFactor:0,n.diffuseRoughnessTexture!==void 0&&i.push(this.parser.assignTexture(e,"diffuseRoughnessMap",n.diffuseRoughnessTexture)),Promise.all(i)}},sd=class{constructor(t){this.parser=t,this.name=ae.KHR_MATERIALS_DISPERSION}getMaterialType(t){return Ye(this.parser,t,this.name)!==null?Xn:null}extendMaterialParams(t,e){let n=Ye(this.parser,t,this.name);return n===null||(e.dispersion=n.dispersion!==void 0?n.dispersion:0),Promise.resolve()}},rd=class{constructor(t){this.parser=t,this.name=ae.KHR_MATERIALS_IRIDESCENCE}getMaterialType(t){return Ye(this.parser,t,this.name)!==null?Xn:null}extendMaterialParams(t,e){let n=Ye(this.parser,t,this.name);if(n===null)return Promise.resolve();let i=[];return n.iridescenceFactor!==void 0&&(e.iridescence=n.iridescenceFactor),n.iridescenceTexture!==void 0&&i.push(this.parser.assignTexture(e,"iridescenceMap",n.iridescenceTexture)),n.iridescenceIor!==void 0&&(e.iridescenceIOR=n.iridescenceIor),n.iridescenceThicknessMinimum!==void 0&&(e.iridescenceThicknessMinimum=n.iridescenceThicknessMinimum),n.iridescenceThicknessMaximum!==void 0&&(e.iridescenceThicknessMaximum=n.iridescenceThicknessMaximum),n.iridescenceThicknessTexture!==void 0&&i.push(this.parser.assignTexture(e,"iridescenceThicknessMap",n.iridescenceThicknessTexture)),Promise.all(i)}},od=class{constructor(t){this.parser=t,this.name=ae.KHR_MATERIALS_SHEEN}getMaterialType(t){return Ye(this.parser,t,this.name)!==null?Xn:null}extendMaterialParams(t,e){let n=Ye(this.parser,t,this.name);if(n===null)return Promise.resolve();let i=[];if(e.sheenColor=new Ot(0,0,0),e.sheenRoughness=0,e.sheen=1,n.sheenColorFactor!==void 0){let r=n.sheenColorFactor;e.sheenColor.setRGB(r[0],r[1],r[2],Gn)}return n.sheenRoughnessFactor!==void 0&&(e.sheenRoughness=n.sheenRoughnessFactor),n.sheenColorTexture!==void 0&&i.push(this.parser.assignTexture(e,"sheenColorMap",n.sheenColorTexture,gn)),n.sheenRoughnessTexture!==void 0&&i.push(this.parser.assignTexture(e,"sheenRoughnessMap",n.sheenRoughnessTexture)),Promise.all(i)}},ad=class{constructor(t){this.parser=t,this.name=ae.KHR_MATERIALS_TRANSMISSION}getMaterialType(t){return Ye(this.parser,t,this.name)!==null?Xn:null}extendMaterialParams(t,e){let n=Ye(this.parser,t,this.name);if(n===null)return Promise.resolve();let i=[];return n.transmissionFactor!==void 0&&(e.transmission=n.transmissionFactor),n.transmissionTexture!==void 0&&i.push(this.parser.assignTexture(e,"transmissionMap",n.transmissionTexture)),Promise.all(i)}},ld=class{constructor(t){this.parser=t,this.name=ae.KHR_MATERIALS_VOLUME}getMaterialType(t){return Ye(this.parser,t,this.name)!==null?Xn:null}extendMaterialParams(t,e){let n=Ye(this.parser,t,this.name);if(n===null)return Promise.resolve();let i=[];e.thickness=n.thicknessFactor!==void 0?n.thicknessFactor:0,n.thicknessTexture!==void 0&&i.push(this.parser.assignTexture(e,"thicknessMap",n.thicknessTexture)),e.attenuationDistance=n.attenuationDistance||1/0;let r=n.attenuationColor||[1,1,1];return e.attenuationColor=new Ot().setRGB(r[0],r[1],r[2],Gn),Promise.all(i)}},cd=class{constructor(t){this.parser=t,this.name=ae.KHR_MATERIALS_IOR}getMaterialType(t){return Ye(this.parser,t,this.name)!==null?Xn:null}extendMaterialParams(t,e){let n=Ye(this.parser,t,this.name);return n===null||(e.ior=n.ior!==void 0?n.ior:1.5,e.ior===0&&(e.ior=1e3)),Promise.resolve()}},ud=class{constructor(t){this.parser=t,this.name=ae.KHR_MATERIALS_SPECULAR}getMaterialType(t){return Ye(this.parser,t,this.name)!==null?Xn:null}extendMaterialParams(t,e){let n=Ye(this.parser,t,this.name);if(n===null)return Promise.resolve();let i=[];e.specularIntensity=n.specularFactor!==void 0?n.specularFactor:1,n.specularTexture!==void 0&&i.push(this.parser.assignTexture(e,"specularIntensityMap",n.specularTexture));let r=n.specularColorFactor||[1,1,1];return e.specularColor=new Ot().setRGB(r[0],r[1],r[2],Gn),n.specularColorTexture!==void 0&&i.push(this.parser.assignTexture(e,"specularColorMap",n.specularColorTexture,gn)),Promise.all(i)}},hd=class{constructor(t){this.parser=t,this.name=ae.EXT_MATERIALS_BUMP}getMaterialType(t){return Ye(this.parser,t,this.name)!==null?Xn:null}extendMaterialParams(t,e){let n=Ye(this.parser,t,this.name);if(n===null)return Promise.resolve();let i=[];return e.bumpScale=n.bumpFactor!==void 0?n.bumpFactor:1,n.bumpTexture!==void 0&&i.push(this.parser.assignTexture(e,"bumpMap",n.bumpTexture)),Promise.all(i)}},fd=class{constructor(t){this.parser=t,this.name=ae.KHR_MATERIALS_ANISOTROPY}getMaterialType(t){return Ye(this.parser,t,this.name)!==null?Xn:null}extendMaterialParams(t,e){let n=Ye(this.parser,t,this.name);if(n===null)return Promise.resolve();let i=[];return n.anisotropyStrength!==void 0&&(e.anisotropy=n.anisotropyStrength),n.anisotropyRotation!==void 0&&(e.anisotropyRotation=n.anisotropyRotation),n.anisotropyTexture!==void 0&&i.push(this.parser.assignTexture(e,"anisotropyMap",n.anisotropyTexture)),Promise.all(i)}},dd=class{constructor(t){this.parser=t,this.name=ae.KHR_TEXTURE_BASISU}loadTexture(t){let e=this.parser,n=e.json,i=n.textures[t];if(!i.extensions||!i.extensions[this.name])return null;let r=i.extensions[this.name],o=e.options.ktx2Loader;if(!o){if(n.extensionsRequired&&n.extensionsRequired.indexOf(this.name)>=0)throw new Error("THREE.GLTFLoader: setKTX2Loader must be called before loading KTX2 textures");return null}return e.loadTextureImage(t,r.source,o)}},pd=class{constructor(t){this.parser=t,this.name=ae.EXT_TEXTURE_WEBP}loadTexture(t){let e=this.name,n=this.parser,i=n.json,r=i.textures[t];if(!r.extensions||!r.extensions[e])return null;let o=r.extensions[e],a=i.images[o.source],l=n.textureLoader;if(a.uri){let c=n.options.manager.getHandler(a.uri);c!==null&&(l=c)}return n.loadTextureImage(t,o.source,l)}},md=class{constructor(t){this.parser=t,this.name=ae.EXT_TEXTURE_AVIF}loadTexture(t){let e=this.name,n=this.parser,i=n.json,r=i.textures[t];if(!r.extensions||!r.extensions[e])return null;let o=r.extensions[e],a=i.images[o.source],l=n.textureLoader;if(a.uri){let c=n.options.manager.getHandler(a.uri);c!==null&&(l=c)}return n.loadTextureImage(t,o.source,l)}},bu=class{constructor(t,e){this.name=e,this.parser=t}loadBufferView(t){let e=this.parser.json,n=e.bufferViews[t];if(n.extensions&&n.extensions[this.name]){let i=n.extensions[this.name],r=this.parser.getDependency("buffer",i.buffer),o=this.parser.options.meshoptDecoder;if(!o||!o.supported){if(e.extensionsRequired&&e.extensionsRequired.indexOf(this.name)>=0)throw new Error("THREE.GLTFLoader: setMeshoptDecoder must be called before loading compressed files");return null}return r.then(function(a){let l=i.byteOffset||0,c=i.byteLength||0,u=i.count,f=i.byteStride,h=new Uint8Array(a,l,c);return o.decodeGltfBufferAsync?o.decodeGltfBufferAsync(u,f,h,i.mode,i.filter).then(function(d){return d.buffer}):o.ready.then(function(){let d=new ArrayBuffer(u*f);return o.decodeGltfBuffer(new Uint8Array(d),u,f,h,i.mode,i.filter),d})})}else return null}},gd=class{constructor(t){this.name=ae.EXT_MESH_GPU_INSTANCING,this.parser=t}createNodeMesh(t){let e=this.parser.json,n=e.nodes[t];if(!n.extensions||!n.extensions[this.name]||n.mesh===void 0)return null;let i=e.meshes[n.mesh];for(let c of i.primitives)if(c.mode!==bi.TRIANGLES&&c.mode!==bi.TRIANGLE_STRIP&&c.mode!==bi.TRIANGLE_FAN&&c.mode!==void 0)return null;let o=n.extensions[this.name].attributes,a=[],l={};for(let c in o)a.push(this.parser.getDependency("accessor",o[c]).then(u=>(l[c]=u,l[c])));return a.length<1?null:(a.push(this.parser.createNodeMesh(t)),Promise.all(a).then(c=>{let u=c.pop(),f=u.isGroup?u.children:[u],h=c[0].count,d=[];for(let g of f){let x=new wt,p=new D,m=new Re,v=new D(1,1,1),S=new fi(g.geometry,g.material,h);for(let b=0;b<h;b++)l.TRANSLATION&&p.fromBufferAttribute(l.TRANSLATION,b),l.ROTATION&&m.fromBufferAttribute(l.ROTATION,b),l.SCALE&&v.fromBufferAttribute(l.SCALE,b),S.setMatrixAt(b,x.compose(p,m,v));let _=null;for(let b in l)if(b==="_COLOR_0"){let w=l[b];S.instanceColor=new Un(w.array,w.itemSize,w.normalized)}else if(b!=="TRANSLATION"&&b!=="ROTATION"&&b!=="SCALE"){if(_===null){let y=S.geometry;_=new Pe,_.name=y.name;for(let M in y.attributes)_.setAttribute(M,y.attributes[M]);for(let M in y.morphAttributes)_.morphAttributes[M]=y.morphAttributes[M];y.index!==null&&_.setIndex(y.index),_.morphTargetsRelative=y.morphTargetsRelative;for(let M of y.groups)_.addGroup(M.start,M.count,M.materialIndex);y.boundingBox!==null&&(_.boundingBox=y.boundingBox.clone()),y.boundingSphere!==null&&(_.boundingSphere=y.boundingSphere.clone()),_.drawRange.start=y.drawRange.start,_.drawRange.count=y.drawRange.count,_.userData=Object.assign({},y.userData),S.geometry=_}let w=l[b];_.setAttribute(b,new Un(w.array,w.itemSize,w.normalized))}je.prototype.copy.call(S,g),this.parser.assignFinalMaterial(S),d.push(S)}return u.isGroup?(u.clear(),u.add(...d),u):d[0]}))}},Hg="glTF",Qa=12,Og={JSON:1313821514,BIN:5130562},xd=class{constructor(t){this.name=ae.KHR_BINARY_GLTF,this.content=null,this.body=null;let e=new DataView(t,0,Qa),n=new TextDecoder;if(this.header={magic:n.decode(new Uint8Array(t.slice(0,4))),version:e.getUint32(4,!0),length:e.getUint32(8,!0)},this.header.magic!==Hg)throw new Error("THREE.GLTFLoader: Unsupported glTF-Binary header.");if(this.header.version<2)throw new Error("THREE.GLTFLoader: Legacy binary file detected.");let i=this.header.length-Qa,r=new DataView(t,Qa),o=0;for(;o<i;){let a=r.getUint32(o,!0);o+=4;let l=r.getUint32(o,!0);if(o+=4,l===Og.JSON){let c=new Uint8Array(t,Qa+o,a);this.content=n.decode(c)}else if(l===Og.BIN){let c=Qa+o;this.body=t.slice(c,c+a)}o+=a}if(this.content===null)throw new Error("THREE.GLTFLoader: JSON content not found.")}},yd=class{constructor(t,e){if(!e)throw new Error("THREE.GLTFLoader: No DRACOLoader instance provided.");this.name=ae.KHR_DRACO_MESH_COMPRESSION,this.json=t,this.dracoLoader=e,this.dracoLoader.preload()}decodePrimitive(t,e){let n=this.json,i=this.dracoLoader,r=t.extensions[this.name].bufferView,o=t.extensions[this.name].attributes,a={},l={},c={};for(let u in o){let f=Md[u]||u.toLowerCase();a[f]=o[u]}for(let u in t.attributes){let f=Md[u]||u.toLowerCase();if(o[u]!==void 0){let h=n.accessors[t.attributes[u]],d=Co[h.componentType];c[f]=d.name,l[f]=h.normalized===!0}}return e.getDependency("bufferView",r).then(function(u){return new Promise(function(f,h){i.decodeDracoFile(u,function(d){for(let g in d.attributes){let x=d.attributes[g],p=l[g];p!==void 0&&(x.normalized=p)}f(d)},a,c,Gn,h)})})}},vd=class{constructor(){this.name=ae.KHR_TEXTURE_TRANSFORM}extendTexture(t,e){if((e.texCoord===void 0||e.texCoord===t.channel)&&e.offset===void 0&&e.rotation===void 0&&e.scale===void 0)return t;if(t=t.clone(),e.texCoord!==void 0&&(t.channel=e.texCoord),e.offset!==void 0&&t.offset.fromArray(e.offset),e.rotation!==void 0&&(t.rotation=e.rotation),e.scale!==void 0&&t.repeat.fromArray(e.scale),e.rotation!==void 0){let n=Math.cos(t.rotation),i=Math.sin(t.rotation);t.matrix.set(t.repeat.x*n,t.repeat.y*i,t.offset.x,-t.repeat.x*i,t.repeat.y*n,t.offset.y,0,0,1),t.matrixAutoUpdate=!1}return t.needsUpdate=!0,t}},_d=class{constructor(){this.name=ae.KHR_MESH_QUANTIZATION}},wu=class extends Xi{constructor(t,e,n,i){super(t,e,n,i)}copySampleValue_(t){let e=this.resultBuffer,n=this.sampleValues,i=this.valueSize,r=t*i*3+i;for(let o=0;o!==i;o++)e[o]=n[r+o];return e}interpolate_(t,e,n,i){let r=this.resultBuffer,o=this.sampleValues,a=this.valueSize,l=a*2,c=a*3,u=i-e,f=(n-e)/u,h=f*f,d=h*f,g=t*c,x=g-c,p=-2*d+3*h,m=d-h,v=1-p,S=m-h+f;for(let _=0;_!==a;_++){let b=o[x+_+a],w=o[x+_+l]*u,y=o[g+_+a],M=o[g+_]*u;r[_]=v*b+S*w+p*y+m*M}return r}},T1=new Re,Sd=class extends wu{interpolate_(t,e,n,i){let r=super.interpolate_(t,e,n,i);return T1.fromArray(r).normalize().toArray(r),r}},bi={FLOAT:5126,FLOAT_MAT3:35675,FLOAT_MAT4:35676,FLOAT_VEC2:35664,FLOAT_VEC3:35665,FLOAT_VEC4:35666,LINEAR:9729,REPEAT:10497,SAMPLER_2D:35678,POINTS:0,LINES:1,LINE_LOOP:2,LINE_STRIP:3,TRIANGLES:4,TRIANGLE_STRIP:5,TRIANGLE_FAN:6,UNSIGNED_BYTE:5121,UNSIGNED_SHORT:5123},Co={5120:Int8Array,5121:Uint8Array,5122:Int16Array,5123:Uint16Array,5125:Uint32Array,5126:Float32Array},zg={9728:Ve,9729:cn,9984:_o,9985:Pc,9986:Va,9987:ni},kg={33071:vi,33648:eo,10497:vn},Jf={SCALAR:1,VEC2:2,VEC3:3,VEC4:4,MAT2:4,MAT3:9,MAT4:16},Md={POSITION:"position",NORMAL:"normal",TANGENT:"tangent",TEXCOORD_0:"uv",TEXCOORD_1:"uv1",TEXCOORD_2:"uv2",TEXCOORD_3:"uv3",COLOR_0:"color",WEIGHTS_0:"skinWeight",JOINTS_0:"skinIndex"},Ws={scale:"scale",translation:"position",rotation:"quaternion",weights:"morphTargetInfluences"},E1={CUBICSPLINE:void 0,LINEAR:cr,STEP:lr},$f={OPAQUE:"OPAQUE",MASK:"MASK",BLEND:"BLEND"};function A1(s){return s.DefaultMaterial===void 0&&(s.DefaultMaterial=new ps({color:16777215,emissive:0,metalness:1,roughness:1,transparent:!1,depthTest:!0,side:Yn})),s.DefaultMaterial}function br(s,t,e){for(let n in e.extensions)s[n]===void 0&&(t.userData.gltfExtensions=t.userData.gltfExtensions||{},t.userData.gltfExtensions[n]=e.extensions[n])}function Qi(s,t){t.extras!==void 0&&(typeof t.extras=="object"?Object.assign(s.userData,t.extras):console.warn("THREE.GLTFLoader: Ignoring primitive type .extras, "+t.extras))}function R1(s,t,e){let n=!1,i=!1,r=!1;for(let c=0,u=t.length;c<u;c++){let f=t[c];if(f.POSITION!==void 0&&(n=!0),f.NORMAL!==void 0&&(i=!0),f.COLOR_0!==void 0&&(r=!0),n&&i&&r)break}if(!n&&!i&&!r)return Promise.resolve(s);let o=[],a=[],l=[];for(let c=0,u=t.length;c<u;c++){let f=t[c];if(n){let h=f.POSITION!==void 0?e.getDependency("accessor",f.POSITION):s.attributes.position;o.push(h)}if(i){let h=f.NORMAL!==void 0?e.getDependency("accessor",f.NORMAL):s.attributes.normal;a.push(h)}if(r){let h=f.COLOR_0!==void 0?e.getDependency("accessor",f.COLOR_0):s.attributes.color;l.push(h)}}return Promise.all([Promise.all(o),Promise.all(a),Promise.all(l)]).then(function(c){let u=c[0],f=c[1],h=c[2];return n&&(s.morphAttributes.position=u),i&&(s.morphAttributes.normal=f),r&&(s.morphAttributes.color=h),s.morphTargetsRelative=!0,s})}function C1(s,t){if(s.updateMorphTargets(),t.weights!==void 0)for(let e=0,n=t.weights.length;e<n;e++)s.morphTargetInfluences[e]=t.weights[e];if(t.extras&&Array.isArray(t.extras.targetNames)){let e=t.extras.targetNames;if(s.morphTargetInfluences.length===e.length){s.morphTargetDictionary={};for(let n=0,i=e.length;n<i;n++)s.morphTargetDictionary[e[n]]=n}else console.warn("THREE.GLTFLoader: Invalid extras.targetNames length. Ignoring names.")}}function P1(s){let t,e=s.extensions&&s.extensions[ae.KHR_DRACO_MESH_COMPRESSION];if(e?t="draco:"+e.bufferView+":"+e.indices+":"+jf(e.attributes):t=s.indices+":"+jf(s.attributes)+":"+s.mode,s.targets!==void 0)for(let n=0,i=s.targets.length;n<i;n++)t+=":"+jf(s.targets[n]);return t}function jf(s){let t="",e=Object.keys(s).sort();for(let n=0,i=e.length;n<i;n++)t+=e[n]+":"+s[e[n]]+";";return t}function bd(s){switch(s){case Int8Array:return 1/127;case Uint8Array:return 1/255;case Int16Array:return 1/32767;case Uint16Array:return 1/65535;default:throw new Error("THREE.GLTFLoader: Unsupported normalized accessor component type.")}}function I1(s){return s.search(/\.jpe?g($|\?)/i)>0||s.search(/^data\:image\/jpeg/)===0?"image/jpeg":s.search(/\.webp($|\?)/i)>0||s.search(/^data\:image\/webp/)===0?"image/webp":s.search(/\.ktx2($|\?)/i)>0||s.search(/^data\:image\/ktx2/)===0?"image/ktx2":"image/png"}var L1=new wt,wd=class{constructor(t={},e={}){this.json=t,this.extensions={},this.plugins={},this.options=e,this.cache=new w1,this.associations=new Map,this.primitiveCache={},this.nodeCache={},this.meshCache={refs:{},uses:{}},this.cameraCache={refs:{},uses:{}},this.lightCache={refs:{},uses:{}},this.sourceCache={},this.textureCache={},this.nodeNamesUsed=new Map;let n=!1,i=-1,r=!1,o=-1;if(typeof navigator<"u"&&typeof navigator.userAgent<"u"){let a=navigator.userAgent;n=/^((?!chrome|android).)*safari/i.test(a)===!0;let l=a.match(/Version\/(\d+)/);i=n&&l?parseInt(l[1],10):-1,r=a.indexOf("Firefox")>-1,o=r?a.match(/Firefox\/([0-9]+)\./)[1]:-1}typeof createImageBitmap>"u"||n&&i<17||r&&o<98?(this.textureLoader=new dr(this.options.manager),this.textureLoader.setPriority(this.options.priority),this.textureLoader.setCache(this.options.cache)):(this.textureLoader=new vr(this.options.manager),this.textureLoader.setPriority(this.options.priority),this.textureLoader.setCache(this.options.cache)),this.textureLoader.setCrossOrigin(this.options.crossOrigin),this.textureLoader.setWithCredentials(this.options.withCredentials),this.textureLoader.setRequestHeader(this.options.requestHeader),this.fileLoader=new go(this.options.manager),this.fileLoader.setPriority(this.options.priority),this.fileLoader.setCache(this.options.cache),this.fileLoader.setResponseType("arraybuffer"),(this.options.withCredentials||this.options.crossOrigin==="use-credentials")&&this.fileLoader.setWithCredentials(!0)}setExtensions(t){this.extensions=t}setPlugins(t){this.plugins=t}parse(t,e){let n=this,i=this.json,r=this.extensions;this.cache.removeAll(),this.nodeCache={},this._invokeAll(function(o){return o._markDefs&&o._markDefs()}),Promise.all(this._invokeAll(function(o){return o.beforeRoot&&o.beforeRoot()})).then(function(){return Promise.all([n.getDependencies("scene"),n.getDependencies("animation"),n.getDependencies("camera")])}).then(function(o){let a={scene:o[0][i.scene||0],scenes:o[0],animations:o[1],cameras:o[2],asset:i.asset,parser:n,userData:{}};return br(r,a,i),Qi(a,i),Promise.all(n._invokeAll(function(l){return l.afterRoot&&l.afterRoot(a)})).then(function(){for(let l of a.scenes)l.updateMatrixWorld();t(a)})}).catch(e)}_markDefs(){let t=this.json.nodes||[],e=this.json.skins||[],n=this.json.meshes||[];for(let i=0,r=e.length;i<r;i++){let o=e[i].joints;for(let a=0,l=o.length;a<l;a++)t[o[a]].isBone=!0}for(let i=0,r=t.length;i<r;i++){let o=t[i];o.mesh!==void 0&&(this._addNodeRef(this.meshCache,o.mesh),o.skin!==void 0&&(n[o.mesh].isSkinnedMesh=!0)),o.camera!==void 0&&this._addNodeRef(this.cameraCache,o.camera)}}_addNodeRef(t,e){e!==void 0&&(t.refs[e]===void 0&&(t.refs[e]=t.uses[e]=0),t.refs[e]++)}_getNodeRef(t,e,n){if(t.refs[e]<=1)return n;let i=n.clone(),r=(o,a)=>{let l=this.associations.get(o);l!=null&&this.associations.set(a,l);for(let[c,u]of o.children.entries())r(u,a.children[c])};return r(n,i),i.name+="_instance_"+t.uses[e]++,i}_invokeOne(t){let e=Object.values(this.plugins);e.push(this);for(let n=0;n<e.length;n++){let i=t(e[n]);if(i)return i}return null}_invokeAll(t){let e=Object.values(this.plugins);e.unshift(this);let n=[];for(let i=0;i<e.length;i++){let r=t(e[i]);r&&n.push(r)}return n}getDependency(t,e){let n=t+":"+e,i=this.cache.get(n);if(!i){switch(t){case"scene":i=this.loadScene(e);break;case"node":i=this._invokeOne(function(r){return r.loadNode&&r.loadNode(e)});break;case"mesh":i=this._invokeOne(function(r){return r.loadMesh&&r.loadMesh(e)});break;case"accessor":i=this.loadAccessor(e);break;case"bufferView":i=this._invokeOne(function(r){return r.loadBufferView&&r.loadBufferView(e)});break;case"buffer":i=this.loadBuffer(e);break;case"material":i=this._invokeOne(function(r){return r.loadMaterial&&r.loadMaterial(e)});break;case"texture":i=this._invokeOne(function(r){return r.loadTexture&&r.loadTexture(e)});break;case"skin":i=this.loadSkin(e);break;case"animation":i=this._invokeOne(function(r){return r.loadAnimation&&r.loadAnimation(e)});break;case"camera":i=this.loadCamera(e);break;default:if(i=this._invokeOne(function(r){return r!=this&&r.getDependency&&r.getDependency(t,e)}),!i)throw new Error("Unknown type: "+t);break}this.cache.add(n,i)}return i}getDependencies(t){let e=this.cache.get(t);if(!e){let n=this,i=this.json[t+(t==="mesh"?"es":"s")]||[];e=Promise.all(i.map(function(r,o){return n.getDependency(t,o)})),this.cache.add(t,e)}return e}loadBuffer(t){let e=this.json.buffers[t],n=this.fileLoader;if(e.type&&e.type!=="arraybuffer")throw new Error("THREE.GLTFLoader: "+e.type+" buffer type is not supported.");if(e.uri===void 0&&t===0)return Promise.resolve(this.extensions[ae.KHR_BINARY_GLTF].body);let i=this.options;return new Promise(function(r,o){n.load(vs.resolveURL(e.uri,i.path),r,void 0,function(){o(new Error('THREE.GLTFLoader: Failed to load buffer "'+e.uri+'".'))})})}loadBufferView(t){let e=this.json.bufferViews[t];return this.getDependency("buffer",e.buffer).then(function(n){let i=e.byteLength||0,r=e.byteOffset||0;return n.slice(r,r+i)})}loadAccessor(t){let e=this,n=this.json,i=this.json.accessors[t];if(i.bufferView===void 0&&i.sparse===void 0){let o=Jf[i.type],a=Co[i.componentType],l=i.normalized===!0,c=new a(i.count*o);return Promise.resolve(new Ge(c,o,l))}let r=[];return i.bufferView!==void 0?r.push(this.getDependency("bufferView",i.bufferView)):r.push(null),i.sparse!==void 0&&(r.push(this.getDependency("bufferView",i.sparse.indices.bufferView)),r.push(this.getDependency("bufferView",i.sparse.values.bufferView))),Promise.all(r).then(function(o){let a=o[0],l=Jf[i.type],c=Co[i.componentType],u=c.BYTES_PER_ELEMENT,f=u*l,h=i.byteOffset||0,d=i.bufferView!==void 0?n.bufferViews[i.bufferView].byteStride:void 0,g=i.normalized===!0,x,p;if(d&&d!==f){let m=Math.floor(h/d),v="InterleavedBuffer:"+i.bufferView+":"+i.componentType+":"+m+":"+i.count,S=e.cache.get(v);S||(x=new c(a,m*d,i.count*d/u),S=new co(x,d/u),e.cache.add(v,S)),p=new uo(S,l,h%d/u,g)}else a===null?x=new c(i.count*l):x=new c(a,h,i.count*l),p=new Ge(x,l,g);if(i.sparse!==void 0){let m=Jf.SCALAR,v=Co[i.sparse.indices.componentType],S=i.sparse.indices.byteOffset||0,_=i.sparse.values.byteOffset||0,b=new v(o[1],S,i.sparse.count*m),w=new c(o[2],_,i.sparse.count*l);a!==null&&(p=new Ge(p.array.slice(),p.itemSize,p.normalized)),p.normalized=!1;for(let y=0,M=b.length;y<M;y++){let E=b[y];if(p.setX(E,w[y*l]),l>=2&&p.setY(E,w[y*l+1]),l>=3&&p.setZ(E,w[y*l+2]),l>=4&&p.setW(E,w[y*l+3]),l>=5)throw new Error("THREE.GLTFLoader: Unsupported itemSize in sparse BufferAttribute.")}p.normalized=g}return p})}loadTexture(t){let e=this.json,n=this.options,r=e.textures[t].source,o=e.images[r],a=this.textureLoader;if(o.uri){let l=n.manager.getHandler(o.uri);l!==null&&(a=l)}return this.loadTextureImage(t,r,a)}loadTextureImage(t,e,n){let i=this,r=this.json,o=r.textures[t],a=r.images[e],l=(a.uri||a.bufferView)+":"+o.sampler;if(this.textureCache[l])return this.textureCache[l];let c=this.loadImageSource(e,n).then(function(u){u.flipY=!1,u.name=o.name||a.name||"",u.name===""&&typeof a.uri=="string"&&a.uri.startsWith("data:image/")===!1&&(u.name=a.uri);let h=(r.samplers||{})[o.sampler]||{};return u.magFilter=zg[h.magFilter]||cn,u.minFilter=zg[h.minFilter]||ni,u.wrapS=kg[h.wrapS]||vn,u.wrapT=kg[h.wrapT]||vn,u.generateMipmaps=!u.isCompressedTexture&&u.minFilter!==Ve&&u.minFilter!==cn,i.associations.set(u,{textures:t}),u}).catch(function(){return null});return this.textureCache[l]=c,c}loadImageSource(t,e){let n=this,i=this.json,r=this.options;if(this.sourceCache[t]!==void 0)return this.sourceCache[t].then(h=>h.clone());let o=i.images[t],a=self.URL||self.webkitURL,l=o.uri||"",c=!1,u;if(e.isKTX2Loader===!0&&o.bufferView!==void 0)u=n.getDependency("bufferView",o.bufferView).then(function(h){return new Promise(function(d,g){e.parse(h,d,g)})});else{if(o.bufferView!==void 0)l=n.getDependency("bufferView",o.bufferView).then(function(h){c=!0;let d=new Blob([h],{type:o.mimeType});return l=a.createObjectURL(d),l});else if(o.uri===void 0)throw new Error("THREE.GLTFLoader: Image "+t+" is missing URI and bufferView");u=Promise.resolve(l).then(function(h){return new Promise(function(d,g){let x=d;e.isImageBitmapLoader===!0&&(x=function(p){let m=new $e(p);m.needsUpdate=!0,d(m)}),e.load(vs.resolveURL(h,r.path),x,void 0,g)})})}let f=u.then(function(h){return c===!0&&a.revokeObjectURL(l),Qi(h,o),h.userData.mimeType=o.mimeType||I1(o.uri),h}).catch(function(h){throw console.error("THREE.GLTFLoader: Couldn't load texture",l),h});return this.sourceCache[t]=f,f}assignTexture(t,e,n,i){let r=this;return this.getDependency("texture",n.index).then(function(o){if(!o)return null;if(n.texCoord!==void 0&&n.texCoord>0&&(o=o.clone(),o.channel=n.texCoord),r.extensions[ae.KHR_TEXTURE_TRANSFORM]){let a=n.extensions!==void 0?n.extensions[ae.KHR_TEXTURE_TRANSFORM]:void 0;if(a){let l=r.associations.get(o);o=r.extensions[ae.KHR_TEXTURE_TRANSFORM].extendTexture(o,a),r.associations.set(o,l)}}return i!==void 0&&(o.colorSpace=i),t[e]=o,o})}assignFinalMaterial(t){let e=t.geometry,n=t.material,i=e.attributes.tangent===void 0,r=e.attributes.color!==void 0,o=e.attributes.normal===void 0;if(t.isPoints){let a="PointsMaterial:"+n.uuid,l=this.cache.get(a);l||(l=new po,Qn.prototype.copy.call(l,n),l.color.copy(n.color),l.map=n.map,l.sizeAttenuation=!1,this.cache.add(a,l)),n=l}else if(t.isLine){let a="LineBasicMaterial:"+n.uuid,l=this.cache.get(a);l||(l=new fo,Qn.prototype.copy.call(l,n),l.color.copy(n.color),l.map=n.map,this.cache.add(a,l)),n=l}if(i||r||o){let a="ClonedMaterial:"+n.uuid+":";i&&(a+="derivative-tangents:"),r&&(a+="vertex-colors:"),o&&(a+="flat-shading:");let l=this.cache.get(a);l||(l=n.clone(),r&&(l.vertexColors=!0),o&&(l.flatShading=!0),i&&(l.normalScale&&(l.normalScale.y*=-1),l.clearcoatNormalScale&&(l.clearcoatNormalScale.y*=-1)),this.cache.add(a,l),this.associations.set(l,this.associations.get(n))),n=l}t.material=n}getMaterialType(){return ps}loadMaterial(t){let e=this,n=this.json,i=this.extensions,r=n.materials[t],o,a={},l=r.extensions||{},c=[];if(l[ae.KHR_MATERIALS_UNLIT]){let f=i[ae.KHR_MATERIALS_UNLIT];o=f.getMaterialType(),c.push(f.extendParams(a,r,e))}else{let f=r.pbrMetallicRoughness||{};if(a.color=new Ot(1,1,1),a.opacity=1,Array.isArray(f.baseColorFactor)){let h=f.baseColorFactor;a.color.setRGB(h[0],h[1],h[2],Gn),a.opacity=h[3]}f.baseColorTexture!==void 0&&c.push(e.assignTexture(a,"map",f.baseColorTexture,gn)),a.metalness=f.metallicFactor!==void 0?f.metallicFactor:1,a.roughness=f.roughnessFactor!==void 0?f.roughnessFactor:1,f.metallicRoughnessTexture!==void 0&&(c.push(e.assignTexture(a,"metalnessMap",f.metallicRoughnessTexture)),c.push(e.assignTexture(a,"roughnessMap",f.metallicRoughnessTexture))),o=this._invokeOne(function(h){return h.getMaterialType&&h.getMaterialType(t)}),c.push(Promise.all(this._invokeAll(function(h){return h.extendMaterialParams&&h.extendMaterialParams(t,a)})))}r.doubleSided===!0&&(a.side=pe);let u=r.alphaMode||$f.OPAQUE;if(u===$f.BLEND?(a.transparent=!0,a.depthWrite=!1):(a.transparent=!1,u===$f.MASK&&(a.alphaTest=r.alphaCutoff!==void 0?r.alphaCutoff:.5)),r.normalTexture!==void 0&&o!==Mi&&(c.push(e.assignTexture(a,"normalMap",r.normalTexture)),a.normalScale=new Dt(1,1),r.normalTexture.scale!==void 0)){let f=r.normalTexture.scale;a.normalScale.set(f,f)}if(r.occlusionTexture!==void 0&&o!==Mi&&(c.push(e.assignTexture(a,"aoMap",r.occlusionTexture)),r.occlusionTexture.strength!==void 0&&(a.aoMapIntensity=r.occlusionTexture.strength)),r.emissiveFactor!==void 0&&o!==Mi){let f=r.emissiveFactor;a.emissive=new Ot().setRGB(f[0],f[1],f[2],Gn)}return r.emissiveTexture!==void 0&&o!==Mi&&c.push(e.assignTexture(a,"emissiveMap",r.emissiveTexture,gn)),Promise.all(c).then(function(){let f=new o(a);return r.name&&(f.name=r.name),Qi(f,r),e.associations.set(f,{materials:t}),r.extensions&&br(i,f,r),f})}createUniqueName(t){let e=Be.sanitizeNodeName(t||"");if(this.nodeNamesUsed.has(e)){let n=this.nodeNamesUsed.get(e)+1;return this.nodeNamesUsed.set(e,n),e+"_"+n}else return this.nodeNamesUsed.set(e,0),e}loadGeometries(t){let e=this,n=this.extensions,i=this.primitiveCache;function r(a){return n[ae.KHR_DRACO_MESH_COMPRESSION].decodePrimitive(a,e).then(function(l){return Vg(l,a,e)})}let o=[];for(let a=0,l=t.length;a<l;a++){let c=t[a],u=P1(c),f=i[u];if(f)o.push(f.promise);else{let h;c.extensions&&c.extensions[ae.KHR_DRACO_MESH_COMPRESSION]?h=r(c):h=Vg(new Pe,c,e),c.mode===bi.TRIANGLE_STRIP?h=h.then(d=>Zf(d,Ka)):c.mode===bi.TRIANGLE_FAN&&(h=h.then(d=>Zf(d,To))),i[u]={primitive:c,promise:h},o.push(h)}}return Promise.all(o)}loadMesh(t){let e=this,n=this.json,i=this.extensions,r=n.meshes[t],o=r.primitives,a=[];for(let l=0,c=o.length;l<c;l++){let u=o[l].material===void 0?A1(this.cache):this.getDependency("material",o[l].material);a.push(u)}return a.push(e.loadGeometries(o)),Promise.all(a).then(async function(l){let c=l.slice(0,l.length-1),u=l[l.length-1],f=[];for(let d=0,g=u.length;d<g;d++){let x=u[d],p=o[d],m,v=c[d];if(p.mode===bi.TRIANGLES||p.mode===bi.TRIANGLE_STRIP||p.mode===bi.TRIANGLE_FAN||p.mode===void 0){let S=r.isSkinnedMesh===!0,_=x.hasAttribute("skinIndex")&&x.hasAttribute("skinWeight");S&&_===!1&&console.warn("THREE.GLTFLoader: Missing skinIndex or skinWeight attributes. Skinning disabled."),m=S&&_?new xa(x,v):new de(x,v),m.isSkinnedMesh===!0&&m.normalizeSkinWeights()}else if(p.mode===bi.LINES)m=new va(x,v);else if(p.mode===bi.LINE_STRIP)m=new hr(x,v);else if(p.mode===bi.LINE_LOOP)m=new _a(x,v);else if(p.mode===bi.POINTS)m=new Sa(x,v);else throw new Error("THREE.GLTFLoader: Primitive mode unsupported: "+p.mode);Object.keys(m.geometry.morphAttributes).length>0&&C1(m,r),m.name=e.createUniqueName(r.name||"mesh_"+t),Qi(m,r),p.extensions&&br(i,m,p),e.assignFinalMaterial(m),f.push(m)}for(let d=0,g=f.length;d<g;d++)e.associations.set(f[d],{meshes:t,primitives:d});if(f.length===1)return r.extensions&&br(i,f[0],r),f[0];let h=new yn;r.extensions&&br(i,h,r),e.associations.set(h,{meshes:t});for(let d=0,g=f.length;d<g;d++)h.add(f[d]);return h})}loadCamera(t){let e,n=this.json.cameras[t],i=n[n.type];if(!i){console.warn("THREE.GLTFLoader: Missing camera parameters.");return}return n.type==="perspective"?e=new xn(Ms.radToDeg(i.yfov),i.aspectRatio||1,i.znear||1,i.zfar||2e6):n.type==="orthographic"&&(e=new gr(-i.xmag,i.xmag,i.ymag,-i.ymag,i.znear,i.zfar)),n.name&&(e.name=this.createUniqueName(n.name)),Qi(e,n),Promise.resolve(e)}loadSkin(t){let e=this.json.skins[t],n=[];for(let i=0,r=e.joints.length;i<r;i++)n.push(this._loadNodeShallow(e.joints[i]));return e.inverseBindMatrices!==void 0?n.push(this.getDependency("accessor",e.inverseBindMatrices)):n.push(null),Promise.all(n).then(function(i){let r=i.pop(),o=i,a=[],l=[];for(let c=0,u=o.length;c<u;c++){let f=o[c];if(f){a.push(f);let h=new wt;r!==null&&h.fromArray(r.array,c*16),l.push(h)}else console.warn('THREE.GLTFLoader: Joint "%s" could not be found.',e.joints[c])}return new ya(a,l)})}loadAnimation(t){let e=this.json,n=this,i=e.animations[t],r=i.name?i.name:"animation_"+t,o=[],a=[],l=[],c=[],u=[];for(let f=0,h=i.channels.length;f<h;f++){let d=i.channels[f],g=i.samplers[d.sampler],x=d.target,p=x.node,m=i.parameters!==void 0?i.parameters[g.input]:g.input,v=i.parameters!==void 0?i.parameters[g.output]:g.output;x.node!==void 0&&(o.push(this.getDependency("node",p)),a.push(this.getDependency("accessor",m)),l.push(this.getDependency("accessor",v)),c.push(g),u.push(x))}return Promise.all([Promise.all(o),Promise.all(a),Promise.all(l),Promise.all(c),Promise.all(u)]).then(function(f){let h=f[0],d=f[1],g=f[2],x=f[3],p=f[4],m=[];for(let S=0,_=h.length;S<_;S++){let b=h[S],w=d[S],y=g[S],M=x[S],E=p[S];if(b===void 0)continue;b.updateMatrix&&b.updateMatrix();let T=n._createAnimationTracks(b,w,y,M,E);if(T)for(let C=0;C<T.length;C++)m.push(T[C])}let v=new La(r,void 0,m);return Qi(v,i),v})}createNodeMesh(t){let e=this.json,n=this,i=e.nodes[t];return i.mesh===void 0?null:n.getDependency("mesh",i.mesh).then(function(r){let o=n._getNodeRef(n.meshCache,i.mesh,r);return i.weights!==void 0&&o.traverse(function(a){if(a.isMesh)for(let l=0,c=i.weights.length;l<c;l++)a.morphTargetInfluences[l]=i.weights[l]}),o})}loadNode(t){let e=this.json,n=this,i=e.nodes[t],r=n._loadNodeShallow(t),o=[],a=i.children||[];for(let c=0,u=a.length;c<u;c++)o.push(n.getDependency("node",a[c]));let l=i.skin===void 0?Promise.resolve(null):n.getDependency("skin",i.skin);return Promise.all([r,Promise.all(o),l]).then(function(c){let u=c[0],f=c[1],h=c[2];h!==null&&u.traverse(function(d){d.isSkinnedMesh&&d.bind(h,L1)});for(let d=0,g=f.length;d<g;d++)u.add(f[d]);if(u.userData.pivot!==void 0&&f.length>0){let d=u.userData.pivot,g=f[0];u.pivot=new D().fromArray(d),u.position.x-=d[0],u.position.y-=d[1],u.position.z-=d[2],g.position.set(0,0,0),delete u.userData.pivot}return u})}_loadNodeShallow(t){let e=this.json,n=this.extensions,i=this;if(this.nodeCache[t]!==void 0)return this.nodeCache[t];let r=e.nodes[t],o=r.name?i.createUniqueName(r.name):"",a=[],l=i._invokeOne(function(c){return c.createNodeMesh&&c.createNodeMesh(t)});return l&&a.push(l),r.camera!==void 0&&a.push(i.getDependency("camera",r.camera).then(function(c){return i._getNodeRef(i.cameraCache,r.camera,c)})),i._invokeAll(function(c){return c.createNodeAttachment&&c.createNodeAttachment(t)}).forEach(function(c){a.push(c)}),this.nodeCache[t]=Promise.all(a).then(function(c){let u;if(r.isBone===!0?u=new ho:c.length>1?u=new yn:c.length===1?u=c[0]:u=new je,u!==c[0])for(let f=0,h=c.length;f<h;f++)u.add(c[f]);if(r.name&&(u.userData.name=r.name,u.name=o),Qi(u,r),r.extensions&&br(n,u,r),r.matrix!==void 0){let f=new wt;f.fromArray(r.matrix),u.applyMatrix4(f)}else r.translation!==void 0&&u.position.fromArray(r.translation),r.rotation!==void 0&&u.quaternion.fromArray(r.rotation),r.scale!==void 0&&u.scale.fromArray(r.scale);if(!i.associations.has(u))i.associations.set(u,{});else if(r.mesh!==void 0&&i.meshCache.refs[r.mesh]>1){let f=i.associations.get(u);i.associations.set(u,{...f})}return i.associations.get(u).nodes=t,u}),this.nodeCache[t]}loadScene(t){let e=this.extensions,n=this.json.scenes[t],i=this,r=new yn;n.name&&(r.name=i.createUniqueName(n.name)),Qi(r,n),n.extensions&&br(e,r,n);let o=n.nodes||[],a=[];for(let l=0,c=o.length;l<c;l++)a.push(i.getDependency("node",o[l]));return Promise.all(a).then(function(l){for(let u=0,f=l.length;u<f;u++){let h=l[u];h.parent!==null?r.add(Fg(h)):r.add(h)}let c=u=>{let f=new Map;for(let[h,d]of i.associations)(h instanceof Qn||h instanceof $e)&&f.set(h,d);return u.traverse(h=>{let d=i.associations.get(h);d!=null&&f.set(h,d)}),f};return i.associations=c(r),r})}_createAnimationTracks(t,e,n,i,r){let o=[],a=t.name?t.name:t.uuid,l=[];function c(d){d.morphTargetInfluences&&l.push(d.name?d.name:d.uuid)}Ws[r.path]===Ws.weights?(c(t),t.isGroup&&t.children.forEach(c)):l.push(a);let u;switch(Ws[r.path]){case Ws.weights:u=gs;break;case Ws.rotation:u=xs;break;case Ws.translation:case Ws.scale:u=zs;break;default:n.itemSize===1?u=gs:u=zs;break}let f=i.interpolation!==void 0?E1[i.interpolation]:cr,h=this._getArrayFromAccessor(n);for(let d=0,g=l.length;d<g;d++){let x=new u(l[d]+"."+Ws[r.path],e.array,h,f);i.interpolation==="CUBICSPLINE"&&this._createCubicSplineTrackInterpolant(x),o.push(x)}return o}_getArrayFromAccessor(t){let e=t.array;if(t.normalized){let n=bd(e.constructor),i=new Float32Array(e.length);for(let r=0,o=e.length;r<o;r++)i[r]=e[r]*n;e=i}return e}_createCubicSplineTrackInterpolant(t){t.createInterpolant=function(n){let i=this instanceof xs?Sd:wu;return new i(this.times,this.values,this.getValueSize()/3,n)},t.createInterpolant.isInterpolantFactoryMethodGLTFCubicSpline=!0}};function N1(s,t,e){let n=t.attributes,i=new ye;if(n.POSITION!==void 0){let a=e.json.accessors[n.POSITION],l=a.min,c=a.max;if(l!==void 0&&c!==void 0){if(i.set(new D(l[0],l[1],l[2]),new D(c[0],c[1],c[2])),a.normalized){let u=bd(Co[a.componentType]);i.min.multiplyScalar(u),i.max.multiplyScalar(u)}}else{console.warn("THREE.GLTFLoader: Missing min/max properties for accessor POSITION.");return}}else return;let r=t.targets;if(r!==void 0){let a=new D,l=new D;for(let c=0,u=r.length;c<u;c++){let f=r[c];if(f.POSITION!==void 0){let h=e.json.accessors[f.POSITION],d=h.min,g=h.max;if(d!==void 0&&g!==void 0){if(l.setX(Math.max(Math.abs(d[0]),Math.abs(g[0]))),l.setY(Math.max(Math.abs(d[1]),Math.abs(g[1]))),l.setZ(Math.max(Math.abs(d[2]),Math.abs(g[2]))),h.normalized){let x=bd(Co[h.componentType]);l.multiplyScalar(x)}a.max(l)}else console.warn("THREE.GLTFLoader: Missing min/max properties for accessor POSITION.")}}i.expandByVector(a)}s.boundingBox=i;let o=new Tn;i.getCenter(o.center),o.radius=i.min.distanceTo(i.max)/2,s.boundingSphere=o}function Vg(s,t,e){let n=t.attributes,i=[];function r(o,a){return e.getDependency("accessor",o).then(function(l){s.setAttribute(a,l)})}for(let o in n){let a=Md[o]||o.toLowerCase();a in s.attributes||i.push(r(n[o],a))}if(t.indices!==void 0&&!s.index){let o=e.getDependency("accessor",t.indices).then(function(a){s.setIndex(a)});i.push(o)}return oe.workingColorSpace!==Gn&&"COLOR_0"in n&&console.warn(`THREE.GLTFLoader: Converting vertex colors from "srgb-linear" to "${oe.workingColorSpace}" not supported.`),Qi(s,t),N1(s,t,e),Promise.all(i).then(function(){return t.targets!==void 0?R1(s,t.targets,e):s})}var Po=Math.pow(2,-24),tl=Symbol("SKIP_GENERATION"),Tu={strategy:0,maxDepth:40,targetLeafSize:10,useSharedArrayBuffer:!1,setBoundingBox:!0,onProgress:null,indirect:!1,verbose:!0,range:null,[tl]:!1};function Oe(s,t,e){return e.min.x=t[s],e.min.y=t[s+1],e.min.z=t[s+2],e.max.x=t[s+3],e.max.y=t[s+4],e.max.z=t[s+5],e}function el(s){let t=-1,e=-1/0;for(let n=0;n<3;n++){let i=s[n+3]-s[n];i>e&&(e=i,t=n)}return t}function Td(s,t,e){for(let n=0;n<3;n++){let i=t[s+2*n],r=t[s+2*n+1],o=i-r,a=i+r;o<e[n]&&(e[n]=o),a>e[n+3]&&(e[n+3]=a)}}function Eu(s){let t=s[3]-s[0],e=s[4]-s[1],n=s[5]-s[2];return 2*(t*e+e*n+n*t)}function me(s,t){return t[s+15]===65535}function Ce(s,t){return t[s+6]}function Ne(s,t){return t[s+14]}function be(s){return s+8}function we(s,t){let e=t[s+6];return s+e*8}function Io(s,t){return t[s+7]}function Au(s,t,e,n,i){let r=1/0,o=1/0,a=1/0,l=-1/0,c=-1/0,u=-1/0,f=1/0,h=1/0,d=1/0,g=-1/0,x=-1/0,p=-1/0,m=s.offset||0;for(let v=(t-m)*6,S=(t+e-m)*6;v<S;v+=6){let _=s[v+0],b=s[v+1],w=_-b,y=_+b;w<r&&(r=w),y>l&&(l=y),_<f&&(f=_),_>g&&(g=_);let M=s[v+2],E=s[v+3],T=M-E,C=M+E;T<o&&(o=T),C>c&&(c=C),M<h&&(h=M),M>x&&(x=M);let P=s[v+4],I=s[v+5],L=P-I,F=P+I;L<a&&(a=L),F>u&&(u=F),P<d&&(d=P),P>p&&(p=P)}n[0]=r,n[1]=o,n[2]=a,n[3]=l,n[4]=c,n[5]=u,i[0]=f,i[1]=h,i[2]=d,i[3]=g,i[4]=x,i[5]=p}var es=8,Ad=8,Ed=new Int32Array(es),ts=new Float32Array(es*6),Lo=new Float32Array(es*6),Di=new Float32Array(6),Ru=new Float32Array(6),Xs=new Int32Array(Ad),Wg=new Float32Array(Ad*6);function F1(s,t,e,n){for(let i=0;i<3;i++){let r=t[s+2*i],o=t[s+2*i+1],a=r-o,l=r+o;a<e[n+i]&&(e[n+i]=a),l>e[n+i+3]&&(e[n+i+3]=l)}}function Xg(s,t){let e=s[t+3]-s[t],n=s[t+4]-s[t+1],i=s[t+5]-s[t+2];return 2*(e*n+n*i+i*e)}function qg(s,t,e,n,i,r){let o=-1,a=0;if(r===0)o=el(t),o!==-1&&(a=(t[o]+t[o+3])/2);else if(r===1)o=el(s),o!==-1&&(a=B1(e,n,i,o));else if(r===2){let l=Eu(s),c=1.25*i,u=e.offset||0,f=(n-u)*6,h=(n+i-u)*6;for(let d=0;d<3;d++){let g=t[d],m=(t[d+3]-g)/es;if(i<Ad){for(let v=0;v<i;v++){let S=f+v*6,_=e[S+2*d],b=v;for(;b>0&&e[Xs[b-1]+2*d]>_;)Xs[b]=Xs[b-1],b--;Xs[b]=S}for(let v=0;v<3;v++)Di[v]=1/0,Di[v+3]=-1/0,Ru[v]=1/0,Ru[v+3]=-1/0;for(let v=i-1;v>=0;v--)Td(Xs[v],e,Ru),Wg.set(Ru,v*6);for(let v=0;v<i-1;v++){Td(Xs[v],e,Di);let S=e[Xs[v+1]+2*d];if(e[Xs[v]+2*d]===S)continue;let _=v+1,b=i-_,w=Eu(Di)/l,y=Xg(Wg,_*6)/l,M=1+1.25*(w*_+y*b);M<c&&(o=d,c=M,a=S)}}else{for(let _=0;_<es;_++){Ed[_]=0;for(let b=0;b<3;b++)ts[_*6+b]=1/0,ts[_*6+b+3]=-1/0}for(let _=f;_<h;_+=6){let y=~~((e[_+2*d]-g)/m);y>=es&&(y=es-1),Ed[y]++,F1(_,e,ts,y*6)}let v=(es-1)*6;for(let _=0;_<6;_++)Lo[v+_]=ts[v+_];for(let _=es-2;_>=0;_--){let b=_*6,w=b+6;for(let y=0;y<3;y++)Lo[b+y]=Math.min(ts[b+y],Lo[w+y]),Lo[b+y+3]=Math.max(ts[b+y+3],Lo[w+y+3])}let S=0;for(let _=0;_<es-1;_++){let b=_*6,w=Ed[_];if(w!==0)for(let C=0;C<3;C++)S===0?(Di[C]=ts[b+C],Di[C+3]=ts[b+C+3]):(Di[C]=Math.min(Di[C],ts[b+C]),Di[C+3]=Math.max(Di[C+3],ts[b+C+3]));S+=w;let y=0,M=0;S!==0&&(y=Eu(Di)/l);let E=i-S;E!==0&&(M=Xg(Lo,b+6)/l);let T=1+1.25*(y*S+M*E);T<c&&(o=d,c=T,a=g+m+_*m)}}}}else typeof r=="function"?{axis:o,pos:a}=r(s,t,e,n,i,e.offset):console.warn(`BVH: Invalid build strategy value ${r} used.`);return{axis:o,pos:a}}function B1(s,t,e,n){let i=0,r=s.offset;for(let o=t,a=t+e;o<a;o++)i+=s[(o-r)*6+n*2];return i/e}function Yg(s,t,e,n,i,r){let o=n,a=n+i-1,l=r.pos,c=r.axis*2,u=e.offset||0;for(;;){for(;o<=a&&e[(o-u)*6+c]<l;)o++;for(;o<=a&&e[(a-u)*6+c]>=l;)a--;if(o<a){for(let f=0;f<t;f++){let h=s[o*t+f];s[o*t+f]=s[a*t+f],s[a*t+f]=h}for(let f=0;f<6;f++){let h=o-u,d=a-u,g=e[h*6+f];e[h*6+f]=e[d*6+f],e[d*6+f]=g}o++,a--}else return o}}var O1=Math.pow(2,32),No=new Float32Array(6),Cu=new Float32Array(6);function z1(s,t,e,n,i,r){let{maxDepth:o,verbose:a,targetLeafSize:l,_strictLeafSize:c=1/0,strategy:u,onProgress:f,useSharedArrayBuffer:h=!1}=i,d=s.primitiveBuffer,g=s.primitiveBufferStride,x=h?SharedArrayBuffer:ArrayBuffer,p=new x(32*Math.max(1,2*Math.ceil(n)-1)),m=new Float32Array(p),v=new Uint32Array(p),S=new Uint16Array(p),_=0,b=!1;return Au(t,e,n,No,Cu),M(e,n,0),p.slice(0,_*32);function w(E){f&&f((E-r.offset)/r.count)}function y(E,T,C){let P=E*2;v[E+6]=T,S[P+14]=C,S[P+15]=65535,w(T+C)}function M(E,T,C){let P=_++,I=P*8;m.set(No,I),!b&&C>=o&&(b=!0,a&&console.warn(`BVH: Max depth of ${o} reached when generating BVH. Consider increasing maxDepth.`));let L=T>c;if(T<=l&&!L||C>=o){y(I,E,T);return}let F=qg(No,Cu,t,E,T,u),k=F.axis===-1?-1:Yg(d,g,t,E,T,F);if(F.axis===-1||k===E||k===E+T){if(!L){y(I,E,T);return}F.axis=Math.max(0,el(No)),k=E+Math.max(1,Math.floor(T/2))}v[I+7]=F.axis;let G=k-E;Au(t,E,G,No,Cu),M(E,G,C+1);let X=_-P;if(X>O1)throw new Error("MeshBVH: Cannot store relative child node offset greater than 32 bits.");v[I+6]=X;let U=T-G;Au(t,k,U,No,Cu),M(k,U,C+1)}}function Kg(s,t){let e=s.getRootRanges(t.range),n=e[0],i=e[e.length-1],r={offset:n.offset,count:i.offset+i.count-n.offset},o=new Float32Array(6*r.count);o.offset=r.offset,s.computePrimitiveBounds(r.offset,r.count,o),s._roots=e.map(a=>z1(s,o,a.offset,a.count,t,r))}var qs=class{constructor(t){this._getNewPrimitive=t,this._primitives=[]}getPrimitive(){let t=this._primitives;return t.length===0?this._getNewPrimitive():t.pop()}releasePrimitive(t){this._primitives.push(t)}};var Rd=class{constructor(){this.float32Array=null,this.uint16Array=null,this.uint32Array=null;let t=[],e=null;this.setBuffer=n=>{e&&t.push(e),e=n,this.float32Array=new Float32Array(n),this.uint16Array=new Uint16Array(n),this.uint32Array=new Uint32Array(n)},this.clearBuffer=()=>{e=null,this.float32Array=null,this.uint16Array=null,this.uint32Array=null,t.length!==0&&this.setBuffer(t.pop())}}},he=new Rd;var Ys,Uo,Do=[],Pu=new qs(()=>new ye);function Zg(s,t,e,n,i,r){Ys=Pu.getPrimitive(),Uo=Pu.getPrimitive(),Do.push(Ys,Uo),he.setBuffer(s._roots[t]);let o=Cd(0,s.geometry,e,n,i,r);he.clearBuffer(),Pu.releasePrimitive(Ys),Pu.releasePrimitive(Uo),Do.pop(),Do.pop();let a=Do.length;return a>0&&(Uo=Do[a-1],Ys=Do[a-2]),o}function Cd(s,t,e,n,i=null,r=0,o=0){let{float32Array:a,uint16Array:l,uint32Array:c}=he,u=s*2;if(me(u,l)){let h=Ce(s,c),d=Ne(u,l);return Oe(s,a,Ys),n(h,d,!1,o,r+s/8,Ys)}else{let T=function(P){let{uint16Array:I,uint32Array:L}=he,F=P*2;for(;!me(F,I);)P=be(P),F=P*2;return Ce(P,L)},C=function(P){let{uint16Array:I,uint32Array:L}=he,F=P*2;for(;!me(F,I);)P=we(P,L),F=P*2;return Ce(P,L)+Ne(F,I)},h=be(s),d=we(s,c),g=h,x=d,p,m,v,S;if(i&&(v=Ys,S=Uo,Oe(g,a,v),Oe(x,a,S),p=i(v),m=i(S),m<p)){g=d,x=h;let P=p;p=m,m=P,v=S}v||(v=Ys,Oe(g,a,v));let _=me(g*2,l),b=e(v,_,p,o+1,r+g/8),w;if(b===2){let P=T(g),L=C(g)-P;w=n(P,L,!0,o+1,r+g/8,v)}else w=b&&Cd(g,t,e,n,i,r,o+1);if(w)return!0;S=Uo,Oe(x,a,S);let y=me(x*2,l),M=e(S,y,m,o+1,r+x/8),E;if(M===2){let P=T(x),L=C(x)-P;E=n(P,L,!0,o+1,r+x/8,S)}else E=M&&Cd(x,t,e,n,i,r,o+1);return!!E}}var nl=new he.constructor,Iu=new he.constructor,Ks=new qs(()=>new ye),Fo=new ye,Bo=new ye,Id=new ye,Ld=new ye,Nd=!1;function Jg(s,t,e,n){if(Nd)throw new Error("MeshBVH: Recursive calls to bvhcast not supported.");Nd=!0;let i=s._roots,r=t._roots,o,a=0,l=0,c=new wt().copy(e).invert();for(let u=0,f=i.length;u<f;u++){nl.setBuffer(i[u]),l=0;let h=Ks.getPrimitive();Oe(0,nl.float32Array,h),h.applyMatrix4(c);for(let d=0,g=r.length;d<g&&(Iu.setBuffer(r[d]),o=Ui(0,0,e,c,n,a,l,0,0,h),Iu.clearBuffer(),l+=r[d].byteLength/32,!o);d++);if(Ks.releasePrimitive(h),nl.clearBuffer(),a+=i[u].byteLength/32,o)break}return Nd=!1,o}function Ui(s,t,e,n,i,r=0,o=0,a=0,l=0,c=null,u=!1){let f,h;u?(f=Iu,h=nl):(f=nl,h=Iu);let d=f.float32Array,g=f.uint32Array,x=f.uint16Array,p=h.float32Array,m=h.uint32Array,v=h.uint16Array,S=s*2,_=t*2,b=me(S,x),w=me(_,v),y=!1;if(w&&b)u?y=i(Ce(t,m),Ne(t*2,v),Ce(s,g),Ne(s*2,x),l,o+t/8,a,r+s/8):y=i(Ce(s,g),Ne(s*2,x),Ce(t,m),Ne(t*2,v),a,r+s/8,l,o+t/8);else if(w){let M=Ks.getPrimitive();Oe(t,p,M),M.applyMatrix4(e);let E=be(s),T=we(s,g);Oe(E,d,Fo),Oe(T,d,Bo);let C=M.intersectsBox(Fo),P=M.intersectsBox(Bo);y=C&&Ui(t,E,n,e,i,o,r,l,a+1,M,!u)||P&&Ui(t,T,n,e,i,o,r,l,a+1,M,!u),Ks.releasePrimitive(M)}else{let M=be(t),E=we(t,m);Oe(M,p,Id),Oe(E,p,Ld);let T=c.intersectsBox(Id),C=c.intersectsBox(Ld);if(T&&C)y=Ui(s,M,e,n,i,r,o,a,l+1,c,u)||Ui(s,E,e,n,i,r,o,a,l+1,c,u);else if(T)if(b)y=Ui(s,M,e,n,i,r,o,a,l+1,c,u);else{let P=Ks.getPrimitive();P.copy(Id).applyMatrix4(e);let I=be(s),L=we(s,g);Oe(I,d,Fo),Oe(L,d,Bo);let F=P.intersectsBox(Fo),k=P.intersectsBox(Bo);y=F&&Ui(M,I,n,e,i,o,r,l,a+1,P,!u)||k&&Ui(M,L,n,e,i,o,r,l,a+1,P,!u),Ks.releasePrimitive(P)}else if(C)if(b)y=Ui(s,E,e,n,i,r,o,a,l+1,c,u);else{let P=Ks.getPrimitive();P.copy(Ld).applyMatrix4(e);let I=be(s),L=we(s,g);Oe(I,d,Fo),Oe(L,d,Bo);let F=P.intersectsBox(Fo),k=P.intersectsBox(Bo);y=F&&Ui(E,I,n,e,i,o,r,l,a+1,P,!u)||k&&Ui(E,L,n,e,i,o,r,l,a+1,P,!u),Ks.releasePrimitive(P)}}return y}var Lu=new class{constructor(){let s=null,t=null,e=null,n=!1;this.root=null,this.buffer=null,this.uint32Array=null,this.uint16Array=null,this.setBVH=(r,o)=>{if(n)throw new Error("BVHTraversalHelper: cannot call setBVH during an active traversal.");this.root=o,this.buffer=s=r._roots[o],this.uint16Array=e=new Uint16Array(s),this.uint32Array=t=new Uint32Array(s)},this.reset=()=>{this.root=null,this.buffer=s=null,this.uint16Array=e=null,this.uint32Array=t=null},this.getRangeStart=r=>{let o=r*2;for(;!me(o,e);)r=be(r),o=r*2;return Ce(r,t)},this.getRangeEnd=r=>{let o=r*2;for(;!me(o,e);)r=we(r,t),o=r*2;return Ce(r,t)+Ne(o,e)};let i=(r,o,a)=>{let l=o*2,c=me(l,e);if(!r(a,c,o)&&!c){let f=be(o),h=we(o,t);i(r,f,a+1),i(r,h,a+1)}};this.traverseBuffer=r=>{if(n)throw new Error("BVHTraversalHelper: cannot start a traversal during an active traversal.");n=!0;try{i(r,0,0)}finally{n=!1}},this.traverse=r=>{this.traverseBuffer((o,a,l)=>{if(a){let c=l*2,u=t[l+6],f=e[c+14];return r(o,a,new Float32Array(s,l*4,6),u,f)}else{let c=Io(l,t);return r(o,a,new Float32Array(s,l*4,6),c)}})}}};var $g="0.10.1";var jg=new ye,Oo=new Float32Array(6);typeof window<"u"&&(window.__THREE_MESH_BVH__?console.warn("three-mesh-bvh: Multiple instances of three-mesh-bvh being imported."):window.__THREE_MESH_BVH__=$g);var Nu=class{constructor(){this._roots=null,this.primitiveBuffer=null,this.primitiveBufferStride=null}init(t){t={...Tu,...t},Kg(this,t)}getRootRanges(){throw new Error("BVH: getRootRanges() not implemented")}writePrimitiveBounds(){throw new Error("BVH: writePrimitiveBounds() not implemented")}writePrimitiveRangeBounds(t,e,n,i){let r=1/0,o=1/0,a=1/0,l=-1/0,c=-1/0,u=-1/0;for(let f=t,h=t+e;f<h;f++){this.writePrimitiveBounds(f,Oo,0);let[d,g,x,p,m,v]=Oo;d<r&&(r=d),p>l&&(l=p),g<o&&(o=g),m>c&&(c=m),x<a&&(a=x),v>u&&(u=v)}return n[i+0]=r,n[i+1]=o,n[i+2]=a,n[i+3]=l,n[i+4]=c,n[i+5]=u,n}computePrimitiveBounds(t,e,n){let i=n.offset||0;for(let r=t,o=t+e;r<o;r++){this.writePrimitiveBounds(r,Oo,0);let[a,l,c,u,f,h]=Oo,d=(a+u)/2,g=(l+f)/2,x=(c+h)/2,p=(u-a)/2,m=(f-l)/2,v=(h-c)/2,S=(r-i)*6;n[S+0]=d,n[S+1]=p+(Math.abs(d)+p)*Po,n[S+2]=g,n[S+3]=m+(Math.abs(g)+m)*Po,n[S+4]=x,n[S+5]=v+(Math.abs(x)+v)*Po}return n}shiftPrimitiveOffsets(t){let e=this._indirectBuffer;if(e){if(e.BYTES_PER_ELEMENT===2&&e.some(n=>n+t>=2**16)){let n=e.buffer.constructor;e=new Uint32Array(new n(4*e.length)),e.set(this._indirectBuffer),this._indirectBuffer=e}for(let n=0,i=e.length;n<i;n++)e[n]+=t}else{let n=this._roots;for(let i=0;i<n.length;i++){let r=n[i],o=new Uint32Array(r),a=new Uint16Array(r),l=r.byteLength/32;for(let c=0;c<l;c++){let u=8*c,f=2*u;me(f,a)&&(o[u+6]+=t)}}}}traverse(t,e=0){Lu.setBVH(this,e),Lu.traverse(t),Lu.reset()}refit(){let t=this._roots;for(let e=0,n=t.length;e<n;e++){let i=t[e],r=new Uint32Array(i),o=new Uint16Array(i),a=new Float32Array(i),l=i.byteLength/32;for(let c=l-1;c>=0;c--){let u=c*8,f=u*2;if(me(f,o)){let d=Ce(u,r),g=Ne(f,o);this.writePrimitiveRangeBounds(d,g,Oo,0),a.set(Oo,u)}else{let d=be(u),g=we(u,r);for(let x=0;x<3;x++){let p=a[d+x],m=a[d+x+3],v=a[g+x],S=a[g+x+3];a[u+x]=p<v?p:v,a[u+x+3]=m>S?m:S}}}}}getBoundingBox(t){return t.makeEmpty(),this._roots.forEach(n=>{Oe(0,new Float32Array(n),jg),t.union(jg)}),t}shapecast(t){let{boundsTraverseOrder:e,intersectsBounds:n,intersectsRange:i,intersectsPrimitive:r,scratchPrimitive:o,iterate:a}=t;if(i&&r){let f=i;i=(h,d,g,x,p)=>f(h,d,g,x,p)?!0:a(h,d,this,r,g,x,o)}else i||(r?i=(f,h,d,g)=>a(f,h,this,r,d,g,o):i=(f,h,d)=>d);let l=!1,c=0,u=this._roots;for(let f=0,h=u.length;f<h;f++){let d=u[f];if(l=Zg(this,f,n,i,e,c),l)break;c+=d.byteLength/32}return l}bvhcast(t,e,n){let{intersectsRanges:i}=n;return Jg(this,t,e,i)}};function Qg(){return typeof SharedArrayBuffer<"u"}function Dd(s){return s.index?s.index.count:s.attributes.position.count}function Zs(s){return Dd(s)/3}function V1(s,t=ArrayBuffer){return s>65535?new Uint32Array(new t(4*s)):new Uint16Array(new t(2*s))}function t0(s,t){if(!s.index){let e=s.attributes.position.count,n=t.useSharedArrayBuffer?SharedArrayBuffer:ArrayBuffer,i=V1(e,n);s.setIndex(new Ge(i,1));for(let r=0;r<e;r++)i[r]=r}}function H1(s,t,e){let n=Dd(s)/e,i=t||s.drawRange,r=i.start/e,o=(i.start+i.count)/e,a=Math.max(0,r),l=Math.min(n,o)-a;return{offset:Math.floor(a),count:Math.floor(l)}}function G1(s,t){return s.groups.map(e=>({offset:e.start/t,count:e.count/t}))}function Ud(s,t,e){let n=H1(s,t,e),i=G1(s,e);if(!i.length)return[n];let r=[],o=n.offset,a=n.offset+n.count,l=Dd(s)/e,c=[];for(let h of i){let{offset:d,count:g}=h,x=d,p=isFinite(g)?g:l-d,m=d+p;x<a&&m>o&&(c.push({pos:Math.max(o,x),isStart:!0}),c.push({pos:Math.min(a,m),isStart:!1}))}c.sort((h,d)=>h.pos!==d.pos?h.pos-d.pos:h.type==="end"?-1:1);let u=0,f=null;for(let h of c){let d=h.pos;u!==0&&d!==f&&r.push({offset:f,count:d-f}),u+=h.isStart?1:-1,f=d}return r}function W1(s,t){let e=s[s.length-1],n=e.offset+e.count>2**16,i=s.reduce((c,u)=>c+u.count,0),r=n?4:2,o=t?new SharedArrayBuffer(i*r):new ArrayBuffer(i*r),a=n?new Uint32Array(o):new Uint16Array(o),l=0;for(let c=0;c<s.length;c++){let{offset:u,count:f}=s[c];for(let h=0;h<f;h++)a[l+h]=u+h;l+=f}return a}var Du=class extends Nu{get indirect(){return!!this._indirectBuffer}get primitiveStride(){return null}get primitiveBufferStride(){return this.indirect?1:this.primitiveStride}set primitiveBufferStride(t){}get primitiveBuffer(){return this.indirect?this._indirectBuffer:this.geometry.index.array}set primitiveBuffer(t){}constructor(t,e={}){if(t.isBufferGeometry){if(t.index&&t.index.isInterleavedBufferAttribute)throw new Error("BVH: InterleavedBufferAttribute is not supported for the index attribute.")}else throw new Error("BVH: Only BufferGeometries are supported.");if(e.useSharedArrayBuffer&&!Qg())throw new Error("BVH: SharedArrayBuffer is not available.");super(),this.geometry=t,this.resolvePrimitiveIndex=e.indirect?n=>this._indirectBuffer[n]:n=>n,this.primitiveBuffer=null,this.primitiveBufferStride=null,this._indirectBuffer=null,e={...Tu,...e},e[tl]||this.init(e)}init(t){let{geometry:e,primitiveStride:n}=this;if(t.indirect){let i=Ud(e,t.range,n),r=W1(i,t.useSharedArrayBuffer);this._indirectBuffer=r}else t0(e,t);super.init(t),!e.boundingBox&&t.setBoundingBox&&(e.boundingBox=this.getBoundingBox(new ye))}getRootRanges(t){return this.indirect?[{offset:0,count:this._indirectBuffer.length}]:Ud(this.geometry,t,this.primitiveStride)}raycastObject3D(){throw new Error("BVH: raycastObject3D() not implemented")}};var pi=class{constructor(){this.min=1/0,this.max=-1/0}setFromPointsField(t,e){let n=1/0,i=-1/0;for(let r=0,o=t.length;r<o;r++){let l=t[r][e];n=l<n?l:n,i=l>i?l:i}this.min=n,this.max=i}setFromPoints(t,e){let n=1/0,i=-1/0;for(let r=0,o=e.length;r<o;r++){let a=e[r],l=t.dot(a);n=l<n?l:n,i=l>i?l:i}this.min=n,this.max=i}isSeparated(t){return this.min>t.max||t.min>this.max}};pi.prototype.setFromBox=(function(){let s=new D;return function(e,n){let i=n.min,r=n.max,o=1/0,a=-1/0;for(let l=0;l<=1;l++)for(let c=0;c<=1;c++)for(let u=0;u<=1;u++){s.x=i.x*l+r.x*(1-l),s.y=i.y*c+r.y*(1-c),s.z=i.z*u+r.z*(1-u);let f=e.dot(s);o=Math.min(f,o),a=Math.max(f,a)}this.min=o,this.max=a}})();var X1=(function(){let s=new D,t=new D,e=new D;return function(i,r,o){let a=i.start,l=s,c=r.start,u=t;e.subVectors(a,c),s.subVectors(i.end,i.start),t.subVectors(r.end,r.start);let f=e.dot(u),h=u.dot(l),d=u.dot(u),g=e.dot(l),p=l.dot(l)*d-h*h,m,v;p!==0?m=(f*h-g*d)/p:m=0,v=(f+m*h)/d,o.x=m,o.y=v}})(),il=(function(){let s=new Dt,t=new D,e=new D;return function(i,r,o,a){X1(i,r,s);let l=s.x,c=s.y;if(l>=0&&l<=1&&c>=0&&c<=1){i.at(l,o),r.at(c,a);return}else if(l>=0&&l<=1){c<0?r.at(0,a):r.at(1,a),i.closestPointToPoint(a,!0,o);return}else if(c>=0&&c<=1){l<0?i.at(0,o):i.at(1,o),r.closestPointToPoint(o,!0,a);return}else{let u;l<0?u=i.start:u=i.end;let f;c<0?f=r.start:f=r.end;let h=t,d=e;if(i.closestPointToPoint(f,!0,t),r.closestPointToPoint(u,!0,e),h.distanceToSquared(f)<=d.distanceToSquared(u)){o.copy(h),a.copy(f);return}else{o.copy(u),a.copy(d);return}}}})(),e0=(function(){let s=new D,t=new D,e=new Hn,n=new qn;return function(r,o){let{radius:a,center:l}=r,{a:c,b:u,c:f}=o;if(n.start=c,n.end=u,n.closestPointToPoint(l,!0,s).distanceTo(l)<=a||(n.start=c,n.end=f,n.closestPointToPoint(l,!0,s).distanceTo(l)<=a)||(n.start=u,n.end=f,n.closestPointToPoint(l,!0,s).distanceTo(l)<=a))return!0;let x=o.getPlane(e);if(Math.abs(x.distanceToPoint(l))<=a){let m=x.projectPoint(l,t);if(o.containsPoint(m))return!0}return!1}})();var q1=["x","y","z"],bs=1e-15,n0=bs*bs;function wi(s){return Math.abs(s)<bs}var Rn=class extends ui{constructor(...t){super(...t),this.isExtendedTriangle=!0,this.satAxes=new Array(4).fill().map(()=>new D),this.satBounds=new Array(4).fill().map(()=>new pi),this.points=[this.a,this.b,this.c],this.plane=new Hn,this.isDegenerateIntoSegment=!1,this.isDegenerateIntoPoint=!1,this.degenerateSegment=new qn,this.needsUpdate=!0}intersectsSphere(t){return e0(t,this)}update(){let t=this.a,e=this.b,n=this.c,i=this.points,r=this.satAxes,o=this.satBounds,a=r[0],l=o[0];this.getNormal(a),l.setFromPoints(a,i);let c=r[1],u=o[1];c.subVectors(t,e),u.setFromPoints(c,i);let f=r[2],h=o[2];f.subVectors(e,n),h.setFromPoints(f,i);let d=r[3],g=o[3];d.subVectors(n,t),g.setFromPoints(d,i);let x=c.length(),p=f.length(),m=d.length();this.isDegenerateIntoPoint=!1,this.isDegenerateIntoSegment=!1,x<bs?p<bs||m<bs?this.isDegenerateIntoPoint=!0:(this.isDegenerateIntoSegment=!0,this.degenerateSegment.start.copy(t),this.degenerateSegment.end.copy(n)):p<bs?m<bs?this.isDegenerateIntoPoint=!0:(this.isDegenerateIntoSegment=!0,this.degenerateSegment.start.copy(e),this.degenerateSegment.end.copy(t)):m<bs&&(this.isDegenerateIntoSegment=!0,this.degenerateSegment.start.copy(n),this.degenerateSegment.end.copy(e)),this.plane.setFromNormalAndCoplanarPoint(a,t),this.needsUpdate=!1}};Rn.prototype.closestPointToSegment=(function(){let s=new D,t=new D,e=new qn;return function(i,r=null,o=null){this.needsUpdate&&this.update();let{start:a,end:l}=i,c=this.points,u,f=1/0,h=this.plane.distanceToPoint(a),d=this.plane.distanceToPoint(l);if(h*d<0&&this.plane.intersectLine(i,s)!==null&&this.containsPoint(s))return r&&r.copy(s),o&&o.copy(s),0;for(let g=0;g<3;g++){let x=(g+1)%3;e.start.copy(c[g]),e.end.copy(c[x]),il(e,i,s,t),u=s.distanceToSquared(t),u<f&&(f=u,r&&r.copy(s),o&&o.copy(t))}return this.closestPointToPoint(a,s),u=a.distanceToSquared(s),u<f&&(f=u,r&&r.copy(s),o&&o.copy(a)),this.closestPointToPoint(l,s),u=l.distanceToSquared(s),u<f&&(f=u,r&&r.copy(s),o&&o.copy(l)),Math.sqrt(f)}})();Rn.prototype.intersectsTriangle=(function(){let s=new Rn,t=new pi,e=new pi,n=new D,i=new D,r=new D,o=new D,a=new qn,l=new qn,c=new D,u=new Dt,f=new Dt;function h(S,_,b,w){let y=n;!S.isDegenerateIntoPoint&&!S.isDegenerateIntoSegment?y.copy(S.plane.normal):y.copy(_.plane.normal);let M=S.satBounds,E=S.satAxes;for(let P=1;P<4;P++){let I=M[P],L=E[P];if(t.setFromPoints(L,_.points),I.isSeparated(t)||(o.copy(y).cross(L),t.setFromPoints(o,S.points),e.setFromPoints(o,_.points),t.isSeparated(e)))return!1}let T=_.satBounds,C=_.satAxes;for(let P=1;P<4;P++){let I=T[P],L=C[P];if(t.setFromPoints(L,S.points),I.isSeparated(t)||(o.crossVectors(y,L),t.setFromPoints(o,S.points),e.setFromPoints(o,_.points),t.isSeparated(e)))return!1}return b&&(w||console.warn("ExtendedTriangle.intersectsTriangle: Triangles are coplanar which does not support an output edge. Setting edge to 0, 0, 0."),b.start.set(0,0,0),b.end.set(0,0,0)),!0}function d(S,_,b,w,y,M,E,T,C,P,I){let L=E/(E-T);P.x=w+(y-w)*L,I.start.subVectors(_,S).multiplyScalar(L).add(S),L=E/(E-C),P.y=w+(M-w)*L,I.end.subVectors(b,S).multiplyScalar(L).add(S)}function g(S,_,b,w,y,M,E,T,C,P,I){if(y>0)d(S.c,S.a,S.b,w,_,b,C,E,T,P,I);else if(M>0)d(S.b,S.a,S.c,b,_,w,T,E,C,P,I);else if(T*C>0||E!=0)d(S.a,S.b,S.c,_,b,w,E,T,C,P,I);else if(T!=0)d(S.b,S.a,S.c,b,_,w,T,E,C,P,I);else if(C!=0)d(S.c,S.a,S.b,w,_,b,C,E,T,P,I);else return!0;return!1}function x(S,_,b,w){let y=_.degenerateSegment,M=S.plane.distanceToPoint(y.start),E=S.plane.distanceToPoint(y.end);return wi(M)?wi(E)?h(S,_,b,w):(b&&(b.start.copy(y.start),b.end.copy(y.start)),S.containsPoint(y.start)):wi(E)?(b&&(b.start.copy(y.end),b.end.copy(y.end)),S.containsPoint(y.end)):S.plane.intersectLine(y,n)!=null?(b&&(b.start.copy(n),b.end.copy(n)),S.containsPoint(n)):!1}function p(S,_,b){let w=_.a;return wi(S.plane.distanceToPoint(w))&&S.containsPoint(w)?(b&&(b.start.copy(w),b.end.copy(w)),!0):!1}function m(S,_,b){let w=S.degenerateSegment,y=_.a;return w.closestPointToPoint(y,!0,n),y.distanceToSquared(n)<n0?(b&&(b.start.copy(y),b.end.copy(y)),!0):!1}function v(S,_,b,w){if(S.isDegenerateIntoSegment)if(_.isDegenerateIntoSegment){let y=S.degenerateSegment,M=_.degenerateSegment,E=i,T=r;y.delta(E),M.delta(T);let C=n.subVectors(M.start,y.start),P=E.x*T.y-E.y*T.x;if(wi(P))return!1;let I=(C.x*T.y-C.y*T.x)/P,L=-(E.x*C.y-E.y*C.x)/P;if(I<0||I>1||L<0||L>1)return!1;let F=y.start.z+E.z*I,k=M.start.z+T.z*L;return wi(F-k)?(b&&(b.start.copy(y.start).addScaledVector(E,I),b.end.copy(y.start).addScaledVector(E,I)),!0):!1}else return _.isDegenerateIntoPoint?m(S,_,b):x(_,S,b,w);else{if(S.isDegenerateIntoPoint)return _.isDegenerateIntoPoint?_.a.distanceToSquared(S.a)<n0?(b&&(b.start.copy(S.a),b.end.copy(S.a)),!0):!1:_.isDegenerateIntoSegment?m(_,S,b):p(_,S,b);if(_.isDegenerateIntoPoint)return p(S,_,b);if(_.isDegenerateIntoSegment)return x(S,_,b,w)}}return function(_,b=null,w=!1){this.needsUpdate&&this.update(),_.isExtendedTriangle?_.needsUpdate&&_.update():(s.copy(_),s.update(),_=s);let y=v(this,_,b,w);if(y!==void 0)return y;let M=this.plane,E=_.plane,T=E.distanceToPoint(this.a),C=E.distanceToPoint(this.b),P=E.distanceToPoint(this.c);wi(T)&&(T=0),wi(C)&&(C=0),wi(P)&&(P=0);let I=T*C,L=T*P;if(I>0&&L>0)return!1;let F=M.distanceToPoint(_.a),k=M.distanceToPoint(_.b),G=M.distanceToPoint(_.c);wi(F)&&(F=0),wi(k)&&(k=0),wi(G)&&(G=0);let X=F*k,U=F*G;if(X>0&&U>0)return!1;i.copy(M.normal),r.copy(E.normal);let V=i.cross(r),W=0,J=Math.abs(V.x),at=Math.abs(V.y);at>J&&(J=at,W=1),Math.abs(V.z)>J&&(W=2);let ut=q1[W],dt=this.a[ut],Et=this.b[ut],rt=this.c[ut],Rt=_.a[ut],Zt=_.b[ut],H=_.c[ut];if(g(this,dt,Et,rt,I,L,T,C,P,u,a))return h(this,_,b,w);if(g(_,Rt,Zt,H,X,U,F,k,G,f,l))return h(this,_,b,w);if(u.y<u.x){let st=u.y;u.y=u.x,u.x=st,c.copy(a.start),a.start.copy(a.end),a.end.copy(c)}if(f.y<f.x){let st=f.y;f.y=f.x,f.x=st,c.copy(l.start),l.start.copy(l.end),l.end.copy(c)}return u.y<f.x||f.y<u.x?!1:(b&&(f.x>u.x?b.start.copy(l.start):b.start.copy(a.start),f.y<u.y?b.end.copy(l.end):b.end.copy(a.end)),!0)}})();Rn.prototype.distanceToPoint=(function(){let s=new D;return function(e){return this.closestPointToPoint(e,s),e.distanceTo(s)}})();Rn.prototype.distanceToTriangle=(function(){let s=new D,t=new D,e=["a","b","c"],n=new qn,i=new qn;return function(o,a=null,l=null){let c=a||l?n:null;if(this.intersectsTriangle(o,c,!0))return(a||l)&&(a&&c.getCenter(a),l&&c.getCenter(l)),0;let u=1/0;for(let f=0;f<3;f++){let h,d=e[f],g=o[d];this.closestPointToPoint(g,s),h=g.distanceToSquared(s),h<u&&(u=h,a&&a.copy(s),l&&l.copy(g));let x=this[d];o.closestPointToPoint(x,s),h=x.distanceToSquared(s),h<u&&(u=h,a&&a.copy(x),l&&l.copy(s))}for(let f=0;f<3;f++){let h=e[f],d=e[(f+1)%3];n.set(this[h],this[d]);for(let g=0;g<3;g++){let x=e[g],p=e[(g+1)%3];i.set(o[x],o[p]),il(n,i,s,t);let m=s.distanceToSquared(t);m<u&&(u=m,a&&a.copy(s),l&&l.copy(t))}}return Math.sqrt(u)}})();var Qe=class{constructor(t,e,n){this.isOrientedBox=!0,this.min=new D,this.max=new D,this.matrix=new wt,this.invMatrix=new wt,this.points=new Array(8).fill().map(()=>new D),this.satAxes=new Array(3).fill().map(()=>new D),this.satBounds=new Array(3).fill().map(()=>new pi),this.alignedSatBounds=new Array(3).fill().map(()=>new pi),this.needsUpdate=!1,t&&this.min.copy(t),e&&this.max.copy(e),n&&this.matrix.copy(n)}set(t,e,n){this.min.copy(t),this.max.copy(e),this.matrix.copy(n),this.needsUpdate=!0}copy(t){this.min.copy(t.min),this.max.copy(t.max),this.matrix.copy(t.matrix),this.needsUpdate=!0}};Qe.prototype.update=(function(){return function(){let t=this.matrix,e=this.min,n=this.max,i=this.points;for(let c=0;c<=1;c++)for(let u=0;u<=1;u++)for(let f=0;f<=1;f++){let h=1*c|2*u|4*f,d=i[h];d.x=c?n.x:e.x,d.y=u?n.y:e.y,d.z=f?n.z:e.z,d.applyMatrix4(t)}let r=this.satBounds,o=this.satAxes,a=i[0];for(let c=0;c<3;c++){let u=o[c],f=r[c],h=1<<c,d=i[h];u.subVectors(a,d),f.setFromPoints(u,i)}let l=this.alignedSatBounds;l[0].setFromPointsField(i,"x"),l[1].setFromPointsField(i,"y"),l[2].setFromPointsField(i,"z"),this.invMatrix.copy(this.matrix).invert(),this.needsUpdate=!1}})();Qe.prototype.intersectsBox=(function(){let s=new pi;return function(e){this.needsUpdate&&this.update();let n=e.min,i=e.max,r=this.satBounds,o=this.satAxes,a=this.alignedSatBounds;if(s.min=n.x,s.max=i.x,a[0].isSeparated(s)||(s.min=n.y,s.max=i.y,a[1].isSeparated(s))||(s.min=n.z,s.max=i.z,a[2].isSeparated(s)))return!1;for(let l=0;l<3;l++){let c=o[l],u=r[l];if(s.setFromBox(c,e),u.isSeparated(s))return!1}return!0}})();Qe.prototype.intersectsTriangle=(function(){let s=new Rn,t=new Array(3),e=new pi,n=new pi,i=new D;return function(o){this.needsUpdate&&this.update(),o.isExtendedTriangle?o.needsUpdate&&o.update():(s.copy(o),s.update(),o=s);let a=this.satBounds,l=this.satAxes;t[0]=o.a,t[1]=o.b,t[2]=o.c;for(let h=0;h<3;h++){let d=a[h],g=l[h];if(e.setFromPoints(g,t),d.isSeparated(e))return!1}let c=o.satBounds,u=o.satAxes,f=this.points;for(let h=0;h<3;h++){let d=c[h],g=u[h];if(e.setFromPoints(g,f),d.isSeparated(e))return!1}for(let h=0;h<3;h++){let d=l[h];for(let g=0;g<4;g++){let x=u[g];if(i.crossVectors(d,x),e.setFromPoints(i,t),n.setFromPoints(i,f),e.isSeparated(n))return!1}}return!0}})();Qe.prototype.closestPointToPoint=(function(){return function(t,e){return this.needsUpdate&&this.update(),e.copy(t).applyMatrix4(this.invMatrix).clamp(this.min,this.max).applyMatrix4(this.matrix),e}})();Qe.prototype.distanceToPoint=(function(){let s=new D;return function(e){return this.closestPointToPoint(e,s),e.distanceTo(s)}})();Qe.prototype.distanceToBox=(function(){let s=["x","y","z"],t=new Array(12).fill().map(()=>new qn),e=new Array(12).fill().map(()=>new qn),n=new D,i=new D;return function(o,a=0,l=null,c=null){if(this.needsUpdate&&this.update(),this.intersectsBox(o))return(l||c)&&(o.getCenter(i),this.closestPointToPoint(i,n),o.clampPoint(n,i),l&&l.copy(n),c&&c.copy(i)),0;let u=a*a,f=o.min,h=o.max,d=this.points,g=1/0;for(let p=0;p<8;p++){let m=d[p];i.copy(m).clamp(f,h);let v=m.distanceToSquared(i);if(v<g&&(g=v,l&&l.copy(m),c&&c.copy(i),v<u))return Math.sqrt(v)}let x=0;for(let p=0;p<3;p++)for(let m=0;m<=1;m++)for(let v=0;v<=1;v++){let S=(p+1)%3,_=(p+2)%3,b=m<<S|v<<_,w=1<<p|m<<S|v<<_,y=d[b],M=d[w];t[x].set(y,M);let T=s[p],C=s[S],P=s[_],I=e[x],L=I.start,F=I.end;L[T]=f[T],L[C]=m?f[C]:h[C],L[P]=v?f[P]:h[P],F[T]=h[T],F[C]=m?f[C]:h[C],F[P]=v?f[P]:h[P],x++}for(let p=0;p<=1;p++)for(let m=0;m<=1;m++)for(let v=0;v<=1;v++){i.x=p?h.x:f.x,i.y=m?h.y:f.y,i.z=v?h.z:f.z,this.closestPointToPoint(i,n);let S=i.distanceToSquared(n);if(S<g&&(g=S,l&&l.copy(n),c&&c.copy(i),S<u))return Math.sqrt(S)}for(let p=0;p<12;p++){let m=t[p];for(let v=0;v<12;v++){let S=e[v];il(m,S,n,i);let _=n.distanceToSquared(i);if(_<g&&(g=_,l&&l.copy(n),c&&c.copy(i),_<u))return Math.sqrt(_)}}return Math.sqrt(g)}})();var Fd=class extends qs{constructor(){super(()=>new Rn)}},Zn=new Fd;var sl=new D,Bd=new D;function i0(s,t,e={},n=0,i=1/0){let r=n*n,o=i*i,a=1/0,l=null;if(s.shapecast({boundsTraverseOrder:u=>(sl.copy(t).clamp(u.min,u.max),sl.distanceToSquared(t)),intersectsBounds:(u,f,h)=>h<a&&h<o,intersectsTriangle:(u,f)=>{u.closestPointToPoint(t,sl);let h=t.distanceToSquared(sl);return h<a&&(Bd.copy(sl),a=h,l=f),h<r}}),a===1/0)return null;let c=Math.sqrt(a);return e.point?e.point.copy(Bd):e.point=Bd.clone(),e.distance=c,e.faceIndex=l,e}var Uu=parseInt("188")>=169,Y1=parseInt("188")<=161,wr=new D,Tr=new D,Er=new D,Fu=new Dt,Bu=new Dt,Ou=new Dt,s0=new D,r0=new D,o0=new D,rl=new D;function K1(s,t,e,n,i,r,o,a){let l;if(r===_n?l=s.intersectTriangle(n,e,t,!0,i):l=s.intersectTriangle(t,e,n,r!==pe,i),l===null)return null;let c=s.origin.distanceTo(i);return c<o||c>a?null:{distance:c,point:i.clone()}}function a0(s,t,e,n,i,r,o,a,l,c,u){wr.fromBufferAttribute(t,r),Tr.fromBufferAttribute(t,o),Er.fromBufferAttribute(t,a);let f=K1(s,wr,Tr,Er,rl,l,c,u);if(f){if(n){Fu.fromBufferAttribute(n,r),Bu.fromBufferAttribute(n,o),Ou.fromBufferAttribute(n,a),f.uv=new Dt;let d=ui.getInterpolation(rl,wr,Tr,Er,Fu,Bu,Ou,f.uv);Uu||(f.uv=d)}if(i){Fu.fromBufferAttribute(i,r),Bu.fromBufferAttribute(i,o),Ou.fromBufferAttribute(i,a),f.uv1=new Dt;let d=ui.getInterpolation(rl,wr,Tr,Er,Fu,Bu,Ou,f.uv1);Uu||(f.uv1=d),Y1&&(f.uv2=f.uv1)}if(e){s0.fromBufferAttribute(e,r),r0.fromBufferAttribute(e,o),o0.fromBufferAttribute(e,a),f.normal=new D;let d=ui.getInterpolation(rl,wr,Tr,Er,s0,r0,o0,f.normal);f.normal.dot(s.direction)>0&&f.normal.multiplyScalar(-1),Uu||(f.normal=d)}let h={a:r,b:o,c:a,normal:new D,materialIndex:0};if(ui.getNormal(wr,Tr,Er,h.normal),f.face=h,f.faceIndex=r,Uu){let d=new D;ui.getBarycoord(rl,wr,Tr,Er,d),f.barycoord=d}}return f}function l0(s){return s&&s.isMaterial?s.side:s}function zo(s,t,e,n,i,r,o){let a=n*3,l=a+0,c=a+1,u=a+2,{index:f,groups:h}=s;s.index&&(l=f.getX(l),c=f.getX(c),u=f.getX(u));let{position:d,normal:g,uv:x,uv1:p}=s.attributes;if(Array.isArray(t)){let m=n*3;for(let v=0,S=h.length;v<S;v++){let{start:_,count:b,materialIndex:w}=h[v];if(m>=_&&m<_+b){let y=l0(t[w]),M=a0(e,d,g,x,p,l,c,u,y,r,o);if(M)if(M.faceIndex=n,M.face.materialIndex=w,i)i.push(M);else return M}}}else{let m=l0(t),v=a0(e,d,g,x,p,l,c,u,m,r,o);if(v)if(v.faceIndex=n,v.face.materialIndex=0,i)i.push(v);else return v}return null}function We(s,t,e,n){let i=s.a,r=s.b,o=s.c,a=t,l=t+1,c=t+2;e&&(a=e.getX(a),l=e.getX(l),c=e.getX(c)),i.x=n.getX(a),i.y=n.getY(a),i.z=n.getZ(a),r.x=n.getX(l),r.y=n.getY(l),r.z=n.getZ(l),o.x=n.getX(c),o.y=n.getY(c),o.z=n.getZ(c)}function c0(s,t,e,n,i,r,o,a){let{geometry:l,_indirectBuffer:c}=s;for(let u=n,f=n+i;u<f;u++)zo(l,t,e,u,r,o,a)}function u0(s,t,e,n,i,r,o){let{geometry:a,_indirectBuffer:l}=s,c=1/0,u=null;for(let f=n,h=n+i;f<h;f++){let d;d=zo(a,t,e,f,null,r,o),d&&d.distance<c&&(u=d,c=d.distance)}return u}function h0(s,t,e,n,i,r,o){let{geometry:a}=e,{index:l}=a,c=a.attributes.position;for(let u=s,f=t+s;u<f;u++){let h;if(h=u,We(o,h*3,l,c),o.needsUpdate=!0,n(o,h,i,r))return!0}return!1}function f0(s,t=null){t&&Array.isArray(t)&&(t=new Set(t));let e=s.geometry,n=e.index?e.index.array:null,i=e.attributes.position,r,o,a,l,c=0,u=s._roots;for(let h=0,d=u.length;h<d;h++)r=u[h],o=new Uint32Array(r),a=new Uint16Array(r),l=new Float32Array(r),f(0,c),c+=r.byteLength;function f(h,d,g=!1){let x=h*2;if(me(x,a)){let p=Ce(h,o),m=Ne(x,a),v=1/0,S=1/0,_=1/0,b=-1/0,w=-1/0,y=-1/0;for(let M=3*p,E=3*(p+m);M<E;M++){let T=n[M],C=i.getX(T),P=i.getY(T),I=i.getZ(T);C<v&&(v=C),C>b&&(b=C),P<S&&(S=P),P>w&&(w=P),I<_&&(_=I),I>y&&(y=I)}return l[h+0]!==v||l[h+1]!==S||l[h+2]!==_||l[h+3]!==b||l[h+4]!==w||l[h+5]!==y?(l[h+0]=v,l[h+1]=S,l[h+2]=_,l[h+3]=b,l[h+4]=w,l[h+5]=y,!0):!1}else{let p=be(h),m=we(h,o),v=g,S=!1,_=!1;if(t){if(!v){let T=p/8+d/32,C=m/8+d/32;S=t.has(T),_=t.has(C),v=!S&&!_}}else S=!0,_=!0;let b=v||S,w=v||_,y=!1;b&&(y=f(p,d,v));let M=!1;w&&(M=f(m,d,v));let E=y||M;if(E)for(let T=0;T<3;T++){let C=p+T,P=m+T,I=l[C],L=l[C+3],F=l[P],k=l[P+3];l[h+T]=I<F?I:F,l[h+T+3]=L>k?L:k}return E}}}function On(s,t,e,n,i){let r,o,a,l,c,u,f=1/e.direction.x,h=1/e.direction.y,d=1/e.direction.z,g=e.origin.x,x=e.origin.y,p=e.origin.z,m=t[s],v=t[s+3],S=t[s+1],_=t[s+3+1],b=t[s+2],w=t[s+3+2];return f>=0?(r=(m-g)*f,o=(v-g)*f):(r=(v-g)*f,o=(m-g)*f),h>=0?(a=(S-x)*h,l=(_-x)*h):(a=(_-x)*h,l=(S-x)*h),r>l||a>o||((a>r||isNaN(r))&&(r=a),(l<o||isNaN(o))&&(o=l),d>=0?(c=(b-p)*d,u=(w-p)*d):(c=(w-p)*d,u=(b-p)*d),r>u||c>o)?!1:((c>r||r!==r)&&(r=c),(u<o||o!==o)&&(o=u),r<=i&&o>=n)}function d0(s,t,e,n,i,r,o,a){let{geometry:l,_indirectBuffer:c}=s;for(let u=n,f=n+i;u<f;u++){let h=c?c[u]:u;zo(l,t,e,h,r,o,a)}}function p0(s,t,e,n,i,r,o){let{geometry:a,_indirectBuffer:l}=s,c=1/0,u=null;for(let f=n,h=n+i;f<h;f++){let d;d=zo(a,t,e,l?l[f]:f,null,r,o),d&&d.distance<c&&(u=d,c=d.distance)}return u}function m0(s,t,e,n,i,r,o){let{geometry:a}=e,{index:l}=a,c=a.attributes.position;for(let u=s,f=t+s;u<f;u++){let h;if(h=e.resolveTriangleIndex(u),We(o,h*3,l,c),o.needsUpdate=!0,n(o,h,i,r))return!0}return!1}function g0(s,t,e,n,i,r,o){he.setBuffer(s._roots[t]),On(0,he.float32Array,n,r,o)&&Od(0,s,e,n,i,r,o),he.clearBuffer()}function Od(s,t,e,n,i,r,o){let{float32Array:a,uint16Array:l,uint32Array:c}=he,u=s*2;if(me(u,l)){let h=Ce(s,c),d=Ne(u,l);c0(t,e,n,h,d,i,r,o)}else{let h=be(s);On(h,a,n,r,o)&&Od(h,t,e,n,i,r,o);let d=we(s,c);On(d,a,n,r,o)&&Od(d,t,e,n,i,r,o)}}var Z1=["x","y","z"];function x0(s,t,e,n,i,r){he.setBuffer(s._roots[t]);let o=null;return On(0,he.float32Array,n,i,r)&&(o=zd(0,s,e,n,i,r)),he.clearBuffer(),o}function zd(s,t,e,n,i,r){let{float32Array:o,uint16Array:a,uint32Array:l}=he,c=s*2;if(me(c,a)){let f=Ce(s,l),h=Ne(c,a);return u0(t,e,n,f,h,i,r)}else{let f=Io(s,l),h=Z1[f],g=n.direction[h]>=0,x,p;g?(x=be(s),p=we(s,l)):(x=we(s,l),p=be(s));let v=On(x,o,n,i,r)?zd(x,t,e,n,i,r):null;if(v){let b=v.point[h];if(g?b<=o[p+f]:b>=o[p+f+3])return v}let _=On(p,o,n,i,r)?zd(p,t,e,n,i,r):null;return v&&_?v.distance<=_.distance?v:_:v||_||null}}var zu=new ye,ko=new Rn,Vo=new Rn,ol=new wt,y0=new Qe,ku=new Qe;function v0(s,t,e,n){he.setBuffer(s._roots[t]);let i=kd(0,s,e,n);return he.clearBuffer(),i}function kd(s,t,e,n,i=null){let{float32Array:r,uint16Array:o,uint32Array:a}=he,l=s*2;if(i===null&&(e.boundingBox||e.computeBoundingBox(),y0.set(e.boundingBox.min,e.boundingBox.max,n),i=y0),me(l,o)){let u=t.geometry,f=u.index,h=u.attributes.position,d=e.index,g=e.attributes.position,x=Ce(s,a),p=Ne(l,o);if(ol.copy(n).invert(),e.boundsTree)return Oe(s,r,ku),ku.matrix.copy(ol),ku.needsUpdate=!0,e.boundsTree.shapecast({intersectsBounds:v=>ku.intersectsBox(v),intersectsTriangle:v=>{v.a.applyMatrix4(n),v.b.applyMatrix4(n),v.c.applyMatrix4(n),v.needsUpdate=!0;for(let S=x*3,_=(p+x)*3;S<_;S+=3)if(We(Vo,S,f,h),Vo.needsUpdate=!0,v.intersectsTriangle(Vo))return!0;return!1}});{let m=Zs(e);for(let v=x*3,S=(p+x)*3;v<S;v+=3){We(ko,v,f,h),ko.a.applyMatrix4(ol),ko.b.applyMatrix4(ol),ko.c.applyMatrix4(ol),ko.needsUpdate=!0;for(let _=0,b=m*3;_<b;_+=3)if(We(Vo,_,d,g),Vo.needsUpdate=!0,ko.intersectsTriangle(Vo))return!0}}}else{let u=be(s),f=we(s,a);return Oe(u,r,zu),!!(i.intersectsBox(zu)&&kd(u,t,e,n,i)||(Oe(f,r,zu),i.intersectsBox(zu)&&kd(f,t,e,n,i)))}}var Vu=new wt,Vd=new Qe,al=new Qe,J1=new D,$1=new D,j1=new D,Q1=new D;function _0(s,t,e,n={},i={},r=0,o=1/0){t.boundingBox||t.computeBoundingBox(),Vd.set(t.boundingBox.min,t.boundingBox.max,e),Vd.needsUpdate=!0;let a=s.geometry,l=a.attributes.position,c=a.index,u=t.attributes.position,f=t.index,h=Zn.getPrimitive(),d=Zn.getPrimitive(),g=J1,x=$1,p=null,m=null;i&&(p=j1,m=Q1);let v=1/0,S=null,_=null;return Vu.copy(e).invert(),al.matrix.copy(Vu),s.shapecast({boundsTraverseOrder:b=>Vd.distanceToBox(b),intersectsBounds:(b,w,y)=>y<v&&y<o?(w&&(al.min.copy(b.min),al.max.copy(b.max),al.needsUpdate=!0),!0):!1,intersectsRange:(b,w)=>{if(t.boundsTree)return t.boundsTree.shapecast({boundsTraverseOrder:M=>al.distanceToBox(M),intersectsBounds:(M,E,T)=>T<v&&T<o,intersectsRange:(M,E)=>{for(let T=M,C=M+E;T<C;T++){We(d,3*T,f,u),d.a.applyMatrix4(e),d.b.applyMatrix4(e),d.c.applyMatrix4(e),d.needsUpdate=!0;for(let P=b,I=b+w;P<I;P++){We(h,3*P,c,l),h.needsUpdate=!0;let L=h.distanceToTriangle(d,g,p);if(L<v&&(x.copy(g),m&&m.copy(p),v=L,S=P,_=T),L<r)return!0}}}});{let y=Zs(t);for(let M=0,E=y;M<E;M++){We(d,3*M,f,u),d.a.applyMatrix4(e),d.b.applyMatrix4(e),d.c.applyMatrix4(e),d.needsUpdate=!0;for(let T=b,C=b+w;T<C;T++){We(h,3*T,c,l),h.needsUpdate=!0;let P=h.distanceToTriangle(d,g,p);if(P<v&&(x.copy(g),m&&m.copy(p),v=P,S=T,_=M),P<r)return!0}}}}}),Zn.releasePrimitive(h),Zn.releasePrimitive(d),v===1/0?null:(n.point?n.point.copy(x):n.point=x.clone(),n.distance=v,n.faceIndex=S,i&&(i.point?i.point.copy(m):i.point=m.clone(),i.point.applyMatrix4(Vu),x.applyMatrix4(Vu),i.distance=x.sub(i.point).length(),i.faceIndex=_),n)}function S0(s,t=null){t&&Array.isArray(t)&&(t=new Set(t));let e=s.geometry,n=e.index?e.index.array:null,i=e.attributes.position,r,o,a,l,c=0,u=s._roots;for(let h=0,d=u.length;h<d;h++)r=u[h],o=new Uint32Array(r),a=new Uint16Array(r),l=new Float32Array(r),f(0,c),c+=r.byteLength;function f(h,d,g=!1){let x=h*2;if(me(x,a)){let p=Ce(h,o),m=Ne(x,a),v=1/0,S=1/0,_=1/0,b=-1/0,w=-1/0,y=-1/0;for(let M=p,E=p+m;M<E;M++){let T=3*s.resolveTriangleIndex(M);for(let C=0;C<3;C++){let P=T+C;P=n?n[P]:P;let I=i.getX(P),L=i.getY(P),F=i.getZ(P);I<v&&(v=I),I>b&&(b=I),L<S&&(S=L),L>w&&(w=L),F<_&&(_=F),F>y&&(y=F)}}return l[h+0]!==v||l[h+1]!==S||l[h+2]!==_||l[h+3]!==b||l[h+4]!==w||l[h+5]!==y?(l[h+0]=v,l[h+1]=S,l[h+2]=_,l[h+3]=b,l[h+4]=w,l[h+5]=y,!0):!1}else{let p=be(h),m=we(h,o),v=g,S=!1,_=!1;if(t){if(!v){let T=p/8+d/32,C=m/8+d/32;S=t.has(T),_=t.has(C),v=!S&&!_}}else S=!0,_=!0;let b=v||S,w=v||_,y=!1;b&&(y=f(p,d,v));let M=!1;w&&(M=f(m,d,v));let E=y||M;if(E)for(let T=0;T<3;T++){let C=p+T,P=m+T,I=l[C],L=l[C+3],F=l[P],k=l[P+3];l[h+T]=I<F?I:F,l[h+T+3]=L>k?L:k}return E}}}function M0(s,t,e,n,i,r,o){he.setBuffer(s._roots[t]),On(0,he.float32Array,n,r,o)&&Hd(0,s,e,n,i,r,o),he.clearBuffer()}function Hd(s,t,e,n,i,r,o){let{float32Array:a,uint16Array:l,uint32Array:c}=he,u=s*2;if(me(u,l)){let h=Ce(s,c),d=Ne(u,l);d0(t,e,n,h,d,i,r,o)}else{let h=be(s);On(h,a,n,r,o)&&Hd(h,t,e,n,i,r,o);let d=we(s,c);On(d,a,n,r,o)&&Hd(d,t,e,n,i,r,o)}}var tb=["x","y","z"];function b0(s,t,e,n,i,r){he.setBuffer(s._roots[t]);let o=null;return On(0,he.float32Array,n,i,r)&&(o=Gd(0,s,e,n,i,r)),he.clearBuffer(),o}function Gd(s,t,e,n,i,r){let{float32Array:o,uint16Array:a,uint32Array:l}=he,c=s*2;if(me(c,a)){let f=Ce(s,l),h=Ne(c,a);return p0(t,e,n,f,h,i,r)}else{let f=Io(s,l),h=tb[f],g=n.direction[h]>=0,x,p;g?(x=be(s),p=we(s,l)):(x=we(s,l),p=be(s));let v=On(x,o,n,i,r)?Gd(x,t,e,n,i,r):null;if(v){let b=v.point[h];if(g?b<=o[p+f]:b>=o[p+f+3])return v}let _=On(p,o,n,i,r)?Gd(p,t,e,n,i,r):null;return v&&_?v.distance<=_.distance?v:_:v||_||null}}var Hu=new ye,Ho=new Rn,Go=new Rn,ll=new wt,w0=new Qe,Gu=new Qe;function T0(s,t,e,n){he.setBuffer(s._roots[t]);let i=Wd(0,s,e,n);return he.clearBuffer(),i}function Wd(s,t,e,n,i=null){let{float32Array:r,uint16Array:o,uint32Array:a}=he,l=s*2;if(i===null&&(e.boundingBox||e.computeBoundingBox(),w0.set(e.boundingBox.min,e.boundingBox.max,n),i=w0),me(l,o)){let u=t.geometry,f=u.index,h=u.attributes.position,d=e.index,g=e.attributes.position,x=Ce(s,a),p=Ne(l,o);if(ll.copy(n).invert(),e.boundsTree)return Oe(s,r,Gu),Gu.matrix.copy(ll),Gu.needsUpdate=!0,e.boundsTree.shapecast({intersectsBounds:v=>Gu.intersectsBox(v),intersectsTriangle:v=>{v.a.applyMatrix4(n),v.b.applyMatrix4(n),v.c.applyMatrix4(n),v.needsUpdate=!0;for(let S=x,_=p+x;S<_;S++)if(We(Go,3*t.resolveTriangleIndex(S),f,h),Go.needsUpdate=!0,v.intersectsTriangle(Go))return!0;return!1}});{let m=Zs(e);for(let v=x,S=p+x;v<S;v++){let _=t.resolveTriangleIndex(v);We(Ho,3*_,f,h),Ho.a.applyMatrix4(ll),Ho.b.applyMatrix4(ll),Ho.c.applyMatrix4(ll),Ho.needsUpdate=!0;for(let b=0,w=m*3;b<w;b+=3)if(We(Go,b,d,g),Go.needsUpdate=!0,Ho.intersectsTriangle(Go))return!0}}}else{let u=be(s),f=we(s,a);return Oe(u,r,Hu),!!(i.intersectsBox(Hu)&&Wd(u,t,e,n,i)||(Oe(f,r,Hu),i.intersectsBox(Hu)&&Wd(f,t,e,n,i)))}}var Wu=new wt,Xd=new Qe,cl=new Qe,eb=new D,nb=new D,ib=new D,sb=new D;function E0(s,t,e,n={},i={},r=0,o=1/0){t.boundingBox||t.computeBoundingBox(),Xd.set(t.boundingBox.min,t.boundingBox.max,e),Xd.needsUpdate=!0;let a=s.geometry,l=a.attributes.position,c=a.index,u=t.attributes.position,f=t.index,h=Zn.getPrimitive(),d=Zn.getPrimitive(),g=eb,x=nb,p=null,m=null;i&&(p=ib,m=sb);let v=1/0,S=null,_=null;return Wu.copy(e).invert(),cl.matrix.copy(Wu),s.shapecast({boundsTraverseOrder:b=>Xd.distanceToBox(b),intersectsBounds:(b,w,y)=>y<v&&y<o?(w&&(cl.min.copy(b.min),cl.max.copy(b.max),cl.needsUpdate=!0),!0):!1,intersectsRange:(b,w)=>{if(t.boundsTree){let y=t.boundsTree;return y.shapecast({boundsTraverseOrder:M=>cl.distanceToBox(M),intersectsBounds:(M,E,T)=>T<v&&T<o,intersectsRange:(M,E)=>{for(let T=M,C=M+E;T<C;T++){let P=y.resolveTriangleIndex(T);We(d,3*P,f,u),d.a.applyMatrix4(e),d.b.applyMatrix4(e),d.c.applyMatrix4(e),d.needsUpdate=!0;for(let I=b,L=b+w;I<L;I++){let F=s.resolveTriangleIndex(I);We(h,3*F,c,l),h.needsUpdate=!0;let k=h.distanceToTriangle(d,g,p);if(k<v&&(x.copy(g),m&&m.copy(p),v=k,S=I,_=T),k<r)return!0}}}})}else{let y=Zs(t);for(let M=0,E=y;M<E;M++){We(d,3*M,f,u),d.a.applyMatrix4(e),d.b.applyMatrix4(e),d.c.applyMatrix4(e),d.needsUpdate=!0;for(let T=b,C=b+w;T<C;T++){let P=s.resolveTriangleIndex(T);We(h,3*P,c,l),h.needsUpdate=!0;let I=h.distanceToTriangle(d,g,p);if(I<v&&(x.copy(g),m&&m.copy(p),v=I,S=T,_=M),I<r)return!0}}}}}),Zn.releasePrimitive(h),Zn.releasePrimitive(d),v===1/0?null:(n.point?n.point.copy(x):n.point=x.clone(),n.distance=v,n.faceIndex=S,i&&(i.point?i.point.copy(m):i.point=m.clone(),i.point.applyMatrix4(Wu),x.applyMatrix4(Wu),i.distance=x.sub(i.point).length(),i.faceIndex=_),n)}function qd(s,t,e){return s===null?null:(s.point.applyMatrix4(t.matrixWorld),s.distance=s.point.distanceTo(e.ray.origin),s.object=t,s)}var Xu=new Qe,qu=new ti,A0=new D,R0=new wt,C0=new D,Yd=["getX","getY","getZ"],Yu=class s extends Du{static serialize(t,e={}){e={cloneBuffers:!0,...e};let n=t.geometry,i=t._roots,r=t._indirectBuffer,o=n.getIndex(),a={version:1,roots:null,index:null,indirectBuffer:null};return e.cloneBuffers?(a.roots=i.map(l=>l.slice()),a.index=o?o.array.slice():null,a.indirectBuffer=r?r.slice():null):(a.roots=i,a.index=o?o.array:null,a.indirectBuffer=r),a}static deserialize(t,e,n={}){n={setIndex:!0,indirect:!!t.indirectBuffer,...n};let{index:i,roots:r,indirectBuffer:o}=t;t.version||(console.warn("MeshBVH.deserialize: Serialization format has been changed and will be fixed up. It is recommended to regenerate any stored serialized data."),l(r));let a=new s(e,{...n,[tl]:!0});if(a._roots=r,a._indirectBuffer=o||null,n.setIndex){let c=e.getIndex();if(c===null){let u=new Ge(t.index,1,!1);e.setIndex(u)}else c.array!==i&&(c.array.set(i),c.needsUpdate=!0)}return a;function l(c){for(let u=0;u<c.length;u++){let f=c[u],h=new Uint32Array(f),d=new Uint16Array(f);for(let g=0,x=f.byteLength/32;g<x;g++){let p=8*g,m=2*p;me(m,d)||(h[p+6]=h[p+6]/8-g)}}}}get primitiveStride(){return 3}get resolveTriangleIndex(){return this.resolvePrimitiveIndex}shiftTriangleOffsets(t){return super.shiftPrimitiveOffsets(t)}writePrimitiveBounds(t,e,n){let i=this.geometry,r=this._indirectBuffer,o=i.attributes.position,a=i.index?i.index.array:null,c=(r?r[t]:t)*3,u=c+0,f=c+1,h=c+2;a&&(u=a[u],f=a[f],h=a[h]);for(let d=0;d<3;d++){let g=o[Yd[d]](u),x=o[Yd[d]](f),p=o[Yd[d]](h),m=g;x<m&&(m=x),p<m&&(m=p);let v=g;x>v&&(v=x),p>v&&(v=p),e[n+d]=m,e[n+d+3]=v}return e}computePrimitiveBounds(t,e,n){let i=this.geometry,r=this._indirectBuffer,o=i.attributes.position,a=i.index?i.index.array:null,l=o.normalized;if(t<0||e+t-n.offset>n.length/6)throw new Error("MeshBVH: compute triangle bounds range is invalid.");let c=o.array,u=o.offset||0,f=3;o.isInterleavedBufferAttribute&&(f=o.data.stride);let h=["getX","getY","getZ"],d=n.offset;for(let g=t,x=t+e;g<x;g++){let m=(r?r[g]:g)*3,v=(g-d)*6,S=m+0,_=m+1,b=m+2;a&&(S=a[S],_=a[_],b=a[b]),l||(S=S*f+u,_=_*f+u,b=b*f+u);for(let w=0;w<3;w++){let y,M,E;l?(y=o[h[w]](S),M=o[h[w]](_),E=o[h[w]](b)):(y=c[S+w],M=c[_+w],E=c[b+w]);let T=y;M<T&&(T=M),E<T&&(T=E);let C=y;M>C&&(C=M),E>C&&(C=E);let P=(C-T)/2,I=w*2;n[v+I+0]=T+P,n[v+I+1]=P+(Math.abs(T)+P)*Po}}return n}raycastObject3D(t,e,n=[]){let{material:i}=t;if(i===void 0)return;R0.copy(t.matrixWorld).invert(),qu.copy(e.ray).applyMatrix4(R0),C0.setFromMatrixScale(t.matrixWorld),A0.copy(qu.direction).multiply(C0);let r=A0.length(),o=e.near/r,a=e.far/r;if(e.firstHitOnly===!0){let l=this.raycastFirst(qu,i,o,a);l=qd(l,t,e),l&&n.push(l)}else{let l=this.raycast(qu,i,o,a);for(let c=0,u=l.length;c<u;c++){let f=qd(l[c],t,e);f&&n.push(f)}}return n}refit(t=null){return(this.indirect?S0:f0)(this,t)}raycast(t,e=Yn,n=0,i=1/0){let r=this._roots,o=[],a=this.indirect?M0:g0;for(let l=0,c=r.length;l<c;l++)a(this,l,e,t,o,n,i);return o}raycastFirst(t,e=Yn,n=0,i=1/0){let r=this._roots,o=null,a=this.indirect?b0:x0;for(let l=0,c=r.length;l<c;l++){let u=a(this,l,e,t,n,i);u!=null&&(o==null||u.distance<o.distance)&&(o=u)}return o}intersectsGeometry(t,e){let n=!1,i=this._roots,r=this.indirect?T0:v0;for(let o=0,a=i.length;o<a&&(n=r(this,o,t,e),!n);o++);return n}shapecast(t){let e=Zn.getPrimitive(),n=super.shapecast({...t,intersectsPrimitive:t.intersectsTriangle,scratchPrimitive:e,iterate:this.indirect?m0:h0});return Zn.releasePrimitive(e),n}bvhcast(t,e,n){let{intersectsRanges:i,intersectsTriangles:r}=n,o=Zn.getPrimitive(),a=this.geometry.index,l=this.geometry.attributes.position,c=Zn.getPrimitive(),u=t.geometry.index,f=t.geometry.attributes.position;if(r){if(!(t instanceof s))throw new Error('MeshBVH: "intersectsTriangles" callback can only be used with another MeshBVH.');let h=(d,g,x,p,m,v,S,_)=>{for(let b=x,w=x+p;b<w;b++){let y=t.resolveTriangleIndex(b);We(c,y*3,u,f),c.a.applyMatrix4(e),c.b.applyMatrix4(e),c.c.applyMatrix4(e),c.needsUpdate=!0;for(let M=d,E=d+g;M<E;M++){let T=this.resolveTriangleIndex(M);if(We(o,T*3,a,l),o.needsUpdate=!0,r(o,c,T,y,m,v,S,_))return!0}}return!1};if(i){let d=i;i=function(g,x,p,m,v,S,_,b){return d(g,x,p,m,v,S,_,b)?!0:h(g,x,p,m,v,S,_,b)}}else i=h}return super.bvhcast(t,e,{intersectsRanges:i})}intersectsBox(t,e){return Xu.set(t.min,t.max,e),Xu.needsUpdate=!0,this.shapecast({intersectsBounds:n=>Xu.intersectsBox(n),intersectsTriangle:n=>Xu.intersectsTriangle(n)})}intersectsSphere(t){return this.shapecast({intersectsBounds:e=>t.intersectsBox(e),intersectsTriangle:e=>e.intersectsSphere(t)})}closestPointToGeometry(t,e,n={},i={},r=0,o=1/0){return(this.indirect?E0:_0)(this,t,e,n,i,r,o)}closestPointToPoint(t,e={},n=0,i=1/0){return i0(this,t,e,n,i)}};var rb=[[0,0]],ob=[[0,0],[1,.6],[-1,.6],[0,-1]],j3=new wt,Q3=new wt,t2=new Re,e2=new D,ab=new D(0,1,0),Kd=new ti,ul=new D,lb={point:new D,distance:0,faceIndex:0},hl=class{constructor(t,e,n){this.name=t,this.cave=n,this.bvh=new Yu(e,{maxLeafTris:6}),this.geo=e,e.computeBoundingSphere(),this.centre=e.boundingSphere.center.clone(),this.radius=e.boundingSphere.radius,this.rocks=[]}},Ku=class{constructor(){this.rocks=[],this.near=[]}add(t,e,n){let i={kind:t,pos:e.clone(),scale:n,centre:t.centre.clone().multiplyScalar(n).add(e),radius:t.radius*n,line:null};if(t.cave){let r=t.cave.map(a=>a.clone().multiplyScalar(n).add(e)),o=9*n;r.unshift(r[0].clone().add(r[0].clone().sub(r[1]).normalize().multiplyScalar(o))),r.push(r[r.length-1].clone().add(r[r.length-1].clone().sub(r[r.length-2]).normalize().multiplyScalar(o))),i.line=r}return this.rocks.push(i),i}remove(t){let e=this.rocks.indexOf(t);e>=0&&this.rocks.splice(e,1)}gather(t,e){this.near=this.rocks.filter(n=>n.centre.distanceTo(t)<n.radius+e)}ray(t,e,n,i=this.rocks){let r=null,o=n;for(let a of i){ul.copy(a.centre).sub(t);let l=ul.dot(e);if(l<-a.radius||l-a.radius>o||ul.lengthSq()-l*l>a.radius*a.radius)continue;Kd.origin.copy(t).sub(a.pos).divideScalar(a.scale),Kd.direction.copy(e);let c=a.kind.bvh.raycastFirst(Kd,pe,0,o/a.scale);c&&c.distance*a.scale<o&&(o=c.distance*a.scale,r={dist:o,rock:a,normal:c.face.normal.clone()},r.normal.dot(e)>0&&r.normal.negate())}return r&&(r.point=t.clone().addScaledVector(e,o)),r}clear(t,e,n){let i=e.clone().sub(t),r=i.length();if(r<.01)return 1;i.divideScalar(r);let o=new D().crossVectors(i,Math.abs(i.y)>.9?new D(1,0,0):ab).normalize(),a=new D().crossVectors(i,o),l=r,c=new D;for(let[u,f]of n?ob:rb){c.copy(t).addScaledVector(o,u*n).addScaledVector(a,f*n);let h=this.ray(c,i,l+n,this.near);h&&(l=Math.max(0,Math.min(l,h.dist-n)))}return l/r}closest(t,e,n){ul.copy(e).sub(t.pos).divideScalar(t.scale);let i=t.kind.bvh.closestPointToPoint(ul,lb,0,n/t.scale);return i?{point:i.point.clone().multiplyScalar(t.scale).add(t.pos),dist:i.distance*t.scale}:null}};function Js(s,t){let e=1e9,n=0,i=0,r=new D,o=new D;for(let a=0;a+1<s.length;a++){r.copy(s[a+1]).sub(s[a]);let l=r.length();r.divideScalar(l);let c=Math.min(l,Math.max(0,o.copy(t).sub(s[a]).dot(r))),u=o.copy(s[a]).addScaledVector(r,c).distanceTo(t);u<e&&(e=u,n=i+c),i+=l}return{at:n,away:e,long:i}}function Ar(s,t){for(let e=0;e+1<s.length;e++){let n=s[e].distanceTo(s[e+1]);if(t<=n||e+2===s.length)return s[e].clone().lerp(s[e+1],Math.min(1,t/n));t-=n}}var tn=D,Wo=Ms.clamp,Zd=Ms.lerp,Rr=new tn(0,1,0),kt={range:60,assist:13,minRope:2.5,topSpeed:36,pull:40,steer:3.2,lift:.22,keep:15,letGoAt:.45,fling:1.1,flingUp:4.2,dodgeSeconds:.75,dodge:9,maxAccel:85,gravity:14,drag:.04,max:58,gasUse:30,boost:16,gasReel:1.2,emptyPull:.5,gasHook:1,stiff:110,damp:.65,progressive:1,stall:.2,caveSpeed:26,walk:4.5,jump:5.2,kick:9.5,kickUp:6.5,climb:3.8,mass:70},Zu=(s,t)=>{let e=s.length();return e>t&&s.multiplyScalar(t/e),s},Ju=class{constructor(t){this.w=t,this.C=new tn,this.V=new tn,this.look=new tn(1,0,0),this.move=new tn,this.gas=100,this.grounded=!1,this.boost=!1,this.climbing=!1,this.wallTime=-9,this.wallN=new tn,this.time=0,this.lead=0,this.hooks=[0,1].map(()=>({on:!1,anchor:new tn,len:0,pass:new tn,passed:!1,over:!1,vault:null,line:null,detour:!1,again:0,stalled:0,born:0,rock:null})),this.reel=[!0,!0],this.pulse=()=>{},this.event=()=>{},this.safe=new tn,this.tension=[0,0],this.wantUp=!1,this.load=1,this.eyeUp=.78,this.posts=[]}aim(t,e){let n=this.w.ray(t,e,kt.range);if(n)return n;let i=Math.cos(kt.assist*Math.PI/180),r=null,o=new tn;for(let a of this.w.rocks){o.copy(a.centre).sub(t);let l=o.length();if(l<a.radius*.9||l>kt.range+a.radius)continue;o.divideScalar(l);let c=o.dot(e),u=Math.acos(Wo(c,-1,1)),f=Math.asin(Math.min(1,a.radius*.55/l)),h=Math.cos(Math.max(0,u-f));if(h<=i)continue;let d=e.clone().multiplyScalar(l).sub(o.clone().multiplyScalar(l));Zu(d,a.radius*.45);for(let g of[1,.5,0]){let x=a.centre.clone().addScaledVector(d,g).sub(t).normalize(),p=this.w.ray(t,x,kt.range);if(p){i=h,r=p;break}}}return r}fire(t,e,n){let i=this.aim(e,n);if(!i)return this.pulse(t,.15),this.event("miss",t),!1;if(this.gas<kt.gasHook)return this.pulse(t,.1),!1;this.gas-=kt.gasHook;let r=this.hooks[t],o=this.C;if(Object.assign(r,{on:!0,was:null,anchor:i.point,len:Math.max(kt.minRope,o.distanceTo(i.point)),passed:!1,over:!1,vault:null,line:null,detour:!1,again:0,stalled:0,tries:0,born:this.time,rock:i.rock,from:0}),i.point.y<o.y-1.5){let a=this.w.ray(i.point.clone().addScaledVector(Rr,15),new tn(0,-1,0),15.6);if(a&&a.normal.y>.6&&a.point.y>i.point.y-.2){let l=a.point.clone().addScaledVector(Rr,1.25);this.w.clear(o,l,.4)>.9&&(r.vault=l)}}return this.pulse(t,.7),this.event("hook",t),r.vault||(this.choose(t,i.rock),r.from=r.pass.distanceTo(o),this.grounded&&(this.V.y=Math.max(this.V.y,5.5),this.grounded=!1)),this.lead=t,!0}caveAround(t){for(let e of this.w.rocks)if(e.line&&e.centre.distanceTo(t)<e.radius&&Js(e.line,t).away<7.5*e.scale)return e;return null}aimCave(t,e){let n=Js(t.line,e),i=n.at>.75*n.long;for(let u=Math.min(n.at+18,n.long);u>=(i?n.at+1.5:n.at+1);u-=2.5){let f=Ar(t.line,u);if(this.w.clear(e,f,1.1)>.97)return t.pass.copy(f),t.detour=!1,!0}if(t.detour&&t.pass.distanceTo(e)>3)return!0;let r=n.at>.3*n.long,o=t.line[t.line.length-1],a=e.distanceTo(o),l=new tn,c=1e9;for(let u of[5,10,20,32])if(!(u<6&&!i))for(let f=0;f<10;f++)for(let h of[-25,10,45]){let d=f*.628,g=h*.01745;if(l.set(Math.cos(d)*Math.cos(g),Math.sin(g),Math.sin(d)*Math.cos(g)).multiplyScalar(u).add(e),i&&l.distanceTo(o)>a+2||this.w.clear(e,l,1.1)<.97)continue;let x=3*Math.max(0,t.line[0].y-25-l.y),p=(r?0:300)+u*.35+l.distanceTo(o)+x;if(p<c&&(c=p,t.pass.copy(l),t.detour=!0),!r)for(let m=0;m<5;m++){let v=Wo(n.at+15-m*10,0,n.long),S=Ar(t.line,v),_=u+l.distanceTo(S)-v*.6+x;if(!(_>=c||this.w.clear(l,S,1.1)<.97)){c=_,t.pass.copy(l),t.detour=!0;break}}}return c<1e8}choose(t,e){let n=this.hooks[t],i=this.C,r=n.anchor.clone().sub(i),o=r.length();r.y=0,r.lengthSq()<1&&r.set(this.V.x,0,this.V.z),r.lengthSq()<1&&r.set(this.look.x,0,this.look.z),r.normalize();let a=new tn(-r.z,0,r.x),l=this.V.clone().addScaledVector(this.move,6).dot(a),c=Wo(.3*o,4.5,10);n.passed=!1,n.over=n.anchor.y<i.y-1,n.line=null,n.stalled=0;let u=e&&e.line?e:this.caveAround(i);if(u){let x=Js(u.line,i);if(n.line=u.line,n.detour=!1,n.again=0,x.long-x.at>6&&this.aimCave(n,i))return;n.line=null}let f=new tn,h=new tn,d=[],g=-1e9;for(let x of[4.5,7,10,13.5])for(let p of[0,3,-3,6,-6,9,-9]){let m=n.anchor.clone().addScaledVector(Rr,n.over?x*.7:-x).addScaledVector(a,p).addScaledVector(r,1.2),v=-Math.abs(p)/7-Math.abs(x-c)/9+(p*l>0?.4:0);h.copy(m).addScaledVector(r,15).addScaledVector(Rr,3.5),d.push({p:m,taste:v,s:this.w.clear(i,m,0)*6+this.w.clear(m,h,0)*4+v})}d.sort((x,p)=>p.s-x.s);for(let x of d.slice(0,8)){h.copy(x.p).addScaledVector(r,15).addScaledVector(Rr,3.5);let p=this.w.clear(i,x.p,1.1)*6+this.w.clear(x.p,h,1.1)*4+x.taste;if(p>g&&(g=p,n.pass.copy(x.p)),p>9.6+x.taste)break}}letGo(t){let e=this.hooks[t];e.on&&e.passed&&!e.vault&&this.V.y>-2&&(this.V.multiplyScalar(kt.fling),this.V.y+=kt.flingUp,this.pulse(t,.35),this.event("fling",t)),this.release(t)}release(t){let e=this.hooks[t];e.on&&this.event("off",t),e.on=!1,e.vault=null,e.passed=!1}step(t){this.time+=t;let{V:e,C:n,hooks:i}=this,r=i[0].on||i[1].on;this.tension[0]=this.tension[1]=0;let o=[!1,!1];if(this.grounded&&!r){let x=Math.min(1,10*t);e.x+=(this.move.x*kt.walk-e.x)*x,e.z+=(this.move.z*kt.walk-e.z)*x,e.y=Math.max(e.y,0),this.gas=Math.min(100,this.gas+35*t)}else e.y-=kt.gravity*t,e.multiplyScalar(1-kt.drag*t),e.addScaledVector(this.move,3*t);let a=this.boost;if(!this.grounded&&this.time-this.wallTime<.25&&this.boost&&!r){this.climbing||this.pulse(2,.35),this.climbing=!0;let x=this.wallN,p=Rr.clone().addScaledVector(x,-x.y).normalize();e.copy(p).multiplyScalar(kt.climb).addScaledVector(x,-.6),a=!1}else if(this.climbing){this.climbing=!1;let x=this.wallN;if(this.boost)e.copy(x).multiplyScalar(-3.8),e.y+=3.2;else{let p=new tn(this.look.x,0,this.look.z).normalize();p.dot(x)<-.2&&p.set(0,0,0),e.copy(x).addScaledVector(p,.8).normalize().multiplyScalar(kt.kick),e.y+=kt.kickUp,this.pulse(2,.7)}}let c=e.clone();a&&this.gas>0&&!this.grounded&&(e.addScaledVector(this.look,kt.boost*t),e.y+=kt.gravity*.35*t,this.gas=Math.max(0,this.gas-kt.gasUse*t));let u=this.gas>0?1:kt.emptyPull;(i[0].on&&this.reel[0]||i[1].on&&this.reel[1])&&(this.gas=Math.max(0,this.gas-kt.gasReel*t));for(let x=0;x<2;x++){let p=i[x];if(!p.on||!this.reel[x])continue;if(p.vault){let w=p.vault.clone().sub(n),y=w.length();if(p.stalled=e.lengthSq()<6?p.stalled+t:0,p.stalled>.45){o[x]=!0;continue}p.len=Math.max(p.len,p.vault.distanceTo(p.anchor));let M=w.normalize().multiplyScalar(Wo(y*2.2,5,18));p.vault.y>n.y&&(M.y+=2.5),e.lerp(M.multiplyScalar(u),Math.min(1,4.5*t)),e.y+=kt.gravity*t,y<1.1&&(o[x]=!0);continue}let m=n.clone().sub(p.anchor),v=m.length();if(x!==this.lead&&i[this.lead].on){p.len=Math.max(p.len,v);continue}if(p.line){p.again-=t,p.again<=0&&(p.again=.07,this.aimCave(p,n));let w=p.pass.clone().sub(n),y=w.length()<6;w.normalize();let M=e.dot(w),E=Math.max(7,kt.caveSpeed*(y?.6:1)*Zd(.6,1,u));e.addScaledVector(w,Wo((E-M)*2,-9,kt.pull*u)*t);let T=e.dot(w);if(e.addScaledVector(e.clone().addScaledVector(w,-T),-Math.min(1,kt.steer*1.6*t)),e.y+=kt.gravity*t,p.len=Math.max(kt.minRope,v),this.tension[x]+=.4,p.stalled=e.lengthSq()<4?p.stalled+t:0,p.stalled>.7){p.stalled=0,p.line=null,o[x]=!0;continue}n.distanceTo(p.line[p.line.length-1])<5?(p.passed=!0,o[x]=!0):m.clone().divideScalar(Math.max(v,.01)).dot(w)>.7&&(o[x]=!0);continue}let S=Math.max(5,p.pass.distanceTo(p.anchor)),_=p.pass.clone().sub(n),b=_.length();if(!p.passed&&(b<2.6||b<9&&_.dot(e)<0)&&(p.passed=!0,p.since=this.time),p.stalled=e.lengthSq()<9?p.stalled+t:0,p.stalled>.5){if(p.stalled=0,++p.tries>2){o[x]=!0;continue}let w=p.tries;this.choose(x,null),p.tries=w}if(p.passed){p.len=S;let w=m.clone().divideScalar(Math.max(v,.01)),y=e.clone().addScaledVector(w,-e.dot(w));y.length()<kt.keep&&e.addScaledVector(y.normalize(),12*t);let M=new tn(e.x,0,e.z).normalize();if(p.over||w.dot(M)>kt.letGoAt&&e.y>0)o[x]=!0;else if(this.time-p.since>1.1){let E=new tn(this.look.x,0,this.look.z).normalize();M.dot(E)>.8&&e.y>-3&&(o[x]=!0)}{let E=n.clone().sub(p.anchor).normalize();p.was?(p.turn.add(p.was.clone().cross(E)),p.was.copy(E)):(p.was=E,p.turn=new tn),p.turn.length()>4.4&&(o[x]=!0)}}else{let w=_.divideScalar(Math.max(b,.01)),y=e.dot(w),M=Math.max(6,p.from),E=1-Math.min(1,b/M),T=Math.max(y*.985,kt.topSpeed*Zd(.6,1,u)*Zd(.5,1,E*E*(3-2*E)));e.addScaledVector(w,Math.min((T-y)*4.5,kt.pull*u)*t);let C=e.dot(w);e.addScaledVector(e.clone().addScaledVector(w,-C),-Math.min(1,kt.steer*t)),e.y+=kt.gravity*kt.lift*t,p.len=Math.min(p.len,Math.max(v,S)),p.len=Math.max(p.len-3*t,Math.max(S,v-kt.stall)),this.tension[x]+=.4}}let f=Math.sqrt(kt.stiff),h=2*kt.damp*f;for(let x=0;x<2;x++){let p=i[x];if(!p.on)continue;let m=n.clone().sub(p.anchor),v=m.length(),S=v-p.len;if(S>0&&v>.001){m.divideScalar(v);let _=kt.stiff*(1+(S/kt.progressive)**2)*S+h*e.dot(m);p.vault||(_=Math.min(_,52)),_>0&&(e.addScaledVector(m,-_*t),this.tension[x]+=_/60)}}if(r){let x=e.clone().sub(c);Zu(x,kt.maxAccel*t),e.copy(c).add(x)}let d=this.grounded?1:0;for(let x of i)if(x.on&&!x.vault){let p=x.anchor.clone().sub(n),m=Math.max(3,p.length());p.divideScalar(m);let v=e.dot(p),S=Math.max(0,e.lengthSq()-v*v)/m;d=Math.max(d,(S+Math.max(0,p.y)*kt.gravity+e.clone().sub(c).length()/t*.35)/9.8)}this.load+=(Math.min(d,6)-this.load)*Math.min(1,t*11),this.dodge(t),Zu(e,kt.max);let g=n.clone().addScaledVector(e,t);for(let x of i){if(!x.on)continue;let p=g.clone().sub(x.anchor),m=p.length(),v=x.len+4;if(m>v){p.divideScalar(m),g.copy(x.anchor).addScaledVector(p,v);let S=e.dot(p);S>0&&e.addScaledVector(p,-S)}}for(let x=0;x<2;x++)o[x]&&(i[x].vault?(this.release(x),e.multiplyScalar(.25)):this.letGo(x));this.grounded&&r&&e.y>.3&&(this.grounded=!1),this.bump(g)}dodge(t){let e=this.V,n=e.length(),i=this.hooks[this.lead];if(this.grounded||this.climbing||n<3||this.hooks[0].vault&&this.hooks[0].on||this.hooks[1].vault&&this.hooks[1].on||i.on&&i.line)return;let r=e.clone().divideScalar(n),o=Wo(n*kt.dodgeSeconds,3.5,24);if(this._dt=(this._dt||0)-t,this._dt<=0){this._dt=.03;let d=this.w.ray(this.C,r,o,this.w.near);if(!d){let g=this.C.clone();g.y-=.7,d=this.w.ray(g,r,o,this.w.near)}this._hit=d}let a=this._hit;if(!a)return;let l=a.normal;if(l.y>.65||e.dot(l)>=0||this.boost&&this.look.dot(l)<-.8)return;let c=i.on&&!i.passed?i.pass.clone().sub(this.C).normalize():this.look,u=r.clone().addScaledVector(c,.6);u.addScaledVector(l,-u.dot(l)),u.lengthSq()<.02&&u.copy(Rr).addScaledVector(l,-l.y);let f=u.normalize().addScaledVector(l,.25).normalize().multiplyScalar(n).sub(e),h=1.3-a.dist/o;f.multiplyScalar(Math.min(1,kt.dodge*t*h)),Zu(f,kt.maxAccel*(a.dist>2.5?1:1.8)*t),e.add(f).normalize().multiplyScalar(n)}bump(t){let e=this.C,n=this.V,i=.36,r=t.clone().sub(e),o=r.length();if(o>1e-4){r.divideScalar(o);let u=this.w.ray(e,r,o+i,this.w.near);u&&t.copy(e).addScaledVector(r,Math.max(0,u.dist-i))}let a=!1,l=new tn,c=new tn;for(let u=0;u<3;u++){let f=!1;for(let h of[-.49,0,.5,this.eyeUp])for(let d of this.w.near){if(l.copy(t),l.y+=h,l.distanceTo(d.centre)>d.radius+i)continue;let g=this.w.closest(d,l,i);if(!g||g.dist>=i||g.dist<1e-5)continue;c.copy(l).sub(g.point).divideScalar(g.dist),t.addScaledVector(c,i-g.dist+.002),f=!0;let x=n.dot(c);c.y>.65?(a=!0,n.y<0&&(n.y<-6&&this.event("land",-n.y),n.y=0)):(this.wallTime=this.time,this.wallN.copy(c),x<0&&(n.addScaledVector(c,-x*(x<-6?1.35:1)),x<-6&&(this.pulse(2,.5),this.event("bump",-x))))}if(!f)break}for(let u of this.posts){l.copy(t).sub(u.p);let f=Math.max(-.7,Math.min(.8,-l.y));l.y+=f;let h=l.length(),d=u.r+i*.8;if(h>=d||h<1e-4)continue;l.y*=.3,l.normalize(),t.addScaledVector(l,d-h);let g=n.dot(l);g<0&&(n.addScaledVector(l,-g*1.15),g<-6&&(this.pulse(2,.6),this.event("bump",-g)))}if(!a&&this.grounded&&n.y<=0){let u=t.clone(),f=this.w.ray(u,new tn(0,-1,0),1.15,this.w.near);f&&f.normal.y>.6&&(t.y=f.point.y+.85,a=!0)}a?n.y<=.1&&(this.grounded||n.multiplyScalar(.6),this.grounded=!0,this.safe.copy(t)):this.grounded=!1,e.copy(t)}};var Jn=D;function Jd(s){return()=>{s|=0,s=s+1831565813|0;let t=Math.imul(s^s>>>15,1|s);return t=t+Math.imul(t^t>>>7,61|t)^t,((t^t>>>14)>>>0)/4294967296}}var $u=class{constructor(t,e,n=7,i=0){this.first=i,this.borders=[],this.w=t,this.k=e,this.r=Jd(n),this.x=0,this.n=0,this.cans=[],this.onAdd=()=>{},this.onRemove=()=>{},this.far=[],this.start()}path(t){let e=Math.min(1,Math.max(0,t-20)/120);return new Jn(t,(Math.sin(t*.0115)*9+Math.sin(t*.031+1)*4)*e,(Math.sin(t*.0092+.6)*24+Math.sin(t*.023)*8)*e)}put(t,e,n,i={}){let r=this.w.add(this.k[t],e,n);return i.scenery&&(r.line=null),Object.assign(r,i,{name:t}),this.onAdd(r),r}start(){this.home=this.put("hangB0",new Jn(0,-1.2,0),1.7,{island:!0}),this.put("cragA0",new Jn(-17,3,-16),1.5),this.put("cragB1",new Jn(-14,4,19),1.4),this.x=26}biome(t){let e=0;for(;e<this.borders.length&&t>this.borders[e];)e++;return this.first+e}pick(t){return t[Math.floor(this.r()*t.length)]}grow(t){for(;this.x<t;){let e=this.r,n=this.path(this.x);if(this.n++,this.n%10===6){let o=(this.n/10|0)%2?"twist0":"arch0",a=o==="arch0"?1.75:1.7,l=(o==="arch0"?18:36)*a,c=this.path(this.x+l+14);o==="twist0"&&this.borders.push(c.x);let u=this.put(o,c,a);for(let g=0;g<3;g++)this.can(c.clone().add(new Jn((g-1)*l*.45,o==="twist0"?(g-1)*4:0,0)));this.x+=l*2+34;let f=u.line[u.line.length-1],h=this.path(this.x+8),d=h.z>f.z?1:-1;this.put(this.pick(["hangA0","hangB0","hangC0"]),f.clone().add(new Jn(10+e()*4,13+e()*3,d*5)),1.35),this.put(this.pick(["hangB1","hangA0","cragB0"]),f.clone().lerp(h,.6).add(new Jn(8,11+e()*4,d*8)),1.3),this.put(this.pick(["hangB0","hangB1"]),f.clone().lerp(h,.5).add(new Jn(4,-13-e()*3,0)),1.5,{island:!0});continue}let i=this.n%2?1:-1,r=1.1+e()*.75;if(this.put(this.pick(["hangA0","hangB0","hangB1","hangC0","cragA0","cragB0"]),n.clone().add(new Jn(e()*6,9+e()*6,i*(7+e()*5))),r),e()<.75&&this.put(this.pick(["hangB0","hangA0","hangB1","cragA1"]),n.clone().add(new Jn(8+e()*8,-9-e()*5,-i*(8+e()*8))),1.2+e()*.9,{island:e()<.6}),e()<.45&&this.put(this.pick(["cragA1","cragB1","cragA0","cragB0"]),n.clone().add(new Jn(12+e()*8,2+e()*10,-i*(17+e()*12))),1.3+e()*.9),this.n%9===6&&this.k.ahue&&this.biome(this.x)%6===4&&this.put("ahue",n.clone().add(new Jn(14,-13,-i*27)),.74),this.n%2===0&&this.can(n.clone().add(new Jn(10,1+e()*3,i*(1+e()*2)))),this.n%6===1){let o=(this.n/6|0)%2?1:-1,a=e()<.3;this.giant(a?"arch0":this.pick(["cragA0","cragB1","cragA1","hangB0"]),n.clone().add(new Jn(190,-40+e()*45,o*(a?190+e()*60:150+e()*110))),a?4.4+e()*1.6:9+e()*6)}for(let o of[1,-1])e()<.8&&this.scenery(n,o,e);this.x+=21+e()*7}}scenery(t,e,n){let i=this.pick(["cragA0","cragB0","hangB0","cragA1","hangA0","cragB1"]),r=t.clone().add(new Jn(n()*40,-35+n()*75,e*(55+n()*130)));return this.put(i,r,2+n()*3.5,{scenery:!0})}giant(t,e,n){return this.put(t,e,n,{scenery:!0,giant:!0})}can(t){let e={pos:t,got:!1,phase:this.r()*6};this.cans.push(e),this.onCan&&this.onCan(e)}trim(t){for(let e of this.w.rocks.filter(n=>n!==this.home&&!n.kind.prop&&n.centre.x+n.radius<t-(n.giant?120:45)))this.w.remove(e),this.onRemove(e);for(let e of this.cans.filter(n=>n.pos.x<t-20))this.cans.splice(this.cans.indexOf(e),1),this.onCanGone&&this.onCanGone(e)}};var ju=new D(-.5,.67,-.55).normalize(),Qu=`
uniform vec3 uMist; uniform vec3 uMistSun; uniform vec3 uLow; uniform vec3 uSun; uniform float uDense;
vec3 mist(vec3 c, vec3 world, vec3 eye){
  vec3 v = world - eye; float d = length(v); vec3 dir = v / max(d, .001);
  float f = 1. - exp(-pow(d * uDense, 1.5));
  float low = smoothstep(-30., -84., world.y) * smoothstep(8., 60., d); f *= .90;
  vec3 air = mix(uMist, uMistSun, pow(max(dot(dir, uSun), 0.), 6.));
  c = mix(c, air, f); return mix(c, uLow, low);
}`,L0={value:new D(.8,.84,.89)},bn={uLow:L0,uMist:{value:new D(.6,.69,.81)},uMistSun:{value:new D(.86,.85,.84)},uSun:{value:ju},uDense:{value:.004}},Ut=(s,t,e)=>new D(s,t,e),te=(s,t,e,n)=>new ce(s,t,e,n),Cn=[{name:"The Open Sky",lit:Ut(1,1,1),shade:Ut(.92,.96,1.06),mist:Ut(.6,.69,.81),sun:Ut(.86,.85,.84),low:Ut(.8,.84,.89),sky:Ut(.96,.98,1),pull:0,leaf:Ut(1,1,1),stars:0,glow:0,light:2.4,amb:1.1,env:.55,dense:.004,blaze:0,sea:Ut(1,0,0),snow:0,heat:0,rock:[te(1,1,1,1),te(.4,.4,.4,0),te(0,0,0,0),te(.25,.62,.6,0),te(.62,.7,.69,1),te(0,0,0,0)],mote:null,gas:0},{name:"The Burning Sands",lit:Ut(1.14,1.02,.86),shade:Ut(1.02,.86,.74),mist:Ut(.84,.7,.52),sun:Ut(1,.9,.72),low:Ut(.86,.69,.47),sky:Ut(.98,.82,.58),pull:.7,leaf:Ut(1.05,.92,.66),stars:0,glow:0,light:3,amb:1.2,env:.62,dense:.0054,blaze:1,sea:Ut(0,0,1),snow:0,heat:1,rock:[te(1.3,.93,.62,.3),te(.9,.68,.42,1),te(0,1,0,1),te(1,.44,.12,0),te(.98,.66,.38,0),te(.34,.21,.09,0)],mote:{vel:Ut(8,.5,2.2),col:te(.96,.8,.55,.55),size:.055,long:3.2},gas:1},{name:"The Ember Reach",lit:Ut(1.16,1.02,.9),shade:Ut(.7,.74,.86),mist:Ut(.155,.135,.155),sun:Ut(.52,.3,.2),low:Ut(.34,.12,.06),sky:Ut(.3,.215,.225),pull:.9,leaf:Ut(.96,.9,.84),stars:0,glow:0,light:1.9,amb:1,env:.5,dense:.0042,blaze:0,sea:Ut(0,1,0),snow:0,heat:1,rock:[te(.8,.88,1.04,.05),te(.3,.3,.335,.8),te(.42,1,0,0),te(1,.24,.05,1),te(.46,.44,.5,0),te(.3,.062,.01,0)],mote:{vel:Ut(.7,2,.4),col:te(1,.36,.07,0),size:.042,long:1},gas:1},{name:"The Frost",lit:Ut(1.02,1.04,1.08),shade:Ut(.72,.84,1.04),mist:Ut(.66,.76,.86),sun:Ut(.9,.92,.95),low:Ut(.78,.86,.94),sky:Ut(.8,.9,1),pull:.5,leaf:Ut(.66,.84,.9),stars:0,glow:.2,light:2.1,amb:1.25,env:.55,dense:.0058,blaze:0,sea:Ut(1,0,0),snow:1,heat:0,rock:[te(.78,.88,1.02,.22),te(.76,.82,.9,1),te(0,0,1,0),te(.3,.66,1,0),te(.52,.74,.92,0),te(.05,.09,.13,0)],mote:{vel:Ut(1.6,-1.7,.7),col:te(1,1,1,.9),size:.05,long:1},gas:0},{name:"The Falls",lit:Ut(.88,.97,.9),shade:Ut(.62,.8,.79),mist:Ut(.45,.59,.6),sun:Ut(.7,.79,.75),low:Ut(.6,.71,.71),sky:Ut(.78,.89,.88),pull:.46,leaf:Ut(.8,.84,.74),stars:0,glow:.3,light:1.7,amb:1,env:.42,dense:.0048,blaze:0,sea:Ut(1,0,0),snow:0,heat:0,rock:[te(.74,.84,.76,.7),te(.17,.215,.09,.62),te(0,0,0,0),te(.25,.72,.62,0),te(.56,.72,.64,1),te(0,0,0,0)],mote:{vel:Ut(.6,-.35,.3),col:te(.85,.95,.95,.35),size:.035,long:1},gas:0},{name:"The Glowing Night",lit:Ut(.44,.55,.8),shade:Ut(.22,.3,.5),mist:Ut(.075,.115,.2),sun:Ut(.2,.28,.42),low:Ut(.1,.15,.26),sky:Ut(.115,.17,.3),pull:.93,leaf:Ut(.34,.62,.66),stars:1,glow:1,light:.9,amb:.55,env:.22,dense:.004,blaze:0,sea:Ut(1,0,0),snow:0,heat:0,rock:[te(1,1,1,.8),te(.14,.34,.36,0),te(0,0,0,0),te(.25,.85,.9,0),te(.4,.6,.74,.3),te(.02,.05,.07,0)],mote:{vel:Ut(.25,.18,.2),col:te(.35,.95,.85,0),size:.05,long:1},gas:0}],en={uLit:{value:Ut(1,1,1)},uShade:{value:Ut(1,1,1)},uLow:L0,uSky:{value:Ut(1,1,1)},uPull:{value:0},uLeaf:{value:Ut(1,1,1)},uStars:{value:0},uGlow:{value:0},uBlaze:{value:0},uSea:{value:Ut(1,0,0)},uSnow:{value:0},uHeat:{value:0}},nn={value:0},P0=()=>Array.from({length:6},()=>te(0,0,0,0)),$s={uA:{value:P0()},uB:{value:P0()},uBorder:{value:1e6},uTime:nn};function N0(s,t,e){for(let n=0;n<6;n++)$s.uA.value[n].copy(s.rock[n]),$s.uB.value[n].copy(t.rock[n]);$s.uBorder.value=e}var I0={};function D0(s,t,e){let n=(i,r)=>{i.value.lerpVectors?i.value.lerpVectors(s[r],t[r],e):i.value=s[r]+(t[r]-s[r])*e};for(let[i,r]of[["uLit","lit"],["uShade","shade"],["uLow","low"],["uSky","sky"],["uPull","pull"],["uLeaf","leaf"],["uStars","stars"],["uGlow","glow"],["uBlaze","blaze"],["uSea","sea"],["uSnow","snow"],["uHeat","heat"]])n(en[i],r);n(bn.uMist,"mist"),n(bn.uMistSun,"sun"),n(bn.uDense,"dense");for(let i of["light","amb","env"])I0[i]=s[i]+(t[i]-s[i])*e;return I0}var th="vec3 hot(float h){ return vec3(1.15, .20, .02) * smoothstep(.0, .55, h) + vec3(.35, .42, .05) * smoothstep(.45, .95, h) + vec3(.1, .35, .30) * smoothstep(.85, 1.25, h); }",eh="uniform float uHeat, uTime; vec3 shiver(vec3 w, vec3 eye){ float d = distance(w, eye); float k = uHeat * smoothstep(22., 130., d) * .30; w.x += sin(w.y * 1.15 + uTime * 4.3 + w.z * .2) * k; w.z += sin(w.y * 1.6 - uTime * 5.1 + w.x * .2) * k; return w; }",$d=new hi(new Uint8Array([128,128,128,255]),1,1);$d.needsUpdate=!0;var jd={value:$d},Xo={value:new hi(new Uint8Array([128,128,137,140]),1,1)},fl={value:30},dl={value:$d};Xo.value.needsUpdate=!0;function U0(){return new ue({side:pe,vertexColors:!0,uniforms:{...bn,...en,...$s,detail:jd},vertexShader:`${eh} varying vec3 vC, vW, vN; varying vec2 vG; void main(){ vC = color.rgb; vG = uv; vN = normalize(mat3(instanceMatrix) * normal); float seen = instanceMatrix[0][3]; vec3 o = instanceMatrix[3].xyz, w = o + mat3(instanceMatrix) * position * (1. - smoothstep(seen * .88, seen, distance(o, cameraPosition))); if (uHeat > 0.) w = shiver(w, cameraPosition); vW = w; gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }`,fragmentShader:`uniform sampler2D detail; uniform vec3 uLit, uShade; uniform float uGlow, uTime, uBorder; uniform vec4 uA[6], uB[6]; varying vec3 vC, vW, vN; varying vec2 vG; ${Qu}
    void main(){ vec3 n = normalize(vN); if (!gl_FrontFacing) n = -n; float side = step(uBorder, vW.x); vec4 K = mix(uA[1], uB[1], side), U = mix(uA[5], uB[5], side); vec3 v = normalize(cameraPosition - vW); float far = distance(vW, cameraPosition), stone = (1. - vG.y) * (1. - smoothstep(.02, .1, vG.x)); vec3 k = n, c = vC; float gr = .5;
      if (far < 60.) { vec3 w = abs(n); vec2 q = w.y > .7 ? vW.xz : w.x > w.z ? vW.zy : vW.xy; vec4 a = texture2D(detail, q * .31); float near = smoothstep(60., 15., far) * stone; vec3 T = w.x > w.z ? vec3(0., 0., 1.) : vec3(1., 0., 0.); k = normalize(n + (T * (a.r - .5) + (w.y > .7 ? vec3(0., 0., 1.) : vec3(0., 1., 0.)) * (a.g - .5)) * 1.1 * near); c *= mix(1., (.55 + .9 * a.b) * (a.a * .7 + .42), near); gr = a.b; }
      float s = max(dot(k, uSun), 0.); c *= uLit * s * 1.15 + uShade * (.42 + .22 * k.y);
      float cov = smoothstep(.55, .80, n.y + (gr - .5) * .6) * K.w * stone; c = mix(c, K.rgb * (uLit * s * .95 + uShade * .42), cov * .92); c += vC * U.rgb * (.5 - .5 * n.y) * 1.6;
      float rim = pow(1. - max(dot(v, n), 0.), 2.5), gl = pow(max(dot(reflect(-v, n), uSun), 0.), 36.); c += vG.y * (vec3(.5, .72, .92) * rim * .5 + uLit * gl * .9);
      c += vC * vG.x * mix(.35, 1.9, uGlow) * (.85 + .15 * sin(uTime * 1.3 + vW.x)); gl_FragColor = vec4(mist(c, vW, cameraPosition), 1.); }`})}function F0(){return new ue({transparent:!0,depthWrite:!1,blending:ks,uniforms:{uTime:nn,uSize:{value:2.6},uSeed:{value:0},uFade:{value:1},uCool:{value:0}},vertexShader:"uniform float uSize; varying vec2 vP; void main(){ vP = position.xy * 2.; vec4 c = viewMatrix * modelMatrix * vec4(0., 0., 0., 1.); c.xy += position.xy * uSize * 1.6; gl_Position = projectionMatrix * c; }",fragmentShader:`uniform float uTime, uSeed, uFade, uCool; varying vec2 vP; float h(vec2 p){ return fract(sin(dot(p, vec2(41.3, 289.1)) + uSeed) * 43758.5); }
    void main(){ float r = length(vP); if (r > 1.) discard; float a = 0.; vec3 c = vec3(0.);
      for (int l = 0; l < 2; l++) { float z = 3.5 + float(l) * 2.5; float t = uTime * (.25 + .12 * float(l)) + uSeed; vec2 q = mat2(cos(t), -sin(t), sin(t), cos(t)) * vP * z; vec2 i = floor(q), f = fract(q) - .5; vec2 o = vec2(h(i), h(i + 7.)) - .5; float d = length(f - o * .6); float s = smoothstep(.17, .02, d) * step(.35, h(i + 3.)); s *= .6 + .4 * sin(uTime * 3. + h(i) * 20.); a += s; }
      float core = pow(1. - r, 2.2) * .62; a = min(1., a * smoothstep(1., .55, r)); c = mix(vec3(1., .62, .16), vec3(1., .93, .62), min(1., a + core)); c = mix(c, mix(vec3(.35, .72, 1.), vec3(.92, .98, 1.), min(1., a + core)), uCool); gl_FragColor = vec4(c, min(1., a * .95 + core * (1. + .35 * uCool)) * uFade); }`})}function B0(s){return new ue({side:_n,depthWrite:!1,depthTest:!0,uniforms:{...bn,...en,map:{value:s},ground:dl,uTime:nn},vertexShader:"varying vec3 vD; void main(){ vD = position; vec4 p = projectionMatrix * mat4(mat3(viewMatrix)) * vec4(position, 1.); gl_Position = p.xyww; }",fragmentShader:`varying vec3 vD; uniform sampler2D map; uniform vec3 uSky; uniform float uPull, uStars, uTime, uBlaze; uniform vec3 uSea; uniform sampler2D ground; ${Qu} ${th}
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
      c = mix(air, c, smoothstep(.0, d.y > 0. ? .07 : .03, abs(d.y))); gl_FragColor = vec4(c, 1.); }`})}function O0(){let e=[],n=[];for(let a=0;a<=20;a++)for(let l=0;l<6;l++)e.push(a/20,l/6*Math.PI*2,0);for(let a=0;a<20;a++)for(let l=0;l<6;l++){let c=a*6+l,u=a*6+(l+1)%6;n.push(c,c+6,u,u,c+6,u+6)}let i=new Pe;i.setAttribute("position",new jt(e,3)),i.setIndex(n);let r=new ue({side:pe,uniforms:{...bn,uSea:en.uSea,a:{value:new D},b:{value:new D},sag:{value:0},hum:{value:0},uTime:nn,thick:{value:.0065}},vertexShader:`uniform vec3 a, b; uniform float sag, hum, thick, uTime; varying vec3 vW; varying vec3 vN; varying float vT; varying float vA;
    vec3 at(float t){ vec3 p = mix(a, b, t); float k = 4. * t * (1. - t); p.y -= sag * k; vec3 d = normalize(b - a); vec3 s = normalize(cross(d, vec3(.13, 1., .07))); p += s * sin(uTime * 70. + t * 22.) * hum * k; return p; }
    void main(){ float t = position.x; vec3 p = at(t); vec3 d = normalize(at(t + .01) - at(t - .01)); vec3 s = normalize(cross(d, vec3(.13, 1., .07))); vec3 u = cross(s, d); vec3 n = s * cos(position.y) + u * sin(position.y);
      float far = distance(p, cameraPosition); p += n * max(thick, far * .0009); vW = p; vN = n; vT = t * distance(a, b); vA = position.y; gl_Position = projectionMatrix * viewMatrix * vec4(p, 1.); }`,fragmentShader:`varying vec3 vW; varying vec3 vN; varying float vT; varying float vA; uniform vec3 uSea; ${Qu}
    void main(){ float fine = smoothstep(.30, .02, fwidth(vT * 34.)); float s1 = sin(vT * 210. + vA * 3.), s2 = sin(vT * 210. - vA * 3.); float weave = mix(.82, .58 + .42 * max(smoothstep(-.3, .6, s1), smoothstep(-.3, .6, s2) * .8), fine);
      float l = (.50 + .62 * max(dot(normalize(vN), uSun), 0.) + .15 * normalize(vN).y) * weave; vec3 c = mix(vec3(.80, .27, .03), vec3(1., .62, .14), clamp(l, 0., 1.)) * (l * 1.25 + .08); c = mix(c, vec3(.74, .90, 1.) * (l * .95 + .22), uSea.y); gl_FragColor = vec4(mist(c, vW, cameraPosition), 1.); }`}),o=new de(i,r);return o.frustumCulled=!1,o.visible=!1,o}function z0(){let s=new Pe;s.setAttribute("position",new jt([-1,-1,0,3,-1,0,-1,3,0],3));let t=new ue({transparent:!0,depthTest:!1,depthWrite:!1,uniforms:{amount:{value:0},fade:{value:0},red:{value:0},tint:bn.uMist},vertexShader:"varying vec2 vS; void main(){ vec4 c = vec4(position.xy, 0., 1.); vS = vec2((position.x + projectionMatrix[2][0]) / projectionMatrix[0][0], (position.y + projectionMatrix[2][1]) / projectionMatrix[1][1]); gl_Position = c; }",fragmentShader:`uniform float amount, fade, red; uniform vec3 tint; varying vec2 vS;
    void main(){ float r = atan(length(vS)); float a = smoothstep(mix(1.1, .48, amount), mix(1.3, .86, amount), r) * min(1., amount * 3.) * .92; vec3 c = mix(vec3(.02, .025, .04), tint, fade); float b = red * smoothstep(.16, .80, r) * .85; c = mix(c, vec3(.62, .02, .02), b * (1. - fade)); gl_FragColor = vec4(c, max(max(a, fade), b)); }`}),e=new de(s,t);return e.frustumCulled=!1,e.renderOrder=999,e.visible=!1,e}function Qd(s,t,e,n){let i=document.createElement("canvas");i.width=s,i.height=t;let r=new wa(i);r.colorSpace=Kn,r.generateMipmaps=!0,r.minFilter=ni,r.anisotropy=4;let o=new de(new un(e,e*t/s),new ue({transparent:!0,uniforms:{map:{value:r}},vertexShader:"varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }",fragmentShader:"uniform sampler2D map; varying vec2 vUv; void main(){ gl_FragColor = texture2D(map, vUv); if (gl_FragColor.a < .02) discard; }"}));return o.redraw=(...a)=>{let l=i.getContext("2d");l.clearRect(0,0,s,t),n(l,s,t,...a),r.needsUpdate=!0},o}function tp(s,t){return new ue({transparent:!0,depthWrite:!1,side:t?pe:Yn,uniforms:{map:{value:s},uSun:{value:ju}},vertexShader:"varying vec2 vUv; varying vec3 vN; void main(){ vUv = uv; vN = normalize(mat3(modelMatrix) * normal); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }",fragmentShader:`uniform sampler2D map; uniform vec3 uSun; varying vec2 vUv; varying vec3 vN; void main(){ vec4 t = texture2D(map, vUv); ${t?"float l = .85; float a = t.a * .55;":"float l = smoothstep(-.12, .75, dot(normalize(vN), uSun)); float a = smoothstep(-.02, .5, l) * .80;"} vec3 k = mix(vec3(dot(t.rgb, vec3(.33))), t.rgb, .45); gl_FragColor = vec4(mix(vec3(.40, .53, .74), k * .92, .46) * (.45 + .62 * l), a * .86); }`})}function k0(){return new ue({transparent:!0,depthWrite:!1,polygonOffset:!0,polygonOffsetFactor:-2,polygonOffsetUnits:-4,vertexShader:"varying vec2 vUv; void main(){ vUv = uv * 2. - 1.; gl_Position = projectionMatrix * viewMatrix * modelMatrix * instanceMatrix * vec4(position, 1.); }",fragmentShader:"varying vec2 vUv; void main(){ float r = length(vUv); gl_FragColor = vec4(.03, .05, .04, .62 * smoothstep(1., .1, r)); }"})}function V0(){return new ue({side:pe,uniforms:{...bn,uTime:nn},vertexShader:"uniform float uTime; varying vec3 vW; varying float vL; void main(){ vec3 p = position; float ph = instanceMatrix[3].x * 2.3 + instanceMatrix[3].y * 1.7; float beat = sin(uTime * 9. + ph) * smoothstep(-.4, .5, sin(uTime * .9 + ph)); p.y += abs(p.z) * beat * .75; vec4 w = modelMatrix * instanceMatrix * vec4(p, 1.); vW = w.xyz; vL = .72 + .28 * beat * sign(p.z); gl_Position = projectionMatrix * viewMatrix * w; }",fragmentShader:`varying vec3 vW; varying float vL; ${Qu} void main(){ gl_FragColor = vec4(mist(vec3(.93, .92, .90) * vL, vW, cameraPosition), 1.); }`})}function H0(){return new ue({transparent:!0,depthWrite:!1,side:pe,uniforms:{k:{value:0}},vertexShader:"varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * viewMatrix * instanceMatrix * vec4(position, 1.); }",fragmentShader:"uniform float k; varying vec2 vUv; void main(){ float a = smoothstep(0., .35, vUv.x) * smoothstep(1., .5, vUv.x) * (1. - abs(vUv.y * 2. - 1.)); gl_FragColor = vec4(1., 1., 1., a * k * .5); }"})}function G0(){return new ue({transparent:!0,depthWrite:!1,blending:Vs,uniforms:{uTime:nn,uGlow:en.uGlow},vertexShader:"uniform float uTime; varying vec2 vP; varying float vS; void main(){ vP = position.xy * 2.; vec4 c = modelMatrix * instanceMatrix * vec4(0., 0., 0., 1.); vS = fract(c.x * 1.37 + c.z * 2.11); c.y += .25 + .35 * sin(uTime * .7 + vS * 20.) + vS * .8; c.x += .4 * sin(uTime * .5 + vS * 31.); c = viewMatrix * c; c.xy += position.xy * (.34 + .55 * vS); gl_Position = projectionMatrix * c; }",fragmentShader:"uniform float uGlow, uTime; varying vec2 vP; varying float vS; void main(){ float r = length(vP); if (r > 1.) discard; float a = pow(1. - r, 3.) + smoothstep(.16, .05, r); vec3 c = mix(vec3(.25, .95, .85), vec3(.55, .60, 1.), step(.6, vS)); gl_FragColor = vec4(c * a * uGlow * 1.5 * (.65 + .35 * sin(uTime * 1.6 + vS * 40.)), 1.); }"})}function W0(){return new ue({transparent:!0,depthWrite:!1,blending:Rc,blendEquation:_s,blendSrc:Cc,blendDst:Oa,uniforms:{uTime:nn,vel:{value:new D},col:{value:new ce},size:{value:.05},streak:{value:1},amount:{value:0}},vertexShader:"attribute vec4 seed; uniform float uTime, size, streak; uniform vec3 vel; varying vec2 vP; varying float vA; void main(){ vP = position.xy * 2.; vec3 b = vec3(34., 22., 34.); vec3 wob = vec3(sin(uTime * 1.3 + seed.w * 40.), sin(uTime * 1.1 + seed.w * 70.), cos(uTime * .9 + seed.w * 50.)) * .5; vec3 p = mod(seed.xyz * b + vel * (.6 + .8 * seed.w) * uTime + wob - cameraPosition, b) - b * .5 + cameraPosition; vec4 c = viewMatrix * vec4(p, 1.); float d = -c.z; vA = smoothstep(17., 9., length(p - cameraPosition)) * smoothstep(.4, 1.6, d); float s = size * (.5 + seed.w); c.xy += position.xy * vec2(s * streak, s); gl_Position = projectionMatrix * c; }",fragmentShader:"uniform vec4 col; uniform float amount; varying vec2 vP; varying float vA; void main(){ float r = dot(vP, vP); if (r > 1.) discard; float a = (1. - r) * (1. - r) * vA * amount; gl_FragColor = vec4(col.rgb * a * mix(1.6, col.a, step(.01, col.a)), a * col.a); }"})}function X0(){return new ue({transparent:!0,depthWrite:!1,side:pe,blending:Vs,uniforms:{uTime:nn,uBlaze:en.uBlaze},vertexShader:"varying vec2 vUv; varying vec3 vW; void main(){ vUv = uv; vec4 w = modelMatrix * instanceMatrix * vec4(position, 1.); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }",fragmentShader:"uniform float uTime, uBlaze; varying vec2 vUv; varying vec3 vW; void main(){ float x = abs(vUv.x * 2. - 1.); float a = pow(1. - x, 1.6) * smoothstep(0., .25, vUv.y) * smoothstep(1., .9, vUv.y) * (.8 + .2 * sin(uTime * .6 + vW.x)) * (.75 + .25 * sin(vUv.x * 30. + uTime * .2)); gl_FragColor = vec4(vec3(1., .74, .40) * a * .34 * uBlaze, 1.); }"})}var En=(s,t,e,n)=>new ce(s,t,e,n),ws=`uniform vec3 uMist, uMistSun, uLow, uSun; uniform float uDense;
vec4 air(vec3 w, vec3 eye){ vec3 v = w - eye; float d = length(v); float f = (1. - exp(-pow(d * uDense, 1.5))) * .9; float low = smoothstep(-30., -84., w.y) * smoothstep(8., 60., d); vec3 a = mix(uMist, uMistSun, pow(max(dot(v / max(d, .001), uSun), 0.), 6.)); return vec4(a * f * (1. - low) + uLow * low, (1. - f) * (1. - low)); }`;function q0(s,t,e,{far:n=!1,cave:i=!1}={}){let r={};return n&&(r.FAR=1),i&&(r.CAVE=1),r.NEAR=i?"1.":".62",new ue({defines:r,uniforms:{...bn,...en,uTime:nn,map:s,nmap:t,chips:Xo,uClose:fl,ground:dl,...i?{uA:$s.uA,uB:$s.uB,uBorder:$s.uBorder}:{uR:{value:Cn[e].rock}}},vertexShader:`${eh} ${ws} varying vec2 vUv; varying vec3 vW, vN; varying vec4 vF; varying float vBig;
    void main(){ vUv = uv; vN = normal; vBig = clamp(length(instanceMatrix[0].xyz), 1., 4.); vec4 w = modelMatrix * instanceMatrix * vec4(position, 1.); if (uHeat > 0.) w.xyz = shiver(w.xyz, cameraPosition); vW = w.xyz; vF = air(vW, cameraPosition); gl_Position = projectionMatrix * viewMatrix * w; }`,fragmentShader:`uniform sampler2D map, nmap, chips, ground; uniform float uGlow, uTime, uClose; uniform vec3 uLit, uShade, uSun, uMist; varying vec2 vUv; varying vec3 vW, vN; varying vec4 vF; varying float vBig; ${th}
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
      gl_FragColor = vec4(c * vF.a + vF.rgb, 1.); }`})}function Cr(s,{leaf:t=!1,sway:e=1,card:n=!1}={}){let i={};return t&&(i.LEAF=1),n&&(i.CARD=1),new ue({defines:i,side:pe,vertexColors:!0,uniforms:{...bn,...en,uTime:nn,map:s,uSway:{value:e},uDark:{value:Cn.map(r=>r.rock[5])}},vertexShader:`${eh} ${ws} uniform float uSway, uGlow; uniform vec3 uLit, uShade; uniform vec4 uDark[6]; varying vec2 vUv; varying vec3 vL, vG; varying vec4 vF;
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
      c = mix(c, .66 + .30 * (1. - exp(-(c - .66) * 3.)), step(.66, c)); gl_FragColor = vec4(c * vF.a + vF.rgb, 1.); }`})}var cb=[[En(.13,.19,.06,1),En(.52,.6,.22,1),En(.78,.5,.56,1)],[En(.34,.25,.13,1),En(.86,.7,.4,1),En(.98,.88,.66,1)],[En(.1,.09,.09,1),En(.3,.24,.22,1),En(.6,.2,.1,1)],[En(.5,.55,.6,1),En(.8,.88,.95,1),En(1,1,1,1)],[En(.06,.13,.05,1),En(.3,.5,.17,1),En(.62,.72,.36,1)],[En(.03,.07,.09,1),En(.13,.34,.36,1),En(.3,.75,.8,1)]];function ep(s,t,e,n,i){let r=[],o=[],a=[],l=i,c=()=>(l=l*16807%2147483647)/2147483647;for(let f=0;f<s;f++){let h=c()*6.283,d=Math.sqrt(c())*.62,g=Math.cos(h)*d,x=Math.sin(h)*d,p=c()*6.283,m=e*(.55+c()*.6)*(1-d*.35),v=t*(.7+c()*.6),S=.25+c()*.5,_=Math.cos(p),b=Math.sin(p),w=r.length/3,y=c()<n?1:0;for(let[M,E]of[[0,1],[.5,y?.35:.8]]){let T=S*M*M*m;r.push(g+_*T-b*v*E,m*M,x+b*T+_*v*E,g+_*T+b*v*E,m*M,x+b*T-_*v*E),o.push(M,y,M,y)}if(r.push(g+_*S*m,m*.96,x+b*S*m),o.push(1,y),a.push(w,w+1,w+2,w+1,w+3,w+2,w+2,w+3,w+4),y){let M=r.length/3,E=g+_*S*m*.8,T=x+b*S*m*.8;r.push(E-b*v*.95,m*.92,T+_*v*.95,E+b*v*.95,m*.92,T-_*v*.95,E+_*.1,m*1.28,T+b*.1,E,m*.66,T),o.push(1,2,1,2,1,2,1,2),a.push(M,M+1,M+2,M,M+3,M+1)}}let u=new Pe;return u.setAttribute("position",new jt(r,3)),u.setAttribute("blade",new jt(o,2)),u.setIndex(a),u}function Y0(){return new ue({side:pe,uniforms:{...bn,...en,uTime:nn,uC:{value:cb.flat()},uYou:{value:new D}},vertexShader:`${ws} uniform float uTime, uGlow; uniform vec3 uLit, uShade, uYou; uniform vec4 uC[18]; attribute vec2 blade; varying vec3 vC; varying vec4 vF;
    void main(){ float seen = instanceMatrix[0][3]; int b = int(instanceMatrix[1][3] + .5) * 3; vec3 o = instanceMatrix[3].xyz; float d0 = distance(o, cameraPosition); vec3 p = mat3(instanceMatrix) * position * (1. - smoothstep(seen * .8, seen, d0)), w = o + p; float t = blade.x, k = t * t;
      float gust = sin(uTime * 1.5 + w.x * .22 + w.z * .13) * .5 + sin(uTime * 2.7 + w.x * .6) * .25 + .35; w.x += gust * .16 * k; w.z += cos(uTime * 1.9 + w.z * .5) * .06 * k;
      vec3 away = w - uYou; float near = smoothstep(1.6, .2, length(away)); w.xz += normalize(away.xz + .001) * near * .5 * k; w.y -= near * .25 * k;          // it bends out of your way
      float v = fract(sin(dot(o.xz, vec2(12.9, 78.2))) * 437.5); vec3 c = mix(uC[b].rgb, uC[b + 1].rgb, t * (.75 + .5 * v)); c = mix(c, uC[b + 2].rgb, step(1.5, blade.y) * (.6 + .4 * v)); c *= mix(vec3(1.08, 1., .86), vec3(.90, 1.02, 1.05), v);
      vC = c * (uLit * (.50 + .35 * t) + uShade * (.30 + .12 * t)) * (.82 + .36 * gust * t) + c * uGlow * step(1.5, blade.y) * .9; vF = air(w, cameraPosition); gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }`,fragmentShader:"varying vec3 vC; varying vec4 vF; void main(){ gl_FragColor = vec4(vC * vF.a + vF.rgb, 1.); }"})}function K0(s){let t=[],e=[],n=[];for(let a=0;a<s;a++)for(let l=0;l<=20;l++)for(let c=0;c<=6;c++)if(t.push(c/6-.5,-Math.pow(l/20,1.5),a),e.push(c/6,Math.pow(l/20,1.5)),c<6&&l<20){let u=a*7*21+l*7+c;n.push(u,u+6+1,u+1,u+1,u+6+1,u+6+2)}let o=new Pe;return o.setAttribute("position",new jt(t,3)),o.setAttribute("uv",new jt(e,2)),o.setIndex(n),o}function Z0(s,t){return new ue({defines:{KIND:t},transparent:!0,depthWrite:t===1,side:pe,uniforms:{...bn,...en,uTime:nn,map:s},vertexShader:`${ws} uniform float uTime; varying vec2 vUv; varying vec4 vF; varying vec3 vS; varying float vLay, vEdge, vNear; void main(){ vec3 sx = instanceMatrix[0].xyz, sy = instanceMatrix[1].xyz, sz = instanceMatrix[2].xyz, o = instanceMatrix[3].xyz; float W = length(sx), L = length(sy), l = position.z, d = uv.y * L, seed = fract(sin(dot(o.xz, vec2(12.9, 78.2))) * 437.5);
      #if KIND == 1
        float out_ = .35 * sqrt(d) * smoothstep(0., 3., d) + .55 * cos((uv.x - .5) * 3.14159) * (1. - .35 * uv.y), fan = 1. - .30 * smoothstep(0., .5, uv.y) + .09 * sin(d * .35 + uTime * .4 + seed * 9.) + .05 * sin(d * .9); float T = d * .11;
      #else
        float out_ = (.62 - .14 * l) * sqrt(d) + l * .18, fan = (1. + .022 * d) * (1. - .22 * l); float T = sqrt(d * .22);
      #endif
      vec3 w = o + sx * position.x * fan + sy / L * (-d) + sz / max(length(sz), .001) * out_; w += sx / W * sin(d * .25 + seed * 20. + l * 2.) * .03 * d * .3; vUv = vec2(uv.x * W * .24 + seed * 7. + l * .37, T); vS = vec3(uv.x, uv.y, d); vLay = l; vF = air(w, cameraPosition); vNear = smoothstep(2., 9., distance(w, cameraPosition)); gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }`,fragmentShader:`uniform sampler2D map; uniform vec3 uLit, uShade; uniform float uTime; varying vec2 vUv; varying vec4 vF; varying vec3 vS; varying float vLay, vNear; ${th}
    void main(){ if (vNear < .02) discard; float ex = min(vS.x, 1. - vS.x) * 2.;
      #if KIND == 0
        float t = vUv.y - uTime * .46, sw = sin(t * 4. + vS.x * 3.) * .015; vec4 a = texture2D(map, vec2(vUv.x * 1.1 + sw, t * 2.2)), f = texture2D(map, vec2(vUv.x * .9 + .13 + sw, t * .55 + .5)), b = texture2D(map, vec2(vUv.x * 2.1 + .31, t * .95 + .2));
        float body = f.g * .46 + b.g * .26 + a.r * .28, tear = f.b * .6 + b.b * .4, e = smoothstep(.0, .46, ex + (tear - .5) * .6), thin = mix(.22, .60, vS.y), al = e * smoothstep(thin - .22, thin + .20, body * .75 + tear * .30) * (1. - smoothstep(.70, 1., vS.y)) * mix(.45, .94, smoothstep(0., 3., vS.z));
        vec3 w = mix(vec3(.66, .78, .82), vec3(1.), smoothstep(.34, .60, body)), L = uLit * .80 + uShade * .26; L = mix(vec3(dot(L, vec3(.33))), L, .55); gl_FragColor = vec4(w * L * vF.a + vF.rgb, al * (1. - .25 * vLay) * vNear);
      #elif KIND == 1
        float t = vUv.y - uTime * .085; vec4 a = texture2D(map, vec2(vUv.x * .7 + sin(t * 5.) * .02, t * .34)), b = texture2D(map, vec2(vUv.x * 1.6 + .4, t * .62 + .3)); float crust = smoothstep(.47, .30, a.g * .6 + b.g * .4) * .9 + .5 * smoothstep(.30, .0, ex), h = (.66 + .50 * smoothstep(.1, 1., ex)) * (1. - .72 * min(crust, 1.)) + (b.r - .5) * .35;
        vec3 c = mix(vec3(.13, .07, .06), hot(clamp(h, 0., 1.25)), smoothstep(.08, .40, h)); gl_FragColor = vec4(c * max(vF.a, .55) + vF.rgb * .6, 1.);
      #else
        float t = vUv.y - uTime * .5; vec4 a = texture2D(map, vec2(vUv.x * 1.6, t)), b = texture2D(map, vec2(vUv.x * 3.7 + .31, t * 1.7 + .2)); float body = a.r * .5 + b.r * .5, e = smoothstep(.0, .5, ex + (a.b - .5) * .5); gl_FragColor = vec4(mix(vec3(.70, .48, .27), vec3(1., .86, .60), body) * uLit * vF.a + vF.rgb, e * smoothstep(.30, .72, body + a.b * .25) * (1. - smoothstep(.6, 1., vS.y)) * .78 * vNear);
      #endif
    }`})}function J0(){return new ue({transparent:!0,depthWrite:!1,uniforms:{...bn,...en,uTime:nn},vertexShader:`${ws} uniform float uTime; varying vec2 vP; varying vec4 vF; varying float vK, vA; void main(){ vec3 o = instanceMatrix[3].xyz; float s = length(instanceMatrix[0].xyz), t = fract(uTime * .16 + fract(o.x * .37 + o.z * .71)); vK = instanceMatrix[1][3]; vP = position.xy * 2.; vec4 c = viewMatrix * vec4(o + vec3(0., (vK > .5 ? 0. : -t * s * .5), 0.), 1.); c.xy += position.xy * s * (vK > .5 ? 1. : .6 + t * .8); vA = vK > .5 ? .30 : sin(t * 3.14) * .34; vF = air(o, cameraPosition); gl_Position = projectionMatrix * c; }`,fragmentShader:"uniform vec3 uLit; varying vec2 vP; varying vec4 vF; varying float vK, vA; void main(){ float r = dot(vP, vP); if (r > 1.) discard; float a = (1. - r) * (1. - r) * vA; vec3 c = vK > .5 ? vec3(1., .33, .05) : vec3(.95, .98, 1.) * uLit; gl_FragColor = vec4(c * vF.a + vF.rgb * (vK > .5 ? .2 : 1.), a); }"})}function $0(s,t){return new ue({uniforms:{...bn,...en,a:s,b:t},vertexShader:"varying vec2 vUv; varying vec3 vN, vW; void main(){ vUv = uv; vec4 w = modelMatrix * vec4(position, 1.); vW = w.xyz; vN = normalize(mat3(modelMatrix) * normal) * sign(determinant(mat3(modelMatrix))); gl_Position = projectionMatrix * viewMatrix * w; }",side:pe,fragmentShader:`uniform sampler2D a, b; uniform vec3 uLit, uShade, uSky, uLow, uSun, uMist, uSea; varying vec2 vUv; varying vec3 vN, vW;
    void main(){ vec4 A = texture2D(a, vUv), B = texture2D(b, vUv); vec3 v = normalize(cameraPosition - vW), n = normalize(vN); if (dot(n, v) < 0.) n = -n; vec3 q0 = dFdx(vW), q1 = dFdy(vW); vec2 s0 = dFdx(vUv), s1 = dFdy(vUv); vec3 c1 = cross(q1, n), c0 = cross(n, q0), T = c1 * s0.x + c0 * s1.x, Bt = c1 * s0.y + c0 * s1.y; float d = max(dot(T, T), dot(Bt, Bt)), sc = d == 0. ? 0. : inversesqrt(d); vec2 m = B.xy * 2. - 1.; n = normalize(T * sc * m.x + Bt * sc * m.y + n * .9);
      float rough = A.a, metal = B.b, ao = B.a, sun = max(dot(n, uSun), 0.), nh = max(dot(normalize(v + uSun), n), 0.), p = mix(220., 6., rough); vec3 R = reflect(-v, n), up = mix(uMist, uSky, smoothstep(.0, .6, R.y)), env = mix(mix(uLow, vec3(dot(uLow, vec3(.33))), .6 * uSea.y) * (.6 + .5 * uSea.y), mix(up, vec3(dot(up, vec3(.33))) * 1.5, .6 * uSea.y), smoothstep(-.12, .10, R.y)) * mix(.62, 1.15, smoothstep(.0, .18, abs(R.y - .05))); vec3 f0 = mix(vec3(.05), A.rgb * 1.5, metal);
      float fr = pow(1. - max(dot(n, v), 0.), 5.); vec3 c = A.rgb * (1. - metal * .9) * (uLit * sun * .95 + uShade * (.42 + .20 * n.y)) + (f0 + fr * .35 * (1. - rough)) * env * mix(1., .45, rough) + f0 * uLit * pow(nh, p) * (p + 8.) * .018 * sun; gl_FragColor = vec4(c * ao, 1.); }`})}var sn=D,j0=Re,Q0=new sn(0,1,0),nh=new sn(1,0,0),ub=new sn(0,1,0),hb=new sn(0,0,1),pl=(s,t,e)=>Math.min(e,Math.max(t,s)),ns=(s,t,e)=>s+(t-s)*e,fb=(s,t,e)=>{let n=pl((e-s)/(t-s),0,1);return n*n*(3-2*n)},Xe=20,mi=70,tx=.6,ih=.7356,db=(mi-Xe)*ih,ex=[["L",-1,0],["R",1,0],["L",-1,1],["R",1,1]],sh=class{constructor(t,e){let n=this.n=t.length;this.id={},t.forEach((i,r)=>this.id[i]=r),this.rest=e.map(i=>new sn(...i)),this.p=this.rest.map(i=>i.clone()),this.q=this.rest.map(()=>new j0),this.fat=new Float32Array(n).fill(1),this.data=new Float32Array(n*12),this.tex=new hi(this.data,3,n,ii,An),this.tex.needsUpdate=!0,this.y=[],this.v=[],this.was=[];for(let i=0;i<=mi;i++)this.y.push(new sn),this.v.push(new sn),this.was.push(new sn);this.up=this.y.map(()=>new sn(0,1,0)),this.f=this.y.map(()=>new sn(0,0,-1)),this.head=new sn,this.headV=new sn,this.face=new sn(1,0,0),this.jaw=0,this.roll=0,this.phase=0,this.beat=0,this.gait=0,this.breath=0,this.effort=.5,this.fold=0,this.raise=0,this.slam=[0,0],this.fresh=!0,this.leg=ex.map(()=>({at:new sn,v:new sn,from:new sn,to:new sn,plant:!1,t:0,land:0,grip:0})),this.whisk=["L","R"].map(i=>({id:[0,1,2,3,4].map(r=>this.id["wh"+i+r]),y:[0,1,2,3,4].map(()=>new sn),v:[0,1,2,3,4].map(()=>new sn)})),this.t=Array.from({length:24},()=>new sn),this.qt=Array.from({length:10},()=>new j0),this.m4=new wt,this.want=this.y.map(()=>new sn)}spot(t,e,n){return n.copy(e).sub(this.rest[t]).applyQuaternion(this.q[t]).add(this.p[t])}face2q(t,e,n){let[,,,,,,,,,,,,,,,,,,,,i,r,o]=this.t;return o.copy(t).negate().normalize(),i.crossVectors(e,o),i.lengthSq()<1e-6&&i.crossVectors(nh,o),i.normalize(),r.crossVectors(o,i),n.setFromRotationMatrix(this.m4.makeBasis(i,r,o))}bone(t,e,n,i,r){let[o,a,l]=[this.t[17],this.t[18],this.t[19]],[c,u]=[this.qt[8],this.qt[9]],f=(h,d,g)=>(o.copy(h).normalize(),l.copy(d).addScaledVector(o,-d.dot(o)).normalize(),a.crossVectors(l,o),g.setFromRotationMatrix(this.m4.makeBasis(o,a,l)));return f(t,e,c),f(n,i,u),r.copy(u).multiply(c.invert())}update(t,e){t=Math.min(t,.05);let n=this.t,i=e.P,r=e.nose,o=e.top,a=n[0].crossVectors(r,o).normalize(),l=this.y,c=this.v,u=H=>1-Math.exp(-H*t);this.phase+=t*e.rate,this.breath+=t*1.9,this.effort+=(e.effort-this.effort)*u(3.5),this.fold+=(e.fold-this.fold)*u(5),this.raise+=(e.raise-this.raise)*u(5),this.jaw+=(e.bite-this.jaw)*u(e.snap>.5?40:9),this.roll=e.roll||0;let f=n[1],h=n[2],d=n[3],g=2*Math.PI/19,x=this.want;f.set(0,0,0);for(let H=Xe+1;H<=mi;H++){let st=(H-Xe)*ih,At=st/db,ht=fb(0,11,st)*(1+.5*At),Vt=Math.sin(this.phase-st*g),Jt=Math.sin(this.phase*.5-st*g*.6+1.3),Qt=e.curl*At*1.5+e.lift*ht*Vt,re=e.bend*At*1.5+e.side*ht*Jt;if(h.copy(r).multiplyScalar(-Math.cos(Qt)*Math.cos(re)).addScaledVector(o,Math.sin(Qt)).addScaledVector(a,Math.sin(re)).normalize(),f.addScaledVector(h,ih),x[H].copy(f),e.trail>0&&e.path.length>8){let on=Math.min(st/.35,e.path.length-1.01),ze=on|0;d.copy(e.path[ze]).lerp(e.path[ze+1],on-ze).sub(i).addScaledVector(a,e.side*ht*Jt*3.2).addScaledVector(o,e.lift*ht*Vt*3.2),x[H].lerp(d,e.trail)}}if(e.tail&&e.tail.w>0){let H=Xe+20,st=n[4].copy(e.tail.p).sub(i),At=n[5].copy(x[H]).sub(x[H-3]).normalize().multiplyScalar(8).add(x[H]);for(let ht=H+1;ht<=mi;ht++){let Vt=(ht-H)/(mi-H);d.copy(x[H]).multiplyScalar((1-Vt)*(1-Vt)).addScaledVector(At,2*Vt*(1-Vt)).addScaledVector(st,Vt*Vt),x[ht].lerp(d,e.tail.w)}}if(this.fresh)for(let H=Xe+1;H<=mi;H++)l[H].copy(x[H]),c[H].set(0,0,0);let p=Math.ceil(t/.012),m=t/p;l[Xe].set(0,0,0);for(let H=0;H<p;H++)for(let st=Xe+1;st<=mi;st++){let At=(st-Xe)/(mi-Xe),ht=ns(17,5.5,Math.sqrt(At))*(1+(e.tail?e.tail.w*1.6*At:0)),Vt=this.was[st].copy(l[st]);if(c[st].addScaledVector(f.copy(x[st]).sub(l[st]),ht*ht*m).multiplyScalar(Math.exp(-1.05*ht*m)),l[st].addScaledVector(c[st],m),h.copy(l[st]).sub(l[st-1]),l[st].copy(l[st-1]).addScaledVector(h,ih/Math.max(.01,h.length())),e.eyes){h.copy(l[st]).add(i).sub(e.eyes);let Jt=h.length();Jt<e.room&&l[st].addScaledVector(h,(e.room-Jt)/Math.max(.05,Jt))}c[st].copy(l[st]).sub(Vt).divideScalar(m).clampLength(0,70)}for(let H=Xe;H<=mi;H++)this.p[H].copy(l[H]).add(i);let v=n[6].copy(e.headTo).sub(i).clampLength(2.5,11.6),S=this.head,_=this.headV;this.fresh&&(S.copy(v),_.set(0,0,0));{let H=ns(8.5,46,e.snap),st=Math.ceil(t/.008),At=t/st;for(let ht=0;ht<st;ht++)_.addScaledVector(f.copy(v).sub(S),H*H*At).multiplyScalar(Math.exp(-2*ns(.62,.85,e.snap)*H*At)),S.addScaledVector(_,At);S.clampLength(1.5,11.8)}let b=n[7].copy(S).add(i),w=f.copy(e.look).sub(b).normalize();this.fresh&&this.face.copy(w),this.face.lerp(w,u(ns(7,26,e.snap))).normalize();let y=n[8].copy(S),M=y.length(),E=Math.sqrt(Math.max(0,144-M*M))/4,T=n[9].copy(o).addScaledVector(y,-o.dot(y)/(M*M)).normalize(),C=u(ns(16,60,e.snap));for(let H=0;H<Xe;H++){let st=1-H/Xe,At=l[H];h.copy(y).multiplyScalar(st).addScaledVector(T,E*(.78*Math.sin(2*Math.PI*st)+.55*Math.sin(Math.PI*st))).addScaledVector(a,.35*Math.sin(this.phase*.7+st*5)*Math.sin(Math.PI*st));let ht=Math.max(0,1-st*4.5),Vt=Math.max(0,(st-.76)/.24);if(h.lerp(d.copy(r).multiplyScalar(st*12),ht*.75),h.lerp(d.copy(S).addScaledVector(this.face,-(1-st)*12),Vt*.55),this.fresh?At.copy(h):At.lerp(h,C),e.eyes){d.copy(At).add(i).sub(e.eyes);let Jt=d.length(),Qt=Math.min(e.room,1.9+H*.2);Jt<Qt&&At.addScaledVector(d,(Qt-Jt)/Math.max(.05,Jt))}}for(let H=0;H<4;H++){l[0].copy(S);for(let st=1;st<Xe;st++)h.copy(l[st]).sub(l[st-1]),l[st].copy(l[st-1]).addScaledVector(h,tx/Math.max(.01,h.length()));for(let st=Xe-1;st>=0;st--)h.copy(l[st]).sub(l[st+1]),l[st].copy(l[st+1]).addScaledVector(h,tx/Math.max(.01,h.length()))}for(let H=0;H<Xe;H++)this.p[H].copy(l[H]).add(i);let P=this.f,I=this.up,L=this.p;for(let H=0;H<=mi;H++)P[H].copy(L[Math.max(0,H-1)]).sub(L[Math.min(mi,H+1)]).normalize();P[0].lerp(this.face,.5).normalize(),P[Xe].lerp(r,.5).normalize(),I[Xe].copy(o).addScaledVector(P[Xe],-o.dot(P[Xe])).normalize();for(let H=Xe-1;H>=0;H--)I[H].copy(I[H+1]).addScaledVector(P[H],-I[H+1].dot(P[H])).normalize();for(let H=Xe+1;H<=mi;H++)I[H].copy(I[H-1]).addScaledVector(Q0,.012).addScaledVector(P[H],-I[H-1].dot(P[H])).normalize();for(let H=0;H<=mi;H++)this.face2q(P[H],I[H],this.q[H]),this.roll&&H<Xe&&this.q[H].premultiply(this.qt[0].setFromAxisAngle(P[H],this.roll*(1-H/Xe))),this.fat[H]=1+(H>15&&H<34?.032*Math.sin(this.breath)*Math.sin((H-15)/19*Math.PI):0);let F=this.id,k=F.head,G=F.jaw;L[k].copy(L[0]),f.copy(I[0]).lerp(Q0,.6).normalize(),this.face2q(this.face,f,this.q[k]),this.roll&&this.q[k].premultiply(this.qt[0].setFromAxisAngle(this.face,this.roll)),this.spot(k,this.rest[G],L[G]),this.q[G].copy(this.q[k]).multiply(this.qt[0].setFromAxisAngle(nh,-this.jaw*.62));let X=n[10].copy(e.V).multiplyScalar(-1),U=X.length(),V=pl(U/45,0,.7);U>.1&&X.divideScalar(U);for(let H of this.whisk){let st=this.rest[H.id[0]];this.spot(k,st,L[H.id[0]]);let At=0;H.y[0].set(0,0,0);for(let ht=1;ht<5;ht++){let Vt=this.rest[H.id[ht]],Jt=Vt.distanceTo(this.rest[H.id[ht-1]]);At+=Jt,f.copy(Vt).sub(st).applyQuaternion(this.q[k]).lerp(h.copy(X).multiplyScalar(At),V);let Qt=9-ht*1.3;this.fresh&&(H.y[ht].copy(f),H.v[ht].set(0,0,0));let re=d.copy(H.y[ht]);H.v[ht].addScaledVector(f.sub(H.y[ht]),Qt*Qt*t).multiplyScalar(Math.exp(-.7*Qt*t)),H.y[ht].addScaledVector(H.v[ht],t),h.copy(H.y[ht]).sub(H.y[ht-1]),H.y[ht].copy(H.y[ht-1]).addScaledVector(h,Jt/Math.max(.01,h.length())),H.v[ht].copy(H.y[ht]).sub(re).divideScalar(t).clampLength(0,40),L[H.id[ht]].copy(H.y[ht]).add(L[H.id[0]])}for(let ht=0;ht<5;ht++){let Vt=H.id[ht],Jt=H.id[Math.min(4,ht+1)],Qt=H.id[Math.min(3,ht)];f.copy(this.rest[H.id[Math.min(4,ht+1)]]).sub(this.rest[Qt]).normalize().applyQuaternion(this.q[k]),h.copy(L[Jt]).sub(L[Qt]).normalize(),this.q[Vt].setFromUnitVectors(f,h).multiply(this.q[k])}}let W=e.V.length(),J=e.legs==="run",at=pl(9.5/Math.max(8,W),.34,.85),Z=.46;this.gait+=t/at;for(let H=0;H<4;H++)this.limb(H,t,e,J,at,Z,a);let ut=this.effort,dt=ns(.16,.86,ut)*(1-this.fold*.9),Et=ns(.5,1.18,ut);this.beat+=t*Et*2*Math.PI;let rt=this.beat,Rt=H=>Math.sin(rt-H)+.28*Math.sin(2*(rt-H)+.7);for(let[H,st]of[["L",-1],["R",1]]){let At=this.fold,ht=this.slam[st<0?0:1],Vt=Math.max(0,Math.cos(rt-.5))*dt*(1-At),Jt=Xe,Qt=Le=>F[Le+H],re=(Le,an,ln,z=0)=>(Le.multiply(this.qt[1].setFromAxisAngle(hb,st*an)).multiply(this.qt[2].setFromAxisAngle(ub,-st*ln)),z&&Le.multiply(this.qt[3].setFromAxisAngle(nh,z)),Le),on=(Le,an)=>this.spot(Qt(an),this.rest[Qt(Le)],L[Qt(Le)]);this.spot(Jt,this.rest[Qt("up")],L[Qt("up")]),re(this.q[Qt("up")].copy(this.q[Jt]),dt*Rt(0)*.9+.1+this.raise*.95-ht*1.5+At*.35,At*1.05-.16*dt*Math.cos(rt)-this.raise*.1,-.14*dt*Math.cos(rt)),on("lo","up"),re(this.q[Qt("lo")].copy(this.q[Qt("up")]),dt*.42*Rt(.8)+this.raise*.15-ht*.5-At*.25,-At*1.95-Vt*.25),on("WH","lo"),re(this.q[Qt("WH")].copy(this.q[Qt("lo")]),dt*.4*Rt(1.3)-ht*.35,At*2.35+Vt*.42);let ze={m:0,r:At*-.42-Vt*.16,p:At*-1.05-Vt*.3,q:At*.12+Vt*.08};for(let[Le,an]of[["m",4],["r",4],["p",4],["q",2]]){let ln="WH";for(let z=0;z<an;z++){let pn=Le+z;on(pn,ln),re(this.q[Qt(pn)].copy(this.q[Qt(ln)]),dt*.17*Rt(1.9+z*.42)-ht*.12-At*.05,z?.03*At:ze[Le]),ln=pn}}}let Zt=this.data;for(let H=0;H<this.n;H++){let st=this.q[H],At=this.rest[H],ht=L[H],Vt=this.fat[H],Jt=st.x+st.x,Qt=st.y+st.y,re=st.z+st.z,on=st.x*Jt,ze=st.x*Qt,Le=st.x*re,an=st.y*Qt,ln=st.y*re,z=st.z*re,pn=st.w*Jt,De=st.w*Qt,Ue=st.w*re,ft=H*12,Ze=(1-an-z)*Vt,zt=(ze-Ue)*Vt,Xt=Le+De,N=(ze+Ue)*Vt,A=(1-on-z)*Vt,q=ln-pn,ot=(Le-De)*Vt,nt=(ln+pn)*Vt,mt=1-on-an;Zt[ft]=Ze,Zt[ft+1]=zt,Zt[ft+2]=Xt,Zt[ft+3]=ht.x-i.x-Ze*At.x-zt*At.y-Xt*At.z,Zt[ft+4]=N,Zt[ft+5]=A,Zt[ft+6]=q,Zt[ft+7]=ht.y-i.y-N*At.x-A*At.y-q*At.z,Zt[ft+8]=ot,Zt[ft+9]=nt,Zt[ft+10]=mt,Zt[ft+11]=ht.z-i.z-ot*At.x-nt*At.y-mt*At.z}this.tex.needsUpdate=!0,this.fresh=!1}limb(t,e,n,i,r,o,a){let[l,c,u]=ex[t],f=this.id,h=this.t,d=f[(u?"th":"ua")+l],g=f[(u?"sh":"fa")+l],x=f[(u?"ft":"ha")+l],p=this.rest[d],m=this.rest[g],v=this.rest[x],S=u?42:Xe,_=this.p,b=this.leg[t],w=this.up[S],y=this.f[S],M=this.spot(S,p,_[d]),E=h[11],T=u?1.55:.95,C=p.y-v.y+T+(u?.25:0),P=!u&&n.hand?n.hand[c<0?0:1]:null;if(i&&!(P&&P.w>.5)){let rt=((this.gait+[0,.13,.52,.66][t])%1+1)%1,Rt=rt<o,Zt=h[12].copy(M).addScaledVector(w,-C).addScaledVector(a,c*.25);if(Rt&&!b.plant){b.plant=!0;let H=n.ground(h[13].copy(Zt).addScaledVector(w,2.2),h[14].copy(w).negate(),5.5);b.to.copy(H||Zt),b.land=1}if(!Rt&&b.plant&&(b.plant=!1,b.from.copy(b.to)),b.plant)E.copy(b.to);else{let H=pl((rt-o)/(1-o),0,1),st=H*H*(3-2*H);E.copy(Zt).addScaledVector(n.V,r*o*.5).lerp(b.from,1-st).addScaledVector(w,Math.sin(H*Math.PI)*(u?1.3:1.05))}E.addScaledVector(w,T),u&&E.addScaledVector(y,-.76),b.v.set(0,0,0),b.at.copy(E).sub(n.P),b.grip+=(1-b.grip)*Math.min(1,e*14)}else{b.plant=!1,b.grip+=(0-b.grip)*Math.min(1,e*6);let rt=Math.sin(this.phase*.9+t*1.7),Rt=h[12].copy(v).sub(p);u?Rt.set(c*.22,-.75+rt*.25,2.35+rt*.3):Rt.set(c*.42,-1.95+rt*.2,1.15-rt*.45),Rt.applyQuaternion(this.q[S]).add(M).sub(n.P),this.fresh&&(b.at.copy(Rt),b.v.set(0,0,0));let Zt=P?P.w:0,H=ns(8,34,Zt);Zt&&Rt.lerp(h[13].copy(P.p).sub(n.P),Zt);let st=Math.ceil(e/.01),At=e/st;for(let ht=0;ht<st;ht++)b.v.addScaledVector(h[14].copy(Rt).sub(b.at),H*H*At).multiplyScalar(Math.exp(-2*ns(.38,.8,Zt)*H*At)),b.at.addScaledVector(b.v,At);E.copy(b.at).add(n.P)}let I=p.distanceTo(m),L=m.distanceTo(v),F=h[13].copy(E).sub(M),k=pl(F.length(),Math.abs(I-L)+.15,I+L-.02);F.normalize();let G=h[14];u?G.copy(y).addScaledVector(a,c*.25).addScaledVector(w,.15):G.copy(y).multiplyScalar(-1).addScaledVector(a,c*.75).addScaledVector(w,-.1),G.addScaledVector(F,-G.dot(F)).normalize();let X=(I*I-L*L+k*k)/(2*k),U=Math.sqrt(Math.max(1e-4,I*I-X*X)),V=_[g].copy(M).addScaledVector(F,X).addScaledVector(G,U);_[x].copy(M).addScaledVector(F,k);let W=this.n0||={},J=u*2+(c>0),at=W[J]||=(()=>{let rt=m.clone().sub(p),Rt=v.clone().sub(m);return{n:rt.clone().cross(Rt).normalize(),a:rt,b:Rt}})(),Z=h[15].copy(V).sub(M).cross(h[16].copy(_[x]).sub(V)).normalize();this.bone(at.a,at.n,h[16].copy(V).sub(M),Z,this.q[d]),this.bone(at.b,at.n,h[16].copy(_[x]).sub(V),Z,this.q[g]);let ut=h[16],dt=this.qt[4],Et=this.qt[5];if(this.face2q(ut.copy(y),w,dt),u?ut.copy(y).multiplyScalar(-.25).addScaledVector(w,-.9):ut.copy(y).multiplyScalar(.45).addScaledVector(w,-.9),this.face2q(ut,h[15].copy(y),Et),this.q[x].copy(Et).slerp(dt,b.grip),P&&P.w>.01&&(this.face2q(ut.copy(P.dir),h[15].copy(P.up),Et),this.q[x].slerp(Et,P.w)),u){let rt=f["to"+l];this.spot(x,this.rest[rt],_[rt]),this.q[rt].copy(this.q[x]).multiply(Et.setFromAxisAngle(nh,ns(.55,0,b.grip)))}}landed(t){let e=this.leg[t].land;return this.leg[t].land=0,e}at(t,e=new sn){return e.copy(this.p[this.id[t]])}};var ee=D,nx=Re,gi=new ee(0,1,0),si=(s,t,e)=>Math.min(e,Math.max(t,s)),zn=(s,t,e)=>s+(t-s)*e,Te=(s,t,e)=>{let n=si((e-s)/(t-s),0,1);return n*n*(3-2*n)},$n=(s,t)=>s+Math.random()*(t-s),qe={closeGap:3.8,slowGap:9,fastGap:42,calm:7,first:16,every:[17,28],topSpeed:42,strength:42,runFor:2.6,rockLove:.85,strikes:3,open:.62,late:.14,dazed:1.7,life:12,room:2.3},ix=[{name:"Bite from the left",kind:"bite",from:[9,-4.2,1.6],wind:1.15,hurt:20},{name:"Bite from the right",kind:"bite",from:[9,4.2,1.6],wind:1.15,hurt:20},{name:"Bite from above",kind:"bite",from:[9,.8,4],wind:1.2,hurt:18},{name:"Bite from below",kind:"bite",from:[8.5,-.8,-3.6],wind:1.2,hurt:18},{name:"Corkscrew bite",kind:"bite",spin:1,from:[10.5,.5,2],wind:1.25,hurt:22},{name:"Claw, left to right",kind:"claw",side:-1,wind:1.25,hurt:16},{name:"Claw, right to left",kind:"claw",side:1,wind:1.25,hurt:16},{name:"Tail, left to right",kind:"tail",side:-1,wind:1.7,hurt:18},{name:"Tail, right to left",kind:"tail",side:1,wind:1.7,hurt:18},{name:"Roar",kind:"roar",from:[5.6,0,.9],wind:1.4,hurt:10}],ml=3.5,np=12.6,ip=.35,ri={uLamp:{value:new ee},uLampC:{value:new ee},uFill:{value:0},uWind:{value:new ee},uPain:{value:0},uAt:{value:new ee},bones:{value:null}};function pb(s,t,e,n){return new ue({defines:n?{HAIR:1}:{},side:pe,uniforms:{...bn,...en,...ri,uTime:nn,map:s,nmap:t,wing:e},vertexShader:`${ws} uniform highp sampler2D bones; uniform vec3 uWind, uAt; uniform float uTime; attribute vec4 skinIndex, skinWeight;
    mat4 bone(float j){ int k = int(j + .5); vec4 a = texelFetch(bones, ivec2(0, k), 0), b = texelFetch(bones, ivec2(1, k), 0), c = texelFetch(bones, ivec2(2, k), 0); return mat4(a.x, b.x, c.x, 0., a.y, b.y, c.y, 0., a.z, b.z, c.z, 0., a.w, b.w, c.w, 1.); }
    varying vec2 vUv; varying vec3 vW, vN; varying vec4 vF; varying float vNew;
    #ifndef HAIR
      attribute vec4 _part;
    #endif
    void main(){ vUv = uv; vNew = 0.;
      #ifndef HAIR
        vNew = _part.x;
      #endif
      // each point is pulled by up to four joints. The joints already know where they are in the world
      mat4 B = skinWeight.x * bone(skinIndex.x) + skinWeight.y * bone(skinIndex.y); if (skinWeight.z > 0.) B += skinWeight.z * bone(skinIndex.z) + skinWeight.w * bone(skinIndex.w);
      vec3 w = (B * vec4(position, 1.)).xyz / max(.5, skinWeight.x + skinWeight.y + skinWeight.z + skinWeight.w) + uAt;          // (measured from his shoulders, so it stays exact however far you have come)
      #ifdef HAIR
        float tip = uv.y * uv.y; vec3 n0 = mat3(B) * normal; w += (uWind * .55 + n0 * sin(uTime * 9. + position.z * 2.1 + position.x * 9.) * .05 * (1. + length(uWind))) * tip;          // the mane streams back and flutters, the tips most
      #endif
      vW = w; vN = mat3(B) * normal; vF = air(w, cameraPosition); gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }`,fragmentShader:`uniform sampler2D map, nmap, wing; uniform vec3 uLit, uShade, uSun, uMist, uLamp, uLampC; uniform float uGlow, uFill, uPain; varying vec2 vUv; varying vec3 vW, vN; varying vec4 vF; varying float vNew;
    void main(){ vec3 N = normalize(vN), v = normalize(cameraPosition - vW), L;
      #ifdef HAIR
        vec4 t = texture2D(map, vUv); if (t.a < .38) discard; vec3 c = t.rgb * 1.12; float through = .35; if (dot(N, v) < 0.) N = -N;
      #else
        vec2 dx = dFdx(vUv), dy = dFdy(vUv); vec3 px = dFdx(vW), py = dFdy(vW); vec3 c; float through = 0.;
        if (vNew > .5) { c = texture2D(wing, vUv).rgb; through = vUv.y < .625 ? .85 : 0.; if (!gl_FrontFacing) N = -N; }
        else { c = texture2D(map, vUv).rgb; if (!gl_FrontFacing) N = -N; vec3 b = texture2D(nmap, vUv).xyz * 2. - 1.; b.xy *= 1.7;          // the fine bumps: scales, creases, fur
          float d = dx.x * dy.y - dx.y * dy.x; if (abs(d) > 1e-12) { vec3 T = (px * dy.y - py * dx.y) / d, B = (py * dx.x - px * dy.x) / d; T = normalize(T - N * dot(N, T)); B = normalize(B - N * dot(N, B)); N = normalize(N * b.z + T * b.x + B * b.y); } }
      #endif
      float s = dot(N, uSun), lit = max(s, 0.) + through * max(-s, 0.) * .75;          // thin skin and hair let the sun through from behind
      c = c * c * (1.55 - .55 * c); L = uLit * (lit * .96 + .04) + uShade * (.36 + .24 * N.y) + uFill * vec3(.13, .15, .18) * max(dot(N, v), 0.);          // (darker creases and a softer white, so you can see his muscles)
      if (through > .5) c *= mix(vec3(1.), vec3(1.06, .90, .84), step(s, 0.) * .8);
      vec3 l = uLamp - vW; float far = length(l); L += uLampC * (.35 + .65 * max(dot(N, l / far), 0.)) * exp(-far * .42);
      c *= L; c += uLit * pow(1. - abs(dot(N, v)), 4.) * .12; c = mix(c, c * vec3(1.25, .55, .50), uPain * .7); c = mix(c, .74 + .26 * (1. - exp(-(c - .74) * 3.5)), step(.74, c));          // white fur levels off softly instead of burning out
      gl_FragColor = vec4(c * vF.a + vF.rgb, 1.); }`})}function mb(s){let t=new yr().copy(new un(1,1)),e=new Un(new Float32Array(s*4),4),n=new Un(new Float32Array(s*4),4);t.setAttribute("at",e),t.setAttribute("tint",n),t.instanceCount=0;let i=new de(t,new ue({transparent:!0,depthWrite:!1,uniforms:{...bn,...en},vertexShader:`${ws} attribute vec4 at, tint; varying vec2 q; varying vec4 vT, vF; varying float vS; uniform vec3 uLit, uShade; void main(){ q = uv * 2. - 1.; vS = fract(tint.a * 7.3); float a = vS * 6.28 + tint.a; vec2 o = mat2(cos(a), sin(a), -sin(a), cos(a)) * position.xy * at.w; vec3 r = vec3(viewMatrix[0][0], viewMatrix[1][0], viewMatrix[2][0]), u = vec3(viewMatrix[0][1], viewMatrix[1][1], viewMatrix[2][1]); vec3 w = at.xyz + r * o.x + u * o.y; vF = air(w, cameraPosition); vT = vec4(tint.rgb * (uLit * .55 + uShade * .6), fract(tint.a)); gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }`,fragmentShader:"varying vec2 q; varying vec4 vT, vF; varying float vS; void main(){ float r = length(q); float lump = sin(q.x * 5. + vS * 20.) * sin(q.y * 6. + vS * 9.) * .13 + sin(q.x * 11. - q.y * 9. + vS * 5.) * .05; float a = smoothstep(1., .15, r + lump) * vT.a; if (a < .01) discard; gl_FragColor = vec4(vT.rgb * vF.a + vF.rgb, a); }"}));return i.frustumCulled=!1,i.renderOrder=54,i}function gb(){let s=new de(new un(1,1),new ue({transparent:!0,depthWrite:!1,depthTest:!1,blending:Vs,uniforms:{uC:{value:new ee(1,.1,.05)},uK:{value:0},uOpen:{value:0}},vertexShader:"varying vec2 q; void main(){ q = uv * 2. - 1.; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }",fragmentShader:"varying vec2 q; uniform vec3 uC; uniform float uK, uOpen; void main(){ float r = length(q), at = mix(.94, .34, uK), w = fwidth(r) * 1.5; float ring = smoothstep(.035 + w, .035 - w, abs(r - at)), still = smoothstep(.022 + w, .022 - w, abs(r - .34)), glow = exp(-r * r * 9.) * mix(.16, .22, uOpen); gl_FragColor = vec4(uC * (ring * (1. - uOpen) + still + glow), 1.); }"}));return s.visible=!1,s.renderOrder=61,s.frustumCulled=!1,s}var rh=class{constructor(t,e){Object.assign(this,{scene:t,sound:e,on:!0,ready:!1,state:"waiting",gap:999,skill:null,beaten:0,caught:0,cuts:0,fights:0,nearest:99,note:[],landings:0,footfalls:0})}async load(t,e,n,i){let[r,o,a,l]=["halfsong_c","halfsong_n","halfsong_w","halfsong_h"].map(d=>e(t,d)),[c]=await Promise.all([n(i,"halfsong"),r.ready,o.ready,a.ready,l.ready]);this.body=new sh(c.scene.userData.joints,c.scene.userData.at),ri.bones.value=this.body.tex,this.meshes=[],c.scene.traverse(d=>{if(!d.isMesh)return;let g=d.name.includes("hair");d.material=pb(g?l:r,o,a,g),d.frustumCulled=!1,d.matrixAutoUpdate=!1,this.meshes.push(d)});for(let d of this.meshes)d.visible=!1,this.scene.add(d);this.puffs=mb(36),this.ring=gb(),this.scene.add(this.puffs,this.ring),this.puff=Array.from({length:36},()=>({at:new ee,go:new ee,withYou:new ee,age:9,life:1})),this.nextPuff=0;let u=new Ca(1,0),f=new ue({uniforms:{...bn,...en},vertexShader:`${ws} uniform vec3 uLit, uShade; varying vec3 vC; varying vec4 vF; void main(){ vec3 n = normalize(mat3(instanceMatrix) * normal), w = (instanceMatrix * vec4(position, 1.)).xyz; vC = vec3(.46, .39, .33) * (uLit * max(dot(n, uSun), 0.) + uShade * .5); vF = air(w, cameraPosition); gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }`,fragmentShader:"varying vec3 vC; varying vec4 vF; void main(){ gl_FragColor = vec4(vC * vF.a + vF.rgb, 1.); }"});this.stones=new fi(u,f,30),this.stones.frustumCulled=!1,this.stones.count=0,this.scene.add(this.stones),this.stone=Array.from({length:30},()=>({at:new ee,go:new ee,spin:new ee,size:new ee,age:9})),this.nextStone=0;let h=()=>new ee;Object.assign(this,{P:h(),V:h(),nose:new ee(1,0,0),top:gi.clone(),travel:new ee(1,0,0),eyes:h(),aim:h(),aimTop:h(),aimV:h(),leapP:h(),leapV:h(),leapTop:h(),path:[],lastGoing:h(),A:h(),F:new ee(1,0,0),R:new ee(0,0,1),rel:h(),relV:h(),hit:h(),part:h(),was:[h(),h(),h(),h()],smash:0}),this.D={P:this.P,V:this.V,nose:this.nose,top:this.top,path:this.path,trail:1,curl:0,bend:0,side:.2,lift:.16,rate:3,headTo:h(),look:h(),snap:0,bite:0,roll:0,effort:.5,fold:0,raise:0,legs:"air",hand:[{p:h(),w:0,dir:h(),up:h()},{p:h(),w:0,dir:h(),up:h()}],tail:{p:h(),w:0},eyes:this.eyes,room:qe.room,ground:(d,g,x)=>this.w.ray(d,g,x)?.point},this.life=qe.life,this.ready=!0,this.reset()}reset(){if(this.ready){this.state="waiting",this.clock=0,this.hide(),this.pack=[],this.close=this.pounce=!1,this.gap=999;for(let t of this.puff)t.age=9;for(let t of this.stone)t.age=9;this.sound.song?.(0),this.travel.set(1,0,0),this.startX=null,this.life=qe.life,this.fightsNow=0}}hide(){for(let t of this.meshes)t.visible=!1;this.shown=!1,this.ring.visible=!1,ri.uLampC.value.setScalar(0),ri.uFill.value=0,ri.uPain.value=0}at(t,e=new ee){return this.body.at(t,e)}get busy(){return this.state==="arriving"||this.state==="facing"||this.state==="striking"||this.state==="dazed"}until(){return this.state==="striking"?this.wind-this.clock:99}open(){let t=this.until();return t<qe.open&&t>-qe.late&&!this.landedHit||this.state==="dazed"}place(t,e,n,i=new ee){return i.copy(this.A).addScaledVector(this.F,t).addScaledVector(this.R,e).addScaledVector(gi,n)}free(t,e,n=0){let i=e.clone().sub(t),r=i.length();if(r<.1)return!0;if(i.divideScalar(r),this.w.ray(t,i,r))return!1;if(!n)return!0;let o=new ee().crossVectors(i,Math.abs(i.y)>.9?new ee(1,0,0):gi).normalize().multiplyScalar(n);return!this.w.ray(t.clone().add(o),i,r)&&!this.w.ray(t.clone().sub(o),i,r)}way(t=new nx){let e=this.travel.clone().negate(),n=new ee().crossVectors(this.travel,gi).normalize(),i=new ee().crossVectors(e,n);return t.setFromRotationMatrix(new wt().makeBasis(n,i,e))}say(t,e,n=1,i=1){this.sound.from?.("hs_"+t,e,n,i*$n(.94,1.06))}caveSoon(t){let e=this.rig.C.x;if(this.rig.caveAround(this.rig.C))return!0;for(let n of this.w.rocks)if(n.line&&n.line[0].x-e<t&&n.line[n.line.length-1].x>e)return!0;return!1}stumble(t){if(!(this.state!=="hunting"||this.sinceStumble<1.5)){if(this.sinceStumble=0,this.calm=0,this.stumbles++,this.note.push(t),this.close&&this.closeFor>1.5&&this.rest<qe.every[0]-8){this.pounce=!0;return}this.close||(this.close=!0,this.closeFor=0),this.spot="behind",this.spotFor=0,this.say("snap",this.at("head"))}}hunt(t){let e=this.rig,n=e.V,i=n.length();this.sinceStumble+=t,this.rest-=t,this.yourSpeed+=(n.x-this.yourSpeed)*Math.min(1,t*.7),t<.06&&this.lastGoing.length()>13&&this.lastGoing.length()-i>7.5&&!e.hooks.some(r=>r.on&&r.vault)&&this.stumble("you hit a rock"),this.lastGoing.copy(n),this.landed=e.grounded?this.landed+t:0,this.landed>1.2&&(this.stumble("you stand about"),this.landed=-1.5),this.slow=this.yourSpeed<6.5?this.slow+t:0,this.slow>2.5&&(this.stumble("you are too slow"),this.slow=0),this.closeFor+=t,this.calm=this.yourSpeed>9.5&&this.landed<=0?this.calm+t:0,this.close&&!this.pounce&&this.calm>qe.calm&&(this.close=!1),this.rest<=0&&(this.pounce=!0),this.pounce&&!this.caveSoon(75)&&!(e.grounded&&this.landed<1)&&this.fight()}goal(){let t=this.way(),e=this.close?qe.closeGap:zn(qe.slowGap,qe.fastGap,si((this.yourSpeed-7)/16,0,1)),n=new ee,i=this.spot;return i==="left"||i==="right"?n.set((i==="left"?-1:1)*(19+Math.abs(this.side)),this.high,-9-this.high):i==="above"?n.set(this.side*.5,17,-10):i==="ahead"?n.set(this.side*1.6,7+this.high,-46):n.set(this.side*(this.close?.5:1),(this.close?2.6:5)+this.high,e+np),n.applyQuaternion(t).add(this.eyes)}think(t){this.spotFor+=t;let e=this.rig.caveAround(this.rig.C);if(this.spotFor>this.spotTime||e&&this.spot!=="behind"){this.spotFor=0;let r=Math.random();this.spot=this.close||e?"behind":r<.46?"ahead":r<.66?"left":r<.86?"right":r<.93?"above":"behind",this.spotTime=this.close?$n(1.4,2.6):this.spot==="above"?3:$n(4,7),this.side=$n(-8,8)*(e?.2:1),this.high=$n(-2.5,3.5)*(e?.2:1)}let n=this.goal();if(this.mindFor+=t,this.mind==="fly")this.fly(t,n),this.lookAgain-=t,this.mindFor>.5&&this.lookAgain<=0&&(this.lookAgain=.2,Math.random()<qe.rockLove&&this.pickRock(n));else if(this.mind==="leap"){let r=Math.min(1,this.mindFor/this.leapTime),o=this.leapTime,a=this.P.clone(),l=r*r,c=l*r;this.P.set(0,0,0).addScaledVector(this.leapP,2*c-3*l+1).addScaledVector(this.leapV,(c-2*l+r)*o).addScaledVector(this.aim,3*l-2*c).addScaledVector(this.aimV,(c-l)*o),t>1e-4&&this.V.copy(this.P).sub(a).divideScalar(t),this.top.copy(this.leapTop).lerp(this.aimTop,Te(.25,.95,r)).normalize(),r>=1&&(this.V.copy(this.aimV),this.top.copy(this.aimTop),this.mind="run",this.mindFor=0,this.landings++,this.thump(this.P.clone().addScaledVector(this.top,-ml),this.top,1))}else this.run(t,n);this.nose.lerp(this.V.clone().normalize(),Math.min(1,t*5)).normalize();let i=this.P.distanceTo(this.eyes);this.hidden=i>150?this.hidden+t:0,this.hidden>1&&this.P.clone().sub(this.eyes).dot(this.rig.look)<0&&this.appear(70,15,this.rig.V)}appear(t,e,n){this.P.copy(this.eyes).addScaledVector(this.travel,-t),this.P.y+=e,this.V.copy(n),this.nose.copy(this.travel),this.top.copy(gi),this.path.length=0,this.mind="fly",this.mindFor=this.hidden=0,this.body.fresh=!0}fly(t,e){let n=this.rig,i=n.V.length(),r=n.V.clone().multiplyScalar(.85).addScaledVector(e.clone().sub(this.P),this.close?1.5:.95);r.clampLength(0,Math.max(qe.topSpeed,i+15));let o=r.dot(this.travel);if(o<5&&r.addScaledVector(this.travel,5-o),this.feel-=t,this.feel<=0){this.feel=.05;let u=r.clone().normalize(),f=Math.max(15,this.V.length()*.9)+np*.5;if(this.bend=null,!this.free(this.P,this.P.clone().addScaledVector(u,f),2.6)){let h=new ee().crossVectors(u,gi).normalize(),d=new ee().crossVectors(h,u),g=this.V.clone().normalize(),x=1e9;this.bend=u.clone().addScaledVector(d,1.5).normalize();for(let p of[.35,.8,1.6]){for(let m=0;m<8;m++){let v=m*Math.PI/4,S=u.clone().addScaledVector(h,Math.cos(v)*p).addScaledVector(d,Math.sin(v)*p).normalize(),_=p-.6*S.dot(g)-.15*S.y;_<x&&this.free(this.P,this.P.clone().addScaledVector(S,f))&&(x=_,this.bend.copy(S))}if(x<1e8)break}}}this.bend&&r.copy(this.bend).multiplyScalar(Math.max(8,r.length()));let a=r.sub(this.V).clampLength(0,qe.strength*t);this.V.add(a),this.P.addScaledVector(this.V,t);let l=a.divideScalar(Math.max(1e-4,t)),c=this.V.clone().normalize();this.work=l.length(),l.addScaledVector(c,-l.dot(c)),this.top.lerp(new ee(l.x/30,1,l.z/30).normalize(),Math.min(1,t*2.5)).normalize()}pickRock(t){let e=this.way(),n=this.V.length(),i=1e9,r=1;for(let o=0;o<9;o++){let a=this.P.clone().addScaledVector(this.V,$n(.35,1.1));a.y+=5;let l=$n(-2.3,2.3),c=new ee(Math.sin(l),-Math.cos(l),-$n(0,.9)).normalize().applyQuaternion(e),u=this.w.ray(a,c,38);if(!u||u.normal.y<-.35)continue;let f=u.point.clone().addScaledVector(u.normal,ml),h=f.clone().sub(this.P),d=h.length();if(d<9||d>52||h.dot(this.V)<.25*d*n||f.distanceTo(this.eyes)<15)continue;let g=si(d/Math.max(19,n*1.05),.5,1.7),x=f.distanceTo(t.clone().addScaledVector(this.rig.V,g))+(u.normal.y<.4?5:0);if(x>42||x>=i||!this.free(this.P,f.clone().addScaledVector(u.normal,.6)))continue;i=x,r=g,this.aim.copy(f),this.aimTop.copy(u.normal);let p=this.rig.V.clone().normalize().add(this.travel);p.addScaledVector(u.normal,-p.dot(u.normal)).normalize(),this.aimV.copy(p).multiplyScalar(si(this.rig.V.length(),11,30))}i>1e8||(this.leapP.copy(this.P),this.leapV.copy(this.V),this.leapTop.copy(this.top),this.leapTime=r,this.mind="leap",this.mindFor=0,this.say("wingbeat",this.P,1,.9))}run(t,e){let n=e.clone().addScaledVector(this.rig.V,.5).sub(this.P),i=f=>f.addScaledVector(this.top,-f.dot(this.top)),r=i(n.clone().normalize().addScaledVector(this.travel,1.2)).normalize(),o=si(this.rig.V.length()+n.dot(this.travel)*.8,10,qe.topSpeed*.9);this.V.add(r.multiplyScalar(o).sub(this.V).clampLength(0,qe.strength*1.3*t)),i(this.V);let a=this.P.clone().addScaledVector(this.V,t),l=this.top.clone().negate(),c=this.w.ray(a.clone().addScaledVector(this.top,1.5),l,ml+5.7),u=this.w.ray(this.P,this.V.clone().normalize(),7);if(!c||u||c.normal.dot(this.top)<.3||this.mindFor>qe.runFor){this.kick(u?18:9);return}this.top.lerp(c.normal,Math.min(1,t*7)).normalize(),this.P.copy(a).lerp(c.point.clone().addScaledVector(this.top,ml),Math.min(1,t*12))}kick(t){this.thump(this.P.clone().addScaledVector(this.top,-ml),this.top,.7),this.V.addScaledVector(this.top,t).addScaledVector(this.travel,2.5),this.mind="fly",this.mindFor=0,this.lookAgain=.1,this.say("wingbeat",this.P),this.wing=.9}fight(){this.P.distanceTo(this.eyes)>75&&this.appear(46,10,this.rig.V),this.mind==="run"&&this.kick(9),this.state="arriving",this.clock=0,this.fights++,this.fightsNow++,this.close=this.pounce=!1,this.left=qe.strikes+Math.min(2,this.fightsNow>>2),this.won=0,this.A.copy(this.eyes),this.F.copy(this.travel).setY(0).normalize(),this.R.crossVectors(this.F,gi).normalize();let t=this.P.clone().sub(this.A);this.sideOn=t.dot(this.R)<0?-1:1,this.rel.copy(t),this.relV.copy(this.V).sub(this.rig.V),this.turnNow=0,this.turnV=0,this.say("roar",this.at("head"));let e=this.sideOn<0?0:1;for(let n=0;n<3;n++)setTimeout(()=>this.rig.pulse(e,.9),n*190)}fightNow(){this.rest=0}next(){if(!this.pack.length){this.pack=[...ix];for(let t=this.pack.length-1;t>0;t--){let e=Math.floor(Math.random()*(t+1));[this.pack[t],this.pack[e]]=[this.pack[e],this.pack[t]]}if(this.fights<2){let t=this.pack.findIndex(e=>e.kind==="bite"&&!e.spin);this.pack.push(...this.pack.splice(t,1))}}this.move=this.forced||this.pack.pop(),this.forced=null,this.state="striking",this.clock=0,this.landedHit=!1,this.growled=!1,this.wind=this.move.wind*(this.fightsNow===1?1.35:this.fightsNow===2?1.15:1),this.willBeat=this.skill===null?!1:Math.random()<this.skill,this.left--}slash(t,e){if(!this.ready||!this.open())return!1;let n=this.target(),i=e.clone().sub(t),r=si(n.clone().sub(t).dot(i)/Math.max(.001,i.lengthSq()),0,1),o=t.clone().addScaledVector(i,r).distanceTo(n)<2.4,a=e.clone().sub(this.eyes).normalize().dot(n.sub(this.eyes).normalize())>.5;if(!o&&!a)return!1;if(this.state==="dazed"){if(this.clock-(this.lastCut||0)<.22)return!1;this.cut()}else this.beat();return!0}target(){return this.part}beat(){this.beaten++,this.won++,this.knock=this.move.side?-this.move.side:this.body.head.dot(this.R)>0?1:-1,this.state="dazed",this.clock=0,this.lastCut=-1,this.cutsNow=0,this.rig.pulse(2,1),this.say("strike",this.part,1,1.25),this.say("snap",this.part),ri.uPain.value=1,this.body.headV.addScaledVector(this.R,this.knock*26).addScaledVector(this.F,14),this.burst(this.part,7),this.relV.addScaledVector(this.F,9),this.heal?.(4)}cut(){this.lastCut=this.clock,this.cuts++,this.cutsNow++,this.life--,ri.uPain.value=1,this.rig.pulse(2,1),this.rig.gas=Math.min(100,this.rig.gas+6),this.say("snap",this.part,1,.8),this.say("strike",this.part,.7,$n(1.2,1.45)),this.burst(this.part,5),this.body.headV.add(new ee().randomDirection().multiplyScalar(11)).addScaledVector(this.F,5),this.life<=0&&(this.life=qe.life+4,this.away=55,this.leave(),this.win?.())}burst(t,e){for(let n=0;n<e;n++)this.addPuff(t,new ee().randomDirection().multiplyScalar(6),.6,.35,1.9,.55,[1,.97,.9],this.rig.V.clone().multiplyScalar(.8))}leave(){this.state="leaving",this.clock=0,this.rest=this.away||(this.left>1&&!this.won?7:$n(...qe.every)),this.ring.visible=!1,this.say("roar",this.at("head"),.8,this.won?1.2:.95)}battle(t){let e=this.D,n=this.clock,i=this.move,r=this.rig.V,o=this.A;o.addScaledVector(r,t).lerp(this.eyes,1-Math.exp(-6*t));let a=this.rig.look.clone().setY(0).normalize(),l=this.travel.clone().setY(0).normalize();a.dot(l)>.2&&l.lerp(a,.55).normalize(),this.F.lerp(l,1-Math.exp(-1.6*t)).normalize(),this.R.crossVectors(this.F,gi).normalize();let c=this.sideOn,u=this._S||=new ee,f=Math.sin(nn.value*1.7),h=Math.sin(nn.value*2.3+1),d=Math.PI,g=-.06,x=3.6,p=.9,m=.15,v=.55,S=c*.5+.25*f;e.trail=0,e.snap=0,e.roll=0,e.tail.w=Math.max(0,e.tail.w-t*2.2);for(let I of e.hand)I.w=Math.max(0,I.w-t*4);if(e.legs="air",e.fold+=(0-e.fold)*.2,e.side=.3,e.lift=.15,e.rate=3.8,e.bite=.12,e.look.copy(this.eyes),this.state==="arriving"){let I=Te(.1,1.35,n);this.place(zn(-4,15,I),c*zn(13,10,I),zn(2,4.5,I),u),n>1.35&&this.place(14,c*3,3.6,u),d=n<1.15?0:Math.PI,x=n<1.35?3.4:2.9,e.trail=1-Te(1,1.6,n),e.headTo.copy(this.P).addScaledVector(this.nose,10).addScaledVector(gi,.8+f),e.headTo.lerp(this.place(8.5,c*1.5,1),Te(1.5,2.3,n)),v*=Te(1.2,2.2,n),S=-c*.9*Te(.9,1.5,n)*(1-Te(1.9,2.6,n))+S*Te(2,2.6,n),n>2.35&&(this.state="facing",this.clock=0,this.pause=.35)}else if(this.state==="facing")this.place(13.5+h*.8,c*2.5+f*2.2,3.4+h*1.1,u),this.place(7.8+.4*h,f*1.7,.7+.5*h,e.headTo),n>this.pause&&(this.left>0?this.next():this.leave());else if(this.state==="dazed"){let I=this.knock;this.place(10.5,I*3,3.1,u),this.place(3.9+.2*h,I*.9*Math.cos(n*3.1)*Math.exp(-n*.5),-.15+.22*Math.sin(n*5),e.headTo),e.look.copy(this.place(1,I*5*Math.exp(-n),-1.6)),e.roll=I*.55*Math.cos(n*4)*Math.exp(-n*.6),e.bite=.42,p=.75,x=3,this.part.copy(this.at("head")),this.willBeat&&n>.3&&this.cutsNow<2&&n-(this.lastCut||0)>.4&&this.cut(),this.state==="dazed"&&n>qe.dazed&&(this.state="facing",this.clock=0,this.pause=.55)}else if(this.state==="striking"){let I=this.wind,L=n-I,F=Te(-.25,0,L),k=Te(.1,.5,L),G=I+(i.kind==="tail"?.6:.42);if(!this.growled&&L>-.72&&(this.growled=!0,this.say("strike",this.part)),i.kind==="bite"){let[X,U,V]=i.from,W=Te(0,I-.3,n);this.place(X+5.2-3.4*F*(1-k),U*.85,V<0?V-.6:V*.8+2.5,u),x=zn(4.5,8,F),this.place(X+W*1.3,U*(1+.12*W),V*(1+.1*W)+.35*Math.sin(n*9)*(1-F),e.headTo);let J=this._d||=new ee;J.copy(this.F).addScaledVector(this.R,U*.055).addScaledVector(gi,V*.055-.03).normalize(),this.hit.copy(this.eyes).addScaledVector(J,2.75),e.headTo.lerp(this.hit,F*(1-k)),e.snap=L>-.25&&L<.2?1:.15,e.bite=L<-.02?zn(.2,1,Te(I*.25,I-.15,n)):L<.3?0:.12,m=.55*W*(1-F),e.roll=i.spin?F*Math.PI*2*(1-k):.12*U*.2*W,this.part.copy(this.at("head")),v=V>3?1:V<0?-.3:.55}else if(i.kind==="claw"){let X=i.side,U=Te(.05,I-.45,n)*(1-Te(.15,.6,L)),V=e.hand[X>0?0:1],W=Te(-.26,.22,L);this.place(zn(13,5.2,U),X*zn(2.5,2.3,U),zn(3.4,.9,U),u),x=5.5,g=.3*U,m=.8*U,this.place(zn(7.8,6.6,U),-X*2.4,zn(.7,3.1,U),e.headTo),e.bite=.55*U;let J=V.p;L<0?(this.place(4,X*3.7,2.1,J),J.lerp(this.hit.copy(this.eyes).addScaledVector(this.F,1.9).addScaledVector(this.R,X*.2),Te(-.24,0,L))):J.copy(this.eyes).addScaledVector(this.F,1.9+1.2*W).addScaledVector(this.R,X*.2).lerp(this.place(2.6,-X*3.6,-2.2),Te(0,.24,L)),V.w=Te(.15,.55,n)*(1-Te(.3,.42,L)),V.dir.copy(this.F).multiplyScalar(-.5).addScaledVector(gi,-.55).addScaledVector(this.R,-X*.55).normalize(),V.up.copy(this.R).multiplyScalar(X).addScaledVector(this.F,.4).normalize(),this.part.copy(this.at(X>0?"haL":"haR"))}else if(i.kind==="tail"){let X=i.side;d=L<.25?0:Math.PI,this.place(25,-X*5,5,u),x=3.4,e.tail.w=Te(.25,.95,n)*(1-Te(.25,.6,L));let U=e.tail.p;L<0?(this.place(9.5,X*12,4.5,U),U.lerp(this.hit.copy(this.eyes).addScaledVector(this.F,2.5),Te(-.36,0,L))):U.copy(this.eyes).addScaledVector(this.F,2.5).lerp(this.place(7,-X*11,-2),Te(0,.34,L)),this.place(21,-X*1,8.5,e.headTo),v=.1,S=X*.7*(1-F),this.part.copy(this.at("s70")),e.bite=.4}else{let[X,U,V]=i.from;if(this.place(X+5.5,c*1.5,V+3,u),this.place(X+1.8*Te(0,I-.35,n)*(1-F),U,V+1.4*Te(0,I-.35,n)*(1-F),e.headTo),e.bite=L>-.3&&L<.5?1:.25,m=1,p=.5,this.part.copy(this.at("head")),L>-.18&&L<.32){if(this.puffWait-=t,this.puffWait<=0){this.puffWait=.035;let W=this.body.face.clone();this.addPuff(this.part.clone().addScaledVector(W,2),W.multiplyScalar(16).add(new ee().randomDirection().multiplyScalar(5)),.8,.7,4.2,.5,[1,1,1.03],r.clone())}e.roll=.05*Math.sin(n*60)}}this.willBeat&&L>-.3&&L<0&&!this.landedHit?this.beat():L>qe.late&&!this.landedHit&&(this.landedHit=!0,this.caught++,this.say("land",this.part,.9,1.3),this.say("snap",this.part),this.hurt?.(Math.round(i.hurt*(1+.1*Math.max(0,this.fightsNow-2))),this.part,i.name),this.burst(this.part,4)),this.state==="striking"&&n>G&&(this.state="facing",this.clock=0,this.pause=i.kind==="tail"?1.1:.6)}else this.state==="leaving"&&(d=0,this.place(zn(14,34,Te(0,1.4,n)),c*zn(4,22,Te(0,1.4,n)),zn(4,16,Te(0,1.4,n)),u),x=2.6,e.headTo.copy(this.P).addScaledVector(this.nose,10.5).addScaledVector(gi,1),e.look.copy(this.P).addScaledVector(this.nose,40),v=0,p=1,n>1.5&&(this.state="hunting",this.mind="fly",this.mindFor=0,this.spot="ahead",this.spotFor=0,this.spotTime=5,this.path.length=0,this.away=0));this.state!=="leaving"&&this.caveSoon(this.state==="striking"||this.state==="dazed"?3:24)&&this.leave();let _=Math.ceil(t/.012),b=t/_,w=this.rel,y=this.relV,M=u.sub(o);for(let I=0;I<_;I++)y.addScaledVector(this._w||=new ee,0),y.x+=(M.x-w.x)*x*x*b,y.y+=(M.y-w.y)*x*x*b,y.z+=(M.z-w.z)*x*x*b,y.multiplyScalar(Math.exp(-1.5*x*b)),w.addScaledVector(y,b),this.turnV+=((d-.4*(d?1:0))*c-this.turnNow)*22*b,this.turnV*=Math.exp(-7.2*b),this.turnNow+=this.turnV*b;let E=Math.cos(this.body.beat)*.45*this.body.effort;this.P.copy(o).add(w),this.P.y+=E,this.V.copy(r).add(y);let T=Math.cos(this.turnNow),C=Math.sin(this.turnNow);this.nose.copy(this.F).multiplyScalar(T).addScaledVector(this.R,C),this.nose.y=g+si(y.y*.02,-.3,.3),this.nose.normalize();let P=new ee().copy(y).addScaledVector(this.nose,-y.dot(this.nose));this.top.lerp(P.multiplyScalar(.035).add(gi).normalize(),1-Math.exp(-5*t)).normalize(),e.effort=p,e.raise=m,e.curl=v,e.bend=S}roam(t){let e=this.D,n=this.V.length(),i=this.mind==="run",r=this.mind==="leap",o=Math.sin(nn.value*1.1);e.trail=Math.min(1,e.trail+t*1.4),e.snap=0,e.roll=0,e.tail.w=Math.max(0,e.tail.w-t*2);for(let c of e.hand)c.w=Math.max(0,c.w-t*4);e.curl=e.bend=0,e.raise=0,e.legs=i?"run":"air",e.fold=i?.92:r?.45:0,e.effort=i?.1:r?.3:si(.22+(this.work||0)/46+Math.max(0,this.V.y)*.03,.22,1),e.side=i?.1:.21,e.lift=i?.17:.18,e.rate=i?2*Math.PI/si(9.5/Math.max(8,n),.34,.85):2.2+n*.05;let a=this.eyes.clone().sub(this.P),l=a.length();if(e.headTo.copy(this.P).addScaledVector(this.nose,10.6).addScaledVector(this.top,1.1+.5*o+(i?.35*Math.sin(this.body.gait*2*Math.PI):0)),l<85?(a.addScaledVector(this.nose,-a.dot(this.nose)),e.headTo.addScaledVector(a,Math.min(1,3.6/Math.max(.1,a.length()))),e.look.copy(this.eyes),this.eyes.clone().sub(e.headTo).dot(this.nose)<-6&&e.look.copy(this.P).addScaledVector(this.nose,30).addScaledVector(a,.8)):e.look.copy(this.P).addScaledVector(this.nose,60),r){let c=this.mindFor/this.leapTime;for(let u of[0,1]){let f=e.hand[u];f.w=Te(.55,.8,c)*.8,f.p.copy(this.aim).addScaledVector(this.aimTop,-2.3).addScaledVector(this.nose,1).addScaledVector(new ee().crossVectors(this.nose,this.top),u?1.5:-1.5),f.dir.copy(this.nose).addScaledVector(this.top,-.5).normalize(),f.up.copy(this.top)}}e.bite=this.out?.3:.05}addPuff(t,e,n,i,r,o,a,l){let c=this.puff[this.nextPuff];this.nextPuff=(this.nextPuff+1)%this.puff.length,c.at.copy(t),c.go.copy(e),l?c.withYou.copy(l):c.withYou.set(0,0,0),Object.assign(c,{age:0,life:n,small:i,big:r,thick:o,tint:a,spin:Math.random()})}addStones(t,e,n,i){for(let r=0;r<n;r++){let o=this.stone[this.nextStone];this.nextStone=(this.nextStone+1)%this.stone.length;let a=$n(.1,.42);o.size.set(a,a*$n(.6,1.1),a*$n(.6,1)),o.at.copy(t).add(new ee().randomDirection().multiplyScalar(1.4)),o.go.randomDirection().multiplyScalar(.9).add(e).normalize().multiplyScalar(i*$n(.3,1)),o.spin.randomDirection().multiplyScalar($n(1.5,7)),o.age=0}}thump(t,e,n){let i=t.distanceTo(this.eyes);this.say(n>.85?"land":"stomp",t,.55+.45*n,n>.85?1:1.1-.2*n),n>.85&&this.say("rubble",t,.7);let r=(1-si(i/45,0,1))**2*(.35+.6*n);if(r>.05&&this.rig.pulse(2,r),i>110)return;let o=new ee().crossVectors(e,new ee().randomDirection()).normalize(),a=n>.6?6:2;for(let l=0;l<a;l++){let c=o.clone().applyAxisAngle(e,l*2*Math.PI/a);this.addPuff(t.clone().addScaledVector(c,.9).addScaledVector(e,.5),c.multiplyScalar(5.2*n).addScaledVector(e,1.3),1.1+.7*n,1.3+1.3*n,3+4.2*n,.5,[.62,.53,.43])}n>.6&&this.addStones(t.clone().addScaledVector(e,.3),e,n>.85?8:4,9)}senses(t){let e=this.at("head"),n=this.body.face.clone(),i=e.clone().addScaledVector(n,1.6),r=this.busy;this.breath-=t*(this.close||r?1.15:.85),this.breath<=0&&(this.out=!this.out,this.breath=this.out?1.8:1.2,this.gap<60&&this.say(this.out?"breathout":"breathin",i,this.out?1:.6,.95),this.out&&this.gap<13&&this.rig.pulse(2,.28*(1-this.gap/13)+.08)),this.state!=="striking"&&(this.puffWait-=t,this.out&&this.breath>.7&&this.puffWait<=0&&this.gap<50&&(this.puffWait=.13,this.addPuff(i,n.multiplyScalar(r?5:11.5).add(new ee().randomDirection().multiplyScalar(1.9)),1.3,.4,1.9,.38,[1,1,1.02],this.rig.V.clone().multiplyScalar(.96))));let o=Math.floor(this.body.beat/(2*Math.PI)+.25);o!==this.lastBeat&&(this.lastBeat=o,this.body.fold<.5&&this.body.effort>.3&&this.gap<90&&this.say("wingbeat",this.at("s22"),.45+.5*this.body.effort));for(let a=0;a<4;a++)this.body.landed(a)&&this.state==="hunting"&&(this.footfalls++,this.thump(this.at(["haL","haR","toL","toR"][a]).addScaledVector(this.top,-.3),this.top,a<2?.5:.4));this.smash-=t,["head","s20","s42","s60"].forEach((a,l)=>{let c=this.at(a),u=this.was[l],f=c.clone().sub(u),h=f.length();if(this.smash<=0&&h>.05&&h<9&&this.gap<70){let d=this.w.ray(u,f.divideScalar(h),h);if(d&&!d.rock.kind.cave){this.smash=.28,this.say("rubble",d.point,.8),this.addStones(d.point,d.normal,5,10);for(let g=0;g<3;g++)this.addPuff(d.point,d.normal.clone().multiplyScalar(4).add(new ee().randomDirection().multiplyScalar(3)),1.1,1,4,.5,[.62,.53,.43])}}u.copy(c)}),this.sound.song?.(this.close||r?.35:.7,i)}drift(t){let e=this.puffs.geometry.attributes,n=e.at.array,i=e.tint.array,r=0;for(let u of this.puff){if(u.age>=u.life)continue;u.age+=t,u.go.multiplyScalar(Math.exp(-1.6*t)),u.at.addScaledVector(u.go,t).addScaledVector(u.withYou,t);let f=u.at.clone().sub(this.eyes),h=f.length();h<1.2&&u.at.copy(this.eyes).addScaledVector(f.divideScalar(h||1),1.2);let d=si(u.age/u.life,0,1),g=u.thick*Te(0,.12,d)*(1-d)*Te(1.2,4.5,h);n.set([u.at.x,u.at.y,u.at.z,zn(u.small,u.big,Math.sqrt(d))],r*4),i.set([...u.tint,Math.floor(u.spin*50)+Math.min(.98,g)],r*4),r++}this.puffs.geometry.instanceCount=r,this.puffs.visible=r>0,e.at.needsUpdate=e.tint.needsUpdate=r>0;let o=0,a=new wt,l=new nx,c=new ci;for(let u of this.stone)u.age>3||(u.age+=t,u.go.y-=9.8*t,u.at.addScaledVector(u.go,t),this.stones.setMatrixAt(o++,a.compose(u.at,l.setFromEuler(c.set(u.spin.x*u.age,u.spin.y*u.age,u.spin.z*u.age)),u.size)));this.stones.count=o,this.stones.visible=o>0,o&&(this.stones.instanceMatrix.needsUpdate=!0)}update(t,{rig:e,world:n,eyes:i,running:r,hurt:o,win:a,heal:l}){if(!this.ready||t<=0)return;if(this.rig=e,this.w=n,this.hurt=o,this.win=a,this.heal=l,this.eyes.copy(i),!this.on||!r){this.drift(t),this.ring.visible=!1,!this.on&&this.shown&&this.reset();return}this.startX===null&&(this.startX=i.x);let c=i.x-this.startX,u=e.V,f=u.length()>3?u.clone().normalize():this.travel.clone();if(f.y=si(f.y,-.25,.25),f.x<.2&&f.set(1,0,0),this.travel.lerp(f.normalize(),Math.min(1,t*1.2)).normalize(),this.clock+=t,this.state==="waiting")if(c>7)Object.assign(this,{close:!0,closeFor:0,calm:0,sinceStumble:0,slow:0,landed:0,rest:qe.first,yourSpeed:15,stumbles:0,spot:"behind",spotFor:0,spotTime:3,side:0,high:0,lookAgain:.5,feel:0,bend:null,hidden:0,breath:.2,out:!1,puffWait:0,beatT:0,work:0,away:0}),this.appear(42+np,14,u.clone().addScaledVector(this.travel,17)),this.state="hunting",this.clock=0,this.shown=!0,this.say("roar",this.P);else{this.drift(t);return}this.state==="hunting"&&(this.think(t),this.hunt(t)),this.state==="hunting"?this.roam(t):this.battle(t);let h=this.path;if(!h.length)for(let m=0;m<112;m++)h.push(this.P.clone().addScaledVector(this.nose,-ip*m));let d=0;for(;this.P.distanceTo(h[0])>ip&&d++<130;){let m=h.pop();m.copy(this.P).sub(h[0]).normalize().multiplyScalar(ip).add(h[0]),h.unshift(m)}if(this.body.update(t,this.D),ri.uAt.value.copy(this.P),this.gap=this.at("head").distanceTo(i),this.nearest=Math.min(this.nearest,this.gap),this.senses(t),this.drift(t),ri.uWind.value.copy(u).sub(this.V).multiplyScalar(.01).addScaledVector(this.V,-.022).clampLength(0,1.1),ri.uPain.value*=Math.exp(-11*t),this.state==="hunting"&&this.gap<20){let m=1-this.gap/20;this.beatT-=t,this.beatT<=0&&(this.beatT=zn(1.1,.5,m),e.pulse(2,.08+.16*m))}let g=this.state==="dazed",x=this.state==="striking"&&!this.landedHit&&this.until()>-qe.late||g,p=this.ring;if(p.visible=x,ri.uFill.value=this.gap<45?1:0,x){let m=this.part,v=this.open(),S=p.material.uniforms,_=g?1:si(this.clock/Math.max(.1,this.wind-qe.open),0,1);S.uK.value=_,S.uOpen.value=v?1:0,S.uC.value.set(1,v?.95:.1,v?.88:.04),p.position.copy(m).lerp(i,.12),p.scale.setScalar((3.6+.1*m.distanceTo(i))*(g?1+.08*Math.sin(this.clock*14):1)),ri.uLamp.value.copy(m).add(i.clone().sub(m).normalize().multiplyScalar(1.5)),ri.uLampC.value.set(...v?[.34,.33,.31]:[1.1,.08,.03]).multiplyScalar(si(this.clock/.4,0,1))}else ri.uLampC.value.setScalar(0)}show(t,e){if(!this.ready)return;if(!this.shown){for(let r of this.meshes)r.visible=!1;return}this.ring.quaternion.copy(e);let n=this._s||=new Tn,i=!1;for(let[r,o]of[["head",5],["s20",9],["s34",11],["s52",11],["s68",8],["m2L",10],["m2R",10]])if(this.at(r,n.center),n.radius=o,t.intersectsSphere(n)){i=!0;break}for(let r of this.meshes)r.visible=i}test(t){this.forced=ix.find(e=>e.name===t||e.kind===t),this.rest=0}report(){return{state:this.state,mind:this.mind,gap:+this.gap.toFixed(1),stumbles:this.stumbles,fights:this.fights,beaten:this.beaten,cuts:this.cuts,caught:this.caught,landings:this.landings,footfalls:this.footfalls,nearest:+this.nearest.toFixed(2),last:this.note.slice(-4)}}};var oh=class{async load(t){try{this.raw=await(await fetch(t)).arrayBuffer()}catch{this.raw=null}}async start(){if(this.c){this.c.resume();return}let t=this.c=new(window.AudioContext||window.webkitAudioContext);this.out=t.createGain(),this.out.gain.value=.8,this.out.connect(t.destination);let e=t.createBuffer(1,t.sampleRate*2,t.sampleRate),n=e.getChannelData(0);for(let o=0;o<n.length;o++)n[o]=Math.random()*2-1;this.noise=e;let i=(o,a,l)=>{let c=t.createBufferSource();c.buffer=o,c.loop=!0;let u=t.createBiquadFilter();u.type=a,u.frequency.value=l;let f=t.createGain();return f.gain.value=0,c.connect(u).connect(f).connect(this.out),c.start(),{s:c,b:u,g:f}};this.gasS=i(e,"bandpass",2600);let r=e;if(this.raw)try{r=await t.decodeAudioData(this.raw)}catch{}this.wind=i(r,"lowpass",900),this.deep=i(e,"lowpass",85),this.rope=i(e,"bandpass",340),this.rope.b.Q.value=9}air(t,e,n=1){if(!this.wind)return;let i=this.c.currentTime,r=Math.min(1,t/32);this.wind.g.gain.setTargetAtTime(.1+r*r*1.1,i,.12),this.wind.b.frequency.setTargetAtTime(500+r*5200,i,.12),this.wind.s.playbackRate.setTargetAtTime(.85+r*.5,i,.2),this.gasS.g.gain.setTargetAtTime(e?.22:0,i,.04);let o=Math.max(0,Math.min(1,(n-1.1)/4));this.deep.g.gain.setTargetAtTime(o*1.9,i,.06),this.rope.g.gain.setTargetAtTime(o*o*.55,i,.05),this.rope.b.frequency.setTargetAtTime(230+o*260,i,.08)}place(t,e){if(!this.wind)return;if(!this.low){let i=this.c,r=(o,a,l)=>{let c=i.createBufferSource();c.buffer=this.noise,c.loop=!0;let u=i.createBiquadFilter();u.type=o,u.frequency.value=a,u.Q.value=l;let f=i.createGain();return f.gain.value=0,c.connect(u).connect(f).connect(this.out),c.start(),{b:u,g:f}};this.low=r("lowpass",58,3),this.hiss=r("bandpass",3400,.7)}let n=this.c.currentTime;this.low.g.gain.setTargetAtTime(e*1.5*(.7+.3*Math.sin(n*1.7)*Math.sin(n*.6)),n,.3),this.hiss.g.gain.setTargetAtTime(t*.045,n,.4)}burn(){this.burst("highpass",5200,1400,.7,.6),this.tone(90,40,.3,.6)}burst(t,e,n,i,r,o=1){if(!this.c)return;let a=this.c,l=a.currentTime,c=a.createBufferSource();c.buffer=this.noise;let u=a.createBiquadFilter();u.type=t,u.Q.value=o,u.frequency.setValueAtTime(e,l),u.frequency.exponentialRampToValueAtTime(n,l+i);let f=a.createGain();f.gain.setValueAtTime(r,l),f.gain.exponentialRampToValueAtTime(.001,l+i),c.connect(u).connect(f).connect(this.out),c.start(l,Math.random()),c.stop(l+i)}tone(t,e,n,i,r="sine"){if(!this.c)return;let o=this.c,a=o.currentTime,l=o.createOscillator(),c=o.createGain();l.type=r,l.frequency.setValueAtTime(t,a),l.frequency.exponentialRampToValueAtTime(e,a+n),c.gain.setValueAtTime(i,a),c.gain.exponentialRampToValueAtTime(.001,a+n),l.connect(c).connect(this.out),l.start(a),l.stop(a+n)}fire(){this.burst("bandpass",900,4200,.22,.7,.8),this.tone(180,60,.12,.5,"triangle")}bite(){this.tone(1900,1500,.18,.16,"square"),this.burst("highpass",2500,900,.1,.6),this.tone(120,50,.16,.6)}miss(){this.tone(320,200,.09,.18,"triangle")}fling(){this.burst("bandpass",500,2200,.4,.5,.6)}snap(t){if(this.noise){for(let e=0;e<2+t*3;e++)setTimeout(()=>this.burst("bandpass",1500+Math.random()*2200,700,.045,.5*t,1.2),e*(22+Math.random()*40));this.burst("highpass",3200,1500,.45,.16*t)}}thud(t){this.tone(95,38,.25,t),this.burst("lowpass",700,120,.2,t*.8)}can(){this.tone(660,1320,.16,.22),this.tone(990,1980,.3,.14),this.burst("highpass",5e3,1500,.4,.25)}ear(t,e){this.eye=t,this.inv=e.clone().invert()}async clip(t){if(this.clips||={},!(t in this.clips)){this.clips[t]=null;try{this.clips[t]=await this.c.decodeAudioData(await(await fetch(`a/${t}.mp3`)).arrayBuffer())}catch{}}return this.clips[t]}ready(t){if(this.c)for(let e of t)this.clip(e)}spot(t){let e=this.c,n=e.createPanner(),i=e.createBiquadFilter();n.panningModel="HRTF",n.distanceModel="inverse",n.refDistance=8,n.maxDistance=400,i.type="lowpass",i.connect(n).connect(this.out);let r={f:i,p:n,move:l=>{let c=l.clone().sub(this.eye),u=c.length();c.applyQuaternion(this.inv);let f=e.currentTime;n.positionX.setTargetAtTime(c.x,f,.03),n.positionY.setTargetAtTime(c.y,f,.03),n.positionZ.setTargetAtTime(c.z,f,.03),i.frequency.setTargetAtTime(Math.max(700,16e3/(1+u/22)),f,.05)}},o=t.clone().sub(this.eye),a=o.length();return o.applyQuaternion(this.inv),n.positionX.value=o.x,n.positionY.value=o.y,n.positionZ.value=o.z,i.frequency.value=Math.max(700,16e3/(1+a/22)),r}from(t,e,n=1,i=1){if(!this.c||!this.eye||this.c.state!=="running")return;let r=this.clips?.[t];if(r===void 0){this.clip(t);return}if(!r||(this.busy||0)>9)return;let o=this.c.createBufferSource(),a=this.c.createGain(),l=this.spot(e);o.buffer=r,o.playbackRate.value=i,a.gain.value=n*1.3,o.connect(a).connect(l.f),this.busy=(this.busy||0)+1,o.onended=()=>{this.busy--,l.p.disconnect()},o.start()}song(t,e){if(!(!this.c||!this.eye)){if(!this.songS){let n=this.clips?.hs_song;if(n===void 0){this.clip("hs_song");return}if(!n||!e)return;let i=this.c.createBufferSource(),r=this.c.createGain(),o=this.spot(e);i.buffer=n,i.loop=!0,r.gain.value=0,i.connect(r).connect(o.f),i.start(),this.songS={g:r,o}}this.songS.g.gain.setTargetAtTime(t,this.c.currentTime,.4),e&&this.songS.o.move(e)}}};var xb={8:wo,6:bo,4:Mo},Ts=null,Es={kind:"?",waiting:0,bytes:0};function rx(s){return s.colorSpace=Kn,s.flipY=!1,s.anisotropy=2,s.wrapS=s.wrapT=vn,s.needsUpdate=!0,s}function ox(s){let t=new DataView(s);if(t.getUint32(0)!==1196709937)throw new Error("not a GTX file");let e=t.getUint16(4,!0),n=t.getUint16(6,!0),i=t.getUint8(8),r=t.getUint8(9),o=[12,13,14,15].map(u=>t.getUint8(u)),a=[],l=16;for(let u=0;u<i;u++){let f=t.getUint32(l,!0);a.push({data:new Uint8Array(s,l+4,f),width:Math.max(1,e>>u),height:Math.max(1,n>>u)}),l+=4+f}let c=new Ma(a,e,n,xb[r],Fn);return rx(c),c.minFilter=ni,c.magFilter=cn,c.generateMipmaps=!1,c.userData.mid=o,c}function ax(s,t){let e=s.xr.enabled;s.xr.enabled=!1;let n=new Wn(1,1),i=new Os,r=new mr,o=new de(new un(2,2),new ue({uniforms:{t:{value:t}},vertexShader:"void main(){ gl_Position = vec4(position.xy, 0., 1.); }",fragmentShader:"uniform sampler2D t; void main(){ gl_FragColor = textureLod(t, vec2(.5), 20.); }",depthTest:!1}));o.frustumCulled=!1,i.add(o);let a=s.getRenderTarget();s.setRenderTarget(n),s.render(i,r);let l=new Uint8Array(4);return s.readRenderTargetPixels(n,0,0,1,1,l),s.setRenderTarget(a),s.xr.enabled=e,n.dispose(),o.geometry.dispose(),o.material.dispose(),t.userData.mid.every((c,u)=>Math.abs(c-l[u])<40)}var lx=async s=>{let t=await fetch(s);if(!t.ok)throw new Error(s+" "+t.status);return t.arrayBuffer()},sx=s=>new Promise((t,e)=>new vr().setOptions({premultiplyAlpha:"none",colorSpaceConversion:"none"}).load(s,n=>t(rx(new $e(n))),void 0,e)),qo=[],sp=!1;async function yb(s){if(!sp){for(sp=!0;qo.length;){let t=qo.shift();try{await t()}catch(e){console.warn("picture: "+e.message)}await new Promise(e=>setTimeout(e,30)),Es.waiting=qo.length}sp=!1}}var rp=!1;async function cx(s){if(Ts=!!s.extensions.get("WEBGL_compressed_texture_astc"),Es.kind=Ts?"ASTC":"webp",Ts)try{let t=ox(await lx("a/probe.gtx"));if(s.initTexture(t),!ax(s,t))throw new Error("came out wrong");rp=!0,t.dispose()}catch(t){Ts=!1,Es.kind="webp ("+t.message+")"}}async function Yo(s,t){let e=await fetch(`a/${t}.glb.gz`);if(!e.ok)throw new Error(t+" "+e.status);let n=await e.arrayBuffer();return new Uint8Array(n,0,2)[0]===31&&(n=await new Response(new Blob([n]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer()),new Promise((i,r)=>s.parse(n,"",i,r))}function Ko(s,t,{small:e=!1}={}){let n={value:null};Ts===null&&(Ts=!!s.extensions.get("WEBGL_compressed_texture_astc"),Es.kind=Ts?"ASTC":"webp");let i=async()=>{if(Ts)try{let o=await lx(`a/${t}.gtx`),a=ox(o);if(s.initTexture(a),!rp){if(!ax(s,a))throw new Error("came out wrong");rp=!0}n.value=a,Es.bytes+=o.byteLength;return}catch(o){Ts=!1,Es.kind="webp ("+o.message+")"}let r=await sx(`a/${t}.webp`);s.initTexture(r),n.value=r};return e?(n.ready=sx(`a/${t}s.webp`).then(r=>{n.value||=r}),i.rank=/^bible/.test(t)?0:/^(arms|blade)/.test(t)?1:/^(crag|hang).*_c/.test(t)?2:/^arch/.test(t)?3:/^twist/.test(t)?4:5,qo.push(i),qo.sort((r,o)=>r.rank-o.rank),Es.waiting=qo.length):n.ready=i(),n}var ux=s=>yb(s);var hx={wrist:[-.0522,.0566,.0335],back:[-.9587,-.2772,.0636],fore:[-.1843,.7759,.6033]};var Wt=D,Ti=new Wt(0,1,0),js=0,As=1,Pr=2,ah=3,Rs=4,fx=5,lh={bark:[3,28,10,90,.36,.66],rubber:[3,28,8,90,.34,.6],honey:[3,28,8,90,.36,.62],ahue:[1,75,2,420,.9,1.05],loom:[5,24,16,130,.75,1.15],mangrove:[4,26,12,130,.7,1.05],vanilla:[3,24,8,110,.5,.8],cacao:[5,26,16,130,.55,1],tea:[7,18,22,90,.9,1.5],kava:[6,18,22,90,.8,1.25],moon:[10,20,26,90,.9,1.5],marigold:[14,11,40,46,1.5,2.4],cactus:[7,24,26,150,.75,1.35],cactusN:[7,24,26,150,.75,1.35],agaveA:[9,20,26,100,.9,1.6],agaveB:[9,20,26,100,.9,1.6],ohia:[5,30,16,200,.8,1.25],bone:[5,30,16,200,.8,1.5]},gl={basalt:[18,220,.6,1.3],column:[10,200,.8,1.5],gate:[4,260,.9,1.4],icicle:[34,110,.7,1.9],crystal:[30,100,.6,1.8],salt:[36,48,.6,1.3]},Cs={bark:1,rubber:1,honey:1,ahue:1},dx=130,px=110,mx=230,_b=[0,0,0,0],Sb=[0,0,0],op=new wt,gx=s=>{op.fromArray(s.m);let t=op.elements;return t[3]=t[7]=t[11]=0,op},Mb={twist0:[[-20,4,1],[7.5,9.8,1.7]],arch0:[[1.5,8,0]]},bb=(s,t)=>{let e=1e9;for(let n=0;n+1<s.length;n++){let i=s[n],r=s[n+1],o=r.x-i.x,a=r.z-i.z,l=Math.min(1,Math.max(0,((t.x-i.x)*o+(t.z-i.z)*a)/(o*o+a*a||1)));e=Math.min(e,Math.hypot(t.x-i.x-o*l,t.z-i.z-a*l))}return e},ch=class{constructor(t,e,n){Object.assign(this,{scene:t,gl:e,tex:n,puffs:new Map,rocks:new Map,sets:{},r:Jd(99),again:0,bursts:[],quality:1,todo:[],near:[],posts:[],trees:[]})}async load(t,e){let n=fetch("a/bible.json").then(C=>C.json()),[i,r,o,a,l,c,u]=await Promise.all([...["bible","hotplants","props","blade","arms"].map(C=>Yo(this.gl,C)),this.tex("a/falls.webp",{wrapS:vn,wrapT:vn}),n]),f=C=>{C.scene.updateMatrixWorld(!0);let P={};return C.scene.traverse(I=>{I.isMesh&&(P[I.name]=I.geometry.clone().applyMatrix4(I.matrixWorld))}),P},h=this.G=f(i),d=f(r),g=f(o);for(let C of Object.values(d)){let P=C.attributes.position,I=C.attributes.color,L=new Float32Array(P.count*3),F=new Float32Array(P.count*4),k=new Wt,G=new Wt;C.computeBoundingBox(),C.boundingBox.getCenter(G),G.y*=.8;for(let X=0;X<P.count;X++){k.fromBufferAttribute(P,X).sub(G).normalize(),k.y+=.35,k.normalize().toArray(L,X*3);for(let U=0;U<3;U++)F[X*4+U]=Math.min(1,I.getComponent(X,U)*1.15)}C.setAttribute("normal",new Ge(L,3)),C.setAttribute("color",new Ge(F,4))}let x=e(t,"bible_c",{small:!0}),p=e(t,"ohia_c",{small:!0});await Promise.all([x.ready,p.ready]),this.paint=x;let m=Cr(x),v=Cr(x,{leaf:!0}),S=Cr(x,{leaf:!0});S.defines.HOLES=1;let _=Cr(p,{leaf:!0,sway:.6}),b=Cr(x,{leaf:!0,card:!0,sway:0}),w=Cr(x,{leaf:!0,sway:0}),y=(C,P,I,L=0)=>{let F=new fi(C,P,I);return F.frustumCulled=!1,F.count=0,F.visible=!1,F.renderOrder=L,this.scene.add(F),F},M=(C,P,I,L)=>this.sets[C]={list:P,max:I,seen:L,n:0,tris:P.reduce((F,k)=>F+k.geometry.index.count/3,0)};for(let[C,[P,,I,L]]of Object.entries(lh))for(let[F,k]of[["",P],["_far",I]]){let G=d[C+(F||"_near")];if(G){M(C+F,[y(G,_,k)],k,L);continue}let X=[];h[C+F]&&X.push(y(h[C+F],m,k));let U=h[C+F+"_L"];if(U){let V=Cs[C]&&!F,W=y(U,V?S:v,k,3);V&&(U.setAttribute("holeA",new Un(new Float32Array(k*4),4)),U.setAttribute("holeB",new Un(new Float32Array(k*3),3))),X.push(W)}M(C+F,X,k,L)}let E=U0();for(let[C,[P,I]]of Object.entries(gl))M(C,[y(g[C],E,P)],P,I);for(let[C,P]of Object.entries(u.cards)){let I=new Pe,L=P.size/2,[F,k,G]=P.uv,X=[],U=[],V=[];for(let W of[0,1]){let J=X.length/3;for(let[at,Z]of[[-1,0],[1,0],[1,2],[-1,2]])X.push(W?0:at*L,P.y+Z*L,W?at*L:0),U.push(F+G*(at+1)/2*.99+3e-4,1-(k+G*Z/2*.99+3e-4));V.push(J,J+1,J+2,J,J+2,J+3)}I.setAttribute("position",new jt(X,3)),I.setAttribute("uv",new jt(U,2)),I.setAttribute("normal",new jt(new Array(24).fill(0).map((W,J)=>J%3===1?1:0),3)),I.setAttribute("color",new jt(new Array(32).fill(0).map((W,J)=>J%4===3?0:1),4)),I.setIndex(V),M(C+"_card",[y(I,b,dx,3)],dx,460)}this.grassM=Y0(),M("grass",[y(ep(46,.015,.62,.16,11),this.grassM,px,2)],px,30),M("grass_far",[y(ep(13,.05,.66,.15,5),this.grassM,mx,2)],mx,85);for(let[C,P]of[["water",0],["lavafall",1],["sandfall",2]])M(C,[y(K0(P===0?2:1),Z0({value:c},P),12,56)],12,420);M("spray",[y(new un(1,1),J0(),40,57)],40,200),M("glow",[y(new un(1,1),G0(),110,57)],110,80),M("shade",[y(new un(2,2).rotateX(-Math.PI/2),k0(),50,5)],50,60);{let C=new un(1,1),P=C.clone().rotateY(Math.PI/2),I=C.clone(),L=F=>new Ge(new Float32Array([...C.attributes[F].array,...P.attributes[F].array]),F==="uv"?2:3);I.setAttribute("position",L("position")),I.setAttribute("uv",L("uv")),I.deleteAttribute("normal"),I.setIndex([...C.index.array,...[...C.index.array].map(F=>F+4)]),M("shaft",[y(I,X0(),8,58)],8,150)}for(let C of["glow","shade","shaft"])this.sets[C].plain=!0;this.bits={twig:{mesh:y(h.twig_L,w,26,3),list:[]},leaflet:{mesh:y(h.leaflet_L,w,70,3),list:[]}},this.trunk={},this.crown={};for(let C of Object.keys(lh)){let P=u[C];P&&(Cs[C]||C==="loom"||C==="vanilla"||C==="cactus"||C==="cactusN")&&(this.trunk[C]=P.trunk);let I=Cs[C]&&h[C+"_L"];if(I){let L=I.attributes.position,F=new Wt,k=new Wt,G=[];for(let X=0;X<L.count;X++)F.add(k.fromBufferAttribute(L,X));F.divideScalar(L.count);for(let X=0;X<L.count;X+=3)G.push(k.fromBufferAttribute(L,X).distanceTo(F));G.sort((X,U)=>X-U),this.crown[C]={c:F,r:G[G.length*.8|0]}}}this.trunk.ohia=[[0,.5,0,.22],[0,1.1,0,.2],[0,1.7,0,.18]],this.trunk.bone=[[0,.4,0,.2],[0,.9,0,.18]],this.trunk.cactusN=this.trunk.cactus=[[0,.4,0,.55],[0,1,0,.6],[0,1.6,0,.55]];let T=async C=>{let P=e(t,C+"_a",{small:!0}),I=e(t,C+"_b",{small:!0});return await Promise.all([P.ready,I.ready]),$0(P,I)};[this.steel,this.armM]=await Promise.all([T("blade"),T("arms")]),this.bladeGeo=Object.values(f(a))[0];{let C=this.bladeGeo.attributes.position,P=new Wt,I=new Wt;for(let L=0;L<C.count;L++)P.fromBufferAttribute(C,L),P.set(P.y,-P.x,P.z-.03),P.lengthSq()>I.lengthSq()&&I.copy(P);this.blade=I}this.armG={},l.scene.traverse(C=>{C.isMesh&&(this.armG[C.name]=C.geometry)}),this.solidGeo={ahue:h.ahue_far,column:g.column,gate:g.gate,basalt:g.basalt},await this.life(),this.puffM=F0(),this.puffG=new un(1,1)}async life(){let[t,e,n,i]=await Promise.all(["vael","vael_ring","lun","iskra"].map(u=>this.tex(`a/planet_${u}.webp`)));this.sky=new yn,this.scene.add(this.sky);let r=new fr(1,40,24),o=(u,f,h,d,g)=>{let x=new de(r,tp(u));return x.position.set(f,h,d).normalize().multiplyScalar(390),x.scale.setScalar(g),x.renderOrder=51,x.frustumCulled=!1,this.sky.add(x),x},a=o(t,.8,.52,.42,46);a.rotation.set(.3,.4,.38);let l=new de(new un(4.6,4.6),tp(e,!0));l.rotation.x=-1.28,l.renderOrder=52,l.frustumCulled=!1,a.add(l),o(n,.7,.62,-.52,13),o(i,.3,.55,.88,9);let c=new Pe;c.setAttribute("position",new jt([.25,0,0,-.25,0,.05,-.25,0,-.05,.1,.01,.04,-.1,.01,.04,-.02,.05,.4,-.02,.05,.4,-.1,.01,.04,-.16,.02,.74,.1,.01,.04,-.02,.05,.4,.06,.05,.4,.06,.05,.4,-.02,.05,.4,-.16,.02,.74,.1,.01,-.04,-.1,.01,-.04,-.02,.05,-.4,-.02,.05,-.4,-.1,.01,-.04,-.16,.02,-.74,.1,.01,-.04,-.02,.05,-.4,.06,.05,-.4,.06,.05,-.4,-.02,.05,-.4,-.16,.02,-.74],3)),this.birds=new fi(c,V0(),42),this.birds.frustumCulled=!1,this.scene.add(this.birds),this.flock=[];for(let u=0;u<3;u++)for(let f=0;f<14;f++)this.flock.push({f:u,a:f/14*1.5+this.r()*.3,r:16+this.r()*9,y:this.r()*6,s:1.1+this.r()*.7});{let u=new yr,f=new un(1,1);u.index=f.index,u.setAttribute("position",f.attributes.position);let h=new Float32Array(260*4);for(let d=0;d<h.length;d++)h[d]=this.r();u.setAttribute("seed",new Un(h,4)),u.instanceCount=260,this.motes=new de(u,W0()),this.motes.frustumCulled=!1,this.motes.renderOrder=59,this.scene.add(this.motes)}this.home=[new Wt(70,26,-30),new Wt(150,8,45),new Wt(230,30,10)],this.wind=new fi(new un(1,1),H0(),46),this.wind.frustumCulled=!1,this.wind.renderOrder=58,this.scene.add(this.wind),this.gust=Array.from({length:46},()=>({p:new Wt(1e6,0,0),l:2+this.r()*4}))}air(t,e){let n=Cn[t].mote,i=this.motes.material.uniforms;this.motes.visible=!!n&&e>.02,this.birds.visible=t!==Pr,n&&(i.vel.value.copy(n.vel),i.col.value.copy(n.col),i.size.value=n.size,i.streak.value=n.long,i.amount.value=e,this.motes.geometry.instanceCount=Math.round(260*Math.max(.4,this.quality)))}living(t,e,n,i){this.sky.position.copy(e);let r=new wt,o=new Re,a=new ci,l=new Wt,c=new Wt(1,1,1),u=n.V.length();for(let m of this.home)m.x<e.x-40&&(m.x+=260+this.r()*60,m.y=e.y+(this.r()-.3)*40,m.z=e.z+(this.r()-.5)*110);this.flock.forEach((m,v)=>{let S=this.home[m.f],_=m.a+i*(m.f%2?-.42:.42),b=m.f%2?-1:1;l.set(S.x+Math.cos(_)*m.r,S.y+m.y+Math.sin(i*.5+v)*1.2,S.z+Math.sin(_)*m.r),a.set(.35*b,-_-Math.PI/2*b,0,"YXZ"),this.birds.setMatrixAt(v,r.compose(l,o.setFromEuler(a),c.setScalar(m.s)))}),this.birds.instanceMatrix.needsUpdate=!0;let f=Math.min(1,Math.max(0,(u-15)/18));if(this.wind.material.uniforms.k.value=f,this.wind.visible=f>.01,!this.wind.visible)return;let h=n.V.clone().divideScalar(u),d=new Wt().crossVectors(h,Ti).normalize(),g=new Wt().crossVectors(d,h),x=new Wt,p=new Wt;this.gust.forEach((m,v)=>{if(l.copy(m.p).sub(e),l.dot(h)<-6||l.lengthSq()>2600){let S=this.r()*6.28,_=2.2+this.r()*8;m.p.copy(e).addScaledVector(h,10+this.r()*32).addScaledVector(d,Math.cos(S)*_).addScaledVector(g,Math.sin(S)*_)}l.copy(m.p).sub(e),x.copy(h),p.crossVectors(x,l).normalize().cross(x).normalize(),p.crossVectors(x,l).normalize(),r.makeBasis(x.clone().multiplyScalar(m.l),p.clone().multiplyScalar(.018),new Wt().crossVectors(x,p)).setPosition(m.p),this.wind.setMatrixAt(v,r)}),this.wind.instanceMatrix.needsUpdate=!0}arms(t,e,n,i,r){if(!this.armG)return;let o=this.T||={f:new Wt,sh:new Wt,w:new Wt,d:new Wt,e:new Wt,x:new Wt,y:new Wt,z:new Wt,q:new Re,m:new wt,yaw:null},a=.262,l=.275;o.f.set(0,0,-1).applyQuaternion(e);let c=Math.atan2(-o.f.x,-o.f.z);Math.abs(o.f.y)>.93&&o.yaw!==null&&(c=o.yaw),o.yaw===null&&(o.yaw=c);let u=c-o.yaw;u=Math.atan2(Math.sin(u),Math.cos(u)),o.yaw+=u*Math.min(1,i*7);let f=-Math.sin(o.yaw),h=-Math.cos(o.yaw),d=-h,g=f;for(let x of t){if(!x.gear)continue;let p=x.i?1:-1;if(!x.fist){let M=E=>{let T=new de(this.armG[E],this.armM);return T.frustumCulled=!1,T};x.fist=M("fist"),x.fist.scale.x=x.i?-1:1,x.gear.add(x.fist),x.fore=M("forearm"),x.up=M("upper"),this.scene.add(x.fore,x.up),x.fore.matrixAutoUpdate=x.up.matrixAutoUpdate=!1}x.gear.updateWorldMatrix(!0,!1);let m=x.gear.matrixWorld,v=hx;o.w.set(x.i?-v.wrist[0]:v.wrist[0],v.wrist[1],v.wrist[2]),o.w.applyMatrix4(m),o.sh.set(n.x+d*p*.185-f*.05,n.y-.235,n.z+g*p*.185-h*.05),o.d.copy(o.sh).sub(o.w);let S=o.d.length();S>a+l-.01&&(o.sh.copy(o.w).addScaledVector(o.d,(a+l-.01)/S),o.d.copy(o.sh).sub(o.w),S=a+l-.01),S=Math.max(S,.08),o.d.divideScalar(S);let _=(S*S+a*a-l*l)/(2*S),b=Math.sqrt(Math.max(0,a*a-_*_));o.e.set(d*p*.55-f*.25,-1,g*p*.55-h*.25),o.e.addScaledVector(o.d,-o.e.dot(o.d)).normalize().multiplyScalar(b).addScaledVector(o.d,_).add(o.w);let w=(M,E,T,C)=>{o.z.copy(T).sub(E).normalize(),o.y.copy(C).addScaledVector(o.z,-C.dot(o.z)),o.y.lengthSq()<.01&&o.y.set(0,1,0).addScaledVector(o.z,-o.z.y),o.y.normalize(),o.x.crossVectors(o.y,o.z),M.matrix.makeBasis(o.x,o.y,o.z),x.i&&(M.matrix.elements[0]*=-1,M.matrix.elements[1]*=-1,M.matrix.elements[2]*=-1),M.matrix.setPosition(E),M.matrixWorldNeedsUpdate=!0},y=(o.bk||=new Wt).set(x.i?-v.back[0]:v.back[0],v.back[1],v.back[2]).transformDirection(m);w(x.fore,o.w,o.e,y),w(x.up,o.e,o.sh,y),x.fore.visible=x.up.visible=r||!!x.demo}}gear(){let t=new yn,e=new de(this.bladeGeo,this.steel);return e.matrixAutoUpdate=!1,e.matrix.makeBasis(new Wt(0,-1,0),new Wt(1,0,0),new Wt(0,0,1)).setPosition(0,0,-.03),t.add(e),t}spots(t){if(t.spots)return t.spots;let e=t.vis||t.geo,n=e.attributes.position,i=e.index,r=[],o=[],a=[],l=new Wt,c=new Wt,u=new Wt,f=new Wt,h=this.r,d=new ye().setFromBufferAttribute(n),g=d.max.y-d.min.y,x=[],p=0;for(let M=0;M<i.count;M+=3)l.fromBufferAttribute(n,i.getX(M)),c.fromBufferAttribute(n,i.getX(M+1)),u.fromBufferAttribute(n,i.getX(M+2)),f.copy(c).sub(l).cross(u.clone().sub(l)),p+=f.length(),x.push(p);for(let M=0;M<(t.cave?1700:1e3);M++){let E=h()*p,T=0,C=x.length-1;for(;T<C;){let G=T+C>>1;x[G]<E?T=G+1:C=G}let P=T*3;l.fromBufferAttribute(n,i.getX(P)),c.fromBufferAttribute(n,i.getX(P+1)),u.fromBufferAttribute(n,i.getX(P+2)),f.copy(c).sub(l).cross(u.clone().sub(l)).normalize();let I=h(),L=h();I+L>1&&(I=1-I,L=1-L);let F=l.clone().addScaledVector(c.sub(l),I).addScaledVector(u.sub(l),L),k=(F.y-d.min.y)/g;f.y<-.4&&a.push({p:F.clone(),n:f.clone(),h:k}),f.y>.8?r.push({p:F,n:f.clone(),h:k}):(t.cave?f.y<-.55||k>.7&&Math.abs(f.y)<.5:k>.5&&f.y<.35)&&o.push({p:F.addScaledVector(f,.1),n:f.clone(),h:k})}let m=new ti(new Wt,Ti),v=M=>(m.origin.copy(M.p).addScaledVector(M.n,.15),!t.bvh.raycastFirst(m,pe)),S=new ti(new Wt,new Wt(0,-1,0)),_=(M,E)=>{let T=0;for(let C=0;C<6;C++){let P=C*1.047;S.origin.set(M.p.x+Math.cos(P)*E,M.p.y+1.2,M.p.z+Math.sin(P)*E);let I=t.bvh.raycastFirst(S,pe);I&&Math.abs(I.distance-1.2)<.7&&T++}return T},b=[],w=[];for(let M of r){if(M.h<.5||M.n.y<.84||!v(M))continue;let E=_(M,.9);E>=5?b.push(M):E>=2&&E<=4&&w.push(M)}let y=[];if(t.cave)for(let M of a){S.origin.copy(M.p),S.origin.y-=.2;let E=t.bvh.raycastFirst(S,pe);(!E||E.distance>4)&&y.push({p:M.p,n:M.n,h:M.h,L:E?E.distance+.3:26,open:!E})}return t.spots={top:r,side:o,flat:b,edge:w,under:a,drops:y}}dress(t){if(t.kind?.prop)return;let e=this.r,n=t.scale,i=[],r=[],o=new Re,a=new wt,l=new Re;t.things=i,t.lawn=r;let c=(U,V,W,J,at,Z,ut,dt=0)=>{let Et=new Float32Array(a.compose(V,W,new Wt(J,at,Z)).elements);Et[7]=dt;let rt={k:U,p:V,m:Et,size:ut,b:dt};return(U==="grass"?r:i).push(rt),rt};if(t.name==="ahue"){c("ahue",t.pos,o,n,n,n,30*n,Rs),this.rocks.set(t,t);return}let u=this.spots(t.kind),{top:f,side:h,flat:d,edge:g,under:x,drops:p}=u,m=!!t.kind.cave,v=Math.abs(t.pos.x)<5,S=U=>U[e()*U.length|0],_=U=>U.p.clone().multiplyScalar(n).add(t.pos),b=U=>this.biomeAt(U.p.x*n+t.pos.x),w=u.high||=f.filter(U=>U.h>.45),y=(U,V,W,J,at=e()*6.28,Z=0)=>{let ut=lh[U],[dt,Et]=ut?[ut[4],ut[5]]:gl[U]?[gl[U][2],gl[U][3]]:[1,1],rt=(dt+e()*(Et-dt))*J;o.setFromUnitVectors(Ti,Ti.clone().lerp(V.n,W).normalize()).multiply(l.setFromAxisAngle(Ti,at));let Rt=_(V);return Z&&Rt.addScaledVector(V.n,-Z*rt),c(U,Rt,o,rt,rt,rt,rt*(Cs[U]?14:5),b(V))},M=(U,V)=>y("shade",{p:U.p.clone().addScaledVector(U.n,.05/n),n:U.n},1,V),E=Math.min(1.15,.55+n*.32),T=U=>Math.atan2(-(U.p.z-t.kind.centre.z),U.p.x-t.kind.centre.x),C=(U,V,W)=>{let J=gl[U],at=(J[2]+e()*(J[3]-J[2]))*W,Z=_(V);Z.y-=.25*at,c(U,Z,o.identity(),at,at,at,at*5,b(V)),this.addSolid&&(t.extra||=[]).push(this.addSolid(U,Z,at))};if(t.scenery){let U=t.giant?Math.min(1.6,n*.14):1;for(let V=0,W=Math.min(t.giant?26:13,d.length*.6);V<W;V++){let J=S(d),at=b(J),Z=at===js?"bark":at===Rs?S(["rubber","honey"]):at===As?S(["cactus","bone"]):at===Pr?"ohia":null;Z&&(y(Z,J,.1,U*(Cs[Z]?.9:1.6),void 0,.01).only=Cs[Z]?"_card":"_far")}this.rocks.set(t,t);return}if(!v)for(let U=0,V=Math.min(7,Math.round(d.length/14+e()*2));U<V&&d.length;U++){let W=S(d),J=b(W),at=e();J===js?at<.62?(y("bark",W,.08,E,void 0,.01),M(W,3)):(y("loom",W,.1,E),M(W,1.6)):J===As?at<.38?(y("cactus",W,.06,E),M(W,1.3)):at<.56?(y("bone",W,.1,1),M(W,1.2)):at<.84?C("column",W,E):i.some(Z=>Z.k==="gate")||C("gate",W,E):J===Pr?at<.5?(y("ohia",W,.12,E),M(W,1.8)):C("basalt",W,E):J===ah?y("crystal",W,.3,1.5):J===Rs?(at<.36?y("rubber",W,.08,E,void 0,.01):at<.66?y("honey",W,.08,E,void 0,.01):at<.82?y("vanilla",W,.1,E):y("loom",W,.1,E),M(W,2.6)):(at<.6?y("cactusN",W,.06,E):y("kava",W,.1,E*1.4),M(W,1.3))}for(let U=0,V=g.length&&!v?Math.round(e()*3):0;U<V;U++){let W=S(g),J=b(W),at=T(W)+(e()-.5)*.7;J===js?y("loom",W,.15,E*.9,at):J===As?y("bone",W,.3,.9,at):J===Pr?y("ohia",W,.2,.85,at):J===Rs?y("mangrove",W,.15,E,at):J===fx&&y("kava",W,.3,1,at)}let P=m?[]:u.wall||=h.filter(U=>U.h>.55&&Math.abs(U.n.y)<.5);for(let U=0,V=P.length?1+e()*4:0;U<V;U++){let W=S(P),J=b(W);J===js||J===Rs&&e()<.3?y("tea",W,.55,1.1):J===As&&e()<.3&&y("agaveB",W,.6,.8)}for(let U=0,V=4+e()*6;U<V&&w.length;U++){let W=S(w),J=b(W);J===js?(y(e()<.5?"kava":"tea",W,.5,v?.7:.9),M(W,.9)):J===As?(y("salt",W,.7,1),y(e()<.5?"agaveA":"salt",S(w),.6,.8)):J===Pr?(y("agaveA",W,.5,1),y("agaveB",S(w),.5,.9)):J===ah?y("crystal",W,.8,.8):J===Rs?(y(e()<.6?"kava":"loom",W,.4,.9),M(W,.9)):(y("moon",W,.6,1.3),y("kava",S(w),.4,1))}if(w.length)for(let U=0,V=2+e()*9;U<V;U++){let W=S(w),J=b(W);(J===js||J===fx)&&y("marigold",W,.7,1)}for(let U=0;U<(m?20:8)&&f.length;U++){let V=S(f);Cn[b(V)].glow&&y("glow",V,0,1)}if(w.length)for(let U=0,V=Math.min(190,w.length*1.1*n*n*.6);U<V;U++){let W=S(w),J=b(W);if(J===Pr||J===ah||Math.sin(W.p.x*1.3+t.pos.x)+Math.sin(W.p.z*1.7)<(J===As?.8:-.9))continue;let at=(.8+e()*.7)*(J===Rs?1.1:J===As?.8:1);o.setFromUnitVectors(Ti,Ti.clone().lerp(W.n,.8).normalize()).multiply(l.setFromAxisAngle(Ti,e()*6.28)),c("grass",_(W),o,at*1.15,at,at*1.15,1,J)}let I=u.hang||=m?x:h.filter(U=>U.h>.6);if(I.length)for(let U=0,V=m?9:e()*3;U<V;U++){let W=S(I);b(W)===Rs&&y("cacao",{p:W.p,n:Ti},0,1,m?void 0:Math.atan2(W.n.x,W.n.z))}if(x.length)for(let U=0,V=m?30:9;U<V;U++){let W=S(x);b(W)===ah&&y("icicle",{p:W.p,n:Ti},0,m?1.25:1)}let L={[js]:["water",.3],[As]:["sandfall",.5],[Pr]:["lavafall",.55],[Rs]:["water",.7]},F=m?[]:u.rim||=h.filter(U=>U.h>.78&&Math.abs(U.n.y)<.3),k=new Re,G=(U,V,W,J,at,Z)=>{if(c(U,V,k.setFromAxisAngle(Ti,at),W,J,1,J,Z),U==="sandfall")return;let ut=U==="water"?3:1;for(let dt=0;dt<ut;dt++){let Et=U==="water"?W*1.5+1.5+dt:W*3.2,rt=c("spray",U==="water"?V.clone().add(new Wt(Math.sin(at)*(dt?2.6:.5),dt?-J*(.5+dt*.2):-.4,Math.cos(at)*(dt?2.6:.5))):V.clone().add(new Wt(0,-2.5,0)),o.identity(),Et,Et,Et,Et,Z);rt.m[7]=U==="water"?0:1}};if(!v&&F.length){let U=S(F),V=b(U),[W,J]=L[V]||["",0];if(e()<J){let at=_(U);G(W,at,(W==="lavafall"?2.8:2.6)+e()*2.8,W==="lavafall"?Math.max(20,at.y+112):24+e()*22,Math.atan2(U.n.x,U.n.z),V)}}let X=m?u.deep||=p.filter(U=>U.open):[];if(m&&p.length)for(let U=0;U<6;U++){let V=S(U<4&&X.length?X:p),W=b(V),J=L[W];if(!J||W===js)continue;let at=_(V);t.line&&bb(t.line,at)<6.5||G(J[0],at,(J[0]==="lavafall"?1.5:1)+e()*1.6,V.open&&J[0]==="lavafall"?at.y+112:V.L*n,e()*6.28,W)}for(let[U,V,W]of Mb[t.name]||[]){let J=26*n,at=new Wt(U,V,W).multiplyScalar(n).add(t.pos);if(this.biomeAt(at.x)===As)for(let Z=0;Z<2;Z++)c("shaft",at.clone().add(new Wt(e()*2,4*n,e()*2)),o.setFromUnitVectors(Ti,new Wt(-.3,1,-.3).normalize()),3.4-Z,J,3.2-Z,J)}this.rocks.set(t,t)}undress(t){this.rocks.delete(t);let e=this.todo.indexOf(t);e>=0&&this.todo.splice(e,1);for(let n of t.extra||[])this.dropSolid(n);t.extra=null}later(t){this.todo.push(t)}finish(){for(;this.todo.length;)this.dress(this.todo.shift())}clear(){for(let t of this.puffs.values())this.scene.remove(t);this.puffs.clear(),this.rocks.clear(),this.todo.length=0;for(let t of Object.values(this.bits||{}))t.list.length=0;for(let t of this.bursts)this.scene.remove(t.m);this.bursts.length=0}can(t){let e=new de(this.puffG,this.puffM.clone());e.material.uniforms.uSeed.value=t.phase,e.material.uniforms.uCool.value=Cn[this.biomeAt(t.pos.x)].gas,e.position.copy(t.pos),e.renderOrder=55,this.scene.add(e),this.puffs.set(t,e)}canGone(t){let e=this.puffs.get(t);e&&this.scene.remove(e),this.puffs.delete(t)}canTaken(t){let e=this.puffs.get(t);e&&(this.puffs.delete(t),this.bursts.push({m:e,t:0}))}frame(t,e,n,i,r){this.living(t,n,i,performance.now()/1e3);for(let[d,g]of this.puffs)g.visible=d.pos.distanceTo(n)<170,g.position.y=d.pos.y+Math.sin(performance.now()/900+d.phase)*.3,g.material.uniforms.uSize.value=2.6;for(let d of[...this.bursts])d.t+=t*1.6,d.m.material.uniforms.uSize.value=2.6+d.t*6,d.m.material.uniforms.uFade.value=Math.max(0,1-d.t),d.t>1&&(this.scene.remove(d.m),this.bursts.splice(this.bursts.indexOf(d),1));if(this.todo.length&&this.dress(this.todo.shift()),this.fallBits(t),this.grassM.uniforms.uYou.value.copy(i.C),this.again-=t,this.again>0)return;this.again=.075,this.turn=!this.turn;let o=this.quality,a=new Wt,l=i.C,c=this.sets,u=this.turn||this.first!==2;this.first=2;for(let[d,g]of Object.entries(c))(u||!d.startsWith("grass"))&&(g.n=0);let f=this.near=[];for(let d of this.rocks.keys()){let g=d.centre.distanceTo(n)-d.radius;g<(d.giant?460:300)&&f.push([g,d])}f.sort((d,g)=>d[0]-g[0]),this.trees.length=0,this.posts.length=0;let h=(d,g,x)=>{let p=c[d];if(!p||p.n>=p.max)return!1;for(let m of p.list){let v=p.n*16,S=m.instanceMatrix.array;S.set(g.m,v),p.plain?S[v+7]=0:S[v+3]=x;let _=m.geometry.attributes.holeA;_&&(_.array.set(g.holeA||_b,p.n*4),m.geometry.attributes.holeB.array.set(g.holeB||Sb,p.n*3))}return p.n++,!0};for(let[d,g]of f){if(d<16&&!g.scenery)for(let x of g.things){let p=this.trunk[x.k];p&&x.p.distanceTo(l)<x.size+4&&(Cs[x.k]&&x.k!=="ahue"&&this.trees.push(x),x.k!=="ahue"&&this.posts.push(...x.balls||=p.map(([m,v,S,_])=>({p:new Wt(m,v,S).applyMatrix4(gx(x)),r:_*Math.hypot(x.m[0],x.m[1],x.m[2])*.92}))))}for(let x of g.things){a.copy(x.p).sub(n);let p=a.length();if(p>9&&a.dot(r)<p*.12-x.size*1.6)continue;let m=lh[x.k];if(!m){let S=c[x.k];p<S.seen*(S.seen>150?1:o)&&h(x.k,x,S.seen);continue}let v=m[3]*(Cs[x.k]?1:.6+.4*o);if(x.only==="_card"||Cs[x.k]&&p>v*.9){h(x.k+"_card",x,460);continue}p>v||p<m[1]*(.5+.5*o)&&!x.only&&h(x.k,x,v)||h(x.k+"_far",x,x.only?260:v)}if(u&&d<80){let x=85*(.5+.5*o);for(let p of g.lawn){a.copy(p.p).sub(n);let m=a.length();m>x||m>5&&a.dot(r)<m*.15-1||m<15&&h("grass",p,200)||h("grass_far",p,x)}}}this.tris=0;for(let[d,g]of Object.entries(c))if(this.tris+=g.n*g.tris,!(!u&&d.startsWith("grass"))){for(let x of g.list)if(x.count=g.n,x.visible=g.n>0,g.n){x.instanceMatrix.clearUpdateRanges(),x.instanceMatrix.addUpdateRange(0,g.n*16),x.instanceMatrix.needsUpdate=!0;let p=x.geometry.attributes.holeA;p&&(p.needsUpdate=!0,x.geometry.attributes.holeB.needsUpdate=!0)}}}brush(t,e,n){let i=t.C,r=t.V.length();for(let o of this.trees){let a=this.crown[o.k];if(!a)continue;let l=Math.hypot(o.m[0],o.m[1],o.m[2]);if(!((o.heart||=a.c.clone().applyMatrix4(gx(o))).distanceTo(i)<a.r*l*.95&&r>4)){o.in=!1;continue}o.in?(o.acc+=r*e,o.acc>1.3&&(o.acc=0,this.snap(i,t.V,2,6),n(.45))):(o.in=!0,o.acc=0,o.holeA=[i.x,i.y,i.z,1.05],t.V.multiplyScalar(.95),n(1),this.snap(i,t.V,5,12)),o.holeB=[i.x,i.y,i.z]}}snap(t,e,n,i){let r=this.r,o=(a,l,c)=>{a.list.length>=l&&a.list.shift(),a.list.push({p:new Wt(t.x+(r()-.5)*1.5,t.y+(r()-.3)*1.5,t.z+(r()-.5)*1.5).addScaledVector(e,.03),v:e.clone().multiplyScalar(.25+r()*.45).add(new Wt((r()-.5)*c,r()*c*.7,(r()-.5)*c)),q:new Re(r()-.5,r()-.5,r()-.5,r()-.5).normalize(),w:new Wt((r()-.5)*9,(r()-.5)*9,(r()-.5)*9),t:0,s:.55+r()*.8})};for(let a=0;a<n;a++)o(this.bits.twig,26,5);for(let a=0;a<i;a++)o(this.bits.leaflet,70,7)}fallBits(t){let e=new wt,n=new Re,i=new Wt;for(let[r,o]of Object.entries(this.bits)){let a=r==="leaflet",l=a?4.5:3.5;o.list=o.list.filter(c=>(c.t+=t)<l),o.list.forEach((c,u)=>{c.v.y-=(a?4.5:12)*t,c.v.multiplyScalar(Math.exp(-(a?2.2:.35)*t)),a&&(c.v.x+=Math.sin(c.t*5+u)*3*t,c.v.z+=Math.cos(c.t*4+u*2)*3*t),c.p.addScaledVector(c.v,t),n.set(c.w.x*t*.5,c.w.y*t*.5,c.w.z*t*.5,1).normalize(),c.q.premultiply(n);let f=c.s*(a?.8:1)*Math.min(1,(l-c.t)*2);e.compose(c.p,c.q,i.setScalar(f)),e.elements[3]=400,o.mesh.setMatrixAt(u,e)}),o.mesh.count=o.list.length,o.mesh.visible=o.list.length>0,o.mesh.instanceMatrix.needsUpdate=!0}}};var ge=D,Is=new URLSearchParams(location.search),Qo=Is.has("auto"),Nr=s=>document.getElementById(s),Bi=Ms.clamp,Kt=new yu({antialias:!0,preserveDrawingBuffer:Is.has("auto"),powerPreference:"high-performance"});Kt.setPixelRatio(Math.min(2,devicePixelRatio));Kt.setSize(innerWidth,innerHeight);Kt.xr.enabled=!0;Kt.xr.setReferenceSpaceType("local-floor");var is=1;try{is=+localStorage.getItem("gr_sharp")||1}catch{}Kt.xr.setFramebufferScaleFactor(+(Is.get("res")||is));Kt.setClearColor(14014687);document.body.prepend(Kt.domElement);var oi=new Os,Ke=new xn(75,innerWidth/innerHeight,.05,900),xi=new yn;xi.add(Ke);oi.add(xi);xi.rotation.y=-Math.PI/2;Ke.position.y=1.6;addEventListener("resize",()=>{Kt.xr.isPresenting||(Ke.aspect=innerWidth/innerHeight,Ke.updateProjectionMatrix(),Kt.setSize(innerWidth,innerHeight))});var wb=["cragA0","cragB0","cragA1","cragB1","hangA0","hangB0","hangB1","hangC0","arch0","twist0"],fp={arch0:[[-11,0,.9],[-7.4,0,.9],[-3.8,0,.9],[-.2,0,.9],[3.4,0,.9],[7,0,.9],[10.6,0,.9]],twist0:[[-28.3,1.1,-1.7],[-24.7,.4,-1.7],[-21.1,-.8,-1.3],[-17.5,-1.9,-.4],[-13.9,-2.4,.1],[-10.3,-1.8,.1],[-7.6,-.5,.7],[-4,.2,2],[-.4,.2,2.8],[3.2,-.4,3.5],[6.8,-.6,3.9],[10.4,-.6,4.9],[14,-.5,5.6],[17.6,.1,6.4],[21.2,.3,7.2],[24.8,.2,7.3],[28.4,-.9,7.3]]},dh=new Mu,Tb=new dr,ss={},Ur={},Ee,Pn,it,ve,Eb,rn=new oh,jn=new rh(oi,rn),uh=(s,t={})=>new Promise(e=>Tb.load(s,n=>{n.colorSpace=Kn,n.flipY=!1,n.anisotropy=4,Object.assign(n,t),e(n)},void 0,()=>e(null))),xx=0,Ir=s=>s.then(t=>(xx++,Nr("bar").style.width=Math.min(100,xx/26*100)+"%",t));var Ab=new hi(new Uint8Array([104,90,70,255]),1,1);Ab.needsUpdate=!0;async function Rb(){await cx(Kt),await Promise.all([...wb.map(async n=>{let i=Ko(Kt,n+"_c",{small:!0}),r=Ko(Kt,n+"_n",{small:!0}),[o]=await Promise.all([Ir(Yo(dh,n)),Ir(i.ready),r.ready]);o.scene.updateMatrixWorld(!0);let a,l;o.scene.traverse(c=>{if(!c.isMesh)return;let u=c.geometry.clone().applyMatrix4(c.matrixWorld);c.name.includes("_col")||c.parent?.name.includes("_col")?l=u:a=u});for(let c of Object.keys(l.attributes))c!=="position"&&l.deleteAttribute(c);ss[n]=new hl(n,l,fp[n]?.map(([c,u,f])=>new ge(c,f,-u))),ss[n].vis=a,Ur[n]={geo:a,c:i,b:r,cave:!!fp[n],list:[],slots:{},tris:a.index.count/3}}),Ir(uh("a/sky.jpg",{wrapS:vn,flipY:!0})).then(n=>{if(!n)return;Eb=n;let i=new de(new fr(400,32,20),B0(n));i.frustumCulled=!1,i.renderOrder=50,oi.add(i)}),Ir(uh("a/ground.webp",{wrapS:vn,wrapT:vn})).then(n=>{n&&(dl.value=n)}),Ir(uh("a/rock.webp",{wrapS:vn,wrapT:vn})).then(n=>{n&&(jd.value=n)}),rn.load("a/wind.mp3")]);let s=Ko(Kt,"stone");s.ready.then(()=>{Xo.value=s.value}).catch(n=>console.warn("close-up stone: "+n.message));let t=await Ir(Yo(dh,"far"));t.scene.updateMatrixWorld(!0),t.scene.traverse(n=>{if(!n.isMesh)return;let i=Ur[n.name.replace("_far","")];i&&(i.farGeo=n.geometry.clone().applyMatrix4(n.matrixWorld),i.farTris=i.farGeo.index.count/3)}),ve=new ch(oi,dh,uh),await Ir(ve.load(Kt,Ko));let e=n=>{let i=n.clone();for(let r of Object.keys(i.attributes))r!=="position"&&i.deleteAttribute(r);return i};for(let[n,i]of Object.entries(ve.solidGeo))ss[n]=new hl(n,e(i)),ss[n].prop=n!=="ahue";for(let n of Object.values(ss))!n.prop&&n.name!=="ahue"&&(ve.spots(n),await new Promise(i=>setTimeout(i,0)))}function Cb(s,t,e){let n=(s.cave?9:t)+(e?"f":"");if(s.slots[n])return s.slots[n];let i=s.cave?9:e?40:20,r=new fi(e&&s.farGeo||s.geo,q0(s.c,s.b,t,{far:e,cave:s.cave}),i);return r.frustumCulled=!1,r.count=0,oi.add(r),s.slots[n]={m:r,max:i,tris:e&&s.farTris||s.tris,n:0}}var D2=new Os;oi.environmentIntensity=1.1;var ph=new xr(16773340,2.6);ph.position.copy(ju).multiplyScalar(50);var dp=new Na(12374783,9276040,1.1),Pb=new Ot(9276040),Ib=new Ot(1.6,.34,.08);oi.add(ph,dp);var _e=[0,1].map(s=>({i:s,ray:new yn,grip:new yn,src:null,trig:0,was:!1,tried:0,grab:!1,A:!1,B:!1,x:0,y:0,rope:O0(),from:new ge,dir:new ge(1,0,0),target:null,tip:1})),Lb=new Pa(.55,1,28),Nb=new Aa(.28,16);for(let s of _e){oi.add(s.rope);let t=e=>new de(e,new Mi({color:s.i?16753183:3528447,transparent:!0,opacity:.95,depthTest:!1,toneMapped:!1}));s.dot=new yn,s.dot.add(t(Lb),t(Nb)),s.dot.visible=!1,s.dot.renderOrder=60,oi.add(s.dot),s.claw=new de(new Ra(.07,.26,6),new ps({color:9146520,metalness:.9,roughness:.35})),s.claw.visible=!1,oi.add(s.claw),xi.add(s.grip)}for(let s of[0,1]){let t=Kt.xr.getController(s),e=Kt.xr.getControllerGrip(s);xi.add(t,e),t.addEventListener("connected",n=>{let i=n.data;if(!i.gamepad||i.hand)return;let r=_e[i.handedness==="left"?0:1];r.src=i,r.ray=t,r.gear&&e.add(r.gear),r.xr=e}),t.addEventListener("disconnected",n=>{for(let i of _e)i.src===n.data&&(i.src=null,i.trig=0,it?.release(i.i))})}var Jo=s=>Math.round(s).toLocaleString("en-GB"),Lr=Qd(512,224,.17,(s,t,e,n)=>{s.fillStyle="rgba(6,9,14,.86)",s.beginPath(),s.roundRect(4,4,t-8,e-8,26),s.fill(),s.strokeStyle="rgba(255,255,255,.14)",s.lineWidth=3,s.stroke(),s.fillStyle="#9fb0c4",s.font="600 26px system-ui",s.fillText("GAS  HEALTH",30,48),s.textAlign="center",s.fillStyle="#35d6ff",s.fillText(n.region.replace("The ","").toUpperCase(),t*.62,48),s.fillStyle="#9fb0c4",s.textAlign="right",s.fillText(Math.round(n.health)+"%",t-30,48),s.textAlign="left";let i=(r,o,a)=>{s.fillStyle="rgba(255,255,255,.14)",s.fillRect(30,r,t-60,16),s.fillStyle=a,s.fillRect(30,r,(t-60)*o/100,16)};i(60,n.gas,n.gas<25?"#ff5a3c":"#ffa21f"),i(82,n.health,n.health<35?"#ff3030":"#7ee07a"),s.fillStyle="#fff",s.font="700 64px system-ui",s.fillText(Jo(n.dist)+" m",30,160),s.textAlign="right",s.font="600 34px system-ui",s.fillText(Math.round(n.speed*3.6)+" km/h",t-30,152),s.textAlign="left",s.fillStyle="#9fb0c4",s.font="600 24px system-ui",s.fillText("BEST "+Jo(n.best)+" m",30,196),s.textAlign="right",s.fillStyle=n.fps<68?"#ff5a3c":"#7ee0a0",s.font="800 40px system-ui",s.fillText(n.fps+" fps",t-30,200),s.textAlign="left"}),Ps=Qd(1024,716,2.3,(s,t,e,n)=>{s.fillStyle="rgba(6,9,14,.84)",s.beginPath(),s.roundRect(6,6,t-12,e-12,44),s.fill(),s.fillStyle="#ffa21f",s.font="800 54px system-ui",s.fillText(n.title,60,96),s.fillStyle="#fff",s.font="600 38px system-ui",n.lines.forEach((i,r)=>{let o=176+r*73;Array.isArray(i)?(s.fillStyle="#35d6ff",s.fillText(i[0],60,o),s.fillStyle="#fff",s.fillText(i[1],330,o)):(s.fillStyle="#c9d4e2",s.fillText(i,60,o))})});oi.add(Ps);Ps.visible=!1;var Db=[["Trigger","point at a rock and hold: rope"],["Let go","on the way up, to fling"],["A or X","gas boost where you look"],["Grip","rope stops pulling, just swing"],["Sticks","left walks, right turns"],["Y","jump to the next biome"],["Halfsong","White ring? Slash! Then keep slashing"]],pp=z0();Ke.add(pp);var j={first:Is.has("region")?+Is.get("region")%Cn.length:0,best:0,dist:0,state:"ready",fade:0,fps:0,startX:0};try{j.best=+localStorage.getItem("gr_best")||0}catch{}var Zo=new ge,$o=new Re,Fi=new ge,Fr=new ge,mh=!1,jo=0;function Dr(){for(let t of Object.values(Ur))t.list.length=0;ve.clear(),Pn=new Ku,it=new Ju(Pn),it.pulse=(t,e)=>{for(let n of _e)(t===2||n.i===t)&&n.src?.gamepad?.hapticActuators?.[0]?.pulse?.(e,e>.5?70:35)},it.event=Ub,Ee=new $u(Pn,ss,Is.get("seed")?+Is.get("seed"):7+jo,j.first),ve.biomeAt=t=>Ee.biome(t)%Cn.length,jo++,it.posts=ve.posts,ve.addSolid=(t,e,n)=>Pn.add(ss[t],e,n),ve.dropSolid=t=>Pn.remove(t),Ee.onAdd=t=>{Ur[t.name]?.list.push(t),ve.later(t)},Ee.onRemove=t=>{let e=Ur[t.name]?.list;e&&e.splice(e.indexOf(t),1),ve.undress(t)},Ee.onCan=t=>ve.can(t),Ee.onCanGone=t=>ve.canGone(t);for(let t of[...Pn.rocks])Ee.onAdd(t);Ee.grow(330),ve.finish();let s=Pn.ray(new ge(1.5,30,0),new ge(0,-1,0),60);it.C.set(1.5,s.point.y+.9,0),it.safe.copy(it.C),j.startX=1.5,j.dist=0,j.state="run",j.fade=1,j.ending=0,Ie.next=1.2,Ie.held=[0,0],Ps.redraw({title:j.why?`${j.why}   \xB7   ${Jo(j.last)} m`:jo>1?`${Jo(j.last)} m   \xB7   best ${Jo(j.best)} m`:"HOOK, SWING, LET GO",lines:Db}),Ps.visible=!0,Ps.position.set(4.6,it.C.y+.75,-2.7),Ps.rotation.y=-Math.PI/2+.5;for(let t of _e)t.rope.visible=t.claw.visible=!1,t.was=!1,t.tip0=null;j.why="",j.health=100,j.red=j.sore=0,j.falls=0,jn.reset(),gp()}function Ub(s,t){let e=_e[t];s==="hook"?(e.tip=0,e.shot=e.from.clone(),rn.fire(),setTimeout(()=>rn.bite(),60)):s==="miss"?rn.miss():s==="fling"?rn.fling():s==="land"?rn.thud(.5):s==="bump"&&rn.thud(.8)}function Fb(){let s=Kt.xr.isPresenting?Kt.xr.getCamera():Ke;Ke.updateMatrixWorld();let t=(Kt.xr.isPresenting,Ke.matrix);Zo.setFromMatrixPosition(t).applyAxisAngle(new ge(0,1,0),xi.rotation.y),$o.setFromRotationMatrix(t).premultiply(xi.quaternion),Fi.set(0,0,-1).applyQuaternion($o),mh&&(it.C.x+=Bi(Zo.x-Fr.x,-.3,.3),it.C.z+=Bi(Zo.z-Fr.z,-.3,.3)),Fr.copy(Zo),mh=!0}function gp(){xi.position.set(it.C.x-Fr.x,it.C.y-.85+(j.dip||0),it.C.z-Fr.z),xi.updateMatrixWorld(!0)}function Bb(s){xi.rotation.y+=s,Ob(),gp()}function Ob(){Zo.setFromMatrixPosition(Ke.matrix).applyAxisAngle(new ge(0,1,0),xi.rotation.y),Fr.copy(Zo)}var Se={yaw:0,pitch:0,keys:{},b:[0,0]},Ie={next:1,held:[0,0],hand:0},rs=!1;Kt.domElement.addEventListener("mousedown",s=>{rs&&(document.pointerLockElement!==Kt.domElement&&Kt.domElement.requestPointerLock?.(),Se.b[s.button===2?1:0]=1)});addEventListener("mouseup",s=>Se.b[s.button===2?1:0]=0);addEventListener("contextmenu",s=>s.preventDefault());addEventListener("mousemove",s=>{document.pointerLockElement&&(Se.yaw-=s.movementX*.0022,Se.pitch=Bi(Se.pitch-s.movementY*.0022,-1.4,1.4))});addEventListener("keydown",s=>Se.keys[s.code]=1);addEventListener("keyup",s=>Se.keys[s.code]=0);function zb(s){let t=Kt.xr.isPresenting;it.look.copy(Fi),it.move.set(0,0,0),it.eyeUp=t?Bi(Fr.y-.85,.3,1.05):.78;let e=!1,n=_e.some(a=>a.A);if(t&&!Qo)for(let a of _e){let l=a.src?.gamepad;if(!l){a.trig=0;continue}a.ray.updateMatrixWorld(),a.from.setFromMatrixPosition(a.ray.matrixWorld),a.dir.set(0,0,-1).transformDirection(a.ray.matrixWorld),a.trig=l.buttons[0]?.value||0,a.grab=!!l.buttons[1]?.pressed,a.A=!!l.buttons[4]?.pressed;let c=!!l.buttons[5]?.pressed;c&&!a.B&&a.i===1&&j.state==="run"&&j.dist>5&&mp(),c&&!a.B&&a.i===0&&j.state==="run"&&(j.first=(j.region+1)%Cn.length,mp(),j.ending=.1),a.B=c,a.x=l.axes[2]||0,a.y=l.axes[3]||0}else for(let a of _e){let l=a.i?1:-1,c=new ge(-Fi.z,0,Fi.x).normalize();a.from.copy(it.C).addScaledVector(c,l*.25).add(new ge(0,.35,0)).addScaledVector(Fi,.3);let u=it.C.clone().add(new ge(0,.75,0)).addScaledVector(Fi,40);a.dir.copy(u).sub(a.from).normalize(),a.trig=Se.b[a.i],a.grab=!!Se.keys.ControlLeft,a.A=a.i===1&&!!Se.keys.Space,a.x=a.y=0,a.i===0&&(a.x=(Se.keys.KeyD||0)-(Se.keys.KeyA||0),a.y=(Se.keys.KeyS||0)-(Se.keys.KeyW||0))}(Qo||!rs)&&Vb(s);let i=_e[0],r=new ge(Fi.x,0,Fi.z).normalize();Math.hypot(i.x,i.y)>.18&&it.move.addScaledVector(r,-i.y).addScaledVector(new ge(-r.z,0,r.x),i.x),it.move.length()>1&&it.move.normalize();let o=_e[1];Math.abs(o.x)>.7&&!o.turned?(o.turned=!0,Bb(-Math.sign(o.x)*Math.PI/6)):Math.abs(o.x)<.3&&(o.turned=!1);for(let a of _e){e||=a.A,it.reel[a.i]=!a.grab;let l=a.was?a.trig>.35:a.trig>.6;l&&!a.was&&(a.tried=.35),l&&a.tried>0&&!it.hooks[a.i].on&&(a.tried-=s,a.target=it.aim(a.from,a.dir),a.target?(it.fire(a.i,a.from,a.dir),a.tried=0):a.tried<=0&&(it.pulse(a.i,.15),rn.miss())),!l&&a.was&&(a.tried=0,it.letGo(a.i)),a.was=l}e&&!n&&it.grounded&&(it.V.y=kt.jump,it.grounded=!1,rn.fling()),it.boost=e&&!it.grounded,j.boosting=e&&it.gas>0&&!it.grounded}function kb(s){let t=it.C,e=it.V,n=Ie,i=Math.random,r=Ee.path(t.x+35),o=r.sub(t).normalize(),a=Math.atan2(-o.x,-o.z)+Math.PI/2,l=Math.asin(Bi(o.y*.6+.05,-1,1));Se.yaw+=(a-Se.yaw)*Math.min(1,s*1.6),Se.pitch+=(l-Se.pitch)*Math.min(1,s*1.6);for(let m of _e)m.trig=0,m.A=!1;_e[0].y=it.grounded?-1:0,n.wait=(n.wait??1)-s,n.hold=(n.hold??0)-s;let c=it.hooks.findIndex(m=>m.on);if(c>=0){n.had=!0,n.hold>0?_e[c].trig=1:n.wait=.15+i()*.45;return}if(n.had&&(n.had=!1,n.wait=.12+i()*.4),n.idle=e.lengthSq()<4?(n.idle||0)+s:0,n.idle>1.5&&(_e[1].A=!0,n.idle>2.6&&(n.idle=0)),n.panic=e.y<-9?(n.panic||0)+s:0,n.panic>.5&&it.gas>5&&(_e[1].A=!0),n.wait>0)return;let u=-1e9,f=null,h=new ge(o.x,0,o.z).normalize(),d=new ge;for(let m of Pn.rocks)if(!(m.centre.distanceTo(t)-m.radius>48||m===Ee.home))for(let S of[0,.4,.8]){d.copy(m.centre),d.y+=S*m.radius*.6;let _=d.clone().sub(t).normalize();if(_.dot(h)<.35)continue;let b=Pn.ray(t,_,kt.range);if(!b||b.dist<6)continue;let w=-Math.abs(b.point.x-t.x-26)/20+Bi((b.point.y-t.y)/12,-1.5,1)-Math.abs(b.point.z-Ee.path(b.point.x).z)/30+i()*.5;w>u&&(u=w,f=_)}let g=it.caveAround(t);if(g){let m=Js(g.line,t);if(m.long-m.at>14){let v=Ar(g.line,Math.min(m.at+20,m.long)).sub(t).normalize();v.y+=.35+i()*.5,f=v.normalize()}}if(!f||i()<.12){n.wait=.35;return}let x=.07;f.add(new ge((i()-.5)*x,(i()-.5)*x,(i()-.5)*x)).normalize(),n.hand=(n.hand||0)^1;let p=_e[n.hand];p.from.copy(t),p.dir.copy(f),p.was=!1,p.trig=1,n.hold=.7+i()*1.7,n.wait=.3}function Vb(s){if(Ie.clumsy)return kb(s);let t=it.C,e=it.V,n=Ee.path(t.x+30),i=n.sub(t).normalize();if(!Kt.xr.isPresenting){let d=Math.atan2(-i.x,-i.z)+Math.PI/2,g=Math.asin(Bi(i.y*.5+.06,-1,1));Se.yaw+=(d-Se.yaw)*Math.min(1,s*1.5),Se.pitch+=(g-Se.pitch)*Math.min(1,s*1.5)}for(let d of _e)d.trig=0,d.A=!1;_e[0].y=it.grounded?-1:0,Ie.next-=s;let r=it.hooks.findIndex(d=>d.on),o=Ee.path(t.x).y-8;if(Ie.at||=t.clone(),Ie.at.distanceTo(t)>4?(Ie.at.copy(t),Ie.stuck=0):Ie.stuck=(Ie.stuck||0)+s,Ie.stuck>3){Ie.stuck=0,Ie.at.copy(t),it.release(0),it.release(1),Ie.hops=Ie.last&&Ie.last.distanceTo(t)<15?Ie.hops+1:0,Ie.last=t.clone(),e.set(-i.x*7,kt.jump+7,Math.sign(Ee.path(t.x).z-t.z||1)*(Ie.hops%2?-1:1)*(6+5*Math.min(Ie.hops,4))),it.grounded=!1,Ie.next=.9;return}if(r>=0){_e[r].trig=1;return}if(t.y<o&&e.y<-6&&(_e[1].A=!0),Ie.next>0||(Ie.next=.06,!it.grounded&&e.y>1.5&&t.y>o&&Math.abs(t.z-Ee.path(t.x).z)<20))return;let a=-1e9,l=null,c=new ge(i.x,0,i.z).normalize(),u=new ge(-c.z,0,c.x),f=new ge,h=it.caveAround(t);if(h){let d=Js(h.line,t);if(d.long-d.at>8)for(let g of[.55,.35,.8,.15,1.2])for(let x of[22,14,30]){let p=Ar(h.line,Math.min(d.at+x,d.long)).sub(t).normalize();p.y+=g,p.normalize();let m=Pn.ray(t,p,kt.range);if(!m||m.point.distanceTo(t)<5)continue;let v=-Math.abs(m.dist-20)/20-Math.abs(g-.5)+(m.point.clone().sub(t).dot(c)>4?1:-2);v>a&&(a=v,l=p.clone())}}if(!l){for(let d of Pn.rocks)if(!(d.centre.distanceTo(t)-d.radius>50||d.centre.x+d.radius*.5<t.x+8||d===Ee.home||d.scenery))for(let[x,p]of[[0,0],[0,.5],[.5,.2],[-.5,.2],[0,-.4],[0,.9]]){f.copy(d.centre).addScaledVector(u,x*d.radius*.6).addScaledVector(c,-d.radius*.2),f.y+=p*d.radius*.6;let m=f.sub(t).normalize();if(m.dot(c)<.25)continue;let v=Pn.ray(t,m,kt.range);if(!v||v.dist<5)continue;let S=v.point.x-t.x,_=v.point.y-t.y,b=Ee.path(v.point.x).y+10,w=-Math.abs(S-30)/20-Math.abs(v.point.y-b)/14-Math.abs(v.point.z-Ee.path(v.point.x).z)/20;_<1&&(w-=2.5),S<9&&(w-=3),d.line&&(w+=1.2),w>a&&(a=w,l=m.clone())}}if(l){Ie.hand^=1;let d=_e[Ie.hand];d.from.copy(t),d.dir.copy(l),d.was=!1,d.trig=1,Ie.next=.2}else!it.grounded&&e.y<-5&&(_e[1].A=!0)}function mp(){if(j.state==="run"){if(j.state="over",j.last=j.dist,j.dist>j.best&&!Qo&&rs){j.best=j.dist;try{localStorage.setItem("gr_best",Math.round(j.best))}catch{}}j.ending=.7,it.release(0),it.release(1)}}oi.add(Lr);var hh=new ge,yx=new Fa,xl=0,ap=0,fh=0,yl=0,gh=new Wi,vx=new wt,_x=new Tn,Hb=new wt,Gb=new Re,Wb=new ge,Qs=new ge,vl=new ge;function Mx(s){nn.value+=s,Kt.xr.isPresenting||Ke.rotation.set(Se.pitch,Se.yaw,0,"YXZ"),Ke.updateMatrix(),Fb(),Pn.gather(it.C,62),zb(s),xl+=s;let t=0;for(;xl>=1/120&&t++<7;)xl-=1/120,j.state==="run"?it.step(1/120):(it.V.y-=9.8/120,it.C.addScaledVector(it.V,1/120));if(xl>.05&&(xl=0),j.state==="run"&&it.grounded&&Cn[Ee.biome(it.C.x)%Cn.length].rock[3].w>.5&&it.caveAround(it.C)){let e=it.caveAround(it.C),n=Js(e.line,it.C),i=Ar(e.line,Math.min(n.at+16,n.long)).sub(it.C).normalize();it.V.copy(i).multiplyScalar(13),it.V.y=Math.max(it.V.y,10),it.grounded=!1,xp(6),rn.burn()}{let e=-Bi((it.load-1)*.009,-.006,.038);if(j.dipV=(j.dipV||0)+((e-(j.dip||0))*90-(j.dipV||0)*13)*s,j.dip=(j.dip||0)+j.dipV*s,j.shake=(j.shake||0)-s,j.shake<=0){j.shake=.045;let n=Bi((it.load-1.15)/4.2,0,1);if(n>.03)for(let i of _e){let r=it.hooks[i.i].on&&it.lead===i.i,o=r?.15+.85*n:.35*n*n;o>.04&&i.src?.gamepad?.hapticActuators?.[0]?.pulse?.(o,60)}}}gp(),qb(s),j.dist=Math.max(j.dist,it.C.x-j.startX),Ee.grow(it.C.x+330),Ee.trim(it.C.x);for(let e of Ee.cans)!e.got&&e.pos.distanceTo(it.C)<2.6&&(e.got=!0,it.gas=Math.min(100,it.gas+40),xh(5),it.pulse(2,.6),rn.can(),ve.canTaken(e));j.state==="run"&&it.C.y<Ee.path(it.C.x).y-46&&Xb(),j.sore=(j.sore||0)+s,j.sore>7&&xh(s*1.1),j.red=Math.max(0,(j.red||0)-s*1.7),j.state==="over"?(j.ending-=s,j.fade=Math.min(1,j.fade+s*2.2),j.ending<=0&&j.fade>=1&&Dr()):j.fade=Math.max(0,j.fade-s*1.4),Ps.visible&&it.C.distanceTo(Ps.position)>45&&(Ps.visible=!1)}function xp(s,t,e){j.state==="run"&&(j.health=Math.max(0,j.health-s),j.sore=0,j.red=1,it.pulse(2,1),setTimeout(()=>it.pulse(2,.8),120),rn.thud(1),j.health<=0&&(j.why=e?"HALFSONG WINS":"OUT OF HEALTH",mp()))}function xh(s){j.health=Math.min(100,j.health+s)}function Xb(){if(xp(20),j.state!=="run")return;j.fade=1,it.release(0),it.release(1);let s=1e9,t=null,e=it.C;for(let n of Pn.rocks){if(n.line||n.scenery||n.kind.prop||n.centre.x<e.x-30||n.centre.x>e.x+45)continue;let i=n.centre.clone();i.y+=n.radius+2;let r=Pn.ray(i,new ge(0,-1,0),n.radius*2+4);if(!r||r.normal.y<.6)continue;let o=Math.abs(r.point.x-e.x-8)+Math.abs(r.point.z-Ee.path(r.point.x).z)*.6+Math.abs(r.point.y-Ee.path(r.point.x).y)*.5;o<s&&(s=o,t=r.point)}t||(t=Ee.path(e.x+5)),e.copy(t),e.y+=1,it.V.set(0,0,0),it.safe.copy(e),it.gas=Math.max(it.gas,70),it.grounded=!1,j.falls=(j.falls||0)+1,jn.calm=0}var lp=new ge,Sx=new ge,cp=new ge,up=new ge;function qb(s){lp.copy(it.C),lp.y+=it.eyeUp,jn.skill=j.noSkill?null:Ie.clumsy?.4:Qo||!rs?.8:null,jn.update(s,{rig:it,world:Pn,eyes:lp,running:j.state==="run",hurt:xp,heal:xh,win:()=>{xh(35),it.gas=100,j.note="HE FLED",j.noteT=4}});for(let t of _e){if(!t.gear||!ve.blade)continue;t.gear.updateWorldMatrix(!0,!1),Sx.setFromMatrixPosition(t.gear.matrixWorld),cp.copy(ve.blade).applyMatrix4(t.gear.matrixWorld),xi.worldToLocal(up.copy(cp));let e=t.tip0?up.distanceTo(t.tip0)/Math.max(s,.001):0;(t.tip0||=new ge).copy(up),(e>2.6||!Kt.xr.isPresenting&&Se.keys.KeyE)&&jn.slash(Sx,cp)&&rn.snap(1)}}function hp(s,t,e){yx.update(s);let n=e||yx.getDelta(),i=Math.min(.05,n);if(fh++,yl+=n,yl>1&&(j.fps=Math.round(fh/yl),Kt.xr.isPresenting&&(j.secs=(j.secs||0)+1,j.secs>8&&(j.allT=(j.allT||0)+yl,j.allN=(j.allN||0)+fh)),fh=yl=0,ve&&Kt.xr.isPresenting&&!window.__xr)){let l=Kt.xr.getSession()?.frameRate||72;j.fps<l-4?j.fov<1?(j.fov=Math.min(1,j.fov+.25),Kt.xr.setFoveation(j.fov)):ve.quality=Math.max(.3,ve.quality-.15):j.fps>l-2&&(ve.quality=Math.min(1,ve.quality+.03)),fl.value=30*ve.quality}if(!Ee)return;Mx(i);{let l=Ee.borders,c=it.C.x,u=Cn.length,f=m=>Cn[(Ee.first+m)%u],h=0;for(;h<l.length&&l[h]<c-130;)h++;N0(f(h),f(h+1),l[h]??1e6);let d=0;for(;d<l.length&&l[d]+42<c;)d++;let g=l[d]===void 0?0:Bi((c-l[d]+42)/84,0,1);g=g*g*(3-2*g);let x=D0(f(d),f(d+1),g),p=g>.5?d+1:d;j.region=(Ee.first+p)%u,ve.air(j.region,Math.abs(2*g-1)),rn.place(en.uHeat.value,en.uSea.value.y),ph.intensity=x.light,dp.intensity=x.amb,ph.color.setRGB(...en.uLit.value.toArray().map(m=>Math.min(1.2,m))),dp.groundColor.copy(Pb).lerp(Ib,en.uSea.value.y)}let r=it.V.length(),o=pp.material.uniforms,a=Kt.xr.isPresenting?Bi((r-18)/34,0,.7):0;o.amount.value+=(a-o.amount.value)*Math.min(1,i*5),o.fade.value=j.fade,o.red.value=Math.max(j.red||0,j.health<25?.28+.14*Math.sin(nn.value*6):0),pp.visible=o.amount.value>.03||j.fade>.005||o.red.value>.01;for(let l of _e)Yb(l,i);if(rn.air(r,j.boosting,it.load),ap-=i,ap<=0&&(ap=.2,Lr.redraw({gas:it.gas,health:j.health,dist:j.dist,speed:r,best:j.best,fps:j.fps,region:Cn[j.region||0].name}),Kt.xr.isPresenting||(Nr("hud").textContent=rs||Qo?`${Jo(j.dist)} m   ${Math.round(r*3.6)} km/h   gas ${Math.round(it.gas)}%   health ${Math.round(j.health)}%`:"")),Kt.xr.isPresenting)for(let l of _e)l.gear&&l.xr&&l.gear.parent!==l.xr&&(l.xr.add(l.gear),l.gear.position.set(0,0,0),l.gear.rotation.set(0,0,0));else for(let l of _e){if(!l.gear)continue;l.gear.parent!==Ke&&Ke.add(l.gear);let c=l.i?1:-1;l.gear.position.set(c*.34,-.34,-.45),l.gear.rotation.set(.75,c*.22,0)}{let l=_e[0];l.gear.updateWorldMatrix(!0,!1),hh.setFromMatrixPosition(l.gear.matrixWorld),Lr.position.copy(hh),hh.sub(Qs).normalize(),Lr.position.addScaledVector(hh,-.07),Lr.position.y-=.1,Lr.lookAt(Qs),Lr.visible=Kt.xr.isPresenting}ve.arms(_e,$o,Qs,i,Kt.xr.isPresenting),Kb(),rn.ear(Qs,$o),jn.show(gh,$o),j.state==="run"&&ve.brush(it,i,l=>{rn.snap(l),it.pulse(2,.25+l*.5)}),ve.frame(i,gh,Qs,it,Fi),j.all=j.tris+(ve.tris||0),Kt.render(oi,Ke)}function Yb(s,t){let e=it.hooks[s.i],n=!e.on&&j.state==="run"&&(rs||Qo);if(s.aimT=(s.aimT||0)-t,n&&s.aimT<=0&&(s.aimT=.04,s.target=it.aim(s.from,s.dir)),s.dot.visible=n&&!!s.target&&rs,s.dot.visible){let i=s.target.point.distanceTo(Qs);s.dot.position.copy(s.target.point).addScaledVector(s.target.normal,.05),s.dot.quaternion.copy($o),s.dot.scale.setScalar(i*.014+.03)}if(e.on){s.tip=Math.min(1,s.tip+t*150/Math.max(5,e.anchor.distanceTo(it.C)));let i=new ge(Fi.x,0,Fi.z).normalize();vl.copy(it.C).addScaledVector(new ge(-i.z,0,i.x),s.i?.2:-.2),vl.y+=.08;let r=s.rope.material.uniforms;r.a.value.copy(vl),r.b.value.copy(vl).lerp(e.anchor,s.tip);let o=Math.max(0,e.len-e.anchor.distanceTo(it.C));r.sag.value=s.tip<1?.3:Math.min(5,.12+Math.sqrt(o)*.8)*(it.lead===s.i?.35:1),r.hum.value=s.tip<1?.02:Math.min(.006,it.tension[s.i]*.004),s.rope.visible=!0,s.claw.visible=!0,s.claw.position.copy(r.b.value),s.claw.quaternion.setFromUnitVectors(new ge(0,1,0),e.anchor.clone().sub(vl).normalize())}else if(s.rope.visible)if(s.tip-=t*5,s.tip<=0)s.rope.visible=s.claw.visible=!1;else{let i=s.rope.material.uniforms;i.a.value.copy(it.C),i.b.value.lerp(it.C,Math.min(1,t*14)),i.sag.value=1.2,s.claw.position.copy(i.b.value)}}function Kb(){let s=Kt.xr.isPresenting?Kt.xr.getCamera():Ke;Ke.updateMatrixWorld(!0),Qs.setFromMatrixPosition(Ke.matrixWorld);let t=Kt.xr.isPresenting&&s.projectionMatrix.elements[0]?s.projectionMatrix:Ke.projectionMatrix;vx.copy(Ke.matrixWorld).invert().premultiply(t),gh.setFromProjectionMatrix(vx),j.tris=0;for(let[e,n]of Object.entries(Ur)){let i=ss[e];for(let r of Object.values(n.slots))r.n=0;for(let r of n.list){let o=r.scale;_x.set(r.centre,i.radius*o*1.05+1.5),r.d=r.centre.distanceTo(Qs),r.v=gh.intersectsSphere(_x)&&r.d<(r.giant?620:420),r.bio===void 0&&(r.bio=ve.biomeAt(r.centre.x))}n.list.sort((r,o)=>r.d-o.d);for(let r of n.list){if(!r.v)continue;let o=r.d-i.radius*r.scale<(r.giant?70:n.cave?60:r.scenery?14:26)*(.5+.5*ve.quality),a=Cb(n,r.bio,!o);a.n>=a.max||a.m.setMatrixAt(a.n++,Hb.compose(r.pos,Gb,Wb.setScalar(r.scale)))}for(let r of Object.values(n.slots))r.m.count=r.n,r.m.visible=r.n>0,r.n&&(r.m.instanceMatrix.needsUpdate=!0),j.tris+=r.n*r.tris}}var _l=s=>Nr("say").textContent=s;function Zb(s){if(!j.allT||j.allT<15)return;let t=j.allN/j.allT,e=is;t>s-2&&ve.quality>.9&&j.fov<.6?is=Math.min(1.3,is+.1):t<s-6&&(is=Math.max(.7,is-.12));try{localStorage.setItem("gr_sharp",is.toFixed(2))}catch{}setTimeout(()=>{try{Kt.xr.setFramebufferScaleFactor(+(Is.get("res")||is))}catch{}},400),_l(`Last run: ${Math.round(t)} pictures a second at ${Math.round(e*100)}% sharpness. Next run: ${Math.round(is*100)}%.`)}var bx=["roar","strike","snap","breathout","breathin","stomp","land","rubble","wingbeat","song"].map(s=>"hs_"+s);async function Jb(){try{rn.start().then(()=>rn.ready(bx));let s=await navigator.xr.requestSession("immersive-vr",{requiredFeatures:["local-floor"],optionalFeatures:["bounded-floor"]});Se.yaw=Se.pitch=0,rs=!0,await Kt.xr.setSession(s),j.fov=.35,Kt.xr.setFoveation(j.fov),j.secs=j.allT=j.allN=0;try{let t=s.supportedFrameRates;t&&s.updateTargetFrameRate&&await s.updateTargetFrameRate([...t].includes(72)?72:t[0])}catch{}document.body.classList.add("in"),mh=!1,jo=0,Dr(),s.addEventListener("end",()=>{Zb(s.frameRate||72),rs=!1,mh=!1,Ke.position.set(0,1.6,0),document.body.classList.remove("in"),Dr()})}catch(s){_l("The headset said no: "+s.message)}}(async()=>{let s=navigator.xr&&await navigator.xr.isSessionSupported("immersive-vr").catch(()=>!1);try{await Rb()}catch(i){throw _l("Something did not load: "+i.message),i}_e.forEach(i=>{i.gear=ve.gear(i.i),i.xr&&i.xr.add(i.gear)}),Dr(),Kt.setAnimationLoop(hp),Nr("load").remove(),ux(Kt);try{jn.on=Is.get("dragon")!=="0"&&localStorage.getItem("gr_dragon")!=="0"}catch{}let t=Nr("dragon"),e=()=>{t.textContent=`Halfsong hunts you: ${jn.on?"yes":"no"}`,t.setAttribute("aria-pressed",jn.on)};e(),t.hidden=!1,t.onclick=()=>{jn.on=!jn.on;try{localStorage.setItem("gr_dragon",jn.on?"1":"0")}catch{}e(),jn.reset()},jn.load(Kt,Ko,Yo,dh).catch(i=>console.warn("Halfsong did not load: "+i.message));let n=Nr("go");n.hidden=!1,s?(n.textContent="Enter VR",n.onclick=Jb,_l("Put both controllers in your hands first.")):(n.textContent="Play with a mouse",n.onclick=()=>{rs=!0,rn.start().then(()=>rn.ready(bx)),Se.yaw=Se.pitch=0,document.body.classList.add("in"),jo=0,Dr()},_l("To play in VR, open this same page in the Browser app on your Quest.")),document.querySelectorAll("#pick button").forEach((i,r)=>{i.textContent=Cn[r].name.replace("The ","");let o=()=>document.querySelectorAll("#pick button").forEach((a,l)=>a.setAttribute("aria-pressed",l===j.first));o(),i.onclick=()=>{j.first=r,o(),jo=0,Dr()}}),Nr("pick").hidden=!1,window.GR={S:j,beast:jn,pix:Es,stone:Xo,close:fl,drawn:Ur,get rig(){return it},get level(){return Ee},get world(){return Pn},renderer:Kt,hands:_e,newRun:Dr,scene:oi,mouse:Se,camera:Ke,dolly:xi,decor:ve,ready:!0,draw:()=>hp(performance.now()),kinds:ss,Box3:ye,oldLines:Object.fromEntries(Object.entries(fp).map(([i,r])=>[i,ss[i].cave])),step:i=>hp(performance.now(),null,i),bot:Ie,sim(i,r){let o={runs:[],gas:[],worst:0,slow:0},a=0,l=0,c=0,u=0,f=0,h=0,d=i*72;for(let g=0;g<d;g++){let x=performance.now();Ke.rotation.set(Se.pitch,Se.yaw,0,"YXZ"),Mx(1/72);let p=performance.now()-x;h+=p,o.worst=Math.max(o.worst,p),p>4&&o.slow++,f=Math.max(f,it.V.length());let m=it.hooks.some(v=>v.on);m&&!u&&c++,u=m,j.state==="over"&&a>=0&&(o.runs.push(Math.round(j.dist)+"m@"+Math.round(g/72)+"s "+[it.C.x,it.C.y,it.C.z].map(Math.round)),a=-1),j.state==="run"&&(a=j.dist),g%720===0&&o.gas.push(Math.round(it.gas))}return o.now=Math.round(j.dist),o.hooks=c,o.top=Math.round(f),o.mean=+(h/d).toFixed(2),o.worst=Math.round(o.worst),o}}})();
/*! Bundled license information:

three/build/three.core.js:
three/build/three.module.js:
  (**
   * @license
   * Copyright 2010-2026 Three.js Authors
   * SPDX-License-Identifier: MIT
   *)
*/
