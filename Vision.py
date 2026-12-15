from picamera2 import Picamera2
import cv2
from  pupil_apriltags import Detector
import Constants
import time

class Vision:
    def __init__(self):
        self.camera = Picamera2()
        self.config = self.camera.create_preview_configuration(main={"format": 'RGB888', "size": (640, 480)})
        self.camera.configure(self.config)
        self.detector = Detector(families="tagStandard41h12")

    #Starts the camera
    def startCam(self):
        self.camera.start()

    #Stops the camera
    def stopCam(self):
        self.camera.stop()

    #Get the capture array (what the apriltag model will use to detect apriltags)
    def getCaptureArray(self):
        return self.camera.capture_array()

    #Converts the capture array into grayscale so it can be used with the pupil_apriltags library
    def createGrayscale(self, array):
        return cv2.cvtColor(array, cv2.COLOR_BGR2GRAY)

    def flipArray(self, array):
        return cv2.rotate(array, cv2.ROTATE_180)

    #Get the results found in the grayscale array
    def getResults(self, grayscaleArray):
        return self.detector.detect(img=grayscaleArray)

    #Get the id from the results
    def getFiducialId(self, results):
        ids = list()
        for result in results:
            ids.append(result.tag_id)
        return ids

    #Simple method that gets the fiducial id of tags seen by calling getCaptureArray, then createGrayscale, then getResults, and finally getFiducialId
    def simpleId(self):
        return self.getFiducialId(
            self.getResults(
                self.flipArray(
                    self.createGrayscale(
                        self.getCaptureArray()))))

    #Simple test method to see if the camera can actually detect apriltags
    def testVision(self):
        self.startCam()
        try:
            if Constants.DEBUG_CAMERA:
                while True:
                    fiducialId = self.simpleId()
                    cv2.imshow("output", self.flipArray(self.createGrayscale(self.getCaptureArray())))
                    cv2.waitKey(1)
                    print(fiducialId)
        except KeyboardInterrupt:
            pass
        finally:
            cv2.destroyAllWindows()
            self.stopCam()