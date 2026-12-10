import sys,asyncio,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import manchete as m
m.HANDLE=sys.argv[2] if len(sys.argv)>2 else '@rodrigolima.erp'
N=7
S=[
m.page('dark','01.01.2027',"""<h1>Ninguém<br>adiou a <mark>CBS.</mark></h1><p>Muita empresa apostou que a data ia mudar. Não mudou. <b>Faltam três semanas.</b></p>""",ghost='01'),
m.page('paper',f'2 / {N}',"""<div class='stamp'>ADIADO</div><h2>O pedido foi feito. A resposta foi <mark>não.</mark></h2><p>Entidades de vários setores pediram mais tempo para adaptar os sistemas. A Fazenda e a Receita Federal mantiveram o início da cobrança em <b>1º de janeiro de 2027.</b></p>""",src='Fonte: APET, InvestNews e BP Money, novembro e dezembro de 2026.',mid=True),
m.page('dark2',f'3 / {N}',"""<h2>O que <mark>pode</mark> mudar e o que não muda.</h2><div class='cols'>
<div class='col a'><div class='l'>Pode ganhar prazo</div><div class='i'>Aplicação de multas</div><div class='i'>Entrega de declarações</div></div>
<div class='col b'><div class='l'>Não muda</div><div class='i'>Início da cobrança da CBS</div><div class='d'>01.01.27</div></div></div>
<p>Prazo maior para multa <b>não é prazo maior para emitir a nota certa.</b></p>""",src='Fonte: declarações do ministro da Fazenda, dezembro de 2026.',mid=True),
m.page('fire',f'4 / {N}',"""<h1>A lei muda em <mark>um dia.</mark><br>O seu ERP, não.</h1><p>Cadastro, regra fiscal, teste e validação com o contador levam <b>semanas, não horas.</b></p>""",ghost='1'),
m.page('paper',f'5 / {N}',"""<h2 style='font-size:84px'>O que precisa estar pronto <mark>antes</mark> da virada.</h2><div style='margin-top:30px'>
<div class='li'><div class='n'>01</div><div><b>Classificação tributária</b> revisada em cada item</div></div>
<div class='li'><div class='n'>02</div><div><b>Regras de imposto</b> com a CBS no lugar de PIS e Cofins</div></div>
<div class='li'><div class='n'>03</div><div><b>Nota fiscal</b> testada com os novos campos</div></div>
<div class='li'><div class='n'>04</div><div><b>Integrações</b> de loja, marketplace e banco conferidas</div></div>
<div class='li'><div class='n'>05</div><div><b>Controle de créditos</b> desde a primeira compra do ano</div></div></div>""",mid=True),
m.page('dark2',f'6 / {N}',"""<h2>Quem deixa para janeiro descobre o erro <mark>na nota emitida.</mark></h2><p>E nota errada vira retrabalho: cancelamento, nota de ajuste, crédito perdido e cliente esperando.</p><p><b>O teste custa menos em dezembro.</b></p>""",mid=True,ghost='?'),
m.page('dark',f'7 / {N}',"""<h1>2027 não espera o seu <mark>ERP.</mark></h1><p>Usa <b>SAP Business One</b>? O momento de avaliar os impactos é agora.</p><div class='cta'>Salve e mande para o seu fiscal</div>""",src='Regulamentação em andamento. Valide sempre com o seu contador.',footr='Reforma Tributária na prática',ghost='27'),
]
asyncio.run(m.render(S,sys.argv[1]))
