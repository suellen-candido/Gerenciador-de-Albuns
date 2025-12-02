from base_musicas import Album

class GetUpAlbum(Album):
    def __init__(self):
        musicas = ["Super Shy", "ETA", "Cool With You", "Get Up", "New Jeans", "ASAP"]
        letras = {
            "Super Shy": "You don't even know my name, do ya?",
            "ETA": "What's your ETA? What's your ETA?",
            "Cool With You": "I can be cool with you.",
            "Get Up": "Get up, I don't wanna fight your shadow.",
            "New Jeans": "New hair, New Tee, New Jeans, do you see?",
            "ASAP": "Hurry up, don't be lazy."
        }

        super().__init__(
            nome="Get Up",
            ano=2023,
            musicas=musicas,
            letras=letras,
        )

    def mv_story(self):
        print("\nO álbum tem 6 MVs conectados contando histórias diferentes!")
