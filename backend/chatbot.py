import re

from backend.pricing_data import PRICING_SPORTS, build_pricing_payload

EMAIL = "Texleathindustries@gmail.com"

STYLE_DETAILS = {
    "CHAFTB0011": (
        "Mens American Football Top & Bottom. Top: SULPHUR SPRING JERSEY, "
        "100% Polyester Dazzle (654) 190 GSM + (185) Mesh 190 GSM. "
        "Pant: 90/10% Polyester Lycra Dazzle (416) 350 GSM."
    ),
    "CHAFTB0012": (
        "Mens American Football Top & Bottom. Fabrication: 100% Polyester "
        "(1245) 235 GSM + (185) Mesh 210 GSM."
    ),
    "CHAFTB0013": (
        "Mens American Football Top & Bottom. Top: WHITE + IMPERIAL PURPLE "
        "JERSEY, 100% Polyester Dazzle (654) 190 GSM + (185) Mesh 190 GSM. "
        "Pant: PRAIRIE SAND PANT, 100% Polyester Dazzle (654) 190 GSM."
    ),
    "CHBTB016": (
        "Mens Colour Block Baseball Top & Bottom Set. Fabrication: "
        "100% Polyester (585) 250 GSM."
    ),
    "CHBTB017": (
        "Mens Pinstripe Baseball Top & Bottom Set. Fabrication: "
        "Yarn Dyed Pinstripe Play Boy 240 GSM."
    ),
    "CHBTB018": (
        "Mens Sleeve Stripe Baseball Top & Bottom Set. Fabrication: "
        "100% Polyester (1086) 250 GSM."
    ),
    "CHBTB019": (
        "Mens Chest Logo Baseball Top & Bottom Set. Fabrication: "
        "100 Polyester (585) 250 GSM."
    ),
    "CHBTB020": (
        "Mens Back Print Baseball Top & Bottom Set. Fabrication: "
        "100% Polyester (1391) 250 GSM."
    ),
}

SPORT_PAGES = {
    "football": (("football", "american football", "flag football"), "/sports/football"),
    "basketball": (("basketball",), "/sports/basketball"),
    "baseball": (("baseball", "softball"), "/sports/baseball"),
    "soccer": (("soccer",), "/sports/soccer"),
    "hockey": (("hockey", "ice hockey"), "/sports/hockey"),
    "volleyball": (("volleyball",), "/sports/volleyball"),
    "lacrosse": (("lacrosse",), "/sports/lacrosse"),
    "rugby": (("rugby",), "/sports/rugby"),
    "track and field": (("track and field", "track suits", "tracksuit", "tracksuits"), "/sports/track"),
    "wrestling": (("wrestling",), "/sports/wrestling"),
    "cheer": (("cheer",), "/sports/cheer"),
}

SOCIAL_LINKS = [
    {
        "label": "Instagram",
        "url": "https://www.instagram.com/texleathindustries_?avpt=MW1oNWU2b3I4NzU0aw%3D%3D&utm_source=qr",
    },
    {"label": "TikTok", "url": "https://vt.tiktok.com/ZSsUh9qrV/"},
    {"label": "LinkedIn", "url": "https://www.linkedin.com/company/texleathindustries"},
    {"label": "Twitter", "url": "https://twitter.com/Texleathindustries"},
    {"label": "YouTube", "url": "https://www.youtube.com/@Texleathindustries"},
]

PRICING_SPORT_ALIASES = [
    ("Flag Football", ("flag football",)),
    ("Football", ("american football", "football")),
    ("Baseball & Softball", ("baseball", "softball")),
    ("Basketball", ("basketball",)),
    ("Soccer", ("soccer",)),
    ("Volleyball", ("volleyball",)),
    ("Lacrosse", ("lacrosse",)),
    ("Hockey", ("ice hockey", "hockey")),
]


def _result(reply, links=None, suggestions=None):
    return {
        "reply": reply,
        "links": links or [],
        "suggestions": suggestions or [],
    }


def _uniform_price_reply(normalized):
    pricing = build_pricing_payload()["bySport"]
    sport_name = next(
        (
            name
            for name, terms in PRICING_SPORT_ALIASES
            if any(term in normalized for term in terms)
        ),
        None,
    )
    if sport_name:
        starting = pricing[sport_name]["starting"]
        if starting and starting.get("key", "").startswith("bundle-"):
            return (
                "{} uniform sets currently start at ${} per set. The listed starting prices assume a 10-piece minimum; customization and add-ons can change the final quote.".format(
                    sport_name, starting["from"]
                )
            )

    bundle_starts = [
        pricing[sport]["starting"]["from"]
        for sport in PRICING_SPORTS
        if pricing[sport]["starting"]
        and pricing[sport]["starting"].get("key", "").startswith("bundle-")
    ]
    if bundle_starts:
        message = (
            "Current listed uniform-set prices range from ${} to ${} per set. Prices vary by sport; "
            "the pricing page shows the available starting prices and assumes a "
            "10-piece minimum. Your final price depends on customization and add-ons."
        ).format(min(bundle_starts), max(bundle_starts))
        football_items = pricing.get("Football", {}).get("groups", [])
        football_group = next(
            (group for group in football_items if group["label"] == "Game Uniforms"),
            None,
        )
        padded_set = next(
            (
                item
                for item in (football_group or {}).get("items", [])
                if item.get("key") == "bundle-football-padded"
            ),
            None,
        )
        if padded_set:
            message += " The football set with integrated pads starts at ${}.".format(
                padded_set["from"]
            )
        return message

    return (
        "Uniform prices depend on the sport, customization, and quantity. "
        "Please check the pricing page for available starting prices or email {} "
        "for an exact quote.".format(EMAIL)
    )


def answer_question(message):
    """Answer common TexLeath questions and direct visitors to relevant site pages."""
    normalized = re.sub(r"\s+", " ", message.lower()).strip()
    normalized = re.sub(r"\bunifrom\b", "uniform", normalized)
    normalized = re.sub(r"\bownwer\b", "owner", normalized)
    compact = re.sub(r"[^A-Z0-9]", "", message.upper())

    style_code = next((code for code in STYLE_DETAILS if code in compact), None)
    if style_code:
        return _result(
            "{}: {}".format(style_code, STYLE_DETAILS[style_code]),
            [{"label": "Browse the catalog", "url": "/catalog"}],
        )

    if re.search(r"\b(discount|discounts|deal|deals)\b", normalized):
        return _result(
            "TexLeath offers competitive pricing. For bulk order discounts, please email {} with the products and quantities you need.".format(EMAIL),
            [{"label": "Request a quote", "url": "/quote"}],
        )

    if re.search(r"\b(hi|hello|hey|good morning|good afternoon)\b", normalized):
        return _result(
            "Hi! I can help with TexLeath products, customization, pricing, orders, and finding pages on this site. What are you looking for?",
            suggestions=["Products", "Pricing", "Custom order", "Find a page"],
        )

    if re.search(r"\b(instagram|tiktok|linkedin|twitter|youtube|social media|socials)\b", normalized):
        return _result(
            "TexLeath's Instagram profile describes its gym sportswear manufacturing and includes factory-visit and customer-feedback highlights. Explore the social pages here:",
            SOCIAL_LINKS,
        )

    if re.search(r"\b(shoe|shoes|footwear|sneaker|sneakers)\b", normalized):
        return _result(
            "TexLeath specializes in garments and does not manufacture shoes. You can explore our sportswear and apparel pages.",
            [
                {"label": "Sportswear", "url": "/sports"},
                {"label": "Fashion wear", "url": "/fashion"},
            ],
        )

    if re.search(r"\b(owner|founder|ceo|director|proprietor)\b", normalized):
        return _result(
            "I don't have a verified owner or founder name in the company information available to me, so I don't want to guess. For an official answer, please email {}.".format(EMAIL)
        )

    if re.search(r"\b(uniform|uniforms|kit|kits)\b", normalized) and re.search(
        r"\b(price|prices|pricing|cost|costs|rate|rates|how much)\b", normalized
    ):
        return _result(
            _uniform_price_reply(normalized),
            [
                {"label": "View all pricing", "url": "/pricing"},
                {"label": "Request an exact quote", "url": "/quote"},
            ],
        )

    if re.search(r"\b(price|prices|pricing|cost|costs|rate|rates|quote|quotation)\b", normalized):
        sport_url = next(
            (
                url
                for _, (terms, url) in SPORT_PAGES.items()
                if any(term in normalized for term in terms)
            ),
            None,
        )
        return _result(
            "Browse the pricing page for currently listed starting prices. Your exact price depends on the product, customization, and quantity, so use the quote form or email {} for a personalized quote.".format(EMAIL),
            [
                {"label": "View pricing", "url": "/pricing"},
                {"label": "Request a quote", "url": "/quote"},
            ]
            + ([{"label": "View this sport", "url": sport_url}] if sport_url else []),
        )

    if re.search(r"\b(ship|shipping|delivery|deliver|turnaround|lead time)\b", normalized):
        return _result(
            "Shipping and production timelines depend on the order. Please email {} with your product and destination for details.".format(EMAIL),
            [{"label": "Contact us", "url": "/contact"}],
        )

    if re.search(r"\b(moq|min order|minimum order|minimum quantity|bulk order|sample|samples|one piece|just one)\b", normalized):
        return _result(
            "TexLeath is a manufacturer and exporter focused on bulk orders. Please email {} to confirm the minimum order quantity and sample availability for your product.".format(EMAIL),
            [{"label": "Request a quote", "url": "/quote"}],
        )

    if re.search(r"\b(custom|customize|customise|logo|design|colors|colours|colour|color)\b", normalized):
        return _result(
            "Yes, TexLeath offers custom designs, logos, and colors as per demand. Share your product, design, colors, and quantity through the quote form or email {}.".format(EMAIL),
            [{"label": "Start a quote", "url": "/quote"}],
        )

    if re.search(r"\b(fabric|fabrics|material|materials|polyester|gsm|mesh|dazzle|lycra)\b", normalized):
        return _result(
            "TexLeath primarily uses 100% Polyester and Polyester/Lycra blends, including Dazzle and Mesh, generally ranging from 190 to 350 GSM depending on the product. Yarn Dyed Pinstripe is also used for baseball wear. Ask about a style code for its exact fabrication.",
            [{"label": "Browse the catalog", "url": "/catalog"}],
        )

    if re.search(r"\b(wrap|certificate|certification|quality|quality control|quality assurance|stuff good)\b", normalized):
        return _result(
            "TexLeath Industries is WRAP Certified and follows quality control and quality assurance practices."
        )

    if re.search(r"\b(shirt|shirts|hoodie|hoodies|jacket|jackets|polo|polos|t-shirt|t-shirts|tracksuit|tracksuits|track suits|apparel|product|products|stuff|sell|make|manufacture|catalog|catalogue|football|basketball|baseball|softball|soccer|hockey|volleyball|lacrosse|rugby|wrestling|cheer)\b", normalized):
        if re.search(r"\b(catalog|catalogue)\b", normalized):
            return _result(
                "Explore the product catalog, or choose a sport to see its product page.",
                [
                    {"label": "Product catalog", "url": "/catalog"},
                    {"label": "All sportswear", "url": "/sports"},
                    {"label": "Fashion wear", "url": "/fashion"},
                ],
            )
        sport_match = next(
            (
                (name, url)
                for name, (terms, url) in SPORT_PAGES.items()
                if any(term in normalized for term in terms)
            ),
            None,
        )
        if sport_match:
            return _result(
                "We make custom {} apparel. Visit the product page to explore styles, then request a quote for your requirements.".format(sport_match[0]),
                [
                    {"label": "Explore {}".format(sport_match[0]), "url": sport_match[1]},
                    {"label": "Request a quote", "url": "/quote"},
                ],
            )
        fashion_match = next(
            (
                (label, url)
                for terms, label, url in [
                    (("hoodie", "hoodies", "sweatshirt"), "Hoodies & sweatshirts", "/fashion/hoodies-sweatshirts"),
                    (("jacket", "jackets"), "Jackets & outerwear", "/fashion/outerwear-varsity"),
                    (("shirt", "shirts", "polo", "polos", "t-shirt", "t-shirts"), "T-shirts & polos", "/fashion/t-shirts-polos"),
                ]
                if any(term in normalized for term in terms)
            ),
            None,
        )
        if fashion_match:
            return _result(
                "Explore our {} page for styles and customization options.".format(fashion_match[0]),
                [
                    {"label": fashion_match[0], "url": fashion_match[1]},
                    {"label": "Request a quote", "url": "/quote"},
                ],
            )
        return _result(
            "TexLeath manufactures custom sportswear and leisure garments, including polo shirts, T-shirts, American football, jackets, hoodies, tracksuits, ice hockey, soccer, baseball, and basketball apparel. Which product or sport are you interested in?",
            [
                {"label": "Browse sportswear", "url": "/sports"},
                {"label": "Browse fashion wear", "url": "/fashion"},
            ],
            suggestions=["Football", "Baseball", "Soccer", "Hoodies"],
        )

    if re.search(r"\b(order|buy|purchase|place an order|ordering)\b", normalized):
        return _result(
            "I can help you get started. What product and approximate quantity do you need? You can also send your requirements through our quote form, or email {}.".format(EMAIL),
            [{"label": "Start an order inquiry", "url": "/quote"}],
            suggestions=["Sports uniform", "T-shirts or polos", "Jackets or hoodies"],
        )

    if re.search(r"\b(location|located|address|factory|showroom|where are you|where r u|whr is ur)\b", normalized):
        return _result(
            "TexLeath Industries is based in Pakistan and has a showroom for custom sports and team apparel. For the exact factory or showroom address, please email {}.".format(EMAIL),
            [{"label": "Contact details", "url": "/contact"}],
        )

    if re.search(r"\b(phone|phone number|telephone|call|whatsapp|contact number)\b", normalized):
        return _result(
            "You can call or WhatsApp TexLeath at +1 (212) 347-1596 or +92 316 8833162. Email: {}.".format(EMAIL),
            [
                {"label": "WhatsApp +1 212 347 1596", "url": "https://wa.me/12123471596"},
                {"label": "WhatsApp +92 316 8833162", "url": "https://wa.me/923168833162"},
            ],
        )

    if re.search(r"\b(contact|email|phone|whatsapp|reach you)\b", normalized):
        return _result(
            "Email TexLeath Industries at {}. You can also visit the contact page for the available contact options.".format(EMAIL),
            [
                {"label": "Contact page", "url": "/contact"},
                {"label": "Email us", "url": "mailto:{}".format(EMAIL)},
            ],
        )

    if re.search(r"\b(mission|mission statement)\b", normalized):
        return _result(
            "“The mission of TexLeath Industries is to contribute positively to the Socio-Economic Growth of Pakistan through business and industrial pursuits endeavoring to achieve excellence in all spheres of such activity with effective and efficient management.”",
            [{"label": "About TexLeath", "url": "/about"}],
        )

    if re.search(r"\b(who are you|about|company|founded|experience|mission|technology|export|exporter)\b", normalized):
        return _result(
            "TexLeath Industries is a Pakistan-based manufacturer and exporter of sportswear and leisure garments, founded in 2016. The company has over 10 years of industry experience, uses technology from Europe, Japan, and the USA, and serves customers in Asia, Europe, Australia, and North America.",
            [{"label": "About TexLeath", "url": "/about"}],
        )

    page_routes = [
        (r"\b(how it works|process|how do you work)\b", "How It Works", "/how"),
        (r"\b(size|sizing|measurements)\b", "Sizing guide", "/sizing"),
        (r"\b(faq|frequently asked)\b", "FAQ", "/faq"),
        (r"\b(team store|team stores)\b", "Team Stores", "/team-stores"),
        (r"\b(collection|collections)\b", "Collections", "/collections"),
        (r"\b(contact page|contact us)\b", "Contact", "/contact"),
        (r"\b(about page|about us)\b", "About", "/about"),
    ]
    for pattern, label, url in page_routes:
        if re.search(pattern, normalized):
            return _result("Here is the {} page.".format(label), [{"label": label, "url": url}])

    return _result(
        "I can help with TexLeath products, materials, customization, pricing, orders, and website pages. Could you tell me a little more about what you need?",
        [
            {"label": "Explore products", "url": "/sports"},
            {"label": "View pricing", "url": "/pricing"},
            {"label": "Contact TexLeath", "url": "/contact"},
        ],
        suggestions=["Product details", "Price", "Custom order", "Find a page"],
    )
