# Crie uma variável que adiciona uma música
# Adicione essa música na listas
# Faça um FOR para exibir todas as músicas da lista
# Adicione outra música na lista
# Remova a primeira música da lista
# Exiba novamente a lista, mas com um print

lista_musicas = [] # Lista de músicas
nova_musica = "" # Variavél para adicionar novas musicas
opcao = 0
while opcao != 2:
    print("O que você deseja fazer?")
    print("[1] - Adicionar música")
    print("[2] - Visualizar musicas")
    print("[3] - Apagar musica")
    print("[4] - Editar musica")
    print("[5] - Sair")
    opcao = int(input("Escolha uma opção: "))
    if opcao == 1:
        nova_musica = str(input("Nova música:"))
        lista_musicas.append(nova_musica)
        print("Música", nova_musica, " Adicionada com sucesso!✔")
    elif opcao == 2:
        print("=============================")
        x = 1
        for musica in lista_musicas:
            print(x, " - ", musica)
            x += 1
    elif opcao == 3:
        print("=============================")
        x = 1
        for musica in lista_musicas:
            print(x, " - ", musica)
            x += 1
        deletar_musica = int(input("numero da musica pra apagar: "))
        lista_musicas.pop(deletar_musica - 1)          
    elif opcao == 4:
        reescreva_nome
        print("Reescreva o nome da musica: ", reescreva_nome)
        
    elif opcao == 5:
        print("Saindo...")
        print("Sua lista até agora tem as seguintes musicas: ", lista_musicas)

    else:
        print("Opção inválida. 😂😂") 
