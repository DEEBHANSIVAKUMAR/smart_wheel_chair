import cv2
import mediapipe as mp
import socket

# ========== ESP32 ==========
ESP32_IP = "10.118.191.98" #here the ip may change to everyone's ip address of the esp32, so check it in the serial monitor of the esp32
PORT = 80

# ========== MEDIAPIPE (FAST MODE) ==========
mp_face = mp.solutions.face_mesh
face_mesh = mp_face.FaceMesh(
    max_num_faces=1,
    refine_landmarks=False,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# ========== CAMERA ==========
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)  # 🔥 faster camera init
cap.set(3, 320)
cap.set(4, 240)

# ========== VARIABLES ==========
center_x = 0
center_y = 0
calibrated = False
frames = 0

last_command = ""

# 🔥 smoothing (very light)
prev_dx = 0
prev_dy = 0

# ========== SEND FUNCTION ==========
def send_command(cmd):
    global last_command

    if cmd == last_command:
        return

    try:
        if cmd == "LEFT":
            url = "/L"
        elif cmd == "RIGHT":
            url = "/R"
        elif cmd == "FORWARD":
            url = "/F"
        elif cmd == "STOP":
            url = "/S"
        else:
            return

        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.1)
        sock.connect((ESP32_IP, PORT))
        sock.send(f"GET {url} HTTP/1.1\r\nHost: {ESP32_IP}\r\n\r\n".encode())
        sock.close()

        print("Sent:", cmd)
        last_command = cmd

    except:
        pass

# ========== MAIN LOOP ==========
while True:
    ret, frame = cap.read()
    if not ret:
        continue

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = face_mesh.process(rgb)

    if result.multi_face_landmarks:

        face = result.multi_face_landmarks[0]

        # 🔥 BETTER POINT (eye center instead of nose)
        left_eye = face.landmark[33]
        right_eye = face.landmark[263]

        cx = (left_eye.x + right_eye.x) / 2
        cy = (left_eye.y + right_eye.y) / 2

        # ===== CALIBRATION =====
        if not calibrated:
            frames += 1
            center_x = cx
            center_y = cy

            cv2.putText(frame, "CALIBRATING...", (20,50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,255), 2)

            if frames > 20:
                calibrated = True
                print("✅ Calibrated")

        else:
            dx = cx - center_x
            dy = cy - center_y

            # 🔥 LIGHT SMOOTHING
            dx = (dx + prev_dx) / 2
            dy = (dy + prev_dy) / 2

            prev_dx = dx
            prev_dy = dy

            # 🔥 STRONG CONTROL LOGIC
            if dx > 0.05:
                direction = "RIGHT"

            elif dx < -0.05:
                direction = "LEFT"

            elif dy < -0.05:
                direction = "FORWARD"

            else:
                direction = "STOP"

            send_command(direction)

            cv2.putText(frame, direction, (20,100),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    else:
        send_command("STOP")

    cv2.imshow("ULTRA FAST CONTROL", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()


