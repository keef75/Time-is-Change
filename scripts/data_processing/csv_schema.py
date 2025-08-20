#!/usr/bin/env python3
"""
Unified CSV Schema Definition and Validation for Time as Separation Research

Defines the standardized data format for all experimental and computational
analyses across different physical substrates (Brownian bead, Markov ring, RC ladder).
"""

import pandas as pd
import numpy as np
import json
from typing import Dict, List, Optional, Union, Any
from pathlib import Path
import warnings


class TimeSeparationSchema:
    """Unified schema for Time as Separation research data."""
    
    # Standard column definitions
    REQUIRED_COLUMNS = [
        't_s',                      # Time in seconds
        'separation_S',             # Separation functional value
        'entropy_production_sigma', # Entropy production rate (1/s)
    ]
    
    STANDARD_COLUMNS = [
        't_s',                      # Time in seconds
        'observable_primary',       # Primary system observable
        'observable_secondary',     # Secondary observable (optional)
        'separation_S',             # Separation functional value  
        'entropy_production_sigma', # Entropy production rate (1/s)
        'kBTD_J',                  # Thermal energy × KL divergence (Joules)
        'integral_Tsigma_J',       # Integrated dissipation (Joules)
        'spectral_gap_lambda2',    # Spectral gap controlling tempo
        'system_params',           # JSON string of parameters
        'notes'                    # Additional metadata
    ]
    
    # Data types for validation
    COLUMN_TYPES = {
        't_s': float,
        'observable_primary': float,
        'observable_secondary': float,
        'separation_S': float,
        'entropy_production_sigma': float,
        'kBTD_J': float,
        'integral_Tsigma_J': float,
        'spectral_gap_lambda2': float,
        'system_params': str,
        'notes': str
    }
    
    # Physical constraints for validation
    CONSTRAINTS = {
        't_s': {'min': 0.0, 'monotonic': True},
        'separation_S': {'min': 0.0, 'monotonic_decreasing': True},
        'entropy_production_sigma': {'min': 0.0},
        'kBTD_J': {'min': 0.0},
        'integral_Tsigma_J': {'min': 0.0, 'monotonic': True},
        'spectral_gap_lambda2': {'min': 0.0}
    }

    @classmethod
    def validate_dataframe(cls, df: pd.DataFrame, strict: bool = False) -> Dict[str, Any]:
        """
        Validate DataFrame against schema.
        
        Args:
            df: DataFrame to validate
            strict: If True, require all standard columns
            
        Returns:
            Dictionary with validation results
        """
        results = {
            'valid': True,
            'errors': [],
            'warnings': [],
            'missing_columns': [],
            'extra_columns': [],
            'constraint_violations': []
        }
        
        # Check required columns
        missing_required = set(cls.REQUIRED_COLUMNS) - set(df.columns)
        if missing_required:
            results['valid'] = False
            results['errors'].append(f"Missing required columns: {missing_required}")
            results['missing_columns'].extend(missing_required)
        
        # Check for all standard columns if strict
        if strict:
            missing_standard = set(cls.STANDARD_COLUMNS) - set(df.columns)
            if missing_standard:
                results['warnings'].append(f"Missing standard columns: {missing_standard}")
                results['missing_columns'].extend(missing_standard)
        
        # Check for extra columns
        extra_cols = set(df.columns) - set(cls.STANDARD_COLUMNS)
        if extra_cols:
            results['extra_columns'].extend(extra_cols)
            results['warnings'].append(f"Extra columns found: {extra_cols}")
        
        # Validate data types and constraints
        for col in df.columns:
            if col in cls.COLUMN_TYPES:
                # Type validation
                expected_type = cls.COLUMN_TYPES[col]
                if not df[col].dtype.type == expected_type and not pd.api.types.is_numeric_dtype(df[col]):
                    if expected_type in [float, int]:
                        try:
                            df[col] = pd.to_numeric(df[col], errors='coerce')
                        except:
                            results['errors'].append(f"Column {col} cannot be converted to {expected_type}")
                            results['valid'] = False
                
                # Constraint validation
                if col in cls.CONSTRAINTS:
                    violations = cls._check_constraints(df[col], cls.CONSTRAINTS[col], col)
                    if violations:
                        results['constraint_violations'].extend(violations)
                        if any('must be' in v for v in violations):
                            results['valid'] = False
        
        return results

    @classmethod
    def _check_constraints(cls, series: pd.Series, constraints: Dict, col_name: str) -> List[str]:
        """Check physical constraints on a data series."""
        violations = []
        
        if 'min' in constraints:
            min_val = constraints['min']
            if series.min() < min_val:
                violations.append(f"{col_name} has values below minimum {min_val}")
        
        if 'max' in constraints:
            max_val = constraints['max']
            if series.max() > max_val:
                violations.append(f"{col_name} has values above maximum {max_val}")
        
        if constraints.get('monotonic', False):
            if not series.is_monotonic_increasing:
                violations.append(f"{col_name} must be monotonically increasing")
        
        if constraints.get('monotonic_decreasing', False):
            if not series.is_monotonic_decreasing:
                violations.append(f"{col_name} should be monotonically decreasing (physical expectation)")
        
        return violations

    @classmethod
    def create_empty_dataframe(cls) -> pd.DataFrame:
        """Create empty DataFrame with standard schema."""
        return pd.DataFrame(columns=cls.STANDARD_COLUMNS)

    @classmethod
    def validate_identity_conservation(cls, df: pd.DataFrame, tolerance: float = 1e-6) -> Dict[str, Any]:
        """
        Validate the fundamental identity: kBT*D(t) + ∫T*σ(τ)dτ = constant
        
        Args:
            df: DataFrame with required columns
            tolerance: Relative tolerance for identity validation
            
        Returns:
            Dictionary with identity validation results
        """
        results = {
            'identity_valid': False,
            'max_deviation': None,
            'relative_error': None,
            'constant_value': None,
            'error_message': None
        }
        
        required = ['kBTD_J', 'integral_Tsigma_J']
        if not all(col in df.columns for col in required):
            results['error_message'] = f"Missing required columns for identity check: {required}"
            return results
        
        try:
            # Calculate total energy: kBT*D + ∫T*σ
            total_energy = df['kBTD_J'] + df['integral_Tsigma_J']
            
            # Check if constant within tolerance
            mean_energy = total_energy.mean()
            max_deviation = abs(total_energy - mean_energy).max()
            relative_error = max_deviation / mean_energy if mean_energy != 0 else float('inf')
            
            results['constant_value'] = mean_energy
            results['max_deviation'] = max_deviation
            results['relative_error'] = relative_error
            results['identity_valid'] = relative_error < tolerance
            
        except Exception as e:
            results['error_message'] = str(e)
        
        return results

    @classmethod
    def validate_sigma_d_relationship(cls, df: pd.DataFrame, tolerance: float = 1e-6) -> Dict[str, Any]:
        """
        Validate σ(t) = -dD/dt relationship.
        
        Args:
            df: DataFrame with time, separation, and entropy production
            tolerance: Relative tolerance for validation
            
        Returns:
            Dictionary with relationship validation results
        """
        results = {
            'relationship_valid': False,
            'max_deviation': None,
            'relative_error': None,
            'error_message': None
        }
        
        required = ['t_s', 'separation_S', 'entropy_production_sigma']
        if not all(col in df.columns for col in required):
            results['error_message'] = f"Missing required columns: {required}"
            return results
        
        try:
            # Calculate -dS/dt numerically
            dt = np.diff(df['t_s'])
            dS_dt = -np.diff(df['separation_S']) / dt  # Note: separation_S includes kBT factor
            
            # Compare with sigma (excluding last point due to differentiation)
            sigma_measured = df['entropy_production_sigma'].iloc[:-1].values
            
            # Calculate deviations
            max_deviation = abs(dS_dt - sigma_measured).max()
            mean_sigma = abs(sigma_measured).mean()
            relative_error = max_deviation / mean_sigma if mean_sigma != 0 else float('inf')
            
            results['max_deviation'] = max_deviation
            results['relative_error'] = relative_error
            results['relationship_valid'] = relative_error < tolerance
            
        except Exception as e:
            results['error_message'] = str(e)
        
        return results


def validate_csv_file(filepath: Union[str, Path], strict: bool = False) -> Dict[str, Any]:
    """
    Validate a CSV file against the Time as Separation schema.
    
    Args:
        filepath: Path to CSV file
        strict: If True, require all standard columns
        
    Returns:
        Validation results dictionary
    """
    try:
        df = pd.read_csv(filepath)
        results = TimeSeparationSchema.validate_dataframe(df, strict=strict)
        results['filepath'] = str(filepath)
        results['row_count'] = len(df)
        results['column_count'] = len(df.columns)
        
        # Add physics validation if possible
        if results['valid']:
            identity_check = TimeSeparationSchema.validate_identity_conservation(df)
            sigma_check = TimeSeparationSchema.validate_sigma_d_relationship(df)
            
            results['physics_validation'] = {
                'identity_conservation': identity_check,
                'sigma_d_relationship': sigma_check
            }
        
        return results
        
    except Exception as e:
        return {
            'valid': False,
            'errors': [f"Failed to read CSV file: {str(e)}"],
            'filepath': str(filepath)
        }


def print_validation_report(results: Dict[str, Any]) -> None:
    """Print a formatted validation report."""
    print(f"\n📊 CSV Validation Report")
    print(f"{'='*50}")
    print(f"File: {results.get('filepath', 'Unknown')}")
    print(f"Rows: {results.get('row_count', 'Unknown')}")
    print(f"Columns: {results.get('column_count', 'Unknown')}")
    
    if results['valid']:
        print("✅ Schema validation: PASSED")
    else:
        print("❌ Schema validation: FAILED")
        
    if results['errors']:
        print(f"\n🚨 Errors:")
        for error in results['errors']:
            print(f"  • {error}")
    
    if results['warnings']:
        print(f"\n⚠️  Warnings:")
        for warning in results['warnings']:
            print(f"  • {warning}")
    
    if 'physics_validation' in results:
        print(f"\n🔬 Physics Validation:")
        identity = results['physics_validation']['identity_conservation']
        if identity['identity_valid']:
            print(f"  ✅ Energy conservation: PASSED (error: {identity['relative_error']:.2e})")
        else:
            print(f"  ❌ Energy conservation: FAILED (error: {identity.get('relative_error', 'N/A')})")
        
        sigma = results['physics_validation']['sigma_d_relationship']
        if sigma['relationship_valid']:
            print(f"  ✅ σ = -dS/dt relationship: PASSED (error: {sigma['relative_error']:.2e})")
        else:
            print(f"  ❌ σ = -dS/dt relationship: FAILED (error: {sigma.get('relative_error', 'N/A')})")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Validate CSV files against Time as Separation schema")
    parser.add_argument("files", nargs="+", help="CSV files to validate")
    parser.add_argument("--strict", action="store_true", help="Require all standard columns")
    
    args = parser.parse_args()
    
    for filepath in args.files:
        results = validate_csv_file(filepath, strict=args.strict)
        print_validation_report(results)