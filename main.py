import os

FORMULA = """LOCK THE LOOK (swap [slots])
1 REF SHEET: [Mira9 round-face gap-tooth black-bob red-clip-L teal-hoodie mustard-shorts 3.5-head teal/mustard/ink] front/side/back+6expr+4poses white=REF.png. Anchors: face/hair/clip-side/outfit/palette/proportions.
2 SHOT: '[hero][action][place], 35mm eye-level locked, soft key L, flat 2D storybook, same outfit/palette --ref REF.png --seed 4217' Neg:'new face/hair/outfit,6fingers,morph,text'
3 CONTINUITY: same seed+ref (LoRA 0.8 if avail.); keyframes>img2vid 4-6s; N last frame seeds N+1; fixed place/prop plate; wardrobe=cutaway only.
4 SOUND: voice [girl9 bright slight-lisp], same TTS, -16LUFS; dialogue first <=14char/s, 0.3s pauses; lip-sync vowels, locked track; ambience/place, music -12dB under voice, SFX on action.
5 FINISH: reject drift; deflicker/fix artifacts; upscale 2x last; interpolate 24fps if stutter; H.264 1080p CRF17 AAC192k.
FIX drift: ref up/motion down. Outfit: repeat anchors. Sync off: re-time lines, never stretch."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
