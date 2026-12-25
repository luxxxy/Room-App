# Room App — development handoff

Updated: 2026-12-25

## Workflow
Read this file at the start of each new development chat, verify current main and recent commits, then continue unfinished work. Update this file after each meaningful change with commit references, remaining tasks and actual test results. Never mark untested changes as verified. Work directly via GitHub without Codex for now. Preserve working auto-updates.

## Last reported state
Previous chat reported commit `366cd2f` on main; visual results and FPS were not verified and no separate build was launched. Verify against GitHub before proceeding. User reported night lighting improved; daytime still needs rework. Version series 5.49 / 5.49.1 was discussed; verify current version in source.

## Priorities
- Continue lighting and materials overhaul: natural daylight, day/night exposure, realistic shadows and material response.
- Verify TV emission and shadows, clock emission, chandelier and mirror artifacts, ceiling flicker, glass cabinet reflections.
- Improve geometry, room placement and materials against supplied references; preserve interactions and mobile controls.
- Optimize mobile rendering, especially reflections and shadows; measure FPS on device when possible.
- Check CI/build and auto-update status before declaring a release ready.

## Verification
This initial handoff is reconstructed from conversation context, not a fresh source audit. Open issues above may already have been addressed; inspect current code and commits before changing them. No new build or device test was performed for this documentation change.

## Latest checkpoint
- `02ed67e`: reject empty exposure-meter samples; reduce daylight correction strength and bounds, retain existing night correction for valid samples.
- Next: verify daylight exposure and window illumination on device; inspect meter sampling timing and CI. No build or FPS test performed.

## Latest change
- `b72851a`: daylight auto-exposure metering response reduced from 0.30 to 0.12 at full daylight; gain bounds narrowed to 0.88–1.12. Night response retained. Source committed; build and device validation pending.
- Next: verify daylight appearance and exposure transitions, then review window light distribution and materials.

## Latest change — 2026-12-25
- `3296a17`: reduced daylight metering response from .12 to .06 and narrowed full-day gain range from .88–1.12 to .95–1.05. Night endpoint unchanged. Exact source replacements checked; runtime visuals, FPS and CI not verified. Next: verify daylight and transitions before further lighting changes.

## 2026-12-25 — exposure stabilization
Commit `626f23b`: daylight view compensation reduced by up to 85%, meter weighting reduced by up to 75%, smooth adaptation and night formula retained. Source edit committed; no device test or separate build launched. Next: verify daylight and materials, then rendering performance.

## Daylight update — 11608fc
Reduced uniform daylight fill, increased window diffuse contribution and reduced daytime exposure dependence on camera and meter. Night endpoint unchanged. Device rendering and FPS not tested. Build status pending verification.
