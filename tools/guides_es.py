# -*- coding: utf-8 -*-
"""Textos en español neutro latinoamericano (tuteo) de las guías. Todo algoritmo entre [[ ]] lo comprueba tools/verify_guides.py."""

UI = {
    "guides": "Guías",
    "crumb_home": "Inicio",
    "breadcrumb_label": "Ruta de navegación",
    "updated": "Actualizado el",
    "on_page": "En esta página",
    "related": "Guías relacionadas",
    "all_guides": "Todas las guías",
    "cta_h": "Practícalo paso a paso en Kiube",
    "cta_p": "Kiube es una app para iPhone y iPad que enseña el 3×3, el 2×2, la pirámide, el 4×4 y el 5×5 con vista plana, movimientos animados en 3D y escaneo de tu propio cubo con la cámara. Está en pruebas en TestFlight; deja tu correo para enterarte del lanzamiento.",
    "cta_more": "Conoce Kiube",
    "hub_title": "Guías del cubo mágico: aprende a resolver todos | Kiube",
    "hub_desc": "Guías gratuitas, paso a paso, para resolver el cubo mágico 3×3, 2×2, 4×4, 5×5 y la pirámide, además de una guía sencilla de la notación de movimientos.",
    "hub_h1": "Guías del cubo mágico",
    "hub_lead": [
        "Seis guías gratuitas que te llevan de un cubo desordenado a un cubo resuelto. Si este es tu primer cubo, empieza por la guía del 3×3: los otros reutilizan sus ideas.",
        "Todos los métodos son los que enseña la app Kiube, y cada secuencia de movimientos de estas páginas se comprobó en un cubo simulado antes de publicarse.",
    ],
    "hub_list_h": "Todas las guías",
    "home_eyebrow": "Guías",
    "home_h2": "Aprende a resolverlo, gratis.",
    "home_lead": "Guías paso a paso del 3×3, el 2×2, la pirámide, el 4×4 y el 5×5, y una guía sencilla de la notación de movimientos.",
    "pyramid_alt": "Dibujo de la pirámide sostenida con la punta U arriba, la L al frente a la izquierda, la R al frente a la derecha y la B atrás.",
    "pyramid_front": "cara del frente, hacia ti",
    "pyramid_caption": "Cómo sostener la pirámide: punta <strong>U</strong> arriba, <strong>L</strong> al frente a la izquierda, <strong>R</strong> al frente a la derecha y <strong>B</strong> atrás.",
}

GUIDES = {}

# ----------------------------------------------------------------------------------------- 3x3
GUIDES["solve3"] = {
    "slug": "resolver-cubo-magico-3x3",
    "title": "Cómo resolver el cubo mágico 3×3: guía paso a paso",
    "desc": "Aprende a resolver el cubo mágico 3×3 con un método sencillo por capas en 7 pasos: qué construye cada paso, los algoritmos y los errores comunes.",
    "crumb": "Resolver el 3×3",
    "hub_title": "Cómo resolver el cubo mágico 3×3",
    "blurb": "El método por capas para principiantes, en 7 pasos, con cada algoritmo explicado.",
    "h1": "Cómo resolver el cubo mágico 3×3, paso a paso",
    "lead": [
        "Esta guía para principiantes enseña el clásico método por capas del cubo mágico 3×3 en siete pasos. No vas a memorizar una lista enorme de movimientos: cada paso construye una cosa clara, entiendes por qué funciona, y los únicos algoritmos que necesitas son secuencias cortas que repites hasta que te salen solas.",
        "Es el mismo método que enseña la app Kiube, y cada secuencia de abajo se probó en un cubo simulado, incluso con miles de mezclas aleatorias resueltas con exactamente estas reglas.",
    ],
    "related": ["notation", "solve2", "solve4"],
    "sections": [
        {"h2": "Antes de empezar", "id": "antes", "blocks": [
            "Toma un cubo mágico 3×3 común. En casi todos los cubos las caras opuestas son blanco y amarillo, verde y azul, rojo y naranja. Los seis <strong>centros</strong> (el cuadro del medio de cada cara) nunca cambian de posición entre sí, así que el color de un centro da nombre a su cara. Todo el método consiste en poner cada arista y cada esquina junto a los centros con los que combina.",
            ("h3", "Las piezas"),
            ("ul", ["<strong>6 centros</strong>, de un solo color. Solo giran en su lugar.",
                    "<strong>12 aristas</strong>, de dos colores. Una arista solo cambia de lugar con otras aristas.",
                    "<strong>8 esquinas</strong>, de tres colores. Una esquina solo cambia de lugar con otras esquinas."]),
            ("h3", "Cómo sostener el cubo"),
            "Empieza con el centro blanco arriba y el centro verde mirando hacia ti. Desde el paso 2 sostienes el cubo con el amarillo arriba. Muchas veces girarás todo el cubo en la mano para llevar una pieza al frente o a la derecha: no hay problema, mientras la cara de arriba siga siendo la misma.",
            ("h3", "Cómo leer los movimientos"),
            "Los movimientos se escriben con letras: <strong>U</strong>, <strong>D</strong>, <strong>F</strong>, <strong>B</strong>, <strong>L</strong>, <strong>R</strong>, las caras de arriba, abajo, frente, atrás, izquierda y derecha (las letras vienen de los nombres en inglés: Up, Down, Front, Back, Left, Right). Una letra sola es un cuarto de vuelta en sentido horario, mirando de frente esa cara. Una letra con apóstrofo, como [[R']], es un cuarto de vuelta en sentido antihorario, y un 2, como [[R2]], es media vuelta. Las secuencias se leen de izquierda a derecha. Si esto es nuevo para ti, lee antes la <a href=\"{notation}\">guía de notación</a>; toma dos minutos.",
        ]},
        {"h2": "Paso 1: la cruz blanca", "id": "paso-1-cruz-blanca", "step": True, "blocks": [
            ("img", "stage_1_white_cross", "Objetivo del paso 1: una cruz blanca en la cara de arriba, con las esquinas aún sin resolver", "Objetivo del paso 1"),
            "<strong>Objetivo:</strong> una cruz blanca en la cara de arriba en la que cada arista blanca también coincide con el centro del lado donde está. Una cruz blanca arriba pero con los colores equivocados en los lados no sirve.",
            "<strong>Por qué funciona:</strong> los centros son tu referencia. La arista blanco-verde debe quedar entre los centros blanco y verde, y así con las demás. Aquí no hay fórmula: usas la capa de abajo como mesa de trabajo y subes una arista a la vez, sin deshacer las que ya están en su lugar.",
            "Toma una arista blanca y fíjate en su otro color; ese es el centro junto al que debe quedar. Después:",
            ("ul", [
                "<strong>Arista en la capa de abajo, con el blanco mirando hacia abajo:</strong> gira la capa D hasta que el otro color de la arista quede justo debajo del centro del mismo color y luego da media vuelta a esa cara lateral ([[F2]] si es la del frente, [[R2]] si es la de la derecha, y así). La arista sube con el blanco arriba.",
                "<strong>Arista en la capa de abajo, con el blanco mirando hacia un lado:</strong> gira todo el cubo para que el centro del otro color de la arista quede a tu derecha. Gira D hasta que la arista quede abajo de la cara del frente, con el blanco mirándote, y haz [[F' R F]]. La arista sube a su lugar y las aristas de la cruz que ya tenías vuelven a su sitio.",
                "<strong>Arista en la capa del medio:</strong> gira la cara lateral que la baja, gira la capa de abajo una vez y devuelve la cara lateral. Para la arista del frente a la derecha es [[R' D' R]]. Ahora está en la capa de abajo: usa uno de los dos casos anteriores.",
                "<strong>Arista arriba pero en el lugar equivocado, o con el blanco hacia el lado:</strong> da media vuelta a su cara lateral para tirarla a la capa de abajo y usa los casos anteriores.",
            ]),
            "Trabaja primero con las aristas que no están en la capa de arriba, y tira una arista de arriba mal puesta solo cuando no quede nada más. Repite hasta que las cuatro aristas blancas estén arriba y cada lado coincida con su centro.",
        ]},
        {"h2": "Paso 2: las esquinas blancas", "id": "paso-2-esquinas-blancas", "step": True, "blocks": [
            ("img", "stage_2_white_corners", "Objetivo del paso 2: toda la cara blanca terminada, con la cruz blanca y las cuatro esquinas blancas", "Objetivo del paso 2"),
            "<strong>Objetivo:</strong> terminar toda la capa blanca: la cara blanca más la primera fila de cada lado.",
            "<strong>Por qué funciona:</strong> cada esquina tiene tres colores y cabe en un solo lugar, entre los tres centros de esos colores. La secuencia [[R U R' U']] saca una esquina de la capa de abajo, la gira y la devuelve, sin tocar el resto de la capa blanca. Repetida, sigue girando la esquina hasta que el blanco mira hacia abajo.",
            "Primero voltea el cubo, como un volante, media vuelta, para que el verde siga al frente: la cruz queda abajo y el amarillo arriba. De aquí hasta el final sostienes el cubo con el amarillo arriba.",
            ("ol", [
                "Busca una esquina con blanco en la capa de arriba. Gira solo la capa de arriba (U) hasta que quede justo encima de su lugar, el hueco entre los centros de sus otros dos colores.",
                "Gira todo el cubo para que ese hueco quede al frente, a la derecha, abajo.",
                "Repite [[R U R' U']] hasta que la esquina baje al hueco con el blanco hacia abajo y los colores de los lados coincidan. Mira dónde está la etiqueta blanca antes de empezar: mirando a la derecha son 1 repetición, mirando arriba 3, mirando al frente 5. No pares a la mitad.",
                "Si una esquina blanca está en la capa de abajo, en el hueco equivocado o girada, llévala al frente a la derecha, abajo, y haz [[R U R' U']] una vez. Sube a la capa de arriba y vuelves al primer punto.",
            ]),
            "Con las cuatro en su sitio, la capa blanca está completa y sus colores laterales coinciden con los centros.",
        ]},
        {"h2": "Paso 3: la capa del medio", "id": "paso-3-capa-del-medio", "step": True, "blocks": [
            ("img", "stage_3_middle_layer", "Objetivo del paso 3: las dos primeras capas terminadas, con solo la capa de arriba por resolver", "Objetivo del paso 3"),
            "<strong>Objetivo:</strong> colocar las cuatro aristas de la capa del medio, terminando las dos primeras capas. Las aristas del medio son las que no tienen amarillo.",
            "<strong>Por qué funciona:</strong> las fórmulas sacan una esquina blanca por un instante, meten la arista y devuelven la esquina, así que la capa blanca sigue entera.",
            ("ol", [
                "Busca una arista de la capa de arriba sin amarillo. Gira la capa de arriba hasta que el color lateral de la arista quede sobre el centro del mismo color, una T al revés. Gira todo el cubo para que esa cara quede frente a ti.",
                "Mira el color de arriba de la arista. Si coincide con el centro de la derecha, la arista va a la derecha: haz [[U R U' R' U' F' U F]].",
                "Si coincide con el centro de la izquierda, la arista va a la izquierda: haz [[U' L' U L U F U' F']].",
                "Si una arista del medio está atascada en el lugar equivocado o volteada, llévala al frente a la derecha y haz la fórmula de la derecha una vez, sea cual sea la arista de arriba. Sube a la capa de arriba y empiezas otra vez desde el primer punto.",
            ]),
            "Repite hasta que las cuatro aristas del medio estén en su sitio. La capa de arriba se verá desordenada en este paso; es normal.",
        ]},
        {"h2": "Paso 4: la cruz amarilla", "id": "paso-4-cruz-amarilla", "step": True, "blocks": [
            ("img", "stage_4_yellow_cross", "Objetivo del paso 4: una cruz amarilla en la cara de arriba", "Objetivo del paso 4"),
            "<strong>Objetivo:</strong> hacer una cruz amarilla en la cara de arriba. Los lados todavía no importan.",
            "<strong>Por qué funciona:</strong> todo lo que falta está en la capa de arriba, y la fórmula [[F R U R' U' F']] voltea aristas de arriba y deja las dos primeras capas en su lugar al final. La figura amarilla de arriba pasa de punto a L, de L a línea y de línea a cruz.",
            "Mira solo las etiquetas amarillas de la cara de arriba. Verás un punto, una L (dos aristas amarillas que se juntan en una esquina), una línea o la cruz.",
            ("ul", [
                "<strong>Punto:</strong> haz la fórmula una vez y mira qué aparece. En total la necesitas tres veces.",
                "<strong>L:</strong> gira la capa de arriba hasta que la L apunte hacia atrás y a la izquierda (las aristas amarillas quedan atrás y a la izquierda). Haz la fórmula. La necesitas dos veces.",
                "<strong>Línea:</strong> gira la capa de arriba para que la línea quede acostada, de izquierda a derecha. Haz la fórmula una vez.",
            ]),
            ("alg", "F R U R' U' F'"),
            "Mira otra vez la cara de arriba y repite hasta que aparezca la cruz.",
        ]},
        {"h2": "Paso 5: alinear las aristas amarillas", "id": "paso-5-aristas-amarillas", "step": True, "blocks": [
            ("img", "stage_5_yellow_edges", "Objetivo del paso 5: la cruz amarilla con cada arista coincidiendo con el centro de su lado", "Objetivo del paso 5"),
            "<strong>Objetivo:</strong> hacer que cada arista de la cruz amarilla coincida con el centro del lado donde está.",
            "<strong>Por qué funciona:</strong> la cruz está lista, pero sus aristas pueden estar en desorden. La fórmula [[R U R' U R U2 R' U]] intercambia la arista del frente con la de la izquierda y deja las de atrás y de la derecha donde están, sin tocar las dos primeras capas.",
            ("ol", [
                "Gira la capa de arriba hasta que al menos dos aristas coincidan con los centros laterales.",
                "Si las cuatro coinciden, pasa al paso 6.",
                "Si dos aristas <em>vecinas</em> coinciden, gira todo el cubo para que queden atrás y a la derecha y haz [[R U R' U R U2 R' U]].",
                "Si las dos aristas correctas son <em>opuestas</em>, o si ningún giro de la capa de arriba da dos coincidencias, haz la fórmula una vez desde cualquier posición y vuelve a mirar.",
            ]),
            "Este paso nunca pasa de dos aplicaciones de la fórmula.",
        ]},
        {"h2": "Paso 6: colocar las esquinas amarillas", "id": "paso-6-posicion-de-esquinas", "step": True, "blocks": [
            ("img", "stage_6_corners_position", "Objetivo del paso 6: las cuatro esquinas amarillas en sus lugares correctos, aunque aún estén giradas", "Objetivo del paso 6"),
            "<strong>Objetivo:</strong> poner cada esquina amarilla en su lugar correcto, aunque todavía esté girada.",
            "<strong>Por qué funciona:</strong> una esquina está en su lugar cuando tiene los mismos tres colores que los tres centros a su alrededor, sin importar hacia dónde apunta su amarillo. La secuencia [[U R U' L' U R' U' L]] mantiene quieta la esquina del frente a la derecha y hace que las otras tres se intercambien en un ciclo.",
            ("ol", [
                "Busca una esquina que ya esté en su lugar. Gira todo el cubo para que quede al frente, a la derecha, arriba.",
                "Haz [[U R U' L' U R' U' L]]. Revisa otra vez las esquinas y repite, siempre con una esquina correcta al frente a la derecha, hasta que las cuatro estén en su lugar.",
                "Si ninguna esquina está en su lugar, haz la secuencia una vez desde cualquier posición y vuelve a mirar.",
            ]),
            "Toma como máximo tres aplicaciones. Si exactamente dos esquinas están en su lugar y las otras dos no se acomodan, mira la sección de errores: puede que el cubo se haya armado mal.",
        ]},
        {"h2": "Paso 7: orientar las esquinas amarillas", "id": "paso-7-orientar-esquinas", "step": True, "blocks": [
            ("img", "stage_7_corners_orient", "Objetivo del paso 7: el cubo resuelto, con todas las esquinas amarillas hacia arriba", "Objetivo del paso 7"),
            "<strong>Objetivo:</strong> girar cada esquina amarilla hasta que la etiqueta amarilla apunte hacia arriba. Con eso termina el cubo.",
            "<strong>Por qué funciona:</strong> [[R' D' R D]] gira la esquina del frente a la derecha, arriba. En el camino las capas de abajo se ven rotas, y eso es normal: cuando todas las esquinas de arriba estén bien, vuelven solas. El secreto es no girar nunca todo el cubo durante este paso, solo la capa de arriba.",
            ("ol", [
                "Gira la capa de arriba hasta que una esquina cuyo amarillo no apunta hacia arriba quede al frente, a la derecha, arriba. Desde aquí no vuelvas a girar todo el cubo.",
                "Repite [[R' D' R D]] hasta que el amarillo de esa esquina apunte hacia arriba. Si su amarillo mira a la derecha son 2 repeticiones; si mira al frente, 4.",
                "Gira solo la capa de arriba (U) para traer la siguiente esquina girada al frente a la derecha y repite el punto anterior. Salta las esquinas que ya tienen el amarillo arriba.",
                "Al final, gira la capa de arriba hasta que todos los lados coincidan con sus centros. El cubo está resuelto.",
            ]),
        ]},
        {"h2": "Errores comunes y cómo corregirlos", "id": "errores-comunes", "blocks": [
            ("ul", [
                "<strong>Una cruz que coincide solo arriba.</strong> Si los colores laterales de una arista blanca no coinciden con los centros, el paso 3 fallará después. Revisa los lados de la cruz antes de seguir.",
                "<strong>Parar una secuencia repetida a la mitad.</strong> En los pasos 2 y 7 el cubo se ve peor antes de verse mejor. Termina las repeticiones de cada esquina.",
                "<strong>Girar todo el cubo en el paso 7.</strong> La fórmula solo funciona con un agarre fijo. Entre una esquina y otra, gira solo la capa de arriba.",
                "<strong>Usar el lado equivocado.</strong> En los pasos 3 y 5 la fórmula no es simétrica. Si la pieza va a la izquierda, usa la versión de la izquierda, o gira el cubo y usa la de la derecha.",
                "<strong>Confusión con el sentido horario.</strong> Un movimiento es horario mirando esa cara. La cara de abajo parece girar al revés porque la miras desde abajo.",
                "<strong>Un último paso imposible.</strong> Una sola esquina girada o una sola arista volteada no ocurre en un cubo que solo se ha girado. Si ves eso, el cubo se desarmó y se volvió a armar mal (o se cambió una etiqueta); desármalo y vuelve a armarlo ya resuelto.",
            ]),
        ]},
        {"h2": "Y ahora, ¿qué sigue?", "id": "siguiente", "blocks": [
            "Cuando puedas resolver el cubo despacio, sin mirar esta página, las mismas ideas abren los otros cubos: el <a href=\"{solve2}\">2×2</a> es un 3×3 sin aristas, el <a href=\"{solve4}\">4×4</a> y el <a href=\"{solve5}\">5×5</a> se resuelven convirtiéndolos en un 3×3, y la <a href=\"{pyra}\">pirámide</a> tiene su propio método corto.",
            "Kiube convierte esta guía en una herramienta de práctica: una vista plana de cada paso, un cubo 3D que anima cada movimiento y un escaneo con la cámara que te dice en qué paso está tu propio cubo.",
        ]},
    ],
}

# ----------------------------------------------------------------------------------------- notación
GUIDES["notation"] = {
    "slug": "notacion-cubo-magico",
    "title": "Notación del cubo mágico: R U F L D B, ' y 2 explicados",
    "desc": "Guía sencilla de la notación del cubo mágico: qué significan R U F L D B, el apóstrofo y el 2, movimientos amplios como Rw, capas internas y rotaciones.",
    "crumb": "Notación de movimientos",
    "hub_title": "Notación del cubo mágico explicada",
    "blurb": "R, U, F, L, D, B, el apóstrofo y el 2: cómo leer cualquier secuencia de movimientos.",
    "h1": "Notación del cubo mágico: cómo leer los movimientos",
    "lead": [
        "Todo tutorial escribe secuencias como R U R' U' en vez de dibujar cada movimiento. Es la notación internacional que se usa en competencias, videos y sitios web. Apréndela una vez y podrás seguir cualquier guía de cualquier cubo.",
        "Esta página cubre las seis caras, el apóstrofo y el 2, los movimientos amplios y de capa interna que se usan en el 4×4 y el 5×5, y las rotaciones de todo el cubo.",
    ],
    "related": ["solve3", "solve2", "solve4"],
    "sections": [
        {"h2": "Las seis caras", "id": "caras", "blocks": [
            "Cada cara tiene una letra, tomada de su nombre en inglés: <strong>U</strong> (Up, arriba), <strong>D</strong> (Down, abajo), <strong>F</strong> (Front, frente), <strong>B</strong> (Back, atrás), <strong>L</strong> (Left, izquierda) y <strong>R</strong> (Right, derecha). Las letras nombran la cara <em>donde está ahora</em>, según cómo sostienes el cubo, así que sostenlo siempre igual durante toda la secuencia.",
            "Una letra sola significa: gira esa cara un cuarto de vuelta <strong>en sentido horario, mirándola de frente</strong>. Solo se mueve esa capa exterior; los centros de las demás caras se quedan donde están.",
            ("table", ["Movimiento", "Gira la cara", "Lo que ves (con el cubo frente a ti)"], [
                ["[[U]]", "de arriba", "las etiquetas de la fila del frente se van a la izquierda"],
                ["[[D]]", "de abajo", "las etiquetas de la fila del frente se van a la derecha"],
                ["[[R]]", "de la derecha", "las etiquetas del frente de la columna derecha suben"],
                ["[[L]]", "de la izquierda", "las etiquetas del frente de la columna izquierda bajan"],
                ["[[F]]", "del frente", "la fila del frente de la cara de arriba pasa a la cara de la derecha"],
                ["[[B]]", "de atrás", "la fila de atrás de la cara de arriba pasa a la cara de la izquierda"],
            ], True),
            "La cara de abajo parece girar al \"revés\" porque la miras desde abajo: vista desde arriba, va al contrario que la U. Esa es la mayor fuente de confusión, así que lee cada movimiento como \"horario, mirando esa cara\".",
        ]},
        {"h2": "Apóstrofo (') y doble (2)", "id": "apostrofo-y-doble", "blocks": [
            ("table", ["Escrito", "Significado", "Ejemplo"], [
                ["[[R]]", "cuarto de vuelta en sentido horario", "cara derecha, en sentido horario"],
                ["[[R']]", "cuarto de vuelta en sentido antihorario (\"R prima\")", "exactamente lo contrario de R"],
                ["[[R2]]", "media vuelta", "dos cuartos de vuelta; el sentido no importa"],
            ], True),
            "Hacer un movimiento y luego su contrario lo deshace: [[R R']] no cambia nada. Una secuencia se lee de izquierda a derecha, un movimiento a la vez. Por ejemplo, [[R U R' U']] es: gira R, luego U, luego R' y por último U'. Mantén el mismo agarre todo el tiempo, sin voltear el cubo entre movimientos. Secuencias como esta son los bloques del método para principiantes de nuestra <a href=\"{solve3}\">guía del 3×3</a>.",
            "Para deshacer una secuencia completa, escríbela al revés y cambia cada movimiento por su contrario. La inversa de [[R U R' U']] es [[U R U' R']].",
        ]},
        {"h2": "Movimientos amplios y capas internas (4×4 y 5×5)", "id": "amplios-e-internas", "blocks": [
            "Los cubos más grandes tienen más capas, así que la notación añade algunos símbolos. Un número cuenta las capas desde la cara que nombras, y una <strong>w</strong> pequeña significa \"amplio\" (wide).",
            ("table", ["Escrito", "Capas que giran", "Ejemplo"], [
                ["[[R]]", "solo la capa exterior", "la capa exterior de la cara derecha"],
                ["[[Rw]]", "dos capas juntas: la exterior y la que está justo debajo", "en el 4×4 es la mitad del cubo"],
                ["[[3Rw]]", "tres capas juntas", "se usa en el 5×5"],
                ["[[2R]]", "solo la segunda capa, contada desde R, ella sola", "una rebanada interna; el apóstrofo y el 2 funcionan como siempre: [[2R']], [[2R2]]"],
            ], True),
            "Así que [[Rw]] es lo mismo que girar [[R]] y [[2R]] juntas. Los giros de capa interna son lo que permite mover centros y piezas de arista sin tocar las esquinas. Se usan en el método de reducción de la <a href=\"{solve4}\">guía del 4×4</a> y de la <a href=\"{solve5}\">guía del 5×5</a>.",
        ]},
        {"h2": "Girar todo el cubo: x, y y z", "id": "rotaciones", "blocks": [
            "Una rotación gira todo el cubo sin cambiar nada en él, solo cómo lo sostienes. Las rotaciones llevan el nombre de la cara que siguen.",
            ("table", ["Escrito", "Todo el cubo gira como", "Resultado"], [
                ["[[x]]", "R", "la cara del frente pasa arriba"],
                ["[[y]]", "U", "la cara del frente pasa a la izquierda; la de arriba sigue arriba"],
                ["[[z]]", "F", "la cara de arriba pasa a la derecha"],
            ], True),
            "El método de Kiube describe los agarres con palabras (\"gira todo el cubo para que la pieza quede al frente, a la derecha\"), así que nunca necesitas x, y ni z para seguir nuestras guías. Otros tutoriales también usan M, E y S para las rebanadas del medio del 3×3; nuestro método tampoco las necesita.",
        ]},
        {"h2": "Práctica rápida", "id": "practica", "blocks": [
            "Sostén un cubo resuelto con un color arriba. Haz [[R U R' U']] seis veces. El cubo vuelve al punto de partida: la secuencia tiene \"orden 6\". Si no vuelve, revisa el sentido de cada movimiento en la tabla de arriba.",
            "Después comprueba la tabla en tu cubo: [[R2]] debe mandar las etiquetas del frente de la columna derecha hacia atrás, y [[U2]] debe intercambiar la fila del frente de la capa de arriba con la de atrás.",
        ]},
    ],
}

# ----------------------------------------------------------------------------------------- 2x2
GUIDES["solve2"] = {
    "slug": "resolver-cubo-magico-2x2",
    "title": "Cómo resolver el cubo mágico 2×2: guía paso a paso",
    "desc": "Resuelve el cubo mágico 2×2 en tres pasos: la primera capa, orientar las esquinas de arriba y colocarlas. Solo tres caras, sin centros que seguir.",
    "crumb": "Resolver el 2×2",
    "hub_title": "Cómo resolver el cubo mágico 2×2",
    "blurb": "Tres pasos y tres caras: la capa blanca, amarillo arriba, esquinas en su lugar.",
    "h1": "Cómo resolver el cubo mágico 2×2",
    "lead": [
        "El 2×2 tiene solo ocho piezas, todas esquinas, así que es el cubo más amable después del 3×3. Esta guía lo resuelve en tres pasos y solo gira tres caras: derecha, arriba y frente.",
        "Si ya resuelves el <a href=\"{solve3}\">3×3</a>, conoces casi todo: las mismas secuencias aparecen aquí. Si no, lee antes la <a href=\"{notation}\">guía de notación</a>.",
    ],
    "related": ["solve3", "notation", "solve4"],
    "sections": [
        {"h2": "Qué tiene de distinto el 2×2", "id": "piezas", "blocks": [
            "El 2×2 tiene 8 esquinas y nada más: ni aristas ni centros. Cada esquina tiene tres colores y siempre los conserva; girar una cara solo cambia esquinas de lugar.",
            "Sin centros, nada dice qué color va en qué cara. El truco es usar una esquina como referencia: la que tiene blanco, rojo y azul (ninguna otra esquina tiene esos tres colores). Sostén el cubo con esa esquina abajo, atrás y a la izquierda, con el blanco hacia abajo. Así el amarillo queda arriba, el verde al frente, el azul atrás, el naranja a la derecha y el rojo a la izquierda.",
            "A partir de ahora solo giras tres caras: [[R]], [[U]] y [[F]]. Nunca mueven la esquina de referencia, así que el cubo sigue en la posición correcta en tu mano.",
        ]},
        {"h2": "Paso 1: la capa blanca", "id": "paso-1-primera-capa", "step": True, "blocks": [
            "<strong>Objetivo:</strong> terminar la capa de abajo: las cuatro esquinas con el blanco hacia abajo y los colores laterales coincidiendo. La esquina de referencia ya está en su lugar, así que faltan tres.",
            "<strong>Cómo:</strong> busca una esquina con blanco en la capa de arriba. Gira solo la capa U hasta que quede justo encima de su hueco: el lugar donde sus otros dos colores coinciden con las caras (verde al frente, naranja a la derecha, azul atrás, rojo a la izquierda). Luego usa la secuencia de ese hueco, repitiéndola hasta que la esquina baje con el blanco hacia abajo. Son 1, 3 o como máximo 5 repeticiones; no pares a la mitad.",
            ("table", ["Hueco (capa de abajo)", "Secuencia"], [
                ["frente a la derecha", "[[R U R' U']]"],
                ["atrás a la derecha", "[[R' U' R U]]"],
                ["frente a la izquierda", "[[F U F' U']]"],
            ], True),
            "Si una esquina blanca está en la capa de abajo pero en el hueco equivocado o girada, usa una vez la secuencia del hueco donde está: sube a la capa de arriba y empiezas otra vez desde el primer punto. Las secuencias son la misma idea vista desde tres lados, así que nunca tienes que girar el cubo en la mano y la esquina de referencia se queda quieta.",
        ]},
        {"h2": "Paso 2: amarillo hacia arriba", "id": "paso-2-orientar", "step": True, "blocks": [
            "<strong>Objetivo:</strong> girar las cuatro esquinas de arriba hasta que todas las etiquetas amarillas apunten hacia arriba. Por ahora las esquinas pueden estar en lugares intercambiados.",
            "<strong>Por qué funciona:</strong> la secuencia [[R U R' U R U2 R']] gira tres esquinas de arriba y deja entera la capa blanca. Su imagen en espejo es [[R U2 R' U' R U' R']]. Junto con giros de U, dejan todos los amarillos hacia arriba.",
            ("ul", [
                "<strong>Exactamente un amarillo arriba:</strong> gira U hasta que esa esquina quede al frente, a la izquierda. Mira la etiqueta amarilla de la esquina de atrás a la izquierda. Si apunta hacia atrás, haz [[R U R' U R U2 R']]. Si apunta a la izquierda, da media vuelta a U y haz [[R U2 R' U' R U' R']].",
                "<strong>Ningún amarillo arriba:</strong> gira U hasta que la etiqueta amarilla de la esquina del frente a la izquierda mire a la izquierda y haz [[R U R' U R U2 R']]. Quedará un amarillo arriba; continúa como arriba.",
                "<strong>Dos amarillos arriba:</strong> gira U hasta que la etiqueta amarilla de la esquina del frente a la izquierda mire al frente y haz [[R U R' U R U2 R']]. De nuevo, quedará un amarillo arriba.",
            ]),
            "Nunca necesitas más de dos de estas secuencias en total.",
        ]},
        {"h2": "Paso 3: esquinas en su lugar", "id": "paso-3-colocar", "step": True, "blocks": [
            "<strong>Objetivo:</strong> llevar cada esquina de arriba a su lugar correcto. Cuando terminas, el cubo está resuelto.",
            "<strong>Por qué funciona:</strong> la secuencia [[R U' R F2 R' U R F2 R2]] intercambia tres esquinas de arriba en un ciclo, sin girarlas y sin tocar la capa de abajo. Una esquina está en su lugar correcto cuando sus dos colores laterales coinciden con los colores de las etiquetas de la capa de abajo justo debajo de ella.",
            ("ol", [
                "Gira U por sus cuatro posiciones y cuenta las esquinas en su lugar correcto. Si en alguna las cuatro coinciden, gira U hasta esa posición y listo.",
                "Si en alguna posición exactamente una esquina está bien, déjala ahí, gira todo el cubo para que esa esquina quede al frente a la derecha, arriba, y haz [[R U' R F2 R' U R F2 R2]]. Revisa otra vez; si no terminó, hazla una vez más.",
                "Si ninguna posición da exactamente una esquina (dos esquinas en diagonal están bien, o ninguna), haz la secuencia una vez desde cualquier posición y vuelve a mirar.",
            ]),
            "Nunca toma más de tres de estas secuencias.",
        ]},
        {"h2": "Consejos", "id": "consejos", "blocks": [
            ("ul", [
                "Si tu 2×2 no tiene etiquetas en alguna cara o tiene colores distintos, comprueba que tu esquina de referencia de verdad tenga blanco, rojo y azul.",
                "Gira despacio en el paso 1: la mayoría de los errores son una repetición que quedó a medias.",
                "Cuando te sientas cómodo, intenta resolver la primera capa sin mirar la guía, y después los dos últimos pasos.",
                "El 2×2 también es un buen calentamiento para el <a href=\"{solve3}\">3×3</a>: la primera capa y las secuencias de esquinas son las mismas.",
            ]),
        ]},
    ],
}

# ----------------------------------------------------------------------------------------- pirámide
GUIDES["pyra"] = {
    "slug": "resolver-piramide-pyraminx",
    "title": "Cómo resolver la pirámide Pyraminx paso a paso",
    "desc": "Resuelve la pirámide Pyraminx en cuatro pasos: alinear los centros, colocar las aristas de la base, las de la cima y girar las puntas. Con notación.",
    "crumb": "Resolver la pirámide",
    "hub_title": "Cómo resolver la pirámide Pyraminx",
    "blurb": "Cuatro pasos cortos: centros, aristas de la base, aristas de la cima y puntas.",
    "h1": "Cómo resolver la pirámide Pyraminx",
    "lead": [
        "El Pyraminx es un rompecabezas en forma de pirámide, con cuatro caras de colores y cuatro ejes de giro. Tiene su propio método: alinear los centros, armar la base, terminar las aristas alrededor de la cima y, al final, girar las puntitas. El método de abajo es el que enseña la app Kiube.",
    ],
    "related": ["solve2", "solve3", "notation"],
    "sections": [
        {"h2": "Las piezas y los movimientos", "id": "piezas", "blocks": [
            ("ul", [
                "<strong>4 puntas</strong>, las piezas pequeñas de los vértices. Cada una tiene tres colores y solo gira en su lugar.",
                "<strong>4 centros</strong>, uno debajo de cada punta, con tres colores cada uno. Un centro nunca sale de su lugar; solo gira. Sus colores te dicen adónde va todo lo demás.",
                "<strong>6 aristas</strong>, entre dos puntas, con dos colores cada una. Pueden ir a cualquier lugar de arista.",
            ]),
            "Sostén la pirámide con la punta <strong>U</strong> arriba, la punta <strong>L</strong> al frente a la izquierda, la punta <strong>R</strong> al frente a la derecha y la punta <strong>B</strong> atrás. La cara opuesta a la punta U, abajo, es la <em>base</em>. Las tres caras alrededor de la cima son la <em>cara del frente</em> (hacia ti), la <em>cara de atrás a la derecha</em> y la <em>cara de atrás a la izquierda</em>.",
            ("svg", "pyramid"),
            "<strong>Una letra mayúscula</strong>, como [[U]], gira una punta junto con la capa que está debajo, un tercio de vuelta en sentido horario, mirando esa punta desde afuera. <strong>Un apóstrofo</strong>, como [[U']], la gira al otro lado. Solo hay dos sentidos; no existe la media vuelta. <strong>Una letra minúscula</strong>, como [[u]], gira solo la punta, nada más.",
        ]},
        {"h2": "Paso 1: alinear los centros", "id": "paso-1-centros", "step": True, "blocks": [
            "<strong>Objetivo:</strong> girar cada capa hasta que su centro coincida con los colores de las caras a su alrededor.",
            "Un centro puede estar a un tercio de vuelta de su lugar, hacia cualquier lado. Gira la capa de esa punta con su letra mayúscula hasta que los tres colores del centro queden en las caras correctas. Hazlo con [[U]], [[L]], [[R]] y [[B]], una por una; cada capa necesita como máximo un giro. Los centros nunca cambian de lugar, así que desde aquí son tu referencia.",
        ]},
        {"h2": "Paso 2: las tres aristas de la base", "id": "paso-2-aristas-de-la-base", "step": True, "blocks": [
            "<strong>Objetivo:</strong> colocar las tres aristas de la base, cada una entre sus dos centros y con sus colores coincidiendo con ellos. Girar U nunca toca las aristas de la base, así que puedes acercar las otras desde arriba sin perder las que ya tienes.",
            "Elige una arista de la base que no esté en su lugar. Gira toda la pirámide alrededor de la punta de arriba hasta que el hueco que vas a llenar sea el de <strong>atrás a la derecha</strong>: la arista de abajo de la cara de atrás a la derecha, entre las puntas R y B. Toda arista de la base tiene el color de la base en una etiqueta y un color lateral en la otra. Búscala en la capa de arriba y mira dónde está la etiqueta con el color de la base.",
            ("table", ["La arista está...", "Su etiqueta del color de la base mira a...", "Haz"], [
                ["arriba, atrás (entre U y B)", "la cara de atrás a la derecha", "[[U B U' B']]"],
                ["arriba, atrás (entre U y B)", "la cara de atrás a la izquierda", "[[R' U R U']]"],
                ["arriba, a la izquierda (entre U y L)", "la cara de atrás a la izquierda", "[[B U B' U']]"],
                ["arriba, a la izquierda (entre U y L)", "la cara del frente", "[[R' U' R U]]"],
                ["arriba, a la derecha (entre U y R)", "la cara del frente", "[[B U' B' U]]"],
                ["arriba, a la derecha (entre U y R)", "la cara de atrás a la derecha", "[[U R' U' R]]"],
            ]),
            "Cada una de estas secuencias mueve solo aristas de arriba y el hueco que estás llenando, así que las aristas de la base que ya colocaste se quedan quietas, y cada una deja la arista en su hueco del lado correcto.",
            "<strong>Una arista en la base pero en el lugar equivocado o volteada:</strong> gira la pirámide para que esa arista quede en el hueco de atrás a la derecha y haz [[U B U' B']]. Sube a la capa de arriba; después colócala como en la tabla.",
            "Repite con cada arista de la base hasta que las tres estén en su lugar. Rara vez toma más de seis de estas secuencias en total.",
        ]},
        {"h2": "Paso 3: las tres aristas de la cima", "id": "paso-3-aristas-de-la-cima", "step": True, "blocks": [
            "<strong>Objetivo:</strong> colocar las últimas tres aristas, las que están alrededor de la punta de arriba. Con la base lista, solo pueden estar mal de dos maneras: en lugares cambiados o volteadas.",
            ("ol", [
                "<strong>Lugares cambiados:</strong> mira los dos colores de cada arista de arriba y comprueba si está entre los dos centros que coinciden. Si alguna no lo está, haz [[R B U B' U' R']]. Si las aristas todavía no están en su lugar, hazla otra vez; toma como máximo dos veces. El sentido contrario es [[R U B U' B' R']].",
                "<strong>Volteadas:</strong> una arista que está en su lugar correcto pero con los dos colores intercambiados está volteada, y las aristas volteadas siempre aparecen de a pares. Gira la pirámide alrededor de la punta de arriba para que la arista de arriba que no está volteada quede al frente a la izquierda y las dos volteadas queden al frente a la derecha y atrás. Haz [[U R U' B U' B' U R']]. Las dos se voltean de vuelta.",
            ]),
            "Todas estas secuencias dejan en paz los centros y la base.",
        ]},
        {"h2": "Paso 4: girar las puntas", "id": "paso-4-puntas", "step": True, "blocks": [
            "<strong>Objetivo:</strong> girar cada punta hasta que sus tres colores coincidan con las caras a su alrededor. Las puntas van al final porque cada giro de capa arrastra su punta; ajustarlas al final significa que nada más las va a descolocar.",
            "Gira una punta con su letra minúscula: [[u]], [[l]], [[r]] o [[b]]. Cada punta está a un giro como máximo, hacia un lado o hacia el otro. Por ejemplo, la punta izquierda hacia un lado y la derecha hacia el otro es [[l r']]. Cuando las cuatro coinciden, la pirámide está resuelta.",
        ]},
        {"h2": "Consejos para la pirámide", "id": "consejos", "blocks": [
            ("ul", [
                "Si un giro de capa se ve distinto de lo que esperas, comprueba que miras la punta desde afuera: el sentido horario siempre se ve desde la punta que giras.",
                "El Pyraminx es pequeño y es fácil girar dos capas sin querer. Sostén quieta la punta que no estás girando.",
                "Las mismas ideas, trabajar una cosa a la vez y proteger la parte terminada, son la base del <a href=\"{solve3}\">método del 3×3</a>.",
            ]),
        ]},
    ],
}

# ----------------------------------------------------------------------------------------- 4x4
GUIDES["solve4"] = {
    "slug": "resolver-cubo-magico-4x4",
    "title": "Cómo resolver el cubo mágico 4×4: método de reducción",
    "desc": "Resuelve el cubo mágico 4×4 por reducción: arma los centros, empareja las aristas, resuélvelo como un 3×3 y corrige la paridad. Fórmulas explicadas.",
    "crumb": "Resolver el 4×4",
    "hub_title": "Cómo resolver el cubo mágico 4×4",
    "blurb": "Redúcelo a un 3×3: centros, aristas emparejadas, final de 3×3 y las dos correcciones de paridad.",
    "h1": "Cómo resolver el cubo mágico 4×4 por reducción",
    "lead": [
        "El 4×4 no es un cubo nuevo: es un 3×3 cuyas piezas vienen en pedazos. Si juntas los cuadritos de centro de cada color y emparejas las dos piezas de cada arista, el cubo se comporta como un 3×3, y lo terminas con el método que ya conoces. Eso se llama reducción, y es como la app Kiube enseña el 4×4.",
        "Debes sentirte cómodo con la <a href=\"{solve3}\">guía del 3×3</a> y con la <a href=\"{notation}\">notación</a> de los movimientos amplios ([[Rw]]) y de las capas internas ([[2R]]) antes de empezar.",
    ],
    "related": ["solve3", "solve5", "notation"],
    "sections": [
        {"h2": "Qué tiene de distinto el 4×4", "id": "piezas", "blocks": [
            ("ul", [
                "<strong>8 esquinas</strong>, exactamente como en el 3×3.",
                "<strong>24 centros</strong>: cada cara tiene un bloque de 2×2 con cuatro piezas de centro. No son fijas: las capas internas las llevan de una cara a otra.",
                "<strong>24 piezas de arista</strong> en pares: cada par es una arista con dos colores, y las dos piezas deben coincidir para contar como arista. Las piezas de una arista se llaman alas.",
            ]),
            "Como ningún centro se queda quieto, ningún color está atado a una cara. Los colores solo significan algo unos junto a otros, en los pares opuestos de siempre: blanco y amarillo, verde y azul, rojo y naranja. Elige los colores de modo que, con el blanco arriba y el verde al frente, el rojo quede a la derecha. Si armas los centros en la disposición en espejo, la última etapa terminará con dos colores intercambiados y tendrás que rehacer los centros.",
            "El plan tiene cuatro etapas: <strong>centros</strong>, <strong>aristas</strong>, una <strong>revisión de paridad</strong> y el <strong>final de 3×3</strong>.",
        ]},
        {"h2": "Etapa 1: los centros", "id": "etapa-1-centros", "step": True, "blocks": [
            "<strong>Objetivo:</strong> juntar, en cada cara, las cuatro piezas de centro de un color. Las aristas y las esquinas se quedan como están; en esta etapa pueden estar hechas un desorden.",
            "<strong>Las fórmulas:</strong> [[2D' F' 2U2 F 2D F' 2U2 F]] intercambia tres piezas de centro en un ciclo y no mueve nada más en el cubo. La primera pieza va de la esquina inferior derecha de la cara derecha a la esquina inferior derecha de la cara del frente, la segunda va de ahí a la esquina superior derecha de la cara de atrás, y la tercera cierra el ciclo en la cara derecha. Otra fórmula, [[U 2F 2D 2F' U' 2F 2D' 2F']], también hace un ciclo de tres centros (dos en la cara de arriba, uno en la cara del frente), y existen muchas más.",
            "<strong>Cómo usarlas:</strong> busca una pieza de centro en una cara equivocada y una cara donde le corresponde estar. Si la pieza no está donde la fórmula la toma, gira una cara antes, haz la fórmula y deshaz ese giro después, por ejemplo [[D]], la fórmula y [[D']]. El giro de preparación no estropea nada, porque se deshace al final. Repite hasta que cada cara tenga un solo color. Empieza por la cara que ya tiene más piezas bien.",
        ]},
        {"h2": "Etapa 2: emparejar las aristas", "id": "etapa-2-aristas", "step": True, "blocks": [
            "<strong>Objetivo:</strong> emparejar todas las aristas: las dos alas de cada arista deben mostrar los mismos dos colores, de la misma manera. Los centros que terminaste no pueden deshacerse.",
            "<strong>Las fórmulas:</strong> [[U F 2U2 F' U' F 2U2 F']] y [[U F 2D F' U' F 2D' F']] intercambian tres alas en un ciclo y dejan los centros, las esquinas y las otras alas donde estaban. Con un giro antes y el giro contrario después para preparar, cualquier ala llega a la arista que estás armando, por ejemplo [[R]], la fórmula y [[R']]. Cuando las doce aristas están emparejadas, el cubo es un 3×3 por dentro.",
            "<strong>Consejo:</strong> las dos alas de una arista se distinguen por su orientación, así que cada ala tiene exactamente una manera de quedar en un lugar. Si al final dos alas solo se pueden emparejar intercambiándolas, la fórmula [[2R2 F2 2R' F2 2L F2 2L' F2 D2 2L' D2 2R']] intercambia dos alas (las alas derechas de las aristas de arriba atrás y de abajo atrás) y nada más que se vea: los cuatro centros de la cara de atrás también giran media vuelta entre sí, lo que no se nota cuando los centros están listos.",
        ]},
        {"h2": "Etapa 3: paridad", "id": "etapa-3-paridad", "step": True, "blocks": [
            "<strong>Objetivo:</strong> comprobar si el cubo reducido es un 3×3 posible y, si no lo es, corregirlo. En el 4×4 las rebanadas internas giran dos alas a la vez, y eso puede dejar una situación que un 3×3 de verdad nunca tiene. No se ve antes de resolver; la descubres por sus síntomas en la siguiente etapa.",
            ("ul", [
                "<strong>Una o tres aristas amarillas arriba</strong> cuando llegas a la cruz amarilla (paso 4 del método del 3×3): una arista volteada. Haz [[Rw U2 2R' F2 Rw2 D2 2R' D2 Rw2 F2 2L U2 2R2 Rw']]. Mueve alas en las capas de arriba y de abajo, así que la cruz blanca se deshace: después de la fórmula, vuelve a empezar el método del 3×3 desde el paso 1.",
                "<strong>Exactamente dos esquinas en su lugar</strong> cuando colocas las esquinas amarillas (paso 6): dos aristas están intercambiadas. Haz [[2R2 U2 2R2 Uw2 2R2 2U2]], que intercambia las aristas de arriba al frente y de arriba atrás y nada más, y luego repite los pasos 5 y 6.",
            ]),
            "Después de la primera fórmula también puede aparecer el problema del intercambio; por eso las dos revisiones son independientes. Puedes encontrarte una, las dos o ninguna.",
        ]},
        {"h2": "Etapa 4: terminar como un 3×3", "id": "etapa-4-tres-por-tres", "step": True, "blocks": [
            "<strong>Objetivo:</strong> con los centros y las aristas listos, el cubo es un 3×3 con piezas grandes. Resuélvelo con los siete pasos de la <a href=\"{solve3}\">guía del 3×3</a>, girando solo las caras exteriores. Los giros exteriores hacen en el cubo reducido exactamente lo que hacen en un 3×3, así que los centros y las aristas no se deshacen.",
            "Ten presentes los síntomas de paridad de la etapa 3: una arista volteada aparece en la cruz amarilla, y aristas intercambiadas aparecen en la posición de las esquinas.",
        ]},
        {"h2": "Consejos", "id": "consejos", "blocks": [
            ("ul", [
                "Ten paciencia: el 4×4 pide muchos más movimientos que el 3×3. Haz los centros y las aristas de a uno.",
                "Comprueba siempre los pares opuestos (blanco–amarillo, verde–azul, rojo–naranja) antes de comprometerte con un esquema de colores de los centros.",
                "La app Kiube puede escanear tu 4×4 y guiarte un movimiento a la vez, incluidas las fórmulas de arriba.",
            ]),
        ]},
    ],
}

# ----------------------------------------------------------------------------------------- 5x5
GUIDES["solve5"] = {
    "slug": "resolver-cubo-magico-5x5",
    "title": "Cómo resolver el cubo mágico 5×5: método de reducción",
    "desc": "Resuelve el cubo mágico 5×5 por reducción: junta los centros alrededor de los fijos, empareja las aristas y termina como un 3×3. Sin paridad que corregir.",
    "crumb": "Resolver el 5×5",
    "hub_title": "Cómo resolver el cubo mágico 5×5",
    "blurb": "La misma idea de reducción del 4×4, con centros fijos y sin paridad.",
    "h1": "Cómo resolver el cubo mágico 5×5 por reducción",
    "lead": [
        "El 5×5 se resuelve igual que el 4×4: conviértelo en un 3×3 juntando los centros y emparejando las aristas, y termina con el método del 3×3. En realidad es un poco más fácil, porque el centro del medio de cada cara nunca se mueve y el 5×5 no tiene paridad que corregir.",
        "Lee antes la <a href=\"{solve4}\">guía del 4×4</a>, si todavía no lo has hecho: las fórmulas son las mismas.",
    ],
    "related": ["solve4", "solve3", "notation"],
    "sections": [
        {"h2": "Qué tiene de distinto el 5×5", "id": "piezas", "blocks": [
            ("ul", [
                "<strong>8 esquinas</strong>, como en el 3×3.",
                "<strong>54 centros</strong>: nueve por cara, un bloque de 3×3 de un color. La pieza del medio de cada cara nunca sale de su lugar, igual que en el 3×3: da nombre a la cara. Las otras ocho deben juntarse alrededor de ella.",
                "<strong>36 piezas de arista</strong>, en tríos. La del medio ya se comporta como una arista de 3×3; las dos alas a su lado deben emparejarse con ella.",
            ]),
            "Como los centros del medio son fijos, los colores vuelven a estar atados a las caras, y puedes comprobar los centros terminados con ellos. Te encontrarás con dos notaciones que el 3×3 no usa: [[Rw]] (dos capas), [[3Rw]] (tres capas) y [[2R]] (solo la segunda capa), explicadas en la <a href=\"{notation}\">guía de notación</a>.",
        ]},
        {"h2": "Etapa 1: los centros", "id": "etapa-1-centros", "step": True, "blocks": [
            "<strong>Objetivo:</strong> en cada cara, juntar las ocho piezas de centro exteriores con el color de la pieza del medio.",
            "<strong>Las fórmulas:</strong> los mismos ciclos de tres piezas del 4×4 funcionan aquí, por ejemplo [[2D' F' 2U2 F 2D F' 2U2 F]] y [[U 2F 2D 2F' U' 2F 2D' 2F']]. Dos más usan la tercera capa y existen solo en el 5×5: [[U 2F 3U 2F' U' 2F 3U' 2F']] y [[U 3F 2U 3F' U' 3F 2U' 3F']]. Cada una mueve tres piezas de centro en un ciclo y nada más.",
            "<strong>Cómo usarlas:</strong> busca una pieza en una cara equivocada y una cara donde le corresponde estar. Si no está donde la fórmula la toma, gira una cara antes, haz la fórmula y deshaz el giro después. La pieza fija del medio de cada cara te dice de qué color es la cara, así que nunca tienes que adivinar.",
        ]},
        {"h2": "Etapa 2: las aristas", "id": "etapa-2-aristas", "step": True, "blocks": [
            "<strong>Objetivo:</strong> emparejar todas las aristas: las tres piezas de cada arista, la del medio y las dos alas, deben mostrar los mismos dos colores. Los centros terminados no pueden deshacerse.",
            "<strong>Las fórmulas:</strong> [[U F 2U2 F' U' F 2U2 F']] y [[U F 2D F' U' F 2D' F']] intercambian tres alas en un ciclo y dejan los centros, las esquinas, las piezas del medio de las aristas y las otras alas donde estaban. Para alcanzar un ala de otra arista, gira una cara antes, haz la fórmula y deshaz el giro: [[R]], la fórmula, [[R']].",
            "La pieza del medio de cada arista sirve de guía: las dos alas deben mostrar los mismos colores que ella, de la misma manera.",
        ]},
        {"h2": "Etapa 3: sin paridad", "id": "etapa-3-sin-paridad", "step": True, "blocks": [
            "No existe la paridad en el 5×5. Con los centros y las aristas listos, el cubo siempre es un 3×3 posible, porque la pieza del medio de cada arista y los centros fijos deciden qué ala es cuál. Puedes ir directo a la última etapa.",
        ]},
        {"h2": "Etapa 4: terminar como un 3×3", "id": "etapa-4-tres-por-tres", "step": True, "blocks": [
            "<strong>Objetivo:</strong> resolver el cubo reducido con los siete pasos de la <a href=\"{solve3}\">guía del 3×3</a>, girando solo las caras exteriores. Los centros y las aristas se quedan como están, porque las caras exteriores no los deshacen.",
            "Todo lo que aprendiste en el 3×3 vale: [[F R U R' U' F']] sigue haciendo la cruz amarilla, y [[R U R' U R U2 R']] sigue girando las esquinas de arriba.",
        ]},
        {"h2": "Consejos", "id": "consejos", "blocks": [
            ("ul", [
                "Espera una resolución larga. Haz una pausa entre etapas; nada de lo que terminaste se deshace mientras descansas.",
                "Sostén el cubo siempre igual en cada fórmula: los giros de preparación antes de ella suponen el mismo agarre.",
                "La app Kiube puede escanear tu 5×5 y guiarte un movimiento a la vez.",
            ]),
        ]},
    ],
}
