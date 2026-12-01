> ⚠️ Este desafio foi realizado em ambiente de laboratório (HackerSec). Todos os dados são fictícios.

# 09 - Robots

**Plataforma:** HackerSec  
**Categoria:** Forensics / Stego / Decoding  
**Nível:** Iniciante  
**Pontuação:** 12 pontos  
**Status:** Resolvido  

## TL;DR
O robots.txt está exposto; ele lista caminhos que não deveriam ser indexados. Dentro de algum desses caminhos/arquivos há uma senha. O objetivo é abrir os caminhos listados, encontrar o arquivo sensível e extrair a senha.

## Descrição
Durante uma análise em uma aplicação web, nossa equipe percebeu que o arquivo de controle de indexação robots.txt está exposto publicamente. Este arquivo serve para orientar motores de busca sobre quais arquivos ou páginas não devem ser indexados. Às vezes, pode acabar revelando informações sensíveis.


## Artefatos
- `solucao.md` — passo a passo técnico e comandos.  
