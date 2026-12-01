# NOVA Desktop — Implementation

## 1. Base Distribution

NOVA is built on Debian 13 (Trixie), using Debian Live Build to produce an amd64 hybrid ISO.

The package selection is maintained in:

- `config/package-lists/live.list.chroot`
- `config/package-lists/nova.list.chroot`

The package lists include the Wayland desktop components, login manager, terminal, launcher, panel dependencies, utilities, fonts, and networking tools.

## 2. Login and Session Setup

The login interface uses greetd with tuigreet.

The greetd configuration is included at:

`config/includes.chroot/etc/greetd/config.toml`

The default session launches Labwc. A Live Build hook enables the greetd service during image construction:

`config/hooks/live/0100-enable-greetd.hook.chroot`

## 3. Labwc Configuration

The default Labwc configuration is supplied through the skeleton user's home directory:

`config/includes.chroot/etc/skel/.config/labwc/`

Keyboard shortcuts:

| Shortcut | Action |
|---|---|
| Super + D | Open Wofi |
| Super + Enter | Open Foot |
| Super + Q | Close active window |
| Super + Escape | Exit Labwc |

The autostart script launches the NOVA background and panel when the desktop session begins.

## 4. Original Component: NOVA Panel

The panel is implemented in Python using GTK4 and GTK4 Layer Shell.

Source:

`desktop/panel/nova-panel.py`

The application creates a borderless GTK window and configures it as a Wayland layer-shell surface.

Its layout includes:

- A NOVA launcher button that opens Wofi.
- A workspace indicator.
- A clock displaying the current time.

The clock refreshes every 30 seconds using GLib's timeout mechanism.

The panel source is included in the live filesystem at:

`/usr/share/nova-panel/nova-panel.py`

## 5. Customized Component: Wofi

Wofi is used as the application launcher.

Its configuration and stylesheet are included at:

`config/includes.chroot/etc/skel/.config/wofi/`

The configuration sets the launcher dimensions, centered position, prompt, and application-launching behavior.

The CSS defines the NOVA visual identity through a dark background, purple accents, rounded elements, and customized selected-entry styling.

## 6. Visual Design

NOVA uses a dark interface with purple and lavender accents.

The design prioritizes:
- Minimal visual clutter.
- Consistent styling across desktop components.
- Clear visual hierarchy.
- Lightweight existing Linux components instead of a completely new desktop stack.

## 7. Build and Validation

The ISO is generated using Debian Live Build.

The build configuration is maintained in the project root. The helper script `build-iso.sh` provides a repeatable build entry point.

The generated ISO was tested in QEMU with 4 GB of memory and two virtual CPUs.

During testing:
- The live login screen appeared.
- Login with the NOVA live user succeeded.
- The desktop started in a Wayland session.
- The NOVA panel appeared.
- Wofi opened and displayed applications.
- Foot launched successfully.

The session type was checked from the terminal using:

`echo $XDG_SESSION_TYPE`

The reported session type was `wayland`.

## 8. Current Limitations

The current implementation is a functional prototype rather than a complete desktop environment.

- The workspace indicator is static and does not track actual workspace changes.
- The panel currently provides a launcher, workspace label, and clock; it does not include a full system tray or settings interface.
- The image is configured as a live system; a graphical installer and persistent live-session setup are not included.
- Testing has been performed in QEMU, not across physical hardware.
- Hardware-specific compatibility and broader application testing remain future work.
