FROM ghcr.io/nextcloud-releases/aio-talk-recording@sha256:7b9337e9834e3c926bd476e39d2845a2e271cd6981c86b0ad00c983bafb6ff3d
USER root
RUN python - <<'PY'
import sysconfig
from pathlib import Path
path = Path(sysconfig.get_path('purelib')) / 'nextcloud/talk/recording/Participant.py'
src = path.read_text()
anchor = "        options.set_preference('media.autoplay.default', 0)\n"
if src.count(anchor) != 1:
    raise RuntimeError('Unexpected Firefox configuration')
patched = src.replace(anchor, anchor + """
        # Xvfb has no window manager to handle native fullscreen requests.
        # Let Firefox hide its toolbars within the already display-sized window.
        options.set_preference('full-screen-api.ignore-widgets', True)
""")
compile(patched, str(path), 'exec')
path.write_text(patched)
PY
USER recording:recording
