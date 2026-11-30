"""Telegram xabarlari uchun dizayn elementlari.

Bu yerda Telegramning rasmiy "Animated Emoji" to'plamidagi
(``t.me/addemoji/RestrictedEmoji``) animatsiyali custom emoji ID'lari
saqlanadi. Har bir ID ``getStickerSet("RestrictedEmoji")`` orqali olingan
va ``getCustomEmojiStickers`` bilan tekshirilgan (``python -m app.check_emoji``).

Muhim: Telegram qoidasiga ko'ra bot custom emoji yubora olishi uchun
bot egasining (BotFather'dagi akkaunt) Telegram Premium obunasi bo'lishi
kerak. Aks holda Telegram xabarni rad etmaydi, balki oddiy emoji
(fallback) ko'rsatiladi — shuning uchun har bir emoji uchun fallback bor.
"""

from __future__ import annotations

from html import escape


# ================================================================
# ANIMATSIYALI EMOJI REESTRI: kalit -> (custom_emoji_id, fallback)
# ================================================================

EMOJI: dict[str, tuple[str, str]] = {
    # Bayram
    "cake": ("5370999492914976897", "🎂"),
    "cupcake": ("5372907046804920585", "🧁"),
    "party": ("5436040291507247633", "🎉"),
    "confetti": ("5435933711893797296", "🎊"),
    "gift": ("5199749070830197566", "🎁"),
    "balloon": ("5472091323571903308", "🎈"),
    "partying_face": ("5370870691140737817", "🥳"),
    "fireworks": ("5431783411981228752", "🎆"),
    "sparkler": ("5431585985219534209", "🎇"),
    "candle": ("5350571717922167592", "🕯"),
    "champagne": ("5370900768796711127", "🍾"),
    "ribbon": ("5375152498656961898", "🎀"),
    # Yorqinlik
    "sparkles": ("5472164874886846699", "✨"),
    "star": ("5435957248314579621", "⭐️"),
    "glowing_star": ("5458799228719472718", "🌟"),
    "dizzy": ("5469741319330996757", "💫"),
    "crown": ("5467406098367521267", "👑"),
    "trophy": ("5409008750893734809", "🏆"),
    "medal": ("5280735858926822987", "🥇"),
    "gem": ("5471952986970267163", "💎"),
    "rainbow": ("5427042798878610107", "🌈"),
    "clover": ("5395325195542078574", "🍀"),
    "sun": ("5469947168523558652", "☀️"),
    # Gullar va mehr
    "bouquet": ("5190661263629243818", "💐"),
    "blossom": ("5440354006335495210", "🌸"),
    "rose": ("5440911110838425969", "🌹"),
    "tulip": ("5404835520150773707", "🌷"),
    "heart": ("5449505950283078474", "❤️"),
    "yellow_heart": ("5449366943666543715", "💛"),
    "sparkling_heart": ("5465540480538254161", "💖"),
    "heart_gift": ("5465263910414195580", "💝"),
    "love_letter": ("5472019095106886003", "💌"),
    "heart_hands": ("5357107687484038897", "🫶"),
    "pray": ("5472189549473963781", "🙏"),
    "palms_up": ("5471895949804575096", "🤲"),
    "dove": ("5434121252874756456", "🕊"),
    # Musiqa va media
    "music": ("5188621441926438751", "🎵"),
    "notes": ("5188705588925702510", "🎶"),
    "picture": ("5375074927252621134", "🖼"),
    # Interfeys
    "wave": ("5472055112702629499", "👋"),
    "robot": ("5372981976804366741", "🤖"),
    "family": ("5386539642369614675", "👨‍👩‍👧‍👦"),
    "person": ("5373012449597335010", "👤"),
    "people": ("5372926953978341366", "👥"),
    "house": ("5465226866321268133", "🏠"),
    "calendar": ("5431897022456145283", "📆"),
    "hourglass": ("5451732530048802485", "⏳"),
    "alarm": ("5413704112220949842", "⏰"),
    "globe": ("5399898266265475100", "🌍"),
    "check": ("5427009714745517609", "✅"),
    "cross": ("5465665476971471368", "❌"),
    "warning": ("5467928559664242360", "❗️"),
    "lock": ("5472308992514464048", "🔐"),
    "key": ("5330115548900501467", "🔑"),
    "plus": ("5226945370684140473", "➕"),
    "pencil": ("5334673106202010226", "✏️"),
    "memo": ("5334882760735598374", "📝"),
    "chart": ("5431577498364158238", "📊"),
    "search": ("5188311512791393083", "🔎"),
    "mailbox": ("5352896944496728039", "📭"),
    "bell": ("5242628160297641831", "🔔"),
    "megaphone": ("5469903029144657419", "📣"),
    "rocket": ("5445284980978621387", "🚀"),
    "bulb": ("5472146462362048818", "💡"),
    "target": ("5350460637182993292", "🎯"),
    "folder": ("5433653135799228968", "📁"),
    "chat": ("5465300082628763143", "💬"),
    "fire": ("5420315771991497307", "🔥"),
    "hundred": ("5188208446461188962", "💯"),
    "clap": ("5471921242866981303", "👏"),
    "handshake": ("5357080225463149588", "🤝"),
    "teddy": ("5397915559037785261", "🧸"),
}


# ================================================================
# ANIMATSIYALI HARFLAR (t.me/addemoji/FestiveFontEmoji)
# ================================================================
# Oltin shar ko'rinishidagi harflar. ID'lar getStickerSet("FestiveFontEmoji")
# dan olingan: to'plamdagi 0–25-stikerlar A–Z, 36-stiker esa "!".
# Fallback — to'plamning o'zi belgilagan oddiy emoji.

FESTIVE_LETTERS: dict[str, tuple[str, str]] = {
    "A": ("5350358953832230891", "🅰️"),
    "B": ("5350383177447779958", "🅱️"),
    "C": ("5350493021236375754", "🔠"),
    "D": ("5350288357454787988", "🔠"),
    "E": ("5350711613596903442", "🔠"),
    "F": ("5350315334144372381", "🔠"),
    "G": ("5350736528702187810", "🔠"),
    "H": ("5350385913341947429", "🔠"),
    "I": ("5350376442939059426", "🔠"),
    "J": ("5350692831704917998", "🔠"),
    "K": ("5350665197885336470", "🔠"),
    "L": ("5350733466390506878", "🔠"),
    "M": ("5350303471444702927", "🔠"),
    "N": ("5350695030728173619", "🔠"),
    "O": ("5350832748854520730", "🔠"),
    "P": ("5350487850095750308", "🔠"),
    "Q": ("5350820241909755298", "🔠"),
    "R": ("5350296165705329601", "🔠"),
    "S": ("5350473255796879409", "🔠"),
    "T": ("5350637834648693821", "🔠"),
    "U": ("5359351545903197932", "🔠"),
    "V": ("5359603230986744704", "🔠"),
    "W": ("5359488997741569881", "🔠"),
    "X": ("5359545326237659617", "🔠"),
    "Y": ("5359325166214064048", "🔠"),
    "Z": ("5359775308851456528", "🔠"),
    "!": ("5397905998440573626", "❗️"),
}


# Shu to'plamdagi oltin shar ko'rinishidagi bezak belgilari.
GOLD: dict[str, tuple[str, str]] = {
    "dash": ("5397941251532139203", "➖"),
    "star": ("5190576425140235663", "⭐️"),
    "heart": ("5398070461328271804", "❤️"),
    "sun": ("5190470073160053985", "☀️"),
    "note": ("5190450664202842179", "🎵"),
    "bolt": ("5190687346965621183", "⚡️"),
    "check": ("5190782321577441092", "✔️"),
}


def gold(key: str) -> str:
    """Oltin shar ko'rinishidagi animatsiyali bezak."""

    emoji_id, fallback = GOLD[key]
    return f'<tg-emoji emoji-id="{emoji_id}">{fallback}</tg-emoji>'


def gold_divider() -> str:
    """Oltin sharlardan yasalgan ajratuvchi chiziq: ⭐➖➖➖❤️➖➖➖⭐"""

    dashes = gold("dash") * 3
    return f"{gold('star')}{dashes}{gold('heart')}{dashes}{gold('star')}"


def festive(text: str) -> str:
    """Matnni animatsiyali oltin harflar bilan yozadi.

    Probel so'zlar orasidagi bo'shliq bo'lib qoladi, ``\\n`` — yangi qator.
    To'plamda yo'q belgilar o'zgarishsiz qoldiriladi.
    """

    parts = []

    for char in text.upper():
        if char in FESTIVE_LETTERS:
            emoji_id, fallback = FESTIVE_LETTERS[char]
            parts.append(f'<tg-emoji emoji-id="{emoji_id}">{fallback}</tg-emoji>')
        else:
            parts.append(escape(char, quote=False))

    return "".join(parts)


def e(key: str) -> str:
    """Animatsiyali emoji uchun ``<tg-emoji>`` HTML tegini qaytaradi."""

    emoji_id, fallback = EMOJI[key]
    return f'<tg-emoji emoji-id="{emoji_id}">{fallback}</tg-emoji>'


def plain(key: str) -> str:
    """Faqat oddiy emoji (masalan, tugma yoki log matni uchun)."""

    return EMOJI[key][1]


# ================================================================
# MATN BEZAKLARI
# ================================================================

DIVIDER = "┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈┈"


def safe(value: object) -> str:
    """Foydalanuvchi matnini HTML uchun xavfsiz qiladi."""

    return escape(str(value), quote=False)


def title(emoji_key: str, text: str) -> str:
    return f"{e(emoji_key)} <b>{safe(text)}</b>"


def row(emoji_key: str, label: str, value: str) -> str:
    """``emoji Label: value`` ko'rinishidagi qator (value HTML bo'lishi mumkin)."""

    return f"{e(emoji_key)} {safe(label)}: {value}"


def card(header: str, *sections: str) -> str:
    """Sarlavha va bo'limlardan iborat chiroyli xabar kartasi."""

    parts = [header]

    for section in sections:
        if section:
            parts.append(section)

    return "\n\n".join(parts)


def quote(text: str, expandable: bool = False) -> str:
    tag = "blockquote expandable" if expandable else "blockquote"
    return f"<{tag}>{text}</blockquote>"


def hint(text: str) -> str:
    return f"<i>{text}</i>"


def plural_days(days: int) -> str:
    if days == 0:
        return "bugun"

    if days == 1:
        return "ertaga"

    return f"{days} kundan so'ng"
