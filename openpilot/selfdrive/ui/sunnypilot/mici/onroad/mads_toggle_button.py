"""
Copyright (c) 2021-, Haibin Wen, sunnypilot, and a number of other contributors.

This file is part of sunnypilot and is licensed under the MIT License.
See the LICENSE.md file in the root directory for more details.
"""
import pyray as rl

from opendbc.sunnypilot.car.tesla.values import TeslaFlagsSP
from openpilot.common.params import Params
from openpilot.selfdrive.ui.ui_state import ui_state
from openpilot.system.ui.lib.application import FontWeight, gui_app
from openpilot.system.ui.widgets import Widget

BUTTON_SIZE = 56
BOTTOM_MARGIN = 24


class MadsToggleButton(Widget):
  """Press-and-hold target in the onroad side panel that asks selfdrived to toggle MADS (Tesla comma screen button).
  A plain tap does nothing, so a stray touch can't change the steering state."""

  def __init__(self):
    super().__init__()
    self._params = Params()
    self.set_long_press_callback(self._on_long_press)

  @staticmethod
  def available() -> bool:
    return (ui_state.started and ui_state.CP is not None and ui_state.CP.brand == "tesla" and
            ui_state.CP_SP is not None and bool(ui_state.CP_SP.flags & TeslaFlagsSP.MADS_COMMA_TOGGLE))

  def _on_long_press(self):
    self._params.put_bool("MadsToggleRequest", True)

  def _render(self, rect: rl.Rectangle):
    mads = ui_state.sm["selfdriveStateSP"].mads
    if mads.enabled:
      color = rl.Color(0, 200, 120, 255)
    elif mads.available:
      color = rl.Color(70, 70, 70, 255)
    else:
      color = rl.Color(40, 40, 40, 255)

    rl.draw_rectangle_rounded(rect, 0.4, 10, color)

    font = gui_app.font(FontWeight.BOLD)
    size = rl.measure_text_ex(font, "M", 32, 0)
    rl.draw_text_ex(font, "M", rl.Vector2(rect.x + (rect.width - size.x) / 2, rect.y + (rect.height - size.y) / 2),
                    32, 0, rl.WHITE)

  @staticmethod
  def button_rect(panel: rl.Rectangle) -> rl.Rectangle:
    return rl.Rectangle(panel.x + (panel.width - BUTTON_SIZE) / 2, panel.y + panel.height - BUTTON_SIZE - BOTTOM_MARGIN,
                        BUTTON_SIZE, BUTTON_SIZE)
