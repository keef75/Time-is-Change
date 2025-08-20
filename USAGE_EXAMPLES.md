# Git Repository Scaffold - Usage Examples

## Quick Start

```bash
# Make the script executable
chmod +x git_repo_scaffold.py

# Basic repository creation
./git_repo_scaffold.py time-as-separation

# With GitHub remote
./git_repo_scaffold.py time-as-separation --remote https://github.com/yourusername/time-as-separation.git

# With files and auto-push
./git_repo_scaffold.py time-as-separation \
  --remote git@github.com:yourusername/time-as-separation.git \
  --notebook /path/to/BrownianBead_TimeSeparation.ipynb \
  --latex /path/to/TimeSeparation_BrownianBead_Note.tex \
  --push
```

## Step-by-Step Workflow

### 1. Create Repository Locally
```bash
python git_repo_scaffold.py my-research-project
```

This creates:
```
my-research-project/
├── README.md
├── Makefile
├── .gitignore
├── LICENSE
├── CITATION.cff
├── requirements.txt
├── paper/
├── notebooks/
├── data/
│   ├── .gitkeep
│   └── aux/
├── figures/
│   └── .gitkeep
└── scripts/
```

### 2. Add Your Research Files
```bash
cd my-research-project

# Copy your files manually
cp ~/Desktop/BrownianBead_TimeSeparation.ipynb notebooks/
cp ~/Desktop/TimeSeparation_BrownianBead_Note.tex paper/

# Or use the script with file paths
cd ..
python git_repo_scaffold.py my-research-project \
  --notebook ~/Desktop/BrownianBead_TimeSeparation.ipynb \
  --latex ~/Desktop/TimeSeparation_BrownianBead_Note.tex
```

### 3. Test the Build System
```bash
cd my-research-project

# Install dependencies
pip install -r requirements.txt

# Execute notebook and generate data/figures
make notebook

# Build LaTeX paper (requires LaTeX installation)
make paper

# Clean generated files
make clean
```

### 4. Connect to GitHub
```bash
# Create GitHub repository first, then:
git remote add origin https://github.com/yourusername/my-research-project.git
git push -u origin main

# Or use SSH
git remote add origin git@github.com:yourusername/my-research-project.git
git push -u origin main
```

## Advanced Usage

### Custom File Organization
After creation, you can customize the structure:

```bash
# Add additional directories
mkdir notebooks/exploratory
mkdir scripts/analysis
mkdir data/raw data/processed

# Add custom build targets to Makefile
cat >> Makefile << 'EOF'

exploratory:
	@echo "Running exploratory notebooks..."
	jupyter nbconvert --execute notebooks/exploratory/*.ipynb

analysis:
	@echo "Running analysis scripts..."
	python scripts/analysis/main.py
EOF
```

### Multiple Papers/Notebooks
```bash
# For projects with multiple papers
mkdir paper/main-paper paper/supplementary

# For multiple notebooks
mkdir notebooks/data-analysis notebooks/simulations notebooks/plotting
```

### Continuous Integration
Add `.github/workflows/ci.yml`:

```yaml
name: CI

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.9
    - name: Install dependencies
      run: pip install -r requirements.txt
    - name: Execute notebook
      run: make notebook
    - name: Build paper
      run: |
        sudo apt-get install texlive-latex-extra
        make paper
```

## Integration with Existing Projects

### Converting Existing Project
```bash
# Backup your current project
cp -r my-project my-project-backup

# Create new structure in temporary directory
python git_repo_scaffold.py my-project-new

# Copy your files to new structure
cp my-project/*.ipynb my-project-new/notebooks/
cp my-project/*.tex my-project-new/paper/
cp my-project/data/* my-project-new/data/

# Replace old project
rm -rf my-project
mv my-project-new my-project
```

### Adding to Existing Git Repository
```bash
# In your existing repo
python git_repo_scaffold.py temp-scaffold

# Copy structure files (not .git)
cp temp-scaffold/{README.md,Makefile,.gitignore,LICENSE,CITATION.cff,requirements.txt} .
cp -r temp-scaffold/{paper,notebooks,data,figures,scripts} .

# Clean up
rm -rf temp-scaffold

# Commit changes
git add .
git commit -m "feat: add research project structure"
```

## Troubleshooting

### Common Issues

**Makefile tabs**: If you get "missing separator" errors:
```bash
# Ensure tabs, not spaces in Makefile
sed -i 's/^    /\t/g' Makefile
```

**LaTeX not found**:
```bash
# Ubuntu/Debian
sudo apt-get install texlive-latex-extra latexmk

# macOS
brew install --cask mactex

# Or use online LaTeX (Overleaf) and skip local builds
```

**Jupyter not executing**:
```bash
# Install kernel
python -m ipykernel install --user --name=myproject

# Set kernel in notebook metadata
```

**Git authentication**:
```bash
# For HTTPS with token
git remote set-url origin https://username:token@github.com/username/repo.git

# For SSH (recommended)
ssh-keygen -t ed25519 -C "your_email@example.com"
# Add key to GitHub settings
```

### Validation Checklist

- [ ] Repository created with correct structure
- [ ] All template files present and properly formatted
- [ ] Makefile uses tabs (not spaces) for indentation
- [ ] Git repository initialized with main branch
- [ ] Remote added if specified
- [ ] Files placed in correct directories
- [ ] Make targets work (`make notebook`, `make paper`)
- [ ] Requirements.txt includes necessary dependencies
- [ ] README renders properly with LaTeX equations
- [ ] Citation file has correct metadata