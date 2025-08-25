import time
import cv2 as cv
import mediapipe as mp


cap = cv.VideoCapture("video.mp4")
pTime = 0

mp.face_detection = mp.solutions.face_detection
mpDraw = mp.solutions.drawing_utils
faceDetection = mp.face_detection.FaceDetection()

while True:
    success, img = cap.read()
    if not success:
        print("Error reading video frame.")
        break

    imgRGB = cv.cvtColor(img, cv.COLOR_BGR2RGB)
    result = faceDetection.process(imgRGB)
    # print(result)

    if result.detections:
        for id, detection in enumerate(result.detections):
            # mpDraw.draw_detection(img, detection)
            # print(id, detection)
            # print(detection.score)
            # print(detection.location_data.relative_bounding_box)
            bboxC = detection.location_data.relative_bounding_box
            h, w, c = img.shape
            bbox = int(bboxC.xmin * w), int(bboxC.ymin * h), int(bboxC.width * w), int(bboxC.height * h)

            cv.rectangle(img, bbox, (255, 0, 255), 2)
            cv.putText(img, f'{int(detection.score[0]*100)}%', (bbox[0], bbox[1]-20), cv.FONT_HERSHEY_PLAIN, 2.3, (255, 0, 255), 2)

    cTime = time.time()
    fps = 1 / (cTime - pTime)
    pTime = cTime

    cv.putText(img, f'FPS: {int(fps)}', (10, 70), cv.FONT_HERSHEY_PLAIN, 3, (0, 255, 255), 3)
    cv.imshow("Image", img)
    # cv.waitKey(1)

    if cv.waitKey(40) & 0xFF == ord('x'):
        break
        # this is to manually stop the video

cv.destroyAllWindows()