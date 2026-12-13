# Audio & RF Steganography over Software-Defined Radio (ADALM-PLUTO)

End-to-end **audio steganography** and **wireless covert-channel** pipeline spanning spectral DSP, Direct Sequence Spread Spectrum (**DSSS**), **Hamming (7,4)** error correction, and live **GNU Radio / ADALM-PLUTO** RF transceivers.

## Overview

This project explores progressively stealthier hidden communication channels: starting from analog AM carrier embedding in audio signals, advancing to low-power spread-spectrum digital encoding, and culminating in wireless RF covert-channel acquisition and playback via Software-Defined Radio. *(The consolidated Jupyter notebook [`notebooks/steganography_sdr_analysis.ipynb`](notebooks/steganography_sdr_analysis.ipynb) and full technical report [`docs/Steganography_SDR_Report.pdf`](docs/Steganography_SDR_Report.pdf) are kept in their original French versions.)*

## Key Features

- **Analog Audio Steganography & Spectral DSP**:
  - Time-domain normalization, periodogram **FFT** (`np.fft.fft`), and logarithmic **STFT** spectrograms.
  - Zero-phase IIR low-pass filtering (`scipy.signal.cheby2` + `filtfilt`, $f_c = 3\text{ kHz}$, $40\text{ dB}$ attenuation), AM carrier modulation into less audible bands, additive mixing, coherent demodulation, and stealth-limit analysis.
- **Robust Digital Steganography (`DSSS` + `FEC`)**:
  - ASCII binary encoding spread across **512-chip orthogonal Walsh-Hadamard** sequences to hide data below the audio noise floor.
  - Correlation-based despreading with **SNR (RSI)** and **BER (TEB)** performance evaluation.
  - **Hamming (7,4)** syndrome-based error correction combined with binary **interleaving/deinterleaving** against burst errors.
- **GNU Radio & ADALM-PLUTO SDR Flowgraphs (`sdr/`)**:
  - Baseband I/Q acquisition (`iio.fmcomms2_source_fc32` at $2.8224\text{ MSa/s}$), WBFM broadcast receiver (`100 MHz`), `447 MHz` covert-channel receiver (`Cover_Channel.grc`), timed 5-minute capture wrapper (`5s_cover_channel.py`), and I/Q replay flowgraph (`Emission.grc`).

> **Note:** Raw `.wav` audio files and heavy `.dat` I/Q captures are excluded via `.gitignore`.

## Structure

```text
sdr-audio-steganography/
├── notebooks/
│   └── steganography_sdr_analysis.ipynb  # Complete DSP & SDR study notebook (French)
├── sdr/
│   ├── Cover_Channel.grc / .py           # 447 MHz covert-channel SDR receiver
│   ├── 5s_cover_channel.py               # Timed subprocess runner for Cover_Channel.py
│   ├── Emission.grc / .py                # I/Q file-source playback flowgraph
│   ├── FM_GNURadio.grc / .py             # 100 MHz WBFM receiver flowgraph
│   └── Prise_en_main_GNURadio.grc / .py  # Initial ADALM-PLUTO I/Q & Qt GUI FFT sink
├── docs/
│   ├── Steganography_SDR_Report.pdf      # Compiled technical report (French)
│   └── images/                           # GNU Radio spectrum & signal captures
├── requirements.txt
├── LICENSE
└── .gitignore
```

## Build & Run

### Python Signal Processing Notebook

```bash
pip install -r requirements.txt
jupyter notebook notebooks/steganography_sdr_analysis.ipynb
```

### GNU Radio Flowgraphs (GNU Radio 3.10 + `gr-iio`)

```bash
python3 sdr/FM_GNURadio.py
python3 sdr/Cover_Channel.py
```

**Author:** Tao Battarel *(co-authored with an anonymized teammate)*

## License

This project is licensed under the [MIT](LICENSE) License.
