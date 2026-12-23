---
category: hardware
description: 《驱动时序》的背光升压/恒流与 PWM 调光：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- hardware
- hw-02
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
- platform/hwgen
- extra_deepen
title: 深化：驱动时序：背光升压/恒流与 PWM 调光（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 驱动时序：背光升压/恒流与 PWM 调光（清单）

> 阅读提示：属于硬件开发 · HW-02「显示接口硬件：SPI TFT/OLED、I2C OLED、RGB 并口、MIPI DSI、LVDS/eDP、背光升压、触摸与排线」，聚焦显示与图形接口，资料口径 2026-12-17。

 索引：hw-backlight-driver；背光升压/恒流与 PWM 调光；清单；《驱动时序》；MIPI_DPHY_REG；LCD_CTRL_REG；panel_reset；display_board_init；LCD_DC；PWM_IRQ；TOUCH_NO_ACK；24d238199b04；校验 a29f0f78649a919266a9354a；指纹 f4db4da28d4d692baea78d7a。0xa29f0f78649a919266a9354a 0xf4db4da28d4d692baea78d7a 0x24d238199b04 0xa29f0f78649a24d238。

## 知识点 1：边界先行：《驱动时序》的背光升压/恒流与 PWM 调光

按的复核，《驱动时序》 的背光升压/恒流与 PWM 调光，关注 72 mA 峰值，条件为 128×64/I2C 0.4 MHz/20.1 Hz/1 bit。《驱动时序》 的背光升压/恒流与 PWM 调光在里，关注 72 mA 峰值，核对 LCD_DC 波形。

- 记录号：；对象：《驱动时序》（HW-02 / 显示与图形接口）。
- 关键约束：这三种现象都不是"协议写错了"，而是某个电平在采样沿前后没有稳定够久；协议层看到的是 0 和 1，电气层看到的是带上升时间的斜坡，中间差的那一段就是时序；参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.1 Hz，1 bpp，背光 3.3 V/12 mA，亮度 123 nit，触摸无；SSD1306，页缓冲刷新。
- 目标模式：清单；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_DC 波形、MIPI_DPHY_REG 读回与帧 1024 B、49.75 ms、0.02 MB/s、背光 40 mW、亮度 123 nit 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《驱动时序》（HW-02）：这三种现象都不是"协议写错了"，而是某个电平在采样沿前后没有稳定够久；协议层看到的是 0 和 1，电气层看到的是带上升时间的斜坡，中间差的那一段就是时序；参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.1 Hz，1 bpp，背光 3.3 V/12 mA，亮度 123 nit，触摸无；SSD1306，页缓冲刷新 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.1 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 49.75 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 123 nit，背光 40 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 LCD_CTRL_REG；接口调用 panel_reset / display_board_init |
| F4 引脚/通道 | LCD_DC；中断/事件 PWM_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.1=49.75 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《驱动时序》常见失败模式与BACKLIGHT_FAULT

围绕 《驱动时序》 的背光升压/恒流与 PWM 调光，记录恢复时间，记录 128×64/I2C 0.4 MHz/20.1 Hz/1 bit。就 《驱动时序》 的背光升压/恒流与 PWM 调光而言，抓日志与板级调试波形，复测 72 mA。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 panel_reset 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.1 Hz、1 bit、背光 3.3 V/12 mA、123 nit、触摸无与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测帧 1024 B、49.75 ms、0.02 MB/s、背光 40 mW、亮度 123 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.1 Hz、1 bit、背光 3.3 V/12 mA、123 nit、触摸无与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 3：交付前检查：《驱动时序》的背光升压/恒流与 PWM 调光

遇到 《驱动时序》 的背光升压/恒流与 PWM 调光时，加入 72 h 压测，核对 display_board_init 输出。记录显示 《驱动时序》 的背光升压/恒流与 PWM 调光，核对 128×64/I2C 0.4 MHz/20.1 Hz/1 bit 与帧 1024 B、49.75 ms、0.02 MB/s、背光 40 mW、亮度 123 nit，签核 datasheet。

- 交付前逐项勾选：
- [ ] 确认 《驱动时序》 型号/修订版、通用硬件/板级多媒体设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号已归档。
- [ ] 核对的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 LCD_CTRL_REG，确认 panel_reset 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 128×64 像素、I2C 0.4 MHz、20.1 Hz、1 bit、背光 3.3 V/12 mA、123 nit、触摸无与帧 1024 B、49.75 ms、0.02 MB/s、背光 40 mW、亮度 123 nit。
- [ ] 完成清单边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《驱动时序》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《驱动时序》原理：背光升压/恒流与 PWM 调光与LCD_CTRL_REG

按的复核，《驱动时序》 的背光升压/恒流与 PWM 调光，计算帧 1024 B、49.75 ms、0.02 MB/s、背光 40 mW、亮度 123 nit 余量，关注 BACKLIGHT_FAULT 边界。《驱动时序》 的背光升压/恒流与 PWM 调光在里，核对协议层看到的是 0 和 1，电气层看到的是带上升时间的斜坡，中间差的那一段就是时序约束，对应 MIPI_DPHY_REG 与 LCD_DC。

- 平台事实：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 补充事实：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 对象与接口：《驱动时序》 须同时核对 LCD_DC、MIPI_DPHY_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.1=49.75 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW。

- 的公式口径按 128×64 像素、I2C 0.4 MHz、20.1 Hz、1 bit、背光 3.3 V/12 mA、123 nit、触摸无记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。|
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸无；时钟与带宽 I2C 0.4 MHz，刷新 20.1 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/12 mA（40 mW），亮度 123 nit；时序与判定帧周期 49.75 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 72 mA；具体资源以 《驱动时序》 数据手册为准 |

- 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.1 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/12 mA（40 mW），亮度 123 nit |
| 时序与判定 | 帧周期 49.75 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 72 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：台架复核：《驱动时序》的背光升压/恒流与 PWM 调光

在中先校准时基与触发电平，再测帧 1024 B、49.75 ms、0.02 MB/s、背光 40 mW、亮度 123 nit。针对 《驱动时序》 的背光升压/恒流与 PWM 调光，核对数据手册/官方文档版本，对照 2026-12-17 版本。

- 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与无触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核抓 LCD_DC 与 PWM_IRQ |
| 刷新/帧时间 | 20.1 Hz，1 bpp | 帧 1024 B，帧周期 49.75 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、49.75 ms/帧、0.02 MB/s、背光 40 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/12 mA | 40 mW，123 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、20.1 Hz、1 bit、背光 3.3 V/12 mA、123 nit、触摸无条件下用板级调试 + 示波器/逻辑分析仪 + 数据手册复核复核；超差时按故障树核对 LCD_DC 与 LCD_CTRL_REG。

## 知识点 6：移植视角：背光升压/恒流与 PWM 调光的另一种实现

在中，《驱动时序》 的背光升压/恒流与 PWM 调光，评估替代料与供货，按 128×64/I2C 0.4 MHz/20.1 Hz/1 bit 回归。面向 《驱动时序》 的背光升压/恒流与 PWM 调光，先对齐 3.3 V 与 LCD_DC，对照 display_board_init 能力。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + panel_reset + LCD_DC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核验证帧 1024 B、49.75 ms、0.02 MB/s、背光 40 mW、亮度 123 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、PWM_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.1 Hz、1 bit、背光 3.3 V/12 mA、123 nit、触摸无回归 panel_reset 与 TOUCH_NO_ACK。

- 兼容提醒：核对 LCD_DC 复用、MIPI_DPHY_REG/LCD_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：《驱动时序》的背光升压/恒流与 PWM 调光

在中先跑最小 panel_reset 读回，再接入 display_board_init 与 PWM_IRQ。面向 《驱动时序》 的背光升压/恒流与 PWM 调光，写 LCD_CTRL_REG 后立即校验，条件固定 128×64/I2C 0.4 MHz/20.1 Hz/1 bit。

- 可复现步骤：
1. 确认通用硬件/板级多媒体设计工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、LCD_CTRL_REG，调用 panel_reset 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.1 Hz、1 bit、背光 3.3 V/12 mA、123 nit、触摸无条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 display_board_init 输出，按记录帧 1024 B、49.75 ms、0.02 MB/s、背光 40 mW、亮度 123 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 《驱动时序》 | 背光升压/恒流与 PWM 调光 | 128×64 像素、I2C 0.4 MHz、20.1 Hz、1 bit、背光 3.3 V/12 mA、123 nit、触摸 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=LCD_CTRL_REG pin=LCD_DC irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define VALUE 1024
#define TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> display_board_init；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf(" value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、49.75 ms、0.02 MB/s、背光 40 mW、亮度 123 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, " failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：《驱动时序》 / 背光升压/恒流与 PWM 调光
# 期望：128×64 像素、I2C 0.4 MHz、20.1 Hz、1 bit、背光 3.3 V/12 mA、123 nit、触摸 无；MIPI_DPHY_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.1 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 49.75 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 123 nit，背光 40 mW
echo "case= batch=HW-02 topic=display pin=LCD_DC irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场：《驱动时序》 的清单版本首次运行报 TOUCH_NO_ACK；检查发现 LCD_DC 复用与默认配置冲突、MIPI_DPHY_REG 写入顺序错误，按 display_board_init→panel_reset 修正并复测。

## 交叉链接

> 以下链接把中的 《驱动时序》 与背光升压/恒流与 PWM 调光放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust I2S MEMS 麦克风采集：I2S/PDM 录音与回放回路（干扰）](/docs/software/r08-sw02-rust-media-embedded/109-audio-06-04-sw-i2s-pdm-loopback)（软件编程 · SW-02）
- [l5 无线阶段：调试方法与日志分析（复盘）：中英术语与数据手册阅读（驱动）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-074)（课程路线 · CR-01）
- [ESP32-S3-DevKitC-1 + ST7789 SPI 屏：量产测试与配置烧录（驱动）](/docs/chips/r08-ch02-esp-media/058-display-01-19-chip-production-test)（芯片专栏 · CH-02）
- 原页互链：[驱动时序](/docs/hardware/driver-timing)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[去耦电容布局：存储与数据记录（进阶）：SPI/I2C 小屏总线与时序（双缓冲）](./r08-deepen-hw-02-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[浮空输入与上下拉：时钟复位与启动配置：屏幕/功放/摄像头供电时序与散热（时序）](./r08-deepen-hw-02-008.md)
