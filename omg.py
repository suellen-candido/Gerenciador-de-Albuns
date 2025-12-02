from base_musicas import Album

class OMGAlbum(Album):
    def __init__(self):
        musicas = ["OMG", "Ditto"]
        letras = {
            "OMG": "I was really hoping, That he will come through",
            "Ditto": "Stay in the middle, like you a little."
        }

        super().__init__(
            nome="OMG - Single Album",
            ano=2023,
            musicas=musicas,
            letras=letras,
        )

    def conceito(self):
        print("\nSim, 5 meninas coelhas fizeram historia nesse.")
