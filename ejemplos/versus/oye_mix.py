import sys,numpy as np,soundfile as sf,sherpa_onnx as so,librosa,vs_tiempo as Q
M='/home/claude/kit-fabrica/recortador/modelo/';r=so.OfflineRecognizer.from_transducer(encoder=M+'encoder.int8.onnx',decoder=M+'decoder.int8.onnx',joiner=M+'joiner.int8.onnx',tokens=M+'tokens.txt',model_type='nemo_transducer',num_threads=2)
a,s=sf.read(sys.argv[1],dtype='float32');a=a.mean(1);a=librosa.resample(a,orig_sr=s,target_sr=16000)
for i in range(Q.n_):
    x=np.concatenate([np.zeros(5000),a[int(Q.T0[i]*16000):int(Q.T0[i+1]*16000)],np.zeros(5000)]).astype(np.float32);t=r.create_stream();t.accept_waveform(16000,x);r.decode_stream(t);print(i,t.result.text)
