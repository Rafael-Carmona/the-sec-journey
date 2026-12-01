
# SQL Injection Vulnerability Allowing Login Bypass

> Lab concluído na PortSwigger Web Security Academy

## Visão Geral

Este laboratório demonstra uma vulnerabilidade de SQL Injection presente no mecanismo de autenticação de uma aplicação web. A falha permite contornar a validação de senha e acessar contas sem conhecer suas credenciais legítimas.

O objetivo do desafio é obter acesso à conta do usuário `administrator`.

---

## Informações do Laboratório

| Campo       | Valor                                             |
| ----------- | ------------------------------------------------- |
| Plataforma  | PortSwigger Web Security Academy                  |
| Categoria   | SQL Injection                                     |
| Laboratório | SQL Injection Vulnerability Allowing Login Bypass |
| Dificuldade | Apprentice                                        |
| Status      | Concluído                                         |

---

## Objetivo

Realizar login como o usuário `administrator` explorando uma vulnerabilidade de SQL Injection no formulário de autenticação.

---

## Reconhecimento

Ao acessar a aplicação foi identificado um formulário de login contendo os seguintes campos:

- Username
- Password

Como o laboratório pertence à categoria SQL Injection, a etapa inicial consistiu em testar entradas capazes de alterar a lógica da consulta SQL executada pelo backend.

---

## Exploração

O payload foi inserido no campo **Username**:

```sql
administrator'--
```

No campo **Password** foi informado um valor arbitrário:

```text
qualquer senha
```

### Explicação

O caractere `'` fecha a string esperada pela consulta SQL.

A sequência `--` inicia um comentário SQL, fazendo com que tudo após ela seja ignorado pelo banco de dados.

Dessa forma, a verificação da senha deixa de ser processada, permitindo a autenticação apenas com o nome de usuário informado.

---

## Resultado

Após o envio do formulário, a aplicação concedeu acesso à conta administrativa.

### Evidências

**Mensagem apresentada pela aplicação:**

```text
Congratulations, you solved the lab!
```

**Usuário autenticado:**

```text
administrator
```

---

## Análise Técnica

Uma implementação vulnerável poderia utilizar uma consulta semelhante a:

```sql
SELECT * FROM users
WHERE username = 'administrator'
AND password = 'senha';
```

Ao inserir o payload utilizado durante o teste, a consulta passa a ignorar a condição relacionada à senha, permitindo o bypass da autenticação.

---

## Impacto

Em uma aplicação real, essa vulnerabilidade poderia permitir:

- Acesso não autorizado a contas de usuários;
- Comprometimento de contas administrativas;
- Escalada de privilégios;
- Vazamento de informações sensíveis;
- Controle total da aplicação.

---

## Mitigação

Para evitar esse tipo de vulnerabilidade recomenda-se:

- Utilizar consultas parametrizadas;
- Implementar Prepared Statements;
- Validar e sanitizar entradas;
- Utilizar ORM seguro;
- Aplicar o princípio do menor privilégio;
- Realizar testes periódicos de segurança.

### Exemplo Seguro

```sql
SELECT * FROM users
WHERE username = ?
AND password = ?;
```

---

## Conhecimentos Praticados

- SQL Injection
- Authentication Bypass
- SQL Comments
- Input Validation
- Secure Coding
- Web Application Security

---

## Conclusão

O laboratório demonstrou como uma falha simples na construção de consultas SQL pode comprometer completamente um mecanismo de autenticação.

A exploração foi realizada com sucesso utilizando uma única carga maliciosa no campo de usuário, permitindo acesso à conta administrativa e a conclusão do desafio.