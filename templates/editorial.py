import base64, asyncio, sys
from playwright.async_api import async_playwright
F='/usr/share/fonts/truetype/google-fonts/'
def ff(name,path,weight='400',style='normal'):
    b=base64.b64encode(open(path,'rb').read()).decode()
    return f"@font-face{{font-family:'{name}';src:url(data:font/ttf;base64,{b});font-weight:{weight};font-style:{style}}}"
FONTS=''.join([ff('DMSD','/home/claude/fonts/DMSerifDisplay-Regular.ttf'),ff('DMSD','/home/claude/fonts/DMSerifDisplay-Italic.ttf',style='italic'),
 ff('PopX',F+'Poppins-Regular.ttf'),ff('PopX',F+'Poppins-Medium.ttf','500'),ff('PopX',F+'Poppins-Bold.ttf','600')])
CSS=FONTS+"""
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden}
.s{width:1080px;height:1350px;padding:70px 90px;position:relative;font-family:PopX;color:#1a1a1a;display:flex;flex-direction:column}
.cream{background:#f2ebe1}.dark{background:#151515;color:#f2ebe1}
.grad{background:linear-gradient(160deg,#fcac23 0%,#f07a1e 45%,#e3301a 100%);color:#151515}
.top{display:flex;justify-content:space-between;font-weight:600;font-size:22px;letter-spacing:3.5px;text-transform:uppercase;padding-bottom:18px;border-bottom:2px solid currentColor}
.dark .top{border-color:#f2ebe1}
.main{flex:1;display:flex;flex-direction:column;justify-content:center}
.foot{display:flex;justify-content:space-between;font-size:24px}
h1{font-family:DMSD;font-weight:400;font-size:112px;line-height:1.02;letter-spacing:-1px}
h2{font-family:DMSD;font-weight:400;font-size:84px;line-height:1.05;letter-spacing:-.5px}
em{font-style:italic;color:#e07a26}.dark em{color:#fbb03b}.grad em{color:#151515}
.tag{display:inline-block;background:#151515;color:#f2ebe1;font-weight:600;font-size:23px;letter-spacing:3px;padding:12px 22px;margin-bottom:44px;text-transform:uppercase;align-self:flex-start}
.dark .tag{background:#fbb03b;color:#151515}
p{font-size:36px;line-height:1.5;margin-top:36px;color:#3a3a3a}.dark p{color:#d9d2c8}.grad p{color:#1f1f1f}
b{font-weight:600;color:#151515}.dark b{color:#fff}
.big{font-family:DMSD;font-size:190px;line-height:.95;letter-spacing:-3px}
.rows{margin-top:40px}
.row{display:flex;gap:40px;padding:30px 0;border-top:1.5px solid #d4cabd;align-items:baseline}
.dark .row{border-color:#3a3a3a}
.row .k{font-family:DMSD;font-size:60px;width:300px;flex-shrink:0;color:#151515}
.dark .row .k{color:#fbb03b}
.row .v{font-size:31px;line-height:1.45;color:#3a3a3a}.dark .row .v{color:#d9d2c8}
.row .v b{display:block;font-size:32px}
.num{display:flex;gap:34px;margin-top:44px}
.num .n{font-family:DMSD;font-size:76px;color:#e07a26;width:46px;line-height:.9}
.dark .num .n{color:#fbb03b}
.num .t{font-size:32px;line-height:1.45;color:#3a3a3a}.dark .num .t{color:#d9d2c8}
.num .t b{display:block;font-size:34px}
.note{font-size:20px;color:#6b6258;margin-bottom:14px}
.src{font-size:19px;opacity:.65;margin-bottom:16px}
.handle{display:inline-block;margin-top:56px;font-weight:600;font-size:34px;border-bottom:3px solid #e07a26;padding-bottom:6px;align-self:flex-start}
"""
HANDLE='@rodrigolima.erp'
def page(cls,left,right,body,footr='arraste ›',src=''):
    return f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='s {cls}'><div class='top'><span>{left}</span><span>{right}</span></div><div class='main'>{body}</div>{"<div class=src>"+src+"</div>" if src else ''}<div class='foot'><span>{HANDLE}</span><span>{footr}</span></div></div></body></html>"
async def render(slides,prefix):
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate(slides,1):
            await pg.set_content(h); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{prefix}_{i:02d}.jpg',type='jpeg',quality=92)
        await b.close()
