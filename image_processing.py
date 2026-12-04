"""Read JPEG images and produce RGB/HSV histograms and grayscale outputs."""
import argparse
import csv
from pathlib import Path
import cv2
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def histogram_plot(image, channels, bins, limits, labels, colors, title, output):
    fig, ax = plt.subplots(figsize=(9, 4.8))
    for ch, n, limit, label, color in zip(channels, bins, limits, labels, colors):
        values = cv2.calcHist([image], [ch], None, [n], [0, limit]).ravel()
        ax.plot(np.arange(n), values, label=label, color=color)
    ax.set(title=title, xlabel='Channel value (OpenCV scale)', ylabel='Pixel count', xlim=(0, 255))
    ax.legend(); ax.grid(alpha=.2); fig.tight_layout()
    fig.savefig(output, dpi=150); plt.close(fig)

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--input', type=Path, default=Path('images'))
    p.add_argument('--output', type=Path, default=Path('results'))
    a = p.parse_args(); a.output.mkdir(parents=True, exist_ok=True)
    rows = []
    for path in sorted(a.input.iterdir()):
        if path.suffix.lower() not in {'.jpg','.jpeg','.png'}: continue
        bgr = cv2.imread(str(path))
        if bgr is None: raise ValueError(f'Cannot read {path}')
        rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
        hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
        gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
        h,w = gray.shape
        out = a.output / path.stem; out.mkdir(exist_ok=True)
        cv2.imwrite(str(out/'grayscale.png'), gray)
        histogram_plot(rgb, [0,1,2], [256]*3, [256]*3, ['Red','Green','Blue'], ['red','green','blue'], f'{path.name} | RGB histogram', out/'rgb_histogram.png')
        histogram_plot(hsv, [0,1,2], [180,256,256], [180,256,256], ['Hue (0–179)','Saturation','Value'], ['purple','orange','black'], f'{path.name} | HSV histogram', out/'hsv_histogram.png')
        fig, axes = plt.subplots(1,3,figsize=(12,4))
        for ax,img,title,cmap in zip(axes,[rgb,gray,hsv[:,:,0]],['Original RGB','Grayscale','HSV hue channel'],[None,'gray','hsv']):
            ax.imshow(img,cmap=cmap, vmin=0 if cmap else None, vmax=(179 if cmap=='hsv' else 255) if cmap else None); ax.set_title(title); ax.axis('off')
        fig.tight_layout(); fig.savefig(out/'color_spaces.png',dpi=150); plt.close(fig)
        rows.append(dict(file=path.name,width=w,height=h,pixels=w*h,jpeg_bytes=path.stat().st_size,mean_gray=round(float(np.mean(gray)),2),mean_R=round(float(rgb[:,:,0].mean()),2),mean_G=round(float(rgb[:,:,1].mean()),2),mean_B=round(float(rgb[:,:,2].mean()),2),mean_S=round(float(hsv[:,:,1].mean()),2),mean_V=round(float(hsv[:,:,2].mean()),2)))
    if not rows: raise ValueError('No images found')
    with (a.output/'metrics.csv').open('w',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)
    print(f'Processed {len(rows)} images into {a.output}')

if __name__ == '__main__': main()
