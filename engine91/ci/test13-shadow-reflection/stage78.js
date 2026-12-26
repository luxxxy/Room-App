// Independent planar generations. Context restoration increments the shared revision.
const surface78={ceiling:0,tv:0};
function revision78(kind){return reflectionRevision91+'/'+surface78[kind];}
function invalidate78(changed){
 const radiance=changed('probe','probeSize','limitMaterialEnv','fastTransparency','clockEnergy','lampEnergy','tvEnergy','indirectEnergy','softShadow','sun','lamp','moonShadowSize','tvShadow','sunShadows','lampShadows','moonShadows','relief','aniso','textureFilter');
 // Mirror size zero changes fallback meshes. Keep the conservative path.
 if(radiance||changed('mirrorSize')){
  envLevel278=-1;key350='';pending356=null;
 }
 if(radiance||changed('mirrorSize','mirrorMSAA','fov'))reflectionRevision91++;
 if(changed('ceilingMirror'))surface78.ceiling++;
 if(changed('tvMirror'))surface78.tv++;
 // Scheduling controls change the next deadline, never the cubemap pixels.
}
// The GI poll can lag object movement. Evaluate only when a capture is eligible.
function probeGeometry78(){return giState611(state348());}
