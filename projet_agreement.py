# -*- coding: utf-8 -*-
"""
Created on Sat Jul 11 00:44:08 2026

@author: francois
"""

import json
import os
import re
from datetime import datetime

import matplotlib
matplotlib.use("QtAgg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import linregress

# ==========================================================
# Configuration
# ==========================================================


    
# ==========================================================
# MetricVBT
# ==========================================================

dict_metric = {}

for file in os.listdir("metricvbt"):

    if not file.endswith(".xlsx"):
        continue

    filepath = os.path.join("metricvbt", file)
    name = os.path.splitext(file)[0]

    dict_metric[name] = pd.read_excel(filepath)
    
    
# ==========================================================
# Qwik
# ==========================================================

dict_qwik = {}

for file in os.listdir("qwik"):

    if not file.endswith(".xlsx"):
        continue

    filepath = os.path.join("qwik", file)
    name = os.path.splitext(file)[0]

    dict_qwik[name] = pd.read_excel(filepath)
    

# ==========================================================
# Bar Tracker
# ==========================================================

dict_bar_tracker = {}

for file in os.listdir("bartracker"):

    if not file.endswith(".json"):
        continue

    filepath = os.path.join("bartracker", file)
    name = os.path.splitext(file)[0]

    with open(filepath, "r") as f:
        data = json.load(f)

    rom = data.get("ROM")
    mean_speed = data.get("mean_speed")

    if rom is None or mean_speed is None:
        print(f"{file}: missing ROM or mean_speed")
        continue

    if len(rom) != len(mean_speed):
        print(f"{file}: ROM and mean_speed have different lengths")
        continue

    dict_bar_tracker[name] = pd.DataFrame({
        "vel": mean_speed,
        "rom": rom,
    })

print(f"{len(dict_metric)} MetricVBT files loaded.")
print(f"{len(dict_bar_tracker)} BarTracker files loaded.")



def prepare_comparison(dict_ref, dict_test,
                       vel_col_ref="vel", rom_col_ref="rom",
                       vel_col_test="vel", rom_col_test="rom"):

    common_files = sorted(set(dict_ref.keys()) & set(dict_test.keys()))

    if len(common_files) == 0:
        raise ValueError("No common files found.")

    ref_vel = []
    ref_rom = []

    test_vel = []
    test_rom = []

    for name in common_files:

        df_ref = dict_ref[name]
        df_test = dict_test[name]

        n = min(len(df_ref), len(df_test))

        ref_vel.extend(df_ref[vel_col_ref].iloc[:n])
        ref_rom.extend(df_ref[rom_col_ref].iloc[:n])

        test_vel.extend(df_test[vel_col_test].iloc[:n])
        test_rom.extend(df_test[rom_col_test].iloc[:n])

    return (
        np.asarray(ref_vel),
        np.asarray(test_vel),
        np.asarray(ref_rom),
        np.asarray(test_rom),
    )


def compare(reference, test, title, app, unit=""):
    
    # ---------------- Bland-Altman ----------------

    mean = (reference + test) / 2
    diff = test - reference

    bias = np.mean(diff)
    sd = np.std(diff, ddof=1)

    loa_upper = bias + 1.96 * sd
    loa_lower = bias - 1.96 * sd

    fig, ax = plt.subplots(1, 2, figsize=(12, 5))

    # ============================================
    # Correlation
    # ============================================

    # Linear reg
    slope, intercept, r, p, stderr = linregress(reference, test)
    
    x = np.linspace(reference.min(), reference.max(), 100)
    y = slope * x + intercept
    
    ax[0].scatter(reference, test)
    
    ax[0].plot(
        x,
        y,
        "r",
        linewidth=2,
        label=f"y = {slope:.3f}x + {intercept:.3f}"
    )
    
    xmin = min(reference.min(), test.min())
    xmax = max(reference.max(), test.max())
    
    ax[0].plot(
        [xmin, xmax],
        [xmin, xmax],
        "k--",
        alpha=0.5,
        label="Identity"
    )
    
    ax[0].set_xlim(xmin, xmax)
    ax[0].set_ylim(xmin, xmax)
    
    ax[0].set_xlabel(app)
    ax[0].set_ylabel("BarTracker")
    ax[0].set_title(f"{title}\nr = {r:.3f} (p={p:.3g})")
    ax[0].legend()
    ax[0].grid(True)

    # ============================================
    # Bland Altman
    # ============================================

    ax[1].scatter(mean, diff)

    ax[1].axhline(bias, color="black", label=f"Bias = {bias:.3f}")

    ax[1].axhline(
        loa_upper,
        color="red",
        linestyle="--",
        label=f"+1.96 SD = {loa_upper:.3f}",
    )

    ax[1].axhline(
        loa_lower,
        color="red",
        linestyle="--",
        label=f"-1.96 SD = {loa_lower:.3f}",
    )

    ax[1].set_xlabel(f"Mean ({unit})")
    ax[1].set_ylabel(f"Difference ({unit})")
    ax[1].set_title(f"{title} Bland-Altman")
    ax[1].grid(True)
    ax[1].legend()

    plt.tight_layout()

    print(f"\n----- {title} -----")
    print(f"r = {r:.4f}")
    print(f"Bias = {bias:.4f}")
    print(f"LoA = [{loa_lower:.4f} ; {loa_upper:.4f}]")
    
    
metric_vel, tracker_vel, metric_rom, tracker_rom = prepare_comparison(
    dict_metric,
    dict_bar_tracker,
)


compare(
    metric_vel,
    tracker_vel,
    title="Velocity",
    app="MetricVBT",
    unit="m/s",
)

compare(
    metric_rom,
    tracker_rom,
    title="RoM",
    app="MetricVBT",
    unit="m",
)

qwik_vel, tracker_vel, qwik_rom, tracker_rom = prepare_comparison(
    dict_qwik,
    dict_bar_tracker,
)

compare(
    qwik_rom,
    tracker_rom,
    title="RoM",
    app="Qwik",
    unit="m",
)

compare(
    qwik_vel,
    tracker_vel,
    title="Velocity",
    app="Qwik",
    unit="m/s",
)

#metric_vel, qwik_vel, metric_rom, qwik_rom = prepare_comparison(
#    dict_metric,
#    dict_qwik,
#)

#compare(
#    metric_vel,
#    qwik_vel,
#    title="Velocity",
#    app="MetricVBT vs qwik",
#    unit="m/s",
#)

#compare(
#    metric_rom,
#    qwik_rom,
#    title="RoM",
#    app="MetricVBT vs qwik",
#    unit="m",
#)