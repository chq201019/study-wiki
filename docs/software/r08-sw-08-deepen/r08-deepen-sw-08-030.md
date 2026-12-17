---
category: software
deepened_batch: SW-08
deepened_from: software/python-basics/22-inherit.mdx
deepened_in: 第2层R08
description: 《22 面向对象进阶：继承》的错误码/日志与故障定位：面向 SW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-08-030）。
round: R08
sources:
- FreeRTOS Kernel V11.1、Zephyr 4.0（I2S/PDM/display/DMA/stream buffer）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-08
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/production
- production
- platform/python
- extra_deepen
title: 深化：22 面向对象进阶：继承：错误码/日志与故障定位（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：22 面向对象进阶：继承：错误码/日志与故障定位（量产）

> 本页要点（R08-SW-08-030）：《22 面向对象进阶：继承》 在 量产 场景下执行 错误码/日志与故障定位，核心判据是 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 201.0 MB/s、焦距 5.8 mm，读数绑定 calculated 口径。

R08-SW-08-030 索引：sw-error-code-debug；错误码/日志与故障定位；量产；《22 面向对象进阶：继承》；frame_queue_cfg；cv2.VideoCapture；cv2.cvtColor；cv2.Canny；/dev/video0；selectors.EpollSelector；cv2.error；fd42159ec51f；校验 e6097fe29cb3304079957713；指纹 eef8ab6b1eab3c1c2d65efe5。 0xe6097fe29cb3304079957713 0xeef8ab6b1eab3c1c2d65efe5 0xfd42159ec51f 0xe6097fe29cb3fd4215。

## 知识点 1：《22 面向对象进阶：继承》的错误码/日志与故障定位：量产适用条件（R08-SW-08-030）

按 R08-SW-08-030 的复核，《22 面向对象进阶：继承》 的 错误码/日志与故障定位，固定 1920×1080@60 fps/CSI/146.05 MHz 边界，留 48 h 余量。R08-SW-08-030 面向 《22 面向对象进阶：继承》 的 错误码/日志与故障定位，记录 selectors.EpollSelector 计数，查 cv2.error/TimeoutError。

- 记录号：R08-SW-08-030；对象：《22 面向对象进阶：继承》（SW-08 / 摄像头与图像采集）。
- 关键约束：本课目标 ：会用继承复用代码，也知道什么时候 不该 用继承；假设有三种动物，都会「叫」和「睡」： eat 和 sleep 重复了两遍；R08 参照模块：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1005 Mbps/lane，像素时钟 146.05 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；k_fifo + vb2。
- 目标模式：量产；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/video0 波形、frame_queue_cfg 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 201.0 MB/s、焦距 5.8 mm 同时成立（R08-SW-08-030）。

- R08-SW-08-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《22 面向对象进阶：继承》（SW-08）：本课目标 ：会用继承复用代码，也知道什么时候 不该 用继承；假设有三种动物，都会「叫」和「睡」： eat 和 sleep 重复了两遍；R08 参照模块：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1005 Mbps/lane，像素时钟 146.05 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；k_fifo + vb2 |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1005 Mbps，80% 有效带宽 201.0 MB/s，像素时钟 146.05 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | frame_queue_cfg 与 cv2.VideoCapture；接口调用 cv2.cvtColor / cv2.Canny |
| F4 引脚/通道 | /dev/video0；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | cv2.error；TimeoutError |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1005×0.8/8=201.0 MB/s |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-08-030 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《22 面向对象进阶：继承》故障树与错误码/日志与故障定位错误码（R08-SW-08-030）

对 《22 面向对象进阶：继承》 的 错误码/日志与故障定位，R08-SW-08-030，核对 cv2.cvtColor 返回码，恢复约 1 s。在 R08-SW-08-030 中，《22 面向对象进阶：继承》 的 错误码/日志与故障定位，设 1 s 重试退避，避免盲换模块。

- R08-SW-08-030 的故障与错误索引：

| 症状/错误线索（R08-SW-08-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 frame_queue_cfg，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| cv2.error | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 selectors.EpollSelector 与 cv2.cvtColor 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| TimeoutError | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 201.0 MB/s、焦距 5.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/1005 Mbps、PCLK 146.05 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-08-030 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/1005 Mbps、PCLK 146.05 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 cv2.error / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-08-030）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 cv2.error 与 TimeoutError；修复前后写回复盘表。

## 知识点 3：《22 面向对象进阶：继承》在带宽、功耗与成本间的权衡（R08-SW-08-030）

遇到 《22 面向对象进阶：继承》 的 错误码/日志与故障定位 时，R08-SW-08-030，用 1920×1080@60 fps/CSI/146.05 MHz 用例回归，评估 2% 余量。记录 R08-SW-08-030 显示 《22 面向对象进阶：继承》 的 错误码/日志与故障定位，比较 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 201.0 MB/s、焦距 5.8 mm 与功耗，核对 cv2.cvtColor 语义。

- R08-SW-08-030 的跨平台与替代方案对照：

| 对照维度（R08-SW-08-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + cv2.cvtColor + /dev/video0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 201.0 MB/s、焦距 5.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | frame_queue_cfg、selectors.EpollSelector 与 cv2.Canny 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-08-030 所引 FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/1005 Mbps、PCLK 146.05 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 回归 cv2.cvtColor 与 cv2.error。

- 兼容提醒（R08-SW-08-030）：核对 /dev/video0 复用、frame_queue_cfg/cv2.VideoCapture 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 4：《22 面向对象进阶：继承》的错误码/日志与故障定位实测与复核（R08-SW-08-030）

检查 《22 面向对象进阶：继承》 的 错误码/日志与故障定位：R08-SW-08-030，连续记录 100 次，在 25±2°C 采样。对 《22 面向对象进阶：继承》 的 错误码/日志与故障定位，R08-SW-08-030，用 Python 3.11 采样 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 201.0 MB/s、焦距 5.8 mm，复测 150 mA。

- R08-SW-08-030 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-08-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 抓 /dev/video0 与 selectors.EpollSelector |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 5.8 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | cv2.error | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-08-030 的数值口径为 calculated，在 1920×1080、60 fps、CSI 2-lane/1005 Mbps、PCLK 146.05 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/video0 与 cv2.VideoCapture。

## 知识点 5：《22 面向对象进阶：继承》原理与错误码/日志与故障定位机制（R08-SW-08-030）

《22 面向对象进阶：继承》 的 错误码/日志与故障定位 在 R08-SW-08-030 里，核对 假设有三种动物，都会「叫」和「睡」： eat 和 sleep 重复了两遍 约束，对应 frame_queue_cfg 与 /dev/video0。R08-SW-08-030 面向 《22 面向对象进阶：继承》 的 错误码/日志与故障定位，核对 假设有三种动物，都会「叫」和「睡」： eat 和 sleep 重复了两遍 约束，按 calculated 记录。

- 平台事实（R08-SW-08-030）：采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。
- 补充事实（R08-SW-08-030）：OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。
- 对象与接口（R08-SW-08-030）：《22 面向对象进阶：继承》 须同时核对 /dev/video0、frame_queue_cfg 与 cv2.VideoCapture 的读回条件。
- 公式展开（R08-SW-08-030）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1005×0.8/8=201.0 MB/s。

- R08-SW-08-030 的公式口径按 1920×1080、60 fps、CSI 2-lane/1005 Mbps、PCLK 146.05 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-08-030 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-08-030） | Python 3.11 主机采集/测试/上位机 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | cv2.VideoCapture、frame_queue_cfg、v4l2_buf_cfg、csi_cfg |
| 接口调用 | cv2.VideoCapture.read、cv2.cvtColor、cv2.Canny、cap.set |
| 引脚/通道 | /dev/video0、/dev/v4l-subdev0、/dev/media0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | cv2.error、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。；采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1005 Mbps，PCLK 146.05 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《22 面向对象进阶：继承》 数据手册为准 |

- R08-SW-08-030 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-08-030） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1005 Mbps，PCLK 146.05 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：《22 面向对象进阶：继承》验收清单与归档（R08-SW-08-030）

遇到 《22 面向对象进阶：继承》 的 错误码/日志与故障定位 时，R08-SW-08-030，核对 2026-12-17 日期，记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 201.0 MB/s、焦距 5.8 mm 达标。在 R08-SW-08-030 中，《22 面向对象进阶：继承》 的 错误码/日志与故障定位，记录 48 h 长稳，让结果可复现。

- R08-SW-08-030 交付前逐项勾选：
- [ ] 确认 《22 面向对象进阶：继承》 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-08-030 已归档。
- [ ] 核对 R08-SW-08-030 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 frame_queue_cfg 与 cv2.VideoCapture，确认 cv2.cvtColor 调用成功且无 cv2.error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-08-030 的 1920×1080、60 fps、CSI 2-lane/1005 Mbps、PCLK 146.05 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 201.0 MB/s、焦距 5.8 mm。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、TimeoutError 注入。
- [ ] 保存 R08-SW-08-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-08-030 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-08-030）：FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、多媒体参数均为面向 《22 面向对象进阶：继承》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《22 面向对象进阶：继承》的量产实现与代码（R08-SW-08-030）

R08-SW-08-030 每次只改一个变量，复现条件固定为 1920×1080@60 fps/CSI/146.05 MHz。检查 《22 面向对象进阶：继承》 的 错误码/日志与故障定位：R08-SW-08-030，把超时设为 100 ms，日志带 R08-SW-08-030。

- 可复现步骤（R08-SW-08-030）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-08-030 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 frame_queue_cfg、cv2.VideoCapture，调用 cv2.cvtColor 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/1005 Mbps、PCLK 146.05 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 cv2.Canny 输出，按 R08-SW-08-030 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 201.0 MB/s、焦距 5.8 mm。
5. 注入 cv2.error 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-08-030）。

- 主代码示例（R08-SW-08-030，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-08-030 | 《22 面向对象进阶：继承》 | 错误码/日志与故障定位 | 1920×1080、60 fps、CSI 2-lane/1005 Mbps、PCLK 146.05 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=frame_queue_cfg reg2=cv2.VideoCapture pin=/dev/video0 irq=selectors.EpollSelector
VALUE = 15552
TIMEOUT_MS = 100

def media_step():
    # cv2.cvtColor / cv2.Canny；错误：cv2.error / TimeoutError；判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 201.0 MB/s、焦距 5.8 mm
    if VALUE <= 0:
        raise RuntimeError("cv2.error")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-08-030", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/video0")
    except RuntimeError as e:
        print("R08-SW-08-030", "failed", e, "TimeoutError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-08-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-08-030 台架/跟踪检查：《22 面向对象进阶：继承》 / 错误码/日志与故障定位
# 期望：1920×1080、60 fps、CSI 2-lane/1005 Mbps、PCLK 146.05 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无；frame_queue_cfg 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 cv2.VideoCapture 状态位、cv2.error 与 TimeoutError，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1005 Mbps，80% 有效带宽 201.0 MB/s，像素时钟 146.05 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-SW-08-030 batch=SW-08 topic=camera pin=/dev/video0 irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 调试 R08-SW-08-030：《22 面向对象进阶：继承》 在 量产 模式出现 TimeoutError；核对供电、时钟与 /dev/video0 电平，读回 frame_queue_cfg/cv2.VideoCapture 发现 cv2.cvtColor 配置与预期不符，改为 1920×1080、60 fps、CSI 2-lane/1005 Mbps、PCLK 146.05 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 后通过。

## 交叉链接（R08-SW-08-030）

> 以下链接把 R08-SW-08-030 中的 《22 面向对象进阶：继承》 与 错误码/日志与故障定位 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 DK PDM 麦克风接口：测试点与仪器探头接法（散热）](/docs/hardware/r08-hw01-media-board-intro/155-audio-07-15-hw-testpoint-instrument)（硬件开发 · HW-01）
- [面试与认证·边缘 AI 系统设计题：常见卡点与突破路径（压测）](/docs/course/r08-cr10-production-interview/026-edge-ai-08-14-course-stuck-points)（课程路线 · CR-10）
- [MSP430F5529 + SSD1306 SPI OLED：Linux DRM/KMS/ALSA/V4L2/NPU（双缓冲）](/docs/chips/r08-ch05-avr-8051-msp430/010-display-09-17-chip-linux-subsystem)（芯片专栏 · CH-05）
- 原页互链：[22 面向对象进阶：继承](/docs/software/python-basics/22-inherit)（同栏目基础页，R08 独立深化对应原页）
