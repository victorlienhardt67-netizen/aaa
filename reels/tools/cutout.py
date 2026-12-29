import onnxruntime as ort,numpy as np,cv2,sys,os
C,W,O=sys.argv[1:4]
o=ort.SessionOptions(); o.intra_op_num_threads=4
S=ort.InferenceSession(C+'/models/birefnet.onnx',o,providers=['CPUExecutionProvider'])
n=S.get_inputs()[0].name
# out name, src, crop (fractions x0,y0,x1,y1)
J=[('tweed_suit',W+'/ed_19.jpg',(0,0,.5,1)),('waxed',W+'/ed_09.jpg',(0,0,.5,1)),('waxed2',W+'/ed_09.jpg',(.5,0,1,1)),
('knit_blue',W+'/ed_13.jpg',(0,0,.5,1)),('knit_cream',W+'/ed_07.jpg',(.5,0,1,1)),('check_coat',W+'/ed_17.jpg',(.5,0,1,1)),
('loafers',C+'/raw/loafers.png',(0,0,1,1)),('trousers',C+'/raw/trousers.png',(0,0,1,1)),('tee',W+'/bear_42.jpg',(0,0,1,1)),('apron',W+'/bear_41.jpg',(0,0,1,1)),
('k_suede',W+'/ken_28.jpg',(0,0,1,1)),('k_cap',W+'/ken_34.jpg',(0,0,1,1)),('k_glasses',W+'/ken_40.jpg',(0,0,1,1)),('k_coat',W+'/ken_45.jpg',(0,0,1,1)),('k_loafer',W+'/ken_50.jpg',(0,0,1,1)),
('p_eddie',W+'/ed_18.jpg',(.1,0,1,1)),('p_eddie_walk',W+'/ed_45.jpg',(.28,.08,.56,1)),('p_carmy',W+'/bear_69.jpg',(0,0,1,1)),('p_kendall',W+'/ken_05.jpg',(.3,0,1,1)),('p_kendall_cap',W+'/ken_33.jpg',(.2,0,1,1))]
cells=[]
for nme,src,(a,b,c,d) in J:
    im=cv2.imread(src); h,w=im.shape[:2]; im=im[int(b*h):int(d*h),int(a*w):int(c*w)]; h,w=im.shape[:2]
    x=cv2.cvtColor(cv2.resize(im,(1024,1024),interpolation=cv2.INTER_AREA if max(h,w)>1024 else cv2.INTER_CUBIC),cv2.COLOR_BGR2RGB)/255.
    x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype('f4')
    y=S.run(None,{n:x})[-1].squeeze(); y=1/(1+np.exp(-np.clip(y,-50,50)))
    y=(y-y.min())/(y.max()-y.min()); m=cv2.resize(y.astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1)
    m=np.clip((m-.08)/.84,0,1)
    # decontaminate edges: replace semi-transparent colour with nearby solid colour
    solid=(m>.95).astype('f4'); k=(0,0); num=cv2.GaussianBlur(im.astype('f4')*solid[...,None],k,3); den=cv2.GaussianBlur(solid,k,3)[...,None]
    est=np.where(den>.02,num/np.maximum(den,1e-3),im); im2=np.where(m[...,None]<.95,est,im).clip(0,255).astype('u1')
    ys,xs=np.where(m>.05); p=6; y0,y1,x0,x1=max(ys.min()-p,0),ys.max()+p,max(xs.min()-p,0),xs.max()+p
    r=np.dstack([im2,(m*255).astype('u1')])[y0:y1,x0:x1]; cv2.imwrite(f'{O}/{nme}.png',r); print(nme,r.shape,flush=True)
    s=min(290/r.shape[1],300/r.shape[0]); t=cv2.resize(r,None,fx=s,fy=s,interpolation=cv2.INTER_AREA).astype('f4')
    cell=np.full((330,300,3),(150,170,190),'f4'); al=t[...,3:]/255; hh,ww=t.shape[:2]; cell[24:24+hh,5:5+ww]=cell[24:24+hh,5:5+ww]*(1-al)+t[...,:3]*al
    cell=cell.astype('u1').copy(); cv2.putText(cell,nme,(5,16),0,.5,(0,0,0),1); cells.append(cell)
while len(cells)%7: cells.append(np.zeros_like(cells[0]))
cv2.imwrite(C+'/cuts.jpg',np.vstack([np.hstack(cells[i:i+7]) for i in range(0,len(cells),7)]))
