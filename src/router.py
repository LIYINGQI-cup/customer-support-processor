# src/router.py
import logging
from src.models import Ticket

logger = logging.getLogger(__name__)


class Router:
    ROUTES = {
        "technical": {"branch": "Technical Support", "sla": "2 hours"},
        "billing": {"branch": "Billing Department", "sla": "24 hours"},
        "complaint": {"branch": "Customer Experience", "sla": "1 hour"},
        "general": {"branch": "Customer Service", "sla": "48 hours"}
    }
    
    async def route(self, ticket: Ticket):
        category = ticket.classification.category
        route = self.ROUTES.get(category, self.ROUTES["general"])
        logger.info(f" [Routing] Decision: {route['branch']}")
        logger.info(f"   → SLA: {route['sla']}")
        return route["branch"]