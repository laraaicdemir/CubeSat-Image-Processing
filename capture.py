"""Capture a JPEG on Raspberry Pi using Picamera2 (hardware required)."""
import argparse
from pathlib import Path
from time import sleep

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--output', default='images/capture.jpg')
    p.add_argument('--width', type=int, default=3280)
    p.add_argument('--height', type=int, default=2464)
    p.add_argument('--exposure', type=int, help='Manual exposure in microseconds')
    p.add_argument('--gain', type=float, help='Manual analogue gain')
    p.add_argument('--colour-gains', type=float, nargs=2, metavar=('RED','BLUE'))
    a = p.parse_args()
    from picamera2 import Picamera2
    cam = Picamera2()
    try:
        cam.configure(cam.create_still_configuration(main={'size': (a.width, a.height)}))
        controls = {}
        if a.exposure is not None or a.gain is not None:
            controls['AeEnable'] = False
            if a.exposure is not None: controls['ExposureTime'] = a.exposure
            if a.gain is not None: controls['AnalogueGain'] = a.gain
        if a.colour_gains is not None:
            controls.update(AwbEnable=False, ColourGains=tuple(a.colour_gains))
        if controls: cam.set_controls(controls)
        cam.start()
        sleep(2)
        Path(a.output).parent.mkdir(parents=True, exist_ok=True)
        metadata = cam.capture_file(a.output)
        print(f'Saved {a.output}: {metadata}')
    finally:
        cam.close()

if __name__ == '__main__': main()
