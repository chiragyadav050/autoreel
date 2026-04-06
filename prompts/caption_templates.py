"""
Caption templates for luxury car Instagram Reels.

Aesthetic: dark, cinematic, luxury, editorial.
All hooks and body templates avoid emojis. CTAs may include them.
"""

# ---------------------------------------------------------------------------
# HOOKS — scroll-stopping first lines (curiosity / desire)
# ---------------------------------------------------------------------------
HOOKS: list[str] = [
    "This is what $3 million sounds like at midnight.",
    "You don't choose this car. It chooses you.",
    "Built for roads that haven't been paved yet.",
    "Some machines are born, not manufactured.",
    "The silence before 800 horsepower wakes up.",
    "They said money can't buy taste. They were wrong.",
    "Not everyone deserves to see this in their feed.",
    "Darker than your ex's intentions.",
    "The only thing louder than the engine is the presence.",
    "Streets clear when this pulls up. No exceptions.",
    "Obsession looks different at 200 mph.",
    "If ambition had a silhouette, this would be it.",
    "This isn't a car. It's a statement you can't unsay.",
    "Midnight was made for machines like this.",
    "The kind of power that doesn't need to announce itself.",
    "Your dream garage just got an upgrade.",
    "There's a reason they only make 63 of these.",
    "Elegance is a weapon when it moves this fast.",
    "One glance and you already know the price is irrelevant.",
    "The art of engineering, dressed in carbon fiber.",
    "When the exhaust note is the only soundtrack you need.",
    "Rain makes everything more cinematic. Especially this.",
    "The shadow it casts costs more than most cars on the road.",
    "Some things look better in the dark. This is one of them.",
]

# ---------------------------------------------------------------------------
# BODY TEMPLATES — 2-3 lines each, luxury car themed
# ---------------------------------------------------------------------------
BODY_TEMPLATES: list[str] = [
    (
        "Hand-stitched leather meets raw carbon fiber.\n"
        "Every curve engineered to cut through air and silence."
    ),
    (
        "Twin-turbo fury wrapped in matte perfection.\n"
        "The kind of detail that separates art from assembly lines."
    ),
    (
        "Low, wide, and built to disappear into the night.\n"
        "This is what happens when performance meets obsession."
    ),
    (
        "From the factory floor to an empty highway at 2 AM.\n"
        "Some journeys are meant to be taken alone."
    ),
    (
        "There is no second place when the engineering is this precise.\n"
        "Every panel, every line, every shadow — intentional."
    ),
    (
        "The cockpit feels like a command center.\n"
        "Outside, the world blurs. Inside, everything sharpens."
    ),
    (
        "Wet asphalt. Empty streets. One set of headlights.\n"
        "This is the hour these machines were made for."
    ),
    (
        "Aerodynamics sculpted by wind tunnel, not committee.\n"
        "Function that happens to look this dangerous."
    ),
    (
        "They poured decades of racing heritage into a single silhouette.\n"
        "You can hear the legacy in every downshift."
    ),
    (
        "Luxury is quiet. Power is patient.\n"
        "This machine is both, until you ask it not to be."
    ),
    (
        "Carbon ceramic brakes that could stop time itself.\n"
        "The rest of the car makes sure you never want to."
    ),
    (
        "Four exhausts breathing in unison.\n"
        "The kind of harmony only displacement can compose."
    ),
    (
        "Some call it excessive. The engineers call it uncompromised.\n"
        "The road calls it the only thing worth waiting for."
    ),
    (
        "Forged wheels, active aero, and a stance that owns the lane.\n"
        "Everything you see exists for a reason."
    ),
    (
        "It doesn't idle. It breathes.\n"
        "And when the revs climb, the whole street holds its breath."
    ),
    (
        "Matte finish absorbs light the way the engine absorbs fuel.\n"
        "Relentlessly. Without apology."
    ),
    (
        "Rear-wheel drive and rear-view irrelevance.\n"
        "Nothing behind you matters when you drive like this."
    ),
]

# ---------------------------------------------------------------------------
# CTAs — save / follow / comment calls to action
# ---------------------------------------------------------------------------
CTAS: list[str] = [
    "Save this for your dream garage 🖤",
    "Drop a 🖤 if this belongs in your garage.",
    "Follow for daily dark automotive content 🔥",
    "Tag someone who needs to see this 🖤",
    "Save it. Screenshot it. Manifest it 🖤",
    "Comment your dream spec below 👇",
    "Double tap if you felt something 🖤",
    "Follow the obsession. Link in bio 🔥",
    "Which color would you spec? Comment below 👇",
    "Save this before it disappears from your feed 🖤",
    "Bookmark this for late-night motivation 🖤",
    "Hit follow — the garage is just getting started 🔥",
]

# Default CTA per CLAUDE.md spec
DEFAULT_CTA: str = "Save this for your dream garage 🖤"

# ---------------------------------------------------------------------------
# Caption Builder
# ---------------------------------------------------------------------------
_MAX_CAPTION_WORDS = 150


def build_caption(hook: str, body: str, cta: str) -> str:
    """Assemble a caption from hook + body + CTA, enforcing the 150-word limit.

    Returns the final caption string. If the combined text exceeds 150 words,
    body lines are trimmed from the end until it fits.
    """
    parts = [hook, "", body, "", cta]
    caption = "\n".join(parts)

    words = caption.split()
    if len(words) <= _MAX_CAPTION_WORDS:
        return caption

    # Trim body lines until under limit
    body_lines = body.split("\n")
    while body_lines and len("\n".join([hook, "", "\n".join(body_lines), "", cta]).split()) > _MAX_CAPTION_WORDS:
        body_lines.pop()

    trimmed_body = "\n".join(body_lines) if body_lines else ""
    return "\n".join([hook, "", trimmed_body, "", cta]).strip()
