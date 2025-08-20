#!/usr/bin/env python3
"""
LLM-Assisted Analysis for Time as Separation Research

Integrates OpenAI API for intelligent analysis of experimental data,
theoretical validation, and research insights generation.
"""

import os
import json
import pandas as pd
import numpy as np
from typing import Dict, List, Optional, Any, Union
from pathlib import Path
import openai
from dataclasses import dataclass
import warnings


@dataclass
class AnalysisRequest:
    """Structure for LLM analysis requests."""
    task_type: str  # 'data_interpretation', 'theory_validation', 'pattern_discovery', 'hypothesis_generation'
    data: Optional[pd.DataFrame] = None
    context: Optional[str] = None
    parameters: Optional[Dict[str, Any]] = None
    system_type: Optional[str] = None  # 'brownian_bead', 'markov_ring', 'rc_ladder'


class TimeSeparationLLMAssistant:
    """LLM-powered research assistant for Time as Separation investigations."""
    
    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-4"):
        """
        Initialize LLM assistant.
        
        Args:
            api_key: OpenAI API key (reads from OPENAI_API_KEY env var if None)
            model: OpenAI model to use
        """
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        if not self.api_key:
            raise ValueError("OpenAI API key required. Set OPENAI_API_KEY environment variable.")
        
        openai.api_key = self.api_key
        self.model = model
        
        # Research context for the LLM
        self.research_context = """
        You are an expert physicist and data scientist analyzing the "Time as Separation" thesis:
        
        CORE THESIS: Time's macroscopic arrow is the dissipation of separation S.
        
        KEY EQUATIONS:
        - Separation: S = k_B T * D(p_t||π) (KL divergence from equilibrium)
        - Arrow relation: dS/dt = -T*σ(t) ≤ 0, where σ(t) ≥ 0 is entropy production
        - Conservation: k_B T * D(t) + ∫₀ᵗ T*σ(τ)dτ = constant
        
        PHYSICAL SYSTEMS:
        1. Brownian bead: Overdamped Langevin after trap displacement
        2. Markov ring: Discrete diffusion on graph
        3. RC ladder: Electrical circuit with voltage gradients
        
        VALIDATION CRITERIA:
        - Monotonic decay of separation S(t)
        - Identity σ(t) = -dS/dt within tolerance
        - Energy conservation within measurement precision
        - Cross-platform unified S-σ relationships
        """

    def analyze_data_patterns(self, request: AnalysisRequest) -> Dict[str, Any]:
        """
        Analyze experimental/computational data for patterns and insights.
        
        Args:
            request: Analysis request with data and context
            
        Returns:
            Dictionary with analysis results and insights
        """
        if request.data is None:
            return {"error": "No data provided for analysis"}
        
        # Prepare data summary for LLM
        data_summary = self._create_data_summary(request.data, request.system_type)
        
        # Construct prompt
        prompt = f"""
        {self.research_context}
        
        ANALYSIS TASK: Analyze the following {request.system_type} experimental data for patterns, anomalies, and insights.
        
        DATA SUMMARY:
        {data_summary}
        
        Please provide:
        1. Key patterns observed in the data
        2. Validation of theoretical predictions
        3. Anomalies or deviations requiring investigation
        4. Statistical insights and trends
        5. Recommendations for further analysis
        6. Physical interpretation of results
        
        Format as structured JSON with sections for each point.
        """
        
        try:
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1,  # Low temperature for analytical consistency
                max_tokens=2000
            )
            
            analysis_text = response.choices[0].message.content
            
            # Try to parse as JSON, fallback to structured text
            try:
                analysis_json = json.loads(analysis_text)
            except json.JSONDecodeError:
                analysis_json = {"analysis": analysis_text}
            
            return {
                "success": True,
                "analysis": analysis_json,
                "data_summary": data_summary,
                "system_type": request.system_type,
                "tokens_used": response.usage.total_tokens
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "data_summary": data_summary
            }

    def validate_theoretical_predictions(self, request: AnalysisRequest) -> Dict[str, Any]:
        """
        Compare experimental data against theoretical predictions.
        
        Args:
            request: Analysis request with data and theoretical context
            
        Returns:
            Validation results and theoretical insights
        """
        if request.data is None:
            return {"error": "No data provided for validation"}
        
        # Calculate validation metrics
        validation_metrics = self._calculate_validation_metrics(request.data)
        data_summary = self._create_data_summary(request.data, request.system_type)
        
        prompt = f"""
        {self.research_context}
        
        VALIDATION TASK: Compare experimental data against theoretical predictions for {request.system_type}.
        
        DATA SUMMARY:
        {data_summary}
        
        VALIDATION METRICS:
        {json.dumps(validation_metrics, indent=2)}
        
        Please assess:
        1. How well the data matches theoretical predictions
        2. Statistical significance of agreement/disagreement
        3. Physical interpretation of any deviations
        4. Suggestions for improving theoretical model
        5. Experimental design recommendations
        6. Confidence in the "Time as Separation" thesis validation
        
        Provide quantitative assessments where possible.
        """
        
        try:
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1,
                max_tokens=2000
            )
            
            validation_text = response.choices[0].message.content
            
            return {
                "success": True,
                "validation": validation_text,
                "metrics": validation_metrics,
                "data_summary": data_summary,
                "tokens_used": response.usage.total_tokens
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "metrics": validation_metrics
            }

    def discover_cross_platform_patterns(self, datasets: Dict[str, pd.DataFrame]) -> Dict[str, Any]:
        """
        Analyze patterns across multiple physical systems.
        
        Args:
            datasets: Dictionary of {system_name: dataframe}
            
        Returns:
            Cross-platform analysis results
        """
        # Create unified summary
        unified_summary = {}
        for system, df in datasets.items():
            unified_summary[system] = self._create_data_summary(df, system)
        
        prompt = f"""
        {self.research_context}
        
        CROSS-PLATFORM ANALYSIS: Compare patterns across multiple physical systems implementing the "Time as Separation" thesis.
        
        SYSTEMS DATA:
        {json.dumps(unified_summary, indent=2)}
        
        Please analyze:
        1. Universal patterns across all systems
        2. System-specific behaviors and deviations
        3. Evidence for unified S-σ relationship
        4. Scaling laws and dimensionless relationships
        5. Robustness of the theoretical framework
        6. Recommendations for additional systems to test
        7. Implications for the fundamental nature of time
        
        Focus on quantitative comparisons and physical insights.
        """
        
        try:
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2,
                max_tokens=2500
            )
            
            analysis_text = response.choices[0].message.content
            
            return {
                "success": True,
                "cross_platform_analysis": analysis_text,
                "systems_analyzed": list(datasets.keys()),
                "data_summaries": unified_summary,
                "tokens_used": response.usage.total_tokens
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "systems_analyzed": list(datasets.keys())
            }

    def generate_research_hypotheses(self, context: str, current_findings: Optional[str] = None) -> Dict[str, Any]:
        """
        Generate new research hypotheses and experimental directions.
        
        Args:
            context: Research context and current understanding
            current_findings: Summary of current experimental findings
            
        Returns:
            Generated hypotheses and research directions
        """
        prompt = f"""
        {self.research_context}
        
        HYPOTHESIS GENERATION: Based on current research context and findings, generate novel hypotheses and experimental directions for advancing the "Time as Separation" thesis.
        
        CURRENT CONTEXT:
        {context}
        
        CURRENT FINDINGS:
        {current_findings or "Initial validation studies"}
        
        Please generate:
        1. 3-5 testable hypotheses extending the current work
        2. Specific experimental protocols to test each hypothesis
        3. Theoretical predictions for each experiment
        4. Potential applications and implications
        5. Risk assessment and alternative interpretations
        6. Resource requirements and feasibility analysis
        
        Focus on novel, high-impact directions that could advance understanding of time's fundamental nature.
        """
        
        try:
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,  # Higher temperature for creative hypothesis generation
                max_tokens=3000
            )
            
            hypotheses_text = response.choices[0].message.content
            
            return {
                "success": True,
                "hypotheses": hypotheses_text,
                "context": context,
                "tokens_used": response.usage.total_tokens
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "context": context
            }

    def _create_data_summary(self, df: pd.DataFrame, system_type: Optional[str] = None) -> str:
        """Create concise data summary for LLM analysis."""
        summary = f"""
        System: {system_type or 'Unknown'}
        Data points: {len(df)}
        Time range: {df['t_s'].min():.3f} - {df['t_s'].max():.3f} seconds
        
        Key variables:
        """
        
        # Statistical summary of key columns
        key_columns = ['separation_S', 'entropy_production_sigma', 'kBTD_J', 'integral_Tsigma_J']
        for col in key_columns:
            if col in df.columns:
                data = df[col].dropna()
                if len(data) > 0:
                    summary += f"- {col}: {data.min():.3e} - {data.max():.3e} (mean: {data.mean():.3e})\n"
        
        # Basic validation checks
        if 'separation_S' in df.columns:
            is_monotonic = df['separation_S'].is_monotonic_decreasing
            summary += f"- Separation monotonic decay: {is_monotonic}\n"
        
        if all(col in df.columns for col in ['kBTD_J', 'integral_Tsigma_J']):
            total_energy = df['kBTD_J'] + df['integral_Tsigma_J']
            energy_variation = (total_energy.max() - total_energy.min()) / total_energy.mean()
            summary += f"- Energy conservation error: {energy_variation:.3e}\n"
        
        return summary

    def _calculate_validation_metrics(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Calculate quantitative validation metrics."""
        metrics = {}
        
        # Energy conservation validation
        if all(col in df.columns for col in ['kBTD_J', 'integral_Tsigma_J']):
            total_energy = df['kBTD_J'] + df['integral_Tsigma_J']
            metrics['energy_conservation'] = {
                'mean_energy': float(total_energy.mean()),
                'max_deviation': float(abs(total_energy - total_energy.mean()).max()),
                'relative_error': float((total_energy.max() - total_energy.min()) / total_energy.mean())
            }
        
        # Separation decay validation
        if 'separation_S' in df.columns:
            metrics['separation_decay'] = {
                'initial_value': float(df['separation_S'].iloc[0]),
                'final_value': float(df['separation_S'].iloc[-1]),
                'decay_ratio': float(df['separation_S'].iloc[-1] / df['separation_S'].iloc[0]),
                'monotonic': bool(df['separation_S'].is_monotonic_decreasing)
            }
        
        # σ = -dS/dt validation
        if all(col in df.columns for col in ['t_s', 'separation_S', 'entropy_production_sigma']):
            dt = np.diff(df['t_s'])
            dS_dt = -np.diff(df['separation_S']) / dt
            sigma_measured = df['entropy_production_sigma'].iloc[:-1].values
            
            if len(dS_dt) > 0 and len(sigma_measured) > 0:
                max_deviation = abs(dS_dt - sigma_measured).max()
                relative_error = max_deviation / abs(sigma_measured).mean() if abs(sigma_measured).mean() > 0 else float('inf')
                
                metrics['sigma_dS_relationship'] = {
                    'max_deviation': float(max_deviation),
                    'relative_error': float(relative_error),
                    'correlation': float(np.corrcoef(dS_dt, sigma_measured)[0, 1])
                }
        
        return metrics


def analyze_experimental_data(data_file: Union[str, Path], system_type: str = 'brownian_bead',
                            api_key: Optional[str] = None) -> Dict[str, Any]:
    """Convenience function for analyzing experimental data with LLM assistance."""
    
    try:
        df = pd.read_csv(data_file)
        
        assistant = TimeSeparationLLMAssistant(api_key=api_key)
        
        request = AnalysisRequest(
            task_type='data_interpretation',
            data=df,
            system_type=system_type,
            context=f"Analysis of {system_type} experimental data from {data_file}"
        )
        
        # Perform analysis
        pattern_analysis = assistant.analyze_data_patterns(request)
        validation_analysis = assistant.validate_theoretical_predictions(request)
        
        return {
            "file_analyzed": str(data_file),
            "system_type": system_type,
            "pattern_analysis": pattern_analysis,
            "validation_analysis": validation_analysis,
            "timestamp": pd.Timestamp.now().isoformat()
        }
        
    except Exception as e:
        return {
            "error": f"Failed to analyze {data_file}: {str(e)}",
            "file_analyzed": str(data_file)
        }


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="LLM-assisted analysis for Time as Separation research")
    parser.add_argument("data_file", help="CSV data file to analyze")
    parser.add_argument("--system", default="brownian_bead", 
                       choices=["brownian_bead", "markov_ring", "rc_ladder"],
                       help="Physical system type")
    parser.add_argument("--output", help="Output file for analysis results")
    
    args = parser.parse_args()
    
    # Check for API key
    if not os.getenv('OPENAI_API_KEY'):
        print("Warning: OPENAI_API_KEY not found. Set this environment variable to use LLM analysis.")
        print("Example: export OPENAI_API_KEY='your-api-key-here'")
        exit(1)
    
    # Analyze data
    results = analyze_experimental_data(args.data_file, args.system)
    
    # Output results
    if args.output:
        with open(args.output, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"Analysis saved to {args.output}")
    else:
        print(json.dumps(results, indent=2))