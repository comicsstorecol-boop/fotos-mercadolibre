import cv2,numpy as np,onnxruntime as ort,glob,os
s=ort.InferenceSession('/home/claude/modelos/isnet.onnx');n=s.get_inputs()[0].name;o=[]
for p in sorted(glob.glob('src/*')):
    im=cv2.imread(p);h,w=im.shape[:2];L=int(max(h,w)*1.06);q=np.full((L,L,3),255,np.uint8);oy,ox=(L-h)//2,(L-w)//2;q[oy:oy+h,ox:ox+w]=im
    x=cv2.resize(q[...,::-1],(1024,1024),interpolation=cv2.INTER_AREA).astype(np.float32)/255-.5;m=s.run(None,{n:x.transpose(2,0,1)[None]})[0].squeeze();m=(m-m.min())/(m.max()-m.min());m=cv2.resize(m,(L,L))[oy:oy+h,ox:ox+w]
    mn=im.min(-1).astype(np.uint8);bl=(mn>238).astype(np.uint8);k,lab,st,_=cv2.connectedComponentsWithStats(bl,connectivity=4)
    borde=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0};fondo=np.isin(lab,list(borde))
    for i in range(1,k):  # huecos blancos encerrados que el modelo tambien ve como fondo
        if i not in borde and st[i,4]>25 and m[lab==i].mean()<.5: fondo|=lab==i
    a=np.where(fondo&(m<.9),0,255).astype(np.uint8);a[(m<.04)&(mn>200)]=0
    k,lab,st,_=cv2.connectedComponentsWithStats((a>0).astype(np.uint8));a[(lab>0)&(lab!=1+np.argmax(st[1:,4]))]=0
    b=os.path.splitext(os.path.basename(p))[0];cv2.imwrite(f'src_{b}.png',np.dstack([im,a]))
    g=np.full((h,w,3),(40,150,40),np.uint8);A=(a/255.)[...,None];v=(im*A+g*(1-A)).astype(np.uint8);o.append(cv2.resize(v,(int(w*800/h),800)));print(b,im.shape)
cv2.imwrite('q/rec.jpg',np.hstack(o))
