# Palindromic FFT captures — proposed editorial addition

These original images come from the already completed STEP 14L-R isolated CPU
qualification of the exact source bytes released as PGA 1.2.0. No new experiment
or screenshot was produced for this editorial package.

## Source and capture

Runtime 1.2.0, Linux/Qt offscreen. The native manifests record capture/export time
2026-12-02T21:51:31Z and observed module hashes matching release commit
84ddba25084b130ddfc9206d19c994316aa1c08a. Their Git observation is unavailable;
that release commit was not invented as a contemporaneously observed capture HEAD.

The original validation script used the real MainWindow, FFT 2D and Save FFT
implementation and w.grab() for each GUI image. Only the destination chooser
was automated. The GUI image hash is recorded separately in the editorial
CAPTURE_CONFIGURATIONS.json; the unchanged native manifests cover native
Matplotlib PNG exports, not the GUI screenshot bytes. No raster edits.

## Manual reproduction setup

Use the released software in a suitable environment and a fresh output directory.
Select Rectangular, X=19, Y=10, Z=3, Start=1, CPU, Linear, XY and accumulation through level 3/3.
Select Palindromic Numbers or Palindromic Primes, draw a current valid result,
select FFT 2D and draw. Save FFT produces the native spectrum and sidecar. The
recorded complete source settings are in CAPTURE_CONFIGURATIONS.json, an
editorial observation document, not a native loadable configuration.

Colours encode the FFT power view; they do not label each original integer as
palindromic. The linked small 1..100 triangular example elsewhere in the guide
has different dimensions, geometry and purpose. No PAL GPU or triangular FFT
support is implied. Renderer/fonts/DPI can change screenshot pixels; this is
not a new real-display author test or a universal pixel-reproduction claim.

## Integrity, attribution and scope

Copyright zampro79; original PGA software/output material follows the project's
MIT scope, preserving Qt/Matplotlib/other dependency terms. The ICR CC BY 4.0
scope does not automatically apply to these GUI images. Preserve original names
and bytes of PNGs and native sidecars. Public inclusion remains subject to the
author's editorial/privacy/licensing approval; this external candidate does not
publish them or change the immutable release ZIP.
