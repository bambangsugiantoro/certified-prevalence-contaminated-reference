# Code and results: certified prevalence lower bound with a contaminated reference sample

Authors: Bambang Sugiantoro (ORCID 0000-0002-7548-8122), Imam Solekhudin.
Companion to the manuscript submitted to Computer Vision and Image Understanding.

Contents
- kontam_eval.py, ke_L1/L2/L4_s0-2.py, ke_hgb.py: contamination experiments (naive, corrected, half-eta bounds).
- kontam_audit.py, kontam_audit2.py, kontam_audit3.py: audit experiments (perfect auditor, gamma=0.7, 2 percent false positives).
- summ.py, fig1d.py, fk.py: summaries and figures.
- hasil_*.csv: raw output of every run reported in the manuscript.

Inputs: DINOv2 ViT-B/14 features of AI-GenBench fakes and 58,640 COCO real images, JPEG channels L1-L4. The images themselves are not redistributed; obtain them from their original sources.
Settings: pi=0.03, n_ref=n_test=5000, K=12 thresholds, alpha=0.05, 100 repetitions.
License: MIT for code, CC BY 4.0 for results.
