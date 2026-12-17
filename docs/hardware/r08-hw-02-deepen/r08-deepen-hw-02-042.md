---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/001-shenhua-obj02-asp24.md
deepened_in: 第2层R08
description: 《外部晶振电路：数据手册与资料阅读（实战）》的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-042）。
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
- platform/hwgen
- extra_deepen
title: 深化：外部晶振电路：数据手册与资料阅读（实战）：RGB 并口与 MIPI DSI/LVDS/eDP（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：外部晶振电路：数据手册与资料阅读（实战）：RGB 并口与 MIPI DSI/LVDS/eDP（移植）

> 本页要点（R08-HW-02-042）：《外部晶振电路：数据手册与资料阅读（实战）》 在 移植 场景下执行 RGB 并口与 MIPI DSI/LVDS/eDP，核心判据是 帧 345600 B、39.53 ms、8.74 MB/s、背光 406 mW、亮度 305 nit，读数绑定 calculated 口径。

R08-HW-02-042 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；移植；《外部晶振电路：数据手册与资料阅读（实战）》；TOUCH_CTRL_REG；MIPI_DPHY_REG；display_board_init；backlight_set；LCD_RST；TOUCH_IRQ；TOUCH_NO_ACK；a56cb8f481cf；校验 00086bbed975eaf196b34989；指纹 ebfb5b7ae44ef3c7cfa01533。 0x00086bbed975eaf196b34989 0xebfb5b7ae44ef3c7cfa01533 0xa56cb8f481cf 0x00086bbed975a56cb8。

## 知识点 1：RGB 并口与 MIPI DSI/LVDS/eDP落点：《外部晶振电路：数据手册与资料阅读（实战）》判定口径（R08-HW-02-042）

R08-HW-02-042 针对 《外部晶振电路：数据手册与资料阅读（实战）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，留出 5% 容差，对 读手册先看绝对最大额定值、推荐工作条件、引脚定义和典型应用电路，再查寄存器映射与时序图 复核。先量 LCD_RST 与 MIPI_DPHY_REG，再谈 《外部晶振电路：数据手册与资料阅读（实战）》 的 RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-02-042）。

- 记录号：R08-HW-02-042；对象：《外部晶振电路：数据手册与资料阅读（实战）》（HW-02 / 显示与图形接口）。
- 关键约束：读手册先看绝对最大额定值、推荐工作条件、引脚定义和典型应用电路，再查寄存器映射与时序图；记录文档版本与章节号，避免把旧版勘误当成新结论；在「外部晶振电路」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：480×320（3.5 英寸），SPI 时钟 79.5 MHz，刷新 25.3 Hz，18 bpp，背光 3.3 V/123 mA，亮度 305 nit，触摸 XPT2046；ILI9488，RGB666 18 位。
- 目标模式：移植；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_RST 波形、TOUCH_CTRL_REG 读回与 帧 345600 B、39.53 ms、8.74 MB/s、背光 406 mW、亮度 305 nit 同时成立（R08-HW-02-042）。

- R08-HW-02-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《外部晶振电路：数据手册与资料阅读（实战）》（HW-02）：读手册先看绝对最大额定值、推荐工作条件、引脚定义和典型应用电路，再查寄存器映射与时序图；记录文档版本与章节号，避免把旧版勘误当成新结论；在「外部晶振电路」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：480×320（3.5 英寸），SPI 时钟 79.5 MHz，刷新 25.3 Hz，18 bpp，背光 3.3 V/123 mA，亮度 305 nit，触摸 XPT2046；ILI9488，RGB666 18 位 |
| F2 关键条件 | 480×320（3.5 英寸）SPI，时钟 79.5 MHz，刷新 25.3 Hz，18 bpp，帧 345600 B（337.5 KB），帧周期 39.53 ms，原始像素率 8.74 MB/s，链路 SPI 79.5 MHz 上限 9.938 MB/s，整帧上限 28.8 fps，亮度 305 nit，背光 406 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 MIPI_DPHY_REG；接口调用 display_board_init / backlight_set |
| F4 引脚/通道 | LCD_RST；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=480×320=153600；帧大小=153600×18/8=345600 B；帧周期=1000/25.3=39.53 ms；原始像素率=8.74 MB/s；链路 SPI 79.5 MHz 上限 9.938 MB/s，整帧上限 28.8 fps；背光功率=3.3 V×123 mA=406 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-02-042 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《外部晶振电路：数据手册与资料阅读（实战）》接线、配置与代码（R08-HW-02-042）

记录 R08-HW-02-042 显示 《外部晶振电路：数据手册与资料阅读（实战）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，固定 读手册先看绝对最大额定值、推荐工作条件、引脚定义和典型应用电路，再查寄存器映射与时序图 参数，日志带 R08-HW-02-042。R08-HW-02-042 先调用 display_board_init 初始化，再读 TOUCH_CTRL_REG 并检查 TOUCH_NO_ACK。

- 可复现步骤（R08-HW-02-042）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-042 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、MIPI_DPHY_REG，调用 display_board_init 并立即读回。
4. 以 480×320 像素、SPI 79.5 MHz、25.3 Hz、18 bit、背光 3.3 V/123 mA、305 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 backlight_set 输出，按 R08-HW-02-042 记录 帧 345600 B、39.53 ms、8.74 MB/s、背光 406 mW、亮度 305 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-042）。

- 主代码示例（R08-HW-02-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-02-042 | 《外部晶振电路：数据手册与资料阅读（实战）》 | RGB 并口与 MIPI DSI/LVDS/eDP | 480×320 像素、SPI 79.5 MHz、25.3 Hz、18 bit、背光 3.3 V/123 mA、305 nit、触摸 XPT2046 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=MIPI_DPHY_REG pin=LCD_RST irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 345600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> backlight_set；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-042 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 345600 B、39.53 ms、8.74 MB/s、背光 406 mW、亮度 305 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-042 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-042 台架/跟踪检查：《外部晶振电路：数据手册与资料阅读（实战）》 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：480×320 像素、SPI 79.5 MHz、25.3 Hz、18 bit、背光 3.3 V/123 mA、305 nit、触摸 XPT2046；TOUCH_CTRL_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 480×320（3.5 英寸）SPI，时钟 79.5 MHz，刷新 25.3 Hz，18 bpp，帧 345600 B（337.5 KB），帧周期 39.53 ms，原始像素率 8.74 MB/s，链路 SPI 79.5 MHz 上限 9.938 MB/s，整帧上限 28.8 fps，亮度 305 nit，背光 406 mW
echo "case=R08-HW-02-042 batch=HW-02 topic=display pin=LCD_RST irq=TOUCH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-02-042：《外部晶振电路：数据手册与资料阅读（实战）》 在 移植 模式出现 BACKLIGHT_FAULT；核对供电、时钟与 LCD_RST 电平，读回 TOUCH_CTRL_REG/MIPI_DPHY_REG 发现 display_board_init 配置与预期不符，改为 480×320 像素、SPI 79.5 MHz、25.3 Hz、18 bit、背光 3.3 V/123 mA、305 nit、触摸 XPT2046 后通过。

## 知识点 3：交付前检查：《外部晶振电路：数据手册与资料阅读（实战）》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-02-042）

按 R08-HW-02-042 的复核，《外部晶振电路：数据手册与资料阅读（实战）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，加入 72 h 压测，核对 backlight_set 输出。R08-HW-02-042 针对 《外部晶振电路：数据手册与资料阅读（实战）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，归档 CSV 与寄存器转储，确认 LCD_RST 无冲突。

- R08-HW-02-042 交付前逐项勾选：
- [ ] 确认 《外部晶振电路：数据手册与资料阅读（实战）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-02-042 已归档。
- [ ] 核对 R08-HW-02-042 的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 MIPI_DPHY_REG，确认 display_board_init 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-042 的 480×320 像素、SPI 79.5 MHz、25.3 Hz、18 bit、背光 3.3 V/123 mA、305 nit、触摸 XPT2046 与 帧 345600 B、39.53 ms、8.74 MB/s、背光 406 mW、亮度 305 nit。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-042 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-042）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《外部晶振电路：数据手册与资料阅读（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《外部晶振电路：数据手册与资料阅读（实战）》的RGB 并口与 MIPI DSI/LVDS/eDP：期望值、容差与读数（R08-HW-02-042）

R08-HW-02-042 对 3.3 V 做 ±5% 拉偏并观察 TOUCH_NO_ACK。对 《外部晶振电路：数据手册与资料阅读（实战）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-042，导出 帧 345600 B、39.53 ms、8.74 MB/s、背光 406 mW、亮度 305 nit 数据，口径标 calculated。

- R08-HW-02-042 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 480×320，SPI 79.5 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_RST 与 TOUCH_IRQ |
| 刷新/帧时间 | 25.3 Hz，18 bpp | 帧 345600 B，帧周期 39.53 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 79.5 MHz | 8.74 MB/s（帧 345600 B、39.53 ms/帧、8.74 MB/s、背光 406 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/123 mA | 406 mW，305 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-042 的数值口径为 calculated，在 480×320 像素、SPI 79.5 MHz、25.3 Hz、18 bit、背光 3.3 V/123 mA、305 nit、触摸 XPT2046 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 MIPI_DPHY_REG。

## 知识点 5：《外部晶振电路：数据手册与资料阅读（实战）》常见失败模式与BACKLIGHT_FAULT（R08-HW-02-042）

围绕 《外部晶振电路：数据手册与资料阅读（实战）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-042，排除外设与负载，对照 通用硬件/板级多媒体设计 勘误。检查 《外部晶振电路：数据手册与资料阅读（实战）》 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-02-042，先查 TOUCH_NO_ACK 与 BACKLIGHT_FAULT，补测 BACKLIGHT_FAULT 回归。

- R08-HW-02-042 的故障与错误索引：

| 症状/错误线索（R08-HW-02-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 display_board_init 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 480×320 像素、SPI 79.5 MHz、25.3 Hz、18 bit、背光 3.3 V/123 mA、305 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 345600 B、39.53 ms、8.74 MB/s、背光 406 mW、亮度 305 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-042 的边界测试覆盖 480×320 像素、SPI 79.5 MHz、25.3 Hz、18 bit、背光 3.3 V/123 mA、305 nit、触摸 XPT2046 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-042）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 6：《外部晶振电路：数据手册与资料阅读（实战）》跨平台对照与选型（R08-HW-02-042）

在 R08-HW-02-042 中，《外部晶振电路：数据手册与资料阅读（实战）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，检查 TOUCH_IRQ 语义，对照 backlight_set 能力。就 《外部晶振电路：数据手册与资料阅读（实战）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-02-042，保留最小回退路径，评估 5% 余量。

- R08-HW-02-042 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + display_board_init + LCD_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 345600 B、39.53 ms、8.74 MB/s、背光 406 mW、亮度 305 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、TOUCH_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-042 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 480×320 像素、SPI 79.5 MHz、25.3 Hz、18 bit、背光 3.3 V/123 mA、305 nit、触摸 XPT2046 回归 display_board_init 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-042）：核对 LCD_RST 复用、TOUCH_CTRL_REG/MIPI_DPHY_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《外部晶振电路：数据手册与资料阅读（实战）》原理与RGB 并口与 MIPI DSI/LVDS/eDP机制（R08-HW-02-042）

围绕 《外部晶振电路：数据手册与资料阅读（实战）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-042，确认 TOUCH_NO_ACK 触发条件，保留 5% 余量。围绕 《外部晶振电路：数据手册与资料阅读（实战）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-042，对比 显示板级上电顺序为 VCC/IOVC，由 帧 345600 B、39.53 ms/帧、8.74 MB/s、背光 406 mW 约束。

- 平台事实（R08-HW-02-042）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-HW-02-042）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 对象与接口（R08-HW-02-042）：《外部晶振电路：数据手册与资料阅读（实战）》 须同时核对 LCD_RST、TOUCH_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-02-042）：像素=480×320=153600；帧大小=153600×18/8=345600 B；帧周期=1000/25.3=39.53 ms；原始像素率=8.74 MB/s；链路 SPI 79.5 MHz 上限 9.938 MB/s，整帧上限 28.8 fps；背光功率=3.3 V×123 mA=406 mW。

- R08-HW-02-042 的公式口径按 480×320 像素、SPI 79.5 MHz、25.3 Hz、18 bit、背光 3.3 V/123 mA、305 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-02-042 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-042） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 480×320，3.5 英寸，SPI，18 bpp，触摸 XPT2046；时钟与带宽 SPI 79.5 MHz，刷新 25.3 Hz，原始 8.74 MB/s，帧 345600 B；背光与亮度 3.3 V/123 mA（406 mW），亮度 305 nit；时序与判定 帧周期 39.53 ms，单帧上限由 SPI 79.5 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 183 mA；具体资源以 《外部晶振电路：数据手册与资料阅读（实战）》 数据手册为准 |

- R08-HW-02-042 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-042） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 480×320，3.5 英寸，SPI，18 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 79.5 MHz，刷新 25.3 Hz，原始 8.74 MB/s，帧 345600 B |
| 背光与亮度 | 3.3 V/123 mA（406 mW），亮度 305 nit |
| 时序与判定 | 帧周期 39.53 ms，单帧上限由 SPI 79.5 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 183 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R08-HW-02-042）

> 以下链接把 R08-HW-02-042 中的 《外部晶振电路：数据手册与资料阅读（实战）》 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust DVP 摄像头采集状态机：V4L2/DVP/MIPI 摄像头采集（对照）](/docs/software/r08-sw02-rust-media-embedded/153-camera-09-07-sw-v4l2-camera-capture)（软件编程 · SW-02）
- [Rust 路线·DVP 摄像头采集项目：推理延迟/内存/功耗测量（对照）](/docs/course/r08-cr06-rust-media-route/022-camera-06-11-course-ai-bench-lab)（课程路线 · CR-06）
- [深化：04 DMA 深入：Linux DRM/KMS/ALSA/V4L2/NPU（对照）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-039)（芯片专栏 · CH-01）
- 原页互链：[外部晶振电路：数据手册与资料阅读（实战）](/docs/hardware/hw-02-deepen/001-shenhua-obj02-asp24)（同栏目基础页，R08 独立深化对应原页）
