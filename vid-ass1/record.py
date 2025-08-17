import cv2
camera = cv2.VideoCapture(0)

# informations
codec = cv2.VideoWriter_fourcc(*'mp4v')
file_name = "output.mp4"
frame_per_sec = 30
frame_width = int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))
frame_size  = (frame_width, frame_height)

recorder = cv2.VideoWriter(file_name, codec, frame_per_sec, frame_size)

while True:
    ret, image = camera.read()

    if not ret:
        print("Failed to capture image")
        break
    
    recorder.write(image)
    cv2.imshow("Recording", image)

    if cv2.waitKey(1) & 0xFF == ord('x'):
        break

camera.release()
recorder.release()
cv2.destroyAllWindows()

