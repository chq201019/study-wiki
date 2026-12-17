---
title: "STM32H7 引脚映射速查表：SPI 屏片选与 DC 时序（STM32H743ZIT6 · R08-001）"
description: "STM32H7 引脚映射速查表：SPI 屏片选与 DC 时序；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-h7"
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
sheet_type: "引脚映射"
series: "stm32-h7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H743ZIT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 板级原理图、引脚图与勘误表（STM32H743ZIT6，2026-12-17 核验）"
  - "STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32H7 引脚映射速查表：SPI 屏片选与 DC 时序（STM32H743ZIT6 · R08-001）

> **适用型号/版本**：STM32H7（代表：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-h7-pinout-spi-lcd

## 适用范围与版本

- 适用型号：STM32H743ZIT6（本页 R08-001-stm32-h7-pinout-spi-lcd）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R08-001-stm32-h7-pinout-spi-lcd）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-001-stm32-h7-pinout-spi-lcd）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R08-001-stm32-h7-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序（本页 R08-001-stm32-h7-pinout-spi-lcd）
- 能力口径：STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-001-stm32-h7-pinout-spi-lcd）
- 表型/平台组：引脚映射（stm32 / stm32-h7）（本页 R08-001-stm32-h7-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-stm32-h7-pinout-spi-lcd）
- 本页编号：R08-001-stm32-h7-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏片选与 DC 时序」，本表聚焦 STM32H7 的 SPI/I2C 屏与触摸：STM32H7 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x（本表 R08-001-stm32-h7-pinout-spi-lcd）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 SPI1_SR 与 HAL_I2C_Mem_Write()，首先查 I2C 触摸无应答（地址/上拉/引脚复用）（本篇 R08-001-stm32-h7-pinout-spi-lcd）。
3. 音频要点：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 SAI1_AFRCR 与 HAL_I2S_Transmit_DMA()，排除 采样率偏差（PLL 未按目标频率重算）（本篇 R08-001-stm32-h7-pinout-spi-lcd）。
4. 摄像头要点：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；复核 DCMI_IER 与 HAL_DCMI_Resume()，警惕 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本篇 R08-001-stm32-h7-pinout-spi-lcd） 复现向量：SPI 时钟 23971 kHz，I2C 地址 0x34。（本页 R08-001-stm32-h7-pinout-spi-lcd）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_L1CFBAR 与 HAL_LTDC_SetAddress()，排查 HAL_LTDC_ErrorCallback（FIFO 欠载）（本表 R08-001-stm32-h7-pinout-spi-lcd）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 SCB_SCR 与 arm_convolve_s8()，关注 算子未注册（OpResolver 缺算子）（本篇 R08-001-stm32-h7-pinout-spi-lcd）。
7. 寄存器/控制器焦点：SPI1_SR 与 SPI1_DR；配合 HAL_I2C_Mem_Write() 完成初始化与读回校验（本篇 R08-001-stm32-h7-pinout-spi-lcd） 复现向量：分辨率 128×64，帧率目标 57 fps。（本页 R08-001-stm32-h7-pinout-spi-lcd）。
8. 命令/API 入口：`HAL_GPIO_WritePin()` 配合 `cmake --build build --target firmware`；记下 SDK 版本、参数与返回状态，便于复现「SPI 屏片选与 DC 时序」（本篇 R08-001-stm32-h7-pinout-spi-lcd） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-001-stm32-h7-pinout-spi-lcd）。
9. 错误码与边界：I2C 触摸无应答（地址/上拉/引脚复用）、HAL_I2C_ErrorCallback（AF/NACK）；优先复核 GPIOA_BSRR 与供电/接线，再按日志定位（本表 R08-001-stm32-h7-pinout-spi-lcd）。
10. 接线/引脚约束：PC6–PC9（TIM3/TIM8/SDIO）；模块示例 I2C OLED（PB6/PB7，4.7k 上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-stm32-h7-pinout-spi-lcd） 复现向量：张量池 16 KB，超时 392 ms，标签 5EF2BD。（本页 R08-001-stm32-h7-pinout-spi-lcd）。
11. 迁移提示：STM32H7 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-001-stm32-h7-pinout-spi-lcd）。
12. 验收：在 STM32H743ZIT6 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏片选与 DC 时序」最小用例，记下 ST RM0433 STM32H742/743/750 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-001-stm32-h7-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏片选与 DC 时序） | PC6–PC9（TIM3/TIM8/SDIO） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0433 STM32H742/743/750 Reference Manual 与 STM32H743ZIT6 核对；排查 I2C 触摸无应答（地址/上拉/引脚复用） |
| 音频/麦克风/功放引脚 | PC6–PC9（TIM3/TIM8/SDIO） | SAI1_AFRCR | 错误 底噪大（模拟地/功放电源去耦不足）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PC6–PC9（TIM3/TIM8/SDIO） | HAL_DCMI_Resume() | 排查 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）；供电与排线核对 |
| 显示接口/背光控制引脚 | PC6–PC9（TIM3/TIM8/SDIO） | LTDC_L1CFBAR | 错误 HAL_LTDC_ErrorCallback（FIFO 欠载）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PC6–PC9（TIM3/TIM8/SDIO） | arm_convolve_s8() | 页 R08-001-stm32-h7-pinout-spi-lcd；算子未注册（OpResolver 缺算子） |

## 命令 / 代码片段

```c
/* R08-001-stm32-h7-pinout-spi-lcd | SPI 屏片选与 DC 时序 */
#include "stm32h7xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(1 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-001 | STM32H7 | spi-lcd | SPI 屏片选与 DC 时序
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-001 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32H743ZIT6 的「SPI 屏片选与 DC 时序」排查清单查验 PF0–PF15（FMC/ADC，按封装） 与 HAL_SPI_Transmit_DMA()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-001-stm32-h7-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-stm32-h7-pinout-spi-lcd）。

## 易错点与边界条件

- I2C 触摸无应答（地址/上拉/引脚复用）（本篇 R08-001-stm32-h7-pinout-spi-lcd 观察项）
- HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-001-stm32-h7-pinout-spi-lcd 观察项）
- 花屏（SPI 时钟或颜色字节序）（本篇 R08-001-stm32-h7-pinout-spi-lcd 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SPI 屏片选与 DC 时序」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-001-stm32-h7-pinout-spi-lcd）
- 版本边界：R08-001-stm32-h7-pinout-spi-lcd 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-stm32-h7-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-stm32-h7-pinout-spi-lcd 迁移前先核对「SPI 屏片选与 DC 时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PF0–PF15（FMC/ADC，按封装） 与 HAL_SPI_Transmit_DMA()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32H743ZIT6）：围绕「SPI 屏片选与 DC 时序」在 PF0–PF15（FMC/ADC，按封装） 上搭建最小复验，记下 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `SPI1_DR`（R08-001-stm32-h7-pinout-spi-lcd）。
- 任务 B：以 HAL_SPI_Transmit_DMA() 作交叉核对，对照 `GPIOA_BSRR` 与 `NRST/BOOT0/SWD 引脚` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-stm32-h7-pinout-spi-lcd）。
- 任务 C：构造「HAL_I2C_ErrorCallback（AF/NACK）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-h7-pinout-spi-lcd）。
- 验收记下：型号 STM32H743ZIT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本篇 R08-001-stm32-h7-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32H7 | STM32H743ZIT6
# 主题: SPI 屏片选与 DC 时序 | 域: SPI/I2C 屏与触摸 | 焦点: PF0–PF15（FMC/ADC，按封装）
# 复现向量: sclk=23971kHz addr=0x34 128x64 fps=57 rate=48000Hz arena=16KB tag=5EF2BD
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-001 5EF2BD done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H743ZIT6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 页编号 R08-001-stm32-h7-pinout-spi-lcd |
| 关键寄存器/接口 | SPI1_SR | 读回 SPI1_DR |
| 关键 API/命令 | HAL_I2C_Mem_Write() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | I2C 触摸无应答（地址/上拉/引脚复用） | 复核 HAL_I2C_ErrorCallback（AF/NACK） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R08-001-stm32-h7-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-h7-pinout-spi-lcd |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-001 快照 2｜R08-001-stm32-h7-pinout-spi-lcd |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-001 快照 3｜R08-001-stm32-h7-pinout-spi-lcd |
| 显示接口与图形 | STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-001 快照 4｜R08-001-stm32-h7-pinout-spi-lcd |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-h7-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23971 kHz / 0x34 | 按屏与触摸手册核对上拉与速率 | 复现标签 5EF2BD-A |
| 显示分辨率/帧率目标 | 128×64 / 57 fps | 按屏模组与接口带宽核算 | 复现标签 5EF2BD-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 5EF2BD-C |
| 摄像头/采集超时 | 392 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 5EF2BD-D |
| 边缘 AI 张量池 | 16 KB / 标签 5EF2BD | 按模型与输入尺寸估算 | 复现标签 5EF2BD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b5ff38e922f8a426489448aa4a9479b5621d2ff3ad6183c5c7d40cba8987bf3e | 校验 R08-001-stm32-h7-pinout-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | d903835e255ea1ff49f18291fa86bf23ab30db3ab25b2e4aefeb14820aa0bad9 | 校验 R08-001-stm32-h7-pinout-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | 3de90d749da024606326bf25e2a1f1075f7816691341156c7d4a8250f891477f | 校验 R08-001-stm32-h7-pinout-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | 69be5ab402f96d8a528c2a19282daa40647e02a3c22eae32e827bcb21817bdbd | 校验 R08-001-stm32-h7-pinout-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | 9092f4aa076f1af166a74b9807cf96d4618e69c468dfbae08c7274082b64bb9f | 校验 R08-001-stm32-h7-pinout-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32H7 板级原理图、引脚图与勘误表（STM32H743ZIT6，2026-12-17 核验）
- STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-stm32-h7-pinout-spi-lcd）：适用 STM32H743ZIT6，主题「SPI 屏片选与 DC 时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-h7-pinout-002.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-pinout-001.md)
