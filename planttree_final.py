import cv2
import mediapipe as mp
import math # 두 점 사이의 거리를 계산하기 위한 수학 라이브러리

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)

cap = cv2.VideoCapture(0)

# 심어진 나무들의 X, Y 위치를 차곡차곡 기억할 리스트를 만듭니다.
# 루프 밖에 만들어야 나무가 지워지지 않고 계속 쌓입니다!
trees = [] 

while cap.isOpened():
    success, frame = cap.read()
    if not success: break
        
    frame = cv2.flip(frame, 1)
    # 화면의 높이(h)와 너비(w) 정보를 가져옵니다.
    h, w, c = frame.shape 
    
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb_frame)
    
    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            # 엄지 끝(4번)과 검지 끝(8번) 데이터를 가져옵니다.
            thumb = hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_TIP]
            index = hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP]
            
            # 인공지능이 알려준 비율(0.0~1.0) 좌표에 화면 크기를 곱해 실제 픽셀 좌표로 변환합니다.
            tx, ty = int(thumb.x * w), int(thumb.y * h)
            ix, iy = int(index.x * w), int(index.y * h)
            
            # 피타고라스 정리(math.hypot)로 엄지와 검지 사이의 직선 거리를 계산합니다.
            distance = math.hypot(tx - ix, ty - iy)
            
            # 두 손가락 거리가 30 픽셀보다 가까워지면 (손가락을 딱! 튕기면)
            if distance < 30:
                # 현재 검지 손가락의 좌표를 나무 리스트에 추가하여 심습니다.
                trees.append((ix, iy))
                # 나무가 심어지는 찰나의 순간, 파란색 원을 번쩍이게 하여 마법 효과를 줍니다.
                cv2.circle(frame, (ix, iy), 20, (255, 0, 0), cv2.FILLED)
                
    # 리스트에 저장된 나무 좌표들을 모두 꺼내어 화면에 초록색 숲(원)을 그립니다.
    for tree_pos in trees:
        cv2.circle(frame, tree_pos, 15, (0, 255, 0), cv2.FILLED)
        
    # 화면 좌측 상단에 우리가 심은 나무 개수(탄소 감축량)를 글자로 띄웁니다.
    cv2.putText(frame, f"Planted Trees: {len(trees)}", (10, 50), 
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
    cv2.imshow('AR Tree Planting', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'): break

cap.release()
cv2.destroyAllWindows()
