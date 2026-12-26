#!/usr/bin/env python3
"""Preserve authored desk diffuse reflectance while retaining recalibrated grain.
No extra texture/sampler; reuse existing pale map with compensated color in linear PBR.
"""
from pathlib import Path
import hashlib,sys
args=[x for x in sys.argv[1:] if x!='--rebase'];assert len(args)==2
src,dst=map(Path,args);data=src.read_bytes();sha=hashlib.sha256(data).hexdigest();assert sha=='ddc231180382ea8ff2fd5d55149988a1a695af2f41dd1e444349286570ad27bb'
s=data.decode()
def rep(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
rep("else if(['dresser','wood','interior','desk','deskEdge','skirting'].includes(kind))ckind='wood';else if(['door','pale','floor'].includes(kind))ckind=kind;","else if(['dresser','wood','interior','skirting'].includes(kind))ckind='wood';else if(kind==='desk'||kind==='deskEdge')ckind='pale';else if(['door','pale','floor'].includes(kind))ckind=kind;")
rep("if(kind==='deskEdge')m.color.setHex(0xc3ac98);","if(kind==='desk')m.color.setHex(0x9e6464);if(kind==='deskEdge')m.color.setHex(0xca9087);")
rep('version:"9.1-dev",stage:63','version:"9.1-dev",stage:64')
rep('grouped-geometry91-stage63-optics132-materials|','grouped-geometry91-stage64-desk-material|')
dst.write_text(s);print(hashlib.sha256(dst.read_bytes()).hexdigest())
