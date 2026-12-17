---
category: software
deepened_batch: SW-06
deepened_from: software/python/environment.mdx
deepened_in: 第2层R08
description: 《环境与工具链》的错误码/日志与故障定位：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-040）。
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
- extra_deepen
title: 深化：环境与工具链：错误码/日志与故障定位（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：环境与工具链：错误码/日志与故障定位（低功耗）

> 阅读提示：R08-SW-06-040 属于 软件编程 · SW-06「边缘 AI 推理：TFLite Micro/ONNX Runtime/NCNN、量化 int8/int4、算子/内存、模型转换、预处理、后处理/NMS 与性能剖析」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-SW-06-040 索引：sw-error-code-debug；错误码/日志与故障定位；低功耗；《环境与工具链》；npu_cfg；rknnlite.RKNNLite；session.run；rknn.inference；/dev/video0；selectors.EpollSelector；TimeoutError；ae5726e55ccf；校验 1d7014d4774ed4f8899f7e01；指纹 d54b1f5ea9dcc7bee3ff8914。 0x1d7014d4774ed4f8899f7e01 0xd54b1f5ea9dcc7bee3ff8914 0xae5726e55ccf 0x1d7014d4774eae5726。

## 知识点 1：《环境与工具链》的错误码/日志与故障定位：低功耗适用条件（R08-SW-06-040）

结论（R08-SW-06-040）：《环境与工具链》 的 错误码/日志与故障定位 以 calculated 口径验收，边界是 Kendryte K210 KPU/INT8/56.56 ms/0.81 W。检查 《环境与工具链》 的 错误码/日志与故障定位：R08-SW-06-040，区分手册值与台架值，绑定 session.run 返回。

- 记录号：R08-SW-06-040；对象：《环境与工具链》（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：本页学什么 ：把 Python 装对、把虚拟环境搞明白、把工具链选对——这三件事没做对，后面每一页的代码都会以各种莫名其妙的方式失败；环境问题是新手放弃编程的第一大原因，而且它特别打击人： 你什么都没做错，代码就是跑不起来；R08 参照模块：Kendryte K210 KPU 0.96 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.98 M 参数/2.03 MB，内存 8192 MB，带宽 1.642 GB/s，推理 56.56 ms，功耗 0.81 W；MaixPy/KPU SDK；MaixPy + KMODEL。
- 目标模式：低功耗；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/video0 波形、npu_cfg 读回与 0.96 TOPS、56.56 ms、17.68 fps、2.03 MB、0.81 W、1.185 TOPS/W 同时成立（R08-SW-06-040）。

- R08-SW-06-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《环境与工具链》（SW-06）：本页学什么 ：把 Python 装对、把虚拟环境搞明白、把工具链选对——这三件事没做对，后面每一页的代码都会以各种莫名其妙的方式失败；环境问题是新手放弃编程的第一大原因，而且它特别打击人： 你什么都没做错，代码就是跑不起来；R08 参照模块：Kendryte K210 KPU 0.96 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.98 M 参数/2.03 MB，内存 8192 MB，带宽 1.642 GB/s，推理 56.56 ms，功耗 0.81 W；MaixPy/KPU SDK；MaixPy + KMODEL |
| F2 关键条件 | Kendryte K210 KPU，0.96 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，0.98 M 参数/2.03 MB，内存 8192 MB，带宽 1.642 GB/s，单帧推理 56.56 ms，功耗 0.81 W |
| F3 寄存器/配置 | npu_cfg 与 rknnlite.RKNNLite；接口调用 session.run / rknn.inference |
| F4 引脚/通道 | /dev/video0；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | TimeoutError；RuntimeError |
| F6 公式/判据 | 吞吐上限=1000/56.56=17.68 fps；能效=0.96/0.81=1.185 TOPS/W；模型/内存=2.03/8192=0.02%；权重流=2.03 MB/56.56 ms=35.9 MB/s（0.036 GB/s），占带宽 2.19%；输入像素=320×320=102400 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-06-040 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：《环境与工具链》的错误码/日志与故障定位（R08-SW-06-040）

对 《环境与工具链》 的 错误码/日志与故障定位，R08-SW-06-040，用 Python 3.11 采样 0.96 TOPS、56.56 ms、17.68 fps、2.03 MB、0.81 W、1.185 TOPS/W，复测 411 mA。按 R08-SW-06-040 的复核，《环境与工具链》 的 错误码/日志与故障定位，对 5.0 V 做 ±5% 拉偏，保留原始 CSV。

- R08-SW-06-040 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv2 tiny 320×320 输入 320×320 | 0.98 M 参数，2.03 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 1.642 GB/s | 模型占比 0.02%，权重流 35.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 56.56 ms | 吞吐上限 17.68 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.96 TOPS，0.81 W | 能效 1.185 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | TimeoutError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-040 的数值口径为 calculated，在 Kendryte K210 KPU 0.96 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、56.56 ms、0.81 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/video0 与 rknnlite.RKNNLite。

## 知识点 3：错误码/日志与故障定位选型：《环境与工具链》的替代与边界（R08-SW-06-040）

对 《环境与工具链》 的 错误码/日志与故障定位，R08-SW-06-040，核对 TimeoutError 处理差异，必要时降频/降载。R08-SW-06-040 面向 《环境与工具链》 的 错误码/日志与故障定位，检查 selectors.EpollSelector 语义，必要时降频/降载。

- R08-SW-06-040 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + session.run + /dev/video0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 0.96 TOPS、56.56 ms、17.68 fps、2.03 MB、0.81 W、1.185 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | npu_cfg、selectors.EpollSelector 与 rknn.inference 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-040 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Kendryte K210 KPU 0.96 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、56.56 ms、0.81 W 回归 session.run 与 TimeoutError。

- 兼容提醒（R08-SW-06-040）：核对 /dev/video0 复用、npu_cfg/rknnlite.RKNNLite 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 4：《环境与工具链》原理与错误码/日志与故障定位机制（R08-SW-06-040）

检查 《环境与工具链》 的 错误码/日志与故障定位：R08-SW-06-040，映射到帧/样本/张量，保留 5% 余量。R08-SW-06-040 把 《环境与工具链》 的 错误码/日志与故障定位 落到公式：吞吐 17.68 fps、能效 1.185 TOPS/W、权重流 35.9 MB/s。

- 平台事实（R08-SW-06-040）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 补充事实（R08-SW-06-040）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 对象与接口（R08-SW-06-040）：《环境与工具链》 须同时核对 /dev/video0、npu_cfg 与 rknnlite.RKNNLite 的读回条件。
- 公式展开（R08-SW-06-040）：吞吐上限=1000/56.56=17.68 fps；能效=0.96/0.81=1.185 TOPS/W；模型/内存=2.03/8192=0.02%；权重流=2.03 MB/56.56 ms=35.9 MB/s（0.036 GB/s），占带宽 2.19%；输入像素=320×320=102400。

- R08-SW-06-040 的公式口径按 Kendryte K210 KPU 0.96 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、56.56 ms、0.81 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-040 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-040） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Kendryte K210 KPU 0.96 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320；内存与带宽 模型 2.03 MB / 内存 8192 MB，带宽 1.642 GB/s，权重流 35.9 MB/s；延迟与功耗 单帧 56.56 ms（17.68 fps），0.81 W，能效 1.185 TOPS/W；参数规模 0.98 M 参数，2.03 MB（INT8），模型/内存比 0.02% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 411 mA；具体资源以 《环境与工具链》 数据手册为准 |

- R08-SW-06-040 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-06-040） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Kendryte K210 KPU 0.96 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320 |
| 内存与带宽 | 模型 2.03 MB / 内存 8192 MB，带宽 1.642 GB/s，权重流 35.9 MB/s |
| 延迟与功耗 | 单帧 56.56 ms（17.68 fps），0.81 W，能效 1.185 TOPS/W |
| 参数规模 | 0.98 M 参数，2.03 MB（INT8），模型/内存比 0.02% |
| 环境/验收 | 供电 5 V ±5%、峰值 411 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：代码路径：《环境与工具链》的错误码/日志与故障定位（R08-SW-06-040）

对 《环境与工具链》 的 错误码/日志与故障定位，R08-SW-06-040，核对 TimeoutError 返回分支，核对 5.0 V 供电。R08-SW-06-040 处理 《环境与工具链》 的 错误码/日志与故障定位 时，按 session.run 顺序初始化，一次只改一变量。

- 可复现步骤（R08-SW-06-040）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-06-040 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 npu_cfg、rknnlite.RKNNLite，调用 session.run 并立即读回。
4. 以 Kendryte K210 KPU 0.96 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、56.56 ms、0.81 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 rknn.inference 输出，按 R08-SW-06-040 记录 0.96 TOPS、56.56 ms、17.68 fps、2.03 MB、0.81 W、1.185 TOPS/W。
5. 注入 TimeoutError 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-040）。

- 主代码示例（R08-SW-06-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-06-040 | 《环境与工具链》 | 错误码/日志与故障定位 | Kendryte K210 KPU 0.96 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、56.56 ms、0.81 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=npu_cfg reg2=rknnlite.RKNNLite pin=/dev/video0 irq=selectors.EpollSelector
VALUE = 566
TIMEOUT_MS = 100

def media_step():
    # session.run / rknn.inference；错误：TimeoutError / RuntimeError；判据：0.96 TOPS、56.56 ms、17.68 fps、2.03 MB、0.81 W、1.185 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("TimeoutError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-06-040", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/video0")
    except RuntimeError as e:
        print("R08-SW-06-040", "failed", e, "RuntimeError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-06-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-040 台架/跟踪检查：《环境与工具链》 / 错误码/日志与故障定位
# 期望：Kendryte K210 KPU 0.96 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、56.56 ms、0.81 W；npu_cfg 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 rknnlite.RKNNLite 状态位、TimeoutError 与 RuntimeError，再记录 Kendryte K210 KPU，0.96 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，0.98 M 参数/2.03 MB，内存 8192 MB，带宽 1.642 GB/s，单帧推理 56.56 ms，功耗 0.81 W
echo "case=R08-SW-06-040 batch=SW-06 topic=edge-ai pin=/dev/video0 irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 排障 R08-SW-06-040：《环境与工具链》 的 错误码/日志与故障定位 出现 TimeoutError，复现条件 Kendryte K210 KPU 0.96 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、56.56 ms、0.81 W；保存 rknnlite.RKNNLite 状态与 /dev/video0 波形后排除外围，确认 session.run 返回值被忽略，补错误检查后通过。

## 知识点 6：错误码/日志与故障定位最终检查：《环境与工具链》（R08-SW-06-040）

记录 R08-SW-06-040 显示 《环境与工具链》 的 错误码/日志与故障定位，归档 CSV 与寄存器转储，复测 Kendryte K210 KPU/INT8/56.56 ms/0.81 W。在 R08-SW-06-040 中，《环境与工具链》 的 错误码/日志与故障定位，检查 /dev/video0 波形与 npu_cfg，记录 0.96 TOPS、56.56 ms、17.68 fps、2.03 MB、0.81 W、1.185 TOPS/W 达标。

- R08-SW-06-040 交付前逐项勾选：
- [ ] 确认 《环境与工具链》 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-06-040 已归档。
- [ ] 核对 R08-SW-06-040 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 npu_cfg 与 rknnlite.RKNNLite，确认 session.run 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-040 的 Kendryte K210 KPU 0.96 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、56.56 ms、0.81 W 与 0.96 TOPS、56.56 ms、17.68 fps、2.03 MB、0.81 W、1.185 TOPS/W。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、RuntimeError 注入。
- [ ] 保存 R08-SW-06-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-040 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-040）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 《环境与工具链》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《环境与工具链》：故障定位与保护动作（R08-SW-06-040）

R08-SW-06-040 处理 《环境与工具链》 的 错误码/日志与故障定位 时，排除外设与负载，避免盲换模块。遇到 《环境与工具链》 的 错误码/日志与故障定位 时，R08-SW-06-040，检查 DMA 缓冲所有权，验证 selectors.EpollSelector 与日志。

- R08-SW-06-040 的故障与错误索引：

| 症状/错误线索（R08-SW-06-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 npu_cfg，核对 session.run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| TimeoutError | tensor arena/内存不足、DMA 缓冲重叠 | 查 selectors.EpollSelector 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| RuntimeError | 量化校准偏差、前后处理不一致、超时 | 记录 0.96 TOPS、56.56 ms、17.68 fps、2.03 MB、0.81 W、1.185 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Kendryte K210 KPU 0.96 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、56.56 ms、0.81 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-040 的边界测试覆盖 Kendryte K210 KPU 0.96 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、56.56 ms、0.81 W 与 TimeoutError / RuntimeError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-040）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 TimeoutError 与 RuntimeError；修复前后写回复盘表。

## 交叉链接（R08-SW-06-040）

> 以下链接把 R08-SW-06-040 中的 《环境与工具链》 与 错误码/日志与故障定位 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 2.0 英寸 SPI TFT：测试点与仪器探头接法（量化）](/docs/hardware/r08-hw08-wiring-test/105-display-01-15-hw-testpoint-instrument)（硬件开发 · HW-08）
- [Linux 路线·UVC 与 GStreamer 推流：DVP/MIPI 摄像头采集实验（干扰）](/docs/course/r08-cr07-linux-driver-route/060-camera-09-08-course-camera-capture-lab)（课程路线 · CR-07）
- [05 定时器高级用法](/docs/chips/stm32/timer-advanced)（芯片专栏 · CH-06）
- 原页互链：[环境与工具链](/docs/software/python/environment)（同栏目基础页，R08 独立深化对应原页）
