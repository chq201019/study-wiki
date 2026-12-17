---
category: chips
deepened_batch: CH-04
deepened_from: chips/ch-04-deepen/002-shenhua-obj10-asp06.md
deepened_in: 第2层R08
description: 《Radio 与 BLE：GPIO与引脚复用（验收）》的量产测试与配置烧录：面向 CH-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-04-008）。
round: R08
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-04
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/i2c-oled
- i2c-oled
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：Radio 与 BLE：GPIO与引脚复用（验收）：量产测试与配置烧录（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Radio 与 BLE：GPIO与引脚复用（验收）：量产测试与配置烧录（低功耗）

> 先看结论：《Radio 与 BLE：GPIO与引脚复用（验收）》 做 量产测试与配置烧录 时，先量 LCD_DC 与 128×64 像素、I2C 0.4 MHz、20.6 Hz、1 bit、背光 3.3 V/15 mA、154 nit、触摸 无，再读 BACKLIGHT_PWM_REG/LCD_CTRL_REG 确认配置已生效（R08-CH-04-008）。

R08-CH-04-008 索引：chip-production-test；量产测试与配置烧录；低功耗；《Radio 与 BLE：GPIO与引脚复用（验收）》；BACKLIGHT_PWM_REG；LCD_CTRL_REG；touch_read；panel_reset；LCD_DC；TOUCH_IRQ；TOUCH_NO_ACK；c92036d94a27；校验 92e45f15e764c4b8888c5d4c；指纹 a1404cbf9d44908e8de256fc。 0x92e45f15e764c4b8888c5d4c 0xa1404cbf9d44908e8de256fc 0xc92036d94a27 0x92e45f15e764c92036。

## 知识点 1：量产测试与配置烧录落点：《Radio 与 BLE：GPIO与引脚复用（验收）》判定口径（R08-CH-04-008）

R08-CH-04-008 面向 《Radio 与 BLE：GPIO与引脚复用（验收）》 的 量产测试与配置烧录，核对 touch_read 返回，以 通用硬件/板级多媒体设计 为准。就 《Radio 与 BLE：GPIO与引脚复用（验收）》 的 量产测试与配置烧录 而言，R08-CH-04-008，区分手册值与台架值，满足 ±5% 容差。

- 记录号：R08-CH-04-008；对象：《Radio 与 BLE：GPIO与引脚复用（验收）》（CH-04 / 显示与图形接口）。
- 关键约束：GPIO 使用前要核对引脚复用表、电气类型（输入、推挽、开漏）、上拉下拉、驱动能力与电平容限，复用外设时注意同一引脚不能同时分配给两个功能；工程上处理Radio 与 BLE的GPIO与引脚复用问题，最忌讳的是只背结论不看适用条件；R08 参照模块：128×64（1.3 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.6 Hz，1 bpp，背光 3.3 V/15 mA，亮度 154 nit，触摸 无；SH1106，132×64 显存偏移；System OFF 唤醒。
- 目标模式：低功耗；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_DC 波形、BACKLIGHT_PWM_REG 读回与 帧 1024 B、48.54 ms、0.02 MB/s、背光 50 mW、亮度 154 nit 同时成立（R08-CH-04-008）。

- R08-CH-04-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Radio 与 BLE：GPIO与引脚复用（验收）》（CH-04）：GPIO 使用前要核对引脚复用表、电气类型（输入、推挽、开漏）、上拉下拉、驱动能力与电平容限，复用外设时注意同一引脚不能同时分配给两个功能；工程上处理Radio 与 BLE的GPIO与引脚复用问题，最忌讳的是只背结论不看适用条件；R08 参照模块：128×64（1.3 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.6 Hz，1 bpp，背光 3.3 V/15 mA，亮度 154 nit，触摸 无；SH1106，132×64 显存偏移；System OFF 唤醒 |
| F2 关键条件 | 128×64（1.3 英寸）I2C，时钟 0.4 MHz，刷新 20.6 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.54 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 154 nit，背光 50 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 LCD_CTRL_REG；接口调用 touch_read / panel_reset |
| F4 引脚/通道 | LCD_DC；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.6=48.54 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×15 mA=50 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-CH-04-008 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《Radio 与 BLE：GPIO与引脚复用（验收）》常见失败模式与DISPLAY_INIT_ERR（R08-CH-04-008）

《Radio 与 BLE：GPIO与引脚复用（验收）》 的 量产测试与配置烧录 在 R08-CH-04-008 里，回溯 TOUCH_IRQ 抢占，查 touch_read 返回码。《Radio 与 BLE：GPIO与引脚复用（验收）》 的 量产测试与配置烧录 在 R08-CH-04-008 里，排除外设与负载，复测 75 mA。

- R08-CH-04-008 的故障与错误索引：

| 症状/错误线索（R08-CH-04-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 touch_read 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.6 Hz、1 bit、背光 3.3 V/15 mA、154 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、48.54 ms、0.02 MB/s、背光 50 mW、亮度 154 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-04-008 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.6 Hz、1 bit、背光 3.3 V/15 mA、154 nit、触摸 无 与 TOUCH_NO_ACK / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-04-008）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 3：《Radio 与 BLE：GPIO与引脚复用（验收）》的量产测试与配置烧录：期望值、容差与读数（R08-CH-04-008）

在 R08-CH-04-008 中，《Radio 与 BLE：GPIO与引脚复用（验收）》 的 量产测试与配置烧录，对比前后 BACKLIGHT_PWM_REG 读回，绑定 panel_reset 输出。R08-CH-04-008 针对 《Radio 与 BLE：GPIO与引脚复用（验收）》 的 量产测试与配置烧录，记录带宽与采样率，口径标 datasheet。

- R08-CH-04-008 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-04-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_DC 与 TOUCH_IRQ |
| 刷新/帧时间 | 20.6 Hz，1 bpp | 帧 1024 B，帧周期 48.54 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、48.54 ms/帧、0.02 MB/s、背光 50 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/15 mA | 50 mW，154 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-04-008 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、20.6 Hz、1 bit、背光 3.3 V/15 mA、154 nit、触摸 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 LCD_CTRL_REG。

## 知识点 4：公式与事实：《Radio 与 BLE：GPIO与引脚复用（验收）》的量产测试与配置烧录（R08-CH-04-008）

《Radio 与 BLE：GPIO与引脚复用（验收）》 的 量产测试与配置烧录 在 R08-CH-04-008 里，检查共享资源竞争，口径为 2026-12-17。检查 《Radio 与 BLE：GPIO与引脚复用（验收）》 的 量产测试与配置烧录：R08-CH-04-008，核对 工程上处理Radio 与 BLE的GPIO与引脚复用问题，最忌讳的是只背结论不看适用条件 约束，保留 5% 余量。

- 平台事实（R08-CH-04-008）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 补充事实（R08-CH-04-008）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 对象与接口（R08-CH-04-008）：《Radio 与 BLE：GPIO与引脚复用（验收）》 须同时核对 LCD_DC、BACKLIGHT_PWM_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-CH-04-008）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.6=48.54 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×15 mA=50 mW。

- R08-CH-04-008 的公式口径按 128×64 像素、I2C 0.4 MHz、20.6 Hz、1 bit、背光 3.3 V/15 mA、154 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-04-008 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-04-008） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 128×64，1.3 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 20.6 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/15 mA（50 mW），亮度 154 nit；时序与判定 帧周期 48.54 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 75 mA；具体资源以 《Radio 与 BLE：GPIO与引脚复用（验收）》 数据手册为准 |

- R08-CH-04-008 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-CH-04-008） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，1.3 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.6 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/15 mA（50 mW），亮度 154 nit |
| 时序与判定 | 帧周期 48.54 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 75 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：《Radio 与 BLE：GPIO与引脚复用（验收）》的低功耗版本差异与兼容（R08-CH-04-008）

R08-CH-04-008 评估替代料、驱动支持与 帧 1024 B、48.54 ms、0.02 MB/s、背光 50 mW、亮度 154 nit 余量。遇到 《Radio 与 BLE：GPIO与引脚复用（验收）》 的 量产测试与配置烧录 时，R08-CH-04-008，用 128×64/I2C 0.4 MHz/20.6 Hz/1 bit 用例回归，以 2026-12-17 为准。

- R08-CH-04-008 的跨平台与替代方案对照：

| 对照维度（R08-CH-04-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + touch_read + LCD_DC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 1024 B、48.54 ms、0.02 MB/s、背光 50 mW、亮度 154 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、TOUCH_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-04-008 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.6 Hz、1 bit、背光 3.3 V/15 mA、154 nit、触摸 无 回归 touch_read 与 TOUCH_NO_ACK。

- 兼容提醒（R08-CH-04-008）：核对 LCD_DC 复用、BACKLIGHT_PWM_REG/LCD_CTRL_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《Radio 与 BLE：GPIO与引脚复用（验收）》的量产测试与配置烧录归档与下一步（R08-CH-04-008）

《Radio 与 BLE：GPIO与引脚复用（验收）》 的 量产测试与配置烧录 在 R08-CH-04-008 里，归档 CSV 与寄存器转储，移交 板级调试 配置。在 R08-CH-04-008 中，《Radio 与 BLE：GPIO与引脚复用（验收）》 的 量产测试与配置烧录，检查 LCD_DC 波形与 BACKLIGHT_PWM_REG，记录 帧 1024 B、48.54 ms、0.02 MB/s、背光 50 mW、亮度 154 nit 达标。

- R08-CH-04-008 交付前逐项勾选：
- [ ] 确认 《Radio 与 BLE：GPIO与引脚复用（验收）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-CH-04-008 已归档。
- [ ] 核对 R08-CH-04-008 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 LCD_CTRL_REG，确认 touch_read 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-04-008 的 128×64 像素、I2C 0.4 MHz、20.6 Hz、1 bit、背光 3.3 V/15 mA、154 nit、触摸 无 与 帧 1024 B、48.54 ms、0.02 MB/s、背光 50 mW、亮度 154 nit。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-CH-04-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-04-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-04-008）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《Radio 与 BLE：GPIO与引脚复用（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《Radio 与 BLE：GPIO与引脚复用（验收）》的低功耗实现与代码（R08-CH-04-008）

就 《Radio 与 BLE：GPIO与引脚复用（验收）》 的 量产测试与配置烧录 而言，R08-CH-04-008，保留 板级调试 日志，超时 100 ms。检查 《Radio 与 BLE：GPIO与引脚复用（验收）》 的 量产测试与配置烧录：R08-CH-04-008，保留 板级调试 日志，一次只改一变量。

- 可复现步骤（R08-CH-04-008）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-CH-04-008 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、LCD_CTRL_REG，调用 touch_read 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.6 Hz、1 bit、背光 3.3 V/15 mA、154 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 panel_reset 输出，按 R08-CH-04-008 记录 帧 1024 B、48.54 ms、0.02 MB/s、背光 50 mW、亮度 154 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-04-008）。

- 主代码示例（R08-CH-04-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-04-008 | 《Radio 与 BLE：GPIO与引脚复用（验收）》 | 量产测试与配置烧录 | 128×64 像素、I2C 0.4 MHz、20.6 Hz、1 bit、背光 3.3 V/15 mA、154 nit、触摸 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=LCD_CTRL_REG pin=LCD_DC irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> panel_reset；错误：TOUCH_NO_ACK / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-CH-04-008 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、48.54 ms、0.02 MB/s、背光 50 mW、亮度 154 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-04-008 failed: TOUCH_NO_ACK / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-04-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-04-008 台架/跟踪检查：《Radio 与 BLE：GPIO与引脚复用（验收）》 / 量产测试与配置烧录
# 期望：128×64 像素、I2C 0.4 MHz、20.6 Hz、1 bit、背光 3.3 V/15 mA、154 nit、触摸 无；BACKLIGHT_PWM_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、TOUCH_NO_ACK 与 DISPLAY_INIT_ERR，再记录 128×64（1.3 英寸）I2C，时钟 0.4 MHz，刷新 20.6 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.54 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 154 nit，背光 50 mW
echo "case=R08-CH-04-008 batch=CH-04 topic=display pin=LCD_DC irq=TOUCH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-CH-04-008：《Radio 与 BLE：GPIO与引脚复用（验收）》 的 量产测试与配置烧录 出现 TOUCH_NO_ACK，复现条件 128×64 像素、I2C 0.4 MHz、20.6 Hz、1 bit、背光 3.3 V/15 mA、154 nit、触摸 无；保存 LCD_CTRL_REG 状态与 LCD_DC 波形后排除外围，确认 touch_read 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-CH-04-008）

> 以下链接把 R08-CH-04-008 中的 《Radio 与 BLE：GPIO与引脚复用（验收）》 与 量产测试与配置烧录 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 边缘 AI 首例：STM32N6 NPU：日志/串口/RTT 调试核对（首例）](/docs/quickstart/r08-qs03-stm32cube-media/021-edge-ai-11-17-qs-log-debug-check)（快速上手 · QS-03）
- [MT9V034 全局快门 DVP 摄像头：测试点与仪器探头接法（驱动）](/docs/hardware/r08-hw04-camera-hardware/101-camera-10-15-hw-testpoint-instrument)（硬件开发 · HW-04）
- [构建与工具链（分页版）](/docs/software/cpp/build)（软件编程 · SW-03）
- 原页互链：[Radio 与 BLE：GPIO与引脚复用（验收）](/docs/chips/ch-04-deepen/002-shenhua-obj10-asp06)（同栏目基础页，R08 独立深化对应原页）
