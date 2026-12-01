import unittest

from backend.app import app
from backend.chatbot import answer_question


class ApplicationConfigTests(unittest.TestCase):
    def test_application_does_not_use_the_published_static_secret(self):
        self.assertTrue(app.config["SECRET_KEY"])
        self.assertNotEqual(app.config["SECRET_KEY"], "texleather-industries-secret-key")


class ChatbotAnswerTests(unittest.TestCase):
    def test_handles_informal_product_question(self):
        result = answer_question("wht do u make?")
        self.assertIn("sportswear", result["reply"].lower())
        self.assertTrue(result["suggestions"])

    def test_returns_exact_catalog_details_for_style_code(self):
        result = answer_question("fabric for chbtb017?")
        self.assertIn("Yarn Dyed Pinstripe Play Boy 240 GSM", result["reply"])

    def test_handles_informal_location_question(self):
        result = answer_question("where r u?")
        self.assertIn("based in Pakistan", result["reply"])

    def test_handles_minimum_order_abbreviation(self):
        result = answer_question("min order?")
        self.assertIn("minimum order quantity", result["reply"])

    def test_asks_for_more_detail_when_request_is_unclear(self):
        result = answer_question("help")
        self.assertIn("tell me a little more", result["reply"])

    def test_pricing_question_links_pricing_and_quote_pages(self):
        result = answer_question("football price plz")
        self.assertTrue(any(link["url"] == "/pricing" for link in result["links"]))
        self.assertTrue(any(link["url"] == "/quote" for link in result["links"]))

    def test_sport_name_routes_to_the_matching_product_page(self):
        result = answer_question("show me baseball")
        self.assertTrue(any(link["url"] == "/sports/baseball" for link in result["links"]))

    def test_uniform_price_question_answers_in_chat_with_current_starting_range(self):
        result = answer_question("price of unifrom")
        self.assertIn("$50", result["reply"])
        self.assertIn("$60", result["reply"])
        self.assertIn("10-piece minimum", result["reply"])

    def test_phone_question_includes_both_published_numbers(self):
        result = answer_question("Phone number")
        self.assertIn("+1 (212) 347-1596", result["reply"])
        self.assertIn("+92 316 8833162", result["reply"])

    def test_owner_question_does_not_invent_a_name(self):
        result = answer_question("Tell me ownwer name")
        self.assertIn("don't have a verified owner or founder name", result["reply"])


class ChatbotApiTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_chatbot_api_rejects_missing_message(self):
        response = self.client.post("/api/chatbot", json={})
        self.assertEqual(response.status_code, 400)

    def test_chatbot_api_returns_answer(self):
        response = self.client.post("/api/chatbot", json={"message": "Do you have WRAP certification?"})
        self.assertEqual(response.status_code, 200)
        self.assertIn("WRAP Certified", response.get_json()["reply"])


if __name__ == "__main__":
    unittest.main()
