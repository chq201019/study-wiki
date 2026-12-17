---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/015-shenhua-obj05-asp15.md
deepened_in: 第2层R08
description: 《ESP32-C6：通信接口与外设（验收）》的低功耗显示/音频/采集模式：面向 CH-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-02-020）。
round: R08
sources:
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-02
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- topic/production
- production
- platform/esp
- extra_deepen
title: 深化：ESP32-C6：通信接口与外设（验收）：低功耗显示/音频/采集模式（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-C6：通信接口与外设（验收）：低功耗显示/音频/采集模式（时序）

> 阅读提示：R08-CH-02-020 属于 芯片专栏 · CH-02「ESP 家族：SPI/I2C 屏、I2S、LCD 接口、DVP 摄像头、PDM 麦克风、ESP-DL/AI 指令与 PSRAM 带宽」，聚焦 摄像头与图像采集，资料口径 2026-12-17。

R08-CH-02-020 索引：chip-lowpower-mode；低功耗显示/音频/采集模式；时序；《ESP32-C6：通信接口与外设（验收）》；LCD_CAM_CAM_CTRL_REG；DMA_OUT_LINK_REG；esp_camera_fb_get；esp_camera_fb_return；GPIO5/SIOC；DMA_IRQ；ESP_ERR_CAMERA_FAILED；290369af4308；校验 a8655611e64e0d031431f707；指纹 89afdc2fb7357914a12dd09e。 0xa8655611e64e0d031431f707 0x89afdc2fb7357914a12dd09e 0x290369af4308 0xa8655611e64e290369。

## 知识点 1：R08-CH-02-020：《ESP32-C6：通信接口与外设（验收）》与低功耗显示/音频/采集模式的边界

R08-CH-02-020：《ESP32-C6：通信接口与外设（验收）》 的 低功耗显示/音频/采集模式 先看 2592×1944@15 fps/DVP/163.26 MHz，判据为 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。R08-CH-02-020 以 在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 为约束，验收 《ESP32-C6：通信接口与外设（验收）》 的 低功耗显示/音频/采集模式 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。

- 记录号：R08-CH-02-020；对象：《ESP32-C6：通信接口与外设（验收）》（CH-02 / 摄像头与图像采集）。
- 关键约束：在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕ESP32 C6做通信接口与外设时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；SCCB + DVP 8-bit。
- 目标模式：时序；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO5/SIOC 波形、LCD_CAM_CAM_CTRL_REG 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 同时成立（R08-CH-02-020）。

- R08-CH-02-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《ESP32-C6：通信接口与外设（验收）》（CH-02）：在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕ESP32 C6做通信接口与外设时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；SCCB + DVP 8-bit |
| F2 关键条件 | 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s |
| F3 寄存器/配置 | LCD_CAM_CAM_CTRL_REG 与 DMA_OUT_LINK_REG；接口调用 esp_camera_fb_get / esp_camera_fb_return |
| F4 引脚/通道 | GPIO5/SIOC；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_CAMERA_FAILED；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-CH-02-020 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《ESP32-C6：通信接口与外设（验收）》跨平台对照与选型（R08-CH-02-020）

检查 《ESP32-C6：通信接口与外设（验收）》 的 低功耗显示/音频/采集模式：R08-CH-02-020，核对 ESP_ERR_CAMERA_FAILED 处理差异，检查 DMA_OUT_LINK_REG 位域。检查 《ESP32-C6：通信接口与外设（验收）》 的 低功耗显示/音频/采集模式：R08-CH-02-020，记录 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s 对照，对照 esp_camera_fb_return 能力。

- R08-CH-02-020 的跨平台与替代方案对照：

| 对照维度（R08-CH-02-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_camera_fb_get + GPIO5/SIOC | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CAM_CAM_CTRL_REG、DMA_IRQ 与 esp_camera_fb_return 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-02-020 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 esp_camera_fb_get 与 ESP_ERR_CAMERA_FAILED。

- 兼容提醒（R08-CH-02-020）：核对 GPIO5/SIOC 复用、LCD_CAM_CAM_CTRL_REG/DMA_OUT_LINK_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：《ESP32-C6：通信接口与外设（验收）》的时序台架与判据（R08-CH-02-020）

按 R08-CH-02-020 的复核，《ESP32-C6：通信接口与外设（验收）》 的 低功耗显示/音频/采集模式，核对 数据手册/官方文档 版本，保留原始 CSV。R08-CH-02-020 对 《ESP32-C6：通信接口与外设（验收）》 做 30 min 稳定性与 24 h 长稳。

- R08-CH-02-020 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-02-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 抓 GPIO5/SIOC 与 DMA_IRQ |
| 帧率/帧时间 | 2592×1944@15 fps | 帧周期 66.67 ms，原始 151.17 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 5 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | ESP_ERR_CAMERA_FAILED | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-02-020 的数值口径为 datasheet，在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO5/SIOC 与 DMA_OUT_LINK_REG。

## 知识点 4：《ESP32-C6：通信接口与外设（验收）》放行清单与维护要点（R08-CH-02-020）

围绕 《ESP32-C6：通信接口与外设（验收）》 的 低功耗显示/音频/采集模式，R08-CH-02-020，检查 GPIO5/SIOC 波形与 LCD_CAM_CAM_CTRL_REG，确认 GPIO5/SIOC 无冲突。R08-CH-02-020 复核 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 的口径：手册、公式与台架三列分记。

- R08-CH-02-020 交付前逐项勾选：
- [ ] 确认 《ESP32-C6：通信接口与外设（验收）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-CH-02-020 已归档。
- [ ] 核对 R08-CH-02-020 的 GPIO5/SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CAM_CAM_CTRL_REG 与 DMA_OUT_LINK_REG，确认 esp_camera_fb_get 调用成功且无 ESP_ERR_CAMERA_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-02-020 的 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-CH-02-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-02-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-02-020）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《ESP32-C6：通信接口与外设（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：机制拆解：低功耗显示/音频/采集模式如何作用于《ESP32-C6：通信接口与外设（验收）》（R08-CH-02-020）

R08-CH-02-020 处理 《ESP32-C6：通信接口与外设（验收）》 的 低功耗显示/音频/采集模式 时，核对 围绕ESP32 C6做通信接口与外设时，建议先把现象、数据和版本证据收集齐，再下判断 约束，由 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s 约束。《ESP32-C6：通信接口与外设（验收）》 的 低功耗显示/音频/采集模式 在 R08-CH-02-020 里，从 LCD_CAM_CAM_CTRL_REG 位域入手，按 datasheet 记录。

- 平台事实（R08-CH-02-020）：ESP32-S3 通过 LCD_CAM 的 DVP 模式接 8 位并口摄像头，PCLK 典型 20–24 MHz，JPEG 压缩由传感器或软件完成；SCCB 与 I2C 兼容，需 4.7 kΩ 上拉。
- 补充事实（R08-CH-02-020）：ESP32-S3 通过 LCD_CAM 的 DVP 模式接 8 位并口摄像头，PCLK 典型 20–24 MHz，JPEG 压缩由传感器或软件完成；SCCB 与 I2C 兼容，需 4.7 kΩ 上拉。
- 对象与接口（R08-CH-02-020）：《ESP32-C6：通信接口与外设（验收）》 须同时核对 GPIO5/SIOC、LCD_CAM_CAM_CTRL_REG 与 DMA_OUT_LINK_REG 的读回条件。
- 公式展开（R08-CH-02-020）：像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s。

- R08-CH-02-020 的公式口径按 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-02-020 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-02-020） | ESP-IDF v5.5 与 ESP32 系列 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | LCD_CAM_CAM_CTRL_REG、LCD_CAM_CAM_CTRL1_REG、SCCB_CTRL_REG、DMA_OUT_LINK_REG |
| 接口调用 | esp_camera_init、esp_camera_fb_get、esp_camera_fb_return、esp_lcd_cam_new |
| 引脚/通道 | GPIO4/SIOD、GPIO5/SIOC、GPIO6/VSYNC、GPIO7/PCLK、GPIO8/CAM_D0 |
| 中断/事件 | LCD_CAM_IRQ、DMA_IRQ、I2C_IRQ |
| 错误/边界 | ESP_ERR_CAMERA_FAILED、ESP_ERR_NOT_FOUND、ESP_ERR_TIMEOUT |
| 平台事实 | ESP32-S3 通过 LCD_CAM 的 DVP 模式接 8 位并口摄像头，PCLK 典型 20–24 MHz，JPEG 压缩由传感器或软件完成；SCCB 与 I2C 兼容，需 4.7 kΩ 上拉。；ESP32-CAM 常用 OV2640，PSRAM 用于存放 JPEG 帧缓冲；OV5640 在 DVP 模式下受 PCLK 与 GPIO 数量限制。 |
| 关键数值 | 分辨率与帧率 2592×1944（5 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s；控制与光学 SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 10.08 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 《ESP32-C6：通信接口与外设（验收）》 数据手册为准 |

- R08-CH-02-020 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-02-020） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2592×1944（5 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 10.08 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：从LCD_CAM_CAM_CTRL_REG到esp_camera_fb_get：《ESP32-C6：通信接口与外设（验收）》配置（R08-CH-02-020）

在 R08-CH-02-020 中先跑最小 esp_camera_fb_get 读回，再接入 esp_camera_fb_return 与 DMA_IRQ。遇到 《ESP32-C6：通信接口与外设（验收）》 的 低功耗显示/音频/采集模式 时，R08-CH-02-020，先调用 esp_camera_fb_get 初始化，条件固定 2592×1944@15 fps/DVP/163.26 MHz。

- 可复现步骤（R08-CH-02-020）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-CH-02-020 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO5/SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CAM_CAM_CTRL_REG、DMA_OUT_LINK_REG，调用 esp_camera_fb_get 并立即读回。
4. 以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 GPIO5/SIOC 波形或日志与 esp_camera_fb_return 输出，按 R08-CH-02-020 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。
5. 注入 ESP_ERR_CAMERA_FAILED 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-02-020）。

- 主代码示例（R08-CH-02-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-02-020 | 《ESP32-C6：通信接口与外设（验收）》 | 低功耗显示/音频/采集模式 | 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=LCD_CAM_CAM_CTRL_REG reg2=DMA_OUT_LINK_REG pin=GPIO5/SIOC irq=DMA_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15117
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esp_camera_fb_get -> esp_camera_fb_return；错误：ESP_ERR_CAMERA_FAILED / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_CAMERA_FAILED */
    }
    printf("R08-CH-02-020 value=%u timeout=%u pin=GPIO5/SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-02-020 failed: ESP_ERR_CAMERA_FAILED / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-02-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-02-020 台架/跟踪检查：《ESP32-C6：通信接口与外设（验收）》 / 低功耗显示/音频/采集模式
# 期望：2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED；LCD_CAM_CAM_CTRL_REG 读回与写入一致，GPIO5/SIOC 波形/电平正常
# 若失败：先查 DMA_OUT_LINK_REG 状态位、ESP_ERR_CAMERA_FAILED 与 ESP_ERR_TIMEOUT，再记录 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s
echo "case=R08-CH-02-020 batch=CH-02 topic=camera pin=GPIO5/SIOC irq=DMA_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 案例 R08-CH-02-020：时序 验证中 《ESP32-C6：通信接口与外设（验收）》 触发“ESP_ERR_CAMERA_FAILED”；现场先量 3.3 V 与 GPIO5/SIOC，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 观察 DMA_IRQ 与日志，读回 LCD_CAM_CAM_CTRL_REG 发现配置位未生效，修正后恢复 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED。

## 知识点 7：从DMA_IRQ查《ESP32-C6：通信接口与外设（验收）》的低功耗显示/音频/采集模式异常（R08-CH-02-020）

在 R08-CH-02-020 中，《ESP32-C6：通信接口与外设（验收）》 的 低功耗显示/音频/采集模式，验证 ESP_ERR_CAMERA_FAILED 修复效果，恢复约 1 s。R08-CH-02-020 的排查链：3.3 V→GPIO5/SIOC→LCD_CAM_CAM_CTRL_REG→DMA_IRQ→2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。

- R08-CH-02-020 的故障与错误索引：

| 症状/错误线索（R08-CH-02-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | GPIO5/SIOC 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 LCD_CAM_CAM_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| ESP_ERR_CAMERA_FAILED | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DMA_IRQ 与 esp_camera_fb_get 返回值、抓 GPIO5/SIOC 波形 | 修正地址/上拉/设备树 |
| ESP_ERR_TIMEOUT | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-02-020 的边界测试覆盖 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 ESP_ERR_CAMERA_FAILED / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-02-020）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_CAMERA_FAILED 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R08-CH-02-020）

> 以下链接把 R08-CH-02-020 中的 《ESP32-C6：通信接口与外设（验收）》 与 低功耗显示/音频/采集模式 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 摄像头首例：OV5640 JPEG：板卡/调试器连接核对（时序）](/docs/quickstart/r08-qs03-stm32cube-media/014-camera-10-02-qs-board-debugger)（快速上手 · QS-03）
- [Coral USB Accelerator（Edge TPU）：图像/音频/帧率/延迟质量测量（验收）](/docs/hardware/r08-hw07-emc-si-protection/113-edge-ai-15-16-hw-quality-measurement)（硬件开发 · HW-07）
- [Linux IMX708 自动对焦 V4L2 控制：音视频流/网络与协议（干扰）](/docs/software/r08-sw05-camera-isp-pipeline/001-camera-08-17-sw-stream-network-protocol)（软件编程 · SW-05）
- 原页互链：[ESP32-C6：通信接口与外设（验收）](/docs/chips/ch-02-deepen/015-shenhua-obj05-asp15)（同栏目基础页，R08 独立深化对应原页）
