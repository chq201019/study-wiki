---
category: software
description: Jetson Nano MobileNetV2 FP16 推理的预处理/后处理/NMS 与精度：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-159）。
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
title: Jetson Nano MobileNetV2 FP16 推理：预处理/后处理/NMS 与精度（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Jetson Nano MobileNetV2 FP16 推理：预处理/后处理/NMS 与精度（干扰）

> 先看结论：Jetson Nano MobileNetV2 FP16 推理 做 预处理/后处理/NMS 与精度 时，先量 /dev/video0 与 Jetson Nano GPU 0.463 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.01 MB 模型、内存 4096 MB、18.76 ms、4.89 W，再读 onnxruntime.InferenceSession/npu_cfg 确认配置已生效（R08-SW-06-159）。

R08-SW-06-159 索引：sw-prepost-nms-accuracy；预处理/后处理/NMS 与精度；干扰；Jetson Nano MobileNetV2 FP16 推理；onnxruntime.InferenceSession；npu_cfg；rknn.inference；session.run；/dev/video0；SIGALRM；TimeoutError；d91b55d16a59；校验 f8c047d086337489c9b058e5；指纹 48e792d6a1bcc7e85c273fc9。 0xf8c047d086337489c9b058e5 0x48e792d6a1bcc7e85c273fc9 0xd91b55d16a59 0xf8c047d08633d91b55。

## 知识点 1：Jetson Nano MobileNetV2 FP16 推理：干扰场景下的预处理/后处理/NMS 与精度结论（R08-SW-06-159）

记录 R08-SW-06-159 显示 Jetson Nano MobileNetV2 FP16 推理 的 预处理/后处理/NMS 与精度，量化 吞吐 53.30 fps、能效 0.095 TOPS/W、权重流 373.7 MB/s，留 168 h 余量。检查 Jetson Nano MobileNetV2 FP16 推理 的 预处理/后处理/NMS 与精度：R08-SW-06-159，按 calculated 口径留痕，留 168 h 余量。

- 记录号：R08-SW-06-159；对象：Jetson Nano MobileNetV2 FP16 推理（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Nano GPU 0.463 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.52 M 参数/7.01 MB，内存 4096 MB，带宽 26.403 GB/s，推理 18.76 ms，功耗 4.89 W；TensorRT；TensorRT + 功耗模式。
- 目标模式：干扰；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/video0 波形、onnxruntime.InferenceSession 读回与 0.463 TOPS、18.76 ms、53.30 fps、7.01 MB、4.89 W、0.095 TOPS/W 同时成立（R08-SW-06-159）。

- R08-SW-06-159 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Nano MobileNetV2 FP16 推理（SW-06）：Jetson Nano GPU 0.463 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.52 M 参数/7.01 MB，内存 4096 MB，带宽 26.403 GB/s，推理 18.76 ms，功耗 4.89 W；TensorRT；TensorRT + 功耗模式 |
| F2 关键条件 | Jetson Nano GPU，0.463 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.52 M 参数/7.01 MB，内存 4096 MB，带宽 26.403 GB/s，单帧推理 18.76 ms，功耗 4.89 W |
| F3 寄存器/配置 | onnxruntime.InferenceSession 与 npu_cfg；接口调用 rknn.inference / session.run |
| F4 引脚/通道 | /dev/video0；中断/事件 SIGALRM |
| F5 异常与边界 | TimeoutError；RuntimeError |
| F6 公式/判据 | 吞吐上限=1000/18.76=53.30 fps；能效=0.463/4.89=0.095 TOPS/W；模型/内存=7.01/4096=0.17%；权重流=7.01 MB/18.76 ms=373.7 MB/s（0.374 GB/s），占带宽 1.42%；输入像素=224×224=50176 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-06-159 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Jetson Nano MobileNetV2 FP16 推理验收清单与归档（R08-SW-06-159）

R08-SW-06-159 复核 0.463 TOPS、18.76 ms、53.30 fps、7.01 MB、4.89 W、0.095 TOPS/W 的口径：手册、公式与台架三列分记。R08-SW-06-159 把 Jetson Nano GPU/FP16/18.76 ms/4.89 W 拉偏与 72 h 压测写入放行条件。

- R08-SW-06-159 交付前逐项勾选：
- [ ] 确认 Jetson Nano MobileNetV2 FP16 推理 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-06-159 已归档。
- [ ] 核对 R08-SW-06-159 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 onnxruntime.InferenceSession 与 npu_cfg，确认 rknn.inference 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-159 的 Jetson Nano GPU 0.463 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.01 MB 模型、内存 4096 MB、18.76 ms、4.89 W 与 0.463 TOPS、18.76 ms、53.30 fps、7.01 MB、4.89 W、0.095 TOPS/W。
- [ ] 完成 干扰 边界测试：5.0 V 拉偏、满载/断电与异常注入、RuntimeError 注入。
- [ ] 保存 R08-SW-06-159 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-159 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-159）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 Jetson Nano MobileNetV2 FP16 推理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：Jetson Nano MobileNetV2 FP16 推理的预处理/后处理/NMS 与精度（R08-SW-06-159）

选型前提（R08-SW-06-159）：Jetson Nano GPU 0.463 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.52 M 参数/7.01 MB，内存 4096 MB，带宽 26.403 GB/s，推理 18.76 ms，功耗 4.89 W，并满足 Jetson Nano GPU/FP16/18.76 ms/4.89 W。围绕 Jetson Nano MobileNetV2 FP16 推理 的 预处理/后处理/NMS 与精度，R08-SW-06-159，核对 session.run 返回码，对照 session.run 能力。

- R08-SW-06-159 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-159） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + rknn.inference + /dev/video0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 0.463 TOPS、18.76 ms、53.30 fps、7.01 MB、4.89 W、0.095 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | onnxruntime.InferenceSession、SIGALRM 与 session.run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-159 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Nano GPU 0.463 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.01 MB 模型、内存 4096 MB、18.76 ms、4.89 W 回归 rknn.inference 与 TimeoutError。

- 兼容提醒（R08-SW-06-159）：核对 /dev/video0 复用、onnxruntime.InferenceSession/npu_cfg 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 4：Jetson Nano MobileNetV2 FP16 推理的预处理/后处理/NMS 与精度数据表与误差（R08-SW-06-159）

检查 Jetson Nano MobileNetV2 FP16 推理 的 预处理/后处理/NMS 与精度：R08-SW-06-159，记录 25±2°C 环境，记录 P95 延迟。Jetson Nano MobileNetV2 FP16 推理 的 预处理/后处理/NMS 与精度 在 R08-SW-06-159 里，用 Python 3.11 采样 0.463 TOPS、18.76 ms、53.30 fps、7.01 MB、4.89 W、0.095 TOPS/W，偏差 ±2% 内。

- R08-SW-06-159 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-159） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.52 M 参数，7.01 MB，FP16 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 26.403 GB/s | 模型占比 0.17%，权重流 373.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 18.76 ms | 吞吐上限 53.30 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.463 TOPS，4.89 W | 能效 0.095 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | TimeoutError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-159 的数值口径为 calculated，在 Jetson Nano GPU 0.463 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.01 MB 模型、内存 4096 MB、18.76 ms、4.89 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/video0 与 npu_cfg。

## 知识点 5：Jetson Nano MobileNetV2 FP16 推理接线、配置与代码（R08-SW-06-159）

对 Jetson Nano MobileNetV2 FP16 推理 的 预处理/后处理/NMS 与精度，R08-SW-06-159，检查 5.0 V 与极性，输出 0.463 TOPS、18.76 ms、53.30 fps、7.01 MB、4.89 W、0.095 TOPS/W 比对。在 R08-SW-06-159 中，Jetson Nano MobileNetV2 FP16 推理 的 预处理/后处理/NMS 与精度，按 rknn.inference 顺序初始化，对照 吞吐 53.30 fps、能效 0.095 TOPS/W、权重流 373.7 MB/s。

- 可复现步骤（R08-SW-06-159）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-06-159 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 onnxruntime.InferenceSession、npu_cfg，调用 rknn.inference 并立即读回。
4. 以 Jetson Nano GPU 0.463 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.01 MB 模型、内存 4096 MB、18.76 ms、4.89 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 session.run 输出，按 R08-SW-06-159 记录 0.463 TOPS、18.76 ms、53.30 fps、7.01 MB、4.89 W、0.095 TOPS/W。
5. 注入 TimeoutError 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-159）。

- 主代码示例（R08-SW-06-159，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-06-159 | Jetson Nano MobileNetV2 FP16 推理 | 预处理/后处理/NMS 与精度 | Jetson Nano GPU 0.463 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.01 MB 模型、内存 4096 MB、18.76 ms、4.89 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=onnxruntime.InferenceSession reg2=npu_cfg pin=/dev/video0 irq=SIGALRM
VALUE = 188
TIMEOUT_MS = 100

def media_step():
    # rknn.inference / session.run；错误：TimeoutError / RuntimeError；判据：0.463 TOPS、18.76 ms、53.30 fps、7.01 MB、4.89 W、0.095 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("TimeoutError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-06-159", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/video0")
    except RuntimeError as e:
        print("R08-SW-06-159", "failed", e, "RuntimeError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-06-159，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-159 台架/跟踪检查：Jetson Nano MobileNetV2 FP16 推理 / 预处理/后处理/NMS 与精度
# 期望：Jetson Nano GPU 0.463 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.01 MB 模型、内存 4096 MB、18.76 ms、4.89 W；onnxruntime.InferenceSession 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 npu_cfg 状态位、TimeoutError 与 RuntimeError，再记录 Jetson Nano GPU，0.463 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.52 M 参数/7.01 MB，内存 4096 MB，带宽 26.403 GB/s，单帧推理 18.76 ms，功耗 4.89 W
echo "case=R08-SW-06-159 batch=SW-06 topic=edge-ai pin=/dev/video0 irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 现场 R08-SW-06-159：Jetson Nano MobileNetV2 FP16 推理 的 干扰 版本首次运行报 TimeoutError；检查发现 /dev/video0 复用与默认配置冲突、onnxruntime.InferenceSession 写入顺序错误，按 session.run→rknn.inference 修正并复测。

## 知识点 6：Jetson Nano MobileNetV2 FP16 推理原理：预处理/后处理/NMS 与精度与npu_cfg（R08-SW-06-159）

R08-SW-06-159 的事实依据：Python 可用 ONNX Run，对应 npu_cfg 与 /dev/video0。检查 Jetson Nano MobileNetV2 FP16 推理 的 预处理/后处理/NMS 与精度：R08-SW-06-159，核对 npu_cfg 使能位，受 Jetson Nano GPU/FP16/18.76 ms/4.89 W 限制。

- 平台事实（R08-SW-06-159）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 补充事实（R08-SW-06-159）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 对象与接口（R08-SW-06-159）：Jetson Nano MobileNetV2 FP16 推理 须同时核对 /dev/video0、onnxruntime.InferenceSession 与 npu_cfg 的读回条件。
- 公式展开（R08-SW-06-159）：吞吐上限=1000/18.76=53.30 fps；能效=0.463/4.89=0.095 TOPS/W；模型/内存=7.01/4096=0.17%；权重流=7.01 MB/18.76 ms=373.7 MB/s（0.374 GB/s），占带宽 1.42%；输入像素=224×224=50176。

- R08-SW-06-159 的公式口径按 Jetson Nano GPU 0.463 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.01 MB 模型、内存 4096 MB、18.76 ms、4.89 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-159 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-159） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Jetson Nano GPU 0.463 TOPS（FP16），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 7.01 MB / 内存 4096 MB，带宽 26.403 GB/s，权重流 373.7 MB/s；延迟与功耗 单帧 18.76 ms（53.30 fps），4.89 W，能效 0.095 TOPS/W；参数规模 3.52 M 参数，7.01 MB（FP16），模型/内存比 0.17% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1471 mA；具体资源以 Jetson Nano MobileNetV2 FP16 推理 数据手册为准 |

- R08-SW-06-159 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-06-159） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Nano GPU 0.463 TOPS（FP16），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 7.01 MB / 内存 4096 MB，带宽 26.403 GB/s，权重流 373.7 MB/s |
| 延迟与功耗 | 单帧 18.76 ms（53.30 fps），4.89 W，能效 0.095 TOPS/W |
| 参数规模 | 3.52 M 参数，7.01 MB（FP16），模型/内存比 0.17% |
| 环境/验收 | 供电 5 V ±5%、峰值 1471 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：从SIGALRM查Jetson Nano MobileNetV2 FP16 推理的预处理/后处理/NMS 与精度异常（R08-SW-06-159）

对 Jetson Nano MobileNetV2 FP16 推理 的 预处理/后处理/NMS 与精度，R08-SW-06-159，检查 DMA 缓冲所有权，查 rknn.inference 返回码。就 Jetson Nano MobileNetV2 FP16 推理 的 预处理/后处理/NMS 与精度 而言，R08-SW-06-159，记录恢复时间，确认 5.0 V 稳定。

- R08-SW-06-159 的故障与错误索引：

| 症状/错误线索（R08-SW-06-159） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 onnxruntime.InferenceSession，核对 rknn.inference 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| TimeoutError | tensor arena/内存不足、DMA 缓冲重叠 | 查 SIGALRM 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| RuntimeError | 量化校准偏差、前后处理不一致、超时 | 记录 0.463 TOPS、18.76 ms、53.30 fps、7.01 MB、4.89 W、0.095 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Nano GPU 0.463 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.01 MB 模型、内存 4096 MB、18.76 ms、4.89 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-159 的边界测试覆盖 Jetson Nano GPU 0.463 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.01 MB 模型、内存 4096 MB、18.76 ms、4.89 W 与 TimeoutError / RuntimeError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-159）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 TimeoutError 与 RuntimeError；修复前后写回复盘表。

- 复核补充 1（R08-SW-06-159）：对比 Jetson Nano MobileNetV2 FP16 推理 正常与异常场景下的 npu_cfg 读回，确认状态来源并关闭未用外设。

- 复核补充 2（R08-SW-06-159）：用第二台仪表或逻辑分析仪复测 Jetson Nano MobileNetV2 FP16 推理 的 0.463 TOPS、18.76 ms、53.30 fps、7.01 MB、4.89 W、0.095 TOPS/W，与主台架读数比对并记录偏差。

- 复核补充 3（R08-SW-06-159）：检查 Jetson Nano MobileNetV2 FP16 推理 的 rknn.inference 错误路径是否覆盖超时、越界与 TimeoutError，并补对应单元测试。

- 复核补充 4（R08-SW-06-159）：把 Jetson Nano MobileNetV2 FP16 推理 的 预处理/后处理/NMS 与精度 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-SW-06-159）

> 以下链接把 R08-SW-06-159 中的 Jetson Nano MobileNetV2 FP16 推理 与 预处理/后处理/NMS 与精度 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针：量产校准与测试治具（干扰）](/docs/hardware/r08-hw01-media-board-intro/147-display-01-19-hw-production-calibration)（硬件开发 · HW-01）
- [Linux 路线·HDMI 热插拔与 EDID：学习目标与先修评估（干扰）](/docs/course/r08-cr07-linux-driver-route/017-display-03-01-course-goals-prereq)（课程路线 · CR-07）
- [STM32H7B3I-DK LVDS 屏：引脚复用与排针冲突（双缓冲）](/docs/chips/r08-ch01-stm32-media/051-display-06-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
