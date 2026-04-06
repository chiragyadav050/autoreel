"""
Rotating hashtag batches for luxury car Instagram Reels.

10 batches of 30 hashtags each.
Mix: mega (1M+), mid (100K-1M), niche (<100K).
Topics: luxury cars, car photography, automotive lifestyle, supercar culture.
"""

# ---------------------------------------------------------------------------
# 10 batches x 30 hashtags
# ---------------------------------------------------------------------------
HASHTAG_BATCHES: list[list[str]] = [
    # ── Batch 0 ─────────────────────────────────────────────────────────────
    [
        # mega
        "#luxury", "#cars", "#supercar", "#carporn", "#luxurylifestyle",
        "#carlovers", "#automotive", "#hypercar", "#dreamcar", "#exoticcars",
        # mid
        "#supercars", "#carculture", "#luxurycars", "#carsofinstagram",
        "#automotivephotography", "#carlifestyle", "#supercarlifestyle",
        "#carspotting", "#carphotography", "#luxurycar",
        # niche
        "#darkaesthetic", "#cinematiccar", "#nightdrive", "#carblogger",
        "#carcontentcreator", "#luxurycarlife", "#maboroshi",
        "#carbonfiber", "#midnightdrive", "#rawautomotive",
    ],
    # ── Batch 1 ─────────────────────────────────────────────────────────────
    [
        "#luxury", "#lamborghini", "#supercar", "#carporn", "#cars",
        "#hypercar", "#exoticcars", "#luxurycars", "#dreamcar", "#carlovers",
        "#lamborghiniurus", "#lambo", "#lamborghiniclub", "#carsofinstagram",
        "#italiandesign", "#supercarlifestyle", "#carphotography",
        "#carculture", "#automotiveart", "#luxurylifestyle",
        "#lamborghinilife", "#urus", "#darklambo", "#nightlambo",
        "#matteblack", "#carbonedition", "#lamborghiniworld",
        "#editorialcar", "#moodyautomotive", "#performante",
    ],
    # ── Batch 2 ─────────────────────────────────────────────────────────────
    [
        "#ferrari", "#supercar", "#luxury", "#cars", "#carporn",
        "#hypercar", "#exoticcars", "#dreamcar", "#carlovers", "#luxurylifestyle",
        "#ferrarilife", "#ferrarilove", "#scuderiaferrari", "#carsofinstagram",
        "#italiancars", "#supercarlifestyle", "#carphotography",
        "#carculture", "#automotiveart", "#luxurycars",
        "#ferraristyle", "#prancingporse", "#redornothing", "#maranello",
        "#cavallino", "#v12power", "#darkferrari", "#ferrariclub",
        "#cinematic", "#rainyferrari",
    ],
    # ── Batch 3 ─────────────────────────────────────────────────────────────
    [
        "#rollsroyce", "#luxury", "#cars", "#luxurylifestyle", "#carporn",
        "#dreamcar", "#exoticcars", "#supercar", "#carlovers", "#hypercar",
        "#rollsroycelife", "#ghostblack", "#spiritofecstasy", "#carsofinstagram",
        "#rollsroycecullinan", "#rollsroyceghost", "#luxurycars",
        "#carculture", "#automotivephotography", "#carphotography",
        "#rrmotorcars", "#bespoke", "#darkluxury", "#quietluxury",
        "#rollsroyceworld", "#cullinan", "#wraith", "#phantomblack",
        "#nightphantom", "#opulentmachinery",
    ],
    # ── Batch 4 ─────────────────────────────────────────────────────────────
    [
        "#mercedes", "#amg", "#luxury", "#cars", "#carporn",
        "#supercar", "#luxurylifestyle", "#dreamcar", "#exoticcars", "#hypercar",
        "#mercedesamg", "#amggt", "#mbusa", "#carsofinstagram",
        "#germanengineering", "#luxurycars", "#carphotography",
        "#carculture", "#supercarlifestyle", "#automotiveart",
        "#amglife", "#darkamg", "#amgpower", "#mercedesbenz",
        "#blackseries", "#mattemercedes", "#nightamg", "#v8biturbo",
        "#affalterbach", "#amgperformance",
    ],
    # ── Batch 5 ─────────────────────────────────────────────────────────────
    [
        "#bmw", "#msport", "#luxury", "#cars", "#carporn",
        "#supercar", "#luxurylifestyle", "#dreamcar", "#exoticcars", "#hypercar",
        "#bmwm", "#mpower", "#bmwlife", "#carsofinstagram",
        "#germanperformance", "#luxurycars", "#carphotography",
        "#carculture", "#automotivephotography", "#supercarlifestyle",
        "#bmwworld", "#bmwclub", "#darkbmw", "#mperformance",
        "#bmwnation", "#bmwm4", "#bmwm3", "#matteblackbmw",
        "#nightrider", "#bmwculture",
    ],
    # ── Batch 6 ─────────────────────────────────────────────────────────────
    [
        "#porsche", "#supercar", "#luxury", "#cars", "#carporn",
        "#hypercar", "#exoticcars", "#dreamcar", "#carlovers", "#luxurylifestyle",
        "#porsche911", "#gt3rs", "#porschelife", "#carsofinstagram",
        "#stuttgartbuilt", "#luxurycars", "#carphotography",
        "#carculture", "#automotiveart", "#supercarlifestyle",
        "#porschemoment", "#porscheclub", "#darkporsche", "#flatsixx",
        "#rearengine", "#gt3touring", "#porschegt", "#nightporsche",
        "#stuttgartperformance", "#porscheworld",
    ],
    # ── Batch 7 ─────────────────────────────────────────────────────────────
    [
        "#bugatti", "#hypercar", "#luxury", "#cars", "#carporn",
        "#supercar", "#exoticcars", "#dreamcar", "#carlovers", "#luxurylifestyle",
        "#bugattichiron", "#w16", "#bugattilife", "#carsofinstagram",
        "#molsheim", "#luxurycars", "#carphotography",
        "#carculture", "#automotivephotography", "#supercarlifestyle",
        "#bugattiworld", "#chiron", "#bugatticlub", "#darkbugatti",
        "#quadturbo", "#milliondollarcar", "#bugattiart",
        "#hypercarbeast", "#ultimatemachine", "#frenchpower",
    ],
    # ── Batch 8 ─────────────────────────────────────────────────────────────
    [
        "#mclaren", "#supercar", "#luxury", "#cars", "#carporn",
        "#hypercar", "#exoticcars", "#dreamcar", "#carlovers", "#luxurylifestyle",
        "#mclaren720s", "#mclarenlife", "#woking", "#carsofinstagram",
        "#britishengineering", "#luxurycars", "#carphotography",
        "#carculture", "#automotiveart", "#supercarlifestyle",
        "#mclarenworld", "#mclarenclub", "#darkmclaren", "#mclarenp1",
        "#senna", "#mclarengt", "#speedtail", "#carbonmonocoque",
        "#papayaspark", "#nightmclaren",
    ],
    # ── Batch 9 ─────────────────────────────────────────────────────────────
    [
        "#astonmartin", "#supercar", "#luxury", "#cars", "#carporn",
        "#hypercar", "#exoticcars", "#dreamcar", "#carlovers", "#luxurylifestyle",
        "#astonmartindb", "#vantage", "#astonlife", "#carsofinstagram",
        "#britishluxury", "#luxurycars", "#carphotography",
        "#carculture", "#automotivephotography", "#supercarlifestyle",
        "#astonmartinworld", "#dbs", "#valkyrie", "#darkastonmartin",
        "#gaydon", "#jamesbondcar", "#v12vantage", "#astonmartinclub",
        "#cinematicaston", "#nightvantage",
    ],
]

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def get_batch(index: int) -> list[str]:
    """Return the hashtag batch at the given index, wrapping with modulo."""
    return list(HASHTAG_BATCHES[index % len(HASHTAG_BATCHES)])


def split_for_comment(batch: list[str]) -> tuple[list[str], list[str]]:
    """Split a batch into two halves.

    Returns:
        (caption_hashtags, comment_hashtags)
        First 15 go in the caption, second 15 as the first comment.
    """
    return (batch[:15], batch[15:])
