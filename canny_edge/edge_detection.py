import cv2 as cv

image = cv.imread("test_selfie_faiz.jpg", cv.IMREAD_GRAYSCALE)
canny = cv.Canny(image, 70, 150)

cv.imshow("Original Image", image)
cv.imshow("Canny Edge Detection", canny)
cv.waitKey(0)
cv.destroyAllWindows()
