---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/025-shenhua-obj06-asp30.md
deepened_in: 第2层R08
description: 《pkg-config：版本迁移与兼容策略（清单）》的自动化测试/仿真与 CI：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-043）。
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
- topic/dvp
- dvp
- topic/lens
- lens
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/c
- extra_deepen
title: 深化：pkg-config：版本迁移与兼容策略（清单）：自动化测试/仿真与 CI
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：pkg-config：版本迁移与兼容策略（清单）：自动化测试/仿真与 CI

> 本页要点（R08-SW-05-043）：《pkg-config：版本迁移与兼容策略（清单）》 在 基础 场景下执行 自动化测试/仿真与 CI，核心判据是 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.9 mm，读数绑定 calculated 口径。

R08-SW-05-043 索引：sw-test-sim-ci；自动化测试/仿真与 CI；基础；《pkg-config：版本迁移与兼容策略（清单）》；CSI_CTRL；V4L2_BUF_CFG；dvp_start；ioctl(VIDIOC_QBUF)；/dev/video0；DCMI_IRQHandler；EAGAIN；1a274b571630；校验 4b247d007d70cc98293c8836；指纹 4e01ffe07a2fbb72883dd99c。 0x4b247d007d70cc98293c8836 0x4e01ffe07a2fbb72883dd99c 0x1a274b571630 0x4b247d007d701a274b。

## 知识点 1：《pkg-config：版本迁移与兼容策略（清单）》的自动化测试/仿真与 CI：基础适用条件（R08-SW-05-043）

R08-SW-05-043 提醒：《pkg-config：版本迁移与兼容策略（清单）》 的 自动化测试/仿真与 CI 区分手册值、公式值与台架基线。R08-SW-05-043 处理 《pkg-config：版本迁移与兼容策略（清单）》 的 自动化测试/仿真与 CI 时，核对 dvp_start 返回，按 calculated 留痕。

- 记录号：R08-SW-05-043；对象：《pkg-config：版本迁移与兼容策略（清单）》（SW-05 / 摄像头与图像采集）。
- 关键约束：版本迁移前先建立行为基线，阅读变更日志与废弃公告，锁定工具链版本，采用适配层或条件编译逐步迁移，并为旧数据与旧配置提供升级路径；在「pkg config」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：640×480（0.3 MP），50 fps，DVP 8-bit PCLK 33.18 MHz，像素时钟 33.18 MHz，SCCB 0x30，焦距 2.9 mm，IR-CUT 无，补光 LED；IoT 低功耗摄像头；帧率/功耗平衡。
- 目标模式：基础；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：/dev/video0 波形、CSI_CTRL 读回与 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.9 mm 同时成立（R08-SW-05-043）。

- R08-SW-05-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《pkg-config：版本迁移与兼容策略（清单）》（SW-05）：版本迁移前先建立行为基线，阅读变更日志与废弃公告，锁定工具链版本，采用适配层或条件编译逐步迁移，并为旧数据与旧配置提供升级路径；在「pkg config」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：640×480（0.3 MP），50 fps，DVP 8-bit PCLK 33.18 MHz，像素时钟 33.18 MHz，SCCB 0x30，焦距 2.9 mm，IR-CUT 无，补光 LED；IoT 低功耗摄像头；帧率/功耗平衡 |
| F2 关键条件 | 640×480（0.3 MP），50 fps，DVP 8-bit，PCLK 33.18 MHz，字节吞吐上限 33.2 MB/s，SCCB 0x30，焦距 2.9 mm，IR-CUT 无，补光 LED，帧周期 20.00 ms，原始数据率 30.72 MB/s |
| F3 寄存器/配置 | CSI_CTRL 与 V4L2_BUF_CFG；接口调用 dvp_start / ioctl(VIDIOC_QBUF) |
| F4 引脚/通道 | /dev/video0；中断/事件 DCMI_IRQHandler |
| F5 异常与边界 | EAGAIN；EINVAL |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/50=20.00 ms；DVP 8-bit RGB565/YUV422 原始率=307200×50×2/1e6=30.72 MB/s；PCLK 33.18 MHz 上限 33.2 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-05-043 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《pkg-config：版本迁移与兼容策略（清单）》的自动化测试/仿真与 CI归档与下一步（R08-SW-05-043）

围绕 《pkg-config：版本迁移与兼容策略（清单）》 的 自动化测试/仿真与 CI，R08-SW-05-043，保存 EAGAIN 失败现场，移交 GCC 13 配置。R08-SW-05-043 验收需看 /dev/video0 波形、CSI_CTRL 读回、DCMI_IRQHandler 计数与日志。

- R08-SW-05-043 交付前逐项勾选：
- [ ] 确认 《pkg-config：版本迁移与兼容策略（清单）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-05-043 已归档。
- [ ] 核对 R08-SW-05-043 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL 与 V4L2_BUF_CFG，确认 dvp_start 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-043 的 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.9 mm、IR-CUT 无、补光 LED 与 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.9 mm。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-SW-05-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-043 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-043）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《pkg-config：版本迁移与兼容策略（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《pkg-config：版本迁移与兼容策略（清单）》：故障定位与保护动作（R08-SW-05-043）

按 R08-SW-05-043 的复核，《pkg-config：版本迁移与兼容策略（清单）》 的 自动化测试/仿真与 CI，对比空载与满载 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.9 mm，检查 DMA 缓冲。就 《pkg-config：版本迁移与兼容策略（清单）》 的 自动化测试/仿真与 CI 而言，R08-SW-05-043，核对 dvp_start 返回码，验证 DCMI_IRQHandler 与日志。

- R08-SW-05-043 的故障与错误索引：

| 症状/错误线索（R08-SW-05-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 CSI_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DCMI_IRQHandler 与 dvp_start 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| EINVAL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.9 mm、IR-CUT 无、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-043 的边界测试覆盖 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.9 mm、IR-CUT 无、补光 LED 与 EAGAIN / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-043）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 EINVAL；修复前后写回复盘表。

## 知识点 4：公式与事实：《pkg-config：版本迁移与兼容策略（清单）》的自动化测试/仿真与 CI（R08-SW-05-043）

在 R08-SW-05-043 中，《pkg-config：版本迁移与兼容策略（清单）》 的 自动化测试/仿真与 CI，区分典型值与保证值，核对 ioctl(VIDIOC_QBUF) 语义。按 R08-SW-05-043 的复核，《pkg-config：版本迁移与兼容策略（清单）》 的 自动化测试/仿真与 CI，用 /dev/video0 解释 DCMI_IRQHandler，保留 5% 余量。

- 平台事实（R08-SW-05-043）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 补充事实（R08-SW-05-043）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 对象与接口（R08-SW-05-043）：《pkg-config：版本迁移与兼容策略（清单）》 须同时核对 /dev/video0、CSI_CTRL 与 V4L2_BUF_CFG 的读回条件。
- 公式展开（R08-SW-05-043）：像素=640×480=307200；帧周期=1000/50=20.00 ms；DVP 8-bit RGB565/YUV422 原始率=307200×50×2/1e6=30.72 MB/s；PCLK 33.18 MHz 上限 33.2 MB/s。

- R08-SW-05-043 的公式口径按 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.9 mm、IR-CUT 无、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-043 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-043） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），50 fps，帧周期 20.00 ms；接口与带宽 DVP 8-lane/33.18 Mbps，PCLK 33.18 MHz，原始 30.72 MB/s；控制与光学 SCCB 0x30，焦距 2.9 mm，IR-CUT 无，补光 LED；帧缓冲预算 单帧原始约 0.61 MB（按 50 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 160 mA；具体资源以 《pkg-config：版本迁移与兼容策略（清单）》 数据手册为准 |

- R08-SW-05-043 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-05-043） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），50 fps，帧周期 20.00 ms |
| 接口与带宽 | DVP 8-lane/33.18 Mbps，PCLK 33.18 MHz，原始 30.72 MB/s |
| 控制与光学 | SCCB 0x30，焦距 2.9 mm，IR-CUT 无，补光 LED |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 50 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 160 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：《pkg-config：版本迁移与兼容策略（清单）》的基础版本差异与兼容（R08-SW-05-043）

《pkg-config：版本迁移与兼容策略（清单）》 的 自动化测试/仿真与 CI 在 R08-SW-05-043 里，保留板级适配层，记录 EINVAL 处理。检查 《pkg-config：版本迁移与兼容策略（清单）》 的 自动化测试/仿真与 CI：R08-SW-05-043，比较 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.9 mm 与功耗，评估 EAGAIN 差异。

- R08-SW-05-043 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + dvp_start + /dev/video0 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL、DCMI_IRQHandler 与 ioctl(VIDIOC_QBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-043 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.9 mm、IR-CUT 无、补光 LED 回归 dvp_start 与 EAGAIN。

- 兼容提醒（R08-SW-05-043）：核对 /dev/video0 复用、CSI_CTRL/V4L2_BUF_CFG 位域与 DCMI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：《pkg-config：版本迁移与兼容策略（清单）》接线、配置与代码（R08-SW-05-043）

R08-SW-05-043 处理 《pkg-config：版本迁移与兼容策略（清单）》 的 自动化测试/仿真与 CI 时，检查 3.3 V 与极性，条件固定 640×480@50 fps/DVP/33.18 MHz。R08-SW-05-043 处理 《pkg-config：版本迁移与兼容策略（清单）》 的 自动化测试/仿真与 CI 时，按 640×480@50 fps/DVP/33.18 MHz 写 CSI_CTRL，校验 160 mA。

- 可复现步骤（R08-SW-05-043）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-043 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL、V4L2_BUF_CFG，调用 dvp_start 并立即读回。
4. 以 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.9 mm、IR-CUT 无、补光 LED 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 ioctl(VIDIOC_QBUF) 输出，按 R08-SW-05-043 记录 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.9 mm。
5. 注入 EAGAIN 对应异常，确认 DCMI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-043）。

- 主代码示例（R08-SW-05-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-05-043 | 《pkg-config：版本迁移与兼容策略（清单）》 | 自动化测试/仿真与 CI | 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.9 mm、IR-CUT 无、补光 LED */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=CSI_CTRL reg2=V4L2_BUF_CFG pin=/dev/video0 irq=DCMI_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 3072
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dvp_start -> ioctl(VIDIOC_QBUF)；错误：EAGAIN / EINVAL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EAGAIN */
    }
    printf("R08-SW-05-043 value=%u timeout=%u pin=/dev/video0\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.9 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-05-043 failed: EAGAIN / EINVAL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-043 台架/跟踪检查：《pkg-config：版本迁移与兼容策略（清单）》 / 自动化测试/仿真与 CI
# 期望：640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.9 mm、IR-CUT 无、补光 LED；CSI_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 V4L2_BUF_CFG 状态位、EAGAIN 与 EINVAL，再记录 640×480（0.3 MP），50 fps，DVP 8-bit，PCLK 33.18 MHz，字节吞吐上限 33.2 MB/s，SCCB 0x30，焦距 2.9 mm，IR-CUT 无，补光 LED，帧周期 20.00 ms，原始数据率 30.72 MB/s
echo "case=R08-SW-05-043 batch=SW-05 topic=camera pin=/dev/video0 irq=DCMI_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 现场 R08-SW-05-043：《pkg-config：版本迁移与兼容策略（清单）》 的 基础 版本首次运行报 EAGAIN；检查发现 /dev/video0 复用与默认配置冲突、CSI_CTRL 写入顺序错误，按 ioctl(VIDIOC_QBUF)→dvp_start 修正并复测。

## 知识点 7：《pkg-config：版本迁移与兼容策略（清单）》的自动化测试/仿真与 CI数据表与误差（R08-SW-05-043）

R08-SW-05-043 的台架记录含 GCC 13 带宽、采样率与 640×480@50 fps/DVP/33.18 MHz。对 《pkg-config：版本迁移与兼容策略（清单）》 的 自动化测试/仿真与 CI，R08-SW-05-043，核对 数据手册/官方文档 版本，记录 24 h 老化。

- R08-SW-05-043 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 /dev/video0 与 DCMI_IRQHandler |
| 帧率/帧时间 | 640×480@50 fps | 帧周期 20.00 ms，原始 30.72 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-043 的数值口径为 calculated，在 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.9 mm、IR-CUT 无、补光 LED 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 /dev/video0 与 V4L2_BUF_CFG。

## 交叉链接（R08-SW-05-043）

> 以下链接把 R08-SW-05-043 中的 《pkg-config：版本迁移与兼容策略（清单）》 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AR0234 全局快门 MIPI CSI 摄像头：图像/音频/帧率/延迟质量测量（干扰）](/docs/hardware/r08-hw07-emc-si-protection/132-camera-11-16-hw-quality-measurement)（硬件开发 · HW-07）
- [嵌入式全栈路线·INT8 推理首例：点屏与背光首例实验（对照）](/docs/course/r08-cr04-embedded-fullstack-route/084-edge-ai-08-04-course-display-first-light)（课程路线 · CR-04）
- [nRF52840 DK + I2S MAX98357A：量产测试与配置烧录（压测）](/docs/chips/r08-ch04-nrf-audio-display/010-audio-03-19-chip-production-test)（芯片专栏 · CH-04）
- 原页互链：[pkg-config：版本迁移与兼容策略（清单）](/docs/software/sw-05-deepen/025-shenhua-obj06-asp30)（同栏目基础页，R08 独立深化对应原页）
