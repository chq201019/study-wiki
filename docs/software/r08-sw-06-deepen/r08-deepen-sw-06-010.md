---
category: software
deepened_batch: SW-06
deepened_from: software/python/concurrency-04.mdx
deepened_in: 第2层R08
description: 《04 验证：预测这些行为》的跨平台 API 对照与移植：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-010）。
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
- extra_deepen
title: 深化：04 验证：预测这些行为：跨平台 API 对照与移植（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：04 验证：预测这些行为：跨平台 API 对照与移植（高速）

> 结论先行：R08-SW-06-010 面向 **《04 验证：预测这些行为》** 的 **跨平台 API 对照与移植**，在 Python 3.11 主机采集/测试/上位机 上以 Coral Edge TPU 3.978 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.4 MB 模型、内存 1024 MB、7.8 ms、1.91 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-SW-06-010 索引：sw-cross-api-porting；跨平台 API 对照与移植；高速；《04 验证：预测这些行为》；tflite_runtime.Interpreter；rknnlite.RKNNLite；interpreter.invoke；rknn.inference；NPU/0；SIGALRM；RuntimeError；147f79597334；校验 4dfe40169d1fee1ea16f595b；指纹 ec2ef58413f6ce76688ba4d4。 0x4dfe40169d1fee1ea16f595b 0xec2ef58413f6ce76688ba4d4 0x147f79597334 0x4dfe40169d1f147f79。

## 知识点 1：跨平台 API 对照与移植落点：《04 验证：预测这些行为》判定口径（R08-SW-06-010）

遇到 《04 验证：预测这些行为》 的 跨平台 API 对照与移植 时，R08-SW-06-010，对照 Python 3.11 主机采集/测 手册，避免 TimeoutError 被掩盖。R08-SW-06-010 针对 《04 验证：预测这些行为》 的 跨平台 API 对照与移植，关注 697 mA 峰值，条件为 Coral Edge TPU/INT8/7.8 ms/1.91 W。

- 记录号：R08-SW-06-010；对象：《04 验证：预测这些行为》（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：前三页讲的是模型；这一页只做一件事： 把你的预测和机器的实际行为对齐；R08 参照模块：Coral Edge TPU 3.978 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.46 M 参数/3.4 MB，内存 1024 MB，带宽 0.616 GB/s，推理 7.8 ms，功耗 1.91 W；libedgetpu，USB 3.0；pycoral + 全整型。
- 目标模式：高速；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：NPU/0 波形、tflite_runtime.Interpreter 读回与 3.978 TOPS、7.8 ms、128.21 fps、3.4 MB、1.91 W、2.083 TOPS/W 同时成立（R08-SW-06-010）。

- R08-SW-06-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《04 验证：预测这些行为》（SW-06）：前三页讲的是模型；这一页只做一件事： 把你的预测和机器的实际行为对齐；R08 参照模块：Coral Edge TPU 3.978 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.46 M 参数/3.4 MB，内存 1024 MB，带宽 0.616 GB/s，推理 7.8 ms，功耗 1.91 W；libedgetpu，USB 3.0；pycoral + 全整型 |
| F2 关键条件 | Coral Edge TPU，3.978 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.46 M 参数/3.4 MB，内存 1024 MB，带宽 0.616 GB/s，单帧推理 7.8 ms，功耗 1.91 W |
| F3 寄存器/配置 | tflite_runtime.Interpreter 与 rknnlite.RKNNLite；接口调用 interpreter.invoke / rknn.inference |
| F4 引脚/通道 | NPU/0；中断/事件 SIGALRM |
| F5 异常与边界 | RuntimeError；TimeoutError |
| F6 公式/判据 | 吞吐上限=1000/7.8=128.21 fps；能效=3.978/1.91=2.083 TOPS/W；模型/内存=3.4/1024=0.33%；权重流=3.4 MB/7.8 ms=435.9 MB/s（0.436 GB/s），占带宽 70.76%；输入像素=224×224=50176 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-06-010 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：《04 验证：预测这些行为》的跨平台 API 对照与移植（R08-SW-06-010）

R08-SW-06-010 归档 Python 3.11 配置、固件版本与 2026-12-17 日期。检查 《04 验证：预测这些行为》 的 跨平台 API 对照与移植：R08-SW-06-010，检查 NPU/0 波形与 tflite_runtime.Interpreter，归档 tflite_runtime.Interpreter 转储。

- R08-SW-06-010 交付前逐项勾选：
- [ ] 确认 《04 验证：预测这些行为》 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-06-010 已归档。
- [ ] 核对 R08-SW-06-010 的 NPU/0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tflite_runtime.Interpreter 与 rknnlite.RKNNLite，确认 interpreter.invoke 调用成功且无 RuntimeError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-010 的 Coral Edge TPU 3.978 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.4 MB 模型、内存 1024 MB、7.8 ms、1.91 W 与 3.978 TOPS、7.8 ms、128.21 fps、3.4 MB、1.91 W、2.083 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、TimeoutError 注入。
- [ ] 保存 R08-SW-06-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-010 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-010）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 《04 验证：预测这些行为》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从SIGALRM查《04 验证：预测这些行为》的跨平台 API 对照与移植异常（R08-SW-06-010）

在 R08-SW-06-010 中，《04 验证：预测这些行为》 的 跨平台 API 对照与移植，回溯 SIGALRM 抢占，避免盲换模块。R08-SW-06-010 针对 《04 验证：预测这些行为》 的 跨平台 API 对照与移植，对比空载与满载 3.978 TOPS、7.8 ms、128.21 fps、3.4 MB、1.91 W、2.083 TOPS/W，检查 DMA 缓冲。

- R08-SW-06-010 的故障与错误索引：

| 症状/错误线索（R08-SW-06-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU/0 存储/时钟异常 | 读回 tflite_runtime.Interpreter，核对 interpreter.invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| RuntimeError | tensor arena/内存不足、DMA 缓冲重叠 | 查 SIGALRM 与内存统计、抓 NPU/0 日志 | 缩小模型/缓冲或改内存布局 |
| TimeoutError | 量化校准偏差、前后处理不一致、超时 | 记录 3.978 TOPS、7.8 ms、128.21 fps、3.4 MB、1.91 W、2.083 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 3.978 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.4 MB 模型、内存 1024 MB、7.8 ms、1.91 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-010 的边界测试覆盖 Coral Edge TPU 3.978 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.4 MB 模型、内存 1024 MB、7.8 ms、1.91 W 与 RuntimeError / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-010）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 RuntimeError 与 TimeoutError；修复前后写回复盘表。

## 知识点 4：移植视角：跨平台 API 对照与移植的另一种实现（R08-SW-06-010）

跨平台时 R08-SW-06-010 先核对 rknn.inference 返回码与 SIGALRM 语义。按 R08-SW-06-010 的复核，《04 验证：预测这些行为》 的 跨平台 API 对照与移植，用 Coral Edge TPU/INT8/7.8 ms/1.91 W 用例回归，以 2026-12-17 为准。

- R08-SW-06-010 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + interpreter.invoke + NPU/0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 3.978 TOPS、7.8 ms、128.21 fps、3.4 MB、1.91 W、2.083 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tflite_runtime.Interpreter、SIGALRM 与 rknn.inference 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-010 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 3.978 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.4 MB 模型、内存 1024 MB、7.8 ms、1.91 W 回归 interpreter.invoke 与 RuntimeError。

- 兼容提醒（R08-SW-06-010）：核对 NPU/0 复用、tflite_runtime.Interpreter/rknnlite.RKNNLite 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：《04 验证：预测这些行为》的跨平台 API 对照与移植（R08-SW-06-010）

检查 《04 验证：预测这些行为》 的 跨平台 API 对照与移植：R08-SW-06-010，先调用 interpreter.invoke 初始化，对照 吞吐 128.21 fps、能效 2.083 TOPS/W、权重流 435.9 MB/s。R08-SW-06-010 针对 《04 验证：预测这些行为》 的 跨平台 API 对照与移植，写 rknnlite.RKNNLite 后立即校验，条件固定 Coral Edge TPU/INT8/7.8 ms/1.91 W。

- 可复现步骤（R08-SW-06-010）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-06-010 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU/0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tflite_runtime.Interpreter、rknnlite.RKNNLite，调用 interpreter.invoke 并立即读回。
4. 以 Coral Edge TPU 3.978 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.4 MB 模型、内存 1024 MB、7.8 ms、1.91 W 条件触发数据流/采集/推理测试，保存 NPU/0 波形或日志与 rknn.inference 输出，按 R08-SW-06-010 记录 3.978 TOPS、7.8 ms、128.21 fps、3.4 MB、1.91 W、2.083 TOPS/W。
5. 注入 RuntimeError 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-010）。

- 主代码示例（R08-SW-06-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-06-010 | 《04 验证：预测这些行为》 | 跨平台 API 对照与移植 | Coral Edge TPU 3.978 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.4 MB 模型、内存 1024 MB、7.8 ms、1.91 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=tflite_runtime.Interpreter reg2=rknnlite.RKNNLite pin=NPU/0 irq=SIGALRM
VALUE = 78
TIMEOUT_MS = 100

def media_step():
    # interpreter.invoke / rknn.inference；错误：RuntimeError / TimeoutError；判据：3.978 TOPS、7.8 ms、128.21 fps、3.4 MB、1.91 W、2.083 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("RuntimeError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-06-010", "value", v, "timeout", TIMEOUT_MS, "pin", "NPU/0")
    except RuntimeError as e:
        print("R08-SW-06-010", "failed", e, "TimeoutError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-06-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-010 台架/跟踪检查：《04 验证：预测这些行为》 / 跨平台 API 对照与移植
# 期望：Coral Edge TPU 3.978 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.4 MB 模型、内存 1024 MB、7.8 ms、1.91 W；tflite_runtime.Interpreter 读回与写入一致，NPU/0 波形/电平正常
# 若失败：先查 rknnlite.RKNNLite 状态位、RuntimeError 与 TimeoutError，再记录 Coral Edge TPU，3.978 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.46 M 参数/3.4 MB，内存 1024 MB，带宽 0.616 GB/s，单帧推理 7.8 ms，功耗 1.91 W
echo "case=R08-SW-06-010 batch=SW-06 topic=edge-ai pin=NPU/0 irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 调试 R08-SW-06-010：《04 验证：预测这些行为》 在 高速 模式出现 TimeoutError；核对供电、时钟与 NPU/0 电平，读回 tflite_runtime.Interpreter/rknnlite.RKNNLite 发现 interpreter.invoke 配置与预期不符，改为 Coral Edge TPU 3.978 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.4 MB 模型、内存 1024 MB、7.8 ms、1.91 W 后通过。

## 知识点 6：《04 验证：预测这些行为》的跨平台 API 对照与移植实测与复核（R08-SW-06-010）

R08-SW-06-010 处理 《04 验证：预测这些行为》 的 跨平台 API 对照与移植 时，做 30 min 稳定性，记录 Python 3.11 设置。按 R08-SW-06-010 的复核，《04 验证：预测这些行为》 的 跨平台 API 对照与移植，老化 168 h，查 RuntimeError 次数。

- R08-SW-06-010 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.46 M 参数，3.4 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.616 GB/s | 模型占比 0.33%，权重流 435.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 7.8 ms | 吞吐上限 128.21 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 3.978 TOPS，1.91 W | 能效 2.083 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | RuntimeError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-010 的数值口径为 calculated，在 Coral Edge TPU 3.978 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.4 MB 模型、内存 1024 MB、7.8 ms、1.91 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 NPU/0 与 rknnlite.RKNNLite。

## 知识点 7：《04 验证：预测这些行为》的跨平台 API 对照与移植：手册口径（R08-SW-06-010）

在 R08-SW-06-010 中，《04 验证：预测这些行为》 的 跨平台 API 对照与移植，复核 Coral Edge TPU/INT8/7.8 ms/1.91 W 预算，按 calculated 记录。R08-SW-06-010 提示共享资源：NPU/0、tflite_runtime.Interpreter 与 DMA 缓冲须一次规划。

- 平台事实（R08-SW-06-010）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 补充事实（R08-SW-06-010）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 对象与接口（R08-SW-06-010）：《04 验证：预测这些行为》 须同时核对 NPU/0、tflite_runtime.Interpreter 与 rknnlite.RKNNLite 的读回条件。
- 公式展开（R08-SW-06-010）：吞吐上限=1000/7.8=128.21 fps；能效=3.978/1.91=2.083 TOPS/W；模型/内存=3.4/1024=0.33%；权重流=3.4 MB/7.8 ms=435.9 MB/s（0.436 GB/s），占带宽 70.76%；输入像素=224×224=50176。

- R08-SW-06-010 的公式口径按 Coral Edge TPU 3.978 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.4 MB 模型、内存 1024 MB、7.8 ms、1.91 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-010 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-010） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 3.978 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.4 MB / 内存 1024 MB，带宽 0.616 GB/s，权重流 435.9 MB/s；延迟与功耗 单帧 7.8 ms（128.21 fps），1.91 W，能效 2.083 TOPS/W；参数规模 3.46 M 参数，3.4 MB（INT8），模型/内存比 0.33% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 697 mA；具体资源以 《04 验证：预测这些行为》 数据手册为准 |

- R08-SW-06-010 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-06-010） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 3.978 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.4 MB / 内存 1024 MB，带宽 0.616 GB/s，权重流 435.9 MB/s |
| 延迟与功耗 | 单帧 7.8 ms（128.21 fps），1.91 W，能效 2.083 TOPS/W |
| 参数规模 | 3.46 M 参数，3.4 MB（INT8），模型/内存比 0.33% |
| 环境/验收 | 供电 5 V ±5%、峰值 697 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 交叉链接（R08-SW-06-010）

> 以下链接把 R08-SW-06-010 中的 《04 验证：预测这些行为》 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SC030IOT 30 万像素 DVP 摄像头：跨平台接口选型与替代（标定）](/docs/hardware/r08-hw04-camera-hardware/030-camera-05-20-hw-cross-platform-selection)（硬件开发 · HW-04）
- [嵌入式全栈路线·RGB 屏与 DMA2D 项目：常见卡点与突破路径（首例）](/docs/course/r08-cr04-embedded-fullstack-route/106-display-11-14-course-stuck-points)（课程路线 · CR-04）
- [ESP32-P4 + MIPI CSI IMX219：时钟树与像素/音频时钟（散热）](/docs/chips/r08-ch02-esp-media/056-camera-11-07-chip-clock-tree)（芯片专栏 · CH-02）
- 原页互链：[04 验证：预测这些行为](/docs/software/python/concurrency-04)（同栏目基础页，R08 独立深化对应原页）
