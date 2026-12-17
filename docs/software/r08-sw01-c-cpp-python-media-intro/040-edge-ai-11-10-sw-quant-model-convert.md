---
category: software
description: Coral Edge TPU Python 推理入门的量化/模型转换与算子兼容：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-100）。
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
- topic/production
- production
- platform/python
- new
title: Coral Edge TPU Python 推理入门：量化/模型转换与算子兼容（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Coral Edge TPU Python 推理入门：量化/模型转换与算子兼容（标定）

> 核心结论：Coral Edge TPU Python 推理入门 的 量化/模型转换与算子兼容 必须同时核对 /dev/video0 波形、onnxruntime.InferenceSession 读回与 npu_cfg 状态（R08-SW-01-100），缺一不可。

R08-SW-01-100 索引：sw-quant-model-convert；量化/模型转换与算子兼容；标定；Coral Edge TPU Python 推理入门；onnxruntime.InferenceSession；npu_cfg；rknn.inference；session.run；/dev/video0；selectors.EpollSelector；TimeoutError；225d2e99b34f；校验 7f35779b95a66912090c88c3；指纹 1b66e7497a4c58b18ef00037。 0x7f35779b95a66912090c88c3 0x1b66e7497a4c58b18ef00037 0x225d2e99b34f 0x7f35779b95a6225d2e。

## 知识点 1：Coral Edge TPU Python 推理入门：标定场景下的量化/模型转换与算子兼容结论（R08-SW-01-100）

记录 R08-SW-01-100 显示 Coral Edge TPU Python 推理入门 的 量化/模型转换与算子兼容，先核对 /dev/video0 与 onnxruntime.InferenceSession，避免 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 被掩盖。R08-SW-01-100 的判定链是 /dev/video0→onnxruntime.InferenceSession→rknn.inference→4.098 TOPS、8.01 ms、124.84 fps、3.46 MB、2.06 W、1.989 TOPS/W，异常记 TimeoutError。

- 记录号：R08-SW-01-100；对象：Coral Edge TPU Python 推理入门（SW-01 / 边缘 AI 与模型推理）。
- 关键约束：Coral Edge TPU 4.098 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.44 M 参数/3.46 MB，内存 1024 MB，带宽 0.58 GB/s，推理 8.01 ms，功耗 2.06 W；libedgetpu，USB 3.0；pycoral + 标签后处理。
- 目标模式：标定；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/video0 波形、onnxruntime.InferenceSession 读回与 4.098 TOPS、8.01 ms、124.84 fps、3.46 MB、2.06 W、1.989 TOPS/W 同时成立（R08-SW-01-100）。

- R08-SW-01-100 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Coral Edge TPU Python 推理入门（SW-01）：Coral Edge TPU 4.098 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.44 M 参数/3.46 MB，内存 1024 MB，带宽 0.58 GB/s，推理 8.01 ms，功耗 2.06 W；libedgetpu，USB 3.0；pycoral + 标签后处理 |
| F2 关键条件 | Coral Edge TPU，4.098 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.44 M 参数/3.46 MB，内存 1024 MB，带宽 0.58 GB/s，单帧推理 8.01 ms，功耗 2.06 W |
| F3 寄存器/配置 | onnxruntime.InferenceSession 与 npu_cfg；接口调用 rknn.inference / session.run |
| F4 引脚/通道 | /dev/video0；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | TimeoutError；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument |
| F6 公式/判据 | 吞吐上限=1000/8.01=124.84 fps；能效=4.098/2.06=1.989 TOPS/W；模型/内存=3.46/1024=0.34%；权重流=3.46 MB/8.01 ms=432.0 MB/s（0.432 GB/s），占带宽 74.48%；输入像素=224×224=50176 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-01-100 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Coral Edge TPU Python 推理入门接线、配置与代码（R08-SW-01-100）

按 Coral Edge TPU/INT8/8.01 ms/2.06 W 配置 Coral Edge TPU Python 推理入门，R08-SW-01-100 用 100 ms 超时保护。在 R08-SW-01-100 中，Coral Edge TPU Python 推理入门 的 量化/模型转换与算子兼容，检查 5.0 V 与极性，校验 736 mA。

- 可复现步骤（R08-SW-01-100）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-01-100 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 onnxruntime.InferenceSession、npu_cfg，调用 rknn.inference 并立即读回。
4. 以 Coral Edge TPU 4.098 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.46 MB 模型、内存 1024 MB、8.01 ms、2.06 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 session.run 输出，按 R08-SW-01-100 记录 4.098 TOPS、8.01 ms、124.84 fps、3.46 MB、2.06 W、1.989 TOPS/W。
5. 注入 TimeoutError 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-100）。

- 主代码示例（R08-SW-01-100，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-01-100 | Coral Edge TPU Python 推理入门 | 量化/模型转换与算子兼容 | Coral Edge TPU 4.098 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.46 MB 模型、内存 1024 MB、8.01 ms、2.06 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=onnxruntime.InferenceSession reg2=npu_cfg pin=/dev/video0 irq=selectors.EpollSelector
VALUE = 80
TIMEOUT_MS = 100

def media_step():
    # rknn.inference / session.run；错误：TimeoutError / onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；判据：4.098 TOPS、8.01 ms、124.84 fps、3.46 MB、2.06 W、1.989 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("TimeoutError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-01-100", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/video0")
    except RuntimeError as e:
        print("R08-SW-01-100", "failed", e, "onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-01-100，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-100 台架/跟踪检查：Coral Edge TPU Python 推理入门 / 量化/模型转换与算子兼容
# 期望：Coral Edge TPU 4.098 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.46 MB 模型、内存 1024 MB、8.01 ms、2.06 W；onnxruntime.InferenceSession 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 npu_cfg 状态位、TimeoutError 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，再记录 Coral Edge TPU，4.098 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.44 M 参数/3.46 MB，内存 1024 MB，带宽 0.58 GB/s，单帧推理 8.01 ms，功耗 2.06 W
echo "case=R08-SW-01-100 batch=SW-01 topic=edge-ai pin=/dev/video0 irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 排障 R08-SW-01-100：Coral Edge TPU Python 推理入门 的 量化/模型转换与算子兼容 出现 TimeoutError，复现条件 Coral Edge TPU 4.098 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.46 MB 模型、内存 1024 MB、8.01 ms、2.06 W；保存 npu_cfg 状态与 /dev/video0 波形后排除外围，确认 rknn.inference 返回值被忽略，补错误检查后通过。

## 知识点 3：Coral Edge TPU Python 推理入门的量化/模型转换与算子兼容边界与恢复（R08-SW-01-100）

就 Coral Edge TPU Python 推理入门 的 量化/模型转换与算子兼容 而言，R08-SW-01-100，检查 DMA 缓冲所有权，恢复约 1 s。R08-SW-01-100 处理 Coral Edge TPU Python 推理入门 的 量化/模型转换与算子兼容 时，验证 TimeoutError 修复效果，避免盲换模块。

- R08-SW-01-100 的故障与错误索引：

| 症状/错误线索（R08-SW-01-100） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 onnxruntime.InferenceSession，核对 rknn.inference 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| TimeoutError | tensor arena/内存不足、DMA 缓冲重叠 | 查 selectors.EpollSelector 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 量化校准偏差、前后处理不一致、超时 | 记录 4.098 TOPS、8.01 ms、124.84 fps、3.46 MB、2.06 W、1.989 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 4.098 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.46 MB 模型、内存 1024 MB、8.01 ms、2.06 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-01-100 的边界测试覆盖 Coral Edge TPU 4.098 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.46 MB 模型、内存 1024 MB、8.01 ms、2.06 W 与 TimeoutError / onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-100）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 TimeoutError 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；修复前后写回复盘表。

## 知识点 4：Coral Edge TPU Python 推理入门的量化/模型转换与算子兼容归档与下一步（R08-SW-01-100）

R08-SW-01-100 面向 Coral Edge TPU Python 推理入门 的 量化/模型转换与算子兼容，记录 24 h 长稳，复测 Coral Edge TPU/INT8/8.01 ms/2.06 W。对 Coral Edge TPU Python 推理入门 的 量化/模型转换与算子兼容，R08-SW-01-100，移交 Coral Edge TPU 4.098 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.44 M 参数/3.46 MB，内存 1024 MB，带宽 0.58 GB/s，推理 8.01 ms，功耗 2.06 W 配置表，完成 R08-SW-01-100 归档。

- R08-SW-01-100 交付前逐项勾选：
- [ ] 确认 Coral Edge TPU Python 推理入门 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-01-100 已归档。
- [ ] 核对 R08-SW-01-100 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 onnxruntime.InferenceSession 与 npu_cfg，确认 rknn.inference 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-100 的 Coral Edge TPU 4.098 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.46 MB 模型、内存 1024 MB、8.01 ms、2.06 W 与 4.098 TOPS、8.01 ms、124.84 fps、3.46 MB、2.06 W、1.989 TOPS/W。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 注入。
- [ ] 保存 R08-SW-01-100 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-100 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-100）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 Coral Edge TPU Python 推理入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Coral Edge TPU Python 推理入门的标定版本差异与兼容（R08-SW-01-100）

检查 Coral Edge TPU Python 推理入门 的 量化/模型转换与算子兼容：R08-SW-01-100，记录 吞吐 124.84 fps、能效 1.989 TOPS/W、权重流 432.0 MB/s 对照，对照 session.run 能力。R08-SW-01-100 建议用板级适配层隔离 rknn.inference 与 /dev/video0 差异。

- R08-SW-01-100 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-100） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + rknn.inference + /dev/video0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 4.098 TOPS、8.01 ms、124.84 fps、3.46 MB、2.06 W、1.989 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | onnxruntime.InferenceSession、selectors.EpollSelector 与 session.run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-100 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 4.098 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.46 MB 模型、内存 1024 MB、8.01 ms、2.06 W 回归 rknn.inference 与 TimeoutError。

- 兼容提醒（R08-SW-01-100）：核对 /dev/video0 复用、onnxruntime.InferenceSession/npu_cfg 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 6：Coral Edge TPU Python 推理入门的量化/模型转换与算子兼容数据表与误差（R08-SW-01-100）

R08-SW-01-100 的读数口径为 calculated，老化 24 h。检查 Coral Edge TPU Python 推理入门 的 量化/模型转换与算子兼容：R08-SW-01-100，记录 25±2°C 环境，与 吞吐 124.84 fps、能效 1.989 TOPS/W、权重流 432.0 MB/s 并列。

- R08-SW-01-100 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-01-100） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.44 M 参数，3.46 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.58 GB/s | 模型占比 0.34%，权重流 432.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.01 ms | 吞吐上限 124.84 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 4.098 TOPS，2.06 W | 能效 1.989 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | TimeoutError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-01-100 的数值口径为 calculated，在 Coral Edge TPU 4.098 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.46 MB 模型、内存 1024 MB、8.01 ms、2.06 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/video0 与 npu_cfg。

## 知识点 7：量化/模型转换与算子兼容背后的onnxruntime.InferenceSession与Coral Edge TPU 4.098 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.46 MB 模型、内存 1024 MB、8.01 ms、2.06 W（R08-SW-01-100）

Coral Edge TPU Python 推理入门 的 量化/模型转换与算子兼容 在 R08-SW-01-100 里，核对 libedgetpu，USB 3.0 约束，对应 onnxruntime.InferenceSession 与 /dev/video0。按 R08-SW-01-100 的复核，Coral Edge TPU Python 推理入门 的 量化/模型转换与算子兼容，映射到帧/样本/张量，关注 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 边界。

- 平台事实（R08-SW-01-100）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 补充事实（R08-SW-01-100）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 对象与接口（R08-SW-01-100）：Coral Edge TPU Python 推理入门 须同时核对 /dev/video0、onnxruntime.InferenceSession 与 npu_cfg 的读回条件。
- 公式展开（R08-SW-01-100）：吞吐上限=1000/8.01=124.84 fps；能效=4.098/2.06=1.989 TOPS/W；模型/内存=3.46/1024=0.34%；权重流=3.46 MB/8.01 ms=432.0 MB/s（0.432 GB/s），占带宽 74.48%；输入像素=224×224=50176。

- R08-SW-01-100 的公式口径按 Coral Edge TPU 4.098 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.46 MB 模型、内存 1024 MB、8.01 ms、2.06 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-100 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-100） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 4.098 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.46 MB / 内存 1024 MB，带宽 0.58 GB/s，权重流 432.0 MB/s；延迟与功耗 单帧 8.01 ms（124.84 fps），2.06 W，能效 1.989 TOPS/W；参数规模 3.44 M 参数，3.46 MB（INT8），模型/内存比 0.34% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 736 mA；具体资源以 Coral Edge TPU Python 推理入门 数据手册为准 |

- R08-SW-01-100 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-01-100） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 4.098 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.46 MB / 内存 1024 MB，带宽 0.58 GB/s，权重流 432.0 MB/s |
| 延迟与功耗 | 单帧 8.01 ms（124.84 fps），2.06 W，能效 1.989 TOPS/W |
| 参数规模 | 3.44 M 参数，3.46 MB（INT8），模型/内存比 0.34% |
| 环境/验收 | 供电 5 V ±5%、峰值 736 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 交叉链接（R08-SW-01-100）

> 以下链接把 R08-SW-01-100 中的 Coral Edge TPU Python 推理入门 与 量化/模型转换与算子兼容 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX98357A I2S D 类功放模块：高速信号完整性与 EMC/ESD 保护（清单）](/docs/hardware/r08-hw08-wiring-test/041-audio-05-14-hw-si-emc-esd)（硬件开发 · HW-08）
- [l4·Coral USB Accelerator（Edge TPU）：功放与底噪/爆音测量实验（时序）](/docs/course/r08-cr03-level-guides/025-edge-ai-20-07-course-amp-noise-lab)（课程路线 · CR-03）
- [STM32H7B3I-DK LVDS 屏：引脚复用与排针冲突（故障）](/docs/chips/r08-ch01-stm32-media/035-display-06-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
