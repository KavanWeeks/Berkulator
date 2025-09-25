import ArmClass
Base = ArmClass.link(joint='base', alpha=0, a=2, d=2, theta=0,)
ShoulderYaw = ArmClass.link(joint='revolute', alpha=0, a=0, d=0, theta=0, rangeOfMotion =[-90,90])
ShoulderPitch = ArmClass.link(joint='revolute', alpha=90, a=0, d=0, theta=-30, rangeOfMotion =[-90, 90])
Elbow = ArmClass.link(joint='revolute', alpha=0, a=3.75, d=0, theta=135, rangeOfMotion =[-150, 150])
Wrist = ArmClass.link(joint='revolute', alpha=0, a=4.25, d=0, theta=-10, rangeOfMotion =[-90,90])

links = [Base, ShoulderYaw, ShoulderPitch  , Elbow, Wrist]
ArmClass.arm([Base, ShoulderYaw, ShoulderPitch  , Elbow, Wrist])