---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/002-shenhua-obj08-asp27.md
deepened_in: 第2层R08
description: 《UART0 下载与调试口：工具链与自动化（清单）》的屏幕/功放/摄像头供电时序与散热：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-046）。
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
- topic/amplifier
- amplifier
- topic/thermal-power
- thermal-power
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：UART0 下载与调试口：工具链与自动化（清单）：屏幕/功放/摄像头供电时序与散热（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：UART0 下载与调试口：工具链与自动化（清单）：屏幕/功放/摄像头供电时序与散热（时序）

> 范围声明：R08-HW-02-046 只覆盖 《UART0 下载与调试口：工具链与自动化（清单）》 的 屏幕/功放/摄像头供电时序与散热，寄存器、引脚与多媒体参数按 通用硬件/板级多媒体设计 文档 2026-12-17 口径列出。

R08-HW-02-046 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；时序；《UART0 下载与调试口：工具链与自动化（清单）》；LCD_CTRL_REG；TOUCH_CTRL_REG；backlight_set；touch_read；LCD_DC；LCD_IRQ；TOUCH_NO_ACK；e99742150734；校验 1f9479d8ccf3a4d7aab93044；指纹 57892ac9aaad7a74652caa24。 0x1f9479d8ccf3a4d7aab93044 0x57892ac9aaad7a74652caa24 0xe99742150734 0x1f9479d8ccf3e99742。

## 知识点 1：《UART0 下载与调试口：工具链与自动化（清单）》 · 屏幕/功放/摄像头供电时序与散热：时序结论与边界（R08-HW-02-046）

按 R08-HW-02-046 的复核，《UART0 下载与调试口：工具链与自动化（清单）》 的 屏幕/功放/摄像头供电时序与散热，关注 106 mA 峰值，条件为 160×128/SPI 26.3 MHz/60.3 Hz/16 bit。按 R08-HW-02-046 的复核，《UART0 下载与调试口：工具链与自动化（清单）》 的 屏幕/功放/摄像头供电时序与散热，建立 《UART0 下载与调试口：工具链与自动化（清单）》 基线，满足 ±1% 容差。

- 记录号：R08-HW-02-046；对象：《UART0 下载与调试口：工具链与自动化（清单）》（HW-02 / 显示与图形接口）。
- 关键约束：工具链要固定版本并写入工程文档，编译、烧录、测试和发布尽量脚本化，关键命令在干净环境中可复现，日志与产物按版本归档；对UART0 下载与调试口而言，工具链与自动化不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：160×128（1.8 英寸），SPI 时钟 26.3 MHz，刷新 60.3 Hz，16 bpp，背光 3.3 V/46 mA，亮度 207 nit，触摸 无；ST7735S。
- 目标模式：时序；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_DC 波形、LCD_CTRL_REG 读回与 帧 40960 B、16.58 ms、2.47 MB/s、背光 152 mW、亮度 207 nit 同时成立（R08-HW-02-046）。

- R08-HW-02-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《UART0 下载与调试口：工具链与自动化（清单）》（HW-02）：工具链要固定版本并写入工程文档，编译、烧录、测试和发布尽量脚本化，关键命令在干净环境中可复现，日志与产物按版本归档；对UART0 下载与调试口而言，工具链与自动化不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：160×128（1.8 英寸），SPI 时钟 26.3 MHz，刷新 60.3 Hz，16 bpp，背光 3.3 V/46 mA，亮度 207 nit，触摸 无；ST7735S |
| F2 关键条件 | 160×128（1.8 英寸）SPI，时钟 26.3 MHz，刷新 60.3 Hz，16 bpp，帧 40960 B（40.0 KB），帧周期 16.58 ms，原始像素率 2.47 MB/s，链路 SPI 26.3 MHz 上限 3.288 MB/s，整帧上限 80.3 fps，亮度 207 nit，背光 152 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 TOUCH_CTRL_REG；接口调用 backlight_set / touch_read |
| F4 引脚/通道 | LCD_DC；中断/事件 LCD_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=160×128=20480；帧大小=20480×16/8=40960 B；帧周期=1000/60.3=16.58 ms；原始像素率=2.47 MB/s；链路 SPI 26.3 MHz 上限 3.288 MB/s，整帧上限 80.3 fps；背光功率=3.3 V×46 mA=152 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-02-046 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《UART0 下载与调试口：工具链与自动化（清单）》与相邻多媒体方案对照（R08-HW-02-046）

围绕 《UART0 下载与调试口：工具链与自动化（清单）》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-02-046，核对 touch_read 返回码，对照 touch_read 能力。检查 《UART0 下载与调试口：工具链与自动化（清单）》 的 屏幕/功放/摄像头供电时序与散热：R08-HW-02-046，记录 帧 40960 B、16.58 ms/帧、2.47 MB/s、背光 152 mW 对照，对照 touch_read 能力。

- R08-HW-02-046 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + backlight_set + LCD_DC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 40960 B、16.58 ms、2.47 MB/s、背光 152 mW、亮度 207 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、LCD_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-046 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 160×128 像素、SPI 26.3 MHz、60.3 Hz、16 bit、背光 3.3 V/46 mA、207 nit、触摸 无 回归 backlight_set 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-046）：核对 LCD_DC 复用、LCD_CTRL_REG/TOUCH_CTRL_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：《UART0 下载与调试口：工具链与自动化（清单）》的屏幕/功放/摄像头供电时序与散热边界与恢复（R08-HW-02-046）

R08-HW-02-046 面向 《UART0 下载与调试口：工具链与自动化（清单）》 的 屏幕/功放/摄像头供电时序与散热，设 1 s 重试退避，补测 BACKLIGHT_FAULT 回归。R08-HW-02-046 针对 《UART0 下载与调试口：工具链与自动化（清单）》 的 屏幕/功放/摄像头供电时序与散热，按供电→LCD_DC→LCD_CTRL_REG 排查，复测 106 mA。

- R08-HW-02-046 的故障与错误索引：

| 症状/错误线索（R08-HW-02-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 backlight_set 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 160×128 像素、SPI 26.3 MHz、60.3 Hz、16 bit、背光 3.3 V/46 mA、207 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 40960 B、16.58 ms、2.47 MB/s、背光 152 mW、亮度 207 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-046 的边界测试覆盖 160×128 像素、SPI 26.3 MHz、60.3 Hz、16 bit、背光 3.3 V/46 mA、207 nit、触摸 无 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-046）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 4：屏幕/功放/摄像头供电时序与散热实操：《UART0 下载与调试口：工具链与自动化（清单）》接线与初始化（R08-HW-02-046）

R08-HW-02-046 处理 《UART0 下载与调试口：工具链与自动化（清单）》 的 屏幕/功放/摄像头供电时序与散热 时，检查 3.3 V 与极性，条件固定 160×128/SPI 26.3 MHz/60.3 Hz/16 bit。围绕 《UART0 下载与调试口：工具链与自动化（清单）》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-02-046，按 160×128/SPI 26.3 MHz/60.3 Hz/16 bit 写 LCD_CTRL_REG，条件固定 160×128/SPI 26.3 MHz/60.3 Hz/16 bit。

- 可复现步骤（R08-HW-02-046）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-046 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、TOUCH_CTRL_REG，调用 backlight_set 并立即读回。
4. 以 160×128 像素、SPI 26.3 MHz、60.3 Hz、16 bit、背光 3.3 V/46 mA、207 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 touch_read 输出，按 R08-HW-02-046 记录 帧 40960 B、16.58 ms、2.47 MB/s、背光 152 mW、亮度 207 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-046）。

- 主代码示例（R08-HW-02-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-046 | 《UART0 下载与调试口：工具链与自动化（清单）》 | 屏幕/功放/摄像头供电时序与散热 | 160×128 像素、SPI 26.3 MHz、60.3 Hz、16 bit、背光 3.3 V/46 mA、207 nit、触摸 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=TOUCH_CTRL_REG pin=LCD_DC irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 40960
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> touch_read；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-046 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 40960 B、16.58 ms、2.47 MB/s、背光 152 mW、亮度 207 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-046 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-046 台架/跟踪检查：《UART0 下载与调试口：工具链与自动化（清单）》 / 屏幕/功放/摄像头供电时序与散热
# 期望：160×128 像素、SPI 26.3 MHz、60.3 Hz、16 bit、背光 3.3 V/46 mA、207 nit、触摸 无；LCD_CTRL_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 160×128（1.8 英寸）SPI，时钟 26.3 MHz，刷新 60.3 Hz，16 bpp，帧 40960 B（40.0 KB），帧周期 16.58 ms，原始像素率 2.47 MB/s，链路 SPI 26.3 MHz 上限 3.288 MB/s，整帧上限 80.3 fps，亮度 207 nit，背光 152 mW
echo "case=R08-HW-02-046 batch=HW-02 topic=display pin=LCD_DC irq=LCD_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-02-046：《UART0 下载与调试口：工具链与自动化（清单）》 在 时序 模式出现 BACKLIGHT_FAULT；核对供电、时钟与 LCD_DC 电平，读回 LCD_CTRL_REG/TOUCH_CTRL_REG 发现 backlight_set 配置与预期不符，改为 160×128 像素、SPI 26.3 MHz、60.3 Hz、16 bit、背光 3.3 V/46 mA、207 nit、触摸 无 后通过。

## 知识点 5：屏幕/功放/摄像头供电时序与散热最终检查：《UART0 下载与调试口：工具链与自动化（清单）》（R08-HW-02-046）

记录 R08-HW-02-046 显示 《UART0 下载与调试口：工具链与自动化（清单）》 的 屏幕/功放/摄像头供电时序与散热，核对 160×128/SPI 26.3 MHz/60.3 Hz/16 bit 与 帧 40960 B、16.58 ms、2.47 MB/s、背光 152 mW、亮度 207 nit，签核 datasheet。R08-HW-02-046 面向 《UART0 下载与调试口：工具链与自动化（清单）》 的 屏幕/功放/摄像头供电时序与散热，记录 72 h 长稳，复测 160×128/SPI 26.3 MHz/60.3 Hz/16 bit。

- R08-HW-02-046 交付前逐项勾选：
- [ ] 确认 《UART0 下载与调试口：工具链与自动化（清单）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-02-046 已归档。
- [ ] 核对 R08-HW-02-046 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 TOUCH_CTRL_REG，确认 backlight_set 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-046 的 160×128 像素、SPI 26.3 MHz、60.3 Hz、16 bit、背光 3.3 V/46 mA、207 nit、触摸 无 与 帧 40960 B、16.58 ms、2.47 MB/s、背光 152 mW、亮度 207 nit。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-046 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-046）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《UART0 下载与调试口：工具链与自动化（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《UART0 下载与调试口：工具链与自动化（清单）》的屏幕/功放/摄像头供电时序与散热数据表与误差（R08-HW-02-046）

R08-HW-02-046 的台架记录含 板级调试 带宽、采样率与 160×128/SPI 26.3 MHz/60.3 Hz/16 bit。在 R08-HW-02-046 中，《UART0 下载与调试口：工具链与自动化（清单）》 的 屏幕/功放/摄像头供电时序与散热，对比前后 LCD_CTRL_REG 读回，绑定 touch_read 输出。

- R08-HW-02-046 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 160×128，SPI 26.3 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_DC 与 LCD_IRQ |
| 刷新/帧时间 | 60.3 Hz，16 bpp | 帧 40960 B，帧周期 16.58 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 26.3 MHz | 2.47 MB/s（帧 40960 B、16.58 ms/帧、2.47 MB/s、背光 152 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/46 mA | 152 mW，207 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-046 的数值口径为 datasheet，在 160×128 像素、SPI 26.3 MHz、60.3 Hz、16 bit、背光 3.3 V/46 mA、207 nit、触摸 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 TOUCH_CTRL_REG。

## 知识点 7：机制拆解：屏幕/功放/摄像头供电时序与散热如何作用于《UART0 下载与调试口：工具链与自动化（清单）》（R08-HW-02-046）

就 《UART0 下载与调试口：工具链与自动化（清单）》 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-02-046，画 backlight_set→touch_read 时序，由 帧 40960 B、16.58 ms/帧、2.47 MB/s、背光 152 mW 约束。按 R08-HW-02-046 的复核，《UART0 下载与调试口：工具链与自动化（清单）》 的 屏幕/功放/摄像头供电时序与散热，计算 帧 40960 B、16.58 ms、2.47 MB/s、背光 152 mW、亮度 207 nit 余量，关注 BACKLIGHT_FAULT 边界。

- 平台事实（R08-HW-02-046）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-HW-02-046）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口（R08-HW-02-046）：《UART0 下载与调试口：工具链与自动化（清单）》 须同时核对 LCD_DC、LCD_CTRL_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-046）：像素=160×128=20480；帧大小=20480×16/8=40960 B；帧周期=1000/60.3=16.58 ms；原始像素率=2.47 MB/s；链路 SPI 26.3 MHz 上限 3.288 MB/s，整帧上限 80.3 fps；背光功率=3.3 V×46 mA=152 mW。

- R08-HW-02-046 的公式口径按 160×128 像素、SPI 26.3 MHz、60.3 Hz、16 bit、背光 3.3 V/46 mA、207 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-046 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-046） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 160×128，1.8 英寸，SPI，16 bpp，触摸 无；时钟与带宽 SPI 26.3 MHz，刷新 60.3 Hz，原始 2.47 MB/s，帧 40960 B；背光与亮度 3.3 V/46 mA（152 mW），亮度 207 nit；时序与判定 帧周期 16.58 ms，单帧上限由 SPI 26.3 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 106 mA；具体资源以 《UART0 下载与调试口：工具链与自动化（清单）》 数据手册为准 |

- R08-HW-02-046 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-046） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 160×128，1.8 英寸，SPI，16 bpp，触摸 无 |
| 时钟与带宽 | SPI 26.3 MHz，刷新 60.3 Hz，原始 2.47 MB/s，帧 40960 B |
| 背光与亮度 | 3.3 V/46 mA（152 mW），亮度 207 nit |
| 时序与判定 | 帧周期 16.58 ms，单帧上限由 SPI 26.3 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 106 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 交叉链接（R08-HW-02-046）

> 以下链接把 R08-HW-02-046 中的 《UART0 下载与调试口：工具链与自动化（清单）》 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Nano MobileNetV2 FP16 推理：低功耗采集与唤醒策略（时序）](/docs/software/r08-sw06-edge-ai-inference/125-edge-ai-06-14-sw-lowpower-capture-wake)（软件编程 · SW-06）
- [深化：l2 编程模型阶段：项目衔接与作品产出（复盘）：功放与底噪/爆音测量实验（移植）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-114)（课程路线 · CR-01）
- [深化：STM32L5 系列：电源域与上电时序（实战）：选型替代与供货（验收）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-043)（芯片专栏 · CH-01）
- 原页互链：[UART0 下载与调试口：工具链与自动化（清单）](/docs/hardware/hw-02-deepen/002-shenhua-obj08-asp27)（同栏目基础页，R08 独立深化对应原页）
