"""
This file handels the main processing and will act a integration
of backend and front end of our security system.
"""

import os
import platform

import cv2 as cv


def capture_from_file(file_path: str) -> None:
    if not os.path.exists(file_path):
        print("File not found, please check the file path.")
        return

    # loading file into capture
    cap = cv.VideoCapture(file_path)

    while cap.isOpened():
        # ret will be true if file is captured
        ret, frame = cap.read()
        if not ret:
            print("Can't receive frame (stream end?). Exiting....")
            break

        # Converting into grayscale for faster processing
        gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)

        # Display the resulting frame
        cv.imshow("frame", gray)
        if cv.waitKey(1) == ord("q"):
            break

    # When everything is done, releasing the frame
    cap.release()
    cv.destroyAllWindows()


def capture_from_camera() -> None:
    # Detecting the system for faster loading on a machine
    system = platform.system()
    if system == "Windows":
        # windows
        cap = cv.VideoCapture(0, cv.CAP_DSHOW)
    elif system == "Darwin":
        # macOS
        cap = cv.VideoCapture(0, cv.CAP_AVFOUNDATION)
    else:
        # Linux / other
        cap = cv.VideoCapture(0, cv.CAP_ANY)

    if not cap.isOpened():
        print("Cannot open the camera")
        exit()

    while True:
        # Capture frame-by-frame
        ret, frame = cap.read()
        # If frame is read correctly, ret will be True
        if not ret:
            print("Can't receive frame (Stream end?). Exiting....")
            break

        # Our operations from the frame come here
        gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)

        # Display the resulting frame
        cv.imshow("frame", gray)
        if cv.waitKey(1) == ord("q"):
            break

    # When everything is done, releasing the capture
    cap.release()
    cv.destroyAllWindows()

    return None


def saving_video(file_path: str) -> None:
    # Detecting the system for faster loading on a machine
    system = platform.system()
    if system == "Windows":
        # windows
        cap = cv.VideoCapture(0, cv.CAP_DSHOW)
    elif system == "Darwin":
        # macOS
        cap = cv.VideoCapture(0, cv.CAP_AVFOUNDATION)
    else:
        # Linux / other
        cap = cv.VideoCapture(0, cv.CAP_ANY)

    # Defining fourcc - fourcc is 4-bit identifier for the video codecs,
    # specifying compression algorithm
    fourcc = cv.VideoWriter.fourcc(*"XVID")

    # Define the codec and create VideoWriter object
    out = cv.VideoWriter(
        filename=file_path,
        fourcc=fourcc,
        fps=cap.get(cv.CAP_PROP_FPS),
        frameSize=(
            int(cap.get(cv.CAP_PROP_FRAME_WIDTH)),
            int(cap.get(cv.CAP_PROP_FRAME_HEIGHT)),
        ),
        isColor=True,
    )

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            print("Can't receive frame (stream end?). Exiting ...")
            break

        # frame = cv.flip(frame, 0)

        # write the flipped frame
        out.write(frame)

        cv.imshow("frame", frame)
        if cv.waitKey(1) == ord("q"):
            break

    # Release everything if job is finished
    cap.release()
    out.release()
    cv.destroyAllWindows()

    return None


saving_video("./test/output/a1.avi")
