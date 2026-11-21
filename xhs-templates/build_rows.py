"""Builds Lark Base rows (5 products x 3 templates) from the template prompts below."""
import hashlib, json

T = {}

T["parking_lot_ex"] = dict(
    name="Parking Lot Ex Encounter",
    industry="Health & Wellness",
    description=("Micro-drama ad. A woman runs into her ex in a parking lot while he hands back a box of her things; "
                 "he is thrown by her glow-up, she stays calm, declines to 'catch up', walks to her car, and the product "
                 "is revealed in her gym bag as the quiet reason for her confidence. Dialogue-driven, no on-screen text."),
    prompt="""FORMAT: 15 seconds, 6 shots, 9:16 vertical, live-action cinematic micro-drama. No on-screen text, no subtitles, no captions, no price callouts, no readable typography anywhere.

CONCEPT: An ex-couple meet by chance in an open parking lot. He is returning a cardboard box of her belongings and is visibly thrown by how good she looks. She stays warm, unbothered and in control, turns down his attempt to reconnect, and leaves. The final shot reveals the product in her bag as the private reason behind her glow-up. The product is never pitched to camera; it is discovered.

CAST LOCK: WOMAN - mid-20s, long sleek straight dark hair, small silver hoop earrings, cream cropped zip-up windbreaker, black leggings, chunky white sneakers, small deep-red leather shoulder bag. Calm, amused, self-possessed. MAN - late-20s, athletic build, short fade and trimmed beard, plain white crew-neck t-shirt, chunky silver chain, silver watch, forearm tattoos, black trousers, white sneakers, carrying a plain unmarked cardboard box against his hip. Same faces, hair and wardrobe in every shot.

SETTING LOCK: Wide, nearly empty suburban parking lot at late-afternoon golden hour, a glossy black sedan beside them, bare trees and a low retail strip far in the background, big sky with broken clouds.

CAMERA / STYLE: Handheld-stabilized cinema camera, 50mm and 85mm lenses, shallow depth of field, over-the-shoulder shot/reverse-shot coverage with soft foreground shoulder blur, natural skin texture, gentle breathing camera motion, straight cuts only on dialogue beats. No zooms, no VFX, no speed ramps.

GRADE / PALETTE: Soft warm golden-hour key from camera left, cool blue-grey sky and asphalt, low-contrast filmic grade with lifted blacks and creamy highlights. Wardrobe stays neutral (cream, white, black) with one deep-red bag accent so the product is the only saturated object in the film. The product keeps its true packaging colors; if the product is dark or neutral, keep the red bag accent and let a warm rim light separate it from the bag.

SOUND: Spoken on-camera dialogue between the two characters, natural and close-miked, conversational American English. Quiet outdoor ambience: light wind, distant traffic, a car door thunk. A soft, slow R&B / neo-soul instrumental bed (warm electric piano, muted bass, no vocals) sits under the dialogue and swells gently on the final shot.

VARIABLE SLOTS: [PRODUCT] = the advertised product in its real packaging. [PRODUCT ROUTINE LINE] = four to six natural words for what she has been doing with this product category (for example "taking my supplements"). Everything else is fixed.

SCENE 1 (0.0-2.5s): Medium over-the-shoulder shot from behind the woman, looking at the man as he steps toward her holding the cardboard box out. Golden backlight on his shoulders, sky behind him. He looks down at the box, then up at her and pauses, caught off guard. Dialogue - MAN: "Hold on. You gonna take this?"

SCENE 2 (2.5-5.0s): Wide profile two-shot, both standing face to face beside the black sedan, full bodies in frame, low sun behind them. He shifts the box to his hip and looks her up and down, grinning. She keeps her hands relaxed at her sides. Dialogue - MAN: "Damn. You look good. You been in the gym?"

SCENE 3 (5.0-8.0s): Tight close-up on the woman, over his blurred shoulder. Slow confident half-smile, a small head tilt, steady eye contact. Dialogue - WOMAN: "Eating better, [PRODUCT ROUTINE LINE], minding my business."

SCENE 4 (8.0-10.5s): Tight close-up on the man, over her blurred shoulder. He leans in, hopeful and a little flustered; her shoulder does not move. Dialogue - MAN: "We should catch up." WOMAN (calm, off-camera): "We just did. I wish you the best."

SCENE 5 (10.5-12.5s): Medium tracking shot following the woman from behind as she walks away toward her own car, hair swinging, red bag on her shoulder; she glances back once with a small smile and opens the driver door. Rack focus to the background where the man stands frozen, still holding the box.

SCENE 6 (12.5-15.0s): Inside the car. Close-up of [PRODUCT] resting upright on top of an open black gym bag on the passenger seat, warm sunlight raking across its packaging; slow rack focus and tilt up to the woman's profile in the driver's seat as she exhales and smiles to herself, sunset sky through the windshield. Dialogue - WOMAN (quiet, to herself): "Turns out I just needed to see it for myself." Music swells and resolves.

NEGATIVE: no on-screen text, no subtitles, no logos added, no watermarks, no extra characters, no phone screens, no product held up to camera, no direct address to camera, no wardrobe or face changes between shots, no distorted hands, no warped packaging.""",
    products=[
        ("LunaRise Women's Daily Vitality Capsules", "Daily women's wellness capsules with iron, B12 and adaptogens for steady energy and mood. Matte plum resealable pouch with gold accents."),
        ("Glow Theory Marine Collagen Peptides", "Unflavored marine collagen powder for skin, hair and nails; dissolves in coffee or water. Blush-pink tub with a white lid."),
        ("Verdant Daily Greens Stick Packs", "Single-serve greens powder sticks with spirulina, probiotics and vitamin C, light citrus taste. Bright green carton of 30 sticks."),
        ("NightBloom Magnesium Glycinate Gummies", "Sugar-free magnesium glycinate gummies for sleep and muscle recovery, mixed berry. Deep navy bottle with lavender label."),
        ("Ember Fit Vanilla Plant Protein", "22 g pea and rice protein per scoop with no artificial sweeteners, smooth vanilla. Terracotta stand-up pouch with cream lettering."),
    ],
)

T["phone_drop_glass"] = dict(
    name="Phone-to-Glass Product Drop",
    industry="Beauty & Personal Care",
    description=("Practical-illusion product showcase. A hand shows a 'before' image on a phone, lays the phone flat on the rim "
                 "of a large clear glass vessel, and with each tap products appear to fall out of the screen into the glass until "
                 "it is full; the phone is lifted to show the 'after' image. Locked-off single-setting visual trick."),
    prompt="""FORMAT: 15 seconds, 6 shots, 9:16 vertical, real-footage look, single locked-off setup. No on-screen text, no subtitles, no captions, no price callouts, no readable typography on the phone screen or anywhere else.

CONCEPT: A simple practical illusion. A smartphone is used as a "lid" on a large clear glass vessel. Each time the hand taps above the phone, a product seems to drop straight out of the phone screen and tumble into the glass, piling up until the vessel is full. The phone shows a "before" image at the start and an "after" image at the end, so the falling products read as the cause of the change.

SETTING LOCK: Bright minimalist home interior. One oversized clear glass vessel (a big balloon goblet or wide-mouth vase, about 30 cm tall) stands centered on a white stone tabletop. Soft neutral wall behind with out-of-focus framed art. The vessel never moves.

CAMERA / STYLE: One static tripod shot at table height, straight on, vessel centered in the lower two thirds of frame, phone and hand working in the upper third. Smartphone-camera realism, deep focus, natural daylight, no camera moves at all. The six shots are the same framing separated by hidden jump cuts on the beat, so the result feels like one continuous take. Only one hand and forearm ever enter frame, from the left, with clean natural nails.

GRADE / PALETTE: Clean high-key daylight, white and warm-grey surroundings, soft window shadows, crisp glass reflections, true-to-life neutral grade with no filter. The setting stays colorless on purpose so the products supply all the color; tabletop, wall art and any filler material inside the vessel (crushed ice, clear glass pebbles, tissue) may take a faint tint from the product palette but the room must stay light and neutral.

SOUND: No spoken narration. Music only. Light, bouncy minimal pop instrumental around 110 BPM with finger snaps and a soft bass pulse. Every product drop lands exactly on a beat with a crisp glassy clink and a soft thud; a small whoosh when the phone is laid down and when it is lifted; a bright chime on the final reveal.

VARIABLE SLOTS: [PRODUCTS] = five to eight units of the advertised product and its range in real packaging. [BEFORE IMAGE] = a text-free photo on the phone showing the problem state the product addresses. [AFTER IMAGE] = a text-free photo on the phone showing the result state. Vessel shape and filler material may adapt to the product; the phone-as-lid drop mechanism is fixed.

SCENE 1 (0.0-2.5s): The vessel stands empty. A hand enters from the left holding a smartphone horizontally above the vessel, screen facing camera, showing [BEFORE IMAGE]. The hand holds still for a beat so the image reads.

SCENE 2 (2.5-4.5s): The hand tilts the phone flat, screen up, and sets it down across the rim of the vessel like a lid. A soft whoosh and a light tap of the phone on glass. The hand lifts a few centimeters and hovers, fingers together, palm down.

SCENE 3 (4.5-7.5s): The hand makes a quick downward tap toward the phone. On the beat, the first of [PRODUCTS] drops from the underside of the phone as if it passed through the screen, tumbles down inside the glass and lands with a clink. A second tap, a second product falls and lands against the first.

SCENE 4 (7.5-10.5s): Faster rhythm. Three or four more taps in time with the music; with each one another product falls through the phone and stacks in the vessel at varied angles, some bouncing off the glass wall. The vessel fills to roughly two thirds. Products are clearly visible through the glass with clean reflections.

SCENE 5 (10.5-13.0s): The hand grips the phone, lifts it off the rim with a whoosh and turns the screen back to camera above the full vessel. The screen now shows [AFTER IMAGE]. Bright chime.

SCENE 6 (13.0-15.0s): Hold. The hand keeps the phone steady beside the top of the vessel while the pile of [PRODUCTS] settles slightly; one last product slides a centimeter and rests. Daylight glints on the glass. End on the full vessel and the after image together.

NEGATIVE: no on-screen text, no text or UI on the phone screen, no subtitles, no added logos, no camera movement, no zoom, no second hand, no liquid, no broken glass, no products floating or flying sideways, no morphing packaging, no distorted fingers, no change of room between shots.""",
    products=[
        ("Clarté Skin Blemish Reset Trio", "Salicylic cleanser, niacinamide serum and oil-free gel moisturizer for breakout-prone skin. Emerald green and matte black boxes with white bottles."),
        ("Dewdrop Lab Barrier Repair Set", "Ceramide cream, hyaluronic essence and gentle milk cleanser for dry, sensitized skin. Soft white tubes and jars with cobalt blue caps."),
        ("Halo & Hue Brightening Vitamin C Line", "15% vitamin C serum, glow toner and SPF 50 day fluid for dull, uneven tone. Amber glass droppers with tangerine cartons."),
        ("Mellow Root Scalp & Hair Revival Kit", "Rosemary scalp serum, bond-repair shampoo and leave-in mask for thinning, damaged hair. Sage green bottles with cream pumps."),
        ("Pearl Theory Whitening Oral Care Set", "Enamel-safe whitening toothpaste, purple color-correcting serum and alcohol-free mouthwash. Lilac and pearl-white tubes and bottles."),
    ],
)

T["perfume_heist"] = dict(
    name="Grand Station Fragrance Heist",
    industry="Beauty & Personal Care",
    description=("Stylish comedic heist short. Two suited couriers guard a briefcase holding the product in a grand train station; "
                 "a charismatic thief lifts it in a brush-pass, vanishes into a white-linen disguise, sprays the product, and the "
                 "mist turns the station into a sunny beach where the couriers spot him through binoculars on a yacht. Ends on a product macro."),
    prompt="""FORMAT: 15 seconds, 6 shots, 9:16 vertical, glossy cinematic fashion-film comedy. No on-screen text, no subtitles, no captions, no credits, no price callouts, no invented readable typography. Any newspaper, signage or departure board is illegible blur.

CONCEPT: A playful luxury heist. Two serious couriers in black suits carry a briefcase containing the product through a grand train station. A cool, charming thief steals it with a brush-pass, disappears into a resort-wear disguise, and sprays the product into the air; the mist transforms the station into a sunlit beach. The couriers, now in beachwear, finally spot him through binoculars relaxing on a yacht with the product. The product is the treasure everyone wants.

CAST LOCK: COURIER A - tall man with short dark coiled hair, black slim suit, white shirt, thin black tie. COURIER B - tall man with wavy dark shoulder-skimming hair, identical black suit and tie. THIEF - lean man with spiky bleached-blond hair; first in a navy suit, pale blue shirt and burgundy tie with black leather gloves, later in an open white linen shirt, white trousers, dark sunglasses and flip-flops. Faces and hair stay consistent in every shot.

SETTING LOCK: A vast beaux-arts railway concourse with honey-colored stone, a marble staircase, tall arched windows, a vaulted ceiling, a brass information kiosk and commuters streaming past in motion blur. Final location: a bright white-sand beach and turquoise sea with a white motor yacht offshore.

CAMERA / STYLE: Anamorphic-style 35mm look, shallow depth of field, confident dolly and Steadicam moves, low angles, fast foreground-crossing wipes from passing commuters used as transitions, crisp match cuts on movement, light comedic timing in performance. Mild film grain.

GRADE / PALETTE: Station: rich amber and gold tungsten glow, deep navy and black wardrobe, soft halation on windows and lamps. Beach: clean saturated turquoise, sky blue and white with bright red and blue swim-short accents. The product is the single jewel-toned object in the station scenes. The briefcase lining, the spray mist and the sea tone take their hue from the product's own color so the transition feels caused by the product; warm products may shift the beach toward golden-hour sand and coral sky while keeping the gold-station to open-air-beach contrast.

SOUND: No spoken narration. Music only. Upbeat retro caper score: walking upright bass, brushed snare, bongos, muted brass stabs and finger snaps, in the spirit of a 1960s heist film. Sound effects on the cuts: briefcase latches click, shoe squeaks on marble, a whoosh on each commuter wipe, one long atomizer spritz that blooms into ocean waves and gulls, a binocular focus click, and a final brass sting on the product close-up.

VARIABLE SLOTS: [PRODUCT] = the advertised product in its real packaging. [PRODUCT COLOR] = the dominant color of the product, used for the case lining and the mist. Everything else is fixed.

SCENE 1 (0.0-2.0s): Point of view from inside a briefcase as the lid swings open: Courier A and Courier B lean in and look down against a pale sky, pleased. Quick punch-in to [PRODUCT] lying in a fitted recess of plush velvet lining in [PRODUCT COLOR], light sliding across it. Latch clicks, bass line starts.

SCENE 2 (2.0-4.5s): Station concourse. Side tracking shot of the two couriers striding in step through the crowd, Courier B carrying the black briefcase. Rack focus up to the marble staircase where the Thief in his navy suit stands still above the moving crowd, watching them, then starts down the steps.

SCENE 3 (4.5-7.0s): Low angle at knee height. The Thief walks past the couriers in the opposite direction; a commuter crosses the lens as a dark wipe, and a black-gloved hand smoothly lifts the briefcase handle away in the pass. Cut to a frontal medium two-shot of the couriers stopping, staring at an empty open palm, then at each other in disbelief.

SCENE 4 (7.0-9.5s): Wide shot by the brass kiosk. The couriers sprint in and skid to a stop, heads turning left and right in comic unison. Right behind them the Thief, now in white linen and sunglasses, stands casually hidden behind a raised newspaper with illegible print, briefcase by his flip-flops. They run off the wrong way; he lowers the paper with a small smile.

SCENE 5 (9.5-12.5s): Medium low angle on the Thief as he raises [PRODUCT] high overhead and releases one long spritz. The camera tilts up with the fine mist in [PRODUCT COLOR] toward the vaulted ceiling and arched windows; the mist spreads and dissolves the ceiling into open blue sky. Without a cut, the camera tilts back down onto a bright beach where the two couriers now stand in graphic t-shirts and red and blue swim shorts, scanning the horizon; Courier A lifts binoculars.

SCENE 6 (12.5-15.0s): Binocular point of view with a black twin-circle matte: the Thief reclines on the deck of a white yacht in his white linen, briefcase beside him, giving a lazy wave with [PRODUCT] in hand. Fast push through the matte into an extreme close-up of [PRODUCT] held between his fingers against the sparkling sea, sunlight flaring through it. Brass sting, hold.

NEGATIVE: no on-screen text, no subtitles, no credits, no readable newspaper or signage, no added logos, no real landmark names, no weapons, no violence, no extra products, no face or hair changes between shots, no warped hands, no deformed packaging, no flicker in the mist transition.""",
    products=[
        ("Maison Solène Riviera Azure Eau de Parfum", "Fresh aquatic citrus fragrance with bergamot, sea salt and cypress. Faceted aqua-blue glass bottle with a gold label, 50 ml."),
        ("Atelier Noir Midnight Amber Eau de Parfum", "Warm amber, vanilla and smoked oud evening scent. Squared deep-amber glass bottle with a black cap, 50 ml."),
        ("Verde Lume Fig & Vetiver Eau de Toilette", "Green fig leaf, vetiver and white musk daytime scent. Emerald-green ribbed glass bottle with a brushed silver cap, 100 ml."),
        ("Rosa Cielo Peony Blush Eau de Parfum", "Soft floral with peony, lychee and pink pepper. Rounded blush-pink glass bottle with a rose-gold collar, 50 ml."),
        ("Oro Sol Neroli Sun Hair & Body Mist", "Light neroli, orange blossom and coconut water mist for hair and body. Tall golden-yellow gradient bottle with a white atomizer, 150 ml."),
    ],
)

rows, summary = [], {}
for key, t in T.items():
    p = t["prompt"].strip()
    assert p.count("\nSCENE ") == 6, key
    summary[key] = dict(template=t["name"], industry=t["industry"], sha256_12=hashlib.sha256(p.encode()).hexdigest()[:12])
    with open(f"{key}.template_prompt.txt", "w") as f:
        f.write(p + "\n")
    for name, desc in t["products"]:
        rows.append({"product_name": name, "product_description": desc, "product_region": "English",
                     "template name": t["name"], "template description": t["description"],
                     "industry": t["industry"], "template_prompt": p})
json.dump(rows, open("rows.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(summary, indent=1), len(rows))
