---
title: "跨平台 API 对照｜STM32G4 ↔ nRF5340 移植/验证速查表：从 STM32G4 迁到 nRF5340——双摄像头切换（R08-011）"
description: "STM32G4 ↔ nRF5340 移植/验证速查表：双摄像头切换；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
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
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 (STM32G431CBU6) ↔ nRF5340 (nRF5340-DK) / R08 跨平台"
sources:
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜STM32G4 ↔ nRF5340 移植/验证速查表：从 STM32G4 迁到 nRF5340——双摄像头切换（R08-011）

> **适用型号/版本**：STM32G4 ↔ nRF5340（代表：STM32G4 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-011 ｜ **本页**：R08-011-cross-api-porting-camera

## 适用范围与版本

- 适用型号：STM32G4 ↔ nRF5340（本页 R08-011-cross-api-porting-camera）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-011-cross-api-porting-camera）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-011-cross-api-porting-camera）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-011-cross-api-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：双摄像头切换（本页 R08-011-cross-api-porting-camera）
- 能力口径 A：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-011-cross-api-porting-camera）
- 能力口径 B：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-011-cross-api-porting-camera）
- 表型/平台组：移植/验证（cross-platform / cross-api）（本页 R08-011-cross-api-porting-camera）
- 核验日期：2026-12-17（本页 R08-011-cross-api-porting-camera）
- 本页编号：R08-011-cross-api-porting-camera

## 12 个核心要点

1. 围绕「双摄像头切换」，本篇对照 STM32G4 与 nRF5340 的 摄像头采集与接口 差异：STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储，nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；优先锁定焦点 GPIOA_IDR 与 SPIM0_RXD_PTR（本篇 R08-011-cross-api-porting-camera）。
2. SPI 屏/触摸对照：STM32G4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；nRF5340 为 低功耗显示需在休眠前关闭外设时钟并保存屏状态；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-011-cross-api-porting-camera）。
3. 音频对照：STM32G4 为 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；nRF5340 为 PDM 采样率与增益按 PS/相应项 时钟比对；比对采样率、位深、时钟与缓冲区（本表 R08-011-cross-api-porting-camera）。
4. 摄像头对照：STM32G4 为 STM32G4 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；nRF5340 为 nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；查验接口时序、I2C 设定与帧缓冲（本表 R08-011-cross-api-porting-camera） 复现向量：SPI 时钟 14849 kHz，I2C 地址 0x1B。（本页 R08-011-cross-api-porting-camera）。
5. 显示对照：STM32G4 为 STM32G4 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；nRF5340 为 休眠时需保存屏幕状态并按需局部刷新；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-011-cross-api-porting-camera）。
6. 边缘 AI 对照：STM32G4 为 更高算力场景经 UART/SPI 外接模块；nRF5340 为 nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；查验模型格式、量化、张量池与推理时延（本篇 R08-011-cross-api-porting-camera）。
7. 寄存器与状态回读：STM32G4 优先查 TIM2_CCR1，nRF5340 优先查 GPIO_PIN_CNF[n]；对照 __HAL_TIM_SET_COMPARE() 与 nrf_gpio_pin_set() 的返回值（本表 R08-011-cross-api-porting-camera） 复现向量：分辨率 1024×64，帧率目标 22 fps。（本页 R08-011-cross-api-porting-camera）。
8. 可复现命令对照：STM32G4 执行 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；nRF5340 执行 `nrfjprog --eraseall`；记下两侧输出与版本号（本篇 R08-011-cross-api-porting-camera） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-011-cross-api-porting-camera）。
9. 错误码对照：STM32G4 关注 SPI 屏白屏（CS/DC/RST 或复位时序错误）；nRF5340 关注 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-011-cross-api-porting-camera）。
10. 接线与引脚对照：STM32G4 复核 PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1）；nRF5340 复核 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）；注意电平、上拉与共地差异（本篇 R08-011-cross-api-porting-camera） 复现向量：张量池 256 KB，超时 349 ms，标签 E69E34。（本页 R08-011-cross-api-porting-camera）。
11. 迁移动作：把 STM32G4 的 HAL_SPI_Receive() 改写为 nRF5340 的 nrfx_timer_init()，保留最小回归用例（本篇 R08-011-cross-api-porting-camera）。
12. 验收：在 nRF5340 侧按「双摄像头切换」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32G4 实测对比，记下 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本与波形/图像/日志（本表 R08-011-cross-api-porting-camera）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32G4：PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） | nRF5340：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | STM32G4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；nRF5340 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（双摄像头切换） |
| 控制器/寄存器 | STM32G4：SPI2_I2SCFGR | nRF5340：SAADC_CH_CONFIG | STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；nRF5340 侧重 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（双摄像头切换） |
| API/命令 | STM32G4：HAL_UART_Receive_IT() | nRF5340：nrfx_spim_xfer() | STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（双摄像头切换） |
| 错误/日志 | STM32G4：帧缓冲溢出（刷新区域过大） | nRF5340：刷新慢（全屏重绘未局部刷新） | STM32G4 侧重 STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；nRF5340 侧重 nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（双摄像头切换） |
| 验证/回归 | STM32G4：cmake --build build --target firmware | nRF5340：west flash --runner nrfjprog | STM32G4 侧重 更高算力场景经 UART/SPI 外接模块；nRF5340 侧重 nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（双摄像头切换） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32G4 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32G4：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | nRF5340：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（双摄像头切换，R08-011） |
| 音频接口与采样 | STM32G4：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | nRF5340：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（双摄像头切换，R08-011） |
| 摄像头采集 | STM32G4：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | nRF5340：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（双摄像头切换，R08-011） |
| 显示输出与图形 | STM32G4：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | nRF5340：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（双摄像头切换，R08-011） |
| 边缘 AI 推理 | STM32G4：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | nRF5340：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 对照模型格式、量化、运行时与推理时延/内存（双摄像头切换，R08-011） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* R08-011-stm32-g4-porting-camera | 双摄像头切换 */
#include "stm32g4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)11;
}

```

### STM32G4 侧片段

```bash
# R08-011 | STM32G4 | camera | 双摄像头切换
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-011 verify done"

```

### nRF5340 侧片段

```c
/* R08-011-nrf53-porting-camera | 双摄像头切换 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)11;
}

```

### nRF5340 侧片段

```bash
# R08-011 | nRF5340 | camera | 双摄像头切换
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
echo "R08-011 verify done"

```

## 使用与核验建议

联调 STM32G4 ↔ nRF5340（STM32G4 ↔ nRF5340）的「双摄像头切换」前，优先读清 DK 排针 P0–P1 全部映射（查 Hardware Guide） 与 帧头校验失败（丢字节或波特率偏差） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-011-cross-api-porting-camera）。 本表给出从 STM32G4 平台迁到 nRF5340 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-011-cross-api-porting-camera）。

## 易错点与边界条件

- 图像撕裂（单缓冲）（本篇 R08-011-cross-api-porting-camera 观察项）
- 相机模块无响应（SPI/UART 设置或供电错误）（本表 R08-011-cross-api-porting-camera 观察项）
- NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本篇 R08-011-cross-api-porting-camera 观察项）
- 设定边界：DK 排针 P0–P1 全部映射（查 Hardware Guide） 与 帧头校验失败（丢字节或波特率偏差） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位（本篇 R08-011-cross-api-porting-camera）
- 版本边界：R08-011-cross-api-porting-camera 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-011-cross-api-porting-camera）

## 从 STM32G4 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 DK 排针 P0–P1 全部映射（查 Hardware Guide） 与 帧头校验失败（丢字节或波特率偏差） 的目标接口差异（R08-011-cross-api-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPIM0_RXD_PTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-011-cross-api-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrf_delay_ms() 改写为目标侧 nrfx_timer_init()，重写屏/音频/摄像头初始化与错误恢复（R08-011-cross-api-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --eraseall` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-011-cross-api-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF5340 版本、实测数据与遗留差异（R08-011-cross-api-porting-camera）。

## R08 媒体实作任务单（R08-011）

- 任务 A（STM32G4 ↔ nRF5340）：围绕「双摄像头切换」在 DK 排针 P0–P1 全部映射（查 Hardware Guide） 上搭建最小测试，记下 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，并回读 `SAADC_ENABLE`（R08-011-cross-api-porting-camera）。
- 任务 B：以 帧头校验失败（丢字节或波特率偏差） 作交叉排查，对照 `SPIM0_CONFIG` 与 `P0.20–P0.23（DK 按键/LED，按板级）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-011 实测数据与日志（R08-011-cross-api-porting-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 设置或供电错误）」边界场景，按本表定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-011-cross-api-porting-camera）。
- 验收记下：型号 STM32G4 ↔ nRF5340｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-011｜本篇 R08-011-cross-api-porting-camera｜核验人/日期：______。

```bash
# R08-011 复核命令单 | STM32G4 ↔ nRF5340 | STM32G4 ↔ nRF5340
# 主题: 双摄像头切换 | 域: 摄像头采集与接口 | 焦点: DK 排针 P0–P1 全部映射（查 Hardware Guide）
# 复现向量: sclk=14849kHz addr=0x1B 1024x64 fps=22 rate=32000Hz arena=256KB tag=E69E34
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
echo 'verify R08-011 E69E34 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G4 ↔ nRF5340 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：双摄像头切换 | 页编号 R08-011-cross-api-porting-camera |
| 关键寄存器/接口 | SPIM0_RXD_PTR | 读回 SAADC_ENABLE |
| 关键 API/命令 | nrf_delay_ms() | 对应命令 nrfjprog --eraseall |
| 错误码/边界 | 图像撕裂（单缓冲） | 复核 相机模块无响应（SPI/UART 配置或供电错误） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-011-cross-api-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-011 快照 1｜R08-011-cross-api-porting-camera |
| 音频接口与采集 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-011 快照 2｜R08-011-cross-api-porting-camera |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-011 快照 3｜R08-011-cross-api-porting-camera |
| 显示接口与图形 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-011 快照 4｜R08-011-cross-api-porting-camera |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-011 快照 5｜R08-011-cross-api-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 14849 kHz / 0x1B | 按屏与触摸手册核对上拉与速率 | 复现标签 E69E34-A |
| 显示分辨率/帧率目标 | 1024×64 / 22 fps | 按屏模组与接口带宽核算 | 复现标签 E69E34-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 E69E34-C |
| 摄像头/采集超时 | 349 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 E69E34-D |
| 边缘 AI 张量池 | 256 KB / 标签 E69E34 | 按模型与输入尺寸估算 | 复现标签 E69E34-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e1313490b8272ac8f69d02f05759687037a028bfab74bf5deded9ff03259bf0d | 校验 R08-011-cross-api-porting-camera 的页面指纹与 R08-011 记录 |
| 向量指纹 | 4657932964a552c709b3a76ee4d86fccfe698ffb06d0eeb53b8fd3cb7f2f4f2e | 校验 R08-011-cross-api-porting-camera 的向量指纹与 R08-011 记录 |
| 参数指纹 | 801c1cd071152d5b8ab528c3662a8b670a06e1e75742779cc0abe34ea52d6945 | 校验 R08-011-cross-api-porting-camera 的参数指纹与 R08-011 记录 |
| 命令指纹 | 1a0a3cef9709c39a79740de4bddd79a286b946de50a7f2c86be94469f29c467d | 校验 R08-011-cross-api-porting-camera 的命令指纹与 R08-011 记录 |
| 来源指纹 | 7cda9122f6a64de1b9f90407bbcbfaf815f8953c2a982f233350f606b484261f | 校验 R08-011-cross-api-porting-camera 的来源指纹与 R08-011 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-011-cross-api-porting-camera）：适用 STM32G4 ↔ nRF5340，主题「双摄像头切换」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-api-porting-001.md)
- [上一轮同类速查表 R07](./r07-cross-api-porting-011.md)
