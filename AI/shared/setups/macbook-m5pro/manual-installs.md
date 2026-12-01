# Mac App Store and manual installs

## Mac App Store

The old setup records list Xcode, GarageBand, iMovie, Pages, Numbers and Keynote. After signing in to the Mac App Store, restore the Mac versions with:

```bash
brew bundle install --no-upgrade --file ~/AI/shared/setups/macbook-m5pro/Brewfile.appstore
```

The optional list is separate from the main Brewfile so the main setup can finish before the App Store sign-in. If an app has not been acquired by this Apple Account, open its App Store page and use Get. Xcode may ask for first-launch setup. Command Line Tools can remain the selected developer directory for terminal development.

## Other apps from the old Mac

- Comfy Desktop is now available as the `comfy` cask and is included in the main Brewfile. Models, workflows, and app data have their own recovery.
- SideBooks is an iPhone/iPad app. The macOS App Store command did not return an installable listing for this machine. Check the [Apple listing](https://apps.apple.com/jp/app/sidebooks/id409777225) and the previous Apple Account's purchases.

## Video and pixel art

- Install Steam and CapCut from the main Brewfile. Aseprite is restored from the Steam library of the account that owns it. Its Steam app ID is `431730`.
- DaVinci Resolve is the free Mac App Store edition. Use Get in the App Store if it has not been acquired before.
- Final Cut Pro is a separate paid App Store app. If it is already owned, use the account's purchase history to reinstall it.
