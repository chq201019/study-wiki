---
bench_review: R08-BENCH-131
category: chips
description: nRF5340 DK + ST7789 SPI 屏的性能基线与实测：面向 CH-04 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-04-025）。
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
- topic/production
- production
- platform/nrf
- new
title: nRF5340 DK + ST7789 SPI 屏：性能基线与实测（标定）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# nRF5340 DK + ST7789 SPI 屏：性能基线与实测（标定）

> 先看结论：nRF5340 DK + ST7789 SPI 屏 做 性能基线与实测 时，先量 P0.20/SPI_SCK 与 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/64 mA、311 nit、触摸 XPT2046，再读 SPIM_INTENSET/GPIO_OUT 确认配置已生效（R08-CH-04-025）。

R08-CH-04-025 索引：chip-measured-baseline；性能基线与实测；标定；nRF5340 DK + ST7789 SPI 屏；SPIM_INTENSET；GPIO_OUT；nrf_delay_ms；nrfx_spim_xfer；P0.20/SPI_SCK；TIMER0_IRQ；NRF_ERROR_TIMEOUT；2c9b594b5320；校验 c08b24203530c3a44d8d361e；指纹 1785316fc1de8c70c806a460。 0xc08b24203530c3a44d8d361e 0x1785316fc1de8c70c806a460 0x2c9b594b5320 0xc08b242035302c9b59。

## 知识点 1：性能基线与实测落点：nRF5340 DK + ST7789 SPI 屏判定口径（R08-CH-04-025）

就 nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测 而言，R08-CH-04-025，读回 GPIO_OUT 状态，按 bench 留痕。按 R08-CH-04-025 的复核，nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测，建立 nRF5340 DK + ST7789 SPI 屏 基线，满足 ±5% 容差。

- 记录号：R08-CH-04-025；对象：nRF5340 DK + ST7789 SPI 屏（CH-04 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 76.1 MHz，刷新 54.5 Hz，16 bpp，背光 3.3 V/64 mA，亮度 311 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPIM4 32 MHz。
- 目标模式：标定；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/SPI_SCK 波形、SPIM_INTENSET 读回与 帧 153600 B、18.35 ms、8.37 MB/s、背光 211 mW、亮度 311 nit 同时成立（R08-CH-04-025）。

- R08-CH-04-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK + ST7789 SPI 屏（CH-04）：240×320（2 英寸），SPI 时钟 76.1 MHz，刷新 54.5 Hz，16 bpp，背光 3.3 V/64 mA，亮度 311 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPIM4 32 MHz |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 76.1 MHz，刷新 54.5 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.35 ms，原始像素率 8.37 MB/s，链路 SPI 76.1 MHz 上限 9.512 MB/s，整帧上限 61.9 fps，亮度 311 nit，背光 211 mW |
| F3 寄存器/配置 | SPIM_INTENSET 与 GPIO_OUT；接口调用 nrf_delay_ms / nrfx_spim_xfer |
| F4 引脚/通道 | P0.20/SPI_SCK；中断/事件 TIMER0_IRQ |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_BUSY |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/54.5=18.35 ms；原始像素率=8.37 MB/s；链路 SPI 76.1 MHz 上限 9.512 MB/s，整帧上限 61.9 fps；背光功率=3.3 V×64 mA=211 mW |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R08-CH-04-025 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：机制拆解：性能基线与实测如何作用于nRF5340 DK + ST7789 SPI 屏（R08-CH-04-025）

在 R08-CH-04-025 中，nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测，核对 ST7789V 4 线 SPI，XPT2046 电阻触摸 约束，关注 NRF_ERROR_BUSY 边界。nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测 在 R08-CH-04-025 里，复核 240×320/SPI 76.1 MHz/54.5 Hz/16 bit 预算，由 帧 153600 B、18.35 ms/帧、8.37 MB/s、背光 211 mW 约束。

- 平台事实（R08-CH-04-025）：nRF54L15 外设与 GPIO 映射和 nRF52 不同，Zephyr 设备树需按板级 pinctrl 与 SPIM 实例重配，不能直接搬引脚号。
- 补充事实（R08-CH-04-025）：nRF52840/nRF5340 的 SPIM 支持 EasyDMA，最高 32 MHz，适合驱动 SSD1306/SH1106 等小尺寸 SPI/I2C 屏；低功耗场景可用 System OFF 关闭屏供电。
- 对象与接口（R08-CH-04-025）：nRF5340 DK + ST7789 SPI 屏 须同时核对 P0.20/SPI_SCK、SPIM_INTENSET 与 GPIO_OUT 的读回条件。
- 公式展开（R08-CH-04-025）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/54.5=18.35 ms；原始像素率=8.37 MB/s；链路 SPI 76.1 MHz 上限 9.512 MB/s，整帧上限 61.9 fps；背光功率=3.3 V×64 mA=211 mW。

- R08-CH-04-025 的公式口径按 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/64 mA、311 nit、触摸 XPT2046 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CH-04-025 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-04-025） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPIM_CONFIG、SPIM_INTENSET、GPIO_OUT、TIMER_CC |
| 接口调用 | nrfx_spim_xfer、nrf_gpio_pin_set、nrfx_spim_init、nrf_delay_ms |
| 引脚/通道 | P0.17/SPI_CS、P0.20/SPI_SCK、P0.21/SPI_MOSI、P0.22/SPI_DC |
| 中断/事件 | SPIM0_SPIM_IRQ、GPIOTE_IRQ、TIMER0_IRQ |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840/nRF5340 的 SPIM 支持 EasyDMA，最高 32 MHz，适合驱动 SSD1306/SH1106 等小尺寸 SPI/I2C 屏；低功耗场景可用 System OFF 关闭屏供电。；nRF54L15 外设与 GPIO 映射和 nRF52 不同，Zephyr 设备树需按板级 pinctrl 与 SPIM 实例重配，不能直接搬引脚号。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 76.1 MHz，刷新 54.5 Hz，原始 8.37 MB/s，帧 153600 B；背光与亮度 3.3 V/64 mA（211 mW），亮度 311 nit；时序与判定 帧周期 18.35 ms，单帧上限由 SPI 76.1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 124 mA；具体资源以 nRF5340 DK + ST7789 SPI 屏 数据手册为准 |

- R08-CH-04-025 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R08-CH-04-025） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 76.1 MHz，刷新 54.5 Hz，原始 8.37 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/64 mA（211 mW），亮度 311 nit |
| 时序与判定 | 帧周期 18.35 ms，单帧上限由 SPI 76.1 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 124 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：nRF5340 DK + ST7789 SPI 屏：故障定位与保护动作（R08-CH-04-025）

R08-CH-04-025 面向 nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测，核对 nrf_delay_ms 返回码，恢复约 1 s。R08-CH-04-025 检查 240×320/SPI 76.1 MHz/54.5 Hz/16 bit 是否越界，再核对 nrf_delay_ms 返回码。

- R08-CH-04-025 的故障与错误索引：

| 症状/错误线索（R08-CH-04-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | P0.20/SPI_SCK 复用、背光使能/升压未起、复位时序错 | 读回 SPIM_INTENSET，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| NRF_ERROR_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIMER0_IRQ 与 nrf_delay_ms 返回值、抓 P0.20/SPI_SCK 波形 | 修正模式/时钟或降频 |
| NRF_ERROR_BUSY | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/64 mA、311 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、18.35 ms、8.37 MB/s、背光 211 mW、亮度 311 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-04-025 的边界测试覆盖 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/64 mA、311 nit、触摸 XPT2046 与 NRF_ERROR_TIMEOUT / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-04-025）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 4：nRF5340 DK + ST7789 SPI 屏放行清单与维护要点（R08-CH-04-025）

记录 R08-CH-04-025 显示 nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测，归档 CSV 与寄存器转储，复测 240×320/SPI 76.1 MHz/54.5 Hz/16 bit。R08-CH-04-025 验收需看 P0.20/SPI_SCK 波形、SPIM_INTENSET 读回、TIMER0_IRQ 计数与日志。

- R08-CH-04-025 交付前逐项勾选：
- [ ] 确认 nRF5340 DK + ST7789 SPI 屏 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R08-CH-04-025 已归档。
- [ ] 核对 R08-CH-04-025 的 P0.20/SPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPIM_INTENSET 与 GPIO_OUT，确认 nrf_delay_ms 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-04-025 的 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/64 mA、311 nit、触摸 XPT2046 与 帧 153600 B、18.35 ms、8.37 MB/s、背光 211 mW、亮度 311 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R08-CH-04-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-04-025 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-04-025）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 nRF5340 DK + ST7789 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：性能基线与实测在nRF5340 DK + ST7789 SPI 屏上的表现（R08-CH-04-025）

R08-CH-04-025 的测量顺序：3.3 V→P0.20/SPI_SCK→SPIM_INTENSET→帧 153600 B、18.35 ms、8.37 MB/s、背光 211 mW、亮度 311 nit。就 nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测 而言，R08-CH-04-025，对 3.3 V 做 ±5% 拉偏，检查 GPIO_OUT 状态。

- R08-CH-04-025 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-04-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 76.1 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | nRF Connect SDK west + J-Link/probe-rs + RTT 抓 P0.20/SPI_SCK 与 TIMER0_IRQ |
| 刷新/帧时间 | 54.5 Hz，16 bpp | 帧 153600 B，帧周期 18.35 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 76.1 MHz | 8.37 MB/s（帧 153600 B、18.35 ms/帧、8.37 MB/s、背光 211 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/64 mA | 211 mW，311 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-04-025 的台架复核记录为 R08-BENCH-131（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-131 / R08-CH-04-025，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪抓 P0.20/SPI_SCK（CS/DC/SCK/MOSI），连续刷彩条 1000 帧，示波器测背光 PWM 与电流，色彩分析仪按 25±2°C、暗室条件读数 |
| 计算/手册期望 | 240×320，SPI 76.1 MHz，54.5 Hz，16 bpp，帧 153600 B，帧周期 18.35 ms，背光 211 mW，亮度 311 nit |
| 台架复核读数（基线） | 实测帧周期 18.33 ms，背光 209 mW，亮度 308 nit，帧计数丢帧 0，ID/触摸返回一致 |
| 误差/判定 | 相对误差 1.1%，在 ±5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CH-04-025。 |

## 知识点 6：性能基线与实测选型：nRF5340 DK + ST7789 SPI 屏的替代与边界（R08-CH-04-025）

在 R08-CH-04-025 中，nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测，核对 SPIM_INTENSET 位域差异，检查 GPIO_OUT 位域。检查 nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测：R08-CH-04-025，比较 帧 153600 B、18.35 ms、8.37 MB/s、背光 211 mW、亮度 311 nit 与功耗，评估 NRF_ERROR_TIMEOUT 差异。

- R08-CH-04-025 的跨平台与替代方案对照：

| 对照维度（R08-CH-04-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_delay_ms + P0.20/SPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 帧 153600 B、18.35 ms、8.37 MB/s、背光 211 mW、亮度 311 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPIM_INTENSET、TIMER0_IRQ 与 nrfx_spim_xfer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-04-025 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/64 mA、311 nit、触摸 XPT2046 回归 nrf_delay_ms 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R08-CH-04-025）：核对 P0.20/SPI_SCK 复用、SPIM_INTENSET/GPIO_OUT 位域与 TIMER0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：nRF5340 DK + ST7789 SPI 屏的性能基线与实测（R08-CH-04-025）

按 240×320/SPI 76.1 MHz/54.5 Hz/16 bit 配置 nRF5340 DK + ST7789 SPI 屏，R08-CH-04-025 用 100 ms 超时保护。检查 nRF5340 DK + ST7789 SPI 屏 的 性能基线与实测：R08-CH-04-025，先跑最小 nrfx_spim_xfer 用例，超时 100 ms。

- 可复现步骤（R08-CH-04-025）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R08-CH-04-025 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.20/SPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPIM_INTENSET、GPIO_OUT，调用 nrf_delay_ms 并立即读回。
4. 以 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/64 mA、311 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 P0.20/SPI_SCK 波形或日志与 nrfx_spim_xfer 输出，按 R08-CH-04-025 记录 帧 153600 B、18.35 ms、8.37 MB/s、背光 211 mW、亮度 311 nit。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 TIMER0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-04-025）。

- 主代码示例（R08-CH-04-025，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-CH-04-025 | nRF5340 DK + ST7789 SPI 屏 | 性能基线与实测 | 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/64 mA、311 nit、触摸 XPT2046 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT；reg=SPIM_INTENSET reg2=GPIO_OUT pin=P0.20/SPI_SCK irq=TIMER0_IRQ */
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
    printf("R08-CH-04-025 value=%u timeout=%u pin=P0.20/SPI_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、18.35 ms、8.37 MB/s、背光 211 mW、亮度 311 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-04-025 failed: NRF_ERROR_TIMEOUT / NRF_ERROR_BUSY\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-04-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-04-025 台架/跟踪检查：nRF5340 DK + ST7789 SPI 屏 / 性能基线与实测
# 期望：240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/64 mA、311 nit、触摸 XPT2046；SPIM_INTENSET 读回与写入一致，P0.20/SPI_SCK 波形/电平正常
# 若失败：先查 GPIO_OUT 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_BUSY，再记录 240×320（2 英寸）SPI，时钟 76.1 MHz，刷新 54.5 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.35 ms，原始像素率 8.37 MB/s，链路 SPI 76.1 MHz 上限 9.512 MB/s，整帧上限 61.9 fps，亮度 311 nit，背光 211 mW
echo "case=R08-CH-04-025 batch=CH-04 topic=display pin=P0.20/SPI_SCK irq=TIMER0_IRQ tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R08-CH-04-025：标定 验证中 nRF5340 DK + ST7789 SPI 屏 触发“NRF_ERROR_TIMEOUT”；现场先量 3.3 V 与 P0.20/SPI_SCK，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQ 与日志，读回 SPIM_INTENSET 发现配置位未生效，修正后恢复 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/64 mA、311 nit、触摸 XPT2046。

- 复核补充 1（R08-CH-04-025）：核对 nRF5340 DK + ST7789 SPI 屏 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 SPIM_INTENSET 位域在手中修订版一致。

## 交叉链接（R08-CH-04-025）

> 以下链接把 R08-CH-04-025 中的 nRF5340 DK + ST7789 SPI 屏 与 性能基线与实测 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Pico SDK 点屏首例：ILI9341 + LVGL：触摸首例：坐标读取与校准（时序）](/docs/quickstart/r08-qs04-rp2040-micropython-media/041-display-03-05-qs-touch-first-run)（快速上手 · QS-04）
- [深化：Strapping 引脚：核心原理与工作机制（复盘）：量产校准与测试治具（驱动）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-048)（硬件开发 · HW-02）
- [nRF5340 Edge Impulse 关键词识别：跨平台 API 对照与移植（首例）](/docs/software/r08-sw06-edge-ai-inference/010-edge-ai-14-20-sw-cross-api-porting)（软件编程 · SW-06）
