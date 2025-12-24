def classify_signal(text):
    text = text.lower()

    categories = {
        "failure": ["failed", "error", "fault", "crash"],
        "delay": ["delay", "late", "shipment"],
        "alert": ["overheat", "voltage", "drop"],
        "info": ["note", "update"]
    }

    domains = {
        "hardware": ["motor", "pcb", "sensor"],
        "electrical": ["voltage", "node"],
        "logistics": ["shipment", "vendor"],
        "software": ["api", "server"]
    }

    category = "unknown"
    for k, v in categories.items():
        if any(word in text for word in v):
            category = k

    domain = "general"
    for k, v in domains.items():
        if any(word in text for word in v):
            domain = k

    severity = "High" if "failed" in text or "overheat" in text else "Medium"

    keywords = list(set(text.split()))

    return category, domain, severity, keywords
