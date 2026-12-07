# Mitochondrial DNA Editing Computational Portfolio

**Status:** Proof-of-concept analysis and simulation toolkit (synthetic data) for CRISPR-Cas12a mitochondrial base editing. This code accompanies a research proposal and is *not* an experimental protocol. 

This repository demonstrates reproducible computational workflows inspired by recent advances in mitochondrial genome editing. For example, an engineered Cas12a base editor (mitoCas12-BE3) achieved ∼54.8% C→T editing at target sites, highlighting the potential to model mitochondrial diseases in vivo. Fan Lab’s strengths in machine learning and structural modeling are aligned with these goals: prior work includes ML-guided enzyme engineering and structural design of metabolic transporters.  

This portfolio provides:
- **Analysis code** for simulated heteroplasmy distributions and uncertainty estimation.
- **Modeling code** illustrating a toy ML pipeline for editing outcome predictions.
- **Notebooks/scripts** demonstrating analysis of synthetic data (heteroplasmy & structural trajectories).
- **Documentation** mapping research aims to Fan Lab’s expertise, and discussing evidence & limitations (see `docs/`).

**Quick start:** Clone the repository and install dependencies:
```bash
git clone https://github.com/pursuittruth/mitochondrial-DNA-editing.git
cd mitochondrial-DNA-editing
pip install -r requirements.txt
