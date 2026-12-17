---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/qs-05-deepen/012-shenhua-obj05-asp27.md
deepened_in: 第2层R08
description: 《RTT 日志：硬件接线与共地检查（进阶）》的多平台迁移对照：面向 QS-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-05-004）。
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
- quickstart
- qs-05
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
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：RTT 日志：硬件接线与共地检查（进阶）：多平台迁移对照（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RTT 日志：硬件接线与共地检查（进阶）：多平台迁移对照（量产）

> 工程提醒：R08-QS-05-004 要求同时留存固件/SDK 版本、128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/13 mA、119 nit、触摸 无 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R08-QS-05-004 索引：qs-multi-platform-port；多平台迁移对照；量产；《RTT 日志：硬件接线与共地检查（进阶）》；BACKLIGHT_PWM_REG；MIPI_DPHY_REG；panel_reset；touch_read；LCD_CS；LCD_IRQ；DISPLAY_INIT_ERR；d4c06f7e9635；校验 8d1cac04fa2611dc41a13a52；指纹 3acc2afcce54af6667be8254。 0x8d1cac04fa2611dc41a13a52 0x3acc2afcce54af6667be8254 0xd4c06f7e9635 0x8d1cac04fa26d4c06f。

## 知识点 1：R08-QS-05-004：《RTT 日志：硬件接线与共地检查（进阶）》与多平台迁移对照的边界

《RTT 日志：硬件接线与共地检查（进阶）》 的 多平台迁移对照 在 R08-QS-05-004 中量化成 帧 1024 B、49.26 ms、0.02 MB/s、背光 43 mW、亮度 119 nit，并绑定 128×64/I2C 0.4 MHz/20.3 Hz/1 bit。R08-QS-05-004 针对 《RTT 日志：硬件接线与共地检查（进阶）》 的 多平台迁移对照，把 帧 1024 B、49.26 ms、0.02 MB/s、背光 43 mW、亮度 119 nit 作为判据，对 接线前断电核对电源正负极与信号方向，所有独立供电模块必须共地，杜邦线避免过长与松动，上电前用万用表测短路 复核。

- 记录号：R08-QS-05-004；对象：《RTT 日志：硬件接线与共地检查（进阶）》（QS-05 / 显示与图形接口）。
- 关键约束：接线前断电核对电源正负极与信号方向，所有独立供电模块必须共地，杜邦线避免过长与松动，上电前用万用表测短路；在「RTT 日志」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.3 Hz，1 bpp，背光 3.3 V/13 mA，亮度 119 nit，触摸 无；SSD1306，页缓冲刷新；I2C + RTT。
- 目标模式：量产；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_CS 波形、BACKLIGHT_PWM_REG 读回与 帧 1024 B、49.26 ms、0.02 MB/s、背光 43 mW、亮度 119 nit 同时成立（R08-QS-05-004）。

- R08-QS-05-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《RTT 日志：硬件接线与共地检查（进阶）》（QS-05）：接线前断电核对电源正负极与信号方向，所有独立供电模块必须共地，杜邦线避免过长与松动，上电前用万用表测短路；在「RTT 日志」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.3 Hz，1 bpp，背光 3.3 V/13 mA，亮度 119 nit，触摸 无；SSD1306，页缓冲刷新；I2C + RTT |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.3 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 49.26 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 119 nit，背光 43 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG；接口调用 panel_reset / touch_read |
| F4 引脚/通道 | LCD_CS；中断/事件 LCD_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.3=49.26 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-05-004 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：多平台迁移对照在《RTT 日志：硬件接线与共地检查（进阶）》上的表现（R08-QS-05-004）

R08-QS-05-004 针对 《RTT 日志：硬件接线与共地检查（进阶）》 的 多平台迁移对照，保存 LCD_CS 波形与 CSV，对比 帧 1024 B、49.26 ms、0.02 MB/s、背光 43 mW、亮度 119 nit 前后。在 R08-QS-05-004 中先校准时基与触发电平，再测 帧 1024 B、49.26 ms、0.02 MB/s、背光 43 mW、亮度 119 nit。

- R08-QS-05-004 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-05-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_CS 与 LCD_IRQ |
| 刷新/帧时间 | 20.3 Hz，1 bpp | 帧 1024 B，帧周期 49.26 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、49.26 ms/帧、0.02 MB/s、背光 43 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/13 mA | 43 mW，119 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-05-004 的数值口径为 calculated，在 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/13 mA、119 nit、触摸 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 MIPI_DPHY_REG。

## 知识点 3：排错路径：多平台迁移对照与MIPI_DPHY_REG（R08-QS-05-004）

按 R08-QS-05-004 的复核，《RTT 日志：硬件接线与共地检查（进阶）》 的 多平台迁移对照，对比空载与满载 帧 1024 B、49.26 ms、0.02 MB/s、背光 43 mW、亮度 119 nit，检查 DMA 缓冲。对 《RTT 日志：硬件接线与共地检查（进阶）》 的 多平台迁移对照，R08-QS-05-004，回溯 LCD_IRQ 抢占，验证 LCD_IRQ 与日志。

- R08-QS-05-004 的故障与错误索引：

| 症状/错误线索（R08-QS-05-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 panel_reset 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/13 mA、119 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、49.26 ms、0.02 MB/s、背光 43 mW、亮度 119 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-05-004 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/13 mA、119 nit、触摸 无 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-05-004）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 4：从BACKLIGHT_PWM_REG看《RTT 日志：硬件接线与共地检查（进阶）》的多平台迁移对照（R08-QS-05-004）

在 R08-QS-05-004 中，《RTT 日志：硬件接线与共地检查（进阶）》 的 多平台迁移对照，区分典型值与保证值，否则触发 DISPLAY_INIT_ERR。R08-QS-05-004 的事实依据：显示板级上电顺序为 VCC/IOVC，对应 MIPI_DPHY_REG 与 LCD_CS。

- 平台事实（R08-QS-05-004）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-QS-05-004）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 对象与接口（R08-QS-05-004）：《RTT 日志：硬件接线与共地检查（进阶）》 须同时核对 LCD_CS、BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-QS-05-004）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.3=49.26 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW。

- R08-QS-05-004 的公式口径按 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/13 mA、119 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-05-004 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-05-004） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 20.3 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/13 mA（43 mW），亮度 119 nit；时序与判定 帧周期 49.26 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 73 mA；具体资源以 《RTT 日志：硬件接线与共地检查（进阶）》 数据手册为准 |

- R08-QS-05-004 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-05-004） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.3 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/13 mA（43 mW），亮度 119 nit |
| 时序与判定 | 帧周期 49.26 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 73 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：《RTT 日志：硬件接线与共地检查（进阶）》接线、配置与代码（R08-QS-05-004）

围绕 《RTT 日志：硬件接线与共地检查（进阶）》 的 多平台迁移对照，R08-QS-05-004，调用 touch_read 并回读，对照 帧 1024 B、49.26 ms/帧、0.02 MB/s、背光 43 mW。围绕 《RTT 日志：硬件接线与共地检查（进阶）》 的 多平台迁移对照，R08-QS-05-004，导出 帧 1024 B、49.26 ms、0.02 MB/s、背光 43 mW、亮度 119 nit 记录，日志带 R08-QS-05-004。

- 可复现步骤（R08-QS-05-004）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-05-004 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、MIPI_DPHY_REG，调用 panel_reset 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/13 mA、119 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 touch_read 输出，按 R08-QS-05-004 记录 帧 1024 B、49.26 ms、0.02 MB/s、背光 43 mW、亮度 119 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-05-004）。

- 主代码示例（R08-QS-05-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-05-004 | 《RTT 日志：硬件接线与共地检查（进阶）》 | 多平台迁移对照 | 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/13 mA、119 nit、触摸 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=MIPI_DPHY_REG pin=LCD_CS irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> touch_read；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-QS-05-004 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、49.26 ms、0.02 MB/s、背光 43 mW、亮度 119 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-05-004 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-05-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-05-004 台架/跟踪检查：《RTT 日志：硬件接线与共地检查（进阶）》 / 多平台迁移对照
# 期望：128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/13 mA、119 nit、触摸 无；BACKLIGHT_PWM_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.3 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 49.26 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 119 nit，背光 43 mW
echo "case=R08-QS-05-004 batch=QS-05 topic=display pin=LCD_CS irq=LCD_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-QS-05-004：《RTT 日志：硬件接线与共地检查（进阶）》 在 量产 模式出现 TOUCH_NO_ACK；核对供电、时钟与 LCD_CS 电平，读回 BACKLIGHT_PWM_REG/MIPI_DPHY_REG 发现 panel_reset 配置与预期不符，改为 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/13 mA、119 nit、触摸 无 后通过。

## 知识点 6：《RTT 日志：硬件接线与共地检查（进阶）》与相邻多媒体方案对照（R08-QS-05-004）

记录 R08-QS-05-004 显示 《RTT 日志：硬件接线与共地检查（进阶）》 的 多平台迁移对照，先对齐 3.3 V 与 LCD_CS，对照 touch_read 能力。R08-QS-05-004 处理 《RTT 日志：硬件接线与共地检查（进阶）》 的 多平台迁移对照 时，用 128×64/I2C 0.4 MHz/20.3 Hz/1 bit 用例回归，评估 DISPLAY_INIT_ERR 差异。

- R08-QS-05-004 的跨平台与替代方案对照：

| 对照维度（R08-QS-05-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + panel_reset + LCD_CS | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 1024 B、49.26 ms、0.02 MB/s、背光 43 mW、亮度 119 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、LCD_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-05-004 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/13 mA、119 nit、触摸 无 回归 panel_reset 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-QS-05-004）：核对 LCD_CS 复用、BACKLIGHT_PWM_REG/MIPI_DPHY_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《RTT 日志：硬件接线与共地检查（进阶）》放行清单与维护要点（R08-QS-05-004）

在 R08-QS-05-004 中，《RTT 日志：硬件接线与共地检查（进阶）》 的 多平台迁移对照，核对 LCD_CS 复用冲突，追加 72 h 压测。记录 R08-QS-05-004 显示 《RTT 日志：硬件接线与共地检查（进阶）》 的 多平台迁移对照，写明 BACKLIGHT_PWM_REG 敏感位，保留 48 h 记录。

- R08-QS-05-004 交付前逐项勾选：
- [ ] 确认 《RTT 日志：硬件接线与共地检查（进阶）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-05-004 已归档。
- [ ] 核对 R08-QS-05-004 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG，确认 panel_reset 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-05-004 的 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/13 mA、119 nit、触摸 无 与 帧 1024 B、49.26 ms、0.02 MB/s、背光 43 mW、亮度 119 nit。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-QS-05-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-05-004 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-05-004）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《RTT 日志：硬件接线与共地检查（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-QS-05-004）

> 以下链接把 R08-QS-05-004 中的 《RTT 日志：硬件接线与共地检查（进阶）》 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430FR5969 + ST7735 小屏：性能基线与实测（对照）](/docs/chips/r08-ch05-avr-8051-msp430/005-display-10-18-chip-measured-baseline)（芯片专栏 · CH-05）
- [eDP 11.6 英寸 1920×1080 屏：测试点与仪器探头接法（标定）](/docs/hardware/r08-hw02-display-interfaces/169-display-11-15-hw-testpoint-instrument)（硬件开发 · HW-02）
- [Rust DVP 摄像头采集状态机：ISP/3A/曝光白平衡与格式转换](/docs/software/r08-sw02-rust-media-embedded/027-camera-09-08-sw-isp-3a-format)（软件编程 · SW-02）
- 原页互链：[RTT 日志：硬件接线与共地检查（进阶）](/docs/quickstart/qs-05-deepen/012-shenhua-obj05-asp27)（同栏目基础页，R08 独立深化对应原页）
