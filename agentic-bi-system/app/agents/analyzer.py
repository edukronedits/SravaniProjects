"""
Analyzer agent for Agentic Business Intelligence System.

Analyzes results and provides insights and recommendations.
"""

import logging
from typing import Dict, List, Optional, Any
from app.utils.logger import logger

class AnalyzerAgent:
    """
    Agent responsible for analyzing results and generating insights.
    """

    def __init__(self):
        self.analysis_types = [
            'statistical_analysis',
            'trend_analysis',
            'correlation_analysis',
            'anomaly_detection',
            'predictive_analysis'
        ]

    async def analyze_results(self, results: Dict[str, Any], original_query: str) -> Dict[str, Any]:
        """
        Analyze execution results and provide insights.

        Args:
            results: Execution results from executor.
            original_query: Original user query.

        Returns:
            Dict with analysis and insights.
        """
        try:
            logger.info("Analyzing execution results")

            analysis = {
                'query_relevance': self._assess_query_relevance(results, original_query),
                'data_quality': self._assess_data_quality(results),
                'insights': self._extract_insights(results),
                'recommendations': self._generate_recommendations(results),
                'confidence_score': self._calculate_analysis_confidence(results)
            }

            logger.info(f"Analysis completed with {len(analysis.get('insights', []))} insights")
            return analysis

        except Exception as e:
            logger.error(f"Error analyzing results: {e}", exc_info=True)
            return {'error': str(e)}

    async def analyze_insights(self, insights: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Analyze the quality and usefulness of generated insights.

        Args:
            insights: List of generated insights.

        Returns:
            Dict with insight analysis.
        """
        try:
            analysis = {
                'total_insights': len(insights),
                'quality_scores': [],
                'categories': {},
                'actionable_insights': 0
            }

            for insight in insights:
                quality_score = self._score_insight_quality(insight)
                analysis['quality_scores'].append(quality_score)

                category = insight.get('type', 'general')
                analysis['categories'][category] = analysis['categories'].get(category, 0) + 1

                if insight.get('actionable', False):
                    analysis['actionable_insights'] += 1

            if analysis['quality_scores']:
                analysis['average_quality'] = sum(analysis['quality_scores']) / len(analysis['quality_scores'])

            return analysis

        except Exception as e:
            logger.error(f"Error analyzing insights: {e}", exc_info=True)
            return {'error': str(e)}

    def _assess_query_relevance(self, results: Dict[str, Any], query: str) -> float:
        """
        Assess how well the results match the original query.

        Args:
            results: Execution results.
            query: Original query.

        Returns:
            float: Relevance score (0-1).
        """
        try:
            # Simple relevance assessment
            executed_steps = results.get('executed_steps', [])
            if not executed_steps:
                return 0.0

            successful_steps = sum(1 for step in executed_steps if step.get('result', {}).get('success', False))
            relevance = successful_steps / len(executed_steps)

            return min(1.0, relevance)

        except Exception as e:
            logger.error(f"Error assessing query relevance: {e}", exc_info=True)
            return 0.5

    def _assess_data_quality(self, results: Dict[str, Any]) -> Dict[str, Any]:
        """
        Assess the quality of data used in analysis.

        Args:
            results: Execution results.

        Returns:
            Dict with data quality metrics.
        """
        try:
            quality = {
                'data_found': results.get('data_found', False),
                'completeness': 0.8,  # Placeholder
                'accuracy': 0.9,      # Placeholder
                'timeliness': 0.7     # Placeholder
            }

            quality['overall_score'] = sum(quality.values()) / len(quality)

            return quality

        except Exception as e:
            logger.error(f"Error assessing data quality: {e}", exc_info=True)
            return {'overall_score': 0.5}

    def _extract_insights(self, results: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Extract insights from execution results.

        Args:
            results: Execution results.

        Returns:
            List of insights.
        """
        try:
            insights = []

            # Extract insights from executed steps
            executed_steps = results.get('executed_steps', [])

            for step_result in executed_steps:
                step_insights = self._extract_step_insights(step_result)
                insights.extend(step_insights)

            return insights

        except Exception as e:
            logger.error(f"Error extracting insights: {e}", exc_info=True)
            return []

    def _generate_recommendations(self, results: Dict[str, Any]) -> List[str]:
        """
        Generate recommendations based on results.

        Args:
            results: Execution results.

        Returns:
            List of recommendations.
        """
        try:
            recommendations = []

            if not results.get('data_found'):
                recommendations.append("Consider expanding data sources")

            if not results.get('analysis_performed'):
                recommendations.append("Additional analysis may be beneficial")

            if results.get('execution_time', 0) > 60:
                recommendations.append("Consider optimizing query performance")

            return recommendations

        except Exception as e:
            logger.error(f"Error generating recommendations: {e}", exc_info=True)
            return ["Review results manually"]

    def _calculate_analysis_confidence(self, results: Dict[str, Any]) -> float:
        """
        Calculate confidence score for the analysis.

        Args:
            results: Execution results.

        Returns:
            float: Confidence score (0-1).
        """
        try:
            confidence_factors = []

            if results.get('data_found'):
                confidence_factors.append(0.8)
            if results.get('analysis_performed'):
                confidence_factors.append(0.9)
            if results.get('insights_generated'):
                confidence_factors.append(0.85)

            if confidence_factors:
                return sum(confidence_factors) / len(confidence_factors)
            else:
                return 0.5

        except Exception as e:
            logger.error(f"Error calculating analysis confidence: {e}", exc_info=True)
            return 0.5

    def _extract_step_insights(self, step_result: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Extract insights from a single step result."""
        try:
            insights = []
            result = step_result.get('result', {})

            if result.get('success') and 'insights' in result:
                for insight in result['insights']:
                    insights.append({
                        'title': insight.get('title', 'Analysis Insight'),
                        'description': insight.get('description', ''),
                        'confidence': insight.get('confidence', 0.7),
                        'type': insight.get('type', 'analysis'),
                        'source': step_result.get('step', 'unknown')
                    })

            return insights

        except Exception as e:
            logger.error(f"Error extracting step insights: {e}", exc_info=True)
            return []

    def _score_insight_quality(self, insight: Dict[str, Any]) -> float:
        """
        Score the quality of an insight.

        Args:
            insight: Insight dictionary.

        Returns:
            float: Quality score (0-1).
        """
        try:
            score = 0.5  # Base score

            if insight.get('confidence', 0) > 0.7:
                score += 0.2
            if insight.get('description'):
                score += 0.1
            if insight.get('actionable', False):
                score += 0.2

            return min(1.0, score)

        except Exception as e:
            return 0.5

# Global analyzer instance
analyzer_agent = AnalyzerAgent()
