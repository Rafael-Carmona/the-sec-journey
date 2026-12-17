# Explorando NoSQL Injection para extrair dados 🔎

## 📌 Sobre o laboratório

Neste laboratório da **PortSwigger Web Security Academy**, o objetivo foi explorar uma vulnerabilidade de NoSQL Injection para extrair informações de uma conta de usuário, incluindo a senha do administrador.

Durante a atividade, foi possível identificar falhas no tratamento das entradas fornecidas pelo usuário, manipular expressões JavaScript e utilizar condições booleanas para obter informações que não deveriam estar disponíveis.

## 🎯 Objetivo

Explorar a vulnerabilidade de NoSQL Injection no parâmetro `user` do endpoint `/user/lookup`, identificar condições booleanas, descobrir o comprimento da senha do administrador, enumerar seus caracteres e, por fim, obter acesso à conta administrativa.

## 🧪 Desenvolvimento do laboratório

### 1. Acesso à aplicação

Inicialmente, acessei o laboratório e realizei o login utilizando as credenciais fornecidas pela plataforma:

- **Usuário:** `wiener`
- **Senha:** `peter`

Após a autenticação, apareceu a pagina inicial confirmando que ja estava na conta do usuario wiener.

![Conta do usuário Wiener autenticada](evidencias/01-conta-wiener-autenticada.png)

### 2. Identificação da requisição

Com o Burp Suite em execução, acessei o histórico HTTP para identificar as requisições realizadas pela aplicação.

Durante a análise, localizei a requisição responsável por consultar as informações dos usuários:

`GET /user/lookup?user=wiener`

Em seguida, enviei a requisição para o Repeater, permitindo realizar testes diretamente no parâmetro `user`.

![Requisição original no histórico HTTP do Burp Suite](evidencias/02-requisicao-original.png)

### 3. Identificação de possível NoSQL Injection

No Repeater, inseri uma aspa simples (`'`) no parâmetro `user` para observar o comportamento da aplicação.

Como resultado, a aplicação retornou uma mensagem de erro:

`There was an error getting user details`

Esse comportamento indicou uma possível falha no tratamento da entrada fornecida pelo usuário.

![Teste com aspa simples e resposta de erro](evidencias/03-teste-injecao-aspas.png)

Em seguida, realizei um teste utilizando uma expressão JavaScript de concatenação:

`wiener'+'`

Após codificar o payload na URL, a aplicação retornou novamente os dados da conta, indicando que era possível manipular a expressão interpretada pelo servidor.

![Teste de concatenação JavaScript](evidencias/04-teste-concatenacao-javascript.png)

### 4. Testes de condições booleanas

Para aprofundar a análise, realizei testes utilizando condições booleanas verdadeiras e falsas.

Primeiro, utilizei uma condição falsa:

`wiener' && '1'=='2`

A aplicação retornou a mensagem `Could not find user`, demonstrando que a condição influenciava diretamente o resultado da consulta.

![Teste com condição booleana falsa](evidencias/05-condicao-booleana-falsa.png)

Em seguida, utilizei uma condição verdadeira:

`wiener' && '1'=='1`

Dessa vez, a aplicação retornou os dados da conta normalmente.

A diferença entre as respostas confirmou que era possível manipular o resultado da consulta por meio de condições booleanas.

![Teste com condição booleana verdadeira](evidencias/06-condicao-booleana-verdadeira.png)

### 5. Identificação do comprimento da senha

Com a vulnerabilidade confirmada, avancei para a análise da conta `administrator`.

Utilizei a propriedade `this.password.length` para testar diferentes comprimentos da senha por meio de condições booleanas.

Inicialmente, utilizei a seguinte expressão:

`administrator' && this.password.length < 30 || 'a'=='b'`

A aplicação retornou os dados da conta administrativa, indicando que a condição era verdadeira.

![Teste inicial do comprimento da senha](evidencias/07-teste-comprimento-senha.png)

Continuei reduzindo o valor utilizado nos testes até identificar o comprimento da senha.

Ao testar o valor 9, a condição continuou verdadeira. Já ao testar 8, a resposta indicou que a condição era falsa.

Dessa maneira, identifiquei que a senha possuía 8 caracteres.

![Confirmação do comprimento da senha](evidencias/08-confirmacao-comprimento-senha.png)

### 6. Enumeração dos caracteres da senha

Com o comprimento identificado, iniciei a enumeração dos caracteres da senha do administrador utilizando o Burp Suite Intruder.

A solução oficial do laboratório apresenta uma abordagem utilizando o ataque Cluster bomb, combinando posições da senha e conjuntos de caracteres.

Entretanto, optei por utilizar uma abordagem diferente, trabalhando com o ataque Sniper, que já havia utilizado em outros laboratórios.

Configurei os testes para verificar os possíveis caracteres em cada posição da senha, utilizando as respostas da aplicação para identificar os caracteres corretos.

![Configuração do ataque Sniper no Intruder](evidencias/09-configuracao-intruder.png)

Durante a enumeração, comecei a identificar os caracteres individualmente e registrar os resultados encontrados.

![Identificação dos primeiros caracteres da senha](evidencias/10-identificacao-caracteres-senha.png)

Após concluir os testes, consegui reconstruir a senha completa da conta administrativa:

`rallkrgq`

![Senha administrativa identificada](evidencias/11-senha-administrador-identificada.png)

### 7. Autenticação como administrador

Após identificar a senha, retornei à página de login e utilizei as credenciais encontradas:

- **Usuário:** `administrator`
- **Senha:** `rallkrgq`

A autenticação foi realizada com sucesso, permitindo o acesso à conta administrativa.

![Login utilizando as credenciais do administrador](evidencias/12-login-administrador.png)

Por fim, a aplicação confirmou que o laboratório havia sido resolvido com sucesso.

![Confirmação de laboratório resolvido](evidencias/13-laboratorio-resolvido.png)

## 🧠 Aprendizados

Durante a execução deste laboratório, pude aprofundar meus conhecimentos sobre:

- NoSQL Injection em aplicações que utilizam JavaScript.
- Identificação de falhas no tratamento de entradas.
- Manipulação de expressões JavaScript.
- Testes de condições booleanas verdadeiras e falsas.
- Identificação do comprimento de informações sensíveis.
- Enumeração de caracteres utilizando respostas da aplicação.
- Utilização do Burp Suite Repeater e Intruder.
- Diferentes estratégias para realizar testes de segurança.

## 🛠️ Ferramentas utilizadas

- Burp Suite Community Edition
- PortSwigger Web Security Academy

## ✅ Resultado

**Laboratório concluído com sucesso!**

A exploração demonstrou como uma falha no tratamento de entradas pode permitir a manipulação de consultas NoSQL, a extração de informações sensíveis e o comprometimento de uma conta com privilégios administrativos.

---

*Documentação desenvolvida durante meus estudos práticos em Segurança da Informação.*