"""Real-ESRGAN x4plus (weights from the PyPI wheel) rebuilt as an OpenVINO graph so it can use AMX/BF16."""
import os, struct, numpy as np, openvino as ov, openvino.opset13 as op, cv2, time
M=os.environ.get('WORK','/tmp/photo-kit')+'/models/'
def build(name,h,w):
    L=open(M+name+'.param').read().split('\n')[2:]; B=open(M+name+'.bin','rb').read(); p=0; T={}; inp=None; last=None
    for l in L:
        t=l.split()
        if not t: continue
        ty,nm,ni,no=t[0],t[1],int(t[2]),int(t[3]); I=t[4:4+ni]; O=t[4+ni:4+ni+no]; A={}
        for kv in t[4+ni+no:]:
            k,v=kv.split('=',1); A[int(k)]=v
        if ty=='Input': inp=op.parameter([1,3,h,w],np.float32,name='data'); T[O[0]]=inp
        elif ty=='Split':
            for o in O: T[o]=T[I[0]]
        elif ty=='Convolution':
            nout=int(A[0]); k=int(A.get(1,1)); pad=int(A.get(4,0)); st=int(A.get(3,1)); bias=int(A.get(5,0)); ws=int(A[6])
            fl=struct.unpack('<I',B[p:p+4])[0]; p+=4
            if fl==0x01306B47: W=np.frombuffer(B,np.float16,ws,p).astype(np.float32); p+=(ws*2+3)//4*4
            elif fl==0: W=np.frombuffer(B,np.float32,ws,p).copy(); p+=ws*4
            else: raise Exception(hex(fl))
            nin=ws//(nout*k*k); W=W.reshape(nout,nin,k,k)
            x=op.convolution(T[I[0]],op.constant(W),[st,st],[pad,pad],[pad,pad],[1,1])
            if bias: b=np.frombuffer(B,np.float32,nout,p).copy(); p+=nout*4; x=op.add(x,op.constant(b.reshape(1,nout,1,1)))
            if A.get(9)=='2': sl=float(A[-23310].split(',')[1]); x=op.prelu(x,op.constant(np.array([sl],np.float32)))
            T[O[0]]=x
        elif ty=='Concat': T[O[0]]=op.concat([T[i] for i in I],1)
        elif ty=='Eltwise':
            c=A.get(-23301); assert A.get(0)=='1',A
            cs=[float(v) for v in c.split(',')[1:]] if c else [1]*ni
            acc=None
            for i,cc in zip(I,cs):
                z=T[i] if cc==1 else op.multiply(T[i],op.constant(np.array(cc,np.float32))); acc=z if acc is None else op.add(acc,z)
            T[O[0]]=acc
        elif ty=='BinaryOp': assert A.get(0,'0')=='0'; T[O[0]]=op.add(T[I[0]],T[I[1]])
        elif ty=='Interp':
            T[O[0]]=op.interpolate(T[I[0]],op.constant(np.array([2.,2.],np.float32)),'nearest','scales',axes=op.constant(np.array([2,3],np.int64)),coordinate_transformation_mode='asymmetric',nearest_mode='floor')
        else: raise Exception(ty)
        last=O[0]
    assert p==len(B),(p,len(B))
    return ov.Model([op.result(T[last])],[inp],name)
class SR:
    def __init__(s,h,w,name='realesrgan-x4plus',scale=4,pad=12):
        s.h,s.w,s.pad,s.k=h,w,pad,scale; c=ov.Core()
        s.m=c.compile_model(build(name,h+2*pad,w+2*pad),'CPU',{'INFERENCE_PRECISION_HINT':'bf16','PERFORMANCE_HINT':'LATENCY','INFERENCE_NUM_THREADS':2})
    def __call__(s,bgr):
        assert bgr.shape[:2]==(s.h,s.w),bgr.shape
        P=cv2.copyMakeBorder(bgr,s.pad,s.pad,s.pad,s.pad,cv2.BORDER_REFLECT_101)[:,:,::-1].astype(np.float32)/255.
        o=s.m([P.transpose(2,0,1)[None]])[0][0].transpose(1,2,0)[:,:,::-1]*255; q=s.pad*s.k
        return np.clip(o[q:-q,q:-q],0,255)
