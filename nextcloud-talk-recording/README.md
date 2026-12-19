# Nextcloud Talk Recording

This Linux amd64 image uses the pinned Nextcloud AIO recording server v0.3.1 with Firefox 160. The Firefox profile handles fullscreen inside the display-sized window so the browser toolbar stays out of Xvfb captures. The recording service keeps its original entrypoint, configuration and runtime user.

Run **Build Nextcloud Talk Recording** manually from `master` to publish `ghcr.io/kqmaverick/nextcloud-talk-recording:0.3.1-kiosk.1`. The workflow checks every pixel of a synthetic page captured by FFmpeg at 720p and 1080p before pushing. The run summary includes the published digest. Private packages require authenticated pulls.

Build locally with `docker build -t talk-recording:test nextcloud-talk-recording` from the repo root. When updating the base digest, check whether Firefox still needs the workaround and bump the workflow tag. This directory stays outside `apps/` to avoid the legacy Quay publisher.
