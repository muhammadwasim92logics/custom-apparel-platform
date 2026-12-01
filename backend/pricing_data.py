"""Exact House of Kynetic pricing catalog data and helpers."""

PRICING_SPORTS = [
    "Football",
    "Flag Football",
    "Baseball & Softball",
    "Basketball",
    "Soccer",
    "Volleyball",
    "Lacrosse",
    "Wrestling",
    "Track & Field",
    "Hockey",
]

PRICING_GROUPS = [
    {"key": "uniforms", "label": "Game Uniforms"},
    {"key": "training", "label": "Training Gear"},
    {"key": "bags", "label": "Team Bags"},
    {"key": "fanwear", "label": "Fan & Spirit Wear"},
]

BUNDLES = {
    "Football": [
        {
            "key": "bundle-football-set",
            "label": "Football Uniform Set",
            "from": 60,
            "deal": "Save $10",
            "note": "Jersey + pants with names, numbers, and logo included. Pads quoted separately.",
        },
        {
            "key": "bundle-football-padded",
            "label": "Football Uniform Set — Integrated Pads",
            "from": 75,
            "note": "Jersey + pants with 6-piece integrated padding built in and itemized on the quote.",
        },
    ],
    "Flag Football": [
        {
            "key": "bundle-flag-set",
            "label": "Flag Football Uniform Set",
            "from": 50,
            "deal": "Save $10",
            "note": "Jersey + shorts",
        }
    ],
    "Baseball & Softball": [
        {
            "key": "bundle-baseball-set",
            "label": "Baseball Uniform Set",
            "from": 60,
            "deal": "Save $10",
            "note": "Jersey + pants",
        }
    ],
    "Basketball": [
        {
            "key": "bundle-basketball-set",
            "label": "Basketball Uniform Set",
            "from": 50,
            "deal": "Save $10",
            "note": "Jersey + shorts",
        }
    ],
    "Soccer": [
        {
            "key": "bundle-soccer-kit",
            "label": "Soccer Kit",
            "from": 50,
            "deal": "Save $10",
            "note": "Jersey + shorts",
        }
    ],
    "Volleyball": [
        {
            "key": "bundle-volleyball-set",
            "label": "Volleyball Uniform Set",
            "from": 50,
            "deal": "Save $10",
            "note": "Jersey + shorts",
        }
    ],
    "Lacrosse": [
        {
            "key": "bundle-lacrosse-set",
            "label": "Lacrosse Uniform Set",
            "from": 50,
            "deal": "Save $10",
            "note": "Jersey + shorts",
        }
    ],
    "Hockey": [
        {
            "key": "bundle-hockey-set",
            "label": "Hockey Uniform Set",
            "from": 60,
            "note": "Jersey + socks",
        }
    ],
}

EXTRAS = [
    {"key": "extra-jersey-shorts-set", "label": "Training Jersey + Shorts Set", "from": 50, "deal": "Save $10"},
    {"key": "extra-warmup-set", "label": "Warm-Up Set (jacket + pants)", "from": 60, "deal": "Save $20"},
    {"key": "extra-varsity", "label": "Varsity Jacket", "from": 150},
    {"key": "extra-field-jacket", "label": "Field Jacket", "from": 65},
    {"key": "extra-crewneck", "label": "Crewneck Sweatshirt", "from": 40},
    {"key": "extra-hat", "label": "Embroidered Hat", "from": 40},
    {"key": "extra-coach-polo", "label": "Coach Polo", "from": 35},
    {"key": "extra-quarter-zip", "label": "Quarter-Zip", "from": 40},
    {"key": "extra-string-bag", "label": "String Bag", "from": 35},
    {"key": "extra-arm-sleeves", "label": "Arm Sleeves", "from": 15},
    {"key": "extra-batting-gloves", "label": "Baseball Batting Gloves", "from": 30, "sport": "Baseball & Softball"},
]

SPORT_CATALOG = {
    "Football": {
        "slug": "football",
        "groups": {
            "uniforms": [
                ("Game Jersey", 35),
                ("Football Pants", 35),
                ("Practice Jersey", 35),
                ("Sideline Hoodie", 50),
                ("Warm-Up Jacket", 40),
                ("Compression Shirt", 35),
            ],
            "training": [
                ("Training Jersey", 35),
                ("Compression Shorts", 30),
                ("Training Tank", 30),
                ("Warm-Up Pants", 40),
            ],
            "bags": [
                ("Team Backpack", 60),
                ("Duffel Bag", 70),
                ("Helmet Bag", 50),
            ],
            "fanwear": [
                ("Fan Jersey", 35),
                ("Fan Hoodie", 50),
                ("Fan T-Shirt", 30),
                ("Sideline Hat", 30),
            ],
        },
    },
    "Flag Football": {
        "slug": "flag-football",
        "groups": {
            "uniforms": [
                ("Game Jersey", 30),
                ("Flag Football Shorts", 30),
                ("Girls\u2019 Cut Game Jersey", 30),
                ("Reversible Pinnie", 40),
                ("Compression Top", 35),
            ],
            "training": [
                ("Training Jersey", 30),
                ("Training Tank", 30),
                ("Training Shorts", 30),
            ],
            "bags": [
                ("Team Backpack", 60),
                ("Duffel Bag", 70),
            ],
            "fanwear": [
                ("Fan T-Shirt", 30),
                ("Fan Hoodie", 50),
                ("Sideline Hat", 40),
            ],
        },
    },
    "Baseball & Softball": {
        "slug": "baseball",
        "groups": {
            "uniforms": [
                ("Game Jersey", 35),
                ("Game Pants", 35),
                ("Alternate Jersey", 35),
                ("Compression Undershirt", 30),
                ("Dugout / Warm-Up Jacket", 40),
            ],
            "training": [
                ("Training Jersey", 35),
                ("Training Shorts", 30),
                ("Training Tank", 25),
            ],
            "bags": [
                ("Baseball Backpack", 60),
                ("Equipment Duffel", 70),
            ],
            "fanwear": [
                ("Fan Jersey", 35),
                ("Fan Tee", 30),
                ("Fan Hoodie", 50),
                ("Fan Hat", 40),
            ],
        },
    },
    "Basketball": {
        "slug": "basketball",
        "groups": {
            "uniforms": [
                ("Game Jersey", 30),
                ("Game Shorts", 30),
                ("Reversible Set", 90),
                ("Shooting Shirt", 30),
                ("Compression Top", 30),
                ("Warm-Up Suit", 60),
            ],
            "training": [
                ("Practice Jersey", 30),
                ("Training Shorts", 30),
                ("Performance Tank", 30),
            ],
            "bags": [
                ("Team Backpack", 60),
                ("Duffel Bag", 70),
            ],
            "fanwear": [
                ("Fan Jersey", 30),
                ("Fan Tee", 30),
                ("Fan Hoodie", 50),
                ("Snapback Hat", 30),
            ],
        },
    },
    "Soccer": {
        "slug": "soccer",
        "groups": {
            "uniforms": [
                ("Match Jersey", 30),
                ("Match Shorts", 30),
                ("Goalkeeper Kit", 60),
                ("Training Jersey", 30),
                ("Matching Socks", 15),
                ("Warm-Up Jacket", 40),
            ],
            "training": [
                ("Training Top", 30),
                ("Training Shorts", 30),
                ("Training Bib / Pinnie", 30),
            ],
            "bags": [
                ("Team Backpack", 60),
                ("Boot Bag", 35),
                ("Ball Bag", 25),
            ],
            "fanwear": [
                ("Supporter Jersey", 30),
                ("Fan Scarf", 15),
                ("Fan Tee", 30),
                ("Fan Hoodie", 50),
            ],
        },
    },
    "Volleyball": {
        "slug": "volleyball",
        "groups": {
            "uniforms": [
                ("Game Jersey", 30),
                ("Spandex Shorts", 30),
                ("Libero Jersey", 40),
                ("Warm-Up Jacket", 40),
            ],
            "training": [
                ("Practice Jersey", 30),
                ("Training Shorts", 30),
            ],
            "bags": [
                ("Team Backpack", 60),
                ("Duffel Bag", 70),
            ],
            "fanwear": [
                ("Fan Tee", 30),
                ("Fan Hoodie", 50),
            ],
        },
    },
    "Lacrosse": {
        "slug": "lacrosse",
        "groups": {
            "uniforms": [
                ("Game Jersey", 30),
                ("Game Shorts", 30),
                ("Reversible Pinnie", 30),
                ("Warm-Up Jacket", 40),
            ],
            "training": [
                ("Training Jersey", 30),
                ("Training Shorts", 30),
            ],
            "bags": [
                ("Stick Bag", 50),
                ("Team Backpack", 60),
            ],
            "fanwear": [
                ("Fan Tee", 30),
                ("Fan Hoodie", 50),
            ],
        },
    },
    "Wrestling": {
        "slug": "wrestling",
        "groups": {
            "uniforms": [
                ("Competition Singlet", 50),
                ("Practice Singlet", 50),
                ("Warm-Up Jacket", 40),
                ("Warm-Up Pants", 40),
            ],
            "training": [
                ("Compression Shorts", 30),
                ("Compression Top", 30),
            ],
            "bags": [
                ("Team Bag", 60),
            ],
            "fanwear": [
                ("Fan Tee", 30),
                ("Spirit Hoodie", 50),
            ],
        },
    },
    "Track & Field": {
        "slug": "track",
        "groups": {
            "uniforms": [
                ("Track Singlet", 30),
                ("Track Shorts", 30),
                ("Warm-Up Jacket", 40),
                ("Warm-Up Pants", 40),
            ],
            "training": [
                ("Training Tank", 30),
                ("Long-Sleeve Top", 35),
            ],
            "bags": [
                ("Team Backpack", 60),
                ("Duffel Bag", 70),
            ],
            "fanwear": [
                ("Fan Tee", 30),
                ("Spirit Hoodie", 50),
            ],
        },
    },
}


def get_sport_groups(sport_name):
    """Return ordered item groups for the given sport, matching House of Kynetic."""
    groups = []
    entry = SPORT_CATALOG.get(sport_name)
    if entry:
        slug = entry["slug"]
        for grp in PRICING_GROUPS:
            raw_items = entry["groups"].get(grp["key"], [])
            if raw_items:
                groups.append({
                    "label": grp["label"],
                    "items": [
                        {
                            "key": f"{slug}-{grp['key']}-{name}",
                            "label": name,
                            "from": price,
                        }
                        for name, price in raw_items
                    ],
                })

    bundles = BUNDLES.get(sport_name, [])
    if bundles:
        uniform_grp = next((g for g in groups if g["label"] == "Game Uniforms"), None)
        if uniform_grp:
            uniform_grp["items"] = uniform_grp["items"] + [dict(b) for b in bundles]
        else:
            groups.insert(0, {"label": "Game Uniforms", "items": [dict(b) for b in bundles]})

    extras_items = [
        {k: v for k, v in ex.items() if k != "sport"}
        for ex in EXTRAS
        if not ex.get("sport") or ex.get("sport") == sport_name
    ]
    groups.append({"label": "Coach, Staff & Extras", "items": extras_items})
    return groups


def get_starting_point(sport_name, groups):
    """Return the starting point item for the callout banner."""
    uniform_grp = next((g for g in groups if g["label"] == "Game Uniforms"), None)
    if not uniform_grp:
        return None
    bundle = next(
        (item for item in uniform_grp["items"] if item["key"].startswith("bundle-") and item.get("from") is not None),
        None,
    )
    if bundle:
        return bundle
    return next((item for item in uniform_grp["items"] if item.get("from") is not None), None)


def build_pricing_payload():
    """Build complete data dictionary passed to pricing.html and pricing.js."""
    by_sport = {}
    all_items_map = {}

    for sport in PRICING_SPORTS:
        groups = get_sport_groups(sport)
        starting = get_starting_point(sport, groups)
        by_sport[sport] = {
            "groups": groups,
            "starting": starting,
        }
        for grp in groups:
            for item in grp["items"]:
                if item["key"] not in all_items_map:
                    all_items_map[item["key"]] = {
                        **item,
                        "group": grp["label"],
                        "sport": sport,
                    }

    return {
        "sports": PRICING_SPORTS,
        "bySport": by_sport,
        "allItems": list(all_items_map.values()),
    }
