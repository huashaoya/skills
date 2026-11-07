# 将海报 HTML 的本地图片引用转为 data URI，输出单文件版本（PRODUCT.md 硬约束）。
# 用法: python build_poster.py <src.html> <dst.html>
import argparse, base64, re

p = argparse.ArgumentParser(description='把 hero 图的本地引用内联成 data URI，输出单文件 HTML')
p.add_argument('src', help='源 HTML（make_poster_html.py 的输出）')
p.add_argument('dst', help='目标单文件 HTML')
a = p.parse_args()

html = open(a.src, encoding='utf-8').read()
m = re.search(r'src="(?!data:)([^"]+)"', html)
if not m:
    # 无配图降级版：没有需要内联的图片，直接复制为单文件版本
    open(a.dst, 'w', encoding='utf-8').write(html)
    print('%s -> %s | no image (text-only poster), copied as-is %d bytes' % (a.src, a.dst, len(html)))
    raise SystemExit(0)
img = open(m.group(1), 'rb').read()
mime = 'image/jpeg' if img[:2] == b'\xff\xd8' else 'image/png'
uri = 'data:%s;base64,%s' % (mime, base64.b64encode(img).decode())
html = html.replace(m.group(0), 'src="%s"' % uri, 1)
open(a.dst, 'w', encoding='utf-8').write(html)
print('%s -> %s | img: %s %d bytes' % (a.src, a.dst, mime, len(img)))
