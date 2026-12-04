from picamera2 import Picamera2
import cv2
from  pupil_apriltags import Detector
import numpy
import Constants

camera = Picamera2()
config = camera.create_preview_configuration(main={"format": 'RGB888', "size": (640, 480)})
camera.configure(config)

detector = Detector(families="tagStandard41h12")

camera.start()
if Constants.DEBUG_CAMERA:
    while True:
        array = camera.capture_array()
        gray = cv2.cvtColor(array, cv2.COLOR_RGB2GRAY)

        results = detector.detect(img=gray)

        fiducialId = results.tag_id

        print(fiducialId)
camera.stop()