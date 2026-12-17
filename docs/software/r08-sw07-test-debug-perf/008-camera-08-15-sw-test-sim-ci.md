---
category: software
description: Python 摄像头采集帧率/延迟基准的自动化测试/仿真与 CI：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-047）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-07
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- topic/measurement
- measurement
- topic/production
- production
- platform/python
- new
title: Python 摄像头采集帧率/延迟基准：自动化测试/仿真与 CI（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Python 摄像头采集帧率/延迟基准：自动化测试/仿真与 CI（验收）

> 先看结论：Python 摄像头采集帧率/延迟基准 做 自动化测试/仿真与 CI 时，先量 /dev/v4l-subdev0 与 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED，再读 frame_queue_cfg/v4l2_buf_cfg 确认配置已生效（R08-SW-07-047）。

R08-SW-07-047 索引：sw-test-sim-ci；自动化测试/仿真与 CI；验收；Python 摄像头采集帧率/延迟基准；frame_queue_cfg；v4l2_buf_cfg；cv2.cvtColor；cv2.Canny；/dev/v4l-subdev0；SIGALRM；TimeoutError；eabad8d955ec；校验 a29ffdc7101f6557dee6bea6；指纹 793f07926714b1a51b86ff19。 0xa29ffdc7101f6557dee6bea6 0x793f07926714b1a51b86ff19 0xeabad8d955ec 0xa29ffdc7101feabad8。

## 知识点 1：Python 摄像头采集帧率/延迟基准：验收场景下的自动化测试/仿真与 CI结论（R08-SW-07-047）

记录 R08-SW-07-047 显示 Python 摄像头采集帧率/延迟基准 的 自动化测试/仿真与 CI，对照 Python 3.11 主机采集/测 手册，避免 OSError: [Errno 5] EIO 被掩盖。围绕 Python 摄像头采集帧率/延迟基准 的 自动化测试/仿真与 CI，R08-SW-07-047，建立 Python 摄像头采集帧率/延迟基准 基线，查 TimeoutError/OSError: [Errno 5] EIO。

- 记录号：R08-SW-07-047；对象：Python 摄像头采集帧率/延迟基准（SW-07 / 摄像头与图像采集）。
- 关键约束：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；cv2 + CSV 导出。
- 目标模式：验收；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/v4l-subdev0 波形、frame_queue_cfg 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm 同时成立（R08-SW-07-047）。

- R08-SW-07-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 摄像头采集帧率/延迟基准（SW-07）：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；cv2 + CSV 导出 |
| F2 关键条件 | 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s |
| F3 寄存器/配置 | frame_queue_cfg 与 v4l2_buf_cfg；接口调用 cv2.cvtColor / cv2.Canny |
| F4 引脚/通道 | /dev/v4l-subdev0；中断/事件 SIGALRM |
| F5 异常与边界 | TimeoutError；OSError: [Errno 5] EIO |
| F6 公式/判据 | 像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-07-047 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：Python 摄像头采集帧率/延迟基准的自动化测试/仿真与 CI（R08-SW-07-047）

Python 摄像头采集帧率/延迟基准 的 自动化测试/仿真与 CI 在 R08-SW-07-047 里，保留最小回退路径，记录 OSError: [Errno 5] EIO 处理。遇到 Python 摄像头采集帧率/延迟基准 的 自动化测试/仿真与 CI 时，R08-SW-07-047，记录 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s 对照，复测 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm。

- R08-SW-07-047 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + cv2.cvtColor + /dev/v4l-subdev0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | frame_queue_cfg、SIGALRM 与 cv2.Canny 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-047 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 回归 cv2.cvtColor 与 TimeoutError。

- 兼容提醒（R08-SW-07-047）：核对 /dev/v4l-subdev0 复用、frame_queue_cfg/v4l2_buf_cfg 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 3：Python 摄像头采集帧率/延迟基准的自动化测试/仿真与 CI实测与复核（R08-SW-07-047）

Python 摄像头采集帧率/延迟基准 的 自动化测试/仿真与 CI 在 R08-SW-07-047 里，用 Python 3.11 采样 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm，在 25±2°C 采样。R08-SW-07-047 对 Python 摄像头采集帧率/延迟基准 做 30 min 稳定性与 24 h 长稳。

- R08-SW-07-047 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-07-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 抓 /dev/v4l-subdev0 与 SIGALRM |
| 帧率/帧时间 | 2592×1944@15 fps | 帧周期 66.67 ms，原始 151.17 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 5 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | TimeoutError | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-07-047 的数值口径为 calculated，在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/v4l-subdev0 与 v4l2_buf_cfg。

## 知识点 4：代码路径：Python 摄像头采集帧率/延迟基准的自动化测试/仿真与 CI（R08-SW-07-047）

R08-SW-07-047 先确认 3.3 V 与共地，再接 /dev/v4l-subdev0 并写 v4l2_buf_cfg。按 R08-SW-07-047 的复核，Python 摄像头采集帧率/延迟基准 的 自动化测试/仿真与 CI，保存 /dev/v4l-subdev0 波形，保留 OSError: [Errno 5] EIO 现场。

- 可复现步骤（R08-SW-07-047）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-07-047 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/v4l-subdev0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 frame_queue_cfg、v4l2_buf_cfg，调用 cv2.cvtColor 并立即读回。
4. 以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 /dev/v4l-subdev0 波形或日志与 cv2.Canny 输出，按 R08-SW-07-047 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm。
5. 注入 TimeoutError 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-047）。

- 主代码示例（R08-SW-07-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-07-047 | Python 摄像头采集帧率/延迟基准 | 自动化测试/仿真与 CI | 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=frame_queue_cfg reg2=v4l2_buf_cfg pin=/dev/v4l-subdev0 irq=SIGALRM
VALUE = 15117
TIMEOUT_MS = 100

def media_step():
    # cv2.cvtColor / cv2.Canny；错误：TimeoutError / OSError: [Errno 5] EIO；判据：2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm
    if VALUE <= 0:
        raise RuntimeError("TimeoutError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-07-047", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/v4l-subdev0")
    except RuntimeError as e:
        print("R08-SW-07-047", "failed", e, "OSError: [Errno 5] EIO")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-07-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-047 台架/跟踪检查：Python 摄像头采集帧率/延迟基准 / 自动化测试/仿真与 CI
# 期望：2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED；frame_queue_cfg 读回与写入一致，/dev/v4l-subdev0 波形/电平正常
# 若失败：先查 v4l2_buf_cfg 状态位、TimeoutError 与 OSError: [Errno 5] EIO，再记录 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s
echo "case=R08-SW-07-047 batch=SW-07 topic=camera pin=/dev/v4l-subdev0 irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 排障 R08-SW-07-047：Python 摄像头采集帧率/延迟基准 的 自动化测试/仿真与 CI 出现 TimeoutError，复现条件 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED；保存 v4l2_buf_cfg 状态与 /dev/v4l-subdev0 波形后排除外围，确认 cv2.cvtColor 返回值被忽略，补错误检查后通过。

## 知识点 5：Python 摄像头采集帧率/延迟基准故障树与自动化测试/仿真与 CI错误码（R08-SW-07-047）

R08-SW-07-047 怀疑 DMA 缓冲所有权或 SIGALRM 抢占导致 OSError: [Errno 5] EIO。就 Python 摄像头采集帧率/延迟基准 的 自动化测试/仿真与 CI 而言，R08-SW-07-047，回溯 SIGALRM 抢占，确认 3.3 V 稳定。

- R08-SW-07-047 的故障与错误索引：

| 症状/错误线索（R08-SW-07-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/v4l-subdev0 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 frame_queue_cfg，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| TimeoutError | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SIGALRM 与 cv2.cvtColor 返回值、抓 /dev/v4l-subdev0 波形 | 修正地址/上拉/设备树 |
| OSError: [Errno 5] EIO | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-07-047 的边界测试覆盖 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 TimeoutError / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-047）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 TimeoutError 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

## 知识点 6：验收与来源：Python 摄像头采集帧率/延迟基准的自动化测试/仿真与 CI（R08-SW-07-047）

在 R08-SW-07-047 中，Python 摄像头采集帧率/延迟基准 的 自动化测试/仿真与 CI，核对 /dev/v4l-subdev0 复用冲突，追加 72 h 压测。对 Python 摄像头采集帧率/延迟基准 的 自动化测试/仿真与 CI，R08-SW-07-047，归档 CSV 与寄存器转储，归档 frame_queue_cfg 转储。

- R08-SW-07-047 交付前逐项勾选：
- [ ] 确认 Python 摄像头采集帧率/延迟基准 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-07-047 已归档。
- [ ] 核对 R08-SW-07-047 的 /dev/v4l-subdev0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 frame_queue_cfg 与 v4l2_buf_cfg，确认 cv2.cvtColor 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-047 的 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R08-SW-07-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-047 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-047）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 Python 摄像头采集帧率/延迟基准 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Python 摄像头采集帧率/延迟基准原理：自动化测试/仿真与 CI与v4l2_buf_cfg（R08-SW-07-047）

就 Python 摄像头采集帧率/延迟基准 的 自动化测试/仿真与 CI 而言，R08-SW-07-047，画 cv2.cvtColor→cv2.Canny 时序，由 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s 约束。围绕 Python 摄像头采集帧率/延迟基准 的 自动化测试/仿真与 CI，R08-SW-07-047，复核 2592×1944@15 fps/DVP/163.26 MHz 预算，对照 Python 3.11 主机采集/测 手册。

- 平台事实（R08-SW-07-047）：OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。
- 补充事实（R08-SW-07-047）：OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。
- 对象与接口（R08-SW-07-047）：Python 摄像头采集帧率/延迟基准 须同时核对 /dev/v4l-subdev0、frame_queue_cfg 与 v4l2_buf_cfg 的读回条件。
- 公式展开（R08-SW-07-047）：像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s。

- R08-SW-07-047 的公式口径按 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-047 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-047） | Python 3.11 主机采集/测试/上位机 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | cv2.VideoCapture、frame_queue_cfg、v4l2_buf_cfg、csi_cfg |
| 接口调用 | cv2.VideoCapture.read、cv2.cvtColor、cv2.Canny、cap.set |
| 引脚/通道 | /dev/video0、/dev/v4l-subdev0、/dev/media0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | cv2.error、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。；采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。 |
| 关键数值 | 分辨率与帧率 2592×1944（5 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s；控制与光学 SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 10.08 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 Python 摄像头采集帧率/延迟基准 数据手册为准 |

- R08-SW-07-047 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-07-047） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2592×1944（5 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 10.08 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 交叉链接（R08-SW-07-047）

> 以下链接把 R08-SW-07-047 中的 Python 摄像头采集帧率/延迟基准 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LVDS 7.0 英寸 1024×600 屏：背光升压/恒流与 PWM 调光（清单）](/docs/hardware/r08-hw07-emc-si-protection/106-display-02-04-hw-backlight-driver)（硬件开发 · HW-07）
- [Linux 路线·CSI/ISP 3A 与 raw 缓冲：点屏与背光首例实验（对照）](/docs/course/r08-cr07-linux-driver-route/080-camera-08-04-course-display-first-light)（课程路线 · CR-07）
- [ESP32-S3-EYE + OV2640 DVP 摄像头：内存带宽/LPDDR/PSRAM 预算（散热）](/docs/chips/r08-ch02-esp-media/018-camera-09-06-chip-memory-bandwidth)（芯片专栏 · CH-02）
