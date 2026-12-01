
# Reflected XSS into HTML Context (PortSwigger Lab)

## Visão Geral

Este laboratório da PortSwigger Web Security Academy https://portswigger.net/web-security/cross-site-scripting/reflected explorou uma vulnerabilidade clássica de **Reflected Cross-Site Scripting (XSS)** em um contexto HTML sem qualquer sanitização.

O objetivo era identificar um parâmetro vulnerável, compreender como o dado do usuário era refletido na página e executar JavaScript arbitrário no navegador.

---
![paginaprincipal](img/paginainicial.png)

## 1. Identificação do ponto vulnerável


O servidor pegava o valor enviado no parâmetro:

```url
?search=
```

Então durante os testes: eu coloquei "lion"

```url
?search=Lion
```

O valor apareceu refletido na página.

Isso indicou:

- Reflexão direta.
- Ausência de encoding.
- Possível execução de payloads HTML/JS.

---

## 2. Exploração da vulnerabilidade

Payload utilizado:

```html
<script>alert()</script>
```

URL explorada:

```url
/?search=<script>alert()</script>
```

Resultado:

- O navegador executou JavaScript arbitrário.
- O laboratório foi concluído.
- O alerta confirmou a execução do código.

---

# Conceitos Técnicos Consolidados

| Conceito                | Entendimento                                           |
| ----------------------- | ------------------------------------------------------ |
| Reflected XSS           | Entrada do usuário refletida imediatamente na resposta |
| HTML Context            | Dados inseridos diretamente dentro do HTML             |
| Payload Injection       | Inserção de JavaScript malicioso                       |
| Input Reflection        | Reflexão insegura de parâmetros                        |
| Client-Side Execution   | Execução de código no navegador da vítima              |
| Lack of Output Encoding | Ausência de escaping/sanitização                       |

---


# Ferramentas Utilizadas

- Navegador Chrome
- PortSwigger Web Security Academy
- Testes manuais de payload

---

# Conclusão

O laboratório demonstrou uma vulnerabilidade clássica de Reflected XSS causada por ausência de sanitização e encoding.

A exploração foi validada com execução arbitrária de JavaScript no navegador.

O exercício fortaleceu entendimento sobre:

- Parsing HTML
- Contextos de injeção
- Reflexão insegura
- Execução client-side
- Superfície de ataque web


