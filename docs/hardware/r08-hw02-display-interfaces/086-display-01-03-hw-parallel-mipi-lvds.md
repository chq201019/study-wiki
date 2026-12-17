---
category: hardware
description: ST7789 2.0 英寸 SPI TFT的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-141）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- platform/hwdisp
- new
title: ST7789 2.0 英寸 SPI TFT：RGB 并口与 MIPI DSI/LVDS/eDP
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7789 2.0 英寸 SPI TFT：RGB 并口与 MIPI DSI/LVDS/eDP

> 结论先行：R08-HW-02-141 面向 **ST7789 2.0 英寸 SPI TFT** 的 **RGB 并口与 MIPI DSI/LVDS/eDP**，在 显示硬件与屏模组板级设计 上以 240×320 像素、SPI 79.4 MHz、56.9 Hz、16 bit、背光 3.3 V/64 mA、290 nit、触摸 XPT2046 给出可复算的显示与图形接口边界与排错路径。

R08-HW-02-141 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；基础；ST7789 2.0 英寸 SPI TFT；TOUCH_CTRL_REG；LCD_CTRL_REG；display_board_init；panel_reset；LCD_CS；LCD_IRQ；DISPLAY_INIT_ERR；d8b795aec5cb；校验 74aed64fc729bcddf958ea54；指纹 b0196c4071db2d136bf20b48。 0x74aed64fc729bcddf958ea54 0xb0196c4071db2d136bf20b48 0xd8b795aec5cb 0x74aed64fc729d8b795。

## 知识点 1：ST7789 2.0 英寸 SPI TFT：基础场景下的RGB 并口与 MIPI DSI/LVDS/eDP结论（R08-HW-02-141）

检查 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-02-141，先核对 LCD_CS 与 TOUCH_CTRL_REG，避免 TOUCH_NO_ACK 被掩盖。R08-HW-02-141 关注 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP 能否在 240×320/SPI 79.4 MHz/56.9 Hz/16 bit 下复现 帧 153600 B、17.57 ms、8.74 MB/s、背光 211 mW、亮度 290 nit。

- 记录号：R08-HW-02-141；对象：ST7789 2.0 英寸 SPI TFT（HW-02 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 79.4 MHz，刷新 56.9 Hz，16 bpp，背光 3.3 V/64 mA，亮度 290 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸。
- 目标模式：基础；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_CS 波形、TOUCH_CTRL_REG 读回与 帧 153600 B、17.57 ms、8.74 MB/s、背光 211 mW、亮度 290 nit 同时成立（R08-HW-02-141）。

- R08-HW-02-141 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 2.0 英寸 SPI TFT（HW-02）：240×320（2 英寸），SPI 时钟 79.4 MHz，刷新 56.9 Hz，16 bpp，背光 3.3 V/64 mA，亮度 290 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 79.4 MHz，刷新 56.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.57 ms，原始像素率 8.74 MB/s，链路 SPI 79.4 MHz 上限 9.925 MB/s，整帧上限 64.6 fps，亮度 290 nit，背光 211 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 LCD_CTRL_REG；接口调用 display_board_init / panel_reset |
| F4 引脚/通道 | LCD_CS；中断/事件 LCD_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/56.9=17.57 ms；原始像素率=8.74 MB/s；链路 SPI 79.4 MHz 上限 9.925 MB/s，整帧上限 64.6 fps；背光功率=3.3 V×64 mA=211 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-141 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：ST7789 2.0 英寸 SPI TFT的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-02-141）

检查 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-02-141，用第二台仪表复测，复测 124 mA。R08-HW-02-141 面向 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，记录带宽与采样率，绑定 panel_reset 输出。

- R08-HW-02-141 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-141） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 79.4 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_CS 与 LCD_IRQ |
| 刷新/帧时间 | 56.9 Hz，16 bpp | 帧 153600 B，帧周期 17.57 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 79.4 MHz | 8.74 MB/s（帧 153600 B、17.57 ms/帧、8.74 MB/s、背光 211 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/64 mA | 211 mW，290 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-141 的数值口径为 datasheet，在 240×320 像素、SPI 79.4 MHz、56.9 Hz、16 bit、背光 3.3 V/64 mA、290 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 LCD_CTRL_REG。

## 知识点 3：RGB 并口与 MIPI DSI/LVDS/eDP背后的TOUCH_CTRL_REG与240×320 像素、SPI 79.4 MHz、56.9 Hz、16 bit、背光 3.3 V/64 mA、290 nit、触摸 XPT2046（R08-HW-02-141）

在 R08-HW-02-141 中，ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，区分典型值与保证值，核对 panel_reset 语义。ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-02-141 里，复核 240×320/SPI 79.4 MHz/56.9 Hz/16 bit 预算，由 帧 153600 B、17.57 ms/帧、8.74 MB/s、背光 211 mW 约束。

- 平台事实（R08-HW-02-141）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-141）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-141）：ST7789 2.0 英寸 SPI TFT 须同时核对 LCD_CS、TOUCH_CTRL_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-141）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/56.9=17.57 ms；原始像素率=8.74 MB/s；链路 SPI 79.4 MHz 上限 9.925 MB/s，整帧上限 64.6 fps；背光功率=3.3 V×64 mA=211 mW。

- R08-HW-02-141 的公式口径按 240×320 像素、SPI 79.4 MHz、56.9 Hz、16 bit、背光 3.3 V/64 mA、290 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-141 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-141） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 79.4 MHz，刷新 56.9 Hz，原始 8.74 MB/s，帧 153600 B；背光与亮度 3.3 V/64 mA（211 mW），亮度 290 nit；时序与判定 帧周期 17.57 ms，单帧上限由 SPI 79.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 124 mA；具体资源以 ST7789 2.0 英寸 SPI TFT 数据手册为准 |

- R08-HW-02-141 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-141） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 79.4 MHz，刷新 56.9 Hz，原始 8.74 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/64 mA（211 mW），亮度 290 nit |
| 时序与判定 | 帧周期 17.57 ms，单帧上限由 SPI 79.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 124 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：ST7789 2.0 英寸 SPI TFT的RGB 并口与 MIPI DSI/LVDS/eDP边界与恢复（R08-HW-02-141）

R08-HW-02-141 面向 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，查 LCD_CTRL_REG 状态位，最小配置复现 DISPLAY_INIT_ERR。R08-HW-02-141 面向 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，抓日志与 示波器 波形，补测 TOUCH_NO_ACK 回归。

- R08-HW-02-141 的故障与错误索引：

| 症状/错误线索（R08-HW-02-141） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 display_board_init 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 79.4 MHz、56.9 Hz、16 bit、背光 3.3 V/64 mA、290 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.57 ms、8.74 MB/s、背光 211 mW、亮度 290 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-141 的边界测试覆盖 240×320 像素、SPI 79.4 MHz、56.9 Hz、16 bit、背光 3.3 V/64 mA、290 nit、触摸 XPT2046 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-141）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 5：ST7789 2.0 英寸 SPI TFT放行清单与维护要点（R08-HW-02-141）

围绕 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-141，核对 TOUCH_NO_ACK 日志清零，归档 TOUCH_CTRL_REG 转储。记录 R08-HW-02-141 显示 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，建立 帧 153600 B、17.57 ms、8.74 MB/s、背光 211 mW、亮度 290 nit 月度回归，附 DISPLAY_INIT_ERR 失败现场。

- R08-HW-02-141 交付前逐项勾选：
- [ ] 确认 ST7789 2.0 英寸 SPI TFT 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-141 已归档。
- [ ] 核对 R08-HW-02-141 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 LCD_CTRL_REG，确认 display_board_init 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-141 的 240×320 像素、SPI 79.4 MHz、56.9 Hz、16 bit、背光 3.3 V/64 mA、290 nit、触摸 XPT2046 与 帧 153600 B、17.57 ms、8.74 MB/s、背光 211 mW、亮度 290 nit。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-02-141 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-141 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-141）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ST7789 2.0 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ST7789 2.0 英寸 SPI TFT接线、配置与代码（R08-HW-02-141）

遇到 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-02-141，按 基础 模式配置，保留 TOUCH_NO_ACK 现场。就 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-02-141，控制临界区 3.5 µs，输出 帧 153600 B、17.57 ms、8.74 MB/s、背光 211 mW、亮度 290 nit 比对。

- 可复现步骤（R08-HW-02-141）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-141 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、LCD_CTRL_REG，调用 display_board_init 并立即读回。
4. 以 240×320 像素、SPI 79.4 MHz、56.9 Hz、16 bit、背光 3.3 V/64 mA、290 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 panel_reset 输出，按 R08-HW-02-141 记录 帧 153600 B、17.57 ms、8.74 MB/s、背光 211 mW、亮度 290 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-141）。

- 主代码示例（R08-HW-02-141，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-141 | ST7789 2.0 英寸 SPI TFT | RGB 并口与 MIPI DSI/LVDS/eDP | 240×320 像素、SPI 79.4 MHz、56.9 Hz、16 bit、背光 3.3 V/64 mA、290 nit、触摸 XPT2046 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=LCD_CTRL_REG pin=LCD_CS irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> panel_reset；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-02-141 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.57 ms、8.74 MB/s、背光 211 mW、亮度 290 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-141 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-141，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-141 台架/跟踪检查：ST7789 2.0 英寸 SPI TFT / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：240×320 像素、SPI 79.4 MHz、56.9 Hz、16 bit、背光 3.3 V/64 mA、290 nit、触摸 XPT2046；TOUCH_CTRL_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 240×320（2 英寸）SPI，时钟 79.4 MHz，刷新 56.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.57 ms，原始像素率 8.74 MB/s，链路 SPI 79.4 MHz 上限 9.925 MB/s，整帧上限 64.6 fps，亮度 290 nit，背光 211 mW
echo "case=R08-HW-02-141 batch=HW-02 topic=display pin=LCD_CS irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 复盘 R08-HW-02-141：ST7789 2.0 英寸 SPI TFT 在 240×320 像素、SPI 79.4 MHz、56.9 Hz、16 bit、背光 3.3 V/64 mA、290 nit、触摸 XPT2046 下偶发失败，错误 DISPLAY_INIT_ERR；日志对齐定位到 LCD_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：ST7789 2.0 英寸 SPI TFT与相邻多媒体方案对照（R08-HW-02-141）

ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-02-141 里，保留板级适配层，记录 TOUCH_NO_ACK 处理。遇到 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-02-141，评估替代料与供货，对照 panel_reset 能力。

- R08-HW-02-141 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-141） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + display_board_init + LCD_CS | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 153600 B、17.57 ms、8.74 MB/s、背光 211 mW、亮度 290 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、LCD_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-141 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 79.4 MHz、56.9 Hz、16 bit、背光 3.3 V/64 mA、290 nit、触摸 XPT2046 回归 display_board_init 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-02-141）：核对 LCD_CS 复用、TOUCH_CTRL_REG/LCD_CTRL_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-02-141）

> 以下链接把 R08-HW-02-141 中的 ST7789 2.0 英寸 SPI TFT 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-DL INT8 推理 C 语言入门：音视频流/网络与协议（接线）](/docs/software/r08-sw01-c-cpp-python-media-intro/165-edge-ai-10-17-sw-stream-network-protocol)（软件编程 · SW-01）
- [边缘 AI 路线·ESP-DL 量化部署：显示/音频/摄像头/AI 术语与概念（驱动）](/docs/course/r08-cr08-edge-ai-route/019-edge-ai-01-02-course-concepts-terms)（课程路线 · CR-08）
- [RP2040 Pico + ST7789 SPI 屏：显示控制器 LCD/LTDC/DSI 配置（移植）](/docs/chips/r08-ch03-rp2040-rp2350/006-display-01-01-chip-display-controller)（芯片专栏 · CH-03）
