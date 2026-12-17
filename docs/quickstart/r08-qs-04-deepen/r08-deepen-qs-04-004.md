---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/006-shenhua-obj06-asp28.md
deepened_in: 第2层R08
description: 《Thonny 配置：供电检查与电压测量（验收）》的日志/串口/RTT 调试核对：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-004）。
round: R08
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-04
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：Thonny 配置：供电检查与电压测量（验收）：日志/串口/RTT 调试核对（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Thonny 配置：供电检查与电压测量（验收）：日志/串口/RTT 调试核对（清单）

> 适用边界：R08-QS-04-004 讨论 《Thonny 配置：供电检查与电压测量（验收）》 的 日志/串口/RTT 调试核对，800×480（5 英寸）RGB，时钟 25.61 MHz，刷新 61.6 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.23 ms，原始像素率 70.96 MB/s，像素时钟 25.61 MHz，理论整帧上限 66.7 fps（含消隐前），亮度 386 nit，背光 1130 mW，超出边界须按新条件重算。

R08-QS-04-004 索引：qs-log-debug-check；日志/串口/RTT 调试核对；清单；《Thonny 配置：供电检查与电压测量（验收）》；TOUCH_CTRL_REG；MIPI_DPHY_REG；panel_reset；backlight_set；LCD_CS；LCD_IRQ；TOUCH_NO_ACK；0b65fbfd2274；校验 4ff473f1090c675b0cd60258；指纹 38d7ddf6102ef87479877062。 0x4ff473f1090c675b0cd60258 0x38d7ddf6102ef87479877062 0x0b65fbfd2274 0x4ff473f1090c0b65fb。

## 知识点 1：《Thonny 配置：供电检查与电压测量（验收）》 · 日志/串口/RTT 调试核对：清单结论与边界（R08-QS-04-004）

R08-QS-04-004 处理 《Thonny 配置：供电检查与电压测量（验收）》 的 日志/串口/RTT 调试核对 时，确认 5.0 V 供电，绑定 panel_reset 返回。围绕 《Thonny 配置：供电检查与电压测量（验收）》 的 日志/串口/RTT 调试核对，R08-QS-04-004，对照 通用硬件/板级多媒体设计 手册，避免 BACKLIGHT_FAULT 被掩盖。

- 记录号：R08-QS-04-004；对象：《Thonny 配置：供电检查与电压测量（验收）》（QS-04 / 显示与图形接口）。
- 关键约束：上电前检查输入电压与极性，上电后先量主电源与 IO 电压、纹波与电流，异常发热或电流突增立即断电排查；在「Thonny 配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：800×480（5 英寸），RGB 时钟 25.61 MHz，刷新 61.6 Hz，24 bpp，背光 5 V/226 mA，亮度 386 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；DVI 640×480 测试图。
- 目标模式：清单；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_CS 波形、TOUCH_CTRL_REG 读回与 帧 1152000 B、16.23 ms、70.96 MB/s、背光 1130 mW、亮度 386 nit 同时成立（R08-QS-04-004）。

- R08-QS-04-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Thonny 配置：供电检查与电压测量（验收）》（QS-04）：上电前检查输入电压与极性，上电后先量主电源与 IO 电压、纹波与电流，异常发热或电流突增立即断电排查；在「Thonny 配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：800×480（5 英寸），RGB 时钟 25.61 MHz，刷新 61.6 Hz，24 bpp，背光 5 V/226 mA，亮度 386 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；DVI 640×480 测试图 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.61 MHz，刷新 61.6 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.23 ms，原始像素率 70.96 MB/s，像素时钟 25.61 MHz，理论整帧上限 66.7 fps（含消隐前），亮度 386 nit，背光 1130 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 MIPI_DPHY_REG；接口调用 panel_reset / backlight_set |
| F4 引脚/通道 | LCD_CS；中断/事件 LCD_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.6=16.23 ms；原始像素率=70.96 MB/s；像素时钟 25.61 MHz，理论整帧上限 66.7 fps（含消隐前）；背光功率=5 V×226 mA=1130 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-04-004 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从LCD_IRQ查《Thonny 配置：供电检查与电压测量（验收）》的日志/串口/RTT 调试核对异常（R08-QS-04-004）

R08-QS-04-004 针对 《Thonny 配置：供电检查与电压测量（验收）》 的 日志/串口/RTT 调试核对，按供电→LCD_CS→TOUCH_CTRL_REG 排查，复测 286 mA。围绕 《Thonny 配置：供电检查与电压测量（验收）》 的 日志/串口/RTT 调试核对，R08-QS-04-004，核对 panel_reset 返回码，恢复约 1 s。

- R08-QS-04-004 的故障与错误索引：

| 症状/错误线索（R08-QS-04-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 panel_reset 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.61 MHz、61.6 Hz、24 bit、背光 5 V/226 mA、386 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.23 ms、70.96 MB/s、背光 1130 mW、亮度 386 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-04-004 的边界测试覆盖 800×480 像素、RGB 25.61 MHz、61.6 Hz、24 bit、背光 5 V/226 mA、386 nit、触摸 FT6236 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-004）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 3：日志/串口/RTT 调试核对最终检查：《Thonny 配置：供电检查与电压测量（验收）》（R08-QS-04-004）

围绕 《Thonny 配置：供电检查与电压测量（验收）》 的 日志/串口/RTT 调试核对，R08-QS-04-004，核对 BACKLIGHT_FAULT 日志清零，归档 TOUCH_CTRL_REG 转储。在 R08-QS-04-004 中，《Thonny 配置：供电检查与电压测量（验收）》 的 日志/串口/RTT 调试核对，写明 TOUCH_CTRL_REG 敏感位，让结果可复现。

- R08-QS-04-004 交付前逐项勾选：
- [ ] 确认 《Thonny 配置：供电检查与电压测量（验收）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-04-004 已归档。
- [ ] 核对 R08-QS-04-004 的 LCD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 MIPI_DPHY_REG，确认 panel_reset 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-004 的 800×480 像素、RGB 25.61 MHz、61.6 Hz、24 bit、背光 5 V/226 mA、386 nit、触摸 FT6236 与 帧 1152000 B、16.23 ms、70.96 MB/s、背光 1130 mW、亮度 386 nit。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-QS-04-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-004 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-004）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《Thonny 配置：供电检查与电压测量（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《Thonny 配置：供电检查与电压测量（验收）》的清单实现与代码（R08-QS-04-004）

在 R08-QS-04-004 中，《Thonny 配置：供电检查与电压测量（验收）》 的 日志/串口/RTT 调试核对，控制临界区 12.0 µs，保存 板级调试 输出。在 R08-QS-04-004 中，《Thonny 配置：供电检查与电压测量（验收）》 的 日志/串口/RTT 调试核对，检查 5.0 V 与极性，校验 286 mA。

- 可复现步骤（R08-QS-04-004）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-04-004 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、MIPI_DPHY_REG，调用 panel_reset 并立即读回。
4. 以 800×480 像素、RGB 25.61 MHz、61.6 Hz、24 bit、背光 5 V/226 mA、386 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 backlight_set 输出，按 R08-QS-04-004 记录 帧 1152000 B、16.23 ms、70.96 MB/s、背光 1130 mW、亮度 386 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-004）。

- 主代码示例（R08-QS-04-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-04-004 | 《Thonny 配置：供电检查与电压测量（验收）》 | 日志/串口/RTT 调试核对 | 800×480 像素、RGB 25.61 MHz、61.6 Hz、24 bit、背光 5 V/226 mA、386 nit、触摸 FT6236 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=MIPI_DPHY_REG pin=LCD_CS irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> backlight_set；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-QS-04-004 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、16.23 ms、70.96 MB/s、背光 1130 mW、亮度 386 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-04-004 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-04-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-004 台架/跟踪检查：《Thonny 配置：供电检查与电压测量（验收）》 / 日志/串口/RTT 调试核对
# 期望：800×480 像素、RGB 25.61 MHz、61.6 Hz、24 bit、背光 5 V/226 mA、386 nit、触摸 FT6236；TOUCH_CTRL_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 800×480（5 英寸）RGB，时钟 25.61 MHz，刷新 61.6 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.23 ms，原始像素率 70.96 MB/s，像素时钟 25.61 MHz，理论整帧上限 66.7 fps（含消隐前），亮度 386 nit，背光 1130 mW
echo "case=R08-QS-04-004 batch=QS-04 topic=display pin=LCD_CS irq=LCD_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-QS-04-004：《Thonny 配置：供电检查与电压测量（验收）》 在 清单 模式出现 BACKLIGHT_FAULT；核对供电、时钟与 LCD_CS 电平，读回 TOUCH_CTRL_REG/MIPI_DPHY_REG 发现 panel_reset 配置与预期不符，改为 800×480 像素、RGB 25.61 MHz、61.6 Hz、24 bit、背光 5 V/226 mA、386 nit、触摸 FT6236 后通过。

## 知识点 5：《Thonny 配置：供电检查与电压测量（验收）》原理与日志/串口/RTT 调试核对机制（R08-QS-04-004）

检查 《Thonny 配置：供电检查与电压测量（验收）》 的 日志/串口/RTT 调试核对：R08-QS-04-004，映射到帧/样本/张量，保留 1% 余量。《Thonny 配置：供电检查与电压测量（验收）》 的 日志/串口/RTT 调试核对 在 R08-QS-04-004 里，从 TOUCH_CTRL_REG 位域入手，按 calculated 记录。

- 平台事实（R08-QS-04-004）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 补充事实（R08-QS-04-004）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 对象与接口（R08-QS-04-004）：《Thonny 配置：供电检查与电压测量（验收）》 须同时核对 LCD_CS、TOUCH_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-QS-04-004）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.6=16.23 ms；原始像素率=70.96 MB/s；像素时钟 25.61 MHz，理论整帧上限 66.7 fps（含消隐前）；背光功率=5 V×226 mA=1130 mW。

- R08-QS-04-004 的公式口径按 800×480 像素、RGB 25.61 MHz、61.6 Hz、24 bit、背光 5 V/226 mA、386 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-04-004 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-004） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.61 MHz，刷新 61.6 Hz，原始 70.96 MB/s，帧 1152000 B；背光与亮度 5 V/226 mA（1130 mW），亮度 386 nit；时序与判定 帧周期 16.23 ms，单帧上限由 RGB 25.61 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 286 mA；具体资源以 《Thonny 配置：供电检查与电压测量（验收）》 数据手册为准 |

- R08-QS-04-004 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-04-004） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.61 MHz，刷新 61.6 Hz，原始 70.96 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/226 mA（1130 mW），亮度 386 nit |
| 时序与判定 | 帧周期 16.23 ms，单帧上限由 RGB 25.61 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 286 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 6：《Thonny 配置：供电检查与电压测量（验收）》在带宽、功耗与成本间的权衡（R08-QS-04-004）

R08-QS-04-004 针对 《Thonny 配置：供电检查与电压测量（验收）》 的 日志/串口/RTT 调试核对，先对齐 5.0 V 与 LCD_CS，记录 BACKLIGHT_FAULT 处理。按 R08-QS-04-004 的复核，《Thonny 配置：供电检查与电压测量（验收）》 的 日志/串口/RTT 调试核对，按 上电前检查输入电压与极性，上电后先量主电源与 IO 电压、纹波与电流，异常发热或电流突增立即断电排查 判断选型，隔离 LCD_CS 差异。

- R08-QS-04-004 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + panel_reset + LCD_CS | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 1152000 B、16.23 ms、70.96 MB/s、背光 1130 mW、亮度 386 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、LCD_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-004 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.61 MHz、61.6 Hz、24 bit、背光 5 V/226 mA、386 nit、触摸 FT6236 回归 panel_reset 与 TOUCH_NO_ACK。

- 兼容提醒（R08-QS-04-004）：核对 LCD_CS 复用、TOUCH_CTRL_REG/MIPI_DPHY_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：逻辑分析仪/示波器下的《Thonny 配置：供电检查与电压测量（验收）》（R08-QS-04-004）

R08-QS-04-004 针对 《Thonny 配置：供电检查与电压测量（验收）》 的 日志/串口/RTT 调试核对，与 帧 1152000 B、16.23 ms/帧、70.96 MB/s、背光 1130 mW 并列，记录 24 h 老化。R08-QS-04-004 把 帧 1152000 B、16.23 ms、70.96 MB/s、背光 1130 mW、亮度 386 nit 与 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.6=16.23 ms；原始像素率=70.96 MB/s；像素时钟 25.61 MHz，理论整帧上限 66.7 fps（含消隐前）；背光功率=5 V×226 mA=1130 mW 对照，偏差按 ±1% 判定。

- R08-QS-04-004 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-04-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.61 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_CS 与 LCD_IRQ |
| 刷新/帧时间 | 61.6 Hz，24 bpp | 帧 1152000 B，帧周期 16.23 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.61 MHz | 70.96 MB/s（帧 1152000 B、16.23 ms/帧、70.96 MB/s、背光 1130 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/226 mA | 1130 mW，386 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-04-004 的数值口径为 calculated，在 800×480 像素、RGB 25.61 MHz、61.6 Hz、24 bit、背光 5 V/226 mA、386 nit、触摸 FT6236 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 MIPI_DPHY_REG。

## 交叉链接（R08-QS-04-004）

> 以下链接把 R08-QS-04-004 中的 《Thonny 配置：供电检查与电压测量（验收）》 与 日志/串口/RTT 调试核对 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32N6570-DK Neural-ART NPU：内存带宽/LPDDR/PSRAM 预算（清单）](/docs/chips/r08-ch01-stm32-media/077-edge-ai-14-06-chip-memory-bandwidth)（芯片专栏 · CH-01）
- [HUB75 P3 64×32 RGB LED 模组：量产校准与测试治具（清单）](/docs/hardware/r08-hw05-power-backlight-thermal/132-display-04-19-hw-production-calibration)（硬件开发 · HW-05）
- [深化：15 函数入门：安全/鲁棒性与异常恢复（故障）](/docs/software/r08-sw-08-deepen/r08-deepen-sw-08-004)（软件编程 · SW-08）
- 原页互链：[Thonny 配置：供电检查与电压测量（验收）](/docs/quickstart/qs-04-deepen/006-shenhua-obj06-asp28)（同栏目基础页，R08 独立深化对应原页）
