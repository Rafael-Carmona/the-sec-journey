# Análise de Vulnerabilidade XSS Stored
**Host analisado:** 10.10.0.5  
**Desafio:** Identificar e demonstrar uma falha de Cross-Site Scripting (XSS) do tipo *stored*.

---

## Descrição Geral

O alvo consistia em uma aplicação web simples, acessada via HTTP, que simulava uma caixa de comentários. Cada comentário enviado permanecia visível para todos os usuários que acessassem a página, sendo exibido diretamente no HTML sem qualquer mecanismo de sanitização ou filtragem.

Durante a avaliação, observou‑se que os comentários eram inseridos no código‑fonte no formato:
```html
<li>comentario exposto</li>
```
Esse comportamento indicava que o conteúdo fornecido pelo usuário era refletido integralmente no documento HTML, representando um forte indício de vulnerabilidade XSS do tipo *stored*.

---

## Identificação da Vulnerabilidade

O primeiro teste consistiu no envio de um comentário contendo a tag `<b>estou em negrito</b>`. Após a atualização da página, o texto realmente apareceu em negrito, confirmando que o navegador interpretava o HTML inserido.

Com essa confirmação, foi possível avançar para uma prova de conceito utilizando um *payload* JavaScript simples. O script foi processado pelo navegador e exibiu uma janela de alerta, demonstrando de maneira inequívoca a exploração bem‑sucedida de um XSS armazenado.

Após a execução, a aplicação recarregou normalmente e revelou a *flag* do desafio, encerrando o processo de exploração.

---

## Metodologia Utilizada

A análise foi conduzida exclusivamente pelo navegador, sem o auxílio de ferramentas automatizadas. O processo envolveu:

- Acesso direto à aplicação.
- Envio de comentários para observar o comportamento no DOM.
- Inserção de conteúdo manipulável para verificar renderização.
- Testes progressivos até alcançar a execução de scripts.
- Validação final da falha por meio do alerta do navegador.

---

## Evidências

As capturas de tela realizadas durante a operação estão disponíveis na pasta correspondente. [Clique aqui para abrir](./prints).

---

## Conclusão

A aplicação apresentou uma vulnerabilidade XSS do tipo *stored* devido à ausência completa de filtros, validação ou sanitização do conteúdo inserido pelo usuário. Qualquer dado enviado era incorporado diretamente ao HTML, permitindo a execução arbitrária de scripts no navegador de quem acessasse a página. Essa falha compromete a integridade da aplicação, abre espaço para ataques persistentes e expõe usuários a riscos como roubo de sessão, redirecionamentos maliciosos e manipulação do conteúdo exibido.

