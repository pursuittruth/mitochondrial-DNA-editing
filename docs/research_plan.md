# Research Plan – Mapping Aims to Fan Lab Strengths

This proposal’s aims integrate the Fan Lab’s expertise in **computational modeling, molecular simulation, and AI** to address mitochondrial genome editing challenges. Key alignments include:

- **Aim 1: AI-guided guideRNA design.** We will develop predictive models for Cas12a guide efficiencies in mtDNA. Fan Lab’s prior work on ML-guided enzyme design and substrate scope prediction suggests capability in learning complex biological patterns. For example, a ML pipeline successfully navigated the activity scope of galactose oxidase, analogous to predicting base editing scopes across mtDNA loci.  

- **Aim 2: Structural modeling of editor–DNA interactions.** Computational docking and MD simulations can refine guide placement. Fan Lab excels in *in silico* structural biology and dynamics: they used MD-driven approaches to engineer fluorinase enzymes. Similarly, modeling LbCas12a–mtDNA binding could be pursued to improve guide selection without extensive lab trials.

- **Aim 3: Uncertainty quantification in heteroplasmy outcomes.** The Fan group’s ML expertise applies to statistical analysis of large datasets. We propose rigorous calibration and validation methods (see `analysis.py`), inspired by lab techniques in data-driven drug discovery. For instance, TCM-Navigator uses deep learning to explore chemical spaces; likewise, we use statistical learning to map uncertain heteroplasmy measurements to phenotype risk.

Overall, the Fan Lab’s track record (ML-enabled design, high-performance simulations) strongly supports the proposed AI-driven mtDNA editing pipeline. We will adapt their workflows for mtDNA contexts, bridging physical modeling with neural-network predictions of editing efficiency.

