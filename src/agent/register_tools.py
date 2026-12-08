from src.agent.tool_registry import ToolRegistry
from src.agent.customer_operations import update_customer_status
from src.agent.business_tools import (
    search_knowledge_base,
    classify_support_ticket,
    analyze_business_document,
    get_customer_summary,
    get_city_summary,
    predict_customer_churn
)


def create_tool_registry():
    registry = ToolRegistry()

    registry.register(
        name="search_knowledge_base",
        description="Search company knowledge documents and return a cited answer.",
        function=search_knowledge_base,
        parameters={
            "type": "object",
            "properties": {
                "question": {"type": "string"}
            },
            "required": ["question"]
        }
    )

    registry.register(
        name="classify_support_ticket",
        description="Predict the category of a customer support ticket.",
        function=classify_support_ticket,
        parameters={
            "type": "object",
            "properties": {
                "message": {"type": "string"}
            },
            "required": ["message"]
        }
    )

    registry.register(
        name="analyze_business_document",
        description="Analyze a business document and extract structured information.",
        function=analyze_business_document,
        parameters={
            "type": "object",
            "properties": {
                "file_path": {"type": "string"}
            },
            "required": ["file_path"]
        }
    )

    registry.register(
        name="get_customer_summary",
        description="Get overall customer and revenue statistics.",
        function=get_customer_summary,
        parameters={
            "type": "object",
            "properties": {}
        }
    )

    registry.register(
        name="get_city_summary",
        description="Get customer count and revenue grouped by city.",
        function=get_city_summary,
        parameters={
            "type": "object",
            "properties": {}
        }
    )

    registry.register(
        name="predict_customer_churn",
        description="Predict churn risk for an existing Telco customer using the saved ML model.",
        function=predict_customer_churn,
        parameters={
            "type": "object",
            "properties": {
                "customer_id": {"type": "string"}
            },
            "required": ["customer_id"]
        }
    )

    registry.register(
        name="update_customer_status",
        description="Request a customer status update. This operation requires human approval before execution.",
        function=update_customer_status,
        parameters={
            "type": "object",
            "properties": {
                "customer_id": {"type": "string"},
                "status": {
                    "type": "string",
                    "enum": ["active", "inactive", "review"]
                }
            },
            "required": ["customer_id", "status"]
        }
    )

    return registry