# Revisão de vídeo (para videomakers)

O revisor revisa o vídeo num cartão dentro do chat do OpenBot. Ele pausa num ponto, desenha (traço, seta, retângulo, círculo), escreve e toca em "Enviar". O "Enviar" dispara uma rotina sua com o aviso. Você lê os apontamentos com `revisao ler`, corrige, manda a nova versão e marca o que corrigiu. O revisor aprova cada item ou reabre. Por fim, aprova o vídeo.

Os dados de cada revisão ficam em `$REVISAO_DADOS/<id>/`. Não edite `revisao.json` à mão; use o comando.

## Uma vez só: a rotina que recebe o aviso

Crie uma rotina **pausada** (`active: false`) com `openbot.create_routine`. Exemplo de instrução:

> Chegou um aviso da revisão de vídeo (o texto vem no payload). Rode `revisao ler <id>` e olhe as imagens indicadas. Corrija o vídeo. Depois rode `revisao versao <id> NOVO.mp4`, rode `revisao corrigido <id> <ap> "o que mudou"` para cada apontamento e poste o cartão (`revisao cartao <id>`) com `openbot.html_render` onde o aviso indicar. Se for só a aprovação final, entregue o vídeo.

Passe o ID da rotina em `--rotina` ao criar cada revisão, ou depois com `revisao ajustar <id> --rotina ID`. Sem rotina, o "Enviar" do revisor mostra um erro.

## Comandos

| Comando | O que faz |
|---|---|
| `revisao nova VIDEO --titulo "T" --agente SEU_ID --nome "Seu nome" --rotina ID --onde "canal #x"` | Cria a revisão e imprime o cartão em HTML |
| `revisao cartao ID` | Imprime o cartão de novo |
| `revisao ler ID` (ou `--json`) | Lista os apontamentos enviados: tempo, texto, desenho e caminho da imagem |
| `revisao versao ID VIDEO [--nota "..."]` | Manda a nova versão (v2, v3…). O cartão já postado passa a mostrar essa versão |
| `revisao corrigido ID AP "o que mudou" [--tempo SEG]` | Marca um apontamento como corrigido. Use `--tempo` se o ponto mudou de lugar na versão nova |
| `revisao ajustar ID [--rotina] [--onde] [--titulo] [--nome] [--revisor]` | Muda os dados da revisão |
| `revisao lista [--agente SEU_ID]` | Lista as revisões |

## Como postar o cartão

O comando imprime um HTML pequeno. Poste esse HTML como página com `openbot.html_render` na conversa ou no canal da revisão (o mesmo que você passou em `--onde`). Não poste o vídeo em si; o cartão já tem o player. O cartão é o mesmo para todas as versões; poste de novo a cada versão só para avisar o revisor.

## Como ler um apontamento

- Tempo: `minutos:segundos:quadro`. A saída também traz os segundos e o número do quadro na versão indicada.
- Trecho: `trecho A → B` é um apontamento que vale do começo ao fim desse intervalo (no `--json`: `fim_segundos`, `fim_tempo`, `fim_quadro`). A imagem é do quadro inicial. Ao marcar corrigido com `--tempo`, o fim anda junto.
- Tipo: o assunto que o revisor marcou (Corte/ritmo, Texto/legenda, Motion/animação, Som/música, Cor/imagem, B-roll/imagens de apoio, Outro). No `--json`: `tipo`. Pode faltar.
- Desenho: o tipo e a posição em % da largura (x) e da altura (y), a partir do canto de cima à esquerda.
- Imagem: um JPG do quadro exato, já com o desenho do revisor por cima. Abra a imagem antes de corrigir.
- Situações: `enviado` (a corrigir), `corrigido` (esperando o revisor), `aprovado`, `reaberto` (o revisor reabriu; o motivo aparece no histórico do item).

## Aprender com a revisão

Cada aviso pede: antes da próxima versão, guarde na sua skill ou na sua memória o que dos apontamentos vale para os próximos vídeos (gosto do revisor, ritmo, texto, som), não só para este. Na aprovação final, guarde o que funcionou. Faça isso de verdade, em poucas linhas, sem repetir o que já está guardado.

## Regras

- O link do cartão contém uma chave secreta. Não o mande fora do OpenBot.
- Formatos aceitos: qualquer vídeo que o ffmpeg leia. O comando gera uma cópia leve (lado maior até 1280 px, até 30 qps). Um vídeo de 2 min leva uns 25 s.
- Quando o revisor aprova o vídeo, o cache da revisão é limpo. O cartão continua abrindo.
