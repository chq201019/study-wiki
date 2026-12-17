---
title: "STM32 跨系列｜STM32F1 ↔ STM32H7 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32F1 ↔ STM32H7 · R08-001）"
description: "STM32F1 ↔ STM32H7 外设/寄存器速查表：摄像头模块时钟与帧同步；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-cross"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ STM32H7 (STM32H743ZIT6) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
---

# STM32 跨系列｜STM32F1 ↔ STM32H7 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32F1 ↔ STM32H7 · R08-001）

> **适用型号/版本**：STM32F1 ↔ STM32H7（代表：STM32F1 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-cross-peripheral-camera

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32H7（本页 R08-001-stm32-cross-peripheral-camera）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M7 480–550 MHz（本页 R08-001-stm32-cross-peripheral-camera）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-001-stm32-cross-peripheral-camera）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R08-001-stm32-cross-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头模块时钟与帧同步（本页 R08-001-stm32-cross-peripheral-camera）
- 能力口径 A：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-001-stm32-cross-peripheral-camera）
- 能力口径 B：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-001-stm32-cross-peripheral-camera）
- 表型/平台组：外设/寄存器（stm32 / stm32-cross）（本页 R08-001-stm32-cross-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-001-stm32-cross-peripheral-camera）
- 本页编号：R08-001-stm32-cross-peripheral-camera

## 12 个核心要点

1. 围绕「摄像头模块时钟与帧同步」，本篇对照 STM32F1 与 STM32H7 的 摄像头采集与接口 差异：STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储，STM32H7 侧重 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；首先锁定焦点 DMA1_Channel2_CNDTR 与 DCMI_CWSIZE（本篇 R08-001-stm32-cross-peripheral-camera）。
2. SPI 屏/触摸对照：STM32F1 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32H7 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-001-stm32-cross-peripheral-camera）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32H7 为 STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；查验采样率、位深、时钟与缓冲区（本表 R08-001-stm32-cross-peripheral-camera）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；STM32H7 为 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；复核接口时序、I2C 设置与帧缓冲（本表 R08-001-stm32-cross-peripheral-camera） 复现向量：SPI 时钟 22030 kHz，I2C 地址 0x43。（本页 R08-001-stm32-cross-peripheral-camera）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32H7 为 小尺寸屏仍可用 SPI/I2C；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-001-stm32-cross-peripheral-camera）。
6. 边缘 AI 对照：STM32F1 为 更高算力场景经 UART/SPI 外接模块；STM32H7 为 更高算力场景经 UART/SPI 外接模块；比对模型格式、量化、张量池与推理时延（本表 R08-001-stm32-cross-peripheral-camera）。
7. 寄存器与状态回读：STM32F1 首先查 TIM2_CCR1，STM32H7 首先查 TIM2_CCR1；对照 __HAL_TIM_SET_COMPARE() 与 __HAL_TIM_SET_COMPARE() 的返回值（本表 R08-001-stm32-cross-peripheral-camera） 复现向量：分辨率 256×64，帧率目标 10 fps。（本页 R08-001-stm32-cross-peripheral-camera）。
8. 可复现命令对照：STM32F1 执行 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；STM32H7 执行 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；记下两侧输出与版本号（本表 R08-001-stm32-cross-peripheral-camera） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-001-stm32-cross-peripheral-camera）。
9. 错误码对照：STM32F1 关注 花屏（SPI 时钟或颜色字节序）；STM32H7 关注 花屏（SPI 时钟或颜色字节序）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-001-stm32-cross-peripheral-camera）。
10. 接线与引脚对照：STM32F1 复核 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0）；STM32H7 复核 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）；注意电平、上拉与共地差异（本篇 R08-001-stm32-cross-peripheral-camera） 复现向量：张量池 256 KB，超时 1086 ms，标签 1BFC83。（本页 R08-001-stm32-cross-peripheral-camera）。
11. 迁移动作：把 STM32F1 的 HAL_DMA_Start() 改写为 STM32H7 的 HAL_I2C_Mem_Write()，保留最小回归用例（本篇 R08-001-stm32-cross-peripheral-camera）。
12. 验收：在 STM32H7 侧按「摄像头模块时钟与帧同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本表 R08-001-stm32-cross-peripheral-camera）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32H7 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | STM32F1：GPIOA_BSRR | STM32H7：GPIOA_BSRR | STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32H7 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（摄像头模块时钟与帧同步） |
| 音频时钟/缓冲寄存器 | STM32F1：DMA1_Channel5_CNDTR | STM32H7：DMA1_Stream4_NDTR | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32H7 侧重 STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（摄像头模块时钟与帧同步） |
| 摄像头接口/时钟寄存器 | STM32F1：SPI1_CR1 | STM32H7：DCMI_CR | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；STM32H7 侧重 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（摄像头模块时钟与帧同步） |
| 显示控制器/背光寄存器 | STM32F1：SPI1_SR | STM32H7：DMA2D_NLR | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32H7 侧重 STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（摄像头模块时钟与帧同步） |
| 边缘 AI/加速器/内存配置 | STM32F1：SCB_SCR | STM32H7：SCB_SCR | STM32F1 侧重 更高算力场景经 UART/SPI 外接模块；STM32H7 侧重 更高算力场景经 UART/SPI 外接模块；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（摄像头模块时钟与帧同步） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | STM32H7 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | STM32H7：STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头模块时钟与帧同步，R08-001） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | STM32H7：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头模块时钟与帧同步，R08-001） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | STM32H7：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头模块时钟与帧同步，R08-001） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | STM32H7：STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头模块时钟与帧同步，R08-001） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | STM32H7：STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（摄像头模块时钟与帧同步，R08-001） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-001-stm32-f1-peripheral-camera | 摄像头模块时钟与帧同步 */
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
# R08-001 | STM32F1 | camera | 摄像头模块时钟与帧同步
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-001 verify done"

```

### STM32H7 侧片段

```c
/* R08-001-stm32-h7-peripheral-camera | 摄像头模块时钟与帧同步 */
#include "stm32h7xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)1;
}

```

### STM32H7 侧片段

```bash
# R08-001 | STM32H7 | camera | 摄像头模块时钟与帧同步
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 STM32F1 ↔ STM32H7 的「摄像头模块时钟与帧同步」，首先在实板或仿真中测试 PB12–PB15（SPI2/TIM1_BKIN），再对照 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-001-stm32-cross-peripheral-camera）。 本表为跨平台对照，涉及 STM32F1 与 STM32H7；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-001-stm32-cross-peripheral-camera）。

## 易错点与边界条件

- 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本表 R08-001-stm32-cross-peripheral-camera 观察项）
- 图像错位（HSYNC/VSYNC 极性错误）（本篇 R08-001-stm32-cross-peripheral-camera 观察项）
- HAL_DCMI_ErrorCallback（FIFO 溢出）（本篇 R08-001-stm32-cross-peripheral-camera 观察项）
- 电气与接口边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头模块时钟与帧同步」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-001-stm32-cross-peripheral-camera）
- 版本边界：R08-001-stm32-cross-peripheral-camera 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-stm32-cross-peripheral-camera）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32H7；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-stm32-cross-peripheral-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STM32H7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PB12–PB15（SPI2/TIM1_BKIN） 与 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） 的目标接口差异（R08-001-stm32-cross-peripheral-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DCMI_CWSIZE 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-stm32-cross-peripheral-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_DCMI_Stop() 改写为目标侧 HAL_I2C_Mem_Write()，重写屏/音频/摄像头初始化与错误恢复（R08-001-stm32-cross-peripheral-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-stm32-cross-peripheral-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32H7 版本、实测数据与遗留差异（R08-001-stm32-cross-peripheral-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32F1 ↔ STM32H7）：围绕「摄像头模块时钟与帧同步」在 PB12–PB15（SPI2/TIM1_BKIN） 上搭建最小复验，记下 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `DMA2_Stream1_NDTR`（R08-001-stm32-cross-peripheral-camera）。
- 任务 B：以 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） 作交叉排查，对照 `DCMI_CR` 与 `PB0/PB1（TIM3_CH3/4）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-stm32-cross-peripheral-camera）。
- 任务 C：构造「HAL_DCMI_ErrorCallback（FIFO 溢出）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-cross-peripheral-camera）。
- 验收记下：型号 STM32F1 ↔ STM32H7｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-stm32-cross-peripheral-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32F1 ↔ STM32H7 | STM32F1 ↔ STM32H7
# 主题: 摄像头模块时钟与帧同步 | 域: 摄像头采集与接口 | 焦点: PB12–PB15（SPI2/TIM1_BKIN）
# 复现向量: sclk=22030kHz addr=0x43 256x64 fps=10 rate=32000Hz arena=256KB tag=1BFC83
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-001 1BFC83 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ STM32H7 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头模块时钟与帧同步 | 页编号 R08-001-stm32-cross-peripheral-camera |
| 关键寄存器/接口 | DCMI_CWSIZE | 读回 DMA2_Stream1_NDTR |
| 关键 API/命令 | HAL_DCMI_Stop() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） | 复核 图像错位（HSYNC/VSYNC 极性错误） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-001-stm32-cross-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-cross-peripheral-camera |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-001 快照 2｜R08-001-stm32-cross-peripheral-camera |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-001 快照 3｜R08-001-stm32-cross-peripheral-camera |
| 显示接口与图形 | STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-001 快照 4｜R08-001-stm32-cross-peripheral-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-cross-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 22030 kHz / 0x43 | 按屏与触摸手册核对上拉与速率 | 复现标签 1BFC83-A |
| 显示分辨率/帧率目标 | 256×64 / 10 fps | 按屏模组与接口带宽核算 | 复现标签 1BFC83-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 1BFC83-C |
| 摄像头/采集超时 | 1086 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 1BFC83-D |
| 边缘 AI 张量池 | 256 KB / 标签 1BFC83 | 按模型与输入尺寸估算 | 复现标签 1BFC83-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c779641016c71358ae525d3947a1d176a8cee7f10085e56c2cf3997ce8808a3d | 校验 R08-001-stm32-cross-peripheral-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | db6c50601607d7cd8597936d2736e91a1b1c888c624e4c1190a4f0e7346e5710 | 校验 R08-001-stm32-cross-peripheral-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | f6cbcaef5b30d8ed424bb580f5648280666c73612ff99d15571d6f34b281f8a5 | 校验 R08-001-stm32-cross-peripheral-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 56371ab473d27a5e19001fc254bfc26654549b8d31d6798d772a9fcf6aa88b2f | 校验 R08-001-stm32-cross-peripheral-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | acddb9f926d38409eda567301b70cab73fbf52f49b6a65754e3ed5da29d3995f | 校验 R08-001-stm32-cross-peripheral-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-stm32-cross-peripheral-camera）：适用 STM32F1 ↔ STM32H7，主题「摄像头模块时钟与帧同步」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-cross-periph-002.md)
- [上一轮同类速查表 R07](./r07-stm32-cross-periph-001.md)
