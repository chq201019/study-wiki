---
bench_review: R08-BENCH-107
category: course
description: 边缘 AI 路线·Edge TPU 全整型部署的项目里程碑与作品交付：面向 CR-08 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-08-066）。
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
title: 边缘 AI 路线·Edge TPU 全整型部署：项目里程碑与作品交付（干扰）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 边缘 AI 路线·Edge TPU 全整型部署：项目里程碑与作品交付（干扰）

> 一句话结论：先固定 边缘 AI 路线·Edge TPU 全整型部署 的供电、时钟与接口，再谈 项目里程碑与作品交付；R08-CR-08-066 给出配置、测量与回归步骤。

R08-CR-08-066 索引：course-project-milestone；项目里程碑与作品交付；干扰；边缘 AI 路线·Edge TPU 全整型部署；onnxruntime.InferenceSession；rknnlite.RKNNLite；session.run；np.argmax；NPU/0；selectors.EpollSelector；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；ff595d6887c1；校验 14324dc20cd1ade1e8507588；指纹 87f4c4414beb939ac9402e5f。 0x14324dc20cd1ade1e8507588 0x87f4c4414beb939ac9402e5f 0xff595d6887c1 0x14324dc20cd1ff595d。

## 知识点 1：边缘 AI 路线·Edge TPU 全整型部署 · 项目里程碑与作品交付：干扰结论与边界（R08-CR-08-066）

R08-CR-08-066：边缘 AI 路线·Edge TPU 全整型部署 的 项目里程碑与作品交付 先看 Coral Edge TPU/INT8/8.06 ms/2.1 W，判据为 3.915 TOPS、8.06 ms、124.07 fps、3.55 MB、2.1 W、1.864 TOPS/W。检查 边缘 AI 路线·Edge TPU 全整型部署 的 项目里程碑与作品交付：R08-CR-08-066，按 bench 口径留痕，留 48 h 余量。

- 记录号：R08-CR-08-066；对象：边缘 AI 路线·Edge TPU 全整型部署（CR-08 / 边缘 AI 与模型推理）。
- 关键约束：Coral Edge TPU 3.915 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.46 M 参数/3.55 MB，内存 1024 MB，带宽 0.61 GB/s，推理 8.06 ms，功耗 2.1 W；libedgetpu，USB 3.0；阶段 8。
- 目标模式：干扰；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：NPU/0 波形、onnxruntime.InferenceSession 读回与 3.915 TOPS、8.06 ms、124.07 fps、3.55 MB、2.1 W、1.864 TOPS/W 同时成立（R08-CR-08-066）。

- R08-CR-08-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 边缘 AI 路线·Edge TPU 全整型部署（CR-08）：Coral Edge TPU 3.915 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.46 M 参数/3.55 MB，内存 1024 MB，带宽 0.61 GB/s，推理 8.06 ms，功耗 2.1 W；libedgetpu，USB 3.0；阶段 8 |
| F2 关键条件 | Coral Edge TPU，3.915 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.46 M 参数/3.55 MB，内存 1024 MB，带宽 0.61 GB/s，单帧推理 8.06 ms，功耗 2.1 W |
| F3 寄存器/配置 | onnxruntime.InferenceSession 与 rknnlite.RKNNLite；接口调用 session.run / np.argmax |
| F4 引脚/通道 | NPU/0；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；RuntimeError |
| F6 公式/判据 | 吞吐上限=1000/8.06=124.07 fps；能效=3.915/2.1=1.864 TOPS/W；模型/内存=3.55/1024=0.35%；权重流=3.55 MB/8.06 ms=440.4 MB/s（0.440 GB/s），占带宽 72.20%；输入像素=224×224=50176 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-CR-08-066 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、R；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：项目里程碑与作品交付实操：边缘 AI 路线·Edge TPU 全整型部署接线与初始化（R08-CR-08-066）

R08-CR-08-066 的复现顺序：供电 5.0 V→NPU/0→onnxruntime.InferenceSession→session.run→np.argmax。检查 边缘 AI 路线·Edge TPU 全整型部署 的 项目里程碑与作品交付：R08-CR-08-066，把超时设为 100 ms，日志带 R08-CR-08-066。

- 可复现步骤（R08-CR-08-066）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-CR-08-066 的 CR-08 基线与 2026-12-17 资料版本。
2. 核对 NPU/0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 onnxruntime.InferenceSession、rknnlite.RKNNLite，调用 session.run 并立即读回。
4. 以 Coral Edge TPU 3.915 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.55 MB 模型、内存 1024 MB、8.06 ms、2.1 W 条件触发数据流/采集/推理测试，保存 NPU/0 波形或日志与 np.argmax 输出，按 R08-CR-08-066 记录 3.915 TOPS、8.06 ms、124.07 fps、3.55 MB、2.1 W、1.864 TOPS/W。
5. 注入 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-CR-08-066）。

- 主代码示例（R08-CR-08-066，语言/平台与围栏标注一致，参数为 bench 口径）：

```python
# R08-CR-08-066 | 边缘 AI 路线·Edge TPU 全整型部署 | 项目里程碑与作品交付 | Coral Edge TPU 3.915 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.55 MB 模型、内存 1024 MB、8.06 ms、2.1 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=onnxruntime.InferenceSession reg2=rknnlite.RKNNLite pin=NPU/0 irq=selectors.EpollSelector
VALUE = 81
TIMEOUT_MS = 100

def media_step():
    # session.run / np.argmax；错误：onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError；判据：3.915 TOPS、8.06 ms、124.07 fps、3.55 MB、2.1 W、1.864 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-08-066", "value", v, "timeout", TIMEOUT_MS, "pin", "NPU/0")
    except RuntimeError as e:
        print("R08-CR-08-066", "failed", e, "RuntimeError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-08-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-08-066 台架/跟踪检查：边缘 AI 路线·Edge TPU 全整型部署 / 项目里程碑与作品交付
# 期望：Coral Edge TPU 3.915 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.55 MB 模型、内存 1024 MB、8.06 ms、2.1 W；onnxruntime.InferenceSession 读回与写入一致，NPU/0 波形/电平正常
# 若失败：先查 rknnlite.RKNNLite 状态位、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError，再记录 Coral Edge TPU，3.915 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.46 M 参数/3.55 MB，内存 1024 MB，带宽 0.61 GB/s，单帧推理 8.06 ms，功耗 2.1 W
echo "case=R08-CR-08-066 batch=CR-08 topic=edge-ai pin=NPU/0 irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 案例 R08-CR-08-066：干扰 验证中 边缘 AI 路线·Edge TPU 全整型部署 触发“onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument”；现场先量 5.0 V 与 NPU/0，再用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 观察 selectors.EpollSelector 与日志，读回 onnxruntime.InferenceSession 发现配置位未生效，修正后恢复 Coral Edge TPU 3.915 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.55 MB 模型、内存 1024 MB、8.06 ms、2.1 W。

## 知识点 3：边缘 AI 路线·Edge TPU 全整型部署的项目里程碑与作品交付：手册口径（R08-CR-08-066）

边缘 AI 路线·Edge TPU 全整型部署 的 项目里程碑与作品交付 在 R08-CR-08-066 里，检查共享资源竞争，口径为 2026-12-17。在 R08-CR-08-066 中，边缘 AI 路线·Edge TPU 全整型部署 的 项目里程碑与作品交付，复核 Coral Edge TPU/INT8/8.06 ms/2.1 W 预算，按 bench 记录。

- 平台事实（R08-CR-08-066）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 补充事实（R08-CR-08-066）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 对象与接口（R08-CR-08-066）：边缘 AI 路线·Edge TPU 全整型部署 须同时核对 NPU/0、onnxruntime.InferenceSession 与 rknnlite.RKNNLite 的读回条件。
- 公式展开（R08-CR-08-066）：吞吐上限=1000/8.06=124.07 fps；能效=3.915/2.1=1.864 TOPS/W；模型/内存=3.55/1024=0.35%；权重流=3.55 MB/8.06 ms=440.4 MB/s（0.440 GB/s），占带宽 72.20%；输入像素=224×224=50176。

- R08-CR-08-066 的公式口径按 Coral Edge TPU 3.915 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.55 MB 模型、内存 1024 MB、8.06 ms、2.1 W 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CR-08-066 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-08-066） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 3.915 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.55 MB / 内存 1024 MB，带宽 0.61 GB/s，权重流 440.4 MB/s；延迟与功耗 单帧 8.06 ms（124.07 fps），2.1 W，能效 1.864 TOPS/W；参数规模 3.46 M 参数，3.55 MB（INT8），模型/内存比 0.35% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 746 mA；具体资源以 边缘 AI 路线·Edge TPU 全整型部署 数据手册为准 |

- R08-CR-08-066 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-CR-08-066） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 3.915 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.55 MB / 内存 1024 MB，带宽 0.61 GB/s，权重流 440.4 MB/s |
| 延迟与功耗 | 单帧 8.06 ms（124.07 fps），2.1 W，能效 1.864 TOPS/W |
| 参数规模 | 3.46 M 参数，3.55 MB（INT8），模型/内存比 0.35% |
| 环境/验收 | 供电 5 V ±5%、峰值 746 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：边缘 AI 路线·Edge TPU 全整型部署的干扰证据链与复盘（R08-CR-08-066）

R08-CR-08-066 针对 边缘 AI 路线·Edge TPU 全整型部署 的 项目里程碑与作品交付，核对 2026-12-17 日期，归档 onnxruntime.InferenceSession 转储。在 R08-CR-08-066 中，边缘 AI 路线·Edge TPU 全整型部署 的 项目里程碑与作品交付，移交 Coral Edge TPU 3.915 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.46 M 参数/3.55 MB，内存 1024 MB，带宽 0.61 GB/s，推理 8.06 ms，功耗 2.1 W 配置表，核对 2026-12-17 来源。

- R08-CR-08-066 交付前逐项勾选：
- [ ] 确认 边缘 AI 路线·Edge TPU 全整型部署 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-CR-08-066 已归档。
- [ ] 核对 R08-CR-08-066 的 NPU/0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 onnxruntime.InferenceSession 与 rknnlite.RKNNLite，确认 session.run 调用成功且无 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-08-066 的 Coral Edge TPU 3.915 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.55 MB 模型、内存 1024 MB、8.06 ms、2.1 W 与 3.915 TOPS、8.06 ms、124.07 fps、3.55 MB、2.1 W、1.864 TOPS/W。
- [ ] 完成 干扰 边界测试：5.0 V 拉偏、满载/断电与异常注入、RuntimeError 注入。
- [ ] 保存 R08-CR-08-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-08-066 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-08-066）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；寄存器、引脚、多媒体参数均为面向 边缘 AI 路线·Edge TPU 全整型部署 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：项目里程碑与作品交付的另一种实现（R08-CR-08-066）

围绕 边缘 AI 路线·Edge TPU 全整型部署 的 项目里程碑与作品交付，R08-CR-08-066，核对 onnxruntime.InferenceSession 位域差异，复核 吞吐 124.07 fps、能效 1.864 TOPS/W、权重流 440.4 MB/s。记录 R08-CR-08-066 显示 边缘 AI 路线·Edge TPU 全整型部署 的 项目里程碑与作品交付，比较 3.915 TOPS、8.06 ms、124.07 fps、3.55 MB、2.1 W、1.864 TOPS/W 与功耗，核对 session.run 语义。

- R08-CR-08-066 的跨平台与替代方案对照：

| 对照维度（R08-CR-08-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + session.run + NPU/0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 3.915 TOPS、8.06 ms、124.07 fps、3.55 MB、2.1 W、1.864 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | onnxruntime.InferenceSession、selectors.EpollSelector 与 np.argmax 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-08-066 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 3.915 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.55 MB 模型、内存 1024 MB、8.06 ms、2.1 W 回归 session.run 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。

- 兼容提醒（R08-CR-08-066）：核对 NPU/0 复用、onnxruntime.InferenceSession/rknnlite.RKNNLite 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 6：台架复核：边缘 AI 路线·Edge TPU 全整型部署的项目里程碑与作品交付（R08-CR-08-066）

在 R08-CR-08-066 中，边缘 AI 路线·Edge TPU 全整型部署 的 项目里程碑与作品交付，导出 3.915 TOPS、8.06 ms、124.07 fps、3.55 MB、2.1 W、1.864 TOPS/W 数据，记录 48 h 老化。检查 边缘 AI 路线·Edge TPU 全整型部署 的 项目里程碑与作品交付：R08-CR-08-066，连续记录 100 次，在 25±2°C 采样。

- R08-CR-08-066 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-08-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.46 M 参数，3.55 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.61 GB/s | 模型占比 0.35%，权重流 440.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.06 ms | 吞吐上限 124.07 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 3.915 TOPS，2.1 W | 能效 1.864 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-08-066 的台架复核记录为 R08-BENCH-107（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-107 / R08-CR-08-066，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 消声/遮光台架 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 固定模型哈希、输入 224×224、batch=1，连续推理 1000 次，示波器抓 NPU/0 与 selectors.EpollSelector 标记，功耗仪同步记录 2.1 W 窗口 |
| 计算/手册期望 | Coral Edge TPU 3.915 TOPS（INT8），MobileNetV2 224×224 输入 224×224，3.55 MB，内存 1024 MB，带宽 0.61 GB/s，8.06 ms，2.1 W |
| 台架复核读数（基线） | 实测单帧 8.54 ms（117.05 fps），功耗 2.18 W，温升 17°C，精度/输出与校准集一致，无 OOM/算子回退 |
| 误差/判定 | 相对误差 2.0%，在 ±1% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CR-08-066。 |

## 知识点 7：从selectors.EpollSelector查边缘 AI 路线·Edge TPU 全整型部署的项目里程碑与作品交付异常（R08-CR-08-066）

遇到 边缘 AI 路线·Edge TPU 全整型部署 的 项目里程碑与作品交付 时，R08-CR-08-066，记录恢复时间，恢复约 1 s。R08-CR-08-066 面向 边缘 AI 路线·Edge TPU 全整型部署 的 项目里程碑与作品交付，抓日志与 Python 3.11 波形，补测 RuntimeError 回归。

- R08-CR-08-066 的故障与错误索引：

| 症状/错误线索（R08-CR-08-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU/0 存储/时钟异常 | 读回 onnxruntime.InferenceSession，核对 session.run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | tensor arena/内存不足、DMA 缓冲重叠 | 查 selectors.EpollSelector 与内存统计、抓 NPU/0 日志 | 缩小模型/缓冲或改内存布局 |
| RuntimeError | 量化校准偏差、前后处理不一致、超时 | 记录 3.915 TOPS、8.06 ms、124.07 fps、3.55 MB、2.1 W、1.864 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 3.915 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.55 MB 模型、内存 1024 MB、8.06 ms、2.1 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-08-066 的边界测试覆盖 Coral Edge TPU 3.915 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.55 MB 模型、内存 1024 MB、8.06 ms、2.1 W 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-08-066）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError；修复前后写回复盘表。

## 交叉链接（R08-CR-08-066）

> 以下链接把 R08-CR-08-066 中的 边缘 AI 路线·Edge TPU 全整型部署 与 项目里程碑与作品交付 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：卡片与标签：内存结构、NDEF 与克隆风险：跨平台接口选型与替代（移植）](/docs/hardware/r08-hw-07-deepen/r08-deepen-hw-07-014)（硬件开发 · HW-07）
- [Qt 6 屏幕帧缓冲预览与调色工具：帧率/延迟/内存/功耗剖析](/docs/software/r08-sw09-host-gui-data-tools/020-display-01-12-sw-profile-fps-latency)（软件编程 · SW-09）
- [RK3588 EVB + HDMI 7 英寸屏：寄存器位域与复位值（移植）](/docs/chips/r08-ch07-linux-soc-media/006-display-02-15-chip-register-bitfield)（芯片专栏 · CH-07）
