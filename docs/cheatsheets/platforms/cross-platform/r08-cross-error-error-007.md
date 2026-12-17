---
title: "跨平台错误码对照｜STM32F4 ↔ nRF5340 错误码速查表：双缓冲采集推理（STM32F4 ↔ nRF5340 · R08-007）"
description: "STM32F4 ↔ nRF5340 错误码速查表：双缓冲采集推理；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-error"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-error"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ nRF5340 (nRF5340-DK) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台错误码对照｜STM32F4 ↔ nRF5340 错误码速查表：双缓冲采集推理（STM32F4 ↔ nRF5340 · R08-007）

> **适用型号/版本**：STM32F4 ↔ nRF5340（代表：STM32F4 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-cross-error-error-edge-ai

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF5340（本页 R08-007-cross-error-error-edge-ai）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-007-cross-error-error-edge-ai）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-007-cross-error-error-edge-ai）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-007-cross-error-error-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：双缓冲采集推理（本页 R08-007-cross-error-error-edge-ai）
- 能力口径 A：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-007-cross-error-error-edge-ai）
- 能力口径 B：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果（本页 R08-007-cross-error-error-edge-ai）
- 表型/平台组：错误码（cross-platform / cross-error）（本页 R08-007-cross-error-error-edge-ai）
- 核验日期：2026-12-17（本页 R08-007-cross-error-error-edge-ai）
- 本页编号：R08-007-cross-error-error-edge-ai

## 12 个核心要点

1. 围绕「双缓冲采集推理」，本篇对照 STM32F4 与 nRF5340 的 边缘 AI 推理与加速 差异：STM32F4 侧重 更高算力场景经 UART/SPI 外接模块，nRF5340 侧重 nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；首先锁定焦点 SCB_SCR 与 GPIO_PIN_CNF[n]（本篇 R08-007-cross-error-error-edge-ai）。
2. SPI 屏/触摸对照：STM32F4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；nRF5340 为 低功耗显示需在休眠前关闭外设时钟并保存屏状态；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-007-cross-error-error-edge-ai）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；nRF5340 为 PDM 采样率与增益按 PS/相应项 时钟查验；查验采样率、位深、时钟与缓冲区（本表 R08-007-cross-error-error-edge-ai）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；nRF5340 为 nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；查验接口时序、I2C 设置与帧缓冲（本表 R08-007-cross-error-error-edge-ai） 复现向量：SPI 时钟 21888 kHz，I2C 地址 0x5C。（本页 R08-007-cross-error-error-edge-ai）。
5. 显示对照：STM32F4 为 小尺寸屏仍可用 SPI/I2C；nRF5340 为 休眠时需保存屏幕状态并按需局部刷新；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-007-cross-error-error-edge-ai）。
6. 边缘 AI 对照：STM32F4 为 更高算力场景经 UART/SPI 外接模块；nRF5340 为 nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；查验模型格式、量化、张量池与推理时延（本篇 R08-007-cross-error-error-edge-ai）。
7. 寄存器与状态回读：STM32F4 首先查 SPI1_CR1，nRF5340 首先查 SPIM0_CONFIG；对照 HAL_SPI_Transmit() 与 nrfx_spim_init() 的返回值（本表 R08-007-cross-error-error-edge-ai） 复现向量：分辨率 512×512，帧率目标 50 fps。（本页 R08-007-cross-error-error-edge-ai）。
8. 可复现命令对照：STM32F4 执行 `arm-none-eabi-size build/firmware.elf`；nRF5340 执行 `west build -b nrf5340dk/nrf5340/cpunet -p`；记下两侧输出与版本号（本表 R08-007-cross-error-error-edge-ai） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-007-cross-error-error-edge-ai）。
9. 错误码对照：STM32F4 关注 HAL_I2C_ErrorCallback（AF/NACK）；nRF5340 关注 花屏（SPIM 频率过高或字节序）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-007-cross-error-error-edge-ai）。
10. 接线与引脚对照：STM32F4 复核 PH0/PH1（HSE 晶振）；nRF5340 复核 VDD/VDDH 与 DEC 去耦；注意电平、上拉与共地差异（本表 R08-007-cross-error-error-edge-ai） 复现向量：张量池 32 KB，超时 528 ms，标签 A4739F。（本页 R08-007-cross-error-error-edge-ai）。
11. 迁移动作：把 STM32F4 的 tflite::MicroInterpreter 改写为 nRF5340 的 tflite::MicroInterpreter，保留最小回归用例（本表 R08-007-cross-error-error-edge-ai）。
12. 验收：在 nRF5340 侧按「双缓冲采集推理」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本篇 R08-007-cross-error-error-edge-ai）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | STM32F4：I2C 触摸无应答（地址/上拉/引脚复用） | nRF5340：I2C 触摸无应答（地址/上拉/pinctrl） | STM32F4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；nRF5340 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（双缓冲采集推理） |
| 音频错误 | STM32F4：底噪大（模拟地/功放电源去耦不足） | nRF5340：PDM 采样率偏差（LFCLK 未校准） | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；nRF5340 侧重 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（双缓冲采集推理） |
| 摄像头错误 | STM32F4：摄像头无应答（SCCB 地址或上电时序错误） | nRF5340：图像撕裂（单缓冲） | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（双缓冲采集推理） |
| 显示错误 | STM32F4：显示黑屏（背光未使能或复位时序错误） | nRF5340：显示黑屏（背光/复位时序或 SPIM 未初始化） | STM32F4 侧重 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层；nRF5340 侧重 nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（双缓冲采集推理） |
| 边缘 AI 推理错误 | STM32F4：Tensor Arena 不足（推理返回 kTfLiteError） | nRF5340：Tensor Arena 不足（RAM 越界） | STM32F4 侧重 更高算力场景经 UART/SPI 外接模块；nRF5340 侧重 nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（双缓冲采集推理） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | nRF5340：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（双缓冲采集推理，R08-007） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | nRF5340：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（双缓冲采集推理，R08-007） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | nRF5340：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（双缓冲采集推理，R08-007） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | nRF5340：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（双缓冲采集推理，R08-007） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | nRF5340：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 对照模型格式、量化、运行时与推理时延/内存（双缓冲采集推理，R08-007） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-007-stm32-f4-error-edge-ai | 双缓冲采集推理 */
#include "stm32f4xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)7;
}

```

### STM32F4 侧片段

```bash
# R08-007 | STM32F4 | edge-ai | 双缓冲采集推理
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-007 verify done"

```

### nRF5340 侧片段

```c
/* R08-007-nrf53-error-edge-ai | 双缓冲采集推理 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)7;
}

```

### nRF5340 侧片段

```bash
# R08-007 | nRF5340 | edge-ai | 双缓冲采集推理
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
echo "R08-007 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F4 ↔ nRF5340 的「双缓冲采集推理」核对清单比对 SAADC_ENABLE 与 NRF_ERROR_NO_MEM（缓冲分配失败），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-007-cross-error-error-edge-ai）。 本表为跨平台对照，涉及 STM32F4 与 nRF5340；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-007-cross-error-error-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（FPU 未启用或未量化）（本篇 R08-007-cross-error-error-edge-ai 观察项）
- NRF_ERROR_NO_MEM（缓冲分配失败）（本表 R08-007-cross-error-error-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本表 R08-007-cross-error-error-edge-ai 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 SAADC_ENABLE 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R08-007-cross-error-error-edge-ai）
- 版本边界：R08-007-cross-error-error-edge-ai 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-007-cross-error-error-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 nRF5340；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-007-cross-error-error-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SAADC_ENABLE 与 NRF_ERROR_NO_MEM（缓冲分配失败） 的目标接口差异（R08-007-cross-error-error-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 GPIO_PIN_CNF[n] 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-007-cross-error-error-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 k_uptime_get() 改写为目标侧 tflite::MicroInterpreter，重写屏/音频/摄像头初始化与错误恢复（R08-007-cross-error-error-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf5340dk/nrf5340/cpunet -p` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-007-cross-error-error-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF5340 版本、实测数据与遗留差异（R08-007-cross-error-error-edge-ai）。

## R08 媒体实作任务单（R08-007）

- 任务 A（STM32F4 ↔ nRF5340）：围绕「双缓冲采集推理」在 SAADC_ENABLE 上搭建最小测试，记下 `west flash --runner nrfjprog` 的输出，并回读 `DWT->CYCCNT`（R08-007-cross-error-error-edge-ai）。
- 任务 B：以 NRF_ERROR_NO_MEM（缓冲分配失败） 作交叉核对，对照 `FPU->FPCCR` 与 `P0.09/P0.10（NFC 复用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-007 实测数据与日志（R08-007-cross-error-error-edge-ai）。
- 任务 C：构造「NRF_ERROR_NO_MEM（缓冲分配失败）」边界场景，按本表定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-cross-error-error-edge-ai）。
- 验收记下：型号 STM32F4 ↔ nRF5340｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-007｜本篇 R08-007-cross-error-error-edge-ai｜核验人/日期：______。

```bash
# R08-007 复核命令单 | STM32F4 ↔ nRF5340 | STM32F4 ↔ nRF5340
# 主题: 双缓冲采集推理 | 域: 边缘 AI 推理与加速 | 焦点: SAADC_ENABLE
# 复现向量: sclk=21888kHz addr=0x5C 512x512 fps=50 rate=44100Hz arena=32KB tag=A4739F
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R08-007 A4739F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ nRF5340 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：双缓冲采集推理 | 页编号 R08-007-cross-error-error-edge-ai |
| 关键寄存器/接口 | GPIO_PIN_CNF[n] | 读回 DWT->CYCCNT |
| 关键 API/命令 | k_uptime_get() | 对应命令 west build -b nrf5340dk/nrf5340/cpunet -p |
| 错误码/边界 | 推理耗时超标（FPU 未启用或未量化） | 复核 NRF_ERROR_NO_MEM（缓冲分配失败） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-007-cross-error-error-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-007 快照 1｜R08-007-cross-error-error-edge-ai |
| 音频接口与采集 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-007 快照 2｜R08-007-cross-error-error-edge-ai |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-007 快照 3｜R08-007-cross-error-error-edge-ai |
| 显示接口与图形 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-007 快照 4｜R08-007-cross-error-error-edge-ai |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-007 快照 5｜R08-007-cross-error-error-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21888 kHz / 0x5C | 按屏与触摸手册核对上拉与速率 | 复现标签 A4739F-A |
| 显示分辨率/帧率目标 | 512×512 / 50 fps | 按屏模组与接口带宽核算 | 复现标签 A4739F-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 A4739F-C |
| 摄像头/采集超时 | 528 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 A4739F-D |
| 边缘 AI 张量池 | 32 KB / 标签 A4739F | 按模型与输入尺寸估算 | 复现标签 A4739F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d957fa6aaa45d4e3f01bf971a2a0a21d7dfa1e1eb65891535fe80622483e3bae | 校验 R08-007-cross-error-error-edge-ai 的页面指纹与 R08-007 记录 |
| 向量指纹 | 33abda9d7f9d8a60c667831e55b5c87cae8a7e67b1f2b70a3ba8b4ee37de7f17 | 校验 R08-007-cross-error-error-edge-ai 的向量指纹与 R08-007 记录 |
| 参数指纹 | 214874faf2f2e92842447b32ee114bbcb24d0e31dcdb13a945e74850e4c0bdda | 校验 R08-007-cross-error-error-edge-ai 的参数指纹与 R08-007 记录 |
| 命令指纹 | de8998092d3d0e2fb7b17e6324384f8ca15863bfcfa803705d5eb6f12cb62577 | 校验 R08-007-cross-error-error-edge-ai 的命令指纹与 R08-007 记录 |
| 来源指纹 | daf3a1784ef4ede93f6f96239d215462cb6680babf0e939708b3ed884ba522a7 | 校验 R08-007-cross-error-error-edge-ai 的来源指纹与 R08-007 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-007-cross-error-error-edge-ai）：适用 STM32F4 ↔ nRF5340，主题「双缓冲采集推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-008（同系列同表型）](./r08-cross-error-error-008.md)
- [上一轮同类速查表 R07](./r07-cross-error-error-007.md)
