class Livro:
    def __init__(self,id,nome,autor,ano,copias):
        self.id = id
        self.nome = nome
        self.autor = autor
        self.ano = ano
        self.copias = copias

class Usuario:
    def __init__(self,id,nome,contato):
        self.id = id
        self.nome = nome
        self.contato = contato

class Emprestimo:
    def __init__(self,id,id_livro,id_usuario,data_emprestimo,data_devolucao):
        self.id = id
        self.id_livro = id_livro
        self.id_usuario = id_usuario
        self.data_emprestimo = data_emprestimo
        self.data_devolucao = data_devolucao

class BibliotecaInteligente:
    def __init__(self):
        self.livros = []
        self.usuarios = []
        self.emprestimos = []

    def adicionarLivro(self,id,nome,autor,ano,copias):
        for livro in self.livros:
            if livro.id == id:
                print('ERRO: Já existe um livro com esse ID.')
                return
        novo_livro = Livro(id,nome,autor,ano,copias)
        self.livros.append(novo_livro)
        print ("Livro adicionado com sucesso!")

    def adicionarUsuario(self,id,nome,contato):
        for usuario in self.usuarios:
            if usuario.id == id:
                print('Já existe um usuário com esse ID.')
                return
        novo_usuario = Usuario(id,nome,contato)
        self.usuarios.append (novo_usuario)
        print('Novo usuário vinculado com sucesso!')
    
    def listarLivros(self):
        if not self.livros:
            return print('No momento, não há livros disponíveis na biblioteca')
        else:
         print('Livros:')
         for livro in self.livros:
             print(f"ID: {livro.id} | Nome: {livro.nome} | Autor: {livro.autor} | Ano: {livro.ano} | Cópias: {livro.copias}")
         print('\n')

    def listarUsuarios(self):
        if not self.usuarios:
            return print('No momento não há usuário vinculados ao sistema!')
        else:
            print('Usuários:')
            for usuario in self.usuarios:
                print(f"ID: {usuario.id} | Nome: {usuario.nome} | Contato: {usuario.contato}")
            print('\n')

    def buscarUsuariosPorID(self,id_usuario):
        for usuario in self.usuarios:
            if usuario.id == id_usuario:
                return usuario
        return None
    
    def buscarLivrosPorID(self,id_livro):
        for livro in self.livros:
            if livro.id == id_livro:
                return livro
        return None
    
    def realizarEmprestimo(self,id,id_livro,id_usuario,data_emprestimo,data_devolucao):
        livro = self.buscarLivrosPorID(id_livro)
        if livro is None:
            return print('Livro não encontrado')

        if livro.copias <= 0:
            return print('livro indisponível no momento')

        usuario = self.buscarUsuariosPorID(id_usuario)
        if usuario is None:
            return print('Usuario não encontrado')
        
        livro.copias -= 1
        
        novo_emprestimo = Emprestimo(id, id_livro, id_usuario, data_emprestimo, data_devolucao)
        
        self.emprestimos.append(novo_emprestimo)
        print('Emprestimo realizado com sucesso!')
        

    def listarEmprestimos(self):
        if not self.emprestimos:
            return print('No momento não há nenhum livro emprestado à ninguém!')

        print('Emprestimos:')
        for emprestimo in self.emprestimos:
            livro = self.buscarLivrosPorID(emprestimo.id_livro)
            usuario = self.buscarUsuariosPorID(emprestimo.id_usuario)
            print(
                f'O livro: {livro.nome} está com o usuário: {usuario.nome}! A devolução é até: {emprestimo.data_devolucao} Copias restantes: {livro.copias}| ID DO EMPRESTIMO: {emprestimo.id}'
            )
        print('\n')

#PARTE DA DEVOLUÇÃO, ONDE DELETA O EMPRÉSTIMO LOCALIZANDO ELE PELO ID E TAMBÉM DEVOLVE A CÓPIA DO LIVRO

    def realizarDevolucao(self,id_emprestimo):
        for emprestimo in self.emprestimos:
            if emprestimo.id == id_emprestimo:
                self.emprestimos.remove(emprestimo)
                livro = self.buscarLivrosPorID(emprestimo.id_livro)
                livro.copias += 1
                print("Devolução efetuada com sucesso")
                return
        
        print('Não há nenhum empréstimo com esse ID')
    
def input_int_positivo(mensagem):
    while True:
        try:
            valor = int(input(mensagem))
            if valor > 0:
                return valor
                
            print('Digite apenas números positivos')
        except ValueError:
            print ('Digite apenas números')

#CRIAÇAÕ DA INTERFACE PARA O USUARIO ACESSAR TODOS OS SERVIÇOS
biblioteca = BibliotecaInteligente()

biblioteca.adicionarLivro(1, 'Dom Casmurro', 'Machado de Assis', '1899', 7)
biblioteca.adicionarLivro(2, 'Os sertões', 'Euclides da Cunha', '1902', 12)
biblioteca.adicionarLivro(3, 'A Metamorfose', 'Franz Kafka', '1915', 2)
biblioteca.adicionarUsuario(1, 'João' ,'joao@gmail.com')
biblioteca.adicionarUsuario(2, 'Mateus','mateus@gmail.com')
biblioteca.adicionarUsuario(3, 'Rafael', 'rafael@gmail.com')
biblioteca.realizarEmprestimo(1,2,1,'12/09','17/09')
biblioteca.realizarEmprestimo(2,1,2,'15/09','16/09')

class Menu:
    def mostrarMenu(self):
        print('Seja bem vindo ao sistema de gerênciamento da sua biblioteca.')
        print('\nAqui você poderá controlar os usuários, livros, empréstimos e devoluções de forma rápida e precisa.')
        print('\nPara começar digite o número que corresponde à função desejada.\n' \
        '\n*1* para adicionar algum livro à Biblioteca\n' \
        '*2* para adicionar algum usuário ao sistema\n' \
        '*3* para adicionar algum novo empréstimo para algum dos usuários\n' \
        '*4* para fazer a devolução de algum livro \n' \

        '\n*10* para listar todos os livros cadastrados\n' \
        '*20* para acessar todos usuários cadastrados\n' \
        '*30* para visualizar todos empréstimos feitos\n')

        print('Digite o número correspondente a opção desejada ou *0* para sair: ')
menu = Menu()
menu.mostrarMenu()

opcao = 1
opcoesValidas = (1,2,3,4,5,10,20,30)

while opcao != 0:
    print('Digite *5* para mostrar o menu novamente')
    try:
        opcao = int(input())
    except ValueError:
        print('Digite apenas números válidos')
        continue

    if opcao == 0:
        break

    if opcao in opcoesValidas:
        if opcao == 1:

            id_livro= input_int_positivo('Digite o ID do livro: ')
            nome_livro= str(input('Digite o nome do livro: '))
            autor_livro= str(input('Digite o nome do autor do Livro: '))
            ano_livro= input_int_positivo('Digite o ano de publicação do livro: ')
            copias_livro= input_int_positivo('Digite quantas cópias disponíveis do livro: ')
    
            biblioteca.adicionarLivro(id_livro,nome_livro,autor_livro,ano_livro,copias_livro)
            
        elif opcao == 2:

            id_usuario= input_int_positivo('Digite o ID do usuário: ')
            nome_usuario= str(input('Digite o nome do usuário: '))
            contato_usuario= str(input('Digite o contato do usuário: '))
            biblioteca.adicionarUsuario(id_usuario,nome_usuario,contato_usuario)

        elif opcao == 3:
            biblioteca.listarLivros()
            biblioteca.listarUsuarios()
            if len (biblioteca.livros) == 0 or len (biblioteca.usuarios) == 0:
                print('Não foi possível seguir com o empréstimo, verifique se existem usuarios ou livros disponíveis')
                continue
            else:

                id_emprestimo= input_int_positivo('Digite o ID do empréstimo a ser feito: ')
                id_livroEmprestimo= input_int_positivo('Digite o ID do livro a ser emprestado: ')
                id_usuarioEmprestimo= input_int_positivo('Digite o ID do usuário que pegará o livro: ')
                data_emprestimo= str(input('Digite a data que vai ser emprestado o livro: '))
                data_devolucao= str(input('Digite a data da devolução do livro: '))
                biblioteca.realizarEmprestimo(id_emprestimo,id_livroEmprestimo,id_usuarioEmprestimo,data_emprestimo,data_devolucao)
        elif opcao == 4:
            biblioteca.listarEmprestimos()
            id_devolução = input_int_positivo('Digite o ID da devolução a ser feita: ')
            biblioteca.realizarDevolucao(id_devolução)

        elif opcao == 5:
            menu.mostrarMenu()

        elif opcao == 10:
            biblioteca.listarLivros()
        elif opcao == 20:
            biblioteca.listarUsuarios()
        elif opcao == 30:
            biblioteca.listarEmprestimos()

    else:
        print('Por favor, digite uma das opcões válidas!')

print('Encerrando o sistema!')





