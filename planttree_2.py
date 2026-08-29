import cv2
import mediapipe as mp # 손가락 관절을 찾아줄 인공지능 라이브러리

# 인공지능 손 인식 모델을 준비합니다.
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils # 뼈대를 화면에 그려줄 도구

# 손은 1개만 인식하도록 설정하고, 인식 정확도(최소 신뢰도)를 70%로 설정합니다.
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)

cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, frame = cap.read()
    if not success: break
        
    frame = cv2.flip(frame, 1)
    
    # OpenCV는 기본적으로 BGR 색상을 사용하므로, AI가 정확히 인식하도록 RGB로 변환합니다.
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    # AI 모델에 이미지를 넣어 손의 위치와 관절 번호를 추론하게 합니다.
    result = hands.process(rgb_frame)
    
    # 화면에 손이 성공적으로 감지되었다면 뼈대를 그립니다.
    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            # 21개의 관절 점(빨간색)과 뼈대 선(초록색)을 프레임 위에 덧그립니다.
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
    cv2.imshow('AR Tree Planting', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'): break

cap.release()
cv2.destroyAllWindows()
