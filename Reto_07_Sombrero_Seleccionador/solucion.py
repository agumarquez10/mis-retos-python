preguntas = [
    {
        "pregunta":"Te encuentras ante un camino desconocido en el Bosque Prohibido al anochecer. ¿Qué te motiva a adentrarte en él?",
        "opciones":{
            "1": ("La oportunidad de demostrar tu valor y enfrentar lo que sea que habite ahí.", "Gryffindor"),
            "2": ("La promesa de hallar un recurso valioso u objeto que te dé una ventaja estratégica.", "Slytherin"),
            "3": ("La posibilidad de descubrir criaturas mágicas desconocidas o tomos antiguos.", "Ravenclaw"),
            "4": ("La sospecha de que un compañero se perdió dentro y necesita tu ayuda.", "Hufflepuff"),
        },
    },
    {
        "pregunta":"Un profesor acusa injustamente a todo tu grupo por una travesura que no cometieron. ¿Cómo reaccionas?",
        "opciones":{
            "1": ("Te mantienes en silencio y buscas discreta ventaja de la situación para beneficiar tu posición.", "Slytherin"),
            "2": ("Analizas la situación con calma y presentas argumentos lógicos que demuestren la imposibilidad del hecho.", "Ravenclaw"),
            "3": ("Das un paso al frente de inmediato para defender al grupo con coraje, asumiendo el riesgo.", "Gryffindor"),
            "4": ("Apoyas a tus compañeros en silencio y sugieres que todos asuman la tarea juntos para mantenerse unidos.", "Hufflepuff"),
        },
    },
    {
        "pregunta": "¿Qué cualidad te gustaría que la historia recordara de ti cuando dejes Hogwarts?",
        "opciones":{
            "1": ("Tu capacidad de liderazgo, gran astucia y haber alcanzado la cima", "Slytherin"),
            "2": ("Tu audacia e inquebrantable espíritu de lucha.", "Gryffindor"),
            "3": ("Tu brillantez intelectual y sed insaciable de conocimiento.", "Ravenclaw"),
            "4": ("Tu lealtad intachable, bondad y constante trabajo duro.", "Hufflepuff"),
        },
    },
    {
        "pregunta": "En la clase de Pociones te permiten elegir un elixir para consumir. ¿Cuál escoges?",
        "opciones":{
            "1": ("El elixir de la concordia, que garantiza la paz y protección de tus seres queridos.", "Hufflepuff"),
            "2": ("El elixir de la mente abierta, que revela los misterios más profundos del universo.", "Ravenclaw"),
            "3": ("El elixir de la persuasión, que asegura el éxito en tus ambiciones.", "Slytherin"),
            "4": ("El elixir del valor indomable, que elimina cualquier rastro de temor.", "Gryffindor"),
        },
    },
    {
        "pregunta": "En un duelo mágico contra un oponente hábil, ¿cuál es tu estilo de combate?",
        "opciones": {
            "1": ("Calculador, estudiando la técnica del rival para contraatacar sus puntos débiles.", "Ravenclaw"),
            "2": ("Estratégico, recurriendo a distracciones o cualquier truco útil para asegurar la victoria.", "Slytherin"),
            "3": ("Directo y audaz, lanzándote a la ofensiva con los hechizos más potentes.", "Gryffindor"),
            "4": ("Defensivo y perseverante, resistiendo con paciencia hasta que el oponente se agote", "Hufflepuff"),
        },
    }]  

puntos = {"Gryffindor": 0, "Ravenclaw": 0, "Slytherin": 0, "Hufflepuff": 0}

for bloque in preguntas:
    print(bloque["pregunta"])

    for tecla,(texto, _) in bloque["opciones"].items():
        print(f" {tecla}) {texto}")

    while True:
        eleccion = input("Tu respuesta (1-4): ")
        if eleccion in bloque["opciones"]:
            break
        print("Esa opcion no existe, prueba de nuevo.")

    categoria = bloque["opciones"][eleccion][1]
    puntos[categoria] += 1

print(f"Vas a formar parte de: {max(puntos, key=puntos.get)}")