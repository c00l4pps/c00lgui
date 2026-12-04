just_dir := justfile_directory()
entry_file := join(just_dir, "src", "main.py")
ui_file := join(just_dir, "src", "ui", "mainwindow.ui")

default: main

main:
    uv run "{{entry_file}}"

design:
    uv run pyside6-designer "{{ui_file}}" &