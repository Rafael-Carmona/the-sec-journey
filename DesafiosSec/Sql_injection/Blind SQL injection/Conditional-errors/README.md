
# Lab 01 — Blind SQL Injection com Respostas Condicionais

## 1. Visão geral

Este laboratório foi desenvolvido na **PortSwigger Web Security Academy** e tem como objetivo explorar uma vulnerabilidade de Blind SQL Injection com respostas condicionais.

A aplicação utiliza um cookie de rastreamento chamado `TrackingId`, cujo valor é incorporado em uma consulta SQL executada pelo servidor.

Os resultados das consultas não são apresentados diretamente na resposta HTTP. Entretanto, diferenças no comportamento da aplicação permitem identificar se determinadas condições SQL são verdadeiras ou falsas.

O objetivo do laboratório foi explorar esse comportamento para identificar informações armazenadas no banco de dados, recuperar a senha do usuário `administrator` e realizar a autenticação na aplicação.

## 2. Ambiente e ferramentas

- **Plataforma:** PortSwigger Web Security Academy
- **Vulnerabilidade:** Blind SQL Injection — Conditional Responses
- **Ferramenta principal:** Burp Suite Community Edition
- **Extensões utilizadas:** Burp Repeater e Burp Intruder
- **Parâmetro vulnerável:** Cookie `TrackingId`
- **Objetivo:** Recuperar a senha do usuário `administrator`

## 3. Reconhecimento da aplicação

Inicialmente, foi realizado o acesso à aplicação disponibilizada pelo laboratório, identificando sua interface e o funcionamento da página inicial.

![Reconhecimento da aplicação](evidencias/01-reconhecimento.png)

## 4. Interceptação da requisição HTTP

Com o Burp Suite, foi interceptada a requisição responsável pelo acesso à página inicial.

O objetivo foi localizar o cookie `TrackingId`, responsável pelo rastreamento utilizado pela aplicação, e encaminhar a requisição ao Burp Repeater para manipulação.

![Interceptação da requisição no Burp Suite](evidencias/02-interceptacao-requisicao.png)

## 5. Identificação da injeção SQL

Para verificar o comportamento do parâmetro, foram realizadas alterações no valor do cookie `TrackingId`, utilizando condições booleanas.

Primeiramente, foi inserida uma condição verdadeira:

`' AND '1'='1`

A resposta manteve a mensagem `Welcome back!`, indicando que a condição foi avaliada como verdadeira.

![Teste com condição verdadeira](evidencias/03-condicao-verdadeira.png)

Em seguida, a condição foi alterada para uma expressão falsa:

`' AND '1'='2`

Dessa vez, a mensagem `Welcome back!` não apareceu na resposta.

Essa diferença demonstrou que o comportamento da aplicação dependia do resultado da condição SQL inserida.

![Teste com condição falsa](evidencias/04-condicao-falsa.png)

## 6. Identificação da tabela e do usuário

Após confirmar o comportamento condicional, o próximo passo foi investigar os dados armazenados no banco de dados.

Foi realizada uma consulta à tabela `users`, verificando sua existência e observando o comportamento da aplicação diante da consulta.

![Identificação da tabela users](evidencias/05-identificacao-tabela.png)

Posteriormente, foi testada a existência do usuário `administrator`, utilizando uma condição específica sobre a coluna `username`.

A resposta confirmou a existência do usuário na tabela.

![Identificação do usuário administrator](evidencias/06-identificacao-usuario.png)

## 7. Determinação do comprimento da senha

Com o usuário identificado, foi iniciada a investigação da coluna `password`.

Utilizando a função `LENGTH()`, foram realizadas comparações sucessivas para descobrir o comprimento da senha.

O processo consistiu em testar diferentes valores e observar as respostas da aplicação.

![Testes para determinar o comprimento da senha](evidencias/07-determinacao-comprimento.png)

Após os testes, foi identificado que a senha possuía 20 caracteres.

![Confirmação do comprimento da senha](evidencias/08-confirmacao-comprimento.png)

## 8. Extração dos caracteres com Burp Intruder

Com o comprimento da senha conhecido, foi necessário descobrir o valor de cada caractere individualmente.

Para isso, foi utilizado o Burp Intruder, configurando uma posição de payload sobre o caractere utilizado na comparação.

A função `SUBSTRING()` foi utilizada para selecionar caracteres específicos da senha.

O conjunto de payloads foi configurado com letras minúsculas de `a` a `z` e números de `0` a `9`.

![Configuração do Burp Intruder](evidencias/09-configuracao-intruder.png)

O ataque foi executado para identificar o caractere correspondente à primeira posição.

Os resultados encontrados foram registrados progressivamente em um bloco de notas. O mesmo procedimento foi repetido para as posições seguintes, até completar a senha.

![Extração e registro dos caracteres da senha](evidencias/10-extracao-caracteres.png)

## 9. Teste de autenticação

Após reconstruir a senha, foi realizado o acesso à página de login da aplicação.

Foram utilizadas as credenciais identificadas durante a exploração:

- **Usuário:** `administrator`
- **Senha:** `8pc9qjzb62xkmvtqqdk9`

![Teste de autenticação com as credenciais recuperadas](evidencias/11-teste-autenticacao.png)

## 10. Resultado final

A autenticação foi realizada com sucesso e a aplicação confirmou a resolução do laboratório.

O resultado demonstrou que foi possível explorar a vulnerabilidade de Blind SQL Injection para recuperar informações sensíveis sem que os resultados das consultas SQL fossem apresentados diretamente.

![Confirmação da resolução do laboratório](evidencias/12-laboratorio-resolvido.png)

## 11. Aprendizados

Durante a execução deste laboratório, foram aplicados os seguintes conceitos:

- Manipulação de cookies e requisições HTTP.
- Identificação de vulnerabilidades de SQL Injection.
- Análise de respostas condicionais.
- Utilização do Burp Suite Repeater.
- Identificação de tabelas e registros no banco de dados.
- Determinação do comprimento de informações armazenadas.
- Extração de caracteres utilizando funções SQL.
- Automação de tentativas com Burp Suite Intruder.
- Reconstrução de informações por meio de inferência.
- Validação da exploração por meio de autenticação.

## 12. Considerações finais

Este laboratório demonstrou como uma vulnerabilidade de Blind SQL Injection pode permitir a extração de informações sensíveis mesmo quando a aplicação não apresenta diretamente os resultados das consultas SQL.

Um dos principais aprendizados foi compreender como pequenas diferenças nas respostas da aplicação podem funcionar como um canal indireto de comunicação com o banco de dados.

Além disso, a extração manual dos caracteres evidenciou o volume de requisições necessário para reconstruir uma informação completa, servindo como motivação para o desenvolvimento futuro de uma ferramenta própria em Python para automatizar esse processo em ambientes autorizados.
