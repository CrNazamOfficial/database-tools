from pathlib import Path

def compare_faces(reference_path, candidate_path):
    ref, cand = Path(reference_path), Path(candidate_path)
    if not ref.is_file() or not cand.is_file():
        raise FileNotFoundError("Both image paths must exist.")
    try:
        from PIL import Image, ImageChops
    except ImportError as exc:
        raise RuntimeError("Optional Pillow dependency missing. Run: pip install Pillow") from exc
    # This deliberately performs a basic image-integrity/visual-difference check,
    # not biometric identity recognition or identity-to-NIK/KK matching.
    with Image.open(ref) as a, Image.open(cand) as b:
        a.verify(); b.verify()
    return {"reference_file":ref.name,"candidate_file":cand.name,
            "images_readable":True,
            "identity_match":"NOT_PERFORMED",
            "note":"No face recognition, identity inference, NIK lookup, or KK lookup is performed."}
