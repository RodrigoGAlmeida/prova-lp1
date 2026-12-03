ativado = True
import os

generos = ["Rock","Pop","Sertanejo","MPB"]
while ativado :
    print('==== SISTEMA DE PROGRAMAÇÃO DE RÁDIO ==== \n1. Cadastrar música' \
    '\n2. Listar músicas \n3. Consultar estatísticas \n4. Sair')
    while True:
        try:
            menu = int(input("Escolha uma opção: "))
            if menu <1 or menu > 4:
                raise ValueError
        except ValueError:
            print("A opção deve ser entre 1 e 4")
        else:
            break
        

    if menu == 1:
        while True:
            try:
                duracao = int(input("Digite a duração da música em segundos: "))
                if duracao <30 or duracao > 900:
                    raise ValueError
            except ValueError:
                print("A duração deve ser entre 30 e 900 segundos")
            else:
                break
        print("Gênero musical:")
        print("1. Rock \n2. Pop \n3. Sertanejo \n4. MPB")
        while True:
            try:
                genero_musica = int(input("Escolha: "))
                if menu <1 or menu > 4:
                    raise ValueError
            except ValueError:
                print("A opção deve ser entre 1 e 4")
            else:
                break

        with open ("musicas.txt", "a") as musicas:
            conteudo = f"{duracao};{generos[genero_musica - 1]}\n"
            musicas.write(conteudo)

    elif menu == 2:
        print("==== MÚSICAS CADASTRADAS ====")

        if os.path.exists("musicas.txt"):
        
            with open ("musicas.txt", "r") as musicas:
                linhas = musicas.readlines()
                n = 1
                if os.path.getsize == 0:
                    print ("Nenhuma musica cadastrada!")
                for i in linhas:  
                    try:
                        conteudo = i.strip()
                        if not conteudo:
                            continue
                        if ";" not in conteudo:
                            continue
                    except:
                        continue
                    texto = i.strip().split(";") 
                    print(f"Música {n} - Duração: {texto[0]} - Gênero : {texto[1]}")
                    n += 1
        else: 
            print ("Nenhuma musica cadastrada!")

    elif menu == 3:

        total = 0
        rock = 0
        pop = 0
        sertanejo = 0
        mpb = 0
        maior = 0
        maior_genero = ""
        menor = 9999999999
        menor_genero = ""
        if os.path.exists("musicas.txt"):
            if os.path.getsize == 0:
                print ("Nenhuma musica cadastrada!")
                break

            with open ("musicas.txt", "r") as musicas:
                linhas = musicas.readlines()
    
                for i in linhas: 

                    texto = i.strip().split(";")
                    total += 1 
                    tamanho = int (texto[0])

                    if texto[1] == "Rock":
                        rock += 1
                    elif texto[1] == "Pop":
                        pop +=1
                    elif texto[1] == "Sertanejo":
                        sertanejo += 1
                    elif texto[1] == "MPB":
                        mpb += 1

                    if tamanho > maior:
                        maior = tamanho
                        maior_genero = texto[1]

                    if tamanho < menor:
                        menor = tamanho
                        menor_genero_genero = texto[1]

            print("==== ESTATÍSTICAS ====")
            print(f"Total de músicas: {total} \nRock: {rock} \nPop: {pop} \nSertanejo: {sertanejo} \nMPB: {mpb}")
            print(f"Música mais longa:\nDuração: {maior} segundos \nGênero: {maior_genero}")
            print(f"Música mais curta: \nDuração: {menor} segundos \nGênero: {menor_genero}")

        else: 
            print ("Nenhuma musica cadastrada!")