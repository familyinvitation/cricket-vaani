"""Confirm both generated MP4s have audio, video and meaningful duration."""
import json
import subprocess
from pathlib import Path
for language in ('en','hi'):
    path = Path('output') / f'cricket-vaani-{language}.mp4'
    data = json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams',
                                              '-show_format','-of','json',str(path)]))
    assert {'video','audio'} <= {s['codec_type'] for s in data['streams']}, path
    assert float(data['format']['duration']) > 5, path
    print(path, 'verified')
