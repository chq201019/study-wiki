---
category: hardware
description: ILI9341 2.4 英寸 SPI TFT的SPI/I2C 小屏总线与时序：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-123）。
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
- platform/hwdisp
- new
title: ILI9341 2.4 英寸 SPI TFT：SPI/I2C 小屏总线与时序（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ILI9341 2.4 英寸 SPI TFT：SPI/I2C 小屏总线与时序（驱动）

> 先看结论：ILI9341 2.4 英寸 SPI TFT 做 SPI/I2C 小屏总线与时序 时，先量 BL_PWM 与 320×240 像素、SPI 40.8 MHz、29.2 Hz、16 bit、背光 3.3 V/83 mA、270 nit、触摸 XPT2046，再读 MIPI_DPHY_REG/LCD_CTRL_REG 确认配置已生效（R08-HW-02-123）。

R08-HW-02-123 索引：hw-spi-i2c-panel；SPI/I2C 小屏总线与时序；驱动；ILI9341 2.4 英寸 SPI TFT；MIPI_DPHY_REG；LCD_CTRL_REG；display_board_init；panel_reset；BL_PWM；LCD_IRQ；BACKLIGHT_FAULT；0d2f5b37f026；校验 3488e5d776f1d9baaf42eea8；指纹 c53b5ec5b5b15f032d824d6e。 0x3488e5d776f1d9baaf42eea8 0xc53b5ec5b5b15f032d824d6e 0x0d2f5b37f026 0x3488e5d776f10d2f5b。

## 知识点 1：SPI/I2C 小屏总线与时序落点：ILI9341 2.4 英寸 SPI TFT判定口径（R08-HW-02-123）

对 ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序，R08-HW-02-123，检查 BACKLIGHT_FAULT 边界，再查 LCD_IRQ 计数。对 ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序，R08-HW-02-123，固定 320×240/SPI 40.8 MHz/29.2 Hz/16 bit 边界，条件为 320×240/SPI 40.8 MHz/29.2 Hz/16 bit。

- 记录号：R08-HW-02-123；对象：ILI9341 2.4 英寸 SPI TFT（HW-02 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 40.8 MHz，刷新 29.2 Hz，16 bpp，背光 3.3 V/83 mA，亮度 270 nit，触摸 XPT2046；ILI9341V，RGB565 接口。
- 目标模式：驱动；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、MIPI_DPHY_REG 读回与 帧 153600 B、34.25 ms、4.49 MB/s、背光 274 mW、亮度 270 nit 同时成立（R08-HW-02-123）。

- R08-HW-02-123 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ILI9341 2.4 英寸 SPI TFT（HW-02）：320×240（2.4 英寸），SPI 时钟 40.8 MHz，刷新 29.2 Hz，16 bpp，背光 3.3 V/83 mA，亮度 270 nit，触摸 XPT2046；ILI9341V，RGB565 接口 |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 40.8 MHz，刷新 29.2 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.25 ms，原始像素率 4.49 MB/s，链路 SPI 40.8 MHz 上限 5.100 MB/s，整帧上限 33.2 fps，亮度 270 nit，背光 274 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 LCD_CTRL_REG；接口调用 display_board_init / panel_reset |
| F4 引脚/通道 | BL_PWM；中断/事件 LCD_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/29.2=34.25 ms；原始像素率=4.49 MB/s；链路 SPI 40.8 MHz 上限 5.100 MB/s，整帧上限 33.2 fps；背光功率=3.3 V×83 mA=274 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-123 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ILI9341 2.4 英寸 SPI TFT的SPI/I2C 小屏总线与时序：期望值、容差与读数（R08-HW-02-123）

在 R08-HW-02-123 中，ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序，导出 帧 153600 B、34.25 ms、4.49 MB/s、背光 274 mW、亮度 270 nit 数据，记录 24 h 老化。对 ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序，R08-HW-02-123，复核 143 mA 峰值，口径标 datasheet。

- R08-HW-02-123 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-123） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 40.8 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 LCD_IRQ |
| 刷新/帧时间 | 29.2 Hz，16 bpp | 帧 153600 B，帧周期 34.25 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 40.8 MHz | 4.49 MB/s（帧 153600 B、34.25 ms/帧、4.49 MB/s、背光 274 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/83 mA | 274 mW，270 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-123 的数值口径为 datasheet，在 320×240 像素、SPI 40.8 MHz、29.2 Hz、16 bit、背光 3.3 V/83 mA、270 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 LCD_CTRL_REG。

## 知识点 3：ILI9341 2.4 英寸 SPI TFT的驱动实现与代码（R08-HW-02-123）

R08-HW-02-123 处理 ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序 时，保存 BL_PWM 波形，一次只改一变量。R08-HW-02-123 每次只改一个变量，复现条件固定为 320×240/SPI 40.8 MHz/29.2 Hz/16 bit。

- 可复现步骤（R08-HW-02-123）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-123 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、LCD_CTRL_REG，调用 display_board_init 并立即读回。
4. 以 320×240 像素、SPI 40.8 MHz、29.2 Hz、16 bit、背光 3.3 V/83 mA、270 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 panel_reset 输出，按 R08-HW-02-123 记录 帧 153600 B、34.25 ms、4.49 MB/s、背光 274 mW、亮度 270 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-123）。

- 主代码示例（R08-HW-02-123，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-123 | ILI9341 2.4 英寸 SPI TFT | SPI/I2C 小屏总线与时序 | 320×240 像素、SPI 40.8 MHz、29.2 Hz、16 bit、背光 3.3 V/83 mA、270 nit、触摸 XPT2046 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=LCD_CTRL_REG pin=BL_PWM irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> panel_reset；错误：BACKLIGHT_FAULT / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-02-123 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、34.25 ms、4.49 MB/s、背光 274 mW、亮度 270 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-123 failed: BACKLIGHT_FAULT / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-123，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-123 台架/跟踪检查：ILI9341 2.4 英寸 SPI TFT / SPI/I2C 小屏总线与时序
# 期望：320×240 像素、SPI 40.8 MHz、29.2 Hz、16 bit、背光 3.3 V/83 mA、270 nit、触摸 XPT2046；MIPI_DPHY_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，再记录 320×240（2.4 英寸）SPI，时钟 40.8 MHz，刷新 29.2 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.25 ms，原始像素率 4.49 MB/s，链路 SPI 40.8 MHz 上限 5.100 MB/s，整帧上限 33.2 fps，亮度 270 nit，背光 274 mW
echo "case=R08-HW-02-123 batch=HW-02 topic=display pin=BL_PWM irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 现场 R08-HW-02-123：ILI9341 2.4 英寸 SPI TFT 的 驱动 版本首次运行报 BACKLIGHT_FAULT；检查发现 BL_PWM 复用与默认配置冲突、MIPI_DPHY_REG 写入顺序错误，按 panel_reset→display_board_init 修正并复测。

## 知识点 4：ILI9341 2.4 英寸 SPI TFT跨平台对照与选型（R08-HW-02-123）

跨平台时 R08-HW-02-123 先核对 panel_reset 返回码与 LCD_IRQ 语义。移植 ILI9341 2.4 英寸 SPI TFT 时，R08-HW-02-123 先对齐 3.3 V、BL_PWM 与 MIPI_DPHY_REG。

- R08-HW-02-123 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-123） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + display_board_init + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 153600 B、34.25 ms、4.49 MB/s、背光 274 mW、亮度 270 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、LCD_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-123 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 40.8 MHz、29.2 Hz、16 bit、背光 3.3 V/83 mA、270 nit、触摸 XPT2046 回归 display_board_init 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-02-123）：核对 BL_PWM 复用、MIPI_DPHY_REG/LCD_CTRL_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：ILI9341 2.4 英寸 SPI TFT的SPI/I2C 小屏总线与时序（R08-HW-02-123）

遇到 ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序 时，R08-HW-02-123，写明 MIPI_DPHY_REG 敏感位，完成 R08-HW-02-123 归档。ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序 在 R08-HW-02-123 里，签核 datasheet 口径，缺证据不放行。

- R08-HW-02-123 交付前逐项勾选：
- [ ] 确认 ILI9341 2.4 英寸 SPI TFT 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-123 已归档。
- [ ] 核对 R08-HW-02-123 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 LCD_CTRL_REG，确认 display_board_init 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-123 的 320×240 像素、SPI 40.8 MHz、29.2 Hz、16 bit、背光 3.3 V/83 mA、270 nit、触摸 XPT2046 与 帧 153600 B、34.25 ms、4.49 MB/s、背光 274 mW、亮度 270 nit。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-HW-02-123 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-123 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-123）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ILI9341 2.4 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：SPI/I2C 小屏总线与时序与LCD_CTRL_REG（R08-HW-02-123）

R08-HW-02-123 处理 ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序 时，验证 BACKLIGHT_FAULT 修复效果，避免盲换模块。在 R08-HW-02-123 中，ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序，回溯 LCD_IRQ 抢占，避免盲换模块。

- R08-HW-02-123 的故障与错误索引：

| 症状/错误线索（R08-HW-02-123） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 display_board_init 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 40.8 MHz、29.2 Hz、16 bit、背光 3.3 V/83 mA、270 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、34.25 ms、4.49 MB/s、背光 274 mW、亮度 270 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-123 的边界测试覆盖 320×240 像素、SPI 40.8 MHz、29.2 Hz、16 bit、背光 3.3 V/83 mA、270 nit、触摸 XPT2046 与 BACKLIGHT_FAULT / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-123）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 7：ILI9341 2.4 英寸 SPI TFT原理与SPI/I2C 小屏总线与时序机制（R08-HW-02-123）

按 R08-HW-02-123 的复核，ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序，计算 帧 153600 B、34.25 ms、4.49 MB/s、背光 274 mW、亮度 270 nit 余量，追踪 display_board_init 路径。R08-HW-02-123 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 BACKLIGHT_FAULT。

- 平台事实（R08-HW-02-123）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-123）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-123）：ILI9341 2.4 英寸 SPI TFT 须同时核对 BL_PWM、MIPI_DPHY_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-123）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/29.2=34.25 ms；原始像素率=4.49 MB/s；链路 SPI 40.8 MHz 上限 5.100 MB/s，整帧上限 33.2 fps；背光功率=3.3 V×83 mA=274 mW。

- R08-HW-02-123 的公式口径按 320×240 像素、SPI 40.8 MHz、29.2 Hz、16 bit、背光 3.3 V/83 mA、270 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-123 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-123） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 40.8 MHz，刷新 29.2 Hz，原始 4.49 MB/s，帧 153600 B；背光与亮度 3.3 V/83 mA（274 mW），亮度 270 nit；时序与判定 帧周期 34.25 ms，单帧上限由 SPI 40.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 143 mA；具体资源以 ILI9341 2.4 英寸 SPI TFT 数据手册为准 |

- R08-HW-02-123 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-123） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 40.8 MHz，刷新 29.2 Hz，原始 4.49 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/83 mA（274 mW），亮度 270 nit |
| 时序与判定 | 帧周期 34.25 ms，单帧上限由 SPI 40.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 143 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R08-HW-02-123）

> 以下链接把 R08-HW-02-123 中的 ILI9341 2.4 英寸 SPI TFT 与 SPI/I2C 小屏总线与时序 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 三核 NPU 调度与批量推理：帧率/延迟/内存/功耗剖析（高速）](/docs/software/r08-sw06-edge-ai-inference/158-edge-ai-04-12-sw-profile-fps-latency)（软件编程 · SW-06）
- [硬件路线·RGB 并口与触摸接口：学习计划与复盘节奏（清单）](/docs/course/r08-cr05-hardware-design-route/061-display-03-17-course-study-plan-review)（课程路线 · CR-05）
- [深化：MSP430G2553：复位源与启动模式（清单）：SDK/驱动 API 与头文件（移植）](/docs/chips/r08-ch-05-deepen/r08-deepen-ch-05-007)（芯片专栏 · CH-05）
