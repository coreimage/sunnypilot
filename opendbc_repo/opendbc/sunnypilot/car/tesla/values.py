"""
Copyright (c) 2021-, Haibin Wen, sunnypilot, and a number of other contributors.

This file is part of sunnypilot and is licensed under the MIT License.
See the LICENSE.md file in the root directory for more details.
"""
from enum import IntFlag


class TeslaFlagsSP(IntFlag):
  HAS_VEHICLE_BUS = 1  # Multi-finger infotainment press signal is present on the VEHICLE bus with the deprecated Tesla harness installed
  COOP_STEERING = 2  # Coop steering
  MADS_SCREEN_BUTTON_3_FINGER = 4
  MADS_SCREEN_BUTTON_4_FINGER = 8
  MADS_SCREEN_BUTTON_5_FINGER = 16
  MADS_COMMA_TOGGLE = 32  # MADS is toggled from the comma screen, no car signal needed


class MadsWheelButton:
  # Steering wheel button on the party bus used as a MADS toggle. Disabled until the real signal is captured.
  # Keep in sync with TESLA_MADS_WHEEL_BUTTON_* in opendbc/safety/modes/tesla.h
  ENABLED = False
  MSG = "UI_warning"  # must be a message in the party parser (car/tesla/carstate.py)
  SIGNAL = "scrollWheelPressed"
  PRESSED_VALUE = 1


class MadsScreenButtonType:
  OFF = 0
  THREE_FINGER = 1
  FOUR_FINGER = 2
  FIVE_FINGER = 3
  COMMA_SCREEN = 4


class TeslaSafetyFlagsSP:
  HAS_VEHICLE_BUS = 1
  MADS_SCREEN_BUTTON_3_FINGER = 2
  MADS_SCREEN_BUTTON_4_FINGER = 4
  MADS_SCREEN_BUTTON_5_FINGER = 8
  MADS_COMMA_TOGGLE = 16


def tesla_mads_toggle_available(has_vehicle_bus: bool, screen_button: int) -> bool:
  """Full MADS needs a way to toggle it: the comma screen, a wheel button, or the car's screen over the vehicle bus."""
  if MadsWheelButton.ENABLED or screen_button == MadsScreenButtonType.COMMA_SCREEN:
    return True
  return has_vehicle_bus and screen_button != MadsScreenButtonType.OFF
