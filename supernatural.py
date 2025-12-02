from base_musicas import Album

class SupernaturalAlbum(Album):
    def __init__(self):
        musicas = ["Supernatural", "Right Now", "Bubble Gum"]
        letras = {
            "Supernatural": "It's crystal clear, love is here, sitting next to you",
            "Right Now": "Baby, I don't care about the other summer",
            "Bubble Gum": "So smooth, soft like a hug."
        }

        super().__init__(
            nome="Supernatural",
            ano=2024,
            musicas=musicas,
            letras=letras,
        )

    def vibe(self):
        print("\nO albúm que surpreendeu todo mundo com o novo conceito!")
