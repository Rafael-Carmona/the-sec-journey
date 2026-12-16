# NoSQL Operator Injection — Bypass Authentication

## 1. Visão geral

Neste laboratório da **PortSwigger Web Security Academy**, o objetivo foi explorar uma vulnerabilidade de NoSQL Injection para contornar o mecanismo de autenticação de uma aplicação que utiliza MongoDB.

A exploração consistiu em manipular os parâmetros de usuário e senha durante o processo de login, utilizando operadores do MongoDB para alterar a lógica da consulta e obter acesso à conta administrativa.

**Vulnerabilidade:** NoSQL Injection  
**Banco de dados:** MongoDB  
**Ferramenta utilizada:** Burp Suite  
**Objetivo:** Contornar a autenticação e acessar a conta administrator.

---

## 2. Reconhecimento da aplicação

Inicialmente, acessei a aplicação e analisei sua estrutura, identificando uma loja virtual com diferentes categorias de produtos.

Em seguida, acessei a área de login, onde seria possível investigar o comportamento do mecanismo de autenticação.

![Página inicial da aplicação](evidencias/01-reconhecimento-aplicacao.png)

![Tela de login da aplicação](evidencias/02-tela-login.png)

---

## 3. Interceptação da requisição

Utilizando o Burp Suite, realizei o login com as credenciais fornecidas pelo laboratório:

- **Username:** `wiener`
- **Password:** `peter`

Após interceptar a requisição `POST /login`, acessei **Proxy > HTTP history** e enviei a requisição para o **Repeater**.

A requisição original enviava os parâmetros de autenticação em formato JSON:

```json
{
    "username": "wiener",
    "password": "peter"
}
```

A partir desse ponto, comecei a manipular os valores dos parâmetros para investigar a possibilidade de injeção de operadores do MongoDB.

![Requisição original POST login no Burp Repeater](evidencias/03-requisicao-original.png)

---

## 4. Testes com operadores do MongoDB

### 4.1. Teste com o operador $ne no username

O primeiro teste consistiu em substituir o valor do parâmetro `username` pelo seguinte objeto:

```json
{
    "username": {
        "$ne": ""
    },
    "password": "peter"
}
```

O operador `$ne` (not equal) seleciona valores diferentes daquele especificado.

**Resultado:** a aplicação permitiu realizar o login.

Esse comportamento indicou que o parâmetro `username` aceitava operadores do MongoDB, permitindo interferir na lógica da consulta de autenticação.

![Teste com operador $ne no parâmetro username](evidencias/04-operador-ne-no-username.png)

### 4.2. Teste com o operador $regex

Em seguida, substituí o operador anterior por `$regex`, utilizando o seguinte payload:

```json
{
    "username": {
        "$regex": "wien.*"
    },
    "password": "peter"
}
```

O operador `$regex` permite realizar correspondências utilizando expressões regulares.

**Resultado:** a aplicação também permitiu realizar o login com esse payload.

Esse teste demonstrou que era possível utilizar operadores diferentes para manipular a consulta de autenticação.

![Teste com operador $regex no parâmetro username](evidencias/05-teste-operador-regex.png)

### 4.3. Manipulação simultânea de username e password

Após confirmar que o operador `$ne` funcionava no parâmetro de usuário, apliquei a mesma lógica ao parâmetro de senha.

A requisição passou a utilizar:

```json
{
    "username": {
        "$ne": ""
    },
    "password": {
        "$ne": ""
    }
}
```

**Resultado:** dessa vez, a aplicação retornou um erro:

`Internal Server Error — Query returned unexpected number of records`

Esse comportamento indicou que a consulta estava retornando mais de um registro, pois as condições utilizadas correspondiam a múltiplos usuários.

![Teste com operador $ne nos parâmetros username e password](evidencias/06-operadores-ne-username-password.png)

![Resposta indicando quantidade inesperada de registros](evidencias/07-erro-multiplos-registros.png)

---

## 5. Identificação da conta administrativa

Com o comportamento anterior identificado, mantive o operador `$ne` no parâmetro `password` e alterei o parâmetro `username` para utilizar uma expressão regular direcionada à conta administrativa.

Payload utilizado:

```json
{
    "username": {
        "$regex": "admin.*"
    },
    "password": {
        "$ne": ""
    }
}
```

A expressão regular permitiu selecionar o usuário cujo nome corresponde ao padrão iniciado por `admin`, enquanto o operador `$ne` foi utilizado para manipular a condição da senha.

**Resultado:** a aplicação permitiu realizar a autenticação como administrador.

A resposta HTTP apresentou um redirecionamento para a área da conta administrativa, confirmando que a exploração havia funcionado.

![Exploração com $regex para identificar a conta administrativa](evidencias/08-identificacao-administrador-regex.png)

---

## 6. Acesso administrativo e conclusão do laboratório

Após obter a resposta de autenticação bem-sucedida, utilizei a opção **Open response in browser** no Burp Suite.

Em seguida, copiei a URL gerada e abri no navegador integrado do Burp para visualizar a resposta e acessar a área administrativa.

O laboratório confirmou a conclusão com a mensagem:

**Congratulations, you solved the lab!**

![Acesso à aplicação e confirmação de conclusão do laboratório](evidencias/09-acesso-administrador-lab-concluido.png)

---

## 7. Conclusão

Este laboratório demonstrou como a injeção de operadores NoSQL pode comprometer mecanismos de autenticação quando os dados recebidos pela aplicação são utilizados diretamente nas consultas ao MongoDB, sem validação adequada.

Durante a exploração, foi possível:

- Identificar a requisição responsável pela autenticação.
- Manipular os parâmetros `username` e `password`.
- Explorar o operador `$ne` para alterar as condições da consulta.
- Utilizar o operador `$regex` para realizar correspondências de nomes de usuário.
- Identificar o comportamento da aplicação diante de múltiplos registros retornados.
- Direcionar a consulta para a conta administrativa.
- Contornar a autenticação e acessar a conta administrator.

**Laboratório concluído com sucesso.**
