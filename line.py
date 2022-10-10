import numpy as np
import cv2

# 모두 0으로 되어 있는 빈 바탕
img = np.zeros((512, 512, 3), np.uint8)
img = cv2.line(img, (0, 0), (511, 511), (255, 0, 0), 5)  # cv.line(이미지 파일, 시작 좌표, 종료 좌표, 색, 두께)

cv2.imshow('image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
