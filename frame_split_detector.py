import cv2
from pathlib import Path
import numpy as np
from datetime import timedelta
color_to_detect = (0,0,0) # BGR
close_enough = 10

detect_pos = (100,100)
input_path = Path('../videos/thing.mp4')
save_path = Path('../videos/frames/create-power-grid/')

save_path.mkdir(exist_ok=True, parents=True)

video = cv2.VideoCapture(input_path)

frame_number = 0

def get_close_enough(color, wanted, range):
    return np.allclose(color, wanted, rtol=0, atol=range)

while True:
    frame_number += 1
    ret, frame = video.read()
    video_time = video.get(cv2.CAP_PROP_POS_MSEC)
    if not ret:
        print(f'end of file: {frame_number}')
        break
    
    if get_close_enough(frame[detect_pos], color_to_detect, close_enough):
        cv2.imwrite(save_path/f"frame_{frame_number}.png")
        print(f'found frame {frame_number} at {timedelta(milliseconds=video_time)}')


video.release()
cv2.destroyAllWindows()