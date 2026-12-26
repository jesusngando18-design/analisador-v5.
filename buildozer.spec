main.py# analisador-v5.
[app]
title = Analisador V5
package.name = analisadorv5
package.domain = org.mingo
source.dir = .
source.include_exts = py,json
version = 1.0
requirements = python3,kivy
orientation = portrait
fullscreen = 0

[buildozer]
log_level = 2
warn_on_root = 1

[app:android]
android.permissions =
android.api = 35
android.minapi = 23
android.archs = arm64-v8a
