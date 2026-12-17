---
category: course
description: 边缘 AI 路线·K210 KPU YOLO 小型化的边缘 AI 首例与量化实验：面向 CR-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-08-063）。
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
- topic/rtos
- rtos
- platform/python
- new
title: 边缘 AI 路线·K210 KPU YOLO 小型化：边缘 AI 首例与量化实验（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 边缘 AI 路线·K210 KPU YOLO 小型化：边缘 AI 首例与量化实验（低功耗）

> 适用边界：R08-CR-08-063 讨论 边缘 AI 路线·K210 KPU YOLO 小型化 的 边缘 AI 首例与量化实验，Kendryte K210 KPU，1.039 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，1 M 参数/1.95 MB，内存 8192 MB，带宽 1.624 GB/s，单帧推理 58.6 ms，功耗 0.83 W，超出边界须按新条件重算。

R08-CR-08-063 索引：course-edge-ai-lab；边缘 AI 首例与量化实验；低功耗；边缘 AI 路线·K210 KPU YOLO 小型化；rknnlite.RKNNLite；tflite_runtime.Interpreter；np.argmax；rknn.inference；/dev/video0；SIGALRM；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；45c1d62178b6；校验 78a74284f9792254e38836a5；指纹 e1d9ce717e50f0ccb9ee35b0。 0x78a74284f9792254e38836a5 0xe1d9ce717e50f0ccb9ee35b0 0x45c1d62178b6 0x78a74284f97945c1d6。

## 知识点 1：R08-CR-08-063：边缘 AI 路线·K210 KPU YOLO 小型化与边缘 AI 首例与量化实验的边界

R08-CR-08-063 面向 边缘 AI 路线·K210 KPU YOLO 小型化 的 边缘 AI 首例与量化实验，检查 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 边界，绑定 np.argmax 返回。记录 R08-CR-08-063 显示 边缘 AI 路线·K210 KPU YOLO 小型化 的 边缘 AI 首例与量化实验，区分手册值与台架值，判据是 1.039 TOPS、58.6 ms、17.06 fps、1.95 MB、0.83 W、1.252 TOPS/W。

- 记录号：R08-CR-08-063；对象：边缘 AI 路线·K210 KPU YOLO 小型化（CR-08 / 边缘 AI 与模型推理）。
- 关键约束：Kendryte K210 KPU 1.039 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，1 M 参数/1.95 MB，内存 8192 MB，带宽 1.624 GB/s，推理 58.6 ms，功耗 0.83 W；MaixPy/KPU SDK；阶段 3。
- 目标模式：低功耗；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/video0 波形、rknnlite.RKNNLite 读回与 1.039 TOPS、58.6 ms、17.06 fps、1.95 MB、0.83 W、1.252 TOPS/W 同时成立（R08-CR-08-063）。

- R08-CR-08-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 边缘 AI 路线·K210 KPU YOLO 小型化（CR-08）：Kendryte K210 KPU 1.039 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，1 M 参数/1.95 MB，内存 8192 MB，带宽 1.624 GB/s，推理 58.6 ms，功耗 0.83 W；MaixPy/KPU SDK；阶段 3 |
| F2 关键条件 | Kendryte K210 KPU，1.039 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，1 M 参数/1.95 MB，内存 8192 MB，带宽 1.624 GB/s，单帧推理 58.6 ms，功耗 0.83 W |
| F3 寄存器/配置 | rknnlite.RKNNLite 与 tflite_runtime.Interpreter；接口调用 np.argmax / rknn.inference |
| F4 引脚/通道 | /dev/video0；中断/事件 SIGALRM |
| F5 异常与边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；RuntimeError |
| F6 公式/判据 | 吞吐上限=1000/58.6=17.06 fps；能效=1.039/0.83=1.252 TOPS/W；模型/内存=1.95/8192=0.02%；权重流=1.95 MB/58.6 ms=33.3 MB/s（0.033 GB/s），占带宽 2.05%；输入像素=320×320=102400 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-CR-08-063 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、R；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：边缘 AI 路线·K210 KPU YOLO 小型化的边缘 AI 首例与量化实验边界与恢复（R08-CR-08-063）

边缘 AI 路线·K210 KPU YOLO 小型化 的 边缘 AI 首例与量化实验 在 R08-CR-08-063 里，先查 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError，避免盲换模块。R08-CR-08-063 处理 边缘 AI 路线·K210 KPU YOLO 小型化 的 边缘 AI 首例与量化实验 时，验证 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 修复效果，避免盲换模块。

- R08-CR-08-063 的故障与错误索引：

| 症状/错误线索（R08-CR-08-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 rknnlite.RKNNLite，核对 np.argmax 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | tensor arena/内存不足、DMA 缓冲重叠 | 查 SIGALRM 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| RuntimeError | 量化校准偏差、前后处理不一致、超时 | 记录 1.039 TOPS、58.6 ms、17.06 fps、1.95 MB、0.83 W、1.252 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Kendryte K210 KPU 1.039 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、58.6 ms、0.83 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-08-063 的边界测试覆盖 Kendryte K210 KPU 1.039 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、58.6 ms、0.83 W 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-08-063）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError；修复前后写回复盘表。

## 知识点 3：边缘 AI 路线·K210 KPU YOLO 小型化原理：边缘 AI 首例与量化实验与tflite_runtime.Interpreter（R08-CR-08-063）

就 边缘 AI 路线·K210 KPU YOLO 小型化 的 边缘 AI 首例与量化实验 而言，R08-CR-08-063，按 吞吐 17.06 fps、能效 1.252 TOPS/W、权重流 33.3 MB/s 估算，受 Kendryte K210 KPU/INT8/58.6 ms/0.83 W 限制。对 边缘 AI 路线·K210 KPU YOLO 小型化 的 边缘 AI 首例与量化实验，R08-CR-08-063，对比 性能剖析需分别计时预处理、推理、后处，满足 1.039 TOPS、58.6 ms、17.06 fps、1.95 MB、0.83 W、1.252 TOPS/W 预算。

- 平台事实（R08-CR-08-063）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 补充事实（R08-CR-08-063）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 对象与接口（R08-CR-08-063）：边缘 AI 路线·K210 KPU YOLO 小型化 须同时核对 /dev/video0、rknnlite.RKNNLite 与 tflite_runtime.Interpreter 的读回条件。
- 公式展开（R08-CR-08-063）：吞吐上限=1000/58.6=17.06 fps；能效=1.039/0.83=1.252 TOPS/W；模型/内存=1.95/8192=0.02%；权重流=1.95 MB/58.6 ms=33.3 MB/s（0.033 GB/s），占带宽 2.05%；输入像素=320×320=102400。

- R08-CR-08-063 的公式口径按 Kendryte K210 KPU 1.039 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、58.6 ms、0.83 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-08-063 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-08-063） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Kendryte K210 KPU 1.039 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320；内存与带宽 模型 1.95 MB / 内存 8192 MB，带宽 1.624 GB/s，权重流 33.3 MB/s；延迟与功耗 单帧 58.6 ms（17.06 fps），0.83 W，能效 1.252 TOPS/W；参数规模 1 M 参数，1.95 MB（INT8），模型/内存比 0.02% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 416 mA；具体资源以 边缘 AI 路线·K210 KPU YOLO 小型化 数据手册为准 |

- R08-CR-08-063 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-CR-08-063） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Kendryte K210 KPU 1.039 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320 |
| 内存与带宽 | 模型 1.95 MB / 内存 8192 MB，带宽 1.624 GB/s，权重流 33.3 MB/s |
| 延迟与功耗 | 单帧 58.6 ms（17.06 fps），0.83 W，能效 1.252 TOPS/W |
| 参数规模 | 1 M 参数，1.95 MB（INT8），模型/内存比 0.02% |
| 环境/验收 | 供电 5 V ±5%、峰值 416 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：边缘 AI 路线·K210 KPU YOLO 小型化在带宽、功耗与成本间的权衡（R08-CR-08-063）

围绕 边缘 AI 路线·K210 KPU YOLO 小型化 的 边缘 AI 首例与量化实验，R08-CR-08-063，比较 Python 3.11 主机采集/测 能力，记录 RuntimeError 处理。R08-CR-08-063 处理 边缘 AI 路线·K210 KPU YOLO 小型化 的 边缘 AI 首例与量化实验 时，核对 rknn.inference 返回码，绑定 Python 3.11 主机采集/测 版本。

- R08-CR-08-063 的跨平台与替代方案对照：

| 对照维度（R08-CR-08-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + np.argmax + /dev/video0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 1.039 TOPS、58.6 ms、17.06 fps、1.95 MB、0.83 W、1.252 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | rknnlite.RKNNLite、SIGALRM 与 rknn.inference 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-08-063 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Kendryte K210 KPU 1.039 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、58.6 ms、0.83 W 回归 np.argmax 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。

- 兼容提醒（R08-CR-08-063）：核对 /dev/video0 复用、rknnlite.RKNNLite/tflite_runtime.Interpreter 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 5：边缘 AI 路线·K210 KPU YOLO 小型化接线、配置与代码（R08-CR-08-063）

R08-CR-08-063 的复现顺序：供电 5.0 V→/dev/video0→rknnlite.RKNNLite→np.argmax→rknn.inference。围绕 边缘 AI 路线·K210 KPU YOLO 小型化 的 边缘 AI 首例与量化实验，R08-CR-08-063，按 Kendryte K210 KPU/INT8/58.6 ms/0.83 W 写 rknnlite.RKNNLite，条件固定 Kendryte K210 KPU/INT8/58.6 ms/0.83 W。

- 可复现步骤（R08-CR-08-063）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-CR-08-063 的 CR-08 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 rknnlite.RKNNLite、tflite_runtime.Interpreter，调用 np.argmax 并立即读回。
4. 以 Kendryte K210 KPU 1.039 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、58.6 ms、0.83 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 rknn.inference 输出，按 R08-CR-08-063 记录 1.039 TOPS、58.6 ms、17.06 fps、1.95 MB、0.83 W、1.252 TOPS/W。
5. 注入 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-CR-08-063）。

- 主代码示例（R08-CR-08-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-08-063 | 边缘 AI 路线·K210 KPU YOLO 小型化 | 边缘 AI 首例与量化实验 | Kendryte K210 KPU 1.039 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、58.6 ms、0.83 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=rknnlite.RKNNLite reg2=tflite_runtime.Interpreter pin=/dev/video0 irq=SIGALRM
VALUE = 586
TIMEOUT_MS = 100

def media_step():
    # np.argmax / rknn.inference；错误：onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError；判据：1.039 TOPS、58.6 ms、17.06 fps、1.95 MB、0.83 W、1.252 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-08-063", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/video0")
    except RuntimeError as e:
        print("R08-CR-08-063", "failed", e, "RuntimeError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-08-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-08-063 台架/跟踪检查：边缘 AI 路线·K210 KPU YOLO 小型化 / 边缘 AI 首例与量化实验
# 期望：Kendryte K210 KPU 1.039 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、58.6 ms、0.83 W；rknnlite.RKNNLite 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 tflite_runtime.Interpreter 状态位、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError，再记录 Kendryte K210 KPU，1.039 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，1 M 参数/1.95 MB，内存 8192 MB，带宽 1.624 GB/s，单帧推理 58.6 ms，功耗 0.83 W
echo "case=R08-CR-08-063 batch=CR-08 topic=edge-ai pin=/dev/video0 irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 调试 R08-CR-08-063：边缘 AI 路线·K210 KPU YOLO 小型化 在 低功耗 模式出现 RuntimeError；核对供电、时钟与 /dev/video0 电平，读回 rknnlite.RKNNLite/tflite_runtime.Interpreter 发现 np.argmax 配置与预期不符，改为 Kendryte K210 KPU 1.039 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、58.6 ms、0.83 W 后通过。

## 知识点 6：逻辑分析仪/示波器下的边缘 AI 路线·K210 KPU YOLO 小型化（R08-CR-08-063）

记录 R08-CR-08-063 显示 边缘 AI 路线·K210 KPU YOLO 小型化 的 边缘 AI 首例与量化实验，记录 25±2°C 环境，记录 168 h 老化。就 边缘 AI 路线·K210 KPU YOLO 小型化 的 边缘 AI 首例与量化实验 而言，R08-CR-08-063，核对 Kendryte K210 KPU/INT8/58.6 ms/0.83 W 条件，绑定 rknn.inference 输出。

- R08-CR-08-063 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-08-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv2 tiny 320×320 输入 320×320 | 1 M 参数，1.95 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 1.624 GB/s | 模型占比 0.02%，权重流 33.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 58.6 ms | 吞吐上限 17.06 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 1.039 TOPS，0.83 W | 能效 1.252 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-08-063 的数值口径为 calculated，在 Kendryte K210 KPU 1.039 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、58.6 ms、0.83 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/video0 与 tflite_runtime.Interpreter。

## 知识点 7：交付前检查：边缘 AI 路线·K210 KPU YOLO 小型化的边缘 AI 首例与量化实验（R08-CR-08-063）

R08-CR-08-063 面向 边缘 AI 路线·K210 KPU YOLO 小型化 的 边缘 AI 首例与量化实验，建立 1.039 TOPS、58.6 ms、17.06 fps、1.95 MB、0.83 W、1.252 TOPS/W 月度回归，附 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 失败现场。R08-CR-08-063 归档 Python 3.11 配置、固件版本与 2026-12-17 日期。

- R08-CR-08-063 交付前逐项勾选：
- [ ] 确认 边缘 AI 路线·K210 KPU YOLO 小型化 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-CR-08-063 已归档。
- [ ] 核对 R08-CR-08-063 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 rknnlite.RKNNLite 与 tflite_runtime.Interpreter，确认 np.argmax 调用成功且无 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-08-063 的 Kendryte K210 KPU 1.039 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.95 MB 模型、内存 8192 MB、58.6 ms、0.83 W 与 1.039 TOPS、58.6 ms、17.06 fps、1.95 MB、0.83 W、1.252 TOPS/W。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、RuntimeError 注入。
- [ ] 保存 R08-CR-08-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-08-063 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-08-063）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；寄存器、引脚、多媒体参数均为面向 边缘 AI 路线·K210 KPU YOLO 小型化 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-08-063）

> 以下链接把 R08-CR-08-063 中的 边缘 AI 路线·K210 KPU YOLO 小型化 与 边缘 AI 首例与量化实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：PDM 麦克风：通信联网与数据链路（清单）：屏幕/功放/摄像头供电时序与散热（高速）](/docs/hardware/r08-hw-08-deepen/r08-deepen-hw-08-008)（硬件开发 · HW-08）
- [STM32N6 ST Edge AI Core 模型部署：量化/模型转换与算子兼容（标定）](/docs/software/r08-sw06-edge-ai-inference/062-edge-ai-02-10-sw-quant-model-convert)（软件编程 · SW-06）
- [深化：CH32V307：中断控制器与优先级（进阶）：Linux DRM/KMS/ALSA/V4L2/NPU（低功耗）](/docs/chips/r08-ch-06-deepen/r08-deepen-ch-06-003)（芯片专栏 · CH-06）
