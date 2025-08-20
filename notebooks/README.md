# Notebooks Directory

Interactive Jupyter notebooks for analysis, validation, and visualization of the "Time as Separation" thesis.

## Core Analysis Notebooks

### Primary Notebooks (to be added)
- `BrownianBead_TimeSeparation.ipynb` - Main proof-of-concept analysis
- `MarkovRing_Analysis.ipynb` - Discrete diffusion validation  
- `RC_Ladder_Analysis.ipynb` - Electrical circuit validation
- `Unified_SigmaSeparation_Analysis.ipynb` - Cross-platform comparison

## Notebook Execution

### Individual Execution
```bash
# Execute specific notebook
jupyter notebook notebooks/BrownianBead_TimeSeparation.ipynb

# Or run headless
jupyter nbconvert --execute notebooks/BrownianBead_TimeSeparation.ipynb
```

### Batch Execution
```bash
# From repository root
make notebook  # Execute all notebooks
make brownian  # Brownian bead only
make markov    # Markov ring only
make rc-ladder # RC ladder only
```

## Expected Outputs

Each notebook generates:
- CSV data files in corresponding `data/` subdirectories
- Visualization figures in `figures/validation/`
- Analysis summaries and statistical validation

## Data Schema

Standard CSV output format:
```csv
t_s, observable_primary, observable_secondary, separation_S, entropy_production_sigma, 
kBTD_J, integral_Tsigma_J, spectral_gap_lambda2, system_params, notes
```