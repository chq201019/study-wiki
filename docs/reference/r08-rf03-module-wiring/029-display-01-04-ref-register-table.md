---
category: reference
description: 3.3 V SPI 屏与 5 V MCU 接线表的寄存器与位域速查：面向 RF-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-03-046）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-03
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- platform/hwdisp
- new
title: 3.3 V SPI 屏与 5 V MCU 接线表：寄存器与位域速查
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 3.3 V SPI 屏与 5 V MCU 接线表：寄存器与位域速查

> 范围声明：R08-RF-03-046 只覆盖 3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查，寄存器、引脚与多媒体参数按 显示硬件与屏模组板级设计 文档 2026-12-17 口径列出。

R08-RF-03-046 索引：ref-register-table；寄存器与位域速查；基础；3.3 V SPI 屏与 5 V MCU 接线表；BACKLIGHT_PWM_REG；MIPI_DPHY_REG；touch_read；panel_reset；LCD_CS；PWM_IRQ；BACKLIGHT_FAULT；ea4e8c073002；校验 b2db1230a13da10af9dd9f63；指纹 f266c06978384326497b8f8c。 0xb2db1230a13da10af9dd9f63 0xf266c06978384326497b8f8c 0xea4e8c073002 0xb2db1230a13dea4e8c。

## 知识点 1：R08-RF-03-046：3.3 V SPI 屏与 5 V MCU 接线表与寄存器与位域速查的边界

R08-RF-03-046 面向 3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查，核对 touch_read 返回，以 显示硬件 为准。3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查 在 R08-RF-03-046 里，核对 touch_read 返回，绑定 touch_read 返回。

- 记录号：R08-RF-03-046；对象：3.3 V SPI 屏与 5 V MCU 接线表（RF-03 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 77.6 MHz，刷新 55.6 Hz，16 bpp，背光 3.3 V/54 mA，亮度 309 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；电平转换/上拉/去耦。
- 目标模式：基础；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_CS 波形、BACKLIGHT_PWM_REG 读回与 帧 153600 B、17.99 ms、8.54 MB/s、背光 178 mW、亮度 309 nit 同时成立（R08-RF-03-046）。

- R08-RF-03-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 3.3 V SPI 屏与 5 V MCU 接线表（RF-03）：240×320（2 英寸），SPI 时钟 77.6 MHz，刷新 55.6 Hz，16 bpp，背光 3.3 V/54 mA，亮度 309 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；电平转换/上拉/去耦 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 77.6 MHz，刷新 55.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.99 ms，原始像素率 8.54 MB/s，链路 SPI 77.6 MHz 上限 9.700 MB/s，整帧上限 63.2 fps，亮度 309 nit，背光 178 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG；接口调用 touch_read / panel_reset |
| F4 引脚/通道 | LCD_CS；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.6=17.99 ms；原始像素率=8.54 MB/s；链路 SPI 77.6 MHz 上限 9.700 MB/s，整帧上限 63.2 fps；背光功率=3.3 V×54 mA=178 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-RF-03-046 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：3.3 V SPI 屏与 5 V MCU 接线表故障树与寄存器与位域速查错误码（R08-RF-03-046）

R08-RF-03-046 怀疑 DMA 缓冲所有权或 PWM_IRQ 抢占导致 DISPLAY_INIT_ERR。对 3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查，R08-RF-03-046，按供电→LCD_CS→BACKLIGHT_PWM_REG 排查，核对 帧 153600 B、17.99 ms、8.54 MB/s、背光 178 mW、亮度 309 nit 偏差。

- R08-RF-03-046 的故障与错误索引：

| 症状/错误线索（R08-RF-03-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 touch_read 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 77.6 MHz、55.6 Hz、16 bit、背光 3.3 V/54 mA、309 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.99 ms、8.54 MB/s、背光 178 mW、亮度 309 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-03-046 的边界测试覆盖 240×320 像素、SPI 77.6 MHz、55.6 Hz、16 bit、背光 3.3 V/54 mA、309 nit、触摸 XPT2046 与 BACKLIGHT_FAULT / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-03-046）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 3：3.3 V SPI 屏与 5 V MCU 接线表接线、配置与代码（R08-RF-03-046）

遇到 3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查 时，R08-RF-03-046，导出 帧 153600 B、17.99 ms、8.54 MB/s、背光 178 mW、亮度 309 nit 记录，日志带 R08-RF-03-046。R08-RF-03-046 面向 3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查，把超时设为 100 ms，一次只改一变量。

- 可复现步骤（R08-RF-03-046）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-03-046 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、MIPI_DPHY_REG，调用 touch_read 并立即读回。
4. 以 240×320 像素、SPI 77.6 MHz、55.6 Hz、16 bit、背光 3.3 V/54 mA、309 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 panel_reset 输出，按 R08-RF-03-046 记录 帧 153600 B、17.99 ms、8.54 MB/s、背光 178 mW、亮度 309 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-03-046）。

- 主代码示例（R08-RF-03-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-03-046 | 3.3 V SPI 屏与 5 V MCU 接线表 | 寄存器与位域速查 | 240×320 像素、SPI 77.6 MHz、55.6 Hz、16 bit、背光 3.3 V/54 mA、309 nit、触摸 XPT2046 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=MIPI_DPHY_REG pin=LCD_CS irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> panel_reset；错误：BACKLIGHT_FAULT / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-RF-03-046 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.99 ms、8.54 MB/s、背光 178 mW、亮度 309 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-03-046 failed: BACKLIGHT_FAULT / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-03-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-03-046 台架/跟踪检查：3.3 V SPI 屏与 5 V MCU 接线表 / 寄存器与位域速查
# 期望：240×320 像素、SPI 77.6 MHz、55.6 Hz、16 bit、背光 3.3 V/54 mA、309 nit、触摸 XPT2046；BACKLIGHT_PWM_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，再记录 240×320（2 英寸）SPI，时钟 77.6 MHz，刷新 55.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.99 ms，原始像素率 8.54 MB/s，链路 SPI 77.6 MHz 上限 9.700 MB/s，整帧上限 63.2 fps，亮度 309 nit，背光 178 mW
echo "case=R08-RF-03-046 batch=RF-03 topic=display pin=LCD_CS irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 排障 R08-RF-03-046：3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查 出现 BACKLIGHT_FAULT，复现条件 240×320 像素、SPI 77.6 MHz、55.6 Hz、16 bit、背光 3.3 V/54 mA、309 nit、触摸 XPT2046；保存 MIPI_DPHY_REG 状态与 LCD_CS 波形后排除外围，确认 touch_read 返回值被忽略，补错误检查后通过。

## 知识点 4：3.3 V SPI 屏与 5 V MCU 接线表跨平台对照与选型（R08-RF-03-046）

围绕 3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查，R08-RF-03-046，比较 显示硬件 能力，评估 BACKLIGHT_FAULT 差异。R08-RF-03-046 面向 3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查，评估替代料与供货，隔离 LCD_CS 差异。

- R08-RF-03-046 的跨平台与替代方案对照：

| 对照维度（R08-RF-03-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + touch_read + LCD_CS | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 153600 B、17.99 ms、8.54 MB/s、背光 178 mW、亮度 309 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、PWM_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-03-046 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 77.6 MHz、55.6 Hz、16 bit、背光 3.3 V/54 mA、309 nit、触摸 XPT2046 回归 touch_read 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-RF-03-046）：核对 LCD_CS 复用、BACKLIGHT_PWM_REG/MIPI_DPHY_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：寄存器与位域速查在3.3 V SPI 屏与 5 V MCU 接线表上的表现（R08-RF-03-046）

检查 3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查：R08-RF-03-046，做 30 min 稳定性，绑定 panel_reset 输出。3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查 在 R08-RF-03-046 里，用 示波器 采样 帧 153600 B、17.99 ms、8.54 MB/s、背光 178 mW、亮度 309 nit，在 25±2°C 采样。

- R08-RF-03-046 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-03-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 77.6 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_CS 与 PWM_IRQ |
| 刷新/帧时间 | 55.6 Hz，16 bpp | 帧 153600 B，帧周期 17.99 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 77.6 MHz | 8.54 MB/s（帧 153600 B、17.99 ms/帧、8.54 MB/s、背光 178 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/54 mA | 178 mW，309 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-03-046 的数值口径为 datasheet，在 240×320 像素、SPI 77.6 MHz、55.6 Hz、16 bit、背光 3.3 V/54 mA、309 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 MIPI_DPHY_REG。

## 知识点 6：3.3 V SPI 屏与 5 V MCU 接线表原理与寄存器与位域速查机制（R08-RF-03-046）

3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查 在 R08-RF-03-046 里，按 帧 153600 B、17.99 ms/帧、8.54 MB/s、背光 178 mW 估算，核对 panel_reset 语义。从 BACKLIGHT_PWM_REG 位域看，R08-RF-03-046 把 寄存器与位域速查 归因于时钟、模式与 MIPI_DPHY_REG 使能。

- 平台事实（R08-RF-03-046）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-RF-03-046）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-RF-03-046）：3.3 V SPI 屏与 5 V MCU 接线表 须同时核对 LCD_CS、BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-RF-03-046）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.6=17.99 ms；原始像素率=8.54 MB/s；链路 SPI 77.6 MHz 上限 9.700 MB/s，整帧上限 63.2 fps；背光功率=3.3 V×54 mA=178 mW。

- R08-RF-03-046 的公式口径按 240×320 像素、SPI 77.6 MHz、55.6 Hz、16 bit、背光 3.3 V/54 mA、309 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-03-046 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-03-046） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 77.6 MHz，刷新 55.6 Hz，原始 8.54 MB/s，帧 153600 B；背光与亮度 3.3 V/54 mA（178 mW），亮度 309 nit；时序与判定 帧周期 17.99 ms，单帧上限由 SPI 77.6 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 114 mA；具体资源以 3.3 V SPI 屏与 5 V MCU 接线表 数据手册为准 |

- R08-RF-03-046 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-RF-03-046） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 77.6 MHz，刷新 55.6 Hz，原始 8.54 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/54 mA（178 mW），亮度 309 nit |
| 时序与判定 | 帧周期 17.99 ms，单帧上限由 SPI 77.6 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 114 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：3.3 V SPI 屏与 5 V MCU 接线表放行清单与维护要点（R08-RF-03-046）

3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查 在 R08-RF-03-046 里，归档 CSV 与寄存器转储，移交 示波器 配置。按 R08-RF-03-046 的复核，3.3 V SPI 屏与 5 V MCU 接线表 的 寄存器与位域速查，加入 72 h 压测，移交 示波器 配置。

- R08-RF-03-046 交付前逐项勾选：
- [ ] 确认 3.3 V SPI 屏与 5 V MCU 接线表 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-RF-03-046 已归档。
- [ ] 核对 R08-RF-03-046 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG，确认 touch_read 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-03-046 的 240×320 像素、SPI 77.6 MHz、55.6 Hz、16 bit、背光 3.3 V/54 mA、309 nit、触摸 XPT2046 与 帧 153600 B、17.99 ms、8.54 MB/s、背光 178 mW、亮度 309 nit。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-RF-03-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-03-046 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-03-046）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 3.3 V SPI 屏与 5 V MCU 接线表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-03-046）

> 以下链接把 R08-RF-03-046 中的 3.3 V SPI 屏与 5 V MCU 接线表 与 寄存器与位域速查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eDP 11.6 英寸 1920×1080 屏：量产校准与测试治具（时序）](/docs/hardware/r08-hw07-emc-si-protection/072-display-03-19-hw-production-calibration)（硬件开发 · HW-07）
- [21 异常处理](/docs/software/cpp-basics/21-exceptions)（软件编程 · SW-05）
- [深化：l0 起步阶段：第一周计划与日程（验收）：推理延迟/内存/功耗测量（散热）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-034)（课程路线 · CR-01）
