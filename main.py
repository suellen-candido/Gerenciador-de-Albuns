from new_jeans import NewJeansEP
from omg import OMGAlbum
from get_up import GetUpAlbum
from supernatural import SupernaturalAlbum


def escolher_album():
    print('-'*40)
    print('-Seja Bem-Vindo Tokki! ૮꒰˶ᵔ ᵕ ᵔ˶ ꒱ა')
    print('-' * 40)
    print("Escolha um álbum:\n[1] - New Jeans EP (2022)\n[2] - OMG (2023)\n[3] - Get Up (2023)\n[4] - Supernatural (2024)")

    op = int(input("Digite o número: "))

    if op == 1:
        return NewJeansEP()
    elif op == 2:
        return OMGAlbum()
    elif op == 3:
        return GetUpAlbum()
    elif op == 4:
        return SupernaturalAlbum()
    else:
        print("Opção inválida.")
        return None


def tocar_musica(album):
    album.listar_musicas()
    print('-'*40)
    musica = input("Qual música você quer ver a letra?\nR->")
    print('-' * 40)
    album.mostrar_letra(musica)
    print(f"𝗡𝗼𝘄 𝗽𝗹𝗮𝘆𝗶𝗻𝗴:\n {musica} - 'NewJeans' \n 01:22 ━━━━●───── 04:16\n      ◁ㅤ ❚❚ ㅤ▷ ㅤㅤ↻  \n♡   ♪    ♪    ♪  ")


album_escolhido = escolher_album()
if album_escolhido:
    print('-' * 40)
    album_escolhido.mostrar_info()
    print('-' * 40)
    tocar_musica(album_escolhido)

