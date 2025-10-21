meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "cringe": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "lol": "Una respuesta común a algo gracioso",
            "ROFL": "una respuesta a una broma",
            "rofl": "una respuesta a una broma",
            "SHEESH": "ligera desaprobación",
            "sheesh": "ligera desaprobación",
            "CREEPY": "aterrador, siniestro",
            "creepy": "aterrador, siniestro",
            "AGGRO": "ponerse agresivo/enojado",
            "aggro": "ponerse agresivo/enojado",
             "Liado": "Estar confundido",
            "me mataste" :"Algo esta dificil",
            "Pibe" : "Persona Joven",
            "Pila": "Mucho de algo",
            "Bacano": "Algo muy bueno",
            "Quilombo": "Que desastre",
            "posta": "Afirmar algo",
            "Nota": "Algo genial"
            }
for i in range(5):
    word = input("Escribe una palabra que no entiendas : ")
    word= word.lower()
    if word in meme_dict.keys():
    # ¿Qué debemos hacer si se encuentra la palabra?
        print(meme_dict[word])
    else:
    # ¿Qué hacer si no se encuentra la palabra?
        print("nose")
