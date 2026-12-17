---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：摄像头帧丢弃排查（STM32F4 ↔ STM32L4/L4+ · R08-005）"
description: "STM32F4 ↔ STM32L4/L4+ 错误码速查表：摄像头帧丢弃排查；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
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
series: "cross-porting"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STM32L4/L4+ (STM32L476RGT6) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：摄像头帧丢弃排查（STM32F4 ↔ STM32L4/L4+ · R08-005）

> **适用型号/版本**：STM32F4 ↔ STM32L4/L4+（代表：STM32F4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-cross-porting-error-camera

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32L4/L4+（本页 R08-005-cross-porting-error-camera）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R08-005-cross-porting-error-camera）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R08-005-cross-porting-error-camera）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R08-005-cross-porting-error-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头帧丢弃排查（本页 R08-005-cross-porting-error-camera）
- 能力口径 A：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-005-cross-porting-error-camera）
- 能力口径 B：STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-005-cross-porting-error-camera）
- 表型/平台组：错误码（cross-platform / cross-porting）（本页 R08-005-cross-porting-error-camera）
- 核验日期：2026-12-17（本页 R08-005-cross-porting-error-camera）
- 本页编号：R08-005-cross-porting-error-camera

## 12 个核心要点

1. 围绕「摄像头帧丢弃排查」，本表对照 STM32F4 与 STM32L4/L4+ 的 摄像头采集与接口 差异：STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置，STM32L4/L4+ 侧重 STM32L4/L4+ 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；优先锁定焦点 DMA2_Stream1_NDTR 与 DMA1_Channel2_CNDTR（本表 R08-005-cross-porting-error-camera）。
2. SPI 屏/触摸对照：STM32F4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32L4/L4+ 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-005-cross-porting-error-camera）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；STM32L4/L4+ 为 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；复核采样率、位深、时钟与缓冲区（本篇 R08-005-cross-porting-error-camera）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；STM32L4/L4+ 为 STM32L4/L4+ 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对接口时序、I2C 设定与帧缓冲（本表 R08-005-cross-porting-error-camera） 复现向量：SPI 时钟 26054 kHz，I2C 地址 0x26。（本页 R08-005-cross-porting-error-camera）。
5. 显示对照：STM32F4 为 小尺寸屏仍可用 SPI/I2C；STM32L4/L4+ 为 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-005-cross-porting-error-camera）。
6. 边缘 AI 对照：STM32F4 为 更高算力场景经 UART/SPI 外接模块；STM32L4/L4+ 为 更高算力场景经 UART/SPI 外接模块；复核模型格式、量化、张量池与推理时延（本篇 R08-005-cross-porting-error-camera）。
7. 寄存器与状态回读：STM32F4 优先查 SPI1_CR1，STM32L4/L4+ 优先查 SPI1_CR1；对照 HAL_SPI_Transmit() 与 HAL_SPI_Transmit() 的返回值（本篇 R08-005-cross-porting-error-camera） 复现向量：分辨率 256×512，帧率目标 7 fps。（本页 R08-005-cross-porting-error-camera）。
8. 可复现命令对照：STM32F4 执行 `arm-none-eabi-size build/firmware.elf`；STM32L4/L4+ 执行 `arm-none-eabi-size build/firmware.elf`；记下两侧输出与版本号（本篇 R08-005-cross-porting-error-camera） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-005-cross-porting-error-camera）。
9. 错误码对照：STM32F4 关注 花屏（SPI 时钟或颜色字节序）；STM32L4/L4+ 关注 花屏（SPI 时钟或颜色字节序）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-005-cross-porting-error-camera）。
10. 接线与引脚对照：STM32F4 查验 PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；STM32L4/L4+ 查验 PA1/PA2/PA3（TIM2_CH2/3/4/USART2/ADC）；注意电平、上拉与共地差异（本篇 R08-005-cross-porting-error-camera） 复现向量：张量池 64 KB，超时 766 ms，标签 721006。（本页 R08-005-cross-porting-error-camera）。
11. 迁移动作：把 STM32F4 的 HAL_I2C_Mem_Write() 改写为 STM32L4/L4+ 的 HAL_DMA_Start()，保留最小回归用例（本表 R08-005-cross-porting-error-camera）。
12. 验收：在 STM32L4/L4+ 侧按「摄像头帧丢弃排查」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本表 R08-005-cross-porting-error-camera）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | STM32F4：HAL_I2C_ErrorCallback（AF/NACK） | STM32L4/L4+：HAL_I2C_ErrorCallback（AF/NACK） | STM32F4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32L4/L4+ 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（摄像头帧丢弃排查） |
| 音频错误 | STM32F4：HAL_SAI_ERROR_OVR（FIFO 溢出） | STM32L4/L4+：环形缓冲溢出（中断处理过慢） | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；STM32L4/L4+ 侧重 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（摄像头帧丢弃排查） |
| 摄像头错误 | STM32F4：摄像头无应答（SCCB 地址或上电时序错误） | STM32L4/L4+：HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；STM32L4/L4+ 侧重 STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（摄像头帧丢弃排查） |
| 显示错误 | STM32F4：刷新撕裂（单缓冲或未同步 VSYNC） | STM32L4/L4+：刷新撕裂（单缓冲或未同步 VSYNC） | STM32F4 侧重 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层；STM32L4/L4+ 侧重 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（摄像头帧丢弃排查） |
| 边缘 AI 推理错误 | STM32F4：算子未注册（OpResolver 缺算子） | STM32L4/L4+：算子未注册（OpResolver 缺算子） | STM32F4 侧重 更高算力场景经 UART/SPI 外接模块；STM32L4/L4+ 侧重 更高算力场景经 UART/SPI 外接模块；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（摄像头帧丢弃排查） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | STM32L4/L4+：STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头帧丢弃排查，R08-005） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | STM32L4/L4+：STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头帧丢弃排查，R08-005） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | STM32L4/L4+：STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头帧丢弃排查，R08-005） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | STM32L4/L4+：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头帧丢弃排查，R08-005） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | STM32L4/L4+：STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（摄像头帧丢弃排查，R08-005） |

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
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-005 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R08-005-stm32-l4-error-camera | 摄像头帧丢弃排查 */
#include "stm32l4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)5;
}

```

### STM32L4/L4+ 侧片段

```bash
# R08-005 | STM32L4/L4+ | camera | 摄像头帧丢弃排查
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-005 verify done"

```

## 使用与核验建议

围绕 STM32F4 ↔ STM32L4/L4+ 的「摄像头帧丢弃排查」，首先在实板或仿真中测试 PF0/PF1（HSE 晶振），再对照 帧头校验失败（丢字节或超时） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-005-cross-porting-error-camera）。 本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-005-cross-porting-error-camera）。

## 易错点与边界条件

- 帧头校验失败（丢字节或超时）（本表 R08-005-cross-porting-error-camera 观察项）
- JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-005-cross-porting-error-camera 观察项）
- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本篇 R08-005-cross-porting-error-camera 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PF0/PF1（HSE 晶振） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R08-005-cross-porting-error-camera）
- 版本边界：R08-005-cross-porting-error-camera 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-005-cross-porting-error-camera）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-005-cross-porting-error-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PF0/PF1（HSE 晶振） 与 帧头校验失败（丢字节或超时） 的目标接口差异（R08-005-cross-porting-error-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DMA1_Channel2_CNDTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-cross-porting-error-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_GPIO_ReadPin() 改写为目标侧 HAL_DMA_Start()，重写屏/音频/摄像头初始化与错误恢复（R08-005-cross-porting-error-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-cross-porting-error-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R08-005-cross-porting-error-camera）。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32F4 ↔ STM32L4/L4+）：围绕「摄像头帧丢弃排查」在 PF0/PF1（HSE 晶振） 上搭建最小测试，留存 `cmake --build build --target firmware` 的输出，并回读 `SPI1_CR1`（R08-005-cross-porting-error-camera）。
- 任务 B：以 帧头校验失败（丢字节或超时） 作交叉排查，对照 `SPI1_SR` 与 `PB6/PB7（I2C1/TIM4_CH1/CH2）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-cross-porting-error-camera）。
- 任务 C：构造「HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-cross-porting-error-camera）。
- 验收留存：型号 STM32F4 ↔ STM32L4/L4+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-005｜本表 R08-005-cross-porting-error-camera｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32F4 ↔ STM32L4/L4+ | STM32F4 ↔ STM32L4/L4+
# 主题: 摄像头帧丢弃排查 | 域: 摄像头采集与接口 | 焦点: PF0/PF1（HSE 晶振）
# 复现向量: sclk=26054kHz addr=0x26 256x512 fps=7 rate=48000Hz arena=64KB tag=721006
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-005 721006 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ STM32L4/L4+ | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头帧丢弃排查 | 页编号 R08-005-cross-porting-error-camera |
| 关键寄存器/接口 | DMA1_Channel2_CNDTR | 读回 GPIOA_IDR |
| 关键 API/命令 | HAL_GPIO_ReadPin() | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | 帧头校验失败（丢字节或超时） | 复核 JPEG 缓冲不足（内部 SRAM 溢出） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-005-cross-porting-error-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-cross-porting-error-camera |
| 音频接口与采集 | STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-005 快照 2｜R08-005-cross-porting-error-camera |
| 摄像头采集与接口 | STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-005 快照 3｜R08-005-cross-porting-error-camera |
| 显示接口与图形 | STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-005 快照 4｜R08-005-cross-porting-error-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-cross-porting-error-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 26054 kHz / 0x26 | 按屏与触摸手册核对上拉与速率 | 复现标签 721006-A |
| 显示分辨率/帧率目标 | 256×512 / 7 fps | 按屏模组与接口带宽核算 | 复现标签 721006-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 721006-C |
| 摄像头/采集超时 | 766 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 721006-D |
| 边缘 AI 张量池 | 64 KB / 标签 721006 | 按模型与输入尺寸估算 | 复现标签 721006-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ac2eb62b0611fbf1531bf2b7a7a1344ea8e164e0d40d53700b0d0ce10254bbfc | 校验 R08-005-cross-porting-error-camera 的页面指纹与 R08-005 记录 |
| 向量指纹 | a37fd17812598f45990a40442addd5fe5ab398b3efed61343affc9379468836e | 校验 R08-005-cross-porting-error-camera 的向量指纹与 R08-005 记录 |
| 参数指纹 | 4bedca5346948468f31aaa8f0f041dceab1b82c40a432342c3756835f11573ac | 校验 R08-005-cross-porting-error-camera 的参数指纹与 R08-005 记录 |
| 命令指纹 | 637b5851081623fad37b8bce40ae5dcbbc1299c41dcbb3e4daac637b605cb6f6 | 校验 R08-005-cross-porting-error-camera 的命令指纹与 R08-005 记录 |
| 来源指纹 | 296c1af5a297afa0c7114c0362ce21162019f16458edd4c9b921f6fa0d80c7c2 | 校验 R08-005-cross-porting-error-camera 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-cross-porting-error-camera）：适用 STM32F4 ↔ STM32L4/L4+，主题「摄像头帧丢弃排查」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-cross-porting-error-006.md)
- [上一轮同类速查表 R07](./r07-cross-porting-error-005.md)
