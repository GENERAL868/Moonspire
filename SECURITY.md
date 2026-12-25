# Security policy

## Supported versions

Only the latest release gets security fixes.

## Reporting a vulnerability

Please report it privately through GitHub: [Security → Report a vulnerability](https://github.com/GENERAL868/Moonspire/security/advisories/new). Don't open a public issue. Include what an attacker can do, the steps that show it, and your Android version. You'll get an answer within a week, and credit in the release notes if you want it.

## What's already protected

| Risk | What stops it |
|---|---|
| A fake or changed app file | Every release is built on GitHub from the public code, with a signed proof you can check, and carries the same signing key. Android refuses an update signed with another |
| Other apps driving the widgets or the music | The parts that act on a tap aren't open to other apps, and the messages between them can't be changed on the way |
| A harmful or broken reply from the weather service | HTTPS only, a size limit, and the last good weather stays when a reply can't be read |
| Known holes in libraries | There are none in the app: it uses only Android itself |

The signing certificate's SHA-256 fingerprint:

```
e5b6b72696657247e92c2df4b65940c00bfe99eec944990dea0784fcc4c6189a
```
