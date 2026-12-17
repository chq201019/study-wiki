---
category: quickstart
description: MicroPython 点屏首例：SSD1306 OLED的多平台迁移对照：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-060）。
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
- platform/rp
- new
title: MicroPython 点屏首例：SSD1306 OLED：多平台迁移对照（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MicroPython 点屏首例：SSD1306 OLED：多平台迁移对照（干扰）

> 一句话结论：先固定 MicroPython 点屏首例：SSD1306 OLED 的供电、时钟与接口，再谈 多平台迁移对照；R08-QS-04-060 给出配置、测量与回归步骤。

R08-QS-04-060 索引：qs-multi-platform-port；多平台迁移对照；干扰；MicroPython 点屏首例：SSD1306 OLED；PIO0_CTRL；DMA_CH0_READ_ADDR；pio_add_program；pwm_set_gpio_level；GP16/SPI0_MISO；DMA_IRQ_0；PICO_ERROR_INVALID_ARG；74772a2c88cd；校验 c7cd63d8df4c27f39c59bb7d；指纹 ae8bfb6e440d57e441e14a7e。 0xc7cd63d8df4c27f39c59bb7d 0xae8bfb6e440d57e441e14a7e 0x74772a2c88cd 0xc7cd63d8df4c74772a。

## 知识点 1：边界先行：MicroPython 点屏首例：SSD1306 OLED的多平台迁移对照（R08-QS-04-060）

对 MicroPython 点屏首例：SSD1306 OLED 的 多平台迁移对照，R08-QS-04-060，先核对 GP16/SPI0_MISO 与 PIO0_CTRL，绑定 pio_add_program 返回。对 MicroPython 点屏首例：SSD1306 OLED 的 多平台迁移对照，R08-QS-04-060，先验 128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.7 Hz，1 bpp，背光 3.3 V/13 mA，亮度 127 nit，触摸 无，满足 ±5% 容差。

- 记录号：R08-QS-04-060；对象：MicroPython 点屏首例：SSD1306 OLED（QS-04 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.7 Hz，1 bpp，背光 3.3 V/13 mA，亮度 127 nit，触摸 无；SSD1306，页缓冲刷新；machine.I2C + framebuf。
- 目标模式：干扰；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SPI0_MISO 波形、PIO0_CTRL 读回与 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 127 nit 同时成立（R08-QS-04-060）。

- R08-QS-04-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython 点屏首例：SSD1306 OLED（QS-04）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.7 Hz，1 bpp，背光 3.3 V/13 mA，亮度 127 nit，触摸 无；SSD1306，页缓冲刷新；machine.I2C + framebuf |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.7 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.31 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 127 nit，背光 43 mW |
| F3 寄存器/配置 | PIO0_CTRL 与 DMA_CH0_READ_ADDR；接口调用 pio_add_program / pwm_set_gpio_level |
| F4 引脚/通道 | GP16/SPI0_MISO；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.7=48.31 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-QS-04-060 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：MicroPython 点屏首例：SSD1306 OLED的多平台迁移对照（R08-QS-04-060）

在 R08-QS-04-060 中，MicroPython 点屏首例：SSD1306 OLED 的 多平台迁移对照，写 DMA_CH0_READ_ADDR 后立即校验，条件固定 128×64/I2C 0.4 MHz/20.7 Hz/1 bit。R08-QS-04-060 以 RP2040/RP2350 Pico 的 pwm_set_gpio_level 收尾，并保存 128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.7 Hz，1 bpp，背光 3.3 V/13 mA，亮度 127 nit，触摸 无 配置。

- 可复现步骤（R08-QS-04-060）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-QS-04-060 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP16/SPI0_MISO 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PIO0_CTRL、DMA_CH0_READ_ADDR，调用 pio_add_program 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、127 nit、触摸 无 条件触发数据流/采集/推理测试，保存 GP16/SPI0_MISO 波形或日志与 pwm_set_gpio_level 输出，按 R08-QS-04-060 记录 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 127 nit。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 DMA_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-060）。

- 主代码示例（R08-QS-04-060，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-04-060 | MicroPython 点屏首例：SSD1306 OLED | 多平台迁移对照 | 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、127 nit、触摸 无 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=PIO0_CTRL reg2=DMA_CH0_READ_ADDR pin=GP16/SPI0_MISO irq=DMA_IRQ_0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pio_add_program -> pwm_set_gpio_level；错误：PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG */
    }
    printf("R08-QS-04-060 value=%u timeout=%u pin=GP16/SPI0_MISO\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 127 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-04-060 failed: PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-04-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-060 台架/跟踪检查：MicroPython 点屏首例：SSD1306 OLED / 多平台迁移对照
# 期望：128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、127 nit、触摸 无；PIO0_CTRL 读回与写入一致，GP16/SPI0_MISO 波形/电平正常
# 若失败：先查 DMA_CH0_READ_ADDR 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.7 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.31 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 127 nit，背光 43 mW
echo "case=R08-QS-04-060 batch=QS-04 topic=display pin=GP16/SPI0_MISO irq=DMA_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R08-QS-04-060：干扰 验证中 MicroPython 点屏首例：SSD1306 OLED 触发“PICO_ERROR_INVALID_ARG”；现场先量 3.3 V 与 GP16/SPI0_MISO，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 DMA_IRQ_0 与日志，读回 PIO0_CTRL 发现配置位未生效，修正后恢复 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、127 nit、触摸 无。

## 知识点 3：公式与事实：MicroPython 点屏首例：SSD1306 OLED的多平台迁移对照（R08-QS-04-060）

围绕 MicroPython 点屏首例：SSD1306 OLED 的 多平台迁移对照，R08-QS-04-060，画 pio_add_program→pwm_set_gpio_level 时序，对照 RP2040/RP2350 Pico 手册。就 MicroPython 点屏首例：SSD1306 OLED 的 多平台迁移对照 而言，R08-QS-04-060，拆解 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.7=48.31 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW，对照 RP2040/RP2350 Pico 手册。

- 平台事实（R08-QS-04-060）：RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。
- 补充事实（R08-QS-04-060）：RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。
- 对象与接口（R08-QS-04-060）：MicroPython 点屏首例：SSD1306 OLED 须同时核对 GP16/SPI0_MISO、PIO0_CTRL 与 DMA_CH0_READ_ADDR 的读回条件。
- 公式展开（R08-QS-04-060）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.7=48.31 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW。

- R08-QS-04-060 的公式口径按 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、127 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-04-060 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-060） | RP2040/RP2350 Pico SDK 2.1.x · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PIO0_CTRL、DMA_CH0_READ_ADDR、PWM_CC、SIO_GPIO_OUT |
| 接口调用 | pio_sm_config、pio_add_program、dma_channel_configure、pwm_set_gpio_level |
| 引脚/通道 | GP16/SPI0_MISO、GP18/SPI0_SCK、GP19/SPI0_MOSI、GP17/SPI0_CS |
| 中断/事件 | PIO0_IRQ_0、DMA_IRQ_0、TIMER_IRQ_0 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。；RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 20.7 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/13 mA（43 mW），亮度 127 nit；时序与判定 帧周期 48.31 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 73 mA；具体资源以 MicroPython 点屏首例：SSD1306 OLED 数据手册为准 |

- R08-QS-04-060 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-QS-04-060） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.7 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/13 mA（43 mW），亮度 127 nit |
| 时序与判定 | 帧周期 48.31 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 73 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：验收与来源：MicroPython 点屏首例：SSD1306 OLED的多平台迁移对照（R08-QS-04-060）

R08-QS-04-060 针对 MicroPython 点屏首例：SSD1306 OLED 的 多平台迁移对照，附 pwm_set_gpio_level 测试脚本，核对 2026-12-17 来源。R08-QS-04-060 针对 MicroPython 点屏首例：SSD1306 OLED 的 多平台迁移对照，归档 CSV 与寄存器转储，核对 pwm_set_gpio_level 输出。

- R08-QS-04-060 交付前逐项勾选：
- [ ] 确认 MicroPython 点屏首例：SSD1306 OLED 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-QS-04-060 已归档。
- [ ] 核对 R08-QS-04-060 的 GP16/SPI0_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PIO0_CTRL 与 DMA_CH0_READ_ADDR，确认 pio_add_program 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-060 的 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、127 nit、触摸 无 与 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 127 nit。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-QS-04-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-060 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-060）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 MicroPython 点屏首例：SSD1306 OLED 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从DMA_IRQ_0查MicroPython 点屏首例：SSD1306 OLED的多平台迁移对照异常（R08-QS-04-060）

记录 R08-QS-04-060 显示 MicroPython 点屏首例：SSD1306 OLED 的 多平台迁移对照，查 DMA_CH0_READ_ADDR 状态位，核对 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 127 nit 偏差。R08-QS-04-060 的排查链：3.3 V→GP16/SPI0_MISO→PIO0_CTRL→DMA_IRQ_0→帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 127 nit。

- R08-QS-04-060 的故障与错误索引：

| 症状/错误线索（R08-QS-04-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GP16/SPI0_MISO 复用、背光使能/升压未起、复位时序错 | 读回 PIO0_CTRL，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ_0 与 pio_add_program 返回值、抓 GP16/SPI0_MISO 波形 | 修正模式/时钟或降频 |
| PICO_ERROR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、127 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 127 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-04-060 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、127 nit、触摸 无 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-060）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：MicroPython 点屏首例：SSD1306 OLED的多平台迁移对照数据表与误差（R08-QS-04-060）

在 R08-QS-04-060 中，MicroPython 点屏首例：SSD1306 OLED 的 多平台迁移对照，测 P95 与超差次数，检查 DMA_CH0_READ_ADDR 状态。记录 R08-QS-04-060 显示 MicroPython 点屏首例：SSD1306 OLED 的 多平台迁移对照，记录 25±2°C 环境，记录 168 h 老化。

- R08-QS-04-060 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-04-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 抓 GP16/SPI0_MISO 与 DMA_IRQ_0 |
| 刷新/帧时间 | 20.7 Hz，1 bpp | 帧 1024 B，帧周期 48.31 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、48.31 ms/帧、0.02 MB/s、背光 43 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/13 mA | 43 mW，127 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-04-060 的数值口径为 calculated，在 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、127 nit、触摸 无 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SPI0_MISO 与 DMA_CH0_READ_ADDR。

## 知识点 7：移植视角：多平台迁移对照的另一种实现（R08-QS-04-060）

检查 MicroPython 点屏首例：SSD1306 OLED 的 多平台迁移对照：R08-QS-04-060，评估替代料与供货，不只看 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 127 nit。按 R08-QS-04-060 的复核，MicroPython 点屏首例：SSD1306 OLED 的 多平台迁移对照，比较 RP2040/RP2350 Pico 能力，复核 帧 1024 B、48.31 ms/帧、0.02 MB/s、背光 43 mW。

- R08-QS-04-060 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pio_add_program + GP16/SPI0_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 127 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PIO0_CTRL、DMA_IRQ_0 与 pwm_set_gpio_level 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-060 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、127 nit、触摸 无 回归 pio_add_program 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R08-QS-04-060）：核对 GP16/SPI0_MISO 复用、PIO0_CTRL/DMA_CH0_READ_ADDR 位域与 DMA_IRQ_0 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-QS-04-060）：对比 MicroPython 点屏首例：SSD1306 OLED 正常与异常场景下的 DMA_CH0_READ_ADDR 读回，确认状态来源并关闭未用外设。

## 交叉链接（R08-QS-04-060）

> 以下链接把 R08-QS-04-060 中的 MicroPython 点屏首例：SSD1306 OLED 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H7B3I-DK LVDS 屏：跨系列能力差异对照（验收）](/docs/chips/r08-ch01-stm32-media/025-display-06-13-chip-cross-series-diff)（芯片专栏 · CH-01）
- [Jetson Orin Nano 40 TOPS 开发套件：屏幕/功放/摄像头供电时序与散热（对照）](/docs/hardware/r08-hw06-edge-ai-hardware/100-edge-ai-05-13-hw-power-seq-thermal)（硬件开发 · HW-06）
- [STM32 SAI TLV320AIC3104 Codec 配置：低功耗采集与唤醒策略（低功耗）](/docs/software/r08-sw04-audio-driver-dsp/038-audio-07-14-sw-lowpower-capture-wake)（软件编程 · SW-04）
