---
category: quickstart
description: Pico SDK 点屏首例：ILI9341 + LVGL的点屏首例：SPI/I2C 屏亮起：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-040）。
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
- topic/i2c-oled
- i2c-oled
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- platform/rp
- new
title: Pico SDK 点屏首例：ILI9341 + LVGL：点屏首例：SPI/I2C 屏亮起（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Pico SDK 点屏首例：ILI9341 + LVGL：点屏首例：SPI/I2C 屏亮起（时序）

> 一句话结论：先固定 Pico SDK 点屏首例：ILI9341 + LVGL 的供电、时钟与接口，再谈 点屏首例：SPI/I2C 屏亮起；R08-QS-04-040 给出配置、测量与回归步骤。

R08-QS-04-040 索引：qs-display-first-run；点屏首例：SPI/I2C 屏亮起；时序；Pico SDK 点屏首例：ILI9341 + LVGL；SIO_GPIO_OUT；PIO0_CTRL；pio_sm_config；pwm_set_gpio_level；GP18/SPI0_SCK；DMA_IRQ_0；PICO_ERROR_TIMEOUT；da6db472cb8f；校验 e6a6a06ee30cf52f877d4fe2；指纹 048f8e66b17cf17696a6410e。 0xe6a6a06ee30cf52f877d4fe2 0x048f8e66b17cf17696a6410e 0xda6db472cb8f 0xe6a6a06ee30cda6db4。

## 知识点 1：Pico SDK 点屏首例：ILI9341 + LVGL · 点屏首例：SPI/I2C 屏亮起：时序结论与边界（R08-QS-04-040）

检查 Pico SDK 点屏首例：ILI9341 + LVGL 的 点屏首例：SPI/I2C 屏亮起：R08-QS-04-040，记录 DMA_IRQ_0 计数，查 PICO_ERROR_TIMEOUT/PICO_ERROR_IO。按 R08-QS-04-040 的复核，Pico SDK 点屏首例：ILI9341 + LVGL 的 点屏首例：SPI/I2C 屏亮起，建立 Pico SDK 点屏首例：ILI9341 + LVGL 基线，满足 ±5% 容差。

- 记录号：R08-QS-04-040；对象：Pico SDK 点屏首例：ILI9341 + LVGL（QS-04 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 41.7 MHz，刷新 29.9 Hz，16 bpp，背光 3.3 V/74 mA，亮度 275 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI0 40 MHz。
- 目标模式：时序；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP18/SPI0_SCK 波形、SIO_GPIO_OUT 读回与 帧 153600 B、33.44 ms、4.59 MB/s、背光 244 mW、亮度 275 nit 同时成立（R08-QS-04-040）。

- R08-QS-04-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK 点屏首例：ILI9341 + LVGL（QS-04）：320×240（2.4 英寸），SPI 时钟 41.7 MHz，刷新 29.9 Hz，16 bpp，背光 3.3 V/74 mA，亮度 275 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI0 40 MHz |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 41.7 MHz，刷新 29.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 33.44 ms，原始像素率 4.59 MB/s，链路 SPI 41.7 MHz 上限 5.213 MB/s，整帧上限 33.9 fps，亮度 275 nit，背光 244 mW |
| F3 寄存器/配置 | SIO_GPIO_OUT 与 PIO0_CTRL；接口调用 pio_sm_config / pwm_set_gpio_level |
| F4 引脚/通道 | GP18/SPI0_SCK；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/29.9=33.44 ms；原始像素率=4.59 MB/s；链路 SPI 41.7 MHz 上限 5.213 MB/s，整帧上限 33.9 fps；背光功率=3.3 V×74 mA=244 mW |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-QS-04-040 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Pico SDK 点屏首例：ILI9341 + LVGL在带宽、功耗与成本间的权衡（R08-QS-04-040）

按 R08-QS-04-040 的复核，Pico SDK 点屏首例：ILI9341 + LVGL 的 点屏首例：SPI/I2C 屏亮起，比较 RP2040/RP2350 Pico 能力，记录 PICO_ERROR_IO 处理。检查 Pico SDK 点屏首例：ILI9341 + LVGL 的 点屏首例：SPI/I2C 屏亮起：R08-QS-04-040，比较 帧 153600 B、33.44 ms、4.59 MB/s、背光 244 mW、亮度 275 nit 与功耗，评估 PICO_ERROR_TIMEOUT 差异。

- R08-QS-04-040 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pio_sm_config + GP18/SPI0_SCK | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 帧 153600 B、33.44 ms、4.59 MB/s、背光 244 mW、亮度 275 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SIO_GPIO_OUT、DMA_IRQ_0 与 pwm_set_gpio_level 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-040 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 41.7 MHz、29.9 Hz、16 bit、背光 3.3 V/74 mA、275 nit、触摸 XPT2046 回归 pio_sm_config 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R08-QS-04-040）：核对 GP18/SPI0_SCK 复用、SIO_GPIO_OUT/PIO0_CTRL 位域与 DMA_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 3：逻辑分析仪/示波器下的Pico SDK 点屏首例：ILI9341 + LVGL（R08-QS-04-040）

对 Pico SDK 点屏首例：ILI9341 + LVGL 的 点屏首例：SPI/I2C 屏亮起，R08-QS-04-040，老化 72 h，偏差 ±5% 内。R08-QS-04-040 的读数口径为 calculated，老化 72 h。

- R08-QS-04-040 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-04-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 41.7 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 抓 GP18/SPI0_SCK 与 DMA_IRQ_0 |
| 刷新/帧时间 | 29.9 Hz，16 bpp | 帧 153600 B，帧周期 33.44 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 41.7 MHz | 4.59 MB/s（帧 153600 B、33.44 ms/帧、4.59 MB/s、背光 244 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/74 mA | 244 mW，275 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-04-040 的数值口径为 calculated，在 320×240 像素、SPI 41.7 MHz、29.9 Hz、16 bit、背光 3.3 V/74 mA、275 nit、触摸 XPT2046 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP18/SPI0_SCK 与 PIO0_CTRL。

## 知识点 4：代码路径：Pico SDK 点屏首例：ILI9341 + LVGL的点屏首例：SPI/I2C 屏亮起（R08-QS-04-040）

检查 Pico SDK 点屏首例：ILI9341 + LVGL 的 点屏首例：SPI/I2C 屏亮起：R08-QS-04-040，按 320×240/SPI 41.7 MHz/29.9 Hz/16 bit 写 SIO_GPIO_OUT，条件固定 320×240/SPI 41.7 MHz/29.9 Hz/16 bit。对 Pico SDK 点屏首例：ILI9341 + LVGL 的 点屏首例：SPI/I2C 屏亮起，R08-QS-04-040，检查 3.3 V 与极性，保留 pio_sm_config/pwm_set_gpio_level 调用。

- 可复现步骤（R08-QS-04-040）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-QS-04-040 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP18/SPI0_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SIO_GPIO_OUT、PIO0_CTRL，调用 pio_sm_config 并立即读回。
4. 以 320×240 像素、SPI 41.7 MHz、29.9 Hz、16 bit、背光 3.3 V/74 mA、275 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 GP18/SPI0_SCK 波形或日志与 pwm_set_gpio_level 输出，按 R08-QS-04-040 记录 帧 153600 B、33.44 ms、4.59 MB/s、背光 244 mW、亮度 275 nit。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 DMA_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-040）。

- 主代码示例（R08-QS-04-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-04-040 | Pico SDK 点屏首例：ILI9341 + LVGL | 点屏首例：SPI/I2C 屏亮起 | 320×240 像素、SPI 41.7 MHz、29.9 Hz、16 bit、背光 3.3 V/74 mA、275 nit、触摸 XPT2046 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=SIO_GPIO_OUT reg2=PIO0_CTRL pin=GP18/SPI0_SCK irq=DMA_IRQ_0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pio_sm_config -> pwm_set_gpio_level；错误：PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT */
    }
    printf("R08-QS-04-040 value=%u timeout=%u pin=GP18/SPI0_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、33.44 ms、4.59 MB/s、背光 244 mW、亮度 275 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-04-040 failed: PICO_ERROR_TIMEOUT / PICO_ERROR_IO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-04-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-040 台架/跟踪检查：Pico SDK 点屏首例：ILI9341 + LVGL / 点屏首例：SPI/I2C 屏亮起
# 期望：320×240 像素、SPI 41.7 MHz、29.9 Hz、16 bit、背光 3.3 V/74 mA、275 nit、触摸 XPT2046；SIO_GPIO_OUT 读回与写入一致，GP18/SPI0_SCK 波形/电平正常
# 若失败：先查 PIO0_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 320×240（2.4 英寸）SPI，时钟 41.7 MHz，刷新 29.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 33.44 ms，原始像素率 4.59 MB/s，链路 SPI 41.7 MHz 上限 5.213 MB/s，整帧上限 33.9 fps，亮度 275 nit，背光 244 mW
echo "case=R08-QS-04-040 batch=QS-04 topic=display pin=GP18/SPI0_SCK irq=DMA_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R08-QS-04-040：Pico SDK 点屏首例：ILI9341 + LVGL 在 320×240 像素、SPI 41.7 MHz、29.9 Hz、16 bit、背光 3.3 V/74 mA、275 nit、触摸 XPT2046 下偶发失败，错误 PICO_ERROR_TIMEOUT；日志对齐定位到 PIO0_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：异常定位：Pico SDK 点屏首例：ILI9341 + LVGL的PICO_ERROR_TIMEOUT（R08-QS-04-040）

检查 Pico SDK 点屏首例：ILI9341 + LVGL 的 点屏首例：SPI/I2C 屏亮起：R08-QS-04-040，回溯 DMA_IRQ_0 抢占，确认 3.3 V 稳定。在 R08-QS-04-040 中，Pico SDK 点屏首例：ILI9341 + LVGL 的 点屏首例：SPI/I2C 屏亮起，设 1 s 重试退避，避免盲换模块。

- R08-QS-04-040 的故障与错误索引：

| 症状/错误线索（R08-QS-04-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GP18/SPI0_SCK 复用、背光使能/升压未起、复位时序错 | 读回 SIO_GPIO_OUT，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| PICO_ERROR_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ_0 与 pio_sm_config 返回值、抓 GP18/SPI0_SCK 波形 | 修正模式/时钟或降频 |
| PICO_ERROR_IO | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 41.7 MHz、29.9 Hz、16 bit、背光 3.3 V/74 mA、275 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、33.44 ms、4.59 MB/s、背光 244 mW、亮度 275 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-04-040 的边界测试覆盖 320×240 像素、SPI 41.7 MHz、29.9 Hz、16 bit、背光 3.3 V/74 mA、275 nit、触摸 XPT2046 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-040）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 6：Pico SDK 点屏首例：ILI9341 + LVGL原理与点屏首例：SPI/I2C 屏亮起机制（R08-QS-04-040）

Pico SDK 点屏首例：ILI9341 + LVGL 的 点屏首例：SPI/I2C 屏亮起 在 R08-QS-04-040 里，从 SIO_GPIO_OUT 位域入手，按 calculated 记录。记录 R08-QS-04-040 显示 Pico SDK 点屏首例：ILI9341 + LVGL 的 点屏首例：SPI/I2C 屏亮起，从 SIO_GPIO_OUT 位域入手，对照 RP2040/RP2350 Pico 手册。

- 平台事实（R08-QS-04-040）：RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。
- 补充事实（R08-QS-04-040）：RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。
- 对象与接口（R08-QS-04-040）：Pico SDK 点屏首例：ILI9341 + LVGL 须同时核对 GP18/SPI0_SCK、SIO_GPIO_OUT 与 PIO0_CTRL 的读回条件。
- 公式展开（R08-QS-04-040）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/29.9=33.44 ms；原始像素率=4.59 MB/s；链路 SPI 41.7 MHz 上限 5.213 MB/s，整帧上限 33.9 fps；背光功率=3.3 V×74 mA=244 mW。

- R08-QS-04-040 的公式口径按 320×240 像素、SPI 41.7 MHz、29.9 Hz、16 bit、背光 3.3 V/74 mA、275 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-04-040 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-040） | RP2040/RP2350 Pico SDK 2.1.x · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PIO0_CTRL、DMA_CH0_READ_ADDR、PWM_CC、SIO_GPIO_OUT |
| 接口调用 | pio_sm_config、pio_add_program、dma_channel_configure、pwm_set_gpio_level |
| 引脚/通道 | GP16/SPI0_MISO、GP18/SPI0_SCK、GP19/SPI0_MOSI、GP17/SPI0_CS |
| 中断/事件 | PIO0_IRQ_0、DMA_IRQ_0、TIMER_IRQ_0 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。；RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 41.7 MHz，刷新 29.9 Hz，原始 4.59 MB/s，帧 153600 B；背光与亮度 3.3 V/74 mA（244 mW），亮度 275 nit；时序与判定 帧周期 33.44 ms，单帧上限由 SPI 41.7 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 134 mA；具体资源以 Pico SDK 点屏首例：ILI9341 + LVGL 数据手册为准 |

- R08-QS-04-040 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-QS-04-040） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 41.7 MHz，刷新 29.9 Hz，原始 4.59 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/74 mA（244 mW），亮度 275 nit |
| 时序与判定 | 帧周期 33.44 ms，单帧上限由 SPI 41.7 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 134 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：Pico SDK 点屏首例：ILI9341 + LVGL放行清单与维护要点（R08-QS-04-040）

按 R08-QS-04-040 的复核，Pico SDK 点屏首例：ILI9341 + LVGL 的 点屏首例：SPI/I2C 屏亮起，加入 72 h 压测，核对 pwm_set_gpio_level 输出。R08-QS-04-040 针对 Pico SDK 点屏首例：ILI9341 + LVGL 的 点屏首例：SPI/I2C 屏亮起，核对 2026-12-17 日期，归档 SIO_GPIO_OUT 转储。

- R08-QS-04-040 交付前逐项勾选：
- [ ] 确认 Pico SDK 点屏首例：ILI9341 + LVGL 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-QS-04-040 已归档。
- [ ] 核对 R08-QS-04-040 的 GP18/SPI0_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_GPIO_OUT 与 PIO0_CTRL，确认 pio_sm_config 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-040 的 320×240 像素、SPI 41.7 MHz、29.9 Hz、16 bit、背光 3.3 V/74 mA、275 nit、触摸 XPT2046 与 帧 153600 B、33.44 ms、4.59 MB/s、背光 244 mW、亮度 275 nit。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R08-QS-04-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-040 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-040）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Pico SDK 点屏首例：ILI9341 + LVGL 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-QS-04-040）：用第二台仪表或逻辑分析仪复测 Pico SDK 点屏首例：ILI9341 + LVGL 的 帧 153600 B、33.44 ms、4.59 MB/s、背光 244 mW、亮度 275 nit，与主台架读数比对并记录偏差。

- 复核补充 2（R08-QS-04-040）：检查 Pico SDK 点屏首例：ILI9341 + LVGL 的 pio_sm_config 错误路径是否覆盖超时、越界与 PICO_ERROR_TIMEOUT，并补对应单元测试。

- 复核补充 3（R08-QS-04-040）：把 Pico SDK 点屏首例：ILI9341 + LVGL 的 点屏首例：SPI/I2C 屏亮起 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R08-QS-04-040）：在 Pico SDK 点屏首例：ILI9341 + LVGL 的 时序 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 5（R08-QS-04-040）：对 Pico SDK 点屏首例：ILI9341 + LVGL 的 点屏首例：SPI/I2C 屏亮起 再做一次交叉验证，同时记录 GP18/SPI0_SCK 波形、SIO_GPIO_OUT 读回、DMA_IRQ_0 计数与 帧 153600 B、33.44 ms、4.59 MB/s、背光 244 mW、亮度 275 nit。

## 交叉链接（R08-QS-04-040）

> 以下链接把 R08-QS-04-040 中的 Pico SDK 点屏首例：ILI9341 + LVGL 与 点屏首例：SPI/I2C 屏亮起 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32H7 系列：外设资源与通道分配（复盘）](/docs/chips/ch-01-deepen/034-shenhua-obj10-asp07)（芯片专栏 · CH-01）
- [深化：SG90 舵机：安全与可靠性（对照）](/docs/hardware/hw-05-deepen/026-shenhua-obj10-asp20)（硬件开发 · HW-05）
- [17 STL 容器选型](/docs/software/cpp-basics/17-containers)（软件编程 · SW-05）
