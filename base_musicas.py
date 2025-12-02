class Album:
    def __init__(self, nome, ano, musicas, letras):
        self.nome = nome
        self.ano = ano
        self.musicas = musicas
        self.letras = letras

    def listar_musicas(self):
        print(f"\nMúsicas do álbum {self.nome}:")
        for m in self.musicas:
            print(f"- {m}")

    def mostrar_letra(self, musica):
        if musica in self.letras:
            print(f"\nLetra de '{musica}':\n{self.letras[musica]}")
        else:
            print("\nMúsica não encontrada nesse álbum.")

    def mostrar_info(self):
        print(f"\nÁlbum: {self.nome}")
        print(f"Ano: {self.ano}")