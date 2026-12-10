import sys,asyncio,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import make; from make import *
make.HANDLE=sys.argv[2] if len(sys.argv)>2 else '@rodrigolima.erp'
N=8; SER='REFORMA TRIBUTÁRIA NA PRÁTICA'
def P(i,cls,body,src='',right=None,footr='arraste ›'):
    return make.page(cls,SER if i==1 else 'CBS 2027',right or f'{i} / {N}',body,footr,src)
S=[
P(1,'dark',"""<div class='tag'>Contagem regressiva</div>
<div class='big' style='font-size:200px;color:#fbb03b'>10,5%</div>
<h1 style='font-size:96px;margin-top:24px'>de CBS em 1º de janeiro. <em>Sua empresa está pronta?</em></h1>
<p>A Reforma Tributária está batendo à porta. E o calendário continua de pé.</p>""",right='CBS 2027'),
P(2,'cream',"""<h2>A data <em>está mantida.</em></h2>
<div class='rows'><div class='row'><div class='k' style='width:auto;font-size:120px;line-height:1'>01.01.2027</div></div></div>
<p>É o marco para o início da cobrança da CBS. A Fazenda e a Receita Federal já descartaram adiar essa data.</p>
<p>Não é futuro distante. <b>É a próxima virada de ano.</b></p>""",src='Fonte: declarações do Ministério da Fazenda e da Receita Federal, novembro de 2026.'),
P(3,'dark',"""<h2>O que muda <em>em 2027?</em></h2><div class='rows'>
<div class='row'><div class='k'>Sai</div><div class='v'><b>PIS e Cofins</b>deixam de existir no regime regular</div></div>
<div class='row'><div class='k'>Entra</div><div class='v'><b>CBS</b>a contribuição federal sobre o consumo</div></div>
<div class='row'><div class='k'>Em teste</div><div class='v'><b>IBS a 0,1%</b>destacado na nota, em 2027 e 2028</div></div></div>
<p>Muda a forma de calcular, destacar e apurar o tributo em <b>cada venda e cada compra.</b></p>"""),
P(4,'grad',"""<div class='big'>10,5%</div>
<h2 style='font-size:62px;margin-top:40px'>é a alíquota de referência aprovada pela Comissão de Assuntos Econômicos do Senado em 9 de dezembro.</h2>
<p>Ficou abaixo dos <b>11,3% calculados pelo TCU.</b> O texto segue para o Plenário, que tem até 15 de dezembro para decidir.</p>""",src='Fonte: Exame e Forbes, 9 de dezembro de 2026.'),
P(5,'cream',"""<h2>Referência <em>não é</em> a sua carga.</h2>
<p>A alíquota de referência é o ponto de partida. A conta de cada empresa depende de:</p>
<div class='num'><div class='n'>1</div><div class='t'><b>Regimes diferenciados</b>Setores com redução, alíquota zero ou regras próprias.</div></div>
<div class='num'><div class='n'>2</div><div class='t'><b>Créditos</b>O que você toma na compra abate o que deve na venda.</div></div>
<div class='num'><div class='n'>3</div><div class='t'><b>O tipo de operação</b>Venda, devolução, bonificação e transferência mudam a nota.</div></div>"""),
P(6,'dark',"""<h2>Não é só trocar <em>uma alíquota.</em></h2><p style='margin-top:20px'>A mudança exige revisar:</p><div class='rows' style='margin-top:20px'>
<div class='row' style='padding:24px 0'><div class='k' style='width:70px;font-size:46px;color:#fbb03b'>01</div><div class='v'><b>Cadastros de produtos e serviços</b></div></div>
<div class='row' style='padding:24px 0'><div class='k' style='width:70px;font-size:46px;color:#fbb03b'>02</div><div class='v'><b>Classificação tributária de cada item</b></div></div>
<div class='row' style='padding:24px 0'><div class='k' style='width:70px;font-size:46px;color:#fbb03b'>03</div><div class='v'><b>Regras fiscais e de determinação de imposto</b></div></div>
<div class='row' style='padding:24px 0'><div class='k' style='width:70px;font-size:46px;color:#fbb03b'>04</div><div class='v'><b>Documentos eletrônicos com os novos campos</b></div></div>
<div class='row' style='padding:24px 0'><div class='k' style='width:70px;font-size:46px;color:#fbb03b'>05</div><div class='v'><b>Integrações e sistema de gestão</b></div></div>
<div class='row' style='padding:24px 0'><div class='k' style='width:70px;font-size:46px;color:#fbb03b'>06</div><div class='v'><b>Apuração e controle de créditos</b></div></div></div>"""),
P(7,'cream',"""<h2>E se o governo <em>mudar o calendário?</em></h2>
<p>Dar mais prazo para obrigações acessórias ou para multas <b>não é adiar a CBS.</b></p>
<p>O próprio governo já sinalizou que pode estender prazos de declarações, mas não o início do tributo.</p>
<p>Sua empresa precisa estar pronta para operar pela lei em vigor, <b>inclusive diante de novas regras.</b></p>""",src='Fonte: declarações do Ministério da Fazenda, dezembro de 2026.'),
P(8,'dark',"""<h1 style='font-size:110px'>2027 não espera <em>o seu ERP.</em></h1>
<p>A Reforma exige planejamento, revisão de processos e preparo do sistema.</p>
<p>Se a sua empresa usa <b>SAP Business One</b>, o momento de avaliar os impactos é agora.</p>
<div class='handle' style='border-color:#fbb03b'>Acompanhe os próximos conteúdos</div>""",src='<span style="font-size:24px;opacity:1;font-weight:500">Regulamentação em andamento. Valide sempre com o seu contador.</span>',footr='Reforma Tributária na prática'),
]
asyncio.run(render(S,sys.argv[1]))
