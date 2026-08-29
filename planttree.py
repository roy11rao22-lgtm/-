import cv2 # 카메라를 제어하고 이미지를 처리하는 OpenCV 라이브러리

# 1. 컴퓨터의 기본 카메라(0번)를 연결하여 화면을 가져옵니다.
cap = cv2.VideoCapture(0)

# 2. 카메라가 켜져 있는 동안 무한 반복하여 영상을 실시간으로 보여줍니다.
while cap.isOpened():
    # 카메라에서 프레임(사진)을 한 장씩 성공적으로 읽어왔는지 확인합니다.
    success, frame = cap.read() 
    
    if not success:
        print("카메라를 찾을 수 없습니다. 연결을 확인하세요.")
        break
        
    # 화면이 거울처럼 자연스럽게 보이도록 좌우를 반전(Flip) 시켜줍니다.
    frame = cv2.flip(frame, 1)
    
    # 윈도우 창을 띄우고 카메라 영상을 출력합니다. (창 이름: AR Tree Planting)
    cv2.imshow('AR Tree Planting', frame)
    
    # 키보드의 'q' 키를 누르면 무한 루프를 깨고 빠져나옵니다. (1ms 대기)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# 카메라 장치 사용을 안전하게 종료하고 모든 창을 닫아줍니다.
cap.release()
cv2.destroyAllWindows()

