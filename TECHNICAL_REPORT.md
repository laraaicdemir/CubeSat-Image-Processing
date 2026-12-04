# Week 01 — Camera Infrastructure and Image Processing

## Method
Two previously captured Raspberry Pi JPEG images (`demo.jpg`, `test2.jpg`) were processed offline. Their EXIF metadata identifies the Raspberry Pi IMX219 camera and `rpicam-apps` software. OpenCV loads color images as BGR; the script converts them to RGB, HSV and grayscale. NumPy computes channel means. RGB and saturation/value histogram bins cover 0–255; OpenCV hue covers 0–179 (approximately 0–358 degrees). Each histogram counts pixels at each channel value.

## Measured results
| Metric | demo.jpg | test2.jpg |
|---|---:|---:|
| Resolution | 3280 × 2464 | 3280 × 2464 |
| Pixel count | 8,081,920 | 8,081,920 |
| JPEG size (bytes) | 779,323 | 772,053 |
| Mean grayscale (0–255) | 105.82 | 117.57 |
| Mean HSV saturation | 59.53 | 42.17 |
| Mean HSV value | 117.73 | 124.97 |
| EXIF exposure (seconds) | 0.066653 | 0.066653 |
| EXIF ISO | 452 | 499 |

The second image has a higher mean grayscale intensity and HSV value and lower mean saturation. Both images have the same recorded exposure duration and resolution but different recorded ISO. Since scene and lighting were not controlled, the differences cannot be attributed solely to ISO or another camera setting. White balance metadata was not available in these files.

## Validation and limitations
Offline processing was executed successfully on both original images. The generated RGB and HSV histograms, grayscale images and metrics are included. The Picamera2 capture script has been prepared but has not been executed on physical hardware in this session. The existing photographs were captured using rpicam-apps, not the new script. Controlled exposure, white balance and resolution tests remain to be performed on the Raspberry Pi. The task document specifies Raspberry Pi 4 as temporary hardware, while the prior setup used Raspberry Pi 5; confirm the intended board with the team. No cloud detection, JPEG optimization or downlink tests are claimed for this week.

## Conclusion
The offline image-analysis stage is operational. The next step is to validate the new capture script on the available Raspberry Pi and perform controlled camera-parameter tests before moving to JPEG compression and thumbnail evaluation.
