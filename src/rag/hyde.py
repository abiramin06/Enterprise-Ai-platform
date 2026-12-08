class HyDE:

    def generate_hypothetical_document(self, query):
        query = query.strip()

        if not query:
            raise ValueError("Query cannot be empty.")

        return (
            f"This document explains information about {query}. "
            f"It describes the relevant company policies, procedures, "
            f"guidelines, and responsibilities related to {query}."
        )