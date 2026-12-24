# Writes the two product pages from one layout.
import re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent / 'inkfix'
old = {l: (root / f).read_text(encoding='utf8') for l, f in (('en', 'index.html'), ('zh', 'index.zh.html'))}
T = {}
T['en'] = dict(
  lang='en', other='index.zh.html', otherLabel='CN', otherTitle='Simplified Chinese', otherCode='zh', hl='zh-Hans', brand='Inkfix',
  nav=[('Features', 'features'), ('Requirements', 'requirements'), ('Two AI models', 'models')], privacy=('Privacy', 'privacy.html'),
  h1='Check your English as you write in Windows',
  lead='Inkfix underlines mistakes where you type and fixes them with one click. Select any text and right-click to check it. Two optional AI models, Light and Standard, suggest clearer wording. Everything runs on your own PC.',
  get='Get it from Microsoft Store', hlq='en-us', facts='Free · Windows 10 (1809) or Windows 11, 64-bit · No graphics card needed · No account',
  cta=('Picture', 'Play', 'Pause', 'Screenshots', 'Previous picture', 'Next picture'),
  slides=[('spell', 'Point at an underline and click the fix', 'A card with the correct spelling under a misspelt word'),
          ('card', 'Select text and right-click for a corrected and a polished version', 'The right-click check with the corrected and the polished text'),
          ('sent', 'Say the same thing in fewer words', 'A shorter version of a sentence'),
          ('para', 'Compare a rewritten paragraph with your own before you use it', 'A paragraph and the suggested rewrite'),
          ('line', 'Green lines show which paragraphs are checked', 'Status lines to the left of the paragraphs')],
  ph='Two AI models. Pick the one that fits your PC.',
  psub='Both run on your PC, and we trained both for writing. Choose at the first start, and switch in the settings at any time.',
  plans=[('Light', 'AI for smaller and older PCs'), ('Standard', 'Finds more, and rewrites whole paragraphs')],
  rows=[('Best for', '8 GB of memory or less, or an older processor', 'More than 8 GB of memory'),
        ('Spelling and grammar', '+', '+Finds more mistakes'),
        ('Clearer sentences', '+', '+'),
        ('Whole-paragraph rewrites', '-', '+'),
        ('Line that shows what is checked', '-', '+'),
        ('AI correction, no graphics card', 'About 0.8 seconds', 'About 1.6 seconds'),
        ('Download', '0.8 GB', '3.4 GB'),
        ('Memory while working', 'About 1.5 GB', 'About 3 GB'),
        ('Model', 'Gemma 3 1B with our adapter', 'Gemma 4 E2B with our adapter')],
  yn=('Yes', 'No'), pnote='Not sure? Inkfix recommends one for your PC. Basic spelling and grammar checks work without either. Times are from a simulated six-core office PC of 2018. The Light model arrives with the next update in Microsoft Store.',
  fh='Features', fsub='The pictures on this page are real screenshots of Inkfix with sample text.',
  f=[('menu', 'Select, right-click, check', ["Someone else's email, a web page, an old report: select the text, right-click, and press <b>Check with Inkfix</b> beside the menu.", 'Replace the selection with one click, or copy the result. It works in the supported programs across Windows, even when checking as you type is off.'], 'The Check with Inkfix button beside the right-click menu', ''),
     ('gram', 'Underlines where you type', ['Write as usual. When you pause, Inkfix underlines what could be better. Point at a line to see the suggestion, click to accept it, and undo it if you change your mind.'], 'A grammar suggestion under an underlined word', 'legend'),
     ('try', 'Go through a whole text', ['Paste an email or a report into <b>Try it</b>, step through the suggestions, apply the ones you like and leave the rest.', 'When a paragraph is finished, the Standard model can also offer a smoother version of all of it.'], 'The Try it page with a list of suggestions', ''),
     ('dict', 'Your words, your spelling', ['Choose US, British, Australian or Canadian spelling. Add names and terms of your own.', 'Switch on vocabulary for business, marketing, IT, HR and payroll, or customer service.'], 'The dictionary page', ''),
     ('general', 'Set it up your way', ['With an AI model installed, choose Everyday for clarity and flow or Formal for more structured writing, or turn rewriting off and keep corrections only.', 'Inkfix screens each AI suggestion for changes to details such as numbers, names and commitments.'], 'The General page of the settings', '')],
  legend=['Red: spelling', 'Yellow: grammar or word choice', 'Blue: the same thing in fewer words', 'Green: a clearer sentence', 'Purple bar in the margin: a rewrite of the whole paragraph'],
  three=[('Your text stays on your PC', 'Writing checks and generative AI run locally. No account is needed. Inkfix uses Windows accessibility interfaces to read the text near your cursor, or the text you select and right-click. <a href="privacy.html">Privacy statement</a>'),
         ('Fast without a graphics card', 'Both AI models run on the processor alone. Light answers sooner on an older PC, and a suitable graphics card makes both faster.'),
         ('Gives memory back', 'When you stop writing for a while, or a game starts, the AI model is unloaded. It loads again when you write.')])
T['zh'] = dict(
  lang='zh-Hans', other='index.html', otherLabel='EN', otherTitle='English', otherCode='en', hl='en', brand='Inkfix（落笔即改）',
  nav=[('功能', 'features'), ('配置要求', 'requirements'), ('两种 AI', 'models')], privacy=('隐私', 'privacy.zh.html'),
  h1='在 Windows 里边写边检查英文',
  lead='哪里有错，就在哪里画线，点一下即可改好。任何文字选中后点右键，也能随时检查。还可以选装轻量版或标准版 AI，把句子改得更清楚。全部在您自己的电脑上完成。',
  get='从 Microsoft Store 获取', hlq='zh-cn', facts='免费 · Windows 10（1809）或 Windows 11，64 位 · 不需要显卡 · 不需要注册账号',
  cta=('图', '播放', '暂停', '截图', '上一张', '下一张'),
  slides=[('spell', '鼠标移到下划线上，点一下即可改好', '拼错的单词下方显示正确拼写的卡片'),
          ('card', '选中文字点右键，查看纠错版和润色版', '右键检查给出的纠错版和润色版'),
          ('sent', '同样的意思，用更少的字', '一句话的精简写法'),
          ('para', '整段改写，先和原文比较再采用', '一段文字和建议的改写'),
          ('line', '绿色竖线表示这一段已经查完', '段落左侧的状态竖线')],
  ph='两种 AI，按您的电脑选',
  psub='都在您的电脑上运行，都经过我们的写作训练。首次启动时选一个，以后在设置里随时可以换。',
  plans=[('轻量版', '老电脑、小内存也能用 AI'), ('标准版', '找得更全，还能改整段')],
  rows=[('适合的电脑', '内存 8 GB 或以下，或处理器较旧', '内存大于 8 GB'),
        ('拼写和语法', '+', '+找出的错误更多'),
        ('单句润色', '+', '+'),
        ('整段改写', '-', '+'),
        ('段落检查进度线', '-', '+'),
        ('一条 AI 纠错，不用显卡', '约 0.8 秒', '约 1.6 秒'),
        ('下载大小', '0.8 GB', '3.4 GB'),
        ('工作时占用内存', '约 1.5 GB', '约 3 GB'),
        ('模型', 'Gemma 3 1B + 自训适配器', 'Gemma 4 E2B + 自训适配器')],
  yn=('有', '没有'), pnote='不确定选哪个？Inkfix 会按您的电脑推荐。两个都不装，基础的拼写和语法检查也能用。速度按 2018 年六核办公电脑的水平模拟实测。轻量版随 Microsoft Store 的下一次更新推出。',
  fh='功能', fsub='本页图片均为 Inkfix 的实际截图，使用示例文字。',
  f=[('menu', '选中，右键，检查', ['别人的来信、网页上的文字、以前的报告：选中它，点右键，再点菜单旁边的<b>“用 Inkfix 检查”</b>。', '一键替换选中的文字，或者复制结果。支持的 Windows 程序里都能这样用，关掉边写边检查也可以。'], '右键菜单旁边的“用 Inkfix 检查”按钮', ''),
     ('gram', '写到哪里，就在哪里画线', ['照常写英文，停笔片刻，需要留意的地方就会出现下划线。把鼠标移上去查看建议，点一下采纳，不满意可以撤销。'], '下划线单词下方的语法建议', 'legend'),
     ('try', '通读一整篇', ['把邮件或报告粘贴到<b>“试一试”</b>，逐条查看建议，只采用您认可的。', '一段写完后，标准版还可以给出整段更通顺的写法。'], '“试一试”页面和建议列表', ''),
     ('dict', '您的用词，您的拼写习惯', ['可选美式、英式、澳式和加拿大英语拼写，也可以加入自己的人名和专用词。', '按需打开商务、市场、信息技术、人力资源与薪酬、客户服务领域的术语表。'], '词典页面', ''),
     ('general', '按您的习惯设置', ['选装 AI 模型后，“日常”侧重清晰流畅，“正式”更注重句子结构，也可以关闭润色，只做纠错。', '每条 AI 建议都会先检查有没有改动数字、人名和承诺等细节。'], '设置的“常规”页面', '')],
  legend=['红色：拼写', '黄色：语法或用词', '蓝色：同样的意思，更少的字', '绿色：更清楚的句子', '左侧紫色竖条：整段改写'],
  three=[('文字留在您的电脑上', '写作检查和生成式 AI 都在本机运行，不需要注册账号。Inkfix 通过 Windows 辅助功能接口读取光标附近的文字，或您选中并点右键的文字。<a href="privacy.zh.html">隐私说明</a>'),
         ('没有显卡也很快', '两种 AI 模型都只用处理器就能运行。老电脑上轻量版反应更快；有合适的显卡，两种都会更快。'),
         ('用完让出内存', '一段时间不写字，或者打开游戏时，AI 模型会自动卸载，再写字时重新加载。')])
COL = ['#e5484d', '#e5a50a', '#2f80ed', '#22a06b', '#9787c3']
SIZE = {'try': (744, 652), 'dict': (744, 652), 'general': (744, 652)}
def pic(l, k, alt, cls='', lazy=True):
    w, h = SIZE.get(k, (960, 560))
    v = '?v=3' if k == 'general' else ''  # picture replaced on 2026-12-25
    return f'<img{cls} src="img/{l}-{k}.png{v}" alt="{alt}" width="{w}" height="{h}"' + (' loading="lazy">' if lazy else '>')
for l, f in (('en', 'index.html'), ('zh', 'index.zh.html')):
    t = T[l]; o = old[l]
    head = o[:o.index('</head>')]
    head = re.sub(r'(og:image" content="[^"]*/img/)[^"]*"', rf'\g<1>{l}-spell.png"', head)
    head = re.sub(r'href="site.css[^"]*"', 'href="site.css?v=5"', head)
    specs = re.search(r'<dl>.*?</dl>', o, re.S).group(0)
    note = re.search(r'<section class="note">.*?</section>', o, re.S).group(0)
    foot = re.search(r'<footer><div class="wrap">(.*?)</div></footer>', o, re.S).group(1)
    store = f'<p class="cta"><a class="store" href="https://apps.microsoft.com/detail/9P71VJVXMJC0?hl={t["hlq"]}">{t["get"]}</a></p>'
    c = t['cta']
    slides = '\n'.join(f'      <figure>{pic(l, k, alt, "", i > 1)}<figcaption>{cap}</figcaption></figure>' for i, (k, cap, alt) in enumerate(t['slides']))
    legend = '\n    <ul class="legend">\n' + '\n'.join(f'      <li><i{" class=" + chr(34) + "edge" + chr(34) if i == 4 else ""} style="background:{COL[i]}"></i>{x}</li>' for i, x in enumerate(t['legend'])) + '\n    </ul>'
    feats = '\n'.join(f'''<article class="feature{' flip' if i % 2 else ''}">
  <div>
    <h3>{h}</h3>
''' + '\n'.join(f'    <p>{p}</p>' for p in ps) + (legend if extra else '') + f'''
  </div>
  {pic(l, k, alt, ' class="shot low"' if k == 'gram' else ' class="shot"')}
</article>''' for i, (k, h, ps, alt, extra) in enumerate(t['f']))
    three = '\n'.join(f'  <div><h3>{h}</h3><p>{p}</p></div>' for h, p in t['three'])
    def cell(x):
        if x == '-': return f'<span class="no" role="img" aria-label="{t["yn"][1]}">&ndash;</span>'
        if x[0] == '+': return f'<span class="yes" role="img" aria-label="{t["yn"][0]}">&#10003;</span>' + (f' {x[1:]}' if x[1:] else '')
        return x
    plans = '\n'.join(f'    <tr><th scope="row">{h}</th><td>{cell(a)}</td><td>{cell(b)}</td></tr>' for h, a, b in t['rows'])
    heads = ''.join(f'<th scope="col"><b>{n}</b><span>{d}</span></th>' for n, d in t['plans'])
    nav = ''.join(f'<a class="sect" href="#{i}">{n}</a>' for n, i in t['nav']) + f'<a class="sect" href="{t["privacy"][1]}">{t["privacy"][0]}</a>'
    other = f'<a class="lang" href="{t["other"]}" hreflang="{t["hl"]}" data-lang="{t["otherCode"]}" title="{t["otherTitle"]}">{t["otherLabel"]}</a>'
    body = f'''</head>
<body{' class="zh"' if l == 'zh' else ''}>
<header class="bar"><nav class="top"><span class="brand"><img src="img/icon.png" alt="" width="28" height="28">{t['brand']}</span>{nav}{other}</nav></header>

<main class="wrap">
<section class="intro">
  <h1>{t['h1']}</h1>
  <p class="lead">{t['lead']}</p>
  {store}
  <p class="facts">{t['facts']}</p>
</section>

<div class="carousel" data-picture="{c[0]}" data-play="{c[1]}" data-pause="{c[2]}">
  <div class="track" tabindex="0" role="region" aria-label="{c[3]}">
{slides}
  </div>
  <button type="button" class="nav prev" aria-label="{c[4]}">&#8249;</button>
  <button type="button" class="nav next" aria-label="{c[5]}">&#8250;</button>
  <div class="controls"><div class="dots"></div><button type="button" class="toggle"></button></div>
</div>

<section class="plans" id="models">
  <h2>{t['ph']}</h2>
  <p class="sub">{t['psub']}</p>
  <table class="compare">
    <thead><tr><td></td>{heads}</tr></thead>
    <tbody>
{plans}
    </tbody>
  </table>
  <p class="sub">{t['pnote']}</p>
</section>

<section class="features" id="features">
<h2>{t['fh']}</h2>
<p class="sub">{t['fsub']}</p>
{feats}
</section>

<section class="pair">
{three}
</section>

<section class="specs" id="requirements">
  <h2>{t['nav'][1][0]}</h2>
  {specs}
  {store}
</section>

{note}
</main>

<footer><div class="wrap">{foot}</div></footer>
<script src="site.js?v=2"></script>
</body>
</html>
'''
    (root / f).write_text(head + body, encoding='utf8', newline='\n')
    print(f, len(head + body))
