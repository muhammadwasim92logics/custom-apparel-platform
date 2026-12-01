from flask import Flask
from backend.views import (
    index,
    about,
    how,
    sports,
    football,
    basketball,
    baseball_softball,
    soccer,
    volleyball,
    lacrosse,
    wrestling,
    track_field,
    hockey,
    cheer,
    rugby,
    collections,
    fashion,
    fashion_category,
    catalog,
    pricing,
    api_estimate,
    api_chatbot,
    team_stores,
    faq,
    contact,
    quote,
    sizing,
    terms,
    privacy,
)


def register_routes(app: Flask):
    app.add_url_rule("/", view_func=index)
    app.add_url_rule("/about", view_func=about)
    app.add_url_rule("/how", view_func=how)
    app.add_url_rule("/sports", view_func=sports)
    app.add_url_rule("/sports/football", view_func=football)
    app.add_url_rule("/sports/basketball", view_func=basketball)
    app.add_url_rule("/sports/baseball-softball", view_func=baseball_softball)
    app.add_url_rule("/sports/baseball", view_func=baseball_softball)
    app.add_url_rule("/sports/soccer", view_func=soccer)
    app.add_url_rule("/sports/volleyball", view_func=volleyball)
    app.add_url_rule("/sports/lacrosse", view_func=lacrosse)
    app.add_url_rule("/sports/wrestling", view_func=wrestling)
    app.add_url_rule("/sports/track-field", view_func=track_field)
    app.add_url_rule("/sports/track", view_func=track_field)
    app.add_url_rule("/sports/flag-football", view_func=football)
    app.add_url_rule("/sports/hockey", view_func=hockey)
    app.add_url_rule("/sports/cheer", view_func=cheer)
    app.add_url_rule("/sports/rugby", view_func=rugby)
    app.add_url_rule("/collections", view_func=collections)
    app.add_url_rule("/fashion", view_func=fashion)
    app.add_url_rule("/fashion/<category>", view_func=fashion_category)
    app.add_url_rule("/catalog", view_func=catalog)
    app.add_url_rule("/pricing", view_func=pricing)
    app.add_url_rule("/api/estimate", view_func=api_estimate, methods=["POST"])
    app.add_url_rule("/api/chatbot", view_func=api_chatbot, methods=["POST"])
    app.add_url_rule("/team-stores", view_func=team_stores)
    app.add_url_rule("/faq", view_func=faq, methods=["GET", "POST"])
    app.add_url_rule("/contact", view_func=contact, methods=["GET", "POST"])
    app.add_url_rule("/quote", view_func=quote, methods=["GET", "POST"])
    app.add_url_rule("/sizing", view_func=sizing)
    app.add_url_rule("/terms", view_func=terms)
    app.add_url_rule("/privacy", view_func=privacy)
