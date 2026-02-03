import json

# Função para exibir o menu principal e capturar a opção escolhida
def menu_principal():
    print("\n--------- MENU PRINCIPAL ---------")
    print("\n[1] Gerenciar Estudantes.")
    print("[2] Gerenciar Disciplinas.")
    print("[3] Gerenciar Professores.")
    print("[4] Gerenciar Turmas.")
    print("[5] Gerenciar Matrículas.")
    print("[9] Sair.\n")
     
    return input('Escolha a opção desejada: ')

# Função para exibir o menu secundário e capturar a ação desejada
def menu_secundario():
    print("\n(1) Incluir.")
    print("(2) Listar.")
    print("(3) Editar.")
    print("(4) Excluir.")
    print("(9) Voltar ao menu principal.\n")

    return input("Informe a ação desejada: ")

# Função para incluir estudante ou professor
def incluir_estudante_ou_professor(nome_arquivo, op):
    if op == '1': # Se for estudante
        arquivo_estudante = ler_arquivo(nome_arquivo)
        while True:
            codigo = int(input('Por favor, informe o código: '))

            codigo_existe = any(estudante['CODIGO'] == codigo for estudante in arquivo_estudante)

            if codigo_existe:
                print(f'O código {codigo} já está cadastrado. Por favor, digite outro código.')
            else:
                break

        nome = input('Insira o nome do aluno: ')
        cpf = input('Insira o CPF do aluno:')

        dados_estudantes = {
            'CODIGO': codigo,
            'NOME': nome,
            'CPF': cpf
            }

        arquivo_estudante.append(dados_estudantes)
        salvar_arquivo(arquivo_estudante, nome_arquivo)

    elif op == '3': # Se for professor
        arquivo_professor = ler_arquivo(nome_arquivo)
        while True:
            codigo = int(input('Por favor, informe o código: '))

            codigo_existe = any(estudante['CODIGO'] == codigo for estudante in arquivo_professor)

            if codigo_existe:
                print(f'O código {codigo} já está cadastrado. Por favor, digite outro código.')
            else:
                break

        nome = input('Insira o nome do professor: ')
        cpf = input('Insira o CPF do professor:')

        dados_professores = {
            'CODIGO': codigo,
            'NOME': nome,
            'CPF': cpf
            }

        arquivo_professor.append(dados_professores)
        salvar_arquivo(arquivo_professor, nome_arquivo)

def incluir_turma_ou_matricula_ou_disciplina(nome_arquivo, op):
    if op == '2': # Se for disciplina
        arquivo_disciplina = ler_arquivo(nome_arquivo)
        while True:
            codigo = int(input('Por favor, informe o código: '))

            codigo_existe = any(arquivo['CODIGO'] == codigo for arquivo in arquivo_disciplina)

            if codigo_existe:
                print(f'O código {codigo} já está cadastrado. Por favor, digite outro código.')
            else:
                break
        nome = input('Insira o nome da disciplina: ')

        dados_disciplina = {
            'CODIGO': codigo,
            'NOME': nome
        }

        arquivo_disciplina.append(dados_disciplina)
        salvar_arquivo(arquivo_disciplina, nome_arquivo)
    
    elif op == '4': # Se for turma
        arquivo_turma = ler_arquivo(nome_arquivo)
        while True:
            codigo = int(input('Por favor, informe o código: '))

            codigo_existe = any(arquivo['CODIGO'] == codigo for arquivo in arquivo_turma)

            if codigo_existe:
                print(f'O código {codigo} já está cadastrado. Por favor, digite outro código.')
            else:
                break
        codigo_turma = int(input('Insira o código da turma: '))
        codigo_professor = int(input('Insira o código do professor: '))
        codigo_disciplina = int(input('Insira o código da disciplina: '))

        dados_turma = {
            'CODIGO': codigo,
            'CODIGO TURMA': codigo_turma,
            'CODIGO PROFESSOR': codigo_professor,
            'CODIGO DISCIPLINA': codigo_disciplina
        }

        arquivo_turma.append(dados_turma)
        salvar_arquivo(arquivo_turma, nome_arquivo)

    elif op == '5': # Se for matrícula
        arquivo_matricula = ler_arquivo(nome_arquivo)
        while True:
            codigo = int(input('Por favor, informe o código: '))

            codigo_existe = any(arquivo['CODIGO'] == codigo for arquivo in arquivo_matricula)

            if codigo_existe:
                print(f'O código {codigo} já está cadastrado. Por favor, digite outro código.')
            else:
                break
        codigo_turma = int(input('Insira o código da turma: '))
        codigo_esudante = int(input('Insira o código do estudante: '))

        dados_matriculas = {
            'CODIGO': codigo,
            'CODIGO TURMA': codigo_turma,
            'CODIGO ESTUDANTE': codigo_esudante
        }

        arquivo_matricula.append(dados_matriculas)
        salvar_arquivo(arquivo_matricula, nome_arquivo)
    
    print('Dados incluídos com sucesso!')
    
# Função para editar os cadastros
def editar_cadastro(nome_arquivo, eh_pessoa): # função para editar o cadastro
    if eh_pessoa:
        arquivo = ler_arquivo(nome_arquivo)
    else:
        arquivo = ler_arquivo(nome_arquivo)
    
    if len(arquivo) == 0:
        print('\nNão há cadastros.')
    else:
        cadastro_edicao = int(input('Qual o código deseja editar? '))

        cadastro_editado = None
        for cadastro in arquivo:
            if cadastro['CODIGO'] == cadastro_edicao:
                cadastro_editado = cadastro
                break

        if cadastro_editado is None:
            print(f'\nNão encontrei o código {cadastro_edicao} na lista.')
        else:
            if op == '1' or op == '3':
                cadastro_editado['CODIGO'] = int(input('Digite o novo codigo: '))
                cadastro_editado['NOME'] = input('Digite o novo nome: ')
                cadastro_editado['CPF'] = input('Digite o novo CPF: ')
            
            elif op == '2':
                cadastro_editado['CODIGO'] = int(input('Digite o novo código: '))
                cadastro_editado['NOME'] = input('Digite a nova disciplina: ')

            elif op == '4':
                cadastro_editado['CODIGO'] = int(input('Digite o novo código: '))
                cadastro_editado['CODIGO TURMA'] = int(input('Digite o novo código da turma: '))
                cadastro_editado['CODIGO PROFESSOR'] = int(input('Digite o novo código do professor: '))
                cadastro_editado['CODIGO DISCIPLINA'] = int(input('Digite o novo código da disciplina: '))

            elif op == '5':
                cadastro_editado['CODIGO'] = int(input('Digite o novo código: '))
                cadastro_editado['CODIGO TURMA'] = int(input('Digite o novo código da turma: '))
                cadastro_editado['CODIGO ESTUDANTE'] = int(input('Digite o novo código do estudante: '))
                
            salvar_arquivo(arquivo, nome_arquivo)

            print(f'\nO código {cadastro_edicao} foi editado para: ')
            for cadastro in arquivo:
                print(cadastro)

# Função para listar os cadastros
def listar_cadastro(nome_arquivo): # função para listar os dados ja cadastrados
    arquivo = ler_arquivo(nome_arquivo)
    if len(arquivo) == 0:
        print('\nNão há cadastros.')
    else:
        for cadastro in arquivo:
            print(cadastro)

# Função para excluir os cadastros
def excluir_cadastro(nome_arquivo): # função para apagar os cadastros
    arquivo = ler_arquivo(nome_arquivo)
    if len(arquivo) == 0:
        print('\nNão há cadastros.')
    else:
        cadastro_exclusao = int(input('Qual o código deseja excluir? '))

        cadastro_removido = None
        for cadastro in arquivo:
            if cadastro['CODIGO'] == cadastro_exclusao:
                cadastro_removido = cadastro
                break
        if cadastro_removido is None:
            print(f'\nNão encontrei o código {cadastro_exclusao} na lista.')
        else:
            arquivo.remove(cadastro_removido)
            salvar_arquivo(arquivo, nome_arquivo)
            print(f'\nO código {cadastro_exclusao} foi removido da lista.')

def salvar_arquivo(arquivo_estudante, nome_arquivo): # salva o arquivo .json
    with open(nome_arquivo, 'w', encoding='utf-8') as arquivo_aberto:
        json.dump(arquivo_estudante, arquivo_aberto, indent=4)


def ler_arquivo(nome_arquivo): # função para ler o arquivo .json
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo_aberto:
            arquivo_estudante = json.load(arquivo_aberto)

        return arquivo_estudante
    except:
        return []
    
def processar_menu(acao, eh_pessoa, nome_arquivo): # função para processar o menu de operações
    if acao == '1':
        print("\n______ INCLUSÃO ______")
        if eh_pessoa:
            incluir_estudante_ou_professor(nome_arquivo, op)
        else:
            incluir_turma_ou_matricula_ou_disciplina(nome_arquivo, op)

    elif acao == '2':
        print("\n______ LISTAGEM ______")
        listar_cadastro(nome_arquivo)

    elif acao == '3':
        print("\n______ EDITAR ______")
        editar_cadastro(nome_arquivo, eh_pessoa)
                        
    elif acao == '4':
        print("\n______ EXCLUSÃO ______")
        excluir_cadastro(nome_arquivo)

    elif acao == '9':
        print("\n______ VOLTANDO AO MENU PRINCIPAL ______")
        return False
    else:
        print("\nOPÇÃO INVÁLIDA!")
    
    return True


arquivo_estudante = "estudantes.json"
arquivo_disciplina = "disciplinas.json"
arquivo_professor = "professores.json"
arquivo_turma = "turmas.json"
arquivo_matricula = "matriculas.json"

while True:
    op = menu_principal()

    if op == '1':
        print("\n---- [ESTUDANTES] MENU DE OPERAÇÕES ----")
        
        while True:
            acao = menu_secundario()
            eh_pessoa = True
            if not processar_menu(acao, eh_pessoa, arquivo_estudante):
                break

    elif op == '2':
        print("\n---- [DISCIPLINAS] MENU DE OPERAÇÕES ----")
        
        while True:
            acao = menu_secundario()
            eh_pessoa = False
            if not processar_menu(acao, eh_pessoa, arquivo_disciplina):
                break
            
    elif op == '3':
        print("\n---- [PROFESSORES] MENU DE OPERAÇÕES ----")

        while True:
            acao = menu_secundario()
            eh_pessoa = True
            if not processar_menu(acao, eh_pessoa, arquivo_professor):
                break

    elif op == '4':
        print("\n---- [TURMAS] MENU DE OPERAÇÕES ----")
        
        while True:
            acao = menu_secundario()
            eh_pessoa = False
            if not processar_menu(acao, eh_pessoa, arquivo_turma):
                break

    elif op == '5':
        print("\n---- [MATRÍCULAS] MENU DE OPERAÇÕES ----")
        
        while True:
            acao = menu_secundario()
            eh_pessoa = False
            if not processar_menu(acao, eh_pessoa, arquivo_matricula):
                break

    elif op == '9':
        print("\n---- VOCÊ ESCOLHEU SAIR ----")
        break
    else:
        print("\nOPÇÃO INVÁLIDA!")

    

print("\n ~~~~ Desenvolvido por Ryan Barusso ~~~~")
print("      Finalizando aplicação...\n")