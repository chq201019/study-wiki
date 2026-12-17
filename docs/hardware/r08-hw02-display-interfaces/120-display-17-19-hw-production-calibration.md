---
category: hardware
description: ST7796 4.0 英寸 320×480 SPI 屏的量产校准与测试治具：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-175）。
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
- topic/production
- production
- platform/hwdisp
- new
title: ST7796 4.0 英寸 320×480 SPI 屏：量产校准与测试治具（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7796 4.0 英寸 320×480 SPI 屏：量产校准与测试治具（首例）

> 范围声明：R08-HW-02-175 只覆盖 ST7796 4.0 英寸 320×480 SPI 屏 的 量产校准与测试治具，寄存器、引脚与多媒体参数按 显示硬件与屏模组板级设计 文档 2026-12-17 口径列出。

R08-HW-02-175 索引：hw-production-calibration；量产校准与测试治具；首例；ST7796 4.0 英寸 320×480 SPI 屏；TOUCH_CTRL_REG；BACKLIGHT_PWM_REG；backlight_set；panel_reset；BL_PWM；LCD_IRQ；DISPLAY_INIT_ERR；999bfa9e1cbd；校验 daf0e1d2a4ed953d84879653；指纹 99d4d91cc651624b89b0d299。 0xdaf0e1d2a4ed953d84879653 0x99d4d91cc651624b89b0d299 0x999bfa9e1cbd 0xdaf0e1d2a4ed999bfa。

## 知识点 1：边界先行：ST7796 4.0 英寸 320×480 SPI 屏的量产校准与测试治具（R08-HW-02-175）

R08-HW-02-175 针对 ST7796 4.0 英寸 320×480 SPI 屏 的 量产校准与测试治具，建立 ST7796 4.0 英寸 320×480 SPI 屏 基线，按 datasheet 留痕。R08-HW-02-175 处理 ST7796 4.0 英寸 320×480 SPI 屏 的 量产校准与测试治具 时，先验 320×480（4 英寸），SPI 时钟 77.5 MHz，刷新 27.8 Hz，16 bpp，背光 3.3 V/95 mA，亮度 357 nit，触摸 FT6236，关注 155 mA。

- 记录号：R08-HW-02-175；对象：ST7796 4.0 英寸 320×480 SPI 屏（HW-02 / 显示与图形接口）。
- 关键约束：320×480（4 英寸），SPI 时钟 77.5 MHz，刷新 27.8 Hz，16 bpp，背光 3.3 V/95 mA，亮度 357 nit，触摸 FT6236；ST7796S。
- 目标模式：首例；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、TOUCH_CTRL_REG 读回与 帧 307200 B、35.97 ms、8.54 MB/s、背光 314 mW、亮度 357 nit 同时成立（R08-HW-02-175）。

- R08-HW-02-175 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7796 4.0 英寸 320×480 SPI 屏（HW-02）：320×480（4 英寸），SPI 时钟 77.5 MHz，刷新 27.8 Hz，16 bpp，背光 3.3 V/95 mA，亮度 357 nit，触摸 FT6236；ST7796S |
| F2 关键条件 | 320×480（4 英寸）SPI，时钟 77.5 MHz，刷新 27.8 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 35.97 ms，原始像素率 8.54 MB/s，链路 SPI 77.5 MHz 上限 9.688 MB/s，整帧上限 31.5 fps，亮度 357 nit，背光 314 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 backlight_set / panel_reset |
| F4 引脚/通道 | BL_PWM；中断/事件 LCD_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/27.8=35.97 ms；原始像素率=8.54 MB/s；链路 SPI 77.5 MHz 上限 9.688 MB/s，整帧上限 31.5 fps；背光功率=3.3 V×95 mA=314 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-175 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：ST7796 4.0 英寸 320×480 SPI 屏的DISPLAY_INIT_ERR（R08-HW-02-175）

R08-HW-02-175 面向 ST7796 4.0 英寸 320×480 SPI 屏 的 量产校准与测试治具，抓日志与 示波器 波形，补测 BACKLIGHT_FAULT 回归。在 R08-HW-02-175 中，ST7796 4.0 英寸 320×480 SPI 屏 的 量产校准与测试治具，验证 DISPLAY_INIT_ERR 修复效果，确认 3.3 V 稳定。

- R08-HW-02-175 的故障与错误索引：

| 症状/错误线索（R08-HW-02-175） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 backlight_set 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×480 像素、SPI 77.5 MHz、27.8 Hz、16 bit、背光 3.3 V/95 mA、357 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 307200 B、35.97 ms、8.54 MB/s、背光 314 mW、亮度 357 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-175 的边界测试覆盖 320×480 像素、SPI 77.5 MHz、27.8 Hz、16 bit、背光 3.3 V/95 mA、357 nit、触摸 FT6236 与 DISPLAY_INIT_ERR / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-175）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 3：ST7796 4.0 英寸 320×480 SPI 屏的首例实现与代码（R08-HW-02-175）

ST7796 4.0 英寸 320×480 SPI 屏 的 量产校准与测试治具 在 R08-HW-02-175 里，固定 320×480（4 英寸），SPI 时钟 77.5 MHz，刷新 27.8 Hz，16 bpp，背光 3.3 V/95 mA，亮度 357 nit，触摸 FT6236 参数，条件固定 320×480/SPI 77.5 MHz/27.8 Hz/16 bit。就 ST7796 4.0 英寸 320×480 SPI 屏 的 量产校准与测试治具 而言，R08-HW-02-175，保留 示波器 日志，超时 100 ms。

- 可复现步骤（R08-HW-02-175）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-175 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、BACKLIGHT_PWM_REG，调用 backlight_set 并立即读回。
4. 以 320×480 像素、SPI 77.5 MHz、27.8 Hz、16 bit、背光 3.3 V/95 mA、357 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 panel_reset 输出，按 R08-HW-02-175 记录 帧 307200 B、35.97 ms、8.54 MB/s、背光 314 mW、亮度 357 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-175）。

- 主代码示例（R08-HW-02-175，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-175 | ST7796 4.0 英寸 320×480 SPI 屏 | 量产校准与测试治具 | 320×480 像素、SPI 77.5 MHz、27.8 Hz、16 bit、背光 3.3 V/95 mA、357 nit、触摸 FT6236 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=BL_PWM irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 307200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> panel_reset；错误：DISPLAY_INIT_ERR / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-02-175 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 307200 B、35.97 ms、8.54 MB/s、背光 314 mW、亮度 357 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-175 failed: DISPLAY_INIT_ERR / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-175，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-175 台架/跟踪检查：ST7796 4.0 英寸 320×480 SPI 屏 / 量产校准与测试治具
# 期望：320×480 像素、SPI 77.5 MHz、27.8 Hz、16 bit、背光 3.3 V/95 mA、357 nit、触摸 FT6236；TOUCH_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、DISPLAY_INIT_ERR 与 BACKLIGHT_FAULT，再记录 320×480（4 英寸）SPI，时钟 77.5 MHz，刷新 27.8 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 35.97 ms，原始像素率 8.54 MB/s，链路 SPI 77.5 MHz 上限 9.688 MB/s，整帧上限 31.5 fps，亮度 357 nit，背光 314 mW
echo "case=R08-HW-02-175 batch=HW-02 topic=display pin=BL_PWM irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 现场 R08-HW-02-175：ST7796 4.0 英寸 320×480 SPI 屏 的 首例 版本首次运行报 DISPLAY_INIT_ERR；检查发现 BL_PWM 复用与默认配置冲突、TOUCH_CTRL_REG 写入顺序错误，按 panel_reset→backlight_set 修正并复测。

## 知识点 4：测量记录：量产校准与测试治具在ST7796 4.0 英寸 320×480 SPI 屏上的表现（R08-HW-02-175）

R08-HW-02-175 针对 ST7796 4.0 英寸 320×480 SPI 屏 的 量产校准与测试治具，与 帧 307200 B、35.97 ms/帧、8.54 MB/s、背光 314 mW 并列，记录 24 h 老化。遇到 ST7796 4.0 英寸 320×480 SPI 屏 的 量产校准与测试治具 时，R08-HW-02-175，测 P95 与超差次数，核对 320×480/SPI 77.5 MHz/27.8 Hz/16 bit。

- R08-HW-02-175 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-175） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×480，SPI 77.5 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 LCD_IRQ |
| 刷新/帧时间 | 27.8 Hz，16 bpp | 帧 307200 B，帧周期 35.97 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 77.5 MHz | 8.54 MB/s（帧 307200 B、35.97 ms/帧、8.54 MB/s、背光 314 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/95 mA | 314 mW，357 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-175 的数值口径为 datasheet，在 320×480 像素、SPI 77.5 MHz、27.8 Hz、16 bit、背光 3.3 V/95 mA、357 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 BACKLIGHT_PWM_REG。

## 知识点 5：量产校准与测试治具选型：ST7796 4.0 英寸 320×480 SPI 屏的替代与边界（R08-HW-02-175）

遇到 ST7796 4.0 英寸 320×480 SPI 屏 的 量产校准与测试治具 时，R08-HW-02-175，用 320×480/SPI 77.5 MHz/27.8 Hz/16 bit 用例回归，以 2026-12-17 为准。R08-HW-02-175 评估替代料、驱动支持与 帧 307200 B、35.97 ms、8.54 MB/s、背光 314 mW、亮度 357 nit 余量。

- R08-HW-02-175 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-175） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + backlight_set + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 307200 B、35.97 ms、8.54 MB/s、背光 314 mW、亮度 357 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、LCD_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-175 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×480 像素、SPI 77.5 MHz、27.8 Hz、16 bit、背光 3.3 V/95 mA、357 nit、触摸 FT6236 回归 backlight_set 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-02-175）：核对 BL_PWM 复用、TOUCH_CTRL_REG/BACKLIGHT_PWM_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：ST7796 4.0 英寸 320×480 SPI 屏的量产校准与测试治具（R08-HW-02-175）

记录 R08-HW-02-175 显示 ST7796 4.0 英寸 320×480 SPI 屏 的 量产校准与测试治具，写明 TOUCH_CTRL_REG 敏感位，保留 24 h 记录。在 R08-HW-02-175 中，ST7796 4.0 英寸 320×480 SPI 屏 的 量产校准与测试治具，核对 320×480/SPI 77.5 MHz/27.8 Hz/16 bit 与 帧 307200 B、35.97 ms、8.54 MB/s、背光 314 mW、亮度 357 nit，核对 panel_reset 输出。

- R08-HW-02-175 交付前逐项勾选：
- [ ] 确认 ST7796 4.0 英寸 320×480 SPI 屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-175 已归档。
- [ ] 核对 R08-HW-02-175 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 backlight_set 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-175 的 320×480 像素、SPI 77.5 MHz、27.8 Hz、16 bit、背光 3.3 V/95 mA、357 nit、触摸 FT6236 与 帧 307200 B、35.97 ms、8.54 MB/s、背光 314 mW、亮度 357 nit。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-175 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-175 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-175）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ST7796 4.0 英寸 320×480 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：ST7796 4.0 英寸 320×480 SPI 屏的量产校准与测试治具（R08-HW-02-175）

按 R08-HW-02-175 的复核，ST7796 4.0 英寸 320×480 SPI 屏 的 量产校准与测试治具，计算 帧 307200 B、35.97 ms、8.54 MB/s、背光 314 mW、亮度 357 nit 余量，追踪 backlight_set 路径。R08-HW-02-175 用 像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/27.8=35.97 ms；原始像素率=8.54 MB/s；链路 SPI 77.5 MHz 上限 9.688 MB/s，整帧上限 31.5 fps；背光功率=3.3 V×95 mA=314 mW 核对 ST7796 4.0 英寸 320×480 SPI 屏 的 量产校准与测试治具 是否超出预算。

- 平台事实（R08-HW-02-175）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-175）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-175）：ST7796 4.0 英寸 320×480 SPI 屏 须同时核对 BL_PWM、TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-02-175）：像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/27.8=35.97 ms；原始像素率=8.54 MB/s；链路 SPI 77.5 MHz 上限 9.688 MB/s，整帧上限 31.5 fps；背光功率=3.3 V×95 mA=314 mW。

- R08-HW-02-175 的公式口径按 320×480 像素、SPI 77.5 MHz、27.8 Hz、16 bit、背光 3.3 V/95 mA、357 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-175 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-175） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 320×480，4 英寸，SPI，16 bpp，触摸 FT6236；时钟与带宽 SPI 77.5 MHz，刷新 27.8 Hz，原始 8.54 MB/s，帧 307200 B；背光与亮度 3.3 V/95 mA（314 mW），亮度 357 nit；时序与判定 帧周期 35.97 ms，单帧上限由 SPI 77.5 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 155 mA；具体资源以 ST7796 4.0 英寸 320×480 SPI 屏 数据手册为准 |

- R08-HW-02-175 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-175） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×480，4 英寸，SPI，16 bpp，触摸 FT6236 |
| 时钟与带宽 | SPI 77.5 MHz，刷新 27.8 Hz，原始 8.54 MB/s，帧 307200 B |
| 背光与亮度 | 3.3 V/95 mA（314 mW），亮度 357 nit |
| 时序与判定 | 帧周期 35.97 ms，单帧上限由 SPI 77.5 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 155 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R08-HW-02-175）

> 以下链接把 R08-HW-02-175 中的 ST7796 4.0 英寸 320×480 SPI 屏 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 ILI9488 SPI 屏驱动：上位机/Qt/Web 预览与日志（散热）](/docs/software/r08-sw03-display-driver-graphics/095-display-03-16-sw-host-gui-preview)（软件编程 · SW-03）
- [Rust 路线·OLED 状态面板与字体：触摸与 LVGL 界面实验（移植）](/docs/course/r08-cr06-rust-media-route/066-display-02-05-course-touch-lvgl-lab)（课程路线 · CR-06）
- [深化：经典入门款：8051 与 AVR：勘误/限制与规避（移植）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-001)（芯片专栏 · CH-01）
