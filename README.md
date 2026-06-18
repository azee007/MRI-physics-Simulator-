# MRI Physics Simulator

A small computational physics project simulating the core principles of
Magnetic Resonance Imaging (MRI) — built as a practical extension of my
undergraduate thesis, *"An Overview on the Application of Iron Oxide
(Fe₃O₄) Nanoparticles as a Contrast Agent in MRI"* (University of Swabi,
2021).

The thesis was a literature review. This project takes the physics
discussed in it — T1/T2 relaxation, the Fourier Transform, k-space,
and the contrast mechanism of Fe₃O₄ nanoparticles — and turns it into
working, visual, executable code.

## Pipeline Overview

The project is structured as a 4-stage pipeline, each stage building on
the last:

```
1_simulate/      → T1 & T2 relaxation curves for different tissues
2_transform/      → 1D Fourier Transform basics (signal → frequency)
3_reconstruct/    → 2D k-space simulation & MRI image reconstruction
4_contrast/        → Fe3O4 nanoparticle contrast agent effect
```

### 1. Relaxation Simulation (`1_simulate/relaxation.py`)
Simulates T2 signal decay and T1 magnetization recovery for fat, muscle,
brain, and CSF tissue, using the standard MRI relaxation equations:

```
T2 decay:     S(t)  = S0 · e^(−t/T2)
T1 recovery:  Mz(t) = S0 · (1 − e^(−t/T1))
```

### 2. Fourier Transform (`2_transform/fourier_1d.py`)
Demonstrates how the FFT decomposes a signal made of multiple mixed
frequencies into its individual components — the same mathematical
operation an MRI scanner relies on to interpret raw signal data.

### 3. K-space Reconstruction (`3_reconstruct/kspace_reconstruction.py`)
Builds a synthetic 128×128 brain phantom (outer ellipse = brain tissue,
inner ellipse = ventricles, small square = lesion), converts it to
k-space using a 2D FFT (exactly as an MRI scanner does), and reconstructs
the image using the inverse FFT. Also shows what the low-frequency
centre vs. high-frequency edges of k-space each contribute to the final
image.

### 4. Fe₃O₄ Contrast Simulation (`4_contrast/fe3o4_contrast.py`)
The capstone figure: simulates how Fe₃O₄ nanoparticles accumulating at
a lesion site shorten its T2 relaxation time, causing the lesion to
turn visibly dark on a T2-weighted MRI image — the exact mechanism
discussed in the original thesis.

## Setup

```bash
pip install -r requirements.txt
```

## Running the Pipeline

Run each stage from the project root folder:

```bash
python 1_simulate/relaxation.py
python 2_transform/fourier_1d.py
python 3_reconstruct/kspace_reconstruction.py
python 4_contrast/fe3o4_contrast.py
```

Each script saves its output figure into the `outputs/` folder and also
displays it on screen.

## Project Structure

```
mri_simulator/
├── 1_simulate/
│   └── relaxation.py
├── 2_transform/
│   └── fourier_1d.py
├── 3_reconstruct/
│   └── kspace_reconstruction.py
├── 4_contrast/
│   └── fe3o4_contrast.py
├── utils/
│   └── tissue_constants.py
├── outputs/              (generated figures land here)
├── requirements.txt
└── README.md
```

## Background

MRI signal contrast is governed by two relaxation time constants, T1
and T2, which vary by tissue type. Exogenous contrast agents are used
clinically to enhance the visibility of lesions that otherwise show
insufficient native contrast. Superparamagnetic iron oxide nanoparticles
(SPIONs) based on magnetite (Fe₃O₄) generate strong local magnetic field
inhomogeneities that accelerate T2 relaxation in nearby tissue, producing
a "negative" (dark) contrast effect on T2-weighted MRI — the mechanism
this project simulates computationally in Stage 4.

## Author

Aizaz Ahmad
BS Physics, University of Swabi, Pakistan
aizazahmad231@gmail.com
