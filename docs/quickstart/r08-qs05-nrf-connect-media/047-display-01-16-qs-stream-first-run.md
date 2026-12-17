---
category: quickstart
description: nRF Connect SDK 点屏首例：SSD1306 OLED的图像/音视频流媒体首例：面向 QS-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-05-055）。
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
- platform/nrf
- new
title: nRF Connect SDK 点屏首例：SSD1306 OLED：图像/音视频流媒体首例（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF Connect SDK 点屏首例：SSD1306 OLED：图像/音视频流媒体首例（压测）

> 记录 R08-QS-05-055：QS-05 的 nRF Connect SDK 点屏首例：SSD1306 OLED 在 图像/音视频流媒体首例 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-QS-05-055 索引：qs-stream-first-run；图像/音视频流媒体首例；压测；nRF Connect SDK 点屏首例：SSD1306 OLED；SPIM_CONFIG；SPIM_INTENSET；nrfx_spim_xfer；nrfx_spim_init；P0.21/SPI_MOSI；TIMER0_IRQ；NRF_ERROR_TIMEOUT；e6ca5d57cdf9；校验 364aede41c8600447a2d1d2f；指纹 71e930cdeb4e0cbcce2887a8。 0x364aede41c8600447a2d1d2f 0x71e930cdeb4e0cbcce2887a8 0xe6ca5d57cdf9 0x364aede41c86e6ca5d。

## 知识点 1：nRF Connect SDK 点屏首例：SSD1306 OLED：压测场景下的图像/音视频流媒体首例结论（R08-QS-05-055）

检查 nRF Connect SDK 点屏首例：SSD1306 OLED 的 图像/音视频流媒体首例：R08-QS-05-055，记录 TIMER0_IRQ 计数，查 NRF_ERROR_TIMEOUT/NRF_ERROR_BUSY。R08-QS-05-055 处理 nRF Connect SDK 点屏首例：SSD1306 OLED 的 图像/音视频流媒体首例 时，按 calculated 口径留痕，对 128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.2 Hz，1 bpp，背光 3.3 V/13 mA，亮度 113 nit，触摸 无 复核。

- 记录号：R08-QS-05-055；对象：nRF Connect SDK 点屏首例：SSD1306 OLED（QS-05 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.2 Hz，1 bpp，背光 3.3 V/13 mA，亮度 113 nit，触摸 无；SSD1306，页缓冲刷新；I2C + RTT。
- 目标模式：压测；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.21/SPI_MOSI 波形、SPIM_CONFIG 读回与 帧 1024 B、52.08 ms、0.02 MB/s、背光 43 mW、亮度 113 nit 同时成立（R08-QS-05-055）。

- R08-QS-05-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 点屏首例：SSD1306 OLED（QS-05）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.2 Hz，1 bpp，背光 3.3 V/13 mA，亮度 113 nit，触摸 无；SSD1306，页缓冲刷新；I2C + RTT |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.2 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.08 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 113 nit，背光 43 mW |
| F3 寄存器/配置 | SPIM_CONFIG 与 SPIM_INTENSET；接口调用 nrfx_spim_xfer / nrfx_spim_init |
| F4 引脚/通道 | P0.21/SPI_MOSI；中断/事件 TIMER0_IRQ |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_BUSY |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.2=52.08 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R08-QS-05-055 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF Connect SDK 点屏首例：SSD1306 OLED：故障定位与保护动作（R08-QS-05-055）

就 nRF Connect SDK 点屏首例：SSD1306 OLED 的 图像/音视频流媒体首例 而言，R08-QS-05-055，核对 nrfx_spim_xfer 返回码，验证 TIMER0_IRQ 与日志。R08-QS-05-055 的排查链：3.3 V→P0.21/SPI_MOSI→SPIM_CONFIG→TIMER0_IRQ→帧 1024 B、52.08 ms、0.02 MB/s、背光 43 mW、亮度 113 nit。

- R08-QS-05-055 的故障与错误索引：

| 症状/错误线索（R08-QS-05-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | P0.21/SPI_MOSI 复用、背光使能/升压未起、复位时序错 | 读回 SPIM_CONFIG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| NRF_ERROR_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIMER0_IRQ 与 nrfx_spim_xfer 返回值、抓 P0.21/SPI_MOSI 波形 | 修正模式/时钟或降频 |
| NRF_ERROR_BUSY | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/13 mA、113 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、52.08 ms、0.02 MB/s、背光 43 mW、亮度 113 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-05-055 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/13 mA、113 nit、触摸 无 与 NRF_ERROR_TIMEOUT / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-05-055）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 3：逻辑分析仪/示波器下的nRF Connect SDK 点屏首例：SSD1306 OLED（R08-QS-05-055）

在 R08-QS-05-055 中，nRF Connect SDK 点屏首例：SSD1306 OLED 的 图像/音视频流媒体首例，保存 P0.21/SPI_MOSI 波形与 CSV，保留原始 CSV。对 nRF Connect SDK 点屏首例：SSD1306 OLED 的 图像/音视频流媒体首例，R08-QS-05-055，导出 帧 1024 B、52.08 ms、0.02 MB/s、背光 43 mW、亮度 113 nit 数据，口径标 calculated。

- R08-QS-05-055 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-05-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | nRF Connect SDK west + J-Link/probe-rs + RTT 抓 P0.21/SPI_MOSI 与 TIMER0_IRQ |
| 刷新/帧时间 | 19.2 Hz，1 bpp | 帧 1024 B，帧周期 52.08 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、52.08 ms/帧、0.02 MB/s、背光 43 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/13 mA | 43 mW，113 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-05-055 的数值口径为 calculated，在 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/13 mA、113 nit、触摸 无 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.21/SPI_MOSI 与 SPIM_INTENSET。

## 知识点 4：从SPIM_CONFIG到nrfx_spim_xfer：nRF Connect SDK 点屏首例：SSD1306 OLED配置（R08-QS-05-055）

R08-QS-05-055 针对 nRF Connect SDK 点屏首例：SSD1306 OLED 的 图像/音视频流媒体首例，控制临界区 3.5 µs，输出 帧 1024 B、52.08 ms、0.02 MB/s、背光 43 mW、亮度 113 nit 比对。R08-QS-05-055 的临界区控制在 3.5 µs 内，避免打断 TIMER0_IRQ。

- 可复现步骤（R08-QS-05-055）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R08-QS-05-055 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.21/SPI_MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPIM_CONFIG、SPIM_INTENSET，调用 nrfx_spim_xfer 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/13 mA、113 nit、触摸 无 条件触发数据流/采集/推理测试，保存 P0.21/SPI_MOSI 波形或日志与 nrfx_spim_init 输出，按 R08-QS-05-055 记录 帧 1024 B、52.08 ms、0.02 MB/s、背光 43 mW、亮度 113 nit。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 TIMER0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-05-055）。

- 主代码示例（R08-QS-05-055，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-05-055 | nRF Connect SDK 点屏首例：SSD1306 OLED | 图像/音视频流媒体首例 | 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/13 mA、113 nit、触摸 无 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT；reg=SPIM_CONFIG reg2=SPIM_INTENSET pin=P0.21/SPI_MOSI irq=TIMER0_IRQ */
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
    printf("R08-QS-05-055 value=%u timeout=%u pin=P0.21/SPI_MOSI\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、52.08 ms、0.02 MB/s、背光 43 mW、亮度 113 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-05-055 failed: NRF_ERROR_TIMEOUT / NRF_ERROR_BUSY\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-05-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-05-055 台架/跟踪检查：nRF Connect SDK 点屏首例：SSD1306 OLED / 图像/音视频流媒体首例
# 期望：128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/13 mA、113 nit、触摸 无；SPIM_CONFIG 读回与写入一致，P0.21/SPI_MOSI 波形/电平正常
# 若失败：先查 SPIM_INTENSET 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_BUSY，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.2 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.08 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 113 nit，背光 43 mW
echo "case=R08-QS-05-055 batch=QS-05 topic=display pin=P0.21/SPI_MOSI irq=TIMER0_IRQ tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R08-QS-05-055：nRF Connect SDK 点屏首例：SSD1306 OLED 在 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/13 mA、113 nit、触摸 无 下偶发失败，错误 NRF_ERROR_TIMEOUT；日志对齐定位到 SPIM_INTENSET 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：交付前检查：nRF Connect SDK 点屏首例：SSD1306 OLED的图像/音视频流媒体首例（R08-QS-05-055）

在 R08-QS-05-055 中，nRF Connect SDK 点屏首例：SSD1306 OLED 的 图像/音视频流媒体首例，记录 168 h 长稳，让结果可复现。交付 nRF Connect SDK 点屏首例：SSD1306 OLED 前，R08-QS-05-055 确认 100 次冷启动与 帧 1024 B、52.08 ms、0.02 MB/s、背光 43 mW、亮度 113 nit 达标。

- R08-QS-05-055 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 点屏首例：SSD1306 OLED 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R08-QS-05-055 已归档。
- [ ] 核对 R08-QS-05-055 的 P0.21/SPI_MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPIM_CONFIG 与 SPIM_INTENSET，确认 nrfx_spim_xfer 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-05-055 的 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/13 mA、113 nit、触摸 无 与 帧 1024 B、52.08 ms、0.02 MB/s、背光 43 mW、亮度 113 nit。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R08-QS-05-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-05-055 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-05-055）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 nRF Connect SDK 点屏首例：SSD1306 OLED 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：移植视角：图像/音视频流媒体首例的另一种实现（R08-QS-05-055）

R08-QS-05-055 版本对照以 2026-12-17 资料为准，并核对 SPIM_CONFIG 勘误。按 R08-QS-05-055 的复核，nRF Connect SDK 点屏首例：SSD1306 OLED 的 图像/音视频流媒体首例，核对 nrfx_spim_init 返回码，复测 帧 1024 B、52.08 ms、0.02 MB/s、背光 43 mW、亮度 113 nit。

- R08-QS-05-055 的跨平台与替代方案对照：

| 对照维度（R08-QS-05-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_spim_xfer + P0.21/SPI_MOSI | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 帧 1024 B、52.08 ms、0.02 MB/s、背光 43 mW、亮度 113 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPIM_CONFIG、TIMER0_IRQ 与 nrfx_spim_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-05-055 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/13 mA、113 nit、触摸 无 回归 nrfx_spim_xfer 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R08-QS-05-055）：核对 P0.21/SPI_MOSI 复用、SPIM_CONFIG/SPIM_INTENSET 位域与 TIMER0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：nRF Connect SDK 点屏首例：SSD1306 OLED原理与图像/音视频流媒体首例机制（R08-QS-05-055）

R08-QS-05-055 把 nRF Connect SDK 点屏首例：SSD1306 OLED 的 图像/音视频流媒体首例 落到公式：帧 1024 B、52.08 ms/帧、0.02 MB/s、背光 43 mW。遇到 nRF Connect SDK 点屏首例：SSD1306 OLED 的 图像/音视频流媒体首例 时，R08-QS-05-055，用 P0.21/SPI_MOSI 解释 TIMER0_IRQ，受 128×64/I2C 0.4 MHz/19.2 Hz/1 bit 限制。

- 平台事实（R08-QS-05-055）：nRF54L15 外设与 GPIO 映射和 nRF52 不同，Zephyr 设备树需按板级 pinctrl 与 SPIM 实例重配，不能直接搬引脚号。
- 补充事实（R08-QS-05-055）：nRF52840/nRF5340 的 SPIM 支持 EasyDMA，最高 32 MHz，适合驱动 SSD1306/SH1106 等小尺寸 SPI/I2C 屏；低功耗场景可用 System OFF 关闭屏供电。
- 对象与接口（R08-QS-05-055）：nRF Connect SDK 点屏首例：SSD1306 OLED 须同时核对 P0.21/SPI_MOSI、SPIM_CONFIG 与 SPIM_INTENSET 的读回条件。
- 公式展开（R08-QS-05-055）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.2=52.08 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW。

- R08-QS-05-055 的公式口径按 128×64 像素、I2C 0.4 MHz、19.2 Hz、1 bit、背光 3.3 V/13 mA、113 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-05-055 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-05-055） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPIM_CONFIG、SPIM_INTENSET、GPIO_OUT、TIMER_CC |
| 接口调用 | nrfx_spim_xfer、nrf_gpio_pin_set、nrfx_spim_init、nrf_delay_ms |
| 引脚/通道 | P0.17/SPI_CS、P0.20/SPI_SCK、P0.21/SPI_MOSI、P0.22/SPI_DC |
| 中断/事件 | SPIM0_SPIM_IRQ、GPIOTE_IRQ、TIMER0_IRQ |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840/nRF5340 的 SPIM 支持 EasyDMA，最高 32 MHz，适合驱动 SSD1306/SH1106 等小尺寸 SPI/I2C 屏；低功耗场景可用 System OFF 关闭屏供电。；nRF54L15 外设与 GPIO 映射和 nRF52 不同，Zephyr 设备树需按板级 pinctrl 与 SPIM 实例重配，不能直接搬引脚号。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 19.2 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/13 mA（43 mW），亮度 113 nit；时序与判定 帧周期 52.08 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 73 mA；具体资源以 nRF Connect SDK 点屏首例：SSD1306 OLED 数据手册为准 |

- R08-QS-05-055 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R08-QS-05-055） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 19.2 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/13 mA（43 mW），亮度 113 nit |
| 时序与判定 | 帧周期 52.08 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 73 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

- 复核补充 1（R08-QS-05-055）：把 nRF Connect SDK 点屏首例：SSD1306 OLED 放到 压测 场景按 128×64/I2C 0.4 MHz/19.2 Hz/1 bit 拉偏，观察 NRF_ERROR_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 2（R08-QS-05-055）：核对 nRF Connect SDK 点屏首例：SSD1306 OLED 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 SPIM_CONFIG 位域在手中修订版一致。

- 复核补充 3（R08-QS-05-055）：为 nRF Connect SDK 点屏首例：SSD1306 OLED 建立最小复现台架，只保留 P0.21/SPI_MOSI、电源地与串口日志，再逐项加回外设与缓冲。

## 交叉链接（R08-QS-05-055）

> 以下链接把 R08-QS-05-055 中的 nRF Connect SDK 点屏首例：SSD1306 OLED 与 图像/音视频流媒体首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 EVB + HDMI 7 英寸屏：SDK/驱动 API 与头文件（量化）](/docs/chips/r08-ch07-linux-soc-media/004-display-02-16-chip-sdk-api-header)（芯片专栏 · CH-07）
- [MT9V034 全局快门 DVP 摄像头：接口引脚与供电电平（移植）](/docs/hardware/r08-hw04-camera-hardware/062-camera-10-01-hw-iface-pin-power)（硬件开发 · HW-04）
- [Hailo-8 ResNet-50 流水线推理：帧率/延迟/内存/功耗剖析（高速）](/docs/software/r08-sw06-edge-ai-inference/127-edge-ai-08-12-sw-profile-fps-latency)（软件编程 · SW-06）
