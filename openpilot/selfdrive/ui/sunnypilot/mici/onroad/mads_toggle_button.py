"""
Copyright (c) 2021-, Haibin Wen, sunnypilot, and a number of other contributors.

This file is part of sunnypilot and is licensed under the MIT License.
See the LICENSE.md file in the root directory for more details.
"""
import pyray as rl

from opendbc.sunnypilot.car.tesla.values import TeslaFlagsSP
from openpilot.common.params import Params
from openpilot.selfdrive.ui.ui_state import ui_state
from openpilot.system.ui.lib.application import gui_app
from openpilot.system.ui.widgets import Widget

BUTTON_SIZE = 56
TOP_MARGIN = 8


class MadsToggleButton(Widget):
  """Press-and-hold target at the top center of the onroad camera view that asks selfdrived to toggle MADS (Tesla comma screen button).
  A plain tap does nothing, so a stray touch can't change the steering state."""

  def __init__(self):
    super().__init__()
    self._params = Params()
    self._txt_on = gui_app.texture('icons_mici/mads_on.png', BUTTON_SIZE, BUTTON_SIZE)
    self._txt_off = gui_app.texture('icons_mici/mads_off.png', BUTTON_SIZE, BUTTON_SIZE)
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
      texture, tint = self._txt_on, rl.WHITE
    else:
      texture, tint = self._txt_off, rl.WHITE if mads.available else rl.Color(255, 255, 255, 110)

    rl.draw_texture_ex(texture, rl.Vector2(rect.x, rect.y), 0.0, 1.0, tint)

  @staticmethod
  def button_rect(panel: rl.Rectangle) -> rl.Rectangle:
    return rl.Rectangle(panel.x + (panel.width - BUTTON_SIZE) / 2, panel.y + TOP_MARGIN,
                        BUTTON_SIZE, BUTTON_SIZE)
