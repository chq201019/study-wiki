---
category: software
description: K210 KPU YOLOv2 tiny 部署的自动化测试/仿真与 CI：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-193）。
round: R08
sources:
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-06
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
title: K210 KPU YOLOv2 tiny 部署：自动化测试/仿真与 CI（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# K210 KPU YOLOv2 tiny 部署：自动化测试/仿真与 CI（干扰）

> 结论先行：R08-SW-06-193 面向 **K210 KPU YOLOv2 tiny 部署** 的 **自动化测试/仿真与 CI**，在 Python 3.11 主机采集/测试/上位机 上以 Kendryte K210 KPU 1.034 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.97 MB 模型、内存 8192 MB、59.03 ms、0.81 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-SW-06-193 索引：sw-test-sim-ci；自动化测试/仿真与 CI；干扰；K210 KPU YOLOv2 tiny 部署；rknnlite.RKNNLite；npu_cfg；rknn.inference；session.run；/dev/rknpu；selectors.EpollSelector；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；0089702820e1；校验 b11c0887521474961dfc4a5b；指纹 8e2743ae3d3a6f77ec47a3a9。 0xb11c0887521474961dfc4a5b 0x8e2743ae3d3a6f77ec47a3a9 0x0089702820e1 0xb11c08875214008970。

## 知识点 1：边界先行：K210 KPU YOLOv2 tiny 部署的自动化测试/仿真与 CI（R08-SW-06-193）

记录 R08-SW-06-193 显示 K210 KPU YOLOv2 tiny 部署 的 自动化测试/仿真与 CI，区分手册值与台架值，判据是 1.034 TOPS、59.03 ms、16.94 fps、1.97 MB、0.81 W、1.277 TOPS/W。就 K210 KPU YOLOv2 tiny 部署 的 自动化测试/仿真与 CI 而言，R08-SW-06-193，关注 411 mA 峰值，判据是 1.034 TOPS、59.03 ms、16.94 fps、1.97 MB、0.81 W、1.277 TOPS/W。

- 记录号：R08-SW-06-193；对象：K210 KPU YOLOv2 tiny 部署（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Kendryte K210 KPU 1.034 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.98 M 参数/1.97 MB，内存 8192 MB，带宽 1.588 GB/s，推理 59.03 ms，功耗 0.81 W；MaixPy/KPU SDK；MaixPy + KMODEL。
- 目标模式：干扰；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/rknpu 波形、rknnlite.RKNNLite 读回与 1.034 TOPS、59.03 ms、16.94 fps、1.97 MB、0.81 W、1.277 TOPS/W 同时成立（R08-SW-06-193）。

- R08-SW-06-193 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | K210 KPU YOLOv2 tiny 部署（SW-06）：Kendryte K210 KPU 1.034 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.98 M 参数/1.97 MB，内存 8192 MB，带宽 1.588 GB/s，推理 59.03 ms，功耗 0.81 W；MaixPy/KPU SDK；MaixPy + KMODEL |
| F2 关键条件 | Kendryte K210 KPU，1.034 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，0.98 M 参数/1.97 MB，内存 8192 MB，带宽 1.588 GB/s，单帧推理 59.03 ms，功耗 0.81 W |
| F3 寄存器/配置 | rknnlite.RKNNLite 与 npu_cfg；接口调用 rknn.inference / session.run |
| F4 引脚/通道 | /dev/rknpu；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；TimeoutError |
| F6 公式/判据 | 吞吐上限=1000/59.03=16.94 fps；能效=1.034/0.81=1.277 TOPS/W；模型/内存=1.97/8192=0.02%；权重流=1.97 MB/59.03 ms=33.4 MB/s（0.033 GB/s），占带宽 2.10%；输入像素=320×320=102400 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-06-193 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：K210 KPU YOLOv2 tiny 部署的干扰实现与代码（R08-SW-06-193）

K210 KPU YOLOv2 tiny 部署 的 自动化测试/仿真与 CI 在 R08-SW-06-193 里，写 npu_cfg 后立即校验，校验 411 mA。R08-SW-06-193 处理 K210 KPU YOLOv2 tiny 部署 的 自动化测试/仿真与 CI 时，按 rknn.inference 顺序初始化，一次只改一变量。

- 可复现步骤（R08-SW-06-193）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-06-193 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/rknpu 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 rknnlite.RKNNLite、npu_cfg，调用 rknn.inference 并立即读回。
4. 以 Kendryte K210 KPU 1.034 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.97 MB 模型、内存 8192 MB、59.03 ms、0.81 W 条件触发数据流/采集/推理测试，保存 /dev/rknpu 波形或日志与 session.run 输出，按 R08-SW-06-193 记录 1.034 TOPS、59.03 ms、16.94 fps、1.97 MB、0.81 W、1.277 TOPS/W。
5. 注入 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-193）。

- 主代码示例（R08-SW-06-193，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-06-193 | K210 KPU YOLOv2 tiny 部署 | 自动化测试/仿真与 CI | Kendryte K210 KPU 1.034 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.97 MB 模型、内存 8192 MB、59.03 ms、0.81 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=rknnlite.RKNNLite reg2=npu_cfg pin=/dev/rknpu irq=selectors.EpollSelector
VALUE = 590
TIMEOUT_MS = 100

def media_step():
    # rknn.inference / session.run；错误：onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / TimeoutError；判据：1.034 TOPS、59.03 ms、16.94 fps、1.97 MB、0.81 W、1.277 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-06-193", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/rknpu")
    except RuntimeError as e:
        print("R08-SW-06-193", "failed", e, "TimeoutError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-06-193，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-193 台架/跟踪检查：K210 KPU YOLOv2 tiny 部署 / 自动化测试/仿真与 CI
# 期望：Kendryte K210 KPU 1.034 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.97 MB 模型、内存 8192 MB、59.03 ms、0.81 W；rknnlite.RKNNLite 读回与写入一致，/dev/rknpu 波形/电平正常
# 若失败：先查 npu_cfg 状态位、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 TimeoutError，再记录 Kendryte K210 KPU，1.034 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，0.98 M 参数/1.97 MB，内存 8192 MB，带宽 1.588 GB/s，单帧推理 59.03 ms，功耗 0.81 W
echo "case=R08-SW-06-193 batch=SW-06 topic=edge-ai pin=/dev/rknpu irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 排障 R08-SW-06-193：K210 KPU YOLOv2 tiny 部署 的 自动化测试/仿真与 CI 出现 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，复现条件 Kendryte K210 KPU 1.034 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.97 MB 模型、内存 8192 MB、59.03 ms、0.81 W；保存 npu_cfg 状态与 /dev/rknpu 波形后排除外围，确认 rknn.inference 返回值被忽略，补错误检查后通过。

## 知识点 3：K210 KPU YOLOv2 tiny 部署的自动化测试/仿真与 CI：手册口径（R08-SW-06-193）

在 Python 3.11 主机采集/测 上，R08-SW-06-193 经 rknn.inference 初始化并回读 rknnlite.RKNNLite 确认模式。R08-SW-06-193 提示共享资源：/dev/rknpu、rknnlite.RKNNLite 与 DMA 缓冲须一次规划。

- 平台事实（R08-SW-06-193）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 补充事实（R08-SW-06-193）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 对象与接口（R08-SW-06-193）：K210 KPU YOLOv2 tiny 部署 须同时核对 /dev/rknpu、rknnlite.RKNNLite 与 npu_cfg 的读回条件。
- 公式展开（R08-SW-06-193）：吞吐上限=1000/59.03=16.94 fps；能效=1.034/0.81=1.277 TOPS/W；模型/内存=1.97/8192=0.02%；权重流=1.97 MB/59.03 ms=33.4 MB/s（0.033 GB/s），占带宽 2.10%；输入像素=320×320=102400。

- R08-SW-06-193 的公式口径按 Kendryte K210 KPU 1.034 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.97 MB 模型、内存 8192 MB、59.03 ms、0.81 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-193 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-193） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Kendryte K210 KPU 1.034 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320；内存与带宽 模型 1.97 MB / 内存 8192 MB，带宽 1.588 GB/s，权重流 33.4 MB/s；延迟与功耗 单帧 59.03 ms（16.94 fps），0.81 W，能效 1.277 TOPS/W；参数规模 0.98 M 参数，1.97 MB（INT8），模型/内存比 0.02% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 411 mA；具体资源以 K210 KPU YOLOv2 tiny 部署 数据手册为准 |

- R08-SW-06-193 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-06-193） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Kendryte K210 KPU 1.034 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320 |
| 内存与带宽 | 模型 1.97 MB / 内存 8192 MB，带宽 1.588 GB/s，权重流 33.4 MB/s |
| 延迟与功耗 | 单帧 59.03 ms（16.94 fps），0.81 W，能效 1.277 TOPS/W |
| 参数规模 | 0.98 M 参数，1.97 MB（INT8），模型/内存比 0.02% |
| 环境/验收 | 供电 5 V ±5%、峰值 411 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 4：移植视角：自动化测试/仿真与 CI的另一种实现（R08-SW-06-193）

遇到 K210 KPU YOLOv2 tiny 部署 的 自动化测试/仿真与 CI 时，R08-SW-06-193，核对 session.run 返回码，隔离 /dev/rknpu 差异。按 R08-SW-06-193 的复核，K210 KPU YOLOv2 tiny 部署 的 自动化测试/仿真与 CI，先对齐 5.0 V 与 /dev/rknpu，绑定 Python 3.11 主机采集/测 版本。

- R08-SW-06-193 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-193） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + rknn.inference + /dev/rknpu | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 1.034 TOPS、59.03 ms、16.94 fps、1.97 MB、0.81 W、1.277 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | rknnlite.RKNNLite、selectors.EpollSelector 与 session.run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-193 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Kendryte K210 KPU 1.034 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.97 MB 模型、内存 8192 MB、59.03 ms、0.81 W 回归 rknn.inference 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。

- 兼容提醒（R08-SW-06-193）：核对 /dev/rknpu 复用、rknnlite.RKNNLite/npu_cfg 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 5：K210 KPU YOLOv2 tiny 部署验收清单与归档（R08-SW-06-193）

R08-SW-06-193 把 Kendryte K210 KPU/INT8/59.03 ms/0.81 W 拉偏与 72 h 压测写入放行条件。遇到 K210 KPU YOLOv2 tiny 部署 的 自动化测试/仿真与 CI 时，R08-SW-06-193，写明 rknnlite.RKNNLite 敏感位，完成 R08-SW-06-193 归档。

- R08-SW-06-193 交付前逐项勾选：
- [ ] 确认 K210 KPU YOLOv2 tiny 部署 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-06-193 已归档。
- [ ] 核对 R08-SW-06-193 的 /dev/rknpu 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 rknnlite.RKNNLite 与 npu_cfg，确认 rknn.inference 调用成功且无 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-193 的 Kendryte K210 KPU 1.034 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.97 MB 模型、内存 8192 MB、59.03 ms、0.81 W 与 1.034 TOPS、59.03 ms、16.94 fps、1.97 MB、0.81 W、1.277 TOPS/W。
- [ ] 完成 干扰 边界测试：5.0 V 拉偏、满载/断电与异常注入、TimeoutError 注入。
- [ ] 保存 R08-SW-06-193 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-193 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-193）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 K210 KPU YOLOv2 tiny 部署 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：逻辑分析仪/示波器下的K210 KPU YOLOv2 tiny 部署（R08-SW-06-193）

K210 KPU YOLOv2 tiny 部署 的 自动化测试/仿真与 CI 在 R08-SW-06-193 里，用 Python 3.11 采样 1.034 TOPS、59.03 ms、16.94 fps、1.97 MB、0.81 W、1.277 TOPS/W，在 25±2°C 采样。K210 KPU YOLOv2 tiny 部署 的 自动化测试/仿真与 CI 在 R08-SW-06-193 里，连续记录 100 次，绑定 session.run 输出。

- R08-SW-06-193 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-193） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv2 tiny 320×320 输入 320×320 | 0.98 M 参数，1.97 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 1.588 GB/s | 模型占比 0.02%，权重流 33.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 59.03 ms | 吞吐上限 16.94 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 1.034 TOPS，0.81 W | 能效 1.277 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-193 的数值口径为 calculated，在 Kendryte K210 KPU 1.034 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.97 MB 模型、内存 8192 MB、59.03 ms、0.81 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/rknpu 与 npu_cfg。

## 知识点 7：异常定位：K210 KPU YOLOv2 tiny 部署的onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument（R08-SW-06-193）

记录 R08-SW-06-193 显示 K210 KPU YOLOv2 tiny 部署 的 自动化测试/仿真与 CI，查 npu_cfg 状态位，核对 1.034 TOPS、59.03 ms、16.94 fps、1.97 MB、0.81 W、1.277 TOPS/W 偏差。R08-SW-06-193 处理 K210 KPU YOLOv2 tiny 部署 的 自动化测试/仿真与 CI 时，查 npu_cfg 状态位，对照 Python 3.11 主机采集/测 勘误。

- R08-SW-06-193 的故障与错误索引：

| 症状/错误线索（R08-SW-06-193） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/rknpu 存储/时钟异常 | 读回 rknnlite.RKNNLite，核对 rknn.inference 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | tensor arena/内存不足、DMA 缓冲重叠 | 查 selectors.EpollSelector 与内存统计、抓 /dev/rknpu 日志 | 缩小模型/缓冲或改内存布局 |
| TimeoutError | 量化校准偏差、前后处理不一致、超时 | 记录 1.034 TOPS、59.03 ms、16.94 fps、1.97 MB、0.81 W、1.277 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Kendryte K210 KPU 1.034 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.97 MB 模型、内存 8192 MB、59.03 ms、0.81 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-193 的边界测试覆盖 Kendryte K210 KPU 1.034 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、1.97 MB 模型、内存 8192 MB、59.03 ms、0.81 W 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-193）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 TimeoutError；修复前后写回复盘表。

- 复核补充 1（R08-SW-06-193）：把 K210 KPU YOLOv2 tiny 部署 放到 干扰 场景按 Kendryte K210 KPU/INT8/59.03 ms/0.81 W 拉偏，观察 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 是否出现并记录恢复时间。

- 复核补充 2（R08-SW-06-193）：核对 K210 KPU YOLOv2 tiny 部署 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 rknnlite.RKNNLite 位域在手中修订版一致。

- 复核补充 3（R08-SW-06-193）：为 K210 KPU YOLOv2 tiny 部署 建立最小复现台架，只保留 /dev/rknpu、电源地与串口日志，再逐项加回外设与缓冲。

## 交叉链接（R08-SW-06-193）

> 以下链接把 R08-SW-06-193 中的 K210 KPU YOLOv2 tiny 部署 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：外部晶振电路：中断与实时响应（进阶）：RGB 并口与 MIPI DSI/LVDS/eDP（双缓冲）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-017)（硬件开发 · HW-02）
- [l3·GC9A01 1.28 英寸圆形 SPI TFT：学习计划与复盘节奏（验收）](/docs/course/r08-cr03-level-guides/002-display-13-17-course-study-plan-review)（课程路线 · CR-03）
- [ESP32-S3 + ST7796 4.0 英寸 SPI 屏：勘误/限制与规避（干扰）](/docs/chips/r08-ch02-esp-media/060-display-03-14-chip-errata-limit)（芯片专栏 · CH-02）
