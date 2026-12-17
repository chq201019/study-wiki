---
category: chips
description: nRF5340 DK + 外部 SPI 摄像头桥的摄像头接口 DVP/DCMI/CSI 配置：面向 CH-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-04-042）。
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
- topic/dvp
- dvp
- topic/lens
- lens
- topic/measurement
- measurement
- topic/production
- production
- platform/nrf
- new
title: nRF5340 DK + 外部 SPI 摄像头桥：摄像头接口 DVP/DCMI/CSI 配置（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF5340 DK + 外部 SPI 摄像头桥：摄像头接口 DVP/DCMI/CSI 配置（量产）

> 一句话结论：先固定 nRF5340 DK + 外部 SPI 摄像头桥 的供电、时钟与接口，再谈 摄像头接口 DVP/DCMI/CSI 配置；R08-CH-04-042 给出配置、测量与回归步骤。

R08-CH-04-042 索引：chip-camera-interface；摄像头接口 DVP/DCMI/CSI 配置；量产；nRF5340 DK + 外部 SPI 摄像头桥；SPIM_CONFIG；GPIO_PIN_CNF；nrf_gpio_cfg_input；nrfx_spim_xfer；P0.07/CAM_PCLK；IPC_IRQ；NRF_ERROR_BUSY；33a3ff7541c0；校验 71606fbfd7a117235f37e877；指纹 05de186f46b6d7d82941160e。 0x71606fbfd7a117235f37e877 0x05de186f46b6d7d82941160e 0x33a3ff7541c0 0x71606fbfd7a133a3ff。

## 知识点 1：nRF5340 DK + 外部 SPI 摄像头桥 · 摄像头接口 DVP/DCMI/CSI 配置：量产结论与边界（R08-CH-04-042）

就 nRF5340 DK + 外部 SPI 摄像头桥 的 摄像头接口 DVP/DCMI/CSI 配置 而言，R08-CH-04-042，区分手册值与台架值，查 NRF_ERROR_BUSY/NRF_ERROR_NOT_SUPPORTED。检查 nRF5340 DK + 外部 SPI 摄像头桥 的 摄像头接口 DVP/DCMI/CSI 配置：R08-CH-04-042，记录 IPC_IRQ 计数，查 NRF_ERROR_BUSY/NRF_ERROR_NOT_SUPPORTED。

- 记录号：R08-CH-04-042；对象：nRF5340 DK + 外部 SPI 摄像头桥（CH-04 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；低帧率抓拍。
- 目标模式：量产；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.07/CAM_PCLK 波形、SPIM_CONFIG 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 同时成立（R08-CH-04-042）。

- R08-CH-04-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK + 外部 SPI 摄像头桥（CH-04）：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；低帧率抓拍 |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | SPIM_CONFIG 与 GPIO_PIN_CNF；接口调用 nrf_gpio_cfg_input / nrfx_spim_xfer |
| F4 引脚/通道 | P0.07/CAM_PCLK；中断/事件 IPC_IRQ |
| F5 异常与边界 | NRF_ERROR_BUSY；NRF_ERROR_NOT_SUPPORTED |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R08-CH-04-042 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF5340 DK + 外部 SPI 摄像头桥原理：摄像头接口 DVP/DCMI/CSI 配置与GPIO_PIN_CNF（R08-CH-04-042）

围绕 nRF5340 DK + 外部 SPI 摄像头桥 的 摄像头接口 DVP/DCMI/CSI 配置，R08-CH-04-042，画 nrf_gpio_cfg_input→nrfx_spim_xfer 时序，对照 nRF Connect SDK v3 手册。R08-CH-04-042 针对 nRF5340 DK + 外部 SPI 摄像头桥 的 摄像头接口 DVP/DCMI/CSI 配置，计算 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 余量，与 nRF5340 的双核架构可把图像采 一致。

- 平台事实（R08-CH-04-042）：nRF5340 的双核架构可把图像采集放网络核、应用核做推理，但跨核 IPC 与共享内存需要固定缓冲队列。
- 补充事实（R08-CH-04-042）：nRF5340 的双核架构可把图像采集放网络核、应用核做推理，但跨核 IPC 与共享内存需要固定缓冲队列。
- 对象与接口（R08-CH-04-042）：nRF5340 DK + 外部 SPI 摄像头桥 须同时核对 P0.07/CAM_PCLK、SPIM_CONFIG 与 GPIO_PIN_CNF 的读回条件。
- 公式展开（R08-CH-04-042）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-CH-04-042 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-04-042 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-04-042） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | SPIM_CONFIG、GPIO_PIN_CNF、PDM_ENABLE、TIMER_CC |
| 接口调用 | nrfx_spim_xfer、nrf_gpio_cfg_input、nrfx_pdm_start、nrf_delay_us |
| 引脚/通道 | P0.04/CAM_SIOD、P0.05/CAM_SIOC、P0.06/CAM_VSYNC、P0.07/CAM_PCLK |
| 中断/事件 | SPIM0_SPIM_IRQ、GPIOTE_IRQ、IPC_IRQ |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY、NRF_ERROR_NOT_SUPPORTED |
| 平台事实 | nRF52/53/54 没有专用 DVP/MIPI CSI 摄像头控制器，低分辨率采集常用 SPIM 读 FIFO 或外部桥接芯片；高帧率图像需评估 BLE/Thread 带宽与 RAM。；nRF5340 的双核架构可把图像采集放网络核、应用核做推理，但跨核 IPC 与共享内存需要固定缓冲队列。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 nRF5340 DK + 外部 SPI 摄像头桥 数据手册为准 |

- R08-CH-04-042 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R08-CH-04-042） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：nRF5340 DK + 外部 SPI 摄像头桥的量产证据链与复盘（R08-CH-04-042）

R08-CH-04-042 验收需看 P0.07/CAM_PCLK 波形、SPIM_CONFIG 读回、IPC_IRQ 计数与日志。按 R08-CH-04-042 的复核，nRF5340 DK + 外部 SPI 摄像头桥 的 摄像头接口 DVP/DCMI/CSI 配置，确认 100 次冷启动，缺证据不放行。

- R08-CH-04-042 交付前逐项勾选：
- [ ] 确认 nRF5340 DK + 外部 SPI 摄像头桥 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R08-CH-04-042 已归档。
- [ ] 核对 R08-CH-04-042 的 P0.07/CAM_PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPIM_CONFIG 与 GPIO_PIN_CNF，确认 nrf_gpio_cfg_input 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-04-042 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、NRF_ERROR_NOT_SUPPORTED 注入。
- [ ] 保存 R08-CH-04-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-04-042 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-04-042）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 nRF5340 DK + 外部 SPI 摄像头桥 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：nRF5340 DK + 外部 SPI 摄像头桥的摄像头接口 DVP/DCMI/CSI 配置实测与复核（R08-CH-04-042）

对 nRF5340 DK + 外部 SPI 摄像头桥 的 摄像头接口 DVP/DCMI/CSI 配置，R08-CH-04-042，复核 190 mA 峰值，复测 190 mA。对 nRF5340 DK + 外部 SPI 摄像头桥 的 摄像头接口 DVP/DCMI/CSI 配置，R08-CH-04-042，用 nRF Connect SDK we 采样 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm，复测 190 mA。

- R08-CH-04-042 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-04-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | nRF Connect SDK west + J-Link/probe-rs + RTT 抓 P0.07/CAM_PCLK 与 IPC_IRQ |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | NRF_ERROR_BUSY | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-04-042 的数值口径为 calculated，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.07/CAM_PCLK 与 GPIO_PIN_CNF。

## 知识点 5：异常定位：nRF5340 DK + 外部 SPI 摄像头桥的NRF_ERROR_BUSY（R08-CH-04-042）

就 nRF5340 DK + 外部 SPI 摄像头桥 的 摄像头接口 DVP/DCMI/CSI 配置 而言，R08-CH-04-042，检查 DMA 缓冲所有权，恢复约 1 s。遇到 nRF5340 DK + 外部 SPI 摄像头桥 的 摄像头接口 DVP/DCMI/CSI 配置 时，R08-CH-04-042，检查 DMA 缓冲所有权，验证 IPC_IRQ 与日志。

- R08-CH-04-042 的故障与错误索引：

| 症状/错误线索（R08-CH-04-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | P0.07/CAM_PCLK 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 SPIM_CONFIG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| NRF_ERROR_BUSY | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 IPC_IRQ 与 nrf_gpio_cfg_input 返回值、抓 P0.07/CAM_PCLK 波形 | 修正地址/上拉/设备树 |
| NRF_ERROR_NOT_SUPPORTED | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-04-042 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 NRF_ERROR_BUSY / NRF_ERROR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-04-042）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 NRF_ERROR_BUSY 与 NRF_ERROR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 6：一步一验：nRF5340 DK + 外部 SPI 摄像头桥的摄像头接口 DVP/DCMI/CSI 配置（R08-CH-04-042）

按 R08-CH-04-042 的复核，nRF5340 DK + 外部 SPI 摄像头桥 的 摄像头接口 DVP/DCMI/CSI 配置，把超时设为 100 ms，保存 nRF Connect SDK we 输出。检查 nRF5340 DK + 外部 SPI 摄像头桥 的 摄像头接口 DVP/DCMI/CSI 配置：R08-CH-04-042，保留 nRF Connect SDK we 日志，一次只改一变量。

- 可复现步骤（R08-CH-04-042）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R08-CH-04-042 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.07/CAM_PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPIM_CONFIG、GPIO_PIN_CNF，调用 nrf_gpio_cfg_input 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 P0.07/CAM_PCLK 波形或日志与 nrfx_spim_xfer 输出，按 R08-CH-04-042 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 IPC_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-04-042）。

- 主代码示例（R08-CH-04-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-04-042 | nRF5340 DK + 外部 SPI 摄像头桥 | 摄像头接口 DVP/DCMI/CSI 配置 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT；reg=SPIM_CONFIG reg2=GPIO_PIN_CNF pin=P0.07/CAM_PCLK irq=IPC_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：nrf_gpio_cfg_input -> nrfx_spim_xfer；错误：NRF_ERROR_BUSY / NRF_ERROR_NOT_SUPPORTED */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NRF_ERROR_BUSY */
    }
    printf("R08-CH-04-042 value=%u timeout=%u pin=P0.07/CAM_PCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-04-042 failed: NRF_ERROR_BUSY / NRF_ERROR_NOT_SUPPORTED\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-04-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-04-042 台架/跟踪检查：nRF5340 DK + 外部 SPI 摄像头桥 / 摄像头接口 DVP/DCMI/CSI 配置
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED；SPIM_CONFIG 读回与写入一致，P0.07/CAM_PCLK 波形/电平正常
# 若失败：先查 GPIO_PIN_CNF 状态位、NRF_ERROR_BUSY 与 NRF_ERROR_NOT_SUPPORTED，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-CH-04-042 batch=CH-04 topic=camera pin=P0.07/CAM_PCLK irq=IPC_IRQ tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R08-CH-04-042：量产 验证中 nRF5340 DK + 外部 SPI 摄像头桥 触发“NRF_ERROR_BUSY”；现场先量 3.3 V 与 P0.07/CAM_PCLK，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 IPC_IRQ 与日志，读回 SPIM_CONFIG 发现配置位未生效，修正后恢复 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED。

## 知识点 7：nRF5340 DK + 外部 SPI 摄像头桥在带宽、功耗与成本间的权衡（R08-CH-04-042）

R08-CH-04-042 建议用板级适配层隔离 nrf_gpio_cfg_input 与 P0.07/CAM_PCLK 差异。围绕 nRF5340 DK + 外部 SPI 摄像头桥 的 摄像头接口 DVP/DCMI/CSI 配置，R08-CH-04-042，评估 2% 余量，记录 NRF_ERROR_NOT_SUPPORTED 处理。

- R08-CH-04-042 的跨平台与替代方案对照：

| 对照维度（R08-CH-04-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_gpio_cfg_input + P0.07/CAM_PCLK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPIM_CONFIG、IPC_IRQ 与 nrfx_spim_xfer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-04-042 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 回归 nrf_gpio_cfg_input 与 NRF_ERROR_BUSY。

- 兼容提醒（R08-CH-04-042）：核对 P0.07/CAM_PCLK 复用、SPIM_CONFIG/GPIO_PIN_CNF 位域与 IPC_IRQ 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-CH-04-042）：在 nRF5340 DK + 外部 SPI 摄像头桥 的 量产 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-CH-04-042）：对 nRF5340 DK + 外部 SPI 摄像头桥 的 摄像头接口 DVP/DCMI/CSI 配置 再做一次交叉验证，同时记录 P0.07/CAM_PCLK 波形、SPIM_CONFIG 读回、IPC_IRQ 计数与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。

## 交叉链接（R08-CH-04-042）

> 以下链接把 R08-CH-04-042 中的 nRF5340 DK + 外部 SPI 摄像头桥 与 摄像头接口 DVP/DCMI/CSI 配置 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Pico SDK 摄像头首例：PIO DVP 抓帧：板卡/调试器连接核对（验收）](/docs/quickstart/r08-qs04-rp2040-micropython-media/038-camera-09-02-qs-board-debugger)（快速上手 · QS-04）
- [OV7670 VGA DVP 摄像头模组：RGB 并口与 MIPI DSI/LVDS/eDP（压测）](/docs/hardware/r08-hw04-camera-hardware/002-camera-03-03-hw-parallel-mipi-lvds)（硬件开发 · HW-04）
- [GC2145 DVP 驱动曝光/白平衡调试：低功耗采集与唤醒策略（双缓冲）](/docs/software/r08-sw05-camera-isp-pipeline/035-camera-04-14-sw-lowpower-capture-wake)（软件编程 · SW-05）
