"""
car_library.py -- 60+ cinematic luxury car image prompts + 10+ Veo motion prompts.

Organized into 4 visual categories (15 prompts each) plus motion descriptions
for Veo 3.1 image-to-video generation. All prompts target a dark, cinematic,
luxury editorial aesthetic with no people and no visible brand logos.

Each prompt dict:
    {"car_model": str, "category": str, "prompt": str}
"""

from typing import Final

# ---------------------------------------------------------------------------
# Category 1 -- Rain / Night City (15 prompts)
# ---------------------------------------------------------------------------

RAIN_NIGHT_PROMPTS: Final[list[dict[str, str]]] = [
    {
        "car_model": "Lamborghini Urus Performante",
        "category": "rain_night",
        "prompt": (
            "Matte carbon black high-performance luxury SUV parked on a rain-soaked "
            "six-lane highway at 2 AM, neon billboard reflections rippling across "
            "wet asphalt in streaks of magenta and electric blue, puddles catching "
            "dual headlight beams and scattering them into soft halos, ultra-shallow "
            "depth of field f/1.2 with creamy bokeh swallowing distant skyscrapers, "
            "anamorphic lens flare stretching horizontally from a lone streetlamp, "
            "4K cinematography on ARRI Alexa sensor, luxury automotive editorial, "
            "dark atmospheric mood, exhaust vapor curling visibly in cold humid air, "
            "empty highway stretching into blackness, cinematic color grade heavy "
            "on teal shadows and warm amber highlights, rain droplets frozen mid-air "
            "by high shutter speed, low three-quarter front angle emphasizing "
            "aggressive fender lines and matte finish"
        ),
    },
    {
        "car_model": "Ferrari SF90 Stradale",
        "category": "rain_night",
        "prompt": (
            "Midnight black hybrid supercar silhouette visible through a curtain of "
            "heavy rain on a narrow Tokyo backstreet, red tail-light glow bleeding "
            "into wet cobblestone reflections, vending machines casting cyan and "
            "amber rectangles across the car's sculpted side profile, ultra-wide "
            "24mm lens perspective exaggerating depth and converging alley walls, "
            "shallow depth of field f/1.4 isolating the vehicle from cluttered "
            "background signage, fine rain mist catching backlight to create a "
            "luminous atmospheric haze, cinematic film grain reminiscent of 35mm "
            "Kodak Vision3 500T, dark editorial luxury aesthetic, no visible badges, "
            "moody color grade pushing deep teals in shadows and desaturated reds "
            "in highlights, puddle reflections creating a perfect mirror of the "
            "car's undercarriage lighting, the entire frame dripping with nocturnal "
            "tension and understated opulence"
        ),
    },
    {
        "car_model": "Rolls Royce Black Badge Ghost",
        "category": "rain_night",
        "prompt": (
            "Imposing dark chrome luxury sedan gliding through a rain-drenched "
            "London bridge at night, Thames river reflections shimmering below, "
            "long exposure light trails from passing traffic streaking orange and "
            "white behind the stationary car, Gothic architecture looming in soft "
            "focus background, 85mm portrait lens f/1.8 compressing perspective "
            "and isolating the vehicle in a pocket of sharp detail, water beading "
            "on obsidian paint creating thousands of tiny specular highlights, "
            "overhead Victorian lampposts casting pools of warm tungsten light "
            "against the blue-hour ambient, cinematic 2.39:1 widescreen framing, "
            "dark luxury editorial tone, muted color palette of charcoal navy "
            "and burnished gold, subtle fog rolling off the river adding depth "
            "layers, rain streaks visible as silver threads against dark sky, "
            "absolute stillness of the car contrasting with environmental motion"
        ),
    },
    {
        "car_model": "Mercedes-AMG GT Black Series",
        "category": "rain_night",
        "prompt": (
            "Sinister wide-body coupe crouching low in an empty rain-slicked "
            "underground tunnel, overhead sodium vapor lights creating harsh "
            "downward pools of orange-amber illumination alternating with deep "
            "shadow bands, the car's matte graphite finish absorbing light while "
            "carbon fiber aero elements catch sharp specular edges, 35mm lens "
            "f/2.0 with slight Dutch angle adding tension, water streaming down "
            "tunnel walls in glossy sheets reflecting the car's haunting silhouette, "
            "exhaust heat shimmer visible behind the quad tailpipes distorting "
            "the background geometry, tyre spray frozen in crystalline detail, "
            "cinematic grade leaning into cold steel blues and burnt sienna "
            "accent tones, Blade Runner-inspired atmosphere, photorealistic 4K "
            "render quality, no visible emblems, abstract sculptural treatment "
            "of aggressive aerodynamic surfaces"
        ),
    },
    {
        "car_model": "Bugatti Chiron Pur Sport",
        "category": "rain_night",
        "prompt": (
            "Hypercar with exposed carbon weave bodywork parked beneath a "
            "flickering neon hotel sign in a desolate rain-soaked Monaco side "
            "street, the word-sign casting alternating pink and white light across "
            "the car's horseshoe grille area, rain pouring in heavy vertical "
            "sheets caught by a powerful key light from camera-left, 50mm lens "
            "f/1.4 rendering the background into a constellation of colorful "
            "bokeh orbs from distant harbor lights, standing water on asphalt "
            "creating a near-perfect reflection of the car's low aggressive stance, "
            "cinematic anamorphic horizontal flare crossing the mid-frame, color "
            "graded with crushed blacks lifted slightly to reveal shadow detail "
            "in a filmic matte finish, cool desaturated skin with selective warmth "
            "only in the neon reflections, 4K IMAX-quality sharpness, dark "
            "editorial luxury mood, no brand markings visible, sculptural "
            "automotive art piece"
        ),
    },
    {
        "car_model": "McLaren 765LT",
        "category": "rain_night",
        "prompt": (
            "Stealth-grey long-tail supercar perched at the edge of a rain-slick "
            "rooftop parking structure overlooking a sprawling cyberpunk cityscape "
            "at 3 AM, city lights creating a sea of warm bokeh dots through 135mm "
            "telephoto compression f/2.0, rain streaking diagonally across the "
            "frame driven by rooftop wind, the car's active rear wing catching "
            "an updraft of mist, dihedral doors slightly ajar revealing amber "
            "interior accent lighting, reflections of the city's neon grid playing "
            "across every wet panel and curved surface, cinematic darkness with "
            "selective rim-light picking out the car's silhouette edges in cool "
            "blue, color palette restricted to gunmetal, electric blue, and muted "
            "amber, fine grain texture adding analog warmth to a hyper-modern "
            "subject, 4K editorial automotive photography, dark atmospheric mood, "
            "abstract treatment of aerodynamic sculpture"
        ),
    },
    {
        "car_model": "Porsche 911 GT3 RS",
        "category": "rain_night",
        "prompt": (
            "Track-focused coupe with massive rear wing standing motionless on a "
            "rain-hammered Seoul expressway overpass, the city's LED billboard "
            "canyon visible in the background as a blur of white and magenta light, "
            "overhead highway lamps casting sharp downward cones through falling "
            "rain, 40mm lens f/1.8 capturing the car in tack-sharp detail while "
            "the background dissolves into luminous haze, water cascading off the "
            "swan-neck wing supports in thin silver streams, matte slate finish "
            "contrasting with gloss-black wheel centers reflecting light like "
            "obsidian mirrors, exhaust condensation hovering at bumper height, "
            "cinematic teal-and-orange split-tone grade, rain droplets on the "
            "lens element adding organic texture to the foreground, moody dark "
            "editorial luxury feel, shallow puddles with micro-ripples from "
            "fresh raindrops, 4K photorealistic quality, no logos, pure form "
            "and atmosphere"
        ),
    },
    {
        "car_model": "Aston Martin DBS Superleggera",
        "category": "rain_night",
        "prompt": (
            "Grand touring coupe in midnight sapphire paint stopped at a deserted "
            "rain-soaked intersection in central Shanghai, towering glass skyscrapers "
            "reflecting thousands of interior office lights that scatter across wet "
            "tarmac like fallen stars, traffic signal cycling through red casting a "
            "blood-crimson wash over the car's hood and windshield, 28mm wide-angle "
            "lens f/2.0 capturing both the car and the vertiginous urban canyon, "
            "shallow depth of field softening the buildings into luminous columns, "
            "rain mist caught in the traffic light beam creating visible shafts of "
            "colored light, the car's voluptuous fender curves catching rim light "
            "from a nearby shop window, cinematic grade with deep blacks and "
            "selective color pop on the red signal reflection, atmospheric "
            "tension of emptiness in a normally crowded intersection, 4K ARRI-style "
            "rendering, no visible badging, dark editorial luxury automotive art"
        ),
    },
    {
        "car_model": "Bentley Continental GT Speed",
        "category": "rain_night",
        "prompt": (
            "Muscular grand tourer in onyx black paint idling on a rain-drenched "
            "cobblestone courtyard of a Gothic European cathedral at midnight, "
            "ancient stone arches framing the shot and creating leading lines toward "
            "the vehicle, gargoyle silhouettes barely visible overhead, 70mm lens "
            "f/1.8 with razor-thin focus plane on the car's aggressive front quarter, "
            "rain streaming down the cathedral's stone walls creating glossy dark "
            "textures, headlights illuminating falling rain as thousands of silver "
            "needles against absolute darkness, warm cabin glow escaping through "
            "tinted windows suggesting opulent interior, puddle reflection doubling "
            "the car's mass and presence, color graded with deep ecclesiastical "
            "purples in the shadows and cold silver in the highlights, 4K cinematic "
            "quality, smoke or mist settling at ground level around the tyres, "
            "dark luxury editorial mood, no badges visible, timeless elegance "
            "meeting modern performance sculpture"
        ),
    },
    {
        "car_model": "BMW M8 Competition",
        "category": "rain_night",
        "prompt": (
            "Frozen dark silver grand coupe slicing through a rain storm on a "
            "deserted Hong Kong harbor-front highway, Victoria Harbour's skyline "
            "forming a wall of jewel-toned bokeh behind the car through 100mm "
            "telephoto lens f/2.0, tyre spray fanning out behind the rear wheels "
            "in a frozen crystalline arc, road surface acting as a liquid mirror "
            "reflecting the car's underbody LED accent strip, angular kidney grille "
            "area rendered as an abstract dark void eating the light, anamorphic "
            "lens flare from a harbor searchlight cutting diagonally across frame, "
            "cinematic color grade balancing cold blue exteriors with warm amber "
            "reflections off wet paint, rain droplets on side windows showing "
            "distorted city lights within each bead, 4K editorial automotive "
            "photography, dark moody atmosphere, dynamic yet controlled energy, "
            "no visible brand markings, sculptural celebration of speed and rain"
        ),
    },
    {
        "car_model": "Lamborghini Revuelto",
        "category": "rain_night",
        "prompt": (
            "Angular hybrid supercar in matte nero nemesis finish backed against "
            "a graffiti-covered concrete wall in a rain-soaked Milan industrial "
            "district, a single overhead security light casting a harsh cone of "
            "illumination that catches rain as a curtain of silver streaks, the "
            "car's Y-shaped LED running lights piercing the darkness with cold "
            "white precision, puddles on cracked asphalt reflecting the hexagonal "
            "tail-light signature, 45mm lens f/1.6 creating dramatic subject "
            "isolation with smooth background blur, graffiti colors bleeding into "
            "wet wall reflections alongside the car's roofline, visible breath of "
            "exhaust vapor from the hybrid powertrain's thermal management, "
            "cinematic grade with extreme contrast pushing blacks to true zero "
            "while preserving metallic highlight detail, rain mist softening "
            "hard edges into a dreamlike quality, 4K resolution with fine film "
            "grain overlay, dark editorial luxury tone, no logos, pure automotive "
            "sculpture in an urban night canvas"
        ),
    },
    {
        "car_model": "Ferrari 296 GTB",
        "category": "rain_night",
        "prompt": (
            "Compact mid-engine berlinetta in liquid-dark charcoal paint parked "
            "beneath a brutalist concrete highway overpass during a torrential "
            "midnight downpour, rain waterfall cascading off the concrete edge "
            "behind the car creating a translucent curtain of water, 35mm lens "
            "f/1.8 capturing the full scene with cinematic depth, construction "
            "warning lights in the distance providing orange bokeh accents against "
            "the blue-grey monotone environment, standing water on the ground "
            "creating a mirror that extends the car's visual presence downward, "
            "the sculpted flying buttresses catching angular overhead light and "
            "creating dramatic highlight-shadow interplay, fine water mist "
            "surrounding the car like a protective atmosphere, cinematic color "
            "palette of cold concrete grey warm amber pinpoints and deep shadow "
            "blacks, 4K IMAX sensor quality, isolated automotive subject in vast "
            "brutal architectural frame, dark editorial luxury mood, no badging "
            "visible, raw industrial meets refined Italian design language"
        ),
    },
    {
        "car_model": "Porsche Taycan Turbo GT",
        "category": "rain_night",
        "prompt": (
            "Electric super sedan in frozen berry metallic dark finish gliding "
            "silently through a rain-drenched Berlin boulevard lined with bare "
            "winter trees, brake lights painting the wet road behind in a crimson "
            "gradient that fades into darkness, 65mm lens f/1.8 with shallow focus "
            "rendering tree trunks as dark vertical strokes in the background, "
            "overhead street lamps creating a rhythmic pattern of light pools on "
            "the glistening road surface, the car's flush door handles and smooth "
            "aero-optimized surfaces shedding rain in clean aerodynamic streams, "
            "small plume of atomized water trailing from the rear wheel arches, "
            "reflections on the car's roof showing inverted lamp-light pattern, "
            "cinematic color grade with desaturated greens in background and "
            "selective rich crimson in the tail-light wash, 4K photorealistic "
            "quality with subtle grain, the eerie silence of electric propulsion "
            "conveyed through the stillness of the surrounding mist, dark luxury "
            "editorial aesthetic, no visible branding, modern elegance in motion"
        ),
    },
    {
        "car_model": "McLaren Artura",
        "category": "rain_night",
        "prompt": (
            "Hybrid supercar in stealth-mode satin black finish positioned at the "
            "mouth of a rain-soaked Singapore Marina Bay tunnel, the city's iconic "
            "skyline visible as a smeared watercolor of light through the rain at "
            "the tunnel's far end, 50mm lens f/1.4 with the car razor-sharp and "
            "everything beyond dissolving into painterly bokeh, sodium tunnel "
            "lights creating alternating bands of warm amber and cool shadow across "
            "the car's aerodynamic surfaces, rainwater streaming along the tunnel "
            "floor in ribbons that reflect overhead lighting in long golden streaks, "
            "the car's butterfly doors in closed position presenting a seamless "
            "sculptural profile, fine mist from the tunnel entrance backlit into "
            "a ethereal silver haze, cinematic anamorphic format with subtle "
            "horizontal streak flares, color graded with warm tunnel tones and "
            "cool exterior rain light creating natural contrast, 4K editorial "
            "quality, dark luxury atmosphere, no visible logos, abstract "
            "automotive art"
        ),
    },
    {
        "car_model": "Aston Martin Valkyrie",
        "category": "rain_night",
        "prompt": (
            "Radical hypercar with exposed underbody aerodynamics parked on a "
            "rain-hammered pit lane of a deserted nighttime race circuit, pit "
            "wall timer displays casting green and red digital glow across the "
            "car's teardrop canopy, 28mm wide lens f/2.0 emphasizing the car's "
            "extreme low-slung proportions against the tall pit structures, rain "
            "pooling in the car's venturi tunnels and creating miniature waterfalls "
            "from the rear diffuser, grandstand floodlights in the deep background "
            "creating a stadium-glow effect through the rain, the car's organic "
            "body curves contrasting with the industrial geometry of pit equipment, "
            "cinematic color palette of racing green shadows, digital red accents, "
            "and silver rain, 4K resolution with the hyper-detailed carbon surface "
            "texture visible even in low light, rain beading on the windshield in "
            "a fractal pattern, dark editorial luxury motorsport aesthetic, no "
            "livery or branding visible, the ultimate expression of form following "
            "aerodynamic function rendered in a nocturnal rain setting"
        ),
    },
]

# ---------------------------------------------------------------------------
# Category 2 -- Golden Hour / Desert (15 prompts)
# ---------------------------------------------------------------------------

GOLDEN_HOUR_PROMPTS: Final[list[dict[str, str]]] = [
    {
        "car_model": "Lamborghini Huracan Sterrato",
        "category": "golden_hour",
        "prompt": (
            "Off-road supercar in matte desert sand finish cresting a red sand "
            "dune ridge at golden hour, the setting sun positioned directly behind "
            "the car creating a dramatic rim-light silhouette that traces every "
            "raised fender flare and roof scoop, fine sand particles suspended in "
            "the air catching sunlight as millions of golden micro-stars, 200mm "
            "telephoto lens f/2.8 compressing the dune layers into abstract "
            "undulating bands of shadow and warmth, long dramatic shadow cast "
            "forward from the car stretching across virgin sand ripples, sky "
            "gradient from deep amber at horizon through burnt sienna to dark "
            "navy at zenith, heat shimmer distortion visible at ground level, "
            "cinematic color grade emphasizing warm earth tones with rich contrast, "
            "4K photorealistic quality, tyre tracks trailing behind into infinity, "
            "dust cloud settling in slow motion, dark luxury editorial mood despite "
            "the golden light, no visible logos, solitary automotive sculpture in "
            "vast desert landscape"
        ),
    },
    {
        "car_model": "Ferrari Purosangue",
        "category": "golden_hour",
        "prompt": (
            "Four-door luxury GT in dark rosso brunello paint positioned on a "
            "cracked desert lake bed at the final moments of golden hour, warm "
            "light raking horizontally across the geometric crack patterns in "
            "the dried earth creating deep shadow lines, 85mm lens f/1.8 with "
            "the car occupying the right third of a wide composition, distant "
            "mesa formations reduced to soft purple silhouettes in the background, "
            "the car's panoramic glass roof reflecting a sky that transitions from "
            "molten gold to deep violet, dust devils visible far behind as pale "
            "vertical wisps, the suicide rear doors hinting at their presence "
            "through subtle panel gap shadows, warm golden light wrapping around "
            "the car's muscular flanks and pooling in the sculpted side intakes, "
            "cinematic grade with filmic warmth pushed to near-sepia in highlights "
            "while shadows stay cool and structured, 4K quality with visible "
            "heat-haze texture, dark editorial tone maintained through selective "
            "shadow density, no brand marks visible"
        ),
    },
    {
        "car_model": "Rolls Royce Spectre",
        "category": "golden_hour",
        "prompt": (
            "Ultra-luxury electric coupe in dark amethyst paint travelling a "
            "straight desert highway that vanishes into a golden-hour horizon "
            "point, saguaro cactus silhouettes flanking the road in rhythmic "
            "intervals, 135mm telephoto f/2.0 compressing the perspective so "
            "the road and car seem to merge with the setting sun, the Spirit "
            "of Ecstasy hood ornament removed leaving a clean sculptural nose "
            "catching warm directional light, long shadows stretching from each "
            "cactus across the road creating a natural leading-line pattern, "
            "the sky a gradient masterpiece from molten copper through rose to "
            "deep indigo, starlight headlamp pattern reflecting golden hour "
            "tones, fine desert dust hazing the distant background into soft "
            "atmospheric layers, cinematic color grade with rich amber midtones "
            "and deep plum shadows, 4K IMAX-quality detail in the paint's "
            "metallic flake catching directional light at thousands of angles, "
            "dark editorial luxury mood, solitude and opulence fused, no "
            "visible branding"
        ),
    },
    {
        "car_model": "Mercedes-AMG One",
        "category": "golden_hour",
        "prompt": (
            "Formula-One-derived hypercar in silver-dark titanium finish parked "
            "at the edge of a canyon overlook during golden hour, the vast "
            "desert canyon system stretching into warm atmospheric haze below, "
            "50mm lens f/2.0 balancing car detail with environmental grandeur, "
            "T-top engine intake visible above the roofline catching the last "
            "horizontal sun rays as a bright metallic highlight, canyon rock "
            "faces lit in bands of amber and deep terracotta shadow, the car's "
            "active aero surfaces in deployed position casting complex geometric "
            "shadows on the ground, fine dust motes floating in the warm light "
            "between camera and subject, sky showing early stars in the east "
            "while the west still blazes gold, cinematic color grade with warm "
            "highlights and cool purple-blue shadow fill, 4K resolution capturing "
            "every carbon fiber weave pattern, dark luxury automotive editorial, "
            "the car as a technological altar piece against ancient geological "
            "time, no visible brand markings, pure mechanical artistry"
        ),
    },
    {
        "car_model": "Bugatti Mistral",
        "category": "golden_hour",
        "prompt": (
            "Open-top W16 roadster in deep midnight blue paint on a coastal "
            "desert cliff road at golden hour, Pacific Ocean visible as a "
            "burnished copper expanse filling the left half of the frame, "
            "85mm lens f/1.8 with selective focus on the car's sculptural "
            "rear haunches and horseshoe-shaped engine cover vents, golden "
            "light streaming through the open cockpit and illuminating the "
            "interior stitching, cliff-face rock formations in warm ochre and "
            "sienna flanking the narrow road, ocean spray mist catching low "
            "sunlight far below as a golden atmospheric band, the car's "
            "complex surface curvature acting as a funhouse mirror for the "
            "sunset gradients creating flowing color reflections across every "
            "panel, cinematic widescreen framing with the horizon at lower "
            "third, color grade rich in amber and teal ocean tones with deep "
            "structural blacks in the car's shadow side, 4K photorealistic "
            "quality, dark editorial luxury feel, no logos, the last W16 "
            "as a sunset monument"
        ),
    },
    {
        "car_model": "Porsche 918 Spyder",
        "category": "golden_hour",
        "prompt": (
            "Hybrid hypercar in liquid metal silver-grey parked on a red dirt "
            "airstrip in the Mojave desert during the final five minutes of "
            "golden hour, abandoned aircraft hangar ruins visible as dark "
            "skeletal structures in the background, 40mm lens f/2.0 capturing "
            "the car low and wide with the hangar ruins providing scale, "
            "the active rear wing extended and edge-lit by the sinking sun "
            "creating a razor-thin line of golden light along its trailing "
            "edge, red dust settled on the lower body panels adding texture "
            "and narrative, Joshua trees dotting the background as dark "
            "silhouette sentinels, car's paint reflecting the entire warm "
            "color spectrum of the sky from its curved surfaces, tyre marks "
            "in red dirt leading to the car's position telling a story of "
            "arrival, cinematic grade with split warm-cool toning, 4K detail "
            "visible in surface dust particles, dark editorial luxury despite "
            "the wilderness setting, no brand identification, mechanical "
            "beauty in desolate landscape"
        ),
    },
    {
        "car_model": "Bentley Batur",
        "category": "golden_hour",
        "prompt": (
            "Hand-built grand touring coupe in dark burnt umber metallic paint "
            "positioned on an endless straight desert road in Namibia, the "
            "road surface shimmering with heat mirages that merge with the "
            "distant golden-hour horizon, 100mm lens f/2.8 compressing the "
            "infinite road into a narrow band converging behind the car, "
            "flat-topped acacia tree silhouettes dotting the ochre landscape "
            "at intervals, the car's sweeping fender line catching horizontal "
            "light and creating a gleaming highlight that runs the full body "
            "length, Namibian sand dunes visible as soft golden mountains in "
            "the far background, fine sand particles carried on thermal wind "
            "creating a low ground-level haze, the dark paint appearing to "
            "shift between brown and deep burgundy as the surface angle "
            "changes relative to the sun, cinematic color grade with rich "
            "earth tones and selective desaturation in the sky, 4K resolution, "
            "dark editorial luxury aesthetic, isolation and exclusivity, no "
            "visible branding"
        ),
    },
    {
        "car_model": "Ferrari 812 Competizione",
        "category": "golden_hour",
        "prompt": (
            "Limited-edition V12 berlinetta in dark grigio silverstone paint "
            "on a winding mountain desert road carved through red sandstone, "
            "golden hour light illuminating only the highest rock faces while "
            "the road sits in deep blue shadow, 70mm lens f/2.0 with the car "
            "positioned at a curve apex with rock walls rising on both sides, "
            "the car's vented rear fenders and aero-blade side panels casting "
            "precise geometric shadows on the asphalt, red rock dust on the "
            "road edges providing natural color accent, visible heat distortion "
            "rising from the car's central exhaust exit, the sky visible only "
            "as a narrow strip of molten gold between canyon walls, subtle "
            "orange bounce-light from sunlit rock faces filling the car's "
            "shadow areas with warm ambient illumination, cinematic grade "
            "balancing the warm rock tones with cool shadow areas, 4K quality "
            "capturing the metallic paint sparkle in the directional light, "
            "dark editorial luxury motorsport tone, no logos visible, V12 "
            "presence in a geological cathedral"
        ),
    },
    {
        "car_model": "McLaren Solus GT",
        "category": "golden_hour",
        "prompt": (
            "Single-seat track hypercar in gloss carbon black finish on a "
            "salt flat at golden hour, the perfectly flat white surface "
            "reflecting the amber sky and creating an infinite mirror effect, "
            "85mm lens f/2.0 with the car centered and its reflection "
            "extending symmetrically below, the enclosed cockpit canopy "
            "acting as a golden fishbowl reflecting the entire sunset "
            "spectrum, no features on the horizon in any direction creating "
            "a surreal minimalist composition, the car's extreme ground-effect "
            "bodywork hovering just above the reflective salt surface, fine "
            "salt crystal texture visible in the foreground catching light "
            "as sparkle points, long shadow stretching perfectly straight "
            "behind the car, cinematic color grade with warm golden tones "
            "dominating but deep cool blacks in the car's body preventing "
            "the image from feeling bright, 4K resolution with hyperreal "
            "detail, dark editorial tone despite golden light, no visible "
            "branding, existential automotive solitude"
        ),
    },
    {
        "car_model": "Aston Martin DB12",
        "category": "golden_hour",
        "prompt": (
            "Grand tourer in dark bronze metallic paint crossing a single-lane "
            "desert bridge over a deep dry canyon at golden hour, canyon walls "
            "stratified in layers of red ochre sienna and pale limestone, "
            "50mm lens f/2.0 shooting from a slightly elevated angle showing "
            "both the car and the canyon depth, the bridge's iron railings "
            "casting rhythmic shadow bars across the car's hood and roof, "
            "golden light entering the canyon at a steep angle and illuminating "
            "only the far wall in a dramatic theatrical wash, the car's dark "
            "bronze paint shifting to deep copper in the direct light, dust "
            "kicked up from the bridge surface creating a thin golden wake "
            "behind the car, sparse desert vegetation on canyon rim as dark "
            "texture elements, cinematic color grade emphasizing the natural "
            "warm-cool contrast between sunlit and shadowed rock, 4K quality, "
            "dark luxury editorial mood, the car as a moving jewel crossing "
            "ancient terrain, no visible brand marks, adventure meets "
            "refinement"
        ),
    },
    {
        "car_model": "BMW XM Label Red",
        "category": "golden_hour",
        "prompt": (
            "High-performance luxury SUV in dark sapphire black paint on a "
            "raised desert plateau overlooking endless sand dunes at golden "
            "hour, the dune field stretching to the horizon as repeating "
            "waves of amber light and cool shadow, 135mm telephoto f/2.8 "
            "flattening the dune layers into an abstract pattern, the car's "
            "split headlight design catching golden light in its upper "
            "daytime running element, angular bodywork creating bold geometric "
            "shadows on the plateau surface, fine sand accumulation around "
            "the tyres suggesting the car has been stationary observing the "
            "sunset, a single contrail in the darkening sky above adding a "
            "subtle dynamic element, the car's illuminated grille surround "
            "beginning to glow as ambient light fades, cinematic color grade "
            "with burnt amber highlights and deep navy shadows, 4K resolution "
            "with visible sand grain texture, dark luxury editorial, "
            "commanding presence against vast emptiness, no brand logos "
            "visible, dominance in solitude"
        ),
    },
    {
        "car_model": "Lamborghini Sian",
        "category": "golden_hour",
        "prompt": (
            "Limited hybrid supercar in dark verde gea metallic parked at the "
            "terminus of a desert road that ends abruptly at a cliff face, "
            "golden hour sunlight washing horizontally across the car and "
            "cliff creating extreme contrast between the lit and shadow sides, "
            "35mm lens f/2.0 with the cliff providing dramatic vertical "
            "framing on the right, desert stretching flat to the golden "
            "horizon on the left, the Y-shaped headlight elements glowing "
            "faintly as sensors activate in diminishing light, hexagonal "
            "design language of the bodywork creating complex shadow patterns "
            "under directional lighting, red desert sand accumulated in "
            "panel gaps and wheel wells adding gritty texture, heat "
            "distortion rising from the hood where dark paint has absorbed "
            "hours of desert sun, cinematic grade with warm metallic green "
            "tones and complementary warm amber environment, 4K photorealistic "
            "quality, dark editorial luxury aesthetic, no visible branding, "
            "futuristic meets primordial landscape"
        ),
    },
    {
        "car_model": "Pagani Utopia",
        "category": "golden_hour",
        "prompt": (
            "Artisanal Italian hypercar in dark exposed carbon and dark blue "
            "tinted clearcoat on a hilltop vineyard road in Tuscany at golden "
            "hour, rows of grapevines receding in perspective down the hillside "
            "creating natural leading lines in warm amber and green, 85mm lens "
            "f/1.8 with shallow focus blurring the vineyard into a textured "
            "golden carpet, the car's quad exhaust tips in titanium blue "
            "catching the last sun rays, intricate wheel designs throwing "
            "complex spoke shadows on the road surface, Tuscan stone farmhouse "
            "visible as a distant warm blur, the car's curved windshield "
            "reflecting the golden sky as a bright sculptural element, light "
            "falling through the car's open-spoke wheels creating golden "
            "patterns on the asphalt, cinematic color grade with Italian "
            "warmth, amber gold and olive green, 4K resolution revealing "
            "the carbon fiber weave through the tinted clearcoat, dark "
            "editorial luxury, no logos, handcrafted art in pastoral paradise"
        ),
    },
    {
        "car_model": "Koenigsegg Jesko Absolut",
        "category": "golden_hour",
        "prompt": (
            "Speed-record-targeting hypercar in clear carbon dark tint finish "
            "on a straight segment of desert highway stretching to a vanishing "
            "point at the golden-hour sun, the road's center line creating a "
            "powerful perspective guide, 200mm telephoto f/2.8 flattening the "
            "car against the compressed background, active aero wrap-around "
            "windshield reflecting the entire sky gradient as a golden dome, "
            "heat mirages on the road making the distant surface appear to "
            "ripple like water, the car's radical rear fin in sharp silhouette "
            "against the bright horizon, sparse desert scrub casting long "
            "thin shadows across the road from both sides, golden light "
            "entering the twin side windows and illuminating the minimal "
            "cockpit, dust trail settling behind suggesting recent arrival "
            "at absurd speed, cinematic color grade with compressed dynamic "
            "range keeping detail in both the bright sky and dark vehicle, "
            "4K quality, dark editorial luxury, no branding, built for one "
            "purpose captured in one moment"
        ),
    },
    {
        "car_model": "Mercedes-Maybach S-Class",
        "category": "golden_hour",
        "prompt": (
            "Ultra-luxury limousine in obsidian black over dark ruby two-tone "
            "paint parked before an ancient desert oasis with date palms at "
            "golden hour, the oasis pool reflecting the amber sky and creating "
            "a warm mirror behind the car, 70mm lens f/2.0 balancing the car's "
            "imposing length with the intimate oasis setting, palm fronds "
            "casting feathered shadow patterns across the car's roof and hood, "
            "the chrome division line between the two paint tones catching "
            "sunlight as a continuous golden highlight, water reflections "
            "playing across the car's lower panels in rippling light patterns, "
            "the rear privacy glass appearing as a deep black void contrasting "
            "with the warm environment, fine sand texture on the ground around "
            "the car catching golden light, a single hawk silhouette in the "
            "amber sky adding narrative depth, cinematic grade with opulent "
            "warmth balanced by the car's dark gravitas, 4K resolution, dark "
            "luxury editorial, wealth and timelessness, no visible marques"
        ),
    },
]

# ---------------------------------------------------------------------------
# Category 3 -- Underground / Parking (15 prompts)
# ---------------------------------------------------------------------------

UNDERGROUND_PROMPTS: Final[list[dict[str, str]]] = [
    {
        "car_model": "Ferrari F80",
        "category": "underground",
        "prompt": (
            "Next-generation supercar in matte nero opaco finish isolated under "
            "a single overhead industrial pendant light in a vast empty concrete "
            "parking structure, the light creating a perfect cone of illumination "
            "that ends in a sharp circle on the polished concrete floor around "
            "the car, 50mm lens f/1.4 with the car tack-sharp and the surrounding "
            "darkness absolute, concrete pillars barely visible as faint vertical "
            "lines receding into blackness, the car's aggressive front splitter "
            "casting a razor-thin shadow line, overhead light catching the roof "
            "surface as a bright specular streak while the sides fall into rich "
            "shadow, floor reflection creating a subtle ghost image of the car's "
            "underbody, dust motes visible in the light cone adding atmosphere "
            "and scale, cinematic color grade with neutral grey concrete and "
            "selective warm tone in the pendant light's tungsten filament, 4K "
            "resolution with visible concrete aggregate texture, dark editorial "
            "luxury, museum-like isolation of a mechanical masterpiece, no "
            "visible badging, spotlight drama"
        ),
    },
    {
        "car_model": "Lamborghini Countach LPI 800-4",
        "category": "underground",
        "prompt": (
            "Retro-futuristic reborn supercar in dark verde medio paint in "
            "a multi-story brutalist parking garage, positioned on the top "
            "open-air level with raw concrete ceiling beams creating a grid "
            "pattern overhead, fluorescent tube lights providing harsh "
            "blue-white illumination that flattens across the car's angular "
            "scissor-door surfaces, 35mm lens f/2.0 shooting from a low "
            "angle making the car tower against the concrete ceiling, deep "
            "parking ramp visible descending into darkness behind the car, "
            "oil stains and tyre marks on the concrete floor adding grunge "
            "texture, the car's side strakes and air intakes creating complex "
            "shadow geometry under the directional overhead light, a single "
            "red fire extinguisher on a distant pillar providing the only "
            "warm color accent in the cold environment, cinematic grade with "
            "cold blue-grey dominant tones and selective green pop in the "
            "car's paint, 4K quality, dark editorial luxury, angular icon "
            "in angular architecture, no brand marks visible, brutalism "
            "meets automotive futurism"
        ),
    },
    {
        "car_model": "Porsche 911 GT2 RS",
        "category": "underground",
        "prompt": (
            "Track-weapon coupe in weissach-package matte dark grey with "
            "exposed carbon hood sitting in an underground service tunnel, "
            "strip LED work lights mounted on the raw concrete walls casting "
            "long horizontal light that rakes across the car's surface "
            "emphasizing every vent duct and aero element, 45mm lens f/1.8 "
            "positioned at hood height shooting down the tunnel with the "
            "car occupying the center, utility pipes and conduits running "
            "along the ceiling adding industrial texture, the car's massive "
            "rear wing visible in the side mirror reflection, puddles of "
            "leaked water on the tunnel floor creating isolated reflective "
            "patches that catch the LED strips as bright white lines, the "
            "car's carbon ceramic brake rotors visible through forged wheels "
            "catching light on their drilled surfaces, cinematic color grade "
            "with cold industrial grey and selective warm tone in the car's "
            "amber side marker lights, 4K resolution, dark editorial luxury, "
            "purpose-built machine in purpose-built infrastructure, no "
            "logos visible, functional brutality"
        ),
    },
    {
        "car_model": "McLaren P1",
        "category": "underground",
        "prompt": (
            "Hybrid hypercar in dark stealth satin finish parked in an "
            "abandoned underground loading dock, a single failing fluorescent "
            "tube flickering overhead casting intermittent blue-white light "
            "that creates a strobe-like frozen moment, 40mm lens f/1.6 "
            "capturing the car from a three-quarter rear angle showing the "
            "massive active wing and dual exhaust nacelles, loading dock "
            "roller shutter half-open in the background letting a sliver "
            "of exterior light create a bright horizontal line at ground "
            "level, the car's hybrid battery glow visible as a faint blue "
            "ring through the rear glass, industrial chains hanging from "
            "ceiling hooks framing the composition edges, cracked concrete "
            "floor with sprouting weeds in the cracks adding abandoned "
            "texture, cinematic color grade heavy on teal fluorescent "
            "tones with warm orange only in the exterior light leak, 4K "
            "quality with high dynamic range preserving detail in both the "
            "bright light strip and deep dock shadows, dark editorial "
            "luxury, alien machinery in forgotten human space, no visible "
            "branding, tension and dormant power"
        ),
    },
    {
        "car_model": "Bugatti Bolide",
        "category": "underground",
        "prompt": (
            "Extreme lightweight track hypercar in bare dark carbon fiber "
            "finish centered in a clean white underground gallery space "
            "with museum-grade recessed ceiling spotlights illuminating it "
            "from directly above, the carbon weave pattern visible across "
            "every surface catching light at different angles to create "
            "shifting light-dark bands, 85mm lens f/2.0 shooting from "
            "eye level to emphasize the car's impossibly low height, white "
            "gallery walls providing clean negative space that makes the "
            "dark car appear to float, polished white epoxy floor reflecting "
            "the car's underbody and the overhead lights as soft glowing "
            "circles, the car's X-shaped tail light signature providing "
            "the only color as a faint red accent, air intake snorkel above "
            "the roof catching overhead light as a bright metallic ridge, "
            "cinematic color grade with high contrast between the pure white "
            "space and the dark carbon subject, 4K resolution showing "
            "individual carbon fiber threads, dark editorial luxury, "
            "automotive art on a gallery pedestal, no branding, pure form"
        ),
    },
    {
        "car_model": "Aston Martin Valhalla",
        "category": "underground",
        "prompt": (
            "Mid-engine hypercar in dark satin bronze on the lowest level "
            "of a spiral parking ramp, the concrete helix visible above "
            "as a spiraling ribbon of fluorescent light receding upward, "
            "28mm wide lens f/2.0 from a low front angle capturing the "
            "spiral architecture as dramatic framing, the car's active "
            "front aero elements deployed with headlights providing the "
            "primary illumination in the lowest level's near-darkness, "
            "headlight beams hitting the curved concrete wall and bouncing "
            "warm reflected light back onto the car's front quarter, tyre "
            "marks from years of parking ramp traffic creating curved dark "
            "lines on the concrete that echo the spiral architecture, "
            "exposed rebar on a damaged ceiling section adding raw "
            "industrial texture, the car's butterfly doors creating "
            "dramatic triangular shadows when caught by the headlights, "
            "cinematic color grade with spiral fluorescent lights as cool "
            "blue accent and car headlights as warm amber primary, 4K "
            "quality, dark editorial luxury, descent into an automotive "
            "underworld, no logos visible, architecture of darkness"
        ),
    },
    {
        "car_model": "Mercedes-AMG Project One",
        "category": "underground",
        "prompt": (
            "F1-powered hypercar in dark silver-blue paint in a private "
            "underground garage with polished black granite floor, "
            "recessed linear LED strips in the ceiling creating parallel "
            "lines of cool white light that reflect in the floor as "
            "infinity-mirror stripes, 50mm lens f/1.8 capturing the "
            "car in profile to show its F1-derived silhouette against "
            "the minimal luxury garage, a single piece of abstract metal "
            "sculpture on a pedestal in the background establishing the "
            "space as a collector's vault, the car's central dorsal fin "
            "catching the linear ceiling lights as a bright stripe running "
            "nose to tail, dark granite reflecting the car's underbody "
            "glow in soft detail, temperature-controlled air visible as "
            "a faint haze near the air handling duct, the car's complex "
            "aero surfaces in sharp focus revealing their sculptural depth, "
            "cinematic grade with cool premium tones and selective metallic "
            "highlights, 4K resolution, dark editorial luxury, the most "
            "exclusive automotive space imaginable, no brand identification, "
            "vault-like sanctity"
        ),
    },
    {
        "car_model": "BMW M4 CSL",
        "category": "underground",
        "prompt": (
            "Lightweight track coupe in frozen dark grey with red roll cage "
            "visible through rear window sitting in a dim underground "
            "workshop, single adjustable work lamp on a tripod aimed at "
            "the car's front end creating theatrical spotlight drama, "
            "45mm lens f/1.8 with shallow depth of field isolating the "
            "car from the tool-laden background, metal workshop benches "
            "with pneumatic tools and carbon fiber panels suggesting a "
            "race preparation environment, the car's hood vents in carbon "
            "fiber catching the work lamp as bright specular points against "
            "the matte grey body, concrete floor with a thin film of "
            "workshop dust that the car's tyre edges have disturbed, "
            "overhead chain hoist silhouette adding industrial ceiling "
            "detail, a single monitor on the workbench showing telemetry "
            "data casting blue screen-glow on the wall behind, cinematic "
            "color grade with warm workshop lamp and cool monitor glow "
            "creating dual-temperature lighting, 4K quality, dark editorial "
            "luxury motorsport, race preparation intimacy, no visible "
            "branding, mechanician's private theater"
        ),
    },
    {
        "car_model": "Koenigsegg Gemera",
        "category": "underground",
        "prompt": (
            "Four-seat mega-GT in dark tinted carbon with copper accents "
            "in a sleek private elevator car-lift platform descending into "
            "an underground garage, LED strip lighting on the elevator "
            "walls creating a vertical column of blue-white light around "
            "the car as it descends, 35mm lens f/2.0 shooting from below "
            "as the platform lowers, the car's synchro-helix dihedral "
            "doors in fully open position revealing the four-seat interior "
            "and creating dramatic triangular negative space, the elevator "
            "shaft walls smooth polished concrete reflecting the LED "
            "strips as soft vertical streaks, the car's amber interior "
            "lighting spilling out through the open doors and warming the "
            "cool elevator environment, visible hydraulic pistons of the "
            "lift mechanism adding industrial sculptural elements, the "
            "gap between platform and shaft wall revealing darkness below, "
            "cinematic grade with architectural LED-cool tones and selective "
            "warm interior accent, 4K resolution, dark editorial luxury, "
            "mechanical descent into automotive sanctum, no visible "
            "branding, theatrical revelation"
        ),
    },
    {
        "car_model": "Ferrari Daytona SP3",
        "category": "underground",
        "prompt": (
            "Limited-edition targa-top supercar in dark rosso magma paint "
            "parked in a concrete bunker space with raw exposed aggregate "
            "walls, three pendant industrial lights hanging at different "
            "heights creating overlapping pools of warm amber light on the "
            "car's flowing bodywork, 70mm lens f/1.8 from a high front "
            "quarter angle looking down onto the butterfly bonnet and "
            "the exposed V12 intake trumpet covers, the targa roof panel "
            "removed and stored on a display stand nearby, bunker walls "
            "with visible formwork board patterns in the concrete adding "
            "horizontal texture, the car's flowing teardrop cabin form "
            "contrasting with the rectangular brutality of the space, "
            "warm light pooling in the deep scalloped side intakes creating "
            "rich shadow gradients, thin film of concrete dust on the "
            "floor disrupted by tyre tracks, cinematic color grade with "
            "warm pendant tones and cold concrete ambient creating "
            "rich temperature contrast, 4K quality, dark editorial luxury, "
            "priceless art in concrete vault, no brand marks, pure "
            "sculptural drama"
        ),
    },
    {
        "car_model": "Porsche Carrera GT",
        "category": "underground",
        "prompt": (
            "Legendary V10 supercar in dark basalt black metallic in a "
            "dimly lit underground collector storage unit with climate "
            "control units humming on the ceiling, a single LED panel "
            "light mounted on the wall providing side-lighting that "
            "creates long shadows from every intake louver and vent, "
            "50mm lens f/1.4 with pin-sharp focus on the iconic raised "
            "engine cover and visible wooden gearshift knob through the "
            "window, neighboring covered car shapes under grey dust covers "
            "suggesting a hidden collection, the car's exposed carbon "
            "fiber side sills catching light in a woven pattern, concrete "
            "floor with painted parking bay lines adding graphic order, "
            "a vintage racing poster on the far wall barely visible in "
            "the background darkness, the car's unique roll hoop visible "
            "above the roofline catching a highlight, cinematic color "
            "grade with muted warm tones and deep shadow blacks that "
            "reveal minimal detail, 4K resolution, dark editorial luxury "
            "collector aesthetic, stored treasure, no logos visible, "
            "dormant legend in a private catacomb"
        ),
    },
    {
        "car_model": "Rolls Royce Phantom",
        "category": "underground",
        "prompt": (
            "Extended-wheelbase flagship sedan in dark diamond black paint "
            "in an art-deco underground hotel arrival lounge with marble "
            "columns and brass Art Deco sconce lighting, 28mm wide lens "
            "f/2.0 from a low angle making the car and columns appear "
            "monumental, warm brass sconce light creating elegant pools "
            "of amber on the marble walls that reflect onto the car's "
            "mirror-finish paint, black marble floor so polished the car's "
            "reflection is nearly as detailed as the car itself, ornate "
            "brass elevator doors visible in the background with indicator "
            "arrow lit in warm gold, the car's rear coach door hinged at "
            "the back slightly ajar revealing the starlight headliner "
            "glow inside, a thin red carpet strip running from the "
            "elevator to the car's door adding a color accent, cinematic "
            "color grade with warm Art Deco gold tones and the car's "
            "black mass absorbing light into a void shape, 4K quality, "
            "dark editorial luxury, old-world underground opulence, no "
            "visible branding, arrival in absolute darkness and style"
        ),
    },
    {
        "car_model": "Lamborghini Veneno",
        "category": "underground",
        "prompt": (
            "Ultra-rare angular hypercar in matte nero aldebaran finish in "
            "a raw underground service corridor with exposed utility pipes "
            "running overhead, harsh emergency lighting from a single red "
            "bulkhead lamp casting deep crimson accents across the car's "
            "extreme aerodynamic surfaces while cool ambient from distant "
            "fluorescents fills the shadows, 40mm lens f/1.8 shooting "
            "straight down the corridor with the car positioned at a "
            "dramatic angle blocking most of the passageway, steam from "
            "an overhead pipe creating a misty red-lit atmosphere behind "
            "the car, the angular bodywork cutting the light into sharp "
            "geometric fragments on walls and floor, utility corridor "
            "width barely accommodating the car's massive width adding "
            "claustrophobic tension, exposed concrete walls with moisture "
            "patches catching light as dark glossy areas, cinematic color "
            "grade with deep crimson and cold teal dueling for dominance, "
            "4K resolution, dark editorial luxury, forbidden machine in "
            "forbidden space, no visible branding, aggressive architecture "
            "meets aggressive design"
        ),
    },
    {
        "car_model": "Aston Martin Vulcan",
        "category": "underground",
        "prompt": (
            "Track-only hypercar in dark British racing green satin finish "
            "surrounded by darkness in a vast aircraft hangar converted to "
            "private storage, the car illuminated by its own ground-level "
            "LED accent strips casting upward light on the wheel arches "
            "and side sills, 85mm lens f/2.0 isolating the self-lit car "
            "as a floating jewel in perfect blackness, hangar ceiling "
            "invisible in the darkness above, polished concrete floor "
            "catching the LED underglow and spreading it as a soft "
            "colored pool beneath the car, the enormous rear diffuser "
            "and wing visible as dark silhouette elements extending above "
            "the lit body zone, a single hangar door seam in the far "
            "background letting a hairline of exterior light through, "
            "the car's complex headlight graphics providing additional "
            "forward illumination in detailed LED patterns, cinematic "
            "color grade letting the car's own lighting define all color "
            "temperature, 4K quality, dark editorial luxury, self-illuminated "
            "art in void, no visible branding, the car as its own "
            "light source"
        ),
    },
    {
        "car_model": "Bentley Bacalar",
        "category": "underground",
        "prompt": (
            "Coach-built open-top grand tourer in dark flame yellow over "
            "beluga black two-tone in a private underground climate vault "
            "with soft diffused museum-grade lighting from invisible "
            "recessed sources, 60mm lens f/2.0 from a elevated three-quarter "
            "front angle revealing the barchetta's open cockpit and the "
            "unique quilted rear deck, white-painted vault walls providing "
            "clean gallery contrast to the dark car, a glass-topped display "
            "case nearby containing a heritage clock mechanism suggesting "
            "a collector's private museum, the deep yellow accent tone "
            "catching diffused light and appearing as a rich warm band "
            "against the dominant black body, polished pale stone floor "
            "with subtle vein patterns reflecting diffused overhead light, "
            "controlled humidity visible as a very faint atmospheric haze, "
            "cinematic color grade with desaturated white environment "
            "making the car's selective yellow accent intensely saturated "
            "by comparison, 4K resolution, dark editorial luxury, bespoke "
            "art in private gallery, no visible brand marks, twelve units "
            "built for twelve collectors"
        ),
    },
]

# ---------------------------------------------------------------------------
# Category 4 -- Mountain / Coastal (15 prompts)
# ---------------------------------------------------------------------------

MOUNTAIN_COASTAL_PROMPTS: Final[list[dict[str, str]]] = [
    {
        "car_model": "Porsche 911 Turbo S",
        "category": "mountain_coastal",
        "prompt": (
            "Wide-body turbocharged coupe in dark agate grey metallic on a "
            "narrow cliffside coastal road with sheer rock wall on one side "
            "and a guardrail-free drop to the dark Mediterranean Sea on the "
            "other, overcast sky creating diffused dramatic light with no "
            "harsh shadows, 70mm lens f/2.0 capturing the car from behind "
            "mid-corner with slight motion blur on the rear wheels suggesting "
            "controlled speed, sea fog rolling up the cliff face and curling "
            "around the car's lower body, wet road surface from sea spray "
            "reflecting the grey sky, ancient stone retaining wall along the "
            "cliff edge adding texture and scale, the car's active rear wing "
            "deployed in track mode cutting through the fog, distant headland "
            "visible as a dark landmass fading into atmospheric haze, "
            "cinematic color grade with desaturated blue-grey ocean tones "
            "and selective metallic warm highlights on the car's paint, 4K "
            "resolution, dark editorial luxury, controlled aggression on "
            "a dangerous road, no visible branding, the eternal marriage "
            "of performance and landscape"
        ),
    },
    {
        "car_model": "Ferrari Roma",
        "category": "mountain_coastal",
        "prompt": (
            "Elegant front-engine grand tourer in dark grigio titanio on "
            "the Amalfi Coast road carved into a vertical limestone cliff, "
            "the Tyrrhenian Sea far below as a dark sapphire expanse "
            "disappearing into overcast horizon, 100mm telephoto lens f/2.8 "
            "compressing the switchback road layers behind the car into "
            "an abstract zigzag pattern, bougainvillea cascading over a "
            "retaining wall adding a deep magenta organic accent against "
            "grey stone and dark car, the car's clean fastback roofline "
            "in profile catching diffused overhead light as a gentle "
            "continuous highlight, old stone wall textures providing warm "
            "neutral contrast, sea mist creating layered atmospheric "
            "depth with each headland progressively more obscured, the "
            "road surface patched and worn adding character, a lone "
            "cypress tree silhouette on the cliff above providing "
            "compositional anchor, cinematic color grade with "
            "Mediterranean blue-grey and warm stone tones, 4K quality, "
            "dark editorial luxury, Italian sculpture on Italian coast, "
            "no logos, effortless elegance in dramatic geography"
        ),
    },
    {
        "car_model": "McLaren 750S",
        "category": "mountain_coastal",
        "prompt": (
            "Mid-engine supercar in dark onyx black paint ascending a "
            "Norwegian mountain pass road with dramatic hairpin bends, "
            "fjord visible far below as a dark mirror reflecting iron-grey "
            "clouds, 35mm lens f/2.0 shooting from a hillside above "
            "showing the car on the switchback with the fjord and opposite "
            "mountain wall creating a vast natural amphitheater, thin "
            "waterfalls streaming down the rock face behind the road "
            "adding vertical silver lines to the composition, low clouds "
            "drifting through the frame at the car's altitude creating "
            "ethereal obscuring elements, the car's dihedral doors "
            "reflecting the moody grey sky, moss and lichen on roadside "
            "rocks adding muted green texture, fresh snow visible on "
            "peaks above adding bright contrast points, the road's "
            "painted edge line creating a continuous serpentine guide, "
            "cinematic color grade with Nordic cool tones, slate grey "
            "muted green and silver, 4K resolution, dark editorial "
            "luxury, supercar as a dark dot in sublime Nordic scale, "
            "no visible branding, insignificance and significance"
        ),
    },
    {
        "car_model": "Lamborghini Huracan Tecnica",
        "category": "mountain_coastal",
        "prompt": (
            "Rear-wheel-drive supercar in dark grigio lynx matte finish "
            "on a volcanic black sand beach in Iceland, dark Atlantic "
            "waves crashing in the background creating white spray contrast "
            "against the black sand and dark car, 85mm lens f/1.8 with "
            "shallow focus blurring the wave action into a dramatic "
            "backdrop texture, basalt column formations visible along "
            "the beach edge adding geometric natural architecture, "
            "overcast Arctic sky providing flat diffused light that "
            "reveals every surface detail without harsh shadows, black "
            "sand sprayed up along the lower door panels suggesting "
            "the car has driven on the beach, wind-driven sand particles "
            "visible in the air as a subtle texture layer, the car's "
            "hexagonal design language echoing the basalt column geometry, "
            "mist from crashing waves drifting across the scene adding "
            "atmospheric depth, cinematic color grade with monochromatic "
            "dark palette, black grey and white only with subtle blue-teal "
            "in the wave water, 4K quality, dark editorial luxury, "
            "volcanic machine on volcanic earth, no logos visible, "
            "elemental convergence"
        ),
    },
    {
        "car_model": "Rolls Royce Cullinan Black Badge",
        "category": "mountain_coastal",
        "prompt": (
            "Blacked-out ultra-luxury SUV on a rain-swept Highland Scottish "
            "single-track road with rolling heather-covered mountains on "
            "all sides, dark loch visible in the valley below reflecting "
            "the brooding grey sky, 50mm lens f/2.0 with the car commanding "
            "the foreground while the vast Highland emptiness stretches "
            "behind, low cloud ceiling nearly touching the mountain tops "
            "creating claustrophobic atmospheric compression, rain streaks "
            "visible on the car's darkened chrome surfaces, heather in "
            "subtle dark purple providing the only color relief against "
            "grey-green landscape, ancient stone bridge barely visible "
            "in the misty middle distance, sheep track patterns on the "
            "hillside adding organic texture, the car's illuminated grille "
            "providing the only artificial light in the entirely natural "
            "scene, cinematic color grade with Scottish palette of "
            "moorland green slate grey and heather purple, 4K resolution "
            "with rain droplet detail on bodywork, dark editorial luxury, "
            "black fortress in untamed wilderness, no visible branding, "
            "sovereignty over landscape"
        ),
    },
    {
        "car_model": "Mercedes-AMG SL 63",
        "category": "mountain_coastal",
        "prompt": (
            "Performance roadster in dark obsidian black with the soft top "
            "down on a serpentine mountain road above the clouds in Madeira, "
            "a sea of white clouds filling the valley below with mountain "
            "peaks protruding as dark islands, 40mm lens f/2.0 from a "
            "slightly elevated following position showing the car entering "
            "a sweeping left bend, laurel forest flanking the road as "
            "dark dense vegetation walls, levada aqueduct channel running "
            "alongside the road with flowing water catching available "
            "light, the car's open cockpit exposing the dark leather and "
            "carbon fiber interior to the mountain air, subtle motion blur "
            "on the road surface beneath the car suggesting spirited pace, "
            "mountain peak in the background catching a break in the clouds "
            "as a dramatic spotlight effect on dark volcanic rock, cinematic "
            "color grade with deep forest green and cloud-white contrast "
            "against the black car, 4K quality with visible moisture on "
            "road surface and car bodywork from cloud proximity, dark "
            "editorial luxury, open driving above the world, no branding "
            "visible, freedom in darkness"
        ),
    },
    {
        "car_model": "Bugatti Divo",
        "category": "mountain_coastal",
        "prompt": (
            "Cornering-focused hypercar in dark exposed blue carbon on a "
            "dramatic cliffside road on the Transfagarasan Highway in "
            "Romania, Gothic mountain peaks rising steeply behind shrouded "
            "in fast-moving dark clouds, 28mm wide lens f/2.8 capturing "
            "both the car and the dramatic mountain architecture, "
            "serpentine road visible below as a thin grey ribbon against "
            "dark mountain forest, the car's massive C-shaped headlight "
            "signature illuminated and reflecting off the wet mountain "
            "road surface, altitude mist drifting through the frame "
            "partially obscuring the car's rear section, sparse alpine "
            "grass on the roadside bending in mountain wind, dark "
            "evergreen forest clothing the lower mountain slopes, ancient "
            "stone barrier posts along the road edge adding rhythmic "
            "vertical elements, cinematic color grade with Carpathian "
            "cool palette of dark green slate grey and moody blue, 4K "
            "resolution capturing water droplets on the car's hydrophobic "
            "surface beading perfectly, dark editorial luxury, mythic "
            "machine in mythic landscape, no visible branding, Transylvanian "
            "automotive drama"
        ),
    },
    {
        "car_model": "Aston Martin V12 Vantage",
        "category": "mountain_coastal",
        "prompt": (
            "Final-edition V12 sports car in dark racing green parked at "
            "the edge of a Scottish sea loch at dusk with mountains reflected "
            "in the perfectly still dark water, 135mm telephoto f/2.0 "
            "compressing the mountain backdrop and creating intimate scale "
            "between car and reflected peaks, the car's wide body stance "
            "low and aggressive against the serene still water, last blue "
            "light of dusk creating a narrow bright band at the horizon "
            "between dark mountains and darker sky, subtle northern lights "
            "beginning to appear as a faint green curtain in the upper sky "
            "adding magical light, rocky loch shore in the foreground "
            "with weathered stones providing texture, the car's headlights "
            "creating twin beams that illuminate mist rising from the "
            "warm loch surface, absolute silence and stillness implied "
            "by the mirror-like water, cinematic color grade with deep "
            "Highland green and steel blue-grey, 4K quality, dark editorial "
            "luxury, the last of an era parked at the edge of the world, "
            "no visible branding, farewell in grandeur"
        ),
    },
    {
        "car_model": "Ferrari SF90 XX Stradale",
        "category": "mountain_coastal",
        "prompt": (
            "Extreme hybrid supercar in dark nero daytona finish on a coastal "
            "road in the Lofoten Islands of Norway, dramatic jagged mountain "
            "peaks rising directly from dark Arctic water behind the car, "
            "50mm lens f/1.8 with the car in the lower third and the epic "
            "landscape filling the upper two-thirds emphasizing natural "
            "scale, characteristic Lofoten red fishing hut barely visible "
            "as a warm color dot on the distant shore, the road following "
            "the narrow land strip between mountain and sea, heavy overcast "
            "sky with a single break in clouds allowing a shaft of dramatic "
            "light to illuminate one mountain peak while others remain in "
            "shadow, the car's aggressive aero kit with fixed wing and "
            "canards silhouetted against the bright water, salt spray "
            "mist softening the air between car and mountains, cinematic "
            "color grade with Arctic blue-grey and the selective warm "
            "red accent from the distant hut, 4K resolution, dark "
            "editorial luxury, extreme machine in extreme nature, no "
            "visible logos, raw power meets raw beauty"
        ),
    },
    {
        "car_model": "BMW M5 CS",
        "category": "mountain_coastal",
        "prompt": (
            "Lightweight super sedan in dark frozen deep green metallic on "
            "the Stelvio Pass at the highest point with 48 hairpin bends "
            "visible descending below, low clouds threading through the "
            "switchbacks like grey rivers, 24mm wide lens f/2.8 capturing "
            "the vast scale of the pass with the car anchoring the "
            "foreground at the summit, morning frost on the road surface "
            "and stone barriers catching early diffused light as a subtle "
            "sparkle, the car's gold wheels providing warm accent against "
            "the predominantly cool-toned landscape, Alpine meadows in "
            "dark autumn brown flanking the road, stone memorial markers "
            "at the summit adding historical texture, the car's quad "
            "exhaust vapor visible in the cold mountain air as four "
            "distinct plumes, distant snow-capped peaks creating a "
            "serrated horizon line, cinematic color grade with Alpine "
            "palette of deep green grey stone and morning frost blue, "
            "4K quality with visible ice crystals on the road surface, "
            "dark editorial luxury, summit conquest, no visible branding, "
            "dominion over switchbacks"
        ),
    },
    {
        "car_model": "Bentley Continental GT Mulliner",
        "category": "mountain_coastal",
        "prompt": (
            "Bespoke grand tourer in dark beluga black on a dramatic "
            "corniche road on the French Riviera coast, Mediterranean "
            "Sea far below as a dark textured expanse meeting the "
            "cloud-heavy sky at an indistinct horizon, 85mm lens f/2.0 "
            "capturing the car in profile against the sea backdrop, "
            "stone balustrade of the road's edge adding classical "
            "architectural framing, parasol pine trees leaning out "
            "over the road from the hillside above casting dappled "
            "shadow patterns across the car's roof and bonnet, the "
            "car's diamond-knurled metal accents catching diffused "
            "light in subtle specular patterns, narrow road with "
            "original cobblestone edge strips adding texture, a "
            "distant villa perched on a cliff as a small warm-toned "
            "architectural element, sea haze softening the background "
            "into luminous layers, cinematic color grade with Riviera "
            "palette of Mediterranean blue warm stone and parasol "
            "pine green, 4K resolution capturing the micro-texture of "
            "the car's paint finish, dark editorial luxury, grand "
            "touring in its original habitat, no visible branding, "
            "the art of the journey"
        ),
    },
    {
        "car_model": "Porsche Cayenne Turbo GT",
        "category": "mountain_coastal",
        "prompt": (
            "High-performance luxury SUV in dark mahogany metallic on a "
            "gravel mountain pass in New Zealand's Southern Alps with "
            "snow-capped peaks and glacial valleys stretching in every "
            "direction, 35mm lens f/2.8 from a hillside position above "
            "showing the car on the exposed gravel road with the vast "
            "mountain panorama behind, tussock grass in the foreground "
            "bent by mountain wind, gravel thrown up by the tyres frozen "
            "mid-air, braided glacial river visible in the valley below "
            "as silver threads in grey rock, clouds casting moving "
            "shadow patches across the mountain flanks creating dynamic "
            "light and dark patterns, the car's aggressive stance "
            "emphasized by the slightly uneven gravel surface, roof-mounted "
            "adventure rack shadow visible on the hood, mountain air so "
            "clear that distant peaks 50km away appear sharp, cinematic "
            "color grade with New Zealand palette of tussock gold slate "
            "grey snow white and dark car, 4K quality, dark editorial "
            "luxury, wilderness capability, no visible branding, "
            "conquest beyond tarmac"
        ),
    },
    {
        "car_model": "McLaren GT",
        "category": "mountain_coastal",
        "prompt": (
            "Grand touring supercar in dark onyx finish on a ribbon of "
            "coastal road hugging the Big Sur California cliffs, the "
            "Pacific Ocean filling the frame background as a vast "
            "gunmetal-blue expanse with long-exposure-style smooth wave "
            "patterns, 100mm telephoto f/2.0 compressing the car against "
            "the ocean creating an intimate two-layer composition, "
            "iconic Bixby Bridge visible far behind as an arching grey "
            "concrete element, sea stacks and rock formations breaking "
            "through the surf as dark vertical elements, morning fog "
            "bank approaching from the sea about to envelop the lower "
            "cliffs, redwood and cypress trees on the cliff top as dark "
            "green texture, the car's elongated tail and subtle ducktail "
            "spoiler catching overhead light, coastal wildflowers on the "
            "road shoulder adding tiny warm color accents, cinematic "
            "color grade with Big Sur palette of ocean grey fog white "
            "forest green and dark automotive black, 4K resolution, "
            "dark editorial luxury, the grand touring ideal realized, "
            "no visible branding, Pacific coast mythology"
        ),
    },
    {
        "car_model": "Ferrari 12Cilindri",
        "category": "mountain_coastal",
        "prompt": (
            "Front-engine V12 GT in dark blu pozzi paint on a narrow "
            "volcanic mountain road on the island of Tenerife, Mount "
            "Teide's volcanic peak rising behind wreathed in cloud, "
            "50mm lens f/1.8 capturing the car against the dramatic "
            "volcanic landscape, black volcanic rock lining the road "
            "creating a monochromatic mineral environment that the "
            "car's dark blue paint harmonizes with, sparse volcanic "
            "vegetation in dark green and rust brown providing subtle "
            "color texture, the road surface a fresh dark tarmac that "
            "reflects the overcast sky, lava flow patterns visible on "
            "hillside as frozen dark rivers of stone, altitude clouds "
            "passing below the road level creating an above-the-clouds "
            "sensation, the car's long hood and classic proportions "
            "echoing the mountain's slope, caldera visible in the "
            "distance as a vast geological bowl, cinematic color grade "
            "with volcanic palette of obsidian blue dark earth tones "
            "and cloud grey, 4K quality, dark editorial luxury, twelve "
            "cylinders in volcanic sanctuary, no visible branding, "
            "fire meets fire"
        ),
    },
    {
        "car_model": "Lamborghini Urus SE",
        "category": "mountain_coastal",
        "prompt": (
            "Plug-in hybrid performance SUV in dark nero noctis finish on "
            "a rain-wet mountain road in the Swiss Alps with dramatic "
            "Eiger north face visible in the background as a massive dark "
            "rock wall streaked with snow, 40mm lens f/2.0 capturing the "
            "car emerging from a short tunnel carved through mountain rock, "
            "tunnel darkness framing the car from behind while Alpine "
            "landscape opens ahead, rain beading on the car's angular "
            "surfaces and streaming off the roof rails, mountain meadow "
            "in late autumn brown-gold flanking the road beyond the tunnel, "
            "low clouds cutting across the Eiger face at mid-height "
            "revealing and concealing the peak dynamically, Swiss wooden "
            "chalet barely visible through trees as a warm brown accent, "
            "fresh asphalt road surface jet-black and reflective from rain, "
            "the car's LED matrix headlights casting precise cut-off "
            "patterns on the tunnel exit wall, cinematic color grade with "
            "Alpine palette of mountain grey meadow gold and rain-darkened "
            "earth, 4K resolution with visible rain texture on every "
            "surface, dark editorial luxury, emerging from darkness into "
            "grandeur, no visible branding, Alpine passage"
        ),
    },
]

# ---------------------------------------------------------------------------
# Motion prompts for Veo 3.1 image-to-video generation
# ---------------------------------------------------------------------------

MOTION_PROMPTS: Final[list[dict[str, str]]] = [
    {
        "name": "slow_push_in_grille",
        "prompt": (
            "Slow cinematic push-in toward the front grille and headlight "
            "cluster, starting from a wide establishing shot and gradually "
            "closing to an extreme close-up revealing surface texture and "
            "light refraction, exhaust smoke curls gently from below the "
            "bumper, dark luxury automotive aesthetic, atmospheric haze "
            "particles drift through the frame, 4K smooth dolly movement "
            "with no camera shake, subtle rack focus transition from body "
            "panels to grille detail at the end of the move"
        ),
    },
    {
        "name": "low_angle_orbit",
        "prompt": (
            "Dramatic low-angle orbit circling the entire car at bumper "
            "height, camera maintaining a slight upward tilt to make the "
            "vehicle appear monumental, wet asphalt reflections sliding "
            "beneath the car as the camera tracks, moody atmospheric "
            "lighting with volumetric fog, each panel and surface catching "
            "and releasing light as the angle changes, smooth 360-degree "
            "movement completing one full revolution over eight seconds, "
            "4K cinematic quality, dark editorial luxury tone"
        ),
    },
    {
        "name": "timelapse_clouds_hero",
        "prompt": (
            "Time-lapse clouds racing overhead and casting moving shadow "
            "patterns across a completely stationary car in hero shot "
            "composition, the vehicle remains pin-sharp while clouds "
            "streak and shadows dance across every surface, light "
            "continuously shifting from bright to dark as cloud gaps "
            "pass over the sun, cinematic color grade adapting in "
            "real-time to the changing light, 4K resolution, dark "
            "editorial mood with dramatic chiaroscuro effect created "
            "by the moving cloud shadows"
        ),
    },
    {
        "name": "dolly_in_rear_quarter",
        "prompt": (
            "Smooth dolly-in from a wide rear three-quarter angle closing "
            "to a tight shot of the rear diffuser and exhaust tips, "
            "heat shimmer distortion visible rising from the exhaust "
            "exits, tail-light glow intensifying as the camera approaches, "
            "atmospheric particles illuminated by the brake lights creating "
            "a red-tinted haze zone, 4K cinematic quality, slow controlled "
            "camera speed, dark luxury automotive editorial, subtle "
            "sound-design-ready exhaust vapor movement"
        ),
    },
    {
        "name": "tracking_shot_side",
        "prompt": (
            "Lateral tracking shot gliding smoothly along the full length "
            "of the car from front bumper to rear spoiler, camera "
            "maintaining a fixed distance at hip height, each body panel "
            "flowing past in sequence revealing design language progression, "
            "background blurred with subtle motion parallax suggesting the "
            "car is stationary and camera moves, reflections rippling "
            "across the paint surface as the viewing angle continuously "
            "changes, 4K smooth dolly speed, dark cinematic editorial, "
            "atmospheric rim light tracing the roofline"
        ),
    },
    {
        "name": "crane_up_reveal",
        "prompt": (
            "Dramatic crane shot starting at ground level behind the rear "
            "wheel looking up at the car's profile, then rising smoothly "
            "upward to reveal the full vehicle and surrounding environment, "
            "the world expanding as the camera gains altitude, car "
            "transitioning from dominant close-up to contextual wide shot, "
            "atmospheric haze adding layered depth as more background is "
            "revealed, 4K cinematic movement, dark luxury editorial mood, "
            "sense of reveal and grandeur building throughout the shot"
        ),
    },
    {
        "name": "slow_rotation_front",
        "prompt": (
            "Ultra-slow front-facing rotation where the car appears to "
            "rotate on a turntable while the camera remains fixed, the "
            "front fascia slowly turning to reveal the side profile, "
            "studio-style directional lighting creating moving highlight "
            "and shadow bands across the bodywork, reflections sliding "
            "across the windshield, 4K cinematic quality, dark background "
            "with single key light, luxury editorial automotive "
            "presentation, smooth constant rotation speed with no "
            "acceleration or deceleration"
        ),
    },
    {
        "name": "parallax_push_through",
        "prompt": (
            "Parallax push-through starting behind a foreground element "
            "like a concrete pillar or rain curtain, camera gliding forward "
            "to reveal the car behind the obstacle, foreground element "
            "sliding out of frame as the car comes into full view, shallow "
            "depth of field rack-focusing from foreground to the vehicle, "
            "atmospheric particles visible in the transition zone, 4K "
            "cinematic dolly movement, dark editorial luxury, a sense "
            "of discovery and unveiling as the car is progressively "
            "revealed"
        ),
    },
    {
        "name": "exhaust_close_up_drift",
        "prompt": (
            "Extreme close-up starting on the exhaust tip with visible "
            "heat distortion and vapor, then drifting slowly upward along "
            "the rear bodywork tracing the car's sculptural lines, camera "
            "maintaining intimate proximity to the surface as if scanning "
            "it, paint texture and micro-details visible, atmospheric "
            "bokeh of distant lights in soft background, 4K cinematic "
            "macro movement, dark luxury editorial, the car's body as "
            "an abstract landscape of light and material"
        ),
    },
    {
        "name": "dramatic_approach",
        "prompt": (
            "Car headlights piercing through darkness or fog toward the "
            "camera from a distance, the vehicle gradually materializing "
            "from a silhouette into a fully detailed hero shot as it "
            "approaches, fog or rain particles illuminated by the "
            "advancing headlight beams, the sense of presence and power "
            "building as the car fills more of the frame, 4K cinematic "
            "quality, dark atmospheric luxury mood, a dramatic entrance "
            "revealing the machine from shadow into light"
        ),
    },
    {
        "name": "rooftop_to_sky_tilt",
        "prompt": (
            "Camera positioned at the car's rear roofline, slowly tilting "
            "upward from the car's roof surface across the rear glass and "
            "spoiler edge to reveal the sky and environment beyond, the "
            "car's surface acting as a launchpad for the viewer's gaze "
            "into the dramatic sky, reflections on the glass telling a "
            "story of the surrounding environment, 4K smooth tilt movement, "
            "dark editorial luxury, a transition from mechanical detail to "
            "environmental grandeur"
        ),
    },
    {
        "name": "rain_drip_macro",
        "prompt": (
            "Macro-style shot following a single rain droplet as it lands "
            "on the car's hood, rolls along the surface following the "
            "bodywork contours, and eventually drips off the fender edge, "
            "the car's paint reflection visible inside the droplet as a "
            "miniature wide-angle world, surrounding rain falling in "
            "soft-focus background, 4K cinematic quality with extreme "
            "shallow depth of field, dark atmospheric luxury, the interplay "
            "between water and machine rendered at intimate scale"
        ),
    },
]

# ---------------------------------------------------------------------------
# ALL_PROMPTS -- flat combined list for random selection
# ---------------------------------------------------------------------------

ALL_PROMPTS: Final[list[dict[str, str]]] = (
    RAIN_NIGHT_PROMPTS
    + GOLDEN_HOUR_PROMPTS
    + UNDERGROUND_PROMPTS
    + MOUNTAIN_COASTAL_PROMPTS
)
