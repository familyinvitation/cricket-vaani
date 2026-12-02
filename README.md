# Cricket Vaani

Every ball. Every wicket. Your language.

## What this version does

Milestone 1 is a working **fictional-match demo**, not a live service. It creates two independent 720p MP4s: English commentary and Hindi commentary. Both show the same score progression. Speech is free, offline eSpeak NG synthesis and sounds basic/robotic; commentary uses factual templates, not a language-model API yet. The scoreboard labels remain English on both videos; the spoken commentary is separated by language. No accounts, API keys, or Windows installations are needed for this demo.

The sample is an invented India vs West Indies sequence. It finishes at **15/1 after 1.0 overs**. Wides/no-balls add runs without adding legal deliveries. Identical event IDs are skipped. This is a short sequence, not a complete match simulator.

## Start using only GitHub's website

1. Create a **private** repository named `cricket-vaani`, with a README, on GitHub.
2. Download and extract the supplied ZIP on Windows. Open the extracted `cricket-vaani` folder.
3. In the repository choose **Add file → Upload files**. Upload the CONTENTS of that folder to the repository root, not the enclosing folder. Commit the upload. `app.py`, `requirements.txt`, and `data` must be visible at the root.
4. **Important:** Windows may hide `.github`, and browser uploads may omit it. To be certain, choose **Add file → Create new file** and enter `.github/workflows/demo.yml` as the filename. Copy the exact text from the supplied `workflow-copy.txt`, then commit. If the workflow already exists, edit it instead.
5. Open the **Actions** tab. Enable Actions if GitHub asks. Select **Generate Cricket Vaani Demo**.
6. Click **Run workflow**, choose the default branch, and click the green run button. Refresh to see the new run.
7. Open that run and wait for all steps to turn green. It installs its own tools on GitHub's Linux runner.
8. Under **Artifacts**, download `cricket-vaani-demo` and extract it.
9. Play `cricket-vaani-en.mp4` and `cricket-vaani-hi.mp4` separately. Review the matching JSON transcripts as needed.

**No secrets are required at this stage.** The workflow runs manually, does not publish to YouTube, and uploads downloadable results. It uses Actions minutes and stores artifacts for seven days; check your GitHub account allowance.

## If something goes wrong

- No workflow listed: confirm `.github/workflows/demo.yml` exists on the default branch with the supplied contents.
- `app.py` not found: files were uploaded inside an extra folder. Move their contents to the repository root.
- Red workflow: open the failed step and share the error text, without credentials.
- No artifact: generation or verification failed; inspect the failed step.
- Hindi sounds robotic: expected for the free starter voice. Premium voice integration is a later milestone.

## Files

- `app.py`: validate events, calculate score, render scoreboards, synthesize language-specific speech and encode videos.
- `data/sample_match.json`: invented delivery sequence.
- `.github/workflows/demo.yml`: manual GitHub Actions entry point.
- `tests/test_match.py`: illegal deliveries, duplicate IDs, wickets and over rollover checks.
- `verify_outputs.py`: check both MP4s contain audio and video.
- `ROADMAP.md`: next implementation stages.

## Security

Never commit API keys, OAuth tokens or stream keys. Future credentials go in repository Settings → Secrets and variables → Actions, or private server settings. The current demo needs none. Generated output and common credential files are ignored by Git.

## Optional local run

On Linux with Python 3.12, FFmpeg and eSpeak NG installed:

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python app.py
python verify_outputs.py
```

`--silent-test` is an internal rendering check only; it generates silent audio and must not be used for the spoken demo.
