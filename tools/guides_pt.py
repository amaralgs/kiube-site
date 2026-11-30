# -*- coding: utf-8 -*-
"""Textos em português (Brasil) dos guias. Todo algoritmo entre [[ ]] é conferido por tools/verify_guides.py."""

UI = {
    "guides": "Guias",
    "crumb_home": "Início",
    "breadcrumb_label": "Trilha de navegação",
    "updated": "Atualizado em",
    "on_page": "Nesta página",
    "related": "Guias relacionados",
    "all_guides": "Todos os guias",
    "cta_h": "Pratique passo a passo no Kiube",
    "cta_p": "O Kiube é um app para iPhone e iPad que ensina o 3×3, o 2×2, a pirâmide, o 4×4 e o 5×5 com vista plana, movimentos animados em 3D e escaneamento do seu próprio cubo pela câmera. Está em teste no TestFlight; deixe seu e-mail para saber do lançamento.",
    "cta_more": "Conheça o Kiube",
    "hub_title": "Guias do cubo mágico: aprenda a resolver todos | Kiube",
    "hub_desc": "Guias gratuitos, passo a passo, para resolver o cubo mágico 3×3, 2×2, 4×4, 5×5 e a pirâmide, além de um guia simples da notação dos movimentos.",
    "hub_h1": "Guias do cubo mágico",
    "hub_lead": [
        "Seis guias gratuitos que levam você de um cubo embaralhado a um cubo resolvido. Se este é o seu primeiro cubo, comece pelo guia do 3×3: os outros reaproveitam as ideias dele.",
        "Todos os métodos são os que o app Kiube ensina, e cada sequência de movimentos destas páginas foi conferida num cubo simulado antes de ser publicada.",
    ],
    "hub_list_h": "Todos os guias",
    "home_eyebrow": "Guias",
    "home_h2": "Aprenda a resolver, de graça.",
    "home_lead": "Guias passo a passo do 3×3, do 2×2, da pirâmide, do 4×4 e do 5×5, e um guia simples da notação dos movimentos.",
    "pyramid_alt": "Desenho da pirâmide segurada com a ponta U em cima, a L na frente à esquerda, a R na frente à direita e a B atrás.",
    "pyramid_front": "face da frente, virada para você",
    "pyramid_caption": "Como segurar a pirâmide: ponta <strong>U</strong> em cima, <strong>L</strong> na frente à esquerda, <strong>R</strong> na frente à direita e <strong>B</strong> atrás.",
}

GUIDES = {}

# ----------------------------------------------------------------------------------------- 3x3
GUIDES["solve3"] = {
    "slug": "resolver-cubo-magico-3x3",
    "title": "Como resolver o cubo mágico 3×3: guia passo a passo",
    "desc": "Aprenda a resolver o cubo mágico 3×3 com um método simples por camadas em 7 passos: o que cada passo constrói, os algoritmos e os erros comuns.",
    "crumb": "Resolver o 3×3",
    "hub_title": "Como resolver o cubo mágico 3×3",
    "blurb": "O método por camadas para iniciantes, em 7 passos, com cada algoritmo explicado.",
    "h1": "Como resolver o cubo mágico 3×3, passo a passo",
    "lead": [
        "Este guia para iniciantes ensina o clássico método por camadas do cubo mágico 3×3 em sete passos. Você não vai decorar uma lista enorme de movimentos: cada passo constrói uma coisa clara, você entende por que funciona, e os únicos algoritmos de que precisa são sequências curtas que você repete até ficarem naturais.",
        "É o mesmo método que o app Kiube ensina, e cada sequência abaixo foi testada num cubo simulado, inclusive em milhares de embaralhamentos aleatórios resolvidos com exatamente estas regras.",
    ],
    "related": ["notation", "solve2", "solve4"],
    "sections": [
        {"h2": "Antes de começar", "id": "antes", "blocks": [
            "Pegue um cubo mágico 3×3 comum. Em quase todos os cubos as faces opostas são branco e amarelo, verde e azul, vermelho e laranja. Os seis <strong>centros</strong> (o quadrado do meio de cada face) nunca mudam de posição entre si, então a cor de um centro dá nome à face. Todo o método consiste em colocar cada aresta e cada canto ao lado dos centros com que combinam.",
            ("h3", "As peças"),
            ("ul", ["<strong>6 centros</strong>, de uma cor cada. Só giram no lugar.",
                    "<strong>12 arestas</strong>, de duas cores cada. Uma aresta só troca de lugar com outras arestas.",
                    "<strong>8 cantos</strong>, de três cores cada. Um canto só troca de lugar com outros cantos."]),
            ("h3", "Como segurar o cubo"),
            "Comece com o centro branco em cima e o centro verde virado para você. A partir do passo 2 você segura o cubo com o amarelo em cima. Muitas vezes você vai girar o cubo inteiro na mão para levar uma peça para a frente ou para a direita: tudo bem, desde que a face de cima continue a mesma.",
            ("h3", "Como ler os movimentos"),
            "Os movimentos são escritos com letras: <strong>U</strong>, <strong>D</strong>, <strong>F</strong>, <strong>B</strong>, <strong>L</strong>, <strong>R</strong>, as faces de cima, de baixo, da frente, de trás, da esquerda e da direita (as letras vêm dos nomes em inglês: Up, Down, Front, Back, Left, Right). Uma letra sozinha é um quarto de volta no sentido horário, olhando de frente para aquela face. Uma letra com apóstrofo, como [[R']], é um quarto de volta no sentido anti-horário, e um 2, como [[R2]], é meia volta. As sequências se leem da esquerda para a direita. Se isso é novidade, leia antes o <a href=\"{notation}\">guia de notação</a>; leva dois minutos.",
        ]},
        {"h2": "Passo 1: a cruz branca", "id": "passo-1-cruz-branca", "step": True, "blocks": [
            ("img", "stage_1_white_cross", "Objetivo do passo 1: uma cruz branca na face de cima, com os cantos ainda por resolver", "Objetivo do passo 1"),
            "<strong>Objetivo:</strong> uma cruz branca na face de cima em que cada aresta branca também combina com o centro da lateral em que está. Uma cruz branca em cima, mas com as cores erradas nas laterais, não vale.",
            "<strong>Por que funciona:</strong> os centros são a sua referência. A aresta branco-verde precisa ficar entre os centros branco e verde, e assim por diante. Não há fórmula aqui: você usa a camada de baixo como bancada e sobe uma aresta de cada vez, sem desmanchar as que já estão no lugar.",
            "Pegue uma aresta branca e veja qual é a outra cor dela; esse é o centro ao lado do qual ela precisa ficar. Depois:",
            ("ul", [
                "<strong>Aresta na camada de baixo, com o branco olhando para baixo:</strong> gire a camada D até a outra cor da aresta ficar bem embaixo do centro da mesma cor e depois dê meia volta na face lateral ([[F2]] se for a da frente, [[R2]] se for a da direita, e assim por diante). A aresta sobe com o branco em cima.",
                "<strong>Aresta na camada de baixo, com o branco olhando para o lado:</strong> gire o cubo inteiro para que o centro da outra cor da aresta fique à sua direita. Gire D até a aresta ficar embaixo da face da frente, com o branco olhando para você, e faça [[F' R F]]. A aresta sobe para o lugar dela e as arestas da cruz que você já tinha voltam ao lugar.",
                "<strong>Aresta na camada do meio:</strong> gire a face lateral que a leva para baixo, gire a camada de baixo uma vez e devolva a face lateral. Para a aresta da frente à direita isso é [[R' D' R]]. Agora ela está na camada de baixo: use um dos dois casos acima.",
                "<strong>Aresta em cima, mas no lugar errado ou com o branco para o lado:</strong> dê meia volta na face lateral dela para derrubá-la na camada de baixo e use os casos acima.",
            ]),
            "Trabalhe primeiro nas arestas que não estão na camada de cima e só derrube uma aresta de cima mal colocada quando não restar mais nada. Repita até as quatro arestas brancas estarem em cima e cada lateral combinar com o seu centro.",
        ]},
        {"h2": "Passo 2: os cantos brancos", "id": "passo-2-cantos-brancos", "step": True, "blocks": [
            ("img", "stage_2_white_corners", "Objetivo do passo 2: a face branca inteira pronta, com a cruz branca e os quatro cantos brancos", "Objetivo do passo 2"),
            "<strong>Objetivo:</strong> terminar a camada branca inteira: a face branca mais a primeira fileira de cada lateral.",
            "<strong>Por que funciona:</strong> cada canto tem três cores e só cabe num lugar, entre os três centros dessas cores. A sequência [[R U R' U']] tira um canto da camada de baixo, gira e devolve, sem mexer no resto da camada branca. Repetida, ela continua girando o canto até o branco olhar para baixo.",
            "Primeiro vire o cubo de ponta-cabeça, como um volante, meia volta, para o verde continuar na frente: a cruz fica embaixo e o amarelo em cima. Daqui até o fim você segura o cubo com o amarelo em cima.",
            ("ol", [
                "Ache um canto com branco na camada de cima. Gire só a camada de cima (U) até ele ficar bem acima do seu lugar, o encaixe entre os centros das duas outras cores dele.",
                "Gire o cubo inteiro para esse encaixe ficar na frente, à direita, embaixo.",
                "Repita [[R U R' U']] até o canto descer para o encaixe com o branco para baixo e as cores laterais combinando. Veja onde está o adesivo branco antes de começar: olhando para a direita são 1 repetição, olhando para cima 3, olhando para a frente 5. Não pare no meio.",
                "Se um canto branco está na camada de baixo, no encaixe errado ou torcido, leve-o para a frente, à direita, embaixo e faça [[R U R' U']] uma vez. Ele sobe para a camada de cima e você volta ao primeiro item.",
            ]),
            "Com os quatro no lugar, a camada branca está completa e as cores laterais combinam com os centros.",
        ]},
        {"h2": "Passo 3: a camada do meio", "id": "passo-3-camada-do-meio", "step": True, "blocks": [
            ("img", "stage_3_middle_layer", "Objetivo do passo 3: as duas primeiras camadas prontas, restando só a camada de cima", "Objetivo do passo 3"),
            "<strong>Objetivo:</strong> colocar as quatro arestas da camada do meio, terminando as duas primeiras camadas. As arestas do meio são as que não têm amarelo.",
            "<strong>Por que funciona:</strong> as fórmulas tiram um canto branco por um instante, encaixam a aresta e devolvem o canto, então a camada branca continua inteira.",
            ("ol", [
                "Ache uma aresta da camada de cima sem amarelo. Gire a camada de cima até a cor lateral da aresta ficar acima do centro da mesma cor, um T de ponta-cabeça. Gire o cubo inteiro para essa face ficar virada para você.",
                "Olhe a cor de cima da aresta. Se ela combina com o centro da direita, a aresta vai para a direita: faça [[U R U' R' U' F' U F]].",
                "Se combina com o centro da esquerda, a aresta vai para a esquerda: faça [[U' L' U L U F U' F']].",
                "Se uma aresta do meio está presa no lugar errado ou virada, leve-a para a frente, à direita, e faça a fórmula da direita uma vez, seja qual for a aresta de cima. Ela sobe para a camada de cima e você recomeça do primeiro item.",
            ]),
            "Repita até as quatro arestas do meio estarem no lugar. A camada de cima vai parecer bagunçada neste passo; é normal.",
        ]},
        {"h2": "Passo 4: a cruz amarela", "id": "passo-4-cruz-amarela", "step": True, "blocks": [
            ("img", "stage_4_yellow_cross", "Objetivo do passo 4: uma cruz amarela na face de cima", "Objetivo do passo 4"),
            "<strong>Objetivo:</strong> fazer uma cruz amarela na face de cima. As laterais ainda não importam.",
            "<strong>Por que funciona:</strong> tudo o que falta está na camada de cima, e a fórmula [[F R U R' U' F']] vira arestas de cima e devolve as duas primeiras camadas ao lugar no fim. O desenho amarelo em cima vai de ponto para L, de L para linha e de linha para cruz.",
            "Olhe só os adesivos amarelos da face de cima. Você vai ver um ponto, um L (duas arestas amarelas que se encontram num canto), uma linha ou a cruz.",
            ("ul", [
                "<strong>Ponto:</strong> faça a fórmula uma vez e veja o que aparece. No total você precisa dela três vezes.",
                "<strong>L:</strong> gire a camada de cima até o L apontar para trás e para a esquerda (as arestas amarelas ficam atrás e à esquerda). Faça a fórmula. Você precisa dela duas vezes.",
                "<strong>Linha:</strong> gire a camada de cima para a linha ficar deitada, da esquerda para a direita. Faça a fórmula uma vez.",
            ]),
            ("alg", "F R U R' U' F'"),
            "Olhe a face de cima de novo e repita até a cruz aparecer.",
        ]},
        {"h2": "Passo 5: alinhar as arestas amarelas", "id": "passo-5-arestas-amarelas", "step": True, "blocks": [
            ("img", "stage_5_yellow_edges", "Objetivo do passo 5: a cruz amarela com cada aresta combinando com o centro da sua lateral", "Objetivo do passo 5"),
            "<strong>Objetivo:</strong> fazer cada aresta da cruz amarela combinar com o centro da lateral em que está.",
            "<strong>Por que funciona:</strong> a cruz está pronta, mas as arestas podem estar fora de ordem. A fórmula [[R U R' U R U2 R' U]] troca a aresta da frente com a da esquerda e deixa as de trás e da direita onde estão, sem mexer nas duas primeiras camadas.",
            ("ol", [
                "Gire a camada de cima até pelo menos duas arestas combinarem com os centros laterais.",
                "Se as quatro combinam, vá para o passo 6.",
                "Se duas arestas <em>vizinhas</em> combinam, gire o cubo inteiro para elas ficarem atrás e à direita e faça [[R U R' U R U2 R' U]].",
                "Se as duas arestas certas são <em>opostas</em>, ou se nenhum giro da camada de cima dá duas combinações, faça a fórmula uma vez em qualquer posição e olhe de novo.",
            ]),
            "Este passo nunca passa de duas aplicações da fórmula.",
        ]},
        {"h2": "Passo 6: posicionar os cantos amarelos", "id": "passo-6-posicao-dos-cantos", "step": True, "blocks": [
            ("img", "stage_6_corners_position", "Objetivo do passo 6: os quatro cantos amarelos nos lugares certos, mesmo que ainda torcidos", "Objetivo do passo 6"),
            "<strong>Objetivo:</strong> colocar cada canto amarelo no lugar certo, mesmo que ainda esteja torcido.",
            "<strong>Por que funciona:</strong> um canto está no lugar quando tem as mesmas três cores dos três centros ao redor, não importa para onde aponta o amarelo dele. A sequência [[U R U' L' U R' U' L]] mantém o canto da frente à direita parado e faz os outros três trocarem de lugar num ciclo.",
            ("ol", [
                "Procure um canto que já esteja no lugar dele. Gire o cubo inteiro para ele ficar na frente, à direita, em cima.",
                "Faça [[U R U' L' U R' U' L]]. Confira os cantos de novo e repita, sempre com um canto certo na frente à direita, até os quatro estarem no lugar.",
                "Se nenhum canto está no lugar, faça a sequência uma vez em qualquer posição e olhe de novo.",
            ]),
            "Leva no máximo três aplicações. Se exatamente dois cantos estão no lugar e os outros dois não se resolvem, veja a seção de erros: o cubo pode ter sido montado errado.",
        ]},
        {"h2": "Passo 7: orientar os cantos amarelos", "id": "passo-7-orientar-cantos", "step": True, "blocks": [
            ("img", "stage_7_corners_orient", "Objetivo do passo 7: o cubo resolvido, com todos os cantos amarelos para cima", "Objetivo do passo 7"),
            "<strong>Objetivo:</strong> girar cada canto amarelo até o adesivo amarelo apontar para cima. Isso termina o cubo.",
            "<strong>Por que funciona:</strong> [[R' D' R D]] gira o canto da frente à direita, em cima. No caminho as camadas de baixo parecem estragadas, e isso é normal: quando todos os cantos de cima estiverem certos, elas voltam sozinhas. O segredo é nunca girar o cubo inteiro neste passo, só a camada de cima.",
            ("ol", [
                "Gire a camada de cima até um canto cujo amarelo não aponta para cima ficar na frente, à direita, em cima. A partir daqui não gire mais o cubo inteiro.",
                "Repita [[R' D' R D]] até o amarelo desse canto apontar para cima. Se o amarelo olha para a direita, são 2 repetições; se olha para a frente, 4.",
                "Gire só a camada de cima (U) para trazer o próximo canto torcido para a frente à direita e repita o item anterior. Pule os cantos que já têm o amarelo em cima.",
                "No fim, gire a camada de cima até todas as laterais combinarem com os centros. O cubo está resolvido.",
            ]),
        ]},
        {"h2": "Erros comuns e como corrigir", "id": "erros-comuns", "blocks": [
            ("ul", [
                "<strong>Uma cruz que combina só em cima.</strong> Se as cores laterais de uma aresta branca não combinam com os centros, o passo 3 vai falhar depois. Confira as laterais da cruz antes de seguir.",
                "<strong>Parar uma sequência repetida no meio.</strong> Nos passos 2 e 7 o cubo parece pior antes de melhorar. Termine as repetições de cada canto.",
                "<strong>Girar o cubo inteiro no passo 7.</strong> A fórmula só funciona com uma pegada fixa. Entre um canto e outro, gire só a camada de cima.",
                "<strong>Usar o lado errado.</strong> Nos passos 3 e 5 a fórmula não é simétrica. Se a peça vai para a esquerda, use a versão da esquerda, ou gire o cubo e use a da direita.",
                "<strong>Confusão com o sentido horário.</strong> Um movimento é horário olhando para aquela face. A face de baixo parece girar ao contrário porque você olha para ela por baixo.",
                "<strong>Um último passo impossível.</strong> Um único canto torcido ou uma única aresta virada não acontece num cubo que só foi girado. Se você vir isso, o cubo foi desmontado e montado errado (ou um adesivo foi trocado); desmonte e monte de novo já resolvido.",
            ]),
        ]},
        {"h2": "E agora?", "id": "proximos", "blocks": [
            "Quando você resolver o cubo devagar, sem olhar esta página, as mesmas ideias abrem os outros cubos: o <a href=\"{solve2}\">2×2</a> é um 3×3 sem arestas, o <a href=\"{solve4}\">4×4</a> e o <a href=\"{solve5}\">5×5</a> se resolvem transformando-os num 3×3, e a <a href=\"{pyra}\">pirâmide</a> tem um método curto próprio.",
            "O Kiube transforma este guia numa ferramenta de prática: uma vista plana de cada passo, um cubo 3D que anima cada movimento e um escaneamento pela câmera que diz em que passo está o seu cubo.",
        ]},
    ],
}

# ----------------------------------------------------------------------------------------- notação
GUIDES["notation"] = {
    "slug": "notacao-cubo-magico",
    "title": "Notação do cubo mágico: R U F L D B, ' e 2 explicados",
    "desc": "Guia simples da notação do cubo mágico: o que significam R U F L D B, o apóstrofo e o 2, movimentos largos como Rw, camadas internas e rotações x y z.",
    "crumb": "Notação dos movimentos",
    "hub_title": "Notação do cubo mágico explicada",
    "blurb": "R, U, F, L, D, B, o apóstrofo e o 2: como ler qualquer sequência de movimentos.",
    "h1": "Notação do cubo mágico: como ler os movimentos",
    "lead": [
        "Todo tutorial escreve sequências como R U R' U' em vez de desenhar cada movimento. Essa é a notação internacional usada em competições, vídeos e sites. Aprenda uma vez e você acompanha qualquer guia de qualquer cubo.",
        "Esta página cobre as seis faces, o apóstrofo e o 2, os movimentos largos e de camada interna usados no 4×4 e no 5×5, e as rotações do cubo inteiro.",
    ],
    "related": ["solve3", "solve2", "solve4"],
    "sections": [
        {"h2": "As seis faces", "id": "faces", "blocks": [
            "Cada face tem uma letra, tirada do nome em inglês: <strong>U</strong> (Up, cima), <strong>D</strong> (Down, baixo), <strong>F</strong> (Front, frente), <strong>B</strong> (Back, trás), <strong>L</strong> (Left, esquerda) e <strong>R</strong> (Right, direita). As letras nomeiam a face <em>onde ela está agora</em>, em relação à forma como você segura o cubo, então segure sempre do mesmo jeito durante a sequência toda.",
            "Uma letra sozinha quer dizer: gire aquela face um quarto de volta <strong>no sentido horário, olhando de frente para ela</strong>. Só essa camada de fora se move; os centros das outras faces ficam onde estão.",
            ("table", ["Movimento", "Gira a face", "O que você vê (com o cubo à sua frente)"], [
                ["[[U]]", "de cima", "os adesivos da fileira da frente vão para a esquerda"],
                ["[[D]]", "de baixo", "os adesivos da fileira da frente vão para a direita"],
                ["[[R]]", "da direita", "os adesivos da frente da coluna da direita sobem"],
                ["[[L]]", "da esquerda", "os adesivos da frente da coluna da esquerda descem"],
                ["[[F]]", "da frente", "a fileira da frente da face de cima vai para a face da direita"],
                ["[[B]]", "de trás", "a fileira de trás da face de cima vai para a face da esquerda"],
            ], True),
            "A face de baixo parece girar para o lado \"errado\" porque você olha para ela por baixo: vista de cima, ela vai ao contrário do U. Essa é a maior fonte de confusão, então leia cada movimento como \"horário, olhando para aquela face\".",
        ]},
        {"h2": "Apóstrofo (') e dois (2)", "id": "apostrofo-e-dois", "blocks": [
            ("table", ["Escrito", "Significado", "Exemplo"], [
                ["[[R]]", "um quarto de volta no sentido horário", "face da direita, no sentido horário"],
                ["[[R']]", "um quarto de volta no sentido anti-horário (\"R linha\")", "o exato contrário de R"],
                ["[[R2]]", "meia volta", "dois quartos de volta; o sentido não importa"],
            ], True),
            "Fazer um movimento e depois o seu contrário desfaz tudo: [[R R']] não muda nada. Uma sequência se lê da esquerda para a direita, um movimento por vez. Por exemplo, [[R U R' U']] é: gire R, depois U, depois R' e por fim U'. Mantenha a mesma pegada o tempo todo, sem virar o cubo entre os movimentos. Sequências assim são os blocos do método para iniciantes do nosso <a href=\"{solve3}\">guia do 3×3</a>.",
            "Para desfazer uma sequência inteira, escreva-a de trás para a frente e troque cada movimento pelo seu contrário. O inverso de [[R U R' U']] é [[U R U' R']].",
        ]},
        {"h2": "Movimentos largos e camadas internas (4×4 e 5×5)", "id": "largos-e-internas", "blocks": [
            "Cubos maiores têm mais camadas, então a notação ganha alguns símbolos. Um número conta as camadas a partir da face citada, e um <strong>w</strong> pequeno quer dizer \"largo\" (wide).",
            ("table", ["Escrito", "Camadas que giram", "Exemplo"], [
                ["[[R]]", "só a camada de fora", "a camada de fora da face da direita"],
                ["[[Rw]]", "duas camadas juntas: a de fora e a que está logo embaixo", "no 4×4 isso é metade do cubo"],
                ["[[3Rw]]", "três camadas juntas", "usado no 5×5"],
                ["[[2R]]", "só a segunda camada, contada a partir de R, sozinha", "uma fatia interna; o apóstrofo e o 2 funcionam como sempre: [[2R']], [[2R2]]"],
            ], True),
            "Então [[Rw]] é o mesmo que girar [[R]] e [[2R]] juntas. Os giros de camada interna são o que permite mexer centros e peças de aresta sem tocar nos cantos. Eles são usados no método de redução do <a href=\"{solve4}\">guia do 4×4</a> e do <a href=\"{solve5}\">guia do 5×5</a>.",
        ]},
        {"h2": "Girar o cubo inteiro: x, y e z", "id": "rotacoes", "blocks": [
            "Uma rotação gira o cubo inteiro sem mudar nada nele, só a forma como você o segura. As rotações têm o nome da face que acompanham.",
            ("table", ["Escrito", "O cubo inteiro gira como", "Resultado"], [
                ["[[x]]", "R", "a face da frente vai para cima"],
                ["[[y]]", "U", "a face da frente vai para a esquerda; a de cima continua em cima"],
                ["[[z]]", "F", "a face de cima vai para a direita"],
            ], True),
            "O método do Kiube descreve as pegadas em palavras (\"gire o cubo inteiro para a peça ficar na frente, à direita\"), então você nunca precisa de x, y ou z para acompanhar os nossos guias. Outros tutoriais também usam M, E e S para as fatias do meio do 3×3; o nosso método também não precisa delas.",
        ]},
        {"h2": "Prática rápida", "id": "pratica", "blocks": [
            "Segure um cubo resolvido com uma cor em cima. Faça [[R U R' U']] seis vezes. O cubo volta ao ponto de partida: a sequência tem \"ordem 6\". Se não voltar, confira o sentido de cada movimento na tabela acima.",
            "Depois confira a tabela no seu cubo: [[R2]] deve mandar os adesivos da frente da coluna da direita para trás, e [[U2]] deve trocar a fileira da frente da camada de cima com a de trás.",
        ]},
    ],
}

# ----------------------------------------------------------------------------------------- 2x2
GUIDES["solve2"] = {
    "slug": "resolver-cubo-magico-2x2",
    "title": "Como resolver o cubo mágico 2×2: guia passo a passo",
    "desc": "Resolva o cubo mágico 2×2 em três passos: a primeira camada, orientar os cantos de cima e colocá-los no lugar. Só três faces, sem centros para acompanhar.",
    "crumb": "Resolver o 2×2",
    "hub_title": "Como resolver o cubo mágico 2×2",
    "blurb": "Três passos e três faces: a camada branca, amarelo para cima, cantos no lugar.",
    "h1": "Como resolver o cubo mágico 2×2",
    "lead": [
        "O 2×2 tem só oito peças, todas cantos, então é o cubo mais gentil depois do 3×3. Este guia o resolve em três passos e só gira três faces: direita, cima e frente.",
        "Se você já resolve o <a href=\"{solve3}\">3×3</a>, conhece quase tudo: as mesmas sequências aparecem aqui. Se não, leia antes o <a href=\"{notation}\">guia de notação</a>.",
    ],
    "related": ["solve3", "notation", "solve4"],
    "sections": [
        {"h2": "O que o 2×2 tem de diferente", "id": "pecas", "blocks": [
            "O 2×2 tem 8 cantos e mais nada: sem arestas e sem centros. Cada canto tem três cores e as mantém sempre; girar uma face só troca cantos de lugar.",
            "Sem centros, nada diz qual cor vai em qual face. O truque é usar um canto como referência: o que tem branco, vermelho e azul (nenhum outro canto tem essas três cores). Segure o cubo com esse canto embaixo, atrás e à esquerda, com o branco para baixo. Assim o amarelo fica em cima, o verde na frente, o azul atrás, o laranja à direita e o vermelho à esquerda.",
            "Daqui em diante você só gira três faces: [[R]], [[U]] e [[F]]. Elas nunca movem o canto de referência, então o cubo continua do jeito certo na sua mão.",
        ]},
        {"h2": "Passo 1: a camada branca", "id": "passo-1-primeira-camada", "step": True, "blocks": [
            "<strong>Objetivo:</strong> terminar a camada de baixo: os quatro cantos com o branco para baixo e as cores laterais combinando. O canto de referência já está no lugar, então faltam três.",
            "<strong>Como:</strong> ache um canto com branco na camada de cima. Gire só a camada U até ele ficar bem acima do encaixe dele: o lugar onde as duas outras cores dele combinam com as faces (verde na frente, laranja à direita, azul atrás, vermelho à esquerda). Depois use a sequência desse encaixe, repetindo até o canto descer com o branco para baixo. São 1, 3 ou no máximo 5 repetições; não pare no meio.",
            ("table", ["Encaixe (camada de baixo)", "Sequência"], [
                ["frente à direita", "[[R U R' U']]"],
                ["trás à direita", "[[R' U' R U]]"],
                ["frente à esquerda", "[[F U F' U']]"],
            ], True),
            "Se um canto branco está na camada de baixo, mas no encaixe errado ou torcido, use uma vez a sequência do encaixe onde ele está: ele sobe para a camada de cima e você recomeça do primeiro item. As sequências são a mesma ideia vista de três lados, então você nunca precisa girar o cubo na mão e o canto de referência fica parado.",
        ]},
        {"h2": "Passo 2: amarelo para cima", "id": "passo-2-orientar", "step": True, "blocks": [
            "<strong>Objetivo:</strong> girar os quatro cantos de cima até todos os adesivos amarelos apontarem para cima. Por enquanto os cantos podem estar trocados de lugar.",
            "<strong>Por que funciona:</strong> a sequência [[R U R' U R U2 R']] gira três cantos de cima e deixa a camada branca inteira. A imagem espelhada dela é [[R U2 R' U' R U' R']]. Junto com giros de U, elas deixam todos os amarelos para cima.",
            ("ul", [
                "<strong>Exatamente um amarelo em cima:</strong> gire U até esse canto ficar na frente, à esquerda. Olhe o adesivo amarelo do canto de trás à esquerda. Se ele aponta para trás, faça [[R U R' U R U2 R']]. Se aponta para a esquerda, dê meia volta em U e faça [[R U2 R' U' R U' R']].",
                "<strong>Nenhum amarelo em cima:</strong> gire U até o adesivo amarelo do canto da frente à esquerda olhar para a esquerda e faça [[R U R' U R U2 R']]. Um amarelo vai ficar em cima; continue como acima.",
                "<strong>Dois amarelos em cima:</strong> gire U até o adesivo amarelo do canto da frente à esquerda olhar para a frente e faça [[R U R' U R U2 R']]. De novo, um amarelo fica em cima.",
            ]),
            "Você nunca precisa de mais do que duas dessas sequências no total.",
        ]},
        {"h2": "Passo 3: cantos no lugar", "id": "passo-3-posicionar", "step": True, "blocks": [
            "<strong>Objetivo:</strong> levar cada canto de cima ao lugar certo. Quando você termina, o cubo está resolvido.",
            "<strong>Por que funciona:</strong> a sequência [[R U' R F2 R' U R F2 R2]] troca três cantos de cima num ciclo, sem torcê-los e sem mexer na camada de baixo. Um canto está no lugar certo quando as duas cores laterais dele combinam com as cores dos adesivos da camada de baixo bem embaixo dele.",
            ("ol", [
                "Gire U pelas suas quatro posições e conte os cantos no lugar certo. Se em alguma delas os quatro combinam, gire U até essa posição e pronto.",
                "Se em alguma posição exatamente um canto está certo, deixe-o ali, gire o cubo inteiro para esse canto ficar na frente à direita, em cima, e faça [[R U' R F2 R' U R F2 R2]]. Confira de novo; se não terminou, faça mais uma vez.",
                "Se nenhuma posição dá exatamente um canto (dois cantos em diagonal estão certos, ou nenhum), faça a sequência uma vez em qualquer posição e olhe de novo.",
            ]),
            "Nunca leva mais do que três dessas sequências.",
        ]},
        {"h2": "Dicas", "id": "dicas", "blocks": [
            ("ul", [
                "Se o seu 2×2 não tem adesivos em alguma face ou tem cores diferentes, confira se o seu canto de referência tem mesmo branco, vermelho e azul.",
                "Gire devagar no passo 1: a maioria dos erros é uma repetição que ficou pela metade.",
                "Quando estiver à vontade, tente resolver a primeira camada sem olhar o guia, depois os dois últimos passos.",
                "O 2×2 também é um bom aquecimento para o <a href=\"{solve3}\">3×3</a>: a primeira camada e as sequências de cantos são as mesmas.",
            ]),
        ]},
    ],
}

# ----------------------------------------------------------------------------------------- pirâmide
GUIDES["pyra"] = {
    "slug": "resolver-piramide-pyraminx",
    "title": "Como resolver a pirâmide Pyraminx passo a passo",
    "desc": "Resolva a pirâmide Pyraminx em quatro passos: alinhar os centros, colocar as arestas da base, as do topo e girar as pontas. Com notação.",
    "crumb": "Resolver a pirâmide",
    "hub_title": "Como resolver a pirâmide Pyraminx",
    "blurb": "Quatro passos curtos: centros, arestas da base, arestas do topo e pontas.",
    "h1": "Como resolver a pirâmide Pyraminx",
    "lead": [
        "O Pyraminx é um quebra-cabeça em forma de pirâmide, com quatro faces coloridas e quatro eixos de giro. Ele tem um método próprio: alinhar os centros, montar a base, terminar as arestas em volta do topo e, por último, girar as pontinhas. O método abaixo é o que o app Kiube ensina.",
    ],
    "related": ["solve2", "solve3", "notation"],
    "sections": [
        {"h2": "As peças e os movimentos", "id": "pecas", "blocks": [
            ("ul", [
                "<strong>4 pontas</strong>, as peças pequenas dos vértices. Cada uma tem três cores e só gira no lugar.",
                "<strong>4 centros</strong>, um embaixo de cada ponta, com três cores cada. Um centro nunca sai do lugar; só gira. As cores dele dizem para onde vai tudo o mais.",
                "<strong>6 arestas</strong>, entre duas pontas, com duas cores cada. Elas podem ir para qualquer lugar de aresta.",
            ]),
            "Segure a pirâmide com a ponta <strong>U</strong> em cima, a ponta <strong>L</strong> na frente à esquerda, a ponta <strong>R</strong> na frente à direita e a ponta <strong>B</strong> atrás. A face oposta à ponta U, embaixo, é a <em>base</em>. As três faces em volta do topo são a <em>face da frente</em> (virada para você), a <em>face de trás à direita</em> e a <em>face de trás à esquerda</em>.",
            ("svg", "pyramid"),
            "<strong>Uma letra maiúscula</strong>, como [[U]], gira uma ponta junto com a camada embaixo dela, um terço de volta no sentido horário, olhando para aquela ponta de fora. <strong>Um apóstrofo</strong>, como [[U']], gira para o outro lado. Só existem dois sentidos; não há meia volta. <strong>Uma letra minúscula</strong>, como [[u]], gira só a ponta, nada mais.",
        ]},
        {"h2": "Passo 1: alinhar os centros", "id": "passo-1-centros", "step": True, "blocks": [
            "<strong>Objetivo:</strong> girar cada camada até o centro dela combinar com as cores das faces em volta.",
            "Um centro pode estar um terço de volta fora do lugar, para qualquer lado. Gire a camada daquela ponta com a letra maiúscula até as três cores do centro ficarem nas faces certas. Faça isso com [[U]], [[L]], [[R]] e [[B]], uma de cada vez; cada camada precisa de no máximo um giro. Os centros nunca trocam de lugar, então daqui em diante eles são a sua referência.",
        ]},
        {"h2": "Passo 2: as três arestas da base", "id": "passo-2-arestas-da-base", "step": True, "blocks": [
            "<strong>Objetivo:</strong> colocar as três arestas da base, cada uma entre os dois centros dela e com as cores combinando com eles. Girar U nunca toca nas arestas da base, então você aproxima as outras por cima sem perder as que já tem.",
            "Escolha uma aresta da base que não esteja no lugar. Gire a pirâmide inteira em volta da ponta de cima até o encaixe que você vai preencher ser o de <strong>trás à direita</strong>: a aresta de baixo da face de trás à direita, entre as pontas R e B. Toda aresta da base tem a cor da base num adesivo e uma cor lateral no outro. Ache-a na camada de cima e veja onde está o adesivo com a cor da base.",
            ("table", ["A aresta está...", "O adesivo da cor da base olha para...", "Faça"], [
                ["em cima, atrás (entre U e B)", "a face de trás à direita", "[[U B U' B']]"],
                ["em cima, atrás (entre U e B)", "a face de trás à esquerda", "[[R' U R U']]"],
                ["em cima, à esquerda (entre U e L)", "a face de trás à esquerda", "[[B U B' U']]"],
                ["em cima, à esquerda (entre U e L)", "a face da frente", "[[R' U' R U]]"],
                ["em cima, à direita (entre U e R)", "a face da frente", "[[B U' B' U]]"],
                ["em cima, à direita (entre U e R)", "a face de trás à direita", "[[U R' U' R]]"],
            ]),
            "Cada uma dessas sequências mexe só nas arestas de cima e no encaixe que você está preenchendo, então as arestas da base que você já colocou ficam quietas, e cada uma põe a aresta no encaixe do lado certo.",
            "<strong>Uma aresta na base, mas no lugar errado ou virada:</strong> gire a pirâmide para essa aresta ficar no encaixe de trás à direita e faça [[U B U' B']]. Ela sobe para a camada de cima; depois coloque-a como na tabela.",
            "Repita para cada aresta da base até as três estarem no lugar. Raramente leva mais de seis dessas sequências no total.",
        ]},
        {"h2": "Passo 3: as três arestas do topo", "id": "passo-3-arestas-do-topo", "step": True, "blocks": [
            "<strong>Objetivo:</strong> colocar as três últimas arestas, as que ficam em volta da ponta de cima. Com a base pronta, elas só podem estar erradas de duas formas: em lugares trocados ou viradas.",
            ("ol", [
                "<strong>Lugares trocados:</strong> olhe as duas cores de cada aresta de cima e veja se ela está entre os dois centros que combinam. Se alguma não está, faça [[R B U B' U' R']]. Se as arestas ainda não estão no lugar, faça de novo; leva no máximo duas vezes. O sentido contrário é [[R U B U' B' R']].",
                "<strong>Viradas:</strong> uma aresta que está no lugar certo, mas com as duas cores trocadas, está virada, e as arestas viradas sempre aparecem em pares. Gire a pirâmide em volta da ponta de cima para a aresta de cima que não está virada ficar na frente à esquerda e as duas viradas ficarem na frente à direita e atrás. Faça [[U R U' B U' B' U R']]. As duas desviram.",
            ]),
            "Todas essas sequências deixam os centros e a base em paz.",
        ]},
        {"h2": "Passo 4: girar as pontas", "id": "passo-4-pontas", "step": True, "blocks": [
            "<strong>Objetivo:</strong> girar cada ponta até as três cores dela combinarem com as faces em volta. As pontas ficam por último porque cada giro de camada leva a ponta junto; ajustá-las no fim significa que nada mais vai atrapalhá-las.",
            "Gire uma ponta com a letra minúscula dela: [[u]], [[l]], [[r]] ou [[b]]. Cada ponta está a no máximo um giro de distância, para um lado ou para o outro. Por exemplo, a ponta da esquerda para um lado e a da direita para o outro é [[l r']]. Quando as quatro combinam, a pirâmide está resolvida.",
        ]},
        {"h2": "Dicas para a pirâmide", "id": "dicas", "blocks": [
            ("ul", [
                "Se um giro de camada parece diferente do esperado, confira se você olha a ponta de fora: o sentido horário é sempre visto da ponta que você gira.",
                "O Pyraminx é pequeno e é fácil girar duas camadas sem querer. Segure parada a ponta que você não está girando.",
                "As mesmas ideias, trabalhar uma coisa por vez e proteger a parte pronta, são a base do <a href=\"{solve3}\">método do 3×3</a>.",
            ]),
        ]},
    ],
}

# ----------------------------------------------------------------------------------------- 4x4
GUIDES["solve4"] = {
    "slug": "resolver-cubo-magico-4x4",
    "title": "Como resolver o cubo mágico 4×4: método de redução",
    "desc": "Resolva o cubo mágico 4×4 por redução: monte os centros, emparelhe as arestas, resolva como um 3×3 e corrija a paridade. Fórmulas explicadas.",
    "crumb": "Resolver o 4×4",
    "hub_title": "Como resolver o cubo mágico 4×4",
    "blurb": "Reduza-o a um 3×3: centros, arestas emparelhadas, final de 3×3 e as duas correções de paridade.",
    "h1": "Como resolver o cubo mágico 4×4 por redução",
    "lead": [
        "O 4×4 não é um cubo novo: é um 3×3 cujas peças vêm em pedaços. Se você juntar os quadradinhos de centro de cada cor e emparelhar as duas peças de cada aresta, o cubo passa a se comportar como um 3×3, e você termina com o método que já conhece. Isso se chama redução, e é como o app Kiube ensina o 4×4.",
        "Você deve estar à vontade com o <a href=\"{solve3}\">guia do 3×3</a> e com a <a href=\"{notation}\">notação</a> dos movimentos largos ([[Rw]]) e das camadas internas ([[2R]]) antes de começar.",
    ],
    "related": ["solve3", "solve5", "notation"],
    "sections": [
        {"h2": "O que o 4×4 tem de diferente", "id": "pecas", "blocks": [
            ("ul", [
                "<strong>8 cantos</strong>, exatamente como no 3×3.",
                "<strong>24 centros</strong>: cada face tem um bloco 2×2 de quatro peças de centro. Elas não são fixas: as camadas internas as levam de uma face para outra.",
                "<strong>24 peças de aresta</strong> em pares: cada par é uma aresta com duas cores, e as duas peças precisam combinar para valer como aresta. As peças de uma aresta se chamam alas.",
            ]),
            "Como nenhum centro fica parado, nenhuma cor está presa a uma face. As cores só significam algo umas ao lado das outras, nos pares opostos de sempre: branco e amarelo, verde e azul, vermelho e laranja. Escolha as cores de modo que, com o branco em cima e o verde na frente, o vermelho fique à direita. Se você montar os centros no arranjo espelhado, o último estágio terminará com duas cores trocadas e você precisará refazer os centros.",
            "O plano tem quatro estágios: <strong>centros</strong>, <strong>arestas</strong>, uma <strong>conferência de paridade</strong> e o <strong>final de 3×3</strong>.",
        ]},
        {"h2": "Estágio 1: os centros", "id": "estagio-1-centros", "step": True, "blocks": [
            "<strong>Objetivo:</strong> juntar, em cada face, as quatro peças de centro de uma cor. Arestas e cantos ficam como estão; nesta fase podem estar uma bagunça.",
            "<strong>As fórmulas:</strong> [[2D' F' 2U2 F 2D F' 2U2 F]] troca três peças de centro num ciclo e não mexe em mais nada no cubo. A primeira peça vai do canto inferior direito da face da direita para o canto inferior direito da face da frente, a segunda vai dali para o canto superior direito da face de trás, e a terceira fecha o ciclo na face da direita. Outra fórmula, [[U 2F 2D 2F' U' 2F 2D' 2F']], também faz um ciclo de três centros (dois na face de cima, um na face da frente), e existem muitas outras.",
            "<strong>Como usar:</strong> ache uma peça de centro numa face errada e uma face onde ela deveria estar. Se a peça não está onde a fórmula a pega, gire uma face antes, faça a fórmula e desfaça esse giro depois, por exemplo [[D]], a fórmula e [[D']]. O giro de preparação não estraga nada, porque é desfeito no fim. Repita até cada face ter uma só cor. Comece pela face que já tem mais peças certas.",
        ]},
        {"h2": "Estágio 2: emparelhar as arestas", "id": "estagio-2-arestas", "step": True, "blocks": [
            "<strong>Objetivo:</strong> emparelhar todas as arestas: as duas alas de cada aresta precisam mostrar as mesmas duas cores, do mesmo jeito. Os centros que você terminou não podem se desfazer.",
            "<strong>As fórmulas:</strong> [[U F 2U2 F' U' F 2U2 F']] e [[U F 2D F' U' F 2D' F']] trocam três alas num ciclo e deixam os centros, os cantos e as outras alas onde estavam. Com um giro antes e o giro contrário depois para preparar, qualquer ala chega à aresta que você está montando, por exemplo [[R]], a fórmula e [[R']]. Quando as doze arestas estão emparelhadas, o cubo é um 3×3 por dentro.",
            "<strong>Dica:</strong> as duas alas de uma aresta se distinguem pela orientação, então cada ala tem exatamente uma forma de ficar num lugar. Se bem no fim duas alas só puderem ser emparelhadas trocando-as de lugar, a fórmula [[2R2 F2 2R' F2 2L F2 2L' F2 D2 2L' D2 2R']] troca duas alas (as alas da direita das arestas de cima, atrás, e de baixo, atrás) e mais nada que se veja: os quatro centros da face de trás também giram meia volta entre si, o que não dá para notar quando os centros estão prontos.",
        ]},
        {"h2": "Estágio 3: paridade", "id": "estagio-3-paridade", "step": True, "blocks": [
            "<strong>Objetivo:</strong> conferir se o cubo reduzido é um 3×3 possível e, se não for, corrigir. No 4×4 as fatias internas giram duas alas ao mesmo tempo, e isso pode deixar uma situação que um 3×3 de verdade nunca tem. Você não enxerga isso antes de resolver; descobre pelos sintomas no próximo estágio.",
            ("ul", [
                "<strong>Uma ou três arestas amarelas em cima</strong> quando você chega à cruz amarela (passo 4 do método do 3×3): uma aresta virada. Faça [[Rw U2 2R' F2 Rw2 D2 2R' D2 Rw2 F2 2L U2 2R2 Rw']]. Ela move alas nas camadas de cima e de baixo, então a cruz branca se desfaz: depois da fórmula, recomece o método do 3×3 do passo 1.",
                "<strong>Exatamente dois cantos no lugar</strong> quando você posiciona os cantos amarelos (passo 6): duas arestas estão trocadas. Faça [[2R2 U2 2R2 Uw2 2R2 2U2]], que troca as arestas de cima na frente e de cima atrás e mais nada, e depois refaça os passos 5 e 6.",
            ]),
            "Depois da primeira fórmula o problema da troca também pode aparecer; por isso as duas conferências são independentes. Você pode encontrar uma, as duas ou nenhuma.",
        ]},
        {"h2": "Estágio 4: terminar como um 3×3", "id": "estagio-4-tres-por-tres", "step": True, "blocks": [
            "<strong>Objetivo:</strong> com centros e arestas prontos, o cubo é um 3×3 com peças grandes. Resolva-o com os sete passos do <a href=\"{solve3}\">guia do 3×3</a>, girando só as faces de fora. Os giros de fora fazem no cubo reduzido exatamente o que fazem num 3×3, então os centros e as arestas não se desfazem.",
            "Guarde os sintomas de paridade do estágio 3: uma aresta virada aparece na cruz amarela, e arestas trocadas aparecem na posição dos cantos.",
        ]},
        {"h2": "Dicas", "id": "dicas", "blocks": [
            ("ul", [
                "Tenha paciência: o 4×4 pede muito mais movimentos que o 3×3. Faça os centros e as arestas um de cada vez.",
                "Confira sempre os pares opostos (branco–amarelo, verde–azul, vermelho–laranja) antes de se comprometer com um esquema de cores dos centros.",
                "O app Kiube pode escanear o seu 4×4 e guiar você um movimento por vez, inclusive com as fórmulas acima.",
            ]),
        ]},
    ],
}

# ----------------------------------------------------------------------------------------- 5x5
GUIDES["solve5"] = {
    "slug": "resolver-cubo-magico-5x5",
    "title": "Como resolver o cubo mágico 5×5: método de redução",
    "desc": "Resolva o cubo mágico 5×5 por redução: junte os centros em volta dos fixos, emparelhe as arestas e termine como um 3×3. Sem paridade para corrigir.",
    "crumb": "Resolver o 5×5",
    "hub_title": "Como resolver o cubo mágico 5×5",
    "blurb": "A mesma ideia de redução do 4×4, com centros fixos e sem paridade.",
    "h1": "Como resolver o cubo mágico 5×5 por redução",
    "lead": [
        "O 5×5 se resolve do mesmo jeito que o 4×4: transforme-o num 3×3 juntando os centros e emparelhando as arestas e termine com o método do 3×3. Na verdade é um pouco mais fácil, porque o centro do meio de cada face nunca se move e o 5×5 não tem paridade para corrigir.",
        "Leia antes o <a href=\"{solve4}\">guia do 4×4</a>, se ainda não leu: as fórmulas são as mesmas.",
    ],
    "related": ["solve4", "solve3", "notation"],
    "sections": [
        {"h2": "O que o 5×5 tem de diferente", "id": "pecas", "blocks": [
            ("ul", [
                "<strong>8 cantos</strong>, como no 3×3.",
                "<strong>54 centros</strong>: nove por face, um bloco 3×3 de uma cor. A peça do meio de cada face nunca sai do lugar, igual ao 3×3: ela dá nome à face. As outras oito precisam ser juntadas em volta dela.",
                "<strong>36 peças de aresta</strong>, em trios. A do meio já se comporta como uma aresta de 3×3; as duas alas ao lado dela precisam ser emparelhadas com ela.",
            ]),
            "Como os centros do meio são fixos, as cores voltam a estar presas às faces, e você pode conferir os centros prontos com elas. Você vai encontrar duas notações que o 3×3 não usa: [[Rw]] (duas camadas), [[3Rw]] (três camadas) e [[2R]] (só a segunda camada), explicadas no <a href=\"{notation}\">guia de notação</a>.",
        ]},
        {"h2": "Estágio 1: os centros", "id": "estagio-1-centros", "step": True, "blocks": [
            "<strong>Objetivo:</strong> em cada face, juntar as oito peças de centro de fora com a cor da peça do meio.",
            "<strong>As fórmulas:</strong> os mesmos ciclos de três peças do 4×4 funcionam aqui, por exemplo [[2D' F' 2U2 F 2D F' 2U2 F]] e [[U 2F 2D 2F' U' 2F 2D' 2F']]. Mais duas usam a terceira camada e só existem no 5×5: [[U 2F 3U 2F' U' 2F 3U' 2F']] e [[U 3F 2U 3F' U' 3F 2U' 3F']]. Cada uma move três peças de centro num ciclo e nada mais.",
            "<strong>Como usar:</strong> ache uma peça numa face errada e uma face onde ela deveria estar. Se ela não está onde a fórmula a pega, gire uma face antes, faça a fórmula e desfaça o giro depois. A peça fixa do meio de cada face diz qual é a cor da face, então você nunca precisa adivinhar.",
        ]},
        {"h2": "Estágio 2: as arestas", "id": "estagio-2-arestas", "step": True, "blocks": [
            "<strong>Objetivo:</strong> emparelhar todas as arestas: as três peças de cada aresta, a do meio e as duas alas, precisam mostrar as mesmas duas cores. Os centros prontos não podem se desfazer.",
            "<strong>As fórmulas:</strong> [[U F 2U2 F' U' F 2U2 F']] e [[U F 2D F' U' F 2D' F']] trocam três alas num ciclo e deixam os centros, os cantos, as peças do meio das arestas e as outras alas onde estavam. Para alcançar uma ala de outra aresta, gire uma face antes, faça a fórmula e desfaça o giro: [[R]], a fórmula, [[R']].",
            "A peça do meio de cada aresta serve de guia: as duas alas precisam mostrar as mesmas cores dela, do mesmo jeito.",
        ]},
        {"h2": "Estágio 3: sem paridade", "id": "estagio-3-sem-paridade", "step": True, "blocks": [
            "Não existe paridade no 5×5. Com os centros e as arestas prontos, o cubo é sempre um 3×3 possível, porque a peça do meio de cada aresta e os centros fixos decidem qual ala é qual. Você pode ir direto ao último estágio.",
        ]},
        {"h2": "Estágio 4: terminar como um 3×3", "id": "estagio-4-tres-por-tres", "step": True, "blocks": [
            "<strong>Objetivo:</strong> resolver o cubo reduzido com os sete passos do <a href=\"{solve3}\">guia do 3×3</a>, girando só as faces de fora. Os centros e as arestas ficam como estão, porque as faces de fora não os desfazem.",
            "Tudo o que você aprendeu no 3×3 vale: [[F R U R' U' F']] continua fazendo a cruz amarela, e [[R U R' U R U2 R']] continua girando os cantos de cima.",
        ]},
        {"h2": "Dicas", "id": "dicas", "blocks": [
            ("ul", [
                "Espere uma resolução longa. Faça uma pausa entre os estágios; nada do que você terminou se desfaz enquanto você descansa.",
                "Segure o cubo sempre do mesmo jeito em cada fórmula: os giros de preparação antes dela supõem a mesma pegada.",
                "O app Kiube pode escanear o seu 5×5 e guiar você um movimento por vez.",
            ]),
        ]},
    ],
}
