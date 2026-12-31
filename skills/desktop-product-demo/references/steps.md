# 从已脱敏图片生成演示数据

使用 Python 3 和 Pillow。将下例保存为素材目录中的 steps.json。文件路径相对该 JSON。每个非末步骤包含一个指向下一帧的点击点，单位是最终图片像素。末步只展示结果。示例坐标须根据实际截图替换。

```json
{
  "title": "预览导出结果",
  "steps": [
    {"image": "start.png", "text": "点击预览", "x": 120, "y": 85},
    {"image": "result.png", "text": "检查导出内容"}
  ]
}
```

从技能根目录运行，第二个参数必须是尚不存在的新目录。使用绝对路径时可从任意工作目录调用脚本。

```powershell
python scripts/prepare_demo.py "D:/demo-input/steps.json" "D:/demo-output/product-demo"
```

输出包含 images/ 下的编号 PNG 和 demo-data.js。随后在该目录生成播放器。数据为 title 和 steps 数组，每步包含 image、text、width、height，非末步还含 xPct、yPct（0 到 100 的数值）。使用 textContent 显示文案。每个发布目录只放一个独立播放器，多个演示可分别用 iframe 引入。

脚本重新编码图片以去除原文件元数据，无法移除画面中的敏感像素。它只支持线性截图流程。分支、拖动或视频可使用宿主项目的组件单独实现，保留已验证的交互路径。
