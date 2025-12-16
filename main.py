"""
This file handels the main processing and will act a integration
of backend and front end of our security system.
"""

import errno
import os
import platform

import cv2 as cv
import numpy as np


def capture_from_file(file_path: str) -> cv.VideoCapture:
    if not os.path.exists(file_path):
        print("File not found, please check the file path.")
        raise FileNotFoundError(errno.ENOENT, os.strerror(errno.ENOENT), file_path)

    # loading file into capture
    cap = cv.VideoCapture(filename=file_path)

    return cap


def capture_camera() -> cv.VideoCapture:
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

    return cap


def stream(cap: cv.VideoCapture) -> None:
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


def saving_video(cap: cv.VideoCapture, file_path: str) -> bool:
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

    return True


def motion_detection(cap: cv.VideoCapture, file_path: str) -> None:
    """Detects the motion in frames

    Args:
        file_path (str): Path where output is stored

    Returns:
        pass

    Raises:
        pass
    """

    last_mean = 0
    while True:
        ret, frame = cap.read()
        cv.imshow("frame", frame)
        gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
        result = np.abs(np.mean(gray) - last_mean)

        # Introducing some threshold to reduce noise:
        if result > 0.3:
            print("Motion Detected!")
            print("Started Recording.")
        last_mean = np.mean(gray)
        if cv.waitKey(1) == ord("q"):
            break

    cap.release()
    cv.destroyAllWindows()


output_path = "./test/output/a1.avi"
capture = capture_camera()
# saving_video(cap=capture, file_path=output_path)
motion_detection(cap=capture, file_path=output_path)
