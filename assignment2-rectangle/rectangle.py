import os
import cv2 as cv
print(os.curdir)
image = cv.imread("test_selfie_faiz.jpg")

if image is None:
    print("error: image not foundddddd")
    exit(-1222)

height, width = image.shape[:2]
# shape returns height, width

print("Image size:", width, "x", height)


p1, p2 = (0, 0), (600, 500)
# p1: starting point for rectangle
# p2: right distance, downward distance

color = (255, 0, 0)
font_weight = 4
rectangle = cv.rectangle(image, p1, p2, color, font_weight)

center = (width // 2, height // 2)
circle = cv.circle(image, center, radius = 50, color = (0, 255, 0), thickness=-1)

# cv.imshow("rectangle", rectangle)
cv.imshow("circle", circle)

cv.waitKey(0)
cv.destroyAllWindows