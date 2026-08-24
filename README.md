# Accent Conversion Demo — Indian → US English

A static demo page showing paired input/output samples from an accent-conversion
TTS system, with stacked mel-spectrograms to show phoneme-level duration is
preserved across the transfer.

No GPU, no server, no live inference — just pre-generated audio and images
served as a static page. Free to host on GitHub Pages.

---

## What's in here

```
accent-demo/
├── index.html                 the demo page (no build step)
├── generate_spectrograms.py   makes the mel-spectrogram images from your audio
├── .nojekyll                  tells GitHub Pages to serve files as-is
├── audio/                     ← YOU add your 5 input/output .wav files here
└── images/                    ← the script writes the .png spectrograms here
```

---

## Step 1 — Add your audio

Put your five paired samples in the `audio/` folder, named exactly like this:

```
audio/
  sample1_input.wav   sample1_output.wav
  sample2_input.wav   sample2_output.wav
  sample3_input.wav   sample3_output.wav
  sample4_input.wav   sample4_output.wav
  sample5_input.wav   sample5_output.wav
```

- `*_input.wav`  = the Indian-accent source
- `*_output.wav` = your model's US-accent output

`.wav` is assumed by the script and the page. If your files are `.mp3`,
either convert them to `.wav`, or do a find-and-replace of `.wav` → `.mp3`
in both `index.html` and `generate_spectrograms.py`.

Keep clips short (a few seconds each) so the page loads fast.

---

## Step 2 — Generate the spectrograms

```bash
pip install librosa matplotlib numpy soundfile
python generate_spectrograms.py
```

This writes `images/sample1_mel.png` … `sample5_mel.png`, each stacking the
input mel above the output mel on a shared time axis.

Run it locally (it needs the audio files present). You commit the resulting
PNGs to the repo — GitHub Pages does not run Python.

---

## Step 3 — Fill in the sentences

Open `index.html` and replace the five placeholder lines:

```html
<div class="sample-text">&ldquo;Replace this with the sentence spoken in sample 1.&rdquo;</div>
```

with the actual sentence spoken in each sample. (If your samples aren't
sentence-aligned, you can delete these `sample-text` lines entirely.)

---

## Step 4 — Preview locally (optional)

```bash
# from inside the accent-demo/ folder
python -m http.server 8000
```

Open <http://localhost:8000> and check the players and images work.

---

## Step 5 — Put it on GitHub

If you want it as its own repo:

```bash
cd accent-demo
git init
git add .
git commit -m "Accent conversion demo: Indian to US English"
git branch -M main
git remote add origin https://github.com/BNarayanaReddy/accent-conversion-demo.git
git push -u origin main
```

(Create the empty `accent-conversion-demo` repo on GitHub first.)

Or drop this folder into an existing repo under a `docs/` folder.

---

## Step 6 — Turn on GitHub Pages

1. Go to the repo on GitHub → **Settings** → **Pages** (left sidebar).
2. Under **Build and deployment → Source**, choose **Deploy from a branch**.
3. Branch: **main**, folder: **/ (root)** — or **/docs** if you put it there.
4. Click **Save**. Wait ~1 minute.

Your page will be live at:

```
https://BNarayanaReddy.github.io/accent-conversion-demo/
```

(or `.../<repo-name>/<folder>/` if you nested it under `docs/`).

That URL is what goes on your resume.

---

## Notes

- `preload="none"` on the audio means clips only download when played — keeps
  the page light even with 10 audio files.
- Everything is one HTML file with inline CSS. No frameworks, nothing to build.
- If a spectrogram looks too wide/short, tweak `figsize` near the top of
  `generate_spectrograms.py`.
