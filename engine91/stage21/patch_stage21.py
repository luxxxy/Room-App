"""Stage21: finish daylight-only thin-grid contrast with shadowed sky energy."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='f803f286bf74a1570161fab21e35a69d5ba3342dcc30cd28e9e51377e9262e9e'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:20','version:"9.1-dev",stage:21')
# Actual stage18 evidence: noon whole rack 26 darker pixels peak .01093,
# but thin bars alone peak .00392 and none exceeded .008. Window grille
# strong, lamp thin bars 2939 pixels. Increase physically shadow-carrying
# exterior sky radiance, not exposure/global ambient. Keep a substantial
# center comparison weight in the planar shadow filter for narrow blockers.
rep('(2.40/windowDiffuse309.length)*diffuseDay831','(5.40/windowDiffuse309.length)*diffuseDay831')
rep('min(irradiance312*0.38,0.68)','min(irradiance312*0.30,0.60)')
rep('shadow=mix(center91,0.30*center91+0.70*ring91,blend91);','shadow=mix(center91,0.48*center91+0.52*ring91,blend91);')
# Normalize diffuse spot emission by the cosine of the aperture normal.
# This prevents the increased broad window radiance from leaking at grazing
# angles and limits bright edge bevels; no effect on lamps/TV/interior spots.
rep('directLight.color*=roomDirectTransmission98(roomPos281,inverseTransformDirection(directLight.direction,viewMatrix));','{vec3 skyRay98=inverseTransformDirection(directLight.direction,viewMatrix);directLight.color*=max(0.0,-skyRay98.z)*roomDirectTransmission98(roomPos281,skyRay98);}')
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
