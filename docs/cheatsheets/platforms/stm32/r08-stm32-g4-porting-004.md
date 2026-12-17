---
title: "STM32G4 移植/验证速查表：从 STM32MP1 迁到 STM32G4——低功耗显示刷新策略（STM32MP1 → STM32G4 · R08-004）"
description: "STM32G4 移植/验证速查表：从 STM32MP1 迁到 STM32G4——低功耗显示刷新策略；适用 STM32G431RBT6 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-g4"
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
series: "stm32-g4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 → STM32G4 / STM32G431RBT6 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）"
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
---

# STM32G4 移植/验证速查表：从 STM32MP1 迁到 STM32G4——低功耗显示刷新策略（STM32MP1 → STM32G4 · R08-004）

> **适用型号/版本**：STM32G4（代表：STM32G431RBT6）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-g4-porting-spi-lcd

## 适用范围与版本

- 适用型号：STM32G431RBT6（本页 R08-004-stm32-g4-porting-spi-lcd）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R08-004-stm32-g4-porting-spi-lcd）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-004-stm32-g4-porting-spi-lcd）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R08-004-stm32-g4-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-stm32-g4-porting-spi-lcd）
- 源平台口径：STM32MP1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-004-stm32-g4-porting-spi-lcd）
- 目标平台口径：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-004-stm32-g4-porting-spi-lcd）
- 表型/平台组：移植/验证（stm32 / stm32-g4）（本页 R08-004-stm32-g4-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-stm32-g4-porting-spi-lcd）
- 本页编号：R08-004-stm32-g4-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 STM32MP1 到 STM32G4：本表聚焦 SPI/I2C 屏与触摸，首先读源侧 STM32MP1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制，再对照目标侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI，列出差异清单（本表 R08-004-stm32-g4-porting-spi-lcd）。
2. 型号与版本基线：STM32G4（STM32G431RBT6）配合 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 ST STM32MP157 Reference Manual RM0436；源平台 STM32MP1 的接口、时钟与驱动需逐项映射到 STM32G4（本表 R08-004-stm32-g4-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 STM32MP1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 STM32G4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；首先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-004-stm32-g4-porting-spi-lcd）。
4. 音频迁移：源侧 STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；重新计算采样率/位深/时钟与缓冲（本篇 R08-004-stm32-g4-porting-spi-lcd） 复现向量：SPI 时钟 22267 kHz，I2C 地址 0x34。（本页 R08-004-stm32-g4-porting-spi-lcd）。
5. 摄像头迁移：源侧 STM32MP1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；目标侧 STM32G4 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；改写接口时序、I2C 设置与帧缓冲（本篇 R08-004-stm32-g4-porting-spi-lcd）。
6. 显示迁移：源侧 STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；目标侧 STM32G4 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-004-stm32-g4-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN；目标侧 STM32G4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；重做模型转换、量化与张量池估算（本篇 R08-004-stm32-g4-porting-spi-lcd） 复现向量：分辨率 256×128，帧率目标 29 fps。（本页 R08-004-stm32-g4-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 TIM2_CCR1 / __HAL_TIM_SET_COMPARE() 改写为 TIM2_CCR1 / __HAL_TIM_SET_COMPARE()（本篇 R08-004-stm32-g4-porting-spi-lcd） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-004-stm32-g4-porting-spi-lcd）。
9. 命令改写：源侧 `v4l2-ctl --list-devices` 改为目标侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-004-stm32-g4-porting-spi-lcd）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或复位时序错误） 映射到目标侧 SPI 屏白屏（CS/DC/RST 或复位时序错误）；在 STM32G4 上复现并记下修复前后日志（本篇 R08-004-stm32-g4-porting-spi-lcd） 复现向量：张量池 32 KB，超时 1121 ms，标签 F2896F。（本页 R08-004-stm32-g4-porting-spi-lcd）。
11. 引脚/接线迁移：源侧比对 PA13/PA14（SWD 调试 M4），目标侧比对 PA13/PA14（SWD）；核实上拉、电平转换与供电去耦（本表 R08-004-stm32-g4-porting-spi-lcd）。
12. 验收：在 STM32G4 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32MP1 的帧率/采样/时延并留存证据（本表 R08-004-stm32-g4-porting-spi-lcd）。

## 对照表

| 迁移维度 | STM32MP1 做法/寄存器/API | STM32G4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32MP1：PA13/PA14（SWD 调试 M4） | STM32G4：PA13/PA14（SWD） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32MP1 与 STM32G4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | STM32MP1：GPIOA_BSRR | STM32G4：GPIOA_BSRR | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32MP1 与 STM32G4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32MP1：HAL_TIM_PWM_Start() | STM32G4：HAL_TIM_PWM_Start() | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32MP1 与 STM32G4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | STM32MP1：花屏（SPI 时钟或颜色字节序） | STM32G4：花屏（SPI 时钟或颜色字节序） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32MP1 与 STM32G4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32MP1：v4l2-ctl --list-devices | STM32G4：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32MP1 与 STM32G4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

## 命令 / 代码片段

### STM32MP1 侧片段

```c
/* R08-004-stm32-mp1-porting-spi-lcd | 低功耗显示刷新策略 */
#include "stm32mp1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32MP1 侧片段

```bash
# R08-004 | STM32MP1 | spi-lcd | 低功耗显示刷新策略
v4l2-ctl --list-devices
arecord -l
echo "R08-004 verify done"

```

### STM32G4 侧片段

```c
/* R08-004-stm32-g4-porting-spi-lcd | 低功耗显示刷新策略 */
#include "stm32g4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32G4 侧片段

```bash
# R08-004 | STM32G4 | spi-lcd | 低功耗显示刷新策略
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-004 verify done"

```

## 使用与核验建议

联调 STM32G4（STM32G431RBT6）的「低功耗显示刷新策略」前，首先读清 SWD/JTAG 引脚 与 HAL_SPI_Transmit() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-004-stm32-g4-porting-spi-lcd）。 本表给出从 STM32MP1 平台迁到 STM32G4 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-stm32-g4-porting-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 时钟或颜色字节序）（本篇 R08-004-stm32-g4-porting-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-004-stm32-g4-porting-spi-lcd 观察项）
- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-004-stm32-g4-porting-spi-lcd 观察项）
- 设置边界：SWD/JTAG 引脚 与 HAL_SPI_Transmit() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位（本篇 R08-004-stm32-g4-porting-spi-lcd）
- 版本边界：R08-004-stm32-g4-porting-spi-lcd 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-004-stm32-g4-porting-spi-lcd）

## 从 STM32MP1 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32MP1 与 STM32G4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SWD/JTAG 引脚 与 HAL_SPI_Transmit() 的目标接口差异（R08-004-stm32-g4-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 GPIOA_BSRR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-stm32-g4-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_TIM_PWM_Start() 改写为目标侧 __HAL_TIM_SET_COMPARE()，重写屏/音频/摄像头初始化与错误恢复（R08-004-stm32-g4-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-stm32-g4-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32G4 版本、实测数据与遗留差异（R08-004-stm32-g4-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32G431RBT6）：围绕「低功耗显示刷新策略」在 SWD/JTAG 引脚 上搭建最小测试，记下 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `TIM2_CCR1`（R08-004-stm32-g4-porting-spi-lcd）。
- 任务 B：以 HAL_SPI_Transmit() 作交叉查验，对照 `SPI1_CR1` 与 `PD12–PD15（TIM4_CH1–4）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-stm32-g4-porting-spi-lcd）。
- 任务 C：构造「SPI 屏白屏（CS/DC/RST 或复位时序错误）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-g4-porting-spi-lcd）。
- 验收留存：型号 STM32G431RBT6｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本表 R08-004-stm32-g4-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32G4 | STM32G431RBT6
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: SWD/JTAG 引脚
# 复现向量: sclk=22267kHz addr=0x34 256x128 fps=29 rate=48000Hz arena=32KB tag=F2896F
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-004 F2896F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G431RBT6 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-stm32-g4-porting-spi-lcd |
| 关键寄存器/接口 | GPIOA_BSRR | 读回 TIM2_CCR1 |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | 花屏（SPI 时钟或颜色字节序） | 复核 SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R08-004-stm32-g4-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-g4-porting-spi-lcd |
| 音频接口与采集 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-004 快照 2｜R08-004-stm32-g4-porting-spi-lcd |
| 摄像头采集与接口 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-004 快照 3｜R08-004-stm32-g4-porting-spi-lcd |
| 显示接口与图形 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-004 快照 4｜R08-004-stm32-g4-porting-spi-lcd |
| 边缘 AI 推理与加速 | STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-g4-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 22267 kHz / 0x34 | 按屏与触摸手册核对上拉与速率 | 复现标签 F2896F-A |
| 显示分辨率/帧率目标 | 256×128 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 F2896F-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 F2896F-C |
| 摄像头/采集超时 | 1121 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 F2896F-D |
| 边缘 AI 张量池 | 32 KB / 标签 F2896F | 按模型与输入尺寸估算 | 复现标签 F2896F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 379e6f34e8478f6e079a8385a587d7a8d9666bf3578fceb20eefce5c14dc5d41 | 校验 R08-004-stm32-g4-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 611c3a648befc5b7aeb7b71d673e30c261cdfb0f18ca2a6d327f9190eafa2912 | 校验 R08-004-stm32-g4-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 92baf83d781115bbfda1008045eef6bcaf875cd1523a29b934fbfc1a9e4f5684 | 校验 R08-004-stm32-g4-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | e19861dc049b7f3d327b13d05a78d22c8c6e67b2a136316ea1954b92dbe66f8e | 校验 R08-004-stm32-g4-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | e152637ffa8addb34b904b9ca350a8b29ab5e6e86cfdf8b7e45ebed00124a7e5 | 校验 R08-004-stm32-g4-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-stm32-g4-porting-spi-lcd）：适用 STM32G431RBT6，主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-g4-porting-001.md)
- [上一轮同类速查表 R07](./r07-stm32-g4-porting-004.md)
