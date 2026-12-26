[app]
title = Aventura de Plataforma
package.name = aventura
package.domain = org.meujogo
source.dir = .
source.include_exts = py
version = 1.0
icon.filename = %(source.dir)s/icon.png
requirements = python3==3.10.12,hostpython3==3.10.12,pygame
orientation = landscape
fullscreen = 1
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
p4a.branch = v2024.01.21

[buildozer]
log_level = 2
warn_on_root = 0
