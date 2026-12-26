"""Assemble analyst-authored observations with exact registered frame metadata.

Reads existing PNG bytes for SHA-256/header verification only. Does not alter or
decode images, fetch media, enhance content, or update canonical records.
"""
import csv
import hashlib
import json
import platform
import struct
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent

def sha(data):
    return hashlib.sha256(data).hexdigest()

def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))

def write_json(name, obj):
    (OUT / name).write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

started = datetime.now(timezone.utc).isoformat()
index_path = ROOT / "analysis/media-comparison/visual-inventory-2026-12-25/frame-index.json"
trial_path = ROOT / "work/youtube-stills-trial/manifest-final.json"
cycle_path = ROOT / "analysis/cycles/CYC-0002.json"
index = [r for r in read_json(index_path) if r["station"] == "WGN"]
trial = read_json(trial_path)
cycle = read_json(cycle_path)
notes = read_json(OUT / "authored-notes.json")
inspection = read_json(OUT / "inspection-log.json")
assert len(index) == len(notes) == len(inspection["entries"]) == trial["frame_count"] == 28
display_by_name = {r["filename"]: r for r in inspection["entries"]}
rows, verification, basis = [], [], []
for row, note, original in zip(index, notes, trial["frames"]):
    image_path = ROOT / row["path"]
    image_bytes = image_path.read_bytes()
    filename = image_path.name
    assert filename == original["filename"]
    assert row["sha256"] == original["sha256"] == sha(image_bytes)
    assert row["youtube_seconds"] == original["youtube_seconds"]
    assert row["byte_count"] == original["byte_count"] == len(image_bytes)
    assert image_bytes[:8] == b"\x89PNG\r\n\x1a\n"
    dimensions = list(struct.unpack(">II", image_bytes[16:24]))
    assert dimensions == [960, 720]
    sidecar_path = ROOT / "evidence/metadata/assets" / (row["asset_id"] + ".json")
    sidecar_bytes = sidecar_path.read_bytes()
    sidecar = json.loads(sidecar_bytes)
    assert sidecar["sha256"] == row["sha256"]
    assert sidecar["input_asset_ids"] == ["AST-0033"]
    assert sidecar["input_locators"][0]["file_seconds"] == row["youtube_seconds"]
    assert sidecar["storage"]["relative_path"] == row["path"]
    basis.append({"path": str(sidecar_path.relative_to(ROOT)).replace("\\", "/"), "sha256": sha(sidecar_bytes), "revision": sidecar["revision"]})
    locator = {"frame_id": row["frame_id"], "filename": filename, "file_seconds": row["youtube_seconds"], "path": row["path"], "asset_id": row["asset_id"], "asset_revision": sidecar["revision"], "sha256": row["sha256"]}
    if note["kind"] == "masked":
        observations = [note["pose"], note["background"], note["detail"], note["artifacts"]]
        objects = [
            {"label": "pale face covering with tall swept hair-like top", "position_xywh_approx": note["head_bbox"], "features": "Paired dark eye areas, projecting nose, angular cheek/chin and mouth-like detail; pale top has pink/yellow casts in this encoded image.", "confidence": "high", "uncertainty": "Descriptive appearance only; manufacturer, material, construction and wearer identity unresolved."},
            {"label": "dark sunglasses-shaped eye areas with light rims", "position": "upper face", "features": "Two dark lens-shaped areas joined across the nose region.", "confidence": "high", "uncertainty": "Separate eyewear versus an integrated part of the face covering cannot be established."},
            {"label": "jacket-like upper garment and light collar", "position": "lower part of frame; torso cropped at bottom", "features": "Broad tan/orange/pink-looking image-right shoulder, lapel-like edge, pale collar and darker central neck/chest region where visible.", "confidence": "moderate", "uncertainty": "Lighting/processing alter apparent color; exact garment, fabric/material, brand and store unassessed."},
            {"label": "alternating light and dark striped background", "position": "background around head and shoulders", "features": note["background"], "confidence": "high", "uncertainty": "Flat versus ridged surface, material, scale, support and location unestablished."}
        ]
        interpretations = ["A mask/disguise and jacket-like garment are supported descriptive readings of these shapes; no person or product identification follows.", "The dark image-left face/chest region could include shadow, occlusion and image degradation; it is not assigned a hand, glove or other object type.", "Stripe orientation differs across selected samples, but these stills alone do not establish a continuous movement, rotation mechanism or physical material."]
        confidence = "moderate"
        reasons = "High confidence in the coarse face-covering/eye-shape/stripe/text appearance; moderate overall because blur, color casts, horizontal artifacts and occlusion limit fine object boundaries."
    else:
        observations = note["facts"]
        objects = []
        interpretations = ["The dark field's origin is unresolved among source-scene, reception/capture, copying, editing and encoding possibilities. Appearance alone does not select one.", "No recognizable scene object in this exact selected image is a visibility statement, not proof that no event or object existed in the original scene or omitted interval."]
        confidence = "high"
        reasons = "Near-black/dark field and bright overlay are directly visible. High confidence applies to this image's appearance only; faint marks and historical cause remain unassessed."
    limits = ["Selected single PNG only; roughly one-second sampling omits intervening frames. No interval-wide absence or exact transition/broadcast-clock duration inferred.", "Image appearance is from an encoded YouTube copy; capture authenticity, original feed, tape generation, digitization, prior editing and processing remain unknown.", "Apparent colors and fine contours may reflect lighting, copying and encoding; no material, manufacturer, store, place or participant identification.", "Uploader watermark is a later overlay, not an incident-origin physical object. No claim of novelty or distinctiveness.", "No audio in the acquired input; speech, audio continuity and words unassessed."]
    rows.append({
        "frame_id": row["frame_id"], "station": "WGN", "input_filename": filename,
        "youtube_seconds": row["youtube_seconds"], "file_relative_seconds": row["youtube_seconds"],
        "source_id": "SRC-0014", "source_revision": 2, "input_asset_id": "AST-0033", "input_asset_revision": 1,
        "asset_id": row["asset_id"], "asset_revision": sidecar["revision"], "input_sha256": row["sha256"],
        "image_dimensions": dimensions, "evidence_locator": locator,
        "inspection": {**display_by_name[filename], "coverage": "entire native PNG displayed individually through view_image and visually assessed; no contact sheet substituted"},
        "observations": observations, "objects": objects,
        "visible_text": ["www.FuzzyMemories.TV"],
        "visible_text_details": [{"transcription": "www.FuzzyMemories.TV", "position_xywh_approx": [32,674,492,35], "classification": "later uploader watermark/overlay", "confidence": "high", "limits": "All displayed characters are legible, with softened edges. Capitalization transcribed as displayed. No other legible scene text was resolved in this selected image; no assertion about obscured text."}],
        "interpretations": interpretations, "confidence": confidence, "confidence_reasons": reasons,
        "limitations": limits, "questions": note["questions"],
        "speech_status": "unavailable: video-only input; not transcribed",
        "speech": "unavailable: video-only input; not transcribed"
    })
    verification.append({**locator, "actual_byte_count": len(image_bytes), "dimensions": dimensions, "matches_trial_manifest": True, "matches_frame_index": True, "matches_registered_sidecar": True, "opened_individually": True})

assert [r["frame_id"] for r in rows] == [f"WGN-{n:03}" for n in range(1,29)]
assert len({r["input_filename"] for r in rows}) == 28
assert cycle["frozen_at"] < cycle["analysis_started_at"] < inspection["entries"][0]["opened_at_utc"]
packet = {
    "schema": "provisional analyst packet; not canonical dossier publication",
    "analyst_identity": "/root/wgn_still_analysis", "assignment": "wgn-still-review-2026-12-25",
    "question": "Which directly visible text and object features are supportable in each of the 28 selected WGN stills, and which remain indeterminate?",
    "cycle": {"id": "CYC-0002", "revision_at_assembly": cycle["revision"], "frozen_at": cycle["frozen_at"], "frozen_plan_sha256": cycle["frozen_plan_sha256"], "analysis_started_at": cycle["analysis_started_at"], "timing_check": "frozen plan precedes analysis preflight and all 28 image displays; prior trial acquisition/extraction was already performed and is not retroactively frozen"},
    "coverage": {"requested_count":28,"native_pngs_opened_and_assessed":28,"frame_ids":"WGN-001 through WGN-028","first_display_utc":inspection["entries"][0]["opened_at_utc"],"last_display_return_utc":inspection["entries"][-1]["returned_at_utc"],"tool":"view_image","tool_version":"not exposed by tool","entire_video_playback":False,"audio_listened":False,"contact_sheet_substituted":False,"enhancement_or_new_decode":False,"limitations":"All selected PNGs, not all video frames or the whole historical interval. All images 960x720; coordinates approximate top-left pixel origin."},
    "source_dependence": "Single encoded WGN hosted-copy lineage. Prior FND-0001 and similar images in other copies do not authenticate this input or add independent corroboration.",
    "prior_exposure": "Analyst read saved dossier/FND-0001 and reviews before image review; this is not a blind analysis or blind transcription.",
    "protection_basis": "Lead greenlight for AST-0033 and CYC-0002; BAK-0013 receipt read as reported preflight basis. Analyst does not independently certify production backup.",
    "rows": rows
}
write_json("observations.json", packet)
write_json("verification.json", {"checked_at": datetime.now(timezone.utc).isoformat(), "python":platform.python_version(), "method":"SHA-256/byte count and PNG IHDR dimensions; exact equality against old trial manifest, canonical frame index and registered sidecar; no image transformation", "checks":verification, "sidecar_basis":basis})
write_json("method-log.json", {"assembly_started_at":started,"assembly_finished_at":datetime.now(timezone.utc).isoformat(),"python_version":platform.python_version(),"command":"python work/investigators/research-analyst/wgn-still-review-2026-12-25/build_packet.py","external_searches":[],"external_search_reason":"None required by Lead assignment; existing protected assets only.","image_display_method":"28 exact native PNGs opened with view_image in ascending order, six batches; actual execution times in inspection-log.json","upstream_method":"Preserved trial manifest and per-asset processing sidecars; FFmpeg 9.0.2-essentials_build-www.gyan.dev. Analyst did not rerun extraction or assume WTTW restoration labels apply to WGN.","metadata_inputs":[{"path":str(p.relative_to(ROOT)).replace("\\","/"),"sha256":sha(p.read_bytes())} for p in (index_path,trial_path,cycle_path)],"reproduction":"Run the named script from project root to reassemble metadata and check source hashes. Reproduction of subjective visual assessments requires another actual viewer to open each source PNG; running this script does not perform a fresh visual review."})
print(json.dumps({"rows":len(rows),"native_pngs":len(verification),"all_input_hashes_match":True,"dark_rows":sum(n["kind"]=="dark" for n in notes),"masked_rows":sum(n["kind"]=="masked" for n in notes),"endpoint_asset_revision":rows[-1]["asset_revision"],"observations_sha256":sha((OUT/"observations.json").read_bytes())}))
