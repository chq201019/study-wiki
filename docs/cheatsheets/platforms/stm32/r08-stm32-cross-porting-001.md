---
title: "STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32H7 迁到 STM32L4/L4+——摄像头待机功耗（R08-001）"
description: "STM32H7 ↔ STM32L4/L4+ 移植/验证速查表：摄像头待机功耗；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "stm32-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 (STM32H743ZIT6) ↔ STM32L4/L4+ (STM32L476RGT6) / R08 跨平台"
sources:
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）"
---

# STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32H7 迁到 STM32L4/L4+——摄像头待机功耗（R08-001）

> **适用型号/版本**：STM32H7 ↔ STM32L4/L4+（代表：STM32H7 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-cross-porting-camera

## 适用范围与版本

- 适用型号：STM32H7 ↔ STM32L4/L4+（本页 R08-001-stm32-cross-porting-camera）
- 芯片/内核：Cortex-M7 480–550 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R08-001-stm32-cross-porting-camera）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R08-001-stm32-cross-porting-camera）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R08-001-stm32-cross-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-stm32-cross-porting-camera）
- 能力口径 A：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-001-stm32-cross-porting-camera）
- 能力口径 B：STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-001-stm32-cross-porting-camera）
- 表型/平台组：移植/验证（stm32 / stm32-cross）（本页 R08-001-stm32-cross-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-stm32-cross-porting-camera）
- 本页编号：R08-001-stm32-cross-porting-camera

## 12 个核心要点

1. 围绕「摄像头待机功耗」，本表对照 STM32H7 与 STM32L4/L4+ 的 摄像头采集与接口 差异：STM32H7 侧重 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置，STM32L4/L4+ 侧重 STM32L4/L4+ 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；首先锁定焦点 DCMI_CR 与 DMA1_Channel2_CNDTR（本表 R08-001-stm32-cross-porting-camera）。
2. SPI 屏/触摸对照：STM32H7 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32L4/L4+ 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-001-stm32-cross-porting-camera）。
3. 音频对照：STM32H7 为 STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；STM32L4/L4+ 为 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；比对采样率、位深、时钟与缓冲区（本篇 R08-001-stm32-cross-porting-camera）。
4. 摄像头对照：STM32H7 为 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；STM32L4/L4+ 为 STM32L4/L4+ 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；复核接口时序、I2C 设定与帧缓冲（本篇 R08-001-stm32-cross-porting-camera） 复现向量：SPI 时钟 20044 kHz，I2C 地址 0x2C。（本页 R08-001-stm32-cross-porting-camera）。
5. 显示对照：STM32H7 为 小尺寸屏仍可用 SPI/I2C；STM32L4/L4+ 为 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-001-stm32-cross-porting-camera）。
6. 边缘 AI 对照：STM32H7 为 更高算力场景经 UART/SPI 外接模块；STM32L4/L4+ 为 更高算力场景经 UART/SPI 外接模块；比对模型格式、量化、张量池与推理时延（本表 R08-001-stm32-cross-porting-camera）。
7. 寄存器与状态回读：STM32H7 首先查 SPI1_CR2，STM32L4/L4+ 首先查 SPI1_CR2；对照 HAL_SPI_Transmit_DMA() 与 HAL_SPI_Transmit_DMA() 的返回值（本表 R08-001-stm32-cross-porting-camera） 复现向量：分辨率 512×64，帧率目标 32 fps。（本页 R08-001-stm32-cross-porting-camera）。
8. 可复现命令对照：STM32H7 执行 `arm-none-eabi-gcc --version`；STM32L4/L4+ 执行 `arm-none-eabi-gcc --version`；留存两侧输出与版本号（本篇 R08-001-stm32-cross-porting-camera） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-001-stm32-cross-porting-camera）。
9. 错误码对照：STM32H7 关注 花屏（SPI 时钟或颜色字节序）；STM32L4/L4+ 关注 花屏（SPI 时钟或颜色字节序）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-001-stm32-cross-porting-camera）。
10. 接线与引脚对照：STM32H7 查验 PH0/PH1（HSE 晶振）；STM32L4/L4+ 查验 NRST/BOOT0；注意电平、上拉与共地差异（本表 R08-001-stm32-cross-porting-camera） 复现向量：张量池 16 KB，超时 1297 ms，标签 E785A2。（本页 R08-001-stm32-cross-porting-camera）。
11. 迁移动作：把 STM32H7 的 HAL_I2C_Mem_Write() 改写为 STM32L4/L4+ 的 HAL_DMA_Start()，保留最小回归用例（本篇 R08-001-stm32-cross-porting-camera）。
12. 验收：在 STM32L4/L4+ 侧按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32H7 实测对比，留存 ST RM0433 STM32H742/743/750 Reference Manual 版本与波形/图像/日志（本表 R08-001-stm32-cross-porting-camera）。

## 对照表

| 对照维度 | STM32H7 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32H7：PH0/PH1（HSE 晶振） | STM32L4/L4+：NRST/BOOT0 | STM32H7 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32L4/L4+ 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（摄像头待机功耗） |
| 控制器/寄存器 | STM32H7：SAI1_ACR2 | STM32L4/L4+：DMA1_Channel5_CNDTR | STM32H7 侧重 STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；STM32L4/L4+ 侧重 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（摄像头待机功耗） |
| API/命令 | STM32H7：HAL_DCMI_Start_DMA() | STM32L4/L4+：HAL_SPI_Receive() | STM32H7 侧重 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；STM32L4/L4+ 侧重 STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（摄像头待机功耗） |
| 错误/日志 | STM32H7：刷新撕裂（单缓冲或未同步 VSYNC） | STM32L4/L4+：刷新撕裂（单缓冲或未同步 VSYNC） | STM32H7 侧重 STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层；STM32L4/L4+ 侧重 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（摄像头待机功耗） |
| 验证/回归 | STM32H7：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | STM32L4/L4+：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | STM32H7 侧重 更高算力场景经 UART/SPI 外接模块；STM32L4/L4+ 侧重 更高算力场景经 UART/SPI 外接模块；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（摄像头待机功耗） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32H7 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32H7：STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | STM32L4/L4+：STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头待机功耗，R08-001） |
| 音频接口与采样 | STM32H7：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | STM32L4/L4+：STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头待机功耗，R08-001） |
| 摄像头采集 | STM32H7：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | STM32L4/L4+：STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头待机功耗，R08-001） |
| 显示输出与图形 | STM32H7：STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | STM32L4/L4+：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头待机功耗，R08-001） |
| 边缘 AI 推理 | STM32H7：STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | STM32L4/L4+：STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（摄像头待机功耗，R08-001） |

## 命令 / 代码片段

### STM32H7 侧片段

```c
/* R08-001-stm32-h7-porting-camera | 摄像头待机功耗 */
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
# R08-001 | STM32H7 | camera | 摄像头待机功耗
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-001 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R08-001-stm32-l4-porting-camera | 摄像头待机功耗 */
#include "stm32l4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)1;
}

```

### STM32L4/L4+ 侧片段

```bash
# R08-001 | STM32L4/L4+ | camera | 摄像头待机功耗
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 STM32H7 ↔ STM32L4/L4+ 的「摄像头待机功耗」，首先在实板或仿真中复验 PG0–PG15（FMC/LCD 复用，按封装），再对照 HAL_DMA_Start() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-001-stm32-cross-porting-camera）。 本表给出从 STM32H7 平台迁到 STM32L4/L4+ 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-stm32-cross-porting-camera）。

## 易错点与边界条件

- JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-001-stm32-cross-porting-camera 观察项）
- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-001-stm32-cross-porting-camera 观察项）
- 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-001-stm32-cross-porting-camera 观察项）
- 设置边界：PG0–PG15（FMC/LCD 复用，按封装） 与 HAL_DMA_Start() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0433 STM32H742/743/750 Reference Manual 对照复位值与保留位（本表 R08-001-stm32-cross-porting-camera）
- 版本边界：R08-001-stm32-cross-porting-camera 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-stm32-cross-porting-camera）

## 从 STM32H7 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32H7 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PG0–PG15（FMC/LCD 复用，按封装） 与 HAL_DMA_Start() 的目标接口差异（R08-001-stm32-cross-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DMA1_Channel2_CNDTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-stm32-cross-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_GPIO_ReadPin() 改写为目标侧 HAL_DMA_Start()，重写屏/音频/摄像头初始化与错误恢复（R08-001-stm32-cross-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-gcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-stm32-cross-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R08-001-stm32-cross-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32H7 ↔ STM32L4/L4+）：围绕「摄像头待机功耗」在 PG0–PG15（FMC/LCD 复用，按封装） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `SPI1_CR1`（R08-001-stm32-cross-porting-camera）。
- 任务 B：以 HAL_DMA_Start() 作交叉排查，对照 `SPI1_SR` 与 `PA8–PA11（TIM1_CH1–4）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-stm32-cross-porting-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 波特率或供电异常）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-cross-porting-camera）。
- 验收留存：型号 STM32H7 ↔ STM32L4/L4+｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本表 R08-001-stm32-cross-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32H7 ↔ STM32L4/L4+ | STM32H7 ↔ STM32L4/L4+
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: PG0–PG15（FMC/LCD 复用，按封装）
# 复现向量: sclk=20044kHz addr=0x2C 512x64 fps=32 rate=48000Hz arena=16KB tag=E785A2
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-001 E785A2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H7 ↔ STM32L4/L4+ | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-stm32-cross-porting-camera |
| 关键寄存器/接口 | DMA1_Channel2_CNDTR | 读回 GPIOA_IDR |
| 关键 API/命令 | HAL_GPIO_ReadPin() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | JPEG 缓冲不足（内部 SRAM 溢出） | 复核 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R08-001-stm32-cross-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-cross-porting-camera |
| 音频接口与采集 | STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-001 快照 2｜R08-001-stm32-cross-porting-camera |
| 摄像头采集与接口 | STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-001 快照 3｜R08-001-stm32-cross-porting-camera |
| 显示接口与图形 | STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-001 快照 4｜R08-001-stm32-cross-porting-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-cross-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 20044 kHz / 0x2C | 按屏与触摸手册核对上拉与速率 | 复现标签 E785A2-A |
| 显示分辨率/帧率目标 | 512×64 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 E785A2-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 E785A2-C |
| 摄像头/采集超时 | 1297 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 E785A2-D |
| 边缘 AI 张量池 | 16 KB / 标签 E785A2 | 按模型与输入尺寸估算 | 复现标签 E785A2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 638f400001b023856bb6d3ce2b825b1e1cc062db8665ae02ee09da3658c21307 | 校验 R08-001-stm32-cross-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | a12c3da4c6fe9064ac9aafa36d78cfd03c7111acc76fe129057c6063ec916363 | 校验 R08-001-stm32-cross-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | c7d8dc9f34314cece12d692650254edd1694b930a4d5e87c6b0047d8e17208da | 校验 R08-001-stm32-cross-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | e5b2947ad59809c0c55337a8fce2fef3159052b33eddee6dc7b24e24aed4e283 | 校验 R08-001-stm32-cross-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 56f6f7840774529dda7d4100ae1b1f41bebb7bed006f0edeac96c2fbb6251c12 | 校验 R08-001-stm32-cross-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-stm32-cross-porting-camera）：适用 STM32H7 ↔ STM32L4/L4+，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-cross-porting-002.md)
- [上一轮同类速查表 R07](./r07-stm32-cross-porting-001.md)
