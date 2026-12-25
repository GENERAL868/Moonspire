# Development

## Building

You need Debian or Ubuntu (24.04 is what the releases are built on). There's no Gradle, no Android Studio and nothing to download from Google: the tools come from Ubuntu's own packages.

```sh
sudo apt install openjdk-21-jdk-headless aapt dalvik-exchange apksigner zipalign libandroid-23-java
python3 -m pip install --user pillow androguard
python3 build.py            # writes dist/Last-Lantern-2.0.apk, signed with a debug key that it makes
python3 check.py dist/Last-Lantern-2.0.apk
```

The build is repeatable: the same source always gives the same unsigned file. Android refuses to install a debug build over a release, because the keys differ; remove the release first, or sign with your own key by setting `MOONSPIRE_KEY` and `MOONSPIRE_KEY_PASSWORD` (the alias is `k`).

## Layout

| Place | What is there |
|---|---|
| `VERSION` | The version, in one place. Changing it on `main` makes a release |
| `gen.py` | Writes the layouts, the widget entries and the manifest. `build.py` runs it first |
| `app/src/app/lastlantern/core` | Plain Java that knows nothing of Android: the drawing surface `G`, the designs, the forecast reader |
| `core/Art.java` | The designs |
| `Pen.java`, `Show.java`, `Clock.java`, `Music.java`, `Home.java` | The Android side: draws, updates the widgets, keeps time, plays, and the app itself |
| `test/Bench.java` | Draws the same code on a desktop, at any size |
| `test/Pages.java` | Makes the pictures and the animation of the project page |
| `tools/gallery.py` | Tests every design, and compares it with the gallery |
| `art/`, `music/` | The scripts that paint the pictures and compose the music (numpy, cairocffi, OpenCV, uharfbuzz, fontTools, ffmpeg) |

## Looking at a design without a phone

```sh
python3 tools/gallery.py                             # all designs, hundreds of sizes, and the comparison
java -cp test/cls Bench one lamp 1200 700 0.8 0      # one of them: key, width, height, scale, night colour
```

The second one writes `test/one_lamp.png`. A width of 1200 is about four columns of a phone.

## Adding a design

1. Add its key to `Art.KEYS`, then a method and a `case` in `Art`. `hit()` makes a part answer a tap.
2. Look at it small, wide and tall.
3. Run `python3 tools/gallery.py --write` to add its picture to the gallery, and commit the picture too.

## How the widgets work

A widget is one picture, drawn for its exact size, with moving parts and tap areas laid over it. An exact alarm redraws it each minute while the phone is awake, and a job asks for the weather about every 15 minutes. Android limits the memory of a widget, so a picture never takes more than about 10 MB.

`build.py` compiles against Android 6 and sets a few newer attributes in the finished files itself (`foregroundServiceType`, `widgetFeatures`), and newer methods are called by reflection. That's what keeps the build free of Google's downloads.

## Releases

See [the release workflow](../.github/workflows/release.yml): a new `VERSION` on `main`, with an entry in both changelogs, is built, signed, attested and published.
