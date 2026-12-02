just_dir := justfile_directory()
entry_file := join(just_dir, "src", "main.py")

main:
    uv run "{{entry_file}}"