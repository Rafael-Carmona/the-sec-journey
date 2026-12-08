
# Blind SQL Injection with Time Delays and Information Retrieval

## 📌 Sobre o Laboratório

Este laboratório aborda uma vulnerabilidade de **Blind SQL Injection baseada em atrasos temporais (Time-Based Blind SQL Injection)**, demonstrando como essa técnica pode ser utilizada não apenas para identificar uma falha, mas também para recuperar informações armazenadas no banco de dados.

A aplicação utiliza um cookie de rastreamento (`TrackingId`) para executar consultas SQL. Embora os resultados das consultas não sejam exibidos diretamente na interface, é possível inferir informações por meio do tempo de resposta da aplicação.

**Objetivo:** Explorar a vulnerabilidade para recuperar a senha do usuário `administrator` e realizar a autenticação na conta administrativa.

## 🛠️ Ambiente Utilizado

- **Plataforma:** PortSwigger Web Security Academy
- **Navegador:** Mozilla Firefox
- **Extensão:** FoxyProxy
- **Proxy:** Burp Suite
- **Ferramentas:** Burp Repeater e Burp Intruder
- **Vulnerabilidade:** Blind SQL Injection
- **Técnica:** Time-Based SQL Injection
- **Banco de dados:** PostgreSQL

## 🔎 Reconhecimento

Inicialmente, acessei a aplicação e analisei sua interface, identificando uma loja virtual com diferentes produtos e uma área de autenticação acessível pela opção "My Account".

O laboratório informava que o banco de dados possuía uma tabela chamada `users`, contendo as colunas `username` e `password`.

O objetivo era identificar a senha associada ao usuário `administrator`.

Para iniciar a análise, utilizei o Burp Suite para interceptar as requisições HTTP e identificar o cookie `TrackingId`, utilizado pela aplicação durante a execução das consultas SQL.

![Interface inicial da aplicação](evidencias/01-interface-inicial.png)

![Requisição HTTP interceptada no Burp Suite](evidencias/02-requisicao-original.png)

## 🧪 Teste de Condições Temporais

Após identificar o parâmetro vulnerável, iniciei os testes utilizando a função `pg_sleep()` do PostgreSQL.

Primeiramente, inseri uma condição verdadeira:

```sql
TrackingId=x'%3BSELECT+CASE+WHEN+(1=1)+THEN+pg_sleep(10)+ELSE+pg_sleep(0)+END--
```
![Requisição com condição verdadeira](evidencias/03-condicao-verdadeira.png)

A aplicação apresentou um atraso de aproximadamente 10 segundos.

Em seguida, alterei a condição para uma expressão falsa:

```sql
TrackingId=x'%3BSELECT+CASE+WHEN+(1=2)+THEN+pg_sleep(10)+ELSE+pg_sleep(0)+END--
```

Dessa vez, a resposta ocorreu imediatamente, sem o atraso anterior.

Essa comparação demonstrou que era possível utilizar condições booleanas para controlar a execução de atrasos temporais e inferir informações do banco de dados.



![Requisição com condição falsa](evidencias/04-condicao-falsa.png)

## 🎯 Identificação do Usuário Administrador

Com o comportamento da vulnerabilidade confirmado, o próximo passo foi verificar a existência do usuário `administrator`.

Para isso, utilizei a seguinte expressão:

```sql
TrackingId=x'%3BSELECT+CASE+WHEN+(username='administrator')+THEN+pg_sleep(10)+ELSE+pg_sleep(0)+END+FROM+users--
```
![Identificação adm](evidencias/05-verificadmin.png)

A aplicação apresentou o atraso esperado, indicando que a condição era verdadeira.

Dessa forma, confirmei a existência do usuário administrativo na tabela `users`.

## 🔢 Identificação do Comprimento da Senha

O próximo passo consistiu em determinar a quantidade de caracteres da senha.

Para isso, utilizei a função `LENGTH()` em conjunto com uma condição que verificava se o comprimento da senha era superior a determinado valor.

Payload utilizado como exemplo:

```sql
TrackingId=x'%3BSELECT+CASE+WHEN+(username='administrator'+AND+LENGTH(password)>1)+THEN+pg_sleep(10)+ELSE+pg_sleep(0)+END+FROM+users--
```

A partir desse teste, alterei progressivamente o valor utilizado na comparação, observando os tempos de resposta para identificar quando a condição deixava de ser verdadeira.

O procedimento foi realizado utilizando o Burp Repeater.

Após os testes, identifiquei que a senha possuía **20 caracteres**.

![Requisição utilizada para identificar o comprimento da senha](evidencias/05-comprimento-da-senha.png)

## 💉 Recuperação da Senha com Burp Intruder

Com o comprimento da senha identificado, iniciei a etapa de recuperação dos caracteres individuais utilizando o Burp Intruder.

A técnica consistiu em extrair um caractere por vez da coluna `password`, utilizando a função `SUBSTRING()`.

Payload utilizado:

```sql
TrackingId=x'%3BSELECT+CASE+WHEN+(username='administrator'+AND+SUBSTRING(password,1,1)='a')+THEN+pg_sleep(10)+ELSE+pg_sleep(0)+END+FROM+users--
```

A expressão verificava se o primeiro caractere da senha correspondia ao valor testado.

Quando a condição era verdadeira, a aplicação apresentava um atraso de aproximadamente 10 segundos. Quando era falsa, a resposta ocorria imediatamente.

### Configuração do Intruder

Configurei a posição de payload selecionando o caractere utilizado na comparação e adicionando os marcadores `§`.

Também configurei uma lista de caracteres alfanuméricos minúsculos, contendo:

- Letras de `a` até `z`.
- Números de `0` até `9`.

Para garantir maior confiabilidade na análise dos tempos de resposta, configurei um Resource Pool com o número máximo de requisições simultâneas definido como `1`.

![Configuração do Burp Intruder e Resource Pool](evidencias/06-configuracao-intruder.png)

### Identificação dos Caracteres

Após iniciar o ataque, analisei a coluna `Response received` nos resultados do Intruder.

As requisições que apresentavam aproximadamente 10.000 milissegundos indicavam que o caractere testado correspondia à posição analisada da senha.

![Resultado do Intruder identificando o primeiro caractere](evidencias/07-primeiro-caractere.png)


O processo foi repetido para cada posição, alterando o deslocamento utilizado na função `SUBSTRING()`:

```sql
SUBSTRING(password,1,1)
SUBSTRING(password,2,1)
SUBSTRING(password,3,1)
```

Esse procedimento continuou até completar os 20 caracteres da senha.


![Resultado do Intruder identificando o último caractere](evidencias/08-ultimo-caractere.png)

## 🔐 Autenticação como Administrador

Após recuperar a senha, acessei a opção "My Account" da aplicação e realizei a autenticação utilizando as credenciais do usuário `administrator`.

A autenticação foi concluída com sucesso.

![Login realizado com a conta administrator](evidencias/09-login-administrador.png)

## ✅ Resultado

O laboratório foi resolvido com sucesso.

A exploração demonstrou que uma vulnerabilidade de Blind SQL Injection pode permitir a recuperação de informações sensíveis mesmo quando a aplicação não apresenta diretamente os resultados das consultas SQL.

Por meio de condições booleanas e atrasos temporais, foi possível identificar o usuário administrativo, determinar o comprimento de sua senha, recuperar seus caracteres individualmente e realizar a autenticação na conta.

![Confirmação de resolução do laboratório](evidencias/10-laboratorio-resolvido.png)

## 📚 Conhecimentos Adquiridos

- Identificação de vulnerabilidades em cookies HTTP.
- Interceptação e manipulação de requisições com Burp Suite.
- Funcionamento de Blind SQL Injection.
- Exploração de condições booleanas com `CASE WHEN`.
- Utilização da função `pg_sleep()` para atrasos temporais.
- Recuperação de informações utilizando `LENGTH()` e `SUBSTRING()`.
- Automação de testes com Burp Intruder.
- Configuração de Resource Pools e controle de concorrência.
- Análise de tempos de resposta HTTP.
- Compreensão do impacto da exposição de credenciais administrativas.
