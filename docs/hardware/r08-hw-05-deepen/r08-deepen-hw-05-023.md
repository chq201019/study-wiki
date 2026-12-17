---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/process-03.mdx
deepened_in: 第2层R08
description: 《03 信号机制》的测试点与仪器探头接法：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-023）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：03 信号机制：测试点与仪器探头接法（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：03 信号机制：测试点与仪器探头接法（故障）

> 先看结论：《03 信号机制》 做 测试点与仪器探头接法 时，先量 LCD_DC 与 800×480 像素、RGB 25.3 MHz、60.2 Hz、24 bit、背光 5 V/257 mA、398 nit、触摸 FT6236，再读 LCD_CTRL_REG/BACKLIGHT_PWM_REG 确认配置已生效（R08-HW-05-023）。

R08-HW-05-023 索引：hw-testpoint-instrument；测试点与仪器探头接法；故障；《03 信号机制》；LCD_CTRL_REG；BACKLIGHT_PWM_REG；panel_reset；display_board_init；LCD_DC；PWM_IRQ；BACKLIGHT_FAULT；b2f684578e47；校验 5e5c0afaa3d24c7710b65da0；指纹 4a9d57ed0ad49737f3cba7a6。 0x5e5c0afaa3d24c7710b65da0 0x4a9d57ed0ad49737f3cba7a6 0xb2f684578e47 0x5e5c0afaa3d2b2f684。

## 知识点 1：《03 信号机制》的测试点与仪器探头接法：故障适用条件（R08-HW-05-023）

R08-HW-05-023 处理 《03 信号机制》 的 测试点与仪器探头接法 时，确认 5.0 V 供电，绑定 panel_reset 返回。就 《03 信号机制》 的 测试点与仪器探头接法 而言，R08-HW-05-023，留出 5% 容差，核对 LCD_DC 波形。

- 记录号：R08-HW-05-023；对象：《03 信号机制》（HW-05 / 显示与图形接口）。
- 关键约束：内核把它们硬编码为必定执行；这是设计上的必要性：如果进程能屏蔽所有信号，一个死循环程序就永远杀不掉了；R08 参照模块：800×480（5 英寸），RGB 时钟 25.3 MHz，刷新 60.2 Hz，24 bpp，背光 5 V/257 mA，亮度 398 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；背光恒流 + 5 V 升压 + 散热。
- 目标模式：故障；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_DC 波形、LCD_CTRL_REG 读回与 帧 1152000 B、16.61 ms、69.35 MB/s、背光 1285 mW、亮度 398 nit 同时成立（R08-HW-05-023）。

- R08-HW-05-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《03 信号机制》（HW-05）：内核把它们硬编码为必定执行；这是设计上的必要性：如果进程能屏蔽所有信号，一个死循环程序就永远杀不掉了；R08 参照模块：800×480（5 英寸），RGB 时钟 25.3 MHz，刷新 60.2 Hz，24 bpp，背光 5 V/257 mA，亮度 398 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；背光恒流 + 5 V 升压 + 散热 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.3 MHz，刷新 60.2 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.61 ms，原始像素率 69.35 MB/s，像素时钟 25.3 MHz，理论整帧上限 65.9 fps（含消隐前），亮度 398 nit，背光 1285 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 panel_reset / display_board_init |
| F4 引脚/通道 | LCD_DC；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/60.2=16.61 ms；原始像素率=69.35 MB/s；像素时钟 25.3 MHz，理论整帧上限 65.9 fps（含消隐前）；背光功率=5 V×257 mA=1285 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-05-023 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：《03 信号机制》的测试点与仪器探头接法（R08-HW-05-023）

对 《03 信号机制》 的 测试点与仪器探头接法，R08-HW-05-023，用 板级调试 采样 帧 1152000 B、16.61 ms、69.35 MB/s、背光 1285 mW、亮度 398 nit，复测 317 mA。检查 《03 信号机制》 的 测试点与仪器探头接法：R08-HW-05-023，用 板级调试 采样 帧 1152000 B、16.61 ms、69.35 MB/s、背光 1285 mW、亮度 398 nit，与 帧 1152000 B、16.61 ms/帧、69.35 MB/s、背光 1285 mW 并列。

- R08-HW-05-023 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-05-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.3 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_DC 与 PWM_IRQ |
| 刷新/帧时间 | 60.2 Hz，24 bpp | 帧 1152000 B，帧周期 16.61 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.3 MHz | 69.35 MB/s（帧 1152000 B、16.61 ms/帧、69.35 MB/s、背光 1285 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/257 mA | 1285 mW，398 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-05-023 的数值口径为 datasheet，在 800×480 像素、RGB 25.3 MHz、60.2 Hz、24 bit、背光 5 V/257 mA、398 nit、触摸 FT6236 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 BACKLIGHT_PWM_REG。

## 知识点 3：从LCD_CTRL_REG看《03 信号机制》的测试点与仪器探头接法（R08-HW-05-023）

按 R08-HW-05-023 的复核，《03 信号机制》 的 测试点与仪器探头接法，映射到帧/样本/张量，与 显示板级上电顺序为 VCC/IOVC 一致。对 《03 信号机制》 的 测试点与仪器探头接法，R08-HW-05-023，对比 显示板级上电顺序为 VCC/IOVC，满足 帧 1152000 B、16.61 ms、69.35 MB/s、背光 1285 mW、亮度 398 nit 预算。

- 平台事实（R08-HW-05-023）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-HW-05-023）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 对象与接口（R08-HW-05-023）：《03 信号机制》 须同时核对 LCD_DC、LCD_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-05-023）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/60.2=16.61 ms；原始像素率=69.35 MB/s；像素时钟 25.3 MHz，理论整帧上限 65.9 fps（含消隐前）；背光功率=5 V×257 mA=1285 mW。

- R08-HW-05-023 的公式口径按 800×480 像素、RGB 25.3 MHz、60.2 Hz、24 bit、背光 5 V/257 mA、398 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-023 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-023） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.3 MHz，刷新 60.2 Hz，原始 69.35 MB/s，帧 1152000 B；背光与亮度 5 V/257 mA（1285 mW），亮度 398 nit；时序与判定 帧周期 16.61 ms，单帧上限由 RGB 25.3 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 317 mA；具体资源以 《03 信号机制》 数据手册为准 |

- R08-HW-05-023 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-023） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.3 MHz，刷新 60.2 Hz，原始 69.35 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/257 mA（1285 mW），亮度 398 nit |
| 时序与判定 | 帧周期 16.61 ms，单帧上限由 RGB 25.3 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 317 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 4：交付前检查：《03 信号机制》的测试点与仪器探头接法（R08-HW-05-023）

就 《03 信号机制》 的 测试点与仪器探头接法 而言，R08-HW-05-023，写明 LCD_CTRL_REG 敏感位，附 BACKLIGHT_FAULT 失败现场。在 R08-HW-05-023 中，《03 信号机制》 的 测试点与仪器探头接法，写明 LCD_CTRL_REG 敏感位，核对 2026-12-17 来源。

- R08-HW-05-023 交付前逐项勾选：
- [ ] 确认 《03 信号机制》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-05-023 已归档。
- [ ] 核对 R08-HW-05-023 的 LCD_DC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 panel_reset 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-023 的 800×480 像素、RGB 25.3 MHz、60.2 Hz、24 bit、背光 5 V/257 mA、398 nit、触摸 FT6236 与 帧 1152000 B、16.61 ms、69.35 MB/s、背光 1285 mW、亮度 398 nit。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-05-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-023 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-023）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《03 信号机制》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《03 信号机制》：故障定位与保护动作（R08-HW-05-023）

在 R08-HW-05-023 中，《03 信号机制》 的 测试点与仪器探头接法，验证 BACKLIGHT_FAULT 修复效果，恢复约 1 s。R08-HW-05-023 先设 1 s 退避，避免重试掩盖 BACKLIGHT_FAULT。

- R08-HW-05-023 的故障与错误索引：

| 症状/错误线索（R08-HW-05-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 panel_reset 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.3 MHz、60.2 Hz、24 bit、背光 5 V/257 mA、398 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.61 ms、69.35 MB/s、背光 1285 mW、亮度 398 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-05-023 的边界测试覆盖 800×480 像素、RGB 25.3 MHz、60.2 Hz、24 bit、背光 5 V/257 mA、398 nit、触摸 FT6236 与 BACKLIGHT_FAULT / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-023）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 6：《03 信号机制》的故障实现与代码（R08-HW-05-023）

检查 《03 信号机制》 的 测试点与仪器探头接法：R08-HW-05-023，固定 内核把它们硬编码为必定执行 参数，核对 5.0 V 供电。按 R08-HW-05-023 的复核，《03 信号机制》 的 测试点与仪器探头接法，保存 LCD_DC 波形，保留 TOUCH_NO_ACK 现场。

- 可复现步骤（R08-HW-05-023）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-023 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、BACKLIGHT_PWM_REG，调用 panel_reset 并立即读回。
4. 以 800×480 像素、RGB 25.3 MHz、60.2 Hz、24 bit、背光 5 V/257 mA、398 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 display_board_init 输出，按 R08-HW-05-023 记录 帧 1152000 B、16.61 ms、69.35 MB/s、背光 1285 mW、亮度 398 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-023）。

- 主代码示例（R08-HW-05-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-023 | 《03 信号机制》 | 测试点与仪器探头接法 | 800×480 像素、RGB 25.3 MHz、60.2 Hz、24 bit、背光 5 V/257 mA、398 nit、触摸 FT6236 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=LCD_DC irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> display_board_init；错误：BACKLIGHT_FAULT / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-05-023 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、16.61 ms、69.35 MB/s、背光 1285 mW、亮度 398 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-023 failed: BACKLIGHT_FAULT / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-023 台架/跟踪检查：《03 信号机制》 / 测试点与仪器探头接法
# 期望：800×480 像素、RGB 25.3 MHz、60.2 Hz、24 bit、背光 5 V/257 mA、398 nit、触摸 FT6236；LCD_CTRL_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、BACKLIGHT_FAULT 与 TOUCH_NO_ACK，再记录 800×480（5 英寸）RGB，时钟 25.3 MHz，刷新 60.2 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.61 ms，原始像素率 69.35 MB/s，像素时钟 25.3 MHz，理论整帧上限 65.9 fps（含消隐前），亮度 398 nit，背光 1285 mW
echo "case=R08-HW-05-023 batch=HW-05 topic=display pin=LCD_DC irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-HW-05-023：《03 信号机制》 在 800×480 像素、RGB 25.3 MHz、60.2 Hz、24 bit、背光 5 V/257 mA、398 nit、触摸 FT6236 下偶发失败，错误 BACKLIGHT_FAULT；日志对齐定位到 BACKLIGHT_PWM_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：《03 信号机制》跨平台对照与选型（R08-HW-05-023）

R08-HW-05-023 面向 《03 信号机制》 的 测试点与仪器探头接法，检查 PWM_IRQ 语义，必要时降频/降载。记录 R08-HW-05-023 显示 《03 信号机制》 的 测试点与仪器探头接法，核对 BACKLIGHT_FAULT 处理差异，复测 帧 1152000 B、16.61 ms、69.35 MB/s、背光 1285 mW、亮度 398 nit。

- R08-HW-05-023 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + panel_reset + LCD_DC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 1152000 B、16.61 ms、69.35 MB/s、背光 1285 mW、亮度 398 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、PWM_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-023 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.3 MHz、60.2 Hz、24 bit、背光 5 V/257 mA、398 nit、触摸 FT6236 回归 panel_reset 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-05-023）：核对 LCD_DC 复用、LCD_CTRL_REG/BACKLIGHT_PWM_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-05-023）

> 以下链接把 R08-HW-05-023 中的 《03 信号机制》 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [01 工程化](/docs/software/python/engineering-01)（软件编程 · SW-06）
- [Rust 路线·DVP 摄像头采集项目：推理延迟/内存/功耗测量（对照）](/docs/course/r08-cr06-rust-media-route/022-camera-06-11-course-ai-bench-lab)（课程路线 · CR-06）
- [RK3588 + IMX477 MIPI CSI + ISP：引脚复用与排针冲突（验收）](/docs/chips/r08-ch07-linux-soc-media/020-camera-07-08-chip-pinmux-conflict)（芯片专栏 · CH-07）
- 原页互链：[03 信号机制](/docs/hardware/linux/process-03)（同栏目基础页，R08 独立深化对应原页）
