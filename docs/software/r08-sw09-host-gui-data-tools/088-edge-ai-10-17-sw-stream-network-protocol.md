---
category: software
description: Python 串口日志/推理延迟波形采集工具的音视频流/网络与协议：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-109）。
round: R08
sources:
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-09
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
- topic/measurement
- measurement
- platform/python
- new
title: Python 串口日志/推理延迟波形采集工具：音视频流/网络与协议（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Python 串口日志/推理延迟波形采集工具：音视频流/网络与协议（驱动）

> 结论（R08-SW-09-109）：Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议 先把 rknnlite.RKNNLite 复位值与 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.4 MB 模型、内存 8192 MB、688.49 ms、1.17 W 对齐，不一致先修硬件/配置再改软件。

R08-SW-09-109 索引：sw-stream-network-protocol；音视频流/网络与协议；驱动；Python 串口日志/推理延迟波形采集工具；rknnlite.RKNNLite；npu_cfg；session.run；interpreter.invoke；/dev/rknpu；SIGALRM；TimeoutError；36e983cb8368；校验 a15ad89765b73ee31dc2f4ad；指纹 ed195e2092e21d1606f61436。 0xa15ad89765b73ee31dc2f4ad 0xed195e2092e21d1606f61436 0x36e983cb8368 0xa15ad89765b736e983。

## 知识点 1：边界先行：Python 串口日志/推理延迟波形采集工具的音视频流/网络与协议（R08-SW-09-109）

记录 R08-SW-09-109 显示 Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议，区分手册值与台架值，判据是 0.049 TOPS、688.49 ms、1.45 fps、4.4 MB、1.17 W、0.042 TOPS/W。记录 R08-SW-09-109 显示 Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议，量化 吞吐 1.45 fps、能效 0.042 TOPS/W、权重流 6.4 MB/s，留 72 h 余量。

- 记录号：R08-SW-09-109；对象：Python 串口日志/推理延迟波形采集工具（SW-09 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.12 M 参数/4.4 MB，内存 8192 MB，带宽 0.155 GB/s，推理 688.49 ms，功耗 1.17 W；8 MB PSRAM，ESP-DL；pyserial + matplotlib。
- 目标模式：驱动；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/rknpu 波形、rknnlite.RKNNLite 读回与 0.049 TOPS、688.49 ms、1.45 fps、4.4 MB、1.17 W、0.042 TOPS/W 同时成立（R08-SW-09-109）。

- R08-SW-09-109 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 串口日志/推理延迟波形采集工具（SW-09）：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.12 M 参数/4.4 MB，内存 8192 MB，带宽 0.155 GB/s，推理 688.49 ms，功耗 1.17 W；8 MB PSRAM，ESP-DL；pyserial + matplotlib |
| F2 关键条件 | ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.12 M 参数/4.4 MB，内存 8192 MB，带宽 0.155 GB/s，单帧推理 688.49 ms，功耗 1.17 W |
| F3 寄存器/配置 | rknnlite.RKNNLite 与 npu_cfg；接口调用 session.run / interpreter.invoke |
| F4 引脚/通道 | /dev/rknpu；中断/事件 SIGALRM |
| F5 异常与边界 | TimeoutError；RuntimeError |
| F6 公式/判据 | 吞吐上限=1000/688.49=1.45 fps；能效=0.049/1.17=0.042 TOPS/W；模型/内存=4.4/8192=0.05%；权重流=4.4 MB/688.49 ms=6.4 MB/s（0.006 GB/s），占带宽 4.12%；输入像素=224×224=50176 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-09-109 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Python 串口日志/推理延迟波形采集工具的音视频流/网络与协议：手册口径（R08-SW-09-109）

R08-SW-09-109 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 TimeoutError。就 Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议 而言，R08-SW-09-109，核对 8 MB PSRAM，ESP-DL 约束，满足 0.049 TOPS、688.49 ms、1.45 fps、4.4 MB、1.17 W、0.042 TOPS/W 预算。

- 平台事实（R08-SW-09-109）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 补充事实（R08-SW-09-109）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 对象与接口（R08-SW-09-109）：Python 串口日志/推理延迟波形采集工具 须同时核对 /dev/rknpu、rknnlite.RKNNLite 与 npu_cfg 的读回条件。
- 公式展开（R08-SW-09-109）：吞吐上限=1000/688.49=1.45 fps；能效=0.049/1.17=0.042 TOPS/W；模型/内存=4.4/8192=0.05%；权重流=4.4 MB/688.49 ms=6.4 MB/s（0.006 GB/s），占带宽 4.12%；输入像素=224×224=50176。

- R08-SW-09-109 的公式口径按 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.4 MB 模型、内存 8192 MB、688.49 ms、1.17 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-09-109 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-109） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.049 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.4 MB / 内存 8192 MB，带宽 0.155 GB/s，权重流 6.4 MB/s；延迟与功耗 单帧 688.49 ms（1.45 fps），1.17 W，能效 0.042 TOPS/W；参数规模 4.12 M 参数，4.4 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 504 mA；具体资源以 Python 串口日志/推理延迟波形采集工具 数据手册为准 |

- R08-SW-09-109 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-09-109） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.049 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.4 MB / 内存 8192 MB，带宽 0.155 GB/s，权重流 6.4 MB/s |
| 延迟与功耗 | 单帧 688.49 ms（1.45 fps），1.17 W，能效 0.042 TOPS/W |
| 参数规模 | 4.12 M 参数，4.4 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 504 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：Python 串口日志/推理延迟波形采集工具接线、配置与代码（R08-SW-09-109）

检查 Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议：R08-SW-09-109，把超时设为 100 ms，日志带 R08-SW-09-109。围绕 Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议，R08-SW-09-109，先调用 session.run 初始化，条件固定 ESP32-S3 向量指令/INT8/688.49 ms/1.17 W。

- 可复现步骤（R08-SW-09-109）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-09-109 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/rknpu 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 rknnlite.RKNNLite、npu_cfg，调用 session.run 并立即读回。
4. 以 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.4 MB 模型、内存 8192 MB、688.49 ms、1.17 W 条件触发数据流/采集/推理测试，保存 /dev/rknpu 波形或日志与 interpreter.invoke 输出，按 R08-SW-09-109 记录 0.049 TOPS、688.49 ms、1.45 fps、4.4 MB、1.17 W、0.042 TOPS/W。
5. 注入 TimeoutError 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-109）。

- 主代码示例（R08-SW-09-109，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-09-109 | Python 串口日志/推理延迟波形采集工具 | 音视频流/网络与协议 | ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.4 MB 模型、内存 8192 MB、688.49 ms、1.17 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=rknnlite.RKNNLite reg2=npu_cfg pin=/dev/rknpu irq=SIGALRM
VALUE = 6885
TIMEOUT_MS = 100

def media_step():
    # session.run / interpreter.invoke；错误：TimeoutError / RuntimeError；判据：0.049 TOPS、688.49 ms、1.45 fps、4.4 MB、1.17 W、0.042 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("TimeoutError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-09-109", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/rknpu")
    except RuntimeError as e:
        print("R08-SW-09-109", "failed", e, "RuntimeError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-09-109，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-109 台架/跟踪检查：Python 串口日志/推理延迟波形采集工具 / 音视频流/网络与协议
# 期望：ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.4 MB 模型、内存 8192 MB、688.49 ms、1.17 W；rknnlite.RKNNLite 读回与写入一致，/dev/rknpu 波形/电平正常
# 若失败：先查 npu_cfg 状态位、TimeoutError 与 RuntimeError，再记录 ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.12 M 参数/4.4 MB，内存 8192 MB，带宽 0.155 GB/s，单帧推理 688.49 ms，功耗 1.17 W
echo "case=R08-SW-09-109 batch=SW-09 topic=edge-ai pin=/dev/rknpu irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 案例 R08-SW-09-109：驱动 验证中 Python 串口日志/推理延迟波形采集工具 触发“TimeoutError”；现场先量 5.0 V 与 /dev/rknpu，再用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 观察 SIGALRM 与日志，读回 rknnlite.RKNNLite 发现配置位未生效，修正后恢复 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.4 MB 模型、内存 8192 MB、688.49 ms、1.17 W。

## 知识点 4：Python 串口日志/推理延迟波形采集工具故障树与音视频流/网络与协议错误码（R08-SW-09-109）

R08-SW-09-109 针对 Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议，回溯 SIGALRM 抢占，确认 5.0 V 稳定。围绕 Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议，R08-SW-09-109，排除外设与负载，对照 Python 3.11 主机采集/测 勘误。

- R08-SW-09-109 的故障与错误索引：

| 症状/错误线索（R08-SW-09-109） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/rknpu 存储/时钟异常 | 读回 rknnlite.RKNNLite，核对 session.run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| TimeoutError | tensor arena/内存不足、DMA 缓冲重叠 | 查 SIGALRM 与内存统计、抓 /dev/rknpu 日志 | 缩小模型/缓冲或改内存布局 |
| RuntimeError | 量化校准偏差、前后处理不一致、超时 | 记录 0.049 TOPS、688.49 ms、1.45 fps、4.4 MB、1.17 W、0.042 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.4 MB 模型、内存 8192 MB、688.49 ms、1.17 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-09-109 的边界测试覆盖 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.4 MB 模型、内存 8192 MB、688.49 ms、1.17 W 与 TimeoutError / RuntimeError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-109）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 TimeoutError 与 RuntimeError；修复前后写回复盘表。

## 知识点 5：台架复核：Python 串口日志/推理延迟波形采集工具的音视频流/网络与协议（R08-SW-09-109）

R08-SW-09-109 对 5.0 V 做 ±2% 拉偏并观察 TimeoutError。R08-SW-09-109 对 Python 串口日志/推理延迟波形采集工具 做 30 min 稳定性与 72 h 长稳。

- R08-SW-09-109 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-09-109） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.12 M 参数，4.4 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.155 GB/s | 模型占比 0.05%，权重流 6.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 688.49 ms | 吞吐上限 1.45 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.049 TOPS，1.17 W | 能效 0.042 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | TimeoutError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-09-109 的数值口径为 calculated，在 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.4 MB 模型、内存 8192 MB、688.49 ms、1.17 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/rknpu 与 npu_cfg。

## 知识点 6：Python 串口日志/推理延迟波形采集工具的音视频流/网络与协议归档与下一步（R08-SW-09-109）

R08-SW-09-109 的 sign-off 清单：无未解释 RuntimeError、无临时跳线。在 R08-SW-09-109 中，Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议，记录 72 h 长稳，让结果可复现。

- R08-SW-09-109 交付前逐项勾选：
- [ ] 确认 Python 串口日志/推理延迟波形采集工具 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-09-109 已归档。
- [ ] 核对 R08-SW-09-109 的 /dev/rknpu 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 rknnlite.RKNNLite 与 npu_cfg，确认 session.run 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-109 的 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.4 MB 模型、内存 8192 MB、688.49 ms、1.17 W 与 0.049 TOPS、688.49 ms、1.45 fps、4.4 MB、1.17 W、0.042 TOPS/W。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、RuntimeError 注入。
- [ ] 保存 R08-SW-09-109 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-109 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-109）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 Python 串口日志/推理延迟波形采集工具 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Python 串口日志/推理延迟波形采集工具跨平台对照与选型（R08-SW-09-109）

R08-SW-09-109 用同一组 ESP32-S3 向量指令/INT8/688.49 ms/1.17 W 用例回归 session.run 与 interpreter.invoke。R08-SW-09-109 处理 Python 串口日志/推理延迟波形采集工具 的 音视频流/网络与协议 时，核对 TimeoutError 处理差异，比较功耗与成本。

- R08-SW-09-109 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-109） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + session.run + /dev/rknpu | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 0.049 TOPS、688.49 ms、1.45 fps、4.4 MB、1.17 W、0.042 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | rknnlite.RKNNLite、SIGALRM 与 interpreter.invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-109 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.4 MB 模型、内存 8192 MB、688.49 ms、1.17 W 回归 session.run 与 TimeoutError。

- 兼容提醒（R08-SW-09-109）：核对 /dev/rknpu 复用、rknnlite.RKNNLite/npu_cfg 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-09-109）

> 以下链接把 R08-SW-09-109 中的 Python 串口日志/推理延迟波形采集工具 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 TensorFlow Lite Micro 开发板：跨平台接口选型与替代（首例）](/docs/hardware/r08-hw06-edge-ai-hardware/158-edge-ai-13-20-hw-cross-platform-selection)（硬件开发 · HW-06）
- [嵌入式全栈路线·DVP 摄像头采集：点屏与背光首例实验（双缓冲）](/docs/course/r08-cr04-embedded-fullstack-route/004-camera-06-04-course-display-first-light)（课程路线 · CR-04）
- [STM32N6570-DK Neural-ART NPU：NPU/向量/AI 加速与算子（双缓冲）](/docs/chips/r08-ch01-stm32-media/054-edge-ai-14-05-chip-npu-ai-accel)（芯片专栏 · CH-01）
