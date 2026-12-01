# Relatório de Exploração - Fake Bank

## 📌 Resumo

Foi possível identificar um endpoint administrativo exposto através de enumeração de diretórios. Esse endpoint permitia manipulação direta de valores financeiros sem autenticação.

---

## 🔍 Passo a passo

### 1. Enumeração
Executado:

dirb http://fakebank.thm

Resultado relevante:

+ /bank-deposit (200)

---

### 2. Análise

O endpoint revelou um painel administrativo com funcionalidades de depósito.

---

### 3. Exploração

- Seleção de conta (ex: 8881)
- Inserção de valor (ex: 2000 USD)
- Execução do depósito

---

### 4. Resultado

Sistema confirmou sucesso com a mensagem:

**BANK-HACKED**

---

## 💥 Impacto

- Acesso não autorizado ao painel admin
- Violação de integridade financeira

---

## 🛡️ Mitigação

- Implementar autenticação obrigatória
- Controle de acesso baseado em roles
- Ocultação de endpoints sensíveis