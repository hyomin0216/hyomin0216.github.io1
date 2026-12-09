"""로딩 윤곽(스켈레톤) 화면 마크업. 메인 / 블로그 목록 / 블로그 글 세 가지."""

def s(w=None, h=None, extra='', cls=''):
    st = []
    if w: st.append(f'width:{w}')
    if h: st.append(f'height:{h}')
    if extra: st.append(extra)
    style = f' style="{";".join(st)}"' if st else ''
    return f'<i class="sk {cls}"{style}></i>'

def line(w, h='14px', mt='0'):
    return s(w, h, f'margin-top:{mt}', 'sk-line')

HEADER = ('<div class="sk-hd"><div class="sk-hd-in">' + s(cls='sk-logo') +
          '<div class="sk-nav">' + ''.join(s(w) for w in ('36px', '78px', '58px', '86px', '40px')) + '</div>' +
          '<div style="display:flex;gap:8px">' + s(cls='sk-ask') +
          '<i class="sk sk-burger" style="display:none;width:44px;height:44px;border-radius:12px"></i></div></div></div>')

def main():
    left = ('<div class="sk-col">' +
            s('64%', cls='sk-h1') + s('82%', cls='sk-h1') + s('74%', cls='sk-h1') +
            line('92%', '15px', '18px') + line('70%', '15px', '12px') +
            '<div class="sk-btns">' + s() + s() + '</div>' +
            '<div class="sk-stats">' + ''.join('<div class="sk-box">' + line('62%', '22px') + line('80%', '11px', '12px') + '</div>' for _ in range(3)) + '</div>' +
            line('210px', '11px', '24px') + '</div>')
    rows = ''
    for label, n in (('70px', 4), ('40px', 3), ('86px', 3)):
        rows += line(label, '10px', '18px') + ''.join('<div class="sk-row">' + s() + line(f'{90 + (i * 23) % 50}px', '13px') + '</div>' for i in range(n))
    mock = ('<div class="sk-box sk-mock"><div class="sk-mock-top">' + s(cls='sk-ava') +
            '<div class="sk-col" style="flex:1;gap:8px">' + line('46%', '14px') + line('30%', '10px') + '</div>' +
            s('92px', '28px', cls='sk-pill') + '</div>' + s(cls='sk-bar') + rows + '</div>')
    return HEADER + f'<div class="sk-wrap sk-main">{left}{mock}</div>'

def blog_list():
    cats = ''.join(s(w) for w in ('56px', '112px', '76px', '118px', '66px', '92px', '78px', '90px'))
    feat = ('<div class="sk-box sk-feat">' + s(cls='sk-feat-vis') +
            '<div class="sk-col">' + '<div style="display:flex;gap:8px">' + s('82px', '22px') + s('62px', '22px') + s('70px', '22px') + '</div>' +
            line('88%', '24px', '22px') + line('96%', '13px', '22px') + line('72%', '13px', '10px') +
            line('100%', '1px', '24px') + '</div></div>')
    card = ('<div class="sk-box">' + s('96px', '22px') + line('86%', '16px', '18px') + line('60%', '16px', '10px') +
            line('100%', '12px', '18px') + line('92%', '12px', '8px') + line('70%', '12px', '8px') + '</div>')
    body = ('<div class="sk-wrap sk-list">' + line('68px', '12px') + line('min(470px,80%)', '48px', '28px') +
            line('min(640px,94%)', '15px', '22px') + line('min(300px,60%)', '15px', '12px') +
            s(cls='sk-search') + f'<div class="sk-cats">{cats}</div>' + feat +
            f'<div class="sk-grid">{card * 3}</div></div>')
    return HEADER + body

def blog_post():
    paras = ''.join(line(w, '14px', mt) for w, mt in (('96%', '28px'), ('88%', '12px'), ('64%', '12px'), ('80%', '26px')))
    tldr = '<div class="sk-box sk-tldr">' + line('80px', '15px') + ''.join(line(w, '13px', '18px') for w in ('86%', '94%', '78%', '90%')) + '</div>'
    main = ('<div class="sk-post-main">' + line('180px', '12px') + s('100px', '24px', 'margin-top:24px') +
            line('96%', '44px', '18px') + line('56%', '44px', '14px') +
            line('98%', '16px', '22px') + line('62%', '16px', '12px') + line('210px', '12px', '22px') +
            line('100%', '1px', '24px') + tldr + paras + '</div>')
    toc = ('<div class="sk-toc-col"><div class="sk-box sk-toc">' + line('70px', '11px') +
           ''.join(line(w, '13px', '24px') for w in ('92%', '74%', '80%', '70%', '84%', '90%', '78%', '50%')) + '</div>' +
           '<div class="sk-box sk-toc2">' + line('60%', '15px') + line('90%', '12px', '16px') + line('50%', '12px', '8px') +
           s('100%', '44px', 'margin-top:18px;border-radius:12px') + '</div></div>')
    return HEADER + f'<div class="sk-wrap sk-post">{main}{toc}</div>'
