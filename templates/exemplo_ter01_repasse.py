import sys,asyncio; sys.path.insert(0,__import__('os').path.dirname(__file__)); from make import *
T='E-COMMERCE NA PRÁTICA'; N=7
def pg_(i,cls,body,right=None,footr='arraste ›'): return page(cls,T if i==1 else 'CONCILIAÇÃO',right or f'{i} / {N}',body,footr)
S=[
pg_(1,'cream',"""<div class='tag'>A Black Friday acabou</div><h1>Agora vem o <em>acerto de contas.</em></h1><p>O marketplace vai pagar. A dúvida é se o valor que cai na conta <b>bate com o que você vendeu.</b></p>""",right='Pós Black Friday'),
pg_(2,'dark',"""<h2>Você vendeu R$&nbsp;100. <em>Na conta caiu menos.</em></h2><p>No caminho ficaram <b>comissão, frete, cupom, devolução</b> e às vezes uma taxa de antecipação.</p><p>Se o ERP só enxerga o pedido, ninguém sabe dizer <b>o que foi descontado e por quê.</b></p>"""),
pg_(3,'cream',"""<h2>O que vem dentro do repasse.</h2><div class='rows'>
<div class='row'><div class='k'>Comissão</div><div class='v'>do canal sobre cada venda</div></div>
<div class='row'><div class='k'>Frete</div><div class='v'>cobrado do vendedor</div></div>
<div class='row'><div class='k'>Cupom</div><div class='v'>desconto que saiu do seu bolso</div></div>
<div class='row'><div class='k'>Devolução</div><div class='v'>e estorno descontados depois</div></div></div>"""),
pg_(4,'grad',"""<div class='big'>1 canal,<br>1 extrato.</div><h2 style='font-size:60px;margin-top:50px'>Cada marketplace manda o repasse em um relatório diferente, em datas diferentes.</h2><p>Quem vende em três canais concilia <b>três formatos todo mês.</b></p>"""),
pg_(5,'cream',"""<h2>O fluxo que <em>fecha a conta.</em></h2>
<div class='num'><div class='n'>1</div><div class='t'><b>Pedido com o número do canal</b>Entra no ERP já com a referência do marketplace.</div></div>
<div class='num'><div class='n'>2</div><div class='t'><b>Nota e título a receber</b>Nascem ligados a esse mesmo pedido.</div></div>
<div class='num'><div class='n'>3</div><div class='t'><b>Extrato importado</b>Cada linha do repasse encontra o seu pedido.</div></div>
<div class='num'><div class='n'>4</div><div class='t'><b>Diferença vira lançamento</b>Comissão, frete e estorno, cada um na sua conta.</div></div>"""),
pg_(6,'dark',"""<div class='tag'>Checklist</div><h2>O que o seu sistema <em>precisa ter.</em></h2><div class='rows'>
<div class='row'><div class='v'><b>Número do pedido do canal</b>gravado na nota e no título</div></div>
<div class='row'><div class='v'><b>Importação do extrato</b>sem planilha montada à mão</div></div>
<div class='row'><div class='v'><b>Regra para cada desconto</b>cair na conta certa</div></div>
<div class='row'><div class='v'><b>Relatório de divergência</b>pedido sem repasse e repasse sem pedido</div></div></div>"""),
pg_(7,'cream',"""<h1 style='font-size:100px'>Diferença pequena em mil pedidos <em>vira dinheiro que ninguém cobra.</em></h1><p>Os repasses de novembro chegam nas próximas semanas. <b>Salva e manda para quem faz a conciliação.</b></p><div class='handle'>Siga @rodrigolima.erp</div>""",footr='E-commerce na prática'),
]
asyncio.run(render(S,sys.argv[1]))
