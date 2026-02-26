"""
Locustfile for load testing store_manager.py
SPDX - License - Identifier: LGPL - 3.0 - or -later
Auteurs : Gabriel C. Ullmann, Fabio Petrillo, 2025
"""
import random
from locust import HttpUser, task, between

class FlaskAPIUser(HttpUser):
    # Wait time between requests (1-3 seconds)
    wait_time = between(1, 3)
    
    def on_start(self):
        """Called every time a Locust user spawns"""
        print("Welcome, user!")

     # Proportion d'exécution 1:1:1, ce qui signifie : 1/3, 1/3, 1/3 (30 % des appels à chacun)
    @task(1) 
    def orders(self):
        """Test POST /orders endpoint (write)"""
        random_id = random.randrange(1, 3)
        random_id2 = random.randrange(1, 3)
        random_id3 = random.randrange(1, 5)
        mock_order = {
            "user_id": random_id,
            "items": [{"product_id": random_id2, "quantity": random_id3}] 
        }   

        # Ajouter aléatoirement plusieurs articles (30 % des fois)
        if random.randint(1, 10) <= 3:
            random_id = random.randrange(1, 3)
            mock_order["items"].append({"product_id": random_id, "quantity": 1})
            mock_order["items"].append({"product_id": random_id, "quantity": 2})

        with self.client.post(
            "/store-manager-api/orders",
            json=mock_order,
            headers={"Content-Type": "application/json"},
            catch_response=True,
        ) as response:
            if response is None or response.headers is None:
                self.environment.events.request.fire(
                    request_type="POST",
                    name="/store-manager-api/orders",
                    response_time=0,
                    response_length=0,
                    exception=Exception("Aucune réponse (erreur ou timeout)")
                )
                return

            status_code = response.status_code
            content_type = response.headers.get("content-type", "").lower()
            body_text = (response.text or "").strip()

            if 200 <= status_code < 300:
                response.success()
                return

            error_message = body_text or response.reason or "Réponse vide"
            if "application/json" in content_type and body_text:
                try:
                    data = response.json()
                    if isinstance(data, dict):
                        error_message = data.get("error") or data.get("message") or error_message
                except ValueError:
                    pass

            response.failure(f"Erreur : {status_code} - {error_message}")
