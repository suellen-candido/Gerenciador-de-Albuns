from base_musicas import Album

class NewJeansEP(Album):
    def __init__(self):
        musicas = ["Attention", "Hype Boy", "Cookie", "Hurt"]
        letras = {
            "Attention": "A-T-T-E-N-T-I-ON!",
            "Hype Boy": "You know I hype you, boy.",
            "Cookie": "Come and take a lookie",
            "Hurt": "I'm not gonna be the one to get hurt"
        }

        super().__init__(
            nome="New Jeans (EP)",
            ano=2022,
            musicas=musicas,
            letras=letras,
        )

    def intro_especial(self):
        print("\nEsse EP marcou o debut histórico do NewJeans!  ₍ᐢ. .ᐢ₎ ")