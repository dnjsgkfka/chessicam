# chessicam

A tool for camera calibration using a chessboard pattern and lens distortion correction with OpenCV.

## 실행 방법

```bash
pip install opencv-python numpy
```

```bash
py camera_calibration.py --video Chess.mp4 --pattern-cols 10 --pattern-rows 7
```

## 캘리브레이션 결과

| 파라미터 | 값 |
|----------|-----|
| fx | 561.8877 |
| fy | 561.6415 |
| cx | 360.5669 |
| cy | 639.3515 |
| k1 | 0.013916 |
| k2 | -0.026122 |
| p1 | -0.000288 |
| p2 | 0.003534 |
| **RMSE** | **0.47451** |

## 왜곡 보정 결과

![비교](output/demo/demo_0.png)

[왜곡 보정 동영상](output/rectified_demo.mp4)