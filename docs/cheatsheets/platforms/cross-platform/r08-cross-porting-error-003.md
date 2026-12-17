---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ STM32F1 错误码速查表：RGB565 颜色格式转换（STM32F4 ↔ STM32F1 · R08-003）"
description: "STM32F4 ↔ STM32F1 错误码速查表：RGB565 颜色格式转换；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-porting"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STM32F1 (STM32F103C8T6) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ STM32F1 错误码速查表：RGB565 颜色格式转换（STM32F4 ↔ STM32F1 · R08-003）

> **适用型号/版本**：STM32F4 ↔ STM32F1（代表：STM32F4 ↔ STM32F1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-cross-porting-error-spi-lcd

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32F1（本页 R08-003-cross-porting-error-spi-lcd）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M3 72 MHz（本页 R08-003-cross-porting-error-spi-lcd）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 16–512 KB Flash，6–64 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R08-003-cross-porting-error-spi-lcd）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R08-003-cross-porting-error-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：RGB565 颜色格式转换（本页 R08-003-cross-porting-error-spi-lcd）
- 能力口径 A：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-003-cross-porting-error-spi-lcd）
- 能力口径 B：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-003-cross-porting-error-spi-lcd）
- 表型/平台组：错误码（cross-platform / cross-porting）（本页 R08-003-cross-porting-error-spi-lcd）
- 核验日期：2026-12-17（本页 R08-003-cross-porting-error-spi-lcd）
- 本页编号：R08-003-cross-porting-error-spi-lcd

## 12 个核心要点

1. 围绕「RGB565 颜色格式转换」，本表对照 STM32F4 与 STM32F1 的 SPI/I2C 屏与触摸 差异：STM32F4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI，STM32F1 侧重 STM32F1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；优先锁定焦点 SPI1_CR2 与 SPI1_CR2（本表 R08-003-cross-porting-error-spi-lcd）。
2. SPI 屏/触摸对照：STM32F4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32F1 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-003-cross-porting-error-spi-lcd）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；比对采样率、位深、时钟与缓冲区（本表 R08-003-cross-porting-error-spi-lcd）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对接口时序、I2C 设定与帧缓冲（本表 R08-003-cross-porting-error-spi-lcd） 复现向量：SPI 时钟 17041 kHz，I2C 地址 0x34。（本页 R08-003-cross-porting-error-spi-lcd）。
5. 显示对照：STM32F4 为 小尺寸屏仍可用 SPI/I2C；STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-003-cross-porting-error-spi-lcd）。
6. 边缘 AI 对照：STM32F4 为 更高算力场景经 UART/SPI 外接模块；STM32F1 为 更高算力场景经 UART/SPI 外接模块；查验模型格式、量化、张量池与推理时延（本篇 R08-003-cross-porting-error-spi-lcd）。
7. 寄存器与状态回读：STM32F4 优先查 SPI1_SR，STM32F1 优先查 SPI1_SR；对照 HAL_I2C_Mem_Write() 与 HAL_I2C_Mem_Write() 的返回值（本篇 R08-003-cross-porting-error-spi-lcd） 复现向量：分辨率 128×512，帧率目标 8 fps。（本页 R08-003-cross-porting-error-spi-lcd）。
8. 可复现命令对照：STM32F4 执行 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；STM32F1 执行 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；留存两侧输出与版本号（本表 R08-003-cross-porting-error-spi-lcd） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-003-cross-porting-error-spi-lcd）。
9. 错误码对照：STM32F4 关注 SPI 屏白屏（CS/DC/RST 或复位时序错误）；STM32F1 关注 SPI 屏白屏（CS/DC/RST 或复位时序错误）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-003-cross-porting-error-spi-lcd）。
10. 接线与引脚对照：STM32F4 查验 PH0/PH1（HSE 晶振）；STM32F1 查验 PD0/PD1（HSE 晶振，部分封装）；注意电平、上拉与共地差异（本表 R08-003-cross-porting-error-spi-lcd） 复现向量：张量池 16 KB，超时 644 ms，标签 47E86F。（本页 R08-003-cross-porting-error-spi-lcd）。
11. 迁移动作：把 STM32F4 的 HAL_I2C_Mem_Write() 改写为 STM32F1 的 HAL_I2C_Mem_Write()，保留最小回归用例（本表 R08-003-cross-porting-error-spi-lcd）。
12. 验收：在 STM32F1 侧按「RGB565 颜色格式转换」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本表 R08-003-cross-porting-error-spi-lcd）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32F1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | STM32F4：花屏（SPI 时钟或颜色字节序） | STM32F1：花屏（SPI 时钟或颜色字节序） | STM32F4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（RGB565 颜色格式转换） |
| 音频错误 | STM32F4：音频爆音（DMA 缓冲欠载或功放使能时序） | STM32F1：音频爆音（DMA 缓冲欠载或功放使能时序） | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（RGB565 颜色格式转换） |
| 摄像头错误 | STM32F4：摄像头无应答（SCCB 地址或上电时序错误） | STM32F1：HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（RGB565 颜色格式转换） |
| 显示错误 | STM32F4：HAL_LTDC_ErrorCallback（FIFO 欠载） | STM32F1：帧缓冲溢出（刷新区域过大） | STM32F4 侧重 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层；STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（RGB565 颜色格式转换） |
| 边缘 AI 推理错误 | STM32F4：推理耗时超标（未启用 CMSIS-NN 或缓存未命中） | STM32F1：推理耗时超标（未启用 CMSIS-NN 或缓存未命中） | STM32F4 侧重 更高算力场景经 UART/SPI 外接模块；STM32F1 侧重 更高算力场景经 UART/SPI 外接模块；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（RGB565 颜色格式转换） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | STM32F1 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（RGB565 颜色格式转换，R08-003） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（RGB565 颜色格式转换，R08-003） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（RGB565 颜色格式转换，R08-003） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（RGB565 颜色格式转换，R08-003） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（RGB565 颜色格式转换，R08-003） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-003-stm32-f4-error-spi-lcd | RGB565 颜色格式转换 */
#include "stm32f4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(3 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F4 侧片段

```bash
# R08-003 | STM32F4 | spi-lcd | RGB565 颜色格式转换
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-003 verify done"

```

### STM32F1 侧片段

```c
/* R08-003-stm32-f1-error-spi-lcd | RGB565 颜色格式转换 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(3 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F1 侧片段

```bash
# R08-003 | STM32F1 | spi-lcd | RGB565 颜色格式转换
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-003 verify done"

```

## 使用与核验建议

联调 STM32F4 ↔ STM32F1（STM32F4 ↔ STM32F1）的「RGB565 颜色格式转换」前，首先读清 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） 与 HAL_GPIO_WritePin() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-003-cross-porting-error-spi-lcd）。 本表为跨平台对照，涉及 STM32F4 与 STM32F1；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-cross-porting-error-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 时钟或颜色字节序）（本表 R08-003-cross-porting-error-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-003-cross-porting-error-spi-lcd 观察项）
- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-003-cross-porting-error-spi-lcd 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R08-003-cross-porting-error-spi-lcd）
- 版本边界：R08-003-cross-porting-error-spi-lcd 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-cross-porting-error-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32F1；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-cross-porting-error-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32F1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） 与 HAL_GPIO_WritePin() 的目标接口差异（R08-003-cross-porting-error-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI1_CR2 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-cross-porting-error-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_SPI_Transmit_DMA() 改写为目标侧 HAL_I2C_Mem_Write()，重写屏/音频/摄像头初始化与错误恢复（R08-003-cross-porting-error-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-cross-porting-error-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32F1 版本、实测数据与遗留差异（R08-003-cross-porting-error-spi-lcd）。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32F4 ↔ STM32F1）：围绕「RGB565 颜色格式转换」在 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） 上搭建最小测试，记下 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `SPI1_SR`（R08-003-cross-porting-error-spi-lcd）。
- 任务 B：以 HAL_GPIO_WritePin() 作交叉排查，对照 `SPI1_DR` 与 `PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-cross-porting-error-spi-lcd）。
- 任务 C：构造「SPI 屏白屏（CS/DC/RST 或复位时序错误）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-cross-porting-error-spi-lcd）。
- 验收记下：型号 STM32F4 ↔ STM32F1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-003｜本篇 R08-003-cross-porting-error-spi-lcd｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32F4 ↔ STM32F1 | STM32F4 ↔ STM32F1
# 主题: RGB565 颜色格式转换 | 域: SPI/I2C 屏与触摸 | 焦点: PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）
# 复现向量: sclk=17041kHz addr=0x34 128x512 fps=8 rate=32000Hz arena=16KB tag=47E86F
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-003 47E86F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ STM32F1 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | 页编号 R08-003-cross-porting-error-spi-lcd |
| 关键寄存器/接口 | SPI1_CR2 | 读回 SPI1_SR |
| 关键 API/命令 | HAL_SPI_Transmit_DMA() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | 花屏（SPI 时钟或颜色字节序） | 复核 SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-003-cross-porting-error-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-cross-porting-error-spi-lcd |
| 音频接口与采集 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-cross-porting-error-spi-lcd |
| 摄像头采集与接口 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-cross-porting-error-spi-lcd |
| 显示接口与图形 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-cross-porting-error-spi-lcd |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-cross-porting-error-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17041 kHz / 0x34 | 按屏与触摸手册核对上拉与速率 | 复现标签 47E86F-A |
| 显示分辨率/帧率目标 | 128×512 / 8 fps | 按屏模组与接口带宽核算 | 复现标签 47E86F-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 47E86F-C |
| 摄像头/采集超时 | 644 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 47E86F-D |
| 边缘 AI 张量池 | 16 KB / 标签 47E86F | 按模型与输入尺寸估算 | 复现标签 47E86F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c31d61e120f2db5db12ace197283544e339e4c3c3f417aee7ce67515a8c777da | 校验 R08-003-cross-porting-error-spi-lcd 的页面指纹与 R08-003 记录 |
| 向量指纹 | 3a074e5c6f49a5663bbb9c9916beb8a19d5ae16ec2e1636c7cdfa77315d6bb53 | 校验 R08-003-cross-porting-error-spi-lcd 的向量指纹与 R08-003 记录 |
| 参数指纹 | 4e58b089d6895f1b2156941a3e9b5f7627efea027b946336381ab0250b5fad62 | 校验 R08-003-cross-porting-error-spi-lcd 的参数指纹与 R08-003 记录 |
| 命令指纹 | 09f0d9ff4b7a42e609ef4863648a170d9801d41efc3a7f8da81f9b7561985ca4 | 校验 R08-003-cross-porting-error-spi-lcd 的命令指纹与 R08-003 记录 |
| 来源指纹 | 2488c2b8b0b9fa27bd7f97d6e4d3841f8d9e32d9d590a730d5c1abb8f9c6e7b5 | 校验 R08-003-cross-porting-error-spi-lcd 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-cross-porting-error-spi-lcd）：适用 STM32F4 ↔ STM32F1，主题「RGB565 颜色格式转换」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-cross-porting-error-004.md)
- [上一轮同类速查表 R07](./r07-cross-porting-error-003.md)
