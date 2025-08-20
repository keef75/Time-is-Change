# Scripts Directory

Automated analysis, data processing, and visualization tools for the "Time as Separation" research project.

## Directory Structure

- `data_processing/` - Data cleaning, validation, and format conversion
- `visualization/` - Figure generation and publication graphics
- `analysis/` - Statistical analysis and identity validation
- `experimental/` - Laboratory protocol helpers and calibration tools

## Core Scripts (to be implemented)

### Data Processing
- `data_processing/process_all_data.py` - Unified data processing pipeline
- `data_processing/validate_csv_schema.py` - Schema validation
- `data_processing/merge_datasets.py` - Cross-platform data merging

### Visualization
- `visualization/generate_all_figures.py` - Complete figure generation
- `visualization/plot_separation_decay.py` - Separation vs time plots
- `visualization/plot_identity_validation.py` - Conservation identity verification
- `visualization/plot_cross_platform.py` - Unified S-σ comparisons

### Statistical Analysis
- `analysis/validate_identities.py` - Mathematical identity verification
- `analysis/spectral_analysis.py` - Eigenmode and tempo analysis
- `analysis/error_propagation.py` - Uncertainty quantification

### Experimental Support
- `experimental/brownian_protocol.py` - Optical tweezer protocol
- `experimental/thermal_protocol.py` - Heat gradient protocol  
- `experimental/rc_protocol.py` - RC circuit protocol

## Usage Examples

```bash
# Generate all figures
python scripts/visualization/generate_all_figures.py

# Validate theoretical identities
python scripts/analysis/validate_identities.py

# Process experimental data
python scripts/data_processing/process_all_data.py
```

## Makefile Integration

Scripts are integrated into the main Makefile:

```bash
make figures         # Run visualization scripts
make process-data    # Run data processing
make validate        # Run identity validation
```

## Development Standards

- Python 3.8+ compatibility
- Type hints and docstring documentation
- Error handling and logging
- Command-line interfaces with argparse
- Configuration via JSON/YAML files