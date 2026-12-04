import json
import logging
import os

import azure.functions as func
from azure.data.tables import TableClient


def main(req: func.HttpRequest) -> func.HttpResponse:
    try:
        client = TableClient.from_connection_string(
            os.environ["STORAGE_CONNECTION_STRING"],
            table_name="products",
        )
        entities = client.query_entities("PartitionKey eq 'product'")
        products = [
            {"id": int(e["RowKey"]), "name": e["name"], "price": e["price"]}
            for e in entities
        ]
        products.sort(key=lambda p: p["id"])
        return func.HttpResponse(json.dumps(products), mimetype="application/json")
    except Exception as e:
        logging.exception("Failed to read products")
        return func.HttpResponse(
            json.dumps({"error": "Could not read products"}),
            status_code=500,
            mimetype="application/json",
        )
