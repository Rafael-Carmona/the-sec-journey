# Relatório de Exploração da Aplicação Web – 10.10.0.14

## Objetivo

Identificar, compreender e explorar uma vulnerabilidade de **Command Injection** na aplicação web disponível em `10.10.0.14`, visando obter o conteúdo do arquivo de flag armazenado no servidor.

---

## 1. Análise Inicial da Aplicação

Ao acessar a aplicação, foi apresentada uma funcionalidade de **verificação de saúde do host** (“Host health check”), onde é possível inserir um endereço IP para execução de um `ping`.

Para validar o comportamento, inicialmente foi inserido um IP válido:


```php
127.0.0.1
```

A resposta exibiu a saída **pura** do comando `ping`, sem filtros, o que indicou que o backend executa chamadas de sistema diretamente. Isso levantou suspeita de possível **Command Injection**.

---

## 2. Comportamento do Campo de Entrada

Durante os testes, observou-se que o campo de input possuía uma limitação de caracteres, impedindo a inserção de comandos completos.  
Para contornar isso, o HTML foi inspecionado e modificado manualmente, permitindo a entrada de strings maiores e viabilizando testes adequados.

---

## 3. Teste de Injeção de Comando

O primeiro comando injetado foi:

```php
127.0.0.1; ls -la /
```


A saída retornada pela aplicação exibiu tanto a resposta do `ping` quanto a listagem de diretórios do sistema, confirmando que o backend concatenava o input diretamente em uma chamada ao sistema operacional, caracterizando **Command Injection**.

---

## 4. Localização e Leitura da Flag

Após confirmar a vulnerabilidade, iniciou-se a busca pela flag.  
Na listagem retornada, foi identificado o arquivo:

```php
flag.txt
```
Para leitura do conteúdo, foi executado:

```php
127.0.0.1; cat /flag.txt
```
A aplicação retornou:

```php
CS{C0mm4nd_1nj3ct10n_3asy}
```

---

## Conclusão

A exploração demonstrou que a aplicação executa comandos do sistema sem sanitizar a entrada fornecida pelo usuário, permitindo execução arbitrária.  
Essa falha possibilitou listar diretórios internos e acessar arquivos sensíveis, resultando na obtenção da flag presente no arquivo `/flag.txt`.

---

## Prints

As capturas de tela utilizadas durante o processo estão disponíveis na pasta:  
[./prints](./prints)
