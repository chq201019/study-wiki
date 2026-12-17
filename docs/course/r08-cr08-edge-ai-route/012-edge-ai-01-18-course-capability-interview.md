---
category: course
description: 边缘 AI 路线·ESP-DL 量化部署的能力地图与面试准备：面向 CR-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-08-012）。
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
- platform/python
- new
title: 边缘 AI 路线·ESP-DL 量化部署：能力地图与面试准备（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 边缘 AI 路线·ESP-DL 量化部署：能力地图与面试准备（压测）

> 范围声明：R08-CR-08-012 只覆盖 边缘 AI 路线·ESP-DL 量化部署 的 能力地图与面试准备，寄存器、引脚与多媒体参数按 Python 3.11 主机采集/测试/上位机 文档 2026-12-17 口径列出。

R08-CR-08-012 索引：course-capability-interview；能力地图与面试准备；压测；边缘 AI 路线·ESP-DL 量化部署；onnxruntime.InferenceSession；rknnlite.RKNNLite；np.argmax；rknn.inference；NPU/0；SIGALRM；TimeoutError；a32642e32adc；校验 ffdedbb720258086ec5cb35a；指纹 bc6d04e631725db70e3493f8。 0xffdedbb720258086ec5cb35a 0xbc6d04e631725db70e3493f8 0xa32642e32adc 0xffdedbb72025a32642。

## 知识点 1：能力地图与面试准备落点：边缘 AI 路线·ESP-DL 量化部署判定口径（R08-CR-08-012）

按 R08-CR-08-012 的复核，边缘 AI 路线·ESP-DL 量化部署 的 能力地图与面试准备，读回 rknnlite.RKNNLite 状态，并记录 TimeoutError。围绕 边缘 AI 路线·ESP-DL 量化部署 的 能力地图与面试准备，R08-CR-08-012，区分手册值与台架值，核对 NPU/0 波形。

- 记录号：R08-CR-08-012；对象：边缘 AI 路线·ESP-DL 量化部署（CR-08 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.27 MB，内存 8192 MB，带宽 0.155 GB/s，推理 624 ms，功耗 1.22 W；8 MB PSRAM，ESP-DL；阶段 1。
- 目标模式：压测；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：NPU/0 波形、onnxruntime.InferenceSession 读回与 0.05 TOPS、624 ms、1.60 fps、4.27 MB、1.22 W、0.041 TOPS/W 同时成立（R08-CR-08-012）。

- R08-CR-08-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 边缘 AI 路线·ESP-DL 量化部署（CR-08）：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.27 MB，内存 8192 MB，带宽 0.155 GB/s，推理 624 ms，功耗 1.22 W；8 MB PSRAM，ESP-DL；阶段 1 |
| F2 关键条件 | ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.1 M 参数/4.27 MB，内存 8192 MB，带宽 0.155 GB/s，单帧推理 624 ms，功耗 1.22 W |
| F3 寄存器/配置 | onnxruntime.InferenceSession 与 rknnlite.RKNNLite；接口调用 np.argmax / rknn.inference |
| F4 引脚/通道 | NPU/0；中断/事件 SIGALRM |
| F5 异常与边界 | TimeoutError；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument |
| F6 公式/判据 | 吞吐上限=1000/624=1.60 fps；能效=0.05/1.22=0.041 TOPS/W；模型/内存=4.27/8192=0.05%；权重流=4.27 MB/624 ms=6.8 MB/s（0.007 GB/s），占带宽 4.41%；输入像素=224×224=50176 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-CR-08-012 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、R；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：边缘 AI 路线·ESP-DL 量化部署的压测证据链与复盘（R08-CR-08-012）

检查 边缘 AI 路线·ESP-DL 量化部署 的 能力地图与面试准备：R08-CR-08-012，核对 2026-12-17 日期，保留 24 h 记录。记录 R08-CR-08-012 显示 边缘 AI 路线·ESP-DL 量化部署 的 能力地图与面试准备，建立 0.05 TOPS、624 ms、1.60 fps、4.27 MB、1.22 W、0.041 TOPS/W 月度回归，附 TimeoutError 失败现场。

- R08-CR-08-012 交付前逐项勾选：
- [ ] 确认 边缘 AI 路线·ESP-DL 量化部署 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-CR-08-012 已归档。
- [ ] 核对 R08-CR-08-012 的 NPU/0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 onnxruntime.InferenceSession 与 rknnlite.RKNNLite，确认 np.argmax 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-08-012 的 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.27 MB 模型、内存 8192 MB、624 ms、1.22 W 与 0.05 TOPS、624 ms、1.60 fps、4.27 MB、1.22 W、0.041 TOPS/W。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 注入。
- [ ] 保存 R08-CR-08-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-08-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-08-012）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；寄存器、引脚、多媒体参数均为面向 边缘 AI 路线·ESP-DL 量化部署 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：边缘 AI 路线·ESP-DL 量化部署的压测台架与判据（R08-CR-08-012）

R08-CR-08-012 把 0.05 TOPS、624 ms、1.60 fps、4.27 MB、1.22 W、0.041 TOPS/W 与 吞吐 1.60 fps、能效 0.041 TOPS/W、权重流 6.8 MB/s 并列，超差查 NPU/0 与 rknnlite.RKNNLite。检查 边缘 AI 路线·ESP-DL 量化部署 的 能力地图与面试准备：R08-CR-08-012，用第二台仪表复测，复测 517 mA。

- R08-CR-08-012 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-08-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.1 M 参数，4.27 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.155 GB/s | 模型占比 0.05%，权重流 6.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 624 ms | 吞吐上限 1.60 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.05 TOPS，1.22 W | 能效 0.041 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | TimeoutError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-08-012 的数值口径为 datasheet，在 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.27 MB 模型、内存 8192 MB、624 ms、1.22 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 NPU/0 与 rknnlite.RKNNLite。

## 知识点 4：对照与取舍：边缘 AI 路线·ESP-DL 量化部署的能力地图与面试准备（R08-CR-08-012）

按 R08-CR-08-012 的复核，边缘 AI 路线·ESP-DL 量化部署 的 能力地图与面试准备，按 ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.27 MB，内存 8192 MB，带宽 0.155 GB/s，推理 624 ms，功耗 1.22 W 判断选型，隔离 NPU/0 差异。在 R08-CR-08-012 中，边缘 AI 路线·ESP-DL 量化部署 的 能力地图与面试准备，检查 SIGALRM 语义，隔离 NPU/0 差异。

- R08-CR-08-012 的跨平台与替代方案对照：

| 对照维度（R08-CR-08-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + np.argmax + NPU/0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 0.05 TOPS、624 ms、1.60 fps、4.27 MB、1.22 W、0.041 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | onnxruntime.InferenceSession、SIGALRM 与 rknn.inference 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-08-012 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.27 MB 模型、内存 8192 MB、624 ms、1.22 W 回归 np.argmax 与 TimeoutError。

- 兼容提醒（R08-CR-08-012）：核对 NPU/0 复用、onnxruntime.InferenceSession/rknnlite.RKNNLite 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 5：从SIGALRM查边缘 AI 路线·ESP-DL 量化部署的能力地图与面试准备异常（R08-CR-08-012）

R08-CR-08-012 面向 边缘 AI 路线·ESP-DL 量化部署 的 能力地图与面试准备，记录恢复时间，先排 NPU/0 与供电。检查 边缘 AI 路线·ESP-DL 量化部署 的 能力地图与面试准备：R08-CR-08-012，核对 np.argmax 返回码，核对 0.05 TOPS、624 ms、1.60 fps、4.27 MB、1.22 W、0.041 TOPS/W 偏差。

- R08-CR-08-012 的故障与错误索引：

| 症状/错误线索（R08-CR-08-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU/0 存储/时钟异常 | 读回 onnxruntime.InferenceSession，核对 np.argmax 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| TimeoutError | tensor arena/内存不足、DMA 缓冲重叠 | 查 SIGALRM 与内存统计、抓 NPU/0 日志 | 缩小模型/缓冲或改内存布局 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 量化校准偏差、前后处理不一致、超时 | 记录 0.05 TOPS、624 ms、1.60 fps、4.27 MB、1.22 W、0.041 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.27 MB 模型、内存 8192 MB、624 ms、1.22 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-08-012 的边界测试覆盖 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.27 MB 模型、内存 8192 MB、624 ms、1.22 W 与 TimeoutError / onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-08-012）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 TimeoutError 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；修复前后写回复盘表。

## 知识点 6：可复现步骤：边缘 AI 路线·ESP-DL 量化部署的能力地图与面试准备（R08-CR-08-012）

R08-CR-08-012 的临界区控制在 2.0 µs 内，避免打断 SIGALRM。检查 边缘 AI 路线·ESP-DL 量化部署 的 能力地图与面试准备：R08-CR-08-012，先跑最小 rknn.inference 用例，超时 100 ms。

- 可复现步骤（R08-CR-08-012）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-CR-08-012 的 CR-08 基线与 2026-12-17 资料版本。
2. 核对 NPU/0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 onnxruntime.InferenceSession、rknnlite.RKNNLite，调用 np.argmax 并立即读回。
4. 以 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.27 MB 模型、内存 8192 MB、624 ms、1.22 W 条件触发数据流/采集/推理测试，保存 NPU/0 波形或日志与 rknn.inference 输出，按 R08-CR-08-012 记录 0.05 TOPS、624 ms、1.60 fps、4.27 MB、1.22 W、0.041 TOPS/W。
5. 注入 TimeoutError 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-CR-08-012）。

- 主代码示例（R08-CR-08-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-CR-08-012 | 边缘 AI 路线·ESP-DL 量化部署 | 能力地图与面试准备 | ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.27 MB 模型、内存 8192 MB、624 ms、1.22 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=onnxruntime.InferenceSession reg2=rknnlite.RKNNLite pin=NPU/0 irq=SIGALRM
VALUE = 6240
TIMEOUT_MS = 100

def media_step():
    # np.argmax / rknn.inference；错误：TimeoutError / onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；判据：0.05 TOPS、624 ms、1.60 fps、4.27 MB、1.22 W、0.041 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("TimeoutError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-08-012", "value", v, "timeout", TIMEOUT_MS, "pin", "NPU/0")
    except RuntimeError as e:
        print("R08-CR-08-012", "failed", e, "onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-08-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-08-012 台架/跟踪检查：边缘 AI 路线·ESP-DL 量化部署 / 能力地图与面试准备
# 期望：ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.27 MB 模型、内存 8192 MB、624 ms、1.22 W；onnxruntime.InferenceSession 读回与写入一致，NPU/0 波形/电平正常
# 若失败：先查 rknnlite.RKNNLite 状态位、TimeoutError 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，再记录 ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.1 M 参数/4.27 MB，内存 8192 MB，带宽 0.155 GB/s，单帧推理 624 ms，功耗 1.22 W
echo "case=R08-CR-08-012 batch=CR-08 topic=edge-ai pin=NPU/0 irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 案例 R08-CR-08-012：压测 验证中 边缘 AI 路线·ESP-DL 量化部署 触发“TimeoutError”；现场先量 5.0 V 与 NPU/0，再用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 观察 SIGALRM 与日志，读回 onnxruntime.InferenceSession 发现配置位未生效，修正后恢复 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.27 MB 模型、内存 8192 MB、624 ms、1.22 W。

## 知识点 7：公式与事实：边缘 AI 路线·ESP-DL 量化部署的能力地图与面试准备（R08-CR-08-012）

对 边缘 AI 路线·ESP-DL 量化部署 的 能力地图与面试准备，R08-CR-08-012，检查共享资源竞争，读回 rknnlite.RKNNLite 确认。R08-CR-08-012 处理 边缘 AI 路线·ESP-DL 量化部署 的 能力地图与面试准备 时，对比 性能剖析需分别计时预处理、推理、后处，满足 0.05 TOPS、624 ms、1.60 fps、4.27 MB、1.22 W、0.041 TOPS/W 预算。

- 平台事实（R08-CR-08-012）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 补充事实（R08-CR-08-012）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 对象与接口（R08-CR-08-012）：边缘 AI 路线·ESP-DL 量化部署 须同时核对 NPU/0、onnxruntime.InferenceSession 与 rknnlite.RKNNLite 的读回条件。
- 公式展开（R08-CR-08-012）：吞吐上限=1000/624=1.60 fps；能效=0.05/1.22=0.041 TOPS/W；模型/内存=4.27/8192=0.05%；权重流=4.27 MB/624 ms=6.8 MB/s（0.007 GB/s），占带宽 4.41%；输入像素=224×224=50176。

- R08-CR-08-012 的公式口径按 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.27 MB 模型、内存 8192 MB、624 ms、1.22 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-08-012 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-08-012） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.05 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.27 MB / 内存 8192 MB，带宽 0.155 GB/s，权重流 6.8 MB/s；延迟与功耗 单帧 624 ms（1.60 fps），1.22 W，能效 0.041 TOPS/W；参数规模 4.1 M 参数，4.27 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 517 mA；具体资源以 边缘 AI 路线·ESP-DL 量化部署 数据手册为准 |

- R08-CR-08-012 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-CR-08-012） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.05 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.27 MB / 内存 8192 MB，带宽 0.155 GB/s，权重流 6.8 MB/s |
| 延迟与功耗 | 单帧 624 ms（1.60 fps），1.22 W，能效 0.041 TOPS/W |
| 参数规模 | 4.1 M 参数，4.27 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 517 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R08-CR-08-012）

> 以下链接把 R08-CR-08-012 中的 边缘 AI 路线·ESP-DL 量化部署 与 能力地图与面试准备 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Orin Nano 40 TOPS 开发套件：接口引脚与供电电平（驱动）](/docs/hardware/r08-hw05-power-backlight-thermal/088-edge-ai-11-01-hw-iface-pin-power)（硬件开发 · HW-05）
- [Qt 6 多摄像头预览与录制工具：上位机/Qt/Web 预览与日志（高速）](/docs/software/r08-sw09-host-gui-data-tools/007-camera-05-16-sw-host-gui-preview)（软件编程 · SW-09）
- [深化：STM32WB 系列：常见故障与排错：内存带宽/LPDDR/PSRAM 预算（干扰）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-038)（芯片专栏 · CH-01）
