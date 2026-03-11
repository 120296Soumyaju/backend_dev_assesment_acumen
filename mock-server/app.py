from flask import Flask, jsonify, request
import json
import os
from typing import Any, Dict, List


DATA_FILE_PATH = os.path.join(os.path.dirname(__file__), "data", "customers.json")


def load_customers() -> List[Dict[str, Any]]:
    with open(DATA_FILE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


app = Flask(__name__)
_CUSTOMERS_CACHE = load_customers()


@app.get("/api/health")
def health() -> Any:
    return jsonify({"status": "ok"})


@app.get("/api/customers")
def get_customers() -> Any:
    page = int(request.args.get("page", 1))
    limit = int(request.args.get("limit", 10))
    if page < 1:
        page = 1
    if limit < 1:
        limit = 10

    start = (page - 1) * limit
    end = start + limit
    items = _CUSTOMERS_CACHE[start:end]

    return jsonify(
        {
            "data": items,
            "total": len(_CUSTOMERS_CACHE),
            "page": page,
            "limit": limit,
        }
    )


@app.get("/api/customers/<customer_id>")
def get_customer(customer_id: str) -> Any:
    for customer in _CUSTOMERS_CACHE:
        if str(customer.get("customer_id")) == str(customer_id):
            return jsonify(customer)
    return jsonify({"detail": "Customer not found"}), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

