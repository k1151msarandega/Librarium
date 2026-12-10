---
title: Autonomous Spin Qubit Tuning
date: '2025-10-01'
org: Independent research
role: Independent Researcher
period: Oct 2025 to present
summary: An uncertainty-driven software agent that decides which measurement to take next when tuning a quantum-dot device. In development.
skills:
- Active inference
- Particle filtering
- Bayesian methods
- QArray
- Python
tags:
- Computation
- Devices
featured: true
---

**Status:** in development, started October 2025. Independent research.

**The problem.** Tuning a quantum-dot device means finding good settings in a multi-dimensional space of gate voltages. The usual approach, raster scanning, measures everywhere and is slow.

**The approach.** A closed-loop, active-inference agent keeps a belief over the device parameters using Rao-Blackwellised particle filtering with per-particle Kalman estimation. At each step it picks the measurement with the highest closed-form information gain, updates its belief in real time, and repeats. The pipeline is written in Python and integrates QArray.

**What I am learning.** Early benchmarks of single-step greedy acquisition across six simulation seeds isolated specific failure modes, which now guide the design of multi-step planning.

The code is under active development. The figures below come from simulated devices (computed with QArray), not from a physical device, and may change as the agent evolves.

<!-- images -->

## Figures and where it was presented


{{< figure src="fig-device-model.jpg" alt="The device model: two capacitively coupled double quantum dots." caption="The device model: two capacitively coupled double quantum dots." >}}

{{< figure src="fig-method.jpg" alt="The sequential active-tuning loop: belief, acquire, read, update." caption="The sequential active-tuning loop: belief, acquire, read, update." >}}

{{< figure src="fig-information.jpg" alt="Where the agent chooses to measure: disagreement and sensitivity maps, with example readout densities." caption="Where the agent chooses to measure: disagreement and sensitivity maps, with example readout densities." >}}

{{< figure src="fig-benchmarks.jpg" alt="Simulated comparison against random, Sobol, Nelder–Mead and Gaussian-process Bayesian optimisation baselines." caption="Simulated comparison against random, Sobol, Nelder–Mead and Gaussian-process Bayesian optimisation baselines." >}}

{{< figure src="fig-convergence.jpg" alt="Simulated convergence of the active strategy against random-batch and Sobol acquisition." caption="Simulated convergence of the active strategy against random-batch and Sobol acquisition." >}}

{{< figure src="fig-poster.jpg" alt="Presenting the poster “When can a CNN locate a quantum dot?” at the Quantum Device Workshop." caption="Presenting the poster “When can a CNN locate a quantum dot?” at the Quantum Device Workshop." >}}

{{< figure src="fig-workshop.jpg" alt="At the Quantum Device Workshop." caption="At the Quantum Device Workshop." >}}
