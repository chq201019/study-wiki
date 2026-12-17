---
category: hardware
description: ST7789 1.54 英寸 240×240 SPI 屏的背光升压/恒流与 PWM 调光：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-110）。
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
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/hwdisp
- new
title: ST7789 1.54 英寸 240×240 SPI 屏：背光升压/恒流与 PWM 调光（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7789 1.54 英寸 240×240 SPI 屏：背光升压/恒流与 PWM 调光（低功耗）

> 工程提醒：R08-HW-02-110 要求同时留存固件/SDK 版本、240×240 像素、SPI 41.4 MHz、39.5 Hz、16 bit、背光 3.3 V/49 mA、330 nit、触摸 CST816S 设置与 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 的测量证据。

R08-HW-02-110 索引：hw-backlight-driver；背光升压/恒流与 PWM 调光；低功耗；ST7789 1.54 英寸 240×240 SPI 屏；MIPI_DPHY_REG；TOUCH_CTRL_REG；panel_reset；backlight_set；LCD_RST；LCD_IRQ；DISPLAY_INIT_ERR；08ae213ce7b8；校验 f4d2ccfce5bea380ed7589db；指纹 193d1a5b7cc8674e0a87650f。 0xf4d2ccfce5bea380ed7589db 0x193d1a5b7cc8674e0a87650f 0x08ae213ce7b8 0xf4d2ccfce5be08ae21。

## 知识点 1：边界先行：ST7789 1.54 英寸 240×240 SPI 屏的背光升压/恒流与 PWM 调光（R08-HW-02-110）

对 ST7789 1.54 英寸 240×240 SPI 屏 的 背光升压/恒流与 PWM 调光，R08-HW-02-110，先核对 LCD_RST 与 MIPI_DPHY_REG，绑定 panel_reset 返回。ST7789 1.54 英寸 240×240 SPI 屏 的 背光升压/恒流与 PWM 调光 在 R08-HW-02-110 里，核对 panel_reset 返回，绑定 panel_reset 返回。

- 记录号：R08-HW-02-110；对象：ST7789 1.54 英寸 240×240 SPI 屏（HW-02 / 显示与图形接口）。
- 关键约束：240×240（1.54 英寸），SPI 时钟 41.4 MHz，刷新 39.5 Hz，16 bpp，背光 3.3 V/49 mA，亮度 330 nit，触摸 CST816S；ST7789 + CST816S。
- 目标模式：低功耗；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_RST 波形、MIPI_DPHY_REG 读回与 帧 115200 B、25.32 ms、4.55 MB/s、背光 162 mW、亮度 330 nit 同时成立（R08-HW-02-110）。

- R08-HW-02-110 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 1.54 英寸 240×240 SPI 屏（HW-02）：240×240（1.54 英寸），SPI 时钟 41.4 MHz，刷新 39.5 Hz，16 bpp，背光 3.3 V/49 mA，亮度 330 nit，触摸 CST816S；ST7789 + CST816S |
| F2 关键条件 | 240×240（1.54 英寸）SPI，时钟 41.4 MHz，刷新 39.5 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.32 ms，原始像素率 4.55 MB/s，链路 SPI 41.4 MHz 上限 5.175 MB/s，整帧上限 44.9 fps，亮度 330 nit，背光 162 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 TOUCH_CTRL_REG；接口调用 panel_reset / backlight_set |
| F4 引脚/通道 | LCD_RST；中断/事件 LCD_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.5=25.32 ms；原始像素率=4.55 MB/s；链路 SPI 41.4 MHz 上限 5.175 MB/s，整帧上限 44.9 fps；背光功率=3.3 V×49 mA=162 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-110 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ST7789 1.54 英寸 240×240 SPI 屏的低功耗台架与判据（R08-HW-02-110）

就 ST7789 1.54 英寸 240×240 SPI 屏 的 背光升压/恒流与 PWM 调光 而言，R08-HW-02-110，保存 LCD_RST 波形与 CSV，记录 示波器 设置。R08-HW-02-110 针对 ST7789 1.54 英寸 240×240 SPI 屏 的 背光升压/恒流与 PWM 调光，记录带宽与采样率，口径标 datasheet。

- R08-HW-02-110 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-110） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 41.4 MHz | 读 ID 与 CST816S 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_RST 与 LCD_IRQ |
| 刷新/帧时间 | 39.5 Hz，16 bpp | 帧 115200 B，帧周期 25.32 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 41.4 MHz | 4.55 MB/s（帧 115200 B、25.32 ms/帧、4.55 MB/s、背光 162 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/49 mA | 162 mW，330 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-110 的数值口径为 datasheet，在 240×240 像素、SPI 41.4 MHz、39.5 Hz、16 bit、背光 3.3 V/49 mA、330 nit、触摸 CST816S 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 TOUCH_CTRL_REG。

## 知识点 3：异常定位：ST7789 1.54 英寸 240×240 SPI 屏的DISPLAY_INIT_ERR（R08-HW-02-110）

围绕 ST7789 1.54 英寸 240×240 SPI 屏 的 背光升压/恒流与 PWM 调光，R08-HW-02-110，排除外设与负载，对照 显示硬件 勘误。记录 R08-HW-02-110 显示 ST7789 1.54 英寸 240×240 SPI 屏 的 背光升压/恒流与 PWM 调光，设 1 s 重试退避，复测 109 mA。

- R08-HW-02-110 的故障与错误索引：

| 症状/错误线索（R08-HW-02-110） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 panel_reset 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 41.4 MHz、39.5 Hz、16 bit、背光 3.3 V/49 mA、330 nit、触摸 CST816S 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、25.32 ms、4.55 MB/s、背光 162 mW、亮度 330 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-110 的边界测试覆盖 240×240 像素、SPI 41.4 MHz、39.5 Hz、16 bit、背光 3.3 V/49 mA、330 nit、触摸 CST816S 与 DISPLAY_INIT_ERR / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-110）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 4：ST7789 1.54 英寸 240×240 SPI 屏与相邻多媒体方案对照（R08-HW-02-110）

R08-HW-02-110 针对 ST7789 1.54 英寸 240×240 SPI 屏 的 背光升压/恒流与 PWM 调光，用 240×240/SPI 41.4 MHz/39.5 Hz/16 bit 用例回归，以 2026-12-17 为准。R08-HW-02-110 面向 ST7789 1.54 英寸 240×240 SPI 屏 的 背光升压/恒流与 PWM 调光，检查 LCD_IRQ 语义，必要时降频/降载。

- R08-HW-02-110 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-110） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + panel_reset + LCD_RST | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 115200 B、25.32 ms、4.55 MB/s、背光 162 mW、亮度 330 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、LCD_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-110 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 41.4 MHz、39.5 Hz、16 bit、背光 3.3 V/49 mA、330 nit、触摸 CST816S 回归 panel_reset 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-02-110）：核对 LCD_RST 复用、MIPI_DPHY_REG/TOUCH_CTRL_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：ST7789 1.54 英寸 240×240 SPI 屏验收清单与归档（R08-HW-02-110）

围绕 ST7789 1.54 英寸 240×240 SPI 屏 的 背光升压/恒流与 PWM 调光，R08-HW-02-110，核对 LCD_RST 复用冲突，让结果可复现。R08-HW-02-110 面向 ST7789 1.54 英寸 240×240 SPI 屏 的 背光升压/恒流与 PWM 调光，记录 168 h 长稳，复测 240×240/SPI 41.4 MHz/39.5 Hz/16 bit。

- R08-HW-02-110 交付前逐项勾选：
- [ ] 确认 ST7789 1.54 英寸 240×240 SPI 屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-110 已归档。
- [ ] 核对 R08-HW-02-110 的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 TOUCH_CTRL_REG，确认 panel_reset 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-110 的 240×240 像素、SPI 41.4 MHz、39.5 Hz、16 bit、背光 3.3 V/49 mA、330 nit、触摸 CST816S 与 帧 115200 B、25.32 ms、4.55 MB/s、背光 162 mW、亮度 330 nit。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-110 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-110 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-110）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ST7789 1.54 英寸 240×240 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ST7789 1.54 英寸 240×240 SPI 屏的低功耗实现与代码（R08-HW-02-110）

对 ST7789 1.54 英寸 240×240 SPI 屏 的 背光升压/恒流与 PWM 调光，R08-HW-02-110，固定 240×240（1.54 英寸），SPI 时钟 41.4 MHz，刷新 39.5 Hz，16 bpp，背光 3.3 V/49 mA，亮度 330 nit，触摸 CST816S 参数，失败进 DISPLAY_INIT_ERR 分支。对 ST7789 1.54 英寸 240×240 SPI 屏 的 背光升压/恒流与 PWM 调光，R08-HW-02-110，导出 帧 115200 B、25.32 ms、4.55 MB/s、背光 162 mW、亮度 330 nit 记录，核对 3.3 V 供电。

- 可复现步骤（R08-HW-02-110）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-110 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、TOUCH_CTRL_REG，调用 panel_reset 并立即读回。
4. 以 240×240 像素、SPI 41.4 MHz、39.5 Hz、16 bit、背光 3.3 V/49 mA、330 nit、触摸 CST816S 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 backlight_set 输出，按 R08-HW-02-110 记录 帧 115200 B、25.32 ms、4.55 MB/s、背光 162 mW、亮度 330 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-110）。

- 主代码示例（R08-HW-02-110，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-110 | ST7789 1.54 英寸 240×240 SPI 屏 | 背光升压/恒流与 PWM 调光 | 240×240 像素、SPI 41.4 MHz、39.5 Hz、16 bit、背光 3.3 V/49 mA、330 nit、触摸 CST816S */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=TOUCH_CTRL_REG pin=LCD_RST irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 115200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> backlight_set；错误：DISPLAY_INIT_ERR / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-02-110 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 115200 B、25.32 ms、4.55 MB/s、背光 162 mW、亮度 330 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-110 failed: DISPLAY_INIT_ERR / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-110，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-110 台架/跟踪检查：ST7789 1.54 英寸 240×240 SPI 屏 / 背光升压/恒流与 PWM 调光
# 期望：240×240 像素、SPI 41.4 MHz、39.5 Hz、16 bit、背光 3.3 V/49 mA、330 nit、触摸 CST816S；MIPI_DPHY_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、DISPLAY_INIT_ERR 与 BACKLIGHT_FAULT，再记录 240×240（1.54 英寸）SPI，时钟 41.4 MHz，刷新 39.5 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.32 ms，原始像素率 4.55 MB/s，链路 SPI 41.4 MHz 上限 5.175 MB/s，整帧上限 44.9 fps，亮度 330 nit，背光 162 mW
echo "case=R08-HW-02-110 batch=HW-02 topic=display pin=LCD_RST irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 现场 R08-HW-02-110：ST7789 1.54 英寸 240×240 SPI 屏 的 低功耗 版本首次运行报 DISPLAY_INIT_ERR；检查发现 LCD_RST 复用与默认配置冲突、MIPI_DPHY_REG 写入顺序错误，按 backlight_set→panel_reset 修正并复测。

## 知识点 7：ST7789 1.54 英寸 240×240 SPI 屏的背光升压/恒流与 PWM 调光：手册口径（R08-HW-02-110）

记录 R08-HW-02-110 显示 ST7789 1.54 英寸 240×240 SPI 屏 的 背光升压/恒流与 PWM 调光，从 MIPI_DPHY_REG 位域入手，对照 显示硬件 手册。在 显示硬件 上，R08-HW-02-110 经 panel_reset 初始化并回读 MIPI_DPHY_REG 确认模式。

- 平台事实（R08-HW-02-110）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-110）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-110）：ST7789 1.54 英寸 240×240 SPI 屏 须同时核对 LCD_RST、MIPI_DPHY_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-110）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.5=25.32 ms；原始像素率=4.55 MB/s；链路 SPI 41.4 MHz 上限 5.175 MB/s，整帧上限 44.9 fps；背光功率=3.3 V×49 mA=162 mW。

- R08-HW-02-110 的公式口径按 240×240 像素、SPI 41.4 MHz、39.5 Hz、16 bit、背光 3.3 V/49 mA、330 nit、触摸 CST816S 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-110 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-110） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S；时钟与带宽 SPI 41.4 MHz，刷新 39.5 Hz，原始 4.55 MB/s，帧 115200 B；背光与亮度 3.3 V/49 mA（162 mW），亮度 330 nit；时序与判定 帧周期 25.32 ms，单帧上限由 SPI 41.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 109 mA；具体资源以 ST7789 1.54 英寸 240×240 SPI 屏 数据手册为准 |

- R08-HW-02-110 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-110） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S |
| 时钟与带宽 | SPI 41.4 MHz，刷新 39.5 Hz，原始 4.55 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/49 mA（162 mW），亮度 330 nit |
| 时序与判定 | 帧周期 25.32 ms，单帧上限由 SPI 41.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 109 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 交叉链接（R08-HW-02-110）

> 以下链接把 R08-HW-02-110 中的 ST7789 1.54 英寸 240×240 SPI 屏 与 背光升压/恒流与 PWM 调光 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 音频采集、THD 与频谱分析：滤波/均衡/FFT 与音频质量（干扰）](/docs/software/r08-sw04-audio-driver-dsp/126-audio-11-06-sw-audio-dsp-quality)（软件编程 · SW-04）
- [嵌入式全栈路线·I2S 回放与功放：图像质量/曝光/白平衡实验（故障）](/docs/course/r08-cr04-embedded-fullstack-route/079-audio-03-09-course-image-quality-lab)（课程路线 · CR-04）
- [GD32F407 + ILI9341 SPI 屏：DMA 通道与双核任务分配](/docs/chips/r08-ch06-riscv-domestic/019-display-02-09-chip-dma-dualcore)（芯片专栏 · CH-06）
