class QueryRewriter:

    def rewrite(self, query):
        query = query.strip().lower()

        if not query:
            raise ValueError("Search query cannot be empty.")

        replacements = {
            "how many leaves": "employee leave entitlement",
            "leave days": "employee leave policy",
            "salary details": "employee salary and payroll policy",
            "complaint process": "customer complaint handling procedure",
            "attendance rules": "employee attendance policy"
        }

        for phrase, replacement in replacements.items():
            if phrase in query:
                return replacement

        return query