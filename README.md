# Code and results: certified prevalence lower bound with a contaminated reference sample

Authors: Bambang Sugiantoro (ORCID 0000-0002-7548-8122), Imam Solekhudin.
Companion to the manuscript submitted to Computer Vision and Image Understanding.

Contents
- kontam_eval.py, ke_L1/L2/L4_s0-2.py, ke_hgb.py: contamination experiments (naive, corrected, half-eta bounds).
- kontam_audit.py, kontam_audit2.py, kontam_audit3.py: audit experiments (perfect auditor, gamma=0.7, 2 percent false positives).
- summ.py, fig1d.py, fk.py: summaries and figures.
- ke_hgb_s1.py, ke_hgb_s2.py: boosted-tree detector, seeds 1 and 2 (added in v1.0.1; ke_hgb.py is seed 0). summ_hgb.py summarises the three seeds.
- ke_bbe.py (arguments: repetitions seed), summ_bbe.py, chk_bbe.py: comparison with Best Bin Estimation (Garg et al., NeurIPS 2021) on channel L3, logistic probe; chk_bbe.py compares the re-run with the earlier result files (13-25 of 810 rows per seed differ, by at most 4 of 100 repetitions).
- hasil_*.csv: raw output of every run reported in the manuscript (hasil_hgb_L3_s1/s2.csv and hasil_bbe_L3_s0-2.csv added in v1.0.1).
- summ_hgb_out.txt, summ_bbe_out.txt: printed summaries; pip_freeze_venv_an.txt: packages of the analysis environment on the cluster at the time of writing (versions were not logged per run).

Inputs: DINOv2 ViT-B/14 features of AI-GenBench fakes and 58,640 COCO real images, JPEG channels L1-L4. The images themselves are not redistributed; obtain them from their original sources.
Settings: pi=0.03, n_ref=n_test=5000, K=12 thresholds, alpha=0.05, 100 repetitions.
License: MIT for code, CC BY 4.0 for results.
