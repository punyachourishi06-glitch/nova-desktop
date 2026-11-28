
import gi
import subprocess
from datetime import datetime

gi.require_version("Gtk", "4.0")
gi.require_version("Gtk4LayerShell", "1.0")

from gi.repository import Gtk, Gdk, GLib, Gtk4LayerShell


class NovaPanel(Gtk.Application):

    def __init__(self):
        super().__init__(application_id="com.nova.desktop.panel")

    def do_activate(self):
        window = Gtk.ApplicationWindow(application=self)
        window.set_title("NOVA Panel")
        window.set_decorated(False)
        window.set_resizable(False)
        window.set_default_size(1000, 42)

        # Configure as a Wayland top panel
        Gtk4LayerShell.init_for_window(window)
        Gtk4LayerShell.set_layer(
            window, Gtk4LayerShell.Layer.TOP
        )
        Gtk4LayerShell.set_anchor(
            window, Gtk4LayerShell.Edge.TOP, True
        )
        Gtk4LayerShell.set_anchor(
            window, Gtk4LayerShell.Edge.LEFT, True
        )
        Gtk4LayerShell.set_anchor(
            window, Gtk4LayerShell.Edge.RIGHT, True
        )
        Gtk4LayerShell.set_exclusive_zone(window, 42)
        Gtk4LayerShell.set_namespace(window, "nova-panel")

        # Main panel layout
        bar = Gtk.Box(
            orientation=Gtk.Orientation.HORIZONTAL,
            spacing=12
        )
        bar.set_margin_start(18)
        bar.set_margin_end(18)
        bar.set_margin_top(5)
        bar.set_margin_bottom(5)

        # NOVA launcher button
        launcher = Gtk.Button(label="✦  NOVA")
        launcher.add_css_class("launcher")
        launcher.connect("clicked", self.open_launcher)

        # Workspace indicator
        workspace = Gtk.Label(label="WORKSPACE 1")
        workspace.add_css_class("workspace")

        # Clock
        self.clock = Gtk.Label()
        self.clock.add_css_class("clock")
        self.update_clock()
        GLib.timeout_add_seconds(30, self.update_clock)

        bar.append(launcher)
        bar.append(workspace)

        spacer = Gtk.Box()
        spacer.set_hexpand(True)
        bar.append(spacer)

        bar.append(self.clock)

        window.set_child(bar)

        # Apply NOVA styling
        css = """
        window {
            background-color: #11111f;
            color: #eeeeff;
        }

        button.launcher {
            background: #27213f;
            color: #c7a7ff;
            border: 1px solid #7653b5;
            border-radius: 9px;
            padding: 5px 14px;
            font-weight: bold;
        }

        button.launcher:hover {
            background: #3b2b5e;
        }

        label.workspace {
            color: #9b91b5;
            font-size: 11px;
            padding-left: 12px;
        }

        label.clock {
            color: #d8ccff;
            font-weight: bold;
            padding: 0 8px;
        }
        """

        provider = Gtk.CssProvider()
        provider.load_from_data(css)

        display = Gdk.Display.get_default()
        Gtk.StyleContext.add_provider_for_display(
            display,
            provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

        window.present()

    def open_launcher(self, button):
        subprocess.Popen(["wofi", "--show", "drun"])

    def update_clock(self):
        self.clock.set_text(datetime.now().strftime("%H:%M"))
        return True


app = NovaPanel()
app.run()
