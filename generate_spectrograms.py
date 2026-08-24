#!/usr/bin/env python3
"""
generate_spectrograms.py
"""

import os
import glob
import numpy as np
import matplotlib
matplotlib.use("Agg")  # no display needed
import matplotlib.pyplot as plt
import librosa
import librosa.display

# ---- Config -----------------------------------------------------------------
AUDIO_DIR = "audio"
IMAGE_DIR = "images"
SR = 16000          # resample everything to this; matches typical TTS sample rate
N_MELS = 80         # 80-bin mel is standard for TTS/vocoder work
N_FFT = 512
HOP = 320
FMIN = 20
FMAX = SR // 2

# Instrument-panel colors (kept consistent with the web page)
BG = "#0e1116"
FG = "#c9d1d9"
GRID = "#2a2f37"
CMAP = "magma"      # perceptually uniform, reads well on dark bg
# -----------------------------------------------------------------------------


def mel_db(path):
    """Load an audio file and return its log-mel spectrogram in dB."""
    y, _ = librosa.load(path, sr=SR, mono=True)
    if y.size == 0:
        raise ValueError(f"Empty audio: {path}")
    S = librosa.feature.melspectrogram(
        y=y, sr=SR, n_fft=N_FFT, hop_length=HOP,
        n_mels=N_MELS, fmin=FMIN, fmax=FMAX, power=2.0,
    )
    S_db = librosa.power_to_db(S, ref=np.max)
    dur = librosa.get_duration(y=y, sr=SR)
    return S_db, dur


def render_pair(in_path, out_path, png_path):
    in_mel, in_dur = mel_db(in_path)
    out_mel, out_dur = mel_db(out_path)

    # Shared time extent so the two panels line up visually.
    max_dur = max(in_dur, out_dur)

    fig, axes = plt.subplots(
        2, 1, figsize=(9, 4.2), sharex=True,
        gridspec_kw={"hspace": 0.18},
    )
    fig.patch.set_facecolor(BG)

    for ax, mel, dur, label in (
        (axes[0], in_mel, in_dur, "INPUT  ·  Indian accent"),
        (axes[1], out_mel, out_dur, "OUTPUT  ·  US accent"),
    ):
        ax.set_facecolor(BG)
        img = librosa.display.specshow(
            mel, sr=SR, hop_length=HOP, x_axis="time", y_axis="mel",
            fmin=FMIN, fmax=FMAX, cmap=CMAP, ax=ax,
        )
        ax.set_xlim(0, max_dur)
        ax.set_ylabel("mel", color=FG, fontsize=8)
        ax.tick_params(colors=FG, labelsize=7)
        for spine in ax.spines.values():
            spine.set_color(GRID)
        ax.text(
            0.008, 0.90, label, transform=ax.transAxes,
            color=FG, fontsize=9, family="monospace",
            va="top", ha="left",
            bbox=dict(boxstyle="round,pad=0.25", fc=BG, ec=GRID, alpha=0.85),
        )

    axes[1].set_xlabel("time (s)", color=FG, fontsize=8, family="monospace")
    axes[0].set_xlabel("")

    fig.savefig(png_path, dpi=140, facecolor=BG, bbox_inches="tight")
    plt.close(fig)
    print(f"  wrote {png_path}   (in {in_dur:.2f}s / out {out_dur:.2f}s)")


def main():
    os.makedirs(IMAGE_DIR, exist_ok=True)
    inputs = sorted(glob.glob(os.path.join(AUDIO_DIR, "*_input.wav")))
    if not inputs:
        print(f"No *_input.wav files found in ./{AUDIO_DIR}/")
        print("Place your samples as sampleN_input.wav / sampleN_output.wav and re-run.")
        return

    print(f"Found {len(inputs)} input file(s). Generating spectrograms...")
    for in_path in inputs:
        stem = os.path.basename(in_path).replace("_input.wav", "")
        out_path = os.path.join(AUDIO_DIR, f"{stem}_output.wav")
        if not os.path.exists(out_path):
            print(f"  ! skipping {stem}: missing {out_path}")
            continue
        png_path = os.path.join(IMAGE_DIR, f"{stem}_mel.png")
        render_pair(in_path, out_path, png_path)

    print("Done. Images are in ./images/")


if __name__ == "__main__":
    main()
