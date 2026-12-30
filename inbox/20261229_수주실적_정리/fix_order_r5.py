"""26_수주실적 정리 (R4 -> R5/R6). 피벗·차트·슬라이서를 지키려고 엑셀 XML을 직접 고친다.
사용: python3 fix_order_r5.py 원본.xlsx 저장.xlsx   (원본은 고치지 않음)
1) 값 정리: 대분류 '신규'->'계약', 국내외 '국내'·'국내 '·'국'->'내수', '해외'->'수출'
2) 선택 목록(잘못된 값은 입력 막음): 대분류 K, 소분류 L, 국내외 M
3) '신규' 칸(N)을 자동 판정: 새 탭 '신규거래처' 명단에 있는 발주처면 '신규', 아니면 '기존'
"""
import sys, re, zipfile, html
src, out = sys.argv[1], sys.argv[2]
NEW = [('경일대학교 산학협력단',1),('삼위정밀',1),('충북테크노파크',3),('㈜율촌',3),('㈜씨넷',3),
       ('㈜씨엠씨엘',4),('벤플러스',4),('아주엔지니어링',4),('㈜아이원에너지',6),('주식회사 에스비패널',6),
       ('에프앤디컴퍼니',7),('청명첨단소재（주）',7),('한국소방산업기술원',8),('부경대학교 산학협력단',8),
       ('케이씨텍',9),('(주)삼원이앤비',11),('제이엠',11),('청호나이스',11),('냉열 주식회사',12),('포항세라믹(주)',12)]
NEWSET = {n for n, _ in NEW}
FIX = {'K': {'신규': '계약', '기존': '계약'}, 'M': {'국내': '내수', '국내 ': '내수', '국': '내수', '해외': '수출'}}
DV = {'K': '계약,개조수리', 'L': 'UTM,챔버,자동차,배터리,내화물,기타', 'M': '내수,수출'}
LIST_REF = '신규거래처!$A$2:$A$300'

zin = zipfile.ZipFile(src)
files = {i.filename: zin.read(i.filename) for i in zin.infolist()}
order = [i.filename for i in zin.infolist()]

# shared strings
sst = files['xl/sharedStrings.xml'].decode('utf-8')
sis = re.findall(r'<si>(.*?)</si>', sst, re.S)
strs = [html.unescape(''.join(re.findall(r'<t[^>]*>(.*?)</t>', x, re.S))) for x in sis]
idx = {}
for i, s in enumerate(strs): idx.setdefault(s, i)
for need in ('계약', '내수', '수출'):
    assert need in idx, need

log = []
cell_re = re.compile(r'<c r="([A-Z]+)(\d+)"([^>]*?)(?:/>|>(.*?)</c>)', re.S)
def col_n(c):
    n = 0
    for ch in c: n = n * 26 + ord(ch) - 64
    return n

for m in range(1, 13):
    p = f'xl/worksheets/sheet{m+4}.xml'
    s = files[p].decode('utf-8')
    rows = dict((int(r), (mt.start(), mt.end())) for mt in re.finditer(r'<row r="(\d+)"[^>]*?(?:/>|>.*?</row>)', s, re.S) for r in [mt.group(1)])
    def cells(rowxml):
        return {mm.group(1): mm for mm in cell_re.finditer(rowxml)}
    def sval(mm):
        if mm is None or 't="s"' not in mm.group(3): return None
        v = re.search(r'<v>(\d+)</v>', mm.group(4) or '')
        return strs[int(v.group(1))] if v else None
    tot = None
    for r in sorted(rows):
        if r < 5: continue
        a, b = rows[r]; c = cells(s[a:b])
        if re.sub(r'\s', '', sval(c.get('B')) or '').startswith('합계'): tot = r; break
    assert tot, p
    pieces = []; last = 0
    for r in range(5, tot):
        if r not in rows: continue
        a, b = rows[r]; rowxml = s[a:b]; c = cells(rowxml)
        bname = sval(c.get('B'))
        new_row = rowxml
        for col, mp in FIX.items():
            v = sval(c.get(col))
            if v in mp:
                mm = c[col]
                rep = mm.group(0).replace(f'<v>{idx[v]}</v>', f'<v>{idx[mp[v]]}</v>')
                new_row = new_row.replace(mm.group(0), rep, 1)
                log.append(f'{m:02d}월 {col}{r} {bname}: {v!r} -> {mp[v]}')
        old = sval(c.get('N'))
        val = '' if not bname else ('신규' if bname in NEWSET else '기존')
        if bname and old != val: log.append(f'{m:02d}월 N{r} {bname}: {old} -> {val}')
        style = re.search(r's="(\d+)"', c['N'].group(3)).group(1) if 'N' in c and 's="' in c['N'].group(3) else (re.search(r's="(\d+)"', c['M'].group(3)).group(1) if 'M' in c and 's="' in c['M'].group(3) else '0')
        f = f'IF($B{r}="","",IF(COUNTIF({LIST_REF},$B{r})&gt;0,"신규","기존"))'
        ncell = f'<c r="N{r}" s="{style}" t="str"><f>{f}</f><v>{val}</v></c>'
        if 'N' in c:
            new_row = new_row.replace(c['N'].group(0), ncell, 1)
        else:
            after = [mm for k, mm in cells(new_row).items() if col_n(k) > col_n('N')]
            if after:
                first = min(after, key=lambda mm: mm.start())
                new_row = new_row[:first.start()] + ncell + new_row[first.start():]
            elif new_row.endswith('</row>'):
                new_row = new_row[:-6] + ncell + '</row>'
            else:
                new_row = new_row[:-2] + '>' + ncell + '</row>'
        pieces.append(s[last:a]); pieces.append(new_row); last = b
    pieces.append(s[last:]); s = ''.join(pieces)
    dvx = ''.join(f'<dataValidation type="list" allowBlank="1" showInputMessage="1" showErrorMessage="1" errorTitle="입력 확인" error="목록에 있는 값만 넣을 수 있습니다: {v}" sqref="{k}5:{k}{tot-1}"><formula1>"{v}"</formula1></dataValidation>' for k, v in DV.items())
    s = s.replace('<pageMargins', f'<dataValidations count="{len(DV)}">{dvx}</dataValidations><pageMargins', 1)
    files[p] = s.encode('utf-8')

# 새 탭: 신규거래처
def ic(ref, t, st=''):
    return f'<c r="{ref}" t="inlineStr"{st}><is><t xml:space="preserve">{html.escape(t)}</t></is></c>'
rws = [f'<row r="1">{ic("A1","발주처 (월 탭 B칸 이름과 똑같이)")}{ic("B1","첫 계약월")}{ic("C1","비고")}</row>']
for i, (n, mo) in enumerate(NEW, 2):
    rws.append(f'<row r="{i}">{ic(f"A{i}", n)}<c r="B{i}"><v>{mo}</v></c></row>')
k = len(NEW) + 3
notes = ['이 명단이 2026 신규 거래처의 기준입니다. 월 탭 N칸(신규/기존)은 여기를 보고 자동으로 정해집니다.',
         '새 신규 거래처가 생기면 맨 아래에 발주처 이름을 월 탭과 똑같이 적으세요. (주)·㈜ 표기가 다르면 기존으로 나옵니다.',
         '제외 기준(12/28·12/30 결정): 기존 고객의 다른 사업장(KCL 횡성), 개조수리만 한 곳(한국후꼬꾸, 바이트론이앤에스), 조웰·경신·스페이스프로(기존 고객).']
for j, t in enumerate(notes):
    rws.append(f'<row r="{k+j}">{ic(f"A{k+j}", t)}</row>')
sheet = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
         '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
         'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
         '<sheetViews><sheetView workbookViewId="0"/></sheetViews><sheetFormatPr defaultRowHeight="13.5"/>'
         '<cols><col min="1" max="1" width="34" customWidth="1"/><col min="2" max="2" width="11" customWidth="1"/><col min="3" max="3" width="30" customWidth="1"/></cols>'
         '<sheetData>' + ''.join(rws) + '</sheetData>'
         '<pageMargins left="0.7" right="0.7" top="0.75" bottom="0.75" header="0.3" footer="0.3"/></worksheet>')
nsheet = 'xl/worksheets/sheet21.xml'
assert nsheet not in files
files[nsheet] = sheet.encode('utf-8'); order.append(nsheet)
wbx = files['xl/workbook.xml'].decode('utf-8')
rels = files['xl/_rels/workbook.xml.rels'].decode('utf-8')
rid = 'rId%d' % (max(int(x) for x in re.findall(r'Id="rId(\d+)"', rels)) + 1)
sid = max(int(x) for x in re.findall(r'sheetId="(\d+)"', wbx)) + 1
wbx = wbx.replace('</sheets>', f'<sheet name="신규거래처" sheetId="{sid}" r:id="{rid}"/></sheets>', 1)
wbx = re.sub(r'<calcPr([^>]*?)(/?)>', lambda mm: f'<calcPr{mm.group(1)} fullCalcOnLoad="1"{mm.group(2)}>' if 'fullCalcOnLoad' not in mm.group(1) else mm.group(0), wbx, 1)
files['xl/workbook.xml'] = wbx.encode('utf-8')
rels = rels.replace('</Relationships>', f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet21.xml"/></Relationships>')
files['xl/_rels/workbook.xml.rels'] = rels.encode('utf-8')
ct = files['[Content_Types].xml'].decode('utf-8')
ct = ct.replace('</Types>', '<Override PartName="/xl/worksheets/sheet21.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/></Types>')
files['[Content_Types].xml'] = ct.encode('utf-8')

with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for n in order: z.writestr(n, files[n])
print('저장', out); print('\n'.join(log)); print('변경', len(log), '건')
