import cv2 as cv

image = cv.imread("test_selfie_faiz.jpg", cv.IMREAD_GRAYSCALE)
canny = cv.Canny(image, 70, 150)
ret, threshold_img = cv.threshold(image, 127, 255, cv.THRESH_BINARY)

cv.imshow("Original Image", image)
cv.imshow("Canny Edge Detection", cv.Canny(image, 70, 150))
cv.imshow("Threshold Image", threshold_img)
cv.waitKey(0)
cv.destroyAllWindows()
