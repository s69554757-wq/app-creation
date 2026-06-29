#!/usr/bin/env python3
import argparse
import math
import time
import platform

import cv2
import mediapipe as mp
import numpy as np

IS_WINDOWS = platform.system() == "Windows"
if IS_WINDOWS:
    import winsound


def angle(a, b, c):
    a = np.array(a)
    b = np.array(b)
    c = np.array(c)
    ba = a - b
    bc = c - b
    cosang = np.dot(ba, bc) / (np.linalg.norm(ba) * np.linalg.norm(bc) + 1e-8)
    return abs(math.degrees(math.acos(np.clip(cosang, -1.0, 1.0))))


class RepCounter:
    def __init__(self, down_thr=90, up_thr=160, debounce=0.5):
        self.down_thr = down_thr
        self.up_thr = up_thr
        self.debounce = debounce
        self.state = "up"
        self.count = 0
        self._last = 0

    def update(self, ang):
        now = time.time()
        if now - self._last < self.debounce:
            return False
        if self.state == "up" and ang < self.down_thr:
            self.state = "down"
        if self.state == "down" and ang > self.up_thr:
            self.state = "up"
            self.count += 1
            self._last = now
            return True
        return False


def beep():
    if IS_WINDOWS:
        winsound.Beep(1000, 120)
    else:
        print('\a', end='')


def main(exercise):
    mp_drawing = mp.solutions.drawing_utils
    mp_pose = mp.solutions.pose

    cap = cv2.VideoCapture(0)
    with mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5) as pose:
        push_counter = RepCounter(down_thr=90, up_thr=160, debounce=0.5)
        squat_counter = RepCounter(down_thr=90, up_thr=160, debounce=0.5)

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break
            image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            image.flags.writeable = False
            results = pose.process(image)
            image.flags.writeable = True
            image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

            if results.pose_landmarks:
                lm = results.pose_landmarks.landmark
                h, w, _ = image.shape
                def L(idx):
                    p = lm[idx]
                    return (int(p.x * w), int(p.y * h))

                left_shoulder = L(mp_pose.PoseLandmark.LEFT_SHOULDER.value)
                left_elbow = L(mp_pose.PoseLandmark.LEFT_ELBOW.value)
                left_wrist = L(mp_pose.PoseLandmark.LEFT_WRIST.value)
                right_shoulder = L(mp_pose.PoseLandmark.RIGHT_SHOULDER.value)
                right_elbow = L(mp_pose.PoseLandmark.RIGHT_ELBOW.value)
                right_wrist = L(mp_pose.PoseLandmark.RIGHT_WRIST.value)

                left_hip = L(mp_pose.PoseLandmark.LEFT_HIP.value)
                left_knee = L(mp_pose.PoseLandmark.LEFT_KNEE.value)
                left_ankle = L(mp_pose.PoseLandmark.LEFT_ANKLE.value)
                right_hip = L(mp_pose.PoseLandmark.RIGHT_HIP.value)
                right_knee = L(mp_pose.PoseLandmark.RIGHT_KNEE.value)
                right_ankle = L(mp_pose.PoseLandmark.RIGHT_ANKLE.value)

                elbow_angle_l = angle(left_shoulder, left_elbow, left_wrist)
                elbow_angle_r = angle(right_shoulder, right_elbow, right_wrist)
                elbow_angle = min(elbow_angle_l, elbow_angle_r)

                knee_angle_l = angle(left_hip, left_knee, left_ankle)
                knee_angle_r = angle(right_hip, right_knee, right_ankle)
                knee_angle = min(knee_angle_l, knee_angle_r)

                did_count = False
                if exercise in ("pushup", "both"):
                    if push_counter.update(elbow_angle):
                        beep()
                        did_count = True
                if exercise in ("squat", "both"):
                    if squat_counter.update(knee_angle):
                        beep()
                        did_count = True

                mp_drawing.draw_landmarks(image, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)

                cv2.putText(image, f"Pushups: {push_counter.count}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,255,0), 2)
                cv2.putText(image, f"Squats: {squat_counter.count}", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,255,0), 2)
                cv2.putText(image, f"Elbow angle: {int(elbow_angle)}", (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,0), 2)
                cv2.putText(image, f"Knee angle: {int(knee_angle)}", (10, 120), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,0), 2)

            cv2.imshow('Fitness Counter - q pour quitter', image)
            if cv2.waitKey(5) & 0xFF == ord('q'):
                break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == '__main__':
    p = argparse.ArgumentParser(description='Compteur de répétitions simple (pompes/squats)')
    p.add_argument('--exercise', choices=['pushup','squat','both'], default='both')
    args = p.parse_args()
    main(args.exercise)
