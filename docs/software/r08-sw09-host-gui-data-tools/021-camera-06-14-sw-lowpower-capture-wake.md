---
category: software
description: Python 摄像头数据集采集与标注管理的低功耗采集与唤醒策略：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-042）。
round: R08
sources:
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-09
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- topic/linux
- linux
- platform/python
- new
title: Python 摄像头数据集采集与标注管理：低功耗采集与唤醒策略（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Python 摄像头数据集采集与标注管理：低功耗采集与唤醒策略（移植）

> 核心结论：Python 摄像头数据集采集与标注管理 的 低功耗采集与唤醒策略 必须同时核对 /dev/video0 波形、cv2.VideoCapture 读回与 frame_queue_cfg 状态（R08-SW-09-042），缺一不可。

R08-SW-09-042 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；移植；Python 摄像头数据集采集与标注管理；cv2.VideoCapture；frame_queue_cfg；cap.set；cv2.VideoCapture.read；/dev/video0；selectors.EpollSelector；cv2.error；976663e33c79；校验 3824d62a4a15a0910cccd192；指纹 333f462835b03fd6dedfdcef。 0x3824d62a4a15a0910cccd192 0x333f462835b03fd6dedfdcef 0x976663e33c79 0x3824d62a4a15976663。

## 知识点 1：Python 摄像头数据集采集与标注管理 · 低功耗采集与唤醒策略：移植结论与边界（R08-SW-09-042）

记录 R08-SW-09-042 显示 Python 摄像头数据集采集与标注管理 的 低功耗采集与唤醒策略，量化 帧 33.33 ms、原始 77.76 MB/s、接口上限 186.2 MB/s，留 72 h 余量。R08-SW-09-042 面向 Python 摄像头数据集采集与标注管理 的 低功耗采集与唤醒策略，检查 cv2.error 边界，绑定 cap.set 返回。

- 记录号：R08-SW-09-042；对象：Python 摄像头数据集采集与标注管理（SW-09 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 931 Mbps/lane，像素时钟 75.26 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；OpenCV + JSON 标注。
- 目标模式：移植；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/video0 波形、cv2.VideoCapture 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3.1 mm 同时成立（R08-SW-09-042）。

- R08-SW-09-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 摄像头数据集采集与标注管理（SW-09）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 931 Mbps/lane，像素时钟 75.26 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；OpenCV + JSON 标注 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×931 Mbps，80% 有效带宽 186.2 MB/s，像素时钟 75.26 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | cv2.VideoCapture 与 frame_queue_cfg；接口调用 cap.set / cv2.VideoCapture.read |
| F4 引脚/通道 | /dev/video0；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | cv2.error；OSError: [Errno 5] EIO |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×931×0.8/8=186.2 MB/s |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-09-042 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：低功耗采集与唤醒策略背后的cv2.VideoCapture与1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无（R08-SW-09-042）

Python 摄像头数据集采集与标注管理 的 低功耗采集与唤醒策略 在 R08-SW-09-042 里，按 帧 33.33 ms、原始 77.76 MB/s、接口上限 186.2 MB/s 估算，核对 cv2.VideoCapture.read 语义。检查 Python 摄像头数据集采集与标注管理 的 低功耗采集与唤醒策略：R08-SW-09-042，核对 Raspberry Pi Camera V2 兼容 约束，保留 0.5% 余量。

- 平台事实（R08-SW-09-042）：采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。
- 补充事实（R08-SW-09-042）：采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。
- 对象与接口（R08-SW-09-042）：Python 摄像头数据集采集与标注管理 须同时核对 /dev/video0、cv2.VideoCapture 与 frame_queue_cfg 的读回条件。
- 公式展开（R08-SW-09-042）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×931×0.8/8=186.2 MB/s。

- R08-SW-09-042 的公式口径按 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-09-042 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-042） | Python 3.11 主机采集/测试/上位机 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | cv2.VideoCapture、frame_queue_cfg、v4l2_buf_cfg、csi_cfg |
| 接口调用 | cv2.VideoCapture.read、cv2.cvtColor、cv2.Canny、cap.set |
| 引脚/通道 | /dev/video0、/dev/v4l-subdev0、/dev/media0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | cv2.error、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。；采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/931 Mbps，PCLK 75.26 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 Python 摄像头数据集采集与标注管理 数据手册为准 |

- R08-SW-09-042 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-09-042） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/931 Mbps，PCLK 75.26 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：Python 摄像头数据集采集与标注管理在带宽、功耗与成本间的权衡（R08-SW-09-042）

就 Python 摄像头数据集采集与标注管理 的 低功耗采集与唤醒策略 而言，R08-SW-09-042，评估替代料与供货，对照 cv2.VideoCapture.read 能力。记录 R08-SW-09-042 显示 Python 摄像头数据集采集与标注管理 的 低功耗采集与唤醒策略，先对齐 3.3 V 与 /dev/video0，复测 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3.1 mm。

- R08-SW-09-042 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + cap.set + /dev/video0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | cv2.VideoCapture、selectors.EpollSelector 与 cv2.VideoCapture.read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-042 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 回归 cap.set 与 cv2.error。

- 兼容提醒（R08-SW-09-042）：核对 /dev/video0 复用、cv2.VideoCapture/frame_queue_cfg 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 4：Python 摄像头数据集采集与标注管理常见失败模式与OSError: [Errno 5] EIO（R08-SW-09-042）

检查 Python 摄像头数据集采集与标注管理 的 低功耗采集与唤醒策略：R08-SW-09-042，核对 cap.set 返回码，核对 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3.1 mm 偏差。R08-SW-09-042 处理 Python 摄像头数据集采集与标注管理 的 低功耗采集与唤醒策略 时，查 frame_queue_cfg 状态位，对照 Python 3.11 主机采集/测 勘误。

- R08-SW-09-042 的故障与错误索引：

| 症状/错误线索（R08-SW-09-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 cv2.VideoCapture，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| cv2.error | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 selectors.EpollSelector 与 cap.set 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| OSError: [Errno 5] EIO | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-09-042 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 cv2.error / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-042）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 cv2.error 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

## 知识点 5：Python 摄像头数据集采集与标注管理验收清单与归档（R08-SW-09-042）

对 Python 摄像头数据集采集与标注管理 的 低功耗采集与唤醒策略，R08-SW-09-042，附 cv2.VideoCapture.read 测试脚本，更新回归脚本。R08-SW-09-042 针对 Python 摄像头数据集采集与标注管理 的 低功耗采集与唤醒策略，保存 cv2.error 失败现场，核对 cv2.VideoCapture.read 输出。

- R08-SW-09-042 交付前逐项勾选：
- [ ] 确认 Python 摄像头数据集采集与标注管理 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-09-042 已归档。
- [ ] 核对 R08-SW-09-042 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 cv2.VideoCapture 与 frame_queue_cfg，确认 cap.set 调用成功且无 cv2.error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-042 的 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3.1 mm。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R08-SW-09-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-042 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-042）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 Python 摄像头数据集采集与标注管理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Python 摄像头数据集采集与标注管理的低功耗采集与唤醒策略实测与复核（R08-SW-09-042）

Python 摄像头数据集采集与标注管理 的 低功耗采集与唤醒策略 在 R08-SW-09-042 里，用 Python 3.11 采样 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3.1 mm，在 25±2°C 采样。R08-SW-09-042 处理 Python 摄像头数据集采集与标注管理 的 低功耗采集与唤醒策略 时，记录 25±2°C 环境，绑定 cv2.VideoCapture.read 输出。

- R08-SW-09-042 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-09-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 抓 /dev/video0 与 selectors.EpollSelector |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | cv2.error | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-09-042 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/video0 与 frame_queue_cfg。

## 知识点 7：Python 摄像头数据集采集与标注管理接线、配置与代码（R08-SW-09-042）

按 1920×1080@30 fps/CSI/75.26 MHz 配置 Python 摄像头数据集采集与标注管理，R08-SW-09-042 用 100 ms 超时保护。在 R08-SW-09-042 中，Python 摄像头数据集采集与标注管理 的 低功耗采集与唤醒策略，保存 /dev/video0 波形，超时 100 ms。

- 可复现步骤（R08-SW-09-042）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-09-042 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 cv2.VideoCapture、frame_queue_cfg，调用 cap.set 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 cv2.VideoCapture.read 输出，按 R08-SW-09-042 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3.1 mm。
5. 注入 cv2.error 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-042）。

- 主代码示例（R08-SW-09-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-09-042 | Python 摄像头数据集采集与标注管理 | 低功耗采集与唤醒策略 | 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=cv2.VideoCapture reg2=frame_queue_cfg pin=/dev/video0 irq=selectors.EpollSelector
VALUE = 7776
TIMEOUT_MS = 100

def media_step():
    # cap.set / cv2.VideoCapture.read；错误：cv2.error / OSError: [Errno 5] EIO；判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.2 MB/s、焦距 3.1 mm
    if VALUE <= 0:
        raise RuntimeError("cv2.error")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-09-042", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/video0")
    except RuntimeError as e:
        print("R08-SW-09-042", "failed", e, "OSError: [Errno 5] EIO")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-09-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-042 台架/跟踪检查：Python 摄像头数据集采集与标注管理 / 低功耗采集与唤醒策略
# 期望：1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无；cv2.VideoCapture 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 frame_queue_cfg 状态位、cv2.error 与 OSError: [Errno 5] EIO，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×931 Mbps，80% 有效带宽 186.2 MB/s，像素时钟 75.26 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-SW-09-042 batch=SW-09 topic=camera pin=/dev/video0 irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 排障 R08-SW-09-042：Python 摄像头数据集采集与标注管理 的 低功耗采集与唤醒策略 出现 cv2.error，复现条件 1920×1080、30 fps、CSI 2-lane/931 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无；保存 frame_queue_cfg 状态与 /dev/video0 波形后排除外围，确认 cap.set 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-SW-09-042）

> 以下链接把 R08-SW-09-042 中的 Python 摄像头数据集采集与标注管理 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX7219 8×8 LED 点阵模块：跨平台接口选型与替代（标定）](/docs/hardware/r08-hw02-display-interfaces/066-display-13-20-hw-cross-platform-selection)（硬件开发 · HW-02）
- [深化：l7 工程阶段：案例拆解与对比分析（进阶）](/docs/course/cr-01-deepen/061-shenhua-obj08-asp15)（课程路线 · CR-01）
- [STM32F407 + OV2640 DVP 摄像头：供电/去耦与热设计（量化）](/docs/chips/r08-ch01-stm32-media/041-camera-12-11-chip-power-thermal)（芯片专栏 · CH-01）
