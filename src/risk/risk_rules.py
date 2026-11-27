RISK_RULES = {
    "unlimited_liability": {
        "category": "Limitation of Liability", "level": "High",
        "patterns": [r"unlimited liability", r"without limit", r"no (?:aggregate )?liability (?:cap|limit)"]
    },
    "indemnification": {
        "category": "Indemnification", "level": "High",
        "patterns": [r"shall indemnify", r"indemnify and hold harmless", r"unlimited indemn"]
    },
    "automatic_renewal": {
        "category": "Renewal", "level": "Medium",
        "patterns": [r"automatically renew", r"auto-renew", r"renew automatically", r"shall renew unless"]
    },
    "termination_restriction": {
        "category": "Termination", "level": "Medium",
        "patterns": [r"may not terminate", r"cannot terminate", r"only for cause", r"termination fee"]
    },
    "confidentiality": {
        "category": "Confidentiality", "level": "Medium",
        "patterns": [r"perpetual confidentiality", r"all information.*confidential", r"confidentiality obligation.*survive"]
    },
    "assignment": {
        "category": "Assignment", "level": "Medium",
        "patterns": [r"may not assign", r"prior written consent.*assign", r"assignment.*consent"]
    },
}

MISSING_PROVISIONS = {
    "Termination": (r"(?:termination|termination clause|terminate|terminated|expiry|expiration)(?:s)?", "Termination provisions could not be found. Confirm termination rights, notice, and post-termination obligations."),
    "Limitation of Liability": (r"(?:limitation of liability|liability limitation|liability (?:shall be )?(?:cap|limited|excluded)|(?:cap|limit) on liability)", "No limitation-of-liability provision was confidently identified. Confirm whether liability is limited and how exclusions apply."),
    "Governing Law": (r"(?:governing law|choice of law|applicable law|governed by the laws?|jurisdiction and venue)", "No governing-law provision was confidently identified. Confirm applicable law and jurisdiction."),
    "Dispute Resolution": (r"(?:dispute resolution|dispute(?:s)? shall|arbitration|mediation|binding dispute|forum for dispute)", "No dispute-resolution provision was confidently identified. Confirm escalation, arbitration or court procedures."),
}
