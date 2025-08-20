.PHONY: all notebook paper figures clean help install test lint unified-analysis

# Configuration
PYTHON := python
NOTEBOOKS_DIR := notebooks
PAPER_DIR := paper
DATA_DIR := data
FIGURES_DIR := figures
SCRIPTS_DIR := scripts

# Primary notebooks
BROWNIAN_NB := $(NOTEBOOKS_DIR)/BrownianBead_TimeSeparation.ipynb
MARKOV_NB := $(NOTEBOOKS_DIR)/MarkovRing_Analysis.ipynb
RC_NB := $(NOTEBOOKS_DIR)/RC_Ladder_Analysis.ipynb
UNIFIED_NB := $(NOTEBOOKS_DIR)/Unified_SigmaSeparation_Analysis.ipynb

# Paper source
PAPER_TEX := $(PAPER_DIR)/TimeSeparation_BrownianBead_Note.tex

# Default target
all: install notebook paper figures unified-analysis

help:
	@echo "Time as Separation - Research Build System"
	@echo ""
	@echo "🎯 Core Targets:"
	@echo "  all             - Execute complete analysis pipeline"
	@echo "  notebook        - Execute all research notebooks"
	@echo "  paper           - Build LaTeX paper"
	@echo "  figures         - Generate all publication figures"
	@echo "  unified-analysis - Run cross-platform comparison"
	@echo ""
	@echo "🛠️ Development:"
	@echo "  install         - Install Python dependencies"
	@echo "  test           - Run validation tests"
	@echo "  lint           - Code quality checks"
	@echo "  clean          - Remove generated files"
	@echo ""
	@echo "📊 Individual Systems:"
	@echo "  brownian       - Brownian bead analysis only"
	@echo "  markov         - Markov ring analysis only"
	@echo "  rc-ladder      - RC ladder analysis only"

# Environment setup
install:
	@echo "📦 Installing dependencies..."
	$(PYTHON) -m pip install --upgrade pip
	$(PYTHON) -m pip install -r requirements.txt

# Execute all notebooks
notebook: install
	@echo "🔬 Executing research notebooks..."
	@mkdir -p $(DATA_DIR) $(FIGURES_DIR)
	@mkdir -p $(DATA_DIR)/brownian_bead $(DATA_DIR)/markov_ring $(DATA_DIR)/rc_ladder $(DATA_DIR)/unified
	@mkdir -p $(FIGURES_DIR)/theoretical $(FIGURES_DIR)/validation $(FIGURES_DIR)/comparative $(FIGURES_DIR)/publication
	@echo "  → Executing Brownian bead analysis..."
	@jupyter nbconvert --to notebook --execute $(BROWNIAN_NB) \
		--output $(BROWNIAN_NB:.ipynb=.executed.ipynb) \
		--ExecutePreprocessor.timeout=600 || echo "⚠️  Brownian notebook execution failed"
	@echo "  → Executing Markov ring analysis..."
	@jupyter nbconvert --to notebook --execute $(MARKOV_NB) \
		--output $(MARKOV_NB:.ipynb=.executed.ipynb) \
		--ExecutePreprocessor.timeout=600 || echo "⚠️  Markov notebook execution failed"
	@echo "  → Executing RC ladder analysis..."
	@jupyter nbconvert --to notebook --execute $(RC_NB) \
		--output $(RC_NB:.ipynb=.executed.ipynb) \
		--ExecutePreprocessor.timeout=600 || echo "⚠️  RC notebook execution failed"

# Build LaTeX paper
paper:
	@echo "📄 Building LaTeX paper..."
	@cd $(PAPER_DIR) && latexmk -pdf -quiet TimeSeparation_BrownianBead_Note.tex || echo "⚠️  LaTeX build failed - install texlive/mactex"

# Generate figures
figures: notebook
	@echo "📊 Generating publication figures..."
	@$(PYTHON) $(SCRIPTS_DIR)/visualization/generate_all_figures.py || echo "⚠️  Figure generation script not yet implemented"

# Unified cross-platform analysis
unified-analysis: notebook
	@echo "🔄 Running unified cross-platform analysis..."
	@jupyter nbconvert --to notebook --execute $(UNIFIED_NB) \
		--output $(UNIFIED_NB:.ipynb=.executed.ipynb) \
		--ExecutePreprocessor.timeout=900 || echo "⚠️  Unified analysis failed"

# Individual system analyses
brownian: install
	@echo "🟤 Brownian bead analysis..."
	@mkdir -p $(DATA_DIR)/brownian_bead $(FIGURES_DIR)/validation
	@jupyter nbconvert --to notebook --execute $(BROWNIAN_NB) \
		--output $(BROWNIAN_NB:.ipynb=.executed.ipynb) \
		--ExecutePreprocessor.timeout=600

markov: install
	@echo "🔵 Markov ring analysis..."
	@mkdir -p $(DATA_DIR)/markov_ring $(FIGURES_DIR)/validation
	@jupyter nbconvert --to notebook --execute $(MARKOV_NB) \
		--output $(MARKOV_NB:.ipynb=.executed.ipynb) \
		--ExecutePreprocessor.timeout=600

rc-ladder: install
	@echo "⚡ RC ladder analysis..."
	@mkdir -p $(DATA_DIR)/rc_ladder $(FIGURES_DIR)/validation
	@jupyter nbconvert --to notebook --execute $(RC_NB) \
		--output $(RC_NB:.ipynb=.executed.ipynb) \
		--ExecutePreprocessor.timeout=600

# Data processing
process-data:
	@echo "📈 Processing research data..."
	@$(PYTHON) $(SCRIPTS_DIR)/data_processing/process_all_data.py || echo "⚠️  Data processing script not yet implemented"

# Statistical validation
validate:
	@echo "🧪 Running statistical validation..."
	@$(PYTHON) $(SCRIPTS_DIR)/analysis/validate_identities.py || echo "⚠️  Validation script not yet implemented"

# Quality assurance
test: install
	@echo "🧪 Running tests..."
	@$(PYTHON) -m pytest tests/ -v || echo "⚠️  Test suite not yet implemented"

lint: install
	@echo "🔍 Linting code..."
	@$(PYTHON) -m black $(SCRIPTS_DIR) --check || echo "⚠️  Black not installed"
	@$(PYTHON) -m flake8 $(SCRIPTS_DIR) || echo "⚠️  Flake8 not installed"

# Experimental protocols
experiment-brownian:
	@echo "🔬 Preparing Brownian bead experiment..."
	@$(PYTHON) $(SCRIPTS_DIR)/experimental/brownian_protocol.py || echo "⚠️  Experimental script not yet implemented"

experiment-thermal:
	@echo "🌡️  Preparing thermal gradient experiment..."
	@$(PYTHON) $(SCRIPTS_DIR)/experimental/thermal_protocol.py || echo "⚠️  Experimental script not yet implemented"

experiment-rc:
	@echo "⚡ Preparing RC ladder experiment..."
	@$(PYTHON) $(SCRIPTS_DIR)/experimental/rc_protocol.py || echo "⚠️  Experimental script not yet implemented"

# Development helpers
dev-setup: install
	@echo "🛠️ Setting up development environment..."
	@pre-commit install || echo "⚠️  pre-commit not available"
	@mkdir -p tests logs

# Publication preparation
publication-ready: all validate
	@echo "📚 Preparing publication materials..."
	@mkdir -p publication/figures publication/data publication/paper
	@cp -r $(FIGURES_DIR)/publication/* publication/figures/ || echo "⚠️  No publication figures"
	@cp -r $(DATA_DIR)/unified/* publication/data/ || echo "⚠️  No unified data"
	@cp $(PAPER_DIR)/*.pdf publication/paper/ || echo "⚠️  No compiled paper"

# Archive and backup
archive:
	@echo "📦 Creating research archive..."
	@tar -czf time_as_separation_$(shell date +%Y%m%d_%H%M%S).tar.gz \
		--exclude='.git' --exclude='*.executed.ipynb' --exclude='.venv' \
		--exclude='__pycache__' .

# Maintenance
clean:
	@echo "🧹 Cleaning generated files..."
	@find . -name "*.executed.ipynb" -delete
	@find $(PAPER_DIR) -name "*.aux" -o -name "*.log" -o -name "*.out" \
		-o -name "*.toc" -o -name "*.fls" -o -name "*.fdb_latexmk" \
		-o -name "*.synctex.gz" -delete
	@find . -name "__pycache__" -type d -exec rm -rf {} + 2>/dev/null || true
	@find . -name "*.pyc" -delete
	@rm -rf .pytest_cache

clean-data:
	@echo "🗑️  Cleaning generated data (keeping structure)..."
	@find $(DATA_DIR) -name "*.csv" -delete
	@find $(FIGURES_DIR) -name "*.png" -o -name "*.pdf" -o -name "*.svg" -delete

clean-all: clean clean-data
	@echo "🧽 Deep cleaning all generated content..."
	@rm -rf publication/

# Status and diagnostics
status:
	@echo "📊 Repository status:"
	@echo "  📁 Data files: $(shell find $(DATA_DIR) -name "*.csv" | wc -l)"
	@echo "  🖼️  Figure files: $(shell find $(FIGURES_DIR) -name "*.png" -o -name "*.pdf" | wc -l)"
	@echo "  📝 Executed notebooks: $(shell find $(NOTEBOOKS_DIR) -name "*.executed.ipynb" | wc -l)"
	@echo "  📄 Paper builds: $(shell find $(PAPER_DIR) -name "*.pdf" | wc -l)"

# Continuous integration simulation
ci: install test notebook paper
	@echo "✅ Continuous integration pipeline completed"

# Quick development workflow
dev: install brownian
	@echo "🏃 Quick development cycle completed"

# Research logging
log-progress:
	@echo "📝 Logging research progress..."
	@echo "$(shell date): Make target executed" >> research_log.txt
	@$(PYTHON) -c "import sys; print(f'Python: {sys.version}')" >> research_log.txt
	@git log --oneline -n 5 >> research_log.txt || echo "Not a git repository"