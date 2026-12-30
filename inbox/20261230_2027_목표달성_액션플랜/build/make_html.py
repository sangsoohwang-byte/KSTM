import base64,sys,os
logo=base64.b64encode(open('/home/user/KSTM/inbox/20261123_2026_성과발표_준비/build/logo.png','rb').read()).decode()
def tbl(head,rows,hl=(),cls=''):
    h=''.join(f'<th>{c}</th>' for c in head)
    b=''
    for i,r in enumerate(rows):
        b+=f'<tr class="{"hl" if i in hl else ""}">'+''.join(f'<td>{c}</td>' for c in r)+'</tr>'
    return f'<table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'
N=[0]
def slide(title,sub,body):
    N[0]+=1
    return f'''<section class="slide"><header><h2>{title}</h2>{f'<p class="sub">{sub}</p>' if sub else ''}</header>
<div class="body">{body}</div><footer><span>경성시험기(주) 기술영업부 | 2027 수주 80억 달성 액션플랜</span><span>{N[0]+1}</span></footer></section>'''
def stat(big,label,sub,dark=False):
    return f'<div class="stat{" dark" if dark else ""}"><div class="big">{big}</div><div class="lab">{label}</div><div class="ss">{sub}</div></div>'
def card(no,t,goal,items):
    li=''.join(f'<li>{x}</li>' for x in items)
    return f'<div class="card"><div class="ch"><span class="no">{no}</span><b>{t}</b><span class="goal">{goal}</span></div><ul>{li}</ul></div>'
S=[]
S.append(slide('요약 — 80억은 42억 + 38억','2027 수주 목표 80억 (2026 실적 46.9억 대비 +71%, 월 6.67억)',
 '<div class="grid4">'+stat('80억','2027 수주 목표','2026 46.9억 → +71%',True)+stat('42억','이미 보이는 수주','기본 수주 25억 + 이월 견적 17억')+stat('38억','새로 만들 수주','재도전 6억 + 신규 발굴·입찰 32억')+stat('16건','1억 이상 대형 수주','2026 11건(21.1억) → 16건 이상')+'</div>'
 '<div class="key"><b>핵심</b> 대형 건을 늘리고(11 → 16건), 이월 건은 상반기에 계약하고, 수출은 해외 대리점 5곳으로 판로를 넓힌다</div>'))
S.append(slide('80억의 구조 — 부문별','단위: 억 원 · 2026 실적은 12/30 기준',
 '<div class="eq"><div class="eqb">① 기본 수주<b>25</b><small>1억 미만 계약 + 개조·수리</small></div><span>+</span><div class="eqb">② 이월 견적<b>17</b><small>진행 견적 28.8억 × 확률</small></div><span>+</span><div class="eqb g">③ 새로 만들 수주<b>38</b><small>재도전 + 신규 발굴·입찰</small></div><span>=</span><div class="eqb d">2027 목표<b>80</b><small>월 6.67억</small></div></div>'+
 tbl(['부문','2026 실적','2027 목표','① 기본','② 이월','③ 새로','③ 주요 대상'],[
 ['챔버','20.6','<b>30</b>','8.0','0.7','<b class="gr">21.3</b>','지텍 디스플레이 챔버 재도전, 반도체·방산, 시험기관 대형 챔버'],
 ['기타+내화물','15.3','<b>23</b>','9.0','6.1','<b class="gr">7.9</b>','세명기업 재협상, KCL·KTR·KATRI 입찰'],
 ['자동차','3.3','<b>16</b>','2.0','8.6','<b class="gr">5.4</b>','넥스모·네오오토·DMT 후속, 우신·HL만도'],
 ['UTM','4.2','<b>7</b>','4.2','1.6','<b class="gr">1.2</b>','프로그램 갱신 후 노후 UTM 교체'],
 ['배터리','3.5','<b>4</b>','1.9','0.3','<b class="gr">1.8</b>','LGES 등 해외 공장'],
 ['<b>합계</b>','<b>46.9</b>','<b>80</b>','<b>25.1</b>','<b>17.3</b>','<b class="gr">37.6</b>','']],hl=(5,),cls='num')))
S.append(slide('이월 견적 — 상반기 계약 대상','견적발행대장 12/28 기준 · 단위: 억 원 · 계획에는 보수적으로 17억 반영',
 tbl(['고객','장비','견적','확률','기대','담당'],[
 ['큐랩솔루션','베어링 성능시험기 4종','7.09','70%','5.0','황상수'],
 ['남양넥스모','NNI 1차분','4.27','70%','3.0','황상수'],
 ['네오오토','감속기 성능시험기','3.50','70%','2.5','황상수'],
 ['DMT(동보)','감속기 성능·내구','2.80','70%','2.0','황상수'],
 ['경성정밀','KSUT-300HSO','2.13','60%','1.3','이병권'],
 ['KATRI','송산 이설','1.92','60%','1.2','황상수'],
 ['LUMAKS(중국)','Stick Slip','1.42','40%','0.6','황상수'],
 ['소액 진행 건','LGES·우신·엔티에스·청명 등','5.7','40%','2.3','각 담당'],
 ['<b>합계</b>','','<b>28.8</b>','','<b class="gr">17.9</b>','']],hl=(8,),cls='num')+
 '<p class="note">※ 태진정공 비틀림 피로·넥스모 스티어링은 제외 (12/21 판단)</p>'))
S.append(slide('실행 방안 ① — 국내 수주 네 갈래','A + B + C + D = 80억 (수출 대리점은 다음 장)',
 '<div class="grid2">'+
 card('A','이월 대형 건 상반기 계약','17억',['건마다 결정권자·예산 시점·경쟁사를 <b>1월 2주까지</b> 정리, 다음 연락일 지정','사장님 동행 필요 건(NNI, 큐랩, 모비스 계열) 1분기 방문','매월 첫 주 건별 진행 보고 (계약 / 지연 / 포기)'])+
 card('B','놓친 건 재도전','6억 이상',['2026 미수주 1·2위: 견적가 높음 21.1억, 투자 연기 20.3억','가격으로 놓친 건(지텍, DCF): <b>원가 재설계 + 기본형·옵션 분리</b> 재제안','투자 연기 건(세명기업 등): 예산 편성기(1~3월)에 재접촉'])+
 card('C','신규 고객·수요 발굴','32억',['챔버: 디스플레이·반도체·방산 목록, 분기 10곳 방문','시험기관 입찰: KCL·KTR·KATRI·지자체 TP 2027 계획 1월 확보','2026 신규 고객 20개사 재구매 · 휴면 A등급 23곳 재접촉'])+
 card('D','기본 수주 유지','25억',['개조·수리 7.4억 → 9억: <b>정기 점검·노후 부품 교체 패키지</b>','표준 UTM·소형 챔버 표준 견적가표로 견적 속도 개선'])+'</div>'))
S.append(slide('실행 방안 ② — 수출: 해외 대리점망 구축','해외법인 투자 건(LGES 미국, 율촌 폴란드 등)은 국내 파이프라인으로 관리 · 수출은 대리점 수로 관리',
 '<div class="two"><div><div class="funnel"><div class="f1">후보 발굴 <b>30곳</b></div><div class="f2">화상 미팅 <b>15곳</b></div><div class="f3">신규 계약 <b>5곳</b></div></div>'
 '<p class="note c">대리점 경유 견적 10억 · 수주 2억 (첫해)</p>'
 '<table class="sm"><tbody><tr><td>1분기</td><td>영문 자료·수출 가격표(FOB)·계약서 양식, 후보 30곳</td></tr><tr><td>2분기</td><td>화상 미팅 15곳, MOU 3곳</td></tr><tr><td>3~4분기</td><td>계약 5곳, 대리점 교육, 첫 견적·수주</td></tr></tbody></table></div>'
 '<div><ul class="kv">'
 '<li><b>제품</b><span>대리점이 혼자 설명할 수 있는 표준품부터 — 소형·중형 UTM, 소형 챔버, Stick Slip, 지그·소모품. 특수장비는 본사 직접</span></li>'
 '<li><b>지역(안)</b><span>중국(LUMAKS 외 1곳) · 일본(일본어 직접 협상) · 베트남·태국·인니 · 인도</span></li>'
 '<li><b>발굴</b><span>KOTRA 무역관·지사화사업·수출바우처, 전시회 참관, 기존 해외 고객 소개, LinkedIn</span></li>'
 '<li><b>지원</b><span>영문 카탈로그, 시연 영상, 견적 48시간 내 회신, <span class="gr b">대리점 할인율 국내 표준가 대비 15~25%</span></span></li>'
 '<li><b>조건</b><span>첫해 비독점 → 실적 후 지역 독점 검토 · 선수금 30~50%·신용장 · 해외법인 건은 본사 직판 + 소개 수수료</span></li>'
 '</ul></div></div>'))
S.append(slide('실행 방안 ③ — 숫자로 관리한다','매주 월요일 30분 파이프라인 회의 · 부서장에게 몰린 견적(63억, 57%)을 담당자별로 분산',
 tbl(['관리 지표','2026','2027 목표','점검'],[
 ['견적 발행액','110.6억','<b>190억</b> (월 16억)','월간'],
 ['1억 이상 수주','11건','<b>16건</b>','월간'],
 ['90일 넘은 미결 견적','13건','<b>0건</b>','주간'],
 ['대형 건 손익 사전 점검','—','<b>100%</b> (인건비 제외 50%)','건별'],
 ['신규 해외 대리점','1곳 (LUMAKS)','<b>5곳</b>','분기']],cls='num')+
 '<div class="qtr"><div><span>1분기</span><b>15억</b></div><div><span>2분기</span><b>35억</b></div><div><span>3분기</span><b>55억</b></div><div class="d"><span>4분기</span><b>80억</b></div></div><p class="note c">분기 누계 수주 목표 · 7월에 1분기·2분기 실적으로 중간 점검</p>'))
S.append(slide('담당자별 목표 배분 (안)','이월 견적은 낸 담당에게 · 부문은 2026 주 담당 기준 · 견적 목표 = 수주 목표 ÷ 42%',
 tbl(['담당','맡을 부문','2026 수주','2027 목표','증가','이월 기대','견적 발행 목표'],[
 ['양길모','챔버 30','20.6','<b class="gr">30억</b>','+46%','0.7','71억 (월 6억)'],
 ['황상수','자동차 16 · 특수장비 8 · 해외 대리점','7.6','<b class="gr">24억</b>','3.2배','약 15','57억 (월 5억)'],
 ['이병권 팀','기타·내화물 15 · UTM 7 · 배터리 4','18.7','<b class="gr">26억</b>','+39%','약 2','62억 (월 5억)'],
 ['<b>합계</b>','','<b>46.9</b>','<b>80억</b>','+71%','<b>17</b>','<b>190억</b>']],hl=(3,),cls='num')+
 '<div class="grid3">'
 '<div class="mini"><b>양길모</b>지텍 디스플레이 챔버 재도전, 반도체·방산 신규, 시험기관 대형 챔버 2~3건</div>'
 '<div class="mini"><b>황상수</b>이월 대형 건 약 15억 상반기 계약, 해외 대리점 5곳, 팀 파이프라인 관리</div>'
 '<div class="mini"><b>이병권 팀</b>KCL·KTR 입찰, 내화물·배터리, 표준 UTM, 개조·수리 패키지 — 팀 내 배분은 이병권이 정함</div></div>'
 '<p class="note">※ 이병권 팀 2026 실적은 이민행·황치일 담당분(4.9억) 포함</p>'))
S.append(slide('위험과 대응',None,
 tbl(['위험','대응'],[
 ['자동차 투자 재연기 (2026: 3.3억)','상반기에 결정이 안 나면 하반기 챔버·입찰로 보완'],
 ['AI 견적 비교로 가격 경쟁 심화','원가 DB로 견적 근거 확보, 기본형·옵션 분리, 손익 점검 기준 준수'],
 ['수주 증가 시 제작 여력 부족','생산·설계와 분기별 제작 계획 공유'],
 ['대형 건 하반기 집중','1분기 15억 달성 여부로 7월 중간 점검·계획 조정']])))
S.append(slide('확정 사항과 남은 논의','12/30 기준',
 '<div class="two"><div class="box ok"><h3>확정</h3><ul><li>2027 목표 80억 — 챔버 30 / 기타+내화물 23 / 자동차 16 / UTM 7 / 배터리 4</li><li>이월 건 확률: 큐랩·넥스모 NNI·네오오토·DMT 70%</li><li>수출: 해외법인 건은 국내 관리, 신규 대리점 5곳</li><li>대리점 할인율: 국내 표준가 대비 15~25%</li><li>담당 배분(안): 양길모 30 · 황상수 24 · 이병권 팀 26억</li></ul></div>'
 '<div class="box"><h3>남은 논의</h3><ol><li>챔버 신규 21억의 현실성</li><li>재도전 건 할인 한도</li><li>사장님 동행·지원이 필요한 건</li><li>생산 여력 (80억 수주 시 제작 가능 물량)</li><li>대리점 대상 국가 우선순위·독점 조건</li><li>전시회·KOTRA 사업 예산</li></ol></div></div>'))
CSS='''
*{box-sizing:border-box}body{margin:0;background:#e5e7eb;font-family:Calibri,"Malgun Gothic","맑은 고딕","Noto Sans KR",sans-serif;color:#1A1A2E}
.slide{width:1280px;height:720px;margin:24px auto;background:#fff;position:relative;box-shadow:0 2px 12px rgba(0,0,0,.12);overflow:hidden;display:flex;flex-direction:column}
.slide header{padding:34px 56px 0}.slide h2{margin:0;font-family:Cambria,"Malgun Gothic",serif;font-size:32px;color:#1E2761}
.slide header::after{content:"";display:block;width:64px;height:4px;background:#00B050;margin-top:12px}
.sub{margin:10px 0 0;color:#6B7280;font-size:16px}.body{flex:1;padding:20px 56px 0}
footer{position:absolute;bottom:0;left:0;right:0;height:38px;display:flex;justify-content:space-between;align-items:center;padding:0 56px;color:#6B7280;font-size:13px;border-top:1px solid #DCE2EE}
table{width:100%;border-collapse:collapse;font-size:17.5px}th{background:#1E2761;color:#fff;padding:9px 10px;text-align:left;font-weight:700}
td{padding:11px 10px;border-bottom:1px solid #DCE2EE}tr.hl td{background:#F4F6FB}table.num td:not(:first-child):not(:last-child){text-align:center}table.num th{text-align:center}
.gr{color:#00B050}.b{font-weight:700}.note{color:#6B7280;font-size:14px;margin:10px 0 0}.c{text-align:center}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;margin-top:20px}
.stat{background:#F4F6FB;border-radius:10px;padding:30px 22px;border-top:5px solid #00B050}.stat .big{font-family:Cambria,serif;font-size:56px;font-weight:700;color:#1E2761}
.stat .lab{font-size:19px;font-weight:700;margin-top:6px}.stat .ss{color:#6B7280;font-size:15px;margin-top:8px;line-height:1.4}
.stat.dark{background:#1E2761}.stat.dark .big{color:#fff}.stat.dark .lab{color:#fff}.stat.dark .ss{color:#CADCFC}
.key{margin-top:40px;background:#1E2761;color:#fff;border-radius:10px;padding:22px 28px;font-size:20px}.key b{color:#00B050;margin-right:14px}
.eq{display:flex;align-items:center;gap:12px;margin-bottom:18px}.eq>span{font-size:28px;color:#6B7280;font-weight:700}
.eqb{flex:1;background:#F4F6FB;border-radius:8px;padding:10px 14px;font-size:15px;font-weight:700;display:flex;flex-direction:column}.eqb b{font-family:Cambria,serif;font-size:34px;color:#1E2761}.eqb small{color:#6B7280;font-weight:400}
.eqb.g{border:2px solid #00B050}.eqb.g b{color:#00B050}.eqb.d{background:#1E2761;color:#fff}.eqb.d b{color:#fff}.eqb.d small{color:#CADCFC}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:18px}.card{border:1px solid #DCE2EE;border-radius:10px;padding:20px 24px;background:#fff}
.ch{display:flex;align-items:center;gap:12px;font-size:20px;color:#1E2761}.no{width:34px;height:34px;border-radius:50%;background:#00B050;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700}
.goal{margin-left:auto;background:#1E2761;color:#fff;border-radius:14px;padding:3px 14px;font-size:15px}.card ul{margin:12px 0 0;padding-left:20px;font-size:18px;line-height:1.75}
.two{display:grid;grid-template-columns:1fr 1.25fr;gap:32px}.funnel div{margin:0 auto 8px;color:#fff;text-align:center;padding:14px;border-radius:6px;font-size:18px}
.funnel b{font-size:24px;margin-left:8px}.f1{width:100%;background:#1E2761}.f2{width:78%;background:#1E2761;opacity:.85}.f3{width:56%;background:#00B050}
table.sm{margin-top:14px;font-size:15px}table.sm td:first-child{font-weight:700;color:#1E2761;width:80px}
.kv{list-style:none;padding:0;margin:0}.kv li{display:grid;grid-template-columns:90px 1fr;padding:12px 0;border-bottom:1px solid #DCE2EE;font-size:16px;line-height:1.5}.kv li b{color:#1E2761}
.qtr{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:22px}.qtr div{background:#F4F6FB;border-radius:8px;padding:12px;text-align:center}
.qtr span{display:block;color:#6B7280;font-size:15px}.qtr b{font-family:Cambria,serif;font-size:30px;color:#1E2761}.qtr .d{background:#1E2761}.qtr .d b{color:#00B050}.qtr .d span{color:#CADCFC}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:20px}.mini{background:#F4F6FB;border-left:4px solid #00B050;padding:16px 18px;font-size:16.5px;line-height:1.5}.mini b{display:block;color:#1E2761;font-size:17px;margin-bottom:4px}
.box{border:1px solid #DCE2EE;border-radius:10px;padding:18px 24px}.box h3{margin:0 0 8px;font-family:Cambria,serif;color:#1E2761;font-size:22px}.box.ok{border-top:5px solid #00B050}.box ul,.box ol{font-size:17px;line-height:1.8;padding-left:22px;margin:0}
.cover{background:#F2F2F2}.cover .c1,.cover .c2,.cover .c3{position:absolute;border-radius:50%;background:#BFBFBF;opacity:.55}
.cover .c1{width:420px;height:420px;right:-120px;top:-140px}.cover .c2{width:220px;height:220px;right:260px;bottom:-90px;opacity:.4}.cover .c3{width:140px;height:140px;left:-50px;bottom:120px;opacity:.35}
.cover .ct{position:absolute;left:90px;top:210px}.cover h1{font-family:Cambria,"Malgun Gothic",serif;font-size:50px;margin:0;color:#1A1A2E}.cover .cs{font-size:24px;color:#00B050;font-weight:700;margin-top:16px}
.cover .cd{font-size:18px;color:#6B7280;margin-top:40px;line-height:1.6}.cover img{position:absolute;right:56px;bottom:40px;height:90px}
@media print{body{background:#fff}.slide{margin:0;box-shadow:none;page-break-after:always}@page{size:1280px 720px;margin:0}}
'''
cover=f'''<section class="slide cover"><div class="c1"></div><div class="c2"></div><div class="c3"></div><div class="ct"><h1>2027 수주 80억 달성 액션플랜</h1><div class="cs">사장님 지시사항 — 목표 달성의 구체적 방법</div><div class="cd">2026. 12. 30<br>경성시험기(주) 기술영업부</div></div><img src="data:image/png;base64,{logo}" alt="경성시험기 로고"></section>'''
end=f'''<section class="slide cover"><div class="c1"></div><div class="c2"></div><div class="ct"><h1>감사합니다</h1><div class="cs">논의 후 확정안으로 정리하겠습니다</div></div><img src="data:image/png;base64,{logo}" alt="경성시험기 로고"></section>'''
html=f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>2027 수주 80억 달성 액션플랜</title><style>{CSS}</style></head><body>{cover}{"".join(S)}{end}</body></html>'
open(sys.argv[1],'w',encoding='utf-8').write(html)
