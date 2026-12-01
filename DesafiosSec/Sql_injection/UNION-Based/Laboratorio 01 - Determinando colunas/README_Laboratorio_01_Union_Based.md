# Laboratório 01 --- UNION-based SQL Injection

**Plataforma:** PortSwigger Web Security Academy\
**Laboratório:** SQL injection UNION attack, determining the number of
columns returned by the query\
**Categoria:** UNION-based SQL Injection\
**Status:** Concluído

## 1. Objetivo

O objetivo deste laboratório era determinar a quantidade de colunas
retornadas pela consulta SQL original da aplicação, utilizando a técnica
UNION-based SQL Injection.

## 2. Reconhecimento da aplicação

Ao acessar o laboratório, comecei analisando o funcionamento do site
para entender que tipo de aplicação estava sendo apresentada.

Identifiquei uma loja virtual com diversos produtos separados por
categorias. Era possível visualizar todos os produtos ou filtrar por
categorias, como Accessories, Corporate gifts, Food & Drink, Tech gifts
e Toys & Games.

Cada produto apresentava seu nome, preço e uma opção para visualizar os
detalhes, incluindo descrição, imagem e avaliação.

![Página inicial da loja](evidencias/01-reconhecimento.png)

## 3. Identificação do ponto de entrada

Ao selecionar uma categoria, percebi que o endereço da página era
alterado e apresentava o parâmetro `category`.

Exemplo:

``` text
/filter?category=Accessories
```

Isso chamou minha atenção porque indicava que a categoria selecionada
era enviada ao servidor para filtrar os produtos.

A partir dessa observação, levantei a hipótese de que o valor do
parâmetro poderia ser utilizado em uma consulta SQL no backend. Imaginei
uma consulta semelhante a:

``` sql
SELECT * FROM products WHERE category = 'Accessories'
```

Essa consulta foi uma hipótese baseada no comportamento observado. Não
tive acesso ao código-fonte do servidor para confirmar sua estrutura
exata.

## 4. Metodologia de exploração

Escolhi a técnica **UNION-based SQL Injection**. O operador `UNION`
permite combinar os resultados de duas consultas SQL. Para que a
operação seja aceita, as consultas precisam retornar a mesma quantidade
de colunas.

Como o objetivo do laboratório era descobrir essa quantidade, utilizei
valores `NULL` e fui aumentando a quantidade deles progressivamente,
observando a resposta da aplicação.

### Primeira tentativa --- Uma coluna

Utilizei:

``` sql
' UNION SELECT NULL--
```

**Resultado:** a aplicação apresentou um erro.

![Primeira tentativa com um NULL](evidencias/02-primeira-tentativa.png)

### Segunda tentativa --- Duas colunas

Adicionei mais um valor `NULL`:

``` sql
' UNION SELECT NULL,NULL--
```

**Resultado:** a aplicação continuou apresentando erro.

### Terceira tentativa --- Três colunas

Adicionei um terceiro valor `NULL`:

``` sql
' UNION SELECT NULL,NULL,NULL--
```

**Resultado:** a consulta foi aceita e a plataforma confirmou que o
laboratório havia sido resolvido.

![Terceira tentativa com três NULL e confirmação de conclusão](evidencias/04-laboratorio-concluido.png)

## 5. Análise técnica

O resultado demonstrou que a consulta original retornava **três
colunas**.

Isso acontece porque, para utilizar o operador `UNION`, a consulta
original e a consulta injetada precisam apresentar a mesma quantidade de
colunas.

Nas primeiras tentativas, a quantidade de valores informados não era
compatível com a consulta original. Quando utilizei três valores `NULL`,
a quantidade tornou-se compatível e a operação foi aceita.

Portanto, consegui determinar que a consulta original retornava três
colunas.

## 6. Resultado final

**Laboratório concluído com sucesso.**

A exploração permitiu identificar o número de colunas retornadas pela
consulta original utilizando UNION-based SQL Injection. A conclusão foi
confirmada pela própria plataforma PortSwigger Web Security Academy.

## 7. Aprendizados

Durante esse laboratório, pratiquei:

-   Reconhecimento do funcionamento de uma aplicação web.
-   Identificação de um parâmetro potencialmente interessante para
    investigação de SQL Injection.
-   Compreensão prática do operador SQL `UNION`.
-   Utilização de valores `NULL` para determinar a quantidade de colunas
    de uma consulta.
-   Interpretação das respostas e dos erros durante o processo de
    exploração.
-   Validação do resultado por meio da confirmação da plataforma.

## 8. Conclusão

Neste exercício, observei o funcionamento de uma loja virtual,
identifiquei o parâmetro `category` como um possível ponto de entrada e
utilizei UNION-based SQL Injection para determinar a quantidade de
colunas retornadas pela consulta original.

Após testar uma, duas e, por fim, três colunas com valores `NULL`,
consegui identificar a quantidade correta e concluir o laboratório.

**Resultado: 3 colunas --- laboratório resolvido.**
