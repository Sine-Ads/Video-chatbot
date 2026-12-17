import cv2

#Open the default camera
cam = cv2.VideoCapture(0)

#Get the default frame width and height
frame_width = int(cam.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cam.get(cv2.CAP_PROP_FRAME_HEIGHT))

if not cam.isOpened():
    print("Error: Could not open webcam.")
    exit()

first_frame_saved = False

while True:
    ret, frame = cam.read()

    if not ret:
        print("Error: Failed to grab frame.")
        break

    # 3. Save the very first frame
    if not first_frame_saved:
        cv2.imwrite("first_frame.jpg", frame)
        print("Saved first_frame.jpg")
        first_frame_saved = True


    #Display the captured frame
    cv2.imshow('Camera', frame)


    #Press 'q' to exit the loop
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

    # Exit when the window's X button is clicked
    if cv2.getWindowProperty('Camera', cv2.WND_PROP_AUTOSIZE) < 0:
        break

#Release the capture and writer objects
cam.release()
cv2.destroyAllWindows()