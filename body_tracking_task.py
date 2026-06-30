import cv2
import mediapipe as mp
from custom_input_task import custom_input_loop
from game_files.Anonymization import displayAnonymization

showBodyMarkers = True #Set to False to not display the body markers. This might save some performance.
showAnonymization = False #Set to True to be obfuscated in your submission

mp_pose = mp.solutions.pose
pose =  mp_pose.Pose()
mp_drawing = mp.solutions.drawing_utils
playerFrame = None

GLOBAL_LANDMARKS = {
    'nose': None,
    'left_eye_inner': None,
    'left_eye': None,
    'left_eye_outer': None,
    'right_eye_inner': None,
    'right_eye': None,
    'right_eye_outer': None,
    'left_wrist': None,
    'right_wrist': None,
    'left_elbow': None,
    'right_elbow': None,
    'left_pinky': None,
    'right_pinky': None,
    'left_index': None,
    'right_index': None,
    'left_thumb': None,
    'right_thumb': None
}
CUSTOM_CONNECTIONS = [
    # Face connections
    ('nose', 'left_eye_inner'),
    ('left_eye_inner', 'left_eye'),
    ('left_eye', 'left_eye_outer'),
    ('nose', 'right_eye_inner'),
    ('right_eye_inner', 'right_eye'),
    ('right_eye', 'right_eye_outer'),
    
    # Arm connections
    ('left_wrist', 'left_elbow'),
    ('right_wrist', 'right_elbow'),
    ('left_wrist', 'left_pinky'),
    ('left_wrist', 'left_index'),
    ('left_wrist', 'left_thumb'),
    ('right_wrist', 'right_pinky'),
    ('right_wrist', 'right_index'),
    ('right_wrist', 'right_thumb')
]
# ----------------- helper methods -----------------------
def update_global_landmarks(lm):
    global GLOBAL_LANDMARKS
    GLOBAL_LANDMARKS = {
        'nose': (lm[0].x, lm[0].y, lm[0].z, lm[0].visibility),
        'left_eye_inner': (lm[1].x, lm[1].y, lm[1].z, lm[1].visibility),
        'left_eye': (lm[2].x, lm[2].y, lm[2].z, lm[2].visibility),
        'left_eye_outer': (lm[3].x, lm[3].y, lm[3].z, lm[3].visibility),
        'right_eye_inner': (lm[4].x, lm[4].y, lm[4].z, lm[4].visibility),
        'right_eye': (lm[5].x, lm[5].y, lm[5].z, lm[5].visibility),
        'right_eye_outer': (lm[6].x, lm[6].y, lm[6].z, lm[6].visibility),
        'left_wrist': (lm[15].x, lm[15].y, lm[15].z, lm[15].visibility),
        'right_wrist': (lm[16].x, lm[16].y, lm[16].z, lm[16].visibility),
        'left_elbow': (lm[13].x, lm[13].y, lm[13].z, lm[13].visibility),
        'right_elbow': (lm[14].x, lm[14].y, lm[14].z, lm[14].visibility),
        'left_pinky': (lm[17].x, lm[17].y, lm[17].z, lm[17].visibility),
        'right_pinky': (lm[18].x, lm[18].y, lm[18].z, lm[18].visibility),
        'left_index': (lm[19].x, lm[19].y, lm[19].z, lm[19].visibility),
        'right_index': (lm[20].x, lm[20].y, lm[20].z, lm[20].visibility),
        'left_thumb': (lm[21].x, lm[21].y, lm[21].z, lm[21].visibility),
        'right_thumb': (lm[22].x, lm[22].y, lm[22].z, lm[22].visibility)
    }
def draw_custom_landmarks(frame):
    h, w, _ = frame.shape
    
    for landmark_name, landmark in GLOBAL_LANDMARKS.items():
        if landmark and landmark[3] > 0.5:  # visibility check
            cx, cy = int(landmark[0] * w), int(landmark[1] * h)
            cv2.circle(frame, (cx, cy), 6, (0, 0, 255), -1)  # Red circle
    
    # Draw custom connections
    for start, end in CUSTOM_CONNECTIONS:
        if GLOBAL_LANDMARKS[start] and GLOBAL_LANDMARKS[end]:
            if GLOBAL_LANDMARKS[start][3] > 0.5 and GLOBAL_LANDMARKS[end][3] > 0.5:
                start_pt = (int(GLOBAL_LANDMARKS[start][0] * w), int(GLOBAL_LANDMARKS[start][1] * h))
                end_pt = (int(GLOBAL_LANDMARKS[end][0] * w), int(GLOBAL_LANDMARKS[end][1] * h))
                cv2.line(frame, start_pt, end_pt, (0, 255, 0), 2)  # Green line


def custom_input_thread(stop_event):
    # Initialize Marker Tracking
    global pose, mp_pose, mp_drawing
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Camera could not be opened")
        return
    while not stop_event.is_set():
        ret, frame = cap.read()
        if not ret:
            break
        processed_frame, markerList = getMarkerListAndShowMarkers(frame, showBodyMarkers)
        custom_input_loop(markerList)
        displayWebcam(processed_frame, markerList)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()

def getMarkerListAndShowMarkers(frame, showBodyMarkers):

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = pose.process(frame_rgb)
    markerList = results.pose_landmarks if results.pose_landmarks else None

    if markerList:
        update_global_landmarks(markerList.landmark)
        if showBodyMarkers:
            draw_custom_landmarks(frame)

    return frame, markerList

def displayWebcam(frame, markerList):
    if showAnonymization:
        frame = displayAnonymization(frame, markerList)
    mirrored_frame = cv2.flip(frame, 1)
    mirrored_frame = cv2.resize(mirrored_frame, (280, 213))
    mirrored_frame = cv2.cvtColor(mirrored_frame, cv2.COLOR_BGR2RGB)
    global playerFrame
    playerFrame = mirrored_frame

def getPlayerFrame():
    return playerFrame


