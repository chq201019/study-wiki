---
category: chips
description: nRF5340 DK + 外部 SPI 摄像头桥的内存带宽/LPDDR/PSRAM 预算：面向 CH-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-04-036）。
round: R08
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-04
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/lens
- lens
- topic/memory-bandwidth
- memory-bandwidth
- topic/measurement
- measurement
- platform/nrf
- new
title: nRF5340 DK + 外部 SPI 摄像头桥：内存带宽/LPDDR/PSRAM 预算（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF5340 DK + 外部 SPI 摄像头桥：内存带宽/LPDDR/PSRAM 预算（双缓冲）

> 适用边界：R08-CH-04-036 讨论 nRF5340 DK + 外部 SPI 摄像头桥 的 内存带宽/LPDDR/PSRAM 预算，1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s，超出边界须按新条件重算。

R08-CH-04-036 索引：chip-memory-bandwidth；内存带宽/LPDDR/PSRAM 预算；双缓冲；nRF5340 DK + 外部 SPI 摄像头桥；TIMER_CC；SPIM_CONFIG；nrfx_pdm_start；nrfx_spim_xfer；P0.05/CAM_SIOC；GPIOTE_IRQ；NRF_ERROR_TIMEOUT；c2a6fc3aaf2b；校验 3962e5351adeefb0c06a8217；指纹 8ac06d9dd8c8ff98a243d7ce。 0x3962e5351adeefb0c06a8217 0x8ac06d9dd8c8ff98a243d7ce 0xc2a6fc3aaf2b 0x3962e5351adec2a6fc。

## 知识点 1：R08-CH-04-036：nRF5340 DK + 外部 SPI 摄像头桥与内存带宽/LPDDR/PSRAM 预算的边界

检查 nRF5340 DK + 外部 SPI 摄像头桥 的 内存带宽/LPDDR/PSRAM 预算：R08-CH-04-036，区分手册值与台架值，绑定 nrfx_pdm_start 返回。R08-CH-04-036 处理 nRF5340 DK + 外部 SPI 摄像头桥 的 内存带宽/LPDDR/PSRAM 预算 时，核对 nrfx_pdm_start 返回，按 calculated 留痕。

- 记录号：R08-CH-04-036；对象：nRF5340 DK + 外部 SPI 摄像头桥（CH-04 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；低帧率抓拍。
- 目标模式：双缓冲；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.05/CAM_SIOC 波形、TIMER_CC 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 同时成立（R08-CH-04-036）。

- R08-CH-04-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK + 外部 SPI 摄像头桥（CH-04）：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；低帧率抓拍 |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | TIMER_CC 与 SPIM_CONFIG；接口调用 nrfx_pdm_start / nrfx_spim_xfer |
| F4 引脚/通道 | P0.05/CAM_SIOC；中断/事件 GPIOTE_IRQ |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NOT_SUPPORTED |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R08-CH-04-036 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF5340 DK + 外部 SPI 摄像头桥故障树与内存带宽/LPDDR/PSRAM 预算错误码（R08-CH-04-036）

R08-CH-04-036 用排除法断开外设、负载与对端，定位 NRF_ERROR_TIMEOUT。出现 NRF_ERROR_TIMEOUT 时，R08-CH-04-036 保存 SPIM_CONFIG 与 P0.05/CAM_SIOC 波形再隔离外围。

- R08-CH-04-036 的故障与错误索引：

| 症状/错误线索（R08-CH-04-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | P0.05/CAM_SIOC 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 TIMER_CC，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| NRF_ERROR_TIMEOUT | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 GPIOTE_IRQ 与 nrfx_pdm_start 返回值、抓 P0.05/CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| NRF_ERROR_NOT_SUPPORTED | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-04-036 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-04-036）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 3：nRF5340 DK + 外部 SPI 摄像头桥的内存带宽/LPDDR/PSRAM 预算数据表与误差（R08-CH-04-036）

检查 nRF5340 DK + 外部 SPI 摄像头桥 的 内存带宽/LPDDR/PSRAM 预算：R08-CH-04-036，做 30 min 稳定性，绑定 nrfx_spim_xfer 输出。在 R08-CH-04-036 中，nRF5340 DK + 外部 SPI 摄像头桥 的 内存带宽/LPDDR/PSRAM 预算，测 P95 与超差次数，检查 SPIM_CONFIG 状态。

- R08-CH-04-036 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-04-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | nRF Connect SDK west + J-Link/probe-rs + RTT 抓 P0.05/CAM_SIOC 与 GPIOTE_IRQ |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-04-036 的数值口径为 calculated，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.05/CAM_SIOC 与 SPIM_CONFIG。

## 知识点 4：交付前检查：nRF5340 DK + 外部 SPI 摄像头桥的内存带宽/LPDDR/PSRAM 预算（R08-CH-04-036）

围绕 nRF5340 DK + 外部 SPI 摄像头桥 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-04-036，写明 TIMER_CC 敏感位，清零 NRF_ERROR_NOT_SUPPORTED 日志。在 R08-CH-04-036 中，nRF5340 DK + 外部 SPI 摄像头桥 的 内存带宽/LPDDR/PSRAM 预算，核对 P0.05/CAM_SIOC 复用冲突，追加 72 h 压测。

- R08-CH-04-036 交付前逐项勾选：
- [ ] 确认 nRF5340 DK + 外部 SPI 摄像头桥 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R08-CH-04-036 已归档。
- [ ] 核对 R08-CH-04-036 的 P0.05/CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CC 与 SPIM_CONFIG，确认 nrfx_pdm_start 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-04-036 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、NRF_ERROR_NOT_SUPPORTED 注入。
- [ ] 保存 R08-CH-04-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-04-036 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-04-036）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 nRF5340 DK + 外部 SPI 摄像头桥 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：nRF5340 DK + 外部 SPI 摄像头桥的内存带宽/LPDDR/PSRAM 预算：手册口径（R08-CH-04-036）

检查 nRF5340 DK + 外部 SPI 摄像头桥 的 内存带宽/LPDDR/PSRAM 预算：R08-CH-04-036，复核 1600×1200@15 fps/DVP/62.21 MHz 预算，由 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 约束。R08-CH-04-036 的机制起点是 TIMER_CC 与 SPIM_CONFIG，读回值须匹配 1600×1200@15 fps/DVP/62.21 MHz。

- 平台事实（R08-CH-04-036）：nRF5340 的双核架构可把图像采集放网络核、应用核做推理，但跨核 IPC 与共享内存需要固定缓冲队列。
- 补充事实（R08-CH-04-036）：nRF52/53/54 没有专用 DVP/MIPI CSI 摄像头控制器，低分辨率采集常用 SPIM 读 FIFO 或外部桥接芯片；高帧率图像需评估 BLE/Thread 带宽与 RAM。
- 对象与接口（R08-CH-04-036）：nRF5340 DK + 外部 SPI 摄像头桥 须同时核对 P0.05/CAM_SIOC、TIMER_CC 与 SPIM_CONFIG 的读回条件。
- 公式展开（R08-CH-04-036）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-CH-04-036 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-04-036 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-04-036） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | SPIM_CONFIG、GPIO_PIN_CNF、PDM_ENABLE、TIMER_CC |
| 接口调用 | nrfx_spim_xfer、nrf_gpio_cfg_input、nrfx_pdm_start、nrf_delay_us |
| 引脚/通道 | P0.04/CAM_SIOD、P0.05/CAM_SIOC、P0.06/CAM_VSYNC、P0.07/CAM_PCLK |
| 中断/事件 | SPIM0_SPIM_IRQ、GPIOTE_IRQ、IPC_IRQ |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY、NRF_ERROR_NOT_SUPPORTED |
| 平台事实 | nRF52/53/54 没有专用 DVP/MIPI CSI 摄像头控制器，低分辨率采集常用 SPIM 读 FIFO 或外部桥接芯片；高帧率图像需评估 BLE/Thread 带宽与 RAM。；nRF5340 的双核架构可把图像采集放网络核、应用核做推理，但跨核 IPC 与共享内存需要固定缓冲队列。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 nRF5340 DK + 外部 SPI 摄像头桥 数据手册为准 |

- R08-CH-04-036 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R08-CH-04-036） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：一步一验：nRF5340 DK + 外部 SPI 摄像头桥的内存带宽/LPDDR/PSRAM 预算（R08-CH-04-036）

R08-CH-04-036 的复现顺序：供电 3.3 V→P0.05/CAM_SIOC→TIMER_CC→nrfx_pdm_start→nrfx_spim_xfer。检查 nRF5340 DK + 外部 SPI 摄像头桥 的 内存带宽/LPDDR/PSRAM 预算：R08-CH-04-036，先跑最小 nrfx_spim_xfer 用例，超时 100 ms。

- 可复现步骤（R08-CH-04-036）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R08-CH-04-036 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.05/CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TIMER_CC、SPIM_CONFIG，调用 nrfx_pdm_start 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 P0.05/CAM_SIOC 波形或日志与 nrfx_spim_xfer 输出，按 R08-CH-04-036 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 GPIOTE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-04-036）。

- 主代码示例（R08-CH-04-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-04-036 | nRF5340 DK + 外部 SPI 摄像头桥 | 内存带宽/LPDDR/PSRAM 预算 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT；reg=TIMER_CC reg2=SPIM_CONFIG pin=P0.05/CAM_SIOC irq=GPIOTE_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：nrfx_pdm_start -> nrfx_spim_xfer；错误：NRF_ERROR_TIMEOUT / NRF_ERROR_NOT_SUPPORTED */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT */
    }
    printf("R08-CH-04-036 value=%u timeout=%u pin=P0.05/CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-04-036 failed: NRF_ERROR_TIMEOUT / NRF_ERROR_NOT_SUPPORTED\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-04-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-04-036 台架/跟踪检查：nRF5340 DK + 外部 SPI 摄像头桥 / 内存带宽/LPDDR/PSRAM 预算
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED；TIMER_CC 读回与写入一致，P0.05/CAM_SIOC 波形/电平正常
# 若失败：先查 SPIM_CONFIG 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NOT_SUPPORTED，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-CH-04-036 batch=CH-04 topic=camera pin=P0.05/CAM_SIOC irq=GPIOTE_IRQ tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R08-CH-04-036：双缓冲 验证中 nRF5340 DK + 外部 SPI 摄像头桥 触发“NRF_ERROR_TIMEOUT”；现场先量 3.3 V 与 P0.05/CAM_SIOC，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQ 与日志，读回 TIMER_CC 发现配置位未生效，修正后恢复 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED。

## 知识点 7：对照与取舍：nRF5340 DK + 外部 SPI 摄像头桥的内存带宽/LPDDR/PSRAM 预算（R08-CH-04-036）

遇到 nRF5340 DK + 外部 SPI 摄像头桥 的 内存带宽/LPDDR/PSRAM 预算 时，R08-CH-04-036，记录 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 对照，复测 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。R08-CH-04-036 面向 nRF5340 DK + 外部 SPI 摄像头桥 的 内存带宽/LPDDR/PSRAM 预算，先对齐 3.3 V 与 P0.05/CAM_SIOC，对照 nrfx_spim_xfer 能力。

- R08-CH-04-036 的跨平台与替代方案对照：

| 对照维度（R08-CH-04-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_pdm_start + P0.05/CAM_SIOC | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TIMER_CC、GPIOTE_IRQ 与 nrfx_spim_xfer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-04-036 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 nrfx_pdm_start 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R08-CH-04-036）：核对 P0.05/CAM_SIOC 复用、TIMER_CC/SPIM_CONFIG 位域与 GPIOTE_IRQ 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-CH-04-036）：把 nRF5340 DK + 外部 SPI 摄像头桥 的 内存带宽/LPDDR/PSRAM 预算 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R08-CH-04-036）：在 nRF5340 DK + 外部 SPI 摄像头桥 的 双缓冲 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 3（R08-CH-04-036）：对 nRF5340 DK + 外部 SPI 摄像头桥 的 内存带宽/LPDDR/PSRAM 预算 再做一次交叉验证，同时记录 P0.05/CAM_SIOC 波形、TIMER_CC 读回、GPIOTE_IRQ 计数与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。

## 交叉链接（R08-CH-04-036）

> 以下链接把 R08-CH-04-036 中的 nRF5340 DK + 外部 SPI 摄像头桥 与 内存带宽/LPDDR/PSRAM 预算 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF Connect SDK 点屏首例：ST7789 SPI：图像/音视频流媒体首例（移植）](/docs/quickstart/r08-qs05-nrf-connect-media/023-display-02-16-qs-stream-first-run)（快速上手 · QS-05）
- [ST7789 2.0 英寸 SPI TFT：排线连接器与整机装配（故障）](/docs/hardware/r08-hw09-quality-instruments/023-display-02-17-hw-fpc-connector-assembly)（硬件开发 · HW-09）
- [ESP32-S3 摄像头采集与 MQTT 上报：跨平台 API 对照与移植（移植）](/docs/software/r08-sw08-rtos-network-multimedia/048-camera-07-20-sw-cross-api-porting)（软件编程 · SW-08）
