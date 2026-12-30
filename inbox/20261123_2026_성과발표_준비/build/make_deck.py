# 2026 영업부 성과발표 생성 스크립트 (v22: 미달 원인→달성방안, 80억 구조 추가) (경성시험기 테마)
import sys
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION

NAVY=RGBColor(0x1E,0x27,0x61); GREEN=RGBColor(0x00,0xB0,0x50); TXT=RGBColor(0x1A,0x1A,0x2E)
GRAY=RGBColor(0x6B,0x72,0x80); LINE=RGBColor(0xDC,0xE2,0xEE); TINT=RGBColor(0xF4,0xF6,0xFB)
ONDARK=RGBColor(0xCA,0xDC,0xFC); WHITE=RGBColor(0xFF,0xFF,0xFF); LGRAY=RGBColor(0xF2,0xF2,0xF2); MGRAY=RGBColor(0xBF,0xBF,0xBF)
ASOF='수주·매출 12/30 기준'

p=Presentation(); p.slide_width=Inches(13.333); p.slide_height=Inches(7.5)
BL=p.slide_layouts[6]

def box(s,x,y,w,h,fill=None,line=None,shape=MSO_SHAPE.RECTANGLE):
    sh=s.shapes.add_shape(shape,Inches(x),Inches(y),Inches(w),Inches(h))
    if fill is None: sh.fill.background()
    else: sh.fill.solid(); sh.fill.fore_color.rgb=fill
    if line is None: sh.line.fill.background()
    else: sh.line.color.rgb=line; sh.line.width=Pt(1)
    sh.shadow.inherit=False
    return sh

def text(s,x,y,w,h,t,size=14,color=TXT,bold=False,font='Calibri',align=PP_ALIGN.LEFT,anchor=MSO_ANCHOR.TOP):
    tb=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)); tf=tb.text_frame; tf.word_wrap=True
    tf.vertical_anchor=anchor; tf.margin_left=tf.margin_right=Inches(0.05)
    lines=t if isinstance(t,list) else [t]
    for i,l in enumerate(lines):
        para=tf.paragraphs[0] if i==0 else tf.add_paragraph(); para.alignment=align
        if isinstance(l,tuple): l,kw=l
        else: kw={}
        r=para.add_run(); r.text=l; f=r.font; f.size=Pt(kw.get('size',size)); f.bold=kw.get('bold',bold)
        f.color.rgb=kw.get('color',color); f.name=kw.get('font',font)
        para.space_after=Pt(kw.get('after',4))
    return tb

def header(s,title,sub=None,no=None):
    box(s,0,0,13.333,0.08,NAVY)
    text(s,0.6,0.35,10.5,0.7,title,28,TXT,True,'Cambria')
    if sub: text(s,0.6,1.0,11,0.4,sub,14,GRAY)
    box(s,0.6,1.42,1.0,0.05,GREEN)
    text(s,0.6,7.0,8,0.3,'경성시험기(주) 기술영업부 | 2026 실적 보고 및 2027 사업 계획',10,GRAY)
    if no: text(s,11.7,7.0,1.0,0.3,str(no),10,GRAY,align=PP_ALIGN.RIGHT)

def table(s,x,y,w,h,data,colw=None,hl_rows=(),font=12,first_bold=True):
    R,C=len(data),len(data[0])
    t=s.shapes.add_table(R,C,Inches(x),Inches(y),Inches(w),Inches(h)).table
    if colw:
        for i,cw in enumerate(colw): t.columns[i].width=Inches(cw)
    for r in range(R):
        for c in range(C):
            cell=t.cell(r,c); cell.text=''; tf=cell.text_frame
            run=tf.paragraphs[0].add_run(); run.text=str(data[r][c]); f=run.font; f.size=Pt(font); f.name='Calibri'
            tf.paragraphs[0].alignment=PP_ALIGN.CENTER if c>0 else PP_ALIGN.LEFT
            cell.vertical_anchor=MSO_ANCHOR.MIDDLE
            cell.margin_left=cell.margin_right=Inches(0.08)
            cell.fill.solid()
            if r==0:
                cell.fill.fore_color.rgb=NAVY; f.color.rgb=WHITE; f.bold=True
            elif r in hl_rows:
                cell.fill.fore_color.rgb=TINT; f.bold=True; f.color.rgb=TXT
            else:
                cell.fill.fore_color.rgb=WHITE; f.color.rgb=TXT; f.bold=(c==0 and first_bold)
    return t

def stat(s,x,y,w,h,big,label,sub,dark=False):
    box(s,x,y,w,h,NAVY if dark else TINT)
    box(s,x,y,0.08,h,GREEN)
    text(s,x+0.3,y+0.2,w-0.4,0.4,label,13,ONDARK if dark else GRAY)
    text(s,x+0.3,y+0.55,w-0.4,0.9,big,36,WHITE if dark else TXT,True,'Cambria')
    text(s,x+0.3,y+1.45,w-0.4,0.6,sub,12,ONDARK if dark else GRAY)

def style_chart(ch,legend=True):
    ch.font.size=Pt(11); ch.font.name='Calibri'; ch.font.color.rgb=TXT
    ch.has_legend=legend; ch.has_title=False
    if legend: ch.legend.position=XL_LEGEND_POSITION.TOP; ch.legend.include_in_layout=False
    try:
        ch.value_axis.major_gridlines.format.line.color.rgb=LINE
        ch.value_axis.format.line.fill.background()
        ch.value_axis.tick_labels.font.color.rgb=GRAY
        ch.category_axis.format.line.color.rgb=LINE
    except Exception: pass

def cover(title,sub,date):
    s=p.slides.add_slide(BL)
    box(s,0,0,13.333,7.5,LGRAY)
    for (x,y,d) in [(9.4,-1.6,5.2),(11.2,3.9,3.4),(-1.2,5.4,2.6)]:
        box(s,x,y,d,d,MGRAY,shape=MSO_SHAPE.OVAL)
    text(s,0.9,2.2,9,1.4,title,40,TXT,True,'Cambria')
    text(s,0.9,3.65,9,0.6,sub,20,GREEN,True)
    text(s,0.9,4.5,9,0.8,date,16,TXT)
    import os; s.shapes.add_picture(os.path.join(os.path.dirname(os.path.abspath(__file__)),'logo.png'),Inches(11.85),Inches(5.85),height=Inches(1.15))
    return s

# 1 표지
cover('2026 영업부 실적 보고\n및 2027 사업 계획','기술영업부','2026. 12. 30  |  경성시험기 주식회사')

# 2 한눈에
s=p.slides.add_slide(BL); header(s,'2026년 한눈에 보기',ASOF,2)
stat(s,0.6,1.8,2.9,2.2,'46.9억','수주 (KPI 매출액)','목표 80억의 59% · 전년 55.3억의 85%',dark=True)
stat(s,3.7,1.8,2.9,2.2,'62.6억','매출 (세금계산서)','전년 79.9억의 78% (수출 21.2억 포함)')
stat(s,6.8,1.8,2.9,2.2,'20개사','신규 고객 (장비)','목표 30개사의 67% · 신규 수주 13.1억')
stat(s,9.9,1.8,2.9,2.2,'3.2억','수출 수주','전체 수주의 7% · 미국·인도 신규 진입')
box(s,0.6,4.4,12.2,2.3,WHITE,LINE)
text(s,0.9,4.55,11.6,2.1,[('핵심 메시지',{'bold':True,'size':16,'color':NAVY,'after':8}),
 '•  챔버가 주력 부문으로 자리잡음 — 전체 수주의 44% (20.6억)',
 '•  신규 고객 20개사 확보 (전년 12개사의 1.7배), 신규 고객 수주 13.1억',
 '•  자동차(3.3억, 목표 15억)와 특수장비(기타·내화물 15.3억, 목표 30억)가 목표 미달의 주원인',
 '•  2027 목표 80억 — 이월 파이프라인 조기 수주와 챔버·특수장비 확대로 달성'],15)

# 3 부문별
s=p.slides.add_slide(BL); header(s,'2026 수주 실적 — 부문별 목표 대비','단위: 억 원, 공급가액 · '+ASOF,3)
rows=[['구분','2025 실적','2026 목표','2026 실적','목표 대비'],
 ['챔버','18.7','25.0','20.6','82%'],['기타 + 내화물','14.3','30.0','15.3','51%'],
 ['UTM','4.9','6.0','4.2','69%'],['배터리','3.4','4.0','3.5','87%'],
 ['자동차','14.1','15.0','3.3','22%'],['합계','55.3','80.0','46.9','59%']]
table(s,0.6,1.8,5.6,3.9,rows,[1.6,1.0,1.0,1.0,1.0],hl_rows=(6,),font=13)
text(s,0.6,5.85,5.6,0.9,['※ 각 부문 금액에는 개조·수리 수주 포함 (전년과 같은 기준)','※ 기타 13.4억 + 내화물 1.9억'],11,GRAY)
cd=CategoryChartData(); cd.categories=['챔버','기타+내화물','UTM','배터리','자동차']
cd.add_series('2026 목표',(25,30,6,4,15)); cd.add_series('2026 실적',(20.6,15.3,4.2,3.5,3.3))
gf=s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED,Inches(6.6),Inches(1.7),Inches(6.2),Inches(5.0),cd); ch=gf.chart
style_chart(ch); pl=ch.plots[0]; pl.gap_width=60; pl.overlap=-10
pl.series[0].format.fill.solid(); pl.series[0].format.fill.fore_color.rgb=LINE
pl.series[1].format.fill.solid(); pl.series[1].format.fill.fore_color.rgb=NAVY
pl.has_data_labels=True; pl.data_labels.font.size=Pt(11); pl.data_labels.number_format='0.0'; pl.data_labels.number_format_is_linked=False
pl.data_labels.position=XL_LABEL_POSITION.OUTSIDE_END

# 4 월별 누적
s=p.slides.add_slide(BL); header(s,'월별 수주 추이 — 누적 계획 대비','단위: 억 원 · 월 계획 6.66억',4)
mon=[6.16,1.48,4.68,2.46,0.92,4.92,2.48,9.63,2.57,2.97,5.57,3.08]
cum=[];c=0
for v in mon: c+=v; cum.append(round(c,2))
cd=CategoryChartData(); cd.categories=[f'{i}월' for i in range(1,13)]
cd.add_series('월 수주',mon)
gf=s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED,Inches(0.6),Inches(1.7),Inches(6.1),Inches(4.9),cd); ch=gf.chart; style_chart(ch,False)
pl=ch.plots[0]; pl.gap_width=50; pl.series[0].format.fill.solid(); pl.series[0].format.fill.fore_color.rgb=NAVY
pl.series[0].points[7].format.fill.solid(); pl.series[0].points[7].format.fill.fore_color.rgb=GREEN
pl.has_data_labels=True; pl.data_labels.font.size=Pt(10); pl.data_labels.number_format='0.0'; pl.data_labels.number_format_is_linked=False; pl.data_labels.position=XL_LABEL_POSITION.OUTSIDE_END
text(s,0.6,1.55,6,0.3,'월별 수주',13,GRAY,True)
cd=CategoryChartData(); cd.categories=[f'{i}월' for i in range(1,13)]
cd.add_series('누적 계획',[round(6.6667*i,1) for i in range(1,13)]); cd.add_series('누적 실적',cum)
gf=s.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS,Inches(6.9),Inches(1.7),Inches(5.9),Inches(4.9),cd); ch=gf.chart; style_chart(ch)
for se,col in zip(ch.plots[0].series,[MGRAY,GREEN]):
    se.format.line.color.rgb=col; se.format.line.width=Pt(2.5); se.smooth=False
    se.marker.format.fill.solid(); se.marker.format.fill.fore_color.rgb=col; se.marker.format.line.color.rgb=col
text(s,0.6,6.6,12.2,0.4,'8월 KCL 횡성 방폭형 워크인챔버 수주로 9.6억 최대 · 12월은 냉열 PTC 챔버 2.4억 포함, 12/28 포항세라믹 슬라그회전침식기 0.14억 추가 (12/30 확인)',12,GRAY)

# 5 구성
s=p.slides.add_slide(BL); header(s,'수주 구성 분석','단위: 억 원 · '+ASOF,5)
def donut(x,title,cats,vals,cols):
    text(s,x,1.65,4.0,0.4,title,15,NAVY,True,'Cambria',PP_ALIGN.CENTER)
    cd=CategoryChartData(); cd.categories=cats; cd.add_series(title,vals)
    gf=s.shapes.add_chart(XL_CHART_TYPE.DOUGHNUT,Inches(x),Inches(2.05),Inches(4.0),Inches(4.6),cd); ch=gf.chart
    ch.font.size=Pt(11); ch.font.name='Calibri'; ch.has_title=False; ch.has_legend=True; ch.legend.position=XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout=False
    pl=ch.plots[0]; pl.has_data_labels=True; dl=pl.data_labels; dl.number_format='0.0'; dl.number_format_is_linked=False; dl.font.size=Pt(11); dl.font.bold=True; dl.font.color.rgb=WHITE
    for i,cc in enumerate(cols):
        pt=pl.series[0].points[i]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb=cc
donut(0.4,'신규 제작 vs 개조·수리',['신규 제작 39.4억 (84%)','개조·수리 7.4억 (16%)'],[39.4,7.4],[NAVY,GREEN])
donut(4.65,'신규 고객 vs 기존 고객',['기존 고객 33.8억 (72%)','신규 고객 13.1억 (28%)'],[33.8,13.1],[NAVY,GREEN])
donut(8.9,'내수 vs 수출',['내수 43.6억 (93%)','수출 3.2억 (7%)'],[43.6,3.2],[NAVY,GREEN])
text(s,0.6,6.65,12.2,0.35,'담당자별: 양길모 20.6 · 이병권 13.8 · 황상수 7.6 · 황치일 2.4 · 이민행 2.2 · 기타 0.3  |  신규 고객: 12월 포함 20개사 (개조수리·기존 고객 사업장 제외)',12,GRAY)

# 6 주요 수주
s=p.slides.add_slide(BL); header(s,'주요 수주 프로젝트 (1억 원 이상)','단위: 억 원',6)
rows=[['월','고객','장비','부문','금액','비고'],
 ['8월','KCL 횡성','방폭형 워크인챔버 (2건)','챔버','7.28','기존 고객 신규 사업장'],
 ['12월','냉열','PTC 챔버','챔버','2.40','신규 고객'],
 ['11월','청호나이스','열충격기·수압·염수분무기','챔버','1.73','신규 고객'],
 ['10월','LGES 미국','배터리 네일시험기','배터리','1.62','수출'],
 ['3월','DSR제강','수평인장시험기 수리','기타','1.55','개조'],
 ['1월','엔씨티','대형 온도급변챔버','챔버','1.48',''],
 ['8월','부경대','낙석방지망 장력시험기','기타','1.43','신규 고객'],
 ['1월','성일기공','2 kN·m 커플링 내구시험기','기타','1.40',''],
 ['11월','KTR','압축강도시험기 3 MN','기타','1.15',''],
 ['6월','아주엔지니어링','지표변위계 성능검사장비','기타','1.07','신규 고객']]
table(s,0.6,1.75,12.2,4.8,rows,[0.8,2.2,4.6,1.2,1.2,2.2],font=12)
text(s,0.6,6.6,12.2,0.4,'※ KCL 횡성 방폭형 워크인챔버는 3.64억 × 2대 (확인 완료)',11,GRAY)

# 7 신규 고객·수출
s=p.slides.add_slide(BL); header(s,'신규 고객 및 수출 현황',ASOF,7)
box(s,0.6,1.8,6.0,4.9,TINT); box(s,0.6,1.8,6.0,0.6,NAVY)
text(s,0.8,1.87,5.6,0.5,'신규 고객 20개사 · 수주 13.1억',16,WHITE,True,'Cambria')
text(s,0.85,2.55,5.6,4.1,[
 ('챔버',{'bold':True,'color':NAVY}),'냉열, 청호나이스, 경일대, 충북TP, 케이씨텍, 에프앤디컴퍼니, 한국소방산업기술원, 아이원에너지, 청명첨단소재',
 ('UTM',{'bold':True,'color':NAVY}),'씨엠씨엘, 벤플러스',
 ('기타·특수',{'bold':True,'color':NAVY}),'부경대, 아주엔지니어링, 삼원이앤비, 제이엠, 율촌, 에스비패널, 삼위정밀, 씨넷, 포항세라믹'],12)
box(s,6.8,1.8,6.0,4.9,TINT); box(s,6.8,1.8,6.0,0.6,NAVY)
text(s,7.0,1.87,5.6,0.5,'수출 수주 3.2억 (7%)',16,WHITE,True,'Cambria')
rows=[['고객','장비','금액'],['LGES 미국','배터리 네일시험기','1.62'],['율촌 (수출용)','유압식 UTM 500 kN 외','0.88'],
 ['효성 인도공장','직물 인장피로시험기','0.38'],['강소남양 중국','기설 장비 수리·점검','0.15'],['삼성SDI 헝가리 외','지그·수리부품','0.16']]
table(s,7.0,2.6,5.6,2.9,rows,[1.8,2.8,1.0],font=12)
text(s,7.0,5.65,5.6,1.0,['미국·인도 신규 진입은 성과','중국 Stick Slip 직수출(Ruitai)은 12월 협의 중'],12,GRAY)

# 8 매출
s=p.slides.add_slide(BL); header(s,'2026 매출 실적 (세금계산서 기준)','단위: 억 원 · 공급가액',8)
stat(s,0.6,1.8,3.6,2.2,'62.6억','2026 매출 (12/30까지)','전년 79.9억 대비 78%',dark=True)
rows=[['구분','2026 (12/30까지)','2025 연간'],['영업 (장비)','49.4','46.2'],['A/S','8.8','6.7'],['교정','4.5','5.4'],['수출','1.4 (별도)','21.2'],['합계','62.6','79.9']]
table(s,0.6,4.3,3.6,2.5,rows,[1.2,1.4,1.0],hl_rows=(5,),font=11)
rev=[2.59,9.79,3.50,4.69,4.84,6.52,2.97,2.00,5.83,4.39,6.61,8.85]
cd=CategoryChartData(); cd.categories=[f'{i}월' for i in range(1,13)]; cd.add_series('월 매출',rev)
gf=s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED,Inches(4.6),Inches(1.7),Inches(8.2),Inches(4.6),cd); ch=gf.chart; style_chart(ch,False)
pl=ch.plots[0]; pl.gap_width=50; pl.series[0].format.fill.solid(); pl.series[0].format.fill.fore_color.rgb=NAVY
pl.has_data_labels=True; pl.data_labels.font.size=Pt(10); pl.data_labels.number_format='0.0'; pl.data_labels.number_format_is_linked=False; pl.data_labels.position=XL_LABEL_POSITION.OUTSIDE_END
text(s,4.6,6.35,8.2,0.6,['영업 49.4억으로 전년(46.2억) 초과 — 12월 KCL 횡성 2호기 3.6억 · A/S 8.8억도 전년(6.7억) 초과','12월은 12/30까지(1/15까지 추가 발행 가능) · 수출 1.4억(수출신고 기준)을 더하면 64.1억'],11,GRAY)

# 9 KPI
s=p.slides.add_slide(BL); header(s,'2026 KPI 실적','11월 KPI 보고 + 12월 수주 반영(12/30) · KPI 매출액 = 수주 기준',9)
rows=[['Strategic Task','KPI','가중치','2025 실적','2026 목표','누적 실적','달성률'],
 ['매출 달성','매출액 (수주)','50','55.3억','80억','46.9억','59%'],
 ['','신규고객 확보','20','12개사','30개사','20개사','67%'],
 ['고객 만족','검수서 완성율','20','-','100%','8/13대 (11월까지)','61%'],
 ['매뉴얼','매뉴얼 완성율','10','-','100%','100%','100%']]
table(s,0.6,1.8,12.2,2.6,rows,[1.8,2.2,1.1,1.5,1.5,2.2,1.9],font=13)
box(s,0.6,4.7,12.2,1.9,TINT)
text(s,0.85,4.85,11.8,1.7,[('KPI 해설',{'bold':True,'color':NAVY,'size':15}),
 '•  매출액(수주): 월 계획 6.66억 대비 월평균 3.9억 — 대형 자동차·특수장비 건 지연이 원인',
 '•  신규고객: 20개사로 전년(12개사)의 1.7배 (12월 포함, 개조수리·기존 고객 지점 제외) — 목표에는 못 미쳤으나 고객 기반은 넓어짐',
 '•  검수서: 11월 출하분 미기재로 누적 8/13대 유지 · 매뉴얼: 100% — 매뉴얼 없이는 납품하지 않음'],13)

# 10 전략 점검
s=p.slides.add_slide(BL); header(s,'2026 중점 전략 점검','2025.12 발표한 4대 전략 기준',10)
rows=[['2026 전략','결과','평가'],
 ['① 포트폴리오 재편 — 챔버·특수장비 집중','챔버 20.6억(+10%) · 지반경사계·지표변위계 교정기기, 내화물 시험기 수주 — 볼륨은 작음','△'],
 ['② 챔버 — 반도체·디스플레이 고객 다변화','반도체·디스플레이 진출 — 케이씨텍 등 수주가 막 시작된 단계 · EEV 적용은 미착수(검토 전)','△'],
 ['③ UTM 경쟁력 — 디자인·프로그램 신규','수주 4.2억(목표 6억) · 신규 프로그램 실사용 완성도 미확보 → 2027 초 실사용 목표','△'],
 ['④ 해외 시장 개척 — 중국 Stick Slip 직수출','LGES 미국·효성 인도 신규 진입 / 중국 직수출은 협의 중','△']]
t=table(s,0.6,1.8,12.2,3.6,rows,[4.6,6.4,1.2],font=13)
for r in range(1,5):
    c=t.cell(r,2); c.text_frame.paragraphs[0].runs[0].font.size=Pt(20); c.text_frame.paragraphs[0].runs[0].font.bold=True
    c.text_frame.paragraphs[0].runs[0].font.color.rgb=GREEN if '○' in c.text else NAVY
text(s,0.6,5.6,12.2,1.0,['○ 달성 · △ 일부 달성 · × 미달성','평가 확정 (12/21) — 방향은 맞았으나 성과는 시작 단계 → 2027에 이어서 추진'],12,GRAY)

# 11 분석
s=p.slides.add_slide(BL); header(s,'전년 대비 분석 — 잘된 점과 부족한 점',None,11)
for x,w,ttl,items,dark in [
 (0.6,3.0,'잘된 점',['챔버가 주력으로 자리잡음 (수주의 44%)','신규 고객 20개사 — 전년의 1.7배','미국·인도 수출 신규 진입','장비·A/S 매출 모두 전년 초과'],True),
 (3.75,3.0,'부족한 점',['자동차 3.3억 — 목표의 22%','기타·특수장비 15.3억 — 목표의 51%','UTM 4.2억 — 목표의 69%','수출 수주 비중 7%에 그침'],False)]:
    box(s,x,1.8,w,4.9,NAVY if dark else TINT); box(s,x,1.8,w,0.08,GREEN)
    text(s,x+0.2,1.95,w-0.4,0.5,ttl,18,WHITE if dark else NAVY,True,'Cambria')
    text(s,x+0.15,2.6,w-0.25,4.0,['•  '+it for it in items],12,WHITE if dark else TXT)
x,w=6.9,5.9
box(s,x,1.8,w,4.9,TINT); box(s,x,1.8,w,0.08,GREEN)
text(s,x+0.2,1.95,w-0.4,0.5,'원인',18,NAVY,True,'Cambria')
H=lambda h:(h,{'bold':True,'color':NAVY,'size':12.5,'after':1})
text(s,x+0.2,2.5,w-0.35,3.9,[
 H('① 자동차 — 투자 이월'),
 '•  모비스 투자계획 변경 → 네오오토 3.5억 · DMT 2.8억 감속기 시험기 내년으로',
 '•  남양넥스모 NNI 4.3억 결정 지연 · 북미향(디아이티) 4.0억은 현지 구매로 전환',
 H('② 특수장비 — 예산 이월'),
 '•  KATRI 송산 이설 1.9억 내년 예산 · 세명기업 집중유압원 6.5억 예산 재검토',
 H('③ 가격 경쟁력 — 견적가 높음 15건 21.1억'),
 '•  DCF트랙 롤러 머드 내구시험기 4.4억 · 디스플레이 에이징·Micro LED 챔버(지텍) 6.6억',
 H('④ UTM — 제품 완성도'),
 '•  신규 프로그램 실사용 완성도 미확보 (2027년 초 예정) · 경성정밀 2.1억 진행 중',
 H('⑤ 수출 — 일정 지연'),
 '•  중국 LUMAKS 1.4억 일정 지연 · Ruitai 직수출 12월 협의 중'],11.5)
text(s,x+0.2,6.3,w-0.35,0.35,'미수주 사유 1·2위: 투자·계획 변경 20.3억 · 견적가 높음 21.1억 (견적대장 12/28)',9.5,GRAY)

# 12 미달 원인 → 달성방안
s=p.slides.add_slide(BL); header(s,'2026 목표 미달 원인과 2027 달성방안','2026 목표 80억 → 실적 46.9억 (59%) · 원인별로 2027 대응을 정함',12)
rows=[['미달 원인','2026 결과','2027 달성방안','2027 목표'],
 ['① 자동차 — 투자 이월','3.3억 (목표의 22%)','이월 견적(NNI·네오오토·DMT) 상반기 계약 — 결정권자·예산 시점 1월 정리, 사장님 동행 방문','16억'],
 ['② 특수장비 — 예산 이월','15.3억 (목표의 51%)','KATRI·세명기업은 예산 편성기(1~3월) 재접촉 · 시험기관 입찰 일정표 1월 확보','23억'],
 ['③ 가격 경쟁력','견적가 높음 15건 21.1억','지텍·DCF 원가 재설계 + 기본형·옵션 분리 재제안 · 사입부품 단가 DB로 견적 근거','재도전 6억+'],
 ['④ UTM — 제품 완성도','4.2억 (목표의 69%)','신규 프로그램 2027 초 완성 → 노후 UTM 교체 제안 · 표준 견적가표','7억'],
 ['⑤ 수출 — 일정 지연·편중','수출 비중 7%','해외법인 건은 국내 관리 · 해외 신규 대리점 5곳 (할인율 15~25%)','대리점 5곳']]
tb=table(s,0.6,1.75,12.2,4.0,rows,[2.6,2.2,5.9,1.5],font=12.5)
for r in range(1,len(rows)):
    for c in (2,):
        tb.cell(r,c).text_frame.paragraphs[0].alignment=PP_ALIGN.LEFT
    run=tb.cell(r,3).text_frame.paragraphs[0].runs[0]; run.font.color.rgb=GREEN; run.font.bold=True
box(s,0.6,5.95,12.2,0.85,NAVY); box(s,0.6,5.95,0.1,0.85,GREEN)
text(s,0.9,5.95,11.8,0.85,'공통: 1억 이상 대형 수주 10건 → 16건 · 견적 발행 190억 (월 16억) · 매주 파이프라인 회의 · 대형 건 손익 사전 점검',15,WHITE,True,anchor=MSO_ANCHOR.MIDDLE)

# 13 80억 달성 구조
s=p.slides.add_slide(BL); header(s,'80억 달성 구조와 담당자 배분','이미 보이는 42억 + 새로 만들 38억 · 단위: 억 원',13)
eq=[('① 기본 수주','25','1억 미만 계약 + 개조·수리',TINT,NAVY),('② 이월 견적','17','진행 견적 28.8억 × 확률',TINT,NAVY),
    ('③ 새로 만들 수주','38','재도전 6 + 신규 발굴·입찰 32',TINT,GREEN),('2027 목표','80','월 6.67억',NAVY,WHITE)]
for i,(a,b,c,bg,fc) in enumerate(eq):
    x=0.6+i*3.1
    box(s,x,1.75,2.75,1.45,bg); box(s,x,1.75,2.75,0.07,GREEN)
    text(s,x+0.2,1.85,2.4,0.4,a,13,WHITE if bg==NAVY else GRAY,True)
    text(s,x+0.2,2.2,2.4,0.6,b,32,fc,True,'Cambria')
    text(s,x+0.2,2.78,2.45,0.4,c,11,ONDARK if bg==NAVY else GRAY)
    if i<3: text(s,x+2.75,2.15,0.35,0.6,'=' if i==2 else '+',24,GRAY,True,align=PP_ALIGN.CENTER)
rows=[['담당','맡을 부문','2026 수주','2027 목표','이월 기대','견적 발행 목표'],
 ['양길모','챔버 30','20.6','30억','0.7','71억 (월 6억)'],
 ['황상수','자동차 16 · 특수장비 8','7.6','24억','약 15','57억 (월 5억)'],
 ['이병권 팀','기타 15 · UTM 7 · 배터리 4','18.7','26억','약 2','62억 (월 5억)'],
 ['합계','','46.9','80억','17','190억']]
tb=table(s,0.6,3.45,8.3,2.6,rows,[1.1,2.6,0.95,0.95,0.9,1.8],hl_rows=(4,),font=12)
for r in (1,2,3):
    run=tb.cell(r,3).text_frame.paragraphs[0].runs[0]; run.font.color.rgb=GREEN; run.font.bold=True
box(s,9.15,3.45,3.65,2.6,TINT); box(s,9.15,3.45,0.08,2.6,GREEN)
text(s,9.4,3.55,3.3,0.4,'분기 누계 수주 목표',14,NAVY,True,'Cambria')
text(s,9.4,4.0,3.3,2.0,[('1분기  15억',{'size':15}),('2분기  35억',{'size':15}),('3분기  55억',{'size':15}),('4분기  80억',{'size':15,'bold':True,'color':GREEN})],15)
text(s,0.6,6.2,12.2,0.7,['※ 견적 발행 목표 = 수주 목표 ÷ 42% (2026 견적 대비 수주 비율) · 이병권 팀 2026 실적은 이민행 등 담당분 포함',
 '※ 7월에 상반기 실적으로 중간 점검 · 상세: 2027 수주 80억 액션플랜'],11,GRAY)

# 14 2027 목표
s=p.slides.add_slide(BL); header(s,'2027 수주 목표 — 80억 원','단위: 억 원 · 2026 실적은 12/30 기준 · 월 목표 6.67억',14)
rows=[['구분','2025 실적','2026 실적','2027 목표','증감','방향'],
 ['챔버','18.7','20.6','30.0','+9.4','디스플레이 수요 증가(지텍 진행 7.6억) · 반도체·방산'],
 ['기타 + 내화물','14.3','15.3','23.0','+7.7','시험기관(KCL·KTR) 입찰, 특수장비'],
 ['UTM','4.9','4.2','7.0','+2.8','프로그램 갱신(2차 개선) · 정밀 제어형 UTM 신규 개발'],
 ['배터리','3.4','3.5','4.0','+0.5','수요 불확실 — 보수적 목표, 해외 공장 대응'],
 ['자동차','14.1','3.3','16.0','+12.7','진행 견적 12.6억(넥스모 NNI·네오오토·DMT 등) + 신규 발굴'],
 ['합계','55.3','46.9','80.0','+33.1','2026 대비 +71% · 2026 목표와 같은 수준']]
table(s,0.6,1.8,12.2,3.9,rows,[1.8,1.2,1.2,1.3,1.1,5.6],hl_rows=(6,),font=13)
box(s,0.6,5.85,12.2,0.95,TINT); box(s,0.6,5.85,0.08,0.95,GREEN)
text(s,0.85,5.92,11.8,0.85,['부문별 배분은 초안 — 근거: 2026 실적 + 이월 파이프라인 + 부문별 성장 여력',
 '자동차 진행 견적 12.6억 — 기대 수주 약 9.2억, 신규 견적에서 약 6.8억 추가 필요 (견적발행대장 12/18 기준)'],12,TXT)

# 15 2027 경영 환경
s=p.slides.add_slide(BL); header(s,'2027 경영 환경 — 이익 확대보다 손실 방지·비용 절감','고객사 AX(AI 전환) 안정화 단계 진입',15)
flow=[('1','요구사양 검토','고객이 AI로 요구사양을 검토'),('2','견적·사양서 작성','AI 사양검토 결과로 견적·사양서 작성'),('3','공급업체 평가','AI가 각 사 견적·사양서를 비교·평가')]
for i,(n,t1,t2) in enumerate(flow):
    x=0.6+i*4.25
    box(s,x,1.75,3.7,1.3,TINT); box(s,x,1.75,0.08,1.3,NAVY)
    b=box(s,x+0.25,1.9,0.5,0.5,NAVY,shape=MSO_SHAPE.OVAL); text(s,x+0.25,1.95,0.5,0.4,n,14,WHITE,True,align=PP_ALIGN.CENTER)
    text(s,x+0.9,1.88,2.7,0.5,t1,16,NAVY,True,'Cambria')
    text(s,x+0.25,2.48,3.35,0.5,t2,12.5,TXT)
    if i<2: box(s,x+3.8,2.22,0.35,0.36,GREEN,shape=MSO_SHAPE.CHEVRON)
text(s,0.6,3.12,12.2,0.35,'고객의 구매 전 과정에 AI가 작용 → 업체 간 비교가 빠르고 객관적으로 바뀜',12,GRAY)
for i,(t1,t2) in enumerate([('수주 경쟁 심화','업체 견적 즉시 비교 — 가격·납기 경쟁 치열'),('단가 투명화','부품·소재 단가 공개 — 견적 마진 여유 감소')]):
    x=0.6+i*6.2
    box(s,x,3.5,6.0,0.6,WHITE,LINE)
    text(s,x+0.2,3.5,1.9,0.6,t1,14,NAVY,True,anchor=MSO_ANCHOR.MIDDLE)
    text(s,x+2.1,3.5,3.8,0.6,t2,12,TXT,anchor=MSO_ANCHOR.MIDDLE)
box(s,0.6,4.25,12.2,0.8,NAVY); box(s,0.6,4.25,0.1,0.8,GREEN)
text(s,0.9,4.25,11.8,0.8,'2027은 영업이익 확대보다 손실 방지와 비용 절감에 힘써야 하는 해',19,WHITE,True,'Cambria',anchor=MSO_ANCHOR.MIDDLE)
acts=[('수주 전 손익 점검','저가 수주로 인한 손실 방지'),('견적 원가 검증','사입 부품 단가 DB로 원가 확인'),
 ('비용 누수 관리','무상 A/S·재작업·출장비 점검'),('AI 평가 대응','근거가 분명한 견적·사양서 표준화, 우리도 AI로 사전 검토')]
for i,(a,b) in enumerate(acts):
    x=0.6+i*3.1
    box(s,x,5.25,2.95,1.3,WHITE,LINE)
    text(s,x+0.2,5.35,2.6,0.45,a,15,NAVY,True)
    text(s,x+0.2,5.82,2.6,0.65,b,12,GRAY)
text(s,0.6,6.65,12.2,0.35,'※ 실행 항목은 초안 — 부서장 검토 후 확정',11,GRAY)

# 16 2027 전략
s=p.slides.add_slide(BL); header(s,'2027 중점 추진 전략 (안)',None,16)
items=[('01','이월 대형 건 조기 수주','큐랩 베어링·넥스모 NNI·네오오토·DMT 감속기 시험기 — 상반기 계약 목표'),
 ('02','챔버 — 디스플레이 수요 선점','디스플레이·반도체·방산·시험기관 — 2026 신규 고객 재구매 유도'),
 ('03','해외 대리점망 구축','신규 대리점 5곳 (중국·일본·동남아·인도) — 해외법인 건은 국내 파이프라인으로 관리'),
 ('04','영업 업무 표준화','영업부 업무 절차서(P01~P07) 시행 — 견적·수주·집금 누락 방지')]
for i,(n,t1,t2) in enumerate(items):
    y=1.8+i*1.2
    box(s,0.6,y,12.2,1.0,TINT)
    b=box(s,0.8,y+0.18,0.65,0.65,GREEN,shape=MSO_SHAPE.OVAL)
    text(s,0.8,y+0.25,0.65,0.5,n,16,WHITE,True,align=PP_ALIGN.CENTER)
    text(s,1.7,y+0.12,4.0,0.8,t1,17,NAVY,True,'Cambria',anchor=MSO_ANCHOR.MIDDLE)
    text(s,5.6,y+0.12,7.0,0.8,t2,14,TXT,anchor=MSO_ANCHOR.MIDDLE)
text(s,0.6,6.65,12.2,0.35,'※ 전략 항목은 초안 — 부서장 검토 후 확정',11,GRAY)

# 17 2027 KPI
s=p.slides.add_slide(BL); header(s,'2027 KPI (안) — 결과 지표에 과정 지표 추가','기존 매출·신규고객 + 80억으로 가는 선행 지표 · 가중치는 초안',17)
rows=[['KPI','구분','가중치','2026 실적','2027 목표','측정'],
 ['매출액 (수주)','기존','50','46.9억','80억','수주 실적'],
 ['신규고객 확보','기존','15','20개사','30개사','수주 실적'],
 ['견적 발행액','추가','10','110.6억','190억 (월 16억)','견적발행대장'],
 ['검수서 완성율','기존','15','61% (11월까지)','100%','검수서'],
 ['매뉴얼 완성율','기존','10','100%','100%','매뉴얼'],
 ['1억 이상 수주 건수','관리','-','10건','16건','수주 실적'],
 ['90일 넘은 미결 견적','관리','-','13건 (14.4억)','0건','견적발행대장'],
 ['미수주 사유 기록률','관리','-','100% (12월 정리)','100% 유지','견적발행대장'],
 ['대형 건 손익 사전 점검률','관리','-','-','100%','1억↑ · 인건비 제외 50%'],
 ['신규 해외 대리점','관리','-','1곳 (LUMAKS)','5곳','대리점 계약']]
tb=table(s,0.6,1.75,12.2,4.4,rows,[3.0,1.0,1.0,2.2,2.4,2.6],hl_rows=(3,),font=11.5)
for r in range(1,len(rows)):
    run=tb.cell(r,1).text_frame.paragraphs[0].runs[0]
    if rows[r][1]=='추가': run.font.color.rgb=GREEN; run.font.bold=True
    elif rows[r][1]=='관리': run.font.color.rgb=GRAY
text(s,0.6,6.25,12.2,0.7,['※ 2026 수주 46.9억 ÷ 견적 110.6억 = 약 42% → 80억 수주에는 견적 약 190억 필요 (견적발행대장 12/28 기준)',
 '※ 손익 점검 기준: 인건비 제외 이익률 50% 이상 (견적가 ≥ 직접비 × 2) — 미달 시 부서장 승인 · 관리 지표는 월간 점검'],11,GRAY)

# 18 마무리
cover('감사합니다','2026 영업부 실적 보고 및 2027 사업 계획','기술영업부')

out=sys.argv[1]; p.save(out); print('saved',out)
