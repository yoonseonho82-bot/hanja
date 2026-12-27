s=open('v1.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
def span(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
r('<h1>급수한자 학습장 <span class="s">8급</span></h1>','<h1>급수한자 학습장</h1><select id="lv" aria-label="급수 고르기"></select>')
r('.s{color','#lv{font-weight:700}.s{color')
r('한국어문회 한자능력검정시험 8급 배정한자 50자를 익히는','한국어문회 한자능력검정시험 8급부터 배정한자를 급수별로 익히는')
r('퀴즈와 50문항 모의시험을','퀴즈와 급수별 모의시험을')
HAVE=[l for l in "g8 g72 g7 g62 g6 g52 g5 g42 g4 g32 g3 g2".split() if __import__("os").path.exists("../site/"+l+"-s.json")]
r("const KEY='hanja-g8-v1',NEW","const HAVE="+repr(HAVE)+";\n"+"""const LV=[
 {id:'g8',n:'8급',pass:35,ex:{read:24,mean:16,char:8,stroke:2}},
 {id:'g72',n:'7급Ⅱ',pass:42,ex:{read:22,mean:20,char:10,anti:2,blank:2,def:2,stroke:2}},
 {id:'g7',n:'7급',pass:49,ex:{read:32,mean:20,char:10,anti:2,blank:2,def:2,stroke:2}},
 {id:'g62',n:'6급Ⅱ',wl:0,pass:56,ex:{read:32,mean:20,char:9,write:10,anti:2,blank:2,def:2,stroke:3}},
 {id:'g6',n:'6급',wl:2,pass:63,ex:{read:33,mean:15,char:7,write:20,anti:3,blank:3,same:2,homo:2,def:2,stroke:3}},
 {id:'g52',n:'5급Ⅱ',wl:3,pass:70,ex:{read:35,mean:15,char:8,write:20,anti:3,blank:4,same:3,homo:3,def:3,abbr:3,stroke:3}},
 {id:'g5',n:'5급',wl:4,pass:70,ex:{read:35,mean:15,char:8,write:20,anti:3,blank:4,same:3,homo:3,def:3,abbr:3,stroke:3}},
 {id:'g42',n:'4급Ⅱ',wl:5,pass:70,ex:{read:35,mean:15,char:7,write:20,anti:3,blank:5,rad:3,same:3,homo:3,def:3,abbr:3}},
 {id:'g4',n:'4급',wl:6,pass:70,ex:{read:33,mean:15,char:9,write:20,anti:3,blank:5,rad:3,same:3,homo:3,def:3,abbr:3}},
 {id:'g32',n:'3급Ⅱ',wl:7,pass:105,ex:{read:50,mean:18,char:9,write:30,anti:10,blank:10,rad:5,same:5,homo:5,def:5,abbr:3}},
 {id:'g3',n:'3급',wl:8,pass:105,ex:{read:50,mean:18,char:9,write:30,anti:10,blank:10,rad:5,same:5,homo:5,def:5,abbr:3}},
 {id:'g2',n:'2급',wl:10,pass:105,ex:{read:50,mean:18,char:9,write:30,anti:10,blank:10,rad:5,same:5,homo:5,def:5,abbr:3}}
].filter(l=>HAVE.includes(l.id));
const ANTI='大小 東西 南北 父母 兄弟 水火 日月 母子 父子 先後 敎學 男女 左右 前後 上下 天地 內外 出入 問答 老少 春秋 夏冬 手足 強弱 長短 高下 遠近 多少 古今 生死 朝夕 晝夜 分合 苦樂 心身 和戰 言行 善惡 勝敗 輕重 冷熱 賣買 主客 新舊 吉凶 因果 始終 去來 當落 有無 自他 黑白 利害 勞使 知行 曲直 海陸 物心 眞假 增減 加減 得失 單複 斷續 明暗 師弟 貧富 公私 攻防 攻守 授受 收支 往來 呼吸 陰陽 進退 官民 是非 賢愚 喜怒 離合 集散 興亡 安危 異同 與野 干滿 甘苦 乘降 昇降 損益 起伏 哀歡 哀樂 榮辱 緩急 寒暖 寒暑 禍福 虛實 玉石 尊卑 貴賤 親疏 縱橫 表裏 彼此 浮沈 盛衰 深淺 早晩 添削 淸濁 開閉 經緯 剛柔 乾坤 賞罰 存亡 存廢 取捨 愛憎 美醜 首尾 姉妹 祖孫 夫婦 矛盾 需給 伸縮 多寡 濃淡 優劣 君臣 雌雄'.split(' ');
const SAME='道路 土地 海洋 言語 文章 樹木 身體 衣服 算數 計算 正直 根本 永遠 學習 圖畫 生活 出生 郡邑 堂室 家室 洞里 村里 分別 區分 區別 明白 平等 共同 會社 集合 會合 安全 平安 急速 光明 事業 作業 敎訓 題目 分班 等級 規則 法則 法典 思考 思念 競爭 練習 年歲 停止 終末 河川 家屋 家宅 住宅 歌曲 歌唱 兵士 兵卒 調和 變化 變改 寒冷 知識 約束 結束 養育 偉大 過去 過失 充足 種類 兒童 善良 災害 敗亡 敗北 技術 談話 說話 參加 選別 許可 明朗 陸地 情意 規格 首頭 監視 境界 經過 警戒 官吏 權勢 極端 起立 斷絶 單獨 端末 到達 擔任 導引 連絡 連續 連結 毛髮 訪問 保守 保護 報告 備具 悲哀 貧困 想念 狀態 設施 施設 聲音 素朴 純潔 繼承 承繼 試驗 申告 眼目 硏究 榮華 藝術 恩惠 議論 引導 認識 財貨 政治 製作 製造 造作 尊重 存在 增加 志意 至極 眞實 處所 請求 蓄積 貯蓄 侵犯 包容 豊足 賢良 協和 確固 希望 希願 聽聞 居住 恭敬 恒常 憤怒 怨恨 歡喜 憎惡 倉庫 戰鬪 皮革 逃亡 逃避 隆盛 溫暖 災禍 墳墓 疾病 疾患 憂愁 淸淨 書籍 崇高 飢餓 朋友 船舶 巨大 毁損 顔面 和睦 睦和 洗濯 寂靜 雇傭 購買 搬運 休憩 融和 艦艇';
const ABBR=Object.fromEntries('國国 學学 萬万 數数 會会 來来 樂楽 藥薬 對対 圖図 讀読 發発 氣気 區区 號号 畫画 禮礼 醫医 體体 戰戦 團団 當当 獨独 勞労 變変 實実 兒児 惡悪 廣広 舊旧 觀観 關関 價価 鐵鉄 輕軽 爭争 賣売 擧挙 參参 傳伝 寫写 假仮 單単 斷断 檢検 經経 權権 擔担 黨党 燈灯 兩両 滿満 邊辺 佛仏 寶宝 狀状 聲声 續続 壓圧 餘余 榮栄 藝芸 圓円 爲為 應応 將将 濟済 蟲虫 總総 處処 虛虚 驗験 險険 營営 與与 豫予 雜雑 壯壮 點点 靜静 條条 證証 眞真 稱称 歡歓 覺覚 儉倹 龍竜 繼継 巖岩 轉転 錢銭 殘残 彈弾 據拠 鑛鉱 勸勧 歸帰 亂乱 辭辞 屬属 嚴厳 圍囲 隱隠 蓋盖 劍剣 徑径 館舘 鷄鶏 臺台 戀恋 靈霊 爐炉 樓楼 灣湾 拂払 釋釈 雙双 濕湿 讓譲 驛駅 譯訳 鹽塩 莊荘 藏蔵 淺浅 遷迁 觸触 齒歯 澤沢 廢廃 獻献 顯顕 縣県 螢蛍 懷懐 畢毕 龜亀 擇択 竊窃 獵猟 臟臓 贊賛 滯滞 峽峡 惱悩 腦脳 狹狭 膽胆 蠻蛮 壹壱 貳弐 纖繊'.split(' ').filter(x=>!'毕迁'.includes(x[1])).map(x=>[x[0],x[1]]));
const KEY=id=>'hanja-'+id+'-v1',NEW""")
r("let H=[],by={},st={c:{},x:[]}","let L=LV[0],H=[],ALL=[],by={},st={c:{},x:{}}")
r("save2=()=>{};","save2=()=>{},attach=()=>{};")
r("const clean=o=>","const got={},part=id=>({c:Object.fromEntries(Object.entries(st.c).filter(([k])=>by[k].lv===id)),x:st.x[id]||[]});\nconst put=(id,p)=>{Object.assign(st.c,p.c);st.x[id]=p.x};\nconst clean=(o,id)=>")
r("if(by[k]&&v&&","if(by[k]?.lv===id&&v&&")
r("const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(st))}catch{}save2()};","const keep=id=>{try{localStorage.setItem(KEY(id),JSON.stringify(part(id)))}catch{}};\nconst save=id=>{keep(id);save2(id)};")
r("w:o.w+(r===0?1:0)};save()}","w:o.w+(r===0?1:0)};save(by[c].lv)}")
r("Array.from({length:h.s}","Array.from({length:h.n}",3)
r("for(let i=0;i<h.s;i++)","for(let i=0;i<h.n;i++)");r("' / '+h.s+'획'","' / '+h.n+'획'")
r("${h.d?'<p class=\"s\">이 글자는","${h.d===2?`<p class=\"s\">한국 자전에서는 ${h.s}획으로 셉니다. 획순 그림은 글자 모양이 조금 달라 ${h.n}획으로 나옵니다.</p>`:h.d?'<p class=\"s\">이 글자는")
r(": 8급 밖 한자)",": 윗급수 한자)")
r("<h2>8급 배정한자 50자</h2>","<h2>${L.n} 새 한자 ${H.length}자</h2>")
r("${H.length}자 중 ${l}자를 익혔습니다.","${L.n} ${H.length}자 중 ${l}자를 익혔습니다.")
r("const NOPIL=h=>!h.d&&h.s>2&&h.s<10","const NOPIL=h=>!h.d&&h.s>2&&h.s<13")
r("const all=H.flatMap(x=>x.w)","const all=ALL.flatMap(x=>x.w)")
r("pick(hun(h),H.map(hun))","pick(hun(h),ALL.map(hun))")
r("pick(h.c,H.map(x=>x.c))","pick(h.c,ALL.map(x=>x.c))")
r(" const i=Math.floor(Math.random()*h.s),z",""" const W=ALL.flatMap(x=>x.w),snd=x=>x.h.map(a=>a[1]);
 if(k==='anti'||k==='same'){const p=mix(pairs(k))[w||0],i=Math.random()<.5?0:1,a=p[i],q=p[1-i];return{k,c:a,t:k==='anti'?'뜻이 반대되거나 짝이 되는 한자를 고르세요.':'뜻이 비슷한 한자를 고르세요.',a,q,o:pick(a,ALL.filter(x=>x.c!==q&&![...ANTI,...SAME.split(' ')].some(v=>v.includes(q)&&v.includes(x.c))).map(x=>x.c)),n:p+': '+[...p].map(c=>hun(by[c])).join(', ')}}
 if(k==='abbr')return{k,c:h.c,t:'이 한자의 약자(간략하게 쓴 글자)를 고르세요.',a:ABBR[h.c],o:pick(ABBR[h.c],mix(ALL.filter(x=>ABBR[x.c])).map(x=>ABBR[x.c])),n:hun(h)+': '+h.c+' → '+ABBR[h.c]};
 if(k==='rad')return{k,c:h.c,t:'이 한자의 부수를 고르세요.',a:h.r,o:pick(h.r,ALL.filter(x=>x.r!==h.c).map(x=>x.r)),n:hun(h)+'의 부수는 '+h.r+'입니다.'};
 if(k==='homo'){const a=mix(ALL.filter(x=>x.c!==h.c&&snd(x).some(v=>snd(h).includes(v))&&hun(x)!==hun(h)))[0];return a?{k,c:h.c,t:'음은 같은데 뜻이 다른 한자를 고르세요.',a:a.c,o:pick(a.c,ALL.filter(x=>!snd(x).some(v=>snd(h).includes(v))).map(x=>x.c)),n:hun(h)+' – '+hun(a)}:make('mean',h)}
 if(k==='blank'){w??=mix(h.w.filter(x=>x[0].indexOf(h.c)===x[0].lastIndexOf(h.c)))[0];return{k,c:h.c,t:'빈칸에 들어갈 한자를 고르세요.',a:h.c,w:w[0].replace(h.c,'( )'),r:w[1],e:w[2],o:pick(h.c,ALL.filter(x=>!snd(x).some(v=>snd(h).includes(v))).map(x=>x.c)),n:w[0]+' '+w[1]+': '+w[2]}}
 if(k==='def'||k==='write'){w??=mix(h.w)[0];const g=W.filter(x=>x[1]!==w[1]&&x[2]!==w[2]&&x[0].length>1),g1=g.filter(x=>x[0].length===w[0].length),f=new Set(g1.map(x=>x[0])).size>2?g1:g.filter(x=>x[0].length>=Math.min(3,w[0].length)),near=mix(f.filter(x=>[...x[0]].some(c=>w[0].includes(c)))).slice(0,2);
  return{k,c:h.c,t:k==='def'?'뜻에 맞는 한자어를 고르세요.':'굵은 낱말을 한자로 바르게 쓴 것을 고르세요.',a:w[0],r:w[1],e:k==='def'?w[2]:w[3],o:mix([...new Set([w[0],...near.map(x=>x[0]),...mix(f).map(x=>x[0])])].slice(0,4)),n:w[0]+' '+w[1]+': '+w[2]}}
 const i=Math.floor(Math.random()*h.s),z""")
r("const NOPIL","const pairs=k=>(k==='anti'?ANTI:SAME.split(' ')).filter(p=>p&&by[p[0]]&&by[p[1]]&&ALL.includes(by[p[0]])&&ALL.includes(by[p[1]]));\nconst NOPIL")
r("const ask=q=>{const h=by[q.c];return ","const ask=q=>{const h=by[q.c];return q.k==='anti'||q.k==='same'?`<p class=\"ask\"><span class=\"hj\">${q.q}</span> ${hun(by[q.q])}</p>`:['homo','abbr','rad'].includes(q.k)?`<p class=\"ask\"><span class=\"hj\">${q.c}</span> ${hun(h)}</p>`:q.k==='blank'?`<p class=\"ask\"><span class=\"hj\">${q.w}</span> ${q.r}: ${q.e}</p>`:q.k==='def'?`<p class=\"ask\">${q.e}</p>`:q.k==='write'?`<p class=\"ask\">${q.e.replace('{}',`<b>${q.r}</b>`)}</p>`:")
r("q.k==='char'?'hj ':''","['read','mean','stroke'].includes(q.k)?'':'hj '")
r("char:'한자 고르기',stroke","char:'한자 고르기',write:'단어를 한자로',blank:'빈칸 채우기',same:'비슷한 뜻',anti:'반대자',rad:'부수',stroke")
r("only?only.map(c=>by[c]):[...H]","only?only.map(c=>by[c]):[...H]")
r(".slice(0,30).concat(H.slice(0,20)))",".slice(0,30).concat(mix(H).slice(0,20)))")
r("ks=['read','mean','char'];","ks=['read','mean','char','write','blank'];")
r("ks[i%3])","ks[i%5===4?0:(i-(i/5|0))%5])")
span("function newExam()","function examV()","""function newExam(){const ex=L.ex,up=mix(H),low=mix(ALL.filter(h=>h.lv!==L.id)),seen=new Set();
 const src=()=>{const a=mix(H),b=mix(ALL.filter(h=>h.lv!==L.id)),o=[];while(a.length||b.length){if(a.length)o.push(a.pop());if(b.length)o.push(b.pop())}return o};
 const wq=(k,n)=>{const o=[];for(const h of [...src(),...src(),...src()]){if(o.length>=n)break;const w=mix(h.w).find(w=>!seen.has(w[0])&&!w[5]&&w[0].length>1&&(k!=='write'||[...w[0]].every(c=>LV.findIndex(l=>l.id===by[c]?.lv)<=L.wl))&&(k!=='blank'||w[0].split(h.c).length===2));if(w){seen.add(w[0]);o.push(make(k,h,w))}}return o};
 const cs=src(),cq=(k,n)=>Array.from({length:n},()=>make(k,cs.pop()||mix(ALL)[0])),pq=(k,n)=>{const o=[];for(let t=0;o.length<n&&t<200;t++){const q=make(k);if(!o.some(x=>x.q===q.q||x.a===q.q))o.push(q)}return o};
 const q=[];for(const [k,n] of Object.entries(ex))q.push(...(k==='anti'||k==='same'?pq(k,n):k==='stroke'?mix(H.filter(NOPIL)).slice(0,n).map(h=>make(k,h)):k==='abbr'?mix(ALL.filter(h=>ABBR[h.c])).slice(0,n).map(h=>make(k,h)):['mean','char','homo','rad'].includes(k)?cq(k,n):wq(k,n)));exam={done:false,q}}
const XN={read:'독음',mean:'훈음',char:'훈음에 맞는 한자',write:'한자 쓰기',anti:'반대자',blank:'빈칸',same:'비슷한 뜻',homo:'같은 음',def:'뜻풀이',abbr:'약자',rad:'부수',stroke:'필순'};
""")
r("const l=st.x.slice(-5).reverse();","const l=(st.x[L.id]||[]).slice(-5).reverse(),N=Object.values(L.ex).reduce((a,b)=>a+b);")
i=s.index("<h2>8급 모의시험</h2><p>독음 24");j=s.index("</p>",i)
s=s[:i]+"<h2>${L.n} 모의시험</h2><p>${Object.entries(L.ex).map(([k,n])=>XN[k]+' '+n).join(', ')}으로 모두 ${N}문항입니다. ${L.pass}문항 이상 맞히면 합격입니다.${ALL.length>H.length?' 아래 급수 한자도 함께 나옵니다.':''} 연습용이라 모든 문제를 고르기로 바꾸었으며, 문항 구성은 시험 전에 한국어문회 공고로 확인하세요."+s[j:]
r("<h2>8급 모의시험</h2>","<h2>${L.n} 모의시험</h2>")
r("/ 50 · ${e.s>=35?","/ ${N} · ${e.s>=L.pass?")
r("${s>=35?","${s>=L.pass?");r("</span> / 50</p>","</span> / ${Q.length}</p>")
r("n()<50?`답안 내기 (${50-n()}문항","n()<Q.length?`답안 내기 (${Q.length-n()}문항")
r("st.x.push({t:Date.now(),s:Q.filter(q=>q.p===q.a).length});bad.forEach(c=>mark(c,0));save();","(st.x[L.id]??=[]).push({t:Date.now(),s:Q.filter(q=>q.p===q.a).length});bad.forEach(c=>mark(c,0));save(L.id);")
span(" const ref=db.collection","async function boot",""" const S={};
 attach=lv=>{if(S[lv])return;const o=S[lv]={ready:false,busy:false,again:false,last:''},ref=db.collection('data/users/'+id).doc(lv);
  o.push=async()=>{if(!o.ready)return;if(o.busy){o.again=true;return}const j=JSON.stringify(part(lv));if(j===o.last)return;o.busy=true;try{await ref.set(JSON.parse(j));o.last=j;$('#sync').textContent='학습 기록이 계정에 저장되어 다른 기기에서도 이어집니다.'}catch{$('#sync').textContent='계정에 저장하지 못했습니다. 기록은 이 브라우저에 남아 있습니다.'}o.busy=false;if(o.again){o.again=false;o.push()}};
  ref.onSnapshot(s=>{if(s.metadata?.fromCache)return;const old=JSON.stringify(part(lv));if(s.exists)put(lv,merge(part(lv),clean(s.data(),lv)));o.ready=true;const p=part(lv);
   if(JSON.stringify(p)!==old){keep(lv);if(lv===L.id&&(view==='list'||(view==='study'&&!open&&!free))){if(view==='study')next();draw()}}
   if(Object.keys(p.c).length||p.x.length)save2(lv)},()=>{$('#sync').textContent='계정 기록을 불러오지 못했습니다. 기록은 이 브라우저에 저장됩니다.'})};
 save2=lv=>{const o=S[lv];if(!o)return;clearTimeout(o.timer);o.timer=setTimeout(o.push,1200)};
 Object.keys(got).forEach(attach);
}
const strokes={};
async function level(id){
 const i=Math.max(0,LV.findIndex(l=>l.id===id)),need=LV.slice(0,i+1);
 await Promise.all(need.filter(l=>!got[l.id]).map(async l=>{const r=await fetch(l.id+'.json');if(!r.ok)throw 0;const a=await r.json();for(const h of a){h.lv=l.id;by[h.c]=h}let o;try{o=JSON.parse(localStorage.getItem(KEY(l.id)))}catch{}put(l.id,clean(o,l.id));got[l.id]=a;attach(l.id)}));
 if(!strokes[LV[i].id]){const r=await fetch(LV[i].id+'-s.json');if(!r.ok)throw 0;for(const h of await r.json())Object.assign(by[h.c],h);strokes[LV[i].id]=1}
 L=LV[i];H=got[L.id];ALL=need.flatMap(l=>got[l.id]);$('#lv').value=L.id;try{localStorage.setItem('hanja-level',L.id)}catch{}
}
""")
span("async function boot"," addEventListener('hashchange'","""async function boot(d){
 const ok=d&&d.v===2;let want='g8';try{want=localStorage.getItem('hanja-level')||want}catch{}if(ok)want=d.lv;
 $('#lv').innerHTML=LV.map(l=>`<option value="${l.id}">${l.n}</option>`).join('');
 try{await level(want)}catch{app.innerHTML='<h2>한자 자료를 불러오지 못했습니다</h2><button class="p" id="rt">다시 불러오기</button>';$('#rt').onclick=()=>boot(d);return}
 $('#lv').onchange=async e=>{const v=e.target.value;e.target.disabled=true;try{await level(v);quiz=exam=cur=null;open=free=false;draw()}catch{e.target.value=L.id;$('#sync').textContent='그 급수의 자료를 불러오지 못했습니다. 다시 골라 주세요.'}e.target.disabled=false};
 const okq=q=>q?.q?.every?.(x=>by[x.c]);if(ok){if(okq(d.quiz))quiz=d.quiz;if(okq(d.exam))exam=d.exam;mode=KIND[d.mode]?d.mode:'mix';if(by[d.cur]){cur=d.cur;open=!!d.open;free=!!d.free}}
""")
r("${Object.entries(KIND).map(","${Object.entries(KIND).filter(([k])=>!['same','anti'].includes(k)||pairs(k).length>7).map(")
r("quiz=exam=cur=null;","quiz=exam=cur=null;mode='mix';")
r('stroke-linejoin="round" opacity="${op}"/>`','stroke-linejoin="round" opacity="${op}"/>`')
r("${Array.from({length:h.n},(_,i)=>shape(h,i,'#fff')).join('')}</g></svg>","${h.n?Array.from({length:h.n},(_,i)=>shape(h,i,'#fff')).join(''):`<text x=\"512\" y=\"830\" font-size=\"880\" text-anchor=\"middle\" fill=\"#fff\" class=\"hj\">${h.c}</text>`}</g></svg>")
r('<button id="pl">','<button id="pl" ${h.n?\'\':\'hidden\'}>')
r("${h.d===2?","${h.d===3?'<p class=\"s\">이 글자는 획순 자료가 없어 활자로 보여 줍니다.</p>':h.d===2?")
r("function make(k,h,w){","function make(k,h,w){\n if(!w&&['read','blank','def','write'].includes(k)){const g=h.w.filter(x=>x[0].length>1&&(k!=='blank'||x[0].split(h.c).length===2));if(!g.length)k='mean';else w=mix(g)[0]}")
r("({v:1,quiz","({v:2,lv:L.id,quiz")
r("const L=p.getTotalLength","const L=p.getTotalLength") if "const L=p.getTotalLength" in s else None

# --- study = browse every character with the explanation always shown, swipe / arrows to move
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
cut("const queue=()=>","\nconst G=","""const due=()=>{const t=day();return H.filter(h=>st.c[h.c]&&st.c[h.c].d<=t).sort((a,b)=>st.c[a.c].d-st.c[b.c].d||st.c[a.c].t-st.c[b.c].t).map(h=>h.c)};
const PK=()=>'hanja-pos-'+L.id,seq=()=>rev||H.map(h=>h.c);
""")
cut("\nfunction study(){","function list(){","""
function study(){
 if(!cur||by[cur]?.lv!==L.id){let p;try{p=localStorage.getItem(PK())}catch{}cur=by[p]?.lv===L.id?p:H[0].c}
 if(rev&&!rev.includes(cur))rev=null;
 const h=by[cur],S=seq(),i=S.indexOf(cur),d=due().length;if(!rev)try{localStorage.setItem(PK(),cur)}catch{}
 app.innerHTML=`<div class="row pickset"><button data-set="all" aria-pressed="${!rev}">전체 ${H.length}자</button><button data-set="due" aria-pressed="${!!rev}" ${d||rev?'':'disabled'}>복습할 글자 ${d}자</button></div>
 <div id="study"><div class="plate"><div class="row"><span>부수 <span class="hj">${h.r}</span></span><span id="sn">${h.s}획</span></div>${glyph(h)}<div class="row" style="justify-content:center;margin-top:8px"><button id="pl" ${h.n?'':'hidden'}>획순 보기</button></div></div>
 <div><p class="hun">${hun(h)}</p><p class="mn">${h.m}</p>
 <h3>시험에 나올 만한 단어</h3>${words(h)}
 <h3>어원 · ${h.t}${h.q?' <span class="s">(다른 학설 있음)</span>':''}</h3><p>${h.o}</p>
 <h3>헷갈리는 글자</h3><p>${h.x}</p>${h.d===3?'<p class="s">이 글자는 획순 자료가 없어 활자로 보여 줍니다.</p>':h.d===2?`<p class="s">한국 자전에서는 ${h.s}획으로 셉니다. 획순 그림은 글자 모양이 조금 달라 ${h.n}획으로 나옵니다.</p>`:h.d?'<p class="s">이 글자는 획순 자료마다 순서가 조금 다릅니다. 시험 준비에는 교재의 필순을 확인하세요.</p>':''}
 <h3>얼마나 외웠나요?</h3><div class="rate"><button data-r="0">몰랐어요<small class="s">오늘 복습</small></button><button data-r="1">헷갈려요<small class="s">내일 복습</small></button><button data-r="2">알아요<small class="s">${GAP[Math.min(6,(st.c[h.c]?.b||0)+1)]}일 뒤 복습</small></button></div></div></div>
 <div class="mv"><button id="pv" ${i?'':'disabled'}>‹ 이전</button><span id="ps">${i+1} / ${S.length}</span><button id="nx2" class="p" ${i<S.length-1?'':'disabled'}>다음 ›</button></div>`;
 $('#pl').onclick=()=>play(h);$('#pv').onclick=()=>go(-1);$('#nx2').onclick=()=>go(1);
 app.querySelectorAll('[data-set]').forEach(b=>b.onclick=()=>{const v=b.dataset.set==='due';if(v===!!rev)return;rev=v?due():null;cur=rev?rev[0]:null;draw();scrollTo(0,0)});
 app.querySelectorAll('[data-r]').forEach(b=>b.onclick=()=>{mark(h.c,+b.dataset.r);if(!go(1))draw()});
}
function go(n){const S=seq(),c=S[S.indexOf(cur)+n];if(!c)return false;cur=c;draw();scrollTo(0,0);
 if(!matchMedia('(prefers-reduced-motion:reduce)').matches)$('#study').animate([{transform:`translateX(${n*48}px)`,opacity:.2},{transform:'none',opacity:1}],{duration:170,easing:'ease-out'});return true}
{let t=null;app.addEventListener('touchstart',e=>{t=view==='study'&&e.touches.length===1?[e.touches[0].clientX,e.touches[0].clientY]:null},{passive:true});
 app.addEventListener('touchend',e=>{if(!t)return;const x=e.changedTouches[0].clientX-t[0],y=e.changedTouches[0].clientY-t[1];t=null;if(Math.abs(x)>50&&Math.abs(x)>1.5*Math.abs(y))go(x<0?1:-1)},{passive:true});
 app.addEventListener('touchcancel',()=>t=null);
 addEventListener('keydown',e=>{if(view==='study'&&!e.target.closest('select')&&!e.altKey&&!e.ctrlKey&&!e.metaKey){if(e.key==='ArrowRight')go(1);if(e.key==='ArrowLeft')go(-1)}})}
""")
r("cur=null,open=false,free=false,quiz","cur=null,rev=null,quiz")
r("cur=b.dataset.c;free=open=true;location.hash='study'","cur=b.dataset.c;rev=null;location.hash='study'")
r("if(view!=='study'&&free){free=false;cur=null}","")
r("(view==='list'||(view==='study'&&!open&&!free))){if(view==='study')next();draw()}","view==='list')draw()")
r("quiz=exam=cur=null;mode='mix';open=free=false;","quiz=exam=cur=rev=null;mode='mix';")
r("{cur=d.cur;open=!!d.open;free=!!d.free}","cur=d.cur")
r("mode,cur,open,free}","mode,cur}")
r("틀린 글자는 오늘 복습에 다시 나옵니다:","틀린 글자는 공부의 '복습할 글자'에 모입니다:")
r("<p>틀린 글자는 오늘 복습에 다시 나옵니다.</p>","<p>틀린 글자는 공부의 '복습할 글자'에 모입니다.</p>")
r("footer{padding-block",""".pickset{margin:10px 0}.pickset button{min-height:40px;padding:4px 14px;font-size:15px}.pickset [aria-pressed=true]{border:2px solid var(--ink);font-weight:700}
#study{touch-action:pan-y}
.mv{position:sticky;bottom:0;z-index:2;display:grid;grid-template-columns:1fr auto 1fr;gap:12px;align-items:center;background:var(--bg);border-top:1px solid var(--line);padding:10px 0 calc(10px + env(safe-area-inset-bottom))}.mv span{min-width:76px;text-align:center;font-variant-numeric:tabular-nums}
footer{padding-block""")
r(".plate svg{max-width:270px}",".plate{padding:12px 14px}.plate svg{max-width:190px}")

# --- compact phone layout + full screen
r("""<div class="plate"><div class="row"><span>부수 <span class="hj">${h.r}</span></span><span id="sn">${h.s}획</span></div>${glyph(h)}<div class="row" style="justify-content:center;margin-top:8px"><button id="pl" ${h.n?'':'hidden'}>획순 보기</button></div></div>
 <div><p class="hun">${hun(h)}</p><p class="mn">""","""<div class="plate">${glyph(h)}<div class="pi"><p class="hun">${h.h.map(a=>a.join(' ')).join('<br>')}</p><p>부수 <span class="hj">${h.r}</span> · <span id="sn">${h.s}획</span></p><button id="pl" ${h.n?'':'hidden'}>획순 보기</button></div></div>
 <div><p class="mn">""")
r("전체 ${H.length}자</button>","모든 글자 ${H.length}</button>")
r("복습할 글자 ${d}자</button></div>","""복습 ${d}</button>${document.fullscreenEnabled?`<button id="fs">${document.fullscreenElement?'원래 크기':'크게 보기'}</button>`:''}</div>""")
r("$('#pl').onclick=()=>play(h);","$('#pl').onclick=()=>play(h);if($('#fs'))$('#fs').onclick=async e=>{const b=e.currentTarget;try{await(document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen({navigationUI:'hide'}))}catch{b.textContent='이 화면에서는 안 됩니다'}};")
r("addEventListener('hashchange',route);","addEventListener('hashchange',route);document.addEventListener('fullscreenchange',()=>{const b=$('#fs');if(b)b.textContent=document.fullscreenElement?'원래 크기':'크게 보기'});")
r("공부의 '복습할 글자'에","공부의 '복습'에",2)
r(".plate svg{display:block;width:100%;max-width:400px;",".plate svg{display:block;width:100%;max-width:clamp(180px,calc(100vh - 360px),400px);")
r(".pickset{margin:10px 0}",".pickset{margin:10px 0}#fs{margin-left:auto}.pi{display:flex;flex-wrap:wrap;gap:6px 16px;align-items:center;margin-top:12px}.pi p{margin:0}.pi .hun{flex:1 0 100%}")
i=s.index("@media(max-width:640px){");j=s.index("\n",i)
s=s[:i]+"""@media(max-width:640px){header{padding-block:6px;flex-wrap:nowrap;gap:10px}h1{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}nav{order:-1;flex:1;gap:0}nav a{flex:1 0 auto;text-align:center;padding:9px 3px;font-size:15px}#lv{flex:none;min-height:40px;padding:4px 6px}
#study{grid-template-columns:minmax(0,1fr)}.pickset{margin:4px 0 8px;gap:6px}.pickset button{padding:4px 10px;font-size:14px}
.plate{position:static;margin-bottom:10px;padding:10px;display:grid;grid-template-columns:minmax(0,150px) minmax(0,1fr);gap:14px;align-items:center}.pi{margin:0;display:block}.pi .hun{font-size:27px;line-height:1.2}.pi p{margin-bottom:6px}
.mn{padding:10px 12px;font-size:17px;line-height:1.5;margin-bottom:0}#study h3{margin-top:12px}.w{padding:8px 0}
.mv{padding:7px 0 calc(7px + env(safe-area-inset-bottom))}}"""+s[j:]

# --- centred glyph, meaning right below it; full-screen icon in the header; review buttons only when there is something to review
r("""${glyph(h)}<div class="pi"><p class="hun">${h.h.map(a=>a.join(' ')).join('<br>')}</p><p>부수 <span class="hj">${h.r}</span> · <span id="sn">${h.s}획</span></p><button id="pl" ${h.n?'':'hidden'}>획순 보기</button></div>""","""<div class="pi"><span>부수 <span class="hj">${h.r}</span></span><span id="sn">${h.s}획</span></div>${glyph(h)}<p class="hun">${hun(h)}</p><button id="pl" ${h.n?'':'hidden'}>획순 보기</button>""")
i=s.index("${document.fullscreenEnabled?`<button");j=s.index("</div>",i);s=s[:i]+s[j:]
r("""<div class="row pickset">""","""<div class="row pickset" ${d||rev?'':'hidden'}>""")
i=s.index("if($('#fs'))$('#fs').onclick");j=s.index("$('#pv').onclick",i);s=s[:i]+s[j:]
r("""document.addEventListener('fullscreenchange',()=>{const b=$('#fs');if(b)b.textContent=document.fullscreenElement?'원래 크기':'크게 보기'});""","""$('#fs').hidden=!document.fullscreenEnabled;$('#fs').onclick=async()=>{try{await(document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen({navigationUI:'hide'}))}catch{$('#fs').hidden=true}};
 document.addEventListener('fullscreenchange',()=>{const f=!!document.fullscreenElement,b=$('#fs');b.title=f?'원래 크기':'크게 보기';b.setAttribute('aria-label',b.title);b.setAttribute('aria-pressed',f)});""")
r("</nav></header>","""</nav><button id="fs" title="크게 보기" aria-label="크게 보기" hidden><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/></svg></button></header>""")
r("#fs{margin-left:auto}.pi{display:flex;flex-wrap:wrap;gap:6px 16px;align-items:center;margin-top:12px}.pi p{margin:0}.pi .hun{flex:1 0 100%}","#fs{padding:0;width:44px;display:grid;place-items:center}#fs[aria-pressed=true]{background:var(--ink);color:var(--bg)}.pi{display:flex;justify-content:space-between}.plate{text-align:center}.plate .hun{margin:10px 0}.plate svg#gl{cursor:pointer}")
r("$('#pl').onclick=()=>play(h);","$('#pl').onclick=()=>play(h);if(h.n)$('#gl').onclick=()=>play(h);")
i=s.index(".plate{position:static;margin-bottom:10px;padding:10px;display:grid");j=s.index("\n",i)
s=s[:i]+""".plate{position:relative;top:auto;margin:6px 0 10px;padding:12px}.plate svg#gl{max-width:clamp(130px,calc(100vh - 478px),min(232px,calc(100vw - 170px)))}.pi{position:absolute;inset:12px 14px auto;pointer-events:none;font-size:15px}.plate .hun{font-size:34px;line-height:1.15;margin:8px 0 0}#pl{position:absolute;right:6px;top:36px;font-size:13px;min-height:44px;padding:4px 8px;border:0;text-decoration:underline;text-underline-offset:4px}#fs{width:40px;min-height:40px;flex:none}"""+s[j:]
r("header{padding-block:6px;flex-wrap:nowrap;gap:10px}","header{padding-block:6px;flex-wrap:nowrap;gap:6px}")

# --- phone held sideways: glyph, meaning and stroke button all fit above the bottom bar
s=s.replace("</style>","""@media(min-width:641px) and (max-height:520px){header{padding-block:4px}.pickset{margin:4px 0}.plate{position:sticky;top:4px;padding:10px}.plate svg#gl{max-width:clamp(100px,calc(100vh - 216px),280px)}.pi{position:absolute;inset:10px 14px auto;pointer-events:none}.plate .hun{font-size:28px;margin:6px 0 0}#pl{position:absolute;right:6px;top:34px;font-size:13px;border:0;padding:4px 8px;text-decoration:underline;text-underline-offset:4px}.mn{padding:8px 12px;font-size:17px}#study h3{margin-top:10px}.mv{padding:5px 0}}
</style>""",1)

# --- characters that only have pen-line stroke data rest in the brush-style font; pen lines appear only while the strokes are played
T="""`<text x="512" y="830" font-size="880" text-anchor="middle" fill="#fff" class="hj">${h.c}</text>`"""
r("<g>${h.n?Array.from({length:h.n},(_,i)=>shape(h,i,'#fff')).join(''):"+T+"}</g></svg>`;","<g>${h.n&&!h.k?Array.from({length:h.n},(_,i)=>shape(h,i,'#fff')).join(''):still(h)}</g></svg>`;")
r("const glyph=h=>","const still=h=>"+T+";\nconst glyph=h=>")
r("await new Promise(r=>setTimeout(r,130))}\n}","await new Promise(r=>setTimeout(r,130))}\n if(h.k){await new Promise(r=>setTimeout(r,900));if(me===run&&g.isConnected)g.innerHTML=still(h)}\n}")
r("敎·靑은 ","일부 글자는 ")

# --- rating buttons live in the bottom bar with 이전/다음, and the bar never scrolls away
i=s.index(""" <h3>얼마나 외웠나요?</h3><div class="rate">""");j=s.index("</div></div></div>",i)
R=s[i+len(" <h3>얼마나 외웠나요?</h3>"):j]+"</div>"
s=s[:i]+"</div></div>"+s[j+len("</div></div></div>"):]
R=R.replace('<div class="rate">','<div class="rate" role="group" aria-label="얼마나 외웠나요?">')
r('<div class="mv"><button id="pv"','<div class="mv">'+R+'<button id="pv"')
r("calc(100vh - 478px)","calc(100vh - 530px)")
s=s.replace("</style>",""".mv{position:fixed;inset:auto 0 0;padding-inline:max(16px,3vw,calc((100vw - 1120px)/2 + 3vw));grid-template-columns:minmax(0,1fr) minmax(0,3fr) auto minmax(0,1fr)}
.mv .rate{margin:0;order:1}#pv{order:0}#ps{order:2}#nx2{order:3}.mv button{padding:4px 6px}.mv .rate button{line-height:1.2;font-size:15px}.mv .rate small{font-size:12px}
body:has(.mv){padding-bottom:76px}
@media(max-width:640px){.mv{grid-template-columns:1fr auto 1fr;gap:7px 12px}.mv .rate{grid-column:1/-1;order:-1}body:has(.mv){padding-bottom:124px}}
</style>""",1)

# --- today's review: notice when the app opens (or comes back on a new day), and when the review list is finished
r("function study(){","""const tell=(t,m,bs)=>{const d=$('#tell');d.innerHTML=`<h2>${t}</h2><p>${m}</p>`+bs.map(([b],i)=>`<button ${i?'':'class="p"'} data-i="${i}">${b}</button>`).join('');d.querySelectorAll('button').forEach(b=>b.onclick=()=>{d.close();bs[b.dataset.i][1]?.()});if(!d.open)d.showModal()};
const review=async id=>{try{if(id!==L.id){await level(id);quiz=exam=null;mode='mix'}}catch{return}rev=due();if(!rev.length)rev=null;cur=rev?rev[0]:null;if(view==='study')draw();else location.hash='study';scrollTo(0,0)};
let told=0;
const greet=()=>{told=day();const a=LV.map(l=>{let n=0;try{n=Object.values(JSON.parse(localStorage.getItem(KEY(l.id)))?.c||{}).filter(v=>v.d<=told).length}catch{}return[l,n]}).filter(x=>x[1]);if(!a.length)return;
 a.sort((x,y)=>(y[0].id===L.id)-(x[0].id===L.id));tell('오늘 복습할 글자가 '+a.reduce((n,x)=>n+x[1],0)+'자 있습니다','먼저 복습하고 새 글자를 보면 오래 기억에 남습니다.',[...a.map(([l,n])=>[l.n+' '+n+(l===BS?'개':'자')+' 복습하기',()=>review(l.id)]),['나중에 하기']])};
const finish=()=>{const n=due().length;if(n)tell('아직 '+n+'자가 남았습니다','몰랐던 글자를 한 번 더 보세요.',[['다시 복습하기',()=>review(L.id)],['그만하기',()=>{rev=cur=null;draw();scrollTo(0,0)}]]);else tell('오늘 복습을 마쳤습니다',L.n+' 글자를 이어서 볼 수 있습니다.',[['이어서 공부하기',()=>{rev=cur=null;draw();scrollTo(0,0)}]])};
function study(){""")
r("if(!go(1))draw()})","if(!go(1)){draw();if(rev)finish()}})")
r("route();window.claude?.hot?.snapshot","route();greet();document.addEventListener('visibilitychange',()=>{if(!document.hidden&&day()!==told&&!(view==='exam'&&exam)){if(view==='study')draw();greet()}});window.claude?.hot?.snapshot")
r('<footer class="s">','<dialog id="tell"></dialog>\n<footer class="s">')
s=s.replace("</style>","""#tell{width:min(340px,calc(100vw - 32px));max-height:calc(100vh - 32px);overflow:auto;border:0;border-radius:12px;padding:20px;background:var(--bg);color:var(--ink)}#tell::backdrop{background:#0009}#tell h2{font-size:22px;line-height:1.3;margin:0 0 8px}#tell button{display:block;width:100%;margin-top:8px}
</style>""",1)
# ---- study friends: 먹방울, 범이, 곰쌤 or the plain screen (pictures: ../pal/draw.js)
s=s.replace("stroke=\"#ffffff70\" stroke-width=\"4\" fill=\"none\"><path d=\"M6 6H1018V1018H6Z\" stroke=\"#fff\"","stroke=\"currentColor\" stroke-width=\"4\" fill=\"none\"><path d=\"M6 6H1018V1018H6Z\"").replace('<path stroke-dasharray="18 18"','<path opacity=".44" stroke-dasharray="18 18"')
s=s.replace("'#fff'","'currentColor'").replace('text-anchor="middle" fill="#fff"','text-anchor="middle" fill="currentColor"').replace('stroke="#fff" stroke-width="190"','stroke="currentColor" stroke-width="190"')
r('<footer class="s">','<dialog id="pick" aria-labelledby="pkh"></dialog><div id="pop" aria-hidden="true"></div>\n<footer class="s"><p><button id="pb">공부 친구 바꾸기</button></p>')
span("const tell=","const review=",r"""const PALS={meok:['먹방울','선비 갓','노란 목도리'],beom:['범이','임금 왕 목걸이','보자기 망토'],gom:['곰쌤','훈장님 모자','빨간 한자책']};
// 내 그림: pictures picked on this device, kept in IndexedDB (hanja-mine) and never sent anywhere. {id,p:{brush,...}}; one picture = one friend.
// A 2:1 picture with empty lines between 4 x 2 cells is a sheet of poses: brush hmm joy ok / p2 p3 stamp (last cell unused). Any other picture is used in every place.
const MINE=/^my\d/,MY={},POSE=['brush','hmm','joy','ok','p2','p3','stamp'];
const mdb=(mode,f)=>new Promise((ok,no)=>{const q=indexedDB.open('hanja-mine',1);q.onupgradeneeded=()=>q.result.createObjectStore('f',{keyPath:'id'});q.onerror=q.onblocked=()=>no(q.error);q.onsuccess=()=>{const d=q.result,t=d.transaction('f',mode),x=f(t.objectStore('f'));t.oncomplete=()=>{d.close();ok(x.result)};t.onerror=t.onabort=()=>{d.close();no(t.error)}}});
// name under a picture: its file name without folder, number in front and ending; names a camera or messenger made are not shown
const naming=f=>{const n=f.normalize('NFC').split('/').pop().replace(/\.[a-z0-9]+$/i,'').replace(/[<>&"'`]/g,'').replace(/^\d+[\s._-]+(?=\D)/,'').replace(/_/g,' ').trim();return!n||/^(img|image|photo|picture|dsc|pxl|screenshot|kakaotalk|스크린샷|사진)?[\s\d().-]*$/i.test(n)||/^(screenshot|kakaotalk|pxl)/i.test(n)?'':[...n].slice(0,12).join('')};
const putMine=m=>{const n=m.n||'내 그림';MY[m.id]=m.p;PALS[m.id]=m.p.joy?[n,'특별한 모습','새로운 모습']:[n,'완주','50자']};
const loadMine=()=>Promise.race([(async()=>{for(const m of await mdb('readonly',s=>s.getAll()))putMine(m)})(),new Promise(z=>setTimeout(z,3000))]).catch(()=>{}).then(()=>{if(MINE.test(PAL)&&!MY[PAL]){delete PALS[PAL];PAL=null;dress()}});
const cutMine=async file=>{const im=new Image(),u=URL.createObjectURL(file);try{im.src=u;await im.decode();const W=im.naturalWidth,H=im.naturalHeight;if(!W||!H)throw 0;
 const cv=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c},draw=(x,y,w,h)=>{const c=cv(320,320),k=Math.min(320/w,320/h);c.getContext('2d').drawImage(im,x,y,w,h,(320-w*k)/2,(320-h*k)/2,w*k,h*k);return c.toDataURL('image/webp',.9)};
 let grid=W===2*H&&H>=200;if(grid){const c=cv(800,400),g=c.getContext('2d',{willReadFrequently:true});g.drawImage(im,0,0,800,400);const a=g.getImageData(0,0,1,1).data,same=(x,y,w,h)=>{const d=g.getImageData(x,y,w,h).data;for(let i=0;i<d.length;i+=4)if(a[3]<9?d[i+3]>24:Math.abs(d[i]-a[0])+Math.abs(d[i+1]-a[1])+Math.abs(d[i+2]-a[2])>60)return false;return true};grid=same(200,0,1,400)&&same(400,0,1,400)&&same(600,0,1,400)&&same(0,200,800,1)}
 return grid?Object.fromEntries(POSE.map((k,i)=>[k,draw(i%4*W/4,(i>>2)*H/2,W/4,H/2)])):{brush:draw(0,0,W,H)}}finally{URL.revokeObjectURL(u)}};
// a zip picked from the files: the pictures inside, read here on the device (stored or deflated entries)
const unzip=async f=>{const b=await f.arrayBuffer(),v=new DataView(b),u=new Uint8Array(b);if(b.byteLength<22||v.getUint32(0,true)!==0x04034b50)return[f];
 let e=b.byteLength-22;while(e>=0&&v.getUint32(e,true)!==0x06054b50)e--;if(e<0)throw 0;const L=[];let p=v.getUint32(e+16,true);
 for(let i=v.getUint16(e+10,true);i--;){const how=v.getUint16(p+10,true),n=v.getUint32(p+20,true),nl=v.getUint16(p+28,true),at=v.getUint32(p+42,true),name=new TextDecoder().decode(u.subarray(p+46,p+46+nl)),x=/\.(png|jpe?g|webp|gif)$/i.exec(name);
  if(x&&!/(^|\/)(\.|__MACOSX)/.test(name)){const s=at+30+v.getUint16(at+26,true)+v.getUint16(at+28,true),c=new Blob([u.subarray(s,s+n)]),y='image/'+x[1].toLowerCase().replace('jpg','jpeg');L.push([name,()=>how?new Response(c.stream().pipeThrough(new DecompressionStream('deflate-raw'))).blob().then(z=>z.slice(0,z.size,y)):c.slice(0,c.size,y)])}
  p+=46+nl+v.getUint16(p+30,true)+v.getUint16(p+32,true)}
 if(!L.length)throw 0;return L.sort((a,b)=>a[0]<b[0]?-1:1).map(x=>Object.assign(x[1],{nm:x[0]}))};
let PAL=null;try{PAL=localStorage.getItem('hanja-pal')}catch{}if(MINE.test(PAL))PALS[PAL]=['내 그림','완주','50자'];if(PAL!=='none'&&!PALS[PAL])PAL=null;
const face0=(id,k)=>MINE.test(id)?MY[id]?.[k]||MY[id]?.brush||'':`pal/${id}-${k}.webp`,on=()=>PALS[PAL],pic=(k,c='')=>on()?`<img class="fr ${c}" src="${face0(PAL,k)}" alt="">`:'';
const tone=[...document.querySelectorAll('meta[name=theme-color]')].map(m=>[m,m.content]);
const dress=()=>{const e=document.documentElement;if(on())e.dataset.pal=PAL;else delete e.dataset.pal;tone.forEach(([m,c])=>m.content=on()?'#fff8ea':c)};dress();
const pickPal=then=>{const d=$('#pick');let del=false,msg='';
 const btn=k=>`<button data-p="${k}" aria-pressed="${PAL===k}"><img src="${face0(k,'brush')}" alt="">${del&&MINE.test(k)?'지우기':PALS[k][0]}</button>`;
 const show=()=>{const m=Object.keys(MY).sort(),y=d.scrollTop;d.innerHTML=`<h2 id="pkh">누구랑 같이 공부할까요?</h2><div class="trio">${Object.keys(PALS).filter(k=>!MINE.test(k)).map(btn).join('')}</div>
<div class="mya"><label class="add">사진에서 넣기<input type="file" accept="image/*" multiple></label><label class="add">파일에서 넣기<input type="file" id="fl" multiple></label>${m.length?`<button id="dl">${del?'그만 지우기':'내 그림 지우기'}</button>`:''}</div><p class="s" role="status">${msg||'내려받은 그림은 파일에서 고르세요. 압축 파일(zip)도 됩니다. 이 기기에만 저장되고, 인터넷에 올라가지 않습니다.'}</p>${m.length?`<div class="trio${del?' del':''}" id="my">${m.map((k,i)=>btn(k).replace('<button ',`<button aria-label="${PALS[k][0]==='내 그림'?'내 그림 '+(i+1):PALS[k][0]}${del?' 지우기':''}" `)).join('')}</div>`:''}
<button data-p="none" aria-pressed="${PAL==='none'}">친구 없이 기본 화면으로</button><p class="s">나중에 언제든 바꿀 수 있고, 공부한 기록은 그대로입니다.</p>`;d.scrollTop=y;
 d.querySelectorAll('[data-p]').forEach(b=>b.onclick=async()=>{const k=b.dataset.p;if(!del||!MINE.test(k)){PAL=k;d.close();return}try{await mdb('readwrite',s=>s.delete(k));delete MY[k];delete PALS[k];if(PAL===k)PAL=null;msg='지웠습니다.';del=Object.keys(MY).length>0}catch{msg='지우지 못했습니다. 다시 눌러 주세요.'}show()});
 if(m.length)$('#dl').onclick=()=>{del=!del;msg=del?'지울 그림을 누르세요.':'';show()};
 d.querySelectorAll('input').forEach(q=>q.onchange=async e=>{const got=[...e.target.files],fs=[];if(!got.length)return;d.querySelectorAll('input').forEach(x=>x.disabled=true);d.querySelector('[role=status]').textContent='그림을 넣는 중입니다.';let ok=0,bad=0,full=false,many=false;const t0=Date.now();for(const f of got)try{const a=await unzip(f);if(a.length>30)many=true;else fs.push(...a)}catch{bad++}
  for(const[i,f]of fs.entries()){if(Object.keys(MY).length>=30){full=true;break}let p;try{p=await cutMine(typeof f==='function'?await f():f)}catch{bad++;continue}const same=Object.keys(MY).find(k=>MY[k].brush===p.brush&&MY[k].joy===p.joy),m={id:same||'my'+(t0+i),p,n:naming(f.nm||f.name||'')};try{await mdb('readwrite',s=>s.put(m));putMine(m);ok++}catch{full=true;break}}
  navigator.storage?.persist?.().catch(()=>{});del=false;msg=[ok&&`그림 ${ok}개를 넣었습니다. 같이 공부할 친구를 누르세요.`,bad&&`${bad}개는 읽지 못했습니다.`,full&&'자리가 모자라 다 넣지 못했습니다. 안 쓰는 그림을 지워 주세요.',many&&'그림이 30개보다 많은 파일은 넣을 수 없습니다. 대표 그림 파일을 골라 주세요.'].filter(Boolean).join(' ');show()})};
 show();d.onclose=()=>{PAL??='none';try{localStorage.setItem('hanja-pal',PAL)}catch{}dress();draw();then?.()};d.showModal()};
$('#pb').onclick=()=>pickPal();
let popT;const pop=r=>{if(!on())return;const p=$('#pop');p.innerHTML=pic(['ok','hmm','joy'][r])+`<span>${['괜찮아요, 오늘 또 봐요','내일 다시 봐요','참 잘했어요!'][r]}</span>`;p.className='';void p.offsetWidth;p.className='go';clearTimeout(popT);popT=setTimeout(()=>p.className='',1400)};
// 외움 = b>=3, as in the character list
const known=()=>LV.reduce((n,l)=>{try{return n+Object.values(JSON.parse(localStorage.getItem(KEY(l.id)))?.c||{}).filter(v=>v.b>=3).length}catch{return n}},0),full=()=>H.every(h=>st.c[h.c]?.b>=3),wear=()=>full()?'p3':known()>=50?'p2':'brush';
const DK='hanja-days',days=()=>{try{const a=JSON.parse(localStorage.getItem(DK));return Array.isArray(a)?a.filter(Number.isInteger):[]}catch{return[]}},stampDay=()=>{try{localStorage.setItem(DK,JSON.stringify([...new Set([...days(),day()])].sort((a,b)=>a-b).slice(-400)))}catch{}};
const week=()=>{const t=day(),m=t-(t+3)%7,a=days();return`<div class="wk">${[...'월화수목금토일'].map((c,i)=>`<span>${c}<i class="${a.includes(m+i)?'hj on':''}" ${a.includes(m+i)?'role="img" aria-label="복습함"':''}>${a.includes(m+i)?'學':''}</i></span>`).join('')}</div>`};
const goal=()=>{const n=known(),h=H.filter(x=>st.c[x.c]?.b>=3).length,[a,b,t]=n<50?[n,50,PALS[PAL][2]]:[h,H.length,L.n+' '+PALS[PAL][1]];return a>=b?`<p>${L.n}을 모두 외웠어요!</p>`:`<p>${t}까지 ${b-a}자 남았어요</p><progress max="${b}" value="${a}"></progress>`};
const tell=(t,m,bs,k,x='')=>{const d=$('#tell');d.innerHTML=(k?pic(k):'')+`<h2>${t}</h2><p>${m}</p>`+x+bs.map(([b],i)=>`<button ${i?'':'class="p"'} data-i="${i}">${b}</button>`).join('');d.querySelectorAll('button').forEach(b=>b.onclick=()=>{d.close();bs[b.dataset.i][1]?.()});if(!d.open)d.showModal();d.scrollTop=0};
""")
r("['나중에 하기']])};","['나중에 하기']],'joy')};")
r("rev=cur=null;draw();scrollTo(0,0)}]]);else tell(","rev=cur=null;draw();scrollTo(0,0)}]],'ok');else{stampDay();tell(")
r("[['이어서 공부하기',()=>{rev=cur=null;draw();scrollTo(0,0)}]])};","[['이어서 공부하기',()=>{rev=cur=null;draw();scrollTo(0,0)}]],'stamp',on()?week()+goal():'')}};")
r('<p class="mn">${h.m}</p>','<div class="say"><p class="mn">${h.m}</p>${on()?`<button class="fb" aria-label="공부 친구 바꾸기" title="공부 친구 바꾸기">${pic(wear())}</button>`:\'\'}</div>')
r("$('#pl').onclick=()=>play(h);","$('#pl').onclick=()=>play(h);if(on())app.querySelector('.fb').onclick=()=>pickPal();")
r("mark(h.c,+b.dataset.r);if","mark(h.c,+b.dataset.r);pop(+b.dataset.r);if")
r("app.innerHTML=`<h2>${Q.length}문제 중","app.innerHTML=pic(bad.length>Q.length*.3?'ok':'joy','big')+`<h2>${Q.length}문제 중")
r("""${d?`<p class="mn" style="margin-top:14px" role="status">""","""${d?`<div class="say" style="margin:14px 0 10px"><p class="mn" role="status">""")
r("""<br>${q.n}</p><button class="p" id="nx">""","""<br>${q.n}</p>${pic(q.p===q.a?'joy':'ok')}</div><button class="p" id="nx">""")
r("app.innerHTML=(exam.done?`<h2>","app.innerHTML=(exam.done?pic(s>=L.pass?'joy':'ok','big')+`<h2>")
r("route();greet();document","route();PAL?greet():pickPal(greet);document")
r("day()!==told&&!(view==='exam'&&exam)","day()!==told&&!$('#pick').open&&!(view==='exam'&&exam)")
s=s.replace("</style>","""dialog{color:var(--ink)}#pick{width:min(480px,calc(100vw - 24px));max-height:calc(100vh - 24px);overflow:auto;border:0;border-radius:20px;padding:20px 16px;background:#fff8ea;color:#2c3157;color-scheme:light;text-align:center}#pick::backdrop{background:#0009}#pick h2{font:400 26px/1.25 "Hanja Round","IBM Plex Sans KR",sans-serif;margin:0 0 14px}#pick button{border:3px solid transparent;border-radius:16px;width:100%;background:#fff}#pick .trio{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin-bottom:8px}#pick #my button{font-family:system-ui,sans-serif;font-weight:700;font-size:17px;overflow-wrap:anywhere}#pick .del button{border:3px dashed #b8291c;color:#b8291c}#pick .mya{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:4px}#pick #dl{flex-basis:100%;min-height:44px}#pick .mya>*{flex:1;min-width:0;display:grid;place-items:center;min-height:52px;border:2px solid #d9c9a4;border-radius:16px;background:#fff;color:inherit;font:400 18px/1.3 "Hanja Round","IBM Plex Sans KR",sans-serif;cursor:pointer;padding:4px 6px}#pick .add{position:relative;background:#2c3157;border-color:#2c3157;color:#fff}#pick .add input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:pointer}#pick .add:focus-within{outline:3px solid #1f66b5;outline-offset:2px}#pick [role=status]{margin:6px 0 12px}#pick .trio button{padding:10px 2px 8px;font:400 20px/1.3 "Hanja Round","IBM Plex Sans KR",sans-serif}#pick [data-p=meok]{background:#bfe3f5}#pick [data-p=beom]{background:#a8e0d1}#pick [data-p=gom]{background:#f9d27a}#pick [aria-pressed=true]{border-color:#2c3157}#pick img{display:block;width:100%;aspect-ratio:1;object-fit:contain;margin-bottom:4px}#pick p{margin:10px 0 0;color:#5d6079}
.say{display:flex;align-items:center;gap:14px}.say .mn{flex:1;margin:0;position:relative}.fb{flex:none;padding:0;border:0;background:none}.say img{display:block;flex:none;width:clamp(92px,12vw,140px);height:auto}#tell>img{display:block;width:150px;margin:-4px auto 8px}img.big{display:block;width:170px;margin:12px 0 0}
#pop{position:fixed;z-index:3;right:max(12px,3vw);bottom:134px;display:flex;align-items:center;gap:8px;padding:6px 12px 6px 16px;border:4px solid var(--pc);border-radius:20px;background:#fff;color:#2c3157;font-size:18px;visibility:hidden;opacity:0;pointer-events:none;flex-direction:row-reverse}#pop img{width:76px;height:auto}#pop.go{visibility:visible;opacity:1}
@media(min-width:641px){#pop{bottom:84px}}@media(prefers-reduced-motion:no-preference){#pop.go{animation:pop 1.4s both}@keyframes pop{0%{opacity:0;transform:translateY(24px) scale(.9)}12%,82%{opacity:1;transform:none}100%{opacity:0}}}
.wk{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:4px;margin:12px 0;text-align:center;font-size:14px}.wk i{display:grid;place-items:center;aspect-ratio:1;border:2px dashed var(--line);border-radius:8px;font-style:normal;font-size:19px;line-height:1}.wk .on{border:0;background:var(--red);color:#fff;transform:rotate(-5deg)}progress{display:block;width:100%;height:12px;margin:0 0 6px;border:0;border-radius:6px;background:#f1e4c8;overflow:hidden;appearance:none}progress::-webkit-progress-bar{background:#f1e4c8}progress::-webkit-progress-value{background:#e9a21c}progress::-moz-progress-bar{background:#e9a21c}
:root[data-pal][data-pal]{color-scheme:light;--bg:#fff8ea;--ink:#2c3157;--soft:#5d6079;--line:#e9dcc0;--red:#d23a2c;--redt:#b8291c;--tint:#dcebfa;--pc:#bfe3f5}:root[data-pal][data-pal=beom]{--pc:#a8e0d1}:root[data-pal][data-pal=gom]{--pc:#f9d27a}
[data-pal] :is(h1,h2,h3,.hun,nav a,.rate button,.mv>button,button.p,.pickset button,#lv,#tell button,#pop){font-family:"Hanja Round","IBM Plex Sans KR",sans-serif;font-weight:400}[data-pal] .rate small{font-family:"IBM Plex Sans KR",sans-serif}
[data-pal] :is(button,select){border-radius:14px;background:#fff}[data-pal] button.p{background:var(--red)}[data-pal] nav a{border:0;border-radius:22px;padding-block:10px}[data-pal] nav a[aria-current]{background:var(--pc)}
[data-pal] .plate{background:#fff;color:var(--ink);border:5px solid var(--pc);border-radius:24px}@media(max-width:640px){[data-pal] .plate{padding:8px 4px}[data-pal] .pi{inset:8px 10px auto}[data-pal] #pl{right:2px}}[data-pal] .plate button{background:none;border-color:var(--line);color:var(--ink)}[data-pal] .mn{border-radius:18px}[data-pal] .say .mn::after{content:"";position:absolute;right:-11px;top:50%;margin-top:-9px;border:solid transparent;border-width:9px 0 9px 12px;border-left-color:var(--tint)}
[data-pal] .fb{background:none;border-radius:50%}[data-pal] .rate button{border:0;color:var(--ink)}[data-pal] .rate small{color:#4c4f68}[data-pal] [data-r="0"]{background:#ffd0ca}[data-pal] [data-r="1"]{background:#ffe69d}[data-pal] [data-r="2"]{background:#bfebd2}[data-pal] #nx2{background:var(--ink);border-color:var(--ink)}[data-pal] :is(#tell){border-radius:24px;text-align:center}[data-pal] .q{border-top:2px dashed var(--line)}[data-pal] #fs[aria-pressed=true]{background:var(--ink);color:#fff}
</style>""",1)
# ---- hold 이전 for half a second: back to the first character
r("‹ 이전</button>","‹ 이전<small>꾹 누르면 처음</small></button>")
r("$('#pv').onclick=()=>go(-1);","$('#pv').onclick=()=>go(-1);hold($('#pv'));")
r("function go(n){","""function hold(b){let t;const off=()=>{clearTimeout(t);b.classList.remove('hold')};
 b.onpointerdown=e=>{if(e.button)return;off();b.classList.add('hold');t=setTimeout(()=>{if(!b.isConnected)return;cur=seq()[0];draw();scrollTo(0,0)},500)};
 b.onpointerup=b.onpointercancel=b.onpointerleave=off;b.oncontextmenu=e=>e.preventDefault()}
function go(n){""")
s=s.replace("</style>","""#pv{position:relative;overflow:hidden;line-height:1.15;touch-action:none;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none}#pv small{display:block;font-size:12px;color:var(--soft);font-family:"IBM Plex Sans KR",sans-serif}#pv::after{content:"";position:absolute;inset:0;background:var(--ok);opacity:.3;transform:scaleX(0);transform-origin:left;pointer-events:none}#pv.hold::after{transform:none;transition:transform .38s linear .12s}
</style>""",1)
# ---- 부수편 (data: busu.txt -> busu.py)
i=s.index('<div class="mv"><div class="rate"');j=s.index("`;",i);mv=s[i:j];s=s[:i]+"${foot(h,i,S)}"+s[j:]
i=s.index("\n $('#pl').onclick=()=>play(h);");j=s.index("\n}\n",i);ev=s[i:j];s=s[:i]+"\n wire(h);"+s[j:]
assert ev.count("if(rev)finish()")==1
assert ev.count("mark(h.c,")==1
ev=ev.replace("mark(h.c,","mark(cur,").replace("if(rev)finish()","if(rev)finish();else if(L===BS)setDone()").replace("$('#pl').onclick=()=>play(h);if(on())","if($('#br'))$('#br').onclick=()=>sheet(h.r,h.c);$('#pl').onclick=()=>play(h);if(on())")
r("function study(){","const foot=(h,i,S)=>`"+mv+"`;\nfunction wire(h){"+ev+"\n}\nfunction study(){if(L===BS)return busuStudy();")
r("const PK=()=>'hanja-pos-'+L.id,seq=()=>rev||H.map(h=>h.c);",r"""const BS={id:'busu',n:'부수'},SETS=['','기초편','기본편','도전편'],BV={};let BD=null,BX={},bset=0;
const PK=()=>'hanja-pos-'+L.id,seq=()=>rev||(L===BS?H.filter(h=>h.g3===bset):H).map(h=>h.c);
const busuData=async()=>{if(BD)return;const[a,b]=await Promise.all(['busu.json','busu-s.json'].map(async f=>{const r=await fetch(f);if(!r.ok)throw 0;return r.json()}));
 a.p.forEach((h,i)=>{h.lv='busu';h.g=b.p[i].g;h.l=b.p[i].l;by[h.c]=BV[h.v]=h});a.o.forEach(h=>BV[h.v]=h);BX=b.x;BD=a;let o;try{o=JSON.parse(localStorage.getItem(KEY('busu')))}catch{}put('busu',clean(o,'busu'))};""")
r("const glyph=h=>","""const mini=(g,rad)=>`<svg viewBox="0 0 1024 1024" aria-hidden="true">${g.map((d,i)=>`<path transform="translate(0 900) scale(1 -1)" d="${d}" fill="${rad.includes(i.toString(36))?'var(--redt)':'currentColor'}"/>`).join('')}</svg>`;
const glyph=h=>""")
r("function list(){",r"""const forms=h=>h.f?.length?`<div class="fm"><span class="hj">${h.v}</span><b>→</b><span class="hj rd">${h.f[0][0]}</span><p>${h.f[0][1].replace(/면$/,'면 이 모양')}</p></div>`:'';
const exs=h=>`<div class="ex">${h.x.map(([c,t])=>`<div>${BX[c]?mini(...BX[c]):`<span class="hj">${c}</span>`}<small>${t}</small></div>`).join('')}</div>`;
const toBusu=async n=>{try{await level('busu')}catch{return}rev=cur=quiz=exam=null;bset=n;if(view==='study')draw();else location.hash='study';scrollTo(0,0)};
const toLevel=async id=>{try{await level(id)}catch{return}rev=cur=quiz=exam=null;bset=0;mode='mix';if(view==='study')draw();else location.hash='study';scrollTo(0,0)};
async function sheet(v,c){v=v.normalize('NFKC');try{await busuData()}catch{return}const h=BV[v],d=$('#bs'),w=c&&by[c],m=BX[c]||(w&&w.g&&!w.k&&BD.r[c]?[w.g,BD.r[c]]:0);if(!h)return;
 d.innerHTML=`<div class="bh">${m?mini(...m):`<span class="hj">${v}</span>`}<div><h2>${m?`<span class="hj">${v}</span> `:''}${h.m?hun(h):h.h}</h2><p>${h.m||'이 부수를 쓰는 글자를 모았어요.'}</p></div></div>${forms(h)}<h3>이 부수가 든 글자</h3>${exs(h)}<button class="p">닫기</button>`;d.querySelector('.p').onclick=()=>d.close();d.onclick=e=>{if(e.target===d)d.close()};d.showModal();d.scrollTop=0}
const seen=n=>H.filter(h=>h.g3===n&&st.c[h.c]).length;
function busuStudy(){
 if(!rev&&!bset){const d=due().length;let p;try{p=by[localStorage.getItem(PK())]}catch{}const at=p?.g3||1;
  app.innerHTML=`<h2>한자 부수</h2><div class="say"><p class="mn">부수를 알면 처음 보는 글자도 뜻을 짐작할 수 있어요!</p>${on()?`<button class="fb" aria-label="공부 친구 바꾸기" title="공부 친구 바꾸기">${pic(wear())}</button>`:''}</div>${d?`<button class="p bw" id="bd">오늘 복습할 부수 ${d}개</button>`:''}
  ${[1,2,3].map(n=>`<button class="bst b${n}" data-n="${n}"><b>${SETS[n]} 30개</b><small>${['','급수를 시작하기 전에 먼저 익혀요','급수 공부와 함께 익혀요','여기까지 익히면 충분해요'][n]}</small><span>${seen(n)} / 30</span><progress max="30" value="${seen(n)}"></progress></button>`).join('')}
  <div class="row" style="margin-top:12px"><button class="p" id="bc">${p?'이어서 공부하기':'기초편 시작하기'}</button><button id="bl">부수 모두 보기</button><button id="b8">8급으로 가기</button></div>`;
  if(d)$('#bd').onclick=()=>review('busu');app.querySelectorAll('[data-n]').forEach(b=>b.onclick=()=>{bset=+b.dataset.n;cur=null;draw();scrollTo(0,0)});
  $('#bc').onclick=()=>{bset=at;cur=null;draw();scrollTo(0,0)};$('#bl').onclick=()=>location.hash='list';$('#b8').onclick=()=>toLevel('g8');if(on())app.querySelector('.fb').onclick=()=>pickPal();return}
 const S0=seq();if(!S0.includes(cur)){let p;try{p=localStorage.getItem(PK())}catch{}cur=S0.includes(p)?p:S0.find(c=>!st.c[c])||S0[0]}
 const h=by[cur],S=S0,i=S.indexOf(cur),d=due().length,z={...h,c:h.v,k:0};if(!rev)try{localStorage.setItem(PK(),cur)}catch{}
 app.innerHTML=`<div class="row pickset"><button id="bk0" aria-label="부수 첫 화면으로">‹ 처음</button>${d||rev?`<button data-set="all" aria-pressed="${!rev}">${SETS[bset||h.g3]} 30</button><button data-set="due" aria-pressed="${!!rev}" ${d||rev?'':'disabled'}>복습 ${d}</button>`:`<span>${SETS[h.g3]} 30개</span>`}</div>
 <div id="study"><div class="plate"><div class="pi"><span>부수</span><span id="sn">${h.s}획</span></div><div class="ev">${h.e?`<span class="em" aria-hidden="true">${h.e}</span><b>→</b>`:''}${glyph(z)}</div><p class="hun">${hun(h)}</p><button id="pl">획순 보기</button></div>
 <div><div class="say"><p class="mn">${h.m}</p>${on()?`<button class="fb" aria-label="공부 친구 바꾸기" title="공부 친구 바꾸기">${pic(wear())}</button>`:''}</div>${forms(h)}
 <h3>이 부수가 든 글자 <span class="s">(2급까지 ${h.cnt}자)</span></h3>${exs(h)}</div></div>
 ${foot(h,i,S)}`;
 wire(z);app.querySelector('[data-set="all"]')?.addEventListener('click',()=>{if(!bset)bset=h.g3},true);$('#bk0').onclick=()=>{rev=cur=null;bset=0;draw();scrollTo(0,0)}}
const setDone=()=>{const n=bset,k=due().length;tell(SETS[n]+' 30개를 다 봤어요',k?'다시 볼 부수가 '+k+'개 있어요.':'퀴즈로 확인해 볼까요?',[...(k?[['부수 '+k+'개 복습하기',()=>review('busu')]]:[]),['부수 퀴즈 풀기',()=>{quiz=null;location.hash='quiz'}],n<3?[SETS[n+1]+' 이어서 하기',()=>toBusu(n+1)]:['부수 첫 화면으로',()=>toBusu(0)],['8급으로 가기',()=>toLevel('g8')]],'joy')};
function busuList(){const cl=h=>!st.c[h.c]?'':st.c[h.c].b>=3?'b2':'b1';
 app.innerHTML=[1,2,3].map(n=>`<h2>${SETS[n]}</h2><div class="grid">${H.filter(h=>h.g3===n).map(h=>`<button class="${cl(h)}" data-c="${h.c}"><span class="hj">${h.v}</span><small>${hun(h)}</small></button>`).join('')}</div>`).join('')+`<h2>찾아보기</h2><p>자주 나오지 않는 부수입니다. 외우지 않아도 되고, 궁금할 때 눌러 보세요.</p><div class="grid">${BD.o.map(h=>`<button data-v="${h.v}"><span class="hj">${h.v}</span><small>${h.h}</small></button>`).join('')}</div>`;
 app.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>{cur=b.dataset.c;bset=by[cur].g3;rev=null;try{localStorage.setItem(PK(),cur)}catch{}location.hash='study'});app.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>sheet(b.dataset.v))}
// radicals whose meanings or shapes are too close to stand side by side as answers
const NEAR=['辵彳走足止行','宀广尸門穴囗口','隹鳥羽','手又寸攴','目見','土田山石阜邑','艸竹木禾米','口言曰欠食','肉歹疒月','人儿女子大','刀斤戈','日月夕白曰','水冫雨','貝玉金','衣巾糸','皿酉','馬犬牛虫','一二十八','乙卩','亠入'],far=(a,b)=>a!==b&&!NEAR.some(s=>s.includes(a)&&s.includes(b));
function busuQs(only){const s=bset||1,base=only?only.map(c=>by[c]):[...new Set([...mix(H.filter(h=>st.c[h.c])).sort((a,b)=>st.c[b.c].w-st.c[a.c].w).slice(0,8),...mix(H.filter(h=>h.g3===s))])].slice(0,10);
 return mix(base).map((h,i)=>{const o=mix(H.filter(x=>far(x.v,h.v)&&x.g3<=Math.max(s,h.g3))),nm=h.v+' '+hun(h)+': '+h.m,k=i%3===0&&h.k&&h.z?'bm':i%3===2?'br':'bn';
  if(k==='bm'){const e=mix(h.x.slice(0,h.z))[0];return{k,c:h.c,x:e[0],t:'붉은 부수를 보고 짐작해 보세요. 무엇과 관련이 있을까요?',a:h.k,o:mix([h.k,...[...new Set(o.filter(x=>x.k&&x.k!==h.k).map(x=>x.k))].slice(0,3)]),n:e[0]+' '+e[1]+'<br>'+nm}}
  if(k==='br'){const e=mix(h.x)[0];return{k,c:h.c,x:e[0],t:'붉게 칠한 부분은 어떤 부수일까요?',a:h.v,o:mix([h.v,...o.slice(0,3).map(x=>x.v)]),n:e[0]+' '+e[1]+'<br>'+nm}}
  return{k,c:h.c,x:h.f.length&&!'阜邑肉玉'.includes(h.v)?h.f[0][0]:h.v,t:'이 부수의 이름을 고르세요.',a:hun(h),o:mix([hun(h),...o.slice(0,3).map(hun)]),n:nm}})}
const hint=()=>{try{if(localStorage.getItem('hanja-busu-hi'))return;localStorage.setItem('hanja-busu-hi','1')}catch{return}tell('부수부터 배워 볼까요?','부수는 한자를 이루는 조각입니다. 먼저 익히면 처음 보는 글자도 뜻을 짐작할 수 있습니다. 위쪽 급수 고르기의 맨 위에서 언제든 열 수 있습니다.',[['부수 기초편 시작하기',()=>toBusu(1)],['나중에 하기']],'ok')};
const start=()=>{greet();if(!$('#tell').open&&L!==BS)hint()};
function list(){if(L===BS)return busuList();""")
r("tell('아직 '+n+'자가 남았습니다','몰랐던 글자를","tell('아직 '+n+(L===BS?'개가':'자가')+' 남았습니다','몰랐던 '+(L===BS?'부수를':'글자를')+'")
r("function newQuiz(only){","function newQuiz(only){if(L===BS){quiz={i:0,q:busuQs(only)};return}")
r("const ask=q=>{const h=by[q.c];return ","const ask=q=>{const h=by[q.c];return q.k==='bm'||q.k==='br'?`<div class=\"bq\" role=\"img\" aria-label=\"${q.x}\">${mini(...BX[q.x])}</div>`:q.k==='bn'?`<p class=\"ask\"><span class=\"hj big\">${q.x}</span></p>`:")
r("['read','mean','stroke'].includes(q.k)","['read','mean','stroke','bm','bn'].includes(q.k)")
r("sel=`<label class=\"row\">문제 종류","sel=L===BS?'<i id=\"mode\"></i>':`<label class=\"row\">문제 종류")
r("[...new Set(bad.map(q=>q.c))].join(' ')","[...new Set(bad.map(q=>by[q.c].v||q.c))].join(' ')")
r("function examV(){\n","function examV(){if(L===BS){app.innerHTML='<h2>부수는 퀴즈로 확인해요</h2><p>모의시험은 급수마다 있습니다. 위쪽에서 급수를 고르면 볼 수 있습니다.</p><button class=\"p\" id=\"go\">부수 퀴즈 풀기</button>';$('#go').onclick=()=>location.hash='quiz';return}\n")
r("const goal=()=>{","const goal=()=>{if(L===BS){const n=[1,2,3].reduce((a,k)=>a+seen(k),0);return`<p>부수 90개 가운데 ${n}개를 봤어요</p><progress max=\"90\" value=\"${n}\"></progress>`}")
r("const a=LV.map(l=>{let n=0;try{n=Object","const a=[BS,...LV].map(l=>{let n=0;try{n=Object")
r("async function level(id){\n","async function level(id){\n if(id==='busu'){await busuData();L=BS;H=ALL=BD.p;$('#lv').value='busu';try{localStorage.setItem('hanja-level','busu')}catch{}return}\n")
r("$('#lv').innerHTML=LV.map(","$('#lv').innerHTML='<option value=\"busu\">부수</option>'+LV.map(")
r("await level(v);quiz=exam=cur=rev=null;","await level(v);quiz=exam=cur=rev=null;bset=0;")
r("route();PAL?greet():pickPal(greet);","await loadMine();route();PAL?start():pickPal(start);")
r('<span>부수 <span class="hj">${h.r}</span></span>','<button id="br" aria-label="부수 ${h.r} 설명 보기">부수 <span class="hj">${h.r}</span></button>')
r('<dialog id="pick"','<dialog id="bs"></dialog><dialog id="pick"')
s=s.replace("</style>",""".plate #br{pointer-events:auto;min-height:40px;margin:-8px 0 0 -8px;padding:0 8px;font-size:15px;border:0;background:none;color:inherit;text-decoration:underline;text-underline-offset:4px}
.ev{display:flex;align-items:center;justify-content:center;gap:8px}.ev #gl{flex:none;width:min(150px,35vw,29vh)!important;height:auto!important;margin:0}.em{font-size:clamp(36px,min(12vw,15vh),72px);line-height:1.1}@media(max-width:900px),(max-height:500px){.ev{padding-right:56px}}@media(max-height:520px){.ev{padding-right:68px;gap:5px}.ev .em{font-size:38px}}.plate:has(.ev) .hun{margin-top:6px}.ev b,.fm b{font-size:24px}
.fm{display:flex;align-items:center;gap:12px;margin:10px 0;padding:4px 14px;border:1px solid var(--line);border-radius:14px}.fm .hj{font-size:40px;line-height:1.3}.fm p{margin:0}.rd{color:var(--redt)}
.ex{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px}.ex div{border:1px solid var(--line);border-radius:12px;padding:6px 2px;text-align:center}.ex svg{display:block;width:min(56px,90%);margin:auto}.ex .hj{display:block;font-size:36px;line-height:1.5}.ex small{display:block;font-size:13px;line-height:1.25}.bq svg{display:block;width:150px;margin:4px 0 12px}
.bst{display:grid;grid-template-columns:1fr auto;gap:0 12px;width:100%;margin-top:10px;padding:12px 16px;text-align:left;border-radius:18px;align-items:center}.bst b{font-size:22px}.bst small{grid-row:2}.bst span{grid-row:1/3;grid-column:2;font-size:19px}.bst progress{grid-column:1/-1;margin:8px 0 0}.bw{width:100%;margin-top:12px}[data-pal] .b1{background:#a8e0d1}[data-pal] .b2{background:#bfe3f5}[data-pal] .b3{background:#f9d27a}[data-pal] :is(.bst b,.bst span){font-family:"Hanja Round","IBM Plex Sans KR",sans-serif;font-weight:400}
#bs{width:min(560px,100vw);max-width:none;max-height:85vh;overflow:auto;margin:auto auto 0;border:0;border-radius:24px 24px 0 0;padding:18px 18px calc(18px + env(safe-area-inset-bottom));background:var(--bg);color:var(--ink)}#bs::backdrop{background:#0008}#bs h2{font-size:26px;margin:0 0 4px}#bs h3{margin:12px 0 6px}#bs>.p{width:100%;margin-top:14px}.bh{display:flex;gap:16px;align-items:center}.bh>svg,.bh>.hj{flex:none;width:92px;font-size:80px;line-height:1.1}.bh p{margin:0}
@media(prefers-reduced-motion:no-preference){#bs[open]{animation:up .2s ease-out}@keyframes up{from{transform:translateY(60px);opacity:.3}}}
</style>""",1)
# ---- 오늘의 복습: today's list is shown first and stays all day with a check mark and 다시 하기.
# hanja-rev = {t:day,l:{level:{n:rounds,c:{char:0 not yet|1 seen|3 known}}}}. 다음 counts as seen and comes back tomorrow; 몰랐어요 stays due.
import re
def cut(a):  # remove one top-level definition with its continuation lines
    global s
    i=s.index(a);s=s[:i]+s[re.compile(r"\n(?! )").search(s,i).end():]
cut("const finish=()=>{");cut("const review=async")
i=s.index("const greet=()=>{");s=s[:i]+"@@TODAY@@\n"+s[i:];cut("const greet=()=>{")
r("@@TODAY@@",r"""let RV=null;const RK='hanja-rev',unit=l=>l===BS?'개':'자';
const lists=()=>{const t=day();let ch=false;if(RV?.t!==t){try{RV=JSON.parse(localStorage.getItem(RK))}catch{}if(RV?.t!==t||!RV.l)RV={t,l:{}}}
 const a=[BS,...LV].map(l=>{let r={};try{r=JSON.parse(localStorage.getItem(KEY(l.id)))?.c||{}}catch{}const is=c=>r[c]?.d<=t;
  for(const c in r)if(is(c)&&!(c in(RV.l[l.id]?.c||{}))){(RV.l[l.id]??={n:0,c:{}}).c[c]=0;ch=true}
  const o=RV.l[l.id]||{n:0,c:{}},all=Object.keys(o.c).filter(c=>r[c]);return{l,n:o.n,all,left:all.filter(c=>is(c)&&!o.c[c]),miss:all.filter(c=>is(c)&&o.c[c])}}).filter(x=>x.all.length);
 if(ch)keepRV();return a};
const keepRV=()=>{try{localStorage.setItem(RK,JSON.stringify(RV))}catch{}},mine=()=>{lists();return RV.l[L.id]??={n:0,c:{}}},isDue=c=>st.c[c]?.d<=day();
const knew=c=>!!rev&&RV?.t===day()&&RV.l[L.id]?.c[c]===3&&!isDue(c);
const rate=(c,r)=>{const o=rev&&mine();if(!(r===2&&knew(c)))mark(c,r);if(o){o.c[c]=r===2?3:1;keepRV()}};
const pass=c=>{const o=mine();if(o.c[c])return;if(isDue(c)){st.c[c]={...st.c[c],d:day()+1,t:Date.now()};save(by[c].lv)}o.c[c]=1;keepRV()};
const fwd=()=>{if(rev)pass(cur);if(!go(1)&&rev)finish()};
const board=(t,m,k,x='')=>{if(k==='ok'&&MINE.test(PAL))k='brush';const a=lists().sort((p,q)=>!p.left.length-!q.left.length),some=a.some(r=>r.left.length);
 tell(t,m,[['공부하러 가기',()=>{if(rev){rev=cur=null;draw();scrollTo(0,0)}}]],k,x+'<ul class="rl">'+a.map(({l,n,all,left,miss})=>{const u=unit(l),z=!left.length;return`<li class="${z?'z':''}"><span><b>${l.n} ${all.length}${u}</b><small>${z?'✓ '+(n?n+'번 했어요':'했어요'):left.length<all.length?left.length+u+' 남았어요':'아직 안 했어요'}${miss.length?'<br>몰랐어요 '+miss.length+u:''}</small></span><button data-l="${l.id}" ${z?'':'class="p"'}>${z?'다시 하기':'복습하기'}</button></li>`}).join('')+'</ul>');
 const d=$('#tell');if(some)d.querySelector(':scope>button').className='';d.querySelectorAll('[data-l]').forEach(b=>b.onclick=()=>{d.close();review(b.dataset.l)});(some?d.querySelector('[data-l]'):d.querySelector(':scope>button')).focus();d.scrollTop=0};
const about=a=>{const n=a.filter(x=>x.l!==BS).reduce((s,x)=>s+x.left.length,0),b=a.find(x=>x.l===BS)?.left.length||0;return n||b?'다시 볼 때가 된 '+[n&&'글자가 '+n+'자',b&&'부수가 '+b+'개'].filter(Boolean).join(', ')+' 있습니다.':a.some(x=>x.miss.length)?'한 번씩 다 했어요. 몰랐던 것은 한 번 더 보면 좋아요.':'오늘 복습을 모두 했어요. 한 번 더 해도 좋아요.'};
const greet=()=>{told=day();const a=lists();if(a.some(x=>x.left.length||x.miss.length))board('오늘의 복습',about(a),'ok')};
const review=async id=>{try{if(id!==L.id){await level(id);quiz=exam=null;mode='mix'}}catch{return tell('자료를 불러오지 못했습니다','인터넷 연결을 확인하고 다시 눌러 주세요.',[['닫기']])}
 const a=lists().find(x=>x.l.id===L.id),k=a?.left.length?a.left:a?[...a.miss,...a.all.filter(c=>!a.miss.includes(c))]:[],o=due();rev=a?.left.length?o.filter(c=>k.includes(c)):k.filter(c=>by[c]);if(!rev.length)rev=null;cur=rev?rev[0]:null;if(view==='study')draw();else location.hash='study';scrollTo(0,0)};
const finish=()=>{const o=mine();o.n++;keepRV();stampDay();const a=lists();if(a.some(x=>x.left.length))board(L.n+' 복습을 마쳤습니다',about(a),'joy');else board('오늘 복습을 모두 마쳤습니다',about(a),'stamp',on()?week()+goal():'')};""")
r("mark(cur,+b.dataset.r);pop(","rate(cur,+b.dataset.r);pop(")
r("""<button id="nx2" class="p" ${i<S.length-1?'':'disabled'}>다음 ›</button>""","""<button id="nx2" class="p" ${i<S.length-1||rev?'':'disabled'}>${rev&&i===S.length-1?'복습 끝':'다음 ›'}</button>""")
r("${GAP[Math.min(6,(st.c[h.c]?.b||0)+1)]}일 뒤","${knew(h.c)?st.c[h.c].d-day():GAP[Math.min(6,(st.c[h.c]?.b||0)+1)]}일 뒤")
r("$('#nx2').onclick=()=>go(1);","$('#nx2').onclick=fwd;if($('#rl'))$('#rl').onclick=()=>board('오늘의 복습',about(lists()),'ok');")
r("*Math.abs(y))go(x<0?1:-1)","*Math.abs(y))x<0?fwd():go(-1)")
r("if(view==='study'&&!e.target.closest('select')","if(view==='study'&&!document.querySelector('dialog[open]')&&!e.target.closest('select')")
r("if(e.key==='ArrowRight')go(1)","if(e.key==='ArrowRight')fwd()")
RL="""${lists().length?'<button id="rl">복습 목록</button>':''}"""
r("""<div class="row pickset" ${d||rev?'':'hidden'}><button data-set="all" aria-pressed="${!rev}">모든 글자 ${H.length}</button><button data-set="due" aria-pressed="${!!rev}" ${d||rev?'':'disabled'}>복습 ${d}</button></div>""","""<div class="row pickset" ${d||rev||lists().length?'':'hidden'}>${d||rev?`<button data-set="all" aria-pressed="${!rev}">모든 글자 ${H.length}</button><button data-set="due" aria-pressed="${!!rev}">복습 ${d}</button>`:''}"""+RL+"</div>")
r("""`<span>${SETS[h.g3]} 30개</span>`}</div>""","""`<span>${SETS[h.g3]} 30개</span>`}"""+RL+"</div>")
r("""오늘 복습할 부수 ${d}개</button>`:''}""","""오늘 복습할 부수 ${d}개</button>`:''}${lists().length?'<button class="bw" id="rl">복습 목록</button>':''}""")
r("if(d)$('#bd').onclick=()=>review('busu');","if(d)$('#bd').onclick=()=>review('busu');if($('#rl'))$('#rl').onclick=()=>board('오늘의 복습',about(lists()),'ok');")
r("</style>",""".rl{list-style:none;margin:12px 0 4px;padding:0;text-align:left;max-height:44vh;overflow:auto;border-block:1px solid var(--line)}.rl li{display:flex;align-items:center;gap:10px;padding:8px 2px}.rl li+li{border-top:1px solid var(--line)}.rl span{flex:1}.rl b{display:block;font-size:18px}.rl small{font-size:14px}.rl .z small{color:var(--ok)}#tell .rl button{flex:none;width:auto;margin:0;min-width:92px;padding:6px 10px}
</style>""")

# ---- 설명 영상 (data: film.js -> film-g8.json; add a level to FILMS when its file exists)
r('<dialog id="bs"></dialog>','<dialog id="bs"></dialog><dialog id="film" aria-label="설명 영상"></dialog>')
r(' <h3>시험에 나올 만한 단어</h3>${words(h)}',' ${FILMS.includes(h.lv)?`<button class="p bw" id="mv">영상으로 보기</button>`:\'\'}\n <h3>시험에 나올 만한 단어</h3>${words(h)}')
r("$('#pl').onclick=()=>play(h);if(on())","$('#pl').onclick=()=>play(h);if($('#mv'))$('#mv').onclick=()=>film(h);if(on())")
r("const foot=(h,i,S)=>",r"""const FILMS=['g8','g72','g7','g62','g6'],film=(()=>{
const NAVY='#2b2f55',RED='#cf3526',BLUE='#1f66b5',FD={},d=$('#film'),q=s=>d.querySelector(s),calm=matchMedia('(prefers-reduced-motion:reduce)');
let h,f,D,A,B,bb,si=0,t=0,run=false,last=0,raf=0,quiz=0,snd=true;try{snd=localStorage.getItem('hanja-film-sound')!=='0'}catch{}
const au=new Audio(),HUSH='data:audio/mpeg;base64,//NExAAAAANIAAAAAExBTUUzLjEwMFVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVTEFNRTMu//NExFMAAANIAAAAADEwMFVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVTEFNRTMu//NExKYAAANIAAAAADEwMFVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVTEFNRTMu//NExKwAAANIAAAAADEwMFVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVTEFNRTMu//NExKwAAANIAAAAADEwMFVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVV//NExKwAAANIAAAAAFVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVV//NExKwAAANIAAAAAFVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVV',clip=x=>D.v[x];au.preload='auto';au.muted=!snd;let url='';
const path=(p,c)=>`<path d="${p}" fill="none" stroke="${c}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1 2"/>`;
const word=(h,col=()=>NAVY,only=()=>true)=>`<g transform="translate(16 22) scale(.36)">${Array.from({length:h.n},(_,i)=>only(i)?shape(h,i,col(i)):'').join('')}</g>`;
const smooth=p=>{const o=[];for(let i=0;i<p.length-1;i++){const a=p[i-1]||p[i],b=p[i],c=p[i+1],e=p[i+2]||c;for(let k=0;k<8;k++){const u=k/8,g=j=>.5*(2*b[j]+(c[j]-a[j])*u+(2*a[j]-5*b[j]+4*c[j]-e[j])*u*u+(3*b[j]-a[j]-3*c[j]+e[j])*u**3);o.push([g(0),g(1)])}}o.push(p.at(-1));return o};
const even=(p,n=40)=>{const L=[0];for(let i=1;i<p.length;i++)L.push(L[i-1]+Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]));return Array.from({length:n+1},(_,k)=>{const s=L.at(-1)*k/n;let i=1;while(i<L.length-1&&L[i]<s)i++;const u=(s-L[i-1])/((L[i]-L[i-1])||1);return[0,1].map(j=>p[i-1][j]+(p[i][j]-p[i-1][j])*u)})};
const at=(t,a,b)=>{const p=Math.min(1,Math.max(0,(t-a)/(b-a)));return calm.matches?+(p>0):p*p*(3-2*p)};
const op=(s,v)=>{const e=q(s);e.setAttribute('opacity',v.toFixed(3));e.style.display=v<.004?'none':''};
const has=(k,i)=>f.p[k][0].includes(i.toString(36));
function build(){
 const end=`<g class="fe" opacity="0"><rect width="400" height="400" fill="#fff"/><g transform="translate(92 -6) scale(.54)">${word(h,i=>f.p?has(0,i)?RED:BLUE:NAVY)}</g><text x="200" y="262" font-size="54" text-anchor="middle" fill="${NAVY}">${f.n}</text><rect x="30" y="288" width="340" height="88" rx="22" fill="#fff3d6"/><text x="200" y="328" font-size="30" text-anchor="middle" fill="${NAVY}">${f.w[0]} <tspan class="hj">${[...f.w[1]].map(x=>x===h.c?`<tspan fill="${RED}">${x}</tspan>`:x).join('')}</tspan></text><text x="200" y="358" font-size="19" text-anchor="middle" fill="#5c5b72">${f.w[2]}</text></g>`,s=q('svg');
 if(!f.p){A=f.o.map(p=>even(f.sm?smooth(p):p));B=h.l.map(p=>even(p.slice(1).split('L').map(z=>{const[x,y]=z.split(' ').map(Number);return[x*.36+16,346-y*.36]})));
  s.innerHTML=`<rect width="400" height="400" fill="#fff"/><g class="f1">${D.p[h.c]}</g><g class="f2">${A.map(()=>path('M0 0',NAVY)).join('')}</g><g class="f3" opacity="0">${word(h)}</g>${end}`}
 else{s.innerHTML=`<rect width="400" height="400" fill="#fff"/><clipPath id="fc"><rect width="400" height="400" rx="60"/></clipPath>`+f.p.map((p,k)=>`<g class="c${k}" opacity="0"><g clip-path="url(#fc)">${D.p[p[1]]}</g></g><g class="t${k}" opacity="0">${word(h,()=>k?BLUE:RED,i=>has(k,i))}</g><text class="l${k}" y="384" font-size="25" text-anchor="middle" fill="${k?BLUE:RED}" opacity="0">${(f.s?['뜻: ','소리: '][k]:'')+p[2]}</text>`).join('')+`<text class="pl" x="200" y="300" font-size="50" text-anchor="middle" fill="${NAVY}" opacity="0">+</text><g class="st" opacity="0">${D.p['s'+h.c]}</g>${end}`;
  bb=[0,1].map(k=>q('.t'+k).getBBox())}}
function paint(){const s=si;
 if(!f.p){op('.f1',s===0?at(t,0,.5):s===1?1-.72*at(t,0,.7):s===2?.28*(1-at(t,.1,.9)):0);
  const m=s<2?0:s===2?at(t,.3,1.9):1;op('.f2',s===1?1:s===2?1-at(t,2.1,2.5):0);op('.f3',s===2?at(t,1.8,2.3):s>2?1:0);
  if(s===1||s===2)[...q('.f2').children].forEach((e,i)=>{const n=1.9/A.length,k=s===1?at(t,.4+i*n,.4+(i+1)*n):1;e.setAttribute('d','M'+A[i].map((p,j)=>p.map((v,z)=>(v+(B[i][j][z]-v)*m).toFixed(1)).join(' ')).join('L'));e.setAttribute('stroke-width',15+(A.length>9?3:11)*m);e.setAttribute('stroke-dashoffset',1-k);e.style.opacity=+(k>0)})}
 else{const two=s===0?0:s===1?at(t,0,.6):1,j=s<2?0:s===2?at(t,.2,1.3):1,gone=1-at(j,0,.3);
  for(const k of[0,1]){const on=k?(s===0?0:s===1?at(t,.4,1):1):(s===0?at(t,0,.5):1),low=!k&&s===0?at(t,.5,1.1):on,flip=bb[0].x>bb[1].x+60?-1:1,cx=k?200+100*flip:200-100*flip*two,b=bb[k],z=Math.min(1.1,(h.k?112:130)/Math.max(b.width,b.height)),u=.5-.07*two;
   q('.c'+k).setAttribute('transform',`translate(${cx-200*u} ${10+(.5-u)*220}) scale(${u})`);op('.c'+k,on*(1-at(j,0,.5)));
   q('.t'+k).setAttribute('transform',`translate(${(cx-(b.x+b.width/2)*z)*(1-j)} ${(292-(b.y+b.height/2)*z)*(1-j)}) scale(${z+(1-z)*j})`);op('.t'+k,s>2?0:low);
   q('.l'+k).setAttribute('x',cx);op('.l'+k,low*gone)}
  op('.pl',(s===1?at(t,.4,1):s?1:0)*gone);op('.st',s===3?at(t,0,.5):s>3?1:0)}
 op('.fe',s===f.a.length-1?at(t,0,.5):0)}
const min=()=>(f.p?[2.4,2.6,2.8,2.6,2.8]:[2.2,3.2,3.4,3])[si],need=()=>Math.max(min(),clip(f.a[si])[2]+.45),face=k=>{q('.ff').innerHTML=pic(k)};
const note=x=>{q('.fn').textContent=x},stop=()=>{run=false;au.pause();cancelAnimationFrame(raf)};
// the element is started inside the tap (iPhone allows later sounds only then); clips are blobs because Safari cannot stream them from the offline cache
const sound=p=>{const me=url;p?.then(()=>{if(me===url)note('')},e=>{if(e.name!=='AbortError'&&me===url&&run&&snd)note('소리를 켜지 못했습니다. 아래 소리 버튼을 껐다가 다시 켜 보세요.')})};
function speak(){const[o,n]=clip(f.a[si]);URL.revokeObjectURL(url);url=URL.createObjectURL(new Blob([D.b.slice(o,o+n)],{type:'audio/mpeg'}));au.src=url;sound(au.play())}
const bar=()=>d.querySelectorAll('.fb0 i').forEach((e,i)=>e.style.width=(quiz||i<si?100:i>si?0:Math.min(100,t/need()*100))+'%');
const btns=()=>{q('.b1').textContent=quiz?'다시 보기':run?'멈춤':'이어 보기';q('.b2').textContent=snd?'소리 끄기':'소리 켜기';q('.b3').textContent=quiz===2?'공부 계속하기':'닫기';q('.b3').classList.toggle('p',quiz===2);d.classList.toggle('still',!run)};
function scene(i){si=i;t=0;quiz=0;run=true;q('.fq').innerHTML='';q('.fc').textContent=f.a[i];q('svg').setAttribute('aria-label',f.n+' 설명 '+(i+1));face(i===f.a.length-1?'joy':i%2?'ok':'brush');paint();bar();btns();speak();last=performance.now();cancelAnimationFrame(raf);raf=requestAnimationFrame(tick)}
function tick(n){if(!run)return;t+=Math.min(.1,Math.max(0,n-last)/1000);last=n;paint();bar();if(t>=need()+(au.paused||au.ended||au.readyState<2?0:1.5))return si<f.a.length-1?scene(si+1):ask();raf=requestAnimationFrame(tick)}
function ask(){stop();note('');quiz=1;face('hmm');bar();btns();const last=f.n.charCodeAt(f.n.length-1);q('svg').innerHTML=D.p[(f.p?'s':'')+h.c];q('svg').setAttribute('aria-label',f.n+' 그림');q('.fc').textContent=`맞혀 볼까요? '${f.n}'${(last-0xac00)%28?'은':'는'} 어느 글자일까요?`;
 const o=mix([h,...mix(Object.keys(D.f).filter(c=>c!==h.c)).slice(0,2).map(c=>by[c])]);q('.fq').innerHTML=o.map((x,i)=>`<button aria-label="${i+1}번 글자"><svg viewBox="0 0 400 400" aria-hidden="true">${word(x,()=>'currentColor')}</svg></button>`).join('');
 [...q('.fq').children].forEach((b,i)=>b.onclick=()=>{if(quiz===2)return;if(o[i]===h){b.className='ok';quiz=2;face('joy');q('.fc').textContent='맞았어요! '+f.n+'.';btns()}else{b.disabled=true;q('.fc').textContent='아깝다! 다시 골라 보세요.'}})}
const again=i=>{if(quiz)build();scene(i)};
d.onclose=stop;d.onclick=e=>{if(e.target===d)d.close()};document.addEventListener('visibilitychange',()=>{if(document.hidden&&run){stop();btns()}});return async x=>{if(d.open)return;au.src=HUSH;au.play().catch(()=>{});if(!FD[x.lv])try{const[a,v,b]=await Promise.all(['.json','-v.json','.bin'].map(async(e,i)=>{const r=await fetch('film-'+x.lv+e);if(!r.ok)throw 0;return i<2?r.json():r.arrayBuffer()}));FD[x.lv]={...a,v,b}}catch{return tell('영상을 불러오지 못했습니다','인터넷 연결을 확인하고 다시 눌러 주세요.',[['닫기']])}
 if(d.open||!$('#mv'))return;h=x;D=FD[x.lv];f=D.f[x.c];quiz=0;
 d.innerHTML=`<div class="fb0">${f.a.map((_,i)=>`<button aria-label="${i+1}번째 장면"><span><i></i></span></button>`).join('')}</div><svg viewBox="0 0 400 400" role="img"></svg><div class="fs"><p class="fc"></p><span class="ff"></span></div><div class="fq"></div><div class="fr0"><button class="b1"></button><button class="b2"></button><button class="b3"></button></div><p class="fn s"></p>`;
 d.querySelectorAll('.fb0 button').forEach((b,i)=>b.onclick=()=>again(i));q('.b1').onclick=()=>{if(quiz)again(0);else if(run){stop();btns()}else{run=true;if(!au.ended)sound(au.play());btns();last=performance.now();raf=requestAnimationFrame(tick)}};
 q('.b2').onclick=()=>{snd=!snd;au.muted=!snd;try{localStorage.setItem('hanja-film-sound',snd?'1':'0')}catch{}note('');if(snd&&run&&au.paused&&!au.ended)sound(au.play());btns()};q('.b3').onclick=()=>d.close();
 d.showModal();d.scrollTop=0;build();scene(0)}})();
const foot=(h,i,S)=>""")
s=s.replace("</style>","""#film{width:min(560px,100vw);max-width:none;max-height:97vh;overflow:auto;margin:auto auto 0;border:0;border-radius:24px 24px 0 0;padding:10px 14px calc(12px + env(safe-area-inset-bottom));background:var(--bg);color:var(--ink)}#film::backdrop{background:#000a}
.fb0{display:flex;gap:5px}.fb0 button{flex:1;min-height:40px;padding:0;border:0!important;background:none!important;box-shadow:none!important}.fb0 span{display:block;height:6px;border-radius:3px;background:var(--line);overflow:hidden}.fb0 i{display:block;height:100%;width:0;background:var(--red)}
#film>svg{display:block;width:100%;max-height:54vh;border-radius:22px;background:#fff}#film svg text:not(.hj){font-family:"IBM Plex Sans KR",sans-serif;font-weight:700}[data-pal] #film svg text:not(.hj){font-family:"Hanja Round","IBM Plex Sans KR",sans-serif;font-weight:400}#film svg .hj{font-family:"Noto Serif KR",serif;font-weight:600}
.fs{display:flex;align-items:center;gap:6px;min-height:100px;margin:6px 0}.fc{flex:1;margin:0;padding:10px 14px;border-radius:16px;background:var(--tint);font-size:20px;line-height:1.4;word-break:keep-all}.ff .fr{display:block;width:90px;height:auto}
.fq{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}.fq button{padding:4px;margin-bottom:8px}.fq svg{display:block;width:min(100%,92px);margin:auto}.fq .ok{border-color:var(--ok);box-shadow:inset 0 0 0 2px var(--ok)}.fq :disabled{opacity:.35}.fr0{display:flex;gap:8px}.fr0 button{flex:1;padding-inline:4px}#film .b3.p{background:var(--red);border-color:var(--red);color:#fff}.fn{margin:6px 0 0}.fn:empty{display:none}
#film .a{transform-box:fill-box;transform-origin:center}#film.still .a{animation-play-state:paused!important}
@media(prefers-reduced-motion:no-preference){#film[open]{animation:up .2s ease-out}#film .drift{animation:fdr 5s ease-in-out infinite alternate}#film .spin{animation:fsp 16s linear infinite}#film .bob{animation:fbo 1s ease-in-out infinite alternate}#film .sway{animation:fsw 1.6s ease-in-out infinite alternate}#film .flow{animation:ffl 1.2s linear infinite}#film .beat{animation:fbe .7s ease-in-out infinite alternate}#film .dl{transform-origin:left;animation:fdo 2.2s ease-in-out infinite alternate}#film .dr{transform-origin:right;animation:fdo 2.2s ease-in-out infinite alternate}}
@keyframes fdr{to{transform:translateX(18px)}}@keyframes fsp{to{transform:rotate(360deg)}}@keyframes fbo{to{transform:translateY(-9px)}}@keyframes fsw{from{transform:rotate(-3deg)}to{transform:rotate(3deg)}}@keyframes ffl{to{stroke-dashoffset:-60}}@keyframes fbe{to{transform:scale(1.07)}}@keyframes fdo{to{transform:scaleX(.72)}}
@media(max-width:350px){#film{padding:4px 10px 8px}#film>svg{max-height:46vh}.fs{min-height:84px;margin:4px 0}.fc{font-size:17px;padding:8px 12px}.ff .fr{width:70px}.fq svg{width:60px}.fq button{margin-bottom:6px}}
@media(max-height:520px) and (min-width:600px){#film[open]{width:min(900px,100vw);display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:0 14px;align-content:start}.fb0{grid-column:1/-1}#film>svg{grid-row:2/7;max-height:76vh}.fs{min-height:84px}.fq svg{width:60px}}
</style>""",1)
import shutil,pathlib
shutil.rmtree('../site/pal',ignore_errors=True);shutil.copytree('../pal/img','../site/pal')
open('../site/index.html','w').write(s)
