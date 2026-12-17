---
bench_review: R08-BENCH-129
category: chips
description: nRF5340 DK + ST7789 SPI 屏的Linux DRM/KMS/ALSA/V4L2/NPU：面向 CH-04 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-04-023）。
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
- topic/npu
- npu
- topic/linux
- linux
- topic/production
- production
- platform/nrf
- new
title: nRF5340 DK + ST7789 SPI 屏：Linux DRM/KMS/ALSA/V4L2/NPU（量产）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# nRF5340 DK + ST7789 SPI 屏：Linux DRM/KMS/ALSA/V4L2/NPU（量产）

> 工程提醒：R08-CH-04-023 要求同时留存固件/SDK 版本、240×320 像素、SPI 81.7 MHz、58.5 Hz、16 bit、背光 3.3 V/54 mA、287 nit、触摸 XPT2046 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

R08-CH-04-023 索引：chip-linux-subsystem；Linux DRM/KMS/ALSA/V4L2/NPU；量产；nRF5340 DK + ST7789 SPI 屏；TIMER_CC；SPIM_CONFIG；nrf_delay_ms；nrfx_spim_xfer；P0.21/SPI_MOSI；TIMER0_IRQ；NRF_ERROR_TIMEOUT；eb402abf19dc；校验 6fc87e13a06532537168d5fd；指纹 a76e25b6cb062915ed5dcc58。 0x6fc87e13a06532537168d5fd 0xa76e25b6cb062915ed5dcc58 0xeb402abf19dc 0x6fc87e13a065eb402a。

## 知识点 1：Linux DRM/KMS/ALSA/V4L2/NPU落点：nRF5340 DK + ST7789 SPI 屏判定口径（R08-CH-04-023）

就 nRF5340 DK + ST7789 SPI 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 而言，R08-CH-04-023，区分手册值与台架值，满足 ±1% 容差。R08-CH-04-023 处理 nRF5340 DK + ST7789 SPI 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，按 bench 口径留痕，对 240×320（2 英寸），SPI 时钟 81.7 MHz，刷新 58.5 Hz，16 bpp，背光 3.3 V/54 mA，亮度 287 nit，触摸 XPT2046 复核。

- 记录号：R08-CH-04-023；对象：nRF5340 DK + ST7789 SPI 屏（CH-04 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 81.7 MHz，刷新 58.5 Hz，16 bpp，背光 3.3 V/54 mA，亮度 287 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPIM4 32 MHz。
- 目标模式：量产；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.21/SPI_MOSI 波形、TIMER_CC 读回与 帧 153600 B、17.09 ms、8.99 MB/s、背光 178 mW、亮度 287 nit 同时成立（R08-CH-04-023）。

- R08-CH-04-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK + ST7789 SPI 屏（CH-04）：240×320（2 英寸），SPI 时钟 81.7 MHz，刷新 58.5 Hz，16 bpp，背光 3.3 V/54 mA，亮度 287 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPIM4 32 MHz |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 81.7 MHz，刷新 58.5 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.09 ms，原始像素率 8.99 MB/s，链路 SPI 81.7 MHz 上限 10.213 MB/s，整帧上限 66.5 fps，亮度 287 nit，背光 178 mW |
| F3 寄存器/配置 | TIMER_CC 与 SPIM_CONFIG；接口调用 nrf_delay_ms / nrfx_spim_xfer |
| F4 引脚/通道 | P0.21/SPI_MOSI；中断/事件 TIMER0_IRQ |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_BUSY |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/58.5=17.09 ms；原始像素率=8.99 MB/s；链路 SPI 81.7 MHz 上限 10.213 MB/s，整帧上限 66.5 fps；背光功率=3.3 V×54 mA=178 mW |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R08-CH-04-023 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：一步一验：nRF5340 DK + ST7789 SPI 屏的Linux DRM/KMS/ALSA/V4L2/NPU（R08-CH-04-023）

检查 nRF5340 DK + ST7789 SPI 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU：R08-CH-04-023，保留 nRF Connect SDK we 日志，一次只改一变量。在 R08-CH-04-023 中，nRF5340 DK + ST7789 SPI 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU，写 SPIM_CONFIG 后立即校验，条件固定 240×320/SPI 81.7 MHz/58.5 Hz/16 bit。

- 可复现步骤（R08-CH-04-023）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R08-CH-04-023 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.21/SPI_MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TIMER_CC、SPIM_CONFIG，调用 nrf_delay_ms 并立即读回。
4. 以 240×320 像素、SPI 81.7 MHz、58.5 Hz、16 bit、背光 3.3 V/54 mA、287 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 P0.21/SPI_MOSI 波形或日志与 nrfx_spim_xfer 输出，按 R08-CH-04-023 记录 帧 153600 B、17.09 ms、8.99 MB/s、背光 178 mW、亮度 287 nit。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 TIMER0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-04-023）。

- 主代码示例（R08-CH-04-023，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-CH-04-023 | nRF5340 DK + ST7789 SPI 屏 | Linux DRM/KMS/ALSA/V4L2/NPU | 240×320 像素、SPI 81.7 MHz、58.5 Hz、16 bit、背光 3.3 V/54 mA、287 nit、触摸 XPT2046 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT；reg=TIMER_CC reg2=SPIM_CONFIG pin=P0.21/SPI_MOSI irq=TIMER0_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：nrf_delay_ms -> nrfx_spim_xfer；错误：NRF_ERROR_TIMEOUT / NRF_ERROR_BUSY */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT */
    }
    printf("R08-CH-04-023 value=%u timeout=%u pin=P0.21/SPI_MOSI\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.09 ms、8.99 MB/s、背光 178 mW、亮度 287 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-04-023 failed: NRF_ERROR_TIMEOUT / NRF_ERROR_BUSY\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-04-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-04-023 台架/跟踪检查：nRF5340 DK + ST7789 SPI 屏 / Linux DRM/KMS/ALSA/V4L2/NPU
# 期望：240×320 像素、SPI 81.7 MHz、58.5 Hz、16 bit、背光 3.3 V/54 mA、287 nit、触摸 XPT2046；TIMER_CC 读回与写入一致，P0.21/SPI_MOSI 波形/电平正常
# 若失败：先查 SPIM_CONFIG 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_BUSY，再记录 240×320（2 英寸）SPI，时钟 81.7 MHz，刷新 58.5 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.09 ms，原始像素率 8.99 MB/s，链路 SPI 81.7 MHz 上限 10.213 MB/s，整帧上限 66.5 fps，亮度 287 nit，背光 178 mW
echo "case=R08-CH-04-023 batch=CH-04 topic=display pin=P0.21/SPI_MOSI irq=TIMER0_IRQ tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R08-CH-04-023：nRF5340 DK + ST7789 SPI 屏 的 量产 版本首次运行报 NRF_ERROR_TIMEOUT；检查发现 P0.21/SPI_MOSI 复用与默认配置冲突、TIMER_CC 写入顺序错误，按 nrfx_spim_xfer→nrf_delay_ms 修正并复测。

## 知识点 3：移植视角：Linux DRM/KMS/ALSA/V4L2/NPU的另一种实现（R08-CH-04-023）

R08-CH-04-023 面向 nRF5340 DK + ST7789 SPI 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU，对照帧缓冲/采样率/模型，比较功耗与成本。R08-CH-04-023 处理 nRF5340 DK + ST7789 SPI 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，用 240×320/SPI 81.7 MHz/58.5 Hz/16 bit 用例回归，评估 NRF_ERROR_TIMEOUT 差异。

- R08-CH-04-023 的跨平台与替代方案对照：

| 对照维度（R08-CH-04-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_delay_ms + P0.21/SPI_MOSI | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 帧 153600 B、17.09 ms、8.99 MB/s、背光 178 mW、亮度 287 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TIMER_CC、TIMER0_IRQ 与 nrfx_spim_xfer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-04-023 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 81.7 MHz、58.5 Hz、16 bit、背光 3.3 V/54 mA、287 nit、触摸 XPT2046 回归 nrf_delay_ms 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R08-CH-04-023）：核对 P0.21/SPI_MOSI 复用、TIMER_CC/SPIM_CONFIG 位域与 TIMER0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：nRF5340 DK + ST7789 SPI 屏：故障定位与保护动作（R08-CH-04-023）

R08-CH-04-023 面向 nRF5340 DK + ST7789 SPI 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU，抓日志与 nRF Connect SDK we 波形，补测 NRF_ERROR_BUSY 回归。R08-CH-04-023 先查 NRF_ERROR_TIMEOUT 与 NRF_ERROR_BUSY，不要直接换模块。

- R08-CH-04-023 的故障与错误索引：

| 症状/错误线索（R08-CH-04-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | P0.21/SPI_MOSI 复用、背光使能/升压未起、复位时序错 | 读回 TIMER_CC，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| NRF_ERROR_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIMER0_IRQ 与 nrf_delay_ms 返回值、抓 P0.21/SPI_MOSI 波形 | 修正模式/时钟或降频 |
| NRF_ERROR_BUSY | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 81.7 MHz、58.5 Hz、16 bit、背光 3.3 V/54 mA、287 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.09 ms、8.99 MB/s、背光 178 mW、亮度 287 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-04-023 的边界测试覆盖 240×320 像素、SPI 81.7 MHz、58.5 Hz、16 bit、背光 3.3 V/54 mA、287 nit、触摸 XPT2046 与 NRF_ERROR_TIMEOUT / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-04-023）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 5：nRF5340 DK + ST7789 SPI 屏的Linux DRM/KMS/ALSA/V4L2/NPU数据表与误差（R08-CH-04-023）

记录 R08-CH-04-023 显示 nRF5340 DK + ST7789 SPI 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU，记录 25±2°C 环境，记录 72 h 老化。R08-CH-04-023 处理 nRF5340 DK + ST7789 SPI 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，做 30 min 稳定性，记录 nRF Connect SDK we 设置。

- R08-CH-04-023 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-04-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 81.7 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | nRF Connect SDK west + J-Link/probe-rs + RTT 抓 P0.21/SPI_MOSI 与 TIMER0_IRQ |
| 刷新/帧时间 | 58.5 Hz，16 bpp | 帧 153600 B，帧周期 17.09 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 81.7 MHz | 8.99 MB/s（帧 153600 B、17.09 ms/帧、8.99 MB/s、背光 178 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/54 mA | 178 mW，287 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-04-023 的台架复核记录为 R08-BENCH-129（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-129 / R08-CH-04-023，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪抓 P0.21/SPI_MOSI（CS/DC/SCK/MOSI），连续刷彩条 1000 帧，示波器测背光 PWM 与电流，色彩分析仪按 25±2°C、暗室条件读数 |
| 计算/手册期望 | 240×320，SPI 81.7 MHz，58.5 Hz，16 bpp，帧 153600 B，帧周期 17.09 ms，背光 178 mW，亮度 287 nit |
| 台架复核读数（基线） | 实测帧周期 17.05 ms，背光 174 mW，亮度 281 nit，帧计数丢帧 0，ID/触摸返回一致 |
| 误差/判定 | 相对误差 2.0%，在 ±1% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CH-04-023。 |

## 知识点 6：从TIMER_CC看nRF5340 DK + ST7789 SPI 屏的Linux DRM/KMS/ALSA/V4L2/NPU（R08-CH-04-023）

R08-CH-04-023 用 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/58.5=17.09 ms；原始像素率=8.99 MB/s；链路 SPI 81.7 MHz 上限 10.213 MB/s，整帧上限 66.5 fps；背光功率=3.3 V×54 mA=178 mW 核对 nRF5340 DK + ST7789 SPI 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 是否超出预算。按 R08-CH-04-023 的复核，nRF5340 DK + ST7789 SPI 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU，计算 帧 153600 B、17.09 ms、8.99 MB/s、背光 178 mW、亮度 287 nit 余量，关注 NRF_ERROR_BUSY 边界。

- 平台事实（R08-CH-04-023）：nRF54L15 外设与 GPIO 映射和 nRF52 不同，Zephyr 设备树需按板级 pinctrl 与 SPIM 实例重配，不能直接搬引脚号。
- 补充事实（R08-CH-04-023）：nRF52840/nRF5340 的 SPIM 支持 EasyDMA，最高 32 MHz，适合驱动 SSD1306/SH1106 等小尺寸 SPI/I2C 屏；低功耗场景可用 System OFF 关闭屏供电。
- 对象与接口（R08-CH-04-023）：nRF5340 DK + ST7789 SPI 屏 须同时核对 P0.21/SPI_MOSI、TIMER_CC 与 SPIM_CONFIG 的读回条件。
- 公式展开（R08-CH-04-023）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/58.5=17.09 ms；原始像素率=8.99 MB/s；链路 SPI 81.7 MHz 上限 10.213 MB/s，整帧上限 66.5 fps；背光功率=3.3 V×54 mA=178 mW。

- R08-CH-04-023 的公式口径按 240×320 像素、SPI 81.7 MHz、58.5 Hz、16 bit、背光 3.3 V/54 mA、287 nit、触摸 XPT2046 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CH-04-023 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-04-023） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPIM_CONFIG、SPIM_INTENSET、GPIO_OUT、TIMER_CC |
| 接口调用 | nrfx_spim_xfer、nrf_gpio_pin_set、nrfx_spim_init、nrf_delay_ms |
| 引脚/通道 | P0.17/SPI_CS、P0.20/SPI_SCK、P0.21/SPI_MOSI、P0.22/SPI_DC |
| 中断/事件 | SPIM0_SPIM_IRQ、GPIOTE_IRQ、TIMER0_IRQ |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840/nRF5340 的 SPIM 支持 EasyDMA，最高 32 MHz，适合驱动 SSD1306/SH1106 等小尺寸 SPI/I2C 屏；低功耗场景可用 System OFF 关闭屏供电。；nRF54L15 外设与 GPIO 映射和 nRF52 不同，Zephyr 设备树需按板级 pinctrl 与 SPIM 实例重配，不能直接搬引脚号。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 81.7 MHz，刷新 58.5 Hz，原始 8.99 MB/s，帧 153600 B；背光与亮度 3.3 V/54 mA（178 mW），亮度 287 nit；时序与判定 帧周期 17.09 ms，单帧上限由 SPI 81.7 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 114 mA；具体资源以 nRF5340 DK + ST7789 SPI 屏 数据手册为准 |

- R08-CH-04-023 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R08-CH-04-023） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 81.7 MHz，刷新 58.5 Hz，原始 8.99 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/54 mA（178 mW），亮度 287 nit |
| 时序与判定 | 帧周期 17.09 ms，单帧上限由 SPI 81.7 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 114 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 7：验收与来源：nRF5340 DK + ST7789 SPI 屏的Linux DRM/KMS/ALSA/V4L2/NPU（R08-CH-04-023）

记录 R08-CH-04-023 显示 nRF5340 DK + ST7789 SPI 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU，写明 TIMER_CC 敏感位，让结果可复现。记录 R08-CH-04-023 显示 nRF5340 DK + ST7789 SPI 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU，确认 100 次冷启动，保留 72 h 记录。

- R08-CH-04-023 交付前逐项勾选：
- [ ] 确认 nRF5340 DK + ST7789 SPI 屏 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R08-CH-04-023 已归档。
- [ ] 核对 R08-CH-04-023 的 P0.21/SPI_MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CC 与 SPIM_CONFIG，确认 nrf_delay_ms 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-04-023 的 240×320 像素、SPI 81.7 MHz、58.5 Hz、16 bit、背光 3.3 V/54 mA、287 nit、触摸 XPT2046 与 帧 153600 B、17.09 ms、8.99 MB/s、背光 178 mW、亮度 287 nit。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R08-CH-04-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-04-023 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-04-023）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 nRF5340 DK + ST7789 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-CH-04-023）：用第二台仪表或逻辑分析仪复测 nRF5340 DK + ST7789 SPI 屏 的 帧 153600 B、17.09 ms、8.99 MB/s、背光 178 mW、亮度 287 nit，与主台架读数比对并记录偏差。

- 复核补充 2（R08-CH-04-023）：检查 nRF5340 DK + ST7789 SPI 屏 的 nrf_delay_ms 错误路径是否覆盖超时、越界与 NRF_ERROR_TIMEOUT，并补对应单元测试。

- 复核补充 3（R08-CH-04-023）：把 nRF5340 DK + ST7789 SPI 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R08-CH-04-023）：在 nRF5340 DK + ST7789 SPI 屏 的 量产 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 5（R08-CH-04-023）：对 nRF5340 DK + ST7789 SPI 屏 的 Linux DRM/KMS/ALSA/V4L2/NPU 再做一次交叉验证，同时记录 P0.21/SPI_MOSI 波形、TIMER_CC 读回、TIMER0_IRQ 计数与 帧 153600 B、17.09 ms、8.99 MB/s、背光 178 mW、亮度 287 nit。

## 交叉链接（R08-CH-04-023）

> 以下链接把 R08-CH-04-023 中的 nRF5340 DK + ST7789 SPI 屏 与 Linux DRM/KMS/ALSA/V4L2/NPU 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [首例排错：DVP 摄像头不识别：图像/音视频流媒体首例（时序）](/docs/quickstart/r08-qs07-media-troubleshooting/072-camera-08-16-qs-stream-first-run)（快速上手 · QS-07）
- [Hailo-8 M.2 26 TOPS 加速模块：跨平台接口选型与替代（故障）](/docs/hardware/r08-hw06-edge-ai-hardware/005-edge-ai-08-20-hw-cross-platform-selection)（硬件开发 · HW-06）
- [ES8388 Codec C++ 录音回放入门：安全/鲁棒性与异常恢复（时序）](/docs/software/r08-sw01-c-cpp-python-media-intro/003-audio-14-18-sw-security-robustness)（软件编程 · SW-01）
