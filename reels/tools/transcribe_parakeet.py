import sherpa_onnx, soundfile as sf, json, sys, glob, numpy as np
d=glob.glob(sys.argv[1]+'/sherpa*/')[0]
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',joiner=d+'joiner.int8.onnx',tokens=d+'tokens.txt',num_threads=4,model_type='nemo_transducer')
a,sr=sf.read(sys.argv[2],dtype='float32')
s=r.create_stream(); s.accept_waveform(sr,a); r.decode_stream(s)
res=s.result; W=[]
for t,ts in zip(res.tokens,res.timestamps):
    if t.startswith((' ','▁')) or not W: W.append([t.strip(' ▁'),ts])
    else: W[-1][0]+=t
out=[]
for i,(t,ts) in enumerate(W):
    n=W[i+1][1] if i+1<len(W) else len(a)/sr
    out.append({"t":t,"s":round(ts,2),"e":round(min(n-0.02,ts+0.9),2)})
json.dump(out,open(sys.argv[3],'w'),ensure_ascii=False)
print(' '.join(f"{o['t']}@{o['s']}" for o in out))
# level in quiet windows -> music bed?
h=int(.05*sr); e=np.array([20*np.log10(np.sqrt((a[i:i+h]**2).mean())+1e-9) for i in range(0,len(a)-h,h)])
print('rms pct 1/5/20/50/90',np.percentile(e,[1,5,20,50,90]).round(1))
