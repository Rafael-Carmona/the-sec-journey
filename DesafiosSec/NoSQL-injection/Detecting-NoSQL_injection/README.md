
# NoSQL Injection — MongoDB

## 1. Visão geral

Neste laboratório da **PortSwigger Web Security Academy**, o objetivo foi explorar uma vulnerabilidade de NoSQL Injection em uma aplicação que utiliza MongoDB para filtrar produtos por categoria.

O desafio consistia em manipular o parâmetro responsável pelo filtro de categorias para fazer com que a aplicação exibisse produtos ainda não lançados.

**Vulnerabilidade:** NoSQL Injection  
**Banco de dados:** MongoDB  
**Ferramenta utilizada:** Burp Suite  
**Objetivo:** Exibir produtos não lançados por meio de uma injeção NoSQL.

---

## 2. Reconhecimento da aplicação

Inicialmente, acessei a aplicação e analisei a página principal, identificando as categorias disponíveis na loja virtual, como Accessories e Gifts.

A partir dessa análise, selecionei a categoria **Accessories** para observar como a aplicação realizava a filtragem dos produtos.

![Reconhecimento inicial da aplicação](/evidencias/01-reconhecimento-aplicacao.png)

---

## 3. Interceptação da requisição

Com o Burp Suite, acessei **Proxy > HTTP history** e localizei a requisição responsável pelo filtro da categoria Accessories.

Em seguida, enviei a requisição para o **Repeater**, permitindo modificar o parâmetro `category` e analisar as respostas do servidor.

Requisição original:

```http
GET /filter?category=Accessories HTTP/2
Host: 0ace00b303ce14158069efac004a0029.web-security-academy.net
```

![Requisição original interceptada no Burp Suite](/evidencias/02-requisicao-original.png)

---

## 4. Teste inicial — Aspas simples

O primeiro teste consistiu em inserir uma aspas simples (`'`) no parâmetro `category`.

O objetivo era observar o comportamento da aplicação diante de uma entrada potencialmente capaz de interferir na expressão JavaScript executada no servidor.

A resposta apresentou um erro de sintaxe JavaScript, indicando que a entrada poderia estar sendo incorporada a uma expressão sem o devido tratamento.

![Teste com aspas simples no Burp Repeater](/evidencias/03-teste-aspas-simples.png)

---

## 5. Identificação de possível injeção JavaScript

Após o erro inicial, realizei um novo teste utilizando o seguinte payload:

```javascript
Accessories'+'
```

O payload foi codificado para URL antes do envio.

Dessa vez, a aplicação não apresentou erro de sintaxe JavaScript.

Esse comportamento indicou que poderia existir uma vulnerabilidade de injeção no processamento do parâmetro, permitindo manipular a expressão executada no servidor.

![Teste com payload JavaScript válido](/evidencias/04-payload-javascript-valido.png)

---

## 6. Testes com condições booleanas

Com a possibilidade de injeção identificada, o próximo passo foi verificar se condições booleanas poderiam alterar os resultados retornados pela aplicação.

### 6.1. Condição falsa

Primeiro, utilizei o seguinte payload:

```javascript
Accessories' && 0 && 'x
```

A condição `0` representa um valor falso.

**Resultado:** a aplicação não retornou nenhum produto, mesmo com a categoria Accessories selecionada.

Isso demonstrou que a condição injetada estava influenciando diretamente o resultado da consulta.

![Teste com condição booleana falsa](/evidencias/05-condicao-booleana-falsa.png)

### 6.2. Condição verdadeira

Em seguida, alterei o payload para:

```javascript
Accessories' && 1 && 'x
```

Nesse caso, a condição `1` representa um valor verdadeiro.

**Resultado:** os produtos da categoria Accessories foram retornados normalmente.

A diferença entre os dois resultados confirmou que era possível manipular a lógica da expressão por meio de condições booleanas.

![Teste com condição booleana verdadeira](/evidencias/06-condicao-booleana-verdadeira.png)

---

## 7. Exploração final — Condição sempre verdadeira

Após confirmar que as condições booleanas alteravam o comportamento da aplicação, utilizei um payload que sempre resulta em verdadeiro:

```javascript
Accessories'||1||'
```

A expressão utiliza o operador lógico OR (`||`), fazendo com que a condição seja verdadeira independentemente do valor da categoria.

Com isso, foi possível contornar a restrição do filtro e fazer com que a aplicação exibisse produtos de outras categorias, incluindo produtos ainda não lançados.

![Payload com condição sempre verdadeira](/evidencias/07-condicao-sempre-verdadeira.png)

---

## 8. Resultado final

Após enviar o payload e visualizar a resposta no navegador do Burp Suite, confirmei que a aplicação passou a exibir produtos ainda não lançados.

O laboratório apresentou a mensagem de confirmação:

**Congratulations, you solved the lab!**

![Confirmação de conclusão do laboratório](/evidencias/08-laboratorio-concluido.png)

---

## 9. Conclusão

O laboratório demonstrou como uma vulnerabilidade de NoSQL Injection pode permitir a manipulação da lógica de consultas em aplicações que utilizam MongoDB.

Durante a exploração, foi possível:

- Identificar um possível ponto de injeção no parâmetro `category`.
- Observar um erro de sintaxe JavaScript após inserir uma aspas simples.
- Identificar uma expressão JavaScript válida.
- Confirmar a possibilidade de injetar condições booleanas.
- Diferenciar o comportamento de condições verdadeiras e falsas.
- Utilizar uma condição sempre verdadeira para contornar o filtro de categorias.
- Visualizar produtos ainda não lançados e concluir o laboratório.

**Laboratório concluído com sucesso.**
