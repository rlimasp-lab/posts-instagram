import sys,asyncio,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import make
N=7
def P(i,cls,body,src='',right=None,footr='arraste ›'): return make.page(cls,'PLANTÃO · REFORMA' if i==1 else 'PLANTÃO',right or f'{i} / {N}',body,footr,src)
F='Fonte: decisão do ministro Dias Toffoli (STF), 21/12/2026, via InfoMoney e Times Brasil.'
S=[
P(1,'dark',"""<div class='tag'>Atualização · 21 de dezembro</div><h1>O STF homologou: a CBS fica para <em>março.</em></h1><p>O ministro Dias Toffoli validou hoje o acordo que adia a cobrança para <b>1º de março de 2027.</b></p>""",right='CBS 2027'),
P(2,'cream',"""<h2>O que foi <em>decidido.</em></h2>
<div class='num'><div class='n'>1</div><div class='t'><b>Acordo homologado</b>Com efeito imediato e alcance nacional.</div></div>
<div class='num'><div class='n'>2</div><div class='t'><b>Vale para três tributos</b>CBS, novas alíquotas do IBS e Imposto Seletivo.</div></div>
<div class='num'><div class='n'>3</div><div class='t'><b>Data improrrogável</b>O ministro fixou março como data final, sem novo adiamento.</div></div>""",src=F),
P(3,'cream',"""<h2>Quatro dias que <em>mudaram o calendário.</em></h2><div class='rows'>
<div class='row'><div class='k'>18/12</div><div class='v'><b>STF mantém janeiro</b>Plenário confirma o calendário original</div></div>
<div class='row'><div class='k'>19/12</div><div class='v'><b>Governo propõe acordo</b>Com estados e setor produtivo</div></div>
<div class='row'><div class='k' style='color:#e07a26'>21/12</div><div class='v'><b>Toffoli homologa</b>A cobrança vai para 1º de março</div></div></div>""",src=F),
P(4,'grad',"""<div class='big' style='font-size:200px'>01.03.27</div><h2 style='font-size:64px;margin-top:50px'>é a nova data. E o ministro deixou claro: não haverá nova prorrogação.</h2>""",src=F),
P(5,'dark',"""<h2>O que muda <em>na prática.</em></h2><div class='rows'>
<div class='row'><div class='k'>Jan e fev</div><div class='v'><b>Período de testes</b>PIS, Cofins e IPI seguem sendo cobrados</div></div>
<div class='row'><div class='k'>1º de março</div><div class='v'><b>Começa a cobrança</b>CBS, IBS e Imposto Seletivo</div></div></div>
<p>A decisão ainda passa pelo <b>plenário do STF</b>, em sessão extraordinária.</p>""",src=F),
P(6,'cream',"""<h2>59 dias. <em>Agora é certo.</em></h2>
<div class='num'><div class='n'>1</div><div class='t'><b>Teste com volume real</b>Venda, devolução, transferência e integração com os canais.</div></div>
<div class='num'><div class='n'>2</div><div class='t'><b>Corrija em janeiro</b>Cadastro e regra fiscal ajustados antes de valer.</div></div>
<div class='num'><div class='n'>3</div><div class='t'><b>Refaça o cronograma</b>Com a virada em março, sem tirar o pé.</div></div>"""),
P(7,'dark',"""<h1 style='font-size:110px'>Ganhou prazo. <em>Não ganhou folga.</em></h1><p>Quem testar em janeiro e fevereiro chega em março sem susto. <b>Salve e mande para quem cuida do fiscal.</b></p><div class='handle'>Siga @rodrigolima.erp</div>""",src='Regulamentação em andamento. Valide sempre com o seu contador.',footr='Plantão Reforma'),
]
asyncio.run(make.render(S,sys.argv[1]))
