# DuTech — E-commerce com Python, Flask e SQL Server

Sistema de comércio eletrônico desenvolvido com **Python, Flask e SQL Server**, com o objetivo de oferecer uma plataforma para gerenciamento de produtos, categorias, usuários, carrinho de compras e pedidos.

O projeto conta com uma área destinada aos clientes e um painel administrativo para gerenciamento da loja. A aplicação utiliza operações CRUD, consultas SQL e integração entre o backend e o banco de dados relacional.

> **Status do projeto:** Em desenvolvimento. Algumas funcionalidades já foram implementadas e outras estão em fase de ajustes e melhorias.

---

## Índice

- [Sobre o projeto](#sobre-o-projeto)
- [Tecnologias utilizadas](#tecnologias-utilizadas)
- [Funcionalidades](#funcionalidades)
- [Painel administrativo](#painel-administrativo)
- [Área do cliente](#área-do-cliente)
- [Banco de dados](#banco-de-dados)
- [Regras de negócio](#regras-de-negócio)
- [Estrutura do projeto](#estrutura-do-projeto)
- [Requisitos](#requisitos)
- [Como executar o projeto](#como-executar-o-projeto)
- [Configuração do banco de dados](#configuração-do-banco-de-dados)
- [Fluxo de funcionamento](#fluxo-de-funcionamento)
- [Aprendizados](#aprendizados)
- [Melhorias futuras](#melhorias-futuras)

---

## Sobre o projeto

O DuTech é um sistema de e-commerce desenvolvido para simular o funcionamento de uma loja virtual.

A aplicação permite que clientes naveguem pelos produtos disponíveis, visualizem informações, adicionem itens ao carrinho e realizem pedidos.

Além da experiência de compra, o sistema possui um painel administrativo que permite gerenciar informações da loja, como produtos, categorias, pedidos e usuários.

O principal objetivo do desenvolvimento é aplicar conhecimentos de programação backend, desenvolvimento web, banco de dados relacional, integração com SQL Server e organização de aplicações utilizando Flask.

---

## Tecnologias utilizadas

### Backend
- **Python:** linguagem principal utilizada no desenvolvimento.
- **Flask:** framework responsável pelas rotas, requisições e renderização das páginas.
- **PyODBC:** biblioteca utilizada para conexão entre Python e SQL Server.
- **Werkzeug:** recursos utilizados em funcionalidades relacionadas à segurança e ao tratamento de senhas.

### Frontend
- **HTML5:** estrutura das páginas.
- **CSS3:** estilização e organização dos componentes.
- **Jinja2:** renderização dinâmica de informações nos templates.
- **Google Fonts (Poppins):** tipografia utilizada na interface.

### Banco de dados
- **Microsoft SQL Server:** armazenamento e gerenciamento dos dados.
- **SQL:** consultas, inserções, atualizações, exclusões e relacionamentos entre tabelas.

### Ferramentas de desenvolvimento
- Visual Studio Code
- SQL Server Management Studio (SSMS)
- Git
- GitHub
- Postman

---

## Funcionalidades

O sistema possui funcionalidades voltadas tanto para os clientes quanto para a administração da loja.

### Área do cliente

- Cadastro de usuários.
- Login e autenticação.
- Navegação pela página inicial.
- Listagem de produtos.
- Visualização de produtos por categoria.
- Exibição de preços e promoções.
- Pesquisa de produtos.
- Carrinho de compras.
- Atualização da quantidade de produtos no carrinho.
- Remoção de itens do carrinho.
- Cálculo do subtotal e valor total.
- Finalização de pedidos.
- Consulta dos pedidos realizados.
- Visualização dos detalhes dos pedidos.

### Painel administrativo

- Dashboard administrativo.
- Gerenciamento de produtos.
- Cadastro de novos produtos.
- Edição de produtos.
- Exclusão de produtos.
- Gerenciamento de categorias.
- Visualização de produtos e respectivos estoques.
- Gerenciamento de promoções.
- Aplicação e remoção de promoções.
- Pesquisa de produtos.
- Filtros por categoria.
- Ordenação de produtos.
- Visualização e gerenciamento de pedidos.
- Gerenciamento de usuários.
- Visualização de mensagens de contato.

---

## Painel administrativo

O painel administrativo foi desenvolvido para centralizar o gerenciamento da loja.

### Gerenciamento de produtos

O administrador pode cadastrar, editar e excluir produtos.

Cada produto possui informações como:

- Nome.
- Descrição.
- Preço.
- Imagem.
- Categoria.
- Quantidade em estoque.
- Status de promoção.
- Preço promocional.

O painel também permite visualizar produtos sem estoque, mantendo o registro dos produtos cadastrados no banco de dados.

### Gerenciamento de estoque

O sistema acompanha a quantidade disponível de cada produto.

Durante a finalização de um pedido, o estoque é atualizado de acordo com as quantidades compradas.

Produtos sem estoque não devem aparecer na listagem de compras da loja, mas permanecem cadastrados no painel administrativo.

### Gerenciamento de promoções

O sistema possui suporte a preços promocionais.

O administrador pode definir um produto em promoção e informar seu preço promocional. Também é possível retirar a promoção e retornar ao preço original.

### Pesquisa e filtros

O painel administrativo possui recursos para localizar produtos por pesquisa e organizar a listagem por critérios como categoria e preço.

---

## Área do cliente

A área do cliente foi desenvolvida para oferecer uma experiência de navegação e compra.

### Cadastro e login

Os usuários podem criar uma conta e acessar a aplicação por meio de autenticação.

O sistema utiliza sessões para identificar o usuário autenticado durante a navegação.

### Produtos e categorias

Os produtos são apresentados com suas principais informações, incluindo nome, descrição, imagem e preço.

A navegação por categorias permite organizar os produtos de acordo com seus respectivos grupos.

### Carrinho de compras

O carrinho permite adicionar produtos, alterar quantidades e remover itens.

Os preços são consultados no banco de dados, permitindo considerar as condições promocionais válidas no momento da compra.

### Finalização de pedidos

Durante a finalização, o sistema verifica a disponibilidade dos produtos e suas quantidades em estoque.

Após a conclusão, o pedido e seus respectivos itens são registrados no banco de dados.

O carrinho é esvaziado após a finalização do pedido.

### Histórico de pedidos

O cliente pode consultar seus pedidos e acessar os detalhes de cada compra.

Os itens do pedido mantêm o preço unitário registrado no momento da compra, preservando o histórico mesmo quando o preço atual do produto é alterado posteriormente.

---

## Banco de dados

O projeto utiliza o **Microsoft SQL Server** como sistema de gerenciamento de banco de dados.

O banco utilizado no desenvolvimento é:

`Ecommerce`

Entre as principais tabelas utilizadas estão:

| Tabela | Responsabilidade |
|---|---|
| `Usuarios` | Armazena os dados dos usuários. |
| `Enderecos` | Armazena os endereços relacionados aos usuários. |
| `Categorias` | Armazena as categorias dos produtos. |
| `Produtos` | Armazena os dados dos produtos, preços e estoque. |
| `Carrinhos` | Representa os carrinhos dos usuários. |
| `ItensCarrinho` | Armazena os produtos e quantidades adicionados ao carrinho. |
| `Pedidos` | Armazena os pedidos realizados. |
| `ItensPedidos` | Armazena os produtos, quantidades e preços registrados nos pedidos. |
| `MensagensContato` | Armazena mensagens enviadas pelo formulário de contato. |

### Relacionamentos

O banco utiliza relacionamentos entre tabelas para manter a integridade dos dados.

Alguns exemplos:

- Um usuário pode possuir endereços cadastrados.
- Uma categoria pode possuir vários produtos.
- Um usuário pode possuir um carrinho.
- Um carrinho pode conter vários itens.
- Um pedido pode possuir vários itens.
- Cada item de pedido está relacionado a um produto.

Os relacionamentos são realizados por meio de chaves primárias e estrangeiras.

---

## Regras de negócio

O sistema possui regras para manter a consistência das operações.

### Estoque

- Produtos com estoque positivo ficam disponíveis para compra.
- Produtos sem estoque permanecem cadastrados.
- A quantidade disponível é verificada durante a finalização do pedido.
- O estoque é reduzido após a conclusão da compra.

### Promoções

Um preço promocional válido deve atender às seguintes condições:

- O produto deve estar marcado como promocional.
- O preço promocional não pode ser nulo.
- O preço promocional deve ser maior que zero.
- O preço promocional deve ser menor que o preço original.

Quando essas condições não são atendidas, o sistema utiliza o preço original.

### Pedidos

- Os pedidos são associados ao usuário que realizou a compra.
- Os itens comprados são registrados individualmente.
- O preço unitário é armazenado no momento da compra.
- O valor total considera as quantidades e os preços efetivamente utilizados na compra.

---

## Estrutura do projeto

A aplicação utiliza Flask para organizar as rotas, os templates e os arquivos estáticos.

A estrutura geral segue a organização abaixo. Os nomes podem variar conforme a organização atual dos arquivos no repositório.

```text
Ecommerce/
│
├── ecommerce/
│   │
│   ├── Database/
│   │   └── database.py
│   │
│   ├── routes/
│   │   ├── admin.py
│   │   ├── carrinho.py
│   │   ├── pedidos.py
│   │   ├── meus_pedidos.py
│   │   └── ...
│   │
│   ├── templates/
│   │   ├── admin/
│   │   ├── produtos/
│   │   ├── ...
│   │
│   ├── static/
│   │   ├── css/
│   │   ├── images/
│   │   └── uploads/
│   │
│   ├── models.py
│   └── config.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

**Observação:** a estrutura é uma representação geral da organização utilizada durante o desenvolvimento. Consulte os arquivos do projeto para identificar os nomes e caminhos definitivos.

---

## Requisitos

Antes de executar o projeto, é necessário possuir:

- Python 3 instalado.
- Microsoft SQL Server instalado e configurado.
- SQL Server Management Studio (SSMS), recomendado para administrar o banco.
- Driver ODBC compatível com o SQL Server e com o PyODBC.
- Git, caso deseje clonar o repositório.
- Visual Studio Code ou outro editor de código.

---

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
```

Entre na pasta do projeto:

```bash
cd Ecommerce
```

### 2. Criar um ambiente virtual

```bash
python -m venv venv
```

### 3. Ativar o ambiente virtual

No Windows:

```bash
venv\Scripts\activate
```

### 4. Instalar as dependências

O projeto possui um arquivo `requirements.txt` com as dependências necessárias.

Execute:

```bash
pip install -r requirements.txt
```

### 5. Configurar o banco de dados

Abra o SQL Server Management Studio e conecte-se à instância utilizada no desenvolvimento.

Crie ou restaure o banco de dados `Ecommerce` e configure as tabelas necessárias.

Em seguida, ajuste as informações de conexão no arquivo responsável pela configuração do banco de dados.

Verifique principalmente:

- Nome da instância SQL Server.
- Nome do banco de dados.
- Tipo de autenticação.
- Driver ODBC instalado.

Não compartilhe senhas ou credenciais de acesso ao banco de dados no repositório.

### 6. Executar a aplicação

Abra o projeto no Visual Studio Code e execute o arquivo principal da aplicação.

Caso o arquivo de entrada seja `app.py`, utilize:

```bash
python app.py
```

Se estiver utilizando a CLI do Flask, e o módulo principal for `app.py`, também é possível executar:

```bash
flask --app app run --debug
```

### 7. Acessar no navegador

Com o servidor iniciado, acesse o endereço local informado pelo Flask. Na configuração padrão:

```text
http://127.0.0.1:5000/
```

---

## Fluxo de funcionamento

De forma simplificada, o funcionamento da aplicação segue este fluxo:

1. O usuário acessa a loja.
2. Navega pelas categorias e produtos disponíveis.
3. Realiza login ou cadastro.
4. Adiciona produtos ao carrinho.
5. O sistema consulta os preços e as condições promocionais.
6. O usuário inicia a finalização da compra.
7. O sistema verifica o estoque.
8. O pedido é registrado no banco de dados.
9. O estoque é atualizado.
10. O cliente pode consultar o pedido posteriormente.

No painel administrativo, o administrador pode gerenciar os produtos, categorias, promoções e demais informações da loja.

---

## Aprendizados

Durante o desenvolvimento do DuTech, foram trabalhados conceitos importantes de desenvolvimento de software:

- Desenvolvimento backend com Python.
- Criação de aplicações web utilizando Flask.
- Organização de rotas e templates.
- Operações CRUD.
- Integração entre Python e SQL Server.
- Consultas SQL com filtros, condições e relacionamentos.
- Utilização de chaves primárias e estrangeiras.
- Autenticação e controle de sessões.
- Manipulação de dados de formulários.
- Upload e exibição de imagens.
- Gerenciamento de carrinho de compras.
- Cálculo de valores e preços promocionais.
- Controle de estoque.
- Registro e consulta de pedidos.
- Organização de interfaces com HTML e CSS.
- Utilização de Git e GitHub no versionamento do projeto.

---

## Melhorias futuras

As melhorias abaixo representam possibilidades de evolução do projeto e não devem ser consideradas funcionalidades concluídas.

- [ ] Finalizar os ajustes visuais do painel administrativo.
- [ ] Aprimorar a experiência de pesquisa e filtragem de produtos.
- [ ] Implementar ou aprimorar a reposição de estoque diretamente pelo painel administrativo.
- [ ] Reforçar as validações dos formulários e das operações.
- [ ] Revisar os fluxos completos de compra e finalização de pedidos.
- [ ] Realizar testes mais abrangentes das funcionalidades.
- [ ] Aprimorar a segurança e o tratamento de erros.
- [ ] Melhorar a responsividade das páginas.
- [ ] Preparar a aplicação para publicação em ambiente de produção.

---

## Considerações finais

O DuTech é um projeto de desenvolvimento backend e web que busca reproduzir funcionalidades presentes em um sistema real de comércio eletrônico.

Seu desenvolvimento permite aplicar, de forma prática, conceitos de Python, Flask, SQL Server, integração com banco de dados, regras de negócio e construção de aplicações web.

O projeto continua em evolução, com foco na conclusão das funcionalidades existentes, correção de erros e melhoria da experiência de utilização.

**Desenvolvido com Python, Flask e SQL Server.**
