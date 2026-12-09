"""Sermon of Muttaqin in Farsi / Arabic / Urdu, part by part as the translations arrive.

Source: muttaqin_src/part<NN>.<lang>.txt (the channel's own posts, pasted by the editor), word for word. Only Telegram furniture is removed:
hashtags, ▪️◾️🔸 separators, the ༺《N》༻ counter, emoji bullets. Lines are classified as
  H  the "first characteristic…" heading      S  the characteristic itself (sub-heading)
  A  a Qur'an verse / hadith in Arabic (heavily vowelled)      P  prose      refs  the sources
Part N exists in a language only when its file does; the English page of that part then lists the other languages in its hreflang set.
The part's picture is the English poster (shared). The English video is NOT repeated on the other languages' pages (a translated video may exist).
usage: python3 build_muttaqin_l10n.py [--dry]     then build_sitemap.py, build_taxo.py, check_site.py
"""
import os as _os
HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'
import json, os, re, sys, html, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_articles import *
import build_articles as BA
import build_muttaqin as BM
import build_mourning as M

SER = BM.SER
OTHER = ['ar', 'fa', 'ur']
LANGS4 = ['en', 'ar', 'fa', 'ur']
NAME = {'en': 'Sermon of Muttaqin', 'ar': 'خطبة المتقين', 'fa': 'خطبه متقین', 'ur': 'خطبۂ متقین'}
SERIES_DESC = {
 'en': BM.SERIES_DESC,
 'ar': 'سلسلة عن خطبة المتقين للإمام علي (ع): صفات المتقين صفةً صفة، مع قصص من أهل البيت (ع).',
 'fa': 'مجموعه‌ای درباره‌ی خطبه متقین امام علی (ع): ویژگی‌های پرهیزکاران، یکی پس از دیگری، همراه با داستان‌هایی از اهل بیت (ع).',
 'ur': 'امام علی (ع) کے خطبۂ متقین پر ایک سلسلہ: متقین کی صفات ایک ایک کر کے، اہل بیت (ع) کے واقعات کے ساتھ۔',
}
REFS_H = {'ar': 'المصادر', 'fa': 'منابع', 'ur': 'حوالہ جات'}
# the characteristic each part is about, in the part's own words (taken from its text); desc = one sentence for search results
CHARS = {
 1: {'ar': 'مَنْطِقُهُمُ الصَّوَابُ', 'fa': 'گفتاری درست و نیکو دارند', 'ur': 'متقین کی گفتار درست اور نیک ہوتی ہے'},
 4: {'fa': 'چشمان خود را از آنچه خدا بر آن‌ها حرام کرده فرو می‌گیرند و نظر را کوتاه می‌کنند',   # the post's own translation line
     'ar': 'غَضُّوا أَبْصَارَهُمْ عَمَّا حَرَّمَ اللهُ عَلَيْهِمْ', 'ur': 'وہ اپنی نگاہوں کو اُن چیزوں سے جھکا لیتے ہیں جنہیں اللہ تعالیٰ نے اُن پر حرام قرار دیا ہے'},
 5: {'ar': 'وَ وَقَفُوا أَسْمَاعَهُمْ عَلَى الْعِلْمِ النَّافِعِ لَهُمْ', 'fa': 'گوش‌های خود را تنها وقف علمی کرده‌اند که برای آن‌ها نافع باشد',
     'ur': 'انہوں نے اپنے کان صرف اُس علم کے لیے وقف کر دیے ہیں جو اُن کے لیے نفع بخش ہو'},   # parts 5-6: the line under the part label
 6: {'ar': 'نَزَلَتْ أَنْفُسُهُمْ مِنْهُمْ فِي الْبَلَاء، كَالَّتِي نَزَلَتْ فِي الرَّخَاءِ', 'fa': 'اهل تقوا در هنگام گرفتاری و حوادث، چون هنگام آسودگی هستند',
     'ur': 'اہلِ تقویٰ مصیبتوں اور مشکلات کے وقت بھی اسی طرح ہوتے ہیں جیسے راحت اور آسودگی کے وقت'},
 7: {'ar': 'أهل التقوى مشتاقون إلى لقاء ربّهم', 'fa': 'اهل تقوا مشتاق به لقاء پروردگار هستند', 'ur': 'اہلِ تقویٰ اپنے پروردگار کی ملاقات کے مشتاق ہیں'},
 3: {'ar': 'مَشْيُهُمُ التَّوَاضُعُ', 'fa': 'راه رفتن آنان، یعنی رفتار، منش و زندگی‌شان، همراه با تواضع و فروتنی است', 'ur': 'ان کی چال اور زندگی گزارنے کا انداز تواضع اور عاجزی سے آراستہ ہوتا ہے'},   # the posts' own subtitle lines
 2: {'ar': 'مَلْبَسُهُمُ الْاقْتِصَادُ', 'fa': 'پوشش، رفتار و روش زندگی آن‌ها بر پایه میانه‌روی است', 'ur': 'ان کا لباس، طرزِ عمل اور طریقہ زندگی اعتدال پر مبنی ہے'},   # the editor's own title lines
}
DESC = {
 4: {'fa': 'بخش ۴ خطبه متقین: متقین چشمان خود را از آنچه خدا حرام کرده فرو می‌گیرند. داستان محمدباقر استرآبادی (میرداماد) و دختر شاه عباس.',
     'ar': 'القسم ٤ من خطبة المتقين: غضّوا أبصارهم عمّا حرّم الله عليهم. قصة محمد باقر الأسترآبادي (مير داماد) وابنة الشاه عباس.',
     'ur': 'حصہ ۴ خطبۂ متقین: متقین حرام چیزوں سے اپنی نگاہیں جھکا لیتے ہیں۔ محمد باقر استرآبادی (میر داماد) اور شاہ عباس کی بیٹی کا واقعہ۔'},
 5: {'ar': 'القسم ٥ من خطبة المتقين: وقفوا أسماعهم على العلم النافع. رؤيا العلّامة المجلسي، «باب الأئمة»، وأثر علمه النافع.',
     'fa': 'بخش ۵ خطبه متقین: متقین گوش خود را وقف علم نافع کرده‌اند. رؤیای مجلس علما و علامه مجلسی، «باب الائمه».',
     'ur': 'حصہ ۵ خطبۂ متقین: متقین اپنے کان نفع بخش علم کے لیے وقف کرتے ہیں۔ علامہ مجلسی، «باب الائمہ»، اور ان کے علمِ نافع کا اثر۔'},
 6: {'ar': 'القسم ٦ من خطبة المتقين: المتقون في البلاء كما في الرخاء. أبو ذر يردّ مئتي دينار بعث بها عثمان، قانعًا بولاية علي (ع).',
     'fa': 'بخش ۶ خطبه متقین: اهل تقوا در گرفتاری چون هنگام آسودگی‌اند. ابوذر دویست دینار عثمان را پس فرستاد و به ولایت علی (ع) بی‌نیاز بود.',
     'ur': 'حصہ ۶ خطبۂ متقین: اہلِ تقویٰ مصیبت میں بھی راحت کی طرح رہتے ہیں۔ ابوذر نے عثمان کے دو سو دینار لوٹا دیے، ولایتِ علی (ع) پر قناعت کی۔'},
 7: {'ar': 'القسم ٧ من خطبة المتقين: المتقون مشتاقون إلى لقاء ربّهم، وقصة شوق علي بن مهزيار إلى لقاء الإمام المهدي (عج).',
     'fa': 'بخش ۷ خطبه متقین: اهل تقوا مشتاق لقای پروردگارند؛ و داستان اشتیاق علی بن مهزیار به دیدار حضرت مهدی (عج).',
     'ur': 'حصہ ۷ خطبۂ متقین: اہلِ تقویٰ اپنے رب کی ملاقات کے مشتاق ہیں؛ اور امام مہدی (عج) سے ملاقات کے لیے علی بن مہزیار کا شوق۔'},
 3: {'ar': 'القسم ٣ من خطبة المتقين: مشيهم التواضع. صبر مالك الأشتر على من رماه بالطين في سوق الكوفة.',
     'fa': 'بخش ۳ خطبه متقین: راه رفتن متقین با تواضع و فروتنی است. صبر مالک اشتر در برابر اهانتِ مردی در بازار کوفه.',
     'ur': 'حصہ ۳ خطبۂ متقین: متقین کی چال تواضع اور عاجزی سے آراستہ ہوتی ہے۔ کوفہ کے بازار میں مالک اشتر کا صبر۔'},
 1: {'ar': 'القسم ١ من خطبة المتقين: المتقون صواب المنطق. جواب الإمام علي (ع) لهمّام، والسيدة فضّة التي لم تتكلم إلا بالقرآن.',
     'fa': 'بخش ۱ خطبه متقین: متقین گفتاری درست و نیکو دارند. پاسخ امام علی (ع) به همام و داستان فضه که جز با قرآن سخن نگفت.',
     'ur': 'حصہ ۱ خطبۂ متقین: متقین کی گفتار درست اور نیک ہوتی ہے۔ ہمام کو امام علی (ع) کا جواب اور فضہ خاتون جو صرف قرآن کی زبان میں بولتی تھیں۔'},
 2: {'ar': 'القسم ٢ من خطبة المتقين: ملبسهم الاقتصاد، الاعتدال في اللباس والسلوك، وقصة سلمان الفارسي والي المدائن.',
     'fa': 'بخش ۲ خطبه متقین: پوشش، رفتار و روش زندگی متقین بر پایه میانه‌روی است. داستان جناب سلمان فارسی، حاکم مدائن.',
     'ur': 'حصہ ۲ خطبۂ متقین: متقین کا لباس، طرزِ عمل اور طریقہ زندگی اعتدال پر مبنی ہے۔ جناب سلمان فارسی، والیِ مدائن کا واقعہ۔'},
}
DIAC = re.compile(r'[ً-ْٰ]')
ARLET = re.compile(r'[ء-يٮ-ە]')
SEP = re.compile(r'^[\s▪️◾️🔸▫️⸻➖\-—_*✦━ا]*$')
BUL = re.compile(r'^[\s⚜️🔸▪️▫️◾️🔳📙📓📔📖✨️•💫🌹📚🌿💎⭐]+')


EXPLICIT_A = {3: ['مَشْيُهُمُ التَّوَاضُعُ']}      # parts whose narrative lines are fully vowelled too: only these lines are quotation boxes


def vowelled(t):
    a = len(ARLET.findall(t))
    return a >= 6 and len(DIAC.findall(t)) / a > 0.5


def parse(n, lang):
    raw = open(HERE + f'muttaqin_src/part{n:02d}.{lang}.txt', encoding='utf-8').read()
    blocks, refs, in_refs, skip_next = [], [], False, False
    paras = [b for b in re.split(r'\n\s*\n', raw) if b.strip()]
    for bi, block in enumerate(paras):
        lines = [l.strip() for l in block.split('\n')]
        head = False
        for ln in lines:
            if SEP.match(ln): head = False
            if not ln or SEP.match(ln) or ln.startswith(('#', '༺', '@')): continue
            if ln.startswith('🌙'): head = True; continue                        # parts 5-: 🌙 title, part label, the characteristic, up to the ✦ line
            if head: continue
            if ln.startswith('🌸'): skip_next = True; continue                       # the post's title line and the subtitle under it are header furniture (part 4 fa)
            if skip_next:
                skip_next = False
                if not ln.startswith(('💫', '🌹')): continue
            is_ref = ln[:1] in '📓📔📙📚' or re.match(r'^(المصدر|ماخذ|مصدر)\s*:', ln) is not None
            emph = ln.startswith('⚜')
            ln = BUL.sub('', ln).replace('❞', '').replace('❝', '').strip()
            if not ln: continue
            if lang != 'fa' and re.match(r'^سور[ةۂه]', ln): in_refs = True      # ar / ur: the sources start at the surah line and run to the end
            if is_ref and re.match(r'^(المصادر|منابع|حوالہ جات)\s*:?$', ln): in_refs = True; continue      # parts 5-: a "Sources:" heading, the list under it
            if is_ref or in_refs:
                refs.append(ln); continue
            if re.match(r'^(اولین ویژگی|وأوَّلُ صفةٍ|خطبہ متقین میں امام کی بیان کردہ پہلی صفت)', ln): blocks.append(('H', ln)); continue
            if emph:
                blocks.append(('S', ln)); continue
            if (ln in EXPLICIT_A.get(n, []) if n in EXPLICIT_A else vowelled(ln) and not re.match(r'^(يا|اے|ای) ', ln)): blocks.append(('A', ln)); continue
            blocks.append(('P', ln))
    return blocks, refs


def body(a):
    lang = a['lang']
    if lang == 'en': return BM.mbody(a)
    out = []
    for k, t in a['blocks']:
        if k == 'H': out.append(f'<h3 class="art-section-title">{esc(t)}</h3>')
        elif k == 'S': out.append(f'<p class="kw-subhead">{esc(t)}</p>')
        elif k == 'A': out.append(f'<div class="quran-verse"><span class="quran-ar" lang="ar" dir="rtl">{esc(t)}</span></div>')
        else: out.append('<p>' + esc(t) + '</p>')
    if a['refs']:
        out.append(f'<h3 class="art-section-title">{REFS_H[lang]}</h3>')
        out.append('<ul class="kw-sources-list">' + ''.join(f'<li>{esc(r)}</li>' for r in a['refs']) + '</ul>')
    return out


BA.body_html = body


def available():
    got = {}
    for f in os.listdir(HERE + 'muttaqin_src'):
        m = re.match(r'part(\d\d)\.(ar|fa|ur)\.txt$', f)
        if m: got.setdefault(int(m.group(1)), []).append(m.group(2))
    return {n: sorted(v) for n, v in sorted(got.items())}


def sref(lang, n=None): return f"{PFX[lang]}/articles/{SER}/" + (f'{n}/' if n else '')


def share_images(n):
    D = BM.D
    for lang in OTHER:
        for stem in (f'{SER}-{n}', f'og-{SER}-{n}', f'thumb-{SER}-{n}'):
            shutil.copy(D + f'{stem}-en.jpg', D + f'{stem}-{lang}.jpg')


def main(dry=False):
    avail = available()
    CAT = json.load(open(HERE + 'catalog.json'))
    TPs = {l: template(l) for l in LANGS4}
    BA_TP = TPs
    arts = {}
    for n, langs in avail.items():
        if not dry: share_images(n)
        langs_n = ['en'] + langs
        a_en = BM.load(n); a_en['lang'] = 'en'
        arts[('en', n)] = a_en
        for l in langs:
            blocks, refs = parse(n, l)
            if dry:
                print(f'=== part {n} {l}')
                for k, t in blocks: print(f'  [{k}] {t[:90]}')
                print('  [refs]', refs)
                continue
            char = CHARS[n][l]
            title = f"{NAME[l]}، {S[l]['part'].format(n=num(n, l))} — {char}" if l != 'ur' else f"{NAME[l]}، {S[l]['part'].format(n=num(n, l))} — {char}"
            arts[(l, n)] = dict(lang=l, title=title, desc=DESC[n][l], published=a_en['published'], modified=a_en['published'], heads=[], hero_video=a_en['hero_video'],   # one video for all languages: the other voices are added as audio tracks
                                
                                body=[{'t': 'p', 'x': t} for _, t in blocks], tags=[], og='x', img=a_en['img'], blocks=blocks, refs=refs)
    if dry: return
    for (l, n), a in arts.items():
        langs_n = ['en'] + avail[n]
        sr = dict(name=NAME[l], href=sref(l), n=n)
        if (l, n - 1) in arts: sr['prev'] = (sref(l, n - 1), arts[(l, n - 1)]['title'])
        if (l, n + 1) in arts: sr['next'] = (sref(l, n + 1), arts[(l, n + 1)]['title'])
        path = BA.page(f'{SER}/{n}', l, a, langs_n, BA_TP, series=sr)
        if l == 'en': BM.retitle(path, n)
        else:
            tt = f"{a['title']} | {S[l]['brand']}"
            s = open(ROOT + path, encoding='utf-8').read()
            s = re.sub(r'<title>.*?</title>', lambda m: f'<title>{html.escape(tt, quote=False)}</title>', s, count=1, flags=re.S)
            for pat in (r'(property="og:title"\s+content=")[^"]*', r'(name="twitter:title"\s+content=")[^"]*'):
                s = re.sub(pat, lambda m: m.group(1) + html.escape(tt, quote=True), s, count=1)
            open(ROOT + path, 'w', encoding='utf-8').write(s)
        e = CAT[f'{SER}/{n}']
        e['langs'] = langs_n
        e['titles'][l] = a['title']; e['descs'][l] = a['desc']
        e['tags_l'][l] = e['tags_l'].get('en', [])
    # series pages in the other languages, listing only the parts that exist there
    sl = ['en'] + sorted({l for (l, n) in arts if l != 'en'}, key=LANGS4.index)
    M.SER, M.NAME, M.series_desc, M.TP = SER, NAME, (lambda lang: SERIES_DESC[lang]), TPs
    for l in OTHER:
        cards = {(l, n): dict(arts[(l, n)], heads=[{'t': 'p', 'x': S[l]['part'].format(n=num(n, l))}]) for (ll, n) in arts if ll == l}
        if not cards: continue
        first = min(n for (_, n) in cards)
        M.series_page(l, cards, sl)
    # English series page: add the other languages to its hreflang set
    f = ROOT + f'articles/{SER}/index.html'
    s = open(f, encoding='utf-8').read()
    cur = f'{SITE}{sref("en")}'
    alts = ''.join(f'  <link rel="alternate"  hreflang="{l}" href="{SITE}{sref(l)}">\n' for l in sl)
    s = re.sub(r'(  <link rel="canonical"  href="[^"]*">\n)(?:  <link rel="alternate"[^\n]*\n)+', lambda m: m.group(1) + alts + f'  <link rel="alternate"  hreflang="x-default" href="{cur}">\n', s, count=1)
    open(f, 'w', encoding='utf-8').write(s)
    ser = CAT[SER]
    ser['langs'] = sl
    for l in OTHER:
        if l in sl: ser['titles'][l] = NAME[l]; ser['descs'][l] = SERIES_DESC[l]
    json.dump(CAT, open(HERE + 'catalog.json', 'w'), ensure_ascii=False, indent=1)
    print('built', {f'{l}{n}' for (l, n) in arts})


if __name__ == '__main__':
    main('--dry' in sys.argv)
