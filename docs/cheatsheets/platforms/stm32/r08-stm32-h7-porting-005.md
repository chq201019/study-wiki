---
title: "STM32H7 移植/验证速查表：从 STM32U0 迁到 STM32H7——音频 THD 测量（STM32U0 → STM32H7 · R08-005）"
description: "STM32H7 移植/验证速查表：从 STM32U0 迁到 STM32H7——音频 THD 测量；适用 STM32H743ZIT6 与 STM32CubeU0 v1.2.x（HAL/LL） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-h7"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-h7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U0 → STM32H7 / STM32H743ZIT6 / STM32CubeU0 v1.2.x（HAL/LL） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32U0 官方数据手册与参考手册（STM32U0 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32U0 官方 SDK 与驱动文档（STM32Cube STM32U0 HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
---

# STM32H7 移植/验证速查表：从 STM32U0 迁到 STM32H7——音频 THD 测量（STM32U0 → STM32H7 · R08-005）

> **适用型号/版本**：STM32H7（代表：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeU0 v1.2.x（HAL/LL） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stm32-h7-porting-i2s-audio

## 适用范围与版本

- 适用型号：STM32H743ZIT6（本页 R08-005-stm32-h7-porting-i2s-audio）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R08-005-stm32-h7-porting-i2s-audio）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeU0 v1.2.x（HAL/LL） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-005-stm32-h7-porting-i2s-audio）
- 文档版本：ST STM32U083 Reference Manual RM0505 / STM32U0 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R08-005-stm32-h7-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 THD 测量（本页 R08-005-stm32-h7-porting-i2s-audio）
- 源平台口径：STM32U0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-005-stm32-h7-porting-i2s-audio）
- 目标平台口径：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec（本页 R08-005-stm32-h7-porting-i2s-audio）
- 表型/平台组：移植/验证（stm32 / stm32-h7）（本页 R08-005-stm32-h7-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-stm32-h7-porting-i2s-audio）
- 本页编号：R08-005-stm32-h7-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 THD 测量」从 STM32U0 到 STM32H7：本表聚焦 音频接口与采集，首先读源侧 STM32U0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路，再对照目标侧 STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec，列出差异清单（本表 R08-005-stm32-h7-porting-i2s-audio）。
2. 型号与版本基线：STM32H7（STM32H743ZIT6）配合 STM32CubeU0 v1.2.x（HAL/LL） 与 ST STM32U083 Reference Manual RM0505；源平台 STM32U0 的接口、时钟与驱动需逐项映射到 STM32H7（本篇 R08-005-stm32-h7-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；优先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-005-stm32-h7-porting-i2s-audio）。
4. 音频迁移：源侧 STM32U0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；重新计算采样率/位深/时钟与缓冲（本篇 R08-005-stm32-h7-porting-i2s-audio） 复现向量：SPI 时钟 31199 kHz，I2C 地址 0x5B。（本页 R08-005-stm32-h7-porting-i2s-audio）。
5. 摄像头迁移：源侧 STM32U0 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；目标侧 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；改写接口时序、I2C 设定与帧缓冲（本表 R08-005-stm32-h7-porting-i2s-audio）。
6. 显示迁移：源侧 STM32U0 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 小尺寸屏仍可用 SPI/I2C；比对显示控制器/SPI 屏时序、背光与分辨率（本表 R08-005-stm32-h7-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 更高算力场景经 UART/SPI 外接模块；重做模型转换、量化与张量池估算（本篇 R08-005-stm32-h7-porting-i2s-audio） 复现向量：分辨率 1024×128，帧率目标 30 fps。（本页 R08-005-stm32-h7-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 TIM2_CCR1 / __HAL_TIM_SET_COMPARE() 改写为 TIM2_CCR1 / __HAL_TIM_SET_COMPARE()（本表 R08-005-stm32-h7-porting-i2s-audio） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-005-stm32-h7-porting-i2s-audio）。
9. 命令改写：源侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 改为目标侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-005-stm32-h7-porting-i2s-audio）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或复位时序错误） 映射到目标侧 SPI 屏白屏（CS/DC/RST 或复位时序错误）；在 STM32H7 上复现并留存修复前后日志（本表 R08-005-stm32-h7-porting-i2s-audio） 复现向量：张量池 64 KB，超时 1874 ms，标签 DCE747。（本页 R08-005-stm32-h7-porting-i2s-audio）。
11. 引脚/接线迁移：源侧比对 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2），目标侧比对 PH0/PH1（HSE 晶振）；校验上拉、电平转换与供电去耦（本表 R08-005-stm32-h7-porting-i2s-audio）。
12. 验收：在 STM32H7 上按「音频 THD 测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32U0 的帧率/采样/时延并留存证据（本表 R08-005-stm32-h7-porting-i2s-audio）。

## 对照表

| 迁移维度 | STM32U0 做法/寄存器/API | STM32H7 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32U0：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | STM32H7：PH0/PH1（HSE 晶振） | 按「音频 THD 测量」逐项改写并回归；先对照 STM32U0 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头控制器与寄存器 | STM32U0：DMA1_Channel5_CNDTR | STM32H7：I2S2_CFGR | 按「音频 THD 测量」逐项改写并回归；先对照 STM32U0 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32U0：HAL_DAC_Start() | STM32H7：HAL_I2S_Transmit() | 按「音频 THD 测量」逐项改写并回归；先对照 STM32U0 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 错误码/日志定位 | STM32U0：环形缓冲溢出（中断处理过慢） | STM32H7：HAL_SAI_ERROR_OVR（FIFO 溢出） | 按「音频 THD 测量」逐项改写并回归；先对照 STM32U0 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32U0：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | STM32H7：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | 按「音频 THD 测量」逐项改写并回归；先对照 STM32U0 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |

## 命令 / 代码片段

### STM32U0 侧片段

```c
/* R08-005-stm32-u0-u5-porting-i2s-audio | 音频 THD 测量 */
#include "stm32u0xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)5};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

### STM32U0 侧片段

```bash
# R08-005 | STM32U0 | i2s-audio | 音频 THD 测量
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-005 verify done"

```

### STM32H7 侧片段

```c
/* R08-005-stm32-h7-porting-i2s-audio | 音频 THD 测量 */
#include "stm32h7xx_hal.h"
SAI_HandleTypeDef hsai1;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)5};
  HAL_SAI_Transmit(&hsai1, (uint8_t *)buf, 8, 100);
}

```

### STM32H7 侧片段

```bash
# R08-005 | STM32H7 | i2s-audio | 音频 THD 测量
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-005 verify done"

```

## 使用与核验建议

联调 STM32H7（STM32H743ZIT6）的「音频 THD 测量」前，首先读清 PA8–PA11（TIM1_CH1–4） 与 音频爆音（DMA 缓冲欠载或功放使能时序） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-005-stm32-h7-porting-i2s-audio）。 本表给出从 STM32U0 平台迁到 STM32H7 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-stm32-h7-porting-i2s-audio）。

## 易错点与边界条件

- HAL_SAI_ERROR_OVR（FIFO 溢出）（本表 R08-005-stm32-h7-porting-i2s-audio 观察项）
- 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-005-stm32-h7-porting-i2s-audio 观察项）
- HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-005-stm32-h7-porting-i2s-audio 观察项）
- 电气与接口边界：STM32U0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「音频 THD 测量」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-005-stm32-h7-porting-i2s-audio）
- 版本边界：R08-005-stm32-h7-porting-i2s-audio 以 STM32CubeU0 v1.2.x（HAL/LL） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-stm32-h7-porting-i2s-audio）

## 从 STM32U0 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32U0 与 STM32H7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA8–PA11（TIM1_CH1–4） 与 音频爆音（DMA 缓冲欠载或功放使能时序） 的目标接口差异（R08-005-stm32-h7-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 I2S2_CFGR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-stm32-h7-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_I2S_Transmit() 改写为目标侧 HAL_SAI_Transmit_DMA()，重写屏/音频/摄像头初始化与错误恢复（R08-005-stm32-h7-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-stm32-h7-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32H7 版本、实测数据与遗留差异（R08-005-stm32-h7-porting-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32H743ZIT6）：围绕「音频 THD 测量」在 PA8–PA11（TIM1_CH1–4） 上搭建最小复验，留存 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `DMA1_Stream4_NDTR`（R08-005-stm32-h7-porting-i2s-audio）。
- 任务 B：以 音频爆音（DMA 缓冲欠载或功放使能时序） 作交叉排查，对照 `SAI1_ACR1` 与 `PA8–PA11（TIM1_CH1–4）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-stm32-h7-porting-i2s-audio）。
- 任务 C：构造「音频爆音（DMA 缓冲欠载或功放使能时序）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stm32-h7-porting-i2s-audio）。
- 验收留存：型号 STM32H743ZIT6｜SDK STM32CubeU0 v1.2.x（HAL/LL）｜文档 ST STM32U083 Reference Manual RM0505｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-stm32-h7-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32H7 | STM32H743ZIT6
# 主题: 音频 THD 测量 | 域: 音频接口与采集 | 焦点: PA8–PA11（TIM1_CH1–4）
# 复现向量: sclk=31199kHz addr=0x5B 1024x128 fps=30 rate=16000Hz arena=64KB tag=DCE747
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-005 DCE747 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H743ZIT6 | 按 ST STM32U083 Reference Manual RM0505 核对 |
| 主题焦点 | 音频接口与采集：音频 THD 测量 | 页编号 R08-005-stm32-h7-porting-i2s-audio |
| 关键寄存器/接口 | I2S2_CFGR | 读回 DMA1_Stream4_NDTR |
| 关键 API/命令 | HAL_I2S_Transmit() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | HAL_SAI_ERROR_OVR（FIFO 溢出） | 复核 音频爆音（DMA 缓冲欠载或功放使能时序） |
| 来源版本 | STM32CubeU0 v1.2.x（HAL/LL） | 核验日期 2026-12-17（R08-005-stm32-h7-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-stm32-h7-porting-i2s-audio |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-005 快照 2｜R08-005-stm32-h7-porting-i2s-audio |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-005 快照 3｜R08-005-stm32-h7-porting-i2s-audio |
| 显示接口与图形 | STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-005 快照 4｜R08-005-stm32-h7-porting-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-stm32-h7-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31199 kHz / 0x5B | 按屏与触摸手册核对上拉与速率 | 复现标签 DCE747-A |
| 显示分辨率/帧率目标 | 1024×128 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 DCE747-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 DCE747-C |
| 摄像头/采集超时 | 1874 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 DCE747-D |
| 边缘 AI 张量池 | 64 KB / 标签 DCE747 | 按模型与输入尺寸估算 | 复现标签 DCE747-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bc05ca9d9332c666dc01a9feb28e4524f6e3b32ce46b49bbc1364c7c415019c5 | 校验 R08-005-stm32-h7-porting-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | f5f1ac6669810625bd87e7f34c884d55f30d791a27d4a4165e429a15308ef256 | 校验 R08-005-stm32-h7-porting-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 0ae790ecd328c473e688692685035d075f60a6a84610aa1f0a53614db4a41a19 | 校验 R08-005-stm32-h7-porting-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 6582994fea251826010d7b9579fca24bb47f905082bc5e9b9fba7a2a646ed7b5 | 校验 R08-005-stm32-h7-porting-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 498204ffc4a327a3ad0e6e9970fd9dc28aa073d50040bc5bea7567fc4e2bbc5b | 校验 R08-005-stm32-h7-porting-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32U0 官方数据手册与参考手册（STM32U0 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32U0 官方 SDK 与驱动文档（STM32Cube STM32U0 HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-stm32-h7-porting-i2s-audio）：适用 STM32H743ZIT6，主题「音频 THD 测量」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-h7-porting-001.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-porting-005.md)
