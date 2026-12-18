# 📚 Papers I Love

A curated, annotated list of research papers that shaped how I think about
**wireless networks, 5G/6G, and cellular security**. Each entry has a one-line
note on why it matters to me.

Inspired by [papers-we-love](https://github.com/papers-we-love/papers-we-love).

**Add a paper:** edit `papers.yaml`, run `python3 scripts/build.py`. PRs welcome.

## Contents

- [Cellular Security (4G/5G)](#cellular-security-4g5g) (3)
- [Open RAN & Testbeds](#open-ran--testbeds) (1)
- [AI-RAN & GPU Sharing](#ai-ran--gpu-sharing) (13)
- [Foundations](#foundations) (1)

## Cellular Security (4G/5G)

- [Breaking LTE on Layer Two](https://alter-attack.net/) — D. Rupprecht, K. Kohls, T. Holz, C. Pöpper. *IEEE S&P 2019*
  > aLTEr: no integrity protection on user plane => DNS redirection.
- [A Formal Analysis of 5G Authentication](https://arxiv.org/abs/1806.10360) — D. Basin, J. Dreier, L. Hirschi, S. Radomirović, R. Sasse, V. Stettler. *ACM CCS 2018*
  > Tamarin model of 5G-AKA; the reference point for protocol-level 5G security.
- [LTEInspector: A Systematic Approach for Adversarial Testing of 4G LTE](https://www.ndss-symposium.org/ndss-paper/lteinspector-a-systematic-approach-for-adversarial-testing-of-4g-lte/) — S. R. Hussain, O. Chowdhury, S. Mehnaz, E. Bertino. *NDSS 2018*
  > Model checking + crypto verification to find attacks in NAS/RRC procedures.

## Open RAN & Testbeds

- [OpenAirInterface: A Flexible Platform for 5G Research](https://dl.acm.org/doi/10.1145/2677046.2677053) — N. Nikaein, M. K. Marina, S. Manickam, A. Dawson, R. Knopp, C. Bonnet. *ACM SIGCOMM CCR 2014*
  > The platform most of my experiments run on.

## AI-RAN & GPU Sharing

- [The OCUDU dApp Platform: An Open Runtime and E3 Interface for Real-Time AI-RAN](https://arxiv.org/abs/2609.07843) — T. O'Shea, M. Pennybacker, A. Kharchenko. *arXiv 2026*
  > Signed apps inside the DU in three timing classes, incl. never-blocking observers; runs on a GB10 gNB.
- [GPU-Resident CUDA Acceleration for OCUDU 5G PHY and O-RAN Fronthaul: Architecture and Preliminary Performance](https://arxiv.org/abs/2608.04338) — M. Pennybacker, W. Liu, A. Kharchenko, T. O'Shea. *arXiv 2026*
  > CUDA backend for OCUDU on DGX Spark/GB10; up to 10.3x PUSCH speedup with data kept on the GPU.
- [DecodeX: Exploring and Benchmarking of LDPC Decoding Across CPU, GPU, and ASIC Platforms](https://doi.org/10.1145/3789514.3792034) — Z. Qi, Y. Yao, Y. Li, C. Tung, J. Zheng, D. Zhuo, et al.. *ACM HotMobile 2026*
  > LDPC decoder benchmark across CPU, GPU and ASIC; gains hinge on data movement and granularity.
- [Weaver: A System for AI-RAN Compute Sharing with Foundation Model Training](https://arxiv.org/abs/2609.35276) — L. Xue, T. Wang, X. Z. Khooi, J. Yang, D. Mahendiran, Y. Xia, et al.. *arXiv 2026*
  > Finds 40-85% of AI-RAN GPU capacity idle and trains foundation models in it, RAN first.
- [Beaver: Elastic GPU Sharing between ML and Latency-Critical vRAN Workloads](https://arxiv.org/abs/2610.02522) — Y. Yao, Z. Qi, J. Zheng, C. Tung, D. Zhuo, T. Chen. *arXiv 2026*
  > Per-slot SM repartitioning keeps vRAN p99.9 under a 1.5 ms uplink deadline, also on GB10.
- [AI-RAN: Transforming RAN with AI-Driven Computing Infrastructure](https://doi.org/10.1109/MCOM.001.2500018) — L. Kundu, X. Lin, R. Gadiyar, J. Lacasse, S. Chowdhury. *IEEE Communications Magazine 2025*
  > Defines AI-for-RAN, AI-on-RAN and AI-and-RAN; the taxonomy behind the AI-and-RAN setting.
- [YinYangRAN: Resource Multiplexing in GPU-Accelerated Virtualized RANs](https://doi.org/10.1109/INFOCOM52122.2024.10621380) — L. Lo Schiavo, J. A. Ayala-Romero, A. Garcia-Saavedra, M. Fiore, X. Costa-Perez. *IEEE INFOCOM 2024*
  > Shows naive GPU sharing breaks 5G PHY; O-RAN GPU allocation gives >50% higher processing reliability.
- [CloudRIC: Open Radio Access Network (O-RAN) Virtualization with Shared Heterogeneous Computing](https://doi.org/10.1145/3636534.3649381) — L. Lo Schiavo, G. Garcia-Aviles, A. Garcia-Saavedra, M. Gramaglia, M. Fiore, A. Banchs, et al.. *ACM MobiCom 2024*
  > Pools heterogeneous accelerators across DUs; 3x energy and 15x cost efficiency at 99.999% reliability.
- [Orion: Interference-aware, Fine-grained GPU Sharing for ML Applications](https://doi.org/10.1145/3627703.3629578) — F. Strati, X. Ma, A. Klimovic. *ACM EuroSys 2024*
  > Operator-level GPU scheduling that limits interference between co-located DNN jobs.
- [Taking 5G RAN Analytics and Control to a New Level](https://doi.org/10.1145/3570361.3592493) — X. Foukas, B. Radunović, M. Balkwill, Z. Lai. *ACM MobiCom 2023*
  > Janus: verified eBPF codelets inline in RAN functions; the jBPF base that RANScope builds on.
- [Concordia: Teaching the 5G vRAN to Share Compute](https://doi.org/10.1145/3452296.3472894) — X. Foukas, B. Radunović. *ACM SIGCOMM 2021*
  > Deadline scheduler that co-locates vRAN with general workloads; reclaims >70% idle CPU at 99.999% reliability.
- [Pivot Tracing: Dynamic Causal Monitoring for Distributed Systems](https://doi.org/10.1145/2815400.2815415) — J. Mace, R. Roelke, R. Fonseca. *ACM SOSP 2015*
  > Happened-before join for request-centric tracing; the idea behind RANScope's per-request token.
- [Open Versus Closed: A Cautionary Tale](https://www.usenix.org/conference/nsdi-06/open-versus-closed-cautionary-tale) — B. Schroeder, A. Wierman, M. Harchol-Balter. *USENIX NSDI 2006*
  > Open and closed load generators give very different response times; RANScope uses open-loop AI arrivals because of it.

## Foundations

- [A Mathematical Theory of Communication](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf) — C. E. Shannon. *Bell System Technical Journal 1948*
  > Where it all starts.

---
*18 papers. Generated from `papers.yaml` — do not edit README.md by hand.*
