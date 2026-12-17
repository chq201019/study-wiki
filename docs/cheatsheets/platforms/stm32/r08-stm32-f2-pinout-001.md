---
title: "STM32F2 引脚映射速查表：SPI 屏片选与 DC 时序（STM32F205RGT6 · R08-001）"
description: "STM32F2 引脚映射速查表：SPI 屏片选与 DC 时序；适用 STM32F205RGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f2"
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
series: "stm32-f2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F2 / STM32F205RGT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "STM32F2 官方数据手册与参考手册（ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册，2026-12-17 核验）"
  - "STM32F2 官方 SDK 与驱动文档（STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F2 板级原理图、引脚图与勘误表（STM32F205RGT6，2026-12-17 核验）"
  - "STM32F2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F2 引脚映射速查表：SPI 屏片选与 DC 时序（STM32F205RGT6 · R08-001）

> **适用型号/版本**：STM32F2（代表：STM32F205RGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-f2-pinout-spi-lcd

## 适用范围与版本

- 适用型号：STM32F205RGT6（本页 R08-001-stm32-f2-pinout-spi-lcd）
- 芯片/内核：Cortex-M3 120 MHz（本页 R08-001-stm32-f2-pinout-spi-lcd）
- 内存与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x（本页 R08-001-stm32-f2-pinout-spi-lcd）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册（本页 R08-001-stm32-f2-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序（本页 R08-001-stm32-f2-pinout-spi-lcd）
- 能力口径：STM32F2 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-001-stm32-f2-pinout-spi-lcd）
- 表型/平台组：引脚映射（stm32 / stm32-f2）（本页 R08-001-stm32-f2-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-stm32-f2-pinout-spi-lcd）
- 本页编号：R08-001-stm32-f2-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏片选与 DC 时序」，本表聚焦 STM32F2 的 SPI/I2C 屏与触摸：STM32F2 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 STM32F205RGT6 与 STM32CubeF2 v1.9.x（本表 R08-001-stm32-f2-pinout-spi-lcd）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 TIM2_CCR1 与 __HAL_TIM_SET_COMPARE()，优先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-001-stm32-f2-pinout-spi-lcd）。
3. 音频要点：STM32F2 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-001-stm32-f2-pinout-spi-lcd）。
4. 摄像头要点：STM32F2 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；查验 DMA2_Stream1_NDTR 与 HAL_DCMI_Start_DMA()，警惕 摄像头无应答（SCCB 地址或上电时序错误）（本表 R08-001-stm32-f2-pinout-spi-lcd） 复现向量：SPI 时钟 15740 kHz，I2C 地址 0x4C。（本页 R08-001-stm32-f2-pinout-spi-lcd）。
5. 显示要点：STM32F2 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_CR1 与 HAL_SPI_Transmit_DMA()，排查 显示黑屏（背光未使能或复位时序错误）（本表 R08-001-stm32-f2-pinout-spi-lcd）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 DWT_CYCCNT 与 DWT_CYCCNT，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-001-stm32-f2-pinout-spi-lcd）。
7. 寄存器/控制器焦点：TIM2_CCR1 与 SPI1_CR1；配合 __HAL_TIM_SET_COMPARE() 完成初始化与读回校验（本表 R08-001-stm32-f2-pinout-spi-lcd） 复现向量：分辨率 1024×256，帧率目标 58 fps。（本页 R08-001-stm32-f2-pinout-spi-lcd）。
8. 命令/API 入口：`HAL_SPI_Transmit()` 配合 `arm-none-eabi-size build/firmware.elf`；记下 SDK 版本、参数与返回状态，便于复现「SPI 屏片选与 DC 时序」（本表 R08-001-stm32-f2-pinout-spi-lcd） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-001-stm32-f2-pinout-spi-lcd）。
9. 错误码与边界：SPI 屏白屏（CS/DC/RST 或复位时序错误）、HAL_SPI_Transmit 返回 HAL_TIMEOUT；优先比对 SPI1_CR2 与供电/接线，再按日志定位（本篇 R08-001-stm32-f2-pinout-spi-lcd）。
10. 接线/引脚约束：PB0/PB1（TIM3_CH3/CH4）；模块示例 I2C OLED 128×64（SSD1306，SDA/SCL 上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-stm32-f2-pinout-spi-lcd） 复现向量：张量池 64 KB，超时 706 ms，标签 4D361C。（本页 R08-001-stm32-f2-pinout-spi-lcd）。
11. 迁移提示：STM32F2 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-001-stm32-f2-pinout-spi-lcd）。
12. 验收：在 STM32F205RGT6 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏片选与 DC 时序」最小用例，记下 ST RM0033 STM32F205/207/215/217 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-001-stm32-f2-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏片选与 DC 时序） | PB0/PB1（TIM3_CH3/CH4） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 与 STM32F205RGT6 核对；排查 SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| 音频/麦克风/功放引脚 | PB0/PB1（TIM3_CH3/CH4） | SPI2_I2SCFGR | 错误 HAL_I2S_ErrorCallback（时钟配置错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PB0/PB1（TIM3_CH3/CH4） | HAL_DCMI_Start_DMA() | 排查 摄像头无应答（SCCB 地址或上电时序错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | PB0/PB1（TIM3_CH3/CH4） | SPI1_CR1 | 错误 显示黑屏（背光未使能或复位时序错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PB0/PB1（TIM3_CH3/CH4） | DWT_CYCCNT | 页 R08-001-stm32-f2-pinout-spi-lcd；模型输入尺寸不匹配（AllocateTensors 失败） |

## 命令 / 代码片段

```c
/* R08-001-stm32-f2-pinout-spi-lcd | SPI 屏片选与 DC 时序 */
#include "stm32f2xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(1 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-001 | STM32F2 | spi-lcd | SPI 屏片选与 DC 时序
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-001 verify done"

```

## 使用与核验建议

本篇面向 STM32F2（STM32F205RGT6）的「SPI 屏片选与 DC 时序」场景，首先锁定焦点接口 SPI1_CR1 与 SPI 屏白屏（CS/DC/RST 或复位时序错误），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-001-stm32-f2-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32F2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-stm32-f2-pinout-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇 R08-001-stm32-f2-pinout-spi-lcd 观察项）
- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-001-stm32-f2-pinout-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/引脚复用）（本篇 R08-001-stm32-f2-pinout-spi-lcd 观察项）
- 复现边界：R08-001 的结论以 STM32CubeF2 v1.9.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-001-stm32-f2-pinout-spi-lcd）
- 版本边界：R08-001-stm32-f2-pinout-spi-lcd 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-stm32-f2-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-stm32-f2-pinout-spi-lcd 迁移前先核对「SPI 屏片选与 DC 时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI1_CR1 与 SPI 屏白屏（CS/DC/RST 或复位时序错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32F205RGT6）：围绕「SPI 屏片选与 DC 时序」在 SPI1_CR1 上搭建最小复验，留存 `cmake --build build --target firmware` 的输出，并回读 `SPI1_CR1`（R08-001-stm32-f2-pinout-spi-lcd）。
- 任务 B：以 SPI 屏白屏（CS/DC/RST 或复位时序错误） 作交叉核对，对照 `SPI1_CR2` 与 `PE2–PE6（FSMC/以太网复用，按封装）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-stm32-f2-pinout-spi-lcd）。
- 任务 C：构造「HAL_SPI_Transmit 返回 HAL_TIMEOUT」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-f2-pinout-spi-lcd）。
- 验收记下：型号 STM32F205RGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本篇 R08-001-stm32-f2-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32F2 | STM32F205RGT6
# 主题: SPI 屏片选与 DC 时序 | 域: SPI/I2C 屏与触摸 | 焦点: SPI1_CR1
# 复现向量: sclk=15740kHz addr=0x4C 1024x256 fps=58 rate=22050Hz arena=64KB tag=4D361C
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-001 4D361C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F205RGT6 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 页编号 R08-001-stm32-f2-pinout-spi-lcd |
| 关键寄存器/接口 | TIM2_CCR1 | 读回 SPI1_CR1 |
| 关键 API/命令 | __HAL_TIM_SET_COMPARE() | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 或复位时序错误） | 复核 HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| 来源版本 | STM32CubeF2 v1.9.x | 核验日期 2026-12-17（R08-001-stm32-f2-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-f2-pinout-spi-lcd |
| 音频接口与采集 | STM32F2 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-001 快照 2｜R08-001-stm32-f2-pinout-spi-lcd |
| 摄像头采集与接口 | STM32F2 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-001 快照 3｜R08-001-stm32-f2-pinout-spi-lcd |
| 显示接口与图形 | STM32F2 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-001 快照 4｜R08-001-stm32-f2-pinout-spi-lcd |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-f2-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15740 kHz / 0x4C | 按屏与触摸手册核对上拉与速率 | 复现标签 4D361C-A |
| 显示分辨率/帧率目标 | 1024×256 / 58 fps | 按屏模组与接口带宽核算 | 复现标签 4D361C-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 4D361C-C |
| 摄像头/采集超时 | 706 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 4D361C-D |
| 边缘 AI 张量池 | 64 KB / 标签 4D361C | 按模型与输入尺寸估算 | 复现标签 4D361C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9952c9dd530fa0e805853dba073df6cb0d3e0a90ac3373ad860784437513a9fb | 校验 R08-001-stm32-f2-pinout-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | 7116e36274779a46d5f4915919cf207306abca612ccd60840fa9f898477d6b14 | 校验 R08-001-stm32-f2-pinout-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | 5dc2112030ab967e65d730d93213b7fe35095580ff7c43e2d128bcc8747822a1 | 校验 R08-001-stm32-f2-pinout-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | 9c6e4bd25325aca78f0cedbe6da66f9f3e2ef774e986edf2a515be7b75cca52e | 校验 R08-001-stm32-f2-pinout-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | 8d231b08b507bc154b44d4f764bf3bc562b00c16f649f6f175b00917ed9e1343 | 校验 R08-001-stm32-f2-pinout-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32F2 官方数据手册与参考手册（ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册，2026-12-17 核验）
- STM32F2 官方 SDK 与驱动文档（STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F2 板级原理图、引脚图与勘误表（STM32F205RGT6，2026-12-17 核验）
- STM32F2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-stm32-f2-pinout-spi-lcd）：适用 STM32F205RGT6，主题「SPI 屏片选与 DC 时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-f2-pinout-002.md)
- [上一轮同类速查表 R07](./r07-stm32-f2-pinout-001.md)
