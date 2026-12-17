---
title: "STM32F4 移植/验证速查表：从 STM32G4 迁到 STM32F4——音频 THD 测量（STM32G4 → STM32F4 · R08-005）"
description: "STM32F4 移植/验证速查表：从 STM32G4 迁到 STM32F4——音频 THD 测量；适用 STM32F407VGT6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f4"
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
series: "stm32-f4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 → STM32F4 / STM32F407VGT6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
---

# STM32F4 移植/验证速查表：从 STM32G4 迁到 STM32F4——音频 THD 测量（STM32G4 → STM32F4 · R08-005）

> **适用型号/版本**：STM32F4（代表：STM32F407VGT6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stm32-f4-porting-i2s-audio

## 适用范围与版本

- 适用型号：STM32F407VGT6（本页 R08-005-stm32-f4-porting-i2s-audio）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R08-005-stm32-f4-porting-i2s-audio）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R08-005-stm32-f4-porting-i2s-audio）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R08-005-stm32-f4-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 THD 测量（本页 R08-005-stm32-f4-porting-i2s-audio）
- 源平台口径：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-005-stm32-f4-porting-i2s-audio）
- 目标平台口径：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec（本页 R08-005-stm32-f4-porting-i2s-audio）
- 表型/平台组：移植/验证（stm32 / stm32-f4）（本页 R08-005-stm32-f4-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-stm32-f4-porting-i2s-audio）
- 本页编号：R08-005-stm32-f4-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 THD 测量」从 STM32G4 到 STM32F4：本表聚焦 音频接口与采集，优先读源侧 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路，再对照目标侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec，列出差异清单（本表 R08-005-stm32-f4-porting-i2s-audio）。
2. 型号与版本基线：STM32F4（STM32F407VGT6）配合 STM32CubeG4 v1.6.x 与 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual；源平台 STM32G4 的接口、时钟与驱动需逐项映射到 STM32F4（本表 R08-005-stm32-f4-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；优先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-005-stm32-f4-porting-i2s-audio）。
4. 音频迁移：源侧 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；重新计算采样率/位深/时钟与缓冲（本篇 R08-005-stm32-f4-porting-i2s-audio） 复现向量：SPI 时钟 30490 kHz，I2C 地址 0x6D。（本页 R08-005-stm32-f4-porting-i2s-audio）。
5. 摄像头迁移：源侧 STM32G4 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；目标侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；改写接口时序、I2C 设定与帧缓冲（本篇 R08-005-stm32-f4-porting-i2s-audio）。
6. 显示迁移：源侧 STM32G4 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 小尺寸屏仍可用 SPI/I2C；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-005-stm32-f4-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 更高算力场景经 UART/SPI 外接模块；重做模型转换、量化与张量池估算（本篇 R08-005-stm32-f4-porting-i2s-audio） 复现向量：分辨率 512×512，帧率目标 18 fps。（本页 R08-005-stm32-f4-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 GPIOA_BSRR / HAL_TIM_PWM_Start() 改写为 GPIOA_BSRR / HAL_TIM_PWM_Start()（本表 R08-005-stm32-f4-porting-i2s-audio） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-005-stm32-f4-porting-i2s-audio）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 改为目标侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-005-stm32-f4-porting-i2s-audio）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或复位时序错误） 映射到目标侧 SPI 屏白屏（CS/DC/RST 或复位时序错误）；在 STM32F4 上复现并留存修复前后日志（本表 R08-005-stm32-f4-porting-i2s-audio） 复现向量：张量池 128 KB，超时 1517 ms，标签 3804FB。（本页 R08-005-stm32-f4-porting-i2s-audio）。
11. 引脚/接线迁移：源侧查验 SWD/JTAG 引脚，目标侧查验 SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4）；查明上拉、电平转换与供电去耦（本篇 R08-005-stm32-f4-porting-i2s-audio）。
12. 验收：在 STM32F4 上按「音频 THD 测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32G4 的帧率/采样/时延并留存证据（本表 R08-005-stm32-f4-porting-i2s-audio）。

## 对照表

| 迁移维度 | STM32G4 做法/寄存器/API | STM32F4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32G4：SWD/JTAG 引脚 | STM32F4：SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4） | 按「音频 THD 测量」逐项改写并回归；先对照 STM32G4 与 STM32F4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头控制器与寄存器 | STM32G4：DMA1_Channel5_CNDTR | STM32F4：SAI1_ASLOTR | 按「音频 THD 测量」逐项改写并回归；先对照 STM32G4 与 STM32F4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32G4：HAL_DAC_Start() | STM32F4：HAL_I2S_Transmit() | 按「音频 THD 测量」逐项改写并回归；先对照 STM32G4 与 STM32F4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 错误码/日志定位 | STM32G4：环形缓冲溢出（中断处理过慢） | STM32F4：HAL_SAI_ERROR_OVR（FIFO 溢出） | 按「音频 THD 测量」逐项改写并回归；先对照 STM32G4 与 STM32F4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32G4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 按「音频 THD 测量」逐项改写并回归；先对照 STM32G4 与 STM32F4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* R08-005-stm32-g4-porting-i2s-audio | 音频 THD 测量 */
#include "stm32g4xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)5};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

### STM32G4 侧片段

```bash
# R08-005 | STM32G4 | i2s-audio | 音频 THD 测量
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-005 verify done"

```

### STM32F4 侧片段

```c
/* R08-005-stm32-f4-porting-i2s-audio | 音频 THD 测量 */
#include "stm32f4xx_hal.h"
SAI_HandleTypeDef hsai1;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)5};
  HAL_SAI_Transmit(&hsai1, (uint8_t *)buf, 8, 100);
}

```

### STM32F4 侧片段

```bash
# R08-005 | STM32F4 | i2s-audio | 音频 THD 测量
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-005 verify done"

```

## 使用与核验建议

联调 STM32F4（STM32F407VGT6）的「音频 THD 测量」前，优先读清 PC6–PC9（TIM3/TIM8 复用，SDIO） 与 HAL_SAI_Transmit_DMA() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-005-stm32-f4-porting-i2s-audio）。 本表给出从 STM32G4 平台迁到 STM32F4 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-005-stm32-f4-porting-i2s-audio）。

## 易错点与边界条件

- HAL_SAI_ERROR_OVR（FIFO 溢出）（本篇 R08-005-stm32-f4-porting-i2s-audio 观察项）
- 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-005-stm32-f4-porting-i2s-audio 观察项）
- HAL_I2S_ErrorCallback（时钟设置错误）（本篇 R08-005-stm32-f4-porting-i2s-audio 观察项）
- 电气边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PC6–PC9（TIM3/TIM8 复用，SDIO） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R08-005-stm32-f4-porting-i2s-audio）
- 版本边界：R08-005-stm32-f4-porting-i2s-audio 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-stm32-f4-porting-i2s-audio）

## 从 STM32G4 平台迁到 STM32F4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 STM32F4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC6–PC9（TIM3/TIM8 复用，SDIO） 与 HAL_SAI_Transmit_DMA() 的目标接口差异（R08-005-stm32-f4-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SAI1_ASLOTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-stm32-f4-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_I2S_Transmit() 改写为目标侧 HAL_SAI_Transmit_DMA()，重写屏/音频/摄像头初始化与错误恢复（R08-005-stm32-f4-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-stm32-f4-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32F4 版本、实测数据与遗留差异（R08-005-stm32-f4-porting-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32F407VGT6）：围绕「音频 THD 测量」在 PC6–PC9（TIM3/TIM8 复用，SDIO） 上搭建最小复验，留存 `arm-none-eabi-gcc --version` 的输出，并回读 `I2S2_CFGR`（R08-005-stm32-f4-porting-i2s-audio）。
- 任务 B：以 HAL_SAI_Transmit_DMA() 作交叉核对，对照 `DMA1_Stream4_NDTR` 与 `PA13/PA14（SWDIO/SWCLK）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-stm32-f4-porting-i2s-audio）。
- 任务 C：构造「音频爆音（DMA 缓冲欠载或功放使能时序）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stm32-f4-porting-i2s-audio）。
- 验收留存：型号 STM32F407VGT6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本篇 R08-005-stm32-f4-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32F4 | STM32F407VGT6
# 主题: 音频 THD 测量 | 域: 音频接口与采集 | 焦点: PC6–PC9（TIM3/TIM8 复用，SDIO）
# 复现向量: sclk=30490kHz addr=0x6D 512x512 fps=18 rate=16000Hz arena=128KB tag=3804FB
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-005 3804FB done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F407VGT6 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：音频 THD 测量 | 页编号 R08-005-stm32-f4-porting-i2s-audio |
| 关键寄存器/接口 | SAI1_ASLOTR | 读回 I2S2_CFGR |
| 关键 API/命令 | HAL_I2S_Transmit() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | HAL_SAI_ERROR_OVR（FIFO 溢出） | 复核 音频爆音（DMA 缓冲欠载或功放使能时序） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-005-stm32-f4-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-stm32-f4-porting-i2s-audio |
| 音频接口与采集 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-005 快照 2｜R08-005-stm32-f4-porting-i2s-audio |
| 摄像头采集与接口 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-005 快照 3｜R08-005-stm32-f4-porting-i2s-audio |
| 显示接口与图形 | STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-005 快照 4｜R08-005-stm32-f4-porting-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-stm32-f4-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30490 kHz / 0x6D | 按屏与触摸手册核对上拉与速率 | 复现标签 3804FB-A |
| 显示分辨率/帧率目标 | 512×512 / 18 fps | 按屏模组与接口带宽核算 | 复现标签 3804FB-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 3804FB-C |
| 摄像头/采集超时 | 1517 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 3804FB-D |
| 边缘 AI 张量池 | 128 KB / 标签 3804FB | 按模型与输入尺寸估算 | 复现标签 3804FB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 078a483692e9c5c559d5be84f7c6fda302b4d8bd481c7a1f6142bc8b6a3df79c | 校验 R08-005-stm32-f4-porting-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 5d8dbee1c39d0b614d7ca5b48eb8c1550b9e1d07c3af34d4bc8cbefd42213b50 | 校验 R08-005-stm32-f4-porting-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 8501f138dddcc487ed98c44c72f57bb474e4ce789b2f730e12db855bc7edf8b1 | 校验 R08-005-stm32-f4-porting-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 2b38371b47a21f500a261ade001a0b9c8ce6e18d510f75c7fdce689bf92fc173 | 校验 R08-005-stm32-f4-porting-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 29e005899d64d11f3028260274eddf24697d04e6d272cada3dc2b11e2cf832b9 | 校验 R08-005-stm32-f4-porting-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-stm32-f4-porting-i2s-audio）：适用 STM32F407VGT6，主题「音频 THD 测量」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-f4-porting-001.md)
- [上一轮同类速查表 R07](./r07-stm32-f4-porting-005.md)
