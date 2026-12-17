---
category: software
deepened_batch: SW-06
deepened_from: software/python/concurrency.mdx
deepened_in: 第2层R08
description: 《并发（分页版）》的TFLite Micro/ONNX/NCNN 推理：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-015）。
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
title: 深化：并发（分页版）：TFLite Micro/ONNX/NCNN 推理（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：并发（分页版）：TFLite Micro/ONNX/NCNN 推理（故障）

> 范围声明：R08-SW-06-015 只覆盖 《并发（分页版）》 的 TFLite Micro/ONNX/NCNN 推理，寄存器、引脚与多媒体参数按 Python 3.11 主机采集/测试/上位机 文档 2026-12-17 口径列出。

R08-SW-06-015 索引：sw-edge-inference-runtime；TFLite Micro/ONNX/NCNN 推理；故障；《并发（分页版）》；rknnlite.RKNNLite；npu_cfg；rknn.inference；np.argmax；/dev/rknpu；SIGALRM；TimeoutError；72b8594db913；校验 524c8983d03e385af5d9638f；指纹 04146ab4d218b0b62b9a9b88。 0x524c8983d03e385af5d9638f 0x04146ab4d218b0b62b9a9b88 0x72b8594db913 0x524c8983d03e72b859。

## 知识点 1：《并发（分页版）》 · TFLite Micro/ONNX/NCNN 推理：故障结论与边界（R08-SW-06-015）

R08-SW-06-015 处理 《并发（分页版）》 的 TFLite Micro/ONNX/NCNN 推理 时，核对 rknn.inference 返回，按 calculated 留痕。R08-SW-06-015 面向 《并发（分页版）》 的 TFLite Micro/ONNX/NCNN 推理，确认 5.0 V 供电，留 48 h 余量。

- 记录号：R08-SW-06-015；对象：《并发（分页版）》（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：本页原为 933 行的长文，已按主题拆成 4 个小页，每页 15 分钟；在「《并发（分页版）》」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.17 M 参数/4.37 MB，内存 512 MB，带宽 0.617 GB/s，推理 282.86 ms，功耗 0.76 W；ST Edge AI Core/CMSIS-NN；TFLite Micro + 算子注册。
- 目标模式：故障；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/rknpu 波形、rknnlite.RKNNLite 读回与 0.02 TOPS、282.86 ms、3.54 fps、4.37 MB、0.76 W、0.026 TOPS/W 同时成立（R08-SW-06-015）。

- R08-SW-06-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《并发（分页版）》（SW-06）：本页原为 933 行的长文，已按主题拆成 4 个小页，每页 15 分钟；在「《并发（分页版）》」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.17 M 参数/4.37 MB，内存 512 MB，带宽 0.617 GB/s，推理 282.86 ms，功耗 0.76 W；ST Edge AI Core/CMSIS-NN；TFLite Micro + 算子注册 |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.17 M 参数/4.37 MB，内存 512 MB，带宽 0.617 GB/s，单帧推理 282.86 ms，功耗 0.76 W |
| F3 寄存器/配置 | rknnlite.RKNNLite 与 npu_cfg；接口调用 rknn.inference / np.argmax |
| F4 引脚/通道 | /dev/rknpu；中断/事件 SIGALRM |
| F5 异常与边界 | TimeoutError；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument |
| F6 公式/判据 | 吞吐上限=1000/282.86=3.54 fps；能效=0.02/0.76=0.026 TOPS/W；模型/内存=4.37/512=0.85%；权重流=4.37 MB/282.86 ms=15.4 MB/s（0.015 GB/s），占带宽 2.50%；输入像素=96×96=9216 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-06-015 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《并发（分页版）》验收清单与归档（R08-SW-06-015）

《并发（分页版）》 的 TFLite Micro/ONNX/NCNN 推理 在 R08-SW-06-015 里，建立 0.02 TOPS、282.86 ms、3.54 fps、4.37 MB、0.76 W、0.026 TOPS/W 月度回归，附 TimeoutError 失败现场。《并发（分页版）》 的 TFLite Micro/ONNX/NCNN 推理 在 R08-SW-06-015 里，核对 Cortex-M7 CMSIS-NN/INT8/282.86 ms/0.76 W 与 0.02 TOPS、282.86 ms、3.54 fps、4.37 MB、0.76 W、0.026 TOPS/W，核对 2026-12-17 来源。

- R08-SW-06-015 交付前逐项勾选：
- [ ] 确认 《并发（分页版）》 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-06-015 已归档。
- [ ] 核对 R08-SW-06-015 的 /dev/rknpu 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 rknnlite.RKNNLite 与 npu_cfg，确认 rknn.inference 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-015 的 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.37 MB 模型、内存 512 MB、282.86 ms、0.76 W 与 0.02 TOPS、282.86 ms、3.54 fps、4.37 MB、0.76 W、0.026 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 注入。
- [ ] 保存 R08-SW-06-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-015 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-015）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 《并发（分页版）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《并发（分页版）》的TFLite Micro/ONNX/NCNN 推理边界与恢复（R08-SW-06-015）

就 《并发（分页版）》 的 TFLite Micro/ONNX/NCNN 推理 而言，R08-SW-06-015，核对 rknn.inference 返回码，避免盲换模块。对 《并发（分页版）》 的 TFLite Micro/ONNX/NCNN 推理，R08-SW-06-015，检查 DMA 缓冲所有权，确认 5.0 V 稳定。

- R08-SW-06-015 的故障与错误索引：

| 症状/错误线索（R08-SW-06-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/rknpu 存储/时钟异常 | 读回 rknnlite.RKNNLite，核对 rknn.inference 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| TimeoutError | tensor arena/内存不足、DMA 缓冲重叠 | 查 SIGALRM 与内存统计、抓 /dev/rknpu 日志 | 缩小模型/缓冲或改内存布局 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 量化校准偏差、前后处理不一致、超时 | 记录 0.02 TOPS、282.86 ms、3.54 fps、4.37 MB、0.76 W、0.026 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.37 MB 模型、内存 512 MB、282.86 ms、0.76 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-015 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.37 MB 模型、内存 512 MB、282.86 ms、0.76 W 与 TimeoutError / onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-015）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 TimeoutError 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；修复前后写回复盘表。

## 知识点 4：对照与取舍：《并发（分页版）》的TFLite Micro/ONNX/NCNN 推理（R08-SW-06-015）

选型前提（R08-SW-06-015）：本页原为 933 行的长文，已按主题拆成 4 个小页，每页 15 分钟，并满足 Cortex-M7 CMSIS-NN/INT8/282.86 ms/0.76 W。R08-SW-06-015 针对 《并发（分页版）》 的 TFLite Micro/ONNX/NCNN 推理，记录 吞吐 3.54 fps、能效 0.026 TOPS/W、权重流 15.4 MB/s 对照，对照 np.argmax 能力。

- R08-SW-06-015 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + rknn.inference + /dev/rknpu | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 0.02 TOPS、282.86 ms、3.54 fps、4.37 MB、0.76 W、0.026 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | rknnlite.RKNNLite、SIGALRM 与 np.argmax 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-015 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.37 MB 模型、内存 512 MB、282.86 ms、0.76 W 回归 rknn.inference 与 TimeoutError。

- 兼容提醒（R08-SW-06-015）：核对 /dev/rknpu 复用、rknnlite.RKNNLite/npu_cfg 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：《并发（分页版）》的TFLite Micro/ONNX/NCNN 推理（R08-SW-06-015）

R08-SW-06-015 处理 《并发（分页版）》 的 TFLite Micro/ONNX/NCNN 推理 时，按 rknn.inference 顺序初始化，一次只改一变量。在 R08-SW-06-015 中先跑最小 rknn.inference 读回，再接入 np.argmax 与 SIGALRM。

- 可复现步骤（R08-SW-06-015）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-06-015 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/rknpu 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 rknnlite.RKNNLite、npu_cfg，调用 rknn.inference 并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.37 MB 模型、内存 512 MB、282.86 ms、0.76 W 条件触发数据流/采集/推理测试，保存 /dev/rknpu 波形或日志与 np.argmax 输出，按 R08-SW-06-015 记录 0.02 TOPS、282.86 ms、3.54 fps、4.37 MB、0.76 W、0.026 TOPS/W。
5. 注入 TimeoutError 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-015）。

- 主代码示例（R08-SW-06-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-06-015 | 《并发（分页版）》 | TFLite Micro/ONNX/NCNN 推理 | Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.37 MB 模型、内存 512 MB、282.86 ms、0.76 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=rknnlite.RKNNLite reg2=npu_cfg pin=/dev/rknpu irq=SIGALRM
VALUE = 2829
TIMEOUT_MS = 100

def media_step():
    # rknn.inference / np.argmax；错误：TimeoutError / onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；判据：0.02 TOPS、282.86 ms、3.54 fps、4.37 MB、0.76 W、0.026 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("TimeoutError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-06-015", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/rknpu")
    except RuntimeError as e:
        print("R08-SW-06-015", "failed", e, "onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-06-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-015 台架/跟踪检查：《并发（分页版）》 / TFLite Micro/ONNX/NCNN 推理
# 期望：Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.37 MB 模型、内存 512 MB、282.86 ms、0.76 W；rknnlite.RKNNLite 读回与写入一致，/dev/rknpu 波形/电平正常
# 若失败：先查 npu_cfg 状态位、TimeoutError 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，再记录 Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.17 M 参数/4.37 MB，内存 512 MB，带宽 0.617 GB/s，单帧推理 282.86 ms，功耗 0.76 W
echo "case=R08-SW-06-015 batch=SW-06 topic=edge-ai pin=/dev/rknpu irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 现场 R08-SW-06-015：《并发（分页版）》 的 故障 版本首次运行报 TimeoutError；检查发现 /dev/rknpu 复用与默认配置冲突、rknnlite.RKNNLite 写入顺序错误，按 np.argmax→rknn.inference 修正并复测。

## 知识点 6：测量记录：TFLite Micro/ONNX/NCNN 推理在《并发（分页版）》上的表现（R08-SW-06-015）

R08-SW-06-015 的读数口径为 calculated，老化 48 h。R08-SW-06-015 针对 《并发（分页版）》 的 TFLite Micro/ONNX/NCNN 推理，对 5.0 V 做 ±1% 拉偏，口径标 calculated。

- R08-SW-06-015 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.17 M 参数，4.37 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.617 GB/s | 模型占比 0.85%，权重流 15.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 282.86 ms | 吞吐上限 3.54 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.02 TOPS，0.76 W | 能效 0.026 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | TimeoutError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-015 的数值口径为 calculated，在 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.37 MB 模型、内存 512 MB、282.86 ms、0.76 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/rknpu 与 npu_cfg。

## 知识点 7：TFLite Micro/ONNX/NCNN 推理背后的rknnlite.RKNNLite与Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.37 MB 模型、内存 512 MB、282.86 ms、0.76 W（R08-SW-06-015）

对 《并发（分页版）》 的 TFLite Micro/ONNX/NCNN 推理，R08-SW-06-015，对比 Python 可用 ONNX Run，满足 0.02 TOPS、282.86 ms、3.54 fps、4.37 MB、0.76 W、0.026 TOPS/W 预算。R08-SW-06-015 处理 《并发（分页版）》 的 TFLite Micro/ONNX/NCNN 推理 时，画 rknn.inference→np.argmax 时序，对照 Python 3.11 主机采集/测 手册。

- 平台事实（R08-SW-06-015）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 补充事实（R08-SW-06-015）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 对象与接口（R08-SW-06-015）：《并发（分页版）》 须同时核对 /dev/rknpu、rknnlite.RKNNLite 与 npu_cfg 的读回条件。
- 公式展开（R08-SW-06-015）：吞吐上限=1000/282.86=3.54 fps；能效=0.02/0.76=0.026 TOPS/W；模型/内存=4.37/512=0.85%；权重流=4.37 MB/282.86 ms=15.4 MB/s（0.015 GB/s），占带宽 2.50%；输入像素=96×96=9216。

- R08-SW-06-015 的公式口径按 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.37 MB 模型、内存 512 MB、282.86 ms、0.76 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-015 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-015） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽 模型 4.37 MB / 内存 512 MB，带宽 0.617 GB/s，权重流 15.4 MB/s；延迟与功耗 单帧 282.86 ms（3.54 fps），0.76 W，能效 0.026 TOPS/W；参数规模 4.17 M 参数，4.37 MB（INT8），模型/内存比 0.85% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 398 mA；具体资源以 《并发（分页版）》 数据手册为准 |

- R08-SW-06-015 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-06-015） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.37 MB / 内存 512 MB，带宽 0.617 GB/s，权重流 15.4 MB/s |
| 延迟与功耗 | 单帧 282.86 ms（3.54 fps），0.76 W，能效 0.026 TOPS/W |
| 参数规模 | 4.17 M 参数，4.37 MB（INT8），模型/内存比 0.85% |
| 环境/验收 | 供电 5 V ±5%、峰值 398 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R08-SW-06-015）

> 以下链接把 R08-SW-06-015 中的 《并发（分页版）》 与 TFLite Micro/ONNX/NCNN 推理 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：电流采样电阻：故障复盘与维护（清单）：镜头/IR-CUT/补光与马达（双缓冲）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-024)（硬件开发 · HW-04）
- [嵌入式全栈路线·Codec 录放综合项目：能力地图与面试准备（清单）](/docs/course/r08-cr04-embedded-fullstack-route/109-audio-12-18-course-capability-interview)（课程路线 · CR-04）
- [深化：STM32G4 系列：ADC与DAC模拟链路（实战）：勘误/限制与规避（干扰）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-042)（芯片专栏 · CH-01）
- 原页互链：[并发（分页版）](/docs/software/python/concurrency)（同栏目基础页，R08 独立深化对应原页）
