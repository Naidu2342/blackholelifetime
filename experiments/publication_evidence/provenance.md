# Provenance & Reproducibility Record

- **Execution Timestamp**: `2026-12-08T00:20:39`
- **Python Version**: `3.13.14` (Windows-11-10.0.26300-SP0)
- **Libraries**: `numpy 2.3.1`, `scipy 1.17.1`, `matplotlib 3.10.9`
- **Generator Script**: `experiments/generate_publication_evidence.py`
- **Ablation Source**: `experiments/qcd_quark_ablation.py` (SHA-256: `3e05939a8cf39232445551e1666c80a49d193c9ec8b91265cfe66754cb677571`)
- **Frozen Engine Notebook**: `black_hole_life_updated.ipynb` (SHA-256: `c6e0a7a749eaff529c43d77ab23297da9e4f3699bd5bc8205b909c9dcf61c38e`)
- **Historical BlackHawk Summary CSV**: `BlackHoleLife_Benchmark/benchmark_snapshot/benchmark_summary.csv` (SHA-256: `a031f4896ace22f6bfe6963477e05fc72f5b8fc7ed7a16b2eb7bf0adc3e2248c`)
- **Historical BlackHawk Channel CSV**: `BlackHoleLife_Benchmark/benchmark_snapshot/channel_power_fractions.csv` (SHA-256: `d7270372123ed97f9e9c334fb71488dd5f9c4635235ee1ed02d0a5973e6fd08a`)

## Exact Formulas Implemented
$$T_H(M) = \frac{\hbar c^3}{8\pi G M k_B}, \qquad f_{\mathrm{SM}}(M) = 1 + \sum_i g_i f_{s_i} \exp\!\left(-\frac{m_{\mathrm{eff},i} c^2}{\beta_{s_i} k_B T_H(M)}\right)$$
- Relative sensitivity: $100 \times (f_{\mathrm{variant}} - f_C) / f_C$.
- Data transformations: None on historical BlackHawk CSV values (`blackhawk_f_proxy` and `gluon_fraction` copied verbatim at full string precision).
- Exclusions: Historical BlackHawk `1e8 g` and `1e11 g` runs were excluded from `blackhawk_comparison.csv` and `gluon_fraction.csv` to match the four-mass intermediate/low-$T$ comparison scope (`1e13, 5e14, 1e16, 1e18 g`).
