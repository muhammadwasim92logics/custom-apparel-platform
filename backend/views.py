import re
from flask import render_template, request, redirect, url_for, flash, jsonify, abort
from backend.storage import save_submission
from backend.pricing_data import build_pricing_payload, PRICING_SPORTS
from backend.chatbot import answer_question

FASHION_CATEGORIES = {
    "leather-jackets": {
        "slug": "leather-jackets",
        "title": "Leather Jackets & Goods",
        "kicker": "Fashion Wear · Leather Craft",
        "lede": "Full-grain, top-grain, and split-hide leather jackets, varsity sleeves, and custom travel bags.",
        "summary": "Custom cut-and-sew leather outerwear and accessories manufactured to spec for streetwear brands, retail programs, and private labels.",
        "highlights": [
            "Full-grain, cowhide, sheepskin, and PU leather grades",
            "Biker, bomber, racer, and varsity leather-sleeve cuts",
            "Custom metal hardware, YKK zippers, and quilted linings",
            "Private-label woven tags, debossing, and packaging",
        ],
        "cards": [
            {"num": "01", "title": "Moto & Biker Jackets", "desc": "Heavyweight full-grain leather with custom lapel snaps, zip cuffs, and satin or quilted lining."},
            {"num": "02", "title": "Leather Bomber Jackets", "desc": "Rib-knit collar and cuffs paired with supple drum-dyed hides and custom sleeve pockets."},
            {"num": "03", "title": "Varsity Leather Sleeves", "desc": "Classic wool-body varsity silhouettes finished with genuine leather sleeves and chenille patches."},
            {"num": "04", "title": "Leather Duffels & Bags", "desc": "Structured weekender duffels, backpacks, and trim goods built for brand programs."},
        ],
    },
    "hoodies-sweatshirts": {
        "slug": "hoodies-sweatshirts",
        "title": "Hoodies & Sweatshirts",
        "kicker": "Fashion Wear · Heavyweight Fleece",
        "lede": "Drop-shoulder streetwear hoodies, zip-ups, and French terry crewnecks tailored for brand collections.",
        "summary": "Cut-and-sew fleece programs from 320 GSM to 500 GSM French terry and brushed cotton blends with puff print, embroidery, or vintage wash.",
        "highlights": [
            "320–500 GSM brushed fleece and French terry fabrics",
            "Boxy, oversized, cropped, and classic retail silhouettes",
            "Puff screen print, high-density ink, chenille, and embroidery",
            "Custom acid wash, garment dye, and distressed finishes",
        ],
        "cards": [
            {"num": "01", "title": "Heavyweight Pullover Hoodies", "desc": "Double-lined hoods, zero-drawcord streetwear cuts, and dense rib cuffs."},
            {"num": "02", "title": "Full-Zip & Half-Zip Fleece", "desc": "Heavy metal zipper closures with custom pulls and paneled seam construction."},
            {"num": "03", "title": "Crewneck Sweatshirts", "desc": "Structured collar ribs and vintage-washed cotton fleece ready for retail."},
            {"num": "04", "title": "Matching Fleece Sets", "desc": "Coordinated hoodie and jogger packs dyed in matching Pantone lots."},
        ],
    },
    "t-shirts-polos": {
        "slug": "t-shirts-polos",
        "title": "T-Shirts & Polos",
        "kicker": "Fashion Wear · Tops & Knits",
        "lede": "Combed ring-spun tees, heavyweight boxy streetwear blanks, and tailored pique polos.",
        "summary": "Custom knit tops built from 180 GSM jersey to 280 GSM heavyweight cotton with exact collar ribbing, custom dye lots, and private labels.",
        "highlights": [
            "180–280 GSM combed cotton, cotton-spandex, and pique knits",
            "Boxy drop-shoulder, slim athletic, and standard retail fits",
            "DTG, screen print, sublimation, and precision chest embroidery",
            "Custom woven neck labels, care tags, and polybagging",
        ],
        "cards": [
            {"num": "01", "title": "Heavyweight Streetwear Tees", "desc": "Thick 260–280 GSM jersey with high mock-rib collars and relaxed drop shoulders."},
            {"num": "02", "title": "Performance & Casual Tees", "desc": "Breathable cotton-poly blends built for daily wear, merch drops, and staff lines."},
            {"num": "03", "title": "Custom Pique Polos", "desc": "Structured collar knit, custom placket buttons, and clean left-chest embroidery."},
            {"num": "04", "title": "Long-Sleeve Graphic Tops", "desc": "Ribbed sleeve cuffs and back/sleeve screen-print placements."},
        ],
    },
    "outerwear-varsity": {
        "slug": "outerwear-varsity",
        "title": "Outerwear & Varsity",
        "kicker": "Fashion Wear · Jackets & Layers",
        "lede": "Melton wool varsity jackets, satin bombers, windbreakers, and technical shell outerwear.",
        "summary": "Statement outerwear built from scratch with custom chenille lettering, snap closures, quilted insulation, and weather-resistant shells.",
        "highlights": [
            "Melton wool, satin twill, ripstop nylon, and softshell bodies",
            "Chenille patches, chain-stitch embroidery, and custom snaps",
            "Quilted insulated linings and hidden interior pockets",
            "Custom striped rib-knit collars, cuffs, and waistbands",
        ],
        "cards": [
            {"num": "01", "title": "Wool & Leather Varsity", "desc": "Classic letterman proportions with striped knit trim and custom patch layouts."},
            {"num": "02", "title": "Satin & Twill Bombers", "desc": "Lightweight to midweight flight jackets with crisp embroidery and metallic hardware."},
            {"num": "03", "title": "Technical Windbreakers", "desc": "Water-repellent nylon shells, mesh vents, and packable hood options."},
            {"num": "04", "title": "Coach & Field Jackets", "desc": "Clean snap-front silhouettes built for retail drops and team staff."},
        ],
    },
    "bottoms-joggers": {
        "slug": "bottoms-joggers",
        "title": "Active & Street Bottoms",
        "kicker": "Fashion Wear · Joggers & Shorts",
        "lede": "Heavyweight fleece joggers, wide-leg sweatpants, cargo pants, and mesh streetwear shorts.",
        "summary": "Precision-graded fashion and active bottoms featuring zippered pockets, custom drawstrings, and coordinated top pairings.",
        "highlights": [
            "Open-hem wide-leg, cuffed jogger, and relaxed cargo fits",
            "Double-layer mesh basketball-inspired street shorts",
            "Custom metal aglets, woven waistbands, and cargo hardware",
            "Youth, women's, and unisex size grading across runs",
        ],
        "cards": [
            {"num": "01", "title": "Fleece Sweatpants & Joggers", "desc": "Heavyweight brushed cotton bottoms in cuffed or straight-leg drapes."},
            {"num": "02", "title": "Streetwear Mesh Shorts", "desc": "Breathable double-layer mesh with bold side panels and zippered pockets."},
            {"num": "03", "title": "Utility Cargo & Track Pants", "desc": "Woven twill and nylon track bottoms with gusseted pockets and ankle zips."},
            {"num": "04", "title": "Coordinated Two-Piece Sets", "desc": "Matched top-and-bottom Pantone sets packaged together for retail."},
        ],
    },
    "headwear-accessories": {
        "slug": "headwear-accessories",
        "title": "Headwear & Accessories",
        "kicker": "Fashion Wear · Caps & Bags",
        "lede": "Structured snapbacks, curved dad hats, knit beanies, leather belts, and branded carry goods.",
        "summary": "Finish your fashion or sportswear collection with custom-embroidered headwear, knitwear, and everyday carry accessories.",
        "highlights": [
            "3D puff embroidery, woven patches, and leather patch badges",
            "5-panel, 6-panel, trucker, dad hat, and cuff beanie styles",
            "Crossbody bags, leather belts, duffels, and gym totes",
            "Custom interior taping and branded hangtags",
        ],
        "cards": [
            {"num": "01", "title": "Structured Snapbacks & Truckers", "desc": "High-crown twill and mesh caps built for bold front-panel embroidery."},
            {"num": "02", "title": "Washed Dad Hats & 5-Panels", "desc": "Unstructured garment-washed cotton caps with brass buckle straps."},
            {"num": "03", "title": "Knit Beanies & Scarves", "desc": "Jacquard knit accessories and cold-weather headwear in custom stripes."},
            {"num": "04", "title": "Carry Bags & Leather Trim", "desc": "Everyday crossbody bags, backpacks, and leather-trimmed travel goods."},
        ],
    },
}

SPORT_PRODUCT_LISTINGS = {
    "football": [
        {"image": "football-sublimated", "title": "Sublimated Game Uniform", "desc": "A performance jersey and game pants with custom color panels and space for your team name, number, and logo."},
        {"image": "football-classic", "title": "Classic Color-Block Uniform", "desc": "A traditional jersey-and-pants set with clean contrast trim and customizable team details."},
        {"image": "football-practice", "title": "Practice Uniform", "desc": "A lightweight training top and shorts made for drills, with room for your team identity."},
        {"image": "football-warmup", "title": "Warm-Up Tracksuit", "desc": "A coordinated jacket and pants set with clear areas for a custom name or team logo."},
    ],
    "basketball": [
        {"image": "basketball-sublimated", "title": "Sublimated Game Kit", "desc": "A custom-color jersey and shorts set with space for player names, numbers, and your team logo."},
        {"image": "basketball-classic", "title": "Classic Side-Stripe Kit", "desc": "A sleeveless jersey and matching shorts with a timeless cut and customizable team marks."},
        {"image": "basketball-practice", "title": "Practice Jersey & Shorts", "desc": "A lightweight sleeveless practice jersey and court shorts, ready for your team colors."},
        {"image": "basketball-warmup", "title": "Court Warm-Up Set", "desc": "A coordinated warm-up jacket and pants with room for a custom name or logo."},
    ],
    "baseball_softball": [
        {"image": "baseball-softball-sublimated", "title": "Sublimated Game Uniform", "desc": "A custom-color jersey and baseball pants with clear placement for your team name, number, and logo."},
        {"image": "baseball-softball-classic", "title": "Classic Button-Front Set", "desc": "A traditional button jersey and matching pants with customizable chest and back panels."},
        {"image": "baseball-softball-practice", "title": "Practice Tee & Pants", "desc": "A lightweight training shirt and field pants designed for practice and team personalization."},
        {"image": "baseball-softball-warmup", "title": "Dugout Warm-Up Set", "desc": "A coordinated warm-up jacket and pants with room for a custom team name or logo."},
    ],
    "soccer": [
        {"image": "soccer-sublimated", "title": "Sublimated Match Set", "desc": "A match jersey and shorts with custom panels and space for player names, numbers, and your crest."},
        {"image": "soccer-classic", "title": "Classic Stripe Kit", "desc": "A short-sleeve jersey and matching shorts with traditional trim and customizable team details."},
        {"image": "soccer-goalkeeper", "title": "Goalkeeper Kit", "desc": "A long-sleeve keeper top and shorts with clear space for your custom name and number."},
        {"image": "soccer-warmup", "title": "Training Tracksuit", "desc": "A lightweight top and pants set for warm-ups, customizable with your team name or logo."},
    ],
    "volleyball": [
        {"image": "volleyball-sublimated", "title": "Sublimated Court Uniform", "desc": "A breathable jersey and shorts set with custom panels and space for your team name and player number."},
        {"image": "volleyball-classic", "title": "Classic Sleeveless Set", "desc": "A sleeveless court jersey and matching shorts with clean, customizable trim."},
        {"image": "volleyball-libero", "title": "Libero Contrast Set", "desc": "A contrasting libero jersey and shorts with clear areas for a custom name and number."},
        {"image": "volleyball-warmup", "title": "Court Warm-Up Set", "desc": "A coordinated warm-up jacket and pants that can carry your team logo or name."},
    ],
    "track_field": [
        {"image": "track-field-sublimated", "title": "Sprint Singlet & Shorts", "desc": "A lightweight race singlet and split shorts with custom color blocking and team branding space."},
        {"image": "track-field-classic", "title": "Classic Running Set", "desc": "A breathable race singlet and running shorts with room for a team name or logo."},
        {"image": "track-field-relay", "title": "Relay Race Kit", "desc": "A streamlined singlet and shorts set with a clear back panel for team name and athlete number."},
        {"image": "track-field-warmup", "title": "Track Warm-Up Suit", "desc": "A lightweight jacket and pants set, ready for custom team colors and marks."},
    ],
    "hockey": [
        {"image": "hockey-sublimated", "title": "Sublimated Hockey Uniform", "desc": "A long-sleeve game sweater and pants with custom panels and space for team and player details."},
        {"image": "hockey-classic", "title": "Classic Stripe Sweater", "desc": "A traditional hockey jersey with bold sleeve and hem stripes, ready for your team name and number."},
        {"image": "hockey-practice", "title": "Practice Jersey Set", "desc": "A lightweight practice sweater and pants with customizable colors and blank logo placement."},
        {"image": "hockey-warmup", "title": "Hockey Warm-Up Set", "desc": "A coordinated jacket and pants set with room for a custom team crest or player name."},
    ],
    "lacrosse": [
        {"image": "lacrosse-sublimated", "title": "Sublimated Game Uniform", "desc": "A performance jersey and shorts with custom panels and space for player names, numbers, and your logo."},
        {"image": "lacrosse-classic", "title": "Classic Field Set", "desc": "A clean-cut jersey and matching shorts with traditional contrast trim and custom branding space."},
        {"image": "lacrosse-practice", "title": "Practice Jersey & Shorts", "desc": "A lightweight training top and shorts with customizable colors and player numbering."},
        {"image": "lacrosse-warmup", "title": "Field Warm-Up Set", "desc": "A lightweight jacket and pants set with clear areas for your team name or crest."},
    ],
    "rugby": [
        {"image": "rugby-sublimated", "title": "Sublimated Match Uniform", "desc": "A durable match shirt and shorts with custom panel graphics and space for your team name and number."},
        {"image": "rugby-classic", "title": "Classic Collared Set", "desc": "A traditional rugby jersey and shorts with a clean collar and customizable team marks."},
        {"image": "rugby-practice", "title": "Training Tee & Shorts", "desc": "A lightweight practice top and shorts designed for drills, with space for your team logo."},
        {"image": "rugby-warmup", "title": "Rugby Warm-Up Suit", "desc": "A coordinated jacket and pants set ready for custom team colors and player details."},
    ],
    "cheer": [
        {"image": "cheer-sublimated", "title": "Sublimated Cheer Uniform", "desc": "A coordinated performance top and skirt with custom color panels and space for your team name."},
        {"image": "cheer-classic", "title": "Classic Cheer Shell & Skirt", "desc": "A traditional sleeveless shell and pleated skirt with clean, customizable trim."},
        {"image": "cheer-performance", "title": "Performance Top & Shorts", "desc": "A fitted practice top and shorts set with room for your custom team logo or name."},
        {"image": "cheer-warmup", "title": "Cheer Warm-Up Set", "desc": "A lightweight jacket and pants set that can be personalized with team colors and marks."},
    ],
    "wrestling": [
        {"image": "wrestling-sublimated", "title": "Sublimated Competition Singlet", "desc": "A competition-cut singlet with custom color panels and clear space for your team name and athlete number."},
        {"image": "wrestling-classic", "title": "Classic Team Singlet", "desc": "A clean, solid-color singlet with customizable trim and blank logo placement."},
        {"image": "wrestling-practice", "title": "Compression Training Set", "desc": "A fitted training top and shorts designed for practice, with space for your team identity."},
        {"image": "wrestling-warmup", "title": "Mat Warm-Up Set", "desc": "A lightweight jacket and pants set ready for a custom name or team logo."},
    ],
}

CATEGORIES = [
    {"id": "fabric", "name": "Fabric", "starting_product": "Cotton Poplin", "starting_price": 3, "unit": "m", "description": "Fabric Starting Point — Cotton Poplin — from $3 per meter"},
    {"id": "leather", "name": "Leather", "starting_product": "Full Grain Leather", "starting_price": 14, "unit": "sq ft", "description": "Leather Starting Point — Full Grain Leather — from $14 per sq ft"},
    {"id": "garments", "name": "Garments", "starting_product": "Performance Jacket", "starting_price": 18, "unit": "pc", "description": "Garments Starting Point — Performance Jacket — from $18 per piece"},
    {"id": "bags", "name": "Bags", "starting_product": "Team Duffel", "starting_price": 42, "unit": "pc", "description": "Bags Starting Point — Team Duffel — from $42 per piece"},
    {"id": "upholstery", "name": "Upholstery", "starting_product": "Contract Upholstery Fabric", "starting_price": 8, "unit": "sq ft", "description": "Upholstery Starting Point — Contract Upholstery Fabric — from $8 per sq ft"},
    {"id": "footwear", "name": "Footwear", "starting_product": "Performance Sneaker", "starting_price": 30, "unit": "pair", "description": "Footwear Starting Point — Performance Sneaker — from $30 per pair"},
    {"id": "home-textiles", "name": "Home Textiles", "starting_product": "Cotton Home Textile Blend", "starting_price": 8, "unit": "m", "description": "Home Textiles Starting Point — Cotton Home Textile Blend — from $8 per meter"},
    {"id": "industrial-textiles", "name": "Industrial Textiles", "starting_product": "Industrial Webbing", "starting_price": 5, "unit": "m", "description": "Industrial Textiles Starting Point — Industrial Webbing — from $5 per meter"},
]

PRODUCTS = [
    {"id": "fabric-cotton-poplin", "category": "fabric", "category_name": "Fabric", "subcategory": "Woven", "name": "Cotton Poplin", "unit": "m", "unit_price": 3, "moq": 100, "step": 10, "description": "cotton poplin woven fabric"},
    {"id": "fabric-cotton-twill", "category": "fabric", "category_name": "Fabric", "subcategory": "Woven", "name": "Cotton Twill", "unit": "m", "unit_price": 4, "moq": 100, "step": 10, "description": "cotton twill woven fabric"},
    {"id": "fabric-technical-mesh", "category": "fabric", "category_name": "Fabric", "subcategory": "Performance", "name": "Technical Mesh", "unit": "m", "unit_price": 6, "moq": 50, "step": 10, "description": "technical mesh performance fabric"},
    {"id": "fabric-ripstop-nylon", "category": "fabric", "category_name": "Fabric", "subcategory": "Performance", "name": "Ripstop Nylon", "unit": "m", "unit_price": 7, "moq": 50, "step": 10, "description": "ripstop nylon performance fabric"},
    {"id": "leather-full-grain", "category": "leather", "category_name": "Leather", "subcategory": "Leather Goods", "name": "Full Grain Leather", "unit": "sq ft", "unit_price": 14, "moq": 20, "step": 1, "description": "full grain leather material"},
    {"id": "leather-pu-leather", "category": "leather", "category_name": "Leather", "subcategory": "Leather Goods", "name": "PU Leather", "unit": "sq ft", "unit_price": 10, "moq": 20, "step": 1, "description": "pu leather material"},
    {"id": "garments-performance-jacket", "category": "garments", "category_name": "Garments", "subcategory": "Outerwear", "name": "Performance Jacket", "unit": "pc", "unit_price": 18, "moq": 25, "step": 1, "description": "performance jacket"},
    {"id": "garments-crewneck", "category": "garments", "category_name": "Garments", "subcategory": "Apparel", "name": "Crewneck Sweatshirt", "unit": "pc", "unit_price": 16, "moq": 25, "step": 1, "description": "crewneck sweatshirt"},
    {"id": "bags-team-duffel", "category": "bags", "category_name": "Bags", "subcategory": "Storage", "name": "Team Duffel", "unit": "pc", "unit_price": 42, "moq": 10, "step": 1, "description": "team duffel"},
    {"id": "bags-sport-backpack", "category": "bags", "category_name": "Bags", "subcategory": "Storage", "name": "Sport Backpack", "unit": "pc", "unit_price": 28, "moq": 10, "step": 1, "description": "sport backpack"},
    {"id": "upholstery-contract-fabric", "category": "upholstery", "category_name": "Upholstery", "subcategory": "Furniture", "name": "Contract Upholstery Fabric", "unit": "sq ft", "unit_price": 8, "moq": 30, "step": 1, "description": "contract upholstery fabric"},
    {"id": "upholstery-leatherette", "category": "upholstery", "category_name": "Upholstery", "subcategory": "Furniture", "name": "Leatherette Upholstery", "unit": "sq ft", "unit_price": 11, "moq": 30, "step": 1, "description": "leatherette upholstery"},
    {"id": "footwear-performance-sneaker", "category": "footwear", "category_name": "Footwear", "subcategory": "Training", "name": "Performance Sneaker", "unit": "pair", "unit_price": 30, "moq": 10, "step": 1, "description": "performance sneaker"},
    {"id": "home-textiles-cotton-home-blend", "category": "home-textiles", "category_name": "Home Textiles", "subcategory": "Home", "name": "Cotton Home Textile Blend", "unit": "m", "unit_price": 8, "moq": 50, "step": 10, "description": "cotton home textile blend"},
    {"id": "industrial-textiles-industrial-webbing", "category": "industrial-textiles", "category_name": "Industrial Textiles", "subcategory": "Industrial", "name": "Industrial Webbing", "unit": "m", "unit_price": 5, "moq": 80, "step": 10, "description": "industrial webbing"},
]


def index():
    return render_template("index.html")


def about():
    return render_template("about.html")


def how():
    return render_template("how.html")


def sports():
    return render_template("sports.html")


def football():
    return render_template("sports_football.html", products=SPORT_PRODUCT_LISTINGS["football"])


def basketball():
    return render_template("sports_basketball.html", products=SPORT_PRODUCT_LISTINGS["basketball"])


def baseball_softball():
    return render_template("sports_baseball_softball.html", products=SPORT_PRODUCT_LISTINGS["baseball_softball"])


def soccer():
    return render_template("sports_soccer.html", products=SPORT_PRODUCT_LISTINGS["soccer"])


def volleyball():
    return render_template("sports_volleyball.html", products=SPORT_PRODUCT_LISTINGS["volleyball"])


def lacrosse():
    return render_template("sports_lacrosse.html", products=SPORT_PRODUCT_LISTINGS["lacrosse"])


def wrestling():
    return render_template("sports_wrestling.html", products=SPORT_PRODUCT_LISTINGS["wrestling"])


def track_field():
    return render_template("sports_track_field.html", products=SPORT_PRODUCT_LISTINGS["track_field"])


def hockey():
    return render_template("sports_hockey.html", products=SPORT_PRODUCT_LISTINGS["hockey"])


def cheer():
    return render_template("sports_cheer.html", products=SPORT_PRODUCT_LISTINGS["cheer"])


def rugby():
    return render_template("sports_rugby.html", products=SPORT_PRODUCT_LISTINGS["rugby"])


def collections():
    return render_template("collections.html")


def fashion():
    return render_template("fashion.html", categories=list(FASHION_CATEGORIES.values()))


def fashion_category(category):
    item = FASHION_CATEGORIES.get(category)
    if not item:
        abort(404)
    return render_template(
        "fashion_category.html",
        category=item,
        all_categories=list(FASHION_CATEGORIES.values()),
    )


def catalog():
    return render_template("catalog.html")


def pricing():
    pricing_payload = build_pricing_payload()
    sport_param = re.sub(r"[^a-z]", "", (request.args.get("sport") or "").lower())
    initial_sport = next(
        (s for s in PRICING_SPORTS if re.sub(r"[^a-z]", "", s.lower()) == sport_param),
        PRICING_SPORTS[0],
    )
    initial_data = pricing_payload["bySport"][initial_sport]
    return render_template(
        "pricing.html",
        pricing_payload=pricing_payload,
        initial_sport=initial_sport,
        initial_groups=initial_data["groups"],
        initial_starting=initial_data["starting"],
    )


def api_estimate():
    data = request.get_json(silent=True) or request.form
    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip()
    if not name or not email:
        return jsonify({"ok": False, "error": "Name and email are required."}), 400

    payload = {
        "name": name,
        "email": email,
        "phone": (data.get("phone") or "").strip(),
        "message": (data.get("message") or "").strip(),
        "estimate": (data.get("estimate") or "").strip(),
        "estimate_total": data.get("estimate_total", 0),
    }
    save_submission("estimate", payload)
    return jsonify({"ok": True})


def api_chatbot():
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not isinstance(data.get("message"), str):
        return jsonify({"error": "A message is required."}), 400

    message = data["message"].strip()
    if not message or len(message) > 500:
        return jsonify({"error": "Message must be between 1 and 500 characters."}), 400

    return jsonify(answer_question(message))


def team_stores():
    return render_template("team_stores.html")


def faq():
    if request.method == "POST":
        payload = {
            "name": request.form.get("faq_name", ""),
            "email": request.form.get("faq_email", ""),
            "question": request.form.get("faq_message", ""),
        }
        save_submission("faq", payload)
        flash("Your question has been submitted.", "success")
        return redirect(url_for("faq"))

    return render_template("faq.html")


def contact():
    if request.method == "POST":
        payload = {
            "name": request.form.get("contact_name", ""),
            "email": request.form.get("contact_email", ""),
            "program": request.form.get("contact_program", ""),
            "message": request.form.get("contact_message", ""),
        }
        save_submission("contact", payload)
        flash("Thank you. We will contact you shortly.", "success")
        return redirect(url_for("contact"))

    return render_template("contact.html")


def quote():
    if request.method == "POST":
        payload = {
            "name": request.form.get("quote_name") or request.form.get("name") or "",
            "company": request.form.get("quote_company") or request.form.get("company") or "",
            "email": request.form.get("quote_email") or request.form.get("email") or "",
            "program": request.form.get("quote_program") or request.form.get("sport") or request.form.get("program") or "",
            "quantity": request.form.get("quote_quantity") or request.form.get("quantity") or "",
            "phone": request.form.get("phone") or "",
            "message": request.form.get("quote_message") or request.form.get("message") or "",
        }
        save_submission("quote", payload)
        flash("Quote request submitted successfully.", "success")
        return redirect(url_for("quote"))

    return render_template("quote.html")


def sizing():
    return render_template("sizing.html")


def terms():
    return render_template("terms.html")


def privacy():
    return render_template("privacy.html")
