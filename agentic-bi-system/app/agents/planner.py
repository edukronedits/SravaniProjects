"""
Planner agent for Agentic Business Intelligence System.

Creates execution plans for business queries and tasks.
"""

import logging
from typing import Dict, List, Optional, Any
from app.utils.logger import logger

class PlannerAgent:
    """
    Agent responsible for planning business intelligence tasks.
    """

    def __init__(self):
        self.query_types = {
            'data_analysis': ['explore', 'aggregate', 'filter'],
            'trend_analysis': ['time_series', 'forecasting'],
            'comparison': ['benchmark', 'correlation'],
            'anomaly_detection': ['outlier_detection', 'pattern_recognition']
        }

    async def create_plan(self, query: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Create an execution plan for a business query.

        Args:
            query: Natural language query.
            context: Additional context.

        Returns:
            Dict with execution plan.
        """
        try:
            logger.info(f"Creating plan for query: {query[:50]}...")

            # Analyze query type
            query_type = self._classify_query(query)

            # Determine required steps
            steps = self._generate_steps(query_type, query)

            # Identify data sources
            data_sources = self._identify_data_sources(query, context)

            # Estimate complexity
            complexity = self._estimate_complexity(steps, data_sources)

            plan = {
                'query': query,
                'query_type': query_type,
                'steps': steps,
                'data_sources': data_sources,
                'complexity': complexity,
                'estimated_time': self._estimate_time(complexity),
                'risks': self._identify_risks(steps)
            }

            logger.info(f"Plan created with {len(steps)} steps, complexity: {complexity}")
            return plan

        except Exception as e:
            logger.error(f"Error creating plan: {e}", exc_info=True)
            return {
                'query': query,
                'error': str(e),
                'steps': []
            }

    async def create_insight_plan(self, data_source: Optional[str] = None,
                                query: Optional[str] = None,
                                insight_type: Optional[str] = None) -> Dict[str, Any]:
        """
        Create a plan for generating insights.

        Args:
            data_source: Data source to analyze.
            query: Specific query.
            insight_type: Type of insights.

        Returns:
            Dict with insight generation plan.
        """
        try:
            plan = {
                'task_type': 'insight_generation',
                'data_source': data_source,
                'query': query,
                'insight_type': insight_type or 'general',
                'steps': [
                    'data_loading',
                    'data_preprocessing',
                    'feature_engineering',
                    'model_selection',
                    'insight_extraction',
                    'validation'
                ]
            }

            return plan

        except Exception as e:
            logger.error(f"Error creating insight plan: {e}", exc_info=True)
            return {'error': str(e)}

    async def create_report_plan(self, title: str, sections: List[str], 
                               data_sources: List[str]) -> Dict[str, Any]:
        """
        Create a plan for generating reports.

        Args:
            title: Report title.
            sections: Report sections.
            data_sources: Data sources.

        Returns:
            Dict with report generation plan.
        """
        try:
            plan = {
                'task_type': 'report_generation',
                'title': title,
                'sections': sections,
                'data_sources': data_sources,
                'steps': [
                    'gather_data',
                    'analyze_sections',
                    'generate_content',
                    'format_report',
                    'validate_report'
                ]
            }

            return plan

        except Exception as e:
            logger.error(f"Error creating report plan: {e}", exc_info=True)
            return {'error': str(e)}

    def _classify_query(self, query: str) -> str:
        """Classify the type of business query."""
        try:
            query_lower = query.lower()

            if any(word in query_lower for word in ['trend', 'over time', 'growth', 'decline']):
                return 'trend_analysis'
            elif any(word in query_lower for word in ['compare', 'vs', 'versus', 'difference']):
                return 'comparison'
            elif any(word in query_lower for word in ['anomaly', 'outlier', 'unusual']):
                return 'anomaly_detection'
            else:
                return 'data_analysis'

        except Exception as e:
            logger.error(f"Error classifying query: {e}", exc_info=True)
            return 'data_analysis'

    def _generate_steps(self, query_type: str, query: str) -> List[str]:
        """Generate execution steps based on query type."""
        try:
            base_steps = ['parse_query', 'identify_data', 'execute_analysis']

            if query_type in self.query_types:
                base_steps.extend(self.query_types[query_type])

            base_steps.extend(['format_results', 'validate_output'])

            return base_steps

        except Exception as e:
            logger.error(f"Error generating steps: {e}", exc_info=True)
            return ['parse_query', 'execute_analysis', 'format_results']

    def _identify_data_sources(self, query: str, context: Optional[Dict[str, Any]]) -> List[str]:
        """Identify relevant data sources for the query."""
        try:
            sources = []

            # Extract keywords that might indicate data sources
            data_keywords = {
                'sales': 'sales_database',
                'customer': 'customer_database',
                'inventory': 'inventory_system',
                'financial': 'financial_records'
            }

            query_lower = query.lower()
            for keyword, source in data_keywords.items():
                if keyword in query_lower:
                    sources.append(source)

            # Add context sources
            if context and 'data_sources' in context:
                sources.extend(context['data_sources'])

            return list(set(sources)) if sources else ['default_database']

        except Exception as e:
            logger.error(f"Error identifying data sources: {e}", exc_info=True)
            return ['default_database']

    def _estimate_complexity(self, steps: List[str], data_sources: List[str]) -> str:
        """Estimate the complexity of the plan."""
        try:
            step_count = len(steps)
            source_count = len(data_sources)

            if step_count > 5 or source_count > 3:
                return 'high'
            elif step_count > 3 or source_count > 1:
                return 'medium'
            else:
                return 'low'

        except Exception as e:
            logger.error(f"Error estimating complexity: {e}", exc_info=True)
            return 'medium'

    def _estimate_time(self, complexity: str) -> float:
        """Estimate execution time in seconds."""
        try:
            time_estimates = {'low': 5.0, 'medium': 15.0, 'high': 45.0}
            return time_estimates.get(complexity, 15.0)
        except Exception as e:
            return 15.0

    def _identify_risks(self, steps: List[str]) -> List[str]:
        """Identify potential risks in the execution plan."""
        try:
            risks = []

            if len(steps) > 5:
                risks.append('complex_plan')
            if 'external_api' in steps:
                risks.append('external_dependency')
            if 'large_dataset' in steps:
                risks.append('performance_concern')

            return risks

        except Exception as e:
            logger.error(f"Error identifying risks: {e}", exc_info=True)
            return []

# Global planner instance
planner_agent = PlannerAgent()
