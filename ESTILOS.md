# Estilos do carrossel @rodrigolima.erp

O objetivo é que o feed não pareça uma sequência do mesmo modelo. Cada post usa um estilo, e o estilo muda de um post para o outro.

## Séries e estilos

### Reforma Tributária: série "Enigma da Reforma nº N" (estilo fixo CASO)
- Substitui a antiga "Nota na Prática". Numeração própria, começando no nº 1. Para achar o próximo número, procure "Enigma da Reforma nº" no `git log`.
- Tom: um detetive decifrando um enigma da reforma. Visual original de dossiê (pasta, carimbo, bilhetes de pista). Nunca citar nome de personagem, série de TV ou filme, nem imitar logotipos.
- Estrutura de 6 slides, com `templates/estilos.py`, estilo `caso`:
  1. `capa`: título em forma de mistério + 3 bilhetes de pista (`.pistas`), carimbo `ARQUIVO ABERTO`, rodapé `siga as pistas →`.
  2. `miolo` com `.k` "A CENA": a situação real de e-commerce.
  3. `miolo` com `.k` "PISTA 1": a regra (ex.: o tipo de nota da NT 2025.002).
  4. `miolo` com `.k` "PISTA 2" ou "O FLUXO": passos (`ol`) ou checklist (`ul`).
  5. `miolo` com `.k` "A SOLUÇÃO": o que o sistema e o processo precisam ter (`.box` ou `.cols`).
  6. `fim`: carimbo `SOLUCIONADO`, chamada para salvar e mandar para alguém, `src` "Regulamentação em andamento. Valide sempre com o seu contador."
- Rótulo do cabeçalho (`top`): `ENIGMA DA REFORMA Nº N`.

### E-commerce e marketplaces: série "E-commerce na prática" (estilo em rodízio)
Siga esta ordem, sempre o próximo depois do último usado em post de e-commerce:

1. `bloco`: `templates/estilos.py`, cor sólida amarela, título gigante. Alterne `miolo` (branco) e `miolo alt` (preto).
2. `conversa`: `templates/estilos.py`, cartão de post em primeira pessoa ("eu vejo", "nos projetos").
3. `ficha`: `templates/estilos.py`, documento em papel quadriculado, destaque amarelo.
4. `editorial`: `templates/editorial.py` (serifa, creme e laranja). Precisa das fontes DM Serif Display em `/home/claude/fonts/`; se faltarem, baixe de `https://raw.githubusercontent.com/google/fonts/main/ofl/dmserifdisplay/DMSerifDisplay-Regular.ttf` e `...-Italic.ttf`.
5. `manchete`: `templates/manchete.py` (Anton, preto com brilho laranja, número fantasma).
6. `escuro`: o visual antigo da Nota na Prática (copie o último `templates/nota_na_pratica_*.py`), com a pílula `E-COMMERCE NA PRÁTICA`.

Depois do 6, volte ao 1. Se nenhum commit de e-commerce tiver a marca de estilo, comece pelo `bloco`.

## Como saber o último estilo
Todo commit de post termina com `[estilo: <nome>]`. Exemplo:
`E-commerce na prática: frete no pico de Natal 21/12 [estilo: bloco]`
Use `git log --oneline | grep "estilo:"` para ver a sequência.

## Regras que valem para todos
- 1080x1350, JPEG. Cabeçalho com o nome da série e numeração `N/6`.
- No máximo cerca de 40 palavras por slide interno. O `render` de `estilos.py` avisa se algo passar da área útil: corte o texto.
- Destaque (`em`) em no máximo 1 trecho por título.
- Confira cada slide com Read antes de publicar.
