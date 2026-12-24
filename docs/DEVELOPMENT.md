# Development

## Building

You need Debian or Ubuntu (24.04 is what the releases are built on). There's no Gradle, no Android Studio and nothing to download from Google: the tools come from Ubuntu's own packages.

```sh
sudo apt install openjdk-21-jdk-headless aapt dalvik-exchange apksigner zipalign libandroid-23-java
python3 -m pip install --user pillow androguard
python3 build.py            # writes dist/Midnight-Hours-1.0.apk, signed with a debug key that it makes
python3 check.py dist/Midnight-Hours-1.0.apk
```

The build is repeatable: the same source always gives the same unsigned file. Android refuses to install a debug build over a release, because the keys differ; remove the release first, or sign with your own key by setting `MOONSPIRE_KEY` and `MOONSPIRE_KEY_PASSWORD` (the alias is `k`).

## Layout

| Place | What is there |
|---|---|
| `VERSION` | The version, in one place. Changing it on `main` makes a release |
| `gen.py` | Writes the layouts, the widget entries and the manifest. `build.py` runs it first |
| `app/src/com/midnight/hours` | The app: `Show` puts scenes on the Home screen, `Music` plays, `Store` fetches the weather, `Act` answers taps |
| `art/spec.txt` | Where the time, the date and the buttons stand in each scene |
| `art/scenes.py`, `art/fx.py` | Draw the scenes and the frames of their effects, with numpy, cairocffi, OpenCV, uharfbuzz and fontTools |
| `music/mus.py` | Composes the music and the sounds, with numpy and ffmpeg |

To change a scene, edit `art/scenes.py`, run `scenes.py`, `fx.py` and `prev.py` inside `art/`, then `python3 gen.py --pictures`.

## Releases

See [the release workflow](../.github/workflows/release.yml): a new `VERSION` on `main`, with an entry in both changelogs, is built, signed, attested and published.
