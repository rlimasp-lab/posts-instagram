import sys,asyncio,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import manchete as m
N=7; L='REFORMA TRIBUTÁRIA'
S=[
m.page('dark','19.12.2026',"""<h1>Você pode ter ganhado <mark>59 dias.</mark></h1><p>E a maioria das empresas vai jogar esse prazo fora. <b>Arrasta.</b></p>""",ghost='59',label=L),
m.page('paper',f'2 / {N}',"""<div class='stamp nostrike'>PROPOSTA</div><h2>Primeiro: ainda é <mark>talvez.</mark></h2><p>O governo propôs ao STF levar a cobrança da CBS, do IBS e do Imposto Seletivo para <b>1º de março de 2027.</b></p><p>Até o STF aceitar, <b>vale 1º de janeiro.</b></p>""",src='Fonte: nota conjunta do Ministério da Fazenda, AGU e Comitê Gestor do IBS, 19/12/2026.',mid=True,label=L),
m.page('dark2',f'3 / {N}',"""<h2>O erro que eu mais vou ver em janeiro:</h2><h1 style='font-size:120px;margin-top:30px'>"Adiou, <mark>relaxa.</mark>"</h1><p>Projeto parado, cadastro sem revisão, nota nunca testada. E março chega do mesmo jeito.</p>""",mid=True,label=L),
m.page('fire',f'4 / {N}',"""<h1 style='font-size:136px'>59 dias de teste valem mais que <mark>59 dias de folga.</mark></h1>""",ghost='59',label=L),
m.page('dark2',f'5 / {N}',"""<h2>Dois jeitos de usar <mark>esse prazo.</mark></h2><div class='cols'>
<div class='col a'><div class='l'>Quem relaxa</div><div class='i'>Descobre o erro em março</div><div class='i'>Na nota real, com cliente esperando</div></div>
<div class='col b'><div class='l'>Quem testa</div><div class='i'>Descobre o erro em janeiro</div><div class='i'>No teste, com tempo para corrigir</div></div></div>""",mid=True,label=L),
m.page('paper',f'6 / {N}',"""<h2 style='font-size:84px'>O que testar nos <mark>59 dias.</mark></h2><div style='margin-top:30px'>
<div class='li'><div class='n'>01</div><div><b>Venda</b> com CBS e IBS destacados na nota</div></div>
<div class='li'><div class='n'>02</div><div><b>Devolução</b> e nota de crédito ligada à venda</div></div>
<div class='li'><div class='n'>03</div><div><b>Transferência</b> entre filial, depósito e Full</div></div>
<div class='li'><div class='n'>04</div><div><b>Integração</b> com loja e marketplaces</div></div>
<div class='li'><div class='n'>05</div><div><b>Crédito</b> das compras entrando na apuração</div></div></div>""",mid=True,label=L),
m.page('dark',f'7 / {N}',"""<h1 style='font-size:120px'>Quer o checklist <mark>completo?</mark></h1><p>Me chama no direct com a palavra <b>TESTE</b> que eu te mando a lista que uso nos projetos.</p><div class='cta'>Direct: TESTE</div>""",src='Regulamentação em andamento. Valide sempre com o seu contador.',footr='Salve e compartilhe',ghost='59',label=L),
]
asyncio.run(m.render(S,sys.argv[1]))
