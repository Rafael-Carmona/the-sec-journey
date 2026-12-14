
# Error-Based SQL Injection

> Estudo prático realizado no **PortSwigger Web Security Academy**, no laboratório **Visible error-based SQL injection**.

## Objetivo

Investigar uma vulnerabilidade de SQL Injection baseada em erros (*Error-Based SQLi*), compreender como mensagens detalhadas do banco de dados podem expor informações internas e concluir o laboratório em ambiente acadêmico autorizado.

## Ambiente e ferramentas

- **Plataforma:** PortSwigger Web Security Academy
- **Laboratório:** Visible error-based SQL injection
- **Ferramenta:** Burp Suite (Proxy e Repeater)
- **Ponto de entrada analisado:** Cookie `TrackingId`
- **Banco de dados:** PostgreSQL

## 1. Como funciona Error-Based SQL Injection?

Em uma SQL Injection baseada em erros, a aplicação expõe mensagens detalhadas produzidas pelo banco de dados. Quando uma entrada controlada pelo usuário é incorporada indevidamente a uma consulta SQL, essas mensagens podem revelar detalhes sobre a consulta e, em determinadas condições, valores armazenados no banco.

Neste laboratório, o comportamento foi explorado por meio do cookie `TrackingId`.

O diferencial em relação a uma injeção em campo de pesquisa é o local da entrada vulnerável: **um cookie enviado pelo navegador**.

Cookies também são dados recebidos do cliente. Portanto, não devem ser considerados confiáveis apenas por serem enviados automaticamente pelo navegador.

## 2. Identificação do ponto de entrada

Com o navegador integrado do Burp Suite, acessei o laboratório e localizei uma requisição `GET /` que continha o cookie `TrackingId`.

A requisição foi enviada ao Repeater para permitir a alteração controlada do valor do cookie e a observação das respostas.

![Laboratório Visible error-based SQL injection](evidencias/01-laboratorio.png)

![Laboratório enviado ao Repeater](evidencias/02-laboratorio_enviado.png)

## 3. Análise das respostas de erro

### 3.1 Identificação do contexto SQL

A inclusão de uma aspa simples no valor de `TrackingId` provocou uma mensagem de erro indicando uma *string literal* não terminada. A resposta também expôs parte da consulta SQL executada.

Isso indicou que o valor do cookie estava sendo inserido em um contexto de string delimitado por aspas simples.

![Resposta com erro de string não terminada](evidencias/02-erro-string-nao-terminada.png)

### 3.2 Verificação da estrutura da consulta

Em seguida, foi utilizado um marcador de comentário SQL para desconsiderar o restante da instrução original. A ausência do erro de sintaxe indicou que a consulta passou a ser interpretada corretamente.

Depois, uma subconsulta simples foi introduzida e seu resultado convertido para inteiro com `CAST`. A resposta apontou que a expressão usada após `AND` precisava ser booleana. A comparação `1=` foi adicionada para formar uma condição lógica.

Essas respostas permitiram compreender o contexto em que a entrada era processada e ajustar a expressão de teste.

![Teste de condição e conversão com CAST](evidencias/03-teste-cast.png)

### 3.3 Identificação do problema de múltiplas linhas

Ao adaptar a subconsulta para consultar nomes de usuário na tabela `users`, o banco retornou o erro:

```text
ERROR: more than one row returned by a subquery used as an expression
```

A mensagem indicou que a subconsulta estava retornando mais de uma linha, embora aquele contexto esperasse um único valor.

A consulta foi então limitada a uma linha. A resposta passou a revelar um erro de conversão de tipo contendo o valor retornado pela subconsulta.

![Erro indicando retorno de mais de uma linha](evidencias/04-multiplas-linhas.png)

### 3.4 Exposição de dados por erro de conversão

A resposta do banco revelou:

```text
ERROR: invalid input syntax for type integer: "administrator"
```

O valor `administrator` apareceu na mensagem porque o resultado textual da subconsulta foi convertido para inteiro. O erro de conversão acabou expondo o conteúdo retornado pelo banco.

O mesmo princípio foi utilizado para observar o valor do campo `password` do primeiro registro retornado pela consulta.

![Mensagem de erro revelando o nome de usuário](evidencias/05-usuario-administrator.png)

![Mensagem de erro revelando o valor do campo password](evidencias/06-extracao-password.png)

> **Observação:** as capturas documentam um laboratório acadêmico controlado. Não reutilize técnicas ou credenciais em sistemas sem autorização explícita.

## 4. Resultado do laboratório

Com o valor obtido no laboratório, foi possível autenticar-se como `administrator` e concluir o desafio.

**Status: concluído.**

![Autenticação no laboratório após a exploração](evidencias/07-login-administrator.png)

Se quiser comprovar visualmente a conclusão, adicione uma captura da mensagem “Congratulations, you solved the lab!” com o nome `08-lab-concluido.png`.

## 5. Causa raiz

A causa raiz desse tipo de vulnerabilidade é a construção de consultas SQL de forma que dados controlados pelo usuário possam alterar a estrutura da instrução executada.

Neste caso, o ponto de entrada observado foi o cookie `TrackingId`. O fato de a entrada estar em um cookie, e não em um campo visível da página, não muda o princípio: **todo dado recebido do cliente deve ser tratado como não confiável**.

Mensagens de erro detalhadas também aumentam o impacto da falha, pois podem revelar informações sobre a consulta, o SGBD e os dados processados.

## 6. Mitigação

A principal defesa contra SQL Injection é utilizar **consultas parametrizadas (*prepared statements*)**, mantendo a instrução SQL separada dos valores fornecidos pelo usuário.

A proteção deve ser aplicada a todas as entradas que participam de consultas ao banco, incluindo:

- Parâmetros de URL e campos de formulários;
- Cookies, como `TrackingId`;
- Cabeçalhos HTTP e demais dados recebidos do cliente.

Também é importante:

- Não concatenar entradas do usuário diretamente em instruções SQL;
- Não depender apenas de filtros ou bloqueios de caracteres;
- Usar listas de permissão quando identificadores SQL dinâmicos forem necessários;
- Restringir os privilégios da conta utilizada pela aplicação;
- Registrar detalhes técnicos dos erros apenas em logs internos;
- Retornar ao usuário mensagens genéricas, sem expor consultas, estrutura ou dados do banco.

### Relação com o estudo de UNION-Based SQL Injection

A defesa central é a mesma apresentada no meu estudo de UNION-Based SQL Injection: separar código SQL e dados por meio de consultas parametrizadas.

A diferença deste laboratório está na superfície de entrada explorada — o cookie `TrackingId` — e no canal de exposição utilizado: as mensagens de erro do banco.

O estudo de mitigação pode ser consultado no material de [UNION-Based SQL Injection](../Union-Based/UNION-Based-SQL-Injection.pdf).

## 7. Aprendizados

- Um cookie pode ser um ponto de entrada para SQL Injection.
- Mensagens de erro detalhadas podem revelar o contexto da consulta e valores retornados pelo banco.
- Erros de sintaxe, de cardinalidade e de conversão de tipos fornecem pistas diferentes sobre o processamento da consulta.
- A parametrização deve ser aplicada independentemente de onde a entrada do usuário é recebida.
- A aplicação deve evitar expor erros internos do banco de dados nas respostas HTTP.

## 8. Referências

- [PortSwigger Web Security Academy — SQL Injection](https://portswigger.net/web-security/sql-injection)
- [PortSwigger — Visible error-based SQL injection](https://portswigger.net/web-security/sql-injection/blind/lab-sql-injection-visible-error-based)
- [OWASP — SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)

---

**Escopo:** atividade realizada em laboratório educacional autorizado da PortSwigger Web Security Academy.
