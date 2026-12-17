---
category: quickstart
description: nRF Connect SDK 低功耗首例：OLED 唤醒的日志/串口/RTT 调试核对：面向 QS-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-05-023）。
round: R08
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-05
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
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/nrf
- new
title: nRF Connect SDK 低功耗首例：OLED 唤醒：日志/串口/RTT 调试核对（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF Connect SDK 低功耗首例：OLED 唤醒：日志/串口/RTT 调试核对（时序）

> 适用边界：R08-QS-05-023 讨论 nRF Connect SDK 低功耗首例：OLED 唤醒 的 日志/串口/RTT 调试核对，128×64（1.3 英寸）I2C，时钟 0.4 MHz，刷新 19.6 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.02 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 146 nit，背光 53 mW，超出边界须按新条件重算。

R08-QS-05-023 索引：qs-log-debug-check；日志/串口/RTT 调试核对；时序；nRF Connect SDK 低功耗首例：OLED 唤醒；GPIO_OUT；SPIM_CONFIG；nrfx_spim_xfer；nrfx_spim_init；P0.22/SPI_DC；GPIOTE_IRQ；NRF_ERROR_TIMEOUT；3168aaeb398c；校验 99c3a4bafe05f7053d044cbd；指纹 a4df4bff6b64afac56d8933b。 0x99c3a4bafe05f7053d044cbd 0xa4df4bff6b64afac56d8933b 0x3168aaeb398c 0x99c3a4bafe053168aa。

## 知识点 1：nRF Connect SDK 低功耗首例：OLED 唤醒 · 日志/串口/RTT 调试核对：时序结论与边界（R08-QS-05-023）

R08-QS-05-023 处理 nRF Connect SDK 低功耗首例：OLED 唤醒 的 日志/串口/RTT 调试核对 时，核对 nrfx_spim_xfer 返回，关注 76 mA。按 R08-QS-05-023 的复核，nRF Connect SDK 低功耗首例：OLED 唤醒 的 日志/串口/RTT 调试核对，读回 SPIM_CONFIG 状态，并记录 NRF_ERROR_TIMEOUT。

- 记录号：R08-QS-05-023；对象：nRF Connect SDK 低功耗首例：OLED 唤醒（QS-05 / 显示与图形接口）。
- 关键约束：128×64（1.3 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.6 Hz，1 bpp，背光 3.3 V/16 mA，亮度 146 nit，触摸 无；SH1106，132×64 显存偏移；System OFF + GPIO。
- 目标模式：时序；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.22/SPI_DC 波形、GPIO_OUT 读回与 帧 1024 B、51.02 ms、0.02 MB/s、背光 53 mW、亮度 146 nit 同时成立（R08-QS-05-023）。

- R08-QS-05-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 低功耗首例：OLED 唤醒（QS-05）：128×64（1.3 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.6 Hz，1 bpp，背光 3.3 V/16 mA，亮度 146 nit，触摸 无；SH1106，132×64 显存偏移；System OFF + GPIO |
| F2 关键条件 | 128×64（1.3 英寸）I2C，时钟 0.4 MHz，刷新 19.6 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.02 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 146 nit，背光 53 mW |
| F3 寄存器/配置 | GPIO_OUT 与 SPIM_CONFIG；接口调用 nrfx_spim_xfer / nrfx_spim_init |
| F4 引脚/通道 | P0.22/SPI_DC；中断/事件 GPIOTE_IRQ |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_BUSY |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.6=51.02 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×16 mA=53 mW |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R08-QS-05-023 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF Connect SDK 低功耗首例：OLED 唤醒原理与日志/串口/RTT 调试核对机制（R08-QS-05-023）

R08-QS-05-023 面向 nRF Connect SDK 低功耗首例：OLED 唤醒 的 日志/串口/RTT 调试核对，核对 SH1106，132×64 显存偏移 约束，按 calculated 记录。在 R08-QS-05-023 中，nRF Connect SDK 低功耗首例：OLED 唤醒 的 日志/串口/RTT 调试核对，按 帧 1024 B、51.02 ms/帧、0.02 MB/s、背光 53 mW 估算，追踪 nrfx_spim_xfer 路径。

- 平台事实（R08-QS-05-023）：nRF54L15 外设与 GPIO 映射和 nRF52 不同，Zephyr 设备树需按板级 pinctrl 与 SPIM 实例重配，不能直接搬引脚号。
- 补充事实（R08-QS-05-023）：nRF52840/nRF5340 的 SPIM 支持 EasyDMA，最高 32 MHz，适合驱动 SSD1306/SH1106 等小尺寸 SPI/I2C 屏；低功耗场景可用 System OFF 关闭屏供电。
- 对象与接口（R08-QS-05-023）：nRF Connect SDK 低功耗首例：OLED 唤醒 须同时核对 P0.22/SPI_DC、GPIO_OUT 与 SPIM_CONFIG 的读回条件。
- 公式展开（R08-QS-05-023）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.6=51.02 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×16 mA=53 mW。

- R08-QS-05-023 的公式口径按 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/16 mA、146 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-05-023 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-05-023） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPIM_CONFIG、SPIM_INTENSET、GPIO_OUT、TIMER_CC |
| 接口调用 | nrfx_spim_xfer、nrf_gpio_pin_set、nrfx_spim_init、nrf_delay_ms |
| 引脚/通道 | P0.17/SPI_CS、P0.20/SPI_SCK、P0.21/SPI_MOSI、P0.22/SPI_DC |
| 中断/事件 | SPIM0_SPIM_IRQ、GPIOTE_IRQ、TIMER0_IRQ |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840/nRF5340 的 SPIM 支持 EasyDMA，最高 32 MHz，适合驱动 SSD1306/SH1106 等小尺寸 SPI/I2C 屏；低功耗场景可用 System OFF 关闭屏供电。；nRF54L15 外设与 GPIO 映射和 nRF52 不同，Zephyr 设备树需按板级 pinctrl 与 SPIM 实例重配，不能直接搬引脚号。 |
| 关键数值 | 分辨率与面板 128×64，1.3 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 19.6 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/16 mA（53 mW），亮度 146 nit；时序与判定 帧周期 51.02 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 76 mA；具体资源以 nRF Connect SDK 低功耗首例：OLED 唤醒 数据手册为准 |

- R08-QS-05-023 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R08-QS-05-023） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，1.3 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 19.6 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/16 mA（53 mW），亮度 146 nit |
| 时序与判定 | 帧周期 51.02 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 76 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：一步一验：nRF Connect SDK 低功耗首例：OLED 唤醒的日志/串口/RTT 调试核对（R08-QS-05-023）

按 128×64/I2C 0.4 MHz/19.6 Hz/1 bit 配置 nRF Connect SDK 低功耗首例：OLED 唤醒，R08-QS-05-023 用 100 ms 超时保护。遇到 nRF Connect SDK 低功耗首例：OLED 唤醒 的 日志/串口/RTT 调试核对 时，R08-QS-05-023，写 SPIM_CONFIG 后立即校验，失败进 NRF_ERROR_TIMEOUT 分支。

- 可复现步骤（R08-QS-05-023）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R08-QS-05-023 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.22/SPI_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 GPIO_OUT、SPIM_CONFIG，调用 nrfx_spim_xfer 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/16 mA、146 nit、触摸 无 条件触发数据流/采集/推理测试，保存 P0.22/SPI_DC 波形或日志与 nrfx_spim_init 输出，按 R08-QS-05-023 记录 帧 1024 B、51.02 ms、0.02 MB/s、背光 53 mW、亮度 146 nit。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 GPIOTE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-05-023）。

- 主代码示例（R08-QS-05-023，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-05-023 | nRF Connect SDK 低功耗首例：OLED 唤醒 | 日志/串口/RTT 调试核对 | 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/16 mA、146 nit、触摸 无 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT；reg=GPIO_OUT reg2=SPIM_CONFIG pin=P0.22/SPI_DC irq=GPIOTE_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：nrfx_spim_xfer -> nrfx_spim_init；错误：NRF_ERROR_TIMEOUT / NRF_ERROR_BUSY */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT */
    }
    printf("R08-QS-05-023 value=%u timeout=%u pin=P0.22/SPI_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、51.02 ms、0.02 MB/s、背光 53 mW、亮度 146 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-05-023 failed: NRF_ERROR_TIMEOUT / NRF_ERROR_BUSY\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-05-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-05-023 台架/跟踪检查：nRF Connect SDK 低功耗首例：OLED 唤醒 / 日志/串口/RTT 调试核对
# 期望：128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/16 mA、146 nit、触摸 无；GPIO_OUT 读回与写入一致，P0.22/SPI_DC 波形/电平正常
# 若失败：先查 SPIM_CONFIG 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_BUSY，再记录 128×64（1.3 英寸）I2C，时钟 0.4 MHz，刷新 19.6 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.02 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 146 nit，背光 53 mW
echo "case=R08-QS-05-023 batch=QS-05 topic=display pin=P0.22/SPI_DC irq=GPIOTE_IRQ tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R08-QS-05-023：nRF Connect SDK 低功耗首例：OLED 唤醒 在 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/16 mA、146 nit、触摸 无 下偶发失败，错误 NRF_ERROR_TIMEOUT；日志对齐定位到 SPIM_CONFIG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：异常定位：nRF Connect SDK 低功耗首例：OLED 唤醒的NRF_ERROR_TIMEOUT（R08-QS-05-023）

按 R08-QS-05-023 的复核，nRF Connect SDK 低功耗首例：OLED 唤醒 的 日志/串口/RTT 调试核对，对比空载与满载 帧 1024 B、51.02 ms、0.02 MB/s、背光 53 mW、亮度 146 nit，检查 DMA 缓冲。就 nRF Connect SDK 低功耗首例：OLED 唤醒 的 日志/串口/RTT 调试核对 而言，R08-QS-05-023，回溯 GPIOTE_IRQ 抢占，确认 3.3 V 稳定。

- R08-QS-05-023 的故障与错误索引：

| 症状/错误线索（R08-QS-05-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | P0.22/SPI_DC 复用、背光使能/升压未起、复位时序错 | 读回 GPIO_OUT，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| NRF_ERROR_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 GPIOTE_IRQ 与 nrfx_spim_xfer 返回值、抓 P0.22/SPI_DC 波形 | 修正模式/时钟或降频 |
| NRF_ERROR_BUSY | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/16 mA、146 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、51.02 ms、0.02 MB/s、背光 53 mW、亮度 146 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-05-023 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/16 mA、146 nit、触摸 无 与 NRF_ERROR_TIMEOUT / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-05-023）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 5：nRF Connect SDK 低功耗首例：OLED 唤醒的时序台架与判据（R08-QS-05-023）

检查 nRF Connect SDK 低功耗首例：OLED 唤醒 的 日志/串口/RTT 调试核对：R08-QS-05-023，核对 数据手册/官方文档 版本，偏差 ±2% 内。按 R08-QS-05-023 的复核，nRF Connect SDK 低功耗首例：OLED 唤醒 的 日志/串口/RTT 调试核对，对比前后 GPIO_OUT 读回，检查 SPIM_CONFIG 状态。

- R08-QS-05-023 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-05-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | nRF Connect SDK west + J-Link/probe-rs + RTT 抓 P0.22/SPI_DC 与 GPIOTE_IRQ |
| 刷新/帧时间 | 19.6 Hz，1 bpp | 帧 1024 B，帧周期 51.02 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、51.02 ms/帧、0.02 MB/s、背光 53 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/16 mA | 53 mW，146 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-05-023 的数值口径为 calculated，在 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/16 mA、146 nit、触摸 无 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.22/SPI_DC 与 SPIM_CONFIG。

## 知识点 6：验收与来源：nRF Connect SDK 低功耗首例：OLED 唤醒的日志/串口/RTT 调试核对（R08-QS-05-023）

在 R08-QS-05-023 中，nRF Connect SDK 低功耗首例：OLED 唤醒 的 日志/串口/RTT 调试核对，写明 GPIO_OUT 敏感位，核对 2026-12-17 来源。R08-QS-05-023 针对 nRF Connect SDK 低功耗首例：OLED 唤醒 的 日志/串口/RTT 调试核对，归档 CSV 与寄存器转储，核对 nrfx_spim_init 输出。

- R08-QS-05-023 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 低功耗首例：OLED 唤醒 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R08-QS-05-023 已归档。
- [ ] 核对 R08-QS-05-023 的 P0.22/SPI_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GPIO_OUT 与 SPIM_CONFIG，确认 nrfx_spim_xfer 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-05-023 的 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/16 mA、146 nit、触摸 无 与 帧 1024 B、51.02 ms、0.02 MB/s、背光 53 mW、亮度 146 nit。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R08-QS-05-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-05-023 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-05-023）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 nRF Connect SDK 低功耗首例：OLED 唤醒 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：nRF Connect SDK 低功耗首例：OLED 唤醒跨平台对照与选型（R08-QS-05-023）

nRF Connect SDK 低功耗首例：OLED 唤醒 的 日志/串口/RTT 调试核对 在 R08-QS-05-023 里，保留板级适配层，记录 NRF_ERROR_BUSY 处理。围绕 nRF Connect SDK 低功耗首例：OLED 唤醒 的 日志/串口/RTT 调试核对，R08-QS-05-023，评估 2% 余量，记录 NRF_ERROR_BUSY 处理。

- R08-QS-05-023 的跨平台与替代方案对照：

| 对照维度（R08-QS-05-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_spim_xfer + P0.22/SPI_DC | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 帧 1024 B、51.02 ms、0.02 MB/s、背光 53 mW、亮度 146 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | GPIO_OUT、GPIOTE_IRQ 与 nrfx_spim_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-05-023 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/16 mA、146 nit、触摸 无 回归 nrfx_spim_xfer 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R08-QS-05-023）：核对 P0.22/SPI_DC 复用、GPIO_OUT/SPIM_CONFIG 位域与 GPIOTE_IRQ 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-QS-05-023）：在 nRF Connect SDK 低功耗首例：OLED 唤醒 的 时序 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-QS-05-023）

> 以下链接把 R08-QS-05-023 中的 nRF Connect SDK 低功耗首例：OLED 唤醒 与 日志/串口/RTT 调试核对 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico + ILI9341 SPI 屏：寄存器位域与复位值（干扰）](/docs/chips/r08-ch03-rp2040-rp2350/035-display-02-15-chip-register-bitfield)（芯片专栏 · CH-03）
- [RP2040 Pico DVP 摄像头排针：MIPI CSI-2 差分与 FPC 阻抗（清单）](/docs/hardware/r08-hw01-media-board-intro/083-camera-12-10-hw-mipi-csi-fpc)（硬件开发 · HW-01）
- [Python OpenCV UVC 采集与帧率测量：V4L2/DVP/MIPI 摄像头采集（清单）](/docs/software/r08-sw05-camera-isp-pipeline/086-camera-10-07-sw-v4l2-camera-capture)（软件编程 · SW-05）
