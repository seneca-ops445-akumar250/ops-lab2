#!/usr/bin/env python3
# Author: Amit Kumar
# Author ID: akumar250
# Date Created: 2025/09/28

import sys

# Default timer = 3 if no argument provided
if len(sys.argv) == 1:
    timer = 3
else:
    timer = int(sys.argv[1])

while timer != 0:
    print(timer)
    timer -= 1

print("blast off!")
