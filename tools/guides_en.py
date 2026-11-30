# -*- coding: utf-8 -*-
"""English texts of the guides. Every algorithm written between [[ ]] is checked by tools/verify_guides.py."""

UI = {
    "guides": "Guides",
    "crumb_home": "Home",
    "breadcrumb_label": "Breadcrumb",
    "updated": "Updated",
    "on_page": "On this page",
    "related": "Related guides",
    "all_guides": "All guides",
    "cta_h": "Practice it step by step in Kiube",
    "cta_p": "Kiube is an iPhone and iPad app that teaches the 3×3, 2×2, pyramid, 4×4 and 5×5 with a flat view, animated 3D moves and a camera scan of your own puzzle. It is in testing on TestFlight; leave your e-mail to hear about the launch.",
    "cta_more": "About Kiube",
    "hub_title": "Puzzle Cube Guides: Learn to Solve Every Puzzle | Kiube",
    "hub_desc": "Free step-by-step guides to solve the 3×3, 2×2, pyramid, 4×4 and 5×5 puzzle cubes, plus a plain-English guide to the move notation.",
    "hub_h1": "Puzzle cube guides",
    "hub_lead": [
        "Six free guides that take you from a scrambled puzzle to a solved one. Start with the 3×3 guide if this is your first puzzle: the other cubes reuse its ideas.",
        "Every method here is the one taught in the Kiube app, and every sequence of moves in these pages was checked on a simulated puzzle before it was published.",
    ],
    "hub_list_h": "All guides",
    "home_eyebrow": "Guides",
    "home_h2": "Learn to solve it, for free.",
    "home_lead": "Step-by-step guides to the 3×3, 2×2, pyramid, 4×4 and 5×5, and a plain-English guide to the move notation.",
    "pyramid_alt": "Diagram of the pyramid puzzle held with the U tip on top, L at the front left, R at the front right and B at the back.",
    "pyramid_front": "front face towards you",
    "pyramid_caption": "How the pyramid is held: tip <strong>U</strong> on top, <strong>L</strong> front left, <strong>R</strong> front right, <strong>B</strong> at the back.",
}

GUIDES = {}

# ----------------------------------------------------------------------------------------- 3x3
GUIDES["solve3"] = {
    "slug": "solve-3x3-puzzle-cube",
    "title": "How to Solve the 3×3 Puzzle Cube: Beginner's Guide",
    "desc": "Learn to solve the 3×3 puzzle cube with a simple 7-step layer-by-layer method: what each step builds, the key moves, and the mistakes to avoid.",
    "crumb": "Solve the 3×3",
    "hub_title": "How to solve the 3×3 puzzle cube",
    "blurb": "The beginner's layer-by-layer method in 7 steps, with every algorithm explained.",
    "h1": "How to Solve the 3×3 Puzzle Cube, Step by Step",
    "lead": [
        "This beginner guide teaches the classic layer-by-layer method for the 3×3 puzzle cube in seven steps. You will not memorize one long list of moves: each step builds one clear thing, you learn why it works, and the only algorithms you need are short ones you repeat until they feel natural.",
        "It is the same method the Kiube app teaches, and every sequence below was tested on a simulated cube, including thousands of random scrambles solved with exactly these rules.",
    ],
    "related": ["notation", "solve2", "solve4"],
    "sections": [
        {"h2": "Before you start", "id": "before", "blocks": [
            "Take a standard 3×3 puzzle cube. On almost every cube the opposite faces are white and yellow, green and blue, red and orange. The six <strong>centers</strong> (the middle square of each face) never move relative to each other, so a center's color names its face. Everything in this method is about putting each edge and corner next to the centers it matches.",
            ("h3", "The pieces"),
            ("ul", ["<strong>6 centers</strong>, one color each. They only spin in place.",
                    "<strong>12 edges</strong>, two colors each. An edge only moves between edge places.",
                    "<strong>8 corners</strong>, three colors each. A corner only moves between corner places."]),
            ("h3", "How to hold it"),
            "Start with the white center on top and the green center facing you. From step 2 on you hold the cube with yellow on top. You will often turn the whole cube in your hands to bring a piece to the front or to the right: that is fine, as long as the top face stays the same.",
            ("h3", "Reading the moves"),
            "Moves are written with letters: <strong>U</strong>, <strong>D</strong>, <strong>F</strong>, <strong>B</strong>, <strong>L</strong>, <strong>R</strong> for the top, bottom, front, back, left and right faces. A letter alone is a quarter turn clockwise, looking straight at that face. A letter followed by an apostrophe, like [[R']], is a quarter turn counterclockwise, and a 2, like [[R2]], is a half turn. Sequences are read left to right. If this is new, read the <a href=\"{notation}\">notation guide</a> first; it takes two minutes.",
        ]},
        {"h2": "Step 1: the white cross", "id": "step-1-white-cross", "step": True, "blocks": [
            ("img", "stage_1_white_cross", "Goal of step 1: a white cross on the top face, with the corners still unsolved", "Goal of step 1"),
            "<strong>Goal:</strong> a white cross on the top face in which each white edge also matches the center of the side it touches. A cross that is white on top but has the wrong colors on the sides does not count.",
            "<strong>Why it works:</strong> the centers are your reference. The white-green edge must sit between the white and green centers, and so on. There is no formula here: you use the bottom layer as a workbench and lift one edge at a time without disturbing the ones already in place.",
            "Find a white edge and note its other color; that is the center it must sit next to. Then:",
            ("ul", [
                "<strong>Edge in the bottom layer, white facing down:</strong> turn D until the edge's other color is right under the center of the same color, then turn that side face twice ([[F2]] for the front, [[R2]] for the right, and so on). The edge goes up with white on top.",
                "<strong>Edge in the bottom layer, white facing the side:</strong> turn the whole cube so the center of the edge's other color is on your right. Turn D until the edge is at the bottom of the front face with white facing you, then do [[F' R F]]. The edge is lifted into its place and the cross edges you had are put back.",
                "<strong>Edge in the middle layer:</strong> turn the side face that sends it down, turn the bottom layer once, and turn the side face back. For the front-right edge that is [[R' D' R]]. Now it is in the bottom layer: use one of the two cases above.",
                "<strong>Edge on top but in the wrong place, or with white facing the side:</strong> turn its side face twice to drop it into the bottom layer, then use the cases above.",
            ]),
            "Work first on edges that are not on the top layer, and drop a misplaced top edge only when nothing else is left. Repeat until all four white edges are on top and each side matches its center.",
        ]},
        {"h2": "Step 2: the white corners", "id": "step-2-white-corners", "step": True, "blocks": [
            ("img", "stage_2_white_corners", "Goal of step 2: the whole white face finished, with the white cross and the four white corners", "Goal of step 2"),
            "<strong>Goal:</strong> finish the whole white layer: the white face plus the first row of every side.",
            "<strong>Why it works:</strong> each corner has three colors and fits in only one place, between the three centers of those colors. The sequence [[R U R' U']] takes a corner out of the bottom layer, twists it and puts it back, without touching the rest of the white layer. Repeated, it keeps twisting the corner until white faces down.",
            "First turn the cube over, like a steering wheel, a half turn, so green stays in front: the cross is now on the bottom and yellow is on top. From here to the end you hold yellow on top.",
            ("ol", [
                "Find a corner that has white and is in the top layer. Turn only the top layer (U) until it sits directly above its slot, the spot between the centers of its two other colors.",
                "Turn the whole cube so that slot is at the front right, at the bottom.",
                "Repeat [[R U R' U']] until the corner drops into the slot with white facing down and the side colors matching. Look at where the white sticker is before you start: facing the right it takes 1 repeat, facing the top 3 repeats, facing the front 5. Do not stop halfway.",
                "If a white corner is in the bottom layer in the wrong slot or twisted, bring it to the front right at the bottom and do [[R U R' U']] once. It pops up to the top layer and you go back to step 1 of this list.",
            ]),
            "When all four are in, the white layer is complete and its side colors match the centers.",
        ]},
        {"h2": "Step 3: the middle layer", "id": "step-3-middle-layer", "step": True, "blocks": [
            ("img", "stage_3_middle_layer", "Goal of step 3: the first two layers solved, with only the top layer left", "Goal of step 3"),
            "<strong>Goal:</strong> place the four edges of the middle layer, finishing the first two layers. Middle edges are the ones with no yellow.",
            "<strong>Why it works:</strong> the formulas take a white corner out for a moment, slide the edge in and bring the corner back, so the white layer stays whole.",
            ("ol", [
                "Find an edge in the top layer that has no yellow. Turn the top layer until the edge's side color sits above the center of the same color, an upside-down T. Turn the whole cube so that face is facing you.",
                "Look at the edge's top color. If it matches the right center, the edge goes right: do [[U R U' R' U' F' U F]].",
                "If it matches the left center, the edge goes left: do [[U' L' U L U F U' F']].",
                "If a middle edge is stuck in the wrong place or flipped, put it at the front right and do the right-hand formula once, whatever edge is on top. It comes up to the top layer and you start again from the first point.",
            ]),
            "Repeat until the four middle edges are in. The top layer will look messy during this step; that is normal.",
        ]},
        {"h2": "Step 4: the yellow cross", "id": "step-4-yellow-cross", "step": True, "blocks": [
            ("img", "stage_4_yellow_cross", "Goal of step 4: a yellow cross on the top face", "Goal of step 4"),
            "<strong>Goal:</strong> make a yellow cross on the top face. The sides do not matter yet.",
            "<strong>Why it works:</strong> everything left is in the top layer, and the formula [[F R U R' U' F']] flips top edges while putting the first two layers back at the end. The yellow shape on top goes from a dot to an L, from the L to a line, and from the line to the cross.",
            "Look only at the yellow stickers on the top face. You will see a dot, an L (two yellow edges meeting at a corner), a line, or the cross.",
            ("ul", [
                "<strong>Dot:</strong> do the formula once, then see what appears. You need it three times in total.",
                "<strong>L:</strong> turn the top layer until the L points to the back and to the left (the yellow edges are at the back and at the left). Do the formula. You need it twice.",
                "<strong>Line:</strong> turn the top layer so the line lies flat from left to right. Do the formula once.",
            ]),
            ("alg", "F R U R' U' F'"),
            "Look at the top again and repeat until the cross appears.",
        ]},
        {"h2": "Step 5: line up the yellow edges", "id": "step-5-yellow-edges", "step": True, "blocks": [
            ("img", "stage_5_yellow_edges", "Goal of step 5: the yellow cross with each edge matching the center of its side", "Goal of step 5"),
            "<strong>Goal:</strong> make each edge of the yellow cross match the center of the side it touches.",
            "<strong>Why it works:</strong> the cross is done, but its edges may be in the wrong order. The formula [[R U R' U R U2 R' U]] swaps the front edge with the left edge and leaves the back and right edges where they are, without touching the first two layers.",
            ("ol", [
                "Turn the top layer until at least two edges match their side centers.",
                "If all four match, go to step 6.",
                "If two <em>neighboring</em> edges match, turn the whole cube so they are at the back and on the right, and do [[R U R' U R U2 R' U]].",
                "If the two correct edges are <em>opposite</em> each other, or no turn of the top layer gives two matches, do the formula once from any position, then look again.",
            ]),
            "This step never takes more than two applications of the formula.",
        ]},
        {"h2": "Step 6: position the yellow corners", "id": "step-6-corner-positions", "step": True, "blocks": [
            ("img", "stage_6_corners_position", "Goal of step 6: the four yellow corners in their correct places, even if they are twisted", "Goal of step 6"),
            "<strong>Goal:</strong> put each yellow corner in its right spot, even if it is still twisted.",
            "<strong>Why it works:</strong> a corner is in its spot when it has the same three colors as the three centers around it, no matter where its yellow sticker points. The sequence [[U R U' L' U R' U' L]] keeps the front-right corner still and makes the other three swap places in a cycle.",
            ("ol", [
                "Look for a corner that is already in its spot. Turn the whole cube so it is at the front, on the right, on top.",
                "Do [[U R U' L' U R' U' L]]. Check the corners again and repeat, always with a correct corner at the front right, until all four are in place.",
                "If no corner is in its spot, do the sequence once from any position and look again.",
            ]),
            "It takes at most three applications. If exactly two corners are in place and the other two will not settle, see the mistakes section: the cube may have been reassembled wrongly.",
        ]},
        {"h2": "Step 7: orient the yellow corners", "id": "step-7-corner-orientation", "step": True, "blocks": [
            ("img", "stage_7_corners_orient", "Goal of step 7: the solved cube, with every yellow corner facing up", "Goal of step 7"),
            "<strong>Goal:</strong> twist each yellow corner until the yellow sticker points up. That finishes the cube.",
            "<strong>Why it works:</strong> [[R' D' R D]] twists the corner at the front right on top. Along the way the bottom layers look broken, and that is normal: once every top corner is right, they come back on their own. The secret is never to turn the whole cube during this step, only the top layer.",
            ("ol", [
                "Turn the top layer until a corner whose yellow does not point up is at the front right, on top. From now on do not turn the whole cube.",
                "Repeat [[R' D' R D]] until that corner's yellow points up. If its yellow faces the right it takes 2 repeats; if it faces the front, 4.",
                "Turn only the top layer (U) to bring the next twisted corner to the front right and repeat the previous point. Skip corners that are already yellow on top.",
                "At the end turn the top layer until every side matches its center. The cube is solved.",
            ]),
        ]},
        {"h2": "Common mistakes and how to fix them", "id": "mistakes", "blocks": [
            ("ul", [
                "<strong>A cross that matches only on top.</strong> If the side colors of a white edge do not match the centers, step 3 will fail later. Check the sides of the cross before moving on.",
                "<strong>Stopping a repeated sequence halfway.</strong> In steps 2 and 7 the cube looks worse before it looks better. Finish the repeats for each corner.",
                "<strong>Turning the whole cube during step 7.</strong> The formula only works from a fixed hold. Only turn the top layer between corners.",
                "<strong>Using the wrong side.</strong> In steps 3 and 5 the formula is not symmetrical. If a piece goes left, use the left-hand version, or turn the cube and use the right-hand one.",
                "<strong>Clockwise confusion.</strong> A move is clockwise as you look at that face. The bottom face seems to turn the other way because you look at it from below.",
                "<strong>An impossible last step.</strong> A single twisted corner or a single flipped edge cannot happen on a cube that was only turned. If you see one, the cube was taken apart and put back wrongly (or a sticker was swapped); take it apart again and rebuild it solved.",
            ]),
        ]},
        {"h2": "What to do next", "id": "next", "blocks": [
            "Once you can solve the cube slowly and without looking at this page, the same ideas open the other puzzles: the <a href=\"{solve2}\">2×2</a> is a 3×3 without edges, the <a href=\"{solve4}\">4×4</a> and <a href=\"{solve5}\">5×5</a> are solved by turning them into a 3×3, and the <a href=\"{pyra}\">pyramid</a> has its own short method.",
            "Kiube turns this guide into a practice tool: a flat view of each step, a 3D cube that animates every move, and a camera scan that tells you which step your own cube is at.",
        ]},
    ],
}

# ----------------------------------------------------------------------------------------- notation
GUIDES["notation"] = {
    "slug": "puzzle-cube-notation",
    "title": "Puzzle Cube Notation: R U F L D B, Prime and Wide Moves",
    "desc": "A plain guide to puzzle cube notation: what R U F L D B mean, how ' and 2 work, wide moves like Rw, inner layers like 2R, and rotations x y z.",
    "crumb": "Move notation",
    "hub_title": "Puzzle cube notation explained",
    "blurb": "R, U, F, L, D, B, the apostrophe and the 2: how to read any sequence of moves.",
    "h1": "Puzzle Cube Notation: How to Read the Moves",
    "lead": [
        "Every tutorial writes sequences like R U R' U' instead of drawing each move. This is the international notation used in competitions, videos and websites. Learn it once and you can follow any guide for any cube.",
        "This page covers the six faces, the apostrophe and the 2, the wide and inner-layer moves used on the 4×4 and 5×5, and whole-cube rotations.",
    ],
    "related": ["solve3", "solve2", "solve4"],
    "sections": [
        {"h2": "The six faces", "id": "faces", "blocks": [
            "Each face has a letter, taken from its English name: <strong>U</strong>p, <strong>D</strong>own, <strong>F</strong>ront, <strong>B</strong>ack, <strong>L</strong>eft and <strong>R</strong>ight. The letters name the face where it is <em>now</em>, relative to how you hold the cube, so hold it the same way for the whole sequence.",
            "A letter on its own means: turn that face one quarter turn <strong>clockwise, looking straight at it</strong>. Only that outer layer moves; the centers of the other faces stay where they are.",
            ("table", ["Move", "Turns the", "What you see (holding the cube in front of you)"], [
                ["[[U]]", "top face", "the stickers of the front row move to the left"],
                ["[[D]]", "bottom face", "the stickers of the front row move to the right"],
                ["[[R]]", "right face", "the front stickers of the right column move up"],
                ["[[L]]", "left face", "the front stickers of the left column move down"],
                ["[[F]]", "front face", "the front row of the top face moves to the right face"],
                ["[[B]]", "back face", "the back row of the top face moves to the left face"],
            ], True),
            "The bottom face seems to turn the \"wrong\" way because you look at it from below: seen from above it goes the opposite way to U. That is the number one source of confusion, so read each move as \"clockwise, looking at that face\".",
        ]},
        {"h2": "Prime (') and double (2)", "id": "prime-double", "blocks": [
            ("table", ["Written", "Meaning", "Example"], [
                ["[[R]]", "quarter turn clockwise", "right face, clockwise"],
                ["[[R']]", "quarter turn counterclockwise (\"R prime\")", "the exact opposite of R"],
                ["[[R2]]", "half turn", "two quarter turns; the direction does not matter"],
            ], True),
            "Doing a move and then its prime cancels it: [[R R']] changes nothing. A sequence is read from left to right, one move at a time. For example [[R U R' U']] is: turn R, then U, then R' and finally U'. Keep the same hold the whole time, without turning the cube over between moves. Sequences like this one are the building blocks of the beginner method in our <a href=\"{solve3}\">3×3 guide</a>.",
            "To undo a whole sequence, write it backwards and swap every move for its opposite. The inverse of [[R U R' U']] is [[U R U' R']].",
        ]},
        {"h2": "Wide moves and inner layers (4×4 and 5×5)", "id": "wide-inner", "blocks": [
            "Bigger cubes have more layers, so the notation adds a few symbols. A number counts layers starting from the face you name, and a small <strong>w</strong> means \"wide\".",
            ("table", ["Written", "Layers that turn", "Example"], [
                ["[[R]]", "only the outer layer", "the outer layer of the right face"],
                ["[[Rw]]", "two layers together: the outer layer and the one under it", "on a 4×4 that is half of the cube"],
                ["[[3Rw]]", "three layers together", "used on the 5×5"],
                ["[[2R]]", "only the second layer, counted from R, all by itself", "an inner slice; the apostrophe and the 2 work as usual: [[2R']], [[2R2]]"],
            ], True),
            "So [[Rw]] is the same as turning [[R]] and [[2R]] together. Inner-layer turns are what let you move centers and edge pieces without touching the corners. They are used in the reduction method of the <a href=\"{solve4}\">4×4 guide</a> and the <a href=\"{solve5}\">5×5 guide</a>.",
        ]},
        {"h2": "Turning the whole cube: x, y and z", "id": "rotations", "blocks": [
            "A rotation turns the entire cube without changing it, only how you hold it. Rotations are named after the face they follow.",
            ("table", ["Written", "Whole cube turns like", "Result"], [
                ["[[x]]", "R", "the front face goes to the top"],
                ["[[y]]", "U", "the front face goes to the left; the top stays on top"],
                ["[[z]]", "F", "the top face goes to the right"],
            ], True),
            "Kiube's method describes holds in plain words (\"turn the whole cube so the piece is at the front right\"), so you never need x, y or z to follow our guides. Other tutorials also use M, E and S for the middle slices of a 3×3; our method does not need them either.",
        ]},
        {"h2": "Quick practice", "id": "practice", "blocks": [
            "Hold a solved cube with one color on top. Do [[R U R' U']] six times. The cube returns to where it started: the sequence has \"order 6\". If it does not, check each move's direction against the table above.",
            "Then check the table on your own cube: [[R2]] should send the front stickers of the right column to the back, and [[U2]] should swap the front row of the top layer with its back row.",
        ]},
    ],
}

# ----------------------------------------------------------------------------------------- 2x2
GUIDES["solve2"] = {
    "slug": "solve-2x2-puzzle-cube",
    "title": "How to Solve the 2×2 Puzzle Cube: Step-by-Step Guide",
    "desc": "Solve the 2×2 puzzle cube in three steps: the first layer, orienting the top corners and placing them. Only three faces to turn, no centers to track.",
    "crumb": "Solve the 2×2",
    "hub_title": "How to solve the 2×2 puzzle cube",
    "blurb": "Three steps and three faces: the white layer, yellow up, corners in place.",
    "h1": "How to Solve the 2×2 Puzzle Cube",
    "lead": [
        "The 2×2 has only eight pieces, all corners, so it is the gentlest puzzle after the 3×3. This guide solves it in three steps and only ever turns three faces: right, top and front.",
        "If you can already solve the <a href=\"{solve3}\">3×3</a>, you know most of it: the same sequences appear here. If not, read the <a href=\"{notation}\">notation guide</a> first.",
    ],
    "related": ["solve3", "notation", "solve4"],
    "sections": [
        {"h2": "What is different about the 2×2", "id": "pieces", "blocks": [
            "The 2×2 has 8 corners and nothing else: no edges and no centers. Each corner has three colors and always keeps them; turning a face only moves corners between corner places.",
            "With no centers, nothing tells you which color belongs on which face. The trick is to use one corner as a reference: the one with white, red and blue (no other corner has those three colors). Hold the cube with that corner at the bottom, back and left, white facing down. Then yellow is on top, green is at the front, blue at the back, orange on the right and red on the left.",
            "From now on you only turn three faces: [[R]], [[U]] and [[F]]. They never move the reference corner, so the cube stays the right way up in your hands.",
        ]},
        {"h2": "Step 1: the white layer", "id": "step-1-first-layer", "step": True, "blocks": [
            "<strong>Goal:</strong> finish the bottom layer: all four corners with white facing down and the side colors matching. The reference corner is already in place, so three are missing.",
            "<strong>How:</strong> find a corner with white in the top layer. Turn only U until it is directly above its slot: the place where its two other colors match the faces (green in front, orange on the right, blue at the back, red on the left). Then use the sequence for that slot, repeating it until the corner drops in with white facing down. It takes 1, 3 or at most 5 repeats; do not stop halfway.",
            ("table", ["Slot (bottom layer)", "Sequence"], [
                ["front right", "[[R U R' U']]"],
                ["back right", "[[R' U' R U]]"],
                ["front left", "[[F U F' U']]"],
            ], True),
            "If a white corner is in the bottom layer but in the wrong slot or twisted, use the sequence of the slot where it is sitting once: it pops up into the top layer, and you start again from the first point. The sequences are the same idea seen from three sides, so you never have to turn the cube in your hands and the reference corner stays put.",
        ]},
        {"h2": "Step 2: yellow facing up", "id": "step-2-orient", "step": True, "blocks": [
            "<strong>Goal:</strong> turn the four top corners until every yellow sticker points up. For now the corners may be in swapped places.",
            "<strong>Why it works:</strong> the sequence [[R U R' U R U2 R']] twists three of the top corners and leaves the white layer whole. Its mirror image is [[R U2 R' U' R U' R']]. Together with U turns, they get every yellow facing up.",
            ("ul", [
                "<strong>Exactly one yellow on top:</strong> turn U until that corner is at the front left. Look at the yellow sticker of the back-left corner. If it points to the back, do [[R U R' U R U2 R']]. If it points to the left, turn U a half turn and do [[R U2 R' U' R U' R']].",
                "<strong>No yellow on top:</strong> turn U until the yellow sticker of the front-left corner faces left, then do [[R U R' U R U2 R']]. One yellow will end up on top; continue as above.",
                "<strong>Two yellows on top:</strong> turn U until the yellow sticker of the front-left corner faces the front, then do [[R U R' U R U2 R']]. Again, one yellow ends up on top.",
            ]),
            "You never need more than two of these sequences in total.",
        ]},
        {"h2": "Step 3: corners in place", "id": "step-3-permute", "step": True, "blocks": [
            "<strong>Goal:</strong> move each top corner to its right place. When you finish, the cube is solved.",
            "<strong>Why it works:</strong> the sequence [[R U' R F2 R' U R F2 R2]] swaps three top corners in a cycle without twisting them and without touching the bottom layer. A corner is in the right place when its two side colors match the colors of the bottom-layer stickers right under it.",
            ("ol", [
                "Turn U through its four positions and count the corners in the right place. If all four match in one of them, turn U to that position and you are done.",
                "If in some position exactly one corner is right, leave it there, turn the whole cube so that corner is at the front right on top, and do [[R U' R F2 R' U R F2 R2]]. Check again; if it is not finished, do it once more.",
                "If no position gives exactly one corner (two diagonal corners are right, or none), do the sequence once from any position and look again.",
            ]),
            "It never takes more than three of these sequences.",
        ]},
        {"h2": "Tips", "id": "tips", "blocks": [
            ("ul", [
                "If your 2×2 has no stickers on one face or odd colors, check that your reference corner really has white, red and blue.",
                "Turn slowly in step 1: most mistakes are a half-finished repeat.",
                "When you are comfortable, try to solve the first layer without looking at the guide, then the last two steps.",
                "A 2×2 is also a good warm-up for the <a href=\"{solve3}\">3×3</a>: the first layer and the corner sequences are the same.",
            ]),
        ]},
    ],
}

# ----------------------------------------------------------------------------------------- pyraminx
GUIDES["pyra"] = {
    "slug": "solve-pyraminx-pyramid-puzzle",
    "title": "How to Solve the Pyraminx (Pyramid Puzzle) Step by Step",
    "desc": "Solve the Pyraminx pyramid puzzle in four steps: line up the centers, place the base edges, the top edges, then twist the tips. Notation included.",
    "crumb": "Solve the pyramid",
    "hub_title": "How to solve the Pyraminx pyramid",
    "blurb": "Four short steps: centers, base edges, top edges and tips.",
    "h1": "How to Solve the Pyraminx Pyramid Puzzle",
    "lead": [
        "The Pyraminx is a pyramid puzzle with four colored faces and four turning axes. It has its own method: line up the centers, build the base, finish the edges around the top and, last of all, twist the little tips. The method below is the one taught in the Kiube app.",
    ],
    "related": ["solve2", "solve3", "notation"],
    "sections": [
        {"h2": "The pieces and the moves", "id": "pieces", "blocks": [
            ("ul", [
                "<strong>4 tips</strong>, the small pieces at the corners. Each has three colors and can only spin in place.",
                "<strong>4 centers</strong>, one under each tip, with three colors each. A center never leaves its place; it only spins. Its colors tell you where everything else goes.",
                "<strong>6 edges</strong>, between two tips, with two colors each. They can travel to any edge place.",
            ]),
            "Hold the pyramid with the tip <strong>U</strong> on top, tip <strong>L</strong> at the front left, tip <strong>R</strong> at the front right and tip <strong>B</strong> at the back. The face opposite the U tip, underneath, is the <em>base</em>. The three faces around the top are the <em>front face</em> (toward you), the <em>right-back face</em> and the <em>left-back face</em>.",
            ("svg", "pyramid"),
            "<strong>A capital letter</strong>, like [[U]], turns a tip together with the layer under it, a third of a full turn clockwise, looking at that tip from outside. <strong>An apostrophe</strong>, like [[U']], turns it the other way. There are only two directions; there is no half turn. <strong>A small letter</strong>, like [[u]], turns only the tip, nothing else.",
        ]},
        {"h2": "Step 1: line up the centers", "id": "step-1-centers", "step": True, "blocks": [
            "<strong>Goal:</strong> turn each layer until its center matches the colors of the faces around it.",
            "A center can be a third of a turn off in either direction. Turn the layer of that tip with its capital letter until the three colors of the center sit on the right faces. Do it for [[U]], [[L]], [[R]] and [[B]] in turn; four layers take at most four turns. The centers never change places, so from now on they are your reference.",
        ]},
        {"h2": "Step 2: the three base edges", "id": "step-2-base-edges", "step": True, "blocks": [
            "<strong>Goal:</strong> place the three edges of the base, each between its two centers and with its colors matching them. Turning U never touches the base edges, so you can bring the others close from above without losing the ones you have.",
            "Pick a base edge that is not in place. Turn the whole pyramid around its top tip until the slot you are filling is the <strong>right-back</strong> one: the bottom edge of the right-back face, between tips R and B. Every base edge has the base color on one sticker and a side color on the other. Find it in the top layer and look at where its base-color sticker is.",
            ("table", ["The edge is at...", "Its base-color sticker faces...", "Do"], [
                ["top back (between U and B)", "the right-back face", "[[U B U' B']]"],
                ["top back (between U and B)", "the left-back face", "[[R' U R U']]"],
                ["top left (between U and L)", "the left-back face", "[[B U B' U']]"],
                ["top left (between U and L)", "the front face", "[[R' U' R U]]"],
                ["top right (between U and R)", "the front face", "[[B U' B' U]]"],
                ["top right (between U and R)", "the right-back face", "[[U R' U' R]]"],
            ]),
            "Each of these sequences moves only top edges and the slot you are filling, so the base edges you have already placed stay put, and each puts the edge in its slot right way round.",
            "<strong>An edge in the base but in the wrong place or flipped:</strong> turn the pyramid so that edge is at the right-back slot and do [[U B U' B']]. It goes up to the top layer; then place it as in the table.",
            "Repeat for each base edge until all three are in. It rarely takes more than six of these sequences in total.",
        ]},
        {"h2": "Step 3: the three top edges", "id": "step-3-top-edges", "step": True, "blocks": [
            "<strong>Goal:</strong> place the last three edges, the ones around the top tip. With the base done they can only be wrong in two ways: in the wrong places, or flipped.",
            ("ol", [
                "<strong>Wrong places:</strong> look at each top edge's two colors and check whether it sits between the two matching centers. If some do not, do [[R B U B' U' R']]. If the edges are not in place yet, do it once more; it takes at most two times. The opposite direction is [[R U B U' B' R']].",
                "<strong>Flipped:</strong> an edge that is in the right place but has its two colors swapped is flipped, and flipped edges always come in pairs. Turn the pyramid around the top tip so the unflipped top edge is at the front left, and the two flipped edges are at the front right and at the back. Do [[U R U' B U' B' U R']]. Both flip back.",
            ]),
            "All these sequences leave the centers and the base alone.",
        ]},
        {"h2": "Step 4: turn the tips", "id": "step-4-tips", "step": True, "blocks": [
            "<strong>Goal:</strong> turn each tip until its three colors match the faces around it. The tips come last because every layer turn carries its tip along; fixing them at the end means nothing else will disturb them.",
            "Turn a tip with its small letter: [[u]], [[l]], [[r]] or [[b]]. Each tip is at most one turn away, one way or the other. For example, the left tip one way and the right tip the other is [[l r']]. When all four match, the pyramid is solved.",
        ]},
        {"h2": "Tips for the pyramid", "id": "tips", "blocks": [
            ("ul", [
                "If a layer turn looks different from what you expect, check that you are looking at the tip from outside: clockwise is always seen from the tip you turn.",
                "The Pyraminx is small, so it is easy to turn two layers by accident. Hold the tip you are not turning still.",
                "The same ideas, working on one thing at a time and keeping the finished part safe, are what the <a href=\"{solve3}\">3×3 method</a> is built on.",
            ]),
        ]},
    ],
}

# ----------------------------------------------------------------------------------------- 4x4
GUIDES["solve4"] = {
    "slug": "solve-4x4-puzzle-cube",
    "title": "How to Solve the 4×4 Puzzle Cube: Reduction Method",
    "desc": "Solve the 4×4 puzzle cube by reduction: build the centers, pair the edges, solve it as a 3×3 and fix parity. Formulas explained.",
    "crumb": "Solve the 4×4",
    "hub_title": "How to solve the 4×4 puzzle cube",
    "blurb": "Reduce it to a 3×3: centers, paired edges, a 3×3 finish and the two parity fixes.",
    "h1": "How to Solve the 4×4 Puzzle Cube by Reduction",
    "lead": [
        "The 4×4 is not a new puzzle: it is a 3×3 whose pieces come in parts. If you gather the center squares of each color and pair up the two pieces of each edge, the cube behaves like a 3×3, and you finish it with the method you already know. This is called reduction, and it is how the Kiube app teaches the 4×4.",
        "You should be comfortable with the <a href=\"{solve3}\">3×3 guide</a> and with the <a href=\"{notation}\">notation</a> for wide moves ([[Rw]]) and inner layers ([[2R]]) before you start.",
    ],
    "related": ["solve3", "solve5", "notation"],
    "sections": [
        {"h2": "What is different about the 4×4", "id": "pieces", "blocks": [
            ("ul", [
                "<strong>8 corners</strong>, exactly as on the 3×3.",
                "<strong>24 centers</strong>: each face has a 2×2 block of four center pieces. They are not fixed: the inner layers carry them from one face to another.",
                "<strong>24 edge pieces</strong> in pairs: each pair is one edge with two colors, and both pieces must match to count as an edge. The pieces of an edge are called wings.",
            ]),
            "Because no center stays put, no color is tied to a face. Colors only mean something next to each other, in the usual opposite pairs: white and yellow, green and blue, red and orange. Pick your colors so that, holding white on top and green in front, red ends up on the right. If you build the centers in the mirror arrangement, the final stage will end with two colors swapped and you will need to redo the centers.",
            "The plan has four stages: <strong>centers</strong>, <strong>edges</strong>, a <strong>parity check</strong> and the <strong>3×3 finish</strong>.",
        ]},
        {"h2": "Stage 1: the centers", "id": "step-1-centers", "step": True, "blocks": [
            "<strong>Goal:</strong> gather, on each face, the four center pieces of one color. Edges and corners are left as they are; they can be a mess in this stage.",
            "<strong>The formulas:</strong> [[2D' F' 2U2 F 2D F' 2U2 F]] swaps three center pieces in a cycle and moves nothing else on the cube. The first piece goes from the lower-right of the right face to the lower-right of the front face, the second from there to the upper-right of the back face, and the third closes the cycle on the right face. Another formula, [[U 2F 2D 2F' U' 2F 2D' 2F']], also cycles three centers (two on the top face, one on the front face), and many more exist.",
            "<strong>How to use them:</strong> find a center piece on the wrong face and a face where it belongs. If the piece is not where the formula picks it up, turn a face first, do the formula and undo that turn afterwards, for example [[D]], the formula and [[D']]. The preparing turn breaks nothing, because it is undone at the end. Repeat until every face has one color. Start with the face that already has the most pieces right.",
        ]},
        {"h2": "Stage 2: pair the edges", "id": "step-2-edges", "step": True, "blocks": [
            "<strong>Goal:</strong> pair every edge: the two wings of each edge must show the same two colors, the same way round. The centers you finished must not come undone.",
            "<strong>The formulas:</strong> [[U F 2U2 F' U' F 2U2 F']] and [[U F 2D F' U' F 2D' F']] swap three wings in a cycle and leave the centers, the corners and the other wings where they were. With a turn before and the opposite turn after to set up, any wing reaches the edge you are building, for instance [[R]], the formula and [[R']]. When all twelve edges are paired, the cube is a 3×3 inside.",
            "<strong>Tip:</strong> the two wings of an edge are told apart by their orientation, so each wing has exactly one way to sit in a place. If at the very end two wings can only be paired by swapping them, the formula [[2R2 F2 2R' F2 2L F2 2L' F2 D2 2L' D2 2R']] swaps two wings (the right wings of the top-back and bottom-back edges) and nothing else visible: the four centers of the back face also turn a half turn among themselves, which you cannot see once the centers are done.",
        ]},
        {"h2": "Stage 3: parity", "id": "step-3-parity", "step": True, "blocks": [
            "<strong>Goal:</strong> check whether the reduced cube is a possible 3×3 and, if it is not, fix it. On the 4×4 the inner slices turn two wings at once, and that can leave a situation a real 3×3 never has. You cannot see it before you solve; you find it by its symptoms in the next stage.",
            ("ul", [
                "<strong>One or three yellow edges on top</strong> when you reach the yellow cross (step 4 of the 3×3 method): a flipped edge. Do [[Rw U2 2R' F2 Rw2 D2 2R' D2 Rw2 F2 2L U2 2R2 Rw']]. It moves wings in the top and bottom layers, so the white cross comes undone: after the formula, restart the 3×3 method from step 1.",
                "<strong>Exactly two corners in place</strong> when you position the yellow corners (step 6): two edges are swapped. Do [[2R2 U2 2R2 Uw2 2R2 2U2]], which swaps the top-front and top-back edges and nothing else, and then do steps 5 and 6 again.",
            ]),
            "After the first formula the swap problem can appear too; that is why the two checks are independent. You may meet either, both or neither.",
        ]},
        {"h2": "Stage 4: finish like a 3×3", "id": "step-4-three-by-three", "step": True, "blocks": [
            "<strong>Goal:</strong> with centers and edges done, the cube is a 3×3 with big pieces. Solve it with the seven steps of the <a href=\"{solve3}\">3×3 guide</a>, turning only the outer faces. Outer turns do to the reduced cube exactly what they do to a 3×3, so the centers and the edges do not come undone.",
            "Keep the parity symptoms of stage 3 in mind: a flipped edge shows up at the yellow cross, swapped edges at the corner positions.",
        ]},
        {"h2": "Tips", "id": "tips", "blocks": [
            ("ul", [
                "Be patient: the 4×4 needs many more moves than the 3×3. Take the centers and edges one at a time.",
                "Always check the opposite pairs (white–yellow, green–blue, red–orange) before you commit to a center color scheme.",
                "The Kiube app can scan your own 4×4 and guide you one move at a time, including the formulas above.",
            ]),
        ]},
    ],
}

# ----------------------------------------------------------------------------------------- 5x5
GUIDES["solve5"] = {
    "slug": "solve-5x5-puzzle-cube",
    "title": "How to Solve the 5×5 Puzzle Cube: Reduction Method",
    "desc": "Solve the 5×5 puzzle cube by reduction: gather the centers around the fixed ones, pair the edges, then finish as a 3×3. No parity to fix.",
    "crumb": "Solve the 5×5",
    "hub_title": "How to solve the 5×5 puzzle cube",
    "blurb": "The same reduction idea as the 4×4, with fixed centers and no parity.",
    "h1": "How to Solve the 5×5 Puzzle Cube by Reduction",
    "lead": [
        "The 5×5 is solved the same way as the 4×4: turn it into a 3×3 by gathering the centers and pairing the edges, then finish with the 3×3 method. It is actually a little easier, because the middle center of each face never moves and the 5×5 has no parity to fix.",
        "Read the <a href=\"{solve4}\">4×4 guide</a> first if you have not: the formulas are the same.",
    ],
    "related": ["solve4", "solve3", "notation"],
    "sections": [
        {"h2": "What is different about the 5×5", "id": "pieces", "blocks": [
            ("ul", [
                "<strong>8 corners</strong>, as on the 3×3.",
                "<strong>54 centers</strong>: nine per face, a 3×3 block of one color. The middle piece of each face never leaves its place, just like on the 3×3: it names the face. The other eight must be gathered around it.",
                "<strong>36 edge pieces</strong>, in threes. The one in the middle already behaves like a 3×3 edge; the two wings beside it must be paired with it.",
            ]),
            "Because the middle centers are fixed, colors are tied to faces again, and you can check the finished centers against them. You may meet two notations that the 3×3 does not use: [[Rw]] (two layers), [[3Rw]] (three layers) and [[2R]] (only the second layer), explained in the <a href=\"{notation}\">notation guide</a>.",
        ]},
        {"h2": "Stage 1: the centers", "id": "step-1-centers", "step": True, "blocks": [
            "<strong>Goal:</strong> on each face, gather all eight outer center pieces of the color of the middle piece.",
            "<strong>The formulas:</strong> the same three-piece cycles as on the 4×4 work here, for example [[2D' F' 2U2 F 2D F' 2U2 F]] and [[U 2F 2D 2F' U' 2F 2D' 2F']]. Two more use the third layer and exist only on the 5×5: [[U 2F 3U 2F' U' 2F 3U' 2F']] and [[U 3F 2U 3F' U' 3F 2U' 3F']]. Each one moves three center pieces in a cycle and nothing else.",
            "<strong>How to use them:</strong> find a piece on the wrong face and a face where it belongs. If it is not where the formula picks it up, turn a face first, do the formula and undo the turn after it. The fixed middle piece of each face tells you which color the face is, so you never have to guess.",
        ]},
        {"h2": "Stage 2: the edges", "id": "step-2-edges", "step": True, "blocks": [
            "<strong>Goal:</strong> pair every edge: the three pieces of each edge, the middle one and the two wings, must show the same two colors. The finished centers must not come undone.",
            "<strong>The formulas:</strong> [[U F 2U2 F' U' F 2U2 F']] and [[U F 2D F' U' F 2D' F']] swap three wings in a cycle and leave the centers, the corners, the middle edge pieces and the other wings where they were. To reach a wing on another edge, turn a face first, do the formula and undo the turn: [[R]], the formula, [[R']].",
            "The middle piece of each edge acts as a guide: the two wings must show the same colors as it, the same way round.",
        ]},
        {"h2": "Stage 3: no parity", "id": "step-3-no-parity", "step": True, "blocks": [
            "There is no parity on the 5×5. With the centers and the edges done, the cube is always a possible 3×3, because the middle piece of each edge and the fixed centers settle which wing is which. You can go straight to the last stage.",
        ]},
        {"h2": "Stage 4: finish like a 3×3", "id": "step-4-three-by-three", "step": True, "blocks": [
            "<strong>Goal:</strong> solve the reduced cube with the seven steps of the <a href=\"{solve3}\">3×3 guide</a>, turning only the outer faces. The centers and the edges stay as they are, because the outer faces do not undo them.",
            "Everything you learned on the 3×3 holds: [[F R U R' U' F']] still makes the yellow cross, and [[R U R' U R U2 R']] still twists the top corners.",
        ]},
        {"h2": "Tips", "id": "tips", "blocks": [
            ("ul", [
                "Expect a long solve. Take a break between stages; nothing you finished comes undone while you rest.",
                "Hold the cube the same way for each formula: the setup turns before it assume the same hold.",
                "The Kiube app can scan your own 5×5 and guide you one move at a time.",
            ]),
        ]},
    ],
}
