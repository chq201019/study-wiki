---
category: software
description: Python 串口日志/推理延迟波形采集工具的低功耗采集与唤醒策略：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-048）。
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
- topic/rtos
- rtos
- platform/python
- new
title: Python 串口日志/推理延迟波形采集工具：低功耗采集与唤醒策略（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Python 串口日志/推理延迟波形采集工具：低功耗采集与唤醒策略（压测）

> 适用边界：R08-SW-09-048 讨论 Python 串口日志/推理延迟波形采集工具 的 低功耗采集与唤醒策略，ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.23 M 参数/4.29 MB，内存 8192 MB，带宽 0.163 GB/s，单帧推理 651.56 ms，功耗 1.21 W，超出边界须按新条件重算。

R08-SW-09-048 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；压测；Python 串口日志/推理延迟波形采集工具；onnxruntime.InferenceSession；tflite_runtime.Interpreter；interpreter.invoke；np.argmax；/dev/rknpu；selectors.EpollSelector；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；efe947bc215d；校验 353cf92f8a5a472358b85568；指纹 1c4de54801f65f2f11626a48。 0x353cf92f8a5a472358b85568 0x1c4de54801f65f2f11626a48 0xefe947bc215d 0x353cf92f8a5aefe947。

## 知识点 1：低功耗采集与唤醒策略落点：Python 串口日志/推理延迟波形采集工具判定口径（R08-SW-09-048）

检查 Python 串口日志/推理延迟波形采集工具 的 低功耗采集与唤醒策略：R08-SW-09-048，固定 ESP32-S3 向量指令/INT8/651.56 ms/1.21 W 边界，同步 Python 3.11 日志。R08-SW-09-048 针对 Python 串口日志/推理延迟波形采集工具 的 低功耗采集与唤醒策略，建立 Python 串口日志/推理延迟波形采集工具 基线，按 datasheet 留痕。

- 记录号：R08-SW-09-048；对象：Python 串口日志/推理延迟波形采集工具（SW-09 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.23 M 参数/4.29 MB，内存 8192 MB，带宽 0.163 GB/s，推理 651.56 ms，功耗 1.21 W；8 MB PSRAM，ESP-DL；pyserial + matplotlib。
- 目标模式：压测；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/rknpu 波形、onnxruntime.InferenceSession 读回与 0.05 TOPS、651.56 ms、1.53 fps、4.29 MB、1.21 W、0.041 TOPS/W 同时成立（R08-SW-09-048）。

- R08-SW-09-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 串口日志/推理延迟波形采集工具（SW-09）：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.23 M 参数/4.29 MB，内存 8192 MB，带宽 0.163 GB/s，推理 651.56 ms，功耗 1.21 W；8 MB PSRAM，ESP-DL；pyserial + matplotlib |
| F2 关键条件 | ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.23 M 参数/4.29 MB，内存 8192 MB，带宽 0.163 GB/s，单帧推理 651.56 ms，功耗 1.21 W |
| F3 寄存器/配置 | onnxruntime.InferenceSession 与 tflite_runtime.Interpreter；接口调用 interpreter.invoke / np.argmax |
| F4 引脚/通道 | /dev/rknpu；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；TimeoutError |
| F6 公式/判据 | 吞吐上限=1000/651.56=1.53 fps；能效=0.05/1.21=0.041 TOPS/W；模型/内存=4.29/8192=0.05%；权重流=4.29 MB/651.56 ms=6.6 MB/s（0.007 GB/s），占带宽 4.04%；输入像素=224×224=50176 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-09-048 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：低功耗采集与唤醒策略与tflite_runtime.Interpreter（R08-SW-09-048）

遇到 Python 串口日志/推理延迟波形采集工具 的 低功耗采集与唤醒策略 时，R08-SW-09-048，回到最小配置复现，补测 TimeoutError 回归。R08-SW-09-048 针对 Python 串口日志/推理延迟波形采集工具 的 低功耗采集与唤醒策略，回溯 selectors.EpollSelector 抢占，确认 5.0 V 稳定。

- R08-SW-09-048 的故障与错误索引：

| 症状/错误线索（R08-SW-09-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/rknpu 存储/时钟异常 | 读回 onnxruntime.InferenceSession，核对 interpreter.invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | tensor arena/内存不足、DMA 缓冲重叠 | 查 selectors.EpollSelector 与内存统计、抓 /dev/rknpu 日志 | 缩小模型/缓冲或改内存布局 |
| TimeoutError | 量化校准偏差、前后处理不一致、超时 | 记录 0.05 TOPS、651.56 ms、1.53 fps、4.29 MB、1.21 W、0.041 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.29 MB 模型、内存 8192 MB、651.56 ms、1.21 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-09-048 的边界测试覆盖 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.29 MB 模型、内存 8192 MB、651.56 ms、1.21 W 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-048）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 TimeoutError；修复前后写回复盘表。

## 知识点 3：台架复核：Python 串口日志/推理延迟波形采集工具的低功耗采集与唤醒策略（R08-SW-09-048）

在 R08-SW-09-048 中先校准时基与触发电平，再测 0.05 TOPS、651.56 ms、1.53 fps、4.29 MB、1.21 W、0.041 TOPS/W。在 R08-SW-09-048 中，Python 串口日志/推理延迟波形采集工具 的 低功耗采集与唤醒策略，保存 /dev/rknpu 波形与 CSV，保留原始 CSV。

- R08-SW-09-048 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-09-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.23 M 参数，4.29 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.163 GB/s | 模型占比 0.05%，权重流 6.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 651.56 ms | 吞吐上限 1.53 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.05 TOPS，1.21 W | 能效 0.041 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-09-048 的数值口径为 datasheet，在 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.29 MB 模型、内存 8192 MB、651.56 ms、1.21 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/rknpu 与 tflite_runtime.Interpreter。

## 知识点 4：Python 串口日志/推理延迟波形采集工具的压测实现与代码（R08-SW-09-048）

遇到 Python 串口日志/推理延迟波形采集工具 的 低功耗采集与唤醒策略 时，R08-SW-09-048，先调用 interpreter.invoke 初始化，条件固定 ESP32-S3 向量指令/INT8/651.56 ms/1.21 W。对 Python 串口日志/推理延迟波形采集工具 的 低功耗采集与唤醒策略，R08-SW-09-048，核对 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 返回分支，保存 Python 3.11 输出。

- 可复现步骤（R08-SW-09-048）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-09-048 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/rknpu 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 onnxruntime.InferenceSession、tflite_runtime.Interpreter，调用 interpreter.invoke 并立即读回。
4. 以 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.29 MB 模型、内存 8192 MB、651.56 ms、1.21 W 条件触发数据流/采集/推理测试，保存 /dev/rknpu 波形或日志与 np.argmax 输出，按 R08-SW-09-048 记录 0.05 TOPS、651.56 ms、1.53 fps、4.29 MB、1.21 W、0.041 TOPS/W。
5. 注入 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-048）。

- 主代码示例（R08-SW-09-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-SW-09-048 | Python 串口日志/推理延迟波形采集工具 | 低功耗采集与唤醒策略 | ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.29 MB 模型、内存 8192 MB、651.56 ms、1.21 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=onnxruntime.InferenceSession reg2=tflite_runtime.Interpreter pin=/dev/rknpu irq=selectors.EpollSelector
VALUE = 6516
TIMEOUT_MS = 100

def media_step():
    # interpreter.invoke / np.argmax；错误：onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / TimeoutError；判据：0.05 TOPS、651.56 ms、1.53 fps、4.29 MB、1.21 W、0.041 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-09-048", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/rknpu")
    except RuntimeError as e:
        print("R08-SW-09-048", "failed", e, "TimeoutError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-09-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-048 台架/跟踪检查：Python 串口日志/推理延迟波形采集工具 / 低功耗采集与唤醒策略
# 期望：ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.29 MB 模型、内存 8192 MB、651.56 ms、1.21 W；onnxruntime.InferenceSession 读回与写入一致，/dev/rknpu 波形/电平正常
# 若失败：先查 tflite_runtime.Interpreter 状态位、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 TimeoutError，再记录 ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.23 M 参数/4.29 MB，内存 8192 MB，带宽 0.163 GB/s，单帧推理 651.56 ms，功耗 1.21 W
echo "case=R08-SW-09-048 batch=SW-09 topic=edge-ai pin=/dev/rknpu irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 现场 R08-SW-09-048：Python 串口日志/推理延迟波形采集工具 的 压测 版本首次运行报 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；检查发现 /dev/rknpu 复用与默认配置冲突、onnxruntime.InferenceSession 写入顺序错误，按 np.argmax→interpreter.invoke 修正并复测。

## 知识点 5：低功耗采集与唤醒策略最终检查：Python 串口日志/推理延迟波形采集工具（R08-SW-09-048）

就 Python 串口日志/推理延迟波形采集工具 的 低功耗采集与唤醒策略 而言，R08-SW-09-048，写明 onnxruntime.InferenceSession 敏感位，附 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 失败现场。R08-SW-09-048 建立月度回归，覆盖 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、TimeoutError 与 0.05 TOPS、651.56 ms、1.53 fps、4.29 MB、1.21 W、0.041 TOPS/W。

- R08-SW-09-048 交付前逐项勾选：
- [ ] 确认 Python 串口日志/推理延迟波形采集工具 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-09-048 已归档。
- [ ] 核对 R08-SW-09-048 的 /dev/rknpu 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 onnxruntime.InferenceSession 与 tflite_runtime.Interpreter，确认 interpreter.invoke 调用成功且无 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-048 的 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.29 MB 模型、内存 8192 MB、651.56 ms、1.21 W 与 0.05 TOPS、651.56 ms、1.53 fps、4.29 MB、1.21 W、0.041 TOPS/W。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、TimeoutError 注入。
- [ ] 保存 R08-SW-09-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-048 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-048）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 Python 串口日志/推理延迟波形采集工具 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Python 串口日志/推理延迟波形采集工具原理：低功耗采集与唤醒策略与tflite_runtime.Interpreter（R08-SW-09-048）

对 Python 串口日志/推理延迟波形采集工具 的 低功耗采集与唤醒策略，R08-SW-09-048，检查共享资源竞争，读回 tflite_runtime.Interpreter 确认。检查 Python 串口日志/推理延迟波形采集工具 的 低功耗采集与唤醒策略：R08-SW-09-048，映射到帧/样本/张量，保留 2% 余量。

- 平台事实（R08-SW-09-048）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 补充事实（R08-SW-09-048）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 对象与接口（R08-SW-09-048）：Python 串口日志/推理延迟波形采集工具 须同时核对 /dev/rknpu、onnxruntime.InferenceSession 与 tflite_runtime.Interpreter 的读回条件。
- 公式展开（R08-SW-09-048）：吞吐上限=1000/651.56=1.53 fps；能效=0.05/1.21=0.041 TOPS/W；模型/内存=4.29/8192=0.05%；权重流=4.29 MB/651.56 ms=6.6 MB/s（0.007 GB/s），占带宽 4.04%；输入像素=224×224=50176。

- R08-SW-09-048 的公式口径按 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.29 MB 模型、内存 8192 MB、651.56 ms、1.21 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-09-048 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-048） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.05 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.29 MB / 内存 8192 MB，带宽 0.163 GB/s，权重流 6.6 MB/s；延迟与功耗 单帧 651.56 ms（1.53 fps），1.21 W，能效 0.041 TOPS/W；参数规模 4.23 M 参数，4.29 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 515 mA；具体资源以 Python 串口日志/推理延迟波形采集工具 数据手册为准 |

- R08-SW-09-048 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-09-048） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.05 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.29 MB / 内存 8192 MB，带宽 0.163 GB/s，权重流 6.6 MB/s |
| 延迟与功耗 | 单帧 651.56 ms（1.53 fps），1.21 W，能效 0.041 TOPS/W |
| 参数规模 | 4.23 M 参数，4.29 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 515 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：Python 串口日志/推理延迟波形采集工具的压测版本差异与兼容（R08-SW-09-048）

R08-SW-09-048 建议用板级适配层隔离 interpreter.invoke 与 /dev/rknpu 差异。选型前提（R08-SW-09-048）：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.23 M 参数/4.29 MB，内存 8192 MB，带宽 0.163 GB/s，推理 651.56 ms，功耗 1.21 W，并满足 ESP32-S3 向量指令/INT8/651.56 ms/1.21 W。

- R08-SW-09-048 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + interpreter.invoke + /dev/rknpu | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 0.05 TOPS、651.56 ms、1.53 fps、4.29 MB、1.21 W、0.041 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | onnxruntime.InferenceSession、selectors.EpollSelector 与 np.argmax 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-048 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.29 MB 模型、内存 8192 MB、651.56 ms、1.21 W 回归 interpreter.invoke 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。

- 兼容提醒（R08-SW-09-048）：核对 /dev/rknpu 复用、onnxruntime.InferenceSession/tflite_runtime.Interpreter 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-09-048）

> 以下链接把 R08-SW-09-048 中的 Python 串口日志/推理延迟波形采集工具 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7796 4.0 英寸 320×480 SPI 屏：量产校准与测试治具（低功耗）](/docs/hardware/r08-hw05-power-backlight-thermal/111-display-05-19-hw-production-calibration)（硬件开发 · HW-05）
- [边缘 AI 路线·Edge TPU 全整型部署：项目里程碑与作品交付（干扰）](/docs/course/r08-cr08-edge-ai-route/066-edge-ai-08-12-course-project-milestone)（课程路线 · CR-08）
- [ATmega328P + SSD1306 I2C OLED：GPU/DMA2D/2D 图形加速（故障）](/docs/chips/r08-ch05-avr-8051-msp430/032-display-01-04-chip-gpu-dma2d)（芯片专栏 · CH-05）
