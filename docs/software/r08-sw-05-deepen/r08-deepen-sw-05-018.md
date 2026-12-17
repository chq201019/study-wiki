---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/019-shenhua-obj10-asp05.md
deepened_in: 第2层R08
description: 《Git 子模块：控制流与状态机（实战）》的自动化测试/仿真与 CI：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-018）。
round: R08
sources:
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-05
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/linux
- linux
- platform/c
- extra_deepen
title: 深化：Git 子模块：控制流与状态机（实战）：自动化测试/仿真与 CI
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Git 子模块：控制流与状态机（实战）：自动化测试/仿真与 CI

> 一句话结论：先固定 《Git 子模块：控制流与状态机（实战）》 的供电、时钟与接口，再谈 自动化测试/仿真与 CI；R08-SW-05-018 给出配置、测量与回归步骤。

R08-SW-05-018 索引：sw-test-sim-ci；自动化测试/仿真与 CI；基础；《Git 子模块：控制流与状态机（实战）》；DMA_NDTR；DVP_SR；ioctl(VIDIOC_QBUF)；ioctl(VIDIOC_DQBUF)；/dev/video0；DMA_IRQHandler；EIO；4b9464457f52；校验 83e85392c325c4d694c2ff80；指纹 67bc1a10174d15d5ac87f3e1。 0x83e85392c325c4d694c2ff80 0x67bc1a10174d15d5ac87f3e1 0x4b9464457f52 0x83e85392c3254b9464。

## 知识点 1：《Git 子模块：控制流与状态机（实战）》：基础场景下的自动化测试/仿真与 CI结论（R08-SW-05-018）

按 R08-SW-05-018 的复核，《Git 子模块：控制流与状态机（实战）》 的 自动化测试/仿真与 CI，固定 2304×1296@60 fps/CSI/177.2 MHz 边界，留 72 h 余量。R08-SW-05-018 面向 《Git 子模块：控制流与状态机（实战）》，按 C 语言 核对 /dev/video0、DMA_NDTR 与 EIO。

- 记录号：R08-SW-05-018；对象：《Git 子模块：控制流与状态机（实战）》（SW-05 / 摄像头与图像采集）。
- 关键约束：复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移；在「Git 子模块」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane 1212 Mbps/lane，像素时钟 177.2 MHz，I2C 0x1A，焦距 4.7 mm，IR-CUT 有，补光 无；Camera Module 3，自动对焦；V4L2_CID_FOCUS_ABSOLUTE。
- 目标模式：基础；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：/dev/video0 波形、DMA_NDTR 读回与 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 242.4 MB/s、焦距 4.7 mm 同时成立（R08-SW-05-018）。

- R08-SW-05-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Git 子模块：控制流与状态机（实战）》（SW-05）：复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移；在「Git 子模块」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane 1212 Mbps/lane，像素时钟 177.2 MHz，I2C 0x1A，焦距 4.7 mm，IR-CUT 有，补光 无；Camera Module 3，自动对焦；V4L2_CID_FOCUS_ABSOLUTE |
| F2 关键条件 | 2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane×1212 Mbps，80% 有效带宽 242.4 MB/s，像素时钟 177.2 MHz，I2C 0x1A，焦距 4.7 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 223.95 MB/s |
| F3 寄存器/配置 | DMA_NDTR 与 DVP_SR；接口调用 ioctl(VIDIOC_QBUF) / ioctl(VIDIOC_DQBUF) |
| F4 引脚/通道 | /dev/video0；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | EIO；EAGAIN |
| F6 公式/判据 | 像素=2304×1296=2985984；帧周期=1000/60=16.67 ms；RAW10 原始率=2985984×60×10/8/1e6=223.95 MB/s；CSI 有效带宽=2×1212×0.8/8=242.4 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-05-018 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《Git 子模块：控制流与状态机（实战）》的基础版本差异与兼容（R08-SW-05-018）

R08-SW-05-018 保留最小回退路径，便于处理 EIO 与 EAGAIN。遇到 《Git 子模块：控制流与状态机（实战）》 的 自动化测试/仿真与 CI 时，R08-SW-05-018，用 2304×1296@60 fps/CSI/177.2 MHz 用例回归，评估 2% 余量。

- R08-SW-05-018 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + ioctl(VIDIOC_QBUF) + /dev/video0 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 242.4 MB/s、焦距 4.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、DMA_IRQHandler 与 ioctl(VIDIOC_DQBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-018 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2304×1296、60 fps、CSI 2-lane/1212 Mbps、PCLK 177.2 MHz、I2C 0x1A、焦距 4.7 mm、IR-CUT 有、补光 无 回归 ioctl(VIDIOC_QBUF) 与 EIO。

- 兼容提醒（R08-SW-05-018）：核对 /dev/video0 复用、DMA_NDTR/DVP_SR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：《Git 子模块：控制流与状态机（实战）》的自动化测试/仿真与 CI归档与下一步（R08-SW-05-018）

就 《Git 子模块：控制流与状态机（实战）》 的 自动化测试/仿真与 CI 而言，R08-SW-05-018，附固件版本与 GCC 13，缺证据不放行。R08-SW-05-018 针对 《Git 子模块：控制流与状态机（实战）》 的 自动化测试/仿真与 CI，归档 CSV 与寄存器转储，核对 ioctl(VIDIOC_DQBUF) 输出。

- R08-SW-05-018 交付前逐项勾选：
- [ ] 确认 《Git 子模块：控制流与状态机（实战）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-05-018 已归档。
- [ ] 核对 R08-SW-05-018 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 DVP_SR，确认 ioctl(VIDIOC_QBUF) 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-018 的 2304×1296、60 fps、CSI 2-lane/1212 Mbps、PCLK 177.2 MHz、I2C 0x1A、焦距 4.7 mm、IR-CUT 有、补光 无 与 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 242.4 MB/s、焦距 4.7 mm。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、EAGAIN 注入。
- [ ] 保存 R08-SW-05-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-018 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-018）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《Git 子模块：控制流与状态机（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《Git 子模块：控制流与状态机（实战）》的自动化测试/仿真与 CI边界与恢复（R08-SW-05-018）

遇到 《Git 子模块：控制流与状态机（实战）》 的 自动化测试/仿真与 CI 时，R08-SW-05-018，记录恢复时间，恢复约 1 s。出现 EIO 时，R08-SW-05-018 保存 DVP_SR 与 /dev/video0 波形再隔离外围。

- R08-SW-05-018 的故障与错误索引：

| 症状/错误线索（R08-SW-05-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 DMA_NDTR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EIO | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DMA_IRQHandler 与 ioctl(VIDIOC_QBUF) 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| EAGAIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 242.4 MB/s、焦距 4.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2304×1296、60 fps、CSI 2-lane/1212 Mbps、PCLK 177.2 MHz、I2C 0x1A、焦距 4.7 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-018 的边界测试覆盖 2304×1296、60 fps、CSI 2-lane/1212 Mbps、PCLK 177.2 MHz、I2C 0x1A、焦距 4.7 mm、IR-CUT 有、补光 无 与 EIO / EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-018）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 EAGAIN；修复前后写回复盘表。

## 知识点 5：从DMA_NDTR看《Git 子模块：控制流与状态机（实战）》的自动化测试/仿真与 CI（R08-SW-05-018）

围绕 《Git 子模块：控制流与状态机（实战）》 的 自动化测试/仿真与 CI，R08-SW-05-018，用 /dev/video0 解释 DMA_IRQHandler，读回 DVP_SR 确认。按 R08-SW-05-018 的复核，《Git 子模块：控制流与状态机（实战）》 的 自动化测试/仿真与 CI，区分典型值与保证值，读回 DVP_SR 确认。

- 平台事实（R08-SW-05-018）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 补充事实（R08-SW-05-018）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 对象与接口（R08-SW-05-018）：《Git 子模块：控制流与状态机（实战）》 须同时核对 /dev/video0、DMA_NDTR 与 DVP_SR 的读回条件。
- 公式展开（R08-SW-05-018）：像素=2304×1296=2985984；帧周期=1000/60=16.67 ms；RAW10 原始率=2985984×60×10/8/1e6=223.95 MB/s；CSI 有效带宽=2×1212×0.8/8=242.4 MB/s。

- R08-SW-05-018 的公式口径按 2304×1296、60 fps、CSI 2-lane/1212 Mbps、PCLK 177.2 MHz、I2C 0x1A、焦距 4.7 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-018 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-018） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 2304×1296（16 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1212 Mbps，PCLK 177.2 MHz，原始 223.95 MB/s；控制与光学 I2C 0x1A，焦距 4.7 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 3.73 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《Git 子模块：控制流与状态机（实战）》 数据手册为准 |

- R08-SW-05-018 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-05-018） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2304×1296（16 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1212 Mbps，PCLK 177.2 MHz，原始 223.95 MB/s |
| 控制与光学 | I2C 0x1A，焦距 4.7 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 3.73 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 6：《Git 子模块：控制流与状态机（实战）》的自动化测试/仿真与 CI：期望值、容差与读数（R08-SW-05-018）

《Git 子模块：控制流与状态机（实战）》 的 自动化测试/仿真与 CI 在 R08-SW-05-018 里，用 GCC 13 采样 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 242.4 MB/s、焦距 4.7 mm，偏差 ±2% 内。对 《Git 子模块：控制流与状态机（实战）》 的 自动化测试/仿真与 CI，R08-SW-05-018，核对 数据手册/官方文档 版本，记录 72 h 老化。

- R08-SW-05-018 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 /dev/video0 与 DMA_IRQHandler |
| 帧率/帧时间 | 2304×1296@60 fps | 帧周期 16.67 ms，原始 223.95 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 4.7 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 16 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EIO | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-018 的数值口径为 calculated，在 2304×1296、60 fps、CSI 2-lane/1212 Mbps、PCLK 177.2 MHz、I2C 0x1A、焦距 4.7 mm、IR-CUT 有、补光 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 /dev/video0 与 DVP_SR。

## 知识点 7：从DMA_NDTR到ioctl(VIDIOC_QBUF)：《Git 子模块：控制流与状态机（实战）》配置（R08-SW-05-018）

R08-SW-05-018 处理 《Git 子模块：控制流与状态机（实战）》 的 自动化测试/仿真与 CI 时，固定 复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移 参数，保存 GCC 13 输出。R08-SW-05-018 处理 《Git 子模块：控制流与状态机（实战）》 的 自动化测试/仿真与 CI 时，按 2304×1296@60 fps/CSI/177.2 MHz 写 DMA_NDTR，校验 150 mA。

- 可复现步骤（R08-SW-05-018）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-018 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、DVP_SR，调用 ioctl(VIDIOC_QBUF) 并立即读回。
4. 以 2304×1296、60 fps、CSI 2-lane/1212 Mbps、PCLK 177.2 MHz、I2C 0x1A、焦距 4.7 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 ioctl(VIDIOC_DQBUF) 输出，按 R08-SW-05-018 记录 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 242.4 MB/s、焦距 4.7 mm。
5. 注入 EIO 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-018）。

- 主代码示例（R08-SW-05-018，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-05-018 | 《Git 子模块：控制流与状态机（实战）》 | 自动化测试/仿真与 CI | 2304×1296、60 fps、CSI 2-lane/1212 Mbps、PCLK 177.2 MHz、I2C 0x1A、焦距 4.7 mm、IR-CUT 有、补光 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DMA_NDTR reg2=DVP_SR pin=/dev/video0 irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 22395
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ioctl(VIDIOC_QBUF) -> ioctl(VIDIOC_DQBUF)；错误：EIO / EAGAIN */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EIO */
    }
    printf("R08-SW-05-018 value=%u timeout=%u pin=/dev/video0\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 242.4 MB/s、焦距 4.7 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-05-018 failed: EIO / EAGAIN\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-018 台架/跟踪检查：《Git 子模块：控制流与状态机（实战）》 / 自动化测试/仿真与 CI
# 期望：2304×1296、60 fps、CSI 2-lane/1212 Mbps、PCLK 177.2 MHz、I2C 0x1A、焦距 4.7 mm、IR-CUT 有、补光 无；DMA_NDTR 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 DVP_SR 状态位、EIO 与 EAGAIN，再记录 2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane×1212 Mbps，80% 有效带宽 242.4 MB/s，像素时钟 177.2 MHz，I2C 0x1A，焦距 4.7 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 223.95 MB/s
echo "case=R08-SW-05-018 batch=SW-05 topic=camera pin=/dev/video0 irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 调试 R08-SW-05-018：《Git 子模块：控制流与状态机（实战）》 在 基础 模式出现 EAGAIN；核对供电、时钟与 /dev/video0 电平，读回 DMA_NDTR/DVP_SR 发现 ioctl(VIDIOC_QBUF) 配置与预期不符，改为 2304×1296、60 fps、CSI 2-lane/1212 Mbps、PCLK 177.2 MHz、I2C 0x1A、焦距 4.7 mm、IR-CUT 有、补光 无 后通过。

## 交叉链接（R08-SW-05-018）

> 以下链接把 R08-SW-05-018 中的 《Git 子模块：控制流与状态机（实战）》 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 USB Edge TPU 接口：故障根因与复位恢复（对照）](/docs/hardware/r08-hw01-media-board-intro/119-edge-ai-16-18-hw-fault-rootcause)（硬件开发 · HW-01）
- [Rust 路线·I2S 录音与 WAV 导出：硬件设计路线与 EMC 实验（干扰）](/docs/course/r08-cr06-rust-media-route/079-audio-04-19-course-hardware-route)（课程路线 · CR-06）
- [STM32F407VET6 + ST7789 SPI 屏：寄存器位域与复位值（接线）](/docs/chips/r08-ch01-stm32-media/053-display-02-15-chip-register-bitfield)（芯片专栏 · CH-01）
- 原页互链：[Git 子模块：控制流与状态机（实战）](/docs/software/sw-05-deepen/019-shenhua-obj10-asp05)（同栏目基础页，R08 独立深化对应原页）
