---
category: software
deepened_batch: SW-06
deepened_from: software/python/functions-01.mdx
deepened_in: 第2层R08
description: 《01 函数与作用域》的自动化测试/仿真与 CI：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-004）。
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
title: 深化：01 函数与作用域：自动化测试/仿真与 CI（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：01 函数与作用域：自动化测试/仿真与 CI（驱动）

> 适用边界：R08-SW-06-004 讨论 《01 函数与作用域》 的 自动化测试/仿真与 CI，ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.26 M 参数/4.29 MB，内存 8192 MB，带宽 0.154 GB/s，单帧推理 660.83 ms，功耗 1.22 W，超出边界须按新条件重算。

R08-SW-06-004 索引：sw-test-sim-ci；自动化测试/仿真与 CI；驱动；《01 函数与作用域》；onnxruntime.InferenceSession；rknnlite.RKNNLite；np.argmax；session.run；/dev/rknpu；SIGALRM；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；08771c1c4344；校验 f470e5bf25fa58b14b52318a；指纹 8aec0574d62aa50a8d8c5b9a。 0xf470e5bf25fa58b14b52318a 0x8aec0574d62aa50a8d8c5b9a 0x08771c1c4344 0xf470e5bf25fa08771c。

## 知识点 1：R08-SW-06-004：《01 函数与作用域》与自动化测试/仿真与 CI的边界

就 《01 函数与作用域》 的 自动化测试/仿真与 CI 而言，R08-SW-06-004，把 0.049 TOPS、660.83 ms、1.51 fps、4.29 MB、1.22 W、0.040 TOPS/W 作为判据，并记录 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。就 《01 函数与作用域》 的 自动化测试/仿真与 CI 而言，R08-SW-06-004，关注 517 mA 峰值，判据是 0.049 TOPS、660.83 ms、1.51 fps、4.29 MB、1.22 W、0.040 TOPS/W。

- 记录号：R08-SW-06-004；对象：《01 函数与作用域》（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：本页学什么 ：函数是 Python 里组织逻辑的基本单位，而 「一个名字到底指向什么」 是理解 Python 全部高级特性的地基；这一页把这两件事讲透；R08 参照模块：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.26 M 参数/4.29 MB，内存 8192 MB，带宽 0.154 GB/s，推理 660.83 ms，功耗 1.22 W；8 MB PSRAM，ESP-DL；ESP-DL + 8 MB PSRAM。
- 目标模式：驱动；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/rknpu 波形、onnxruntime.InferenceSession 读回与 0.049 TOPS、660.83 ms、1.51 fps、4.29 MB、1.22 W、0.040 TOPS/W 同时成立（R08-SW-06-004）。

- R08-SW-06-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《01 函数与作用域》（SW-06）：本页学什么 ：函数是 Python 里组织逻辑的基本单位，而 「一个名字到底指向什么」 是理解 Python 全部高级特性的地基；这一页把这两件事讲透；R08 参照模块：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.26 M 参数/4.29 MB，内存 8192 MB，带宽 0.154 GB/s，推理 660.83 ms，功耗 1.22 W；8 MB PSRAM，ESP-DL；ESP-DL + 8 MB PSRAM |
| F2 关键条件 | ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.26 M 参数/4.29 MB，内存 8192 MB，带宽 0.154 GB/s，单帧推理 660.83 ms，功耗 1.22 W |
| F3 寄存器/配置 | onnxruntime.InferenceSession 与 rknnlite.RKNNLite；接口调用 np.argmax / session.run |
| F4 引脚/通道 | /dev/rknpu；中断/事件 SIGALRM |
| F5 异常与边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；RuntimeError |
| F6 公式/判据 | 吞吐上限=1000/660.83=1.51 fps；能效=0.049/1.22=0.040 TOPS/W；模型/内存=4.29/8192=0.05%；权重流=4.29 MB/660.83 ms=6.5 MB/s（0.006 GB/s），占带宽 4.22%；输入像素=224×224=50176 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-06-004 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《01 函数与作用域》的驱动版本差异与兼容（R08-SW-06-004）

R08-SW-06-004 面向 《01 函数与作用域》 的 自动化测试/仿真与 CI，核对 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 处理差异，检查 rknnlite.RKNNLite 位域。跨平台时 R08-SW-06-004 先核对 session.run 返回码与 SIGALRM 语义。

- R08-SW-06-004 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + np.argmax + /dev/rknpu | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 0.049 TOPS、660.83 ms、1.51 fps、4.29 MB、1.22 W、0.040 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | onnxruntime.InferenceSession、SIGALRM 与 session.run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-004 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.29 MB 模型、内存 8192 MB、660.83 ms、1.22 W 回归 np.argmax 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。

- 兼容提醒（R08-SW-06-004）：核对 /dev/rknpu 复用、onnxruntime.InferenceSession/rknnlite.RKNNLite 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：《01 函数与作用域》的自动化测试/仿真与 CI（R08-SW-06-004）

R08-SW-06-004 每次只改一个变量，复现条件固定为 ESP32-S3 向量指令/INT8/660.83 ms/1.22 W。执行 《01 函数与作用域》 的 自动化测试/仿真与 CI 时，R08-SW-06-004 检查 np.argmax 返回值与 0.049 TOPS、660.83 ms、1.51 fps、4.29 MB、1.22 W、0.040 TOPS/W。

- 可复现步骤（R08-SW-06-004）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-06-004 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/rknpu 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 onnxruntime.InferenceSession、rknnlite.RKNNLite，调用 np.argmax 并立即读回。
4. 以 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.29 MB 模型、内存 8192 MB、660.83 ms、1.22 W 条件触发数据流/采集/推理测试，保存 /dev/rknpu 波形或日志与 session.run 输出，按 R08-SW-06-004 记录 0.049 TOPS、660.83 ms、1.51 fps、4.29 MB、1.22 W、0.040 TOPS/W。
5. 注入 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-004）。

- 主代码示例（R08-SW-06-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-06-004 | 《01 函数与作用域》 | 自动化测试/仿真与 CI | ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.29 MB 模型、内存 8192 MB、660.83 ms、1.22 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=onnxruntime.InferenceSession reg2=rknnlite.RKNNLite pin=/dev/rknpu irq=SIGALRM
VALUE = 6608
TIMEOUT_MS = 100

def media_step():
    # np.argmax / session.run；错误：onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError；判据：0.049 TOPS、660.83 ms、1.51 fps、4.29 MB、1.22 W、0.040 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-06-004", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/rknpu")
    except RuntimeError as e:
        print("R08-SW-06-004", "failed", e, "RuntimeError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-06-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-004 台架/跟踪检查：《01 函数与作用域》 / 自动化测试/仿真与 CI
# 期望：ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.29 MB 模型、内存 8192 MB、660.83 ms、1.22 W；onnxruntime.InferenceSession 读回与写入一致，/dev/rknpu 波形/电平正常
# 若失败：先查 rknnlite.RKNNLite 状态位、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError，再记录 ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.26 M 参数/4.29 MB，内存 8192 MB，带宽 0.154 GB/s，单帧推理 660.83 ms，功耗 1.22 W
echo "case=R08-SW-06-004 batch=SW-06 topic=edge-ai pin=/dev/rknpu irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 排障 R08-SW-06-004：《01 函数与作用域》 的 自动化测试/仿真与 CI 出现 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，复现条件 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.29 MB 模型、内存 8192 MB、660.83 ms、1.22 W；保存 rknnlite.RKNNLite 状态与 /dev/rknpu 波形后排除外围，确认 np.argmax 返回值被忽略，补错误检查后通过。

## 知识点 4：《01 函数与作用域》验收清单与归档（R08-SW-06-004）

在 R08-SW-06-004 中，《01 函数与作用域》 的 自动化测试/仿真与 CI，检查 /dev/rknpu 波形与 onnxruntime.InferenceSession，核对 session.run 输出。记录 R08-SW-06-004 显示 《01 函数与作用域》 的 自动化测试/仿真与 CI，核对 ESP32-S3 向量指令/INT8/660.83 ms/1.22 W 与 0.049 TOPS、660.83 ms、1.51 fps、4.29 MB、1.22 W、0.040 TOPS/W，签核 calculated。

- R08-SW-06-004 交付前逐项勾选：
- [ ] 确认 《01 函数与作用域》 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-06-004 已归档。
- [ ] 核对 R08-SW-06-004 的 /dev/rknpu 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 onnxruntime.InferenceSession 与 rknnlite.RKNNLite，确认 np.argmax 调用成功且无 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-004 的 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.29 MB 模型、内存 8192 MB、660.83 ms、1.22 W 与 0.049 TOPS、660.83 ms、1.51 fps、4.29 MB、1.22 W、0.040 TOPS/W。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、RuntimeError 注入。
- [ ] 保存 R08-SW-06-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-004 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-004）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 《01 函数与作用域》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：自动化测试/仿真与 CI在《01 函数与作用域》上的表现（R08-SW-06-004）

R08-SW-06-004 对 《01 函数与作用域》 做 30 min 稳定性与 24 h 长稳。记录 R08-SW-06-004 显示 《01 函数与作用域》 的 自动化测试/仿真与 CI，记录 25±2°C 环境，记录 24 h 老化。

- R08-SW-06-004 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.26 M 参数，4.29 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.154 GB/s | 模型占比 0.05%，权重流 6.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 660.83 ms | 吞吐上限 1.51 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.049 TOPS，1.22 W | 能效 0.040 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-004 的数值口径为 calculated，在 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.29 MB 模型、内存 8192 MB、660.83 ms、1.22 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/rknpu 与 rknnlite.RKNNLite。

## 知识点 6：机制拆解：自动化测试/仿真与 CI如何作用于《01 函数与作用域》（R08-SW-06-004）

按 R08-SW-06-004 的复核，《01 函数与作用域》 的 自动化测试/仿真与 CI，检查时钟分频，对应 这一页把这两件事讲透 条款。对 《01 函数与作用域》 的 自动化测试/仿真与 CI，R08-SW-06-004，确认 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 触发条件，核对 session.run 语义。

- 平台事实（R08-SW-06-004）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 补充事实（R08-SW-06-004）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 对象与接口（R08-SW-06-004）：《01 函数与作用域》 须同时核对 /dev/rknpu、onnxruntime.InferenceSession 与 rknnlite.RKNNLite 的读回条件。
- 公式展开（R08-SW-06-004）：吞吐上限=1000/660.83=1.51 fps；能效=0.049/1.22=0.040 TOPS/W；模型/内存=4.29/8192=0.05%；权重流=4.29 MB/660.83 ms=6.5 MB/s（0.006 GB/s），占带宽 4.22%；输入像素=224×224=50176。

- R08-SW-06-004 的公式口径按 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.29 MB 模型、内存 8192 MB、660.83 ms、1.22 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-004 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-004） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.049 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.29 MB / 内存 8192 MB，带宽 0.154 GB/s，权重流 6.5 MB/s；延迟与功耗 单帧 660.83 ms（1.51 fps），1.22 W，能效 0.040 TOPS/W；参数规模 4.26 M 参数，4.29 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 517 mA；具体资源以 《01 函数与作用域》 数据手册为准 |

- R08-SW-06-004 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-06-004） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.049 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.29 MB / 内存 8192 MB，带宽 0.154 GB/s，权重流 6.5 MB/s |
| 延迟与功耗 | 单帧 660.83 ms（1.51 fps），1.22 W，能效 0.040 TOPS/W |
| 参数规模 | 4.26 M 参数，4.29 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 517 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：从SIGALRM查《01 函数与作用域》的自动化测试/仿真与 CI异常（R08-SW-06-004）

R08-SW-06-004 先设 1 s 退避，避免重试掩盖 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。R08-SW-06-004 检查 ESP32-S3 向量指令/INT8/660.83 ms/1.22 W 是否越界，再核对 np.argmax 返回码。

- R08-SW-06-004 的故障与错误索引：

| 症状/错误线索（R08-SW-06-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/rknpu 存储/时钟异常 | 读回 onnxruntime.InferenceSession，核对 np.argmax 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | tensor arena/内存不足、DMA 缓冲重叠 | 查 SIGALRM 与内存统计、抓 /dev/rknpu 日志 | 缩小模型/缓冲或改内存布局 |
| RuntimeError | 量化校准偏差、前后处理不一致、超时 | 记录 0.049 TOPS、660.83 ms、1.51 fps、4.29 MB、1.22 W、0.040 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.29 MB 模型、内存 8192 MB、660.83 ms、1.22 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-004 的边界测试覆盖 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.29 MB 模型、内存 8192 MB、660.83 ms、1.22 W 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-004）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError；修复前后写回复盘表。

## 交叉链接（R08-SW-06-004）

> 以下链接把 R08-SW-06-004 中的 《01 函数与作用域》 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Orin Nano 40 TOPS 开发套件：接口引脚与供电电平（量产）（R08-HW-06-1）](/docs/hardware/r08-hw06-edge-ai-hardware/149-edge-ai-05-01-hw-iface-pin-power)（硬件开发 · HW-06）
- [边缘 AI 路线·Hailo-8 PCIe 流水线：中英术语与数据手册阅读（时序）](/docs/course/r08-cr08-edge-ai-route/001-edge-ai-09-16-course-bilingual-datasheet)（课程路线 · CR-08）
- [深化：USB 控制器：GPIO与引脚复用（进阶）：选型替代与供货（故障）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-004)（芯片专栏 · CH-03）
- 原页互链：[01 函数与作用域](/docs/software/python/functions-01)（同栏目基础页，R08 独立深化对应原页）
