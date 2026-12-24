import base64,asyncio,sys
from playwright.async_api import async_playwright
S=sys.argv[1]; OUT=sys.argv[2]
I='/usr/share/fonts/opentype/inter/'
def ff(n,p,w='400',fmt='truetype'):
    b=base64.b64encode(open(p,'rb').read()).decode()
    return f"@font-face{{font-family:'{n}';src:url(data:font/{'ttf' if fmt=='truetype' else 'otf'};base64,{b}) format('{fmt}');font-weight:{w}}}"
FONTS=ff('Anton',S+'/fonts/Anton.ttf')+ff('Oswald',S+'/fonts/Oswald.ttf','200 700')+''.join(ff('Inter',I+f,w,'opentype') for f,w in [('Inter-Regular.otf','400'),('Inter-Medium.otf','500'),('Inter-SemiBold.otf','600'),('Inter-Bold.otf','700')])
CSS=FONTS+"""
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden}
.s{width:1080px;height:1350px;position:relative;padding:150px 96px 0;font-family:Inter;display:flex;flex-direction:column}
.dark{background:radial-gradient(circle at 75% 10%,#262626 0%,#070707 75%);color:#fff}
.white{background:#fff;color:#555}
.white:before{content:'';position:absolute;top:0;left:0;right:0;height:12px;background:linear-gradient(90deg,#f7a823,#e3101a)}
.pill{position:absolute;top:100px;left:96px;border:3px solid #f7a823;color:#f7a823;border-radius:60px;padding:12px 30px;font-family:Oswald;font-weight:600;font-size:26px;letter-spacing:3px}
.main{flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:40px}
h1{font-family:Anton;font-weight:400;text-transform:uppercase;font-size:124px;line-height:1.1;letter-spacing:.5px}
.g{background:linear-gradient(90deg,#f7a823,#e3101a);-webkit-background-clip:text;background-clip:text;color:transparent}
.sub{font-size:38px;line-height:1.45;color:#e8e8e8;margin-top:40px}
.sub b{color:#fff}
h2{font-family:Oswald;font-weight:700;color:#e07a26;font-size:84px;line-height:1.15;margin-bottom:40px}
p{font-size:38px;line-height:1.5;margin-bottom:30px}
p b,li b{color:#1f1f1f;font-weight:700}
.box{background:#f4ece3;border-radius:28px;padding:40px 44px;font-size:38px;line-height:1.5;color:#333;margin:14px 0 34px}
.box .o{color:#e07a26;font-weight:700}
ol{list-style:none}
ol li{display:flex;gap:34px;align-items:flex-start;font-size:37px;line-height:1.45;margin-bottom:40px}
ol li .n{flex-shrink:0;width:60px;height:60px;background:#e07a26;color:#fff;border-radius:10px;font-family:Oswald;font-weight:700;font-size:34px;display:flex;align-items:center;justify-content:center;margin-top:-2px}
ul{list-style:none;margin-bottom:30px}
ul li{display:flex;gap:30px;align-items:flex-start;font-size:36px;line-height:1.45;padding:20px 0;border-bottom:2px solid #eee}
ul li .c{flex-shrink:0;width:42px;height:42px;background:#e07a26;border-radius:8px;margin-top:6px;display:flex;align-items:center;justify-content:center}
ul li .c:after{content:'';width:10px;height:20px;border:solid #fff;border-width:0 5px 5px 0;transform:rotate(45deg);margin-top:-5px}
.foot{position:absolute;left:96px;right:96px;bottom:70px;display:flex;justify-content:space-between;font-family:Oswald;font-weight:500;font-size:28px;color:#999;letter-spacing:.5px}
.dark .foot{color:#fff}
.btn{display:inline-block;align-self:flex-start;background:#e07a26;color:#fff;font-family:Oswald;font-weight:600;font-size:46px;padding:22px 42px;border-radius:16px;margin-top:56px}
.fine{font-size:25px;color:#9a9a9a;margin-top:44px}
"""
def page(cls,body,n,pill='',left='@rodrigolima.erp'):
    pl=f"<div class='pill'>{pill}</div>" if pill else ''
    return f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='s {cls}'>{pl}<div class='main'>{body}</div><div class='foot'><span>{left}</span><span>{n}</span></div></div></body></html>"
slides=[
page('dark',"<h1 style='line-height:1.3;font-size:112px'>Fabrica em<br>Manaus e<br>vende online?<br><span class='g'>Essa nota<br>chega em 2029.</span></h1><div class='sub'>Nota de Crédito <b>tipo 02</b>: o crédito presumido de IBS na Zona Franca de Manaus.</div>",'ARRASTE ›','NOTA NA PRÁTICA #14'),
page('white',"<h2>O caso</h2><p>Uma indústria com projeto aprovado na <b>Zona Franca de Manaus</b> fabrica bicicletas e vende no <b>site próprio</b> e nos <b>marketplaces</b>.</p><p>No fim do mês, ela soma os débitos de IBS, desconta os créditos e chega ao <b>saldo devedor</b>.</p><div class='box'>A lei dá um <span class='o'>crédito presumido</span> sobre esse saldo. Ele não vem de uma compra. É um <span class='o'>benefício da região.</span></div>",'2/6'),
page('white',"<h2>O que ela faz</h2><ol><li><span class='n'>1</span><span>Registra o crédito presumido de <b>IBS</b> da indústria incentivada.</span></li><li><span class='n'>2</span><span>O cálculo parte do <b>saldo devedor do período</b>, e não de cada venda.</span></li><li><span class='n'>3</span><span><b>Não aponta</b> para outra nota. O campo de nota referenciada fica vazio.</span></li><li><span class='n'>4</span><span>Só pode ser usada <b>a partir de janeiro de&nbsp;2029</b>.</span></li></ol>",'3/6'),
page('white',"<h2>A conta</h2><p>O percentual muda com o <b>tipo de produto</b>. Os principais:</p><ul><li><span class='c'></span><span>Bens de consumo final: <b>55%</b></span></li><li><span class='c'></span><span>Bens de capital: <b>75%</b></span></li><li><span class='c'></span><span>Bens intermediários: <b>90,25%</b></span></li></ul><div class='box'>Exemplo: saldo devedor de R$&nbsp;10.000 só com bens de consumo final. Crédito de <span class='o'>R$&nbsp;5.500.</span> Ficam R$&nbsp;4.500 a pagar.</div>",'4/6'),
page('white',"<h2>O que o seu sistema<br>precisa ter</h2><ul><li><span class='c'></span><span>Produto <b>classificado por tipo</b>: consumo, capital ou intermediário</span></li><li><span class='c'></span><span>Produção própria <b>separada da revenda</b> no cadastro</span></li><li><span class='c'></span><span><b>Apuração fechada</b> antes de emitir a nota</span></li></ul><div class='box'>Só revende produto feito em Manaus? Esse crédito <span class='o'>é da indústria,</span> não da loja.</div>",'5/6'),
page('dark',"<h1 style='line-height:1.25;font-size:96px'>2029 parece<br>longe.<br><span class='g'>O cadastro<br>começa antes.</span></h1><div class='sub'>Manda para quem cuida do fiscal de uma indústria em Manaus. <b>Siga para ver mais Reforma na prática.</b></div><div class='btn'>@rodrigolima.erp</div><div class='fine'>Regulamentação em andamento. Valide sempre com o seu contador.</div>",'6/6','SALVE ESTE POST','Reforma Tributária na prática'),
]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome');pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate(slides,1):
            await pg.set_content(h);await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(300)
            ov=await pg.evaluate("(()=>{const m=document.querySelector('.main'),f=document.querySelector('.foot');const r=[...m.querySelectorAll('*')].reduce((a,e)=>Math.max(a,e.getBoundingClientRect().bottom),0);return [Math.round(r),Math.round(f.getBoundingClientRect().top),Math.round(m.getBoundingClientRect().top)]})()")
            print(i,ov)
            await pg.screenshot(path=f'{OUT}_{i:02d}.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
