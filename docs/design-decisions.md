# NOVA Desktop — Design Decisions

## 1. Project Philosophy

NOVA is designed around three principles:

- **Lightweight:** Prefer efficient existing Linux components over a large desktop environment.
- **Minimal:** Keep the desktop interface focused on essential functionality.
- **Consistent:** Apply one visual identity across the panel, launcher, and desktop.

## 2. Why Debian 13?

Debian provides a stable package ecosystem, extensive hardware support, and a reproducible foundation for a custom distribution.

Debian Live Build was selected because it provides a structured way to configure packages, include custom files, run build hooks, and generate bootable live images.

## 3. Why Labwc?

Labwc is a stacking Wayland compositor built on wlroots.

It provides window management and a Wayland session without requiring a full desktop environment. This makes it a suitable foundation for a lightweight desktop where individual components can be selected and customized.

## 4. Why GTK4 and GTK4 Layer Shell?

The NOVA Panel was developed in Python using GTK4.

GTK4 provides the interface toolkit, while GTK4 Layer Shell allows the panel to behave as a desktop layer rather than an ordinary application window.

This makes it possible to anchor the panel to the top of the screen and reserve space for it.

## 5. Why Wofi?

Wofi is a lightweight application launcher that integrates with Wayland.

Instead of developing a launcher from scratch, NOVA customizes Wofi through its configuration and CSS. This keeps the implementation focused on the original panel while maintaining a consistent interface.

## 6. Why Foot?

Foot is a lightweight terminal emulator designed for Wayland. It complements the minimal desktop stack and provides access to command-line applications.

## 7. Visual Identity

The dark background and purple/lavender accents were chosen to give NOVA a recognizable identity without adding unnecessary visual complexity.

Rounded controls, restrained spacing, and clear typography help maintain consistency across the panel and launcher.

## 8. Trade-offs and Future Improvements

The project prioritizes a working desktop prototype over implementing every desktop feature.

The current workspace indicator is intentionally simple and is not connected to compositor workspace state.

Potential future improvements include:
- Dynamic workspace indicators connected to Labwc.
- A system tray and additional panel controls.
- A dedicated settings interface.
- More complete hardware and application testing.
- An installer and persistent live-session support.
