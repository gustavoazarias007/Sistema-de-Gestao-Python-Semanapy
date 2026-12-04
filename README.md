# Sistema-de-Gestao-Python-Semanapy

## 📊 Sistema de Gestão em Python

Projeto desenvolvido como parte do desafio **Semanapy**, que tem como objetivo praticar programação diariamente, desenvolver o raciocínio lógico e aplicar os conhecimentos adquiridos na linguagem Python.

## Sobre o Projeto

O Sistema de Gestão é uma aplicação executada pelo terminal que permite realizar o gerenciamento de clientes e o controle de estoque de produtos.

O programa utiliza um menu interativo para que o usuário possa selecionar as operações desejadas, oferecendo funcionalidades de cadastro, consulta, atualização e exclusão de informações.

## ⚙️ Funcionalidades

### Gerenciamento de Clientes

- **Cadastrar clientes:** permite registrar nome completo, telefone e e-mail.
- **Listar clientes:** exibe todos os clientes cadastrados e seus respectivos IDs.
- **Alterar clientes:** possibilita atualizar as informações de um cliente já registrado.

### Controle de Estoque

- **Adicionar produtos:** permite cadastrar novos produtos, informando quantidade inicial e preço unitário.
- **Reposição de estoque:** identifica produtos já cadastrados e permite adicionar novas unidades.
- **Retirar produtos:** permite dar baixa em unidades disponíveis no estoque.
- **Excluir produtos:** possibilita remover completamente um produto do sistema, mediante confirmação.
- **Alterar valores:** permite atualizar o preço unitário de um produto.
- **Consultar estoque:** apresenta os produtos cadastrados, suas quantidades, preços e o valor total do estoque.

## Estrutura e Funcionamento do Código

O projeto foi organizado em funções para separar as responsabilidades e facilitar a manutenção do código.

### 1. Validação de Entradas

Foram desenvolvidas duas funções para tratar os dados informados pelo usuário:

- `ler_inteiro()`: recebe números inteiros e utiliza tratamento de exceções para impedir entradas inválidas.
- `ler_float()`: recebe valores numéricos decimais, aceitando tanto ponto quanto vírgula como separador decimal.

### 2. Gerenciamento de Clientes

As informações dos clientes são armazenadas em um dicionário chamado `clientes`.

Cada cliente recebe um ID automaticamente, utilizado para localizar e atualizar seus dados.

As funções responsáveis são:

- `cadastrar_cliente()`
- `listar_clientes()`
- `alterar_cliente()`

### 3. Gerenciamento de Produtos

Os produtos são armazenados no dicionário `produtos`, contendo as seguintes informações:

- Nome do produto;
- Quantidade disponível;
- Preço unitário.

O sistema também verifica se um produto já existe antes de cadastrá-lo novamente, evitando duplicidades por diferenças entre letras maiúsculas e minúsculas.

As funções responsáveis são:

- `adicionar_produto()`
- `listar_estoque()`
- `retirar_produto()`
- `alterar_valor_produto()`

### 4. Menu Principal

A função `exibir_menu()` apresenta as opções disponíveis para o usuário.

A função `main()` controla a execução do programa por meio de uma estrutura de repetição `while`, permitindo que diferentes operações sejam realizadas até que o usuário escolha a opção de encerramento.

## 🛠️ Tecnologias e Conceitos Utilizados

- **Python 3**
- Funções e modularização;
- Dicionários;
- Estruturas condicionais (`if`, `elif` e `else`);
- Estruturas de repetição (`while` e `for`);
- Tratamento de exceções (`try` e `except`);
- Manipulação de strings;
- Operações matemáticas;
- Validação de dados;
- Organização e manipulação de informações.

##  Como Executar o Projeto

**1.** Certifique-se de ter o Python 3 instalado em seu computador.

**2.** Faça o download ou clone este repositório.

**3.** Abra o terminal na pasta onde o arquivo está localizado.

**4.** Execute o seguinte comando:

```bash
python controle_de_gestão.py
```

**5.** Após a execução, o menu principal será apresentado no terminal. Basta selecionar a opção desejada e seguir as instruções.

## ⚠️ Observações

Atualmente, os dados são armazenados em dicionários durante a execução do programa. Isso significa que as informações cadastradas não são mantidas após o encerramento da aplicação.

A implementação de arquivos ou integração com banco de dados poderá ser considerada em futuras versões.

##  Objetivo do Desenvolvimento

Este projeto foi desenvolvido com o propósito de transformar conhecimentos teóricos em prática, exercitando a lógica de programação e a construção de aplicações com múltiplas funcionalidades.

A participação no desafio **Semanapy** também representa uma oportunidade de manter uma rotina de estudos, enfrentar novos desafios e evoluir continuamente como desenvolvedor.

---

**Desenvolvido durante o desafio Semanapy.** 🚀
