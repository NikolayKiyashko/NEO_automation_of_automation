"""
Промты для NEO Core Service
Централизованная система промтов для всех модулей
"""

from .web_analyzer_prompts import WebAnalyzerPrompts
from .framework_generator_prompts import FrameworkGeneratorPrompts
from .ai_analysis_prompts import AIAnalysisPrompts

__all__ = [
    'WebAnalyzerPrompts',
    'FrameworkGeneratorPrompts',
    'AIAnalysisPrompts'
]
