<p align="center">
  <img src="assets/icon.png" width="104" height="104" alt="Moonspire icon: a flame resting in a crescent moon">
</p>

<h1 align="center">Moonspire</h1>

<p align="center">
  <strong>Twelve Gothic-Victorian widgets for Android.</strong><br>
  Clocks, weather and music for your Home screen,<br>
  with original art and an original score.<br>
  No ads, no account, nothing to pay.<br>
  <sub>Version 1.0 goes by its first name, Midnight Hours.</sub>
</p>

<p align="center">
  <a href="https://github.com/GENERAL868/Moonspire/releases/download/v1.0/Midnight-Hours-1.0.apk"><img src="assets/download-android.svg" height="48" alt="Download for Android"></a>
</p>

<p align="center">
  <sub>Android 6.0 and later · <a href="#install">How to install</a> · <a href="docs/GALLERY.md">All 12 designs</a> · <a href="https://general868.github.io/Moonspire/">Website</a></sub>
</p>

<p align="center">
  <a href="https://github.com/GENERAL868/Moonspire/releases/latest"><img src="https://img.shields.io/github/v/release/GENERAL868/Moonspire?label=release&color=F2B65C&cacheSeconds=600" alt="Latest release"></a>
  <a href="https://github.com/GENERAL868/Moonspire/actions/workflows/ci.yml"><img src="https://github.com/GENERAL868/Moonspire/actions/workflows/ci.yml/badge.svg" alt="CI status"></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/GENERAL868/Moonspire"><img src="https://api.scorecard.dev/projects/github.com/GENERAL868/Moonspire/badge" alt="OpenSSF Scorecard"></a>
  <img src="https://img.shields.io/badge/Android-6.0%2B-blue" alt="Android 6.0+">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license"></a>
</p>

<p align="center">
  <b>English</b> · <a href="README.ar.md">العربية</a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/screenshots/still.webp">
    <img src="docs/screenshots/demo.webp" width="900" alt="The widgets at work: flames, bells and ravens that move">
  </picture>
</p>

## Features

### A scene, not a box of numbers

Twelve drawn scenes hold the time, the date and the weather: a clock tower, a street of lamps, bottles on a shelf, an iron gate, a midnight paper. Three are cards with characters of our own: the Keeper of the Bell, the Glass Duellist and the Archer of the Mist.

### It moves, and it answers

Rain falls, candles flicker and ravens cross the moon. Tap a scene and lightning strikes, a bell rings or an arrow flies, with its sound.

### Music from the Home screen

Three original pieces, or a file of your own. Play, stop and skip on the widget itself; it goes on in the background.

### Weather for your city

Live from [Open-Meteo](https://open-meteo.com), in Celsius or Fahrenheit, with conditions and dates in Arabic.

## Install

1. Download [`Midnight-Hours-1.0.apk`](https://github.com/GENERAL868/Moonspire/releases/download/v1.0/Midnight-Hours-1.0.apk) on your phone and open it.
2. Android asks once whether your browser may install apps. Allow it, then go back and install.
3. Open the app, choose your city, then add a design to the Home screen.

## Good to know

<details>
<summary><b>The clock or the weather falls behind</b></summary>
<br>
Some phones, Samsung's among them, put quiet apps to sleep. Add the app to the list of apps that never sleep, in your phone's battery settings.
</details>

<details>
<summary><b>Is my file the real one?</b></summary>
<br>
Every file is built on GitHub from this repository, with a signed proof. Check yours with the <a href="https://cli.github.com">GitHub CLI</a>:<br>
<code>gh attestation verify Midnight-Hours-1.0.apk --repo GENERAL868/Moonspire</code>
</details>

<details>
<summary><b>Which languages does it speak?</b></summary>
<br>
The app and its widgets are in Arabic. Translations are welcome.
</details>

<details>
<summary><b>How exact is the weather?</b></summary>
<br>
It comes from forecast models for your area, not from a sensor in your street, and refreshes about every half hour while your phone is awake.
</details>

## Built with

- **Android's own platform**, in plain Java, with no libraries and no trackers inside
- **Scenes, effects and music made by scripts** that are part of this repository
- **Weather:** [Open-Meteo](https://open-meteo.com), under CC BY 4.0
- **Type:** Aref Ruqaa

## Contributing

Bug reports, translations, designs and pull requests are welcome.

- [Contributing guide](CONTRIBUTING.md) and [code of conduct](CODE_OF_CONDUCT.md)
- [Building from source and how the code is laid out](docs/DEVELOPMENT.md)
- [Security policy](SECURITY.md) and [privacy policy](PRIVACY.md)
- [Changelog](CHANGELOG.md)

## License

Code: [MIT](LICENSE). Art, music and sounds: [CC BY 4.0](LICENSE-ART.md). The fonts keep the SIL Open Font License. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
