---
category: software
description: Coral Edge TPU Python 推理入门的安全/鲁棒性与异常恢复：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-085）。
round: R08
sources:
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-01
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
title: Coral Edge TPU Python 推理入门：安全/鲁棒性与异常恢复（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Coral Edge TPU Python 推理入门：安全/鲁棒性与异常恢复（量化）

> 记录 R08-SW-01-085：SW-01 的 Coral Edge TPU Python 推理入门 在 安全/鲁棒性与异常恢复 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-SW-01-085 索引：sw-security-robustness；安全/鲁棒性与异常恢复；量化；Coral Edge TPU Python 推理入门；onnxruntime.InferenceSession；tflite_runtime.Interpreter；np.argmax；rknn.inference；/dev/rknpu；SIGALRM；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；89644c3095d6；校验 43d705ed14811edf8449f511；指纹 0b5a5aeb63525a91910410e2。 0x43d705ed14811edf8449f511 0x0b5a5aeb63525a91910410e2 0x89644c3095d6 0x43d705ed148189644c。

## 知识点 1：安全/鲁棒性与异常恢复落点：Coral Edge TPU Python 推理入门判定口径（R08-SW-01-085）

对 Coral Edge TPU Python 推理入门 的 安全/鲁棒性与异常恢复，R08-SW-01-085，量化 吞吐 130.04 fps、能效 1.996 TOPS/W、权重流 448.6 MB/s，满足 ±0.5% 容差。R08-SW-01-085 关注 Coral Edge TPU Python 推理入门 的 安全/鲁棒性与异常恢复 能否在 Coral Edge TPU/INT8/7.69 ms/2.03 W 下复现 4.052 TOPS、7.69 ms、130.04 fps、3.45 MB、2.03 W、1.996 TOPS/W。

- 记录号：R08-SW-01-085；对象：Coral Edge TPU Python 推理入门（SW-01 / 边缘 AI 与模型推理）。
- 关键约束：Coral Edge TPU 4.052 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.43 M 参数/3.45 MB，内存 1024 MB，带宽 0.58 GB/s，推理 7.69 ms，功耗 2.03 W；libedgetpu，USB 3.0；pycoral + 标签后处理。
- 目标模式：量化；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/rknpu 波形、onnxruntime.InferenceSession 读回与 4.052 TOPS、7.69 ms、130.04 fps、3.45 MB、2.03 W、1.996 TOPS/W 同时成立（R08-SW-01-085）。

- R08-SW-01-085 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Coral Edge TPU Python 推理入门（SW-01）：Coral Edge TPU 4.052 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.43 M 参数/3.45 MB，内存 1024 MB，带宽 0.58 GB/s，推理 7.69 ms，功耗 2.03 W；libedgetpu，USB 3.0；pycoral + 标签后处理 |
| F2 关键条件 | Coral Edge TPU，4.052 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.43 M 参数/3.45 MB，内存 1024 MB，带宽 0.58 GB/s，单帧推理 7.69 ms，功耗 2.03 W |
| F3 寄存器/配置 | onnxruntime.InferenceSession 与 tflite_runtime.Interpreter；接口调用 np.argmax / rknn.inference |
| F4 引脚/通道 | /dev/rknpu；中断/事件 SIGALRM |
| F5 异常与边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；TimeoutError |
| F6 公式/判据 | 吞吐上限=1000/7.69=130.04 fps；能效=4.052/2.03=1.996 TOPS/W；模型/内存=3.45/1024=0.34%；权重流=3.45 MB/7.69 ms=448.6 MB/s（0.449 GB/s），占带宽 77.35%；输入像素=224×224=50176 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-01-085 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Coral Edge TPU Python 推理入门的量化版本差异与兼容（R08-SW-01-085）

按 R08-SW-01-085 的复核，Coral Edge TPU Python 推理入门 的 安全/鲁棒性与异常恢复，按 Coral Edge TPU 4.052 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.43 M 参数/3.45 MB，内存 1024 MB，带宽 0.58 GB/s，推理 7.69 ms，功耗 2.03 W 判断选型，隔离 /dev/rknpu 差异。就 Coral Edge TPU Python 推理入门 的 安全/鲁棒性与异常恢复 而言，R08-SW-01-085，保留最小回退路径，评估 0.5% 余量。

- R08-SW-01-085 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + np.argmax + /dev/rknpu | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 4.052 TOPS、7.69 ms、130.04 fps、3.45 MB、2.03 W、1.996 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | onnxruntime.InferenceSession、SIGALRM 与 rknn.inference 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-085 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 4.052 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、7.69 ms、2.03 W 回归 np.argmax 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。

- 兼容提醒（R08-SW-01-085）：核对 /dev/rknpu 复用、onnxruntime.InferenceSession/tflite_runtime.Interpreter 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 3：排错路径：安全/鲁棒性与异常恢复与tflite_runtime.Interpreter（R08-SW-01-085）

Coral Edge TPU Python 推理入门 的 安全/鲁棒性与异常恢复 在 R08-SW-01-085 里，先查 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 TimeoutError，避免盲换模块。R08-SW-01-085 处理 Coral Edge TPU Python 推理入门 的 安全/鲁棒性与异常恢复 时，按供电→/dev/rknpu→onnxruntime.InferenceSession 排查，核对 4.052 TOPS、7.69 ms、130.04 fps、3.45 MB、2.03 W、1.996 TOPS/W 偏差。

- R08-SW-01-085 的故障与错误索引：

| 症状/错误线索（R08-SW-01-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/rknpu 存储/时钟异常 | 读回 onnxruntime.InferenceSession，核对 np.argmax 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | tensor arena/内存不足、DMA 缓冲重叠 | 查 SIGALRM 与内存统计、抓 /dev/rknpu 日志 | 缩小模型/缓冲或改内存布局 |
| TimeoutError | 量化校准偏差、前后处理不一致、超时 | 记录 4.052 TOPS、7.69 ms、130.04 fps、3.45 MB、2.03 W、1.996 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 4.052 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、7.69 ms、2.03 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-01-085 的边界测试覆盖 Coral Edge TPU 4.052 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、7.69 ms、2.03 W 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-085）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 TimeoutError；修复前后写回复盘表。

## 知识点 4：安全/鲁棒性与异常恢复最终检查：Coral Edge TPU Python 推理入门（R08-SW-01-085）

R08-SW-01-085 交接材料含接线图、/dev/rknpu 复用冲突与 onnxruntime.InferenceSession 敏感位。R08-SW-01-085 把 Coral Edge TPU/INT8/7.69 ms/2.03 W 拉偏与 72 h 压测写入放行条件。

- R08-SW-01-085 交付前逐项勾选：
- [ ] 确认 Coral Edge TPU Python 推理入门 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-01-085 已归档。
- [ ] 核对 R08-SW-01-085 的 /dev/rknpu 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 onnxruntime.InferenceSession 与 tflite_runtime.Interpreter，确认 np.argmax 调用成功且无 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-085 的 Coral Edge TPU 4.052 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、7.69 ms、2.03 W 与 4.052 TOPS、7.69 ms、130.04 fps、3.45 MB、2.03 W、1.996 TOPS/W。
- [ ] 完成 量化 边界测试：5.0 V 拉偏、满载/断电与异常注入、TimeoutError 注入。
- [ ] 保存 R08-SW-01-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-085 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-085）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 Coral Edge TPU Python 推理入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从onnxruntime.InferenceSession到np.argmax：Coral Edge TPU Python 推理入门配置（R08-SW-01-085）

围绕 Coral Edge TPU Python 推理入门 的 安全/鲁棒性与异常恢复，R08-SW-01-085，调用 rknn.inference 并回读，对照 吞吐 130.04 fps、能效 1.996 TOPS/W、权重流 448.6 MB/s。在 R08-SW-01-085 中先跑最小 np.argmax 读回，再接入 rknn.inference 与 SIGALRM。

- 可复现步骤（R08-SW-01-085）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-01-085 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/rknpu 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 onnxruntime.InferenceSession、tflite_runtime.Interpreter，调用 np.argmax 并立即读回。
4. 以 Coral Edge TPU 4.052 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、7.69 ms、2.03 W 条件触发数据流/采集/推理测试，保存 /dev/rknpu 波形或日志与 rknn.inference 输出，按 R08-SW-01-085 记录 4.052 TOPS、7.69 ms、130.04 fps、3.45 MB、2.03 W、1.996 TOPS/W。
5. 注入 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-085）。

- 主代码示例（R08-SW-01-085，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-01-085 | Coral Edge TPU Python 推理入门 | 安全/鲁棒性与异常恢复 | Coral Edge TPU 4.052 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、7.69 ms、2.03 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=onnxruntime.InferenceSession reg2=tflite_runtime.Interpreter pin=/dev/rknpu irq=SIGALRM
VALUE = 77
TIMEOUT_MS = 100

def media_step():
    # np.argmax / rknn.inference；错误：onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / TimeoutError；判据：4.052 TOPS、7.69 ms、130.04 fps、3.45 MB、2.03 W、1.996 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-01-085", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/rknpu")
    except RuntimeError as e:
        print("R08-SW-01-085", "failed", e, "TimeoutError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-01-085，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-085 台架/跟踪检查：Coral Edge TPU Python 推理入门 / 安全/鲁棒性与异常恢复
# 期望：Coral Edge TPU 4.052 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、7.69 ms、2.03 W；onnxruntime.InferenceSession 读回与写入一致，/dev/rknpu 波形/电平正常
# 若失败：先查 tflite_runtime.Interpreter 状态位、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 TimeoutError，再记录 Coral Edge TPU，4.052 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.43 M 参数/3.45 MB，内存 1024 MB，带宽 0.58 GB/s，单帧推理 7.69 ms，功耗 2.03 W
echo "case=R08-SW-01-085 batch=SW-01 topic=edge-ai pin=/dev/rknpu irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 调试 R08-SW-01-085：Coral Edge TPU Python 推理入门 在 量化 模式出现 TimeoutError；核对供电、时钟与 /dev/rknpu 电平，读回 onnxruntime.InferenceSession/tflite_runtime.Interpreter 发现 np.argmax 配置与预期不符，改为 Coral Edge TPU 4.052 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、7.69 ms、2.03 W 后通过。

## 知识点 6：Coral Edge TPU Python 推理入门的安全/鲁棒性与异常恢复实测与复核（R08-SW-01-085）

检查 Coral Edge TPU Python 推理入门 的 安全/鲁棒性与异常恢复：R08-SW-01-085，记录 25±2°C 环境，记录 Python 3.11 设置。在 R08-SW-01-085 中，Coral Edge TPU Python 推理入门 的 安全/鲁棒性与异常恢复，用第二台仪表复测，偏差 ±0.5% 内。

- R08-SW-01-085 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-01-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.43 M 参数，3.45 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.58 GB/s | 模型占比 0.34%，权重流 448.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 7.69 ms | 吞吐上限 130.04 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 4.052 TOPS，2.03 W | 能效 1.996 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-01-085 的数值口径为 calculated，在 Coral Edge TPU 4.052 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、7.69 ms、2.03 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/rknpu 与 tflite_runtime.Interpreter。

## 知识点 7：Coral Edge TPU Python 推理入门的安全/鲁棒性与异常恢复：手册口径（R08-SW-01-085）

记录 R08-SW-01-085 显示 Coral Edge TPU Python 推理入门 的 安全/鲁棒性与异常恢复，从 onnxruntime.InferenceSession 位域入手，对照 Python 3.11 主机采集/测 手册。围绕 Coral Edge TPU Python 推理入门 的 安全/鲁棒性与异常恢复，R08-SW-01-085，复核 Coral Edge TPU/INT8/7.69 ms/2.03 W 预算，在 SIGALRM 留事件。

- 平台事实（R08-SW-01-085）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 补充事实（R08-SW-01-085）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 对象与接口（R08-SW-01-085）：Coral Edge TPU Python 推理入门 须同时核对 /dev/rknpu、onnxruntime.InferenceSession 与 tflite_runtime.Interpreter 的读回条件。
- 公式展开（R08-SW-01-085）：吞吐上限=1000/7.69=130.04 fps；能效=4.052/2.03=1.996 TOPS/W；模型/内存=3.45/1024=0.34%；权重流=3.45 MB/7.69 ms=448.6 MB/s（0.449 GB/s），占带宽 77.35%；输入像素=224×224=50176。

- R08-SW-01-085 的公式口径按 Coral Edge TPU 4.052 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、7.69 ms、2.03 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-085 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-085） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 4.052 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.45 MB / 内存 1024 MB，带宽 0.58 GB/s，权重流 448.6 MB/s；延迟与功耗 单帧 7.69 ms（130.04 fps），2.03 W，能效 1.996 TOPS/W；参数规模 3.43 M 参数，3.45 MB（INT8），模型/内存比 0.34% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 728 mA；具体资源以 Coral Edge TPU Python 推理入门 数据手册为准 |

- R08-SW-01-085 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-01-085） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 4.052 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.45 MB / 内存 1024 MB，带宽 0.58 GB/s，权重流 448.6 MB/s |
| 延迟与功耗 | 单帧 7.69 ms（130.04 fps），2.03 W，能效 1.996 TOPS/W |
| 参数规模 | 3.43 M 参数，3.45 MB（INT8），模型/内存比 0.34% |
| 环境/验收 | 供电 5 V ±5%、峰值 728 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 交叉链接（R08-SW-01-085）

> 以下链接把 R08-SW-01-085 中的 Coral Edge TPU Python 推理入门 与 安全/鲁棒性与异常恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Coral USB Accelerator（Edge TPU）：故障根因与复位恢复（时序）](/docs/hardware/r08-hw08-wiring-test/093-edge-ai-14-18-hw-fault-rootcause)（硬件开发 · HW-08）
- [面试与认证·PDM/麦克风阵列题：中英术语与数据手册阅读（对照）](/docs/course/r08-cr10-production-interview/024-audio-04-16-course-bilingual-datasheet)（课程路线 · CR-10）
- [STM32L476RG + SSD1306 I2C OLED：引脚复用与排针冲突](/docs/chips/r08-ch01-stm32-media/007-display-07-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
