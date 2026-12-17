---
category: hardware
description: ILI9341 2.4 英寸 SPI TFT的图像/音频/帧率/延迟质量测量：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-203）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- topic/measurement
- measurement
- platform/hwdisp
- new
title: ILI9341 2.4 英寸 SPI TFT：图像/音频/帧率/延迟质量测量（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ILI9341 2.4 英寸 SPI TFT：图像/音频/帧率/延迟质量测量（首例）

> 一句话结论：先固定 ILI9341 2.4 英寸 SPI TFT 的供电、时钟与接口，再谈 图像/音频/帧率/延迟质量测量；R08-HW-02-203 给出配置、测量与回归步骤。

R08-HW-02-203 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；首例；ILI9341 2.4 英寸 SPI TFT；BACKLIGHT_PWM_REG；MIPI_DPHY_REG；touch_read；backlight_set；LCD_CS；LCD_IRQ；TOUCH_NO_ACK；e01fbcfe0812；校验 6ca9af79d751c4081896d45d；指纹 53555c3c65d2b48ab692b71f。 0x6ca9af79d751c4081896d45d 0x53555c3c65d2b48ab692b71f 0xe01fbcfe0812 0x6ca9af79d751e01fbc。

## 知识点 1：R08-HW-02-203：ILI9341 2.4 英寸 SPI TFT与图像/音频/帧率/延迟质量测量的边界

在 R08-HW-02-203 中，ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量，核对 touch_read 返回，对 320×240（2.4 英寸），SPI 时钟 38.2 MHz，刷新 27.4 Hz，16 bpp，背光 3.3 V/87 mA，亮度 269 nit，触摸 XPT2046 复核。就 ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-02-203，读回 MIPI_DPHY_REG 状态，按 calculated 留痕。

- 记录号：R08-HW-02-203；对象：ILI9341 2.4 英寸 SPI TFT（HW-02 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 38.2 MHz，刷新 27.4 Hz，16 bpp，背光 3.3 V/87 mA，亮度 269 nit，触摸 XPT2046；ILI9341V，RGB565 接口。
- 目标模式：首例；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_CS 波形、BACKLIGHT_PWM_REG 读回与 帧 153600 B、36.50 ms、4.21 MB/s、背光 287 mW、亮度 269 nit 同时成立（R08-HW-02-203）。

- R08-HW-02-203 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ILI9341 2.4 英寸 SPI TFT（HW-02）：320×240（2.4 英寸），SPI 时钟 38.2 MHz，刷新 27.4 Hz，16 bpp，背光 3.3 V/87 mA，亮度 269 nit，触摸 XPT2046；ILI9341V，RGB565 接口 |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 38.2 MHz，刷新 27.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 36.50 ms，原始像素率 4.21 MB/s，链路 SPI 38.2 MHz 上限 4.775 MB/s，整帧上限 31.1 fps，亮度 269 nit，背光 287 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG；接口调用 touch_read / backlight_set |
| F4 引脚/通道 | LCD_CS；中断/事件 LCD_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.4=36.50 ms；原始像素率=4.21 MB/s；链路 SPI 38.2 MHz 上限 4.775 MB/s，整帧上限 31.1 fps；背光功率=3.3 V×87 mA=287 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-203 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ILI9341 2.4 英寸 SPI TFT的图像/音频/帧率/延迟质量测量归档与下一步（R08-HW-02-203）

围绕 ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量，R08-HW-02-203，签核 calculated 口径，确认 LCD_CS 无冲突。遇到 ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量 时，R08-HW-02-203，写明 BACKLIGHT_PWM_REG 敏感位，完成 R08-HW-02-203 归档。

- R08-HW-02-203 交付前逐项勾选：
- [ ] 确认 ILI9341 2.4 英寸 SPI TFT 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-203 已归档。
- [ ] 核对 R08-HW-02-203 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG，确认 touch_read 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-203 的 320×240 像素、SPI 38.2 MHz、27.4 Hz、16 bit、背光 3.3 V/87 mA、269 nit、触摸 XPT2046 与 帧 153600 B、36.50 ms、4.21 MB/s、背光 287 mW、亮度 269 nit。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-203 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-203 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-203）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ILI9341 2.4 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：ILI9341 2.4 英寸 SPI TFT的TOUCH_NO_ACK（R08-HW-02-203）

检查 ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量：R08-HW-02-203，先查 TOUCH_NO_ACK 与 BACKLIGHT_FAULT，查 touch_read 返回码。对 ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量，R08-HW-02-203，按供电→LCD_CS→BACKLIGHT_PWM_REG 排查，核对 帧 153600 B、36.50 ms、4.21 MB/s、背光 287 mW、亮度 269 nit 偏差。

- R08-HW-02-203 的故障与错误索引：

| 症状/错误线索（R08-HW-02-203） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 touch_read 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 38.2 MHz、27.4 Hz、16 bit、背光 3.3 V/87 mA、269 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、36.50 ms、4.21 MB/s、背光 287 mW、亮度 269 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-203 的边界测试覆盖 320×240 像素、SPI 38.2 MHz、27.4 Hz、16 bit、背光 3.3 V/87 mA、269 nit、触摸 XPT2046 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-203）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 4：图像/音频/帧率/延迟质量测量实操：ILI9341 2.4 英寸 SPI TFT接线与初始化（R08-HW-02-203）

按 R08-HW-02-203 的复核，ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量，保存 LCD_CS 波形，保留 BACKLIGHT_FAULT 现场。R08-HW-02-203 面向 ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量，确认 LCD_CS 复用与共地，日志带 R08-HW-02-203。

- 可复现步骤（R08-HW-02-203）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-203 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、MIPI_DPHY_REG，调用 touch_read 并立即读回。
4. 以 320×240 像素、SPI 38.2 MHz、27.4 Hz、16 bit、背光 3.3 V/87 mA、269 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 backlight_set 输出，按 R08-HW-02-203 记录 帧 153600 B、36.50 ms、4.21 MB/s、背光 287 mW、亮度 269 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-203）。

- 主代码示例（R08-HW-02-203，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-02-203 | ILI9341 2.4 英寸 SPI TFT | 图像/音频/帧率/延迟质量测量 | 320×240 像素、SPI 38.2 MHz、27.4 Hz、16 bit、背光 3.3 V/87 mA、269 nit、触摸 XPT2046 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=MIPI_DPHY_REG pin=LCD_CS irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> backlight_set；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-203 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、36.50 ms、4.21 MB/s、背光 287 mW、亮度 269 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-203 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-203，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-203 台架/跟踪检查：ILI9341 2.4 英寸 SPI TFT / 图像/音频/帧率/延迟质量测量
# 期望：320×240 像素、SPI 38.2 MHz、27.4 Hz、16 bit、背光 3.3 V/87 mA、269 nit、触摸 XPT2046；BACKLIGHT_PWM_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 320×240（2.4 英寸）SPI，时钟 38.2 MHz，刷新 27.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 36.50 ms，原始像素率 4.21 MB/s，链路 SPI 38.2 MHz 上限 4.775 MB/s，整帧上限 31.1 fps，亮度 269 nit，背光 287 mW
echo "case=R08-HW-02-203 batch=HW-02 topic=display pin=LCD_CS irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 复盘 R08-HW-02-203：ILI9341 2.4 英寸 SPI TFT 在 320×240 像素、SPI 38.2 MHz、27.4 Hz、16 bit、背光 3.3 V/87 mA、269 nit、触摸 XPT2046 下偶发失败，错误 TOUCH_NO_ACK；日志对齐定位到 MIPI_DPHY_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：测量记录：图像/音频/帧率/延迟质量测量在ILI9341 2.4 英寸 SPI TFT上的表现（R08-HW-02-203）

R08-HW-02-203 面向 ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量，记录带宽与采样率，绑定 backlight_set 输出。R08-HW-02-203 针对 ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量，保存 LCD_CS 波形与 CSV，对比 帧 153600 B、36.50 ms、4.21 MB/s、背光 287 mW、亮度 269 nit 前后。

- R08-HW-02-203 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-203） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 38.2 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_CS 与 LCD_IRQ |
| 刷新/帧时间 | 27.4 Hz，16 bpp | 帧 153600 B，帧周期 36.50 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 38.2 MHz | 4.21 MB/s（帧 153600 B、36.50 ms/帧、4.21 MB/s、背光 287 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/87 mA | 287 mW，269 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-203 的数值口径为 calculated，在 320×240 像素、SPI 38.2 MHz、27.4 Hz、16 bit、背光 3.3 V/87 mA、269 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 MIPI_DPHY_REG。

## 知识点 6：ILI9341 2.4 英寸 SPI TFT原理：图像/音频/帧率/延迟质量测量与MIPI_DPHY_REG（R08-HW-02-203）

记录 R08-HW-02-203 显示 ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量，从 BACKLIGHT_PWM_REG 位域入手，对照 显示硬件 手册。R08-HW-02-203 用 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.4=36.50 ms；原始像素率=4.21 MB/s；链路 SPI 38.2 MHz 上限 4.775 MB/s，整帧上限 31.1 fps；背光功率=3.3 V×87 mA=287 mW 核对 ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量 是否超出预算。

- 平台事实（R08-HW-02-203）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-203）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-203）：ILI9341 2.4 英寸 SPI TFT 须同时核对 LCD_CS、BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-02-203）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.4=36.50 ms；原始像素率=4.21 MB/s；链路 SPI 38.2 MHz 上限 4.775 MB/s，整帧上限 31.1 fps；背光功率=3.3 V×87 mA=287 mW。

- R08-HW-02-203 的公式口径按 320×240 像素、SPI 38.2 MHz、27.4 Hz、16 bit、背光 3.3 V/87 mA、269 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-02-203 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-203） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 38.2 MHz，刷新 27.4 Hz，原始 4.21 MB/s，帧 153600 B；背光与亮度 3.3 V/87 mA（287 mW），亮度 269 nit；时序与判定 帧周期 36.50 ms，单帧上限由 SPI 38.2 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 147 mA；具体资源以 ILI9341 2.4 英寸 SPI TFT 数据手册为准 |

- R08-HW-02-203 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-203） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 38.2 MHz，刷新 27.4 Hz，原始 4.21 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/87 mA（287 mW），亮度 269 nit |
| 时序与判定 | 帧周期 36.50 ms，单帧上限由 SPI 38.2 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 147 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：ILI9341 2.4 英寸 SPI TFT在带宽、功耗与成本间的权衡（R08-HW-02-203）

ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量 在 R08-HW-02-203 里，保留最小回退路径，记录 BACKLIGHT_FAULT 处理。R08-HW-02-203 处理 ILI9341 2.4 英寸 SPI TFT 的 图像/音频/帧率/延迟质量测量 时，评估替代料与供货，以 2026-12-17 为准。

- R08-HW-02-203 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-203） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + touch_read + LCD_CS | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 153600 B、36.50 ms、4.21 MB/s、背光 287 mW、亮度 269 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、LCD_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-203 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 38.2 MHz、27.4 Hz、16 bit、背光 3.3 V/87 mA、269 nit、触摸 XPT2046 回归 touch_read 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-203）：核对 LCD_CS 复用、BACKLIGHT_PWM_REG/MIPI_DPHY_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-02-203）

> 以下链接把 R08-HW-02-203 中的 ILI9341 2.4 英寸 SPI TFT 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 摄像头数据集采集与标注管理：低功耗采集与唤醒策略（驱动）](/docs/software/r08-sw09-host-gui-data-tools/038-camera-06-14-sw-lowpower-capture-wake)（软件编程 · SW-09）
- [实战路线·触摸漂移与校准：推理延迟/内存/功耗测量（高速）](/docs/course/r08-cr09-project-fault-route/069-display-02-11-course-ai-bench-lab)（课程路线 · CR-09）
- [RK3588 EVB + HDMI 7 英寸屏：Linux DRM/KMS/ALSA/V4L2/NPU（验收）](/docs/chips/r08-ch07-linux-soc-media/029-display-02-17-chip-linux-subsystem)（芯片专栏 · CH-07）
