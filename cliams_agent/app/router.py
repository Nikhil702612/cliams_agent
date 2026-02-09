def route_claim(fields: dict, missing_fields: list) -> tuple:
    description = fields.get("description", "").lower()
    claim_type = fields.get("claimType", "").lower()
    damage = fields.get("estimatedDamage")

    if missing_fields:
        return "Manual Review", "Mandatory fields are missing."

    if any(word in description for word in ["fraud", "staged", "inconsistent"]):
        return "Investigation Flag", "Suspicious keywords detected."

    if claim_type == "injury":
        return "Specialist Queue", "Injury-related claim."

    if damage and int(damage.replace(",", "")) < 25000:
        return "Fast-track", "Low damage amount."

    return "Manual Review", "Default routing."
