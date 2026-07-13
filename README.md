# 🏋️‍♂️ BarTracker Validation Study

This repository contains the validation results of **BarTracker** / (app_vbt repo), an open-source desktop application for Video-Based Velocity-Based Training (VBT).

The BarTracker application itself is available in the main repository:
**[https://github.com/LeFaillerFrancois/app_vbt](https://github.com/LeFaillerFrancois/app_vbt)** 

---

## 📈 Summary of Results

| Comparison               | Variable        |  r |  Bias | 95% LoA |
| ------------------------ | --------------- | -: | ---: | ------: |
| BarTracker vs Metric VBT | Mean Velocity   |  0.909  |   0.012   | [-0.048 : 0.071]        |
| BarTracker vs Metric VBT | Range of Motion |  0.802  |  0.017   |   [-0.011 : 0.045]      |
| BarTracker vs Qwik VBT   | Mean Velocity   |  0.966    |    0.020   |    [-0.015 : 0.055]       |
| BarTracker vs Qwik VBT   | Range of Motion |   0.906 |  0.008    |  [-0.010 : 0.026]       |

---

## 📖 Background

Video-Based Velocity-Based Training (VBT) has become increasingly popular as a practical alternative to linear position transducers and optical motion capture systems for monitoring resistance training performance.

BarTracker was developed to provide a free and open-source solution capable of measuring:

* Mean concentric velocity
* Range of Motion (ROM)
* Repetition detection
* Load-Velocity profiling
* etc

The objective of this repository is **not** to present the software itself, but to evaluate the agreement between BarTracker and commercially available VBT applications.

---

## 🎯 Objective

The purpose of this validation is to compare the measurements produced by **BarTracker** against two commercially available applications:

* Metric VBT
* Qwik VBT

Both applications have previously demonstrated good agreement with a Vicon 3D motion capture system (Renner et al., 2024), which currently represents one of the reference standards for biomechanical motion analysis.

---

## 📹 Dataset

The validation dataset consists of:

* 8 bench press videos
* Multiple external loads
* Touch-and-go and paused repetitions
* Competition-calibrated plates (450 mm diameter)
* Videos recorded during personal training sessions

Every video was analyzed independently by:

* BarTracker
* Metric VBT
* Qwik VBT

The corresponding measurements were then matched repetition-by-repetition.

---

## 📊 Statistical analysis

Agreement between methods was evaluated using:

* Pearson correlation coefficient (r)
* Linear regression
* Bland–Altman analysis

  * Mean bias
  * 95% Limits of Agreement (LoA)

These analyses are commonly used in validation studies involving biomechanical measurement devices.

---

# Results

## Mean Velocity

### BarTracker vs Qwik VBT

![velocity_vs_qwik](results/velocity_bartracker_vs_qwik.png)

### BarTracker vs Metric VBT

![velocity_vs_metricvbt](results/velocity_bartracker_vs_metricvbt.png)

---

## Range of Motion

### BarTracker vs Qwik VBT

![rom_vs_qwik](results/rom_bartracker_vs_qwik.png)

### BarTracker vs Metric VBT

![rom_vs_metricvbt](results/rom_bartracker_vs_metricvbt.png)

---

## Discussion

The current dataset suggests a high level of agreement between BarTracker and both commercial applications for mean concentric velocity.

Some discrepancies were observed for the estimation of Range of Motion.

One likely explanation concerns the repetition segmentation algorithm.

From the observed outputs, Metric VBT appears to terminate repetitions when barbell velocity falls below approximately **0.10 m·s⁻¹**. During heavy sets, this behaviour occasionally truncates the final portion of the concentric phase, resulting in slightly smaller ROM estimates.

BarTracker uses a similar automatic detection procedure but also allows manual adjustment of the start and end of each repetition when necessary.

The internal detection algorithm used by Qwik VBT is currently unknown.

Another important design choice concerns the image resolution used during pose estimation.

Unlike commercial applications that generally process videos at their native resolution, BarTracker intentionally downsamples the input video before running pose estimation. This considerably reduces computational cost and allows the application to run smoothly on modest hardware, including entry-level laptops without dedicated GPUs.

Although this choice may slightly reduce the spatial precision of keypoint detection—and therefore introduce a small loss in ROM accuracy—the present results suggest that velocity estimation remains highly consistent with commercially available solutions.

This trade-off was intentionally made to prioritize accessibility and portability, allowing a wider range of users to perform video-based velocity analysis without requiring high-end computing hardware.

---

## Limitations

This validation should be considered preliminary.

Current limitations include:

* Small sample size (8 videos)
* Single athlete
* Single exercise (bench press)
* Single camera setup
* Personal training recordings rather than laboratory acquisitions

---

## Reference

Renner A, Mitter B, Baca A (2024) Concurrent validity of novel smartphone-based apps monitoring barbell velocity in powerlifting exercises. PLoS ONE 19(11): e0313919. https://doi.org/10.1371/journal.pone.0313919
