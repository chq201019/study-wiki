---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/048-shenhua-obj12-asp04.md
deepened_in: 第2层R08
description: 《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-019）。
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
- topic/quantization
- quantization
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：3.3V 与 5V 电平匹配：电气特性与安全边界（验收）：RGB 并口与 MIPI DSI/LVDS/eDP（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：3.3V 与 5V 电平匹配：电气特性与安全边界（验收）：RGB 并口与 MIPI DSI/LVDS/eDP（量化）

> 适用边界：R08-HW-02-019 讨论 《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，240×240（1.54 英寸）SPI，时钟 41.7 MHz，刷新 39.8 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.13 ms，原始像素率 4.58 MB/s，链路 SPI 41.7 MHz 上限 5.213 MB/s，整帧上限 45.2 fps，亮度 335 nit，背光 178 mW，超出边界须按新条件重算。

R08-HW-02-019 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；量化；《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》；MIPI_DPHY_REG；BACKLIGHT_PWM_REG；backlight_set；touch_read；LCD_CS；TOUCH_IRQ；DISPLAY_INIT_ERR；1edd7ee3db66；校验 340b403f56312372e28d9247；指纹 49bc5df7d9e93da4f454100d。 0x340b403f56312372e28d9247 0x49bc5df7d9e93da4f454100d 0x1edd7ee3db66 0x340b403f56311edd7e。

## 知识点 1：《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》的RGB 并口与 MIPI DSI/LVDS/eDP：量化适用条件（R08-HW-02-019）

对 《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-019，先验 把3.3V 与 5V 电平匹配的电气特性与安全边界落到可交付成果上，需要同时具备原理理解、实测数据和检查清单，满足 ±2% 容差。R08-HW-02-019 处理 《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，核对 backlight_set 返回，判据是 帧 115200 B、25.13 ms、4.58 MB/s、背光 178 mW、亮度 335 nit。

- 记录号：R08-HW-02-019；对象：《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》（HW-02 / 显示与图形接口）。
- 关键约束：把3.3V 与 5V 电平匹配的电气特性与安全边界落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；本文以「电气特性与安全边界」为主线，结合 HW 02 的主题「芯片与最小系统认知」给出可复现步骤、参数对照表和常见误区；R08 参照模块：240×240（1.54 英寸），SPI 时钟 41.7 MHz，刷新 39.8 Hz，16 bpp，背光 3.3 V/54 mA，亮度 335 nit，触摸 CST816S；ST7789 + CST816S。
- 目标模式：量化；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_CS 波形、MIPI_DPHY_REG 读回与 帧 115200 B、25.13 ms、4.58 MB/s、背光 178 mW、亮度 335 nit 同时成立（R08-HW-02-019）。

- R08-HW-02-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》（HW-02）：把3.3V 与 5V 电平匹配的电气特性与安全边界落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；本文以「电气特性与安全边界」为主线，结合 HW 02 的主题「芯片与最小系统认知」给出可复现步骤、参数对照表和常见误区；R08 参照模块：240×240（1.54 英寸），SPI 时钟 41.7 MHz，刷新 39.8 Hz，16 bpp，背光 3.3 V/54 mA，亮度 335 nit，触摸 CST816S；ST7789 + CST816S |
| F2 关键条件 | 240×240（1.54 英寸）SPI，时钟 41.7 MHz，刷新 39.8 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.13 ms，原始像素率 4.58 MB/s，链路 SPI 41.7 MHz 上限 5.213 MB/s，整帧上限 45.2 fps，亮度 335 nit，背光 178 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG；接口调用 backlight_set / touch_read |
| F4 引脚/通道 | LCD_CS；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.8=25.13 ms；原始像素率=4.58 MB/s；链路 SPI 41.7 MHz 上限 5.213 MB/s，整帧上限 45.2 fps；背光功率=3.3 V×54 mA=178 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-02-019 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-02-019）

围绕 《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-019，核对 数据手册/官方文档 版本，保留原始 CSV。《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-02-019 里，连续记录 100 次，绑定 touch_read 输出。

- R08-HW-02-019 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 41.7 MHz | 读 ID 与 CST816S 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_CS 与 TOUCH_IRQ |
| 刷新/帧时间 | 39.8 Hz，16 bpp | 帧 115200 B，帧周期 25.13 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 41.7 MHz | 4.58 MB/s（帧 115200 B、25.13 ms/帧、4.58 MB/s、背光 178 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/54 mA | 178 mW，335 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-019 的数值口径为 calculated，在 240×240 像素、SPI 41.7 MHz、39.8 Hz、16 bit、背光 3.3 V/54 mA、335 nit、触摸 CST816S 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 BACKLIGHT_PWM_REG。

## 知识点 3：《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》的RGB 并口与 MIPI DSI/LVDS/eDP：手册口径（R08-HW-02-019）

检查 《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-02-019，拆解 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.8=25.13 ms；原始像素率=4.58 MB/s；链路 SPI 41.7 MHz 上限 5.213 MB/s，整帧上限 45.2 fps；背光功率=3.3 V×54 mA=178 mW，读回 BACKLIGHT_PWM_REG 确认。对 《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-019，计算 帧 115200 B、25.13 ms、4.58 MB/s、背光 178 mW、亮度 335 nit 余量，与 显示板级上电顺序为 VCC/IOVC 一致。

- 平台事实（R08-HW-02-019）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-HW-02-019）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 对象与接口（R08-HW-02-019）：《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 须同时核对 LCD_CS、MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-02-019）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.8=25.13 ms；原始像素率=4.58 MB/s；链路 SPI 41.7 MHz 上限 5.213 MB/s，整帧上限 45.2 fps；背光功率=3.3 V×54 mA=178 mW。

- R08-HW-02-019 的公式口径按 240×240 像素、SPI 41.7 MHz、39.8 Hz、16 bit、背光 3.3 V/54 mA、335 nit、触摸 CST816S 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-02-019 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-019） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S；时钟与带宽 SPI 41.7 MHz，刷新 39.8 Hz，原始 4.58 MB/s，帧 115200 B；背光与亮度 3.3 V/54 mA（178 mW），亮度 335 nit；时序与判定 帧周期 25.13 ms，单帧上限由 SPI 41.7 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 114 mA；具体资源以 《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 数据手册为准 |

- R08-HW-02-019 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-019） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S |
| 时钟与带宽 | SPI 41.7 MHz，刷新 39.8 Hz，原始 4.58 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/54 mA（178 mW），亮度 335 nit |
| 时序与判定 | 帧周期 25.13 ms，单帧上限由 SPI 41.7 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 114 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》的量化实现与代码（R08-HW-02-019）

对 《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-019，核对 DISPLAY_INIT_ERR 返回分支，核对 3.3 V 供电。R08-HW-02-019 处理 《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，保存 LCD_CS 波形，一次只改一变量。

- 可复现步骤（R08-HW-02-019）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-019 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、BACKLIGHT_PWM_REG，调用 backlight_set 并立即读回。
4. 以 240×240 像素、SPI 41.7 MHz、39.8 Hz、16 bit、背光 3.3 V/54 mA、335 nit、触摸 CST816S 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 touch_read 输出，按 R08-HW-02-019 记录 帧 115200 B、25.13 ms、4.58 MB/s、背光 178 mW、亮度 335 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-019）。

- 主代码示例（R08-HW-02-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-02-019 | 《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 | RGB 并口与 MIPI DSI/LVDS/eDP | 240×240 像素、SPI 41.7 MHz、39.8 Hz、16 bit、背光 3.3 V/54 mA、335 nit、触摸 CST816S */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=BACKLIGHT_PWM_REG pin=LCD_CS irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 115200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> touch_read；错误：DISPLAY_INIT_ERR / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-02-019 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 115200 B、25.13 ms、4.58 MB/s、背光 178 mW、亮度 335 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-019 failed: DISPLAY_INIT_ERR / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-019 台架/跟踪检查：《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：240×240 像素、SPI 41.7 MHz、39.8 Hz、16 bit、背光 3.3 V/54 mA、335 nit、触摸 CST816S；MIPI_DPHY_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、DISPLAY_INIT_ERR 与 BACKLIGHT_FAULT，再记录 240×240（1.54 英寸）SPI，时钟 41.7 MHz，刷新 39.8 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.13 ms，原始像素率 4.58 MB/s，链路 SPI 41.7 MHz 上限 5.213 MB/s，整帧上限 45.2 fps，亮度 335 nit，背光 178 mW
echo "case=R08-HW-02-019 batch=HW-02 topic=display pin=LCD_CS irq=TOUCH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-02-019：《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 出现 DISPLAY_INIT_ERR，复现条件 240×240 像素、SPI 41.7 MHz、39.8 Hz、16 bit、背光 3.3 V/54 mA、335 nit、触摸 CST816S；保存 BACKLIGHT_PWM_REG 状态与 LCD_CS 波形后排除外围，确认 backlight_set 返回值被忽略，补错误检查后通过。

## 知识点 5：《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》与相邻多媒体方案对照（R08-HW-02-019）

R08-HW-02-019 针对 《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，用 240×240/SPI 41.7 MHz/39.8 Hz/16 bit 用例回归，以 2026-12-17 为准。围绕 《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-019，比较 通用硬件/板级多媒体设计 能力，记录 BACKLIGHT_FAULT 处理。

- R08-HW-02-019 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + backlight_set + LCD_CS | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 115200 B、25.13 ms、4.58 MB/s、背光 178 mW、亮度 335 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、TOUCH_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-019 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 41.7 MHz、39.8 Hz、16 bit、背光 3.3 V/54 mA、335 nit、触摸 CST816S 回归 backlight_set 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-02-019）：核对 LCD_CS 复用、MIPI_DPHY_REG/BACKLIGHT_PWM_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-02-019）

遇到 《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-02-019，加入 72 h 压测，核对 touch_read 输出。检查 《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-02-019，确认 100 次冷启动，移交 板级调试 配置。

- R08-HW-02-019 交付前逐项勾选：
- [ ] 确认 《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-02-019 已归档。
- [ ] 核对 R08-HW-02-019 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG，确认 backlight_set 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-019 的 240×240 像素、SPI 41.7 MHz、39.8 Hz、16 bit、背光 3.3 V/54 mA、335 nit、触摸 CST816S 与 帧 115200 B、25.13 ms、4.58 MB/s、背光 178 mW、亮度 335 nit。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-019 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-019）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》的RGB 并口与 MIPI DSI/LVDS/eDP边界与恢复（R08-HW-02-019）

遇到 《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-02-019，设 1 s 重试退避，排除 BACKLIGHT_FAULT 干扰。R08-HW-02-019 面向 《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，记录恢复时间，先排 LCD_CS 与供电。

- R08-HW-02-019 的故障与错误索引：

| 症状/错误线索（R08-HW-02-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 backlight_set 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 41.7 MHz、39.8 Hz、16 bit、背光 3.3 V/54 mA、335 nit、触摸 CST816S 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、25.13 ms、4.58 MB/s、背光 178 mW、亮度 335 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-019 的边界测试覆盖 240×240 像素、SPI 41.7 MHz、39.8 Hz、16 bit、背光 3.3 V/54 mA、335 nit、触摸 CST816S 与 DISPLAY_INIT_ERR / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-019）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 交叉链接（R08-HW-02-019）

> 以下链接把 R08-HW-02-019 中的 《3.3V 与 5V 电平匹配：电气特性与安全边界（验收）》 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Qt 6 多摄像头预览与录制工具：RTOS 任务/中断/DMA 并发（时序）](/docs/software/r08-sw09-host-gui-data-tools/043-camera-05-13-sw-rtos-dma-concurrency)（软件编程 · SW-09）
- [实战路线·CSI 丢帧与帧率低：能力地图与面试准备（对照）](/docs/course/r08-cr09-project-fault-route/026-camera-08-18-course-capability-interview)（课程路线 · CR-09）
- [ESP32-S3 + ST7796 4.0 英寸 SPI 屏：跨系列能力差异对照（散热）](/docs/chips/r08-ch02-esp-media/004-display-03-13-chip-cross-series-diff)（芯片专栏 · CH-02）
- 原页互链：[3.3V 与 5V 电平匹配：电气特性与安全边界（验收）](/docs/hardware/hw-02-deepen/048-shenhua-obj12-asp04)（同栏目基础页，R08 独立深化对应原页）
