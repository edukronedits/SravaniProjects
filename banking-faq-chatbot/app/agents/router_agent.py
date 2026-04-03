"""
Router Agent for routing queries to appropriate handlers.

Determines the type of query and routes it accordingly.
"""

import logging
from typing import str
from app.utils.logger import logger

class RouterAgent:
    """
    Agent for routing queries based on their type or content.
    """

    def __init__(self):
        self.routes = {
            "faq": ["what", "how", "when", "where", "why"],
            "complaint": ["complaint", "issue", "problem"],
            "general": []
        }

    def route(self, query: str) -> str:
        """
        Route a query to the appropriate handler.

        Args:
            query: The user's query.

        Returns:
            str: The route name (e.g., "faq", "complaint").
        """
        try:
            query_lower = query.lower()

            for route, keywords in self.routes.items():
                if any(keyword in query_lower for keyword in keywords):
                    logger.debug(f"Routed query to {route}")
                    return route

            # Default route
            logger.debug("Routed query to default")
            return "general"

        except Exception as e:
            logger.error(f"Error routing query: {e}", exc_info=True)
            return "general"

    def add_route(self, name: str, keywords: List[str]):
        """
        Add a new route with associated keywords.

        Args:
            name: Route name.
            keywords: List of keywords for this route.
        """
        try:
            self.routes[name] = keywords
            logger.info(f"Added route: {name}")
        except Exception as e:
            logger.error(f"Error adding route: {e}", exc_info=True)

    def get_routes(self) -> Dict[str, List[str]]:
        """
        Get all available routes.

        Returns:
            Dict[str, List[str]]: Dictionary of routes and keywords.
        """
        return self.routes.copy()

    def validate_route(self, route: str) -> bool:
        """
        Validate if a route exists.

        Args:
            route: Route name.

        Returns:
            bool: True if route exists.
        """
        return route in self.routes

    def get_route_stats(self) -> Dict[str, int]:
        """
        Get statistics about route usage.

        Returns:
            Dict[str, int]: Route usage counts (placeholder).
        """
        # In production, track actual usage
        return {route: 0 for route in self.routes}
