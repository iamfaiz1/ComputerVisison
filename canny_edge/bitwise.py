import cv2 as cv
import numpy as np

img1 = np.zeros((400, 400), dtype='uint8')
img2 = np.zeros((400, 400), dtype='uint8')

cv.circle(img1, (200,200), 120, 200, -1)
cv.rectangle(img2, (100,100), (300,300), 200, -1)

bitwise_and = cv.bitwise_and(img1, img2)
bitwise_or = cv.bitwise_or(img1, img2)
bitwise_not = cv.bitwise_not(img1)

cv.imshow("Image 1", img1)
cv.imshow("Image 2", img2)

cv.imshow("Bitwise AND", bitwise_and)
cv.imshow("Bitwise OR", bitwise_or)
cv.imshow("Bitwise NOT", bitwise_not)

cv.waitKey(0)
cv.destroyAllWindows()