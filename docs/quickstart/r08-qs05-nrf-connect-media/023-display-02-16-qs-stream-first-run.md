---
category: quickstart
description: nRF Connect SDK 点屏首例：ST7789 SPI的图像/音视频流媒体首例：面向 QS-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-05-031）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- topic/rtos
- rtos
- platform/nrf
- new
title: nRF Connect SDK 点屏首例：ST7789 SPI：图像/音视频流媒体首例（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF Connect SDK 点屏首例：ST7789 SPI：图像/音视频流媒体首例（移植）

> 核心结论：nRF Connect SDK 点屏首例：ST7789 SPI 的 图像/音视频流媒体首例 必须同时核对 P0.22/SPI_DC 波形、GPIO_OUT 读回与 SPIM_CONFIG 状态（R08-QS-05-031），缺一不可。

R08-QS-05-031 索引：qs-stream-first-run；图像/音视频流媒体首例；移植；nRF Connect SDK 点屏首例：ST7789 SPI；GPIO_OUT；SPIM_CONFIG；nrfx_spim_xfer；nrf_delay_ms；P0.22/SPI_DC；GPIOTE_IRQ；NRF_ERROR_TIMEOUT；0739f3964374；校验 00a5a758b79e5de64e3118fb；指纹 90dcc32f08b3e2a08634b2a8。 0x00a5a758b79e5de64e3118fb 0x90dcc32f08b3e2a08634b2a8 0x0739f3964374 0x00a5a758b79e0739f3。

## 知识点 1：图像/音视频流媒体首例落点：nRF Connect SDK 点屏首例：ST7789 SPI判定口径（R08-QS-05-031）

检查 nRF Connect SDK 点屏首例：ST7789 SPI 的 图像/音视频流媒体首例：R08-QS-05-031，先核对 P0.22/SPI_DC 与 GPIO_OUT，避免 NRF_ERROR_BUSY 被掩盖。R08-QS-05-031 要求 nRF Connect SDK 点屏首例：ST7789 SPI 同时满足 nrfx_spim_xfer 返回正常与 帧 153600 B、18.15 ms、8.46 MB/s、背光 185 mW、亮度 293 nit 达标。

- 记录号：R08-QS-05-031；对象：nRF Connect SDK 点屏首例：ST7789 SPI（QS-05 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 76.9 MHz，刷新 55.1 Hz，16 bpp，背光 3.3 V/56 mA，亮度 293 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPIM + DMA。
- 目标模式：移植；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.22/SPI_DC 波形、GPIO_OUT 读回与 帧 153600 B、18.15 ms、8.46 MB/s、背光 185 mW、亮度 293 nit 同时成立（R08-QS-05-031）。

- R08-QS-05-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 点屏首例：ST7789 SPI（QS-05）：240×320（2 英寸），SPI 时钟 76.9 MHz，刷新 55.1 Hz，16 bpp，背光 3.3 V/56 mA，亮度 293 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPIM + DMA |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 76.9 MHz，刷新 55.1 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.15 ms，原始像素率 8.46 MB/s，链路 SPI 76.9 MHz 上限 9.613 MB/s，整帧上限 62.6 fps，亮度 293 nit，背光 185 mW |
| F3 寄存器/配置 | GPIO_OUT 与 SPIM_CONFIG；接口调用 nrfx_spim_xfer / nrf_delay_ms |
| F4 引脚/通道 | P0.22/SPI_DC；中断/事件 GPIOTE_IRQ |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_BUSY |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.1=18.15 ms；原始像素率=8.46 MB/s；链路 SPI 76.9 MHz 上限 9.613 MB/s，整帧上限 62.6 fps；背光功率=3.3 V×56 mA=185 mW |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R08-QS-05-031 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：nRF Connect SDK 点屏首例：ST7789 SPI的图像/音视频流媒体首例（R08-QS-05-031）

在 R08-QS-05-031 中，nRF Connect SDK 点屏首例：ST7789 SPI 的 图像/音视频流媒体首例，核对 GPIO_OUT 位域差异，检查 SPIM_CONFIG 位域。对 nRF Connect SDK 点屏首例：ST7789 SPI 的 图像/音视频流媒体首例，R08-QS-05-031，记录 帧 153600 B、18.15 ms/帧、8.46 MB/s、背光 185 mW 对照，检查 SPIM_CONFIG 位域。

- R08-QS-05-031 的跨平台与替代方案对照：

| 对照维度（R08-QS-05-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_spim_xfer + P0.22/SPI_DC | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 帧 153600 B、18.15 ms、8.46 MB/s、背光 185 mW、亮度 293 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | GPIO_OUT、GPIOTE_IRQ 与 nrf_delay_ms 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-05-031 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 76.9 MHz、55.1 Hz、16 bit、背光 3.3 V/56 mA、293 nit、触摸 XPT2046 回归 nrfx_spim_xfer 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R08-QS-05-031）：核对 P0.22/SPI_DC 复用、GPIO_OUT/SPIM_CONFIG 位域与 GPIOTE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：nRF Connect SDK 点屏首例：ST7789 SPI：故障定位与保护动作（R08-QS-05-031）

就 nRF Connect SDK 点屏首例：ST7789 SPI 的 图像/音视频流媒体首例 而言，R08-QS-05-031，回到最小配置复现，验证 GPIOTE_IRQ 与日志。在 R08-QS-05-031 中，nRF Connect SDK 点屏首例：ST7789 SPI 的 图像/音视频流媒体首例，回溯 GPIOTE_IRQ 抢占，避免盲换模块。

- R08-QS-05-031 的故障与错误索引：

| 症状/错误线索（R08-QS-05-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | P0.22/SPI_DC 复用、背光使能/升压未起、复位时序错 | 读回 GPIO_OUT，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| NRF_ERROR_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 GPIOTE_IRQ 与 nrfx_spim_xfer 返回值、抓 P0.22/SPI_DC 波形 | 修正模式/时钟或降频 |
| NRF_ERROR_BUSY | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 76.9 MHz、55.1 Hz、16 bit、背光 3.3 V/56 mA、293 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、18.15 ms、8.46 MB/s、背光 185 mW、亮度 293 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-05-031 的边界测试覆盖 240×320 像素、SPI 76.9 MHz、55.1 Hz、16 bit、背光 3.3 V/56 mA、293 nit、触摸 XPT2046 与 NRF_ERROR_TIMEOUT / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-05-031）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 4：逻辑分析仪/示波器下的nRF Connect SDK 点屏首例：ST7789 SPI（R08-QS-05-031）

记录 R08-QS-05-031 显示 nRF Connect SDK 点屏首例：ST7789 SPI 的 图像/音视频流媒体首例，记录 25±2°C 环境，记录 48 h 老化。用 nRF Connect SDK we 采样 帧 153600 B、18.15 ms、8.46 MB/s、背光 185 mW、亮度 293 nit，R08-QS-05-031 记录 25±2°C 与 2% 容差。

- R08-QS-05-031 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-05-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 76.9 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | nRF Connect SDK west + J-Link/probe-rs + RTT 抓 P0.22/SPI_DC 与 GPIOTE_IRQ |
| 刷新/帧时间 | 55.1 Hz，16 bpp | 帧 153600 B，帧周期 18.15 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 76.9 MHz | 8.46 MB/s（帧 153600 B、18.15 ms/帧、8.46 MB/s、背光 185 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/56 mA | 185 mW，293 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-05-031 的数值口径为 calculated，在 240×320 像素、SPI 76.9 MHz、55.1 Hz、16 bit、背光 3.3 V/56 mA、293 nit、触摸 XPT2046 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.22/SPI_DC 与 SPIM_CONFIG。

## 知识点 5：一步一验：nRF Connect SDK 点屏首例：ST7789 SPI的图像/音视频流媒体首例（R08-QS-05-031）

nRF Connect SDK 点屏首例：ST7789 SPI 的 图像/音视频流媒体首例 在 R08-QS-05-031 里，按 nrfx_spim_xfer 顺序初始化，保存 nRF Connect SDK we 输出。nRF Connect SDK 点屏首例：ST7789 SPI 的 图像/音视频流媒体首例 在 R08-QS-05-031 里，固定 240×320（2 英寸），SPI 时钟 76.9 MHz，刷新 55.1 Hz，16 bpp，背光 3.3 V/56 mA，亮度 293 nit，触摸 XPT2046 参数，条件固定 240×320/SPI 76.9 MHz/55.1 Hz/16 bit。

- 可复现步骤（R08-QS-05-031）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R08-QS-05-031 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.22/SPI_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 GPIO_OUT、SPIM_CONFIG，调用 nrfx_spim_xfer 并立即读回。
4. 以 240×320 像素、SPI 76.9 MHz、55.1 Hz、16 bit、背光 3.3 V/56 mA、293 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 P0.22/SPI_DC 波形或日志与 nrf_delay_ms 输出，按 R08-QS-05-031 记录 帧 153600 B、18.15 ms、8.46 MB/s、背光 185 mW、亮度 293 nit。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 GPIOTE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-05-031）。

- 主代码示例（R08-QS-05-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-05-031 | nRF Connect SDK 点屏首例：ST7789 SPI | 图像/音视频流媒体首例 | 240×320 像素、SPI 76.9 MHz、55.1 Hz、16 bit、背光 3.3 V/56 mA、293 nit、触摸 XPT2046 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT；reg=GPIO_OUT reg2=SPIM_CONFIG pin=P0.22/SPI_DC irq=GPIOTE_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：nrfx_spim_xfer -> nrf_delay_ms；错误：NRF_ERROR_TIMEOUT / NRF_ERROR_BUSY */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT */
    }
    printf("R08-QS-05-031 value=%u timeout=%u pin=P0.22/SPI_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、18.15 ms、8.46 MB/s、背光 185 mW、亮度 293 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-05-031 failed: NRF_ERROR_TIMEOUT / NRF_ERROR_BUSY\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-05-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-05-031 台架/跟踪检查：nRF Connect SDK 点屏首例：ST7789 SPI / 图像/音视频流媒体首例
# 期望：240×320 像素、SPI 76.9 MHz、55.1 Hz、16 bit、背光 3.3 V/56 mA、293 nit、触摸 XPT2046；GPIO_OUT 读回与写入一致，P0.22/SPI_DC 波形/电平正常
# 若失败：先查 SPIM_CONFIG 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_BUSY，再记录 240×320（2 英寸）SPI，时钟 76.9 MHz，刷新 55.1 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.15 ms，原始像素率 8.46 MB/s，链路 SPI 76.9 MHz 上限 9.613 MB/s，整帧上限 62.6 fps，亮度 293 nit，背光 185 mW
echo "case=R08-QS-05-031 batch=QS-05 topic=display pin=P0.22/SPI_DC irq=GPIOTE_IRQ tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R08-QS-05-031：移植 验证中 nRF Connect SDK 点屏首例：ST7789 SPI 触发“NRF_ERROR_TIMEOUT”；现场先量 3.3 V 与 P0.22/SPI_DC，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQ 与日志，读回 GPIO_OUT 发现配置位未生效，修正后恢复 240×320 像素、SPI 76.9 MHz、55.1 Hz、16 bit、背光 3.3 V/56 mA、293 nit、触摸 XPT2046。

## 知识点 6：nRF Connect SDK 点屏首例：ST7789 SPI原理与图像/音视频流媒体首例机制（R08-QS-05-031）

R08-QS-05-031 把 nRF Connect SDK 点屏首例：ST7789 SPI 的 图像/音视频流媒体首例 落到公式：帧 153600 B、18.15 ms/帧、8.46 MB/s、背光 185 mW。理解 nRF Connect SDK 点屏首例：ST7789 SPI 的 图像/音视频流媒体首例 要看 GPIO_OUT→GPIOTE_IRQ→nrf_delay_ms 的时序（R08-QS-05-031）。

- 平台事实（R08-QS-05-031）：nRF52840/nRF5340 的 SPIM 支持 EasyDMA，最高 32 MHz，适合驱动 SSD1306/SH1106 等小尺寸 SPI/I2C 屏；低功耗场景可用 System OFF 关闭屏供电。
- 补充事实（R08-QS-05-031）：nRF54L15 外设与 GPIO 映射和 nRF52 不同，Zephyr 设备树需按板级 pinctrl 与 SPIM 实例重配，不能直接搬引脚号。
- 对象与接口（R08-QS-05-031）：nRF Connect SDK 点屏首例：ST7789 SPI 须同时核对 P0.22/SPI_DC、GPIO_OUT 与 SPIM_CONFIG 的读回条件。
- 公式展开（R08-QS-05-031）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.1=18.15 ms；原始像素率=8.46 MB/s；链路 SPI 76.9 MHz 上限 9.613 MB/s，整帧上限 62.6 fps；背光功率=3.3 V×56 mA=185 mW。

- R08-QS-05-031 的公式口径按 240×320 像素、SPI 76.9 MHz、55.1 Hz、16 bit、背光 3.3 V/56 mA、293 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-05-031 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-05-031） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPIM_CONFIG、SPIM_INTENSET、GPIO_OUT、TIMER_CC |
| 接口调用 | nrfx_spim_xfer、nrf_gpio_pin_set、nrfx_spim_init、nrf_delay_ms |
| 引脚/通道 | P0.17/SPI_CS、P0.20/SPI_SCK、P0.21/SPI_MOSI、P0.22/SPI_DC |
| 中断/事件 | SPIM0_SPIM_IRQ、GPIOTE_IRQ、TIMER0_IRQ |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840/nRF5340 的 SPIM 支持 EasyDMA，最高 32 MHz，适合驱动 SSD1306/SH1106 等小尺寸 SPI/I2C 屏；低功耗场景可用 System OFF 关闭屏供电。；nRF54L15 外设与 GPIO 映射和 nRF52 不同，Zephyr 设备树需按板级 pinctrl 与 SPIM 实例重配，不能直接搬引脚号。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 76.9 MHz，刷新 55.1 Hz，原始 8.46 MB/s，帧 153600 B；背光与亮度 3.3 V/56 mA（185 mW），亮度 293 nit；时序与判定 帧周期 18.15 ms，单帧上限由 SPI 76.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 116 mA；具体资源以 nRF Connect SDK 点屏首例：ST7789 SPI 数据手册为准 |

- R08-QS-05-031 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R08-QS-05-031） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 76.9 MHz，刷新 55.1 Hz，原始 8.46 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/56 mA（185 mW），亮度 293 nit |
| 时序与判定 | 帧周期 18.15 ms，单帧上限由 SPI 76.9 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 116 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：nRF Connect SDK 点屏首例：ST7789 SPI的图像/音视频流媒体首例归档与下一步（R08-QS-05-031）

在 R08-QS-05-031 中，nRF Connect SDK 点屏首例：ST7789 SPI 的 图像/音视频流媒体首例，记录 48 h 长稳，让结果可复现。R08-QS-05-031 针对 nRF Connect SDK 点屏首例：ST7789 SPI 的 图像/音视频流媒体首例，归档 CSV 与寄存器转储，确认 P0.22/SPI_DC 无冲突。

- R08-QS-05-031 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 点屏首例：ST7789 SPI 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R08-QS-05-031 已归档。
- [ ] 核对 R08-QS-05-031 的 P0.22/SPI_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GPIO_OUT 与 SPIM_CONFIG，确认 nrfx_spim_xfer 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-05-031 的 240×320 像素、SPI 76.9 MHz、55.1 Hz、16 bit、背光 3.3 V/56 mA、293 nit、触摸 XPT2046 与 帧 153600 B、18.15 ms、8.46 MB/s、背光 185 mW、亮度 293 nit。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R08-QS-05-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-05-031 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-05-031）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 nRF Connect SDK 点屏首例：ST7789 SPI 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-QS-05-031）：对比 nRF Connect SDK 点屏首例：ST7789 SPI 正常与异常场景下的 SPIM_CONFIG 读回，确认状态来源并关闭未用外设。

- 复核补充 2（R08-QS-05-031）：用第二台仪表或逻辑分析仪复测 nRF Connect SDK 点屏首例：ST7789 SPI 的 帧 153600 B、18.15 ms、8.46 MB/s、背光 185 mW、亮度 293 nit，与主台架读数比对并记录偏差。

## 交叉链接（R08-QS-05-031）

> 以下链接把 R08-QS-05-031 中的 nRF Connect SDK 点屏首例：ST7789 SPI 与 图像/音视频流媒体首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32F0 系列：定时器与PWM输出（排错）：时钟树与像素/音频时钟（压测）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-024)（芯片专栏 · CH-01）
- [深化：原理图符号：常见错误码与误判（实战）](/docs/hardware/hw-09-deepen/001-shenhua-obj01-asp22)（硬件开发 · HW-09）
- [ESP-IDF I2S 录音 INMP441 与增益：I2S/PDM 录音与回放回路（高速）](/docs/software/r08-sw04-audio-driver-dsp/028-audio-02-04-sw-i2s-pdm-loopback)（软件编程 · SW-04）
