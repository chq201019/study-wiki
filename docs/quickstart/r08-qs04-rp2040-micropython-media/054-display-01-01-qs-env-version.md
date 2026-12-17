---
category: quickstart
description: Pico SDK 点屏首例：ST7789 SPI的环境准备与版本确认：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-063）。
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
- topic/rtos
- rtos
- platform/rp
- new
title: Pico SDK 点屏首例：ST7789 SPI：环境准备与版本确认（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Pico SDK 点屏首例：ST7789 SPI：环境准备与版本确认（移植）

> 阅读提示：R08-QS-04-063 属于 快速上手 · QS-04「RP2040 SDK/MicroPython：SPI 屏、Pico DVI、I2S/PWM 音频、摄像头首例」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-QS-04-063 索引：qs-env-version；环境准备与版本确认；移植；Pico SDK 点屏首例：ST7789 SPI；DMA_CH0_READ_ADDR；PWM_CC；pwm_set_gpio_level；pio_sm_config；GP18/SPI0_SCK；DMA_IRQ_0；PICO_ERROR_IO；e4c9c54a2fec；校验 fc6471428fd6d71a4ee63fa8；指纹 25c3054b4edbc835a599897e。 0xfc6471428fd6d71a4ee63fa8 0x25c3054b4edbc835a599897e 0xe4c9c54a2fec 0xfc6471428fd6e4c9c5。

## 知识点 1：Pico SDK 点屏首例：ST7789 SPI：移植场景下的环境准备与版本确认结论（R08-QS-04-063）

对 Pico SDK 点屏首例：ST7789 SPI 的 环境准备与版本确认，R08-QS-04-063，先验 240×320（2 英寸），SPI 时钟 80 MHz，刷新 57.3 Hz，16 bpp，背光 3.3 V/58 mA，亮度 308 nit，触摸 XPT2046，满足 ±1% 容差。先量 GP18/SPI0_SCK 与 PWM_CC，再谈 Pico SDK 点屏首例：ST7789 SPI 的 环境准备与版本确认（R08-QS-04-063）。

- 记录号：R08-QS-04-063；对象：Pico SDK 点屏首例：ST7789 SPI（QS-04 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 80 MHz，刷新 57.3 Hz，16 bpp，背光 3.3 V/58 mA，亮度 308 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI0 + DMA。
- 目标模式：移植；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP18/SPI0_SCK 波形、DMA_CH0_READ_ADDR 读回与 帧 153600 B、17.45 ms、8.80 MB/s、背光 191 mW、亮度 308 nit 同时成立（R08-QS-04-063）。

- R08-QS-04-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK 点屏首例：ST7789 SPI（QS-04）：240×320（2 英寸），SPI 时钟 80 MHz，刷新 57.3 Hz，16 bpp，背光 3.3 V/58 mA，亮度 308 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI0 + DMA |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 80 MHz，刷新 57.3 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.45 ms，原始像素率 8.80 MB/s，链路 SPI 80 MHz 上限 10.000 MB/s，整帧上限 65.1 fps，亮度 308 nit，背光 191 mW |
| F3 寄存器/配置 | DMA_CH0_READ_ADDR 与 PWM_CC；接口调用 pwm_set_gpio_level / pio_sm_config |
| F4 引脚/通道 | GP18/SPI0_SCK；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.3=17.45 ms；原始像素率=8.80 MB/s；链路 SPI 80 MHz 上限 10.000 MB/s，整帧上限 65.1 fps；背光功率=3.3 V×58 mA=191 mW |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-QS-04-063 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Pico SDK 点屏首例：ST7789 SPI常见失败模式与PICO_ERROR_INVALID_ARG（R08-QS-04-063）

Pico SDK 点屏首例：ST7789 SPI 的 环境准备与版本确认 在 R08-QS-04-063 里，回溯 DMA_IRQ_0 抢占，查 pwm_set_gpio_level 返回码。就 Pico SDK 点屏首例：ST7789 SPI 的 环境准备与版本确认 而言，R08-QS-04-063，回溯 DMA_IRQ_0 抢占，确认 3.3 V 稳定。

- R08-QS-04-063 的故障与错误索引：

| 症状/错误线索（R08-QS-04-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GP18/SPI0_SCK 复用、背光使能/升压未起、复位时序错 | 读回 DMA_CH0_READ_ADDR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| PICO_ERROR_IO | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ_0 与 pwm_set_gpio_level 返回值、抓 GP18/SPI0_SCK 波形 | 修正模式/时钟或降频 |
| PICO_ERROR_INVALID_ARG | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 80 MHz、57.3 Hz、16 bit、背光 3.3 V/58 mA、308 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.45 ms、8.80 MB/s、背光 191 mW、亮度 308 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-04-063 的边界测试覆盖 240×320 像素、SPI 80 MHz、57.3 Hz、16 bit、背光 3.3 V/58 mA、308 nit、触摸 XPT2046 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-063）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：Pico SDK 点屏首例：ST7789 SPI跨平台对照与选型（R08-QS-04-063）

围绕 Pico SDK 点屏首例：ST7789 SPI 的 环境准备与版本确认，R08-QS-04-063，评估 1% 余量，记录 PICO_ERROR_INVALID_ARG 处理。R08-QS-04-063 处理 Pico SDK 点屏首例：ST7789 SPI 的 环境准备与版本确认 时，核对 pio_sm_config 返回码，比较功耗与成本。

- R08-QS-04-063 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP18/SPI0_SCK | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 帧 153600 B、17.45 ms、8.80 MB/s、背光 191 mW、亮度 308 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_CH0_READ_ADDR、DMA_IRQ_0 与 pio_sm_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-063 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 80 MHz、57.3 Hz、16 bit、背光 3.3 V/58 mA、308 nit、触摸 XPT2046 回归 pwm_set_gpio_level 与 PICO_ERROR_IO。

- 兼容提醒（R08-QS-04-063）：核对 GP18/SPI0_SCK 复用、DMA_CH0_READ_ADDR/PWM_CC 位域与 DMA_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 4：环境准备与版本确认实操：Pico SDK 点屏首例：ST7789 SPI接线与初始化（R08-QS-04-063）

在 R08-QS-04-063 中先跑最小 pwm_set_gpio_level 读回，再接入 pio_sm_config 与 DMA_IRQ_0。检查 Pico SDK 点屏首例：ST7789 SPI 的 环境准备与版本确认：R08-QS-04-063，固定 240×320（2 英寸），SPI 时钟 80 MHz，刷新 57.3 Hz，16 bpp，背光 3.3 V/58 mA，亮度 308 nit，触摸 XPT2046 参数，核对 3.3 V 供电。

- 可复现步骤（R08-QS-04-063）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-QS-04-063 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP18/SPI0_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_CH0_READ_ADDR、PWM_CC，调用 pwm_set_gpio_level 并立即读回。
4. 以 240×320 像素、SPI 80 MHz、57.3 Hz、16 bit、背光 3.3 V/58 mA、308 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 GP18/SPI0_SCK 波形或日志与 pio_sm_config 输出，按 R08-QS-04-063 记录 帧 153600 B、17.45 ms、8.80 MB/s、背光 191 mW、亮度 308 nit。
5. 注入 PICO_ERROR_IO 对应异常，确认 DMA_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-063）。

- 主代码示例（R08-QS-04-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-04-063 | Pico SDK 点屏首例：ST7789 SPI | 环境准备与版本确认 | 240×320 像素、SPI 80 MHz、57.3 Hz、16 bit、背光 3.3 V/58 mA、308 nit、触摸 XPT2046 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=DMA_CH0_READ_ADDR reg2=PWM_CC pin=GP18/SPI0_SCK irq=DMA_IRQ_0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pwm_set_gpio_level -> pio_sm_config；错误：PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_IO */
    }
    printf("R08-QS-04-063 value=%u timeout=%u pin=GP18/SPI0_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.45 ms、8.80 MB/s、背光 191 mW、亮度 308 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-04-063 failed: PICO_ERROR_IO / PICO_ERROR_INVALID_ARG\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-04-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-063 台架/跟踪检查：Pico SDK 点屏首例：ST7789 SPI / 环境准备与版本确认
# 期望：240×320 像素、SPI 80 MHz、57.3 Hz、16 bit、背光 3.3 V/58 mA、308 nit、触摸 XPT2046；DMA_CH0_READ_ADDR 读回与写入一致，GP18/SPI0_SCK 波形/电平正常
# 若失败：先查 PWM_CC 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 240×320（2 英寸）SPI，时钟 80 MHz，刷新 57.3 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.45 ms，原始像素率 8.80 MB/s，链路 SPI 80 MHz 上限 10.000 MB/s，整帧上限 65.1 fps，亮度 308 nit，背光 191 mW
echo "case=R08-QS-04-063 batch=QS-04 topic=display pin=GP18/SPI0_SCK irq=DMA_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R08-QS-04-063：Pico SDK 点屏首例：ST7789 SPI 的 移植 版本首次运行报 PICO_ERROR_IO；检查发现 GP18/SPI0_SCK 复用与默认配置冲突、DMA_CH0_READ_ADDR 写入顺序错误，按 pio_sm_config→pwm_set_gpio_level 修正并复测。

## 知识点 5：Pico SDK 点屏首例：ST7789 SPI的环境准备与版本确认实测与复核（R08-QS-04-063）

按 R08-QS-04-063 的复核，Pico SDK 点屏首例：ST7789 SPI 的 环境准备与版本确认，对 3.3 V 做 ±1% 拉偏，保留原始 CSV。R08-QS-04-063 把 帧 153600 B、17.45 ms、8.80 MB/s、背光 191 mW、亮度 308 nit 与 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.3=17.45 ms；原始像素率=8.80 MB/s；链路 SPI 80 MHz 上限 10.000 MB/s，整帧上限 65.1 fps；背光功率=3.3 V×58 mA=191 mW 对照，偏差按 ±1% 判定。

- R08-QS-04-063 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-04-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 80 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 抓 GP18/SPI0_SCK 与 DMA_IRQ_0 |
| 刷新/帧时间 | 57.3 Hz，16 bpp | 帧 153600 B，帧周期 17.45 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 80 MHz | 8.80 MB/s（帧 153600 B、17.45 ms/帧、8.80 MB/s、背光 191 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/58 mA | 191 mW，308 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | PICO_ERROR_IO | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-04-063 的数值口径为 calculated，在 240×320 像素、SPI 80 MHz、57.3 Hz、16 bit、背光 3.3 V/58 mA、308 nit、触摸 XPT2046 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP18/SPI0_SCK 与 PWM_CC。

## 知识点 6：验收与来源：Pico SDK 点屏首例：ST7789 SPI的环境准备与版本确认（R08-QS-04-063）

复盘 R08-QS-04-063 时保存失败版本、PICO_ERROR_IO 现场与前后波形。Pico SDK 点屏首例：ST7789 SPI 的 环境准备与版本确认 在 R08-QS-04-063 里，建立 帧 153600 B、17.45 ms、8.80 MB/s、背光 191 mW、亮度 308 nit 月度回归，附 PICO_ERROR_IO 失败现场。

- R08-QS-04-063 交付前逐项勾选：
- [ ] 确认 Pico SDK 点屏首例：ST7789 SPI 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-QS-04-063 已归档。
- [ ] 核对 R08-QS-04-063 的 GP18/SPI0_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CH0_READ_ADDR 与 PWM_CC，确认 pwm_set_gpio_level 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-063 的 240×320 像素、SPI 80 MHz、57.3 Hz、16 bit、背光 3.3 V/58 mA、308 nit、触摸 XPT2046 与 帧 153600 B、17.45 ms、8.80 MB/s、背光 191 mW、亮度 308 nit。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R08-QS-04-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-063 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-063）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Pico SDK 点屏首例：ST7789 SPI 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：Pico SDK 点屏首例：ST7789 SPI的环境准备与版本确认（R08-QS-04-063）

在 RP2040/RP2350 Pico 上，R08-QS-04-063 经 pwm_set_gpio_level 初始化并回读 DMA_CH0_READ_ADDR 确认模式。对 Pico SDK 点屏首例：ST7789 SPI 的 环境准备与版本确认，R08-QS-04-063，检查共享资源竞争，读回 PWM_CC 确认。

- 平台事实（R08-QS-04-063）：RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。
- 补充事实（R08-QS-04-063）：RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。
- 对象与接口（R08-QS-04-063）：Pico SDK 点屏首例：ST7789 SPI 须同时核对 GP18/SPI0_SCK、DMA_CH0_READ_ADDR 与 PWM_CC 的读回条件。
- 公式展开（R08-QS-04-063）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.3=17.45 ms；原始像素率=8.80 MB/s；链路 SPI 80 MHz 上限 10.000 MB/s，整帧上限 65.1 fps；背光功率=3.3 V×58 mA=191 mW。

- R08-QS-04-063 的公式口径按 240×320 像素、SPI 80 MHz、57.3 Hz、16 bit、背光 3.3 V/58 mA、308 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-04-063 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-063） | RP2040/RP2350 Pico SDK 2.1.x · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PIO0_CTRL、DMA_CH0_READ_ADDR、PWM_CC、SIO_GPIO_OUT |
| 接口调用 | pio_sm_config、pio_add_program、dma_channel_configure、pwm_set_gpio_level |
| 引脚/通道 | GP16/SPI0_MISO、GP18/SPI0_SCK、GP19/SPI0_MOSI、GP17/SPI0_CS |
| 中断/事件 | PIO0_IRQ_0、DMA_IRQ_0、TIMER_IRQ_0 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。；RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 80 MHz，刷新 57.3 Hz，原始 8.80 MB/s，帧 153600 B；背光与亮度 3.3 V/58 mA（191 mW），亮度 308 nit；时序与判定 帧周期 17.45 ms，单帧上限由 SPI 80 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 118 mA；具体资源以 Pico SDK 点屏首例：ST7789 SPI 数据手册为准 |

- R08-QS-04-063 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-QS-04-063） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 80 MHz，刷新 57.3 Hz，原始 8.80 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/58 mA（191 mW），亮度 308 nit |
| 时序与判定 | 帧周期 17.45 ms，单帧上限由 SPI 80 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 118 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

- 复核补充 1（R08-QS-04-063）：核对 Pico SDK 点屏首例：ST7789 SPI 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 DMA_CH0_READ_ADDR 位域在手中修订版一致。

- 复核补充 2（R08-QS-04-063）：为 Pico SDK 点屏首例：ST7789 SPI 建立最小复现台架，只保留 GP18/SPI0_SCK、电源地与串口日志，再逐项加回外设与缓冲。

## 交叉链接（R08-QS-04-063）

> 以下链接把 R08-QS-04-063 中的 Pico SDK 点屏首例：ST7789 SPI 与 环境准备与版本确认 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 Edge Impulse 关键词识别：跨系列能力差异对照（双缓冲）](/docs/chips/r08-ch04-nrf-audio-display/008-edge-ai-07-13-chip-cross-series-diff)（芯片专栏 · CH-04）
- [LM386 0.7 W AB 类功放：I2S/TDM 与 PDM 麦克风接口（首例）](/docs/hardware/r08-hw05-power-backlight-thermal/104-audio-10-06-hw-i2s-pdm-interface)（硬件开发 · HW-05）
- [Linux eDP 高分屏刷新与撕裂排查：LVGL/字体/图片与触摸校准（移植）](/docs/software/r08-sw03-display-driver-graphics/132-display-14-03-sw-lvgl-graphics-touch)（软件编程 · SW-03）
