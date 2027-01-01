import cv2,numpy as np,onnxruntime as ort,glob,os
s=ort.InferenceSession('/home/claude/modelos/isnet.onnx');nm=s.get_inputs()[0].name;o=[]
for p in sorted(glob.glob('src/*.png')):
    R=cv2.imread(p,-1);A=R[...,3];im=(R[...,:3]*(A[...,None]/255.)+255*(1-A[...,None]/255.)).astype(np.uint8);h,w=im.shape[:2];b=os.path.basename(p)[:-4]
    if A.min()<20: a=A
    else:
        L=int(max(h,w)*1.06);q=np.full((L,L,3),255,np.uint8);oy,ox=(L-h)//2,(L-w)//2;q[oy:oy+h,ox:ox+w]=im;x=cv2.resize(q[...,::-1],(1024,1024),interpolation=cv2.INTER_AREA).astype(np.float32)/255-.5;m=s.run(None,{nm:x.transpose(2,0,1)[None]})[0].squeeze();m=(m-m.min())/(m.max()-m.min());m=cv2.resize(m,(L,L))[oy:oy+h,ox:ox+w]
        mn=im.min(-1);bl=(mn>247).astype(np.uint8);k,lab,st,_=cv2.connectedComponentsWithStats(bl,connectivity=4);bo=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0};fo=np.isin(lab,list(bo))
        for i in range(1,k):
            if i not in bo and st[i,4]>25 and m[lab==i].mean()<.5: fo|=lab==i
        a=np.where(fo&(m<.9),0,255).astype(np.uint8);a[(m<.04)&(mn>200)]=0;k,lab,st,_=cv2.connectedComponentsWithStats((a>0).astype(np.uint8));a[np.isin(lab,[j for j in range(1,k) if st[j,4]<.02*(a>0).sum()])]=0
    cv2.imwrite(f'src_{b}.png',np.dstack([im,a]))
