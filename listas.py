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
        print("=============================")
        x = 1
        for musica in lista_musicas:
            print(x, " - ", musica)
            x += 1 
            editar_musica = int(input("Numero da musica para editar: ")) # Salvando o nome da musica
            musica_alterada = "" # Criando uma caixinha para armazenar o nome da musica
            for musica in lista_musicas: #Percorrendo a lista de músicas
                
                #salvando o nome da musica caso o numero dela seja o numero que o usuario salvou
                if editar_musica == x: musica_alterada = musica
            nova_musica = str(input("insira o novo nome da música ", musica_alterada, ": "))     
            lista_musicas.pop(musica_alterada - 1) #removo musica antiga
            lista_musicas.append(nova_musica) # Adiciono música nova

        
    elif opcao == 5:
        print("Saindo...")
        print("Sua lista até agora tem as seguintes musicas: ", lista_musicas)

    else:
        print("Opção inválida. 😂😂") 
