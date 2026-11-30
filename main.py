
import cv2

# Open webcam
camera = cv2.VideoCapture(0)

while True:

    # Read video frame
    success, frame = camera.read()

    if not success:
        print("Camera not available")
        break

    # Display video
    cv2.imshow("SmartTrack AI - Camera", frame)

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release camera
camera.release()
cv2.destroyAllWindows()
