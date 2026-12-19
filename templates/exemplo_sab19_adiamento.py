import sys,asyncio,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import make
N=7; S='PLANTÃO · REFORMA'
def P(i,cls,body,src='',right=None,footr='arraste ›'): return make.page(cls,S if i==1 else 'PLANTÃO',right or f'{i} / {N}',body,footr,src)
F='Fonte: nota conjunta do Ministério da Fazenda, AGU e Comitê Gestor do IBS, 19/12/2026.'
slides=[
P(1,'dark',"""<div class='tag'>Urgente · 19 de dezembro</div><h1>A CBS pode começar em <em>março.</em></h1><p>O governo propôs ao STF adiar a cobrança. <b>Mas, por enquanto, nada mudou.</b></p>""",right='CBS 2027'),
P(2,'cream',"""<h2>O que aconteceu <em>neste sábado.</em></h2>
<div class='num'><div class='n'>1</div><div class='t'><b>Sexta, 18/12</b>O STF manteve o início da reforma em 1º de janeiro de 2027.</div></div>
<div class='num'><div class='n'>2</div><div class='t'><b>Sábado, 19/12</b>Fazenda, AGU e Comitê Gestor do IBS propuseram ao STF um acordo para estender os testes até 1º de março.</div></div>""",src=F),
P(3,'cream',"""<h2>Duas datas. <em>Só uma vale hoje.</em></h2><div class='rows'>
<div class='row'><div class='k'>01.01.27</div><div class='v'><b>Data em vigor</b>É a que vale até o STF decidir</div></div>
<div class='row'><div class='k' style='color:#e07a26'>01.03.27</div><div class='v'><b>Data proposta</b>Só passa a valer se o STF aceitar o acordo</div></div></div>""",src=F),
P(4,'grad',"""<div class='big'>Ainda</div><div class='big' style='margin-top:-20px'>vale janeiro.</div><h2 style='font-size:60px;margin-top:50px'>Até o STF aceitar o acordo, o calendário original continua de pé.</h2>""",src=F),
P(5,'dark',"""<h2>Se o STF <em>aceitar:</em></h2><div class='rows'>
<div class='row'><div class='k'>Jan e fev</div><div class='v'><b>Viram período de testes</b>PIS, Cofins e IPI seguem sendo cobrados</div></div>
<div class='row'><div class='k'>1º de março</div><div class='v'><b>Começa a cobrança plena</b>CBS, IBS e Imposto Seletivo</div></div></div>
<p>O governo também disse que, em 2027, vai <b>priorizar orientação</b> e a correção de inconsistências.</p>""",src=F),
P(6,'cream',"""<h2>Dois meses a mais <em>não são dois meses de folga.</em></h2>
<div class='num'><div class='n'>1</div><div class='t'><b>Mantenha o plano para 1º de janeiro</b>É a data que vale até agora.</div></div>
<div class='num'><div class='n'>2</div><div class='t'><b>Use janeiro e fevereiro para testar</b>Nota com volume real, devolução, transferência.</div></div>
<div class='num'><div class='n'>3</div><div class='t'><b>Acompanhe a decisão do STF</b>E ajuste o cronograma só quando ela sair.</div></div>"""),
P(7,'dark',"""<h1 style='font-size:100px'>Prazo novo não é <em>motivo para parar.</em></h1><p>Quem aproveitar a folga para testar chega em março sem susto. <b>Salve e mande para quem cuida do fiscal.</b></p><div class='handle'>Siga @rodrigolima.erp</div>""",src='Regulamentação em andamento. Valide sempre com o seu contador.',footr='Plantão Reforma'),
]
asyncio.run(make.render(slides,sys.argv[1]))
