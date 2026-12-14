# Laboratório 02 — Encontrando uma Coluna que Aceita Texto

## 1. Identificação do laboratório

- **Técnica:** UNION-based SQL Injection
- **Plataforma:** PortSwigger Web Security Academy
- **Desafio:** SQL injection UNION attack, finding a column containing text
- **Ponto vulnerável:** filtro de categoria dos produtos

## 2. Reconhecimento da aplicação

A aplicação apresentada é uma loja virtual de produtos. Assim como no Laboratório 01, a vulnerabilidade está no filtro de categoria, cujo parâmetro é utilizado para consultar os produtos exibidos na página.

![Página inicial da loja virtual](evidencias/01-reconhecimento-da-loja.png)

## 3. Determinação do número de colunas

Antes de identificar uma coluna compatível com texto, foi necessário determinar quantas colunas são retornadas pela consulta original.

Para isso, foi reutilizada a técnica aplicada no Laboratório 01: testar consultas com `UNION SELECT` e acrescentar valores `NULL` até encontrar a quantidade aceita pela aplicação.

O resultado confirmou que a consulta retorna **três colunas**.

![Teste que confirma que a consulta retorna três colunas](evidencias/02-determinacao-das-tres-colunas.png)

## 4. Identificação de uma coluna compatível com texto

O laboratório forneceu um valor aleatório que deveria aparecer em uma linha adicional nos resultados da consulta:

`'3AN48J'`

A partir da confirmação de que existem três colunas, o valor foi testado em cada posição, substituindo um `NULL` por vez.

### Primeira tentativa — primeira coluna

O valor foi colocado na primeira posição. A aplicação não aceitou essa tentativa como solução do desafio.

![Teste do valor de texto na primeira coluna](evidencias/03-teste-na-primeira-coluna.png)

### Segunda tentativa — segunda coluna

Em seguida, o valor foi colocado na segunda posição. Dessa vez, a aplicação aceitou o resultado e confirmou a conclusão do laboratório.

![Teste do valor de texto na segunda coluna e confirmação de conclusão](evidencias/04-sucesso-na-segunda-coluna.png)

## 5. Resultado e conclusão

O laboratório foi concluído com sucesso.

- A consulta original retorna **três colunas**.
- A primeira posição testada não resolveu o desafio.
- A **segunda coluna** aceitou o valor textual fornecido pelo laboratório.
- Portanto, foi identificada uma coluna compatível com dados do tipo string: a segunda coluna do resultado.

## 6. Aprendizado

O exercício demonstrou que, depois de descobrir a quantidade de colunas retornadas pela consulta, é necessário verificar quais posições aceitam valores do tipo texto. Para isso, o valor fornecido pelo laboratório foi testado em cada posição, substituindo um `NULL` por vez, até que a aplicação retornasse a linha adicional esperada.

O procedimento aproveitou a técnica de contagem de colunas praticada no Laboratório 01 e acrescentou a etapa de identificação de uma coluna compatível com texto.
