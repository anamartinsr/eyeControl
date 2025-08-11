import cv2
import mediapipe as mp
import numpy as np

class EyeTracker:
    def __init__(self):
        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(refine_landmarks=True)
        self.cap = cv2.VideoCapture(0)

    def get_landmarks(self, frame):
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.face_mesh.process(frame_rgb)
        if results.multi_face_landmarks:
            return results.multi_face_landmarks[0].landmark
        return None

    def calculate_eye_aspect_ratio(self, landmarks, eye_indices):
        # EAR = (||p2-p6|| + ||p3-p5||) / (2 * ||p1-p4||)
        # pontos do olho conforme landmarks do mediapipe
        def dist(a, b):
            return np.linalg.norm(np.array([a.x, a.y]) - np.array([b.x, b.y]))

        p1, p2, p3, p4, p5, p6 = [landmarks[i] for i in eye_indices]
        ear = (dist(p2, p6) + dist(p3, p5)) / (2.0 * dist(p1, p4))
        return ear

    def get_eye_center(self, landmarks, eye_indices, frame_width, frame_height):
        xs = [landmarks[i].x for i in eye_indices]
        ys = [landmarks[i].y for i in eye_indices]
        cx = int(np.mean(xs) * frame_width)
        cy = int(np.mean(ys) * frame_height)
        return cx, cy

    def read(self):
        ret, frame = self.cap.read()
        if not ret:
            return None, None, None

        h, w, _ = frame.shape
        landmarks = self.get_landmarks(frame)
        if landmarks is None:
            return frame, None, None

        # Índices dos pontos dos olhos (MediaPipe face mesh)
        LEFT_EYE = [33, 160, 158, 133, 153, 144]    # olho esquerdo
        RIGHT_EYE = [263, 387, 385, 362, 380, 373]  # olho direito

        left_ear = self.calculate_eye_aspect_ratio(landmarks, LEFT_EYE)
        right_ear = self.calculate_eye_aspect_ratio(landmarks, RIGHT_EYE)
        ear = (left_ear + right_ear) / 2.0

        left_center = self.get_eye_center(landmarks, LEFT_EYE, w, h)
        right_center = self.get_eye_center(landmarks, RIGHT_EYE, w, h)
        eye_center = ((left_center[0] + right_center[0]) // 2, (left_center[1] + right_center[1]) // 2)

        return frame, eye_center, ear

    def release(self):
        self.cap.release()
        cv2.destroyAllWindows()
