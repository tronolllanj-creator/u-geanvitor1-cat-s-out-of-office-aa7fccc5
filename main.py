import os

TEXT = "Human left on vacation, so I have promoted myself to CEO and redirected all your urgent emails straight into my litter box."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    
    content = TEXT + "\n"
    
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Content validation failed")
        
    path = out_dir + os.sep + "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
        
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(f"{path} ({len(content)} chars)")

if __name__ == "__main__":
    main()
