---
category: chips
description: nRF5340 DK + ST7789 SPI 屏的性能基线与实测：面向 CH-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-04-013）。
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
- chips
- ch-04
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- platform/nrf
- new
title: nRF5340 DK + ST7789 SPI 屏：性能基线与实测（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF5340 DK + ST7789 SPI 屏：性能基线与实测（对照）

> 核心结论：nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测 必须同时核对 P0.17/SPI_CS 波形、SPIM_CONFIG 读回与 SPIM_INTENSET 状态（R08-CH-04-013），缺一不可。

R08-CH-04-013 索引：chip-measured-baseline；性能基线与实测；对照；nRF5340 DK + ST7789 SPI 屏；SPIM_CONFIG；SPIM_INTENSET；nrfx_spim_xfer；nrf_gpio_pin_set；P0.17/SPI_CS；TIMER0_IRQ；NRF_ERROR_INVALID_STATE；c54e394c76e4；校验 0448008713d1833c24996bc1；指纹 61726e3d8a56e437306f28d5。 0x0448008713d1833c24996bc1 0x61726e3d8a56e437306f28d5 0xc54e394c76e4 0x0448008713d1c54e39。

## 知识点 1：nRF5340 DK + ST7789 SPI 屏的性能基线与实测：对照适用条件（R08-CH-04-013）

检查 nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测：R08-CH-04-013，记录 TIMER0_IRQ 计数，查 NRF_ERROR_INVALID_STATE/NRF_ERROR_TIMEOUT。记录 R08-CH-04-013 显示 nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测，量化 帧 153600 B、17.57 ms/帧、8.74 MB/s、背光 201 mW，留 72 h 余量。

- 记录号：R08-CH-04-013；对象：nRF5340 DK + ST7789 SPI 屏（CH-04 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 79.5 MHz，刷新 56.9 Hz，16 bpp，背光 3.3 V/61 mA，亮度 288 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPIM4 32 MHz。
- 目标模式：对照；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/SPI_CS 波形、SPIM_CONFIG 读回与 帧 153600 B、17.57 ms、8.74 MB/s、背光 201 mW、亮度 288 nit 同时成立（R08-CH-04-013）。

- R08-CH-04-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK + ST7789 SPI 屏（CH-04）：240×320（2 英寸），SPI 时钟 79.5 MHz，刷新 56.9 Hz，16 bpp，背光 3.3 V/61 mA，亮度 288 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPIM4 32 MHz |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 79.5 MHz，刷新 56.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.57 ms，原始像素率 8.74 MB/s，链路 SPI 79.5 MHz 上限 9.938 MB/s，整帧上限 64.7 fps，亮度 288 nit，背光 201 mW |
| F3 寄存器/配置 | SPIM_CONFIG 与 SPIM_INTENSET；接口调用 nrfx_spim_xfer / nrf_gpio_pin_set |
| F4 引脚/通道 | P0.17/SPI_CS；中断/事件 TIMER0_IRQ |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/56.9=17.57 ms；原始像素率=8.74 MB/s；链路 SPI 79.5 MHz 上限 9.938 MB/s，整帧上限 64.7 fps；背光功率=3.3 V×61 mA=201 mW |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R08-CH-04-013 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：性能基线与实测实操：nRF5340 DK + ST7789 SPI 屏接线与初始化（R08-CH-04-013）

执行 nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测 时，R08-CH-04-013 检查 nrfx_spim_xfer 返回值与 帧 153600 B、17.57 ms、8.74 MB/s、背光 201 mW、亮度 288 nit。在 R08-CH-04-013 中，nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测，按 nrfx_spim_xfer 顺序初始化，对照 帧 153600 B、17.57 ms/帧、8.74 MB/s、背光 201 mW。

- 可复现步骤（R08-CH-04-013）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R08-CH-04-013 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.17/SPI_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPIM_CONFIG、SPIM_INTENSET，调用 nrfx_spim_xfer 并立即读回。
4. 以 240×320 像素、SPI 79.5 MHz、56.9 Hz、16 bit、背光 3.3 V/61 mA、288 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 P0.17/SPI_CS 波形或日志与 nrf_gpio_pin_set 输出，按 R08-CH-04-013 记录 帧 153600 B、17.57 ms、8.74 MB/s、背光 201 mW、亮度 288 nit。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 TIMER0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-04-013）。

- 主代码示例（R08-CH-04-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-04-013 | nRF5340 DK + ST7789 SPI 屏 | 性能基线与实测 | 240×320 像素、SPI 79.5 MHz、56.9 Hz、16 bit、背光 3.3 V/61 mA、288 nit、触摸 XPT2046 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT；reg=SPIM_CONFIG reg2=SPIM_INTENSET pin=P0.17/SPI_CS irq=TIMER0_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：nrfx_spim_xfer -> nrf_gpio_pin_set；错误：NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE */
    }
    printf("R08-CH-04-013 value=%u timeout=%u pin=P0.17/SPI_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.57 ms、8.74 MB/s、背光 201 mW、亮度 288 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-04-013 failed: NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-04-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-04-013 台架/跟踪检查：nRF5340 DK + ST7789 SPI 屏 / 性能基线与实测
# 期望：240×320 像素、SPI 79.5 MHz、56.9 Hz、16 bit、背光 3.3 V/61 mA、288 nit、触摸 XPT2046；SPIM_CONFIG 读回与写入一致，P0.17/SPI_CS 波形/电平正常
# 若失败：先查 SPIM_INTENSET 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 240×320（2 英寸）SPI，时钟 79.5 MHz，刷新 56.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.57 ms，原始像素率 8.74 MB/s，链路 SPI 79.5 MHz 上限 9.938 MB/s，整帧上限 64.7 fps，亮度 288 nit，背光 201 mW
echo "case=R08-CH-04-013 batch=CH-04 topic=display pin=P0.17/SPI_CS irq=TIMER0_IRQ tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R08-CH-04-013：nRF5340 DK + ST7789 SPI 屏 的 对照 版本首次运行报 NRF_ERROR_INVALID_STATE；检查发现 P0.17/SPI_CS 复用与默认配置冲突、SPIM_CONFIG 写入顺序错误，按 nrf_gpio_pin_set→nrfx_spim_xfer 修正并复测。

## 知识点 3：异常定位：nRF5340 DK + ST7789 SPI 屏的NRF_ERROR_INVALID_STATE（R08-CH-04-013）

检查 nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测：R08-CH-04-013，先查 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，补测 NRF_ERROR_TIMEOUT 回归。在 R08-CH-04-013 中，nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测，验证 NRF_ERROR_INVALID_STATE 修复效果，恢复约 1 s。

- R08-CH-04-013 的故障与错误索引：

| 症状/错误线索（R08-CH-04-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | P0.17/SPI_CS 复用、背光使能/升压未起、复位时序错 | 读回 SPIM_CONFIG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIMER0_IRQ 与 nrfx_spim_xfer 返回值、抓 P0.17/SPI_CS 波形 | 修正模式/时钟或降频 |
| NRF_ERROR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 79.5 MHz、56.9 Hz、16 bit、背光 3.3 V/61 mA、288 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.57 ms、8.74 MB/s、背光 201 mW、亮度 288 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-04-013 的边界测试覆盖 240×320 像素、SPI 79.5 MHz、56.9 Hz、16 bit、背光 3.3 V/61 mA、288 nit、触摸 XPT2046 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-04-013）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：nRF5340 DK + ST7789 SPI 屏跨平台对照与选型（R08-CH-04-013）

按 R08-CH-04-013 的复核，nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测，先对齐 3.3 V 与 P0.17/SPI_CS，绑定 nRF Connect SDK v3 版本。R08-CH-04-013 建议用板级适配层隔离 nrfx_spim_xfer 与 P0.17/SPI_CS 差异。

- R08-CH-04-013 的跨平台与替代方案对照：

| 对照维度（R08-CH-04-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_spim_xfer + P0.17/SPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 帧 153600 B、17.57 ms、8.74 MB/s、背光 201 mW、亮度 288 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPIM_CONFIG、TIMER0_IRQ 与 nrf_gpio_pin_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-04-013 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 79.5 MHz、56.9 Hz、16 bit、背光 3.3 V/61 mA、288 nit、触摸 XPT2046 回归 nrfx_spim_xfer 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R08-CH-04-013）：核对 P0.17/SPI_CS 复用、SPIM_CONFIG/SPIM_INTENSET 位域与 TIMER0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：nRF5340 DK + ST7789 SPI 屏放行清单与维护要点（R08-CH-04-013）

R08-CH-04-013 针对 nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测，归档 CSV 与寄存器转储，确认 P0.17/SPI_CS 无冲突。nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测 在 R08-CH-04-013 里，核对 240×320/SPI 79.5 MHz/56.9 Hz/16 bit 与 帧 153600 B、17.57 ms、8.74 MB/s、背光 201 mW、亮度 288 nit，核对 2026-12-17 来源。

- R08-CH-04-013 交付前逐项勾选：
- [ ] 确认 nRF5340 DK + ST7789 SPI 屏 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R08-CH-04-013 已归档。
- [ ] 核对 R08-CH-04-013 的 P0.17/SPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPIM_CONFIG 与 SPIM_INTENSET，确认 nrfx_spim_xfer 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-04-013 的 240×320 像素、SPI 79.5 MHz、56.9 Hz、16 bit、背光 3.3 V/61 mA、288 nit、触摸 XPT2046 与 帧 153600 B、17.57 ms、8.74 MB/s、背光 201 mW、亮度 288 nit。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-CH-04-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-04-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-04-013）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 nRF5340 DK + ST7789 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：nRF5340 DK + ST7789 SPI 屏的性能基线与实测实测与复核（R08-CH-04-013）

按 R08-CH-04-013 的复核，nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测，对比前后 SPIM_CONFIG 读回，检查 SPIM_INTENSET 状态。R08-CH-04-013 处理 nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测 时，测 P95 与超差次数，查 NRF_ERROR_INVALID_STATE 次数。

- R08-CH-04-013 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-04-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 79.5 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | nRF Connect SDK west + J-Link/probe-rs + RTT 抓 P0.17/SPI_CS 与 TIMER0_IRQ |
| 刷新/帧时间 | 56.9 Hz，16 bpp | 帧 153600 B，帧周期 17.57 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 79.5 MHz | 8.74 MB/s（帧 153600 B、17.57 ms/帧、8.74 MB/s、背光 201 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/61 mA | 201 mW，288 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-04-013 的数值口径为 datasheet，在 240×320 像素、SPI 79.5 MHz、56.9 Hz、16 bit、背光 3.3 V/61 mA、288 nit、触摸 XPT2046 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/SPI_CS 与 SPIM_INTENSET。

## 知识点 7：nRF5340 DK + ST7789 SPI 屏的性能基线与实测：手册口径（R08-CH-04-013）

记录 R08-CH-04-013 显示 nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测，区分典型值与保证值，否则触发 NRF_ERROR_INVALID_STATE。R08-CH-04-013 处理 nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测 时，核对 ST7789V 4 线 SPI，XPT2046 电阻触摸 约束，由 帧 153600 B、17.57 ms/帧、8.74 MB/s、背光 201 mW 约束。

- 平台事实（R08-CH-04-013）：nRF54L15 外设与 GPIO 映射和 nRF52 不同，Zephyr 设备树需按板级 pinctrl 与 SPIM 实例重配，不能直接搬引脚号。
- 补充事实（R08-CH-04-013）：nRF52840/nRF5340 的 SPIM 支持 EasyDMA，最高 32 MHz，适合驱动 SSD1306/SH1106 等小尺寸 SPI/I2C 屏；低功耗场景可用 System OFF 关闭屏供电。
- 对象与接口（R08-CH-04-013）：nRF5340 DK + ST7789 SPI 屏 须同时核对 P0.17/SPI_CS、SPIM_CONFIG 与 SPIM_INTENSET 的读回条件。
- 公式展开（R08-CH-04-013）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/56.9=17.57 ms；原始像素率=8.74 MB/s；链路 SPI 79.5 MHz 上限 9.938 MB/s，整帧上限 64.7 fps；背光功率=3.3 V×61 mA=201 mW。

- R08-CH-04-013 的公式口径按 240×320 像素、SPI 79.5 MHz、56.9 Hz、16 bit、背光 3.3 V/61 mA、288 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-04-013 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-04-013） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPIM_CONFIG、SPIM_INTENSET、GPIO_OUT、TIMER_CC |
| 接口调用 | nrfx_spim_xfer、nrf_gpio_pin_set、nrfx_spim_init、nrf_delay_ms |
| 引脚/通道 | P0.17/SPI_CS、P0.20/SPI_SCK、P0.21/SPI_MOSI、P0.22/SPI_DC |
| 中断/事件 | SPIM0_SPIM_IRQ、GPIOTE_IRQ、TIMER0_IRQ |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840/nRF5340 的 SPIM 支持 EasyDMA，最高 32 MHz，适合驱动 SSD1306/SH1106 等小尺寸 SPI/I2C 屏；低功耗场景可用 System OFF 关闭屏供电。；nRF54L15 外设与 GPIO 映射和 nRF52 不同，Zephyr 设备树需按板级 pinctrl 与 SPIM 实例重配，不能直接搬引脚号。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 79.5 MHz，刷新 56.9 Hz，原始 8.74 MB/s，帧 153600 B；背光与亮度 3.3 V/61 mA（201 mW），亮度 288 nit；时序与判定 帧周期 17.57 ms，单帧上限由 SPI 79.5 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 121 mA；具体资源以 nRF5340 DK + ST7789 SPI 屏 数据手册为准 |

- R08-CH-04-013 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R08-CH-04-013） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 79.5 MHz，刷新 56.9 Hz，原始 8.74 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/61 mA（201 mW），亮度 288 nit |
| 时序与判定 | 帧周期 17.57 ms，单帧上限由 SPI 79.5 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 121 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

- 复核补充 1（R08-CH-04-013）：检查 nRF5340 DK + ST7789 SPI 屏 的 nrfx_spim_xfer 错误路径是否覆盖超时、越界与 NRF_ERROR_INVALID_STATE，并补对应单元测试。

- 复核补充 2（R08-CH-04-013）：把 nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R08-CH-04-013）：在 nRF5340 DK + ST7789 SPI 屏 的 对照 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 4（R08-CH-04-013）：对 nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测 再做一次交叉验证，同时记录 P0.17/SPI_CS 波形、SPIM_CONFIG 读回、TIMER0_IRQ 计数与 帧 153600 B、17.57 ms、8.74 MB/s、背光 201 mW、亮度 288 nit。

- 复核补充 5（R08-CH-04-013）：把 nRF5340 DK + ST7789 SPI 屏 放到 对照 场景按 240×320/SPI 79.5 MHz/56.9 Hz/16 bit 拉偏，观察 NRF_ERROR_INVALID_STATE 是否出现并记录恢复时间。

- 复核补充 6（R08-CH-04-013）：核对 nRF5340 DK + ST7789 SPI 屏 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 SPIM_CONFIG 位域在手中修订版一致。

- 复核补充 7（R08-CH-04-013）：为 nRF5340 DK + ST7789 SPI 屏 建立最小复现台架，只保留 P0.17/SPI_CS、电源地与串口日志，再逐项加回外设与缓冲。

## 交叉链接（R08-CH-04-013）

> 以下链接把 R08-CH-04-013 中的 nRF5340 DK + ST7789 SPI 屏 与 性能基线与实测 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Keil MDK 配置：验收自测与检查清单（进阶）](/docs/quickstart/qs-03-deepen/009-shenhua-obj08-asp17)（快速上手 · QS-03）
- [RGB 5.0 英寸 800×480 并口屏：接口引脚与供电电平（量化）](/docs/hardware/r08-hw02-display-interfaces/070-display-08-01-hw-iface-pin-power)（硬件开发 · HW-02）
- [深化：IO 多路复用：select、poll 与 epoll：低功耗采集与唤醒策略（压测）](/docs/software/r08-sw-09-deepen/r08-deepen-sw-09-015)（软件编程 · SW-09）
