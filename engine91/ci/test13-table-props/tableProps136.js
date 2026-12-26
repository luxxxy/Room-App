/* TEST13 bedside tabletop details; preserve exact table and existing pickup
 * identities / home positions. New material maps are entirely vertex-colour
 * or constant PBR: no image assets, no additional sampler.
 */
const tableProp136={materials:[],objects:[],profiles:[],addedSamplers:0};
function tableMat136(name,color,rough,vertexColors=false){const m=new T.MeshStandardMaterial({color,roughness:rough,metalness:0,vertexColors});m.name='Table '+name;m.userData.roomTableProp136=name;tableProp136.materials.push(m);return m;}
const tubeSurface136=tableMat136('printed flexible laminate',0xffffff,.56,true),tubeCapRed136=tableMat136('red molded screw cap',0xb94234,.53),tubeCapWhite136=tableMat136('ivory molded screw cap',0xeee9e0,.57),controllerShell136=tableMat136('matte ABS shell',0x191b1d,.49),controllerSeam136=tableMat136('dark recessed polymer',0x0c0e0f,.65),controllerRubber136=tableMat136('rubber thumb grip',0x202223,.87),controllerButton136=tableMat136('satin molded buttons',0x242729,.38),controllerMark136=tableMat136('subtle control markings',0x919392,.75);
function tableMesh136(g,m,key,name,x=0,y=0,z=0){const o=markProp134(mesh(g,m,x,y,z,table),key);o.name='Table '+name;tableProp136.objects.push(o);return o;}
function tableTube136(i,x,z,h){
 // The cap rests on the original tabletop y=.5875. Flattened body widens
 // from a short neck and shoulder to a closed, heat-crimped upper edge.
 const y0=.6115,y1=.59+h,N=48,R=36,P=[],C=[],I=[];
 const base=new T.Color([0x27a9d0,0xe9e5d8,0xf5f2e7][i]),blue=new T.Color(0x2887a8),paper=new T.Color(0xece9df),ink=new T.Color(0x233d48),leaf=new T.Color(0x5c8f67),gray=new T.Color(0x666a69);
 for(let j=0;j<=R;j++){const v=j/R;let rx,rz;if(v<.09){const q=v/.09;rx=.013+.006*q;rz=.012+.003*q;}else if(v<.21){const q=(v-.09)/.12;rx=.019+.0035*q;rz=.015-.001*q;}else{const q=(v-.21)/.79;rx=.0225+.0025*q;rz=.014*Math.pow(1-q,.37)+.0015;}if(v>.92){rz=.0028+(1-v)*.05;rx=.0255-.0015*(v-.92)/.08;}
  for(let k=0;k<N;k++){const a=2*Math.PI*k/N,ca=Math.cos(a),si=Math.sin(a),s=Math.sign(ca),t=Math.sign(si),u=(ca+1)/2;
   const wrinkle=.00055*Math.sin(a*4+v*15)*Math.sin(Math.PI*v);const crimp=v>.94?.00022*Math.cos(k*2*Math.PI/12):0;
   P.push(s*Math.pow(Math.abs(ca),.81)*(rx+wrinkle),y0+(y1-y0)*v, t*Math.pow(Math.abs(si),.70)*(rz+wrinkle*.6+crimp));
   let c=base.clone();const face=si>.58,back=si<-.60;
   // Reference-colour non-brand printed panels. Small muted markings, no
   // invented readable logo, no photographic shadow or separate geometry.
   if(i===0){if(back&&v>.17&&v<.79&&u>.12&&u<.91){c.copy(paper);if(v>.22&&v<.39&&Math.floor(u*44)%3===0)c.copy(ink);else if(v>.44&&v<.72&&Math.floor(v*80)%3===0)c.copy(gray);}else if(face&&v>.60&&v<.75)c.lerp(paper,.72);else if(face&&v>.26&&v<.34)c.lerp(blue,.55);}
   if(i===1&&face){if(v>.28&&v<.48&&((u-.51)**2*4+(v-.38)**2*43<.59))c.lerp(leaf,.73);if(v>.50&&v<.74&&Math.floor(v*75)%4===0&&u>.22&&u<.78)c.lerp(gray,.52);}
   if(i===2&&face){if(v>.45&&v<.66&&u>.16&&u<.84){c.copy(ink);if(Math.floor(v*70)%4===0&&u>.28&&u<.72)c.lerp(paper,.65);}else if(v>.18&&v<.25)c.lerp(gray,.24);}
   if(v>.965)c.lerp(base,.65);c.multiplyScalar(1+.012*Math.sin(a*9+v*70));C.push(c.r,c.g,c.b);
  }
 }
 for(let j=0;j<R;j++)for(let k=0;k<N;k++){let a=j*N+k,b=j*N+(k+1)%N,c=a+N,d=b+N;I.push(a,c,b,b,c,d);}
 const bot=P.length/3,top=bot+1;P.push(0,y0,0,0,y1,0);C.push(base.r,base.g,base.b,base.r,base.g,base.b);for(let k=0;k<N;k++){let a=k,b=(k+1)%N;I.push(bot,a,b,top,R*N+b,R*N+a);}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('color',new T.Float32BufferAttribute(C,3));g.setIndex(I);g.computeVertexNormals();g.computeBoundingBox();g.computeBoundingSphere();
 const o=tableMesh136(g,tubeSurface136,'table-'+i,'tapered printed tube '+i,x,0,z);o.rotation.y=i===0?.34:i===1?.20:-.12;
 // Molded screw cap with longitudinal shallow ribs, rim and flat support.
 const cap=new T.CylinderGeometry(.0195,.0205,.027,48,4),p=cap.attributes.position;for(let j=0;j<p.count;j++){let a=p.getX(j),b=p.getZ(j),y=p.getY(j);if(Math.abs(y)<.011&&Math.hypot(a,b)>.018){const q=1-.045*(1-Math.cos(24*Math.atan2(b,a)));p.setXYZ(j,a*q,y,b*q);}}cap.computeVertexNormals();
 tableMesh136(cap,i===0?tubeCapRed136:tubeCapWhite136,'table-'+i,'ribbed cap '+i,x,.601,z);
}
for(const [i,[x,z,h]] of [[-.12,.04,.22],[-.045,.09,.19],[.025,.12,.15]].entries())tableTube136(i,x,z,h);
// Keep the same authored mustard support pad and its existing footprint.
const padMat=mat(0xc89136,.95);rounded(.095,.604,-.07,.20,.025,.17,padMat,table,.025);
function tableController136(){
 const cx=.095,cz=-.07,parts=new Map();
 function add(m,g,x=0,y=0,z=0,rx=0,ry=0,rz=0){const q=new T.Quaternion().setFromEuler(new T.Euler(rx,ry,rz));g.applyMatrix4(new T.Matrix4().compose(new T.Vector3(cx+x,y,cz+z),q,new T.Vector3(1,1,1)));if(!g.attributes.normal)g.computeVertexNormals();let a=parts.get(m);if(!a){a=[];parts.set(m,a);}a.push(g);}
 function rect(m,x,y,z,w,h,d,r=.001){add(m,hard385(w,h,d,r),x,y,z);}
 function cyl(m,x,y,z,r,h,n=24,r2=r){add(m,new T.CylinderGeometry(r,r2,h,n),x,y,z);}
 // Symmetric body silhouette with curved handles, narrowing between grips.
 const contour=[[-.071,-.042],[-.053,-.049],[-.025,-.045],[0,-.041],[.025,-.045],[.053,-.049],[.071,-.042],[.079,-.020],[.077,.010],[.067,.041],[.051,.049],[.033,.036],[.022,.018],[0,.014],[-.022,.018],[-.033,.036],[-.051,.049],[-.067,.041],[-.077,.010],[-.079,-.020]];
 const c=new T.CatmullRomCurve3(contour.map(([x,z])=>new T.Vector3(x,-z,0)),true,'centripetal');const p=c.getPoints(60),sh=new T.Shape(p.map(v=>new T.Vector2(v.x,v.y)));
 const shell=new T.ExtrudeGeometry(sh,{depth:.025,bevelEnabled:true,bevelSize:.0034,bevelThickness:.0034,bevelSegments:3,steps:1,curveSegments:2});add(controllerShell136,shell,0,.620,0,-Math.PI/2);
 const top=.6484;
 // Two inset circular wells and physically raised rubber thumbsticks.
 for(const x of [-.025,.025]){cyl(controllerSeam136,x,top+.001,.009,.014,.0022,32);cyl(controllerRubber136,x,top+.004,.009,.006,.007,24,.005);const cap=new T.LatheGeometry([[0,-.003],[.008,-.003],[.011,-.001],[.011,.001],[.009,.003],[.004,.0035],[0,.0036]].map(p=>new T.Vector2(...p)),32);add(controllerRubber136,cap,x,top+.009,.009);}
 // D-pad cross on left, four separate low-profile face keys on right.
 cyl(controllerSeam136,-.050,top+.001,-.017,.017,.0026,28);rect(controllerButton136,-.050,top+.0036,-.017,.027,.005,.009,.002);rect(controllerButton136,-.050,top+.0037,-.017,.009,.005,.027,.002);
 for(const [x,z] of [[.050,-.030],[.062,-.017],[.050,-.004],[.038,-.017]])cyl(controllerButton136,x,top+.003,z,.0054,.0055,20,.0057);
 // Recessed central touch/auxiliary surface, shoulder keys and subtle marks.
 rect(controllerSeam136,0,top+.0007,-.026,.041,.0022,.023,.004);rect(controllerButton136,0,top+.0019,-.026,.035,.0022,.017,.003);
 for(const x of [-.021,.021])rect(controllerButton136,x,top+.002,-.033,.010,.003,.006,.0017);
 for(const x of [-.049,.049])rect(controllerButton136,x,.643,-.045,.032,.009,.014,.003);
 // Small neutral etched symbols, no trademark or emissive labels.
 for(const [x,z] of [[.050,-.030],[.062,-.017],[.050,-.004],[.038,-.017]])rect(controllerMark136,x,top+.006,z,.0025,.0007,.0012,.00025);
 // Merge by actual physical material before existing prop grouping. No
 // draw call per button, preserve all parts under the same direct parent.
 for(const [m,geos] of parts){const P=[],N=[],I=[];for(const g of geos){const a=g.attributes.position,b=g.attributes.normal,o=P.length/3;for(let j=0;j<a.count;j++){P.push(a.getX(j),a.getY(j),a.getZ(j));N.push(b.getX(j),b.getY(j),b.getZ(j));}if(g.index){for(let j=0;j<g.index.count;j++)I.push(o+g.index.getX(j));}else for(let j=0;j<a.count;j++)I.push(o+j);g.dispose();}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(N,3));g.setIndex(I);g.computeBoundingBox();g.computeBoundingSphere();tableMesh136(g,m,'controller','controller '+m.name);}
}
tableController136();
window.roomTableProps136=()=>({materials:tableProp136.materials.map(m=>({id:m.id,name:m.name,roughness:m.roughness,metalness:m.metalness,maps:['map','normalMap','bumpMap','roughnessMap','metalnessMap'].filter(k=>!!m[k])})),objects:tableProp136.objects.map(o=>({name:o.name,key:o.userData.pickup134,vertices:o.geometry.attributes.position.count,triangles:(o.geometry.index?.count||o.geometry.attributes.position.count)/3})),addedSamplers:0});
