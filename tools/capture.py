# Captures images from ArduCam 64MPX camera

import sys
import time
from pathlib import Path
import argparse
from picamera2 import Picamera2
from libcamera import controls as cam_controls

#? TODO: 1. start the script and wait for the camera to set up (focus)
#?       2. start capturing in constant rate (wait for console input), stop any time (Ctrl+C)
#?       3. Github versioning, make repo public
#! focus
#! Solution: We know the distance to the asteroid at each given time, so we can calculate the required focus position and set it manually. This is more reliable than using autofocus, which can fail in low-light conditions.
#! To make this work this scripts funcions should be called from the main script, which has access to the distance to the asteroid at each given time. The main script can then calculate the required focus position and pass it to this script as an argument.

def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("-p", "--period", type=float, default=0.5, help="Seconds between photos")
    parser.add_argument("-m", "--max-photos", type=int, default=100, help="Maximum number of photos to capture")
    parser.add_argument("-o", "--output-directory", type=str, default="cam64_photos", help="Output directory for captured images")
    parser.add_argument("-f", "--focus", action="store_true", default=False, help="Run autofocus before each photo")
    parser.add_argument("-d", "--dark", default=False)
    return parser.parse_args()

def focus(camera):
    #camera.set_controls({
    #    "AfMode": cam_controls.AfModeEnum.Auto,
    #    "AfSpeed": cam_controls.AfSpeedEnum.Fast
    #})
    camera.set_controls({
        "AfMode": cam_controls.AfModeEnum.Manual,
        "LensPosition": 1 / 1 # 1/distance
    })
    af_result = camera.autofocus_cycle()
    print(f"Autofocus {'succeeded' if af_result else 'failed'}")

def capture_photo(camera, out_dir, photo_index):
    filename = out_dir / f"image_{photo_index:03d}.jpg"
    camera.capture_file(str(filename))
    print(f"Captured {filename}")

args = get_args()

out_dir = Path(args.output_directory)
out_dir.mkdir(parents=True, exist_ok=True)

# Configure the cam
controls = {}
controls_dark = {"ExposureTime": 2_000_000 , "AnalogueGain": 8.0, "AeEnable": False,}

if args.dark:
    controls.update(controls_dark)

camera = Picamera2()
preview_conf = camera.create_preview_configuration()
# main={"size": (4624, 3472)}, 
still_conf = camera.create_still_configuration(controls=controls)

try:
    if args.focus:
        # Focus
        camera.configure(preview_conf)
        camera.start()
        time.sleep(1)
        focus(camera)

        # Get the lens position
        lens_pos = camera.capture_metadata()["LensPosition"]
        print(f"Lens position: {lens_pos:.2f}")
        camera.stop()

        # Lock focus for the still mode
        still_conf["controls"]["AfMode"] = cam_controls.AfModeEnum.Manual
        still_conf["controls"]["LensPosition"] = lens_pos

    camera.configure(still_conf)
    camera.start()
    time.sleep(1)

    start = time.monotonic()
    last_capture = None

    for i in range(args.max_photos):
        target = start + i * args.period
        delay = target - time.monotonic()
        if delay > 0:
            time.sleep(delay)
        elif i > 0:
            print(f"Warning: behind schedule by {-delay:.3f} s")

        t0 = time.monotonic()
        capture_photo(camera, out_dir, i)
        t1 = time.monotonic()

        print(f"Photo {i + 1}/{args.max_photos}: capture took {t1 - t0:.3f} s", end="")
        if last_capture is not None:
            print(f", interval since last {t0 - last_capture:.3f} s", end="")
        print()
        last_capture = t0
        
except Exception as e:
    print(f"Error capturing image: {e}", file=sys.stderr)
finally:
    camera.stop()
    camera.close()