"""
Orchestrator agent for Agentic Business Intelligence System.

Coordinates multiple agents to process business queries and generate insights.
"""

import logging
import time
from typing import Dict, List, Optional, Any
from app.agents.planner import planner_agent
from app.agents.executor import executor_agent
from app.agents.analyzer import analyzer_agent
from app.utils.logger import logger

class OrchestratorAgent:
    """
    Main orchestrator that coordinates all agents for business intelligence tasks.
    """

    def __init__(self):
        self.planner = planner_agent
        self.executor = executor_agent
        self.analyzer = analyzer_agent
        self.max_iterations = 5
        self.confidence_threshold = 0.7

    async def process_query(self, query: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Process a natural language business query.

        Args:
            query: Natural language query.
            context: Additional context information.

        Returns:
            Dict with processing results.
        """
        try:
            start_time = time.time()

            logger.info(f"Orchestrator processing query: {query[:100]}...")

            # Step 1: Plan the query processing
            plan = await self.planner.create_plan(query, context)

            # Step 2: Execute the plan
            execution_result = await self.executor.execute_plan(plan)

            # Step 3: Analyze and refine results
            if execution_result.get('needs_analysis', True):
                analysis = await self.analyzer.analyze_results(execution_result, query)
                execution_result.update(analysis)

            # Calculate confidence
            confidence = self._calculate_confidence(execution_result)

            processing_time = time.time() - start_time

            result = {
                'query': query,
                'plan': plan,
                'results': execution_result,
                'confidence': confidence,
                'processing_time': processing_time,
                'timestamp': time.time()
            }

            logger.info(f"Query processed in {processing_time:.2f}s with confidence {confidence:.2f}")
            return result

        except Exception as e:
            logger.error(f"Error in orchestrator processing: {e}", exc_info=True)
            return {
                'error': str(e),
                'query': query,
                'confidence': 0.0,
                'processing_time': time.time() - start_time
            }

    async def generate_insights(self, data_source: Optional[str] = None, 
                               query: Optional[str] = None,
                               insight_type: Optional[str] = None) -> Dict[str, Any]:
        """
        Generate business insights from data.

        Args:
            data_source: Source of data to analyze.
            query: Specific query for insights.
            insight_type: Type of insights to generate.

        Returns:
            Dict with generated insights.
        """
        try:
            start_time = time.time()

            # Create insight generation plan
            insight_plan = await self.planner.create_insight_plan(data_source, query, insight_type)

            # Execute insight generation
            insights = await self.executor.generate_insights(insight_plan)

            # Analyze insight quality
            analysis = await self.analyzer.analyze_insights(insights)

            processing_time = time.time() - start_time

            return {
                'insights': insights,
                'analysis': analysis,
                'data_source': data_source,
                'insight_type': insight_type,
                'processing_time': processing_time,
                'timestamp': time.time()
            }

        except Exception as e:
            logger.error(f"Error generating insights: {e}", exc_info=True)
            return {
                'insights': [],
                'error': str(e),
                'processing_time': time.time() - start_time
            }

    async def generate_report(self, title: str, sections: List[str], 
                            data_sources: List[str], format: str = "pdf") -> Dict[str, Any]:
        """
        Generate a business report.

        Args:
            title: Report title.
            sections: List of sections to include.
            data_sources: Data sources to use.
            format: Report format.

        Returns:
            Dict with report data.
        """
        try:
            start_time = time.time()

            # Plan report generation
            report_plan = await self.planner.create_report_plan(title, sections, data_sources)

            # Generate report content
            report_content = await self.executor.generate_report_content(report_plan)

            # Format report
            formatted_report = await self._format_report(report_content, format)

            processing_time = time.time() - start_time

            return {
                'title': title,
                'sections': report_content,
                'format': format,
                'processing_time': processing_time,
                'timestamp': time.time(),
                'metadata': {
                    'data_sources': data_sources,
                    'section_count': len(sections)
                }
            }

        except Exception as e:
            logger.error(f"Error generating report: {e}", exc_info=True)
            return {
                'title': title,
                'sections': [],
                'error': str(e),
                'processing_time': time.time() - start_time
            }

    def _calculate_confidence(self, results: Dict[str, Any]) -> float:
        """
        Calculate confidence score for results.

        Args:
            results: Execution results.

        Returns:
            float: Confidence score.
        """
        try:
            # Simple confidence calculation based on result completeness
            confidence_factors = []

            if results.get('data_found', False):
                confidence_factors.append(0.8)
            if results.get('analysis_performed', False):
                confidence_factors.append(0.9)
            if results.get('insights_generated', False):
                confidence_factors.append(0.85)

            if confidence_factors:
                return sum(confidence_factors) / len(confidence_factors)
            else:
                return 0.5

        except Exception as e:
            logger.error(f"Error calculating confidence: {e}", exc_info=True)
            return 0.5

    async def _format_report(self, content: Dict[str, Any], format: str) -> Dict[str, Any]:
        """
        Format report content.

        Args:
            content: Report content.
            format: Output format.

        Returns:
            Dict with formatted content.
        """
        try:
            # Placeholder for report formatting
            return {
                'formatted_content': content,
                'format': format,
                'status': 'formatted'
            }
        except Exception as e:
            logger.error(f"Error formatting report: {e}", exc_info=True)
            return {'error': str(e)}

# Global orchestrator instance
orchestrator = OrchestratorAgent()
