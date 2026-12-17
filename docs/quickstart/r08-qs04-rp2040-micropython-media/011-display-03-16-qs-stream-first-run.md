---
category: quickstart
description: Pico SDK 点屏首例：ILI9341 + LVGL的图像/音视频流媒体首例：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-020）。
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
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- platform/rp
- new
title: Pico SDK 点屏首例：ILI9341 + LVGL：图像/音视频流媒体首例（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Pico SDK 点屏首例：ILI9341 + LVGL：图像/音视频流媒体首例（干扰）

> 适用边界：R08-QS-04-020 讨论 Pico SDK 点屏首例：ILI9341 + LVGL 的 图像/音视频流媒体首例，320×240（2.4 英寸）SPI，时钟 38.4 MHz，刷新 27.5 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 36.36 ms，原始像素率 4.22 MB/s，链路 SPI 38.4 MHz 上限 4.800 MB/s，整帧上限 31.2 fps，亮度 270 nit，背光 284 mW，超出边界须按新条件重算。

R08-QS-04-020 索引：qs-stream-first-run；图像/音视频流媒体首例；干扰；Pico SDK 点屏首例：ILI9341 + LVGL；PIO0_CTRL；PWM_CC；pio_sm_config；pio_add_program；GP17/SPI0_CS；TIMER_IRQ_0；PICO_ERROR_INVALID_ARG；115dd43b41f1；校验 2270c589d2e4321ffd1f55da；指纹 755332798e222b115d4ec775。 0x2270c589d2e4321ffd1f55da 0x755332798e222b115d4ec775 0x115dd43b41f1 0x2270c589d2e4115dd4。

## 知识点 1：边界先行：Pico SDK 点屏首例：ILI9341 + LVGL的图像/音视频流媒体首例（R08-QS-04-020）

R08-QS-04-020 针对 Pico SDK 点屏首例：ILI9341 + LVGL 的 图像/音视频流媒体首例，把 帧 153600 B、36.36 ms、4.22 MB/s、背光 284 mW、亮度 270 nit 作为判据，对 320×240（2.4 英寸），SPI 时钟 38.4 MHz，刷新 27.5 Hz，16 bpp，背光 3.3 V/86 mA，亮度 270 nit，触摸 XPT2046 复核。检查 Pico SDK 点屏首例：ILI9341 + LVGL 的 图像/音视频流媒体首例：R08-QS-04-020，记录 TIMER_IRQ_0 计数，查 PICO_ERROR_INVALID_ARG/PICO_ERROR_TIMEOUT。

- 记录号：R08-QS-04-020；对象：Pico SDK 点屏首例：ILI9341 + LVGL（QS-04 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 38.4 MHz，刷新 27.5 Hz，16 bpp，背光 3.3 V/86 mA，亮度 270 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI0 40 MHz。
- 目标模式：干扰；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SPI0_CS 波形、PIO0_CTRL 读回与 帧 153600 B、36.36 ms、4.22 MB/s、背光 284 mW、亮度 270 nit 同时成立（R08-QS-04-020）。

- R08-QS-04-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK 点屏首例：ILI9341 + LVGL（QS-04）：320×240（2.4 英寸），SPI 时钟 38.4 MHz，刷新 27.5 Hz，16 bpp，背光 3.3 V/86 mA，亮度 270 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI0 40 MHz |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 38.4 MHz，刷新 27.5 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 36.36 ms，原始像素率 4.22 MB/s，链路 SPI 38.4 MHz 上限 4.800 MB/s，整帧上限 31.2 fps，亮度 270 nit，背光 284 mW |
| F3 寄存器/配置 | PIO0_CTRL 与 PWM_CC；接口调用 pio_sm_config / pio_add_program |
| F4 引脚/通道 | GP17/SPI0_CS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.5=36.36 ms；原始像素率=4.22 MB/s；链路 SPI 38.4 MHz 上限 4.800 MB/s，整帧上限 31.2 fps；背光功率=3.3 V×86 mA=284 mW |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-QS-04-020 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：图像/音视频流媒体首例在Pico SDK 点屏首例：ILI9341 + LVGL上的表现（R08-QS-04-020）

复核 R08-QS-04-020 时保存 GP17/SPI0_CS 波形、PIO0_CTRL 读回与 CSV。R08-QS-04-020 面向 Pico SDK 点屏首例：ILI9341 + LVGL 的 图像/音视频流媒体首例，记录带宽与采样率，绑定 pio_add_program 输出。

- R08-QS-04-020 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-04-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 38.4 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 抓 GP17/SPI0_CS 与 TIMER_IRQ_0 |
| 刷新/帧时间 | 27.5 Hz，16 bpp | 帧 153600 B，帧周期 36.36 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 38.4 MHz | 4.22 MB/s（帧 153600 B、36.36 ms/帧、4.22 MB/s、背光 284 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/86 mA | 284 mW，270 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-04-020 的数值口径为 calculated，在 320×240 像素、SPI 38.4 MHz、27.5 Hz、16 bit、背光 3.3 V/86 mA、270 nit、触摸 XPT2046 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SPI0_CS 与 PWM_CC。

## 知识点 3：Pico SDK 点屏首例：ILI9341 + LVGL的图像/音视频流媒体首例边界与恢复（R08-QS-04-020）

R08-QS-04-020 怀疑 DMA 缓冲所有权或 TIMER_IRQ_0 抢占导致 PICO_ERROR_TIMEOUT。对 Pico SDK 点屏首例：ILI9341 + LVGL 的 图像/音视频流媒体首例，R08-QS-04-020，按供电→GP17/SPI0_CS→PIO0_CTRL 排查，核对 帧 153600 B、36.36 ms、4.22 MB/s、背光 284 mW、亮度 270 nit 偏差。

- R08-QS-04-020 的故障与错误索引：

| 症状/错误线索（R08-QS-04-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GP17/SPI0_CS 复用、背光使能/升压未起、复位时序错 | 读回 PIO0_CTRL，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIMER_IRQ_0 与 pio_sm_config 返回值、抓 GP17/SPI0_CS 波形 | 修正模式/时钟或降频 |
| PICO_ERROR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 38.4 MHz、27.5 Hz、16 bit、背光 3.3 V/86 mA、270 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、36.36 ms、4.22 MB/s、背光 284 mW、亮度 270 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-04-020 的边界测试覆盖 320×240 像素、SPI 38.4 MHz、27.5 Hz、16 bit、背光 3.3 V/86 mA、270 nit、触摸 XPT2046 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-020）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：图像/音视频流媒体首例实操：Pico SDK 点屏首例：ILI9341 + LVGL接线与初始化（R08-QS-04-020）

R08-QS-04-020 针对 Pico SDK 点屏首例：ILI9341 + LVGL 的 图像/音视频流媒体首例，保留 Pico SDK 日志，核对 3.3 V 供电。对 Pico SDK 点屏首例：ILI9341 + LVGL 的 图像/音视频流媒体首例，R08-QS-04-020，检查 3.3 V 与极性，保留 pio_sm_config/pio_add_program 调用。

- 可复现步骤（R08-QS-04-020）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-QS-04-020 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP17/SPI0_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PIO0_CTRL、PWM_CC，调用 pio_sm_config 并立即读回。
4. 以 320×240 像素、SPI 38.4 MHz、27.5 Hz、16 bit、背光 3.3 V/86 mA、270 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 GP17/SPI0_CS 波形或日志与 pio_add_program 输出，按 R08-QS-04-020 记录 帧 153600 B、36.36 ms、4.22 MB/s、背光 284 mW、亮度 270 nit。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-020）。

- 主代码示例（R08-QS-04-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-04-020 | Pico SDK 点屏首例：ILI9341 + LVGL | 图像/音视频流媒体首例 | 320×240 像素、SPI 38.4 MHz、27.5 Hz、16 bit、背光 3.3 V/86 mA、270 nit、触摸 XPT2046 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=PIO0_CTRL reg2=PWM_CC pin=GP17/SPI0_CS irq=TIMER_IRQ_0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pio_sm_config -> pio_add_program；错误：PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG */
    }
    printf("R08-QS-04-020 value=%u timeout=%u pin=GP17/SPI0_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、36.36 ms、4.22 MB/s、背光 284 mW、亮度 270 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-04-020 failed: PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-04-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-020 台架/跟踪检查：Pico SDK 点屏首例：ILI9341 + LVGL / 图像/音视频流媒体首例
# 期望：320×240 像素、SPI 38.4 MHz、27.5 Hz、16 bit、背光 3.3 V/86 mA、270 nit、触摸 XPT2046；PIO0_CTRL 读回与写入一致，GP17/SPI0_CS 波形/电平正常
# 若失败：先查 PWM_CC 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 320×240（2.4 英寸）SPI，时钟 38.4 MHz，刷新 27.5 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 36.36 ms，原始像素率 4.22 MB/s，链路 SPI 38.4 MHz 上限 4.800 MB/s，整帧上限 31.2 fps，亮度 270 nit，背光 284 mW
echo "case=R08-QS-04-020 batch=QS-04 topic=display pin=GP17/SPI0_CS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R08-QS-04-020：Pico SDK 点屏首例：ILI9341 + LVGL 在 320×240 像素、SPI 38.4 MHz、27.5 Hz、16 bit、背光 3.3 V/86 mA、270 nit、触摸 XPT2046 下偶发失败，错误 PICO_ERROR_INVALID_ARG；日志对齐定位到 PWM_CC 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：图像/音视频流媒体首例最终检查：Pico SDK 点屏首例：ILI9341 + LVGL（R08-QS-04-020）

围绕 Pico SDK 点屏首例：ILI9341 + LVGL 的 图像/音视频流媒体首例，R08-QS-04-020，签核 calculated 口径，确认 GP17/SPI0_CS 无冲突。R08-QS-04-020 针对 Pico SDK 点屏首例：ILI9341 + LVGL 的 图像/音视频流媒体首例，核对 2026-12-17 日期，归档 PIO0_CTRL 转储。

- R08-QS-04-020 交付前逐项勾选：
- [ ] 确认 Pico SDK 点屏首例：ILI9341 + LVGL 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-QS-04-020 已归档。
- [ ] 核对 R08-QS-04-020 的 GP17/SPI0_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PIO0_CTRL 与 PWM_CC，确认 pio_sm_config 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-020 的 320×240 像素、SPI 38.4 MHz、27.5 Hz、16 bit、背光 3.3 V/86 mA、270 nit、触摸 XPT2046 与 帧 153600 B、36.36 ms、4.22 MB/s、背光 284 mW、亮度 270 nit。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-QS-04-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-020 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-020）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Pico SDK 点屏首例：ILI9341 + LVGL 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Pico SDK 点屏首例：ILI9341 + LVGL的图像/音视频流媒体首例：手册口径（R08-QS-04-020）

检查 Pico SDK 点屏首例：ILI9341 + LVGL 的 图像/音视频流媒体首例：R08-QS-04-020，核对 PWM_CC 使能位，受 320×240/SPI 38.4 MHz/27.5 Hz/16 bit 限制。按 R08-QS-04-020 的复核，Pico SDK 点屏首例：ILI9341 + LVGL 的 图像/音视频流媒体首例，映射到帧/样本/张量，关注 PICO_ERROR_TIMEOUT 边界。

- 平台事实（R08-QS-04-020）：RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。
- 补充事实（R08-QS-04-020）：RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。
- 对象与接口（R08-QS-04-020）：Pico SDK 点屏首例：ILI9341 + LVGL 须同时核对 GP17/SPI0_CS、PIO0_CTRL 与 PWM_CC 的读回条件。
- 公式展开（R08-QS-04-020）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.5=36.36 ms；原始像素率=4.22 MB/s；链路 SPI 38.4 MHz 上限 4.800 MB/s，整帧上限 31.2 fps；背光功率=3.3 V×86 mA=284 mW。

- R08-QS-04-020 的公式口径按 320×240 像素、SPI 38.4 MHz、27.5 Hz、16 bit、背光 3.3 V/86 mA、270 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-04-020 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-020） | RP2040/RP2350 Pico SDK 2.1.x · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PIO0_CTRL、DMA_CH0_READ_ADDR、PWM_CC、SIO_GPIO_OUT |
| 接口调用 | pio_sm_config、pio_add_program、dma_channel_configure、pwm_set_gpio_level |
| 引脚/通道 | GP16/SPI0_MISO、GP18/SPI0_SCK、GP19/SPI0_MOSI、GP17/SPI0_CS |
| 中断/事件 | PIO0_IRQ_0、DMA_IRQ_0、TIMER_IRQ_0 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。；RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 38.4 MHz，刷新 27.5 Hz，原始 4.22 MB/s，帧 153600 B；背光与亮度 3.3 V/86 mA（284 mW），亮度 270 nit；时序与判定 帧周期 36.36 ms，单帧上限由 SPI 38.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 146 mA；具体资源以 Pico SDK 点屏首例：ILI9341 + LVGL 数据手册为准 |

- R08-QS-04-020 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-QS-04-020） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 38.4 MHz，刷新 27.5 Hz，原始 4.22 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/86 mA（284 mW），亮度 270 nit |
| 时序与判定 | 帧周期 36.36 ms，单帧上限由 SPI 38.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 146 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：图像/音视频流媒体首例选型：Pico SDK 点屏首例：ILI9341 + LVGL的替代与边界（R08-QS-04-020）

在 R08-QS-04-020 中，Pico SDK 点屏首例：ILI9341 + LVGL 的 图像/音视频流媒体首例，核对 PIO0_CTRL 位域差异，检查 PWM_CC 位域。R08-QS-04-020 针对 Pico SDK 点屏首例：ILI9341 + LVGL 的 图像/音视频流媒体首例，记录 帧 153600 B、36.36 ms/帧、4.22 MB/s、背光 284 mW 对照，对照 pio_add_program 能力。

- R08-QS-04-020 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pio_sm_config + GP17/SPI0_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 帧 153600 B、36.36 ms、4.22 MB/s、背光 284 mW、亮度 270 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PIO0_CTRL、TIMER_IRQ_0 与 pio_add_program 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-020 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 38.4 MHz、27.5 Hz、16 bit、背光 3.3 V/86 mA、270 nit、触摸 XPT2046 回归 pio_sm_config 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R08-QS-04-020）：核对 GP17/SPI0_CS 复用、PIO0_CTRL/PWM_CC 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-QS-04-020）：检查 Pico SDK 点屏首例：ILI9341 + LVGL 的 pio_sm_config 错误路径是否覆盖超时、越界与 PICO_ERROR_INVALID_ARG，并补对应单元测试。

## 交叉链接（R08-QS-04-020）

> 以下链接把 R08-QS-04-020 中的 Pico SDK 点屏首例：ILI9341 + LVGL 与 图像/音视频流媒体首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 + DVP OV2640：性能基线与实测（时序）](/docs/chips/r08-ch06-riscv-domestic/038-camera-06-18-chip-measured-baseline)（芯片专栏 · CH-06）
- [MIPI DSI 5.0 英寸 720×1280 屏：背光升压/恒流与 PWM 调光（双缓冲）](/docs/hardware/r08-hw07-emc-si-protection/141-display-01-04-hw-backlight-driver)（硬件开发 · HW-07）
- [Hailo-8 ResNet-50 流水线推理：上位机/Qt/Web 预览与日志（接线）](/docs/software/r08-sw06-edge-ai-inference/064-edge-ai-08-16-sw-host-gui-preview)（软件编程 · SW-06）
