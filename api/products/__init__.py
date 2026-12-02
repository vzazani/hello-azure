import json
import azure.functions as func


def main(req: func.HttpRequest) -> func.HttpResponse:
    products = [
        {"id": 1, "name": "Coffee mug", "price": 8.5},
        {"id": 2, "name": "Notebook", "price": 4.0},
        {"id": 3, "name": "Pen set", "price": 3.2},
    ]
    return func.HttpResponse(json.dumps(products), mimetype="application/json")
