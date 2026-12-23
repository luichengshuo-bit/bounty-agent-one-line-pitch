"""Make.fun tagline entry generator for the bounty-winning agent contest."""

import os

ENTRY_TEXT = "Deploy the autonomous bounty hunter that codes and claims cash prizes on make.fun."

def main():
    output_dir = "/output"
    output_path = os.path.join(output_dir, "entry.txt")
    
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
        print(f"Successfully wrote entry to {output_path}")
    except (PermissionError, OSError):
        fallback_path = "entry.txt"
        with open(fallback_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
        print(f"Fallback: successfully wrote entry to {fallback_path}")

if __name__ == "__main__":
    main()
