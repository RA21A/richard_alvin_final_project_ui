import os

# ==========================
# LOGIN TEST DATA
# ==========================

LOGIN_DATA = {
    "valid_user": {
        "name": os.getenv("AE_NAME", ""),
        "email": os.getenv("AE_EMAIL", ""),
        "password": os.getenv("AE_PASSWORD", ""),
    },
    "unregistered_user": {"password": "DummyInvalidPassword123!"},
    "error_message": "Your email or password is incorrect!",
}


# ==========================
# SEARCH TEST DATA
# ==========================

SEARCH_DATA = {
    "valid_products": [
        {
            "test_id": "TC-SEARCH-001",
            "keyword": "Blue Top",
            "expected_product": "Blue Top",
        },
        {
            "test_id": "TC-SEARCH-002",
            "keyword": "Men Tshirt",
            "expected_product": "Men Tshirt",
        },
    ],
    "invalid_product": {"test_id": "TC-SEARCH-003", "keyword": "zzqa_no_product_7391"},
}
