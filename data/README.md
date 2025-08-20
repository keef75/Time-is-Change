# Data Directory

Generated datasets from computational analysis and experimental validation.

## Directory Structure

- `brownian_bead/` - Brownian motion analysis data
- `markov_ring/` - Discrete diffusion data  
- `rc_ladder/` - Electrical circuit analysis data
- `unified/` - Cross-platform comparison datasets

## Data Schema

### Standard CSV Format
All datasets follow this standardized schema:

```csv
t_s, observable_primary, observable_secondary, separation_S, entropy_production_sigma, 
kBTD_J, integral_Tsigma_J, spectral_gap_lambda2, system_params, notes
```

### Field Descriptions
- `t_s` - Time in seconds
- `observable_primary` - Primary system observable (position, voltage, probability)
- `observable_secondary` - Secondary observable (if applicable)
- `separation_S` - Separation functional value
- `entropy_production_sigma` - Entropy production rate (1/s)
- `kBTD_J` - Thermal energy × KL divergence (Joules)
- `integral_Tsigma_J` - Integrated dissipation (Joules)
- `spectral_gap_lambda2` - Spectral gap controlling relaxation tempo
- `system_params` - JSON string of system parameters
- `notes` - Additional metadata

## Expected Files

### From Existing Analysis
- `markov_ring_entropy_production.csv` (from field guide)
- `rc_ladder_relaxation.csv` (from field guide)

### From New Analysis
- `brownian_bead/separation_entropy_analysis.csv`
- `unified/cross_platform_sigma_separation.csv`

## Data Generation

```bash
# Generate all datasets
make notebook

# Process and validate data
make process-data
make validate
```

## Quality Standards

- Deterministic RNG seeds for reproducibility
- Parameter logging with each dataset
- Statistical validation of theoretical identities
- Error propagation and uncertainty quantification