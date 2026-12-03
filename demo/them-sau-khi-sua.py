"""Chạy thử lệnh sửa trên SQLite trong bộ nhớ (không sửa du-lieu/) và ghi kết quả vào demo.html."""
import re, sys, html
from pathlib import Path
R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R))
from labkit import dulieu

SQL = {p.name[:2]: p.read_text(encoding="utf-8") for p in (R / dulieu.PIPELINE_DIR).glob("0*.sql")}
def swap(s, a, b):
    assert a in s, a
    return s.replace(a, b)

UNIT = "SUM(CASE WHEN t.don_vi = 'nghin_VND' THEN t.so_tien * 1000 ELSE t.so_tien END)"
KENH = "CASE LOWER(REPLACE(kenh, ' ', '_')) WHEN 'app' THEN 'ung_dung' ELSE LOWER(REPLACE(kenh, ' ', '_')) END"
s3 = swap(SQL["03"], "SUM(t.so_tien)", UNIT)
s1 = swap(swap(SQL["01"], "       kenh,", f"       {KENH} AS kenh,"),
          "WHERE trang_thai = 'hoan_thanh';", "WHERE REPLACE(trang_thai, ' ', '_') = 'hoan_thanh';")
s1d = swap(s1, "SELECT chuyen_id,", "SELECT DISTINCT chuyen_id,")
STEPS = [("Trước khi sửa", SQL["01"], SQL["03"]), ("1 · đơn vị", SQL["01"], s3),
         ("2 · + kênh, trạng thái", s1, s3), ("3 · + bỏ dòng trùng", s1d, s3)]
CH = ["doanh_nghiep", "doi_tac", "ung_dung"]
res = []
RECS = []
for name, a, c in STEPS:
    con = dulieu.load_db(R / dulieu.CHUYEN_DI, R / dulieu.THANH_TOAN)
    for q in (a, SQL["02"], c):
        con.executescript(q)
    tot = {k: v for k, v in con.execute("SELECT kenh, SUM(doanh_thu_vnd) FROM doanh_thu_theo_kenh GROUP BY kenh")}
    day = dict(con.execute("SELECT ngay, doanh_thu_vnd FROM doanh_thu_theo_kenh WHERE kenh='doi_tac'"))
    n = con.execute("SELECT COUNT(DISTINCT kenh) FROM doanh_thu_theo_kenh").fetchone()[0]
    amount = "t.so_tien" if name.startswith("Trước") else "CASE WHEN t.don_vi = 'nghin_VND' THEN t.so_tien * 1000 ELSE t.so_tien END"
    RECS.append([((k, d), cx, tt, v) for d, k, cx, tt, v in con.execute(
        f"SELECT date(c.ket_thuc_luc), c.kenh, c.chuyen_id, t.thanh_toan_id, COALESCE({amount}, 0) "
        "FROM stg_chuyen_di c LEFT JOIN stg_thanh_toan t ON t.chuyen_id = c.chuyen_id")])
    daily = {(k, d): (n_, v) for d, k, n_, v in con.execute("SELECT ngay, kenh, so_chuyen, doanh_thu_vnd FROM doanh_thu_theo_kenh")}
    if name.startswith("Trước"):
        before = daily
    after = daily
    res.append((name, tot, day["2026-11-23"], day["2026-11-24"], n))
    print(name, tot, day["2026-11-23"], day["2026-11-24"], n)
assert res[-1][1] == {"doanh_nghiep": 4620000, "doi_tac": 8003000, "ung_dung": 17842000}

f = lambda v: f"{v:,}".replace(",", ".")
pct = lambda a, b: f"{(b - a) / a * 100:+.1f}%".replace(".", ",").replace("-", "−")
head = ["Bước", "Số nhãn kênh"] + CH + ["doi_tac 23/11", "doi_tac 24/11", "So ngày trước"]
table = "<table><tr>" + "".join(f"<th>{h}</th>" for h in head) + "</tr>"
for i, (name, tot, a, b, n) in enumerate(res):
    cells = [name, n] + [f(tot[k]) for k in CH] + [f(a), f(b), pct(a, b)]
    cls = "bad" if i == 0 else "good" if i == len(res) - 1 else ""
    table += f'<tr class="{cls}">' + "".join(f"<td>{x}</td>" for x in cells) + "</tr>"
table += "</table>"

def box(x, y, w, t, c="#444c56", fill="#161b22"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="7" fill="{fill}" stroke="{c}"/>'
            f'<text x="{x + w / 2}" y="{y + 22}" font-size="12" text-anchor="middle" fill="#e6edf3" font-family="Consolas,monospace">{t}</text>')
def line(d, c="#8b949e", dash=False):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="1.8"' + (' stroke-dasharray="5 4"' if dash else "") + "/>"
def svg(after):
    ok, bad = "#2ea043", "#da3633"
    c = ok if after else bad
    s = '<svg viewBox="0 0 960 232" style="width:100%;height:auto;display:block">'
    cols = [("so_tien", 8), ("don_vi", 56), ("kenh", 104), ("trang_thai", 152), ("chuyen_id", 198)]
    for t, y in cols:
        s += box(4, y, 150, t, c if t != "so_tien" else "#444c56")
    mid = ([("CASE đơn vị", 32, 56), ("chuẩn hoá kênh", 104, 104), ("chuẩn hoá trạng thái", 152, 152), ("DISTINCT", 198, 198)] if after else [])
    if after:
        s += line("M154 25H250C290 25 290 49 330 49", ok) + line("M154 73H250C290 73 290 49 330 49", ok)
        for t, y, src in mid:
            s += box(330, y, 190, t, ok, "#0f2a1c")
            if y != 32:
                s += line(f"M154 {src + 17}H330", ok)
        for y in (49, 121, 169, 215):
            s += line(f"M520 {y}C590 {y} 590 121 660 121", ok)
    else:
        s += line("M154 25C420 25 420 121 660 121") + line("M154 73H330", bad, True)
        s += f'<text x="345" y="78" font-size="16" fill="{bad}">✕</text>'
        for y in (121, 169, 215):
            s += line(f"M154 {y}C420 {y} 420 121 660 121", bad)
    s += box(660, 104, 296, "doanh_thu_theo_kenh.doanh_thu_vnd", c, "#0f2a1c" if after else "#241215")
    return s + "</svg>"

def part(after):
    """Phần SQL tạo ra sơ đồ: các dòng liên quan, cũ hoặc mới."""
    sua = "add" if after else "del"
    blocks = [
        ("01_stg_chuyen_di.sql", [
            (sua, "SELECT DISTINCT chuyen_id," if after else "SELECT chuyen_id,"),
            ("", "       tai_xe_id,"),
            (sua, "       " + (f"{KENH} AS kenh," if after else "kenh,")),
            ("", "       ..."),
            ("", "FROM chuyen_di"),
            (sua, "WHERE REPLACE(trang_thai, ' ', '_') = 'hoan_thanh';" if after else "WHERE trang_thai = 'hoan_thanh';")]),
        ("03_doanh_thu_theo_kenh.sql", [
            (sua, f"COALESCE({UNIT}, 0) AS doanh_thu_vnd" if after else "COALESCE(SUM(t.so_tien), 0) AS doanh_thu_vnd"),
            ("", "FROM stg_chuyen_di AS c"),
            ("", "LEFT JOIN stg_thanh_toan AS t ON t.chuyen_id = c.chuyen_id")]),
    ]
    out = f'<p class="{"s2" if after else "s1"}">SQL {"mới" if after else "cũ"}</p>'
    for name, lines_ in blocks:
        out += f'<p><code>{name}</code></p><div class="diff">' + "".join(f'<span class="{c}">{html.escape(x)}</span>' for c, x in lines_) + "</div>"
    return out

def outputs():
    """Chỗ hiện đầu ra: trang mở qua localhost sẽ gọi server.py để chạy script thật."""
    js = ("const box=document.getElementById('dauRa'),btn=document.getElementById('chayLai');"
          "const el=(t,x,c)=>{const e=document.createElement(t);e.textContent=x;if(c)e.className=c;return e};"
          "async function tai(){btn.disabled=true;box.replaceChildren(el('p','Đang chạy script...'));"
          "try{const d=await (await fetch('/dau-ra')).json();box.replaceChildren();"
          "d.forEach(r=>{box.append(el('p',r.title+(r.ok?'':' — LỖI'),r.ok?'s2':'s1'),el('code',r.cmd),el('pre',r.text,'out'))})}"
          "catch(e){box.replaceChildren(el('p','Không gọi được máy chủ. Chạy demo\\chay-localhost.bat rồi mở http://localhost:8795','s1'))}"
          "btn.disabled=false}"
          "btn.onclick=tai;tai()")
    return ('<h2>Đầu ra khi chạy script</h2><div><button id="chayLai">Chạy lại</button><div id="dauRa"></div></div>'
            f'<script>{js}</script>')

diff = "\n".join([
    "-- 03_doanh_thu_theo_kenh.sql",
    "- COALESCE(SUM(t.so_tien), 0)", f"+ COALESCE({UNIT}, 0)", "",
    "-- 01_stg_chuyen_di.sql",
    "- SELECT chuyen_id,", "+ SELECT DISTINCT chuyen_id,",
    "-        kenh,", f"+        {KENH} AS kenh,",
    "- WHERE trang_thai = 'hoan_thanh';", "+ WHERE REPLACE(trang_thai, ' ', '_') = 'hoan_thanh';"])
rows = "".join(f'<span class="{"del" if l.startswith("- ") else "add" if l.startswith("+ ") else ""}">{html.escape(l) or "&nbsp;"}</span>' for l in diff.split("\n"))
block = ('<!--SUA--><style>.diff{background:#161b22;border-radius:8px;padding:12px 14px;font:12.5px/1.7 Consolas,monospace;overflow-x:auto}'
         '.diff span{display:block;white-space:pre}.diff .del{background:#3a1418;color:#ff7b72}.diff .add{background:#0f2a1c;color:#56d364}</style>'
         f'<h2>Lineage cột — trước khi sửa</h2><div><div class="w">{svg(False)}</div>{part(False)}</div>'
         f'<h2>Lineage cột — sau khi sửa</h2><div><div class="w">{svg(True)}</div>{part(True)}</div>'
         f'<h2>Kết quả sau từng bước</h2><div class="w">{table}</div><!--/SUA-->')
DAYS = [f"2026-11-{i}" for i in range(23, 30)]
# (công thức cũ, sai ở đâu, công thức sửa, file · dòng)
LOI = {
    "unit": ("COALESCE(SUM(t.so_tien), 0)", "Cộng thẳng so_tien, không đọc cột don_vi",
             f"COALESCE({UNIT}, 0)", "03_doanh_thu_theo_kenh.sql · dòng 7"),
    "kenh": ("kenh,", "Chép nguyên tên kênh, tên viết sai thành kênh riêng",
             f"{KENH} AS kenh,", "01_stg_chuyen_di.sql · dòng 6"),
    "status": ("WHERE trang_thai = 'hoan_thanh'", "Chuyến ghi 'hoan thanh' bị lọc mất",
               "WHERE REPLACE(trang_thai, ' ', '_') = 'hoan_thanh'", "01_stg_chuyen_di.sql · dòng 12"),
    "dup": ("SELECT chuyen_id,", "Chuyến bị ghi hai lần nên cộng đôi",
            "SELECT DISTINCT chuyen_id,", "01_stg_chuyen_di.sql · dòng 4"),
}

def detail(key, old, new, prev_old, prev_new):
    from collections import Counter
    db = dulieu.load_db(R / dulieu.CHUYEN_DI, R / dulieu.THANH_TOAN)
    groups = {}
    for i, step in enumerate(("unit", "norm", "dup")):
        a = Counter(r for r in RECS[i] if r[0] == key)
        b = Counter(r for r in RECS[i + 1] if r[0] == key)
        gone, came = list((a - b).elements()), list((b - a).elements())
        for cx, tt in sorted({(r[1], r[2]) for r in gone + came}, key=str):
            g = sum(r[3] for r in gone if (r[1], r[2]) == (cx, tt))
            c = sum(r[3] for r in came if (r[1], r[2]) == (cx, tt))
            kenh, status = db.execute("SELECT kenh, trang_thai FROM chuyen_di WHERE chuyen_id=?", (cx,)).fetchone()
            pay = db.execute("SELECT so_tien, don_vi FROM thanh_toan WHERE thanh_toan_id=?", (tt,)).fetchone()
            code = step if step != "norm" else ("status" if status != "hoan_thanh" else "kenh")
            if code == "unit":
                note = f"{cx} · {tt}: {pay[0]} {pay[1]} bị cộng thành {f(g)}đ, đúng là {f(c)}đ"
            elif code == "status":
                note = f"{cx}: trang_thai = '{status}', mất {f(c)}đ"
            elif code == "kenh":
                note = f"{cx}: kenh = '{kenh}', {f(c)}đ không được tính vào {key[0]}"
            else:
                note = f"{cx}: thừa một dòng {f(g)}đ"
            groups.setdefault(code, []).append((note, c - g))
    out, parts = "", []
    for code, items in groups.items():
        before, why, after, where = LOI[code]
        parts.append(sum(x[1] for x in items))
        out += (f'<div class="why"><p class="s1">① Công thức cũ — sai ở đâu <code>{where}</code></p>'
                f'<div class="diff"><span class="del">{html.escape(before)}</span></div><p>{why}</p>'
                + "".join(f"<p>• {html.escape(n)}</p>" for n, _ in items)
                + f'<p class="s2">② Sửa như nào</p><div class="diff"><span class="add">{html.escape(after)}</span></div></div>')
    assert old[1] + sum(parts) == new[1], (key, old, new, parts)
    result = ""
    if parts:
        calc = f(old[1]) + "".join(f" {'+' if d >= 0 else '−'} {f(abs(d))}" for d in parts)
        result = f"<p>Doanh thu: {calc} = <b>{f(new[1])}đ</b></p>"
    else:
        result = f"<p>Doanh thu ngày này không đổi: <b>{f(new[1])}đ</b></p>"
    if old[0] != new[0]:
        result += f"<p>Số chuyến: {old[0]} → <b>{new[0]}</b></p>"
    if prev_old is not None:
        line = lambda v, p: f"({f(v)} − {f(p)}) / {f(p)} = {pct(p, v)}"
        result += f"<p>So ngày trước, cũ: {line(old[1], prev_old)}</p><p>So ngày trước, mới: <b>{line(new[1], prev_new)}</b></p>"
        if not parts:
            result += "<p>Phần trăm đổi vì số của ngày trước đã được sửa.</p>"
    return out + f'<div class="why"><p class="s2">③ Kết quả mới</p>{result}</div>'

def daily_table(data, old=None):
    out = "<table><tr>" + "".join(f"<th>{h}</th>" for h in ["Ngày", "Kênh", "Số chuyến", "Doanh thu (VND)", "So ngày trước"]) + "</tr>"
    for k in CH:
        prev = was = None
        for d in DAYS:
            n_, v = data[k, d]
            now = [str(n_), f(v), pct(prev, v) if prev else ""]
            cls, attr, extra = "bad" if not old and (k, d) == ("doi_tac", DAYS[1]) else "", "", ""
            if old:
                on, ov = old[k, d]
                if [str(on), f(ov), pct(was, ov) if was else ""] != now:
                    cls, attr = "good", ' tabindex="0" data-ct'
                    extra = f'<tr class="ct" hidden><td colspan="5">{detail((k, d), old[k, d], data[k, d], was, prev)}</td></tr>'
                was = ov
            mark = '<i class="mui">▸</i> ' if attr else ""
            out += f'<tr class="{cls}"{attr}><td>{mark}{d}</td><td>{k}</td><td>{now[0]}</td><td>{now[1]}</td><td>{now[2]}</td></tr>{extra}'
            prev = v
    return out + "</table>"

def budget(data, old=None):
    d = DAYS[1]
    s = sum(data[k, d][1] for k in CH)
    out = "<table><tr><th>Ngày</th><th>Kênh</th><th>Doanh thu (VND)</th><th>Tỷ lệ ngân sách</th></tr>"
    for k in CH:
        v = data[k, d][1]
        share = f"{v / s * 100:.1f}".replace(".", ",")
        cv = f(v)
        if old:
            os_ = sum(old[x, d][1] for x in CH)
            was = f"{old[k, d][1] / os_ * 100:.1f}".replace(".", ",")
            if old[k, d][1] != v:
                cv = f"<s>{f(old[k, d][1])}</s> {cv}"
            share = f"<s>{was}</s> {share}"
        out += f'<tr class="{"good" if old and k == "doi_tac" else ""}"><td>{d}</td><td>{k}</td><td>{cv}</td><td>{share}</td></tr>'
    return out + "</table>"

def view(i, data, old=None):
    return (f'<div id="v{i}"{" hidden" if i else ""}><h2>Doanh thu theo ngày — {"sau khi sửa · bấm dòng xanh để xem chi tiết" if i else "trước khi sửa"}</h2><div class="w">{daily_table(data, old)}</div>'
            f'<h2>Phân bổ ngân sách — {"sau" if i else "trước"} khi sửa</h2><div class="w">{budget(data, old)}</div></div>')

block = block.replace("<!--/SUA-->", outputs() + "<!--/SUA-->")
block = block.replace("<!--/SUA-->",
    '<style>.chg{border:1px solid #2ea043;border-radius:10px;padding:12px 14px;margin:10px 0}.chg .diff{margin:8px 0}.chg b{margin-right:8px}'
    'tr[data-ct]{cursor:pointer}.mui{font-style:normal}tr.ct>td{background:#0d1117;border:1px solid #2ea043;padding:6px 16px 14px}'
    '.why p{margin:6px 0}.why .diff{margin:6px 0}.why .diff span{white-space:pre-wrap}.s1{color:#ff7b72;font-weight:700}.s2{color:#56d364;font-weight:700}.why code{margin-left:8px;font-weight:400}'
    '.diff span{white-space:pre-wrap!important}.s1{color:#ff7b72;font-weight:700}.s2{color:#56d364;font-weight:700}'
    '.out{background:#161b22;border:1px solid #30363d;border-radius:8px;padding:12px 14px;max-height:340px;overflow:auto;font:12.5px/1.6 Consolas,monospace}'
    '.sw{display:flex;gap:10px;margin-top:30px;flex-wrap:wrap}.sw button{font-size:14px;padding:12px 20px}'
    '.sw button[aria-pressed=true]{background:#0f2a1c;border-color:#2ea043;color:#56d364}s{color:#8b949e;margin-right:4px}</style>'
    '<div class="sw"><button data-v="0" aria-pressed="true">Trước khi sửa</button><button data-v="1" aria-pressed="false">▶ Sau khi sửa</button></div>'
    + view(0, before) + view(1, after, before) +
    "<script>document.querySelectorAll('.sw button').forEach(b=>b.onclick=()=>{[0,1].forEach(i=>document.getElementById('v'+i).hidden=String(i)!==b.dataset.v);"
    "document.querySelectorAll('.sw button').forEach(x=>x.setAttribute('aria-pressed',x===b))});document.querySelectorAll('tr[data-ct]').forEach(r=>{const g=()=>{const n=r.nextElementSibling;n.hidden=!n.hidden;r.querySelector('.mui').textContent=n.hidden?'▸':'▾'};r.onclick=g;r.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();g()}}});"
    "</script><!--/SUA-->")

p = R / "demo" / "demo.html"
t = p.read_text(encoding="utf-8")
t = re.sub(r"<!--SUA-->.*?<!--/SUA-->", "", t, flags=re.S)
t = re.sub(r'<div class="fix">.*?</div>', "", t, flags=re.S)
t = t.replace("</main>", block + "</main>")
p.write_text(t, encoding="utf-8", newline="\n")
