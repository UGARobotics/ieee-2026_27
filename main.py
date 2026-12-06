from motor import Drivetrain
import Constants
import time
import Vision

drivetrain = Drivetrain(Constants.MOTORLEFTIN1, Constants.MOTORLEFTIN2,
                        Constants.MOTORRIGHTIN1, Constants.MOTORRIGHTIN2)
camTest = Vision()

# FOR THIS THING MAKE SURE THAT YOU CAN CALL THE MOVE METHODS REPEATEDLY IN A LOOP SINCE ITLL MAKE THE CODE EASIER TO READ

#test left wheel for 1 second
startTime = time.time()
drivetrain.leftMove(Constants.MAXSPEED)
while(time.time() - 1 < startTime):
    continue
drivetrain.brake()

#test right wheel for 1 second
startTime = time.time()
drivetrain.rightMove(Constants.MAXSPEED)
while(time.time() - 1 < startTime):
    continue
drivetrain.brake()

#test both at the same time for one second
startTime = time.time()
drivetrain.move(Constants.MAXSPEED)
while(time.time() - 1 < startTime):
    continue

#test reversing
drivetrain.reverse()

#test getting speeds (should be -0.5) and checks if the isMoving() method works
print(drivetrain.getLeftSpeed)
print(drivetrain.getRightSpeed)
print(drivetrain.isMoving())

drivetrain.brake()

camTest.testVision()