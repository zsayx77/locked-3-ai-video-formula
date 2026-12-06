"""LOCKED-3 formula: writes the AI animation video formula to /output/entry.txt."""
import os

TEXT = """LOCKED-3 FORMULA - AI ANIMATION VIDEO
TEMPLATE: "[CHAR] [ACTION] in [SETTING]. [STYLE]. Seed 424242, 9:16 1080x1920, 24fps, camera [MOVE], motion 4/10, --cref REF --cw 100."
CHARACTER: Milo: small orange tabby, big green eyes, blue knitted scarf. One 3/4 ref still (Flux, seed 424242); same sheet+seed+--cref every prompt; copy sheet, never retype.
SOUND: 1 voice/character - Milo's warm meow = ElevenLabs "Milo-Warm" (0.45); rain -18dB, piano 60bpm, SFX paws + lantern chime; mix -14 LUFS, same session file.
QUALITY: 9:16 1080x1920, 24fps, Pixar-style 3D, soft light, motion 4/10, no shake; Kling 2.1 Pro, 5s/scene.
WORKFLOW: 1 sheet+ref 2 storyboard 3 gen (last frame=next first) 4 voice+SFX 5 check same cat/voice/light? 6 re-gen, never edit sheet.
MILO: S1 walks in rain, lantern unlit, dolly-in. S2 lantern lights gold, rain turns to sparkles, static wide. S3 shares light under one umbrella, slow orbit.
LOCKS FROZEN: seed/sheet/ref/voice/style frozen; only action, setting, camera change."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote /output/entry.txt ({len(TEXT)} chars)")

if __name__ == "__main__":
    main()
