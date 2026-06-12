import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/s-lin/LIN/ros2_ws/install/fishbot_application'
