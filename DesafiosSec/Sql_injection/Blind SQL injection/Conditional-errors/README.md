# Blind SQL Injection with Conditional Errors

## Objetivo

Explorar uma vulnerabilidade de **Blind SQL Injection com erros condicionais** para extrair informações do banco de dados, identificar a existência de usuários e recuperar a senha da conta `administrator`.

O laboratório demonstra como erros gerados pelo banco de dados podem funcionar como um canal indireto de comunicação, permitindo inferir informações mesmo quando os resultados das consultas SQL não são exibidos diretamente na aplicação.

## Ferramentas utilizadas

- Burp Suite
- Burp Repeater
- Burp Intruder
- PortSwigger Web Security Academy

## Desenvolvimento do laboratório

### 1. Interceptação da requisição

O primeiro passo foi acessar a página inicial da aplicação e utilizar o Burp Suite para interceptar a requisição HTTP.

Durante a análise, foi identificado o cookie `TrackingId`, que seria utilizado como ponto de injeção SQL.

![Requisição HTTP inicial](evidencias/01-requisicao-inicial.png)

### 2. Identificação do comportamento de erro

Para verificar se o valor do cookie era vulnerável, foi adicionada uma aspa simples (`'`) ao final do valor original do `TrackingId`.

A aplicação retornou um erro interno do servidor.

Em seguida, foram adicionadas duas aspas simples (`''`). O erro deixou de ocorrer, indicando que a aspa adicional estava interferindo na sintaxe da consulta SQL executada pela aplicação.

![Teste com aspas no TrackingId](evidencias/02-teste-aspa-simples.png)

![Comparação do comportamento da aplicação](evidencias/03-teste-duas-aspas.png)

### 3. Identificação do banco de dados

O próximo passo foi construir uma subconsulta SQL válida para confirmar o comportamento da injeção.

Inicialmente, foi utilizada a seguinte estrutura:

`'||(SELECT '')||'`

A consulta continuou gerando um erro. Como o comportamento poderia estar relacionado ao banco de dados utilizado, foi especificada a tabela `dual`, característica do Oracle:

`'||(SELECT '' FROM dual)||'`

Com essa alteração, o erro deixou de ocorrer, indicando que o banco de dados provavelmente era Oracle.

Para reforçar essa hipótese, foi realizada uma consulta utilizando uma tabela inexistente:

`'||(SELECT '' FROM not-a-real-table)||'`

Nesse caso, a aplicação voltou a apresentar um erro, indicando que a subconsulta estava sendo processada pelo banco de dados.

![Testes de subconsulta SQL](evidencias/04-subconsulta-sql.png)

![Consulta utilizando a tabela dual](evidencias/05-consulta-dual.png)

![Consulta com tabela inexistente](evidencias/06-tabela-inexistente.png)

### 4. Verificação da existência da tabela users

Após identificar a estrutura necessária para executar consultas válidas no Oracle, foi testada a existência da tabela `users`:

`'||(SELECT '' FROM users WHERE ROWNUM = 1)||'`

A aplicação não apresentou erro, indicando que a tabela existia.

A condição `ROWNUM = 1` limita o resultado a uma única linha, evitando problemas na concatenação da subconsulta.

![Verificação da tabela users](evidencias/07-verificacao-tabela-users.png)

### 5. Teste de erros condicionais

Com a injeção SQL confirmada, foi utilizado o comando `CASE WHEN` para provocar um erro somente quando determinada condição fosse verdadeira.

Primeiro, foi testada uma condição verdadeira:

`'||(SELECT CASE WHEN (1=1) THEN TO_CHAR(1/0) ELSE '' END FROM dual)||'`

A divisão por zero provocou um erro no banco de dados.

Depois, a condição foi alterada para:

`'||(SELECT CASE WHEN (1=2) THEN TO_CHAR(1/0) ELSE '' END FROM dual)||'`

Como a condição era falsa, a aplicação não apresentou o mesmo erro.

Esse comportamento confirmou a possibilidade de utilizar erros condicionais como mecanismo para inferir informações do banco de dados.

![Teste de condição verdadeira](evidencias/08-condicao-verdadeira.png)

![Teste de condição falsa](evidencias/09-condicao-falsa.png)

### 6. Identificação do usuário administrator

O mesmo comportamento foi utilizado para verificar a existência de um usuário específico na tabela `users`.

A consulta passou a testar a existência do usuário `administrator`:

`'||(SELECT CASE WHEN (1=1) THEN TO_CHAR(1/0) ELSE '' END FROM users WHERE username='administrator')||'`

A ocorrência do erro indicou que o registro correspondente ao usuário existia.

![Verificação do usuário administrator](evidencias/10-verificacao-administrator.png)

### 7. Descoberta do comprimento da senha

Com o usuário identificado, o próximo objetivo foi descobrir o comprimento da senha armazenada no banco de dados.

Para isso, foi utilizada a função `LENGTH()` em conjunto com uma condição:

`'||(SELECT CASE WHEN LENGTH(password)>1 THEN TO_CHAR(1/0) ELSE '' END FROM users WHERE username='administrator')||'`

A condição foi testada com valores crescentes até que o comportamento de erro deixasse de ocorrer.

Dessa forma, foi possível determinar que a senha possuía **20 caracteres**.

![Testes para descobrir o comprimento da senha](evidencias/11-comprimento-senha.png)

### 8. Extração dos caracteres com Burp Intruder

Após descobrir o comprimento da senha, foi necessário identificar cada caractere individualmente.

Para automatizar esse processo, a requisição foi enviada ao Burp Intruder.

Foi utilizada a função `SUBSTR()` para selecionar um caractere específico da senha:

`'||(SELECT CASE WHEN SUBSTR(password,1,1)='a' THEN TO_CHAR(1/0) ELSE '' END FROM users WHERE username='administrator')||'`

O valor `1` representa a posição do caractere que estava sendo testado. O caractere `a` foi definido como posição de payload no Intruder.

A configuração do ataque utilizou a opção **Simple list**, com os caracteres de `a` a `z` e de `0` a `9`.

![Configuração do Burp Intruder](evidencias/12-configuracao-intruder.png)

![Definição da posição de payload](evidencias/13-posicao-payload.png)

### 9. Análise dos resultados

Após iniciar o ataque, o Burp Intruder testou os caracteres definidos para a posição selecionada.

A identificação do caractere correto foi feita observando os códigos de status HTTP:

- **HTTP 500:** indicava que a condição provocou o erro esperado.
- **HTTP 200:** indicava que a condição não provocou o erro.

Assim, o resultado que apresentava o código HTTP 500 revelava o caractere correspondente à posição testada.

O procedimento foi repetido, alterando o deslocamento da função `SUBSTR()` para cada posição da senha, até completar a extração dos 20 caracteres.

![Resultados do ataque no Burp Intruder](evidencias/14-resultados-intruder.png)

### 10. Autenticação como administrator

Com a senha recuperada, foi acessada a página de login da aplicação.

O usuário `administrator` e a senha extraída foram utilizados para realizar a autenticação.

![Login como administrator](evidencias/15-login-administrator.png)

Após a autenticação, o laboratório foi concluído com sucesso na plataforma PortSwigger Web Security Academy.

![Login confirmado](evidencias/16-confirmação.png)


## Conceitos explorados

- Blind SQL Injection
- Conditional errors
- SQL Oracle
- Subconsultas SQL
- Função `CASE WHEN`
- Função `TO_CHAR()`
- Função `LENGTH()`
- Função `SUBSTR()`
- Burp Suite Repeater
- Burp Suite Intruder
- Extração de dados por inferência

## Conclusão

O laboratório demonstrou como erros condicionais podem ser explorados para extrair informações de um banco de dados sem que os resultados das consultas sejam exibidos diretamente na aplicação.

A partir da manipulação do cookie `TrackingId`, foi possível identificar o comportamento do banco de dados, verificar a existência de registros, determinar o comprimento da senha e recuperar seus caracteres individualmente utilizando o Burp Intruder.

A atividade reforçou a importância de tratar corretamente entradas controladas pelo usuário e utilizar consultas parametrizadas para evitar vulnerabilidades de SQL Injection.