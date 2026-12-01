# NOVA Desktop

A lightweight, Wayland-based Debian desktop distribution with a custom GTK4 panel and a unified dark visual identity.

NOVA is built on Debian 13 (Trixie), using Labwc as its Wayland compositor. It combines carefully selected Linux desktop components with an original desktop panel developed in Python.

## Overview

NOVA explores how a minimal desktop environment can be assembled by integrating existing Wayland components with custom-built interface elements.

### Features

- Debian 13 (Trixie) live ISO.
- Labwc Wayland compositor (wlroots-based).
- Custom Python and GTK4 desktop panel.
- GTK4 Layer Shell integration for panel positioning.
- Customized Wofi application launcher.
- Foot terminal emulator.
- greetd and tuigreet login interface.
- Dark interface with purple and lavender accents.

## Screenshots

![NOVA Desktop](screenshots/nova-desktop.png)

## Technology Stack

| Component | Technology |
|---|---|
| Base distribution | Debian 13 (Trixie) |
| Build system | Debian Live Build |
| Display protocol | Wayland |
| Compositor | Labwc |
| Original panel | Python, GTK4, GTK4 Layer Shell |
| Application launcher | Wofi |
| Terminal | Foot |
| Login manager | greetd, tuigreet |
| Background utility | swaybg |

## Project Structure

```text
nova-desktop/
├── auto/
├── config/
│   ├── hooks/
│   ├── includes.chroot/
│   └── package-lists/
├── desktop/
│   └── panel/
│       └── nova-panel.py
├── docs/
│   ├── architecture.md
│   ├── implementation.md
│   └── design-decisions.md
├── local/
├── build-iso.sh
└── README.md
```

## Building NOVA

### Requirements

- Debian 13 or a compatible Debian environment.
- Debian Live Build.
- Required build dependencies: debootstrap, xorriso, squashfs-tools, and related Live Build dependencies.
- Root privileges for the build process.

### Build

Clone the repository:

```bash
git clone https://github.com/punyachourishi06-glitch/nova-desktop.git
cd nova-desktop
```

Install the build tools if they are not already available:

```bash
sudo apt update
sudo apt install live-build debootstrap xorriso squashfs-tools
```

Build the ISO:

```bash
sudo ./build-iso.sh
```

The generated image is:

`nova-desktop-amd64.hybrid.iso`

## Running in QEMU

The ISO was tested using QEMU with 4 GB RAM and 2 virtual CPUs.

Example command on Windows PowerShell:

```powershell
& "C:\Program Files\qemu\qemu-system-x86_64.exe" -machine q35 -m 4096 -smp 2 -cdrom "D:\NOVA\nova-desktop-amd64.hybrid.iso" -boot d -vga std -display sdl
```

## Keyboard Shortcuts

| Shortcut | Action |
|---|---|
| Super + D | Open application launcher |
| Super + Enter | Open terminal |
| Super + Q | Close active window |
| Super + Escape | Exit Labwc |

## Documentation

- [Architecture](docs/architecture.md)
- [Implementation](docs/implementation.md)
- [Design Decisions](docs/design-decisions.md)

## Testing

The generated ISO was booted and tested in QEMU.

The following were verified:
- Live login and desktop startup.
- Wayland session.
- NOVA panel visibility and clock.
- Wofi application launcher.
- Foot terminal launch.

## Current Limitations

NOVA is a functional desktop prototype, not a complete desktop environment.

- The workspace indicator is currently static.
- The panel does not yet include a system tray or settings interface.
- No graphical installer or persistent live-session setup is included.
- Testing has been limited to QEMU; physical hardware compatibility remains unverified.

## Project Status

Prototype — bootable ISO and core desktop components implemented.
