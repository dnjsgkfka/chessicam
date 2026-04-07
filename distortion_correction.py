import cv2
import numpy as np
import os

# 캘리브레이션 결과 불러오기
data = np.load('calibration_result.npz')
K = data['K']
dist = data['dist']

print("캘리브레이션 결과 로드 완료")
print(f"K =\n{K}")
print(f"dist = {dist}")

# 동영상에서 대표 프레임 추출해서 왜곡 보정
video_path = 'Chess.mp4'
cap = cv2.VideoCapture(video_path)

os.makedirs('results', exist_ok=True)

ret, frame = cap.read()
if not ret:
    print("프레임을 읽을 수 없습니다.")
    exit()

cap.release()

h, w = frame.shape[:2]

# 최적 카메라 행렬 계산
new_K, roi = cv2.getOptimalNewCameraMatrix(K, dist, (w, h), 1, (w, h))

# 왜곡 보정
undistorted = cv2.undistort(frame, K, dist, None, new_K)

# ROI 적용
x, y, rw, rh = roi
undistorted_roi = undistorted[y:y+rh, x:x+rw]
undistorted_resized = cv2.resize(undistorted_roi, (w, h))

# 원본 저장
cv2.imwrite('results/original.jpg', frame)
# 보정 후 저장
cv2.imwrite('results/undistorted.jpg', undistorted_resized)

# 나란히 비교 이미지 생성
comparison = np.hstack([frame, undistorted_resized])
cv2.imwrite('results/comparison.jpg', comparison)

print("\n결과 저장 완료!")
print("  results/original.jpg       - 원본")
print("  results/undistorted.jpg    - 왜곡 보정 후")
print("  results/comparison.jpg     - 비교 이미지")

# 동영상 전체 왜곡 보정
print("\n동영상 왜곡 보정 중...")
cap = cv2.VideoCapture(video_path)
fps = cap.get(cv2.CAP_PROP_FPS)
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('results/undistorted_video.mp4', fourcc, fps, (w, h))

frame_num = 0
while True:
    ret, frame = cap.read()
    if not ret:
        break
    undist = cv2.undistort(frame, K, dist, None, new_K)
    x, y, rw, rh = roi
    undist_roi = undist[y:y+rh, x:x+rw]
    undist_resized = cv2.resize(undist_roi, (w, h))
    out.write(undist_resized)
    frame_num += 1
    if frame_num % 30 == 0:
        print(f"  처리 중... {frame_num}프레임")

cap.release()
out.release()
print(f"  results/undistorted_video.mp4 - 보정된 동영상 저장 완료!")
