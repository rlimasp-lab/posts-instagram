"""Estilo MANCHETE: capa de impacto, titulo condensado em caixa alta, palavra marcada em laranja,
numero fantasma gigante, brilho quente e granulado. Alterna com o estilo EDITORIAL (editorial.py)."""
import base64, asyncio, sys
from playwright.async_api import async_playwright
def ff(name,path,weight='400'):
    b=base64.b64encode(open(path,'rb').read()).decode()
    return f"@font-face{{font-family:'{name}';src:url(data:font/ttf;base64,{b});font-weight:{weight}}}"
I='/usr/share/fonts/opentype/inter/'
FONTS=ff('AntX','/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf')+ff('IntX',I+'Inter-Regular.otf')+ff('IntX',I+'Inter-SemiBold.otf','600')+ff('IntX',I+'Inter-ExtraBold.otf','800')
NOISE="url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/><feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .55 0'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>\")"
CSS=FONTS+"""
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden}
.s{width:1080px;height:1350px;padding:80px 84px 70px;position:relative;font-family:IntX;display:flex;flex-direction:column;overflow:hidden}
.s:after{content:'';position:absolute;inset:0;background:"""+NOISE+""";opacity:.13;mix-blend-mode:overlay;pointer-events:none}
.dark{color:#f4efe8;background:radial-gradient(120% 70% at 85% 105%,#e3301a 0%,#b3400f 22%,rgba(60,22,8,.9) 48%,#0c0c0c 75%),#0c0c0c}
.dark2{color:#f4efe8;background:radial-gradient(90% 60% at 0% 0%,#3a1a0a 0%,#0c0c0c 60%),#0c0c0c}
.paper{color:#141414;background:linear-gradient(170deg,#f6f1e9 0%,#eadfce 100%)}
.fire{color:#141414;background:linear-gradient(155deg,#fdb62b 0%,#f47a1c 50%,#de2a17 100%)}
.top{display:flex;justify-content:space-between;align-items:center;font-weight:800;font-size:21px;letter-spacing:3px;text-transform:uppercase;z-index:2}
.dot{display:inline-block;width:14px;height:14px;border-radius:50%;background:#e3301a;margin-right:14px;box-shadow:0 0 0 6px rgba(227,48,26,.25)}
.fire .dot{background:#141414;box-shadow:0 0 0 6px rgba(20,20,20,.2)}
.main{flex:1;display:flex;flex-direction:column;justify-content:flex-end;z-index:2;padding-bottom:36px}
.main.mid{justify-content:center}
.foot{display:flex;justify-content:space-between;font-size:23px;font-weight:600;z-index:2;opacity:.85}
h1,h2{font-family:AntX;font-weight:400;text-transform:uppercase;letter-spacing:.5px}
h1{font-size:150px;line-height:1.2}
h2{font-size:100px;line-height:1.22}
mark{background:linear-gradient(transparent 14%,#f47a1c 14%,#f47a1c 90%,transparent 90%);color:#0c0c0c;padding:0 16px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.paper mark{background:linear-gradient(transparent 14%,#141414 14%,#141414 90%,transparent 90%);color:#fdb62b}.fire mark{background:linear-gradient(transparent 14%,#141414 14%,#141414 90%,transparent 90%);color:#fff}
p{font-size:37px;line-height:1.45;margin-top:34px;max-width:880px;opacity:.92}
b{font-weight:800}
.ghost{position:absolute;font-family:AntX;font-size:620px;line-height:.8;right:-40px;top:90px;color:transparent;-webkit-text-stroke:3px rgba(244,239,232,.16);letter-spacing:-6px;z-index:1}
.paper .ghost{-webkit-text-stroke:3px rgba(20,20,20,.1)}.fire .ghost{-webkit-text-stroke:3px rgba(20,20,20,.12)}
.stamp{display:inline-block;align-self:flex-start;font-family:AntX;font-size:92px;letter-spacing:6px;color:#de2a17;border:8px solid #de2a17;padding:6px 34px 0;transform:rotate(-7deg);position:relative;margin-bottom:60px;opacity:.9}
.stamp:after{content:'';position:absolute;left:-30px;right:-30px;top:50%;height:12px;background:#141414;transform:rotate(4deg)}
.stamp.nostrike:after{display:none}
.cols{display:flex;gap:28px;margin-top:44px}
.col{flex:1;padding:34px 32px;border-radius:6px}
.col.a{border:2px solid rgba(244,239,232,.3)}
.col.b{background:#f47a1c;color:#0c0c0c}
.col .l{font-weight:800;font-size:20px;letter-spacing:3px;text-transform:uppercase;margin-bottom:22px}
.col .i{font-size:31px;line-height:1.35;padding:14px 0;border-top:1.5px solid currentColor;font-weight:600}
.col .d{font-family:AntX;font-size:108px;line-height:1;margin-top:6px}
.li{display:flex;gap:28px;align-items:baseline;padding:22px 0;border-top:2px solid rgba(20,20,20,.18);font-size:33px;line-height:1.35}
.li .n{font-family:AntX;font-size:54px;color:#de2a17;width:64px;flex-shrink:0}
.src{font-size:19px;opacity:.6;margin-bottom:14px;z-index:2}
.cta{align-self:flex-start;margin-top:44px;background:#f4efe8;color:#0c0c0c;font-weight:800;font-size:30px;padding:18px 30px;border-radius:4px}
"""
HANDLE='@rodrigolima.erp'
def page(cls,right,body,src='',mid=False,footr='arraste ›',ghost='',label='REFORMA TRIBUTÁRIA'):
    return f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='s {cls}'>{'<div class=ghost>'+ghost+'</div>' if ghost else ''}<div class='top'><span><i class='dot'></i>{label}</span><span>{right}</span></div><div class='main{' mid' if mid else ''}'>{body}</div>{'<div class=src>'+src+'</div>' if src else ''}<div class='foot'><span>{HANDLE}</span><span>{footr}</span></div></div></body></html>"
async def render(slides,prefix):
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate(slides,1):
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{prefix}_{i:02d}.jpg',type='jpeg',quality=92)
        await b.close()
