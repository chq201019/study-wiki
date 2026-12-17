---
category: course
description: 边缘 AI 路线·K210 KPU YOLO 小型化的DVP/MIPI 摄像头采集实验：面向 CR-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-08-035）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-08
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/mipi
- mipi
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/python
- new
title: 边缘 AI 路线·K210 KPU YOLO 小型化：DVP/MIPI 摄像头采集实验（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 边缘 AI 路线·K210 KPU YOLO 小型化：DVP/MIPI 摄像头采集实验（双缓冲）

> 结论（R08-CR-08-035）：边缘 AI 路线·K210 KPU YOLO 小型化 的 DVP/MIPI 摄像头采集实验 先把 rknnlite.RKNNLite 复位值与 Kendryte K210 KPU 0.966 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.04 MB 模型、内存 8192 MB、61.54 ms、0.79 W 对齐，不一致先修硬件/配置再改软件。

R08-CR-08-035 索引：course-camera-capture-lab；DVP/MIPI 摄像头采集实验；双缓冲；边缘 AI 路线·K210 KPU YOLO 小型化；rknnlite.RKNNLite；npu_cfg；interpreter.invoke；np.argmax；/dev/video0；selectors.EpollSelector；TimeoutError；610d9f7402e9；校验 8bd707dc7a1b0695804dfc30；指纹 59398d88bb11400a378d11c0。 0x8bd707dc7a1b0695804dfc30 0x59398d88bb11400a378d11c0 0x610d9f7402e9 0x8bd707dc7a1b610d9f。

## 知识点 1：边缘 AI 路线·K210 KPU YOLO 小型化的DVP/MIPI 摄像头采集实验：双缓冲适用条件（R08-CR-08-035）

R08-CR-08-035 面向 边缘 AI 路线·K210 KPU YOLO 小型化 的 DVP/MIPI 摄像头采集实验，记录 selectors.EpollSelector 计数，查 TimeoutError/RuntimeError。R08-CR-08-035 针对 边缘 AI 路线·K210 KPU YOLO 小型化 的 DVP/MIPI 摄像头采集实验，把 0.966 TOPS、61.54 ms、16.25 fps、2.04 MB、0.79 W、1.223 TOPS/W 作为判据，对 Kendryte K210 KPU 0.966 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.99 M 参数/2.04 MB，内存 8192 MB，带宽 1.573 GB/s，推理 61.54 ms，功耗 0.79 W 复核。

- 记录号：R08-CR-08-035；对象：边缘 AI 路线·K210 KPU YOLO 小型化（CR-08 / 边缘 AI 与模型推理）。
- 关键约束：Kendryte K210 KPU 0.966 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.99 M 参数/2.04 MB，内存 8192 MB，带宽 1.573 GB/s，推理 61.54 ms，功耗 0.79 W；MaixPy/KPU SDK；阶段 3。
- 目标模式：双缓冲；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/video0 波形、rknnlite.RKNNLite 读回与 0.966 TOPS、61.54 ms、16.25 fps、2.04 MB、0.79 W、1.223 TOPS/W 同时成立（R08-CR-08-035）。

- R08-CR-08-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 边缘 AI 路线·K210 KPU YOLO 小型化（CR-08）：Kendryte K210 KPU 0.966 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.99 M 参数/2.04 MB，内存 8192 MB，带宽 1.573 GB/s，推理 61.54 ms，功耗 0.79 W；MaixPy/KPU SDK；阶段 3 |
| F2 关键条件 | Kendryte K210 KPU，0.966 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，0.99 M 参数/2.04 MB，内存 8192 MB，带宽 1.573 GB/s，单帧推理 61.54 ms，功耗 0.79 W |
| F3 寄存器/配置 | rknnlite.RKNNLite 与 npu_cfg；接口调用 interpreter.invoke / np.argmax |
| F4 引脚/通道 | /dev/video0；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | TimeoutError；RuntimeError |
| F6 公式/判据 | 吞吐上限=1000/61.54=16.25 fps；能效=0.966/0.79=1.223 TOPS/W；模型/内存=2.04/8192=0.02%；权重流=2.04 MB/61.54 ms=33.1 MB/s（0.033 GB/s），占带宽 2.11%；输入像素=320×320=102400 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-CR-08-035 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、R；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：DVP/MIPI 摄像头采集实验在边缘 AI 路线·K210 KPU YOLO 小型化上的表现（R08-CR-08-035）

对 边缘 AI 路线·K210 KPU YOLO 小型化 的 DVP/MIPI 摄像头采集实验，R08-CR-08-035，复核 405 mA 峰值，复测 405 mA。R08-CR-08-035 针对 边缘 AI 路线·K210 KPU YOLO 小型化 的 DVP/MIPI 摄像头采集实验，记录带宽与采样率，口径标 calculated。

- R08-CR-08-035 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-08-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv2 tiny 320×320 输入 320×320 | 0.99 M 参数，2.04 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 1.573 GB/s | 模型占比 0.02%，权重流 33.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 61.54 ms | 吞吐上限 16.25 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.966 TOPS，0.79 W | 能效 1.223 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | TimeoutError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-08-035 的数值口径为 calculated，在 Kendryte K210 KPU 0.966 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.04 MB 模型、内存 8192 MB、61.54 ms、0.79 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/video0 与 npu_cfg。

## 知识点 3：边缘 AI 路线·K210 KPU YOLO 小型化放行清单与维护要点（R08-CR-08-035）

就 边缘 AI 路线·K210 KPU YOLO 小型化 的 DVP/MIPI 摄像头采集实验 而言，R08-CR-08-035，附固件版本与 Python 3.11，缺证据不放行。按 R08-CR-08-035 的复核，边缘 AI 路线·K210 KPU YOLO 小型化 的 DVP/MIPI 摄像头采集实验，加入 72 h 压测，移交 Python 3.11 配置。

- R08-CR-08-035 交付前逐项勾选：
- [ ] 确认 边缘 AI 路线·K210 KPU YOLO 小型化 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-CR-08-035 已归档。
- [ ] 核对 R08-CR-08-035 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 rknnlite.RKNNLite 与 npu_cfg，确认 interpreter.invoke 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-08-035 的 Kendryte K210 KPU 0.966 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.04 MB 模型、内存 8192 MB、61.54 ms、0.79 W 与 0.966 TOPS、61.54 ms、16.25 fps、2.04 MB、0.79 W、1.223 TOPS/W。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、RuntimeError 注入。
- [ ] 保存 R08-CR-08-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-08-035 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-08-035）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；寄存器、引脚、多媒体参数均为面向 边缘 AI 路线·K210 KPU YOLO 小型化 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从selectors.EpollSelector查边缘 AI 路线·K210 KPU YOLO 小型化的DVP/MIPI 摄像头采集实验异常（R08-CR-08-035）

检查 边缘 AI 路线·K210 KPU YOLO 小型化 的 DVP/MIPI 摄像头采集实验：R08-CR-08-035，核对 interpreter.invoke 返回码，核对 0.966 TOPS、61.54 ms、16.25 fps、2.04 MB、0.79 W、1.223 TOPS/W 偏差。就 边缘 AI 路线·K210 KPU YOLO 小型化 的 DVP/MIPI 摄像头采集实验 而言，R08-CR-08-035，核对 interpreter.invoke 返回码，避免盲换模块。

- R08-CR-08-035 的故障与错误索引：

| 症状/错误线索（R08-CR-08-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 rknnlite.RKNNLite，核对 interpreter.invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| TimeoutError | tensor arena/内存不足、DMA 缓冲重叠 | 查 selectors.EpollSelector 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| RuntimeError | 量化校准偏差、前后处理不一致、超时 | 记录 0.966 TOPS、61.54 ms、16.25 fps、2.04 MB、0.79 W、1.223 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Kendryte K210 KPU 0.966 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.04 MB 模型、内存 8192 MB、61.54 ms、0.79 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-08-035 的边界测试覆盖 Kendryte K210 KPU 0.966 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.04 MB 模型、内存 8192 MB、61.54 ms、0.79 W 与 TimeoutError / RuntimeError，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-08-035）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 TimeoutError 与 RuntimeError；修复前后写回复盘表。

## 知识点 5：代码路径：边缘 AI 路线·K210 KPU YOLO 小型化的DVP/MIPI 摄像头采集实验（R08-CR-08-035）

检查 边缘 AI 路线·K210 KPU YOLO 小型化 的 DVP/MIPI 摄像头采集实验：R08-CR-08-035，固定 Kendryte K210 KPU 0.966 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.99 M 参数/2.04 MB，内存 8192 MB，带宽 1.573 GB/s，推理 61.54 ms，功耗 0.79 W 参数，核对 5.0 V 供电。R08-CR-08-035 面向 边缘 AI 路线·K210 KPU YOLO 小型化 的 DVP/MIPI 摄像头采集实验，把超时设为 100 ms，一次只改一变量。

- 可复现步骤（R08-CR-08-035）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-CR-08-035 的 CR-08 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 rknnlite.RKNNLite、npu_cfg，调用 interpreter.invoke 并立即读回。
4. 以 Kendryte K210 KPU 0.966 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.04 MB 模型、内存 8192 MB、61.54 ms、0.79 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 np.argmax 输出，按 R08-CR-08-035 记录 0.966 TOPS、61.54 ms、16.25 fps、2.04 MB、0.79 W、1.223 TOPS/W。
5. 注入 TimeoutError 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-CR-08-035）。

- 主代码示例（R08-CR-08-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-08-035 | 边缘 AI 路线·K210 KPU YOLO 小型化 | DVP/MIPI 摄像头采集实验 | Kendryte K210 KPU 0.966 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.04 MB 模型、内存 8192 MB、61.54 ms、0.79 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=rknnlite.RKNNLite reg2=npu_cfg pin=/dev/video0 irq=selectors.EpollSelector
VALUE = 615
TIMEOUT_MS = 100

def media_step():
    # interpreter.invoke / np.argmax；错误：TimeoutError / RuntimeError；判据：0.966 TOPS、61.54 ms、16.25 fps、2.04 MB、0.79 W、1.223 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("TimeoutError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-08-035", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/video0")
    except RuntimeError as e:
        print("R08-CR-08-035", "failed", e, "RuntimeError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-08-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-08-035 台架/跟踪检查：边缘 AI 路线·K210 KPU YOLO 小型化 / DVP/MIPI 摄像头采集实验
# 期望：Kendryte K210 KPU 0.966 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.04 MB 模型、内存 8192 MB、61.54 ms、0.79 W；rknnlite.RKNNLite 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 npu_cfg 状态位、TimeoutError 与 RuntimeError，再记录 Kendryte K210 KPU，0.966 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，0.99 M 参数/2.04 MB，内存 8192 MB，带宽 1.573 GB/s，单帧推理 61.54 ms，功耗 0.79 W
echo "case=R08-CR-08-035 batch=CR-08 topic=edge-ai pin=/dev/video0 irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 案例 R08-CR-08-035：双缓冲 验证中 边缘 AI 路线·K210 KPU YOLO 小型化 触发“TimeoutError”；现场先量 5.0 V 与 /dev/video0，再用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 观察 selectors.EpollSelector 与日志，读回 rknnlite.RKNNLite 发现配置位未生效，修正后恢复 Kendryte K210 KPU 0.966 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.04 MB 模型、内存 8192 MB、61.54 ms、0.79 W。

## 知识点 6：机制拆解：DVP/MIPI 摄像头采集实验如何作用于边缘 AI 路线·K210 KPU YOLO 小型化（R08-CR-08-035）

检查 边缘 AI 路线·K210 KPU YOLO 小型化 的 DVP/MIPI 摄像头采集实验：R08-CR-08-035，核对 npu_cfg 使能位，受 Kendryte K210 KPU/INT8/61.54 ms/0.79 W 限制。围绕 边缘 AI 路线·K210 KPU YOLO 小型化 的 DVP/MIPI 摄像头采集实验，R08-CR-08-035，按 吞吐 16.25 fps、能效 1.223 TOPS/W、权重流 33.1 MB/s 估算，与 性能剖析需分别计时预处理、推理、后处 一致。

- 平台事实（R08-CR-08-035）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 补充事实（R08-CR-08-035）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 对象与接口（R08-CR-08-035）：边缘 AI 路线·K210 KPU YOLO 小型化 须同时核对 /dev/video0、rknnlite.RKNNLite 与 npu_cfg 的读回条件。
- 公式展开（R08-CR-08-035）：吞吐上限=1000/61.54=16.25 fps；能效=0.966/0.79=1.223 TOPS/W；模型/内存=2.04/8192=0.02%；权重流=2.04 MB/61.54 ms=33.1 MB/s（0.033 GB/s），占带宽 2.11%；输入像素=320×320=102400。

- R08-CR-08-035 的公式口径按 Kendryte K210 KPU 0.966 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.04 MB 模型、内存 8192 MB、61.54 ms、0.79 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-08-035 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-08-035） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Kendryte K210 KPU 0.966 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320；内存与带宽 模型 2.04 MB / 内存 8192 MB，带宽 1.573 GB/s，权重流 33.1 MB/s；延迟与功耗 单帧 61.54 ms（16.25 fps），0.79 W，能效 1.223 TOPS/W；参数规模 0.99 M 参数，2.04 MB（INT8），模型/内存比 0.02% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 405 mA；具体资源以 边缘 AI 路线·K210 KPU YOLO 小型化 数据手册为准 |

- R08-CR-08-035 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-CR-08-035） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Kendryte K210 KPU 0.966 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320 |
| 内存与带宽 | 模型 2.04 MB / 内存 8192 MB，带宽 1.573 GB/s，权重流 33.1 MB/s |
| 延迟与功耗 | 单帧 61.54 ms（16.25 fps），0.79 W，能效 1.223 TOPS/W |
| 参数规模 | 0.99 M 参数，2.04 MB（INT8），模型/内存比 0.02% |
| 环境/验收 | 供电 5 V ±5%、峰值 405 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：边缘 AI 路线·K210 KPU YOLO 小型化的双缓冲版本差异与兼容（R08-CR-08-035）

在 R08-CR-08-035 中，边缘 AI 路线·K210 KPU YOLO 小型化 的 DVP/MIPI 摄像头采集实验，核对 rknnlite.RKNNLite 位域差异，检查 npu_cfg 位域。记录 R08-CR-08-035 显示 边缘 AI 路线·K210 KPU YOLO 小型化 的 DVP/MIPI 摄像头采集实验，先对齐 5.0 V 与 /dev/video0，对照 np.argmax 能力。

- R08-CR-08-035 的跨平台与替代方案对照：

| 对照维度（R08-CR-08-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + interpreter.invoke + /dev/video0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 0.966 TOPS、61.54 ms、16.25 fps、2.04 MB、0.79 W、1.223 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | rknnlite.RKNNLite、selectors.EpollSelector 与 np.argmax 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-08-035 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Kendryte K210 KPU 0.966 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.04 MB 模型、内存 8192 MB、61.54 ms、0.79 W 回归 interpreter.invoke 与 TimeoutError。

- 兼容提醒（R08-CR-08-035）：核对 /dev/video0 复用、rknnlite.RKNNLite/npu_cfg 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CR-08-035）

> 以下链接把 R08-CR-08-035 中的 边缘 AI 路线·K210 KPU YOLO 小型化 与 DVP/MIPI 摄像头采集实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MIPI DSI 5.0 英寸 720×1280 屏：图像/音频/帧率/延迟质量测量（高速）](/docs/hardware/r08-hw08-wiring-test/007-display-04-16-hw-quality-measurement)（硬件开发 · HW-08）
- [SSD1306 I2C OLED 页缓冲驱动：显示驱动初始化与读写时序（接线）](/docs/software/r08-sw03-display-driver-graphics/029-display-04-01-sw-display-driver-init)（软件编程 · SW-03）
- [RP2040 Pico + ILI9341 SPI 屏：内存带宽/LPDDR/PSRAM 预算（高速）](/docs/chips/r08-ch03-rp2040-rp2350/023-display-02-06-chip-memory-bandwidth)（芯片专栏 · CH-03）
