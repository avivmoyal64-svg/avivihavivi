# measures the face in p/<slug>.webp (eyes, chin, height, middle) and stores it in faces.json next to this file
import mediapipe as mp, numpy as np, os, json, sys
from PIL import Image
K=os.path.dirname(os.path.abspath(__file__)); P=os.environ.get('REPO',K+'/../..')+'/p/'; F=K+'/faces.json'
R=json.load(open(F)) if os.path.exists(F) else {}
fm=mp.solutions.face_mesh.FaceMesh(static_image_mode=True,max_num_faces=1,refine_landmarks=False,min_detection_confidence=.2)
for s in sys.argv[1:]:
    im=Image.open(P+s+'.webp').convert('RGBA'); im=Image.alpha_composite(Image.new('RGBA',im.size,(255,255,255,255)),im).convert('RGB'); a=np.asarray(im); h,w=a.shape[:2]; L=None
    for z in (1,1.6,2.4):     # the full picture first, then the upper middle enlarged, for small faces
        q=int(w/z); ox=(w-q)//2; c=a[:q,ox:ox+q]; b=np.asarray(Image.fromarray(c).resize((c.shape[1]*3,c.shape[0]*3),Image.LANCZOS)); r=fm.process(b)
        if r.multi_face_landmarks: L=np.array([(p.x*c.shape[1]+ox,p.y*c.shape[0]) for p in r.multi_face_landmarks[0].landmark]); break
    if L is None: print('NO FACE FOUND',s,'- add it to faces.json by hand: eye [x,y], fh (hairline to chin), x (middle of the face), w (picture width)'); continue
    e=(L[33]+L[133]+L[263]+L[362])/4
    R[s]=dict(eye=[round(float(v),1) for v in e],fh=round(float(np.hypot(*(L[152]-L[10]))),1),x=round(float((L[454][0]+L[234][0])/2),1),w=w); print('measured',s,R[s])
json.dump(dict(sorted(R.items())),open(F,'w'),separators=(',',':'),indent=0)
