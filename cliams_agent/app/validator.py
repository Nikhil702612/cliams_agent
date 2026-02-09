MANDATORY_FIELDS = [
    "policyNumber",
    "policyholderName",
    "incidentDate",
    "incidentLocation",
    "claimType",
    "estimatedDamage",
]


def find_missing_fields(extracted_fields: dict) -> list:
    missing = []
    for field in MANDATORY_FIELDS:
        if field not in extracted_fields:
            missing.append(field)
    return missing
