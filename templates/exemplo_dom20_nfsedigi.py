import sys,asyncio,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import editorial as e
N=7; L='NFS-e Nacional'
EXTRA="""<style>
.tix{display:grid;grid-template-columns:repeat(12,1fr);gap:10px;margin-top:50px}
.tix i{display:block;height:34px;border:2px solid #fbb03b;border-radius:3px;opacity:.85}
.book{margin-top:50px;border:3px solid #151515;border-radius:8px;padding:26px 30px;background:#fff8ee;max-width:640px}
.book .h{font-weight:600;font-size:20px;letter-spacing:3px;text-transform:uppercase;margin-bottom:14px}
.book .r{display:flex;justify-content:space-between;font-size:24px;padding:9px 0;border-top:1.5px dashed #cbbfae;color:#3a3a3a}
.book .r span:last-child{color:#2f8a4a;font-weight:600}
</style>"""
def pg(*a,**k): return e.page(*a,**k).replace('</head>',EXTRA+'</head>')
tix="<div class='tix'>"+"<i></i>"*48+"</div>"
book="<div class='book'><div class='h'>1 documento</div>"+"".join(f"<div class='r'><span>Operação {i}</span><span>conferida ✓</span></div>" for i in range(1,6))+"<div class='r'><span>…e muitas outras</span><span>✓</span></div></div>"
S=[
pg('grad',L,'20.12.2026',"""<div class='tag'>Novidade</div><h1>Existe uma nota fiscal <em>nova.</em></h1><p>E ela é mais simples do que parece. <b>Arrasta.</b></p>"""),
pg('cream',L,f'2 / {N}',"""<h2>Primeiro: o que é uma <em>nota?</em></h2><p>Quando alguém presta um serviço, emite uma nota. É o recibo que avisa o governo: <b>"fiz um trabalho e cobrei tanto."</b></p>"""),
pg('dark',L,f'3 / {N}',"""<h2>Agora imagine um app de <em>filmes e séries.</em></h2><p>Milhões de pessoas dando play o tempo todo. Um recibo para cada uma seria como escrever um bilhete para cada pessoa que entra no parque.</p>"""+tix),
pg('cream',L,f'4 / {N}',"""<div class='tag'>A solução</div><h2>Nasceu a <em>NFS-e Digi.</em></h2><p>Em vez de um bilhete por vez, a plataforma manda <b>um documento com várias operações juntas.</b> E cada uma continua sendo conferida separadamente.</p>"""+book),
pg('dark',L,f'5 / {N}',"""<h2>E por que <em>agora?</em></h2><p>Com a Reforma Tributária chegam impostos novos: o <b>IBS</b> e a <b>CBS</b>.</p><p>Essa nota já nasce levando as informações deles.</p>"""),
pg('cream',L,f'6 / {N}',"""<h2>O que já se <em>sabe.</em></h2><div class='rows'>
<div class='row'><div class='k'>Quem</div><div class='v'><b>Primeiro, o streaming.</b>Outras plataformas entram depois.</div></div>
<div class='row'><div class='k'>Modelo</div><div class='v'><b>Versão inicial.</b>O layout ainda vai mudar.</div></div>
<div class='row'><div class='k'>Quando</div><div class='v'><b>Ainda sem data.</b>O cronograma vai ser divulgado no Portal da NFS-e.</div></div></div>""",src='Fonte: Nota Técnica nº 011/2026, Portal Nacional da NFS-e, 18/12/2026.'),
pg('grad',L,f'7 / {N}',"""<h1>Ainda não tem data. <em>Mas vai ter.</em></h1><p>Salve este post para consultar quando o cronograma sair.</p><div class='handle'>Salve para depois</div>""",src='Regulamentação em andamento. Valide sempre com o seu contador.',footr='Salve e compartilhe'),
]
asyncio.run(e.render(S,sys.argv[1]))
