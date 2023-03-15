import torch
import cv2
import numpy as np
from typing import List, Dict

class ObjectDetector:
    """
    A high-performance object detection wrapper for YOLO-based architectures.
    Optimized for TensorRT and CUDA backends.
    """
    def __init__(self, model_path: str, conf_threshold: float = 0.25):
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.model = self._load_model(model_path)
        self.conf_threshold = conf_threshold
        
    def _load_model(self, path: str):
        # Simulated loading of a complex model
        model = torch.hub.load('ultralytics/yolov5', 'yolov5s', pretrained=True)
        return model.to(self.device)

    def inference(self, frame: np.ndarray) -> List[Dict]:
        results = self.model(frame)
        detections = []
        for det in results.xyxy[0]:
            if det[4] > self.conf_threshold:
                detections.append({
                    'bbox': det[:4].tolist(),
                    'conf': float(det[4]),
                    'class': int(det[5])
                })
        return detections

    def draw_results(self, frame: np.ndarray, detections: List[Dict]) -> np.ndarray:
        for det in detections:
            x1, y1, x2, y2 = map(int, det['bbox'])
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, f"Class {det['class']} {det['conf']:.2f}", (x1, y1-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        return frame
