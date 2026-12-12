import asyncio
import os
import subprocess
import edge_tts

VOICES = {
    "1": ("Filipino Male", "fil-PH-AngeloNeural"),
    "2": ("Filipino Female", "fil-PH-BlessicaNeural"),
    "3": ("English Male", "en-US-GuyNeural"),
    "4": ("English Female", "en-US-JennyNeural"),
}

async def make_voice(text, voice, filename):
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(filename)
    print(f"\nSUCCESS! Audio saved: {filename}")

def main():
    print("\n===== AI CREATOR HUB VOICE STUDIO =====")
    print("1. Claude Read Aloud")
    print("2. Create MP3 for AI videos")
    mode = input("\nChoose 1 or 2: ").strip()

    if mode not in ("1", "2"):
        print("Invalid choice.")
        return

    print("\nChoose voice:")
    for key, (name, _) in VOICES.items():
        print(f"{key}. {name}")

    choice = input("Voice number: ").strip()
    if choice not in VOICES:
        print("Invalid voice.")
        return

    text = input("\nPaste your Claude text here: ").strip()
    if not text:
        print("No text entered.")
        return

    if mode == "1":
        filename = "claude_read_aloud.mp3"
    else:
        filename = input("MP3 filename (without extension): ").strip()
        filename = (filename or "my_voice") + ".mp3"

    voice = VOICES[choice][1]

    try:
        asyncio.run(make_voice(text, voice, filename))
        if mode == "1":
            subprocess.run(["termux-open", filename])
        else:
            print("Your MP3 is ready for CapCut or VN!")
    except Exception as error:
        print("ERROR:", error)

if __name__ == "__main__":
    main()
