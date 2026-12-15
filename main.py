from pathlib import Path
TEXT = """LOCK-LOOK (hero: Miko, teal bob, amber eyes, cream hoodie, red scarf)
1 REF SHEET: front/side/back/3-4, 6 expressions, outfit/palette/proportions. Freeze; never regenerate.
2 ANCHORS verbatim every prompt: "Miko, teal bob, amber eyes, cream hoodie, red scarf, 2D anime, cel shading". Negative: "new face/hair/outfit, extra fingers, text".
3 SHOT: [anchors]+[one action]+[wide/medium/close+move]+[place/time/light]+[mood]; 3-5s/shot.
4 CONTINUITY: fixed seed+char ref/LoRA if supported; last frame N = first-frame ref N+1; wardrobe/props/bg locked; check scarf side, hair part per cut.
5 SOUND: one voice profile (pitch/speed/emotion fixed), script 150wpm, record dialogue first, lip-sync to final audio; ambience -24dB, music -18dB, SFX on beats.
6 QC: 1fps frames, reject drift/flicker/extra limbs, inpaint or re-roll same seed; upscale 2x, 24fps, H.264 1080x1920, -14 LUFS.
7 FIX: drift=raise ref weight; flicker=temporal denoise; voice shift=reuse profile+seed; lips off=re-sync only."""
Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(TEXT, encoding="utf-8")
print(TEXT)
