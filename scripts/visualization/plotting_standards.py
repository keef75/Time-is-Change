#!/usr/bin/env python3
"""
Plotting Standards for Time as Separation Research

Standardized visualization functions and styling for consistent figure generation
across all analyses (Brownian bead, Markov ring, RC ladder, unified comparisons).
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import pandas as pd
import seaborn as sns
from typing import Dict, List, Optional, Tuple, Any, Union
from pathlib import Path
import warnings


class TimeSeparationPlotting:
    """Standardized plotting utilities for Time as Separation research."""
    
    # Color scheme for different physical systems
    SYSTEM_COLORS = {
        'brownian_bead': '#8B4513',    # Saddle brown
        'markov_ring': '#4169E1',      # Royal blue  
        'rc_ladder': '#FF8C00',        # Dark orange
        'unified': '#2E8B57',          # Sea green
        'theoretical': '#800080',      # Purple
        'experimental': '#DC143C'       # Crimson
    }
    
    # Line styles for different data types
    LINE_STYLES = {
        'data': '-',           # Solid for measured/computed data
        'theory': '--',        # Dashed for theoretical predictions
        'fit': ':',           # Dotted for fitted curves
        'identity': '-.',     # Dash-dot for identity relationships
    }
    
    # Standard figure parameters
    FIGURE_PARAMS = {
        'single': (8, 6),     # Single plot dimensions
        'double': (12, 5),    # Side-by-side plots
        'triple': (15, 5),    # Three plots
        'square': (8, 8),     # Square aspect ratio
        'tall': (8, 10),      # Vertical orientation
    }
    
    # Publication-ready settings
    PUBLICATION_STYLE = {
        'font.size': 12,
        'axes.labelsize': 14,
        'axes.titlesize': 16,
        'xtick.labelsize': 12,
        'ytick.labelsize': 12,
        'legend.fontsize': 12,
        'figure.titlesize': 18,
        'lines.linewidth': 2,
        'lines.markersize': 6,
        'axes.linewidth': 1.5,
        'grid.linewidth': 0.8,
        'grid.alpha': 0.3
    }

    @classmethod
    def setup_publication_style(cls):
        """Configure matplotlib for publication-ready figures."""
        plt.rcParams.update(cls.PUBLICATION_STYLE)
        sns.set_palette("deep")
        
    @classmethod
    def create_figure(cls, layout: str = 'single', **kwargs) -> Tuple[plt.Figure, Union[plt.Axes, np.ndarray]]:
        """Create standardized figure with specified layout."""
        if layout in cls.FIGURE_PARAMS:
            figsize = cls.FIGURE_PARAMS[layout]
        else:
            figsize = (8, 6)
        
        fig, ax = plt.subplots(figsize=figsize, **kwargs)
        return fig, ax

    @classmethod  
    def plot_separation_decay(cls, df: pd.DataFrame, system: str = 'brownian_bead', 
                            ax: Optional[plt.Axes] = None, **kwargs) -> plt.Axes:
        """
        Plot separation S(t) vs time showing exponential decay.
        
        Args:
            df: DataFrame with 't_s' and 'separation_S' columns
            system: System type for color coding
            ax: Matplotlib axes (created if None)
            
        Returns:
            Matplotlib axes object
        """
        if ax is None:
            fig, ax = cls.create_figure('single')
        
        color = cls.SYSTEM_COLORS.get(system, '#1f77b4')
        
        # Plot data
        ax.plot(df['t_s'], df['separation_S'], 
                color=color, linewidth=2, label=f'{system.replace("_", " ").title()} Data')
        
        # Formatting
        ax.set_xlabel('Time (s)')
        ax.set_ylabel('Separation S(t)')
        ax.set_title('Separation Decay vs Time')
        ax.grid(True, alpha=0.3)
        ax.legend()
        
        # Semi-log scale if separation spans orders of magnitude
        if df['separation_S'].max() / df['separation_S'].min() > 100:
            ax.set_yscale('log')
            ax.set_ylabel('Separation S(t) [log scale]')
        
        return ax

    @classmethod
    def plot_identity_verification(cls, df: pd.DataFrame, system: str = 'brownian_bead',
                                 ax: Optional[plt.Axes] = None, **kwargs) -> plt.Axes:
        """
        Plot σ(t) vs -dS/dt to verify fundamental relationship.
        
        Args:
            df: DataFrame with required columns
            system: System type for color coding
            ax: Matplotlib axes (created if None)
            
        Returns:
            Matplotlib axes object
        """
        if ax is None:
            fig, ax = cls.create_figure('single')
        
        color = cls.SYSTEM_COLORS.get(system, '#1f77b4')
        
        # Calculate -dS/dt
        dt = np.diff(df['t_s'])
        dS_dt = -np.diff(df['separation_S']) / dt
        t_mid = (df['t_s'].iloc[:-1] + df['t_s'].iloc[1:]) / 2
        
        # Plot both quantities - ensure same length
        ax.plot(t_mid, dS_dt, color=color, linewidth=2, 
                linestyle='-', label=r'$-\frac{dS}{dt}$')
        ax.plot(t_mid, df['entropy_production_sigma'].iloc[:-1], 
                color=color, linewidth=2, linestyle='--', 
                label=r'$\sigma(t)$', alpha=0.8)
        
        # Formatting
        ax.set_xlabel('Time (s)')
        ax.set_ylabel('Rate (1/s)')
        ax.set_title(r'Identity Verification: $\sigma(t) = -\frac{dS}{dt}$')
        ax.grid(True, alpha=0.3)
        ax.legend()
        
        return ax

    @classmethod
    def plot_conservation_identity(cls, df: pd.DataFrame, system: str = 'brownian_bead',
                                 ax: Optional[plt.Axes] = None, **kwargs) -> plt.Axes:
        """
        Plot energy conservation: kBT*D(t) + ∫T*σ(τ)dτ = constant.
        
        Args:
            df: DataFrame with 'kBTD_J' and 'integral_Tsigma_J' columns
            system: System type for color coding
            ax: Matplotlib axes (created if None)
            
        Returns:
            Matplotlib axes object
        """
        if ax is None:
            fig, ax = cls.create_figure('single')
        
        color = cls.SYSTEM_COLORS.get(system, '#1f77b4')
        
        # Plot individual terms and total
        ax.plot(df['t_s'], df['kBTD_J'], color=color, linewidth=2, 
                linestyle='-', label=r'$k_B T \cdot D(t)$')
        ax.plot(df['t_s'], df['integral_Tsigma_J'], color=color, linewidth=2, 
                linestyle='--', label=r'$\int_0^t T\sigma(\tau) d\tau$', alpha=0.8)
        
        # Total energy (should be constant)
        total_energy = df['kBTD_J'] + df['integral_Tsigma_J']
        ax.plot(df['t_s'], total_energy, color='black', linewidth=3, 
                linestyle=':', label='Total Energy', alpha=0.9)
        
        # Formatting
        ax.set_xlabel('Time (s)')
        ax.set_ylabel('Energy (J)')
        ax.set_title('Energy Conservation Identity')
        ax.grid(True, alpha=0.3)
        ax.legend()
        
        return ax

    @classmethod
    def plot_sigma_vs_separation(cls, df: pd.DataFrame, system: str = 'brownian_bead',
                                ax: Optional[plt.Axes] = None, **kwargs) -> plt.Axes:
        """
        Plot entropy production vs separation showing convex relationship.
        
        Args:
            df: DataFrame with separation and entropy production columns
            system: System type for color coding
            ax: Matplotlib axes (created if None)
            
        Returns:
            Matplotlib axes object
        """
        if ax is None:
            fig, ax = cls.create_figure('single')
        
        color = cls.SYSTEM_COLORS.get(system, '#1f77b4')
        
        # Scatter plot with trajectory flow
        scatter = ax.scatter(df['separation_S'], df['entropy_production_sigma'],
                           c=df['t_s'], cmap='viridis', s=50, alpha=0.7,
                           label=f'{system.replace("_", " ").title()}')
        
        # Add colorbar for time
        cbar = plt.colorbar(scatter, ax=ax)
        cbar.set_label('Time (s)')
        
        # Formatting
        ax.set_xlabel('Separation S')
        ax.set_ylabel(r'Entropy Production $\sigma$ (1/s)')
        ax.set_title(r'$\sigma$ vs $S$ Relationship')
        ax.grid(True, alpha=0.3)
        
        # Add origin point
        ax.plot(0, 0, 'ko', markersize=8, label='Equilibrium (S=0, σ=0)')
        ax.legend()
        
        return ax

    @classmethod
    def plot_cross_platform_comparison(cls, datasets: Dict[str, pd.DataFrame], 
                                     ax: Optional[plt.Axes] = None, **kwargs) -> plt.Axes:
        """
        Plot unified S-σ comparison across all physical substrates.
        
        Args:
            datasets: Dictionary of {system_name: dataframe}
            ax: Matplotlib axes (created if None)
            
        Returns:
            Matplotlib axes object
        """
        if ax is None:
            fig, ax = cls.create_figure('single')
        
        # Plot each system
        for system, df in datasets.items():
            color = cls.SYSTEM_COLORS.get(system, np.random.rand(3,))
            
            # Normalize if needed (nondimensionalization)
            S_norm = df['separation_S'] / df['separation_S'].iloc[0] if len(df) > 0 else []
            sigma_norm = df['entropy_production_sigma'] / df['entropy_production_sigma'].iloc[0] if len(df) > 0 else []
            
            ax.plot(S_norm, sigma_norm, color=color, linewidth=2,
                   label=system.replace('_', ' ').title(), alpha=0.8)
        
        # Formatting
        ax.set_xlabel('Normalized Separation S/S₀')
        ax.set_ylabel(r'Normalized Entropy Production $\sigma/\sigma_0$')
        ax.set_title('Unified S-σ Relationship Across Substrates')
        ax.grid(True, alpha=0.3)
        ax.legend()
        
        # Add theoretical curve if known
        s_theory = np.linspace(0, 1, 100)
        ax.plot(s_theory, s_theory, 'k--', alpha=0.5, label='Linear Theory')
        
        return ax

    @classmethod
    def plot_spectral_tempo_scaling(cls, df: pd.DataFrame, system: str = 'brownian_bead',
                                   ax: Optional[plt.Axes] = None, **kwargs) -> plt.Axes:
        """
        Plot spectral gap vs initial separation showing tempo control.
        
        Args:
            df: DataFrame with spectral gap and initial separation data
            system: System type for color coding
            ax: Matplotlib axes (created if None)
            
        Returns:
            Matplotlib axes object
        """
        if ax is None:
            fig, ax = cls.create_figure('single')
        
        color = cls.SYSTEM_COLORS.get(system, '#1f77b4')
        
        # Extract initial separation and spectral gap
        S0 = df['separation_S'].iloc[0] if len(df) > 0 else 1
        lambda2 = df['spectral_gap_lambda2'].iloc[0] if 'spectral_gap_lambda2' in df.columns else None
        
        if lambda2 is not None:
            ax.scatter(S0, lambda2, color=color, s=100, alpha=0.8,
                      label=f'{system.replace("_", " ").title()}')
        
        # Formatting
        ax.set_xlabel('Initial Separation S₀')
        ax.set_ylabel(r'Spectral Gap $\lambda_2$ (1/s)')
        ax.set_title('Spectral Control of Temporal Pace')
        ax.grid(True, alpha=0.3)
        ax.legend()
        
        return ax

    @classmethod
    def create_publication_figure_suite(cls, datasets: Dict[str, pd.DataFrame], 
                                      output_dir: Union[str, Path] = 'figures/publication',
                                      formats: List[str] = ['png', 'pdf']) -> Dict[str, str]:
        """
        Generate complete suite of publication-ready figures.
        
        Args:
            datasets: Dictionary of {system_name: dataframe}
            output_dir: Directory for saving figures
            formats: List of file formats to save
            
        Returns:
            Dictionary mapping figure names to file paths
        """
        cls.setup_publication_style()
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        saved_files = {}
        
        # Figure 1: Individual separation decay plots
        fig, axes = plt.subplots(1, len(datasets), figsize=(4*len(datasets), 4))
        if len(datasets) == 1:
            axes = [axes]
            
        for i, (system, df) in enumerate(datasets.items()):
            cls.plot_separation_decay(df, system, ax=axes[i])
            axes[i].set_title(f'{system.replace("_", " ").title()}')
        
        plt.tight_layout()
        for fmt in formats:
            filepath = output_dir / f'separation_decay_comparison.{fmt}'
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            saved_files[f'separation_decay.{fmt}'] = str(filepath)
        plt.close()
        
        # Figure 2: Cross-platform S-σ comparison
        fig, ax = cls.create_figure('single')
        cls.plot_cross_platform_comparison(datasets, ax=ax)
        plt.tight_layout()
        for fmt in formats:
            filepath = output_dir / f'cross_platform_sigma_separation.{fmt}'
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            saved_files[f'cross_platform.{fmt}'] = str(filepath)
        plt.close()
        
        # Figure 3: Identity verification for primary system
        primary_system = list(datasets.keys())[0]
        primary_df = datasets[primary_system]
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        cls.plot_identity_verification(primary_df, primary_system, ax=ax1)
        cls.plot_conservation_identity(primary_df, primary_system, ax=ax2)
        plt.tight_layout()
        for fmt in formats:
            filepath = output_dir / f'identity_verification.{fmt}'
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            saved_files[f'identity_verification.{fmt}'] = str(filepath)
        plt.close()
        
        return saved_files

    @classmethod
    def add_equation_annotation(cls, ax: plt.Axes, equation: str, 
                              position: Tuple[float, float] = (0.05, 0.95),
                              bbox_props: Optional[Dict] = None) -> None:
        """Add equation annotation to plot."""
        if bbox_props is None:
            bbox_props = dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8)
        
        ax.text(position[0], position[1], equation, transform=ax.transAxes,
                fontsize=12, verticalalignment='top', bbox=bbox_props)

    @classmethod
    def save_figure(cls, fig: plt.Figure, filepath: Union[str, Path], 
                   formats: List[str] = ['png', 'pdf'], **kwargs) -> List[str]:
        """Save figure in multiple formats."""
        filepath = Path(filepath)
        saved_files = []
        
        for fmt in formats:
            full_path = filepath.with_suffix(f'.{fmt}')
            fig.savefig(full_path, dpi=300, bbox_inches='tight', **kwargs)
            saved_files.append(str(full_path))
        
        return saved_files


# Standard plotting recipes for common analyses
def quick_separation_analysis(df: pd.DataFrame, system: str = 'brownian_bead', 
                            save_path: Optional[str] = None) -> plt.Figure:
    """Quick visualization of separation analysis."""
    TimeSeparationPlotting.setup_publication_style()
    
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(12, 10))
    
    TimeSeparationPlotting.plot_separation_decay(df, system, ax=ax1)
    TimeSeparationPlotting.plot_identity_verification(df, system, ax=ax2)
    TimeSeparationPlotting.plot_conservation_identity(df, system, ax=ax3)
    TimeSeparationPlotting.plot_sigma_vs_separation(df, system, ax=ax4)
    
    plt.tight_layout()
    
    if save_path:
        TimeSeparationPlotting.save_figure(fig, save_path)
    
    return fig


if __name__ == "__main__":
    # Example usage and testing
    print("Time as Separation Plotting Standards")
    print("Available functions:")
    print("- plot_separation_decay()")
    print("- plot_identity_verification()")  
    print("- plot_conservation_identity()")
    print("- plot_sigma_vs_separation()")
    print("- plot_cross_platform_comparison()")
    print("- create_publication_figure_suite()")
    
    # Test with synthetic data
    t = np.linspace(0, 5, 100)
    S = np.exp(-2*t)
    sigma = 2*S
    kBTD = S
    integral_Tsigma = 1 - S
    
    test_df = pd.DataFrame({
        't_s': t,
        'separation_S': S,
        'entropy_production_sigma': sigma,
        'kBTD_J': kBTD,
        'integral_Tsigma_J': integral_Tsigma
    })
    
    print("\nTesting with synthetic data...")
    fig = quick_separation_analysis(test_df, 'test_system')
    plt.show()