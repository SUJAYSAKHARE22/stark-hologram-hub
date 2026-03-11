import cv2
import numpy as np
import mediapipe as mp
import math

# --- INITIALIZATION ---
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=2, min_detection_confidence=0.7, min_tracking_confidence=0.5)
cap = cv2.VideoCapture(0)

object_trail = [] # Will now only store one object at a time
angle = 0 
base_size = 40
current_mode = "CUBE"

def project_3d(x, y, z, cx, cy, size, angle):
    rx = x * math.cos(angle) - z * math.sin(angle)
    rz = x * math.sin(angle) + z * math.cos(angle)
    ry = y * math.cos(angle) - rz * math.sin(angle)
    factor = 200 / (200 + rz + size)
    return int(cx + rx * factor), int(cy + ry * factor)

# --- WIREFRAME SHAPE FUNCTIONS ---
def draw_sphere(img, cx, cy, size, angle):
    color = (255, 255, 0)
    for phi in range(0, 180, 30):
        p_phi = math.radians(phi)
        prev_pt = None
        for theta in range(0, 361, 15):
            p_theta = math.radians(theta)
            x, y, z = size*math.sin(p_phi)*math.cos(p_theta), size*math.sin(p_phi)*math.sin(p_theta), size*math.cos(p_phi)
            pt = project_3d(x, y, z, cx, cy, size, angle)
            if prev_pt: cv2.line(img, prev_pt, pt, color, 1)
            prev_pt = pt
    for theta in range(0, 360, 30):
        p_theta = math.radians(theta)
        prev_pt = None
        for phi in range(0, 181, 15):
            p_phi = math.radians(phi)
            x, y, z = size*math.sin(p_phi)*math.cos(p_theta), size*math.sin(p_phi)*math.sin(p_theta), size*math.cos(p_phi)
            pt = project_3d(x, y, z, cx, cy, size, angle)
            if prev_pt: cv2.line(img, prev_pt, pt, color, 1)
            prev_pt = pt

def draw_pyramid(img, cx, cy, size, angle):
    pts = [(0,-size,0), (-size,size,-size), (-size,size,size), (size,size,size), (size,size,-size)]
    proj = [project_3d(p[0], p[1], p[2], cx, cy, size, angle) for p in pts]
    for i in range(1, 5):
        cv2.line(img, proj[0], proj[i], (255, 255, 0), 1)
        cv2.line(img, proj[i], proj[i%4+1], (255, 255, 0), 1)

def draw_cube(img, cx, cy, size, angle):
    pts = []
    for z in [-size, size]:
        for y in [-size, size]:
            for x in [-size, size]:
                pts.append(project_3d(x, y, z, cx, cy, size, angle))
    for i in range(4):
        cv2.line(img, pts[i], pts[(i+1)%4], (255, 255, 0), 1)
        cv2.line(img, pts[i+4], pts[((i+1)%4)+4], (255, 255, 0), 1)
        cv2.line(img, pts[i], pts[i+4], (255, 255, 0), 1)

while cap.isOpened():
    success, frame = cap.read()
    if not success: break
    frame = cv2.resize(frame, (800, 600)); frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb_frame)
    angle += 0.04
    current_size = base_size

    if result.multi_hand_landmarks:
        sorted_hands = sorted(result.multi_hand_landmarks, key=lambda x: x.landmark[0].x)
        
        for i, hand_lms in enumerate(sorted_hands):
            mp_draw.draw_landmarks(frame, hand_lms, mp_hands.HAND_CONNECTIONS,
                                 mp_draw.DrawingSpec(color=(0, 255, 255), thickness=1, circle_radius=2),
                                 mp_draw.DrawingSpec(color=(255, 255, 255), thickness=1))
            
            is_left = i == 0
            label = "MODE SELECTOR" if is_left else "FORGE CORE"
            lx, ly = int(hand_lms.landmark[0].x * w), int(hand_lms.landmark[0].y * h)
            cv2.putText(frame, label, (lx - 50, ly + 30), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)

            if is_left:
                fingers_l = [hand_lms.landmark[j].y < hand_lms.landmark[j-2].y for j in [8, 12, 16]]
                count_l = sum(fingers_l)
                if count_l == 1: current_mode = "CUBE"
                elif count_l == 2: current_mode = "SPHERE"
                elif count_l == 3: current_mode = "PYRAMID"
            else:
                f_r = [hand_lms.landmark[j].y < hand_lms.landmark[j-2].y for j in [8, 12, 16, 20]]
                rx, ry = int(hand_lms.landmark[8].x * w), int(hand_lms.landmark[8].y * h)
                
                if all(f_r): 
                    cap.release(); cv2.destroyAllWindows(); exit()
                elif f_r[0] and not f_r[1]: 
                    # --- FIX: Clear the trail before adding a new point ---
                    object_trail = [(rx, ry, current_mode)] 

        if len(result.multi_hand_landmarks) == 2:
            p1 = (int(sorted_hands[0].landmark[9].x * w), int(sorted_hands[0].landmark[9].y * h))
            p2 = (int(sorted_hands[1].landmark[9].x * w), int(sorted_hands[1].landmark[9].y * h))
            cv2.line(frame, p1, p2, (0, 255, 255), 1) 
            current_size = int(math.hypot(p1[0] - p2[0], p1[1] - p2[1]) * 0.8)

    # --- RENDERING (Single Object) ---
    for obj in object_trail:
        ox, oy, otype = obj
        if otype == "CUBE": draw_cube(frame, ox, oy, current_size, angle)
        elif otype == "SPHERE": draw_sphere(frame, ox, oy, current_size, angle)
        elif otype == "PYRAMID": draw_pyramid(frame, ox, oy, current_size, angle)

    cv2.rectangle(frame, (0,0), (w, 60), (20,20,20), -1)
    cv2.putText(frame, f"SYSTEM STATUS: ONLINE | MODE: {current_mode}", (20, 40), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

    cv2.imshow("STARK HOLOGRAM HUB v2.1", frame)
    if cv2.waitKey(1) & 0xFF == ord('c'): object_trail = []

cap.release()
cv2.destroyAllWindows()