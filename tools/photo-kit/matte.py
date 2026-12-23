# $WORK/up/<slug>.png -> $WORK/mask/<slug>.png : soft outline of the fighter (ISNet model from the npm package @imgly/background-removal-node)
import openvino as ov,numpy as np,cv2,os,sys
W=os.environ['WORK']; c=ov.Core(); m=c.read_model(W+'/isnet.onnx'); m.reshape([1,3,1024,1024]); n=c.compile_model(m,'CPU')
for s in sys.argv[1:]:
    o=f'{W}/mask/{s}.png'
    if os.path.exists(o): continue
    a=cv2.imread(f'{W}/up/{s}.png'); x=cv2.resize(a,(1024,1024),interpolation=cv2.INTER_AREA)[:,:,::-1].astype(np.float32)
    r=n([((x-128)/256).transpose(2,0,1)[None]])[0].squeeze().astype(np.float32)
    cv2.imwrite(o,(cv2.resize(np.clip(r,0,1),a.shape[1::-1],interpolation=cv2.INTER_LINEAR)*255+.5).astype(np.uint8)); print('outlined',s,flush=True)
