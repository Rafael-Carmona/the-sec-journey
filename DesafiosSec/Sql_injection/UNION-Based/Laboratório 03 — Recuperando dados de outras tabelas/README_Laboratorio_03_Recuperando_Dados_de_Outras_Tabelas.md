
# Laboratório 03 — Recuperando Dados de Outras Tabelas

## 1. Identificação do laboratório

- **Técnica:** UNION-based SQL Injection
- **Plataforma:** PortSwigger Web Security Academy
- **Desafio:** SQL injection UNION attack, retrieving data from other tables
- **Ponto vulnerável:** Filtro de categoria dos produtos

## 2. Reconhecimento da aplicação

A aplicação é uma loja virtual semelhante à utilizada nos laboratórios anteriores. Nesta versão, os produtos são apresentados com nome e descrição, sem a exibição de preços ou links de detalhes como na aplicação anterior.

O teste foi realizado na categoria **Accessories**, utilizando o parâmetro de categoria como ponto de injeção.

![Página inicial da loja virtual e produtos](evidencias/01-reconhecimento-da-loja.png)

## 3. Determinação do número de colunas

A primeira etapa foi descobrir quantas colunas eram retornadas pela consulta original.

Foram realizados os seguintes testes:

- `UNION SELECT NULL` — a aplicação retornou erro.
- `UNION SELECT NULL,NULL` — a aplicação aceitou a consulta.
- `UNION SELECT NULL,NULL,NULL` — a aplicação retornou erro.

Com isso, foi determinado que a consulta original retorna **duas colunas**.

![Teste confirmando que a consulta retorna duas colunas](evidencias/02-determinacao-das-duas-colunas.png)

## 4. Recuperação dos dados da tabela users

O enunciado informou que o banco de dados continha uma tabela chamada `users`, com duas colunas: `username` e `password`.

Com essas informações e a quantidade de colunas já determinada, foi realizada a consulta UNION para recuperar os nomes de usuários e suas respectivas senhas.

```sql
' UNION SELECT username, password FROM users--
```

A aplicação retornou os dados da tabela `users`, permitindo visualizar as credenciais armazenadas.

![Dados recuperados da tabela users](evidencias/03-recuperacao-de-username-e-password.png)

## 5. Identificação da conta administrativa

Entre os registros recuperados, havia três usuários. Como o objetivo era acessar a aplicação como administrador, foi necessário identificar qual registro correspondia a essa conta.

As credenciais foram anotadas temporariamente para facilitar a utilização no próximo passo.

![Anotação dos usuários e credenciais recuperados](evidencias/04-anotacao-das-credenciais.png)

## 6. Autenticação com a conta administrativa

Após identificar as credenciais do administrador, foi realizado o login na aplicação.

![Login utilizando as credenciais da conta administrativa](evidencias/05-login-com-conta-administrativa.png)

## 7. Resultado e conclusão

**Status: Laboratório concluído.**

Após recuperar os dados da tabela `users` e utilizar as credenciais da conta administrativa, o acesso foi realizado com sucesso. A plataforma exibiu a confirmação de conclusão do laboratório.

![Mensagem de confirmação de que o laboratório foi resolvido](evidencias/06-laboratorio-concluido.png)

## 8. Aprendizados

Este laboratório permitiu praticar a recuperação de informações armazenadas em outra tabela do banco de dados utilizando UNION-based SQL Injection.

As principais etapas foram:

1. Determinar a quantidade de colunas retornadas pela consulta original.
2. Utilizar os nomes conhecidos da tabela e de suas colunas para recuperar informações.
3. Analisar os registros retornados e identificar a conta administrativa.
4. Utilizar as credenciais recuperadas para autenticar-se e concluir o desafio.

O exercício demonstrou como uma vulnerabilidade UNION-based SQL Injection pode permitir a leitura de dados armazenados em outras tabelas, inclusive informações de autenticação.
