AIRPORT_DATA = {
    "valid_id": "KIX",
    "unknown_id": "XXXX",
    "lowercase_id": "kix",
}

EXPECTED_AIRPORT = {
    "id": "KIX",
    "name": "Kansai International Airport",
    "city": "Osaka",
    "country": "Japan",
    "iata": "KIX",
    "icao": "RJBB",
}

DISTANCE_DATA = {
    "valid": {"from": "KIX", "to": "NRT"},
    "missing_to": {"from": "KIX"},
    "invalid_codes": {"from": "XXX", "to": "YYY"},
}