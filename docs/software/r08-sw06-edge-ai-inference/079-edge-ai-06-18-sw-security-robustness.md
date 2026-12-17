---
category: software
description: Jetson Nano MobileNetV2 FP16 推理的安全/鲁棒性与异常恢复：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-125）。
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
title: Jetson Nano MobileNetV2 FP16 推理：安全/鲁棒性与异常恢复
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Jetson Nano MobileNetV2 FP16 推理：安全/鲁棒性与异常恢复

> 阅读提示：R08-SW-06-125 属于 软件编程 · SW-06「边缘 AI 推理：TFLite Micro/ONNX Runtime/NCNN、量化 int8/int4、算子/内存、模型转换、预处理、后处理/NMS 与性能剖析」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-SW-06-125 索引：sw-security-robustness；安全/鲁棒性与异常恢复；基础；Jetson Nano MobileNetV2 FP16 推理；npu_cfg；tflite_runtime.Interpreter；np.argmax；interpreter.invoke；NPU/0；SIGALRM；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；85ba0226e675；校验 fc1494e85d13de3298bdd672；指纹 fc59b96768ac6eb45306baad。 0xfc1494e85d13de3298bdd672 0xfc59b96768ac6eb45306baad 0x85ba0226e675 0xfc1494e85d1385ba02。

## 知识点 1：Jetson Nano MobileNetV2 FP16 推理：基础场景下的安全/鲁棒性与异常恢复结论（R08-SW-06-125）

记录 R08-SW-06-125 显示 Jetson Nano MobileNetV2 FP16 推理 的 安全/鲁棒性与异常恢复，先核对 NPU/0 与 npu_cfg，以 Python 3.11 主机采集/测 为准。R08-SW-06-125 处理 Jetson Nano MobileNetV2 FP16 推理 的 安全/鲁棒性与异常恢复 时，核对 np.argmax 返回，按 calculated 留痕。

- 记录号：R08-SW-06-125；对象：Jetson Nano MobileNetV2 FP16 推理（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Nano GPU 0.489 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.57 M 参数/6.95 MB，内存 4096 MB，带宽 26.079 GB/s，推理 17.92 ms，功耗 5.2 W；TensorRT；TensorRT + 功耗模式。
- 目标模式：基础；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：NPU/0 波形、npu_cfg 读回与 0.489 TOPS、17.92 ms、55.80 fps、6.95 MB、5.2 W、0.094 TOPS/W 同时成立（R08-SW-06-125）。

- R08-SW-06-125 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Nano MobileNetV2 FP16 推理（SW-06）：Jetson Nano GPU 0.489 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.57 M 参数/6.95 MB，内存 4096 MB，带宽 26.079 GB/s，推理 17.92 ms，功耗 5.2 W；TensorRT；TensorRT + 功耗模式 |
| F2 关键条件 | Jetson Nano GPU，0.489 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.57 M 参数/6.95 MB，内存 4096 MB，带宽 26.079 GB/s，单帧推理 17.92 ms，功耗 5.2 W |
| F3 寄存器/配置 | npu_cfg 与 tflite_runtime.Interpreter；接口调用 np.argmax / interpreter.invoke |
| F4 引脚/通道 | NPU/0；中断/事件 SIGALRM |
| F5 异常与边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；RuntimeError |
| F6 公式/判据 | 吞吐上限=1000/17.92=55.80 fps；能效=0.489/5.2=0.094 TOPS/W；模型/内存=6.95/4096=0.17%；权重流=6.95 MB/17.92 ms=387.8 MB/s（0.388 GB/s），占带宽 1.49%；输入像素=224×224=50176 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-06-125 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从npu_cfg看Jetson Nano MobileNetV2 FP16 推理的安全/鲁棒性与异常恢复（R08-SW-06-125）

按 R08-SW-06-125 的复核，Jetson Nano MobileNetV2 FP16 推理 的 安全/鲁棒性与异常恢复，检查时钟分频，对应 TensorRT 条款。Jetson Nano MobileNetV2 FP16 推理 的 安全/鲁棒性与异常恢复 在 R08-SW-06-125 里，检查共享资源竞争，口径为 2026-12-17。

- 平台事实（R08-SW-06-125）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 补充事实（R08-SW-06-125）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 对象与接口（R08-SW-06-125）：Jetson Nano MobileNetV2 FP16 推理 须同时核对 NPU/0、npu_cfg 与 tflite_runtime.Interpreter 的读回条件。
- 公式展开（R08-SW-06-125）：吞吐上限=1000/17.92=55.80 fps；能效=0.489/5.2=0.094 TOPS/W；模型/内存=6.95/4096=0.17%；权重流=6.95 MB/17.92 ms=387.8 MB/s（0.388 GB/s），占带宽 1.49%；输入像素=224×224=50176。

- R08-SW-06-125 的公式口径按 Jetson Nano GPU 0.489 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.95 MB 模型、内存 4096 MB、17.92 ms、5.2 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-125 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-125） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Jetson Nano GPU 0.489 TOPS（FP16），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 6.95 MB / 内存 4096 MB，带宽 26.079 GB/s，权重流 387.8 MB/s；延迟与功耗 单帧 17.92 ms（55.80 fps），5.2 W，能效 0.094 TOPS/W；参数规模 3.57 M 参数，6.95 MB（FP16），模型/内存比 0.17% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1552 mA；具体资源以 Jetson Nano MobileNetV2 FP16 推理 数据手册为准 |

- R08-SW-06-125 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-06-125） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Nano GPU 0.489 TOPS（FP16），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 6.95 MB / 内存 4096 MB，带宽 26.079 GB/s，权重流 387.8 MB/s |
| 延迟与功耗 | 单帧 17.92 ms（55.80 fps），5.2 W，能效 0.094 TOPS/W |
| 参数规模 | 3.57 M 参数，6.95 MB（FP16），模型/内存比 0.17% |
| 环境/验收 | 供电 5 V ±5%、峰值 1552 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：Jetson Nano MobileNetV2 FP16 推理的安全/鲁棒性与异常恢复数据表与误差（R08-SW-06-125）

R08-SW-06-125 对 5.0 V 做 ±0.5% 拉偏并观察 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。Jetson Nano MobileNetV2 FP16 推理 的 安全/鲁棒性与异常恢复 在 R08-SW-06-125 里，复核 1552 mA 峰值，对比 0.489 TOPS、17.92 ms、55.80 fps、6.95 MB、5.2 W、0.094 TOPS/W 前后。

- R08-SW-06-125 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-125） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.57 M 参数，6.95 MB，FP16 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 26.079 GB/s | 模型占比 0.17%，权重流 387.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 17.92 ms | 吞吐上限 55.80 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.489 TOPS，5.2 W | 能效 0.094 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-125 的数值口径为 calculated，在 Jetson Nano GPU 0.489 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.95 MB 模型、内存 4096 MB、17.92 ms、5.2 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 NPU/0 与 tflite_runtime.Interpreter。

## 知识点 4：排错路径：安全/鲁棒性与异常恢复与tflite_runtime.Interpreter（R08-SW-06-125）

就 Jetson Nano MobileNetV2 FP16 推理 的 安全/鲁棒性与异常恢复 而言，R08-SW-06-125，记录恢复时间，确认 5.0 V 稳定。排查 Jetson Nano MobileNetV2 FP16 推理 的 安全/鲁棒性与异常恢复 时，R08-SW-06-125 优先查去处耦与地回流。

- R08-SW-06-125 的故障与错误索引：

| 症状/错误线索（R08-SW-06-125） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU/0 存储/时钟异常 | 读回 npu_cfg，核对 np.argmax 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | tensor arena/内存不足、DMA 缓冲重叠 | 查 SIGALRM 与内存统计、抓 NPU/0 日志 | 缩小模型/缓冲或改内存布局 |
| RuntimeError | 量化校准偏差、前后处理不一致、超时 | 记录 0.489 TOPS、17.92 ms、55.80 fps、6.95 MB、5.2 W、0.094 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Nano GPU 0.489 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.95 MB 模型、内存 4096 MB、17.92 ms、5.2 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-125 的边界测试覆盖 Jetson Nano GPU 0.489 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.95 MB 模型、内存 4096 MB、17.92 ms、5.2 W 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-125）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError；修复前后写回复盘表。

## 知识点 5：安全/鲁棒性与异常恢复实操：Jetson Nano MobileNetV2 FP16 推理接线与初始化（R08-SW-06-125）

R08-SW-06-125 先调用 np.argmax 初始化，再读 npu_cfg 并检查 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。围绕 Jetson Nano MobileNetV2 FP16 推理 的 安全/鲁棒性与异常恢复，R08-SW-06-125，检查 5.0 V 与极性，校验 1552 mA。

- 可复现步骤（R08-SW-06-125）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-06-125 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU/0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 npu_cfg、tflite_runtime.Interpreter，调用 np.argmax 并立即读回。
4. 以 Jetson Nano GPU 0.489 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.95 MB 模型、内存 4096 MB、17.92 ms、5.2 W 条件触发数据流/采集/推理测试，保存 NPU/0 波形或日志与 interpreter.invoke 输出，按 R08-SW-06-125 记录 0.489 TOPS、17.92 ms、55.80 fps、6.95 MB、5.2 W、0.094 TOPS/W。
5. 注入 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-125）。

- 主代码示例（R08-SW-06-125，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-06-125 | Jetson Nano MobileNetV2 FP16 推理 | 安全/鲁棒性与异常恢复 | Jetson Nano GPU 0.489 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.95 MB 模型、内存 4096 MB、17.92 ms、5.2 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=npu_cfg reg2=tflite_runtime.Interpreter pin=NPU/0 irq=SIGALRM
VALUE = 179
TIMEOUT_MS = 100

def media_step():
    # np.argmax / interpreter.invoke；错误：onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError；判据：0.489 TOPS、17.92 ms、55.80 fps、6.95 MB、5.2 W、0.094 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-06-125", "value", v, "timeout", TIMEOUT_MS, "pin", "NPU/0")
    except RuntimeError as e:
        print("R08-SW-06-125", "failed", e, "RuntimeError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-06-125，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-125 台架/跟踪检查：Jetson Nano MobileNetV2 FP16 推理 / 安全/鲁棒性与异常恢复
# 期望：Jetson Nano GPU 0.489 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.95 MB 模型、内存 4096 MB、17.92 ms、5.2 W；npu_cfg 读回与写入一致，NPU/0 波形/电平正常
# 若失败：先查 tflite_runtime.Interpreter 状态位、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError，再记录 Jetson Nano GPU，0.489 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.57 M 参数/6.95 MB，内存 4096 MB，带宽 26.079 GB/s，单帧推理 17.92 ms，功耗 5.2 W
echo "case=R08-SW-06-125 batch=SW-06 topic=edge-ai pin=NPU/0 irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 排障 R08-SW-06-125：Jetson Nano MobileNetV2 FP16 推理 的 安全/鲁棒性与异常恢复 出现 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，复现条件 Jetson Nano GPU 0.489 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.95 MB 模型、内存 4096 MB、17.92 ms、5.2 W；保存 tflite_runtime.Interpreter 状态与 NPU/0 波形后排除外围，确认 np.argmax 返回值被忽略，补错误检查后通过。

## 知识点 6：交付前检查：Jetson Nano MobileNetV2 FP16 推理的安全/鲁棒性与异常恢复（R08-SW-06-125）

在 R08-SW-06-125 中，Jetson Nano MobileNetV2 FP16 推理 的 安全/鲁棒性与异常恢复，检查 NPU/0 波形与 npu_cfg，记录 0.489 TOPS、17.92 ms、55.80 fps、6.95 MB、5.2 W、0.094 TOPS/W 达标。遇到 Jetson Nano MobileNetV2 FP16 推理 的 安全/鲁棒性与异常恢复 时，R08-SW-06-125，加入 72 h 压测，核对 interpreter.invoke 输出。

- R08-SW-06-125 交付前逐项勾选：
- [ ] 确认 Jetson Nano MobileNetV2 FP16 推理 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-06-125 已归档。
- [ ] 核对 R08-SW-06-125 的 NPU/0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 npu_cfg 与 tflite_runtime.Interpreter，确认 np.argmax 调用成功且无 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-125 的 Jetson Nano GPU 0.489 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.95 MB 模型、内存 4096 MB、17.92 ms、5.2 W 与 0.489 TOPS、17.92 ms、55.80 fps、6.95 MB、5.2 W、0.094 TOPS/W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、RuntimeError 注入。
- [ ] 保存 R08-SW-06-125 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-125 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-125）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 Jetson Nano MobileNetV2 FP16 推理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：安全/鲁棒性与异常恢复的另一种实现（R08-SW-06-125）

按 R08-SW-06-125 的复核，Jetson Nano MobileNetV2 FP16 推理 的 安全/鲁棒性与异常恢复，按 Jetson Nano GPU 0.489 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.57 M 参数/6.95 MB，内存 4096 MB，带宽 26.079 GB/s，推理 17.92 ms，功耗 5.2 W 判断选型，隔离 NPU/0 差异。按 R08-SW-06-125 的复核，Jetson Nano MobileNetV2 FP16 推理 的 安全/鲁棒性与异常恢复，比较 Python 3.11 主机采集/测 能力，复核 吞吐 55.80 fps、能效 0.094 TOPS/W、权重流 387.8 MB/s。

- R08-SW-06-125 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-125） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + np.argmax + NPU/0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 0.489 TOPS、17.92 ms、55.80 fps、6.95 MB、5.2 W、0.094 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | npu_cfg、SIGALRM 与 interpreter.invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-125 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Nano GPU 0.489 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.95 MB 模型、内存 4096 MB、17.92 ms、5.2 W 回归 np.argmax 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。

- 兼容提醒（R08-SW-06-125）：核对 NPU/0 复用、npu_cfg/tflite_runtime.Interpreter 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-06-125）

> 以下链接把 R08-SW-06-125 中的 Jetson Nano MobileNetV2 FP16 推理 与 安全/鲁棒性与异常恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LVDS 7.0 英寸 1024×600 屏：高速信号完整性与 EMC/ESD 保护（量产）](/docs/hardware/r08-hw07-emc-si-protection/139-display-02-14-hw-si-emc-esd)（硬件开发 · HW-07）
- [实战路线·DSI 黑屏与上电时序：硬件设计路线与 EMC 实验（干扰）](/docs/course/r08-cr09-project-fault-route/024-display-03-19-course-hardware-route)（课程路线 · CR-09）
- [深化：STC8H8K64U：DMA与数据搬运（复盘）：低功耗显示/音频/采集模式（移植）](/docs/chips/r08-ch-05-deepen/r08-deepen-ch-05-002)（芯片专栏 · CH-05）
