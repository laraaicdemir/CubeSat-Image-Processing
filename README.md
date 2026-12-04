# CubeSat Payload — Week 01
**Period:** 30 November–6 December 2026

## Objective
Establish the camera and image-analysis workflow for future cloud-cover observation. The flight design will perform compression and packetization onboard; cloud detection will be performed on the ground.

## Repository layout
- `capture.py`: Picamera2 still-image capture with configurable resolution, exposure, analogue gain and white balance.
- `image_processing.py`: OpenCV/NumPy image loading, RGB/HSV conversion, grayscale conversion, histograms and basic statistics.
- `images/`: two original Raspberry Pi test photographs.
- `results/`: generated plots, grayscale images and numerical metrics.
- `TECHNICAL_REPORT.md`: experimental results and limitations.

## Run on a computer (Windows or Linux)
From this directory, using Python 3:
```sh
python -m pip install -r requirements.txt
python image_processing.py
```
The default input is `images/` and output is `results/`. Use `--input` and `--output` to change them.

## Capture on Raspberry Pi
Picamera2 is required on the Raspberry Pi, not on Windows. With a working camera and Raspberry Pi OS:
```sh
python3 capture.py --output images/capture.jpg
python3 capture.py --width 1640 --height 1232 --output images/low_resolution.jpg
python3 capture.py --exposure 10000 --gain 1.0 --output images/manual_exposure.jpg
python3 capture.py --colour-gains 1.5 1.5 --output images/manual_wb.jpg
```
These are proposed hardware test commands, not completed experimental runs. Keep the scene, lighting and other controls fixed when comparing individual parameters. Check camera-supported settings before use.

## Git
A local Git repository is included. To publish it, create an empty remote repository and add its URL as `origin`, then push the `main` branch. No remote repository has been created or published.
