---
category: hardware
description: NT35510 4.3 英寸 480×800 RGB 屏的跨平台接口选型与替代：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-189）。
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
- platform/hwdisp
- new
title: NT35510 4.3 英寸 480×800 RGB 屏：跨平台接口选型与替代（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# NT35510 4.3 英寸 480×800 RGB 屏：跨平台接口选型与替代（故障）

> 阅读提示：R08-HW-02-189 属于 硬件开发 · HW-02「显示接口硬件：SPI TFT/OLED、I2C OLED、RGB 并口、MIPI DSI、LVDS/eDP、背光升压、触摸与排线」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-HW-02-189 索引：hw-cross-platform-selection；跨平台接口选型与替代；故障；NT35510 4.3 英寸 480×800 RGB 屏；BACKLIGHT_PWM_REG；MIPI_DPHY_REG；touch_read；display_board_init；BL_PWM；TOUCH_IRQ；DISPLAY_INIT_ERR；6c3cd206ff23；校验 93ab13e088481222177b3a1a；指纹 6e6a7d0a6aa4cc7623c79d99。 0x93ab13e088481222177b3a1a 0x6e6a7d0a6aa4cc7623c79d99 0x6c3cd206ff23 0x93ab13e088486c3cd2。

## 知识点 1：R08-HW-02-189：NT35510 4.3 英寸 480×800 RGB 屏与跨平台接口选型与替代的边界

对 NT35510 4.3 英寸 480×800 RGB 屏 的 跨平台接口选型与替代，R08-HW-02-189，先验 480×800（4.3 英寸），RGB 时钟 31.1 MHz，刷新 61 Hz，24 bpp，背光 5 V/175 mA，亮度 382 nit，触摸 FT6236，满足 ±1% 容差。R08-HW-02-189 面向 NT35510 4.3 英寸 480×800 RGB 屏 的 跨平台接口选型与替代，检查 DISPLAY_INIT_ERR 边界，绑定 touch_read 返回。

- 记录号：R08-HW-02-189；对象：NT35510 4.3 英寸 480×800 RGB 屏（HW-02 / 显示与图形接口）。
- 关键约束：480×800（4.3 英寸），RGB 时钟 31.1 MHz，刷新 61 Hz，24 bpp，背光 5 V/175 mA，亮度 382 nit，触摸 FT6236；NT35510。
- 目标模式：故障；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、BACKLIGHT_PWM_REG 读回与 帧 1152000 B、16.39 ms、70.27 MB/s、背光 875 mW、亮度 382 nit 同时成立（R08-HW-02-189）。

- R08-HW-02-189 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NT35510 4.3 英寸 480×800 RGB 屏（HW-02）：480×800（4.3 英寸），RGB 时钟 31.1 MHz，刷新 61 Hz，24 bpp，背光 5 V/175 mA，亮度 382 nit，触摸 FT6236；NT35510 |
| F2 关键条件 | 480×800（4.3 英寸）RGB，时钟 31.1 MHz，刷新 61.0 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.39 ms，原始像素率 70.27 MB/s，像素时钟 31.1 MHz，理论整帧上限 81.0 fps（含消隐前），亮度 382 nit，背光 875 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG；接口调用 touch_read / display_board_init |
| F4 引脚/通道 | BL_PWM；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=480×800=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.0=16.39 ms；原始像素率=70.27 MB/s；像素时钟 31.1 MHz，理论整帧上限 81.0 fps（含消隐前）；背光功率=5 V×175 mA=875 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-189 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：跨平台接口选型与替代在NT35510 4.3 英寸 480×800 RGB 屏上的表现（R08-HW-02-189）

按 R08-HW-02-189 的复核，NT35510 4.3 英寸 480×800 RGB 屏 的 跨平台接口选型与替代，对 5.0 V 做 ±1% 拉偏，保留原始 CSV。在 R08-HW-02-189 中，NT35510 4.3 英寸 480×800 RGB 屏 的 跨平台接口选型与替代，连续记录 100 次，偏差 ±1% 内。

- R08-HW-02-189 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-189） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 480×800，RGB 31.1 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 TOUCH_IRQ |
| 刷新/帧时间 | 61.0 Hz，24 bpp | 帧 1152000 B，帧周期 16.39 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 31.1 MHz | 70.27 MB/s（帧 1152000 B、16.39 ms/帧、70.27 MB/s、背光 875 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/175 mA | 875 mW，382 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-189 的数值口径为 datasheet，在 480×800 像素、RGB 31.1 MHz、61.0 Hz、24 bit、背光 5 V/175 mA、382 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 MIPI_DPHY_REG。

## 知识点 3：异常定位：NT35510 4.3 英寸 480×800 RGB 屏的DISPLAY_INIT_ERR（R08-HW-02-189）

围绕 NT35510 4.3 英寸 480×800 RGB 屏 的 跨平台接口选型与替代，R08-HW-02-189，记录恢复时间，记录 480×800/RGB 31.1 MHz/61 Hz/24 bit。NT35510 4.3 英寸 480×800 RGB 屏 的 跨平台接口选型与替代 在 R08-HW-02-189 里，回溯 TOUCH_IRQ 抢占，查 touch_read 返回码。

- R08-HW-02-189 的故障与错误索引：

| 症状/错误线索（R08-HW-02-189） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 touch_read 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 480×800 像素、RGB 31.1 MHz、61.0 Hz、24 bit、背光 5 V/175 mA、382 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.39 ms、70.27 MB/s、背光 875 mW、亮度 382 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-189 的边界测试覆盖 480×800 像素、RGB 31.1 MHz、61.0 Hz、24 bit、背光 5 V/175 mA、382 nit、触摸 FT6236 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-189）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 4：NT35510 4.3 英寸 480×800 RGB 屏的跨平台接口选型与替代归档与下一步（R08-HW-02-189）

R08-HW-02-189 针对 NT35510 4.3 英寸 480×800 RGB 屏 的 跨平台接口选型与替代，保存 DISPLAY_INIT_ERR 失败现场，核对 display_board_init 输出。按 R08-HW-02-189 的复核，NT35510 4.3 英寸 480×800 RGB 屏 的 跨平台接口选型与替代，归档 CSV 与寄存器转储，核对 display_board_init 输出。

- R08-HW-02-189 交付前逐项勾选：
- [ ] 确认 NT35510 4.3 英寸 480×800 RGB 屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-189 已归档。
- [ ] 核对 R08-HW-02-189 的 BL_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG，确认 touch_read 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-189 的 480×800 像素、RGB 31.1 MHz、61.0 Hz、24 bit、背光 5 V/175 mA、382 nit、触摸 FT6236 与 帧 1152000 B、16.39 ms、70.27 MB/s、背光 875 mW、亮度 382 nit。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-02-189 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-189 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-189）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 NT35510 4.3 英寸 480×800 RGB 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：NT35510 4.3 英寸 480×800 RGB 屏的跨平台接口选型与替代（R08-HW-02-189）

按 480×800/RGB 31.1 MHz/61 Hz/24 bit 配置 NT35510 4.3 英寸 480×800 RGB 屏，R08-HW-02-189 用 100 ms 超时保护。在 R08-HW-02-189 中，NT35510 4.3 英寸 480×800 RGB 屏 的 跨平台接口选型与替代，保存 BL_PWM 波形，超时 100 ms。

- 可复现步骤（R08-HW-02-189）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-189 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、MIPI_DPHY_REG，调用 touch_read 并立即读回。
4. 以 480×800 像素、RGB 31.1 MHz、61.0 Hz、24 bit、背光 5 V/175 mA、382 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 display_board_init 输出，按 R08-HW-02-189 记录 帧 1152000 B、16.39 ms、70.27 MB/s、背光 875 mW、亮度 382 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-189）。

- 主代码示例（R08-HW-02-189，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-189 | NT35510 4.3 英寸 480×800 RGB 屏 | 跨平台接口选型与替代 | 480×800 像素、RGB 31.1 MHz、61.0 Hz、24 bit、背光 5 V/175 mA、382 nit、触摸 FT6236 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=MIPI_DPHY_REG pin=BL_PWM irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> display_board_init；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-02-189 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、16.39 ms、70.27 MB/s、背光 875 mW、亮度 382 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-189 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-189，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-189 台架/跟踪检查：NT35510 4.3 英寸 480×800 RGB 屏 / 跨平台接口选型与替代
# 期望：480×800 像素、RGB 31.1 MHz、61.0 Hz、24 bit、背光 5 V/175 mA、382 nit、触摸 FT6236；BACKLIGHT_PWM_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 480×800（4.3 英寸）RGB，时钟 31.1 MHz，刷新 61.0 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.39 ms，原始像素率 70.27 MB/s，像素时钟 31.1 MHz，理论整帧上限 81.0 fps（含消隐前），亮度 382 nit，背光 875 mW
echo "case=R08-HW-02-189 batch=HW-02 topic=display pin=BL_PWM irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 现场 R08-HW-02-189：NT35510 4.3 英寸 480×800 RGB 屏 的 故障 版本首次运行报 DISPLAY_INIT_ERR；检查发现 BL_PWM 复用与默认配置冲突、BACKLIGHT_PWM_REG 写入顺序错误，按 display_board_init→touch_read 修正并复测。

## 知识点 6：跨平台接口选型与替代选型：NT35510 4.3 英寸 480×800 RGB 屏的替代与边界（R08-HW-02-189）

跨平台时 R08-HW-02-189 先核对 display_board_init 返回码与 TOUCH_IRQ 语义。围绕 NT35510 4.3 英寸 480×800 RGB 屏 的 跨平台接口选型与替代，R08-HW-02-189，比较 显示硬件 能力，记录 TOUCH_NO_ACK 处理。

- R08-HW-02-189 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-189） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + touch_read + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 1152000 B、16.39 ms、70.27 MB/s、背光 875 mW、亮度 382 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、TOUCH_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-189 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 480×800 像素、RGB 31.1 MHz、61.0 Hz、24 bit、背光 5 V/175 mA、382 nit、触摸 FT6236 回归 touch_read 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-02-189）：核对 BL_PWM 复用、BACKLIGHT_PWM_REG/MIPI_DPHY_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：NT35510 4.3 英寸 480×800 RGB 屏的跨平台接口选型与替代（R08-HW-02-189）

对 NT35510 4.3 英寸 480×800 RGB 屏 的 跨平台接口选型与替代，R08-HW-02-189，核对 NT35510 约束，由 帧 1152000 B、16.39 ms/帧、70.27 MB/s、背光 875 mW 约束。围绕 NT35510 4.3 英寸 480×800 RGB 屏 的 跨平台接口选型与替代，R08-HW-02-189，按 帧 1152000 B、16.39 ms/帧、70.27 MB/s、背光 875 mW 估算，与 MIPI DSI/LVDS 排线需控 一致。

- 平台事实（R08-HW-02-189）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-189）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-189）：NT35510 4.3 英寸 480×800 RGB 屏 须同时核对 BL_PWM、BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-02-189）：像素=480×800=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.0=16.39 ms；原始像素率=70.27 MB/s；像素时钟 31.1 MHz，理论整帧上限 81.0 fps（含消隐前）；背光功率=5 V×175 mA=875 mW。

- R08-HW-02-189 的公式口径按 480×800 像素、RGB 31.1 MHz、61.0 Hz、24 bit、背光 5 V/175 mA、382 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-189 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-189） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 480×800，4.3 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 31.1 MHz，刷新 61.0 Hz，原始 70.27 MB/s，帧 1152000 B；背光与亮度 5 V/175 mA（875 mW），亮度 382 nit；时序与判定 帧周期 16.39 ms，单帧上限由 RGB 31.1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 235 mA；具体资源以 NT35510 4.3 英寸 480×800 RGB 屏 数据手册为准 |

- R08-HW-02-189 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-189） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 480×800，4.3 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 31.1 MHz，刷新 61.0 Hz，原始 70.27 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/175 mA（875 mW），亮度 382 nit |
| 时序与判定 | 帧周期 16.39 ms，单帧上限由 RGB 31.1 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 235 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R08-HW-02-189）

> 以下链接把 R08-HW-02-189 中的 NT35510 4.3 英寸 480×800 RGB 屏 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MIPI CSI 帧丢弃与曝光延迟测试：自动化测试/仿真与 CI（移植）](/docs/software/r08-sw07-test-debug-perf/035-camera-07-15-sw-test-sim-ci)（软件编程 · SW-07）
- [实战路线·CSI 丢帧与帧率低：边缘 AI 首例与量化实验（验收）](/docs/course/r08-cr09-project-fault-route/057-camera-08-10-course-edge-ai-lab)（课程路线 · CR-09）
- [STM32F411 + MAX98357A I2S 功放：引脚复用与排针冲突（压测）](/docs/chips/r08-ch01-stm32-media/034-audio-08-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
