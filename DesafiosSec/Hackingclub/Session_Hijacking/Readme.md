# Session Hijacking - Login Application

## Sobre o Laboratório

Este laboratório faz parte da plataforma **Hacking Club** e tem como objetivo demonstrar uma vulnerabilidade de **Session Hijacking** causada pelo armazenamento inadequado de identificadores de sessão.

O cenário apresenta uma aplicação simples de autenticação onde é possível assumir a sessão de outro usuário utilizando um identificador de sessão válido encontrado no servidor.

---

# Reconhecimento Inicial

Ao acessar a aplicação, é exibida apenas uma página de login contendo os campos de usuário e senha.

Nenhuma informação adicional é apresentada ao visitante.

## Captura de Tela 01 - Página Inicial

![Página Inicial](img/01-login-page.png)

---

# Enumerando Arquivos de Sessão

Durante a análise da aplicação, foi identificado um diretório acessível contendo arquivos de sessão armazenados pelo servidor.

Ao acessar esse diretório, foi possível visualizar múltiplos arquivos de sessão disponíveis publicamente.

Esse comportamento já representa um problema de segurança, pois arquivos de sessão não deveriam estar acessíveis diretamente através da aplicação web.

## Captura de Tela 02 - Diretório de Sessões

![Diretório de Sessões](img/02-session-directory.png)

---

# Analisando uma Sessão Existente

Ao abrir um dos arquivos encontrados, foi possível visualizar seu conteúdo.

A sessão analisada indicava que o usuário associado já estava autenticado.

Em outras palavras, o próprio arquivo revelava que aquela sessão já possuía um login válido.

## Evidência Encontrada

```text
auth|b:1;
```

A presença desse valor indicava que o estado de autenticação daquela sessão estava ativo.


# Identificando Minha Sessão Atual

Após encontrar uma sessão autenticada, o próximo passo foi identificar qual sessão estava sendo utilizada pelo meu navegador.

Utilizando as ferramentas de desenvolvedor do Firefox, foi possível visualizar o cookie PHPSESSID armazenado localmente.

## Captura de Tela 03 - Cookie da Sessão

![Cookie Atual](img/03-session-file.png)

---

# Substituindo o Identificador de Sessão

Com o identificador da minha sessão identificado e uma sessão autenticada disponível no servidor, alterei manualmente o valor do cookie.

O novo valor passou a ser o mesmo identificador encontrado anteriormente no diretório de sessões.

Essa alteração fez com que meu navegador passasse a apresentar-se para a aplicação como o usuário dono daquela sessão.

## Captura de Tela 04 - Alteração do Cookie

![Alteração da Sessão](img/04-current-session.png)

---

# Obtendo Acesso

Após atualizar a página, a aplicação passou a reconhecer a sessão autenticada.

Sem a necessidade de credenciais válidas, foi possível acessar a área administrativa da aplicação utilizando a sessão previamente encontrada.

## Captura de Tela 05 - Acesso Obtido

![Acesso Administrativo](img/05-admin-access.png)

---

# Resumo da Vulnerabilidade

| Item                    | Resultado                         |
| ----------------------- | --------------------------------- |
| Tipo de Vulnerabilidade | Session Hijacking                 |
| Vetor Inicial           | Exposição de arquivos de sessão   |
| Informação Exposta      | Identificadores de sessão válidos |
| Impacto                 | Assunção de sessão autenticada    |
| Resultado Final         | Acesso à área administrativa      |

---

# Causa Raiz

A vulnerabilidade ocorreu porque:

* Os arquivos de sessão estavam acessíveis publicamente;
* O identificador da sessão podia ser reutilizado por outro usuário;
* Não existia proteção contra reutilização de sessões;
* A aplicação confiava exclusivamente no valor armazenado no cookie.

---

# Conclusão

Este laboratório demonstrou como uma falha aparentemente simples na proteção de sessões pode resultar em comprometimento completo da autenticação da aplicação.

A exposição de arquivos de sessão permitiu identificar um identificador válido e reutilizá-lo para assumir uma sessão autenticada já existente.

A atividade foi útil para compreender na prática a importância da proteção adequada de sessões, armazenamento seguro de cookies e restrição de acesso a arquivos sensíveis do servidor.
