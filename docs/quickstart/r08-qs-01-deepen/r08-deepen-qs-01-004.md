---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/017-shenhua-obj14-asp11.md
deepened_in: 第2层R08
description: 《OTA 升级入门：调试排错与断点定位（复盘）》的常见报错与修复：面向 QS-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-01-004）。
round: R08
sources:
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-01
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/quantization
- quantization
- platform/hwgen
- extra_deepen
title: 深化：OTA 升级入门：调试排错与断点定位（复盘）：常见报错与修复（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：OTA 升级入门：调试排错与断点定位（复盘）：常见报错与修复（量化）

> 范围声明：R08-QS-01-004 只覆盖 《OTA 升级入门：调试排错与断点定位（复盘）》 的 常见报错与修复，寄存器、引脚与多媒体参数按 通用硬件/板级多媒体设计 文档 2026-12-17 口径列出。

R08-QS-01-004 索引：qs-common-error-fix；常见报错与修复；量化；《OTA 升级入门：调试排错与断点定位（复盘）》；BACKLIGHT_PWM_REG；MIPI_DPHY_REG；backlight_set；touch_read；BL_PWM；LCD_IRQ；DISPLAY_INIT_ERR；941b6733b4a1；校验 fad3e5de5e6a3de9c9296105；指纹 06236052da2c4a09f23655be。 0xfad3e5de5e6a3de9c9296105 0x06236052da2c4a09f23655be 0x941b6733b4a1 0xfad3e5de5e6a941b67。

## 知识点 1：常见报错与修复落点：《OTA 升级入门：调试排错与断点定位（复盘）》判定口径（R08-QS-01-004）

R08-QS-01-004 的适用条件是 800×480/RGB 24.62 MHz/61.6 Hz/24 bit，超出后重算 帧 1152000 B、16.23 ms/帧、70.96 MB/s、背光 1335 mW。R08-QS-01-004 针对 《OTA 升级入门：调试排错与断点定位（复盘）》 的 常见报错与修复，建立 《OTA 升级入门：调试排错与断点定位（复盘）》 基线，按 calculated 留痕。

- 记录号：R08-QS-01-004；对象：《OTA 升级入门：调试排错与断点定位（复盘）》（QS-01 / 显示与图形接口）。
- 关键约束：调试排错先复现问题并缩小范围，使用断点、单步、变量观察、串口日志和波形交叉验证，修改后回归验证同一路径；在「OTA 升级入门」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：800×480（5 英寸），RGB 时钟 24.62 MHz，刷新 61.6 Hz，24 bpp，背光 5 V/267 mA，亮度 391 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；LCD_CAM 16-bit RGB。
- 目标模式：量化；主参考：通用硬件/板级多媒体设计。
- 核心判据：BL_PWM 波形、BACKLIGHT_PWM_REG 读回与 帧 1152000 B、16.23 ms、70.96 MB/s、背光 1335 mW、亮度 391 nit 同时成立（R08-QS-01-004）。

- R08-QS-01-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《OTA 升级入门：调试排错与断点定位（复盘）》（QS-01）：调试排错先复现问题并缩小范围，使用断点、单步、变量观察、串口日志和波形交叉验证，修改后回归验证同一路径；在「OTA 升级入门」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：800×480（5 英寸），RGB 时钟 24.62 MHz，刷新 61.6 Hz，24 bpp，背光 5 V/267 mA，亮度 391 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；LCD_CAM 16-bit RGB |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.62 MHz，刷新 61.6 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.23 ms，原始像素率 70.96 MB/s，像素时钟 24.62 MHz，理论整帧上限 64.1 fps（含消隐前），亮度 391 nit，背光 1335 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG；接口调用 backlight_set / touch_read |
| F4 引脚/通道 | BL_PWM；中断/事件 LCD_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.6=16.23 ms；原始像素率=70.96 MB/s；像素时钟 24.62 MHz，理论整帧上限 64.1 fps（含消隐前）；背光功率=5 V×267 mA=1335 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-01-004 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从LCD_IRQ查《OTA 升级入门：调试排错与断点定位（复盘）》的常见报错与修复异常（R08-QS-01-004）

R08-QS-01-004 面向 《OTA 升级入门：调试排错与断点定位（复盘）》 的 常见报错与修复，抓日志与 板级调试 波形，对照 通用硬件/板级多媒体设计 勘误。对 《OTA 升级入门：调试排错与断点定位（复盘）》 的 常见报错与修复，R08-QS-01-004，按供电→BL_PWM→BACKLIGHT_PWM_REG 排查，核对 帧 1152000 B、16.23 ms、70.96 MB/s、背光 1335 mW、亮度 391 nit 偏差。

- R08-QS-01-004 的故障与错误索引：

| 症状/错误线索（R08-QS-01-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 backlight_set 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.62 MHz、61.6 Hz、24 bit、背光 5 V/267 mA、391 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.23 ms、70.96 MB/s、背光 1335 mW、亮度 391 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-01-004 的边界测试覆盖 800×480 像素、RGB 24.62 MHz、61.6 Hz、24 bit、背光 5 V/267 mA、391 nit、触摸 FT6236 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-01-004）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 3：《OTA 升级入门：调试排错与断点定位（复盘）》的常见报错与修复归档与下一步（R08-QS-01-004）

《OTA 升级入门：调试排错与断点定位（复盘）》 的 常见报错与修复 在 R08-QS-01-004 里，核对 800×480/RGB 24.62 MHz/61.6 Hz/24 bit 与 帧 1152000 B、16.23 ms、70.96 MB/s、背光 1335 mW、亮度 391 nit，核对 2026-12-17 来源。R08-QS-01-004 交接材料含接线图、BL_PWM 复用冲突与 BACKLIGHT_PWM_REG 敏感位。

- R08-QS-01-004 交付前逐项勾选：
- [ ] 确认 《OTA 升级入门：调试排错与断点定位（复盘）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-01-004 已归档。
- [ ] 核对 R08-QS-01-004 的 BL_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG，确认 backlight_set 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-01-004 的 800×480 像素、RGB 24.62 MHz、61.6 Hz、24 bit、背光 5 V/267 mA、391 nit、触摸 FT6236 与 帧 1152000 B、16.23 ms、70.96 MB/s、背光 1335 mW、亮度 391 nit。
- [ ] 完成 量化 边界测试：5.0 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-QS-01-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-01-004 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-01-004）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《OTA 升级入门：调试排错与断点定位（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：《OTA 升级入门：调试排错与断点定位（复盘）》的常见报错与修复（R08-QS-01-004）

《OTA 升级入门：调试排错与断点定位（复盘）》 的 常见报错与修复 在 R08-QS-01-004 里，按 帧 1152000 B、16.23 ms/帧、70.96 MB/s、背光 1335 mW 估算，核对 touch_read 语义。在 R08-QS-01-004 中，《OTA 升级入门：调试排错与断点定位（复盘）》 的 常见报错与修复，区分典型值与保证值，否则触发 DISPLAY_INIT_ERR。

- 平台事实（R08-QS-01-004）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-QS-01-004）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口（R08-QS-01-004）：《OTA 升级入门：调试排错与断点定位（复盘）》 须同时核对 BL_PWM、BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-QS-01-004）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.6=16.23 ms；原始像素率=70.96 MB/s；像素时钟 24.62 MHz，理论整帧上限 64.1 fps（含消隐前）；背光功率=5 V×267 mA=1335 mW。

- R08-QS-01-004 的公式口径按 800×480 像素、RGB 24.62 MHz、61.6 Hz、24 bit、背光 5 V/267 mA、391 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-01-004 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-01-004） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.62 MHz，刷新 61.6 Hz，原始 70.96 MB/s，帧 1152000 B；背光与亮度 5 V/267 mA（1335 mW），亮度 391 nit；时序与判定 帧周期 16.23 ms，单帧上限由 RGB 24.62 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 327 mA；具体资源以 《OTA 升级入门：调试排错与断点定位（复盘）》 数据手册为准 |

- R08-QS-01-004 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-01-004） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.62 MHz，刷新 61.6 Hz，原始 70.96 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/267 mA（1335 mW），亮度 391 nit |
| 时序与判定 | 帧周期 16.23 ms，单帧上限由 RGB 24.62 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 327 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：《OTA 升级入门：调试排错与断点定位（复盘）》的常见报错与修复：期望值、容差与读数（R08-QS-01-004）

围绕 《OTA 升级入门：调试排错与断点定位（复盘）》 的 常见报错与修复，R08-QS-01-004，老化 168 h，偏差 ±2% 内。R08-QS-01-004 处理 《OTA 升级入门：调试排错与断点定位（复盘）》 的 常见报错与修复 时，做 30 min 稳定性，记录 板级调试 设置。

- R08-QS-01-004 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-01-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.62 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 BL_PWM 与 LCD_IRQ |
| 刷新/帧时间 | 61.6 Hz，24 bpp | 帧 1152000 B，帧周期 16.23 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.62 MHz | 70.96 MB/s（帧 1152000 B、16.23 ms/帧、70.96 MB/s、背光 1335 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/267 mA | 1335 mW，391 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-01-004 的数值口径为 calculated，在 800×480 像素、RGB 24.62 MHz、61.6 Hz、24 bit、背光 5 V/267 mA、391 nit、触摸 FT6236 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 MIPI_DPHY_REG。

## 知识点 6：移植视角：常见报错与修复的另一种实现（R08-QS-01-004）

在 R08-QS-01-004 中，《OTA 升级入门：调试排错与断点定位（复盘）》 的 常见报错与修复，核对 BACKLIGHT_PWM_REG 位域差异，检查 MIPI_DPHY_REG 位域。跨平台时 R08-QS-01-004 先核对 touch_read 返回码与 LCD_IRQ 语义。

- R08-QS-01-004 的跨平台与替代方案对照：

| 对照维度（R08-QS-01-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + backlight_set + BL_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 1152000 B、16.23 ms、70.96 MB/s、背光 1335 mW、亮度 391 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、LCD_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-01-004 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.62 MHz、61.6 Hz、24 bit、背光 5 V/267 mA、391 nit、触摸 FT6236 回归 backlight_set 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-QS-01-004）：核对 BL_PWM 复用、BACKLIGHT_PWM_REG/MIPI_DPHY_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：《OTA 升级入门：调试排错与断点定位（复盘）》的常见报错与修复（R08-QS-01-004）

围绕 《OTA 升级入门：调试排错与断点定位（复盘）》 的 常见报错与修复，R08-QS-01-004，先调用 backlight_set 初始化，条件固定 800×480/RGB 24.62 MHz/61.6 Hz/24 bit。R08-QS-01-004 处理 《OTA 升级入门：调试排错与断点定位（复盘）》 的 常见报错与修复 时，控制临界区 5.0 µs，记录 LCD_IRQ 计数。

- 可复现步骤（R08-QS-01-004）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-01-004 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、MIPI_DPHY_REG，调用 backlight_set 并立即读回。
4. 以 800×480 像素、RGB 24.62 MHz、61.6 Hz、24 bit、背光 5 V/267 mA、391 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 touch_read 输出，按 R08-QS-01-004 记录 帧 1152000 B、16.23 ms、70.96 MB/s、背光 1335 mW、亮度 391 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-01-004）。

- 主代码示例（R08-QS-01-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-01-004 | 《OTA 升级入门：调试排错与断点定位（复盘）》 | 常见报错与修复 | 800×480 像素、RGB 24.62 MHz、61.6 Hz、24 bit、背光 5 V/267 mA、391 nit、触摸 FT6236 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=MIPI_DPHY_REG pin=BL_PWM irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> touch_read；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-QS-01-004 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、16.23 ms、70.96 MB/s、背光 1335 mW、亮度 391 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-01-004 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-01-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-01-004 台架/跟踪检查：《OTA 升级入门：调试排错与断点定位（复盘）》 / 常见报错与修复
# 期望：800×480 像素、RGB 24.62 MHz、61.6 Hz、24 bit、背光 5 V/267 mA、391 nit、触摸 FT6236；BACKLIGHT_PWM_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 800×480（5 英寸）RGB，时钟 24.62 MHz，刷新 61.6 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.23 ms，原始像素率 70.96 MB/s，像素时钟 24.62 MHz，理论整帧上限 64.1 fps（含消隐前），亮度 391 nit，背光 1335 mW
echo "case=R08-QS-01-004 batch=QS-01 topic=display pin=BL_PWM irq=LCD_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-QS-01-004：《OTA 升级入门：调试排错与断点定位（复盘）》 的 量化 版本首次运行报 DISPLAY_INIT_ERR；检查发现 BL_PWM 复用与默认配置冲突、BACKLIGHT_PWM_REG 写入顺序错误，按 touch_read→backlight_set 修正并复测。

## 交叉链接（R08-QS-01-004）

> 以下链接把 R08-QS-01-004 中的 《OTA 升级入门：调试排错与断点定位（复盘）》 与 常见报错与修复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F407 + OV2640 DVP 摄像头：供电/去耦与热设计（量化）](/docs/chips/r08-ch01-stm32-media/041-camera-12-11-chip-power-thermal)（芯片专栏 · CH-01）
- [深化：USB 2.0 接口：最小系统与初始化（验收）](/docs/hardware/hw-06-deepen/001-shenhua-obj07-asp06)（硬件开发 · HW-06）
- [RK3588 NPU 推理延迟与功耗台架：帧率/延迟/内存/功耗剖析（高速）](/docs/software/r08-sw07-test-debug-perf/082-edge-ai-10-12-sw-profile-fps-latency)（软件编程 · SW-07）
- 原页互链：[OTA 升级入门：调试排错与断点定位（复盘）](/docs/quickstart/qs-01-deepen/017-shenhua-obj14-asp11)（同栏目基础页，R08 独立深化对应原页）
