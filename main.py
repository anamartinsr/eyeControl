from eye_tracker import EyeTracker
from mouse_control import MouseControl
import cv2

def main():
    eye_tracker = EyeTracker()
    mouse_control = MouseControl()

    # Pega resolução da câmera real para ajuste dinâmico
    cam_w = int(eye_tracker.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    cam_h = int(eye_tracker.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    while True:
        frame, eye_pos, ear = eye_tracker.read()
        if frame is None:
            break

        if eye_pos is not None:
            mouse_control.move_mouse(eye_pos[0], eye_pos[1], cam_w, cam_h)
            mouse_control.click_if_blink(ear)
            mouse_control.scroll_if_look(eye_pos[1], cam_h)
            print(f"Altura da câmera: {cam_h}")
            print(f"Y do olho: {eye_pos[1]}, Altura câmera: {cam_h}")


            cv2.circle(frame, eye_pos, 10, (0,255,0), 2)
            cv2.putText(frame, f"EAR: {ear:.2f}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

        cv2.imshow("Controle pelo Olhar - Automático", frame)
        if cv2.waitKey(1) & 0xFF == 27:  # ESC para sair
            break

    eye_tracker.release()

if __name__ == "__main__":
    main()
