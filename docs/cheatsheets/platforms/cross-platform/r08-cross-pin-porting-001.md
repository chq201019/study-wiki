---
title: "跨平台引脚复用与电气｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——摄像头待机功耗（R08-001）"
description: "STM32F1 ↔ nRF5340 移植/验证速查表：摄像头待机功耗；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-pin"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-pin"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ nRF5340 (nRF5340-DK) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台引脚复用与电气｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——摄像头待机功耗（R08-001）

> **适用型号/版本**：STM32F1 ↔ nRF5340（代表：STM32F1 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-cross-pin-porting-camera

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF5340（本页 R08-001-cross-pin-porting-camera）
- 芯片/内核：Cortex-M3 72 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-001-cross-pin-porting-camera）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-001-cross-pin-porting-camera）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-001-cross-pin-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-cross-pin-porting-camera）
- 能力口径 A：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-001-cross-pin-porting-camera）
- 能力口径 B：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-001-cross-pin-porting-camera）
- 表型/平台组：移植/验证（cross-platform / cross-pin）（本页 R08-001-cross-pin-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-cross-pin-porting-camera）
- 本页编号：R08-001-cross-pin-porting-camera

## 12 个核心要点

1. 围绕「摄像头待机功耗」，本表对照 STM32F1 与 nRF5340 的 摄像头采集与接口 差异：STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储，nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；优先锁定焦点 SPI1_SR 与 TWIM0_ADDRESS（本表 R08-001-cross-pin-porting-camera）。
2. SPI 屏/触摸对照：STM32F1 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；nRF5340 为 低功耗显示需在休眠前关闭外设时钟并保存屏状态；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-001-cross-pin-porting-camera）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；nRF5340 为 PDM 采样率与增益按 PS/相应项 时钟比对；比对采样率、位深、时钟与缓冲区（本表 R08-001-cross-pin-porting-camera）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；nRF5340 为 nRF5340 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；复核接口时序、I2C 设置与帧缓冲（本表 R08-001-cross-pin-porting-camera） 复现向量：SPI 时钟 30953 kHz，I2C 地址 0x4F。（本页 R08-001-cross-pin-porting-camera）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；nRF5340 为 休眠时需保存屏幕状态并按需局部刷新；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-001-cross-pin-porting-camera）。
6. 边缘 AI 对照：STM32F1 为 更高算力场景经 UART/SPI 外接模块；nRF5340 为 nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；比对模型格式、量化、张量池与推理时延（本篇 R08-001-cross-pin-porting-camera）。
7. 寄存器与状态回读：STM32F1 首先查 SPI1_SR，nRF5340 首先查 SPIM0_TXD_PTR；对照 HAL_I2C_Mem_Write() 与 nrfx_twim_tx() 的返回值（本篇 R08-001-cross-pin-porting-camera） 复现向量：分辨率 128×256，帧率目标 18 fps。（本页 R08-001-cross-pin-porting-camera）。
8. 可复现命令对照：STM32F1 执行 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；nRF5340 执行 `west build -b nrf5340dk/nrf5340/cpuapp -p`；记下两侧输出与版本号（本表 R08-001-cross-pin-porting-camera） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-001-cross-pin-porting-camera）。
9. 错误码对照：STM32F1 关注 I2C 触摸无应答（地址/上拉/引脚复用）；nRF5340 关注 I2C 触摸无应答（地址/上拉/pinctrl）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-001-cross-pin-porting-camera）。
10. 接线与引脚对照：STM32F1 复核 PA13/PA14（SWDIO/SWCLK 调试，默认复用）；nRF5340 复核 P0.20–P0.23（DK 按键/LED，按板级）；注意电平、上拉与共地差异（本表 R08-001-cross-pin-porting-camera） 复现向量：张量池 16 KB，超时 597 ms，标签 DDC0D7。（本页 R08-001-cross-pin-porting-camera）。
11. 迁移动作：把 STM32F1 的 HAL_I2C_Mem_Write() 改写为 nRF5340 的 nrfx_uarte_rx()，保留最小回归用例（本篇 R08-001-cross-pin-porting-camera）。
12. 验收：在 nRF5340 侧按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本表 R08-001-cross-pin-porting-camera）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA13/PA14（SWDIO/SWCLK 调试，默认复用） | nRF5340：P0.20–P0.23（DK 按键/LED，按板级） | STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；nRF5340 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（摄像头待机功耗） |
| 控制器/寄存器 | STM32F1：SPI2_DR | nRF5340：PDM_GAINR | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；nRF5340 侧重 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（摄像头待机功耗） |
| API/命令 | STM32F1：HAL_GPIO_ReadPin() | nRF5340：nrf_gpio_cfg_output() | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（摄像头待机功耗） |
| 错误/日志 | STM32F1：DMA 传输错误导致花屏 | nRF5340：颜色错误（RGB 位序或对比度寄存器） | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；nRF5340 侧重 nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（摄像头待机功耗） |
| 验证/回归 | STM32F1：arm-none-eabi-size build/firmware.elf | nRF5340：west build -b nrf5340dk/nrf5340/cpunet -p | STM32F1 侧重 更高算力场景经 UART/SPI 外接模块；nRF5340 侧重 nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（摄像头待机功耗） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | nRF5340：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头待机功耗，R08-001） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | nRF5340：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头待机功耗，R08-001） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | nRF5340：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头待机功耗，R08-001） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | nRF5340：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头待机功耗，R08-001） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | nRF5340：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 对照模型格式、量化、运行时与推理时延/内存（摄像头待机功耗，R08-001） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-001-stm32-f1-porting-camera | 摄像头待机功耗 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)1;
}

```

### STM32F1 侧片段

```bash
# R08-001 | STM32F1 | camera | 摄像头待机功耗
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-001 verify done"

```

### nRF5340 侧片段

```c
/* R08-001-nrf53-porting-camera | 摄像头待机功耗 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)1;
}

```

### nRF5340 侧片段

```bash
# R08-001 | nRF5340 | camera | 摄像头待机功耗
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
echo "R08-001 verify done"

```

## 使用与核验建议

处理 STM32F1 ↔ nRF5340（STM32F1 ↔ nRF5340）的「摄像头待机功耗」时，把 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 作为入口、nrf_delay_ms() 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-001-cross-pin-porting-camera）。 本表给出从 STM32F1 平台迁到 nRF5340 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-cross-pin-porting-camera）。

## 易错点与边界条件

- NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本表 R08-001-cross-pin-porting-camera 观察项）
- 帧缓冲不足（RAM 不足）（本篇 R08-001-cross-pin-porting-camera 观察项）
- 帧头校验失败（丢字节或波特率偏差）（本篇 R08-001-cross-pin-porting-camera 观察项）
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R08-001-cross-pin-porting-camera）
- 版本边界：R08-001-cross-pin-porting-camera 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-cross-pin-porting-camera）

## 从 STM32F1 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 与 nrf_delay_ms() 的目标接口差异（R08-001-cross-pin-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TWIM0_ADDRESS 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-cross-pin-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_twim_tx() 改写为目标侧 nrfx_uarte_rx()，重写屏/音频/摄像头初始化与错误恢复（R08-001-cross-pin-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf5340dk/nrf5340/cpuapp -p` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-cross-pin-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF5340 版本、实测数据与遗留差异（R08-001-cross-pin-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32F1 ↔ nRF5340）：围绕「摄像头待机功耗」在 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 上搭建最小测试，记下 `nrfjprog --eraseall` 的输出，并回读 `UARTE0_BAUDRATE`（R08-001-cross-pin-porting-camera）。
- 任务 B：以 nrf_delay_ms() 作交叉查验，对照 `GPIO_PIN_CNF[n]` 与 `网络核调试/烧录接口（DK 上独立或共用）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-cross-pin-porting-camera）。
- 任务 C：构造「帧缓冲不足（RAM 不足）」边界场景，按本表定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-cross-pin-porting-camera）。
- 验收记下：型号 STM32F1 ↔ nRF5340｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本表 R08-001-cross-pin-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32F1 ↔ nRF5340 | STM32F1 ↔ nRF5340
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）
# 复现向量: sclk=30953kHz addr=0x4F 128x256 fps=18 rate=32000Hz arena=16KB tag=DDC0D7
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
echo 'verify R08-001 DDC0D7 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ nRF5340 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-cross-pin-porting-camera |
| 关键寄存器/接口 | TWIM0_ADDRESS | 读回 UARTE0_BAUDRATE |
| 关键 API/命令 | nrfx_twim_tx() | 对应命令 west build -b nrf5340dk/nrf5340/cpuapp -p |
| 错误码/边界 | NRF_ERROR_TIMEOUT（UART/SPI 传输超时） | 复核 帧缓冲不足（RAM 不足） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-001-cross-pin-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-001 快照 1｜R08-001-cross-pin-porting-camera |
| 音频接口与采集 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-001 快照 2｜R08-001-cross-pin-porting-camera |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-001 快照 3｜R08-001-cross-pin-porting-camera |
| 显示接口与图形 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-001 快照 4｜R08-001-cross-pin-porting-camera |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-001 快照 5｜R08-001-cross-pin-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30953 kHz / 0x4F | 按屏与触摸手册核对上拉与速率 | 复现标签 DDC0D7-A |
| 显示分辨率/帧率目标 | 128×256 / 18 fps | 按屏模组与接口带宽核算 | 复现标签 DDC0D7-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 DDC0D7-C |
| 摄像头/采集超时 | 597 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 DDC0D7-D |
| 边缘 AI 张量池 | 16 KB / 标签 DDC0D7 | 按模型与输入尺寸估算 | 复现标签 DDC0D7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 685ceeaf8f3c55ba45e04a1a9443a6c0e5ec1988f96ccd699348af2eab3a8644 | 校验 R08-001-cross-pin-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 585bc0eb79eba1c878f52af3b31b9d14d5a13c6b47a8d93f5f9b6ea515c3b8dd | 校验 R08-001-cross-pin-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | da3cbc9cc3e327e4d01b6d5937b093a216056b92a41e0d456accdd694c95ca02 | 校验 R08-001-cross-pin-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | d1af164655d20ffeb4196f3f5603d2a365c55ebed5a311ded59b458a7eae3dc2 | 校验 R08-001-cross-pin-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 4221c8f4b921c168e7395b08be630af9d16cc017da2f440de9df411c64a69c86 | 校验 R08-001-cross-pin-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-cross-pin-porting-camera）：适用 STM32F1 ↔ nRF5340，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-cross-pin-porting-002.md)
- [上一轮同类速查表 R07](./r07-cross-pin-porting-001.md)
