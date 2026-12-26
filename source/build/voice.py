"""Reads the captions of film-<level>.json aloud -> film-<level>.bin (mp3 clips end to end) and film-<level>-v.json ({caption:[start,bytes,seconds]}).
Only new captions are read again. Every clip is transcribed back and the clearest of several takes is kept; doubtful ones are listed.
Usage: voice.py g8 <folder with the two unpacked models>  (pip install sherpa-onnx numpy; ffmpeg). Models, from github.com/k2-fsa/sherpa-onnx/releases:
tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2, asr-models/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2024-07-17.tar.bz2"""
import glob,json,os,re,subprocess,sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
SID=0;S='../site/';SAY={'글월은 글이에요. 문자 할 때 문이에요.':'그뤄른 그리에요. 문자 할 때 문이에요.'}  # caption: other spelling, for lines that are misread
ko=lambda x:re.sub(r'[^가-힣]','',x)
def dist(a,b):
    p=list(range(len(b)+1))
    for i,c in enumerate(a,1):
        q=[i]
        for j,d in enumerate(b,1):q.append(min(p[j]+1,q[-1]+1,p[j-1]+(c!=d)))
        p=q
    return p[-1]
def init(d):
    global tts,asr,G
    import sherpa_onnx as s
    M=glob.glob(d+'/sherpa-onnx-supertonic*/')[0];A=glob.glob(d+'/sherpa-onnx-sense*/')[0];G=s.GenerationConfig
    tts=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(*[M+f for f in('duration_predictor.int8.onnx','text_encoder.int8.onnx','vector_estimator.int8.onnx','vocoder.int8.onnx','tts.json','unicode_indexer.bin','voice.bin')]),num_threads=1)))
    asr=s.OfflineRecognizer.from_sense_voice(model=A+'model.int8.onnx',tokens=A+'tokens.txt',language='ko',use_itn=False,num_threads=1)
def one(x):
    best=None
    for speed in(1,.95,1.05,.9):
        g=G();g.sid=SID;g.speed=speed;g.num_steps=12;g.extra={'lang':'ko'};r=tts.generate(SAY.get(x,x),g);a=np.array(r.samples,dtype=np.float32);sr=r.sample_rate
        z=asr.create_stream();z.accept_waveform(sr,a);asr.decode_stream(z);e=dist(ko(x),ko(z.result.text))
        if best is None or e<best[0]:best=(e,a,sr,z.result.text)
        if e<=1:break
    e,a,sr,h=best;on=np.where(np.abs(a)>.01)[0];a=a[max(0,on[0]-int(.04*sr)):on[-1]+int(.12*sr)]
    a=a*min(.95/np.abs(a).max(),.11/np.sqrt((a[np.abs(a)>.01]**2).mean()))
    m=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-ar','24000','-b:a','40k','-map_metadata','-1','-f','mp3','-'],input=a.astype('<f4').tobytes(),capture_output=True,check=True).stdout
    return x,m,round(len(a)/sr,2),e,h
if __name__=='__main__':
    lv,d=sys.argv[1:3];B=S+f'film-{lv}.bin';J=S+f'film-{lv}-v.json';F=json.load(open(S+f'film-{lv}.json'))['f'];T=list(dict.fromkeys(x for f in F.values() for x in f['a']));old={}
    if os.path.exists(J) and '--all' not in sys.argv:
        b=open(B,'rb').read();old={x:(b[o:o+n],s) for x,(o,n,s) in json.load(open(J)).items() if x in T and x not in sys.argv}
    with ProcessPoolExecutor(4,initializer=init,initargs=(d,)) as ex:
        for x,m,s,e,h in ex.map(one,[x for x in T if x not in old]):
            old[x]=(m,s)
            if e>1:print(e,x,'->',h)
    o=0;j={}
    with open(B,'wb') as f:
        for x in T:m,s=old[x];f.write(m);j[x]=[o,len(m),s];o+=len(m)
    json.dump(j,open(J,'w'),ensure_ascii=False,separators=(',',':'));print(len(T),'문장',o//1024,'KB',round(sum(v[2] for v in j.values())),'초')
