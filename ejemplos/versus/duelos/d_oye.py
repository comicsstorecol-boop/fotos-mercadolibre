import sys,numpy as np,soundfile as sf,sherpa_onnx as so,librosa,fichas as F
M='/home/claude/kit-fabrica/recortador/modelo/';r=so.OfflineRecognizer.from_transducer(encoder=M+'encoder.int8.onnx',decoder=M+'decoder.int8.onnx',joiner=M+'joiner.int8.onnx',tokens=M+'tokens.txt',model_type='nemo_transducer',num_threads=2)
def oye(a,s): a=librosa.resample(a.astype(np.float32),orig_sr=s,target_sr=16000);a=np.concatenate([np.zeros(4000),a,np.zeros(5000)]).astype(np.float32);t=r.create_stream();t.accept_waveform(16000,a);r.decode_stream(t);return t.result.text
if __name__=='__main__':
    for d in sys.argv[1:] or F.ORDEN:
        print('==',d)
        for i in range(14): a,s=sf.read(f'{d}/v/{i:02d}.wav');print(i,F.D[d]['T'][i].replace('*',''),' >> ',oye(a,s))
