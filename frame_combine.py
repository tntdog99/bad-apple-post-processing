from pathlib import Path
import cv2
import re
import time
import argparse

parser = argparse.ArgumentParser(description='combines a folder of frames into a video')

parser.add_argument('-d', '--dir', type=Path, required=True)
parser.add_argument('-o', '--output', type=Path, required=True)
parser.add_argument('--fps', type=int, required=True)

args = parser.parse_args()

root = args.dir
frames = [png for png in root.rglob("*.png") if png.is_file()]


def sort_key(path):
    folder_number = int(path.parent.name)
    frame_number = int(re.search(r'frame_(\d+)\.png', path.name).group(1))
    return (folder_number, frame_number)

frames.sort(key=sort_key)
fps = args.fps
num_frames = len(frames)
output_file = args.output
frame_img = cv2.imread(frames[0], cv2.IMREAD_UNCHANGED)
height, width, _ = frame_img.shape
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter(str(output_file), fourcc, fps, (width, height))
start_time = time.time()
for index, frame in enumerate(frames):
    frame_img = cv2.imread(frame, cv2.IMREAD_UNCHANGED)
    out.write(frame_img)

    elapsed = time.time() - start_time
    current_fps = index / elapsed
    print(f"done {frame}, FPS: {current_fps:.2f}, {(index/len(frames))*100:.2f}%")

out.release()