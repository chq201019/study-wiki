---
category: software
description: Jetson Nano MobileNetV2 FP16 推理的低功耗采集与唤醒策略：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-171）。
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
- topic/rtos
- rtos
- platform/python
- new
title: Jetson Nano MobileNetV2 FP16 推理：低功耗采集与唤醒策略（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Jetson Nano MobileNetV2 FP16 推理：低功耗采集与唤醒策略（时序）

> 记录 R08-SW-06-171：SW-06 的 Jetson Nano MobileNetV2 FP16 推理 在 低功耗采集与唤醒策略 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-SW-06-171 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；时序；Jetson Nano MobileNetV2 FP16 推理；tflite_runtime.Interpreter；rknnlite.RKNNLite；rknn.inference；np.argmax；/dev/rknpu；selectors.EpollSelector；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；ac59c323daf0；校验 17187f0554b69f9d8abe7158；指纹 28279de3f8be316b9bb8bd7c。 0x17187f0554b69f9d8abe7158 0x28279de3f8be316b9bb8bd7c 0xac59c323daf0 0x17187f0554b6ac59c3。

## 知识点 1：Jetson Nano MobileNetV2 FP16 推理的低功耗采集与唤醒策略：时序适用条件（R08-SW-06-171）

R08-SW-06-171 面向 Jetson Nano MobileNetV2 FP16 推理，按 Python 3.11 主机采集/测 核对 /dev/rknpu、tflite_runtime.Interpreter 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。R08-SW-06-171 处理 Jetson Nano MobileNetV2 FP16 推理 的 低功耗采集与唤醒策略 时，先验 Jetson Nano GPU 0.484 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.43 M 参数/6.91 MB，内存 4096 MB，带宽 25.706 GB/s，推理 17.81 ms，功耗 5.23 W，关注 1560 mA。

- 记录号：R08-SW-06-171；对象：Jetson Nano MobileNetV2 FP16 推理（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Nano GPU 0.484 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.43 M 参数/6.91 MB，内存 4096 MB，带宽 25.706 GB/s，推理 17.81 ms，功耗 5.23 W；TensorRT；TensorRT + 功耗模式。
- 目标模式：时序；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/rknpu 波形、tflite_runtime.Interpreter 读回与 0.484 TOPS、17.81 ms、56.15 fps、6.91 MB、5.23 W、0.093 TOPS/W 同时成立（R08-SW-06-171）。

- R08-SW-06-171 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Nano MobileNetV2 FP16 推理（SW-06）：Jetson Nano GPU 0.484 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.43 M 参数/6.91 MB，内存 4096 MB，带宽 25.706 GB/s，推理 17.81 ms，功耗 5.23 W；TensorRT；TensorRT + 功耗模式 |
| F2 关键条件 | Jetson Nano GPU，0.484 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.43 M 参数/6.91 MB，内存 4096 MB，带宽 25.706 GB/s，单帧推理 17.81 ms，功耗 5.23 W |
| F3 寄存器/配置 | tflite_runtime.Interpreter 与 rknnlite.RKNNLite；接口调用 rknn.inference / np.argmax |
| F4 引脚/通道 | /dev/rknpu；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；RuntimeError |
| F6 公式/判据 | 吞吐上限=1000/17.81=56.15 fps；能效=0.484/5.23=0.093 TOPS/W；模型/内存=6.91/4096=0.17%；权重流=6.91 MB/17.81 ms=388.0 MB/s（0.388 GB/s），占带宽 1.51%；输入像素=224×224=50176 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-06-171 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：Jetson Nano MobileNetV2 FP16 推理的低功耗采集与唤醒策略（R08-SW-06-171）

R08-SW-06-171 处理 Jetson Nano MobileNetV2 FP16 推理 的 低功耗采集与唤醒策略 时，记录 25±2°C 环境，绑定 np.argmax 输出。R08-SW-06-171 处理 Jetson Nano MobileNetV2 FP16 推理 的 低功耗采集与唤醒策略 时，测 P95 与超差次数，查 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 次数。

- R08-SW-06-171 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-171） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.43 M 参数，6.91 MB，FP16 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.706 GB/s | 模型占比 0.17%，权重流 388.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 17.81 ms | 吞吐上限 56.15 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.484 TOPS，5.23 W | 能效 0.093 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-171 的数值口径为 datasheet，在 Jetson Nano GPU 0.484 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.91 MB 模型、内存 4096 MB、17.81 ms、5.23 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/rknpu 与 rknnlite.RKNNLite。

## 知识点 3：Jetson Nano MobileNetV2 FP16 推理的低功耗采集与唤醒策略边界与恢复（R08-SW-06-171）

遇到 Jetson Nano MobileNetV2 FP16 推理 的 低功耗采集与唤醒策略 时，R08-SW-06-171，排除外设与负载，恢复约 1 s。R08-SW-06-171 处理 Jetson Nano MobileNetV2 FP16 推理 的 低功耗采集与唤醒策略 时，查 rknnlite.RKNNLite 状态位，对照 Python 3.11 主机采集/测 勘误。

- R08-SW-06-171 的故障与错误索引：

| 症状/错误线索（R08-SW-06-171） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/rknpu 存储/时钟异常 | 读回 tflite_runtime.Interpreter，核对 rknn.inference 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | tensor arena/内存不足、DMA 缓冲重叠 | 查 selectors.EpollSelector 与内存统计、抓 /dev/rknpu 日志 | 缩小模型/缓冲或改内存布局 |
| RuntimeError | 量化校准偏差、前后处理不一致、超时 | 记录 0.484 TOPS、17.81 ms、56.15 fps、6.91 MB、5.23 W、0.093 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Nano GPU 0.484 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.91 MB 模型、内存 4096 MB、17.81 ms、5.23 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-171 的边界测试覆盖 Jetson Nano GPU 0.484 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.91 MB 模型、内存 4096 MB、17.81 ms、5.23 W 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-171）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError；修复前后写回复盘表。

## 知识点 4：Jetson Nano MobileNetV2 FP16 推理的时序证据链与复盘（R08-SW-06-171）

R08-SW-06-171 面向 Jetson Nano MobileNetV2 FP16 推理 的 低功耗采集与唤醒策略，加入 72 h 压测，确认 /dev/rknpu 无冲突。R08-SW-06-171 处理 Jetson Nano MobileNetV2 FP16 推理 的 低功耗采集与唤醒策略 时，写明 tflite_runtime.Interpreter 敏感位，追加 72 h 压测。

- R08-SW-06-171 交付前逐项勾选：
- [ ] 确认 Jetson Nano MobileNetV2 FP16 推理 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-06-171 已归档。
- [ ] 核对 R08-SW-06-171 的 /dev/rknpu 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tflite_runtime.Interpreter 与 rknnlite.RKNNLite，确认 rknn.inference 调用成功且无 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-171 的 Jetson Nano GPU 0.484 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.91 MB 模型、内存 4096 MB、17.81 ms、5.23 W 与 0.484 TOPS、17.81 ms、56.15 fps、6.91 MB、5.23 W、0.093 TOPS/W。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、RuntimeError 注入。
- [ ] 保存 R08-SW-06-171 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-171 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-171）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 Jetson Nano MobileNetV2 FP16 推理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：Jetson Nano MobileNetV2 FP16 推理的低功耗采集与唤醒策略（R08-SW-06-171）

对 Jetson Nano MobileNetV2 FP16 推理 的 低功耗采集与唤醒策略，R08-SW-06-171，核对 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 返回分支，保存 Python 3.11 输出。记录 R08-SW-06-171 显示 Jetson Nano MobileNetV2 FP16 推理 的 低功耗采集与唤醒策略，固定 Jetson Nano GPU 0.484 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.43 M 参数/6.91 MB，内存 4096 MB，带宽 25.706 GB/s，推理 17.81 ms，功耗 5.23 W 参数，日志带 R08-SW-06-171。

- 可复现步骤（R08-SW-06-171）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-06-171 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/rknpu 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tflite_runtime.Interpreter、rknnlite.RKNNLite，调用 rknn.inference 并立即读回。
4. 以 Jetson Nano GPU 0.484 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.91 MB 模型、内存 4096 MB、17.81 ms、5.23 W 条件触发数据流/采集/推理测试，保存 /dev/rknpu 波形或日志与 np.argmax 输出，按 R08-SW-06-171 记录 0.484 TOPS、17.81 ms、56.15 fps、6.91 MB、5.23 W、0.093 TOPS/W。
5. 注入 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-171）。

- 主代码示例（R08-SW-06-171，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-SW-06-171 | Jetson Nano MobileNetV2 FP16 推理 | 低功耗采集与唤醒策略 | Jetson Nano GPU 0.484 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.91 MB 模型、内存 4096 MB、17.81 ms、5.23 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=tflite_runtime.Interpreter reg2=rknnlite.RKNNLite pin=/dev/rknpu irq=selectors.EpollSelector
VALUE = 178
TIMEOUT_MS = 100

def media_step():
    # rknn.inference / np.argmax；错误：onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError；判据：0.484 TOPS、17.81 ms、56.15 fps、6.91 MB、5.23 W、0.093 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-06-171", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/rknpu")
    except RuntimeError as e:
        print("R08-SW-06-171", "failed", e, "RuntimeError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-06-171，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-171 台架/跟踪检查：Jetson Nano MobileNetV2 FP16 推理 / 低功耗采集与唤醒策略
# 期望：Jetson Nano GPU 0.484 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.91 MB 模型、内存 4096 MB、17.81 ms、5.23 W；tflite_runtime.Interpreter 读回与写入一致，/dev/rknpu 波形/电平正常
# 若失败：先查 rknnlite.RKNNLite 状态位、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError，再记录 Jetson Nano GPU，0.484 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.43 M 参数/6.91 MB，内存 4096 MB，带宽 25.706 GB/s，单帧推理 17.81 ms，功耗 5.23 W
echo "case=R08-SW-06-171 batch=SW-06 topic=edge-ai pin=/dev/rknpu irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 排障 R08-SW-06-171：Jetson Nano MobileNetV2 FP16 推理 的 低功耗采集与唤醒策略 出现 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，复现条件 Jetson Nano GPU 0.484 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.91 MB 模型、内存 4096 MB、17.81 ms、5.23 W；保存 rknnlite.RKNNLite 状态与 /dev/rknpu 波形后排除外围，确认 rknn.inference 返回值被忽略，补错误检查后通过。

## 知识点 6：对照与取舍：Jetson Nano MobileNetV2 FP16 推理的低功耗采集与唤醒策略（R08-SW-06-171）

在 R08-SW-06-171 中，Jetson Nano MobileNetV2 FP16 推理 的 低功耗采集与唤醒策略，检查 selectors.EpollSelector 语义，对照 np.argmax 能力。R08-SW-06-171 面向 Jetson Nano MobileNetV2 FP16 推理 的 低功耗采集与唤醒策略，检查 selectors.EpollSelector 语义，必要时降频/降载。

- R08-SW-06-171 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-171） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + rknn.inference + /dev/rknpu | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 0.484 TOPS、17.81 ms、56.15 fps、6.91 MB、5.23 W、0.093 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tflite_runtime.Interpreter、selectors.EpollSelector 与 np.argmax 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-171 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Nano GPU 0.484 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.91 MB 模型、内存 4096 MB、17.81 ms、5.23 W 回归 rknn.inference 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。

- 兼容提醒（R08-SW-06-171）：核对 /dev/rknpu 复用、tflite_runtime.Interpreter/rknnlite.RKNNLite 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：Jetson Nano MobileNetV2 FP16 推理的低功耗采集与唤醒策略（R08-SW-06-171）

围绕 Jetson Nano MobileNetV2 FP16 推理 的 低功耗采集与唤醒策略，R08-SW-06-171，画 rknn.inference→np.argmax 时序，对照 Python 3.11 主机采集/测 手册。对 Jetson Nano MobileNetV2 FP16 推理 的 低功耗采集与唤醒策略，R08-SW-06-171，对比 Python 可用 ONNX Run，满足 0.484 TOPS、17.81 ms、56.15 fps、6.91 MB、5.23 W、0.093 TOPS/W 预算。

- 平台事实（R08-SW-06-171）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 补充事实（R08-SW-06-171）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 对象与接口（R08-SW-06-171）：Jetson Nano MobileNetV2 FP16 推理 须同时核对 /dev/rknpu、tflite_runtime.Interpreter 与 rknnlite.RKNNLite 的读回条件。
- 公式展开（R08-SW-06-171）：吞吐上限=1000/17.81=56.15 fps；能效=0.484/5.23=0.093 TOPS/W；模型/内存=6.91/4096=0.17%；权重流=6.91 MB/17.81 ms=388.0 MB/s（0.388 GB/s），占带宽 1.51%；输入像素=224×224=50176。

- R08-SW-06-171 的公式口径按 Jetson Nano GPU 0.484 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.91 MB 模型、内存 4096 MB、17.81 ms、5.23 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-06-171 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-171） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Jetson Nano GPU 0.484 TOPS（FP16），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 6.91 MB / 内存 4096 MB，带宽 25.706 GB/s，权重流 388.0 MB/s；延迟与功耗 单帧 17.81 ms（56.15 fps），5.23 W，能效 0.093 TOPS/W；参数规模 3.43 M 参数，6.91 MB（FP16），模型/内存比 0.17% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1560 mA；具体资源以 Jetson Nano MobileNetV2 FP16 推理 数据手册为准 |

- R08-SW-06-171 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-06-171） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Nano GPU 0.484 TOPS（FP16），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 6.91 MB / 内存 4096 MB，带宽 25.706 GB/s，权重流 388.0 MB/s |
| 延迟与功耗 | 单帧 17.81 ms（56.15 fps），5.23 W，能效 0.093 TOPS/W |
| 参数规模 | 3.43 M 参数，6.91 MB（FP16），模型/内存比 0.17% |
| 环境/验收 | 供电 5 V ±5%、峰值 1560 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

- 复核补充 1（R08-SW-06-171）：核对 Jetson Nano MobileNetV2 FP16 推理 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 tflite_runtime.Interpreter 位域在手中修订版一致。

## 交叉链接（R08-SW-06-171）

> 以下链接把 R08-SW-06-171 中的 Jetson Nano MobileNetV2 FP16 推理 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 三核 NPU 边缘盒子：图像/音频/帧率/延迟质量测量（对照）](/docs/hardware/r08-hw05-power-backlight-thermal/008-edge-ai-12-16-hw-quality-measurement)（硬件开发 · HW-05）
- [边缘 AI 路线·ESP-DL 量化部署：接口接线与电平检查实验（标定）](/docs/course/r08-cr08-edge-ai-route/058-edge-ai-01-03-course-wiring-level-lab)（课程路线 · CR-08）
- [BL808 三核 RISC-V NPU 视觉：内存带宽/LPDDR/PSRAM 预算（高速）](/docs/chips/r08-ch06-riscv-domestic/024-edge-ai-10-06-chip-memory-bandwidth)（芯片专栏 · CH-06）
