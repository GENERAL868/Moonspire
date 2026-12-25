# Contributing to Moonspire

Thanks for helping. Bug reports, translations, designs and pull requests are all welcome.

## Reporting bugs and ideas

Open an [issue](https://github.com/GENERAL868/Moonspire/issues/new/choose) and pick a template. For bugs, a screenshot, your phone and its Android version help the most. If the app shows a button to copy an error report, paste that too; it holds no personal data.

Security problems go through [private reporting](SECURITY.md), not public issues.

## Original work only

Moonspire draws on the look of an era, not on anyone's game, film or brand. Please don't send characters, scenes, logos, fonts or music that belong to others, or pictures made to look like them.

## Pull requests

- Keep each pull request to one change, and say how you checked it.
- Run the checks before you push:

  ```sh
  python3 build.py && python3 check.py dist/*.apk
  python3 tools/gallery.py
  ```

- Match the style around you, and add no libraries: the app has none.
- Text that people see is Arabic. If you can't write it, say so and someone will.

[How the code is laid out and how to build it](docs/DEVELOPMENT.md)

## License

By contributing, you agree that your code is licensed under the [MIT License](LICENSE), and your art and sound under [CC BY 4.0](LICENSE-ART.md).
