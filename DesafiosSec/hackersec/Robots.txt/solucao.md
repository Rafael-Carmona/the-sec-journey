# Solução — Desafio Robots (HackerSec)

⚠️ Este desafio foi realizado em ambiente controlado e todos os dados são fictícios.

## Visão Geral
O objetivo era analisar o arquivo `robots.txt` exposto na aplicação e identificar caminhos que pudessem revelar arquivos sensíveis. Entre esses arquivos, um deles continha a senha necessária para completar o desafio.

## Passo a passo

### 1. Preparação do ambiente
O trabalho foi feito em uma máquina **Kali Linux** executando em **VirtualBox**.

Criou-se um arquivo com a lista de caminhos encontrados no `robots.txt`:

```bash
echo "/backup.zip
/adminpanel
/documentos_fiscais
/old_site
/user_data.csv
/temp_files
/admin.html
/readme_bkp.txt
/config.old
/log_error_old
/secret.html
/not_a_flag
/definitely_not_the_flag
/nada_aqui
/login.html" > lista.txt
```

### 2. Varredura dos arquivos listados
Para automatizar a verificação de cada caminho, utilizou-se `curl` combinado com `xargs`:

```bash
xargs -I {} curl -i https://capturetheflag.com.br/challenge{} < lista.txt
```

Esse comando percorreu cada linha do arquivo e realizou requisições HTTP diretamente ao servidor.

### 3. Análise da resposta
Durante a varredura, a maioria dos caminhos retornou **404**. Contudo, um deles retornou uma página válida contendo a senha:

```html
<!DOCTYPE html>
<html lang="pt-br">
<head>
  <meta charset="UTF-8">
  <title>Arquivo Ultra Secreto</title>
</head>
<body>
  <p>A senha secreta é: <b>hackersec_hiddenrobot</b></p>
</body>
</html>
```

### 4. Resultado final
A senha encontrada foi:

**hackersec_hiddenrobot**

## Encerramento
O exercício demonstra como arquivos públicos e aparentemente inofensivos podem expor caminhos sensíveis, reforçando a importância de boas práticas de segurança e configuração adequada de servidores web.

