# Análise de Vulnerabilidade XSS Reflected  
**Host analisado:** 10.10.0.5  
**Desafio:** Identificar e demonstrar uma falha de Cross-Site Scripting (XSS) do tipo *reflected*.

---

## Descrição Geral

O alvo do desafio era uma aplicação web simples, acessada via HTTP, simulando uma página de contato. O formulário continha três campos:

- **Name**
- **Email**
- **Message**

Após o envio, a aplicação retornava para a mesma página, exibindo uma mensagem de confirmação personalizada com os dados enviados.

Durante a análise, foi possível observar que os valores fornecidos pelo usuário eram refletidos diretamente na resposta da aplicação e também visíveis nos parâmetros da URL, sem qualquer tratamento ou sanitização. Esse comportamento era um forte indicativo de vulnerabilidade XSS do tipo *reflected*.

---

## Identificação da Vulnerabilidade

Ao modificar manualmente o parâmetro `name` diretamente na URL, percebeu-se que o valor alterado era refletido na mensagem de confirmação exibida pela aplicação.  
Como parte do teste, foram inseridas diferentes tags HTML até que a aplicação demonstrou aceitar conteúdo interpretável pelo navegador.

A partir disso, foi possível injetar um script de alerta dentro do parâmetro `name`.  
O código foi executado pelo navegador, exibindo uma janela de alerta — evidência clara da vulnerabilidade XSS Reflected.


Após a execução do código, a aplicação recarregou a página normalmente e revelou a *flag* do desafio, confirmando o sucesso da exploração.

---

## 🧪 Metodologia Utilizada

- A análise foi realizada exclusivamente através do navegador.
- Não foram utilizadas ferramentas externas ou scanners automáticos.
- Todo o processo consistiu em:
  - Acessar a aplicação.
  - Enviar o formulário.
  - Manipular parâmetros na URL.
  - Testar como a aplicação refletia dados fornecidos.
  - Verificar se era possível injetar conteúdo interpretável pelo navegador.

---

## Evidências

Veja as evidências capturados durante a operação. [Clique aqui para ser redirecionado para a pasta](./prints)


## Conclusão

A aplicação apresentou uma vulnerabilidade XSS refletida causada pela falta de sanitização dos dados recebidos via parâmetros GET. Ao permitir que conteúdo fornecido pelo usuário fosse diretamente interpretado na resposta, tornou-se possível demonstrar a execução de código arbitrário no navegador.

O desafio foi concluído com sucesso ao comprovar a falha e recuperar a *flag* disponibilizada pelo servidor vulnerável.

---
