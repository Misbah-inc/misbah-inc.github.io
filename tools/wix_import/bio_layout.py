"""Biography of Lady Khadijah: chapter-and-section layout, and each part's own picture. Runs after build_khadijah.py (it calls this).

The series runs in chapters (فصل), each in several sections (بخش), and the headings say so: "Chapter Three: Her Commercial
Activities — The Journey to Syria". After the plain build this script:
  - series page: the parts grouped under their chapter, a row of chapter links at the top, each card numbered within its chapter;
  - part pages: a strip under the title, "Chapter Three: … · Part 4 of 7", with a menu that jumps to any part, grouped by chapter
    (the layout of the Telegram copy pages in Misbah Library/Telegram content files);
  - pictures: a part whose Telegram post came with a picture (the photo message just before it, saved as
    images/tg-series/lady-khadijah-biography-<n>.jpg) shows that picture; the others keep the series poster.
The chapter is the heading up to " — "; everything after it is the section. Idempotent.
"""
import os, re, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_kawthar import PFX, ROOT, S, num
import build_tg_series as TS

SER = 'lady-khadijah-biography'
LANGS4 = ['en', 'ar', 'fa', 'ur']
OF = {'en': 'Part {k} of {t}', 'ar': 'الجزء {k} من {t}', 'fa': 'بخش {k} از {t}', 'ur': 'حصہ {k} از {t}'}
JUMP = {'en': 'Go to a part…', 'ar': 'انتقل إلى جزء…', 'fa': 'رفتن به بخش…', 'ur': 'کسی حصے پر جائیں…'}
CHAPTERS = {'en': 'Chapters', 'ar': 'الفصول', 'fa': 'فصل‌ها', 'ur': 'ابواب'}
PART = {'en': 'Part {k}', 'ar': 'الجزء {k}', 'fa': 'بخش {k}', 'ur': 'حصہ {k}'}
E = lambda t: html.escape(t, quote=False)
A = lambda t: html.escape(t, quote=True)


def page_path(lang, n=None):
    return ROOT + f"{PFX[lang].lstrip('/')}{'/' if PFX[lang] else ''}articles/{SER}/" + (f'{n}/' if n else '') + 'index.html'


def href(lang, n): return f"{PFX[lang]}/articles/{SER}/{n}/"


def outline(lang, nparts):
    """[(chapter, [(n, section), ...]), ...] in reading order, from each part's heading."""
    chs = []
    for n in range(1, nparts + 1):
        p = page_path(lang, n)
        if not os.path.exists(p): continue
        h1 = html.unescape(re.search(r'<h1 class="art-title">(.*?)</h1>', open(p, encoding='utf-8').read(), re.S).group(1)).strip()
        chap, _, sec = h1.partition(' — ')
        # the same chapter is sometimes spelled two ways ("Parents, and" / "Parents and"): the label before ":" decides
        if not chs or chs[-1][0].split(':')[0].strip() != chap.split(':')[0].strip(): chs.append((chap, []))
        chs[-1][1].append((n, sec))
    return chs


def own(n): return os.path.exists(ROOT + f'images/tg-series/{SER}-{n}.jpg')


def picture(s, lang, n):
    """Point a page or card at part n's own picture instead of the series poster."""
    for pre in ('og-', 'thumb-', ''):
        s = s.replace(f'/images/articles/{pre}{SER}-cover-{lang}.jpg', f'/images/articles/{pre}{SER}-{n}-{lang}.jpg')
    return s


def part_pages(lang, chs):
    menu = ''.join(f'<optgroup label="{A(chap)}">' + ''.join(f'<option value="{href(lang, n)}">{E(PART[lang].format(k=num(k, lang)) + (" — " + sec if sec else ""))}</option>'
                                                         for k, (n, sec) in enumerate(parts, 1)) + '</optgroup>' for chap, parts in chs)
    for chap, parts in chs:
        for k, (n, sec) in enumerate(parts, 1):
            p = page_path(lang, n); s = open(p, encoding='utf-8').read()
            s = re.sub(r'\s*<nav class="bio-chapnav".*?</nav>', '', s, flags=re.S)
            sel = menu.replace(f'<option value="{href(lang, n)}">', f'<option value="{href(lang, n)}" selected>')
            strip = (f'\n    <nav class="bio-chapnav" aria-label="{A(CHAPTERS[lang])}"><span class="bio-chapnav-where"><b>{E(chap)}</b>'
                     f'<span>{E(OF[lang].format(k=num(k, lang), t=num(len(parts), lang)))}</span></span>'
                     f'<select class="bio-jump" aria-label="{A(JUMP[lang])}" onchange="if(this.value)location.href=this.value">{sel}</select></nav>')
            s = s.replace('\n    <div class="art-lang-sw-inline"', strip + '\n\n    <div class="art-lang-sw-inline"', 1)
            if own(n): s = picture(s, lang, n)
            open(p, 'w', encoding='utf-8').write(s)


def series_page(lang, chs):
    p = page_path(lang); s = open(p, encoding='utf-8').read()
    cards = {int(m.group(1)): m.group(0) for m in re.finditer(r'<a class="kw-part-card" href="[^"]*/(\d+)/">.*?</a>', s, re.S)}
    if '<nav class="bio-toc"' in s:                                   # already laid out: replace the whole chapter block
        i = s.index('<nav class="bio-toc"'); j = s.rindex('</div></section>', i, s.index('</main>')) + len('</div></section>')
    else:
        i = s.index('<div class="kw-parts">'); j = s.rindex('</a>', i, s.index('</main>')) + 4
        j = s.index('</div>', j) + 6
    toc = ''.join(f'<li><a href="#ch-{c}">{E(chap)}</a></li>' for c, (chap, _) in enumerate(chs, 1))
    out = f'<nav class="bio-toc" aria-label="{A(CHAPTERS[lang])}"><ul>{toc}</ul></nav>\n'
    for c, (chap, parts) in enumerate(chs, 1):
        out += f'    <section class="bio-chapter" id="ch-{c}"><h2 class="bio-chapter-title">{E(chap)}</h2>\n    <div class="kw-parts">'
        for k, (n, sec) in enumerate(parts, 1):
            card = cards[n]
            card = re.sub(r'<span class="kw-series-chip">.*?</span>', f'<span class="kw-series-chip">{E(PART[lang].format(k=num(k, lang)))}</span>', card, count=1)
            card = re.sub(r'<h2>.*?</h2>', f'<h3>{E(sec or chap)}</h3>', card, count=1, flags=re.S)
            if own(n): card = picture(card, lang, n)
            out += '\n    ' + card
        out += '\n    </div></section>\n'
    s = s[:i] + out + s[j:]
    open(p, 'w', encoding='utf-8').write(s)


def run(nparts):
    for n in range(1, nparts + 1):
        if own(n): TS.covers(SER, None, n)
    for lang in LANGS4:
        chs = outline(lang, nparts)
        part_pages(lang, chs)
        series_page(lang, chs)
    return {l: [len(p) for _, p in outline(l, nparts)] for l in LANGS4}


if __name__ == '__main__':
    import build_khadijah as K
    print(run(len(K.POSTS[SER]['en'])))
