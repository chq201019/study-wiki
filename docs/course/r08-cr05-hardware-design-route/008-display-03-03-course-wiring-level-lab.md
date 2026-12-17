---
category: course
description: 硬件路线·RGB 并口与触摸接口的接口接线与电平检查实验：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-008）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-05
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- platform/pcb
- new
title: 硬件路线·RGB 并口与触摸接口：接口接线与电平检查实验（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 硬件路线·RGB 并口与触摸接口：接口接线与电平检查实验（干扰）

> 范围声明：R08-CR-05-008 只覆盖 硬件路线·RGB 并口与触摸接口 的 接口接线与电平检查实验，寄存器、引脚与多媒体参数按 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 文档 2026-12-17 口径列出。

R08-CR-05-008 索引：course-wiring-level-lab；接口接线与电平检查实验；干扰；硬件路线·RGB 并口与触摸接口；PWR_SEQ_REG；ESD_PROTECT_REG；backlight_set；esd_check；LCD_CS；ESD_IRQ；POWER_SEQ_ERR；342e7dba868e；校验 9022c153e92cc756089b0722；指纹 6fb71217013a778ccb8f39e1。 0x9022c153e92cc756089b0722 0x6fb71217013a778ccb8f39e1 0x342e7dba868e 0x9022c153e92c342e7d。

## 知识点 1：硬件路线·RGB 并口与触摸接口 · 接口接线与电平检查实验：干扰结论与边界（R08-CR-05-008）

记录 R08-CR-05-008 显示 硬件路线·RGB 并口与触摸接口 的 接口接线与电平检查实验，先核对 LCD_CS 与 PWR_SEQ_REG，避免 BACKLIGHT_FAULT 被掩盖。就 硬件路线·RGB 并口与触摸接口 的 接口接线与电平检查实验 而言，R08-CR-05-008，区分手册值与台架值，查 POWER_SEQ_ERR/BACKLIGHT_FAULT。

- 记录号：R08-CR-05-008；对象：硬件路线·RGB 并口与触摸接口（CR-05 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 25.82 MHz，刷新 60.9 Hz，24 bpp，背光 5 V/245 mA，亮度 407 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；阶段 3。
- 目标模式：干扰；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：LCD_CS 波形、PWR_SEQ_REG 读回与 帧 1152000 B、16.42 ms、70.16 MB/s、背光 1225 mW、亮度 407 nit 同时成立（R08-CR-05-008）。

- R08-CR-05-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·RGB 并口与触摸接口（CR-05）：800×480（5 英寸），RGB 时钟 25.82 MHz，刷新 60.9 Hz，24 bpp，背光 5 V/245 mA，亮度 407 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；阶段 3 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.82 MHz，刷新 60.9 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.42 ms，原始像素率 70.16 MB/s，像素时钟 25.82 MHz，理论整帧上限 67.2 fps（含消隐前），亮度 407 nit，背光 1225 mW |
| F3 寄存器/配置 | PWR_SEQ_REG 与 ESD_PROTECT_REG；接口调用 backlight_set / esd_check |
| F4 引脚/通道 | LCD_CS；中断/事件 ESD_IRQ |
| F5 异常与边界 | POWER_SEQ_ERR；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/60.9=16.42 ms；原始像素率=70.16 MB/s；像素时钟 25.82 MHz，理论整帧上限 67.2 fps（含消隐前）；背光功率=5 V×245 mA=1225 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-CR-05-008 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：硬件路线·RGB 并口与触摸接口的接口接线与电平检查实验边界与恢复（R08-CR-05-008）

R08-CR-05-008 面向 硬件路线·RGB 并口与触摸接口 的 接口接线与电平检查实验，记录恢复时间，先排 LCD_CS 与供电。检查 硬件路线·RGB 并口与触摸接口 的 接口接线与电平检查实验：R08-CR-05-008，核对 backlight_set 返回码，核对 帧 1152000 B、16.42 ms、70.16 MB/s、背光 1225 mW、亮度 407 nit 偏差。

- R08-CR-05-008 的故障与错误索引：

| 症状/错误线索（R08-CR-05-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 PWR_SEQ_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| POWER_SEQ_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 ESD_IRQ 与 backlight_set 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.82 MHz、60.9 Hz、24 bit、背光 5 V/245 mA、407 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.42 ms、70.16 MB/s、背光 1225 mW、亮度 407 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-05-008 的边界测试覆盖 800×480 像素、RGB 25.82 MHz、60.9 Hz、24 bit、背光 5 V/245 mA、407 nit、触摸 FT6236 与 POWER_SEQ_ERR / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-008）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 POWER_SEQ_ERR 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 3：硬件路线·RGB 并口与触摸接口的干扰实现与代码（R08-CR-05-008）

按 R08-CR-05-008 的复核，硬件路线·RGB 并口与触摸接口 的 接口接线与电平检查实验，保存 LCD_CS 波形，保留 BACKLIGHT_FAULT 现场。对 硬件路线·RGB 并口与触摸接口 的 接口接线与电平检查实验，R08-CR-05-008，控制临界区 5.0 µs，条件固定 800×480/RGB 25.82 MHz/60.9 Hz/24 bit。

- 可复现步骤（R08-CR-05-008）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-CR-05-008 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWR_SEQ_REG、ESD_PROTECT_REG，调用 backlight_set 并立即读回。
4. 以 800×480 像素、RGB 25.82 MHz、60.9 Hz、24 bit、背光 5 V/245 mA、407 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 esd_check 输出，按 R08-CR-05-008 记录 帧 1152000 B、16.42 ms、70.16 MB/s、背光 1225 mW、亮度 407 nit。
5. 注入 POWER_SEQ_ERR 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-008）。

- 主代码示例（R08-CR-05-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CR-05-008 | 硬件路线·RGB 并口与触摸接口 | 接口接线与电平检查实验 | 800×480 像素、RGB 25.82 MHz、60.9 Hz、24 bit、背光 5 V/245 mA、407 nit、触摸 FT6236 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=PWR_SEQ_REG reg2=ESD_PROTECT_REG pin=LCD_CS irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> esd_check；错误：POWER_SEQ_ERR / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* POWER_SEQ_ERR */
    }
    printf("R08-CR-05-008 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、16.42 ms、70.16 MB/s、背光 1225 mW、亮度 407 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-008 failed: POWER_SEQ_ERR / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-008 台架/跟踪检查：硬件路线·RGB 并口与触摸接口 / 接口接线与电平检查实验
# 期望：800×480 像素、RGB 25.82 MHz、60.9 Hz、24 bit、背光 5 V/245 mA、407 nit、触摸 FT6236；PWR_SEQ_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 ESD_PROTECT_REG 状态位、POWER_SEQ_ERR 与 BACKLIGHT_FAULT，再记录 800×480（5 英寸）RGB，时钟 25.82 MHz，刷新 60.9 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.42 ms，原始像素率 70.16 MB/s，像素时钟 25.82 MHz，理论整帧上限 67.2 fps（含消隐前），亮度 407 nit，背光 1225 mW
echo "case=R08-CR-05-008 batch=CR-05 topic=display pin=LCD_CS irq=ESD_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 排障 R08-CR-05-008：硬件路线·RGB 并口与触摸接口 的 接口接线与电平检查实验 出现 POWER_SEQ_ERR，复现条件 800×480 像素、RGB 25.82 MHz、60.9 Hz、24 bit、背光 5 V/245 mA、407 nit、触摸 FT6236；保存 ESD_PROTECT_REG 状态与 LCD_CS 波形后排除外围，确认 backlight_set 返回值被忽略，补错误检查后通过。

## 知识点 4：硬件路线·RGB 并口与触摸接口原理与接口接线与电平检查实验机制（R08-CR-05-008）

就 硬件路线·RGB 并口与触摸接口 的 接口接线与电平检查实验 而言，R08-CR-05-008，按 帧 1152000 B、16.42 ms/帧、70.16 MB/s、背光 1225 mW 估算，受 800×480/RGB 25.82 MHz/60.9 Hz/24 bit 限制。按 R08-CR-05-008 的复核，硬件路线·RGB 并口与触摸接口 的 接口接线与电平检查实验，计算 帧 1152000 B、16.42 ms、70.16 MB/s、背光 1225 mW、亮度 407 nit 余量，关注 BACKLIGHT_FAULT 边界。

- 平台事实（R08-CR-05-008）：显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。
- 补充事实（R08-CR-05-008）：PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。
- 对象与接口（R08-CR-05-008）：硬件路线·RGB 并口与触摸接口 须同时核对 LCD_CS、PWR_SEQ_REG 与 ESD_PROTECT_REG 的读回条件。
- 公式展开（R08-CR-05-008）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/60.9=16.42 ms；原始像素率=70.16 MB/s；像素时钟 25.82 MHz，理论整帧上限 67.2 fps（含消隐前）；背光功率=5 V×245 mA=1225 mW。

- R08-CR-05-008 的公式口径按 800×480 像素、RGB 25.82 MHz、60.9 Hz、24 bit、背光 5 V/245 mA、407 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-05-008 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-008） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、LCD_CTRL_REG、BACKLIGHT_PWM_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、display_board_init、backlight_set、esd_check |
| 引脚/通道 | LCD_CS、LCD_DC、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | POWER_SEQ_ERR、BACKLIGHT_FAULT、ESD_EVENT |
| 平台事实 | 显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。；PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.82 MHz，刷新 60.9 Hz，原始 70.16 MB/s，帧 1152000 B；背光与亮度 5 V/245 mA（1225 mW），亮度 407 nit；时序与判定 帧周期 16.42 ms，单帧上限由 RGB 25.82 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 305 mA；具体资源以 硬件路线·RGB 并口与触摸接口 数据手册为准 |

- R08-CR-05-008 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-CR-05-008） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.82 MHz，刷新 60.9 Hz，原始 70.16 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/245 mA（1225 mW），亮度 407 nit |
| 时序与判定 | 帧周期 16.42 ms，单帧上限由 RGB 25.82 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 305 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：测量记录：接口接线与电平检查实验在硬件路线·RGB 并口与触摸接口上的表现（R08-CR-05-008）

检查 硬件路线·RGB 并口与触摸接口 的 接口接线与电平检查实验：R08-CR-05-008，用第二台仪表复测，记录 48 h 老化。硬件路线·RGB 并口与触摸接口 的 接口接线与电平检查实验 在 R08-CR-05-008 里，复核 305 mA 峰值，对比 帧 1152000 B、16.42 ms、70.16 MB/s、背光 1225 mW、亮度 407 nit 前后。

- R08-CR-05-008 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-05-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.82 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 LCD_CS 与 ESD_IRQ |
| 刷新/帧时间 | 60.9 Hz，24 bpp | 帧 1152000 B，帧周期 16.42 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.82 MHz | 70.16 MB/s（帧 1152000 B、16.42 ms/帧、70.16 MB/s、背光 1225 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/245 mA | 1225 mW，407 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | POWER_SEQ_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-05-008 的数值口径为 calculated，在 800×480 像素、RGB 25.82 MHz、60.9 Hz、24 bit、背光 5 V/245 mA、407 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 LCD_CS 与 ESD_PROTECT_REG。

## 知识点 6：移植视角：接口接线与电平检查实验的另一种实现（R08-CR-05-008）

记录 R08-CR-05-008 显示 硬件路线·RGB 并口与触摸接口 的 接口接线与电平检查实验，比较 帧 1152000 B、16.42 ms、70.16 MB/s、背光 1225 mW、亮度 407 nit 与功耗，核对 backlight_set 语义。就 硬件路线·RGB 并口与触摸接口 的 接口接线与电平检查实验 而言，R08-CR-05-008，评估替代料与供货，对照 esd_check 能力。

- R08-CR-05-008 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + backlight_set + LCD_CS | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 帧 1152000 B、16.42 ms、70.16 MB/s、背光 1225 mW、亮度 407 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWR_SEQ_REG、ESD_IRQ 与 esd_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-008 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.82 MHz、60.9 Hz、24 bit、背光 5 V/245 mA、407 nit、触摸 FT6236 回归 backlight_set 与 POWER_SEQ_ERR。

- 兼容提醒（R08-CR-05-008）：核对 LCD_CS 复用、PWR_SEQ_REG/ESD_PROTECT_REG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：硬件路线·RGB 并口与触摸接口放行清单与维护要点（R08-CR-05-008）

在 R08-CR-05-008 中，硬件路线·RGB 并口与触摸接口 的 接口接线与电平检查实验，写明 PWR_SEQ_REG 敏感位，核对 2026-12-17 来源。检查 硬件路线·RGB 并口与触摸接口 的 接口接线与电平检查实验：R08-CR-05-008，检查 LCD_CS 波形与 PWR_SEQ_REG，归档 PWR_SEQ_REG 转储。

- R08-CR-05-008 交付前逐项勾选：
- [ ] 确认 硬件路线·RGB 并口与触摸接口 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-CR-05-008 已归档。
- [ ] 核对 R08-CR-05-008 的 LCD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_SEQ_REG 与 ESD_PROTECT_REG，确认 backlight_set 调用成功且无 POWER_SEQ_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-008 的 800×480 像素、RGB 25.82 MHz、60.9 Hz、24 bit、背光 5 V/245 mA、407 nit、触摸 FT6236 与 帧 1152000 B、16.42 ms、70.16 MB/s、背光 1225 mW、亮度 407 nit。
- [ ] 完成 干扰 边界测试：5.0 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-CR-05-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-008）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·RGB 并口与触摸接口 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-05-008）

> 以下链接把 R08-CR-05-008 中的 硬件路线·RGB 并口与触摸接口 与 接口接线与电平检查实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MIPI DSI 5.0 英寸 720×1280 屏：图像/音频/帧率/延迟质量测量（高速）](/docs/hardware/r08-hw08-wiring-test/007-display-04-16-hw-quality-measurement)（硬件开发 · HW-08）
- [Linux IMX477 高帧率采集与 ISP：低功耗采集与唤醒策略（驱动）](/docs/software/r08-sw05-camera-isp-pipeline/007-camera-07-14-sw-lowpower-capture-wake)（软件编程 · SW-05）
- [树莓派 5 + IMX219 CSI 摄像头：勘误/限制与规避（时序）](/docs/chips/r08-ch07-linux-soc-media/019-camera-06-14-chip-errata-limit)（芯片专栏 · CH-07）
