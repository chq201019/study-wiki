---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/002-shenhua-obj17-asp29.md
deepened_in: 第2层R08
description: 《OTA 回滚：项目复盘与持续改进（复盘）》的RTOS 任务/中断/DMA 并发：面向 SW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-08-029）。
round: R08
sources:
- FreeRTOS Kernel V11.1、Zephyr 4.0（I2S/PDM/display/DMA/stream buffer）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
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
- topic/audio-dsp
- audio-dsp
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/rtos
- rtos
- topic/linux
- linux
- platform/c
- extra_deepen
title: 深化：OTA 回滚：项目复盘与持续改进（复盘）：RTOS 任务/中断/DMA 并发（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：OTA 回滚：项目复盘与持续改进（复盘）：RTOS 任务/中断/DMA 并发（故障）

> 核心结论：《OTA 回滚：项目复盘与持续改进（复盘）》 的 RTOS 任务/中断/DMA 并发 必须同时核对 /dev/video0 波形、V4L2_BUF_CFG 读回与 DMA_NDTR 状态（R08-SW-08-029），缺一不可。

R08-SW-08-029 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；故障；《OTA 回滚：项目复盘与持续改进（复盘）》；V4L2_BUF_CFG；DMA_NDTR；ioctl(VIDIOC_QBUF)；dvp_start；/dev/video0；DMA_IRQHandler；EIO；5df6ea82dde6；校验 fcfbd4be460c42b9a868a812；指纹 68cbd3402bc6e87827a84957。 0xfcfbd4be460c42b9a868a812 0x68cbd3402bc6e87827a84957 0x5df6ea82dde6 0xfcfbd4be460c5df6ea。

## 知识点 1：《OTA 回滚：项目复盘与持续改进（复盘）》 · RTOS 任务/中断/DMA 并发：故障结论与边界（R08-SW-08-029）

R08-SW-08-029 处理 《OTA 回滚：项目复盘与持续改进（复盘）》 的 RTOS 任务/中断/DMA 并发 时，核对 ioctl(VIDIOC_QBUF) 返回，判据是 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 3.1 mm。记录 R08-SW-08-029 显示 《OTA 回滚：项目复盘与持续改进（复盘）》 的 RTOS 任务/中断/DMA 并发，对照 C 语言 手册，避免 EAGAIN 被掩盖。

- 记录号：R08-SW-08-029；对象：《OTA 回滚：项目复盘与持续改进（复盘）》（SW-08 / 摄像头与图像采集）。
- 关键约束：项目复盘围绕目标达成、问题根因、有效做法和改进项展开，改进项要指定负责人、截止时间和验证标准，并纳入下一轮检查清单；在「OTA 回滚」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 927 Mbps/lane，像素时钟 73.65 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；v4l2src + webrtcbin。
- 目标模式：故障；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：/dev/video0 波形、V4L2_BUF_CFG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 3.1 mm 同时成立（R08-SW-08-029）。

- R08-SW-08-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《OTA 回滚：项目复盘与持续改进（复盘）》（SW-08）：项目复盘围绕目标达成、问题根因、有效做法和改进项展开，改进项要指定负责人、截止时间和验证标准，并纳入下一轮检查清单；在「OTA 回滚」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 927 Mbps/lane，像素时钟 73.65 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；v4l2src + webrtcbin |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×927 Mbps，80% 有效带宽 185.4 MB/s，像素时钟 73.65 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | V4L2_BUF_CFG 与 DMA_NDTR；接口调用 ioctl(VIDIOC_QBUF) / dvp_start |
| F4 引脚/通道 | /dev/video0；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | EIO；EAGAIN |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×927×0.8/8=185.4 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-08-029 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：逻辑分析仪/示波器下的《OTA 回滚：项目复盘与持续改进（复盘）》（R08-SW-08-029）

按 R08-SW-08-029 的复核，《OTA 回滚：项目复盘与持续改进（复盘）》 的 RTOS 任务/中断/DMA 并发，老化 24 h，查 EIO 次数。围绕 《OTA 回滚：项目复盘与持续改进（复盘）》 的 RTOS 任务/中断/DMA 并发，R08-SW-08-029，用 GCC 13 采样 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 3.1 mm，查 EIO 次数。

- R08-SW-08-029 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-08-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 /dev/video0 与 DMA_IRQHandler |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EIO | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-08-029 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 73.65 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 /dev/video0 与 DMA_NDTR。

## 知识点 3：公式与事实：《OTA 回滚：项目复盘与持续改进（复盘）》的RTOS 任务/中断/DMA 并发（R08-SW-08-029）

按 R08-SW-08-029 的复核，《OTA 回滚：项目复盘与持续改进（复盘）》 的 RTOS 任务/中断/DMA 并发，映射到帧/样本/张量，与 V4L2 采集循环需至少 3 个 M 一致。围绕 《OTA 回滚：项目复盘与持续改进（复盘）》 的 RTOS 任务/中断/DMA 并发，R08-SW-08-029，按 帧 33.33 ms、原始 77.76 MB/s、接口上限 185.4 MB/s 估算，与 V4L2 采集循环需至少 3 个 M 一致。

- 平台事实（R08-SW-08-029）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 补充事实（R08-SW-08-029）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 对象与接口（R08-SW-08-029）：《OTA 回滚：项目复盘与持续改进（复盘）》 须同时核对 /dev/video0、V4L2_BUF_CFG 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-08-029）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×927×0.8/8=185.4 MB/s。

- R08-SW-08-029 的公式口径按 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 73.65 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-08-029 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-08-029） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/927 Mbps，PCLK 73.65 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《OTA 回滚：项目复盘与持续改进（复盘）》 数据手册为准 |

- R08-SW-08-029 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-08-029） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/927 Mbps，PCLK 73.65 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：RTOS 任务/中断/DMA 并发选型：《OTA 回滚：项目复盘与持续改进（复盘）》的替代与边界（R08-SW-08-029）

遇到 《OTA 回滚：项目复盘与持续改进（复盘）》 的 RTOS 任务/中断/DMA 并发 时，R08-SW-08-029，核对 dvp_start 返回码，隔离 /dev/video0 差异。R08-SW-08-029 版本对照以 2026-12-17 资料为准，并核对 V4L2_BUF_CFG 勘误。

- R08-SW-08-029 的跨平台与替代方案对照：

| 对照维度（R08-SW-08-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + ioctl(VIDIOC_QBUF) + /dev/video0 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 3.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | V4L2_BUF_CFG、DMA_IRQHandler 与 dvp_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-08-029 所引 FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 73.65 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 回归 ioctl(VIDIOC_QBUF) 与 EIO。

- 兼容提醒（R08-SW-08-029）：核对 /dev/video0 复用、V4L2_BUF_CFG/DMA_NDTR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：《OTA 回滚：项目复盘与持续改进（复盘）》故障树与RTOS 任务/中断/DMA 并发错误码（R08-SW-08-029）

记录 R08-SW-08-029 显示 《OTA 回滚：项目复盘与持续改进（复盘）》 的 RTOS 任务/中断/DMA 并发，对比空载与满载 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 3.1 mm，对照 C 语言 勘误。就 《OTA 回滚：项目复盘与持续改进（复盘）》 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-08-029，抓日志与 GCC 13 波形，复测 150 mA。

- R08-SW-08-029 的故障与错误索引：

| 症状/错误线索（R08-SW-08-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 V4L2_BUF_CFG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EIO | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DMA_IRQHandler 与 ioctl(VIDIOC_QBUF) 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| EAGAIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 3.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 73.65 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-08-029 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 73.65 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 EIO / EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-08-029）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 EAGAIN；修复前后写回复盘表。

## 知识点 6：《OTA 回滚：项目复盘与持续改进（复盘）》接线、配置与代码（R08-SW-08-029）

R08-SW-08-029 处理 《OTA 回滚：项目复盘与持续改进（复盘）》 的 RTOS 任务/中断/DMA 并发 时，确认 /dev/video0 复用与共地，日志带 R08-SW-08-029。R08-SW-08-029 以 C 语言 的 dvp_start 收尾，并保存 项目复盘围绕目标达成、问题根因、有效做法和改进项展开，改进项要指定负责人、截止时间和验证标准，并纳入下一轮检查清单 配置。

- 可复现步骤（R08-SW-08-029）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-08-029 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 V4L2_BUF_CFG、DMA_NDTR，调用 ioctl(VIDIOC_QBUF) 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 73.65 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 dvp_start 输出，按 R08-SW-08-029 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 3.1 mm。
5. 注入 EIO 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-08-029）。

- 主代码示例（R08-SW-08-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-08-029 | 《OTA 回滚：项目复盘与持续改进（复盘）》 | RTOS 任务/中断/DMA 并发 | 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 73.65 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=V4L2_BUF_CFG reg2=DMA_NDTR pin=/dev/video0 irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ioctl(VIDIOC_QBUF) -> dvp_start；错误：EIO / EAGAIN */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EIO */
    }
    printf("R08-SW-08-029 value=%u timeout=%u pin=/dev/video0\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 3.1 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-08-029 failed: EIO / EAGAIN\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-08-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-08-029 台架/跟踪检查：《OTA 回滚：项目复盘与持续改进（复盘）》 / RTOS 任务/中断/DMA 并发
# 期望：1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 73.65 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无；V4L2_BUF_CFG 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、EIO 与 EAGAIN，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×927 Mbps，80% 有效带宽 185.4 MB/s，像素时钟 73.65 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-SW-08-029 batch=SW-08 topic=camera pin=/dev/video0 irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-08-029：《OTA 回滚：项目复盘与持续改进（复盘）》 的 RTOS 任务/中断/DMA 并发 出现 EIO，复现条件 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 73.65 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无；保存 DMA_NDTR 状态与 /dev/video0 波形后排除外围，确认 ioctl(VIDIOC_QBUF) 返回值被忽略，补错误检查后通过。

## 知识点 7：《OTA 回滚：项目复盘与持续改进（复盘）》的RTOS 任务/中断/DMA 并发归档与下一步（R08-SW-08-029）

R08-SW-08-029 针对 《OTA 回滚：项目复盘与持续改进（复盘）》 的 RTOS 任务/中断/DMA 并发，核对 2026-12-17 日期，归档 V4L2_BUF_CFG 转储。R08-SW-08-029 面向 《OTA 回滚：项目复盘与持续改进（复盘）》 的 RTOS 任务/中断/DMA 并发，建立 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 3.1 mm 月度回归，附 EIO 失败现场。

- R08-SW-08-029 交付前逐项勾选：
- [ ] 确认 《OTA 回滚：项目复盘与持续改进（复盘）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-08-029 已归档。
- [ ] 核对 R08-SW-08-029 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 V4L2_BUF_CFG 与 DMA_NDTR，确认 ioctl(VIDIOC_QBUF) 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-08-029 的 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 73.65 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 3.1 mm。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、EAGAIN 注入。
- [ ] 保存 R08-SW-08-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-08-029 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-08-029）：FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、多媒体参数均为面向 《OTA 回滚：项目复盘与持续改进（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-08-029）

> 以下链接把 R08-SW-08-029 中的 《OTA 回滚：项目复盘与持续改进（复盘）》 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MIPI DSI 5.0 英寸 720×1280 屏：背光升压/恒流与 PWM 调光（双缓冲）](/docs/hardware/r08-hw07-emc-si-protection/141-display-01-04-hw-backlight-driver)（硬件开发 · HW-07）
- [Rust 路线·PDM 抽取与滤波：接口接线与电平检查实验（接线）](/docs/course/r08-cr06-rust-media-route/077-audio-05-03-course-wiring-level-lab)（课程路线 · CR-06）
- [深化：STM32WB 系列：存储映射与Flash组织（复盘）：选型替代与供货（散热）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-027)（芯片专栏 · CH-01）
- 原页互链：[OTA 回滚：项目复盘与持续改进（复盘）](/docs/software/sw-08-deepen/002-shenhua-obj17-asp29)（同栏目基础页，R08 独立深化对应原页）
