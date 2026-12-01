#!/usr/bin/env python3
"""Generates the Kiube site (EN at the root, PT-BR under /pt/) from one set of texts.

Run from anywhere:  python3 tools/build.py
"""
import json
from urllib.parse import quote
import pathlib
import datetime

import guides  # tools/guides.py: how-to guides (texts in guides_en.py, guides_pt.py, guides_es.py)

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://kiube.werker.com.br"
LASTMOD = datetime.date.today().isoformat()
UPDATED = {"en": "December 1, 2026", "pt": "1 de dezembro de 2026", "es": "1 de diciembre de 2026"}
LANGS = ("en", "pt", "es")
HL = {"en": "en", "pt": "pt-BR", "es": "es"}
SHORT = {"en": "EN", "pt": "PT", "es": "ES"}
NAMES = {"en": "English", "pt": "Português", "es": "Español"}


def gctx():
    """What guides.py needs from this module (it never imports build.py)."""
    return {"BASE": BASE, "T": T, "LANGS": LANGS, "HL": HL, "SHORT": SHORT, "NAMES": NAMES}


def lpath(lang):
    """Folder prefix of a language: English at the root."""
    return "" if lang == "en" else lang + "/"

STAGES = ["stage_1_white_cross", "stage_2_white_corners", "stage_3_middle_layer", "stage_4_yellow_cross",
          "stage_5_yellow_edges", "stage_6_corners_position", "stage_7_corners_orient"]
BADGES = ["stage_white_cross", "stage_white_corners", "stage_middle_layer", "stage_yellow_cross",
          "stage_yellow_edges", "stage_corners_pos", "stage_corners_ori", "all_stages", "streak_3_days",
          "first_challenge", "challenge_easy", "challenge_medium", "challenge_hard", "fundamentals"]

T = {
 "en": {
  "html_lang": "en", "name": "Kiube",
  "title": "Kiube – Learn to solve puzzle cubes, step by step",
  "desc": "Kiube teaches you to solve five puzzles — the 3×3, 2×2, pyramid, 4×4 and 5×5 — with clear step-by-step methods: a flat view, animated 3D moves, a camera scan of your own puzzle, badges and records. Portuguese, English and Spanish. Private, no account.",
  "og": "Learn to solve the cube, one move at a time.",
  "nav_features": "Features", "nav_method": "The method", "nav_privacy": "Privacy", "nav_get": "Get the app",
  "home": "Home", "about": "About", "privacy": "Privacy", "contact": "Contact", "other_lang": "Português",
  "other_lang_short": "PT",
  "kicker": "Step by step · no account",
  "h1": "Learn the cube. <em>One move</em> at a time.",
  "sub": "Kiube teaches five puzzles: the classic 3×3, the 2×2, the pyramid, the 4×4 and the 5×5. Follow the flat view, watch each move turn in 3D, and earn badges as it clicks.",
  "cta_soon": "Coming soon to the App Store", "cta_read": "Read the privacy policy",
  "f_eyebrow": "Features", "f_h2": "Clear, calm, at your pace.",
  "f_lead": "Kiube shows what each step builds, how the moves turn, and keeps the pressure off.",
  "features": [
    ("🧩", "Five puzzles", "The 3×3, the 2×2, the pyramid, the 4×4 and the 5×5, each with its own method and lessons."),
    ("🪜", "Step by step", "The 3×3 takes seven steps, from the white cross to the last yellow corners; the other puzzles have their own short paths."),
    ("📷", "Scan your own puzzle", "Photograph your puzzle and Kiube guides you move by move, with your own colors shown in 3D."),
    ("🎞️", "Flat view + 3D moves", "See the state on a flat face and watch every move animate on a 3D puzzle."),
    ("🎓", "Fundamentals for each puzzle", "Learn the pieces, the faces and how to read moves, written for the puzzle you hold: no centers on the 2×2, tips on the pyramid, layers on the 4×4 and 5×5."),
    ("🦉", "Prof. Kuboruja", "A mentor owl that grows and gets new accessories as you solve each kind of puzzle."),
    ("🏅", "Badges, records and cards", "Earn medals, track your records and level, and share a picture card only when you choose to."),
    ("🌐", "English, Portuguese and Spanish", "The whole app and every lesson in all three languages."),
    ("🔒", "Private by default", "No account, and your progress stays on your device. Free with small, non-personalized ads, never in the lessons or the camera."),
  ],
  "m_eyebrow": "The method", "m_h2": "Seven steps to solved.",
  "m_lead": "The 3×3 method: layer by layer, so beginners can follow it without memorising everything at once.",
  "stages": ["White cross", "White corners", "Middle layer", "Yellow cross", "Yellow edges", "Position the corners", "Orient the corners"],
  "stage_word": "Step",
  "n_eyebrow": "Learn the language of moves", "n_h2": "Moves you can read.",
  "n_lead": "Every move is a turn of one face. Kiube teaches them with animations before you use them, so a sequence like this stops looking like code:",
  "n_moves": ["R", "U", "R'", "U'"], "n_caption": "Right, Up, Right back, Up back: one of the first sequences you will learn.",
  "b_eyebrow": "Keep going", "b_h2": "Badges worth collecting.",
  "b_lead": "One for each stage, plus streaks, challenges, the fundamentals and a first solve of every puzzle.",
  "p_eyebrow": "Privacy", "p_h2": "We collect none of your information.",
  "p_lead": "The developer of Kiube does not collect your data: no account, no sign-up, no data server of ours. Your progress stays on your device. The only data that leaves it is what Google AdMob needs to show ads.",
  "p_cards": [("No account", "Nothing to create, nothing to sign in to."), ("Everything on your device", "Progress, badges and times never leave it."),
              ("Non-personalized ads", "Kiube does not track you across other apps and sites."), ("You are in control", "Uninstall the app and everything is gone.")],
  "p_note": "Kiube is free and shows ads (Google AdMob): a small banner on browsing screens, never in the lessons, the step-by-step guide or the camera, plus an optional video you choose to watch. Ads are not personalized, and in Europe and the UK a consent form is shown. A paid way to remove ads may come later. The camera is used only when you scan your cube; photos are read on your device and not kept.",
  "g_eyebrow": "Get Kiube", "g_h2": "In testing on TestFlight.",
  "g_lead": "iPhone and iPad. Available in English, Portuguese and Spanish.",
  "g_small": "Kiube keeps your data on your device.",
  "r_eyebrow": "On the roadmap", "r_h2": "What comes next.",
  "r_lead": "Planned, not promised: an Android version and a paid way to remove ads.",
  "about_title": "About Kiube – Learn to solve puzzle cubes", "about_desc": "About Kiube, an app that teaches the 3×3, 2×2, pyramid, 4×4 and 5×5 puzzles step by step, and the developer behind it.",
  "about_h1": "About Kiube",
  "about_p": [
    "Kiube is an app that teaches you to solve puzzle cubes, step by step: the classic 3×3, the 2×2, the pyramid, the 4×4 and the 5×5. It started from a simple frustration: most tutorials show a long list of moves without explaining what each step is trying to build.",
    "The 3×3 lessons use a clear method in seven steps. Each one shows a flat view of the cube for the state you want, and a 3D cube that animates every move. The other puzzles have their own paths, and every puzzle starts with a short Fundamentals chapter on its pieces, its faces and how to read moves. You can also scan your own puzzle with the camera and be guided move by move.",
    "Along the way you earn badges, records and a level, meet Prof. Kuboruja, the owl who evolves as you solve more puzzles, and can take surprise timed challenges, from easy to hard.",
    "Kiube runs on your device. Your progress stays with you.",
  ],
  "about_dev_h": "The developer", "about_dev_p": "Kiube is an independent app made by Gilberto Amaral.",
  "about_contact_h": "Contact", "about_more_h": "More",
  "priv_title": "Kiube – Privacy Policy", "priv_h1": "Kiube – Privacy Policy",
  "priv_meta": "Last updated: {d} · Developer: Gilberto Amaral · Draft, pending legal review",
  "promise_h": "The developer does not collect any information about you.",
  "promise_p": "No account and no data server of ours. Your progress stays on your device; only Google AdMob handles the data needed to show ads.",
  "priv": [
    ("In short", "Kiube keeps your progress on your device. There is no account, and the developer does not receive your data."),
    ("What the app stores", "Your progress in the lessons (stages completed, badges and the dates you earned them, best challenge times, days in a row, your records, medals and level), your answer to “is your cube solved or scrambled”, your language and display choices, and the cube you are solving: the colors of its stickers (54 on a 3×3, more or fewer on the other puzzles) and the page of the step-by-step guide where you stopped, so you can continue later. When you finish the guide or scan a new cube, the saved cube is replaced or removed. All of it is stored only on your device."),
    ("No account, no data collection", "Kiube has no sign-up and no server that receives your information. We cannot see your progress, and we do not sell your data. The only exception is the advertising described below."),
    ("Camera", "Kiube uses the camera only when you choose Scan my cube. The photos of the faces of your puzzle are read on your device to identify the sticker colors and work out which step of the method you are at. They are not sent anywhere and are not kept: the temporary file is deleted right after it is read. If a photo does not work, you can also enter a face by hand; only the resulting colors are used. If you do not allow the camera, the rest of the app works normally. You can change this permission at any time in the device Settings."),
    ("Sharing", "Kiube can create a picture card of a medal, a record or your level. Nothing is shared unless you tap Share: the card is made on your device and handed to the iOS share sheet, and you choose where it goes. The card has no name, no account and no link, and the temporary file is deleted right after. Kiube itself never sends it anywhere."),
    ("Advertising and tracking", "Kiube is free and shows ads through Google AdMob: a small banner on browsing screens (Home, Learn, Records, Medals) and an optional rewarded video that you choose to watch. Ads are never shown in the lessons, the step-by-step guide or the camera. Kiube asks for non-personalized ads only and does not ask permission to track you across other companies' apps and websites. To show ads, Google's advertising SDK may collect data such as device identifiers, approximate location derived from the IP address, ad interactions (taps and video views) and diagnostics (crash and performance data), under Google's own policy (policies.google.com/technologies/ads). In the European Economic Area and the United Kingdom, Kiube shows Google's consent form and you can change your choice later in the settings. The developer does not receive these data and cannot identify you. A paid way to remove ads may come later; this policy will be updated before that."),
    ("Children", "Kiube is not directed to children under 13."),
    ("Your rights", "Because the data stays on your device, you control it: uninstall the app and everything is removed."),
    ("Changes", "If this policy changes, the date above is updated."),
    ("Contact", "Questions: contato@amaral.pro"),
  ],
 },
 "pt": {
  "html_lang": "pt-BR", "name": "Kiube",
  "title": "Kiube – Aprenda a resolver cubos mágicos, passo a passo",
  "desc": "O Kiube ensina a resolver cinco cubos — o 3×3, o 2×2, a pirâmide, o 4×4 e o 5×5 — com métodos claros passo a passo: vista plana, movimentos animados em 3D, escaneamento do seu cubo pela câmera, medalhas e recordes. Em português, inglês e espanhol. Privado, sem conta.",
  "og": "Aprenda a resolver o cubo mágico, um movimento por vez.",
  "nav_features": "Recursos", "nav_method": "O método", "nav_privacy": "Privacidade", "nav_get": "Baixar o app",
  "home": "Início", "about": "Sobre", "privacy": "Privacidade", "contact": "Contato", "other_lang": "English",
  "other_lang_short": "EN",
  "kicker": "Passo a passo · sem conta",
  "h1": "Aprenda o cubo. <em>Um movimento</em> por vez.",
  "sub": "O Kiube ensina cinco cubos: o clássico 3×3, o 2×2, a pirâmide, o 4×4 e o 5×5. Siga a vista plana, veja cada movimento girar em 3D e ganhe medalhas conforme for pegando o jeito.",
  "cta_soon": "Em breve na App Store", "cta_read": "Ler a política de privacidade",
  "f_eyebrow": "Recursos", "f_h2": "Claro, calmo, no seu ritmo.",
  "f_lead": "O Kiube mostra o que cada etapa constrói, como os movimentos giram e tira a pressão de cima de você.",
  "features": [
    ("🧩", "Cinco cubos", "O 3×3, o 2×2, a pirâmide, o 4×4 e o 5×5, cada um com seu método e suas lições."),
    ("🪜", "Passo a passo", "O 3×3 tem sete etapas, da cruz branca aos últimos cantos amarelos; os outros cubos têm caminhos curtos próprios."),
    ("📷", "Escaneie o seu cubo", "Fotografe o seu cubo e o Kiube guia você movimento a movimento, com as suas cores em 3D."),
    ("🎞️", "Vista plana + movimentos em 3D", "Veja o estado numa face plana e assista a cada movimento animado num cubo 3D."),
    ("🎓", "Fundamentos de cada cubo", "Conheça as peças, as faces e como ler os movimentos, escritos para o cubo que você tem na mão: sem centros no 2×2, pontas na pirâmide, camadas no 4×4 e no 5×5."),
    ("🦉", "Prof. Kuboruja", "Uma coruja mentora que cresce e ganha acessórios conforme você resolve cada tipo de cubo."),
    ("🏅", "Medalhas, recordes e cartões", "Ganhe medalhas, acompanhe seus recordes e seu nível e compartilhe um cartão em imagem só quando você quiser."),
    ("🌐", "Português, inglês e espanhol", "O app inteiro e todas as lições nos três idiomas."),
    ("🔒", "Privado por padrão", "Sem conta, e seu progresso fica no seu aparelho. Grátis, com anúncios pequenos e não personalizados, nunca nas lições nem na câmera."),
  ],
  "m_eyebrow": "O método", "m_h2": "Sete etapas até montar.",
  "m_lead": "O método do 3×3: por camadas, para o iniciante seguir sem decorar tudo de uma vez.",
  "stages": ["Cruz branca", "Cantos brancos", "Camada do meio", "Cruz amarela", "Arestas amarelas", "Posicionar os cantos", "Orientar os cantos"],
  "stage_word": "Etapa",
  "n_eyebrow": "Aprenda a linguagem dos movimentos", "n_h2": "Movimentos que você sabe ler.",
  "n_lead": "Cada movimento é o giro de uma face. O Kiube ensina com animações antes de você usá-los, e uma sequência como esta deixa de parecer código:",
  "n_moves": ["R", "U", "R'", "U'"], "n_caption": "Direita, Cima, Direita de volta, Cima de volta: uma das primeiras sequências que você vai aprender.",
  "b_eyebrow": "Continue", "b_h2": "Medalhas que valem a coleção.",
  "b_lead": "Uma para cada etapa, mais sequência de dias, desafios, os fundamentos e a primeira resolução de cada cubo.",
  "p_eyebrow": "Privacidade", "p_h2": "Não coletamos nenhuma informação sua.",
  "p_lead": "O desenvolvedor do Kiube não coleta seus dados: sem conta, sem cadastro, sem servidor de dados nosso. Seu progresso fica no seu aparelho. Os únicos dados que saem dele são os que o Google AdMob precisa para mostrar anúncios.",
  "p_cards": [("Sem conta", "Nada para criar, nada para entrar."), ("Tudo no seu aparelho", "Progresso, medalhas e tempos nunca saem dele."),
              ("Anúncios não personalizados", "O Kiube não rastreia você em outros apps e sites."), ("Você no controle", "Desinstale o app e tudo desaparece.")],
  "p_note": "O Kiube é gratuito e mostra anúncios (Google AdMob): um banner pequeno em telas de navegação, nunca nas lições, no guia passo a passo nem na câmera, e um vídeo opcional que você escolhe assistir. Os anúncios não são personalizados e, na Europa e no Reino Unido, aparece um formulário de consentimento. Uma forma paga de remover os anúncios pode vir depois. A câmera só é usada quando você escaneia o seu cubo; as fotos são lidas no seu aparelho e não são guardadas.",
  "g_eyebrow": "Baixe o Kiube", "g_h2": "Em teste no TestFlight.",
  "g_lead": "iPhone e iPad. Disponível em português, inglês e espanhol.",
  "g_small": "O Kiube mantém seus dados no seu aparelho.",
  "r_eyebrow": "No roteiro", "r_h2": "O que vem depois.",
  "r_lead": "Planejado, não prometido: uma versão para Android e uma forma paga de remover os anúncios.",
  "about_title": "Sobre o Kiube – Aprenda a resolver cubos mágicos", "about_desc": "Sobre o Kiube, um app que ensina o 3×3, o 2×2, a pirâmide, o 4×4 e o 5×5 passo a passo, e o desenvolvedor por trás dele.",
  "about_h1": "Sobre o Kiube",
  "about_p": [
    "O Kiube é um app que ensina a resolver cubos mágicos, passo a passo: o clássico 3×3, o 2×2, a pirâmide, o 4×4 e o 5×5. Ele nasceu de uma frustração simples: a maioria dos tutoriais mostra uma lista longa de movimentos sem explicar o que cada etapa está tentando construir.",
    "As lições do 3×3 usam um método claro em sete etapas. Cada uma mostra uma vista plana do cubo com o estado que você quer alcançar, e um cubo 3D que anima cada movimento. Os outros cubos têm caminhos próprios, e todos começam com um capítulo curto de Fundamentos sobre as peças, as faces e como ler os movimentos. Você também pode escanear o seu cubo com a câmera e ser guiado movimento a movimento.",
    "No caminho você ganha medalhas, recordes e nível, conhece o Prof. Kuboruja, a coruja que evolui conforme você resolve mais cubos, e pode encarar desafios surpresa com tempo, do fácil ao difícil.",
    "O Kiube roda no seu aparelho. Seu progresso fica com você.",
  ],
  "about_dev_h": "O desenvolvedor", "about_dev_p": "O Kiube é um app independente feito por Gilberto Amaral.",
  "about_contact_h": "Contato", "about_more_h": "Mais",
  "priv_title": "Kiube – Política de Privacidade", "priv_h1": "Kiube – Política de Privacidade",
  "priv_meta": "Última atualização: {d} · Desenvolvedor: Gilberto Amaral · Rascunho, pendente de revisão jurídica",
  "promise_h": "O desenvolvedor não coleta nenhuma informação sobre você.",
  "promise_p": "Sem conta e sem servidor de dados nosso. Seu progresso fica no seu aparelho; só o Google AdMob trata os dados necessários para mostrar anúncios.",
  "priv": [
    ("Em resumo", "O Kiube guarda seu progresso no seu aparelho. Não existe conta, e o desenvolvedor não recebe seus dados."),
    ("O que o app guarda", "Seu progresso nas lições (etapas concluídas, medalhas e as datas em que foram conquistadas, melhores tempos dos desafios, dias seguidos, seus recordes, medalhas e nível), sua resposta a “seu cubo está montado ou embaralhado”, suas escolhas de idioma e de exibição e o cubo que você está resolvendo: as cores dos adesivos do seu cubo (54 no 3×3, mais ou menos nos outros) e a página do guia passo a passo em que você parou, para continuar depois. Ao terminar o guia ou escanear um novo cubo, o cubo salvo é substituído ou removido. Tudo é guardado apenas no seu aparelho."),
    ("Sem conta, sem coleta de dados", "O Kiube não tem cadastro nem servidor que receba suas informações. Não conseguimos ver seu progresso, e não vendemos seus dados. A única exceção é a publicidade descrita abaixo."),
    ("Câmera", "O Kiube usa a câmera apenas quando você escolhe Escanear meu cubo. As fotos das faces do seu cubo são lidas no seu aparelho para identificar as cores dos adesivos e descobrir em que etapa do método você está. Elas não são enviadas a lugar nenhum nem guardadas: o arquivo temporário é apagado logo depois da leitura. Se uma foto não funcionar, você também pode montar uma face à mão; só as cores resultantes são usadas. Se você não permitir a câmera, o restante do app funciona normalmente. Você pode mudar essa permissão a qualquer momento nos Ajustes do aparelho."),
    ("Compartilhamento", "O Kiube pode criar um cartão em imagem de uma medalha, de um recorde ou do seu nível. Nada é compartilhado se você não tocar em Compartilhar: o cartão é feito no seu aparelho e entregue à tela de compartilhamento do iOS, e é você quem escolhe para onde vai. O cartão não tem nome, conta nem link, e o arquivo temporário é apagado logo depois. O próprio Kiube nunca o envia a lugar nenhum."),
    ("Publicidade e rastreamento", "O Kiube é gratuito e mostra anúncios pelo Google AdMob: um banner pequeno em telas de navegação (Início, Aprender, Recordes, Conquistas) e um vídeo premiado opcional que você escolhe assistir. Anúncios nunca aparecem nas lições, no guia passo a passo nem na câmera. O Kiube pede somente anúncios não personalizados e não pede permissão para rastrear você em apps e sites de outras empresas. Para mostrar anúncios, o SDK de publicidade do Google pode coletar dados como identificadores do aparelho, localização aproximada derivada do endereço IP, interações com anúncios (toques e visualizações de vídeo) e diagnósticos (falhas e desempenho), conforme a política do próprio Google (policies.google.com/technologies/ads). No Espaço Econômico Europeu e no Reino Unido, o Kiube mostra o formulário de consentimento do Google e você pode mudar sua escolha depois, nos ajustes. O desenvolvedor não recebe esses dados e não consegue identificar você. Uma forma paga de remover os anúncios pode vir depois; esta política será atualizada antes disso."),
    ("Crianças", "O Kiube não é direcionado a crianças menores de 13 anos."),
    ("Seus direitos", "Como os dados ficam no seu aparelho, você os controla: desinstale o app e tudo é removido."),
    ("Alterações", "Se esta política mudar, a data acima será atualizada."),
    ("Contato", "Dúvidas: contato@amaral.pro"),
  ],
 },
}

EXTRA = {
 "en": {
  "nav_faq": "FAQ",
  "skip": "Skip to content",
  "cta_notify": "Notify me at launch",
  "notify_subject": "Notify me when Kiube launches",
  "pause": "Pause animation", "resume": "Resume animation",
  "share_alt": "Kiube: a colourful 3×3 puzzle cube and the text Learn the cube. One move at a time.",
  "faq_eyebrow": "FAQ", "faq_h2": "Quick answers.",
  "faq_lead": "The questions people ask most before trying Kiube.",
  "faq": [
    ("Which puzzles does Kiube teach?",
     "Five: the classic 3×3, the 2×2, the pyramid (Pyraminx), the 4×4 and the 5×5. Each has its own Fundamentals chapter, lessons and guide. The 4×4 and 5×5 are solved by reducing them to a 3×3: centers, then edge pairs, then the 3×3 method."),
    ("How does Kiube teach you to solve the 3×3 puzzle cube?",
     "Kiube uses a layer-by-layer beginner method in 7 steps: the white cross, the white corners, the middle layer, the yellow cross, the yellow edges, positioning the corners and orienting the corners. Each step shows a flat view of the state you want and a 3D cube that animates every move."),
    ("Do I need a physical puzzle?",
     "To practice, yes: a standard puzzle of the kind you want to learn. Kiube shows what each step builds and how every move turns, but the moves are learned in your hands."),
    ("What age is Kiube for?",
     "Kiube is made for teenagers and adults. It is not directed to children under 13."),
    ("How long does it take to learn?",
     "It depends on the person. Kiube splits the method into 7 small steps with no deadline, so you can stop and come back to the step where you were."),
    ("Is Kiube free?",
     "Kiube is free and shows small, non-personalized ads on browsing screens (never in the lessons, the guide or the camera). A paid way to remove them may come later; no price is set yet."),
    ("When does Kiube launch?",
     "There is no date yet. Kiube is in testing on TestFlight. Send an e-mail from the button on this page to be notified at launch."),
    ("Do I need an account?",
     "No. There is no sign-up, and your progress stays on your device."),
    ("Which languages and devices does it support?",
     "English, Portuguese and Spanish, on iPhone and iPad (iOS 16 or later). Android is planned for a later stage, without a date."),
    ("Can the camera tell me which step I am at?",
     "Yes, in the TestFlight version. Scan my cube asks you to photograph the faces (six on a cube, four on the pyramid), reads the colors on your device, tells you which step of the method your puzzle is at and opens that lesson, or guides you move by move with your own puzzle in 3D. Photos are not sent or kept."),
    ("Can Kiube solve my scrambled cube for me?",
     "In the TestFlight version it can guide you: scan your cube, then follow one move at a time through the steps of the method for that puzzle (7 for the 3×3), with your own puzzle shown in 3D. You do the moves on your real cube. If you lose track, scan again. The plans are long, especially on the 4×4 and 5×5, because the method solves one step at a time."),
  ],
 },
 "pt": {
  "nav_faq": "Perguntas",
  "skip": "Ir para o conteúdo",
  "cta_notify": "Avise-me no lançamento",
  "notify_subject": "Avise-me do lançamento do Kiube",
  "pause": "Pausar animação", "resume": "Retomar animação",
  "share_alt": "Kiube: um cubo mágico 3×3 colorido e o texto Aprenda o cubo. Um movimento por vez.",
  "faq_eyebrow": "Perguntas frequentes", "faq_h2": "Respostas rápidas.",
  "faq_lead": "As dúvidas mais comuns antes de experimentar o Kiube.",
  "faq": [
    ("Quais cubos o Kiube ensina?",
     "Cinco: o clássico 3×3, o 2×2, a pirâmide (Pyraminx), o 4×4 e o 5×5. Cada um tem seu capítulo de Fundamentos, suas lições e seu guia. O 4×4 e o 5×5 são resolvidos reduzindo-os a um 3×3: centros, depois pares de arestas, depois o método do 3×3."),
    ("Como o Kiube ensina a resolver o cubo mágico 3×3?",
     "O Kiube usa um método para iniciantes, por camadas, em 7 etapas: a cruz branca, os cantos brancos, a camada do meio, a cruz amarela, as arestas amarelas, posicionar os cantos e orientar os cantos. Cada etapa mostra uma vista plana do estado que você quer alcançar e um cubo 3D que anima cada movimento."),
    ("Preciso ter um cubo de verdade?",
     "Para praticar, sim: um cubo comum do tipo que você quer aprender. O Kiube mostra o que cada etapa constrói e como cada movimento gira, mas os movimentos se aprendem com o cubo nas mãos."),
    ("Para que idade é o Kiube?",
     "O Kiube é feito para adolescentes e adultos. Não é direcionado a crianças menores de 13 anos."),
    ("Quanto tempo leva para aprender?",
     "Depende de cada pessoa. O Kiube divide o método em 7 etapas pequenas, sem prazo, para você parar e voltar de onde estava."),
    ("O Kiube é grátis?",
     "O Kiube é gratuito e mostra anúncios pequenos e não personalizados em telas de navegação (nunca nas lições, no guia nem na câmera). Uma forma paga de removê-los pode vir depois; ainda não há preço definido."),
    ("Quando o Kiube será lançado?",
     "Ainda não há data. O Kiube está em teste no TestFlight. Envie um e-mail pelo botão desta página para ser avisado no lançamento."),
    ("Preciso criar uma conta?",
     "Não. Não há cadastro, e o seu progresso fica no seu aparelho."),
    ("Quais idiomas e aparelhos o Kiube suporta?",
     "Português, inglês e espanhol, no iPhone e no iPad (iOS 16 ou mais recente). O Android está previsto para uma etapa posterior, sem data."),
    ("A câmera descobre em que etapa estou?",
     "Sim, na versão do TestFlight. Em Escanear meu cubo você fotografa as faces (seis no cubo, quatro na pirâmide), o app lê as cores no seu aparelho, diz em que etapa do método o seu cubo está e abre a lição, ou guia você movimento a movimento com o seu próprio cubo em 3D. As fotos não são enviadas nem guardadas."),
    ("O Kiube resolve o meu cubo embaralhado?",
     "Na versão do TestFlight ele guia você: escaneie o cubo e siga um movimento por vez pelas etapas do método de cada cubo (7 no 3×3), com o seu próprio cubo em 3D. Os movimentos você faz no cubo de verdade. Se se perder, escaneie de novo. Os planos são longos, principalmente no 4×4 e no 5×5, porque o método resolve uma etapa de cada vez."),
  ],
 },
}
T["es"] = {
  "html_lang": "es", "name": "Kiube",
  "title": "Kiube – Aprende a resolver cubos mágicos, paso a paso",
  "desc": "Kiube te enseña a resolver cinco cubos — el 3×3, el 2×2, la pirámide, el 4×4 y el 5×5 — con métodos claros paso a paso: vista plana, movimientos animados en 3D, escaneo de tu cubo con la cámara, medallas y récords. En español, portugués e inglés. Privado, sin cuenta.",
  "og": "Aprende a resolver el cubo mágico, un movimiento a la vez.",
  "nav_features": "Funciones", "nav_method": "El método", "nav_privacy": "Privacidad", "nav_get": "Descargar la app",
  "home": "Inicio", "about": "Acerca de", "privacy": "Privacidad", "contact": "Contacto", "other_lang": "Español",
  "other_lang_short": "ES",
  "kicker": "Paso a paso · sin cuenta",
  "h1": "Aprende el cubo. <em>Un movimiento</em> a la vez.",
  "sub": "Kiube enseña cinco cubos: el clásico 3×3, el 2×2, la pirámide, el 4×4 y el 5×5. Sigue la vista plana, mira cada movimiento girar en 3D y gana medallas a medida que le agarres el truco.",
  "cta_soon": "Próximamente en la App Store", "cta_read": "Leer la política de privacidad",
  "f_eyebrow": "Funciones", "f_h2": "Claro, tranquilo, a tu ritmo.",
  "f_lead": "Kiube muestra lo que construye cada paso, cómo giran los movimientos y te quita la presión de encima.",
  "features": [
    ("🧩", "Cinco cubos", "El 3×3, el 2×2, la pirámide, el 4×4 y el 5×5, cada uno con su método y sus lecciones."),
    ("🪜", "Paso a paso", "El 3×3 tiene siete pasos, de la cruz blanca a las últimas esquinas amarillas; los otros cubos tienen sus propios caminos cortos."),
    ("📷", "Escanea tu propio cubo", "Fotografía tu cubo y Kiube te guía movimiento a movimiento, con tus colores en 3D."),
    ("🎞️", "Vista plana + movimientos en 3D", "Mira el estado en una cara plana y observa cada movimiento animado en un cubo 3D."),
    ("🎓", "Fundamentos de cada cubo", "Conoce las piezas, las caras y cómo leer los movimientos, escritos para el cubo que tienes en la mano: sin centros en el 2×2, puntas en la pirámide, capas en el 4×4 y el 5×5."),
    ("🦉", "Prof. Kuboruja", "Un búho mentor que crece y gana accesorios a medida que resuelves cada tipo de cubo."),
    ("🏅", "Medallas, récords y tarjetas", "Gana medallas, sigue tus récords y tu nivel, y comparte una tarjeta en imagen solo cuando tú quieras."),
    ("🌐", "Español, portugués e inglés", "Toda la app y todas las lecciones en los tres idiomas."),
    ("🔒", "Privado por defecto", "Sin cuenta, y tu progreso se queda en tu dispositivo. Gratis, con anuncios pequeños y no personalizados, nunca en las lecciones ni en la cámara."),
  ],
  "m_eyebrow": "El método", "m_h2": "Siete pasos hasta armarlo.",
  "m_lead": "El método del 3×3: por capas, para que quien empieza lo siga sin memorizar todo de una vez.",
  "stages": ["Cruz blanca", "Esquinas blancas", "Capa del medio", "Cruz amarilla", "Aristas amarillas", "Colocar las esquinas", "Orientar las esquinas"],
  "stage_word": "Paso",
  "n_eyebrow": "Aprende el lenguaje de los movimientos", "n_h2": "Movimientos que sabes leer.",
  "n_lead": "Cada movimiento es el giro de una cara. Kiube te los enseña con animaciones antes de usarlos, y una secuencia como esta deja de parecer código:",
  "n_moves": ["R", "U", "R'", "U'"], "n_caption": "Derecha, Arriba, Derecha de vuelta, Arriba de vuelta: una de las primeras secuencias que aprenderás.",
  "b_eyebrow": "Sigue adelante", "b_h2": "Medallas que vale la pena coleccionar.",
  "b_lead": "Una por cada paso, más racha de días, desafíos, los fundamentos y la primera resolución de cada cubo.",
  "p_eyebrow": "Privacidad", "p_h2": "No recopilamos ninguna información tuya.",
  "p_lead": "El desarrollador de Kiube no recopila tus datos: sin cuenta, sin registro, sin servidor de datos propio. Tu progreso se queda en tu dispositivo. Los únicos datos que salen de él son los que Google AdMob necesita para mostrar anuncios.",
  "p_cards": [("Sin cuenta", "Nada que crear, nada para iniciar sesión."), ("Todo en tu dispositivo", "El progreso, las medallas y los tiempos nunca salen de él."),
              ("Anuncios no personalizados", "Kiube no te rastrea en otras apps y sitios."), ("Tú tienes el control", "Desinstala la app y todo desaparece.")],
  "p_note": "Kiube es gratis y muestra anuncios (Google AdMob): un banner pequeño en pantallas de navegación, nunca en las lecciones, en la guía paso a paso ni en la cámara, y un video opcional que tú eliges ver. Los anuncios no son personalizados y, en Europa y el Reino Unido, aparece un formulario de consentimiento. Una forma de pago para quitar los anuncios podría llegar después. La cámara solo se usa cuando escaneas tu cubo; las fotos se leen en tu dispositivo y no se guardan.",
  "g_eyebrow": "Descarga Kiube", "g_h2": "En pruebas en TestFlight.",
  "g_lead": "iPhone y iPad. Disponible en español, portugués e inglés.",
  "g_small": "Kiube guarda tus datos en tu dispositivo.",
  "r_eyebrow": "En la hoja de ruta", "r_h2": "Lo que viene después.",
  "r_lead": "Planeado, no prometido: una versión para Android y una forma de pago para quitar los anuncios.",
  "about_title": "Acerca de Kiube – Aprende a resolver cubos mágicos", "about_desc": "Acerca de Kiube, una app que enseña el 3×3, el 2×2, la pirámide, el 4×4 y el 5×5 paso a paso, y del desarrollador detrás de ella.",
  "about_h1": "Acerca de Kiube",
  "about_p": [
    "Kiube es una app que te enseña a resolver cubos mágicos, paso a paso: el clásico 3×3, el 2×2, la pirámide, el 4×4 y el 5×5. Nació de una frustración simple: la mayoría de los tutoriales muestran una lista larga de movimientos sin explicar qué intenta construir cada paso.",
    "Las lecciones del 3×3 usan un método claro en siete pasos. Cada uno muestra una vista plana del cubo con el estado que quieres lograr, y un cubo 3D que anima cada movimiento. Los otros cubos tienen sus propios caminos, y todos empiezan con un capítulo corto de Fundamentos sobre sus piezas, sus caras y cómo leer los movimientos. También puedes escanear tu propio cubo con la cámara y ser guiado movimiento a movimiento.",
    "En el camino ganas medallas, récords y nivel, conoces al Prof. Kuboruja, el búho que evoluciona a medida que resuelves más cubos, y puedes aceptar desafíos sorpresa con tiempo, de fácil a difícil.",
    "Kiube funciona en tu dispositivo. Tu progreso se queda contigo.",
  ],
  "about_dev_h": "El desarrollador", "about_dev_p": "Kiube es una app independiente hecha por Gilberto Amaral.",
  "about_contact_h": "Contacto", "about_more_h": "Más",
  "priv_title": "Kiube – Política de Privacidad", "priv_h1": "Kiube – Política de Privacidad",
  "priv_meta": "Última actualización: {d} · Desarrollador: Gilberto Amaral · Borrador, pendiente de revisión jurídica",
  "promise_h": "El desarrollador no recopila ninguna información sobre ti.",
  "promise_p": "Sin cuenta y sin servidor de datos propio. Tu progreso se queda en tu dispositivo; solo Google AdMob trata los datos necesarios para mostrar anuncios.",
  "priv": [
    ("En resumen", "Kiube guarda tu progreso en tu dispositivo. No existe cuenta, y el desarrollador no recibe tus datos."),
    ("Qué guarda la app", "Tu progreso en las lecciones (pasos completados, medallas y las fechas en que las lograste, mejores tiempos de los desafíos, días seguidos, tus récords, medallas y nivel), tu respuesta a “tu cubo está armado o desordenado”, tus elecciones de idioma y de visualización y el cubo que estás resolviendo: los colores de los stickers de tu cubo (54 en el 3×3, más o menos en los otros) y la página de la guía paso a paso en la que te quedaste, para continuar después. Al terminar la guía o escanear un cubo nuevo, el cubo guardado se reemplaza o se elimina. Todo se guarda solo en tu dispositivo."),
    ("Sin cuenta, sin recopilación de datos", "Kiube no tiene registro ni servidor que reciba tu información. No podemos ver tu progreso, y no vendemos tus datos. La única excepción es la publicidad descrita abajo."),
    ("Cámara", "Kiube usa la cámara solo cuando eliges Escanear mi cubo. Las fotos de las caras de tu cubo se leen en tu dispositivo para identificar los colores de los stickers y averiguar en qué paso del método estás. No se envían a ningún lugar ni se guardan: el archivo temporal se borra justo después de leerlo. Si una foto no funciona, también puedes armar una cara a mano; solo se usan los colores resultantes. Si no permites la cámara, el resto de la app funciona con normalidad. Puedes cambiar este permiso en cualquier momento en los Ajustes del dispositivo."),
    ("Compartir", "Kiube puede crear una tarjeta en imagen de una medalla, de un récord o de tu nivel. No se comparte nada si no tocas Compartir: la tarjeta se crea en tu dispositivo y se entrega a la hoja de compartir de iOS, y tú eliges adónde va. La tarjeta no tiene nombre, cuenta ni enlace, y el archivo temporal se borra justo después. El propio Kiube nunca la envía a ningún lugar."),
    ("Publicidad y rastreo", "Kiube es gratis y muestra anuncios mediante Google AdMob: un banner pequeño en pantallas de navegación (Inicio, Aprender, Récords, Logros) y un video premiado opcional que tú eliges ver. Los anuncios nunca aparecen en las lecciones, en la guía paso a paso ni en la cámara. Kiube pide solo anuncios no personalizados y no pide permiso para rastrearte en apps y sitios de otras empresas. Para mostrar anuncios, el SDK de publicidad de Google puede recopilar datos como identificadores del dispositivo, ubicación aproximada derivada de la dirección IP, interacciones con anuncios (toques y visualizaciones de video) y diagnósticos (fallos y rendimiento), según la política de Google (policies.google.com/technologies/ads). En el Espacio Económico Europeo y el Reino Unido, Kiube muestra el formulario de consentimiento de Google y puedes cambiar tu elección después, en los ajustes. El desarrollador no recibe estos datos y no puede identificarte. Una forma de pago para quitar los anuncios podría llegar después; esta política se actualizará antes."),
    ("Niños", "Kiube no está dirigido a menores de 13 años."),
    ("Tus derechos", "Como los datos se quedan en tu dispositivo, tú los controlas: desinstala la app y todo se elimina."),
    ("Cambios", "Si esta política cambia, se actualizará la fecha de arriba."),
    ("Contacto", "Preguntas: contato@amaral.pro"),
  ],
}
EXTRA["es"] = {
  "nav_faq": "Preguntas",
  "skip": "Ir al contenido",
  "cta_notify": "Avísame en el lanzamiento",
  "notify_subject": "Avísame del lanzamiento de Kiube",
  "pause": "Pausar animación", "resume": "Reanudar animación",
  "share_alt": "Kiube: un cubo mágico 3×3 colorido y el texto Aprende el cubo. Un movimiento a la vez.",
  "faq_eyebrow": "Preguntas frecuentes", "faq_h2": "Respuestas rápidas.",
  "faq_lead": "Las dudas más comunes antes de probar Kiube.",
  "faq": [
    ("¿Qué cubos enseña Kiube?",
     "Cinco: el clásico 3×3, el 2×2, la pirámide (Pyraminx), el 4×4 y el 5×5. Cada uno tiene su capítulo de Fundamentos, sus lecciones y su guía. El 4×4 y el 5×5 se resuelven reduciéndolos a un 3×3: centros, luego pares de aristas, luego el método del 3×3."),
    ("¿Cómo enseña Kiube a resolver el cubo mágico 3×3?",
     "Kiube usa un método para principiantes, por capas, en 7 pasos: la cruz blanca, las esquinas blancas, la capa del medio, la cruz amarilla, las aristas amarillas, colocar las esquinas y orientar las esquinas. Cada paso muestra una vista plana del estado que quieres lograr y un cubo 3D que anima cada movimiento."),
    ("¿Necesito un cubo de verdad?",
     "Para practicar, sí: un cubo común del tipo que quieres aprender. Kiube muestra lo que construye cada paso y cómo gira cada movimiento, pero los movimientos se aprenden con el cubo en las manos."),
    ("¿Para qué edad es Kiube?",
     "Kiube está hecho para adolescentes y adultos. No está dirigido a menores de 13 años."),
    ("¿Cuánto tiempo toma aprender?",
     "Depende de cada persona. Kiube divide el método en 7 pasos pequeños, sin plazo, para que pares y vuelvas desde donde estabas."),
    ("¿Kiube es gratis?",
     "Kiube es gratis y muestra anuncios pequeños y no personalizados en pantallas de navegación (nunca en las lecciones, la guía ni la cámara). Una forma de pago para quitarlos podría llegar después; aún no hay precio definido."),
    ("¿Cuándo se lanzará Kiube?",
     "Todavía no hay fecha. Kiube está en pruebas en TestFlight. Envía un correo con el botón de esta página para que te avisemos en el lanzamiento."),
    ("¿Necesito crear una cuenta?",
     "No. No hay registro, y tu progreso se queda en tu dispositivo."),
    ("¿Qué idiomas y dispositivos soporta?",
     "Español, portugués e inglés, en iPhone y iPad (iOS 16 o más reciente). Android está previsto para una etapa posterior, sin fecha."),
    ("¿La cámara descubre en qué paso estoy?",
     "Sí, en la versión de TestFlight. En Escanear mi cubo fotografías las caras (seis en el cubo, cuatro en la pirámide), la app lee los colores en tu dispositivo, te dice en qué paso del método está tu cubo y abre la lección, o te guía movimiento a movimiento con tu propio cubo en 3D. Las fotos no se envían ni se guardan."),
    ("¿Kiube resuelve mi cubo desordenado?",
     "En la versión de TestFlight te guía: escanea tu cubo y sigue un movimiento a la vez por los pasos del método de cada cubo (7 en el 3×3), con tu propio cubo en 3D. Los movimientos los haces en el cubo de verdad. Si te pierdes, escanea de nuevo. Los planes son largos, sobre todo en el 4×4 y el 5×5, porque el método resuelve un paso a la vez."),
  ],
}

for _l in EXTRA:
    T[_l].update(EXTRA[_l])

PAGES = {"index": "index.html", "about": "about.html", "privacy": "privacy.html"}


def urls(lang, page):
    """(own path, {lang: absolute url}) for a page key."""
    f = PAGES[page]
    sub = "" if page == "index" else f
    allu = {l: f"{BASE}/{lpath(l)}{sub}" for l in LANGS}
    return lpath(lang) + sub, allu


def head(lang, page, title, desc):
    t = T[lang]
    own, allu = urls(lang, page)
    canon = allu[lang]
    en = allu["en"]
    pre = "" if lang == "en" else "../"
    ld = ""
    if page == "index":
        page_url = canon
        app = {
            "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Kiube",
            "url": page_url, "image": f"{BASE}/icon.png",
            "applicationCategory": "EducationalApplication", "operatingSystem": "iOS, iPadOS",
            "description": t["desc"], "inLanguage": ["en", "pt-BR", "es"], "isAccessibleForFree": True,
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "BRL",
                       "availability": "https://schema.org/PreOrder"},
            "author": {"@type": "Person", "name": "Gilberto Amaral"},
        }
        faq = {
            "@context": "https://schema.org", "@type": "FAQPage", "inLanguage": t["html_lang"],
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]],
        }
        ld = "".join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>\n'
                     for o in (app, faq))
    share = f"{BASE}/assets/share-{lang if lang != 'es' else 'en'}.png"
    alts = "\n".join(f'<link rel="alternate" hreflang="{HL[l]}" href="{allu[l]}">' for l in LANGS)
    return f'''<!doctype html>
<html lang="{t['html_lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#0a0f24">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
{alts}
<link rel="alternate" hreflang="x-default" href="{en}">
<link rel="icon" href="{pre}icon.png">
<link rel="apple-touch-icon" href="{pre}apple-touch-icon.png">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{share}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{t['share_alt']}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{t['og']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{share}">
<meta name="twitter:image:alt" content="{t['share_alt']}">
<link rel="stylesheet" href="{pre}assets/style.css">
{ld}
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
'''


def langlinks(lang, page, short):
    """Links to the page in the other languages."""
    out = []
    for l in LANGS:
        if l == lang:
            continue
        rel = ("" if lang == "en" else "../") + lpath(l) + PAGES[page]
        rel = rel.replace("index.html", "") or "./"
        txt = SHORT[l] if short else NAMES[l]
        cls = ' class="lang"' if short else ""
        out.append(f'<a{cls} href="{rel}" hreflang="{HL[l]}" lang="{HL[l]}">{txt}</a>')
    return "\n    ".join(out)


def topbar(lang, page, full):
    t = T[lang]
    pre = "" if lang == "en" else "../"
    nav = (f'<a class="hide-sm" href="#features">{t["nav_features"]}</a>'
           f'<a class="hide-sm" href="#method">{t["nav_method"]}</a>'
           f'<a class="hide-sm" href="{guides.path(lang)}">{guides.content(lang)[0]["guides"]}</a>'
           f'<a class="hide-sm" href="#faq">{t["nav_faq"]}</a>'
           f'<a class="hide-sm" href="#privacy">{t["nav_privacy"]}</a>'
           f'<a href="#get">{t["nav_get"]}</a>') if full else (
        f'<a href="./">{t["home"]}</a><a href="{guides.path(lang)}">{guides.content(lang)[0]["guides"]}</a>')
    home = "./"
    return f'''<header class="topbar"><div class="in">
  <a class="brand" href="{home}"><img src="{pre}icon.png" alt="" width="28" height="28">Kiube</a>
  <nav aria-label="Main">
    {nav}
    {langlinks(lang, page, short=True)}
  </nav>
</div></header>
'''


def footer(lang, page):
    t = T[lang]
    return f'''<footer><div class="wrap">
  <span class="grow">© 2026 Gilberto Amaral</span>
  <a href="{guides.path(lang)}">{guides.content(lang)[0]['guides']}</a>
  <a href="about.html">{t['about']}</a>
  <a href="privacy.html">{t['privacy']}</a>
  <a href="mailto:contato@amaral.pro">{t['contact']}</a>
  {langlinks(lang, page, short=False)}
</div></footer>
</body>
</html>
'''


def cube():
    def face(cls, cells):
        return f'<div class="face {cls}">' + "".join(f'<i class="{c}"></i>' for c in cells) + "</div>"
    return ('<div class="stage3d" aria-hidden="true"><div class="cube">'
            + face("f", "GGGGGGGGG") + face("k", "BBBBBBBBB") + face("r", "RRRRRRRRR")
            + face("l", "OOOOOOOOO") + face("u", "YWYWWWYWY") + face("d", "YYYYYYYYY")
            + '</div></div>')


def index(lang):
    t = T[lang]
    pre = "" if lang == "en" else "../"
    gs = guides.home_section(lang, gctx())
    out = [head(lang, "index", t["title"], t["desc"]), topbar(lang, "index", True)]
    out.append(f'''<main id="main">
<section class="hero">
  <div class="floor" aria-hidden="true"></div>
  <div class="wrap">
    <p class="kicker">{t['kicker']}</p>
    {cube()}
    <button type="button" class="pause" id="pause" hidden aria-pressed="false" data-pause="{t['pause']}" data-resume="{t['resume']}">{t['pause']}</button>
    <h1>{t['h1']}</h1>
    <p class="sub">{t['sub']}</p>
    <div class="row">
      <a class="btn primary" href="mailto:contato@amaral.pro?subject={quote(t['notify_subject'])}">{t['cta_notify']}</a>
      <a class="btn ghost" href="privacy.html">{t['cta_read']}</a>
    </div>
  </div>
</section>

<section class="block" id="features">
  <div class="wrap">
    <p class="eyebrow">{t['f_eyebrow']}</p>
    <h2>{t['f_h2']}</h2>
    <p class="lead">{t['f_lead']}</p>
    <div class="grid">
''')
    for ico, h, p in t["features"]:
        out.append(f'      <div class="card"><span class="ico" aria-hidden="true">{ico}</span><h3>{h}</h3><p>{p}</p></div>\n')
    out.append(f'''    </div>
  </div>
</section>

<section class="block alt" id="method">
  <div class="wrap">
    <p class="eyebrow">{t['m_eyebrow']}</p>
    <h2>{t['m_h2']}</h2>
    <p class="lead">{t['m_lead']}</p>
    <ol class="stages">
''')
    for i, (key, name) in enumerate(zip(STAGES, t["stages"]), 1):
        out.append(f'      <li><img src="{pre}assets/stages/{key}.svg" alt="" width="92" height="92" loading="lazy"><strong>{t["stage_word"]} {i}</strong>{name}</li>\n')
    out.append(f'''    </ol>
  </div>
</section>

{gs}
<section class="block">
  <div class="wrap split">
    <div>
      <p class="eyebrow">{t['n_eyebrow']}</p>
      <h2>{t['n_h2']}</h2>
      <p class="lead" style="margin-bottom:0">{t['n_lead']}</p>
    </div>
    <div class="moves">
      {''.join(f'<span>{m}</span>' for m in t['n_moves'])}
      <small>{t['n_caption']}</small>
    </div>
  </div>
</section>

<section class="block alt">
  <div class="wrap">
    <p class="eyebrow">{t['b_eyebrow']}</p>
    <h2>{t['b_h2']}</h2>
    <p class="lead">{t['b_lead']}</p>
    <ul class="badges" aria-hidden="true">
''')
    for b in BADGES:
        out.append(f'      <li><img src="{pre}assets/badges/{b}.svg" alt="" width="68" height="68" loading="lazy"></li>\n')
    out.append(f'''    </ul>
  </div>
</section>

<section class="block" id="privacy">
  <div class="wrap">
    <p class="eyebrow">{t['p_eyebrow']}</p>
    <h2>{t['p_h2']}</h2>
    <p class="lead">{t['p_lead']}</p>
    <div class="pgrid">
''')
    for h, p in t["p_cards"]:
        out.append(f'      <div class="card"><h3>{h}</h3><p>{p}</p></div>\n')
    out.append(f'''    </div>
    <p class="priv-note">{t['p_note']}</p>
    <p><a class="btn ghost" href="privacy.html">{t['cta_read']}</a></p>
  </div>
</section>

<section class="block alt">
  <div class="wrap">
    <div class="card note"><h3>{t['r_eyebrow']} · {t['r_h2']}</h3><p>{t['r_lead']}</p></div>
  </div>
</section>

<section class="block alt" id="faq">
  <div class="wrap">
    <p class="eyebrow">{t['faq_eyebrow']}</p>
    <h2>{t['faq_h2']}</h2>
    <p class="lead">{t['faq_lead']}</p>
    <div class="grid faq">
''' + ''.join(f'      <div class="card"><h3>{q}</h3><p>{a}</p></div>\n' for q, a in t['faq']) + f'''    </div>
  </div>
</section>

<section class="block cta" id="get">
  <div class="wrap">
    <p class="eyebrow">{t['g_eyebrow']}</p>
    <h2>{t['g_h2']}</h2>
    <p class="lead">{t['g_lead']}</p>
    <div class="row">
      <a class="btn primary" href="mailto:contato@amaral.pro?subject={quote(t['notify_subject'])}">{t['cta_notify']}</a>
    </div>
    <p class="small" style="margin-top:18px">{t['g_small']} <a href="privacy.html">{t['privacy']}</a></p>
  </div>
</section>
</main>
''')
    out.append(footer(lang, "index").replace('</body>', '''<script>
(function(){var b=document.getElementById('pause');if(!b)return;b.hidden=false;
b.addEventListener('click',function(){var p=document.documentElement.classList.toggle('paused');
b.setAttribute('aria-pressed',p?'true':'false');b.textContent=p?b.dataset.resume:b.dataset.pause;});})();
</script>
''' + '</body>'))
    return "".join(out)


def about(lang):
    t = T[lang]
    body = "".join(f"  <p>{p}</p>\n" for p in t["about_p"])
    return (head(lang, "about", t["about_title"], t["about_desc"]) + topbar(lang, "about", False)
            + f'''<main class="page" id="main">
  <h1>{t['about_h1']}</h1>
{body}  <h2>{t['about_dev_h']}</h2>
  <p>{t['about_dev_p']}</p>
  <h2>{t['about_contact_h']}</h2>
  <p><a href="mailto:contato@amaral.pro">contato@amaral.pro</a></p>
  <h2>{t['about_more_h']}</h2>
  <p><a href="privacy.html">{t['privacy']}</a></p>
</main>
''' + footer(lang, "about"))


def privacy(lang):
    t = T[lang]
    body = "".join(f"  <h2>{h}</h2>\n  <p>{p}</p>\n" for h, p in t["priv"])
    return (head(lang, "privacy", t["priv_title"], t["desc"]) + topbar(lang, "privacy", False)
            + f'''<main class="page" id="main">
  <h1>{t['priv_h1']}</h1>
  <p class="small">{t['priv_meta'].format(d=UPDATED[lang])}</p>
  <div class="promise"><strong>{t['promise_h']}</strong><p>{t['promise_p']}</p></div>
{body}</main>
''' + footer(lang, "privacy"))


def sitemap():
    rows = []
    for page in PAGES:
        for lang in LANGS:
            own, allu = urls(lang, page)
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{HL[l]}" href="{allu[l]}"/>' for l in LANGS)
            rows.append(f'  <url><loc>{allu[lang]}</loc><lastmod>{LASTMOD}</lastmod>{alts}</url>')
    rows.extend(guides.sitemap_rows(gctx()))
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")


def llms_txt():
    t = T["en"]
    faq = "\n".join(f"- {q} {a}" for q, a in t["faq"])
    return f"""# Kiube

> Kiube is an iPhone and iPad app that teaches how to solve five puzzles (3x3, 2x2, pyramid, 4x4 and 5x5; "cubo magico" in Portuguese) with clear step-by-step methods (7 steps for the 3x3), a flat view and animated 3D moves, plus a camera scan of your own puzzle. Available in English, Portuguese and Spanish. No account. Currently in testing on TestFlight; not yet on the App Store.

## Pages

- [Home (English)]({BASE}/): what Kiube is, the 7 steps, features, FAQ
- [Home (Portuguese)]({BASE}/pt/): versao em portugues (cubo magico)
- [About]({BASE}/about.html): the app and its developer
- [Privacy policy]({BASE}/privacy.html): no data collected, everything stays on the device
- [Politica de privacidade]({BASE}/pt/privacy.html)
- [Home (Spanish)]({BASE}/es/): version en espanol (cubo magico)
- [Politica de privacidad]({BASE}/es/privacy.html)

{guides.llms_section(gctx())}
## The 3x3 method in 7 steps

1. White cross  2. White corners  3. Middle layer  4. Yellow cross  5. Yellow edges  6. Position the yellow corners  7. Orient the yellow corners

## Frequently asked questions

{faq}

## Contact

contato@amaral.pro (developer: Gilberto Amaral)
"""


def main():
    for lang in LANGS:
        d = ROOT if lang == "en" else ROOT / lang
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(index(lang))
        (d / "about.html").write_text(about(lang))
        (d / "privacy.html").write_text(privacy(lang))
    guides.write_all(ROOT, gctx())
    (ROOT / "sitemap.xml").write_text(sitemap())
    (ROOT / "llms.txt").write_text(llms_txt())
    print("site generated")


main()
