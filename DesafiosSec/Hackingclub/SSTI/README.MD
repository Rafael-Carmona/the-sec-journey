# CTF Write-up — SSTI (Twig) → RCE

**Plataforma:** Hacking Club  
**Curso:** Web Hacking  
**Categoria:** Web  
**Vulnerabilidade:** Server-Side Template Injection (Twig)  
**Impacto:** Remote Code Execution (RCE)

---

## 📌 Descrição do Desafio

O desafio consiste em uma aplicação web simples de inscrição em newsletter.  
O usuário fornece um e-mail e a aplicação retorna uma mensagem personalizada:

> “Obrigado, <nome>”

O valor informado é refletido tanto na resposta da aplicação quanto na URL, através de um parâmetro GET.

Objetivo final: **capturar a flag**.

---

## 🔎 Reconhecimento

A aplicação não exige autenticação e aceita qualquer valor no campo de e-mail.

Após o envio, a URL assume o formato:

```perl
http://10.10.0.19/?email=usuario%40gmail.com
```

O valor do parâmetro `email` é processado no servidor e renderizado dinamicamente na resposta.

![Print 1](/SSTI/prints/print1.png)
  
![Print 2](/SSTI/prints/print2.png)


---

## 🧪 Identificação da Vulnerabilidade (SSTI)

Para testar a possibilidade de Server-Side Template Injection, o valor do parâmetro `email` foi substituído pela expressão:

```
{{7*7}}
```

Ao recarregar a página, a aplicação respondeu com:

> “Obrigado 49”

Isso confirma que a entrada do usuário está sendo **avaliada pelo mecanismo de template no servidor**, caracterizando uma SSTI.

![Print 3](/SSTI/prints/print3.png)

---

## 🧠 Identificação do Template Engine

O uso de expressões com `{{ }}` e a avaliação correta da operação matemática indicam que o mecanismo de template utilizado é **Twig**.

Com isso, foi possível utilizar payloads específicos para exploração do Twig.

---

## 🚀 Exploração — Registro da Função `system`

O primeiro passo para alcançar execução de comandos foi registrar a função `system` como callback no contexto interno do template, utilizando o objeto `_self`.

Essa etapa prepara o ambiente para execução de comandos, não gerando saída visível imediata.

![Print 4](/SSTI/prints/print4.png)

---

## 💥 Execução Remota de Comandos (RCE)

Após o registro da função, foi possível executar comandos do sistema utilizando `getFunction`.

O primeiro comando executado foi:

```bash
id
```

A resposta confirmou a execução remota de comandos no servidor, com o resultado sendo renderizado diretamente na aplicação.

![Print 5](/SSTI/prints/print5.png)

---

## 🏁 Captura da Flag

Com a RCE confirmada, foram executados comandos para enumeração do sistema:

```bash
ls /
```

Após localizar o arquivo da flag, seu conteúdo foi lido com:

```bash
cat /flag.txt
```

A aplicação retornou o conteúdo da flag diretamente na resposta.

![Print 6](/SSTI/prints/print6.png)  
![Print 7](/SSTI/prints/print7.png)

---

## ✅ Conclusão

Uma vulnerabilidade de **Server-Side Template Injection em Twig** permitiu que um simples campo de e-mail fosse explorado até o ponto de **execução remota de comandos no servidor**, resultando na captura da flag.

O impacto da falha é crítico, permitindo controle total do sistema sem autenticação.

---

## 🧠 Lições Aprendidas

- Entrada do usuário nunca deve ser renderizada diretamente em templates.
- Template engines devem operar em modo restrito.
- SSTI frequentemente leva a RCE quando mal configurada.

---
