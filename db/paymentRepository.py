import json
from logic.billing.payment import ticket
from typing import TextIO


class PaymentRepository:
    _instance = None
    file: TextIO
    values: dict[str, float]

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        cls.file = open("data/Payment.json", "a+", encoding="utf-8")
        return cls._instance
        
    
    def save_log(self, ticket : ticket):
        self.values = {"payment_id" : ticket.id, "amount" : ticket.cost}
        json.dump(self.values, self.file, encoding="utf-8")