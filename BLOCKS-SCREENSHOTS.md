# VEXcode Blocks Screenshots Checklist

This file lists every Blocks screenshot needed for the tutorials.
Replace each placeholder image with a real VEXcode Blocks screenshot.

## How to create screenshots

1. Open VEXcode IQ in Blocks mode
2. Build the program described in the "What to show" column
3. Take a screenshot of the Blocks workspace (crop to just the blocks)
4. Save as PNG at the file path listed below
5. Recommended size: 600-800px wide

---

## src/content/getting-started/first-program.mdx

| # | File Path | What to Show | Python Equivalent |
|---|-----------|-------------|-------------------|
| 1 | `/images/blocks/getting-started/robot-configuration-setup.png` | Drivetrain configuration: left motor on Port 1, right motor on Port 6, SmartDrive with gyro | `# Library imports \\| from vex import * \\|  \\| # Brain should be defined by...` |
| 2 | `/images/blocks/getting-started/drive-forward-basic.png` | Full program: robot config + drive_for(FORWARD, 12, INCHES) | `# Library imports \\| from vex import * \\|  \\| # Brain should be defined by...` |
| 3 | `/images/blocks/getting-started/drive-forward-and-turn.png` | Full program: drive forward 12 inches, wait 0.5s, turn right 90 degrees | `# Library imports \\| from vex import * \\|  \\| # Brain should be defined by...` |
| 4 | `/images/blocks/getting-started/controlling-speed.png` | set_drive_velocity(50, PERCENT), set_turn_velocity(30, PERCENT), then drive and turn | `# Set how fast the robot drives (as a percentage of max speed) \\| drivetrain...` |
| 5 | `/images/blocks/getting-started/motor-direction-fix.png` | Motor constructor with reversed True/False values to fix backward driving | `# If the robot goes backward, try changing these \\| left_motor = Motor(Ports...` |
| 6 | `/images/blocks/getting-started/drive-in-square.png` | Full program: set velocities, for loop repeating drive_for + turn_for 4 times | `# Library imports \\| from vex import * \\|  \\| # Brain should be defined by...` |

## src/content/getting-started/setting-up-vexcode.mdx

| # | File Path | What to Show | Python Equivalent |
|---|-----------|-------------|-------------------|
| 1 | `/images/blocks/getting-started/starter-code.png` | Default starter project: from vex import *, brain = Brain() | `# Library imports \\| from vex import * \\|  \\| # Brain should be defined by...` |

## src/content/tutorials/beginner/drivetrain-basics.mdx

| # | File Path | What to Show | Python Equivalent |
|---|-----------|-------------|-------------------|
| 1 | `/images/blocks/beginner/motor-and-drivetrain-config.png` | Configure left_motor, right_motor (reversed), and Drivetrain with wheel travel and track width | `# Configure individual motors \\| left_motor = Motor(Ports.PORT1, False) \\| ...` |
| 2 | `/images/blocks/beginner/drive-for-command.png` | Single command: drivetrain.drive_for(FORWARD, 12, INCHES) | `drivetrain.drive_for(FORWARD, 12, INCHES)` |
| 3 | `/images/blocks/beginner/turn-for-command.png` | Single command: drivetrain.turn_for(RIGHT, 90, DEGREES) | `drivetrain.turn_for(RIGHT, 90, DEGREES)` |
| 4 | `/images/blocks/beginner/set-drive-velocity.png` | Single command: drivetrain.set_drive_velocity(50, PERCENT) | `drivetrain.set_drive_velocity(50, PERCENT)` |
| 5 | `/images/blocks/beginner/set-turn-velocity.png` | Single command: drivetrain.set_turn_velocity(30, PERCENT) | `drivetrain.set_turn_velocity(30, PERCENT)` |
| 6 | `/images/blocks/beginner/continuous-driving.png` | Non-blocking drive(FORWARD) followed by drivetrain.stop() | `drivetrain.drive(FORWARD) \\| # Robot keeps driving... \\| # Some time later:...` |
| 7 | `/images/blocks/beginner/starting-speed-config.png` | Recommended starting speeds: drive at 40%, turn at 25% | `# A good starting configuration \\| drivetrain.set_drive_velocity(40, PERCENT...` |
| 8 | `/images/blocks/beginner/l-shape-pattern.png` | Set velocities, drive forward 24 inches, turn right 90, drive forward 12 inches | `# L-shape pattern \\| drivetrain.set_drive_velocity(40, PERCENT) \\| drivetra...` |
| 9 | `/images/blocks/beginner/square-pattern.png` | Set velocities, for loop: drive_for 18 inches + turn_for RIGHT 90, repeated 4 times | `# Square pattern \\| drivetrain.set_drive_velocity(40, PERCENT) \\| drivetrai...` |

## src/content/tutorials/beginner/sensor-intro.mdx

| # | File Path | What to Show | Python Equivalent |
|---|-----------|-------------|-------------------|
| 1 | `/images/blocks/beginner/distance-sensor-setup.png` | Single line: distance_sensor = Distance(Ports.PORT2) | `distance_sensor = Distance(Ports.PORT2)` |
| 2 | `/images/blocks/beginner/distance-reading-values.png` | Read distance in MM and INCHES: distance_sensor.object_distance() | `# Get distance in millimeters \\| dist = distance_sensor.object_distance(MM) ...` |
| 3 | `/images/blocks/beginner/drive-until-near-wall.png` | Set velocity, drive(FORWARD), while loop checking distance > 100mm, then stop | `distance_sensor = Distance(Ports.PORT2) \\|  \\| drivetrain.set_drive_velocit...` |
| 4 | `/images/blocks/beginner/bumper-sensor-setup.png` | Single line: bumper = Bumper(Ports.PORT4) | `bumper = Bumper(Ports.PORT4)` |
| 5 | `/images/blocks/beginner/bumper-pressing-check.png` | If bumper.pressing() then drivetrain.stop() | `if bumper.pressing(): \\|     # The bumper is being pressed right now \\|    ...` |
| 6 | `/images/blocks/beginner/wall-alignment.png` | Drive slowly forward, while not bumper.pressing() wait, then stop | `# Drive slowly into a wall for alignment \\| drivetrain.set_drive_velocity(20...` |
| 7 | `/images/blocks/beginner/color-sensor-setup.png` | Single line: color_sensor = ColorSensor(Ports.PORT5) | `color_sensor = ColorSensor(Ports.PORT5)` |
| 8 | `/images/blocks/beginner/color-detection.png` | Read color_sensor.color(), if RED do X, elif BLUE do Y | `detected = color_sensor.color() \\|  \\| if detected == Color.RED: \\|     # ...` |
| 9 | `/images/blocks/beginner/near-object-detection.png` | If color_sensor.is_near_object() then do something | `if color_sensor.is_near_object(): \\|     # Something is right in front of th...` |
| 10 | `/images/blocks/beginner/inertial-sensor-setup.png` | Single line: inertial = Inertial(Ports.PORT3) | `inertial = Inertial(Ports.PORT3)` |
| 11 | `/images/blocks/beginner/inertial-calibration.png` | inertial.calibrate() followed by wait(2, SECONDS) | `inertial.calibrate() \\| wait(2, SECONDS)` |
| 12 | `/images/blocks/beginner/inertial-heading.png` | Single line: current_heading = inertial.heading() | `current_heading = inertial.heading()` |
| 13 | `/images/blocks/beginner/inertial-based-turn.png` | Calibrate, set_heading(0), turn(RIGHT), while heading < 90 wait, stop | `inertial = Inertial(Ports.PORT3) \\| inertial.calibrate() \\| wait(2, SECONDS...` |
| 14 | `/images/blocks/beginner/combined-sensor-routine.png` | Full routine: distance sensor + inertial sensor, drive to wall, turn 90, drive forward | `# ---- Sensor Setup ---- \\| distance_sensor = Distance(Ports.PORT2) \\| iner...` |
| 15 | `/images/blocks/beginner/sensor-timeout-backup.png` | Timer-based timeout: while distance > 100 AND timer < 5 seconds, then stop | `# Drive toward wall, but stop after 5 seconds no matter what \\| timer = Time...` |

## src/content/mix-n-match/game-breakdown.mdx

| # | File Path | What to Show | Python Equivalent |
|---|-----------|-------------|-------------------|
| 1 | `/images/blocks/mix-n-match/organized-auto-functions.png` | Three functions: grab_orange_pin(), build_stack(), score_in_floor_goal() with drivetrain and intake commands | `def grab_orange_pin(): \\|     # Drive to nearest orange pin and pick it up \...` |

---

**Total screenshots needed: 32**

### Progress

- [ ] first-program (6 screenshots)
- [ ] setting-up-vexcode (1 screenshots)
- [ ] drivetrain-basics (9 screenshots)
- [ ] sensor-intro (15 screenshots)
- [ ] game-breakdown (1 screenshots)
