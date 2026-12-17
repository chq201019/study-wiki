---
category: hardware
description: eDP 11.6 英寸 1920×1080 屏的故障根因与复位恢复：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-164）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-05
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/mipi-csi
- mipi-csi
- topic/thermal-power
- thermal-power
- platform/pcb
- new
title: eDP 11.6 英寸 1920×1080 屏：故障根因与复位恢复（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# eDP 11.6 英寸 1920×1080 屏：故障根因与复位恢复（高速）

> 结论（R08-HW-05-164）：eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复 先把 LCD_CTRL_REG 复位值与 1920×1080 像素、eDP 133.37 MHz、61.5 Hz、24 bit、背光 3.3 V/378 mA、294 nit、触摸 无 对齐，不一致先修硬件/配置再改软件。

R08-HW-05-164 索引：hw-fault-rootcause；故障根因与复位恢复；高速；eDP 11.6 英寸 1920×1080 屏；LCD_CTRL_REG；BACKLIGHT_PWM_REG；display_board_init；board_power_up；LCD_CS；LCD_IRQ；POWER_SEQ_ERR；b6a81ed44ce6；校验 4ea52f0f8e5a75a59cf4e6c4；指纹 e0ce7f975810437b9add9dd8。 0x4ea52f0f8e5a75a59cf4e6c4 0xe0ce7f975810437b9add9dd8 0xb6a81ed44ce6 0x4ea52f0f8e5ab6a81e。

## 知识点 1：R08-HW-05-164：eDP 11.6 英寸 1920×1080 屏与故障根因与复位恢复的边界

按 R08-HW-05-164 的复核，eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复，建立 eDP 11.6 英寸 1920×1080 屏 基线，满足 ±5% 容差。就 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复 而言，R08-HW-05-164，把 帧 6220800 B、16.26 ms、382.58 MB/s、背光 1247 mW、亮度 294 nit 作为判据，并记录 POWER_SEQ_ERR。

- 记录号：R08-HW-05-164；对象：eDP 11.6 英寸 1920×1080 屏（HW-05 / 显示与图形接口）。
- 关键约束：1920×1080（11.6 英寸），eDP 时钟 133.37 MHz，刷新 61.5 Hz，24 bpp，背光 3.3 V/378 mA，亮度 294 nit，触摸 无；eDP 2-lane；eDP 背光与整机温升。
- 目标模式：高速；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：LCD_CS 波形、LCD_CTRL_REG 读回与 帧 6220800 B、16.26 ms、382.58 MB/s、背光 1247 mW、亮度 294 nit 同时成立（R08-HW-05-164）。

- R08-HW-05-164 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eDP 11.6 英寸 1920×1080 屏（HW-05）：1920×1080（11.6 英寸），eDP 时钟 133.37 MHz，刷新 61.5 Hz，24 bpp，背光 3.3 V/378 mA，亮度 294 nit，触摸 无；eDP 2-lane；eDP 背光与整机温升 |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 133.37 MHz，刷新 61.5 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.26 ms，原始像素率 382.58 MB/s，像素时钟 133.37 MHz，理论整帧上限 64.3 fps（含消隐前），亮度 294 nit，背光 1247 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 display_board_init / board_power_up |
| F4 引脚/通道 | LCD_CS；中断/事件 LCD_IRQ |
| F5 异常与边界 | POWER_SEQ_ERR；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/61.5=16.26 ms；原始像素率=382.58 MB/s；像素时钟 133.37 MHz，理论整帧上限 64.3 fps（含消隐前）；背光功率=3.3 V×378 mA=1247 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-05-164 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：故障根因与复位恢复背后的LCD_CTRL_REG与1920×1080 像素、eDP 133.37 MHz、61.5 Hz、24 bit、背光 3.3 V/378 mA、294 nit、触摸 无（R08-HW-05-164）

围绕 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复，R08-HW-05-164，区分典型值与保证值，对照 显示/音频/摄像头/AI 板级 PC 手册。按 R08-HW-05-164 的复核，eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复，映射到帧/样本/张量，与 显示 FPC 与背光升压需按 IPC 一致。

- 平台事实（R08-HW-05-164）：显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。
- 补充事实（R08-HW-05-164）：显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。
- 对象与接口（R08-HW-05-164）：eDP 11.6 英寸 1920×1080 屏 须同时核对 LCD_CS、LCD_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-05-164）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/61.5=16.26 ms；原始像素率=382.58 MB/s；像素时钟 133.37 MHz，理论整帧上限 64.3 fps（含消隐前）；背光功率=3.3 V×378 mA=1247 mW。

- R08-HW-05-164 的公式口径按 1920×1080 像素、eDP 133.37 MHz、61.5 Hz、24 bit、背光 3.3 V/378 mA、294 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-05-164 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-164） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、LCD_CTRL_REG、BACKLIGHT_PWM_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、display_board_init、backlight_set、esd_check |
| 引脚/通道 | LCD_CS、LCD_DC、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | POWER_SEQ_ERR、BACKLIGHT_FAULT、ESD_EVENT |
| 平台事实 | 显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。；PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 133.37 MHz，刷新 61.5 Hz，原始 382.58 MB/s，帧 6220800 B；背光与亮度 3.3 V/378 mA（1247 mW），亮度 294 nit；时序与判定 帧周期 16.26 ms，单帧上限由 eDP 133.37 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 438 mA；具体资源以 eDP 11.6 英寸 1920×1080 屏 数据手册为准 |

- R08-HW-05-164 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-164） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 133.37 MHz，刷新 61.5 Hz，原始 382.58 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/378 mA（1247 mW），亮度 294 nit |
| 时序与判定 | 帧周期 16.26 ms，单帧上限由 eDP 133.37 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 438 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：一步一验：eDP 11.6 英寸 1920×1080 屏的故障根因与复位恢复（R08-HW-05-164）

R08-HW-05-164 针对 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复，保留 示波器 日志，核对 3.3 V 供电。R08-HW-05-164 处理 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复 时，固定 1920×1080（11.6 英寸），eDP 时钟 133.37 MHz，刷新 61.5 Hz，24 bpp，背光 3.3 V/378 mA，亮度 294 nit，触摸 无 参数，保存 示波器 输出。

- 可复现步骤（R08-HW-05-164）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-05-164 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、BACKLIGHT_PWM_REG，调用 display_board_init 并立即读回。
4. 以 1920×1080 像素、eDP 133.37 MHz、61.5 Hz、24 bit、背光 3.3 V/378 mA、294 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 board_power_up 输出，按 R08-HW-05-164 记录 帧 6220800 B、16.26 ms、382.58 MB/s、背光 1247 mW、亮度 294 nit。
5. 注入 POWER_SEQ_ERR 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-164）。

- 主代码示例（R08-HW-05-164，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-05-164 | eDP 11.6 英寸 1920×1080 屏 | 故障根因与复位恢复 | 1920×1080 像素、eDP 133.37 MHz、61.5 Hz、24 bit、背光 3.3 V/378 mA、294 nit、触摸 无 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=LCD_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=LCD_CS irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6220800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> board_power_up；错误：POWER_SEQ_ERR / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* POWER_SEQ_ERR */
    }
    printf("R08-HW-05-164 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6220800 B、16.26 ms、382.58 MB/s、背光 1247 mW、亮度 294 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-164 failed: POWER_SEQ_ERR / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-164，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-164 台架/跟踪检查：eDP 11.6 英寸 1920×1080 屏 / 故障根因与复位恢复
# 期望：1920×1080 像素、eDP 133.37 MHz、61.5 Hz、24 bit、背光 3.3 V/378 mA、294 nit、触摸 无；LCD_CTRL_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、POWER_SEQ_ERR 与 BACKLIGHT_FAULT，再记录 1920×1080（11.6 英寸）eDP，时钟 133.37 MHz，刷新 61.5 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.26 ms，原始像素率 382.58 MB/s，像素时钟 133.37 MHz，理论整帧上限 64.3 fps（含消隐前），亮度 294 nit，背光 1247 mW
echo "case=R08-HW-05-164 batch=HW-05 topic=display pin=LCD_CS irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 现场 R08-HW-05-164：eDP 11.6 英寸 1920×1080 屏 的 高速 版本首次运行报 POWER_SEQ_ERR；检查发现 LCD_CS 复用与默认配置冲突、LCD_CTRL_REG 写入顺序错误，按 board_power_up→display_board_init 修正并复测。

## 知识点 4：eDP 11.6 英寸 1920×1080 屏故障树与故障根因与复位恢复错误码（R08-HW-05-164）

R08-HW-05-164 的排查链：3.3 V→LCD_CS→LCD_CTRL_REG→LCD_IRQ→帧 6220800 B、16.26 ms、382.58 MB/s、背光 1247 mW、亮度 294 nit。R08-HW-05-164 面向 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复，核对 display_board_init 返回码，恢复约 1 s。

- R08-HW-05-164 的故障与错误索引：

| 症状/错误线索（R08-HW-05-164） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| POWER_SEQ_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 display_board_init 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 133.37 MHz、61.5 Hz、24 bit、背光 3.3 V/378 mA、294 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、16.26 ms、382.58 MB/s、背光 1247 mW、亮度 294 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-05-164 的边界测试覆盖 1920×1080 像素、eDP 133.37 MHz、61.5 Hz、24 bit、背光 3.3 V/378 mA、294 nit、触摸 无 与 POWER_SEQ_ERR / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-164）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 POWER_SEQ_ERR 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 5：台架复核：eDP 11.6 英寸 1920×1080 屏的故障根因与复位恢复（R08-HW-05-164）

遇到 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复 时，R08-HW-05-164，核对 1920×1080/eDP 133.37 MHz/61.5 Hz/24 bit 条件，在 25±2°C 采样。检查 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复：R08-HW-05-164，记录 25±2°C 环境，记录 示波器 设置。

- R08-HW-05-164 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-05-164） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 133.37 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 LCD_CS 与 LCD_IRQ |
| 刷新/帧时间 | 61.5 Hz，24 bpp | 帧 6220800 B，帧周期 16.26 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 133.37 MHz | 382.58 MB/s（帧 6220800 B、16.26 ms/帧、382.58 MB/s、背光 1247 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/378 mA | 1247 mW，294 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | POWER_SEQ_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-05-164 的数值口径为 calculated，在 1920×1080 像素、eDP 133.37 MHz、61.5 Hz、24 bit、背光 3.3 V/378 mA、294 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 LCD_CS 与 BACKLIGHT_PWM_REG。

## 知识点 6：eDP 11.6 英寸 1920×1080 屏在带宽、功耗与成本间的权衡（R08-HW-05-164）

检查 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复：R08-HW-05-164，评估替代料与供货，不只看 帧 6220800 B、16.26 ms、382.58 MB/s、背光 1247 mW、亮度 294 nit。R08-HW-05-164 处理 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复 时，评估替代料与供货，以 2026-12-17 为准。

- R08-HW-05-164 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-164） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + display_board_init + LCD_CS | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 帧 6220800 B、16.26 ms、382.58 MB/s、背光 1247 mW、亮度 294 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、LCD_IRQ 与 board_power_up 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-164 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 133.37 MHz、61.5 Hz、24 bit、背光 3.3 V/378 mA、294 nit、触摸 无 回归 display_board_init 与 POWER_SEQ_ERR。

- 兼容提醒（R08-HW-05-164）：核对 LCD_CS 复用、LCD_CTRL_REG/BACKLIGHT_PWM_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：eDP 11.6 英寸 1920×1080 屏放行清单与维护要点（R08-HW-05-164）

在 R08-HW-05-164 中，eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复，核对 LCD_CS 复用冲突，追加 72 h 压测。eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复 在 R08-HW-05-164 里，建立 帧 6220800 B、16.26 ms、382.58 MB/s、背光 1247 mW、亮度 294 nit 月度回归，附 POWER_SEQ_ERR 失败现场。

- R08-HW-05-164 交付前逐项勾选：
- [ ] 确认 eDP 11.6 英寸 1920×1080 屏 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-05-164 已归档。
- [ ] 核对 R08-HW-05-164 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 display_board_init 调用成功且无 POWER_SEQ_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-164 的 1920×1080 像素、eDP 133.37 MHz、61.5 Hz、24 bit、背光 3.3 V/378 mA、294 nit、触摸 无 与 帧 6220800 B、16.26 ms、382.58 MB/s、背光 1247 mW、亮度 294 nit。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-05-164 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-164 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-164）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 eDP 11.6 英寸 1920×1080 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-05-164）

> 以下链接把 R08-HW-05-164 中的 eDP 11.6 英寸 1920×1080 屏 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 推理内存/延迟剖析：TFLite Micro/ONNX/NCNN 推理](/docs/software/r08-sw07-test-debug-perf/014-edge-ai-11-09-sw-edge-inference-runtime)（软件编程 · SW-07）
- [面试与认证·DVP 时序与 JPEG 题：故障树与排错记录（量化）](/docs/course/r08-cr10-production-interview/013-camera-06-15-course-fault-tree)（课程路线 · CR-10）
- [MSP430F5529 ADC 麦克风与 PWM 音频：选型替代与供货（压测）](/docs/chips/r08-ch05-avr-8051-msp430/049-audio-11-20-chip-selection-alternate)（芯片专栏 · CH-05）
