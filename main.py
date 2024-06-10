from core.detector import ObjectDetector
import cv2

def run_pipeline(source=0):
    detector = ObjectDetector('yolov5s.pt')
    cap = cv2.VideoCapture(source)
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
            
        detections = detector.inference(frame)
        output = detector.draw_results(frame, detections)
        
        cv2.imshow('NeuroVision Core', output)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
            
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    run_pipeline()
