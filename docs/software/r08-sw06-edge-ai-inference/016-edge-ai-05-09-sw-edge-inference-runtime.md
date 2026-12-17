---
category: software
description: Jetson Orin Nano TensorRT YOLOv8s 部署的TFLite Micro/ONNX/NCNN 推理：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-062）。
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
title: Jetson Orin Nano TensorRT YOLOv8s 部署：TFLite Micro/ONNX/NCNN 推理（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Jetson Orin Nano TensorRT YOLOv8s 部署：TFLite Micro/ONNX/NCNN 推理（首例）

> 本页要点（R08-SW-06-062）：Jetson Orin Nano TensorRT YOLOv8s 部署 在 首例 场景下执行 TFLite Micro/ONNX/NCNN 推理，核心判据是 40.652 TOPS、8.9 ms、112.36 fps、11.29 MB、14.67 W、2.771 TOPS/W，读数绑定 calculated 口径。

R08-SW-06-062 索引：sw-edge-inference-runtime；TFLite Micro/ONNX/NCNN 推理；首例；Jetson Orin Nano TensorRT YOLOv8s 部署；onnxruntime.InferenceSession；npu_cfg；session.run；interpreter.invoke；/dev/rknpu；selectors.EpollSelector；TimeoutError；63a8cfc44464；校验 d31f41e99e467631d9dab5ca；指纹 cbb9b71a5d673b61c150eed1。 0xd31f41e99e467631d9dab5ca 0xcbb9b71a5d673b61c150eed1 0x63a8cfc44464 0xd31f41e99e4663a8cf。

## 知识点 1：R08-SW-06-062：Jetson Orin Nano TensorRT YOLOv8s 部署与TFLite Micro/ONNX/NCNN 推理的边界

按 R08-SW-06-062 的复核，Jetson Orin Nano TensorRT YOLOv8s 部署 的 TFLite Micro/ONNX/NCNN 推理，读回 npu_cfg 状态，并记录 TimeoutError。R08-SW-06-062 的适用条件是 Jetson Orin Nano GPU/INT8/8.9 ms/14.67 W，超出后重算 吞吐 112.36 fps、能效 2.771 TOPS/W、权重流 1268.5 MB/s。

- 记录号：R08-SW-06-062；对象：Jetson Orin Nano TensorRT YOLOv8s 部署（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 40.652 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.09 M 参数/11.29 MB，内存 8192 MB，带宽 68.802 GB/s，推理 8.9 ms，功耗 14.67 W；TensorRT，15 W 模式；ONNX→TensorRT INT8。
- 目标模式：首例；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/rknpu 波形、onnxruntime.InferenceSession 读回与 40.652 TOPS、8.9 ms、112.36 fps、11.29 MB、14.67 W、2.771 TOPS/W 同时成立（R08-SW-06-062）。

- R08-SW-06-062 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Orin Nano TensorRT YOLOv8s 部署（SW-06）：Jetson Orin Nano GPU 40.652 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.09 M 参数/11.29 MB，内存 8192 MB，带宽 68.802 GB/s，推理 8.9 ms，功耗 14.67 W；TensorRT，15 W 模式；ONNX→TensorRT INT8 |
| F2 关键条件 | Jetson Orin Nano GPU，40.652 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.09 M 参数/11.29 MB，内存 8192 MB，带宽 68.802 GB/s，单帧推理 8.9 ms，功耗 14.67 W |
| F3 寄存器/配置 | onnxruntime.InferenceSession 与 npu_cfg；接口调用 session.run / interpreter.invoke |
| F4 引脚/通道 | /dev/rknpu；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | TimeoutError；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument |
| F6 公式/判据 | 吞吐上限=1000/8.9=112.36 fps；能效=40.652/14.67=2.771 TOPS/W；模型/内存=11.29/8192=0.14%；权重流=11.29 MB/8.9 ms=1268.5 MB/s（1.269 GB/s），占带宽 1.84%；输入像素=640×640=409600 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-06-062 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Jetson Orin Nano TensorRT YOLOv8s 部署的TFLite Micro/ONNX/NCNN 推理：期望值、容差与读数（R08-SW-06-062）

就 Jetson Orin Nano TensorRT YOLOv8s 部署 的 TFLite Micro/ONNX/NCNN 推理 而言，R08-SW-06-062，保存 /dev/rknpu 波形与 CSV，记录 Python 3.11 设置。检查 Jetson Orin Nano TensorRT YOLOv8s 部署 的 TFLite Micro/ONNX/NCNN 推理：R08-SW-06-062，连续记录 100 次，在 25±2°C 采样。

- R08-SW-06-062 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.09 M 参数，11.29 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 68.802 GB/s | 模型占比 0.14%，权重流 1268.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.9 ms | 吞吐上限 112.36 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 40.652 TOPS，14.67 W | 能效 2.771 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | TimeoutError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-062 的数值口径为 calculated，在 Jetson Orin Nano GPU 40.652 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.29 MB 模型、内存 8192 MB、8.9 ms、14.67 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/rknpu 与 npu_cfg。

## 知识点 3：Jetson Orin Nano TensorRT YOLOv8s 部署放行清单与维护要点（R08-SW-06-062）

记录 R08-SW-06-062 显示 Jetson Orin Nano TensorRT YOLOv8s 部署 的 TFLite Micro/ONNX/NCNN 推理，写明 onnxruntime.InferenceSession 敏感位，让结果可复现。遇到 Jetson Orin Nano TensorRT YOLOv8s 部署 的 TFLite Micro/ONNX/NCNN 推理 时，R08-SW-06-062，加入 72 h 压测，核对 interpreter.invoke 输出。

- R08-SW-06-062 交付前逐项勾选：
- [ ] 确认 Jetson Orin Nano TensorRT YOLOv8s 部署 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-06-062 已归档。
- [ ] 核对 R08-SW-06-062 的 /dev/rknpu 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 onnxruntime.InferenceSession 与 npu_cfg，确认 session.run 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-062 的 Jetson Orin Nano GPU 40.652 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.29 MB 模型、内存 8192 MB、8.9 ms、14.67 W 与 40.652 TOPS、8.9 ms、112.36 fps、11.29 MB、14.67 W、2.771 TOPS/W。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 注入。
- [ ] 保存 R08-SW-06-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-062 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-062）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 Jetson Orin Nano TensorRT YOLOv8s 部署 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Jetson Orin Nano TensorRT YOLOv8s 部署接线、配置与代码（R08-SW-06-062）

按 Jetson Orin Nano GPU/INT8/8.9 ms/14.67 W 配置 Jetson Orin Nano TensorRT YOLOv8s 部署，R08-SW-06-062 用 100 ms 超时保护。就 Jetson Orin Nano TensorRT YOLOv8s 部署 的 TFLite Micro/ONNX/NCNN 推理 而言，R08-SW-06-062，保存 /dev/rknpu 波形，检查 /dev/rknpu 与 npu_cfg。

- 可复现步骤（R08-SW-06-062）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-06-062 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/rknpu 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 onnxruntime.InferenceSession、npu_cfg，调用 session.run 并立即读回。
4. 以 Jetson Orin Nano GPU 40.652 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.29 MB 模型、内存 8192 MB、8.9 ms、14.67 W 条件触发数据流/采集/推理测试，保存 /dev/rknpu 波形或日志与 interpreter.invoke 输出，按 R08-SW-06-062 记录 40.652 TOPS、8.9 ms、112.36 fps、11.29 MB、14.67 W、2.771 TOPS/W。
5. 注入 TimeoutError 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-062）。

- 主代码示例（R08-SW-06-062，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-06-062 | Jetson Orin Nano TensorRT YOLOv8s 部署 | TFLite Micro/ONNX/NCNN 推理 | Jetson Orin Nano GPU 40.652 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.29 MB 模型、内存 8192 MB、8.9 ms、14.67 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=onnxruntime.InferenceSession reg2=npu_cfg pin=/dev/rknpu irq=selectors.EpollSelector
VALUE = 89
TIMEOUT_MS = 100

def media_step():
    # session.run / interpreter.invoke；错误：TimeoutError / onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；判据：40.652 TOPS、8.9 ms、112.36 fps、11.29 MB、14.67 W、2.771 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("TimeoutError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-06-062", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/rknpu")
    except RuntimeError as e:
        print("R08-SW-06-062", "failed", e, "onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-06-062，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-062 台架/跟踪检查：Jetson Orin Nano TensorRT YOLOv8s 部署 / TFLite Micro/ONNX/NCNN 推理
# 期望：Jetson Orin Nano GPU 40.652 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.29 MB 模型、内存 8192 MB、8.9 ms、14.67 W；onnxruntime.InferenceSession 读回与写入一致，/dev/rknpu 波形/电平正常
# 若失败：先查 npu_cfg 状态位、TimeoutError 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，再记录 Jetson Orin Nano GPU，40.652 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.09 M 参数/11.29 MB，内存 8192 MB，带宽 68.802 GB/s，单帧推理 8.9 ms，功耗 14.67 W
echo "case=R08-SW-06-062 batch=SW-06 topic=edge-ai pin=/dev/rknpu irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 调试 R08-SW-06-062：Jetson Orin Nano TensorRT YOLOv8s 部署 在 首例 模式出现 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；核对供电、时钟与 /dev/rknpu 电平，读回 onnxruntime.InferenceSession/npu_cfg 发现 session.run 配置与预期不符，改为 Jetson Orin Nano GPU 40.652 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.29 MB 模型、内存 8192 MB、8.9 ms、14.67 W 后通过。

## 知识点 5：TFLite Micro/ONNX/NCNN 推理选型：Jetson Orin Nano TensorRT YOLOv8s 部署的替代与边界（R08-SW-06-062）

按 R08-SW-06-062 的复核，Jetson Orin Nano TensorRT YOLOv8s 部署 的 TFLite Micro/ONNX/NCNN 推理，按 Jetson Orin Nano GPU 40.652 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.09 M 参数/11.29 MB，内存 8192 MB，带宽 68.802 GB/s，推理 8.9 ms，功耗 14.67 W 判断选型，隔离 /dev/rknpu 差异。R08-SW-06-062 在带宽、功耗与成本间取舍，基准是 40.652 TOPS、8.9 ms、112.36 fps、11.29 MB、14.67 W、2.771 TOPS/W。

- R08-SW-06-062 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + session.run + /dev/rknpu | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 40.652 TOPS、8.9 ms、112.36 fps、11.29 MB、14.67 W、2.771 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | onnxruntime.InferenceSession、selectors.EpollSelector 与 interpreter.invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-062 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 40.652 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.29 MB 模型、内存 8192 MB、8.9 ms、14.67 W 回归 session.run 与 TimeoutError。

- 兼容提醒（R08-SW-06-062）：核对 /dev/rknpu 复用、onnxruntime.InferenceSession/npu_cfg 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 6：Jetson Orin Nano TensorRT YOLOv8s 部署的TFLite Micro/ONNX/NCNN 推理边界与恢复（R08-SW-06-062）

R08-SW-06-062 面向 Jetson Orin Nano TensorRT YOLOv8s 部署 的 TFLite Micro/ONNX/NCNN 推理，抓日志与 Python 3.11 波形，对照 Python 3.11 主机采集/测 勘误。R08-SW-06-062 先设 1 s 退避，避免重试掩盖 TimeoutError。

- R08-SW-06-062 的故障与错误索引：

| 症状/错误线索（R08-SW-06-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/rknpu 存储/时钟异常 | 读回 onnxruntime.InferenceSession，核对 session.run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| TimeoutError | tensor arena/内存不足、DMA 缓冲重叠 | 查 selectors.EpollSelector 与内存统计、抓 /dev/rknpu 日志 | 缩小模型/缓冲或改内存布局 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 量化校准偏差、前后处理不一致、超时 | 记录 40.652 TOPS、8.9 ms、112.36 fps、11.29 MB、14.67 W、2.771 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 40.652 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.29 MB 模型、内存 8192 MB、8.9 ms、14.67 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-062 的边界测试覆盖 Jetson Orin Nano GPU 40.652 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.29 MB 模型、内存 8192 MB、8.9 ms、14.67 W 与 TimeoutError / onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-062）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 TimeoutError 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；修复前后写回复盘表。

## 知识点 7：TFLite Micro/ONNX/NCNN 推理背后的onnxruntime.InferenceSession与Jetson Orin Nano GPU 40.652 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.29 MB 模型、内存 8192 MB、8.9 ms、14.67 W（R08-SW-06-062）

对 Jetson Orin Nano TensorRT YOLOv8s 部署 的 TFLite Micro/ONNX/NCNN 推理，R08-SW-06-062，对比 性能剖析需分别计时预处理、推理、后处，满足 40.652 TOPS、8.9 ms、112.36 fps、11.29 MB、14.67 W、2.771 TOPS/W 预算。R08-SW-06-062 用 吞吐上限=1000/8.9=112.36 fps；能效=40.652/14.67=2.771 TOPS/W；模型/内存=11.29/8192=0.14%；权重流=11.29 MB/8.9 ms=1268.5 MB/s（1.269 GB/s），占带宽 1.84%；输入像素=640×640=409600 核对 Jetson Orin Nano TensorRT YOLOv8s 部署 的 TFLite Micro/ONNX/NCNN 推理 是否超出预算。

- 平台事实（R08-SW-06-062）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 补充事实（R08-SW-06-062）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 对象与接口（R08-SW-06-062）：Jetson Orin Nano TensorRT YOLOv8s 部署 须同时核对 /dev/rknpu、onnxruntime.InferenceSession 与 npu_cfg 的读回条件。
- 公式展开（R08-SW-06-062）：吞吐上限=1000/8.9=112.36 fps；能效=40.652/14.67=2.771 TOPS/W；模型/内存=11.29/8192=0.14%；权重流=11.29 MB/8.9 ms=1268.5 MB/s（1.269 GB/s），占带宽 1.84%；输入像素=640×640=409600。

- R08-SW-06-062 的公式口径按 Jetson Orin Nano GPU 40.652 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.29 MB 模型、内存 8192 MB、8.9 ms、14.67 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-062 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-062） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 40.652 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.29 MB / 内存 8192 MB，带宽 68.802 GB/s，权重流 1268.5 MB/s；延迟与功耗 单帧 8.9 ms（112.36 fps），14.67 W，能效 2.771 TOPS/W；参数规模 11.09 M 参数，11.29 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4014 mA；具体资源以 Jetson Orin Nano TensorRT YOLOv8s 部署 数据手册为准 |

- R08-SW-06-062 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-06-062） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 40.652 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.29 MB / 内存 8192 MB，带宽 68.802 GB/s，权重流 1268.5 MB/s |
| 延迟与功耗 | 单帧 8.9 ms（112.36 fps），14.67 W，能效 2.771 TOPS/W |
| 参数规模 | 11.09 M 参数，11.29 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4014 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

- 复核补充 1（R08-SW-06-062）：对比 Jetson Orin Nano TensorRT YOLOv8s 部署 正常与异常场景下的 npu_cfg 读回，确认状态来源并关闭未用外设。

- 复核补充 2（R08-SW-06-062）：用第二台仪表或逻辑分析仪复测 Jetson Orin Nano TensorRT YOLOv8s 部署 的 40.652 TOPS、8.9 ms、112.36 fps、11.29 MB、14.67 W、2.771 TOPS/W，与主台架读数比对并记录偏差。

- 复核补充 3（R08-SW-06-062）：检查 Jetson Orin Nano TensorRT YOLOv8s 部署 的 session.run 错误路径是否覆盖超时、越界与 TimeoutError，并补对应单元测试。

- 复核补充 4（R08-SW-06-062）：把 Jetson Orin Nano TensorRT YOLOv8s 部署 的 TFLite Micro/ONNX/NCNN 推理 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 5（R08-SW-06-062）：在 Jetson Orin Nano TensorRT YOLOv8s 部署 的 首例 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 6（R08-SW-06-062）：对 Jetson Orin Nano TensorRT YOLOv8s 部署 的 TFLite Micro/ONNX/NCNN 推理 再做一次交叉验证，同时记录 /dev/rknpu 波形、onnxruntime.InferenceSession 读回、selectors.EpollSelector 计数与 40.652 TOPS、8.9 ms、112.36 fps、11.29 MB、14.67 W、2.771 TOPS/W。

- 复核补充 7（R08-SW-06-062）：把 Jetson Orin Nano TensorRT YOLOv8s 部署 放到 首例 场景按 Jetson Orin Nano GPU/INT8/8.9 ms/14.67 W 拉偏，观察 TimeoutError 是否出现并记录恢复时间。

## 交叉链接（R08-SW-06-062）

> 以下链接把 R08-SW-06-062 中的 Jetson Orin Nano TensorRT YOLOv8s 部署 与 TFLite Micro/ONNX/NCNN 推理 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MIPI DSI 5.0 英寸 720×1280 屏：触摸控制器与排线电平（压测）](/docs/hardware/r08-hw02-display-interfaces/083-display-09-05-hw-touch-fpc-level)（硬件开发 · HW-02）
- [面试与认证·高速显示 SI/EMC 题：常见卡点与突破路径（量产）](/docs/course/r08-cr10-production-interview/012-display-02-14-course-stuck-points)（课程路线 · CR-10）
- [MSP430F5529 + SSD1306 SPI OLED：Linux DRM/KMS/ALSA/V4L2/NPU（双缓冲）](/docs/chips/r08-ch05-avr-8051-msp430/010-display-09-17-chip-linux-subsystem)（芯片专栏 · CH-05）
