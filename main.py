from motor import Drivetrain
import Constants
import time
from Vision import Vision

drivetrain = Drivetrain(Constants.MOTORLEFTIN1, Constants.MOTORLEFTIN2,
                        Constants.MOTORRIGHTIN1, Constants.MOTORRIGHTIN2)
camTest = Vision()

# FOR THIS THING MAKE SURE THAT YOU CAN CALL THE MOVE METHODS REPEATEDLY IN A LOOP SINCE ITLL MAKE THE CODE EASIER TO READ

#test left wheel for 1 second
drivetrain.leftMove(Constants.MAXSPEED)
time.sleep(1)
drivetrain.brake()

#test right wheel for 1 second
drivetrain.rightMove(Constants.MAXSPEED)
time.sleep(1)
drivetrain.brake()

#test both at the same time for one second
drivetrain.move(Constants.MAXSPEED)
time.sleep(1)

#test reversing
drivetrain.reverse()

#test getting speeds (should be -0.5) and checks if the isMoving() method works
print(drivetrain.getLeftSpeed())
print(drivetrain.getRightSpeed())
print(drivetrain.isMoving())
time.sleep(1)
drivetrain.brake()

#camTest.testVision()