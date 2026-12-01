
# Laboratório 04 — Recuperando Múltiplos Valores em uma Única Coluna

## 1. Objetivo

Explorar uma vulnerabilidade de SQL Injection no filtro de categoria de produtos para recuperar, por meio de um ataque UNION-based SQL Injection, os nomes de usuário e as senhas armazenados na tabela `users`.

Neste laboratório, os dois valores precisavam ser recuperados em uma única coluna. Para isso, foi utilizada a concatenação de strings, com o caractere `~` como separador entre o nome de usuário e a senha.

## 2. Reconhecimento da aplicação

A aplicação utilizada foi a mesma loja virtual dos laboratórios anteriores. Ao selecionar uma categoria de produtos, o endereço da página recebe um parâmetro que identifica a categoria selecionada.

Esse parâmetro foi utilizado como ponto de entrada para os testes de SQL Injection.

![Página inicial da loja virtual antes da exploração](evidencias/01-reconhecimento-da-loja.png)

## 3. Identificação da estrutura da consulta

Primeiro, foi determinado o número de colunas retornadas pela consulta original. O procedimento foi o mesmo utilizado nos laboratórios anteriores: testar consultas `UNION SELECT` com quantidades diferentes de valores `NULL` até encontrar uma quantidade aceita pela aplicação.

O resultado indicou que a consulta retornava **duas colunas**.

Em seguida, foi identificada qual das duas colunas aceitava dados do tipo texto. Para isso, foi realizado o teste com um valor textual na segunda posição:

```sql
'+UNION+SELECT+NULL,'abc'--
```

A aplicação aceitou o valor na segunda coluna, indicando que ela podia exibir dados textuais.

![Teste para identificar a coluna que aceita dados de texto](evidencias/02-identificacao-da-coluna-de-texto.png)

## 4. Recuperação de múltiplos valores em uma única coluna

Como a consulta retornava duas colunas e a segunda aceitava texto, foi possível utilizar essa posição para concatenar os campos `username` e `password` da tabela `users`.

A carga útil utilizada foi:

```sql
'+UNION+SELECT+NULL,username||'~'||password+FROM+users--
```

O operador `||` realiza a concatenação de strings. O caractere `~` foi inserido entre os campos para permitir distinguir o nome de usuário da senha no resultado.

A resposta da aplicação exibiu os valores concatenados. Entre eles, foi identificado o registro da conta administrativa:

```text
administrator~njbkbr5tzxh280dz5f3x
```

![Resultado da concatenação de username e password](evidencias/03-recuperacao-de-username-e-password.png)

## 5. Utilização das credenciais e conclusão

Com o nome de usuário e a senha recuperados, as credenciais foram anotadas temporariamente em um bloco de notas e utilizadas na página **My Account** para autenticar como administrador.

O acesso foi realizado com sucesso e a plataforma exibiu a confirmação de conclusão do laboratório: **“Congratulations, you solved the lab”**.

![Página My Account com o bloco de notas mostrando as credenciais utilizadas](evidencias/04-login-administrador-my-account.png)

## 6. Resultado

O laboratório foi concluído com sucesso. A exploração demonstrou como um ataque UNION-based SQL Injection pode recuperar múltiplos campos mesmo quando a consulta permite retornar apenas uma coluna textual: os valores são concatenados em uma única expressão, com um separador que facilita sua identificação.

### Resumo técnico

- **Ponto de entrada:** parâmetro de categoria de produtos.
- **Técnica:** UNION-based SQL Injection.
- **Número de colunas retornadas pela consulta:** 2.
- **Coluna que aceita texto:** segunda coluna.
- **Tabela consultada:** `users`.
- **Campos recuperados:** `username` e `password`.
- **Método de concatenação:** operador `||`.
- **Separador utilizado:** `~`.
- **Resultado:** recuperação das credenciais administrativas e conclusão do laboratório.
```
