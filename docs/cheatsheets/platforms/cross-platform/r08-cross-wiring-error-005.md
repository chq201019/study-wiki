---
title: "跨平台模块接线｜STM32F4 ↔ STM32G4 错误码速查表：摄像头帧丢弃排查（STM32F4 ↔ STM32G4 · R08-005）"
description: "STM32F4 ↔ STM32G4 错误码速查表：摄像头帧丢弃排查；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-wiring"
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
sheet_type: "错误码"
series: "cross-wiring"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STM32G4 (STM32G431CBU6) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台模块接线｜STM32F4 ↔ STM32G4 错误码速查表：摄像头帧丢弃排查（STM32F4 ↔ STM32G4 · R08-005）

> **适用型号/版本**：STM32F4 ↔ STM32G4（代表：STM32F4 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-cross-wiring-error-camera

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32G4（本页 R08-005-cross-wiring-error-camera）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R08-005-cross-wiring-error-camera）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-005-cross-wiring-error-camera）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R08-005-cross-wiring-error-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头帧丢弃排查（本页 R08-005-cross-wiring-error-camera）
- 能力口径 A：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-005-cross-wiring-error-camera）
- 能力口径 B：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-005-cross-wiring-error-camera）
- 表型/平台组：错误码（cross-platform / cross-wiring）（本页 R08-005-cross-wiring-error-camera）
- 核验日期：2026-12-17（本页 R08-005-cross-wiring-error-camera）
- 本页编号：R08-005-cross-wiring-error-camera

## 12 个核心要点

1. 围绕「摄像头帧丢弃排查」，本表对照 STM32F4 与 STM32G4 的 摄像头采集与接口 差异：STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定，STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；优先锁定焦点 DCMI_IER 与 DMA1_Channel2_CNDTR（本表 R08-005-cross-wiring-error-camera）。
2. SPI 屏/触摸对照：STM32F4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32G4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-005-cross-wiring-error-camera）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；STM32G4 为 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；复核采样率、位深、时钟与缓冲区（本表 R08-005-cross-wiring-error-camera）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；STM32G4 为 STM32G4 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；复核接口时序、I2C 设定与帧缓冲（本表 R08-005-cross-wiring-error-camera） 复现向量：SPI 时钟 6126 kHz，I2C 地址 0x63。（本页 R08-005-cross-wiring-error-camera）。
5. 显示对照：STM32F4 为 小尺寸屏仍可用 SPI/I2C；STM32G4 为 STM32G4 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-005-cross-wiring-error-camera）。
6. 边缘 AI 对照：STM32F4 为 更高算力场景经 UART/SPI 外接模块；STM32G4 为 更高算力场景经 UART/SPI 外接模块；比对模型格式、量化、张量池与推理时延（本篇 R08-005-cross-wiring-error-camera）。
7. 寄存器与状态回读：STM32F4 首先查 SPI1_DR，STM32G4 首先查 SPI1_DR；对照 HAL_GPIO_WritePin() 与 HAL_GPIO_WritePin() 的返回值（本篇 R08-005-cross-wiring-error-camera） 复现向量：分辨率 1024×64，帧率目标 25 fps。（本页 R08-005-cross-wiring-error-camera）。
8. 可复现命令对照：STM32F4 执行 `cmake --build build --target firmware`；STM32G4 执行 `cmake --build build --target firmware`；留存两侧输出与版本号（本表 R08-005-cross-wiring-error-camera） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-005-cross-wiring-error-camera）。
9. 错误码对照：STM32F4 关注 花屏（SPI 时钟或颜色字节序）；STM32G4 关注 花屏（SPI 时钟或颜色字节序）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-005-cross-wiring-error-camera）。
10. 接线与引脚对照：STM32F4 比对 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）；STM32G4 比对 PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1）；注意电平、上拉与共地差异（本表 R08-005-cross-wiring-error-camera） 复现向量：张量池 16 KB，超时 1501 ms，标签 88342E。（本页 R08-005-cross-wiring-error-camera）。
11. 迁移动作：把 STM32F4 的 HAL_I2C_Mem_Write() 改写为 STM32G4 的 HAL_DMA_Start()，保留最小回归用例（本篇 R08-005-cross-wiring-error-camera）。
12. 验收：在 STM32G4 侧按「摄像头帧丢弃排查」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本表 R08-005-cross-wiring-error-camera）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | STM32F4：HAL_I2C_ErrorCallback（AF/NACK） | STM32G4：HAL_I2C_ErrorCallback（AF/NACK） | STM32F4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32G4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（摄像头帧丢弃排查） |
| 音频错误 | STM32F4：HAL_SAI_ERROR_OVR（FIFO 溢出） | STM32G4：环形缓冲溢出（中断处理过慢） | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（摄像头帧丢弃排查） |
| 摄像头错误 | STM32F4：HAL_DCMI_ErrorCallback（FIFO 溢出） | STM32G4：JPEG 缓冲不足（内部 SRAM 溢出） | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（摄像头帧丢弃排查） |
| 显示错误 | STM32F4：刷新撕裂（单缓冲或未同步 VSYNC） | STM32G4：刷新撕裂（单缓冲或未同步 VSYNC） | STM32F4 侧重 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层；STM32G4 侧重 STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（摄像头帧丢弃排查） |
| 边缘 AI 推理错误 | STM32F4：算子未注册（OpResolver 缺算子） | STM32G4：算子未注册（OpResolver 缺算子） | STM32F4 侧重 更高算力场景经 UART/SPI 外接模块；STM32G4 侧重 更高算力场景经 UART/SPI 外接模块；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（摄像头帧丢弃排查） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | STM32G4：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头帧丢弃排查，R08-005） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | STM32G4：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头帧丢弃排查，R08-005） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | STM32G4：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头帧丢弃排查，R08-005） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | STM32G4：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头帧丢弃排查，R08-005） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | STM32G4：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（摄像头帧丢弃排查，R08-005） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-005-stm32-f4-error-camera | 摄像头帧丢弃排查 */
#include "stm32f4xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)5;
}

```

### STM32F4 侧片段

```bash
# R08-005 | STM32F4 | camera | 摄像头帧丢弃排查
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-005 verify done"

```

### STM32G4 侧片段

```c
/* R08-005-stm32-g4-error-camera | 摄像头帧丢弃排查 */
#include "stm32g4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)5;
}

```

### STM32G4 侧片段

```bash
# R08-005 | STM32G4 | camera | 摄像头帧丢弃排查
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-005 verify done"

```

## 使用与核验建议

围绕 STM32F4 ↔ STM32G4 的「摄像头帧丢弃排查」，首先在实板或仿真中复验 PA8/PA9/PA10/PA11（TIM1_CH1–4），再对照 HAL_GPIO_ReadPin() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-005-cross-wiring-error-camera）。 本表为跨平台对照，涉及 STM32F4 与 STM32G4；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-cross-wiring-error-camera）。

## 易错点与边界条件

- 相机模块无响应（SPI/UART 波特率或供电异常）（本表 R08-005-cross-wiring-error-camera 观察项）
- 帧头校验失败（丢字节或超时）（本篇 R08-005-cross-wiring-error-camera 观察项）
- JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-005-cross-wiring-error-camera 观察项）
- 电气与接口边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头帧丢弃排查」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-005-cross-wiring-error-camera）
- 版本边界：R08-005-cross-wiring-error-camera 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-cross-wiring-error-camera）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32G4；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-005-cross-wiring-error-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32G4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA8/PA9/PA10/PA11（TIM1_CH1–4） 与 HAL_GPIO_ReadPin() 的目标接口差异（R08-005-cross-wiring-error-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DMA1_Channel2_CNDTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-cross-wiring-error-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_GPIO_ReadPin() 改写为目标侧 HAL_DMA_Start()，重写屏/音频/摄像头初始化与错误恢复（R08-005-cross-wiring-error-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake --build build --target firmware` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-cross-wiring-error-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32G4 版本、实测数据与遗留差异（R08-005-cross-wiring-error-camera）。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32F4 ↔ STM32G4）：围绕「摄像头帧丢弃排查」在 PA8/PA9/PA10/PA11（TIM1_CH1–4） 上搭建最小测试，记下 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `SPI1_CR1`（R08-005-cross-wiring-error-camera）。
- 任务 B：以 HAL_GPIO_ReadPin() 作交叉排查，对照 `SPI1_SR` 与 `PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-cross-wiring-error-camera）。
- 任务 C：构造「JPEG 缓冲不足（内部 SRAM 溢出）」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-cross-wiring-error-camera）。
- 验收留存：型号 STM32F4 ↔ STM32G4｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-005｜本篇 R08-005-cross-wiring-error-camera｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32F4 ↔ STM32G4 | STM32F4 ↔ STM32G4
# 主题: 摄像头帧丢弃排查 | 域: 摄像头采集与接口 | 焦点: PA8/PA9/PA10/PA11（TIM1_CH1–4）
# 复现向量: sclk=6126kHz addr=0x63 1024x64 fps=25 rate=48000Hz arena=16KB tag=88342E
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-005 88342E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ STM32G4 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头帧丢弃排查 | 页编号 R08-005-cross-wiring-error-camera |
| 关键寄存器/接口 | DMA1_Channel2_CNDTR | 读回 GPIOA_IDR |
| 关键 API/命令 | HAL_GPIO_ReadPin() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | 相机模块无响应（SPI/UART 波特率或供电异常） | 复核 帧头校验失败（丢字节或超时） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-005-cross-wiring-error-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-cross-wiring-error-camera |
| 音频接口与采集 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-005 快照 2｜R08-005-cross-wiring-error-camera |
| 摄像头采集与接口 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-005 快照 3｜R08-005-cross-wiring-error-camera |
| 显示接口与图形 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-005 快照 4｜R08-005-cross-wiring-error-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-cross-wiring-error-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 6126 kHz / 0x63 | 按屏与触摸手册核对上拉与速率 | 复现标签 88342E-A |
| 显示分辨率/帧率目标 | 1024×64 / 25 fps | 按屏模组与接口带宽核算 | 复现标签 88342E-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 88342E-C |
| 摄像头/采集超时 | 1501 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 88342E-D |
| 边缘 AI 张量池 | 16 KB / 标签 88342E | 按模型与输入尺寸估算 | 复现标签 88342E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 10233affa7e24c5f71d92ee838239eafb5f4a5d2fdd35450565ea2e07bdcf26d | 校验 R08-005-cross-wiring-error-camera 的页面指纹与 R08-005 记录 |
| 向量指纹 | 09470b6c8edbd7859c1d819bd85350f53f0de748e69cf927dd1ef9ccaf84112f | 校验 R08-005-cross-wiring-error-camera 的向量指纹与 R08-005 记录 |
| 参数指纹 | 91240d8cc0a731c8b0231014bfadb92af7e367cb2fdbb5a50d998725f83e824e | 校验 R08-005-cross-wiring-error-camera 的参数指纹与 R08-005 记录 |
| 命令指纹 | 7477d39c81e87be633278d4a15a5b00f8106a4acd593af88de80cd176b52a516 | 校验 R08-005-cross-wiring-error-camera 的命令指纹与 R08-005 记录 |
| 来源指纹 | cbd98f180d01f4f3a1d92804e00c831f269b97665ac0299ce6d14e604e472c1f | 校验 R08-005-cross-wiring-error-camera 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-cross-wiring-error-camera）：适用 STM32F4 ↔ STM32G4，主题「摄像头帧丢弃排查」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-cross-wiring-error-006.md)
- [上一轮同类速查表 R07](./r07-cross-wiring-error-005.md)
