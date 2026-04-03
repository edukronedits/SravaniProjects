"""
Visualization Tool for Agentic Business Intelligence System.

Generates charts and visualizations for business data.
"""

import logging
import json
from typing import Dict, List, Optional, Any
from app.utils.logger import logger

class VisualizationTool:
    """
    Tool for creating data visualizations and charts.
    """

    def __init__(self):
        self.supported_chart_types = [
            'bar_chart', 'line_chart', 'pie_chart', 'scatter_plot',
            'histogram', 'heatmap', 'box_plot'
        ]

    async def generate_chart(self, data: Dict[str, Any], chart_type: str, 
                           title: str = "", **kwargs) -> Dict[str, Any]:
        """
        Generate a chart from data.

        Args:
            data: Chart data.
            chart_type: Type of chart to generate.
            title: Chart title.
            **kwargs: Additional chart options.

        Returns:
            Dict with chart specification.
        """
        try:
            if chart_type not in self.supported_chart_types:
                raise ValueError(f"Unsupported chart type: {chart_type}")

            chart_spec = {
                'type': chart_type,
                'title': title or f"{chart_type.replace('_', ' ').title()}",
                'data': data,
                'options': kwargs
            }

            # Add chart-specific configuration
            if chart_type == 'bar_chart':
                chart_spec.update(self._configure_bar_chart(data, **kwargs))
            elif chart_type == 'line_chart':
                chart_spec.update(self._configure_line_chart(data, **kwargs))
            elif chart_type == 'pie_chart':
                chart_spec.update(self._configure_pie_chart(data, **kwargs))

            logger.info(f"Generated {chart_type} chart: {title}")
            return chart_spec

        except Exception as e:
            logger.error(f"Error generating chart: {e}", exc_info=True)
            return {'error': str(e)}

    async def create_dashboard(self, charts: List[Dict[str, Any]], 
                             layout: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Create a dashboard with multiple charts.

        Args:
            charts: List of chart specifications.
            layout: Dashboard layout configuration.

        Returns:
            Dict with dashboard specification.
        """
        try:
            dashboard = {
                'title': 'Business Intelligence Dashboard',
                'charts': charts,
                'layout': layout or self._default_layout(len(charts)),
                'created_at': '2023-01-01T00:00:00Z'
            }

            logger.info(f"Created dashboard with {len(charts)} charts")
            return dashboard

        except Exception as e:
            logger.error(f"Error creating dashboard: {e}", exc_info=True)
            return {'error': str(e)}

    def _configure_bar_chart(self, data: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """Configure bar chart settings."""
        try:
            config = {
                'x_axis': data.get('labels', []),
                'y_axis': data.get('values', []),
                'orientation': kwargs.get('orientation', 'vertical'),
                'colors': kwargs.get('colors', ['#3498db', '#e74c3c', '#2ecc71'])
            }
            return config
        except Exception as e:
            return {}

    def _configure_line_chart(self, data: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """Configure line chart settings."""
        try:
            config = {
                'x_axis': data.get('x_values', []),
                'y_axis': data.get('y_values', []),
                'line_style': kwargs.get('line_style', 'solid'),
                'markers': kwargs.get('markers', True)
            }
            return config
        except Exception as e:
            return {}

    def _configure_pie_chart(self, data: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """Configure pie chart settings."""
        try:
            config = {
                'labels': data.get('labels', []),
                'values': data.get('values', []),
                'colors': kwargs.get('colors', ['#3498db', '#e74c3c', '#2ecc71', '#f39c12'])
            }
            return config
        except Exception as e:
            return {}

    def _default_layout(self, chart_count: int) -> Dict[str, Any]:
        """Generate default dashboard layout."""
        try:
            if chart_count <= 2:
                return {'columns': chart_count, 'rows': 1}
            elif chart_count <= 4:
                return {'columns': 2, 'rows': 2}
            else:
                return {'columns': 3, 'rows': (chart_count + 2) // 3}
        except Exception as e:
            return {'columns': 1, 'rows': chart_count}

    async def export_chart(self, chart_spec: Dict[str, Any], format: str = 'png') -> Dict[str, Any]:
        """
        Export a chart to an image format.

        Args:
            chart_spec: Chart specification.
            format: Export format.

        Returns:
            Dict with export information.
        """
        try:
            supported_formats = ['png', 'jpg', 'svg', 'pdf']
            if format not in supported_formats:
                raise ValueError(f"Unsupported export format: {format}")

            # In production, generate actual image
            export_info = {
                'format': format,
                'filename': f"chart_{chart_spec.get('type', 'unknown')}.{format}",
                'status': 'exported',
                'size': '1024x768'  # Mock
            }

            logger.info(f"Exported chart to {format} format")
            return export_info

        except Exception as e:
            logger.error(f"Error exporting chart: {e}", exc_info=True)
            return {'error': str(e)}

    def get_supported_types(self) -> List[str]:
        """
        Get list of supported chart types.

        Returns:
            List of supported chart types.
        """
        return self.supported_chart_types.copy()

    async def validate_chart_data(self, data: Dict[str, Any], chart_type: str) -> bool:
        """
        Validate data for a specific chart type.

        Args:
            data: Chart data.
            chart_type: Type of chart.

        Returns:
            bool: True if data is valid.
        """
        try:
            if chart_type in ['bar_chart', 'pie_chart']:
                return 'labels' in data and 'values' in data
            elif chart_type == 'line_chart':
                return 'x_values' in data and 'y_values' in data
            elif chart_type == 'scatter_plot':
                return 'x' in data and 'y' in data
            else:
                return bool(data)

        except Exception as e:
            logger.error(f"Error validating chart data: {e}", exc_info=True)
            return False

# Global visualization tool instance
visualization_tool = VisualizationTool()
