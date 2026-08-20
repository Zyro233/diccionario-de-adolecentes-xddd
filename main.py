meme_dict = {
"CRINGE": "Algo excepcionalmente raro o embarazoso",
"LOL": "Una respuesta común a algo gracioso",
"XD": "Una forma extraña de reirse",
"BRO": "Una forma de llamar a un amigo",
"WHAT THE SIGMA": "Una forma de decir What The Heck",
"GYAT": "Una forma de decir trasero",
"SKIBIDI TOILET": "Una serie de youtube sobre un toilet con cabeza",
"NPC": "Persona que parece actuar como personaje no jugable, sin personalidad propia",
"RIZZ": "Habilidad para coquetear, especialmente con éxito",
"GOOFY": "Alguien gracioso o torpe de manera simpática",
"SUS": "Sospechoso o poco confiable",
"BASED": "Algo genuino, auténtico, o admirable",
"SLAY": "Hacer algo extremadamente bien, destacar",
"YEET": "Lanzar algo con fuerza o entusiasmo",
"CAP": "Mentira",
"NO CAP": "Sin mentiras, de verdad",
"DRIP": "Tener mucho estilo o buena ropa",
"BOOMER": "Persona mayor, fuera de onda",
"CHEUGY": "Pasado de moda o poco cool",
"SNAP": "Expresión de sorpresa o admiración",
"L": "Derrota o fracaso",
"W": "Victoria o éxito",
"GG": "buen juego o buena partida",
"EZ": "facil o que fue muy facil ganarte"}

for i in range(5):
    

    word = input("Escribe un meme que no entiendas").upper()
    print(word)

    if word in meme_dict.keys():
        print("el significado es:", meme_dict[word])
    
    else:
        print("lo lamentamos pero no se ha encontrado en el diccionario")
