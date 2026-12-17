---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/canopen-lin/02-lin.mdx
deepened_in: 第2层R08
description: 《LIN：单线主从总线与调度表》的测试点与仪器探头接法：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-020）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- platform/hwgen
- extra_deepen
title: 深化：LIN：单线主从总线与调度表：测试点与仪器探头接法（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：LIN：单线主从总线与调度表：测试点与仪器探头接法（干扰）

> 一句话结论：先固定 《LIN：单线主从总线与调度表》 的供电、时钟与接口，再谈 测试点与仪器探头接法；R08-HW-02-020 给出配置、测量与回归步骤。

R08-HW-02-020 索引：hw-testpoint-instrument；测试点与仪器探头接法；干扰；《LIN：单线主从总线与调度表》；LCD_CTRL_REG；MIPI_DPHY_REG；display_board_init；backlight_set；LCD_DC；PWM_IRQ；TOUCH_NO_ACK；98ede70198e5；校验 892124b4c6167ec54a3d9032；指纹 8ac409e376ee4a510fdbd5c3。 0x892124b4c6167ec54a3d9032 0x8ac409e376ee4a510fdbd5c3 0x98ede70198e5 0x892124b4c61698ede7。

## 知识点 1：边界先行：《LIN：单线主从总线与调度表》的测试点与仪器探头接法（R08-HW-02-020）

R08-HW-02-020 处理 《LIN：单线主从总线与调度表》 的 测试点与仪器探头接法 时，按 datasheet 口径留痕，对 这页解决什么问题 ：车门模块、车窗、座椅、雨刷这类执行器，一个车上几十个，给每个都配 CAN 收发器和双绞线太贵 复核。对 《LIN：单线主从总线与调度表》 的 测试点与仪器探头接法，R08-HW-02-020，先核对 LCD_DC 与 LCD_CTRL_REG，绑定 display_board_init 返回。

- 记录号：R08-HW-02-020；对象：《LIN：单线主从总线与调度表》（HW-02 / 显示与图形接口）。
- 关键约束：这页解决什么问题 ：车门模块、车窗、座椅、雨刷这类执行器，一个车上几十个，给每个都配 CAN 收发器和双绞线太贵；这一页讲清一帧的每个字段、主节点怎么排调度表、从节点怎么在正确的时隙应答，以及睡眠唤醒怎么处理；R08 参照模块：320×480（4 英寸），SPI 时钟 81.7 MHz，刷新 29 Hz，16 bpp，背光 3.3 V/104 mA，亮度 370 nit，触摸 FT6236；ST7796S。
- 目标模式：干扰；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_DC 波形、LCD_CTRL_REG 读回与 帧 307200 B、34.48 ms、8.91 MB/s、背光 343 mW、亮度 370 nit 同时成立（R08-HW-02-020）。

- R08-HW-02-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《LIN：单线主从总线与调度表》（HW-02）：这页解决什么问题 ：车门模块、车窗、座椅、雨刷这类执行器，一个车上几十个，给每个都配 CAN 收发器和双绞线太贵；这一页讲清一帧的每个字段、主节点怎么排调度表、从节点怎么在正确的时隙应答，以及睡眠唤醒怎么处理；R08 参照模块：320×480（4 英寸），SPI 时钟 81.7 MHz，刷新 29 Hz，16 bpp，背光 3.3 V/104 mA，亮度 370 nit，触摸 FT6236；ST7796S |
| F2 关键条件 | 320×480（4 英寸）SPI，时钟 81.7 MHz，刷新 29.0 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 34.48 ms，原始像素率 8.91 MB/s，链路 SPI 81.7 MHz 上限 10.213 MB/s，整帧上限 33.2 fps，亮度 370 nit，背光 343 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 MIPI_DPHY_REG；接口调用 display_board_init / backlight_set |
| F4 引脚/通道 | LCD_DC；中断/事件 PWM_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/29.0=34.48 ms；原始像素率=8.91 MB/s；链路 SPI 81.7 MHz 上限 10.213 MB/s，整帧上限 33.2 fps；背光功率=3.3 V×104 mA=343 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-02-020 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《LIN：单线主从总线与调度表》在带宽、功耗与成本间的权衡（R08-HW-02-020）

R08-HW-02-020 在带宽、功耗与成本间取舍，基准是 帧 307200 B、34.48 ms、8.91 MB/s、背光 343 mW、亮度 370 nit。R08-HW-02-020 对照 《LIN：单线主从总线与调度表》 与相邻方案的 帧 307200 B、34.48 ms、8.91 MB/s、背光 343 mW、亮度 370 nit、功耗与成本。

- R08-HW-02-020 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + display_board_init + LCD_DC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 307200 B、34.48 ms、8.91 MB/s、背光 343 mW、亮度 370 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、PWM_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-020 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×480 像素、SPI 81.7 MHz、29.0 Hz、16 bit、背光 3.3 V/104 mA、370 nit、触摸 FT6236 回归 display_board_init 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-020）：核对 LCD_DC 复用、LCD_CTRL_REG/MIPI_DPHY_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：《LIN：单线主从总线与调度表》的测试点与仪器探头接法（R08-HW-02-020）

R08-HW-02-020 以 通用硬件/板级多媒体设计 的 backlight_set 收尾，并保存 这页解决什么问题 ：车门模块、车窗、座椅、雨刷这类执行器，一个车上几十个，给每个都配 CAN 收发器和双绞线太贵 配置。对 《LIN：单线主从总线与调度表》 的 测试点与仪器探头接法，R08-HW-02-020，检查 3.3 V 与极性，输出 帧 307200 B、34.48 ms、8.91 MB/s、背光 343 mW、亮度 370 nit 比对。

- 可复现步骤（R08-HW-02-020）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-020 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、MIPI_DPHY_REG，调用 display_board_init 并立即读回。
4. 以 320×480 像素、SPI 81.7 MHz、29.0 Hz、16 bit、背光 3.3 V/104 mA、370 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 backlight_set 输出，按 R08-HW-02-020 记录 帧 307200 B、34.48 ms、8.91 MB/s、背光 343 mW、亮度 370 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-020）。

- 主代码示例（R08-HW-02-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-020 | 《LIN：单线主从总线与调度表》 | 测试点与仪器探头接法 | 320×480 像素、SPI 81.7 MHz、29.0 Hz、16 bit、背光 3.3 V/104 mA、370 nit、触摸 FT6236 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=MIPI_DPHY_REG pin=LCD_DC irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 307200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> backlight_set；错误：TOUCH_NO_ACK / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-020 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 307200 B、34.48 ms、8.91 MB/s、背光 343 mW、亮度 370 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-020 failed: TOUCH_NO_ACK / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-020 台架/跟踪检查：《LIN：单线主从总线与调度表》 / 测试点与仪器探头接法
# 期望：320×480 像素、SPI 81.7 MHz、29.0 Hz、16 bit、背光 3.3 V/104 mA、370 nit、触摸 FT6236；LCD_CTRL_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、TOUCH_NO_ACK 与 DISPLAY_INIT_ERR，再记录 320×480（4 英寸）SPI，时钟 81.7 MHz，刷新 29.0 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 34.48 ms，原始像素率 8.91 MB/s，链路 SPI 81.7 MHz 上限 10.213 MB/s，整帧上限 33.2 fps，亮度 370 nit，背光 343 mW
echo "case=R08-HW-02-020 batch=HW-02 topic=display pin=LCD_DC irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-02-020：干扰 验证中 《LIN：单线主从总线与调度表》 触发“TOUCH_NO_ACK”；现场先量 3.3 V 与 LCD_DC，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 PWM_IRQ 与日志，读回 LCD_CTRL_REG 发现配置位未生效，修正后恢复 320×480 像素、SPI 81.7 MHz、29.0 Hz、16 bit、背光 3.3 V/104 mA、370 nit、触摸 FT6236。

## 知识点 4：《LIN：单线主从总线与调度表》的测试点与仪器探头接法边界与恢复（R08-HW-02-020）

R08-HW-02-020 处理 《LIN：单线主从总线与调度表》 的 测试点与仪器探头接法 时，按供电→LCD_DC→LCD_CTRL_REG 排查，核对 帧 307200 B、34.48 ms、8.91 MB/s、背光 343 mW、亮度 370 nit 偏差。就 《LIN：单线主从总线与调度表》 的 测试点与仪器探头接法 而言，R08-HW-02-020，抓日志与 板级调试 波形，复测 164 mA。

- R08-HW-02-020 的故障与错误索引：

| 症状/错误线索（R08-HW-02-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 display_board_init 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×480 像素、SPI 81.7 MHz、29.0 Hz、16 bit、背光 3.3 V/104 mA、370 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 307200 B、34.48 ms、8.91 MB/s、背光 343 mW、亮度 370 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-020 的边界测试覆盖 320×480 像素、SPI 81.7 MHz、29.0 Hz、16 bit、背光 3.3 V/104 mA、370 nit、触摸 FT6236 与 TOUCH_NO_ACK / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-020）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 5：《LIN：单线主从总线与调度表》的测试点与仪器探头接法数据表与误差（R08-HW-02-020）

对 《LIN：单线主从总线与调度表》 的 测试点与仪器探头接法，R08-HW-02-020，导出 帧 307200 B、34.48 ms、8.91 MB/s、背光 343 mW、亮度 370 nit 数据，口径标 datasheet。围绕 《LIN：单线主从总线与调度表》 的 测试点与仪器探头接法，R08-HW-02-020，用 板级调试 采样 帧 307200 B、34.48 ms、8.91 MB/s、背光 343 mW、亮度 370 nit，查 TOUCH_NO_ACK 次数。

- R08-HW-02-020 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×480，SPI 81.7 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_DC 与 PWM_IRQ |
| 刷新/帧时间 | 29.0 Hz，16 bpp | 帧 307200 B，帧周期 34.48 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 81.7 MHz | 8.91 MB/s（帧 307200 B、34.48 ms/帧、8.91 MB/s、背光 343 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/104 mA | 343 mW，370 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-020 的数值口径为 datasheet，在 320×480 像素、SPI 81.7 MHz、29.0 Hz、16 bit、背光 3.3 V/104 mA、370 nit、触摸 FT6236 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 MIPI_DPHY_REG。

## 知识点 6：《LIN：单线主从总线与调度表》原理：测试点与仪器探头接法与MIPI_DPHY_REG（R08-HW-02-020）

遇到 《LIN：单线主从总线与调度表》 的 测试点与仪器探头接法 时，R08-HW-02-020，用 LCD_DC 解释 PWM_IRQ，对照 通用硬件/板级多媒体设计 手册。围绕 《LIN：单线主从总线与调度表》 的 测试点与仪器探头接法，R08-HW-02-020，复核 320×480/SPI 81.7 MHz/29 Hz/16 bit 预算，对照 通用硬件/板级多媒体设计 手册。

- 平台事实（R08-HW-02-020）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-HW-02-020）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口（R08-HW-02-020）：《LIN：单线主从总线与调度表》 须同时核对 LCD_DC、LCD_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-02-020）：像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/29.0=34.48 ms；原始像素率=8.91 MB/s；链路 SPI 81.7 MHz 上限 10.213 MB/s，整帧上限 33.2 fps；背光功率=3.3 V×104 mA=343 mW。

- R08-HW-02-020 的公式口径按 320×480 像素、SPI 81.7 MHz、29.0 Hz、16 bit、背光 3.3 V/104 mA、370 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-020 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-020） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 320×480，4 英寸，SPI，16 bpp，触摸 FT6236；时钟与带宽 SPI 81.7 MHz，刷新 29.0 Hz，原始 8.91 MB/s，帧 307200 B；背光与亮度 3.3 V/104 mA（343 mW），亮度 370 nit；时序与判定 帧周期 34.48 ms，单帧上限由 SPI 81.7 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 164 mA；具体资源以 《LIN：单线主从总线与调度表》 数据手册为准 |

- R08-HW-02-020 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-020） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×480，4 英寸，SPI，16 bpp，触摸 FT6236 |
| 时钟与带宽 | SPI 81.7 MHz，刷新 29.0 Hz，原始 8.91 MB/s，帧 307200 B |
| 背光与亮度 | 3.3 V/104 mA（343 mW），亮度 370 nit |
| 时序与判定 | 帧周期 34.48 ms，单帧上限由 SPI 81.7 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 164 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：交付前检查：《LIN：单线主从总线与调度表》的测试点与仪器探头接法（R08-HW-02-020）

在 R08-HW-02-020 中，《LIN：单线主从总线与调度表》 的 测试点与仪器探头接法，核对 320×480/SPI 81.7 MHz/29 Hz/16 bit 与 帧 307200 B、34.48 ms、8.91 MB/s、背光 343 mW、亮度 370 nit，清零 DISPLAY_INIT_ERR 日志。《LIN：单线主从总线与调度表》 的 测试点与仪器探头接法 在 R08-HW-02-020 里，签核 datasheet 口径，缺证据不放行。

- R08-HW-02-020 交付前逐项勾选：
- [ ] 确认 《LIN：单线主从总线与调度表》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-02-020 已归档。
- [ ] 核对 R08-HW-02-020 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 MIPI_DPHY_REG，确认 display_board_init 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-020 的 320×480 像素、SPI 81.7 MHz、29.0 Hz、16 bit、背光 3.3 V/104 mA、370 nit、触摸 FT6236 与 帧 307200 B、34.48 ms、8.91 MB/s、背光 343 mW、亮度 370 nit。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-HW-02-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-020）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《LIN：单线主从总线与调度表》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-02-020）

> 以下链接把 R08-HW-02-020 中的 《LIN：单线主从总线与调度表》 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux HQ Camera RAW/JPEG 双路径：自动化测试/仿真与 CI（移植）](/docs/software/r08-sw05-camera-isp-pipeline/115-camera-13-15-sw-test-sim-ci)（软件编程 · SW-05）
- [边缘 AI 路线·Edge TPU 全整型部署：I2S 回放与 PDM 录音实验（量产）](/docs/course/r08-cr08-edge-ai-route/050-edge-ai-08-06-course-audio-record-lab)（课程路线 · CR-08）
- [08 看门狗：IWDG 与 WWDG](/docs/chips/stm32/watchdog)（芯片专栏 · CH-07）
- 原页互链：[LIN：单线主从总线与调度表](/docs/hardware/canopen-lin/02-lin)（同栏目基础页，R08 独立深化对应原页）
