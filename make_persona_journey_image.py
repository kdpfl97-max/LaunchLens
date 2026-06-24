from PIL import Image, ImageDraw, ImageFont
import os

OUT_DIR = "outputs"
OUT_PATH = os.path.join(OUT_DIR, "core_persona_customer_journey_blue.png")
W, H = 1800, 1400

COLORS = {
    "bg": "#F5F9FF",
    "card": "#FFFFFF",
    "ink": "#102033",
    "muted": "#5B6B7F",
    "line": "#D8E6F7",
    "blue": "#1E63D6",
    "blue2": "#0B3F91",
    "soft": "#EAF3FF",
    "soft2": "#DCEBFF",
    "accent": "#FF6B4A",
    "accent_soft": "#FFF0EC",
    "green": "#1D9A6C",
    "green_soft": "#E9F8F2",
    "yellow": "#F5A623",
    "yellow_soft": "#FFF6E6",
}

FONT_REG = "C:/Windows/Fonts/malgun.ttf"
FONT_BOLD = "C:/Windows/Fonts/malgunbd.ttf"


def font(size, bold=False):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)


def rounded(draw, xy, radius=28, fill="#FFFFFF", outline=None, width=1):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def text(draw, xy, value, size=28, fill=None, bold=False, anchor=None):
    draw.text(xy, value, font=font(size, bold), fill=fill or COLORS["ink"], anchor=anchor)


def text_width(value, size=28, bold=False):
    return font(size, bold).getbbox(value)[2]


def wrap(value, max_width, size=28, bold=False):
    f = font(size, bold)
    lines = []
    for paragraph in value.split("\n"):
        words = paragraph.split(" ")
        line = ""
        for word in words:
            candidate = word if not line else line + " " + word
            if f.getlength(candidate) <= max_width:
                line = candidate
            else:
                if line:
                    lines.append(line)
                if f.getlength(word) <= max_width:
                    line = word
                else:
                    chunk = ""
                    for ch in word:
                        if f.getlength(chunk + ch) <= max_width:
                            chunk += ch
                        else:
                            lines.append(chunk)
                            chunk = ch
                    line = chunk
        if line:
            lines.append(line)
    return lines


def paragraph(draw, xy, value, max_width, size=26, fill=None, bold=False, line_gap=10):
    x, y = xy
    for line in wrap(value, max_width, size, bold):
        text(draw, (x, y), line, size=size, fill=fill, bold=bold)
        y += size + line_gap
    return y


def pill(draw, xy, value, fill, fg, size=23, pad_x=22, pad_y=10):
    x, y = xy
    tw = text_width(value, size=size, bold=True)
    h = size + pad_y * 2
    rounded(draw, (x, y, x + tw + pad_x * 2, y + h), radius=h // 2, fill=fill)
    text(draw, (x + pad_x, y + pad_y - 2), value, size=size, fill=fg, bold=True)
    return x + tw + pad_x * 2


def bullet(draw, xy, value, max_width, size=24, fill=None, dot="#1E63D6"):
    x, y = xy
    draw.ellipse((x, y + 9, x + 9, y + 18), fill=dot)
    return paragraph(draw, (x + 22, y), value, max_width - 22, size=size, fill=fill or COLORS["ink"], line_gap=8)


img = Image.new("RGB", (W, H), COLORS["bg"])
d = ImageDraw.Draw(img)

# Header
text(d, (80, 54), "핵심 페르소나 & 고객여정지도", 56, COLORS["blue2"], True)
text(d, (82, 128), "AI 기반 상품기획/마케팅 리서치 SaaS | 1차 타깃: 초기 스마트스토어 셀러", 26, COLORS["muted"], False)
pill(d, (1430, 62), "Pain Point 중심", COLORS["accent_soft"], COLORS["accent"], 24)
pill(d, (1430, 116), "Blue readability", COLORS["soft2"], COLORS["blue2"], 24)

# Main persona card
rounded(d, (70, 190, 610, 1015), 34, COLORS["card"], COLORS["line"], 2)
draw_x, draw_y = 115, 235
d.ellipse((draw_x, draw_y, draw_x + 172, draw_y + 172), fill=COLORS["soft2"], outline="#B8D2F7", width=3)
text(d, (draw_x + 86, draw_y + 53), "김", 56, COLORS["blue2"], True, anchor="mm")
text(d, (draw_x + 86, draw_y + 110), "초기 셀러", 22, COLORS["blue"], True, anchor="mm")

text(d, (320, 232), "김서연", 48, COLORS["ink"], True)
pill(d, (320, 292), "초기 스마트스토어 셀러", COLORS["soft"], COLORS["blue2"], 23)
rounded(d, (105, 440, 575, 580), 24, COLORS["soft"], "#B8D2F7", 2)
text(d, (130, 466), "현재 상황", 27, COLORS["blue2"], True)
paragraph(d, (130, 505), "생활용품 카테고리 신상품 출시를 준비 중이다. 상품명, 상세페이지, 광고 문구를 혼자 결정해야 한다.", 410, 23, COLORS["ink"], line_gap=7)

text(d, (115, 635), "목표", 31, COLORS["blue2"], True)
bullet(d, (120, 690), "판매 가능성이 있는 키워드와 소비자 니즈를 빠르게 파악한다.", 430, 23)
bullet(d, (120, 758), "상품명, 상세페이지 강조 포인트, 광고·콘텐츠 방향을 정한다.", 430, 23)
bullet(d, (120, 826), "리서치 시간을 줄이고 출시 준비 속도를 높인다.", 430, 23)

rounded(d, (105, 900, 575, 995), 24, COLORS["green_soft"], "#BFEBD9", 2)
text(d, (130, 924), "가장 좋아할 부분", 26, COLORS["green"], True)
paragraph(d, (130, 957), "상품 메시지와 광고 아이디어를 바로 확인할 수 있다는 점.", 405, 20, COLORS["ink"], line_gap=5)

# Pain point card
rounded(d, (650, 190, 1730, 510), 34, COLORS["card"], COLORS["line"], 2)
text(d, (695, 232), "핵심 페인포인트", 40, COLORS["blue2"], True)
text(d, (695, 286), "데이터는 보이지만, 실행 결정으로 바꾸는 과정이 막힌다.", 34, COLORS["accent"], True)

pain_items = [
    ("키워드 해석 부담", "검색량과 추이를 봐도 소비자 니즈를 판단하기 어렵다."),
    ("문구 전환 어려움", "키워드를 상품명, 상세페이지, 광고 문구로 바꾸기 어렵다."),
    ("우선순위 혼란", "어떤 키워드와 메시지부터 테스트할지 결정하기 어렵다."),
]
x0 = 695
for i, (title, body) in enumerate(pain_items):
    x = x0 + i * 335
    rounded(d, (x, 338, x + 305, 472), 24, COLORS["accent_soft"], "#FFD2C7", 2)
    text(d, (x + 22, 362), title, 24, COLORS["accent"], True)
    paragraph(d, (x + 22, 400), body, 258, 20, COLORS["ink"], line_gap=5)

# Service value card
rounded(d, (650, 540, 1730, 1015), 34, COLORS["card"], COLORS["line"], 2)
text(d, (695, 572), "이 서비스를 가장 좋아할 순간", 40, COLORS["blue2"], True)
rounded(d, (695, 645, 1185, 885), 28, COLORS["soft"], "#B8D2F7", 2)
text(d, (730, 670), "Before", 30, COLORS["muted"], True)
paragraph(d, (730, 724), "키워드 도구를 여러 개 열어보고도, 어떤 상품 포인트와 광고 문구를 써야 할지 다시 고민한다.", 405, 25, COLORS["ink"], line_gap=11)

rounded(d, (1220, 645, 1685, 885), 28, COLORS["green_soft"], "#BFEBD9", 2)
text(d, (1255, 670), "After", 30, COLORS["green"], True)
paragraph(d, (1255, 724), "AI 리포트에서 니즈 해석, 강조 포인트, 상세페이지 문구, 광고·콘텐츠 아이디어를 한 번에 확인한다.", 385, 25, COLORS["ink"], line_gap=11)

rounded(d, (695, 925, 1685, 982), 22, "#F7FBFF", "#B8D2F7", 2)
text(d, (730, 939), "핵심 기대 효과: 리서치 시간을 줄이고, 출시 전 첫 실행 방향을 빠르게 결정한다.", 27, COLORS["blue2"], True)

# Journey map
rounded(d, (70, 1050, 1730, 1335), 34, COLORS["card"], COLORS["line"], 2)
text(d, (115, 1088), "고객여정지도", 38, COLORS["blue2"], True)
text(d, (115, 1140), "페인포인트가 가장 큰 구간은 ‘키워드 확인 → 상품/마케팅 메시지 전환’ 단계다.", 27, COLORS["accent"], True)

stages = [
    ("1. 아이템 선정", "팔아볼 카테고리와 상품 후보를 정한다.", "무엇이 팔릴지 확신이 부족하다."),
    ("2. 키워드 확인", "데이터랩·광고 도구에서 검색어를 확인한다.", "수치는 보이지만 의미 해석이 어렵다."),
    ("3. 니즈 해석", "소비자가 원하는 포인트를 추론한다.", "가장 큰 병목: 직접 해석해야 한다."),
    ("4. 메시지 작성", "상품명·상세페이지·광고 문구를 만든다.", "키워드를 문장으로 바꾸기 어렵다."),
    ("5. 출시 실행", "광고와 콘텐츠를 테스트한다.", "무엇부터 테스트할지 우선순위가 필요하다."),
]

start_x, top_y = 115, 1185
box_w, gap = 300, 18
for i, (stage, action, pain) in enumerate(stages):
    x = start_x + i * (box_w + gap)
    fill = COLORS["accent_soft"] if i in (2, 3) else COLORS["soft"]
    outline = "#FFB7A6" if i in (2, 3) else "#B8D2F7"
    rounded(d, (x, top_y, x + box_w, top_y + 105), 20, fill, outline, 2)
    text(d, (x + 18, top_y + 16), stage, 23, COLORS["blue2"], True)
    paragraph(d, (x + 18, top_y + 50), "Pain: " + pain, 255, 18, COLORS["accent"] if i in (2, 3) else COLORS["muted"], True, line_gap=4)
    if i < len(stages) - 1:
        d.line((x + box_w + 3, top_y + 52, x + box_w + gap - 3, top_y + 52), fill=COLORS["blue"], width=3)
        d.polygon([(x + box_w + gap - 4, top_y + 52), (x + box_w + gap - 14, top_y + 45), (x + box_w + gap - 14, top_y + 59)], fill=COLORS["blue"])

# Footer
text(d, (75, 1370), "기획 결정: MVP는 ‘키워드 조회’보다 ‘니즈 해석 → 실행 제안 리포트’ 경험을 우선 설계한다.", 24, COLORS["muted"], False)

os.makedirs(OUT_DIR, exist_ok=True)
img.save(OUT_PATH, quality=95)
print(os.path.abspath(OUT_PATH))
