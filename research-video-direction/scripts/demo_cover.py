"""Compose a silent three-second input-to-result cover from real footage."""
import argparse
from pathlib import Path
import subprocess
import cv2 as cv
import numpy as np

FPS = 30
FRAMES = 3 * FPS


def still(path):
    image = cv.imread(str(path), cv.IMREAD_UNCHANGED)
    if image is None or image.dtype != np.uint8:
        raise ValueError(f"Expected an 8-bit image: {path}")
    if image.ndim == 2:
        return cv.cvtColor(image, cv.COLOR_GRAY2BGR)
    if image.shape[2] == 4:
        alpha = image[:, :, 3:4].astype(np.float32) / 255
        return np.rint(image[:, :, :3] * alpha + 255 * (1 - alpha)).astype(np.uint8)
    return image


def frames(path):
    if path.suffix.lower() in {'.png', '.jpg', '.jpeg', '.webp'}:
        image = still(path)
        for _ in range(FRAMES):
            yield image
        return
    cap = cv.VideoCapture(str(path))
    try:
        if not cap.isOpened() or abs(cap.get(cv.CAP_PROP_FPS) - FPS) > .01:
            raise ValueError(f"Prepare a constant 30 fps clip: {path}")
        for index in range(FRAMES):
            ok, image = cap.read()
            if not ok:
                raise ValueError(f"Need 90 frames, stopped at frame {index}: {path}")
            yield image
    finally:
        cap.release()


def compose(title, source, result):
    canvas = title.copy()
    canvas[390:] = 255
    for center, image in [(544, source), (1376, result)]:
        h, w = image.shape[:2]
        k = min(690 / w, 510 / h)
        width, height = max(1, round(w*k)), max(1, round(h*k))
        patch = cv.resize(image, (width, height), interpolation=cv.INTER_AREA if k < 1 else cv.INTER_CUBIC)
        x, y = center-width//2, 676-height//2
        canvas[y:y+height, x:x+width] = patch
    cv.arrowedLine(canvas, (916, 676), (1004, 676), (128, 113, 99), 6, cv.LINE_AA, tipLength=.30)
    return canvas


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('title', type=Path, help='1920x1080 title PNG from demo-cover.html, top 390 rows used')
    p.add_argument('source', type=Path, help='input image or 30 fps video')
    p.add_argument('result', type=Path, help='result image or 30 fps video')
    p.add_argument('output', type=Path, help='new MP4 path')
    p.add_argument('--poster', type=Path, help='optional first-frame PNG')
    p.add_argument('--ffmpeg', default='ffmpeg')
    args = p.parse_args()
    if args.output.suffix.lower() != '.mp4' or args.output.exists():
        p.error('Choose a new .mp4 output path')
    if args.poster and (args.poster.suffix.lower() != '.png' or args.poster.exists()):
        p.error('Choose a new .png poster path')
    title = still(args.title)
    if title.shape != (1080, 1920, 3):
        p.error('Expected a 1920x1080 cover')
    cmd = [args.ffmpeg, '-v', 'error', '-n', '-f', 'rawvideo', '-pix_fmt', 'bgr24',
           '-s', '1920x1080', '-r', str(FPS), '-i', '-', '-an', '-vf',
           'scale=out_color_matrix=bt709:out_range=tv:flags=bicubic+accurate_rnd,format=yuv420p',
           '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
           '-c:v', 'libx264', '-threads', '4', '-preset', 'veryfast', '-crf', '14',
           '-movflags', '+faststart', str(args.output)]
    src, res = frames(args.source), frames(args.result)
    first = compose(title, next(src), next(res))
    cv.setNumThreads(1)
    try:
        with subprocess.Popen(cmd, stdin=subprocess.PIPE) as writer:
            writer.stdin.write(first.data)
            moved = False
            for a, b in zip(src, res):
                image = compose(title, a, b)
                if not moved and not np.array_equal(first, image):
                    moved = True
                writer.stdin.write(image.data)
            writer.stdin.close()
            if writer.wait():
                raise RuntimeError('FFmpeg encoding failed')
            if not moved:
                raise ValueError('No movement detected. Use real video on at least one side.')
    except BaseException:
        args.output.unlink(missing_ok=True)
        raise
    if args.poster and not cv.imwrite(str(args.poster), first):
        raise IOError(args.poster)


if __name__ == '__main__':
    main()
