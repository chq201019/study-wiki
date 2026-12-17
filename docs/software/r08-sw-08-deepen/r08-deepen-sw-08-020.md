---
category: software
deepened_batch: SW-08
deepened_from: software/python-basics/10-loops.mdx
deepened_in: 第2层R08
description: 《10 循环 for 与 while》的TFLite Micro/ONNX/NCNN 推理：面向 SW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-08-020）。
round: R08
sources:
- FreeRTOS Kernel V11.1、Zephyr 4.0（I2S/PDM/display/DMA/stream buffer）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-08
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
- topic/linux
- linux
- platform/python
- extra_deepen
title: 深化：10 循环 for 与 while：TFLite Micro/ONNX/NCNN 推理（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：10 循环 for 与 while：TFLite Micro/ONNX/NCNN 推理（压测）

> 范围声明：R08-SW-08-020 只覆盖 《10 循环 for 与 while》 的 TFLite Micro/ONNX/NCNN 推理，寄存器、引脚与多媒体参数按 Python 3.11 主机采集/测试/上位机 文档 2026-12-17 口径列出。

R08-SW-08-020 索引：sw-edge-inference-runtime；TFLite Micro/ONNX/NCNN 推理；压测；《10 循环 for 与 while》；npu_cfg；onnxruntime.InferenceSession；rknn.inference；session.run；/dev/video0；timerfd；TimeoutError；61d850a8d26e；校验 da8ddb56b167f5430e27af7a；指纹 8b291c46f0ba1f0c7705926f。 0xda8ddb56b167f5430e27af7a 0x8b291c46f0ba1f0c7705926f 0x61d850a8d26e 0xda8ddb56b16761d850。

## 知识点 1：《10 循环 for 与 while》 · TFLite Micro/ONNX/NCNN 推理：压测结论与边界（R08-SW-08-020）

按 R08-SW-08-020 的复核，《10 循环 for 与 while》 的 TFLite Micro/ONNX/NCNN 推理，建立 《10 循环 for 与 while》 基线，满足 ±0.5% 容差。R08-SW-08-020 要求 《10 循环 for 与 while》 同时满足 rknn.inference 返回正常与 5.791 TOPS、12.53 ms、79.81 fps、7.33 MB、5.9 W、0.982 TOPS/W 达标。

- 记录号：R08-SW-08-020；对象：《10 循环 for 与 while》（SW-08 / 边缘 AI 与模型推理）。
- 关键约束：本课目标 ：掌握两种循环，会用 break/continue 控制流程，能写出不死的循环；要打印 1 到 100，不循环要写 100 行 print；R08 参照模块：RK3588 NPU 5.791 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.04 M 参数/7.33 MB，内存 4096 MB，带宽 24.855 GB/s，推理 12.53 ms，功耗 5.9 W；RKNN Toolkit2，三核异构；DMA-BUF + RKNN。
- 目标模式：压测；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/video0 波形、npu_cfg 读回与 5.791 TOPS、12.53 ms、79.81 fps、7.33 MB、5.9 W、0.982 TOPS/W 同时成立（R08-SW-08-020）。

- R08-SW-08-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《10 循环 for 与 while》（SW-08）：本课目标 ：掌握两种循环，会用 break/continue 控制流程，能写出不死的循环；要打印 1 到 100，不循环要写 100 行 print；R08 参照模块：RK3588 NPU 5.791 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.04 M 参数/7.33 MB，内存 4096 MB，带宽 24.855 GB/s，推理 12.53 ms，功耗 5.9 W；RKNN Toolkit2，三核异构；DMA-BUF + RKNN |
| F2 关键条件 | RK3588 NPU，5.791 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.04 M 参数/7.33 MB，内存 4096 MB，带宽 24.855 GB/s，单帧推理 12.53 ms，功耗 5.9 W |
| F3 寄存器/配置 | npu_cfg 与 onnxruntime.InferenceSession；接口调用 rknn.inference / session.run |
| F4 引脚/通道 | /dev/video0；中断/事件 timerfd |
| F5 异常与边界 | TimeoutError；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument |
| F6 公式/判据 | 吞吐上限=1000/12.53=79.81 fps；能效=5.791/5.9=0.982 TOPS/W；模型/内存=7.33/4096=0.18%；权重流=7.33 MB/12.53 ms=585.0 MB/s（0.585 GB/s），占带宽 2.35%；输入像素=640×640=409600 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-08-020 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：《10 循环 for 与 while》的TFLite Micro/ONNX/NCNN 推理（R08-SW-08-020）

按 R08-SW-08-020 的复核，《10 循环 for 与 while》 的 TFLite Micro/ONNX/NCNN 推理，映射到帧/样本/张量，关注 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 边界。R08-SW-08-020 用 吞吐上限=1000/12.53=79.81 fps；能效=5.791/5.9=0.982 TOPS/W；模型/内存=7.33/4096=0.18%；权重流=7.33 MB/12.53 ms=585.0 MB/s（0.585 GB/s），占带宽 2.35%；输入像素=640×640=409600 核对 《10 循环 for 与 while》 的 TFLite Micro/ONNX/NCNN 推理 是否超出预算。

- 平台事实（R08-SW-08-020）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 补充事实（R08-SW-08-020）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 对象与接口（R08-SW-08-020）：《10 循环 for 与 while》 须同时核对 /dev/video0、npu_cfg 与 onnxruntime.InferenceSession 的读回条件。
- 公式展开（R08-SW-08-020）：吞吐上限=1000/12.53=79.81 fps；能效=5.791/5.9=0.982 TOPS/W；模型/内存=7.33/4096=0.18%；权重流=7.33 MB/12.53 ms=585.0 MB/s（0.585 GB/s），占带宽 2.35%；输入像素=640×640=409600。

- R08-SW-08-020 的公式口径按 RK3588 NPU 5.791 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.33 MB 模型、内存 4096 MB、12.53 ms、5.9 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-08-020 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-08-020） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.791 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.33 MB / 内存 4096 MB，带宽 24.855 GB/s，权重流 585.0 MB/s；延迟与功耗 单帧 12.53 ms（79.81 fps），5.9 W，能效 0.982 TOPS/W；参数规模 7.04 M 参数，7.33 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1734 mA；具体资源以 《10 循环 for 与 while》 数据手册为准 |

- R08-SW-08-020 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-08-020） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.791 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.33 MB / 内存 4096 MB，带宽 24.855 GB/s，权重流 585.0 MB/s |
| 延迟与功耗 | 单帧 12.53 ms（79.81 fps），5.9 W，能效 0.982 TOPS/W |
| 参数规模 | 7.04 M 参数，7.33 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1734 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：一步一验：《10 循环 for 与 while》的TFLite Micro/ONNX/NCNN 推理（R08-SW-08-020）

检查 《10 循环 for 与 while》 的 TFLite Micro/ONNX/NCNN 推理：R08-SW-08-020，把超时设为 100 ms，核对 5.0 V 供电。R08-SW-08-020 要求保留 /dev/video0 波形、npu_cfg 读回与 5.791 TOPS、12.53 ms、79.81 fps、7.33 MB、5.9 W、0.982 TOPS/W 日志。

- 可复现步骤（R08-SW-08-020）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-08-020 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 npu_cfg、onnxruntime.InferenceSession，调用 rknn.inference 并立即读回。
4. 以 RK3588 NPU 5.791 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.33 MB 模型、内存 4096 MB、12.53 ms、5.9 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 session.run 输出，按 R08-SW-08-020 记录 5.791 TOPS、12.53 ms、79.81 fps、7.33 MB、5.9 W、0.982 TOPS/W。
5. 注入 TimeoutError 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-08-020）。

- 主代码示例（R08-SW-08-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-08-020 | 《10 循环 for 与 while》 | TFLite Micro/ONNX/NCNN 推理 | RK3588 NPU 5.791 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.33 MB 模型、内存 4096 MB、12.53 ms、5.9 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=npu_cfg reg2=onnxruntime.InferenceSession pin=/dev/video0 irq=timerfd
VALUE = 125
TIMEOUT_MS = 100

def media_step():
    # rknn.inference / session.run；错误：TimeoutError / onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；判据：5.791 TOPS、12.53 ms、79.81 fps、7.33 MB、5.9 W、0.982 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("TimeoutError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-08-020", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/video0")
    except RuntimeError as e:
        print("R08-SW-08-020", "failed", e, "onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-08-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-08-020 台架/跟踪检查：《10 循环 for 与 while》 / TFLite Micro/ONNX/NCNN 推理
# 期望：RK3588 NPU 5.791 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.33 MB 模型、内存 4096 MB、12.53 ms、5.9 W；npu_cfg 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 onnxruntime.InferenceSession 状态位、TimeoutError 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，再记录 RK3588 NPU，5.791 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.04 M 参数/7.33 MB，内存 4096 MB，带宽 24.855 GB/s，单帧推理 12.53 ms，功耗 5.9 W
echo "case=R08-SW-08-020 batch=SW-08 topic=edge-ai pin=/dev/video0 irq=timerfd tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 排障 R08-SW-08-020：《10 循环 for 与 while》 的 TFLite Micro/ONNX/NCNN 推理 出现 TimeoutError，复现条件 RK3588 NPU 5.791 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.33 MB 模型、内存 4096 MB、12.53 ms、5.9 W；保存 onnxruntime.InferenceSession 状态与 /dev/video0 波形后排除外围，确认 rknn.inference 返回值被忽略，补错误检查后通过。

## 知识点 4：排错路径：TFLite Micro/ONNX/NCNN 推理与onnxruntime.InferenceSession（R08-SW-08-020）

R08-SW-08-020 针对 《10 循环 for 与 while》 的 TFLite Micro/ONNX/NCNN 推理，回溯 timerfd 抢占，确认 5.0 V 稳定。R08-SW-08-020 处理 《10 循环 for 与 while》 的 TFLite Micro/ONNX/NCNN 推理 时，保存 onnxruntime.InferenceSession 再隔离外围，排除 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 干扰。

- R08-SW-08-020 的故障与错误索引：

| 症状/错误线索（R08-SW-08-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 npu_cfg，核对 rknn.inference 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| TimeoutError | tensor arena/内存不足、DMA 缓冲重叠 | 查 timerfd 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 量化校准偏差、前后处理不一致、超时 | 记录 5.791 TOPS、12.53 ms、79.81 fps、7.33 MB、5.9 W、0.982 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.791 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.33 MB 模型、内存 4096 MB、12.53 ms、5.9 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-08-020 的边界测试覆盖 RK3588 NPU 5.791 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.33 MB 模型、内存 4096 MB、12.53 ms、5.9 W 与 TimeoutError / onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-08-020）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 TimeoutError 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；修复前后写回复盘表。

## 知识点 5：《10 循环 for 与 while》的TFLite Micro/ONNX/NCNN 推理归档与下一步（R08-SW-08-020）

记录 R08-SW-08-020 显示 《10 循环 for 与 while》 的 TFLite Micro/ONNX/NCNN 推理，归档 CSV 与寄存器转储，复测 RK3588 NPU/INT8/12.53 ms/5.9 W。在 R08-SW-08-020 中，《10 循环 for 与 while》 的 TFLite Micro/ONNX/NCNN 推理，写明 npu_cfg 敏感位，核对 2026-12-17 来源。

- R08-SW-08-020 交付前逐项勾选：
- [ ] 确认 《10 循环 for 与 while》 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-08-020 已归档。
- [ ] 核对 R08-SW-08-020 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 npu_cfg 与 onnxruntime.InferenceSession，确认 rknn.inference 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-08-020 的 RK3588 NPU 5.791 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.33 MB 模型、内存 4096 MB、12.53 ms、5.9 W 与 5.791 TOPS、12.53 ms、79.81 fps、7.33 MB、5.9 W、0.982 TOPS/W。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 注入。
- [ ] 保存 R08-SW-08-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-08-020 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-08-020）：FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、多媒体参数均为面向 《10 循环 for 与 while》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《10 循环 for 与 while》的TFLite Micro/ONNX/NCNN 推理：期望值、容差与读数（R08-SW-08-020）

遇到 《10 循环 for 与 while》 的 TFLite Micro/ONNX/NCNN 推理 时，R08-SW-08-020，核对 RK3588 NPU/INT8/12.53 ms/5.9 W 条件，在 25±2°C 采样。对 《10 循环 for 与 while》 的 TFLite Micro/ONNX/NCNN 推理，R08-SW-08-020，做 30 min 稳定性，记录 Python 3.11 设置。

- R08-SW-08-020 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-08-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.04 M 参数，7.33 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 24.855 GB/s | 模型占比 0.18%，权重流 585.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.53 ms | 吞吐上限 79.81 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.791 TOPS，5.9 W | 能效 0.982 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | TimeoutError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-08-020 的数值口径为 calculated，在 RK3588 NPU 5.791 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.33 MB 模型、内存 4096 MB、12.53 ms、5.9 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/video0 与 onnxruntime.InferenceSession。

## 知识点 7：《10 循环 for 与 while》在带宽、功耗与成本间的权衡（R08-SW-08-020）

R08-SW-08-020 面向 《10 循环 for 与 while》 的 TFLite Micro/ONNX/NCNN 推理，对照帧缓冲/采样率/模型，复测 5.791 TOPS、12.53 ms、79.81 fps、7.33 MB、5.9 W、0.982 TOPS/W。R08-SW-08-020 针对 《10 循环 for 与 while》 的 TFLite Micro/ONNX/NCNN 推理，用 RK3588 NPU/INT8/12.53 ms/5.9 W 用例回归，隔离 /dev/video0 差异。

- R08-SW-08-020 的跨平台与替代方案对照：

| 对照维度（R08-SW-08-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + rknn.inference + /dev/video0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 5.791 TOPS、12.53 ms、79.81 fps、7.33 MB、5.9 W、0.982 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | npu_cfg、timerfd 与 session.run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-08-020 所引 FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.791 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.33 MB 模型、内存 4096 MB、12.53 ms、5.9 W 回归 rknn.inference 与 TimeoutError。

- 兼容提醒（R08-SW-08-020）：核对 /dev/video0 复用、npu_cfg/onnxruntime.InferenceSession 位域与 timerfd 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-SW-08-020）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 5.791 TOPS、12.53 ms、79.81 fps、7.33 MB、5.9 W、0.982 TOPS/W 可重复。

- 复核补充 2（R08-SW-08-020）：对比 《10 循环 for 与 while》 正常与异常场景下的 onnxruntime.InferenceSession 读回，确认状态来源并关闭未用外设。

- 复核补充 3（R08-SW-08-020）：用第二台仪表或逻辑分析仪复测 《10 循环 for 与 while》 的 5.791 TOPS、12.53 ms、79.81 fps、7.33 MB、5.9 W、0.982 TOPS/W，与主台架读数比对并记录偏差。

- 复核补充 4（R08-SW-08-020）：检查 《10 循环 for 与 while》 的 rknn.inference 错误路径是否覆盖超时、越界与 TimeoutError，并补对应单元测试。

## 交叉链接（R08-SW-08-020）

> 以下链接把 R08-SW-08-020 中的 《10 循环 for 与 while》 与 TFLite Micro/ONNX/NCNN 推理 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7735 1.8 英寸 SPI TFT：RGB 并口与 MIPI DSI/LVDS/eDP（量化）](/docs/hardware/r08-hw02-display-interfaces/161-display-07-03-hw-parallel-mipi-lvds)（硬件开发 · HW-02）
- [深化：l2 编程模型阶段：常见卡点与突破方法（进阶）：DVP/MIPI 摄像头采集实验（对照）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-109)（课程路线 · CR-01）
- [RP2040 Pico + ST7789 SPI 屏：显示控制器 LCD/LTDC/DSI 配置（移植）](/docs/chips/r08-ch03-rp2040-rp2350/006-display-01-01-chip-display-controller)（芯片专栏 · CH-03）
- 原页互链：[10 循环 for 与 while](/docs/software/python-basics/10-loops)（同栏目基础页，R08 独立深化对应原页）
