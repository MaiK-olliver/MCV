def introduction_page():
    message = '''
    sistema cadastral
    
    * cadastrar pessoas - 1
    * buscar Pessoa Por Nome - 2
    * sair - 5
    '''
    print(message)
    command = input('comando: ')

    return command
