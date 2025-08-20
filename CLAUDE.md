# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a comprehensive research repository investigating the "Time as Separation" thesis: **the macroscopic arrow of time is the dissipation of separation**. The codebase validates this across multiple physical substrates (Brownian beads, Markov rings, RC ladders) through computational analysis, theoretical validation, and experimental protocols.

### Core Mathematical Framework
- **Separation S** = k_B T * D(p_t||π) (KL divergence from equilibrium)
- **Arrow relation**: dS/dt = -T*σ(t) ≤ 0, where σ(t) ≥ 0 is entropy production  
- **Conservation identity**: k_B T * D(t) + ∫₀ᵗ T*σ(τ)dτ = constant

## Build System & Common Commands

### Primary Workflow
```bash
make all           # Complete analysis pipeline: install → notebooks → paper → figures
make help          # Show all available targets
```

### Development Commands
```bash
make install       # Install Python dependencies from requirements.txt
make notebook      # Execute all Jupyter notebooks (creates data/figures)
make paper         # Build LaTeX paper with latexmk
make figures       # Generate publication-ready figures
make clean         # Remove temporary files (.executed.ipynb, LaTeX aux, etc.)
make dev-setup     # Setup development environment with pre-commit hooks
make lint          # Code quality checks (black, flake8)
make test          # Run pytest validation suite
```

### Individual System Analysis
```bash
make brownian      # Brownian bead analysis only
make markov        # Markov ring analysis only  
make rc-ladder     # RC ladder analysis only
make unified-analysis  # Cross-platform comparison
```

### Data Processing & Validation
```bash
make validate      # Run statistical validation of theoretical identities
make process-data  # Process and clean research data
make test          # Run pytest validation suite
make lint          # Code quality checks (black, flake8)
```

### Publication & Research Utilities
```bash
make publication-ready  # Prepare publication materials
make archive           # Create timestamped tar.gz backup
make status           # Show repository statistics
```

## Code Architecture

### Data Pipeline Architecture
The codebase follows a standardized data flow across all physical systems:

1. **Jupyter Notebooks** (`notebooks/`) execute system-specific analysis
2. **CSV Schema** (`scripts/data_processing/csv_schema.py`) enforces standardized output format
3. **Plotting Standards** (`scripts/visualization/plotting_standards.py`) generate consistent visualizations
4. **LLM Assistant** (`scripts/analysis/llm_assistant.py`) provides intelligent analysis

### Core Components

#### 1. Unified Data Schema (`TimeSeparationSchema`)
All experimental/computational data follows standardized CSV format:
```csv
t_s, observable_primary, observable_secondary, separation_S, entropy_production_sigma, 
kBTD_J, integral_Tsigma_J, spectral_gap_lambda2, system_params, notes
```

Built-in validation ensures:
- Physical constraints (monotonic decay, positivity)
- Conservation identity verification: |k_B T D(t) + ∫T*σ - const| ≤ ε
- Relationship validation: σ(t) = -dS/dt within tolerance

#### 2. Standardized Visualization (`TimeSeparationPlotting`)
Publication-ready plotting with:
- System-specific color schemes (`brownian_bead`: brown, `markov_ring`: blue, `rc_ladder`: orange)
- Standard plot types: separation decay, identity verification, conservation check, cross-platform comparison
- Automated figure generation for publications

#### 3. LLM-Assisted Analysis (`TimeSeparationLLMAssistant`) 
Integrates OpenAI API for:
- Pattern discovery in experimental data
- Theoretical validation and hypothesis generation
- Cross-platform analysis and insights
- Requires `OPENAI_API_KEY` environment variable

### Physical System Organization
Each system follows identical structure:
- **Notebooks**: `{System}_Analysis.ipynb` for computational validation
- **Data**: `data/{system}/` for generated CSV files  
- **Experimental**: `experimental/{system}/` for lab protocols
- **Validation**: Shared validation logic in `scripts/analysis/`

### Quality Gates & Validation
The codebase enforces rigorous validation:
- **Identity checks**: Conservation laws within measurement precision
- **Monotonicity**: Separation S(t) must decrease monotonically  
- **Cross-platform consistency**: Unified S-σ relationships across systems
- **Reproducibility**: Deterministic RNG seeds, parameter logging

## Development Patterns

### Adding New Physical Systems
1. Create `notebooks/{NewSystem}_Analysis.ipynb` following existing patterns
2. Generate data using `TimeSeparationSchema.STANDARD_COLUMNS` format
3. Add system color to `TimeSeparationPlotting.SYSTEM_COLORS`
4. Update Makefile with new targets

### Data Analysis Workflow
1. Execute notebooks to generate standardized CSV data
2. Use `csv_schema.py` for validation and constraint checking
3. Generate plots with `plotting_standards.py` for consistency
4. Apply LLM analysis for pattern discovery and insights

### Experimental Integration
Place lab protocols in `experimental/{system}/` with:
- Calibration procedures and parameter ranges
- Data acquisition scripts outputting to standard schema
- Error propagation and uncertainty quantification

## Key Implementation Notes

### Missing Components Status
The repository structure is complete, but several key files need to be implemented:

**Critical Missing Files:**
- `notebooks/BrownianBead_TimeSeparation.ipynb` - Primary analysis notebook
- `notebooks/MarkovRing_Analysis.ipynb` - Discrete diffusion validation
- `notebooks/RC_Ladder_Analysis.ipynb` - Electrical circuit analysis  
- `notebooks/Unified_SigmaSeparation_Analysis.ipynb` - Cross-platform comparison
- `paper/TimeSeparation_BrownianBead_Note.tex` - Theoretical paper
- Missing analysis scripts referenced in Makefile

**Data Generation Strategy:**
All CSV data files are generated by executing notebooks - no pre-existing experimental data. The notebooks create synthetic/computational validation data following the standardized schema.

### Implementation Priority
1. **Brownian Bead notebook** - Core proof-of-concept with closed-form solutions
2. **Markov Ring notebook** - Discrete system validation
3. **RC Ladder notebook** - Electrical circuit analog
4. **LaTeX paper** - Mathematical foundations and theory
5. **Unified analysis** - Cross-platform comparison and validation

## Repository Structure Notes

- **`paper/`**: LaTeX source files, built with `latexmk`
- **`data/`**: Generated CSV files (ignored by git, recreated by notebooks)
- **`figures/`**: Generated visualizations organized by type (theoretical, validation, comparative, publication)
- **`scripts/`**: Reusable analysis, visualization, and processing utilities
- **`experimental/`**: Laboratory protocols and hardware interfaces

The repository is designed for complete reproducibility: `make all` regenerates all data, figures, and papers from source notebooks and theoretical foundations.

## Environment Setup Requirements

### Python Dependencies
- Core: `numpy`, `pandas`, `matplotlib`, `seaborn`, `scipy`
- Notebooks: `jupyter`, `nbconvert` 
- Science: `scikit-learn` for analysis utilities
- Optional: `openai` for LLM-assisted analysis (requires `OPENAI_API_KEY`)

### LaTeX Requirements  
- Full LaTeX distribution (TeX Live/MacTeX) with `latexmk`
- Required packages: `amsmath`, `amsfonts`, `graphicx`, `hyperref`

### Development Tools
- `black` for code formatting
- `flake8` for linting  
- `pytest` for validation testing
- `pre-commit` for git hooks

## Error Handling & Troubleshooting

### Common Issues
- **Notebook execution failures**: Check Python environment and dependencies
- **LaTeX build failures**: Ensure complete LaTeX installation with all required packages
- **Missing figures**: Run `make notebook` before `make figures`
- **CSV validation errors**: Check data format against `TimeSeparationSchema.STANDARD_COLUMNS`

### Makefile Resilience
The Makefile includes graceful error handling with warning messages for missing components rather than hard failures, allowing partial execution when components are missing.