# 📘 Gerenciador de Contatos (Contact Book)

## 🧩 Descrição

Este projeto é um **gerenciador de contatos simples em Python**, desenvolvido para rodar no terminal.  
Ele permite **adicionar, visualizar, atualizar, favoritar e deletar contatos**, além de manter uma lista separada de **contatos favoritos**.  

O objetivo é praticar a **manipulação de dicionários, funções e interação com o usuário via input**, conceitos fundamentais da linguagem Python.

---

## ⚙️ Funcionalidades

- 📞 **Adicionar contato** — Cria um novo contato com nome, telefone e e-mail.  
- 📋 **Ver contatos** — Exibe todos os contatos cadastrados.  
- ✏️ **Atualizar contato** — Permite editar nome, telefone ou e-mail de um contato existente.  
- ⭐ **Adicionar aos favoritos** — Adiciona um contato à lista de favoritos.  
- ❤️ **Ver favoritos** — Exibe todos os contatos marcados como favoritos.  
- ❌ **Remover dos favoritos** — Retira um contato da lista de favoritos.  
- 🗑️ **Deletar contato** — Exclui um contato definitivamente.  
- 🚪 **Sair** — Encerra o programa.

---

## 🧠 Conceitos utilizados

- Estruturas de dados: **dicionários e listas**
- Funções e escopo de variáveis
- Loops e condicionais (`while`, `if`, `else`)
- Interação com o usuário (`input()` e `print()`)
- Organização modular do código

---

## 💻 Como executar o projeto

1. **Baixe o arquivo** `contact-book.py` ou clone o repositório.  
2. Certifique-se de ter o **Python 3.x** instalado.  
3. Execute o script no terminal com o comando:

   ```bash
   python contact-book.py
   ```

4. O menu será exibido com as opções numeradas de 1 a 8.  
   Basta digitar o número da opção desejada e seguir as instruções na tela.

---

## 📋 Exemplo de uso

```
Meus Contatos
1. Adicionar Contato
2. Ver Contatos
3. Atualizar Contato
4. Adicionar Contatos Favoritos
5. Ver Contatos Favoritos
6. Remover Contatos Favoritos
7. Deletar Contato
8. Sair
Escolha uma opção(1-8): 1
Digite o nome do contato: João
Digite o telefone do contato: 99999-0000
Digite o email do contato: joao@email.com
Contato João adicionado com sucesso!
```

---

## 🧾 Estrutura do Código

O programa está dividido em funções para cada ação principal:
- `adicionar_contato()`  
- `ver_contatos()`  
- `atualizar_contato()`  
- `adicionar_favorito()`  
- `ver_favoritos()`  
- `remover_favorito()`  
- `deletar_contato()`

Ao final, há um **loop principal (`while True`)** que mantém o menu ativo até o usuário escolher sair.

---

## 🚀 Possíveis melhorias futuras

- Salvar os contatos em um arquivo (ex: `.json` ou `.csv`)
- Criar uma interface gráfica (GUI) com **Tkinter** ou **PyQt**
- Implementar pesquisa de contatos por nome
- Permitir exportar a lista de contatos

---

## 👨‍💻 Autor

Desenvolvido por **Felipe Machado**  
💬 Projeto de estudo — Python básico e manipulação de dados no terminal.