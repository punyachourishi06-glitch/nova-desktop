# NOVA Desktop — Architecture

## 1. Overview

NOVA Desktop is a lightweight Debian-based desktop distribution built on Debian 13 (Trixie). It uses the Wayland display protocol and Labwc, a stacking Wayland compositor built on wlroots.

The system combines existing Linux desktop components with an original GTK4 panel developed specifically for NOVA.

## 2. System Architecture

The desktop is composed of the following layers:

- **Base system:** Debian 13 (Trixie), packaged using Debian Live Build.
- **Display server protocol:** Wayland.
- **Compositor:** Labwc, responsible for window management and the Wayland session.
- **Login manager:** greetd with tuigreet for the login interface.
- **Application launcher:** Wofi, configured and themed for NOVA.
- **Terminal emulator:** Foot.
- **Original desktop component:** NOVA Panel, implemented in Python using GTK4 and GTK4 Layer Shell.
- **Background utility:** swaybg.

## 3. Boot and Session Flow

1. The system boots from the Debian Live ISO.
2. greetd starts the tuigreet login interface.
3. After login, Labwc starts the Wayland session.
4. Labwc reads the user's configuration from `~/.config/labwc/`.
5. The autostart script launches swaybg and the NOVA Panel.
6. Users can open applications through Wofi or launch a terminal using the configured keyboard shortcut.

## 4. Component Interaction

### Labwc

Labwc manages windows and provides the Wayland desktop session. Its configuration defines keyboard shortcuts and startup applications.

### NOVA Panel

The original panel is a Python GTK4 application. GTK4 Layer Shell positions it as a top-layer surface, anchors it to the top and both sides of the screen, and reserves a 42-pixel exclusive zone.

The panel contains:
- NOVA launcher button
- Static workspace indicator
- Clock updated every 30 seconds

The launcher button starts Wofi.

### Wofi

Wofi provides the application launcher. NOVA supplies a custom configuration and CSS stylesheet to establish consistent dimensions, colors, typography, spacing, and selection styling.

### Foot

Foot is the terminal emulator and is launched using the configured Super+Enter shortcut.

## 5. Configuration and Integration

System-wide files are placed under `config/includes.chroot/` so Debian Live Build includes them in the generated filesystem.

The original panel source is maintained under `desktop/panel/` and copied into the live filesystem at `/usr/share/nova-panel/`.

The greetd service is enabled through a Debian Live Build chroot hook.

## 6. Build Architecture

Debian Live Build uses the configuration in the project root to:

1. Bootstrap the Debian Trixie base system.
2. Install packages listed in `config/package-lists/`.
3. Include NOVA configuration and application files.
4. Enable the login service.
5. Generate a bootable hybrid ISO image.

The resulting image is named `nova-desktop-amd64.hybrid.iso`.
