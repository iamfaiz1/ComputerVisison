import cv2, os
print("Current working dir:", os.getcwd())

image = cv2.imread("test_selfie_faiz.jpg", )
print("hello computer vision")

if image is None:
    print("Error: Could not read the image.")
    exit(1)
else:
    print("Image read successfully.")

    x = int(input("1 for viewing or enter 2 for saving: "))
    if x == 1:
        cv2.imshow("tml_1", image)
        cv2.waitKey(0)
        cv2.destroyWindow("tml_1")

    elif x == 2:
        y = int(input("enter 1 for colour save and 0 for grey scale"))

        if y == 1:
            cv2.imwrite(".test_selfie_faiz_openCV_saved.jpg", image)
        elif y == 0:
            gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            cv2.imwrite("test_selfie_faiz_openCV_saved_gray.jpg", gray_image)
        else:
            print("Invalid input for grayscale conversion.")
        
    else:
        print("Invalid input for viewing or saving.")