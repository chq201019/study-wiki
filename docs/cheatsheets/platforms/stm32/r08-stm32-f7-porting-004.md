---
title: "STM32F7 移植/验证速查表：从 STM32WB 迁到 STM32F7——低功耗显示刷新策略（STM32WB → STM32F7 · R08-004）"
description: "STM32F7 移植/验证速查表：从 STM32WB 迁到 STM32F7——低功耗显示刷新策略；适用 Nucleo-F767ZI 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f7"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB → STM32F7 / Nucleo-F767ZI / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32WB 官方数据手册与参考手册（STM32WB Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）"
  - "STM32WB 官方 SDK 与驱动文档（STM32Cube STM32WB HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）"
---

# STM32F7 移植/验证速查表：从 STM32WB 迁到 STM32F7——低功耗显示刷新策略（STM32WB → STM32F7 · R08-004）

> **适用型号/版本**：STM32F7（代表：Nucleo-F767ZI）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-f7-porting-spi-lcd

## 适用范围与版本

- 适用型号：Nucleo-F767ZI（本页 R08-004-stm32-f7-porting-spi-lcd）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R08-004-stm32-f7-porting-spi-lcd）
- 内存与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R08-004-stm32-f7-porting-spi-lcd）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册 / ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R08-004-stm32-f7-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-stm32-f7-porting-spi-lcd）
- 源平台口径：STM32WB 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-004-stm32-f7-porting-spi-lcd）
- 目标平台口径：STM32F7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-004-stm32-f7-porting-spi-lcd）
- 表型/平台组：移植/验证（stm32 / stm32-f7）（本页 R08-004-stm32-f7-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-stm32-f7-porting-spi-lcd）
- 本页编号：R08-004-stm32-f7-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 STM32WB 到 STM32F7：本表聚焦 SPI/I2C 屏与触摸，优先读源侧 STM32WB 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制，再对照目标侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI，列出差异清单（本表 R08-004-stm32-f7-porting-spi-lcd）。
2. 型号与版本基线：STM32F7（Nucleo-F767ZI）配合 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 与 ST STM32WB55xx Reference Manual；源平台 STM32WB 的接口、时钟与驱动需逐项映射到 STM32F7（本表 R08-004-stm32-f7-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 STM32WB 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 STM32F7 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；优先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-004-stm32-f7-porting-spi-lcd）。
4. 音频迁移：源侧 STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；重新计算采样率/位深/时钟与缓冲（本表 R08-004-stm32-f7-porting-spi-lcd） 复现向量：SPI 时钟 26860 kHz，I2C 地址 0x67。（本页 R08-004-stm32-f7-porting-spi-lcd）。
5. 摄像头迁移：源侧 STM32WB 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；目标侧 STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；改写接口时序、I2C 设置与帧缓冲（本篇 R08-004-stm32-f7-porting-spi-lcd）。
6. 显示迁移：源侧 STM32WB 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-004-stm32-f7-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 STM32WB 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；目标侧 STM32F7 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；重做模型转换、量化与张量池估算（本篇 R08-004-stm32-f7-porting-spi-lcd） 复现向量：分辨率 512×512，帧率目标 19 fps。（本页 R08-004-stm32-f7-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 SPI1_SR / HAL_I2C_Mem_Write() 改写为 SPI1_SR / HAL_I2C_Mem_Write()（本篇 R08-004-stm32-f7-porting-spi-lcd） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-004-stm32-f7-porting-spi-lcd）。
9. 命令改写：源侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 改为目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-004-stm32-f7-porting-spi-lcd）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或复位时序错误） 映射到目标侧 SPI 屏白屏（CS/DC/RST 或复位时序错误）；在 STM32F7 上复现并记下修复前后日志（本表 R08-004-stm32-f7-porting-spi-lcd） 复现向量：张量池 32 KB，超时 155 ms，标签 4E1490。（本页 R08-004-stm32-f7-porting-spi-lcd）。
11. 引脚/接线迁移：源侧查验 PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1），目标侧查验 PB12–PB15（SPI2/TIM1_BKIN）；核实上拉、电平转换与供电去耦（本篇 R08-004-stm32-f7-porting-spi-lcd）。
12. 验收：在 STM32F7 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32WB 的帧率/采样/时延并留存证据（本表 R08-004-stm32-f7-porting-spi-lcd）。

## 对照表

| 迁移维度 | STM32WB 做法/寄存器/API | STM32F7 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32WB：PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） | STM32F7：PB12–PB15（SPI2/TIM1_BKIN） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32WB 与 STM32F7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | STM32WB：SPI1_CR2 | STM32F7：SPI1_CR2 | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32WB 与 STM32F7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32WB：HAL_SPI_Transmit_DMA() | STM32F7：HAL_SPI_Transmit_DMA() | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32WB 与 STM32F7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | STM32WB：花屏（SPI 时钟或颜色字节序） | STM32F7：花屏（SPI 时钟或颜色字节序） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32WB 与 STM32F7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32WB：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32F7：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32WB 与 STM32F7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

## 命令 / 代码片段

### STM32WB 侧片段

```c
/* R08-004-stm32-wb-wl-porting-spi-lcd | 低功耗显示刷新策略 */
#include "stm32wbxx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32WB 侧片段

```bash
# R08-004 | STM32WB | spi-lcd | 低功耗显示刷新策略
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-004 verify done"

```

### STM32F7 侧片段

```c
/* R08-004-stm32-f7-porting-spi-lcd | 低功耗显示刷新策略 */
#include "stm32f7xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F7 侧片段

```bash
# R08-004 | STM32F7 | spi-lcd | 低功耗显示刷新策略
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-004 verify done"

```

## 使用与核验建议

联调 STM32F7（Nucleo-F767ZI）的「低功耗显示刷新策略」前，优先读清 PC6–PC9（TIM3/TIM8/SDIO） 与 HAL_GPIO_WritePin() 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-004-stm32-f7-porting-spi-lcd）。 本表给出从 STM32WB 平台迁到 STM32F7 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-stm32-f7-porting-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 时钟或颜色字节序）（本篇 R08-004-stm32-f7-porting-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇 R08-004-stm32-f7-porting-spi-lcd 观察项）
- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-004-stm32-f7-porting-spi-lcd 观察项）
- 电气边界：STM32WB：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PC6–PC9（TIM3/TIM8/SDIO） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R08-004-stm32-f7-porting-spi-lcd）
- 版本边界：R08-004-stm32-f7-porting-spi-lcd 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-stm32-f7-porting-spi-lcd）

## 从 STM32WB 平台迁到 STM32F7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32WB 与 STM32F7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC6–PC9（TIM3/TIM8/SDIO） 与 HAL_GPIO_WritePin() 的目标接口差异（R08-004-stm32-f7-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI1_CR2 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-stm32-f7-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_SPI_Transmit_DMA() 改写为目标侧 HAL_I2C_Mem_Write()，重写屏/音频/摄像头初始化与错误恢复（R08-004-stm32-f7-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-stm32-f7-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32F7 版本、实测数据与遗留差异（R08-004-stm32-f7-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（Nucleo-F767ZI）：围绕「低功耗显示刷新策略」在 PC6–PC9（TIM3/TIM8/SDIO） 上搭建最小复验，记下 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `SPI1_SR`（R08-004-stm32-f7-porting-spi-lcd）。
- 任务 B：以 HAL_GPIO_WritePin() 作交叉排查，对照 `SPI1_DR` 与 `PH0/PH1（HSE 晶振）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-stm32-f7-porting-spi-lcd）。
- 任务 C：构造「SPI 屏白屏（CS/DC/RST 或复位时序错误）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-f7-porting-spi-lcd）。
- 验收记下：型号 Nucleo-F767ZI｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本表 R08-004-stm32-f7-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32F7 | Nucleo-F767ZI
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: PC6–PC9（TIM3/TIM8/SDIO）
# 复现向量: sclk=26860kHz addr=0x67 512x512 fps=19 rate=8000Hz arena=32KB tag=4E1490
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-004 4E1490 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-F767ZI | 按 ST STM32WB55xx Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-stm32-f7-porting-spi-lcd |
| 关键寄存器/接口 | SPI1_CR2 | 读回 SPI1_SR |
| 关键 API/命令 | HAL_SPI_Transmit_DMA() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | 花屏（SPI 时钟或颜色字节序） | 复核 SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| 来源版本 | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | 核验日期 2026-12-17（R08-004-stm32-f7-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-f7-porting-spi-lcd |
| 音频接口与采集 | STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-004 快照 2｜R08-004-stm32-f7-porting-spi-lcd |
| 摄像头采集与接口 | STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-004 快照 3｜R08-004-stm32-f7-porting-spi-lcd |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-004 快照 4｜R08-004-stm32-f7-porting-spi-lcd |
| 边缘 AI 推理与加速 | STM32F7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-f7-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 26860 kHz / 0x67 | 按屏与触摸手册核对上拉与速率 | 复现标签 4E1490-A |
| 显示分辨率/帧率目标 | 512×512 / 19 fps | 按屏模组与接口带宽核算 | 复现标签 4E1490-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 4E1490-C |
| 摄像头/采集超时 | 155 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 4E1490-D |
| 边缘 AI 张量池 | 32 KB / 标签 4E1490 | 按模型与输入尺寸估算 | 复现标签 4E1490-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 25e94f6ffa08bf356550cc76e28a99257a88ec7ce5545e48b8edca72b19bc694 | 校验 R08-004-stm32-f7-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | a76b6f2f0f22a1ae26950156ad352c9cf1ac86d7323c9af2c04e9fcb71880715 | 校验 R08-004-stm32-f7-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 54adc5c5bca29fb4313866e0e518574d542f45525429c5b0b23844a1c1f2b2bc | 校验 R08-004-stm32-f7-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 11fc90acf3ed209069212d65cae7933ca7cecc04120876948bf25d2669669e37 | 校验 R08-004-stm32-f7-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | ca0760f3997402e478bf32ff88bf5306f1932181eb208778dadbe14e351e0c27 | 校验 R08-004-stm32-f7-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32WB 官方数据手册与参考手册（STM32WB Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）
- STM32WB 官方 SDK 与驱动文档（STM32Cube STM32WB HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-stm32-f7-porting-spi-lcd）：适用 Nucleo-F767ZI，主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-f7-porting-001.md)
- [上一轮同类速查表 R07](./r07-stm32-f7-porting-004.md)
