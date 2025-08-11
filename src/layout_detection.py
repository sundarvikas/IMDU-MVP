from ultralytics import YOLO

model = YOLO("models/layout_model.pt")

def detect_layout(image_path, conf_threshold=0.3, bbox_padding=5):
    results = model(image_path, conf=conf_threshold)
    layout = []
    for box in results[0].boxes:
        cls = int(box.cls)
        class_name = model.names[cls]

        # Keep float until final padding
        x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()

        # Add padding (avoid cutting off text)
        x1 -= bbox_padding
        y1 -= bbox_padding
        x2 += bbox_padding
        y2 += bbox_padding

        # Ensure coordinates are within image bounds
        x1 = max(0, int(x1))
        y1 = max(0, int(y1))
        x2 = max(0, int(x2))
        y2 = max(0, int(y2))

        conf = float(box.conf)
        layout.append({
            "type": class_name,
            "bbox": [x1, y1, x2, y2],
            "confidence": conf
        })
    return layout
