from loaders.image_loader import load_image
from loaders.metrics_loader import load_metrics
from loaders.nifti_loader import load_nifti

def process_file(file):
    name = file.name.lower()

    if name.endswith((".png", ".jpg", ".jpeg")):
        return {"type": "image", "content": load_image(file)}

    elif name.endswith(".tsv"):
        return {"type": "metrics", "content": load_metrics(file)}

    elif name.endswith(".nii"):
        return {"type": "nifti", "content": load_nifti(file)}

    return {"type": "unknown", "content": None}