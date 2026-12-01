# SQL Injection Manual - Hak5 Store

## Sobre o laboratório

Este laboratório faz parte do curso da **Hacking Club** e tem como objetivo praticar a exploração manual de uma vulnerabilidade de SQL Injection.

O cenário simula uma loja virtual chamada **Hak5 Store**, contendo alguns produtos relacionados à área de segurança ofensiva. Todo o processo foi realizado manualmente, sem o uso de ferramentas automatizadas.

---

# Reconhecimento Inicial

Ao acessar o laboratório, é possível visualizar uma página simples contendo um campo de busca e alguns produtos cadastrados.

## Captura de Tela 01 - Página Inicial

![Página Inicial](img/01-home.png)

---

# Identificando a Vulnerabilidade

O primeiro passo foi verificar se o campo de busca estava vulnerável a SQL Injection.

Ao inserir uma condição lógica sempre verdadeira, a aplicação retornou todos os produtos cadastrados, independentemente do termo pesquisado.

Isso indicava que a entrada fornecida estava sendo interpretada pelo banco de dados.

## Evidência

A busca normalmente não retorna resultados para palavras aleatórias. Porém, ao utilizar uma condição lógica válida, os produtos continuaram sendo exibidos.

## Captura de Tela 02 - Confirmação da SQL Injection

![Confirmação da SQL Injection](img/02-sqli-confirmation.png)

---

# Descobrindo a Quantidade de Colunas

Após confirmar a vulnerabilidade, o próximo passo foi descobrir quantas colunas eram retornadas pela consulta original.

Para isso, realizei testes incrementando gradualmente o índice utilizado pela cláusula ORDER BY.

Os testes apresentaram o seguinte comportamento:

* ORDER BY 1 → Funcionando
* ORDER BY 2 → Funcionando
* ORDER BY 3 → Funcionando
* ORDER BY 4 → Funcionando
* ORDER BY 5 → Nenhum resultado retornado

Com base nesse comportamento, concluí que a consulta original possuía 4 colunas.

## Captura de Tela 03 - Descoberta das Colunas

![Descoberta das Colunas](img/03-order-by.png)

---

# Identificando a Coluna Refletida

Com a quantidade de colunas identificada, realizei um teste utilizando UNION SELECT para descobrir quais posições eram refletidas na interface da aplicação.

Após a execução do teste, um novo item passou a ser exibido na página.

Isso confirmou que era possível utilizar a consulta UNION para exibir dados arbitrários dentro do resultado retornado pela aplicação.

## Captura de Tela 04 - Teste com UNION SELECT

![Teste UNION SELECT](img/04-union-select.png)

---

# Coletando Informações do Banco de Dados

Com a coluna refletida identificada, comecei a substituir os valores exibidos por informações do próprio banco de dados.

As primeiras informações obtidas foram:

* Sistema Gerenciador de Banco de Dados: MariaDB
* Versão: 10.5.11

## Captura de Tela 05 - Identificação do SGBD

![Informações do Banco](img/05-db-version.png)

---

# Descobrindo o Nome do Banco

O próximo passo foi identificar qual banco de dados estava sendo utilizado pela aplicação.

O resultado retornado revelou:

* Banco de Dados: cs

## Captura de Tela 06 - Nome do Banco

![Nome do Banco](img/06-database.png)

---

# Descobrindo o Usuário do Banco

Após identificar o banco de dados, realizei a enumeração do usuário responsável pela conexão da aplicação.

Informação encontrada:

* Usuário: webapp@localhost

## Captura de Tela 07 - Usuário do Banco

![Usuário do Banco](img/07-user.png)

---

# Enumerando as Tabelas

Com o nome do banco de dados identificado, iniciei a enumeração das tabelas existentes.

Foram encontradas duas tabelas:

* products
* flag

## Captura de Tela 08 - Enumeração das Tabelas

![Tabelas Encontradas](img/08-tables.png)

---

# Enumerando as Colunas da Tabela Products

Após identificar as tabelas, passei a enumerar suas colunas.

A tabela products continha os seguintes campos:

* ID
* NAME
* DESCRIPTION
* PRICE

## Captura de Tela 09 - Colunas da Tabela Products

![Colunas Products](img/09-products-columns.png)

---

# Enumerando as Colunas da Tabela Flag

Em seguida, realizei o mesmo processo para a tabela flag.

Foram encontrados os seguintes campos:

* ID
* NAME

## Captura de Tela 10 - Colunas da Tabela Flag

![Colunas Flag](img/10-flag-columns.png)

---

# Obtendo a Flag

Com a estrutura da tabela flag identificada, bastou consultar o conteúdo armazenado na coluna NAME.

O valor retornado foi:

```text
CS{SQL1_M4nu4l_4tt4ck}
```

## Captura de Tela 11 - Flag Obtida

![Flag Obtida](img/11-flag.png)

---

# Informações Obtidas

| Item                | Valor                        |
| ------------------- | ---------------------------- |
| SGBD                | MariaDB                      |
| Versão              | 10.5.11                      |
| Banco de Dados      | cs                           |
| Usuário             | webapp@localhost             |
| Tabelas             | products, flag               |
| Colunas da products | ID, NAME, DESCRIPTION, PRICE |
| Colunas da flag     | ID, NAME                     |
| Flag                | CS{SQL1_M4nu4l_4tt4ck}       |

---

# Conclusão

Este laboratório permitiu praticar todo o processo de exploração manual de uma SQL Injection, desde a identificação inicial da vulnerabilidade até a enumeração completa do ambiente e obtenção da informação alvo.

Durante a atividade foi possível reforçar conceitos importantes como:

* Validação de vulnerabilidades SQL Injection;
* Enumeração manual de estruturas de banco de dados;
* Identificação de colunas refletidas;
* Descoberta de tabelas e colunas;
* Extração de informações de forma controlada em ambiente de treinamento.

Foi uma excelente prática para compreender como falhas de validação de entrada podem expor informações sensíveis quando consultas SQL são construídas de forma insegura.
