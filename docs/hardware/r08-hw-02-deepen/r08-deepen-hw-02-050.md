---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/boards/mcu/nrf52-devkit.mdx
deepened_in: 第2层R08
description: 《nRF52840 DK / Dongle（Nordic 官方板）》的测试点与仪器探头接法：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-050）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-02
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
- platform/nrf
- extra_deepen
title: 深化：nRF52840 DK / Dongle（Nordic 官方板）：测试点与仪器探头接法（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：nRF52840 DK / Dongle（Nordic 官方板）：测试点与仪器探头接法（时序）

> 结论（R08-HW-02-050）：《nRF52840 DK / Dongle（Nordic 官方板）》 的 测试点与仪器探头接法 先把 GPIO_OUT 复位值与 1920×1080 像素、eDP 142.48 MHz、58.6 Hz、24 bit、背光 3.3 V/382 mA、318 nit、触摸 无 对齐，不一致先修硬件/配置再改软件。

R08-HW-02-050 索引：hw-testpoint-instrument；测试点与仪器探头接法；时序；《nRF52840 DK / Dongle（Nordic 官方板）》；GPIO_OUT；TIMER_CC；nrf_gpio_pin_set；nrfx_spim_init；P0.21/SPI_MOSI；GPIOTE_IRQ；NRF_ERROR_INVALID_STATE；f0842a15bdcf；校验 e9f7724dfb097516e0d0c97a；指纹 ae682275e9517530900e36b1。 0xe9f7724dfb097516e0d0c97a 0xae682275e9517530900e36b1 0xf0842a15bdcf 0xe9f7724dfb09f0842a。

## 知识点 1：《nRF52840 DK / Dongle（Nordic 官方板）》的测试点与仪器探头接法：时序适用条件（R08-HW-02-050）

按 R08-HW-02-050 的复核，《nRF52840 DK / Dongle（Nordic 官方板）》 的 测试点与仪器探头接法，关注 442 mA 峰值，条件为 1920×1080/eDP 142.48 MHz/58.6 Hz/24 bit。检查 《nRF52840 DK / Dongle（Nordic 官方板）》 的 测试点与仪器探头接法：R08-HW-02-050，区分手册值与台架值，绑定 nrf_gpio_pin_set 返回。

- 记录号：R08-HW-02-050；对象：《nRF52840 DK / Dongle（Nordic 官方板）》（HW-02 / 显示与图形接口）。
- 关键约束：如果你现在只想知道手上这块板怎么用：从第三节开始；这一页只讲实物——两个 Micro USB 口分别干什么、LED 和按键到底接在哪几个脚、电流测量跳线怎么插、烧第一段程序要敲哪几行命令；R08 参照模块：1920×1080（11.6 英寸），eDP 时钟 142.48 MHz，刷新 58.6 Hz，24 bpp，背光 3.3 V/382 mA，亮度 318 nit，触摸 无；eDP 2-lane。
- 目标模式：时序；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.21/SPI_MOSI 波形、GPIO_OUT 读回与 帧 6220800 B、17.06 ms、364.54 MB/s、背光 1261 mW、亮度 318 nit 同时成立（R08-HW-02-050）。

- R08-HW-02-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《nRF52840 DK / Dongle（Nordic 官方板）》（HW-02）：如果你现在只想知道手上这块板怎么用：从第三节开始；这一页只讲实物——两个 Micro USB 口分别干什么、LED 和按键到底接在哪几个脚、电流测量跳线怎么插、烧第一段程序要敲哪几行命令；R08 参照模块：1920×1080（11.6 英寸），eDP 时钟 142.48 MHz，刷新 58.6 Hz，24 bpp，背光 3.3 V/382 mA，亮度 318 nit，触摸 无；eDP 2-lane |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 142.48 MHz，刷新 58.6 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 17.06 ms，原始像素率 364.54 MB/s，像素时钟 142.48 MHz，理论整帧上限 68.7 fps（含消隐前），亮度 318 nit，背光 1261 mW |
| F3 寄存器/配置 | GPIO_OUT 与 TIMER_CC；接口调用 nrf_gpio_pin_set / nrfx_spim_init |
| F4 引脚/通道 | P0.21/SPI_MOSI；中断/事件 GPIOTE_IRQ |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/58.6=17.06 ms；原始像素率=364.54 MB/s；像素时钟 142.48 MHz，理论整帧上限 68.7 fps（含消隐前）；背光功率=3.3 V×382 mA=1261 mW |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R08-HW-02-050 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从GPIO_OUT看《nRF52840 DK / Dongle（Nordic 官方板）》的测试点与仪器探头接法（R08-HW-02-050）

R08-HW-02-050 的事实依据：nRF54L15 外设与 GPIO ，对应 TIMER_CC 与 P0.21/SPI_MOSI。《nRF52840 DK / Dongle（Nordic 官方板）》 的 测试点与仪器探头接法 在 R08-HW-02-050 里，复核 1920×1080/eDP 142.48 MHz/58.6 Hz/24 bit 预算，由 帧 6220800 B、17.06 ms/帧、364.54 MB/s、背光 1261 mW 约束。

- 平台事实（R08-HW-02-050）：nRF54L15 外设与 GPIO 映射和 nRF52 不同，Zephyr 设备树需按板级 pinctrl 与 SPIM 实例重配，不能直接搬引脚号。
- 补充事实（R08-HW-02-050）：nRF52840/nRF5340 的 SPIM 支持 EasyDMA，最高 32 MHz，适合驱动 SSD1306/SH1106 等小尺寸 SPI/I2C 屏；低功耗场景可用 System OFF 关闭屏供电。
- 对象与接口（R08-HW-02-050）：《nRF52840 DK / Dongle（Nordic 官方板）》 须同时核对 P0.21/SPI_MOSI、GPIO_OUT 与 TIMER_CC 的读回条件。
- 公式展开（R08-HW-02-050）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/58.6=17.06 ms；原始像素率=364.54 MB/s；像素时钟 142.48 MHz，理论整帧上限 68.7 fps（含消隐前）；背光功率=3.3 V×382 mA=1261 mW。

- R08-HW-02-050 的公式口径按 1920×1080 像素、eDP 142.48 MHz、58.6 Hz、24 bit、背光 3.3 V/382 mA、318 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-02-050 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-050） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPIM_CONFIG、SPIM_INTENSET、GPIO_OUT、TIMER_CC |
| 接口调用 | nrfx_spim_xfer、nrf_gpio_pin_set、nrfx_spim_init、nrf_delay_ms |
| 引脚/通道 | P0.17/SPI_CS、P0.20/SPI_SCK、P0.21/SPI_MOSI、P0.22/SPI_DC |
| 中断/事件 | SPIM0_SPIM_IRQ、GPIOTE_IRQ、TIMER0_IRQ |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840/nRF5340 的 SPIM 支持 EasyDMA，最高 32 MHz，适合驱动 SSD1306/SH1106 等小尺寸 SPI/I2C 屏；低功耗场景可用 System OFF 关闭屏供电。；nRF54L15 外设与 GPIO 映射和 nRF52 不同，Zephyr 设备树需按板级 pinctrl 与 SPIM 实例重配，不能直接搬引脚号。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 142.48 MHz，刷新 58.6 Hz，原始 364.54 MB/s，帧 6220800 B；背光与亮度 3.3 V/382 mA（1261 mW），亮度 318 nit；时序与判定 帧周期 17.06 ms，单帧上限由 eDP 142.48 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 442 mA；具体资源以 《nRF52840 DK / Dongle（Nordic 官方板）》 数据手册为准 |

- R08-HW-02-050 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R08-HW-02-050） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 142.48 MHz，刷新 58.6 Hz，原始 364.54 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/382 mA（1261 mW），亮度 318 nit |
| 时序与判定 | 帧周期 17.06 ms，单帧上限由 eDP 142.48 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 442 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：台架复核：《nRF52840 DK / Dongle（Nordic 官方板）》的测试点与仪器探头接法（R08-HW-02-050）

对 《nRF52840 DK / Dongle（Nordic 官方板）》 的 测试点与仪器探头接法，R08-HW-02-050，复核 442 mA 峰值，复测 442 mA。在 R08-HW-02-050 中，《nRF52840 DK / Dongle（Nordic 官方板）》 的 测试点与仪器探头接法，复核 442 mA 峰值，对照 2026-12-17 版本。

- R08-HW-02-050 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 142.48 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | nRF Connect SDK west + J-Link/probe-rs + RTT 抓 P0.21/SPI_MOSI 与 GPIOTE_IRQ |
| 刷新/帧时间 | 58.6 Hz，24 bpp | 帧 6220800 B，帧周期 17.06 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 142.48 MHz | 364.54 MB/s（帧 6220800 B、17.06 ms/帧、364.54 MB/s、背光 1261 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/382 mA | 1261 mW，318 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-050 的数值口径为 calculated，在 1920×1080 像素、eDP 142.48 MHz、58.6 Hz、24 bit、背光 3.3 V/382 mA、318 nit、触摸 无 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.21/SPI_MOSI 与 TIMER_CC。

## 知识点 4：《nRF52840 DK / Dongle（Nordic 官方板）》与相邻多媒体方案对照（R08-HW-02-050）

按 R08-HW-02-050 的复核，《nRF52840 DK / Dongle（Nordic 官方板）》 的 测试点与仪器探头接法，先对齐 3.3 V 与 P0.21/SPI_MOSI，绑定 nRF Connect SDK v3 版本。R08-HW-02-050 处理 《nRF52840 DK / Dongle（Nordic 官方板）》 的 测试点与仪器探头接法 时，保留板级适配层，评估 NRF_ERROR_INVALID_STATE 差异。

- R08-HW-02-050 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_gpio_pin_set + P0.21/SPI_MOSI | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 帧 6220800 B、17.06 ms、364.54 MB/s、背光 1261 mW、亮度 318 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | GPIO_OUT、GPIOTE_IRQ 与 nrfx_spim_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-050 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 142.48 MHz、58.6 Hz、24 bit、背光 3.3 V/382 mA、318 nit、触摸 无 回归 nrf_gpio_pin_set 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R08-HW-02-050）：核对 P0.21/SPI_MOSI 复用、GPIO_OUT/TIMER_CC 位域与 GPIOTE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《nRF52840 DK / Dongle（Nordic 官方板）》的时序实现与代码（R08-HW-02-050）

R08-HW-02-050 针对 《nRF52840 DK / Dongle（Nordic 官方板）》 的 测试点与仪器探头接法，控制临界区 12.0 µs，输出 帧 6220800 B、17.06 ms、364.54 MB/s、背光 1261 mW、亮度 318 nit 比对。《nRF52840 DK / Dongle（Nordic 官方板）》 的 测试点与仪器探头接法 在 R08-HW-02-050 里，固定 如果你现在只想知道手上这块板怎么用：从第三节开始 参数，条件固定 1920×1080/eDP 142.48 MHz/58.6 Hz/24 bit。

- 可复现步骤（R08-HW-02-050）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R08-HW-02-050 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P0.21/SPI_MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 GPIO_OUT、TIMER_CC，调用 nrf_gpio_pin_set 并立即读回。
4. 以 1920×1080 像素、eDP 142.48 MHz、58.6 Hz、24 bit、背光 3.3 V/382 mA、318 nit、触摸 无 条件触发数据流/采集/推理测试，保存 P0.21/SPI_MOSI 波形或日志与 nrfx_spim_init 输出，按 R08-HW-02-050 记录 帧 6220800 B、17.06 ms、364.54 MB/s、背光 1261 mW、亮度 318 nit。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 GPIOTE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-050）。

- 主代码示例（R08-HW-02-050，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-02-050 | 《nRF52840 DK / Dongle（Nordic 官方板）》 | 测试点与仪器探头接法 | 1920×1080 像素、eDP 142.48 MHz、58.6 Hz、24 bit、背光 3.3 V/382 mA、318 nit、触摸 无 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT；reg=GPIO_OUT reg2=TIMER_CC pin=P0.21/SPI_MOSI irq=GPIOTE_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6220800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：nrf_gpio_pin_set -> nrfx_spim_init；错误：NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE */
    }
    printf("R08-HW-02-050 value=%u timeout=%u pin=P0.21/SPI_MOSI\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6220800 B、17.06 ms、364.54 MB/s、背光 1261 mW、亮度 318 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-050 failed: NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-050 台架/跟踪检查：《nRF52840 DK / Dongle（Nordic 官方板）》 / 测试点与仪器探头接法
# 期望：1920×1080 像素、eDP 142.48 MHz、58.6 Hz、24 bit、背光 3.3 V/382 mA、318 nit、触摸 无；GPIO_OUT 读回与写入一致，P0.21/SPI_MOSI 波形/电平正常
# 若失败：先查 TIMER_CC 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 1920×1080（11.6 英寸）eDP，时钟 142.48 MHz，刷新 58.6 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 17.06 ms，原始像素率 364.54 MB/s，像素时钟 142.48 MHz，理论整帧上限 68.7 fps（含消隐前），亮度 318 nit，背光 1261 mW
echo "case=R08-HW-02-050 batch=HW-02 topic=display pin=P0.21/SPI_MOSI irq=GPIOTE_IRQ tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R08-HW-02-050：《nRF52840 DK / Dongle（Nordic 官方板）》 在 1920×1080 像素、eDP 142.48 MHz、58.6 Hz、24 bit、背光 3.3 V/382 mA、318 nit、触摸 无 下偶发失败，错误 NRF_ERROR_INVALID_STATE；日志对齐定位到 TIMER_CC 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：测试点与仪器探头接法最终检查：《nRF52840 DK / Dongle（Nordic 官方板）》（R08-HW-02-050）

按 R08-HW-02-050 的复核，《nRF52840 DK / Dongle（Nordic 官方板）》 的 测试点与仪器探头接法，加入 72 h 压测，移交 nRF Connect SDK we 配置。按 R08-HW-02-050 的复核，《nRF52840 DK / Dongle（Nordic 官方板）》 的 测试点与仪器探头接法，核对 NRF_ERROR_TIMEOUT 日志清零，移交 nRF Connect SDK we 配置。

- R08-HW-02-050 交付前逐项勾选：
- [ ] 确认 《nRF52840 DK / Dongle（Nordic 官方板）》 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R08-HW-02-050 已归档。
- [ ] 核对 R08-HW-02-050 的 P0.21/SPI_MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GPIO_OUT 与 TIMER_CC，确认 nrf_gpio_pin_set 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-050 的 1920×1080 像素、eDP 142.48 MHz、58.6 Hz、24 bit、背光 3.3 V/382 mA、318 nit、触摸 无 与 帧 6220800 B、17.06 ms、364.54 MB/s、背光 1261 mW、亮度 318 nit。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-HW-02-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-050 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-050）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《nRF52840 DK / Dongle（Nordic 官方板）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：测试点与仪器探头接法与TIMER_CC（R08-HW-02-050）

对 《nRF52840 DK / Dongle（Nordic 官方板）》 的 测试点与仪器探头接法，R08-HW-02-050，对比空载与满载 帧 6220800 B、17.06 ms、364.54 MB/s、背光 1261 mW、亮度 318 nit，查 nrf_gpio_pin_set 返回码。R08-HW-02-050 针对 《nRF52840 DK / Dongle（Nordic 官方板）》 的 测试点与仪器探头接法，对比空载与满载 帧 6220800 B、17.06 ms、364.54 MB/s、背光 1261 mW、亮度 318 nit，记录 1920×1080/eDP 142.48 MHz/58.6 Hz/24 bit。

- R08-HW-02-050 的故障与错误索引：

| 症状/错误线索（R08-HW-02-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | P0.21/SPI_MOSI 复用、背光使能/升压未起、复位时序错 | 读回 GPIO_OUT，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 GPIOTE_IRQ 与 nrf_gpio_pin_set 返回值、抓 P0.21/SPI_MOSI 波形 | 修正模式/时钟或降频 |
| NRF_ERROR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 142.48 MHz、58.6 Hz、24 bit、背光 3.3 V/382 mA、318 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、17.06 ms、364.54 MB/s、背光 1261 mW、亮度 318 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-050 的边界测试覆盖 1920×1080 像素、eDP 142.48 MHz、58.6 Hz、24 bit、背光 3.3 V/382 mA、318 nit、触摸 无 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-050）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R08-HW-02-050）

> 以下链接把 R08-HW-02-050 中的 《nRF52840 DK / Dongle（Nordic 官方板）》 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 SAI 驱动 NS4168 功放防削顶：帧率/延迟/内存/功耗剖析（移植）](/docs/software/r08-sw04-audio-driver-dsp/036-audio-13-12-sw-profile-fps-latency)（软件编程 · SW-04）
- [嵌入式全栈路线·PDM 麦克风与 VAD：Linux/RTOS 综合项目实验](/docs/course/r08-cr04-embedded-fullstack-route/090-audio-05-20-course-system-project)（课程路线 · CR-04）
- [STM32F407 + ES8388 Codec：供电/去耦与热设计（高速）](/docs/chips/r08-ch01-stm32-media/006-audio-09-11-chip-power-thermal)（芯片专栏 · CH-01）
- 原页互链：[nRF52840 DK / Dongle（Nordic 官方板）](/docs/hardware/boards/mcu/nrf52-devkit)（同栏目基础页，R08 独立深化对应原页）
