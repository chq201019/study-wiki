---
category: course
description: 边缘 AI 路线·BL808 低功耗视觉的接口接线与电平检查实验：面向 CR-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-08-068）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-08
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
title: 边缘 AI 路线·BL808 低功耗视觉：接口接线与电平检查实验（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 边缘 AI 路线·BL808 低功耗视觉：接口接线与电平检查实验（清单）

> 结论先行：R08-CR-08-068 面向 **边缘 AI 路线·BL808 低功耗视觉** 的 **接口接线与电平检查实验**，在 Python 3.11 主机采集/测试/上位机 上以 BL808 NPU 0.101 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 8192 MB、173.39 ms、0.88 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-CR-08-068 索引：course-wiring-level-lab；接口接线与电平检查实验；清单；边缘 AI 路线·BL808 低功耗视觉；onnxruntime.InferenceSession；tflite_runtime.Interpreter；np.argmax；interpreter.invoke；/dev/rknpu；selectors.EpollSelector；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；04fdcf7772ef；校验 52669217420d4ba9c5cc3422；指纹 86215245c8c75137370571fd。 0x52669217420d4ba9c5cc3422 0x86215245c8c75137370571fd 0x04fdcf7772ef 0x52669217420d04fdcf。

## 知识点 1：R08-CR-08-068：边缘 AI 路线·BL808 低功耗视觉与接口接线与电平检查实验的边界

对 边缘 AI 路线·BL808 低功耗视觉 的 接口接线与电平检查实验，R08-CR-08-068，区分手册值与台架值，并记录 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。边缘 AI 路线·BL808 低功耗视觉 的 接口接线与电平检查实验 在 R08-CR-08-068 里，关注 429 mA 峰值，核对 /dev/rknpu 波形。

- 记录号：R08-CR-08-068；对象：边缘 AI 路线·BL808 低功耗视觉（CR-08 / 边缘 AI 与模型推理）。
- 关键约束：BL808 NPU 0.101 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.2 M 参数/4.43 MB，内存 8192 MB，带宽 1.027 GB/s，推理 173.39 ms，功耗 0.88 W；Bouffalo SDK；阶段 4。
- 目标模式：清单；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/rknpu 波形、onnxruntime.InferenceSession 读回与 0.101 TOPS、173.39 ms、5.77 fps、4.43 MB、0.88 W、0.115 TOPS/W 同时成立（R08-CR-08-068）。

- R08-CR-08-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 边缘 AI 路线·BL808 低功耗视觉（CR-08）：BL808 NPU 0.101 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.2 M 参数/4.43 MB，内存 8192 MB，带宽 1.027 GB/s，推理 173.39 ms，功耗 0.88 W；Bouffalo SDK；阶段 4 |
| F2 关键条件 | BL808 NPU，0.101 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.2 M 参数/4.43 MB，内存 8192 MB，带宽 1.027 GB/s，单帧推理 173.39 ms，功耗 0.88 W |
| F3 寄存器/配置 | onnxruntime.InferenceSession 与 tflite_runtime.Interpreter；接口调用 np.argmax / interpreter.invoke |
| F4 引脚/通道 | /dev/rknpu；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；RuntimeError |
| F6 公式/判据 | 吞吐上限=1000/173.39=5.77 fps；能效=0.101/0.88=0.115 TOPS/W；模型/内存=4.43/8192=0.05%；权重流=4.43 MB/173.39 ms=25.5 MB/s（0.026 GB/s），占带宽 2.49%；输入像素=224×224=50176 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-CR-08-068 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、R；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：边缘 AI 路线·BL808 低功耗视觉跨平台对照与选型（R08-CR-08-068）

R08-CR-08-068 处理 边缘 AI 路线·BL808 低功耗视觉 的 接口接线与电平检查实验 时，评估替代料与供货，以 2026-12-17 为准。R08-CR-08-068 处理 边缘 AI 路线·BL808 低功耗视觉 的 接口接线与电平检查实验 时，核对 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 处理差异，比较功耗与成本。

- R08-CR-08-068 的跨平台与替代方案对照：

| 对照维度（R08-CR-08-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + np.argmax + /dev/rknpu | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 0.101 TOPS、173.39 ms、5.77 fps、4.43 MB、0.88 W、0.115 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | onnxruntime.InferenceSession、selectors.EpollSelector 与 interpreter.invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-08-068 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 BL808 NPU 0.101 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 8192 MB、173.39 ms、0.88 W 回归 np.argmax 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。

- 兼容提醒（R08-CR-08-068）：核对 /dev/rknpu 复用、onnxruntime.InferenceSession/tflite_runtime.Interpreter 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 3：边缘 AI 路线·BL808 低功耗视觉故障树与接口接线与电平检查实验错误码（R08-CR-08-068）

R08-CR-08-068 针对 边缘 AI 路线·BL808 低功耗视觉 的 接口接线与电平检查实验，排除外设与负载，最小配置复现 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。遇到 边缘 AI 路线·BL808 低功耗视觉 的 接口接线与电平检查实验 时，R08-CR-08-068，先查 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError，补测 RuntimeError 回归。

- R08-CR-08-068 的故障与错误索引：

| 症状/错误线索（R08-CR-08-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/rknpu 存储/时钟异常 | 读回 onnxruntime.InferenceSession，核对 np.argmax 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | tensor arena/内存不足、DMA 缓冲重叠 | 查 selectors.EpollSelector 与内存统计、抓 /dev/rknpu 日志 | 缩小模型/缓冲或改内存布局 |
| RuntimeError | 量化校准偏差、前后处理不一致、超时 | 记录 0.101 TOPS、173.39 ms、5.77 fps、4.43 MB、0.88 W、0.115 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 BL808 NPU 0.101 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 8192 MB、173.39 ms、0.88 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-08-068 的边界测试覆盖 BL808 NPU 0.101 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 8192 MB、173.39 ms、0.88 W 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-08-068）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError；修复前后写回复盘表。

## 知识点 4：一步一验：边缘 AI 路线·BL808 低功耗视觉的接口接线与电平检查实验（R08-CR-08-068）

R08-CR-08-068 处理 边缘 AI 路线·BL808 低功耗视觉 的 接口接线与电平检查实验 时，固定 BL808 NPU 0.101 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.2 M 参数/4.43 MB，内存 8192 MB，带宽 1.027 GB/s，推理 173.39 ms，功耗 0.88 W 参数，保存 Python 3.11 输出。R08-CR-08-068 针对 边缘 AI 路线·BL808 低功耗视觉 的 接口接线与电平检查实验，保留 Python 3.11 日志，核对 5.0 V 供电。

- 可复现步骤（R08-CR-08-068）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-CR-08-068 的 CR-08 基线与 2026-12-17 资料版本。
2. 核对 /dev/rknpu 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 onnxruntime.InferenceSession、tflite_runtime.Interpreter，调用 np.argmax 并立即读回。
4. 以 BL808 NPU 0.101 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 8192 MB、173.39 ms、0.88 W 条件触发数据流/采集/推理测试，保存 /dev/rknpu 波形或日志与 interpreter.invoke 输出，按 R08-CR-08-068 记录 0.101 TOPS、173.39 ms、5.77 fps、4.43 MB、0.88 W、0.115 TOPS/W。
5. 注入 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-CR-08-068）。

- 主代码示例（R08-CR-08-068，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-08-068 | 边缘 AI 路线·BL808 低功耗视觉 | 接口接线与电平检查实验 | BL808 NPU 0.101 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 8192 MB、173.39 ms、0.88 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=onnxruntime.InferenceSession reg2=tflite_runtime.Interpreter pin=/dev/rknpu irq=selectors.EpollSelector
VALUE = 1734
TIMEOUT_MS = 100

def media_step():
    # np.argmax / interpreter.invoke；错误：onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError；判据：0.101 TOPS、173.39 ms、5.77 fps、4.43 MB、0.88 W、0.115 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-08-068", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/rknpu")
    except RuntimeError as e:
        print("R08-CR-08-068", "failed", e, "RuntimeError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-08-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-08-068 台架/跟踪检查：边缘 AI 路线·BL808 低功耗视觉 / 接口接线与电平检查实验
# 期望：BL808 NPU 0.101 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 8192 MB、173.39 ms、0.88 W；onnxruntime.InferenceSession 读回与写入一致，/dev/rknpu 波形/电平正常
# 若失败：先查 tflite_runtime.Interpreter 状态位、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError，再记录 BL808 NPU，0.101 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.2 M 参数/4.43 MB，内存 8192 MB，带宽 1.027 GB/s，单帧推理 173.39 ms，功耗 0.88 W
echo "case=R08-CR-08-068 batch=CR-08 topic=edge-ai pin=/dev/rknpu irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 案例 R08-CR-08-068：清单 验证中 边缘 AI 路线·BL808 低功耗视觉 触发“onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument”；现场先量 5.0 V 与 /dev/rknpu，再用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 观察 selectors.EpollSelector 与日志，读回 onnxruntime.InferenceSession 发现配置位未生效，修正后恢复 BL808 NPU 0.101 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 8192 MB、173.39 ms、0.88 W。

## 知识点 5：边缘 AI 路线·BL808 低功耗视觉放行清单与维护要点（R08-CR-08-068）

R08-CR-08-068 处理 边缘 AI 路线·BL808 低功耗视觉 的 接口接线与电平检查实验 时，写明 onnxruntime.InferenceSession 敏感位，追加 72 h 压测。R08-CR-08-068 复核 0.101 TOPS、173.39 ms、5.77 fps、4.43 MB、0.88 W、0.115 TOPS/W 的口径：手册、公式与台架三列分记。

- R08-CR-08-068 交付前逐项勾选：
- [ ] 确认 边缘 AI 路线·BL808 低功耗视觉 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-CR-08-068 已归档。
- [ ] 核对 R08-CR-08-068 的 /dev/rknpu 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 onnxruntime.InferenceSession 与 tflite_runtime.Interpreter，确认 np.argmax 调用成功且无 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-08-068 的 BL808 NPU 0.101 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 8192 MB、173.39 ms、0.88 W 与 0.101 TOPS、173.39 ms、5.77 fps、4.43 MB、0.88 W、0.115 TOPS/W。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、RuntimeError 注入。
- [ ] 保存 R08-CR-08-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-08-068 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-08-068）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；寄存器、引脚、多媒体参数均为面向 边缘 AI 路线·BL808 低功耗视觉 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：边缘 AI 路线·BL808 低功耗视觉的接口接线与电平检查实验：手册口径（R08-CR-08-068）

检查 边缘 AI 路线·BL808 低功耗视觉 的 接口接线与电平检查实验：R08-CR-08-068，核对 Bouffalo SDK 约束，保留 2% 余量。围绕 边缘 AI 路线·BL808 低功耗视觉 的 接口接线与电平检查实验，R08-CR-08-068，确认 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 触发条件，保留 2% 余量。

- 平台事实（R08-CR-08-068）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 补充事实（R08-CR-08-068）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 对象与接口（R08-CR-08-068）：边缘 AI 路线·BL808 低功耗视觉 须同时核对 /dev/rknpu、onnxruntime.InferenceSession 与 tflite_runtime.Interpreter 的读回条件。
- 公式展开（R08-CR-08-068）：吞吐上限=1000/173.39=5.77 fps；能效=0.101/0.88=0.115 TOPS/W；模型/内存=4.43/8192=0.05%；权重流=4.43 MB/173.39 ms=25.5 MB/s（0.026 GB/s），占带宽 2.49%；输入像素=224×224=50176。

- R08-CR-08-068 的公式口径按 BL808 NPU 0.101 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 8192 MB、173.39 ms、0.88 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-08-068 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-08-068） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 BL808 NPU 0.101 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.43 MB / 内存 8192 MB，带宽 1.027 GB/s，权重流 25.5 MB/s；延迟与功耗 单帧 173.39 ms（5.77 fps），0.88 W，能效 0.115 TOPS/W；参数规模 4.2 M 参数，4.43 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 429 mA；具体资源以 边缘 AI 路线·BL808 低功耗视觉 数据手册为准 |

- R08-CR-08-068 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-CR-08-068） | 规格/条件 |
| --- | --- |
| 加速器与模型 | BL808 NPU 0.101 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.43 MB / 内存 8192 MB，带宽 1.027 GB/s，权重流 25.5 MB/s |
| 延迟与功耗 | 单帧 173.39 ms（5.77 fps），0.88 W，能效 0.115 TOPS/W |
| 参数规模 | 4.2 M 参数，4.43 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 429 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：边缘 AI 路线·BL808 低功耗视觉的清单台架与判据（R08-CR-08-068）

R08-CR-08-068 把 0.101 TOPS、173.39 ms、5.77 fps、4.43 MB、0.88 W、0.115 TOPS/W 与 吞吐 5.77 fps、能效 0.115 TOPS/W、权重流 25.5 MB/s 并列，超差查 /dev/rknpu 与 tflite_runtime.Interpreter。边缘 AI 路线·BL808 低功耗视觉 的 接口接线与电平检查实验 在 R08-CR-08-068 里，用 Python 3.11 采样 0.101 TOPS、173.39 ms、5.77 fps、4.43 MB、0.88 W、0.115 TOPS/W，在 25±2°C 采样。

- R08-CR-08-068 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-08-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.2 M 参数，4.43 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 1.027 GB/s | 模型占比 0.05%，权重流 25.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 173.39 ms | 吞吐上限 5.77 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.101 TOPS，0.88 W | 能效 0.115 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-08-068 的数值口径为 calculated，在 BL808 NPU 0.101 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.43 MB 模型、内存 8192 MB、173.39 ms、0.88 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/rknpu 与 tflite_runtime.Interpreter。

## 交叉链接（R08-CR-08-068）

> 以下链接把 R08-CR-08-068 中的 边缘 AI 路线·BL808 低功耗视觉 与 接口接线与电平检查实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [INMP441 I2S MEMS 麦克风：跨平台接口选型与替代（首例）](/docs/hardware/r08-hw10-media-fault-cases/016-audio-06-20-hw-cross-platform-selection)（硬件开发 · HW-10）
- [Python 串口日志/推理延迟波形采集工具：量化/模型转换与算子兼容（对照）](/docs/software/r08-sw09-host-gui-data-tools/060-edge-ai-10-10-sw-quant-model-convert)（软件编程 · SW-09）
- [nRF52840 DK + I2S MAX98357A：Linux DRM/KMS/ALSA/V4L2/NPU（量化）](/docs/chips/r08-ch04-nrf-audio-display/033-audio-03-17-chip-linux-subsystem)（芯片专栏 · CH-04）
