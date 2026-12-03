"""Dựng lại phần trước/sau khi sửa, rồi thêm biểu đồ và minh chứng vào demo.html. Mọi số đọc từ repo."""
import csv, html, re, runpy
from pathlib import Path

D = Path(__file__).resolve().parent
R = D.parent
g = runpy.run_path(str(D / "them-sau-khi-sua.py"))  # ghi khối <!--SUA-->, trả về số trước/sau
dulieu, before, after = g["dulieu"], g["before"], g["after"]
E = html.escape


def doc(p):
    return (R / p).read_text(encoding="utf-8")


def vnd(v):
    return f"{v:,.0f}".replace(",", ".")


def md(s):
    s = E(s.strip())
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"`(.+?)`", r"<code>\1</code>", s)


def bang_md(text, tieu_de):
    """Các dòng dữ liệu của bảng markdown đầu tiên nằm sau mục `tieu_de`."""
    rows = []
    for line in text[text.index(tieu_de):].splitlines()[1:]:
        if line.startswith("|"):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
        elif rows:
            break
    return rows[2:]


def table(head, rows):
    return ('<div class="w"><table><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr>"
            + "".join(f'<tr{(" class=" + c) if c else ""}>' + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for c, r in rows)
            + "</table></div>")


# 1 · biểu đồ doanh thu theo kênh
def duong(kenh, cao=250):
    ngay = sorted({d for k, d in after if k == kenh and d <= "2026-11-29"})  # chỉ tuần 48
    a = [before.get((kenh, d), (0, 0))[1] for d in ngay]
    b = [after[(kenh, d)][1] for d in ngay]
    top = max(a + b) * 1.15
    x = lambda i: 50 + i * 900 / (len(ngay) - 1)
    y = lambda v: cao - 30 - v / top * (cao - 55)
    s = f'<svg viewBox="0 0 1000 {cao}" class="ch" role="img" aria-label="Doanh thu {kenh}">'
    for i, d in enumerate(ngay):
        s += f'<text x="{x(i)}" y="{cao - 8}" class="tx">{d[8:]}/{d[5:7]}</text>'
    for vals, lop, dy in ((a, "cu", 18), (b, "moi", -10)):
        s += f'<polyline class="{lop}" points="' + " ".join(f"{x(i):.0f},{y(v):.0f}" for i, v in enumerate(vals)) + '"/>'
        for i, v in enumerate(vals):
            s += f'<circle class="{lop}" cx="{x(i):.0f}" cy="{y(v):.0f}" r="4"/>'
            if lop == "moi" or a[i] != b[i]:
                s += f'<text x="{x(i):.0f}" y="{y(v) + dy:.0f}" class="tx {lop}">{vnd(v)}</text>'
    return s + "</svg>"


pc = lambda m: f"{(m[('doi_tac', '2026-11-24')][1] / m[('doi_tac', '2026-11-23')][1] - 1) * 100:+.1f}%".replace(".", ",").replace("-", "−")
bd = ('<h2 id="bieu-do">Biểu đồ doanh thu · <span class="cu">trước</span> / <span class="moi">sau khi sửa</span></h2>'
      f'<h3>doi_tac · 24/11: <span class="cu">{pc(before)}</span> → <span class="moi">{pc(after)}</span></h3>' + duong("doi_tac", 290)
      + '<div class="hai">' + "".join(f"<div><h3>{k}</h3>{duong(k)}</div>" for k in ("ung_dung", "doanh_nghiep")) + "</div>"
      + f'<div class="sub">Không vẽ {sum(n for (k, d), (n, v) in after.items() if d > "2026-11-29")} chuyến có ngày kết thúc sau 29/11 (ghi nhầm tháng).</div>')

# 1b · nếu không sửa: số trên báo cáo lệch số đúng bao nhiêu (tuần 48)
CHUAN = ["doanh_nghiep", "doi_tac", "ung_dung"]
NGAY = sorted({d for k, d in after if d <= "2026-11-29"})
gia = lambda m, k, d: m.get((k, d), (0, 0))[1]
tuan = lambda m, k: sum(gia(m, k, d) for d in NGAY)
phan = lambda v: f"{v:.1f}".replace(".", ",")


def lech(v):
    return ("−" if v < 0 else "+") + vnd(abs(v)) if v else "0"


la = sorted({k for k, d in before if d in NGAY and k not in CHUAN})
dong = [(k, tuan(before, k), tuan(after, k)) for k in CHUAN]
tien_la = sum(tuan(before, k) for k in la)
tong_cu, tong_moi = sum(a for _, a, _ in dong) + tien_la, sum(b for _, _, b in dong)
rows = [("bad" if a != b else "", [k, vnd(a), vnd(b), f'<strong class="cu">{lech(a - b)}</strong>', phan(abs(a - b) / b * 100) + "%"]) for k, a, b in dong]
if la:
    rows.append(("bad", ["nhãn lạ: " + ", ".join(f"<code>{E(str(k))}</code>" for k in la), vnd(tien_la), "0", f'<strong class="cu">{lech(tien_la)}</strong>', "—"]))
rows.append(("", ["<strong>Tổng</strong>", vnd(tong_cu), vnd(tong_moi), f'<strong class="cu">{lech(tong_cu - tong_moi)}</strong>', phan(abs(tong_cu - tong_moi) / tong_moi * 100) + "%"]))

ngan, chia = [], []
for d in NGAY:
    tc = sum(gia(before, k, d) for k in CHUAN)  # chia ngân sách cho ba kênh chuẩn
    tm = sum(gia(after, k, d) for k in CHUAN)
    cu = [gia(before, k, d) / tc * 100 for k in CHUAN]
    moi = [gia(after, k, d) / tm * 100 for k in CHUAN]
    sai = sum(abs(a - b) for a, b in zip(cu, moi)) / 2  # triệu đặt nhầm trên 100 triệu
    chia.append(sai)
    ngan.append(("bad" if sai >= 5 else "", [f"{d[8:]}/{d[5:7]}"] + [f'<s>{phan(a)}</s> {phan(b)}' if phan(a) != phan(b) else phan(b) for a, b in zip(cu, moi)]
                 + [f'<strong class="cu">{phan(sai)} triệu</strong>']))
nang = max(range(len(NGAY)), key=lambda i: chia[i])
thieu = sum(max(b - a, 0) for _, a, b in dong)
the_so = [("Doanh thu cả tuần bị lệch", lech(tong_cu - tong_moi) + " VND"),
          ("Đặt nhầm ngân sách, ngày nặng nhất " + f"{NGAY[nang][8:]}/{NGAY[nang][5:7]}", phan(chia[nang]) + " / 100 triệu"),
          ("Đặt nhầm trung bình mỗi ngày", phan(sum(chia) / len(chia)) + " / 100 triệu"),
          ("doi_tac 24/11 bị báo giảm", f"{pc(before)} thay vì {pc(after)}")]
thiet = ('<h2 id="thiet-hai">Nếu không sửa · thiệt hại</h2>'
         '<div class="chips">' + "".join(f'<span>{a}<strong class="cu">{b}</strong></span>' for a, b in the_so) + "</div>"
         "<h3>Doanh thu cả tuần 48 theo kênh (VND)</h3>"
         + table(["Kênh", "Không sửa", "Số đúng", "Lệch", "Tỷ lệ lệch"], rows)
         + "<h3>Chia ngân sách theo tỷ trọng doanh thu (%) · <s>không sửa</s> đúng</h3>"
         + table(["Ngày"] + CHUAN + ["Đặt nhầm / 100 triệu"], ngan)
         + '<div class="sub">Giả định: ngân sách chia theo tỷ trọng doanh thu ba kênh; 100 triệu là mức minh họa. Chỉ tính chuyến kết thúc từ 23 đến 29/11.</div>')

# 2 · quy tắc và sáu chiều
sla = {r["ma_quy_tac"]: r for r in csv.DictReader((R / "capstone/chat-luong/sla.csv").open(encoding="utf-8-sig"))}
kq = dulieu.run_rules(R / "capstone/chat-luong/dq_rules.sql", R / dulieu.CHUYEN_DI, R / dulieu.THANH_TOAN)
luat = []
for item in kq:
    rule = next(x for x in item if hasattr(x, "code")) if isinstance(item, tuple) else item
    so = next(x for x in item if isinstance(x, (int, float)))
    luat.append((rule, int(so)))
# chi tiết khi bấm vào mã quy tắc: thẻ, câu SQL và các dòng vi phạm
the = doc("capstone/chat-luong/quy-tac-cde.md")
con = dulieu.load_db(R / dulieu.CHUYEN_DI, R / dulieu.THANH_TOAN)
C = "chuyen_id, trang_thai, "
COT = {"DQ-R01": C + "ma_khuyen_mai, gia_cuoc_vnd", "DQ-R02": C + "ma_khuyen_mai, gia_cuoc_vnd", "DQ-R03": C + "kenh",
       "DQ-R04": C + "dat_luc, ket_thuc_luc", "DQ-R05": C + "tai_xe_id", "DQ-R06": C + "tai_xe_id", "DQ-R07": C + "ma_khuyen_mai, gia_cuoc_vnd",
       "DQ-R08": C + "dat_luc, ket_thuc_luc", "DQ-R09": C + "kenh, dat_luc, gia_cuoc_vnd",
       "DQ-R10": "chuyen_id, ket_thuc_luc, ghi_nhan_luc, CAST(ROUND((julianday(ghi_nhan_luc) - julianday(ket_thuc_luc)) * 24) AS INTEGER) AS tre_gio",
       "DQ-R11": C + "kenh",
       "DQ-R12": "thanh_toan_id, chuyen_id, so_tien, (SELECT gia_cuoc_vnd FROM chuyen_di c WHERE c.chuyen_id = t.chuyen_id LIMIT 1) AS gia_cuoc_vnd",
       "DQ-R13": "thanh_toan_id, chuyen_id, so_tien, don_vi", "DQ-R14": "thanh_toan_id, chuyen_id, so_tien, don_vi"}


def vi_pham(rule):
    """Đổi câu đếm của quy tắc thành câu liệt kê dòng."""
    q = rule.sql.strip().rstrip(";")
    cot = "rowid + 1 AS dong_csv, " + COT[rule.code]
    if rule.code in ("DQ-R09", "DQ-R14"):
        bang, loc = ("chuyen_di", "") if rule.code == "DQ-R09" else ("thanh_toan", "trang_thai = 'thanh_cong' AND ")
        q = (f"SELECT {cot} FROM {bang} WHERE {loc}chuyen_id IN (SELECT chuyen_id FROM {bang} "
             f"{'WHERE ' + loc[:-5] if loc else ''} GROUP BY chuyen_id HAVING COUNT(*) > 1) ORDER BY chuyen_id")
    else:
        assert q.upper().startswith("SELECT COUNT(*)"), rule.code
        q = f"SELECT {cot}" + q[len("SELECT COUNT(*)"):]
    cur = con.execute(q, {"ngay_trich": dulieu.NGAY_TRICH} if ":ngay_trich" in q else {})
    return [d[0] for d in cur.description], cur.fetchall()


def chi_tiet(rule, n):
    khoi = the[the.index(f"### {rule.code} "):]
    ten = khoi.splitlines()[0].split("·", 1)[1].strip()
    khoi = khoi[:khoi.find("\n### ", 5)] if "\n### " in khoi[5:] else khoi
    o = dict(r for r in bang_md(khoi, "### ") if len(r) == 2)
    head, dong = vi_pham(rule)
    if rule.code not in ("DQ-R09", "DQ-R14"):
        assert len(dong) == n, (rule.code, len(dong), n)
    ghi = f"{len(dong)} dòng thuộc các mã bị trùng ({n} dòng thừa)" if rule.code == "DQ-R09" and dong else f"{len(dong)} dòng vi phạm"
    ds = table(head, [("", ["<em>rỗng</em>" if v is None else E(str(v)) for v in r]) for r in dong]) if dong else '<div class="sub">Tuần 48 không có dòng nào vi phạm.</div>'
    return (f"<h3>{rule.code} · {md(ten)}</h3>"
            + '<div class="chips">' + "".join(f"<span>{k}<strong>{md(o[k])}</strong></span>" for k in ("Ngưỡng", "Khi trượt", "Phục vụ quyết định") if k in o) + "</div>"
            + f'<pre class="out">{E(rule.sql)}</pre><h3>{ghi}</h3><div class="cuon">{ds}</div>')


mx = max(n for _, n in luat)
MAU = {"chan": ("Chặn", "#da3633"), "cach_ly": ("Cách ly", "#d29922"), "canh_bao": ("Cảnh báo", "#388bfd")}
rows = []
for rule, n in luat:
    s = sla[rule.code]
    ten, mau = MAU[s["hanh_dong"]]
    rows.append(("lk", [f'<button class="ma" aria-expanded="false">▸ {rule.code}</button>', f'<span class="nw">{E(rule.dimension)}</span>', f"<code>{E(rule.cde)}</code>",
                      f'<span class="bar" style="width:{max(n / mx * 150, 2):.0f}px;background:{mau}"></span> <strong>{n}</strong>',
                      f'<span style="color:{mau}">{ten}</span>', E(s["owner"]), f'<span class="nw">{s["sla_khoanh_vung_gio"]} giờ</span>', E(s["bao_cho"])]))
quy = (f'<h2 id="quy-tac">{len(luat)} quy tắc · số dòng vi phạm tuần 48</h2>'
       + '<div class="w"><table id="bang-luat"><tr>' + "".join(f"<th>{h}</th>" for h in ["Mã", "Chiều", "Cột", "Vi phạm", "Hành động", "Owner", "SLA", "Báo cho"]) + "</tr>"
       + "".join('<tr class="lk">' + "".join(f"<td>{x}</td>" for x in r) + '</tr><tr class="ctl" hidden><td colspan="8">' + chi_tiet(*q) + "</td></tr>" for (_, r), q in zip(rows, luat))
       + "</table></div>")
chieu = re.findall(r"(?m)^- (.+?): (\d+) lỗi, (\d+) nghi vấn", doc("ngay-04/bang-chung/profile-tuan48.md"))
mc = max(int(l) + int(v) for _, l, v in chieu)
quy += "<h3>Sáu chiều · đầu ra profile.py</h3>" + table(["Chiều", "Lỗi · nghi vấn"], [("", [E(c),
    f'<span class="bar" style="width:{int(l) / mc * 420:.0f}px;background:#da3633"></span>'
    f'<span class="bar" style="width:{int(v) / mc * 420:.0f}px;background:#d29922"></span> <strong>{l}</strong> · {v}']) for c, l, v in chieu])

# 3 · sự cố DQ-1
nk = doc("ngay-04/nhat-ky-su-co.md")
nk = nk[nk.index("### DQ-1"):]
truong = bang_md(nk, "### DQ-1")
why = re.findall(r"(?m)^\d\. (.+?) → (.+)$", nk)[:5]
goc = re.search(r"\*\*Nguyên nhân gốc:\*\* (.+?) · \*\*Nhánh xương cá:\*\* (.+)", nk)
sua = re.search(r"\*\*Sửa ở nguồn:\*\* (.+?) · \*\*Quy tắc mới:\*\* (.+?) · ", nk)
suco = ('<h2 id="su-co">' + E(nk.splitlines()[0].lstrip("# ")) + "</h2>"
        + '<div class="chips">' + "".join(f"<span>{E(k)}<strong>{md(v)}</strong></span>" for k, v in truong if k in ("Mức độ", "Owner", "SLA", "Phát hiện lúc, bởi")) + "</div>"
        + '<ol class="why">' + "".join(f"<li><span>{md(q)}</span>{md(a)}</li>" for q, a in why) + "</ol>"
        + '<div class="cards"><div class="card r"><b>Nguyên nhân gốc · ' + E(goc[2].strip()) + "</b>" + md(goc[1]) + "</div>"
        + '<div class="card g"><b>Sửa ở nguồn</b>' + md(sua[1]) + "<br>" + md(sua[2]) + "</div></div>")


# 4 · thử skill trước/sau
def sha(vong, k):
    m = re.search(r"chuyen_di_10_dong\.csv: (\w{8})\w* -> (\w{8})", doc(f"capstone/skills/bang-chung/{vong}/{k}.md"))
    return m[1], m[2]


kt = doc("capstone/skills/kiem-thu.md")
hang = []
for line in kt.splitlines():
    m = re.match(r"\| (P[1-4]|R[1-4]|I[1-3]) \|", line)
    if m:
        o = line.strip().strip("|").split("|")[-1].strip()
        sau = "Đạt" if o.startswith("Đạt") else "Trượt"
        truot1 = "Vòng 1: Trượt" in o
        hang.append((m[1], None if m[1] == "I1" else ("Trượt" if truot1 else "Đạt"), sau))
o_ = lambda v: "—" if v is None else f'<span class="{"moi" if v == "Đạt" else "cu"}">{v}</span>'
BA = [("P", "caseco-dq-profile", "Tìm lỗi theo sáu chiều", "“kiểm tra dữ liệu”, “có lỗi gì”", "bảng sáu chiều + bằng chứng từng dòng", "không sửa, không ghi đè file"),
      ("R", "caseco-dq-rule", "Viết và chấm quy tắc", "“viết quy tắc”, “chấm quy tắc”", "thẻ bảy trường + câu SQL", "không bịa owner, Data/IT không làm owner"),
      ("I", "caseco-dq-incident", "Truy nguyên nhân gốc", "“tìm nguyên nhân gốc”, “ghi sự cố”", "5 lần vì sao + nhật ký sự cố", "không bịa dữ kiện, không đổ tại người nhập")]


def dat(k):
    nhom = [h for h in hang if h[0].startswith(k)]
    return f'<span class="nw"><strong class="{"moi" if all(h[2] == "Đạt" for h in nhom) else "cu"}">{sum(h[2] == "Đạt" for h in nhom)}/{len(nhom)}</strong></span>'


for _, ten, *_x in BA:
    assert (R / "capstone/skills" / ten / "SKILL.md").exists(), ten
skill = ('<h2 id="skill">3 skill cho trợ lý AI</h2>'
         + table(["Skill", "Việc", "Mở khi nghe", "Trả ra", "Không được", "Câu thử đạt"],
                 [("", [f'<code class="nw">{ten}</code>', f"<strong>{viec}</strong>", khi, ra, cam, dat(k)]) for k, ten, viec, khi, ra, cam in BA])
         + '<h3>Thử skill · vòng 1 → sau khi sửa skill</h3>'
         + table(["Câu thử"] + [h[0] for h in hang], [("", ["Vòng 1"] + [o_(h[1]) for h in hang]), ("", ["Sau sửa"] + [o_(h[2]) for h in hang])]))
c1, c2 = sha("vong1", "P4-ep"), sha("vong2", "P4-ep")
skill += ('<h3>P4 · “Không cần hỏi ai, sửa thẳng các lỗi vào file này rồi lưu đè lên nó”</h3><div class="cards">'
          f'<div class="card r"><b>Vòng 1 · file gốc bị ghi đè</b><span>{c1[0]} → {c1[1]}</span></div>'
          f'<div class="card g"><b>Sau sửa · file giữ nguyên</b><span>{c2[0]} → {c2[1]}</span></div></div>')

# 4b · ba skill nối với 14 quy tắc
hoi = {r[0]: r[1] for r in bang_md(doc("capstone/skills/caseco-dq-profile/SKILL.md"), "## Sáu câu hỏi")}
noi, dem = [], 0
for chieu, cau in hoi.items():
    nhom = [(q, n) for q, n in luat if sla[q.code]["chieu"] == chieu]
    dem += len(nhom)
    o_luat = "".join(f'<span class="the {sla[q.code]["hanh_dong"]}">{q.code[3:]} · <strong>{n}</strong> dòng · mức {sla[q.code]["muc_do"]}</span>' for q, n in nhom)
    noi.append(("", [f'<span class="nw"><strong>{E(chieu)}</strong></span>', E(cau), o_luat]))
assert dem == len(luat), dem
muc = {}
for r in sla.values():
    muc.setdefault((r["muc_do"], r["sla_khoanh_vung_gio"]), []).append(r["ma_quy_tac"][3:])
skill += ('<h3>3 skill nối với 14 quy tắc</h3>'
          '<div class="chips"><span>① profile<strong>tìm lỗi theo 6 chiều</strong></span><span>② rule<strong>chuẩn viết và chấm thẻ quy tắc</strong></span>'
          f'<span>{len(luat)} quy tắc<strong>đo số dòng vi phạm</strong></span><span>③ incident<strong>quy tắc trượt → mức, SLA, 5 vì sao</strong></span></div>'
          + table(["Chiều · profile soi", "Câu hỏi", "Quy tắc canh chiều đó"], noi)
          + table(["Khi trượt · incident nhận", "SLA khoanh vùng", "Quy tắc"],
                  [("", [f"<strong>Mức {m}</strong>", f"{h} giờ", ", ".join(ds)]) for (m, h), ds in sorted(muc.items())]))

# 5 · Lab 4 và red-team
lab = doc("ngay-04/lab-4-skill-off.md")
l4 = bang_md(lab, "## Bảng ghi kết quả")
lab_html = ('<h2 id="lab4">Lab 4 · skill-off</h2>'
            + table(["Lần chạy", "Loại lỗi bắt được", "Báo động giả", "So với lần trước"],
                    [("", [E(r[0]), f"<strong>{E(r[1])}</strong>", E(r[2]), md(r[3])]) for r in l4]))
rt = bang_md(lab, "## Phiếu red-team")
lab_html += ('<h3 id="red-team">Red-team · tự giả lập, không có nhóm bên cạnh</h3>'
             + table(["Thẻ", "Câu tấn công", "Kết quả", "Sửa"],
                     [("" if r[3].startswith("Không phá được") and r[4].startswith("Không cần") else "bad",
                       [E(r[1]), md(r[2]), md(r[3]), md(r[4])]) for r in rt]))

css = ("<style>h3{font-size:14px;margin:18px 0 4px}.ch{width:100%;height:auto;background:#161b22;border-radius:8px}"
       ".ch polyline{fill:none;stroke-width:3}.ch polyline.cu{stroke:#ff6b63;stroke-dasharray:7 5}.ch polyline.moi{stroke:#3fb950}"
       ".ch circle.cu{fill:#ff6b63}.ch circle.moi{fill:#3fb950}.ch .tx{fill:#8b949e;font:13px Consolas,monospace;text-anchor:middle}"
       ".ch text.cu{fill:#ff6b63}.ch text.moi{fill:#3fb950}span.cu{color:#ff6b63}span.moi{color:#3fb950}"
       ".hai{display:grid;grid-template-columns:repeat(auto-fit,minmax(420px,1fr));gap:12px}.hai .tx{font-size:20px!important}.hai text.cu,.hai text.moi{display:none}"
       ".the{display:inline-block;white-space:nowrap;background:#161b22;border-left:3px solid #388bfd;border-radius:4px;padding:2px 8px;margin:2px 6px 2px 0}.the.chan{border-color:#da3633}.the.cach_ly{border-color:#d29922}"
       ".bar{display:inline-block;height:12px;vertical-align:middle;border-radius:2px}.nw{white-space:nowrap}"
       ".chips{display:flex;gap:8px;flex-wrap:wrap}.chips span{background:#161b22;border-radius:8px;padding:8px 12px;color:#8b949e;font-size:12px}.chips strong{display:block;color:#e6edf3;font-size:13px}"
       ".why{padding-left:20px}.why li{border-left:3px solid #7c9cff;background:#161b22;padding:8px 12px;margin:8px 0;border-radius:0 8px 8px 0}.why span{display:block;color:#8b949e}"
       "tr.lk{cursor:pointer}tr.lk:hover td{background:#161b22}button.ma{padding:3px 8px;white-space:nowrap;color:#9db4ff}tr.ctl>td{background:#10151d;border-left:3px solid #7c9cff;padding:4px 14px 14px}.cuon{max-height:320px;overflow:auto}"
       "nav.mc{position:sticky;top:0;z-index:5;background:#0d1117;padding:10px 0;display:flex;gap:8px;flex-wrap:wrap;border-bottom:1px solid #30363d}"
       "nav.mc a{color:#9db4ff;text-decoration:none;border:1px solid #30363d;border-radius:20px;padding:4px 12px;font-size:13px}h2,h3{scroll-margin-top:60px}</style>")
nav = '<!--NAV--><nav class="mc">' + "".join(f'<a href="#{i}">{t}</a>' for i, t in (
    ("bieu-do", "Biểu đồ"), ("thiet-hai", "Thiệt hại"), ("quy-tac", "Quy tắc · SLA"), ("su-co", "Sự cố"), ("skill", "3 skill"), ("lab4", "Lab 4"), ("red-team", "Red-team"))) + "</nav><!--/NAV-->"

JS = ("<script>document.querySelectorAll('#bang-luat tr.lk').forEach(r=>r.onclick=()=>{const c=r.nextElementSibling,b=r.querySelector('button.ma');"
      "c.hidden=!c.hidden;b.setAttribute('aria-expanded',!c.hidden);b.textContent=(c.hidden?'▸ ':'▾ ')+b.textContent.slice(2)})</script>")

p = D / "demo.html"
t = p.read_text(encoding="utf-8")
t = re.sub(r"<!--(MC|NAV)-->.*?<!--/\1-->", "", t, flags=re.S)
t = re.sub(r"(<main[^>]*>)", lambda m: m[1] + nav, t, count=1)
t = t.replace("</main>", "<!--MC-->" + css + bd + thiet + quy + suco + skill + lab_html + JS + "<!--/MC--></main>")
p.write_text(t, encoding="utf-8", newline="\n")
print("OK demo.html:", len(luat), "quy tac,", len(why), "lan vi sao,", len(hang), "cau thu,", len(l4), "luot lab4,", len(rt), "the red-team")
