from pathlib import Path
from urllib.request import urlretrieve

HF = "https://huggingface.co"
MODELS = {
    "yunet.onnx": f"{HF}/opencv/face_detection_yunet/resolve/main/face_detection_yunet_2023mar.onnx",
    "sface.onnx": f"{HF}/opencv/face_recognition_sface/resolve/main/face_recognition_sface_2021dec.onnx",
    "emotion.onnx": f"{HF}/onnxmodelzoo/legacy_models/resolve/main/validated/vision/body_analysis/emotion_ferplus/model/emotion-ferplus-8.onnx",
}

folder = Path(__file__).parent / "models"
folder.mkdir(exist_ok=True)

for name, url in MODELS.items():
    if not (folder / name).exists():
        print("Downloading", name)
        urlretrieve(url, folder / name)
print("Models ready")