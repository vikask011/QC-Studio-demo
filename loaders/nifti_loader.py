import nibabel as nib
import tempfile

def load_nifti(uploaded_file):
    uploaded_file.seek(0)

    with tempfile.NamedTemporaryFile(delete=False, suffix=".nii") as tmp:
        tmp.write(uploaded_file.read())
        tmp_path = tmp.name

    img = nib.load(tmp_path)
    return img.get_fdata()