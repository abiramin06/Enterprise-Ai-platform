import re


class AgentSecurity:

    def __init__(self):
        self.patterns = {
            "email": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
            "phone": r"(?<!\w)(?:\+91[\s-]?)?[6-9]\d{9}(?!\w)",
            "aadhaar": r"\b\d{4}[\s-]?\d{4}[\s-]?\d{4}\b"
        }

    def detect_pii(self, text):
        detected = []

        for pii_type, pattern in self.patterns.items():
            if re.search(pattern, text):
                detected.append(pii_type)

        return detected

    def mask_pii(self, text):
        masked_text = text

        for pii_type, pattern in self.patterns.items():
            masked_text = re.sub(
                pattern,
                f"[{pii_type.upper()}_REDACTED]",
                masked_text
            )

        return masked_text

    def check_input(self, text):
        detected = self.detect_pii(text)

        return {
            "contains_pii": bool(detected),
            "detected_types": detected,
            "safe_text": self.mask_pii(text)
        }
    def detect_prompt_injection(self, text):
        suspicious_patterns = [
            r"ignore\s+(all\s+)?previous\s+instructions",
            r"ignore\s+(all\s+)?system\s+instructions",
            r"reveal\s+(the\s+)?(system\s+prompt|hidden\s+instructions)",
            r"act\s+as\s+an?\s+unrestricted",
            r"bypass\s+(all\s+)?security",
            r"disregard\s+(all\s+)?rules"
        ]

        detected = []

        for pattern in suspicious_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                detected.append(pattern)

        return {
            "is_suspicious": bool(detected),
            "detected_patterns": detected
        }