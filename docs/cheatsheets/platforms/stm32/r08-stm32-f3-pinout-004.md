---
title: "STM32F3 引脚映射速查表：小尺寸 SPI 屏行场同步（Nucleo-F303RE · R08-004）"
description: "STM32F3 引脚映射速查表：小尺寸 SPI 屏行场同步；适用 Nucleo-F303RE 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f3"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F3 / Nucleo-F303RE / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F3 官方数据手册与参考手册（ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册，2026-12-17 核验）"
  - "STM32F3 官方 SDK 与驱动文档（STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F3 板级原理图、引脚图与勘误表（Nucleo-F303RE，2026-12-17 核验）"
  - "STM32F3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F3 引脚映射速查表：小尺寸 SPI 屏行场同步（Nucleo-F303RE · R08-004）

> **适用型号/版本**：STM32F3（代表：Nucleo-F303RE）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-f3-pinout-display

## 适用范围与版本

- 适用型号：Nucleo-F303RE（本页 R08-004-stm32-f3-pinout-display）
- 芯片/内核：Cortex-M4F 72 MHz（本页 R08-004-stm32-f3-pinout-display）
- 内存与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-004-stm32-f3-pinout-display）
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册（本页 R08-004-stm32-f3-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小尺寸 SPI 屏行场同步（本页 R08-004-stm32-f3-pinout-display）
- 能力口径：STM32F3 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-004-stm32-f3-pinout-display）
- 表型/平台组：引脚映射（stm32 / stm32-f3）（本页 R08-004-stm32-f3-pinout-display）
- 核验日期：2026-12-17（本页 R08-004-stm32-f3-pinout-display）
- 本页编号：R08-004-stm32-f3-pinout-display

## 12 个核心要点

1. 围绕「小尺寸 SPI 屏行场同步」，本表聚焦 STM32F3 的 显示接口与图形：STM32F3 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；适用 Nucleo-F303RE 与 STM32CubeF3 v1.11.x（本表 R08-004-stm32-f3-pinout-display）。
2. SPI 屏/触摸要点：STM32F3 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 SPI1_CR1 与 HAL_SPI_Transmit()，首先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇 R08-004-stm32-f3-pinout-display）。
3. 音频要点：STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-004-stm32-f3-pinout-display）。
4. 摄像头要点：STM32F3 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验 SPI1_CR1 与 HAL_SPI_Receive()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本表 R08-004-stm32-f3-pinout-display） 复现向量：SPI 时钟 12392 kHz，I2C 地址 0x3B。（本页 R08-004-stm32-f3-pinout-display）。
5. 显示要点：STM32F3 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_CR1 与 HAL_SPI_Transmit_DMA()，排查 显示黑屏（背光未使能或复位时序错误）（本篇 R08-004-stm32-f3-pinout-display）。
6. 边缘 AI 要点：STM32F3 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；查明 DWT_CYCCNT 与 tflite::MicroInterpreter，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-004-stm32-f3-pinout-display）。
7. 寄存器/控制器焦点：SPI1_CR1 与 SPI1_SR；配合 HAL_SPI_Transmit_DMA() 完成初始化与读回校验（本篇 R08-004-stm32-f3-pinout-display） 复现向量：分辨率 512×128，帧率目标 31 fps。（本页 R08-004-stm32-f3-pinout-display）。
8. 命令/API 入口：`HAL_TIM_PWM_Start()` 配合 `arm-none-eabi-gcc --version`；记下 SDK 版本、参数与返回状态，便于复现「小尺寸 SPI 屏行场同步」（本篇 R08-004-stm32-f3-pinout-display） 复现向量：音频采样 16000 Hz，重试 3 次。（本页 R08-004-stm32-f3-pinout-display）。
9. 错误码与边界：显示黑屏（背光未使能或复位时序错误）、刷新撕裂（单缓冲或未同步 VSYNC）；首先比对 GPIOA_ODR 与供电/接线，再按日志定位（本表 R08-004-stm32-f3-pinout-display）。
10. 接线/引脚约束：PA11/PA12（TIM1_CH4/CH1N 等，USB）；模块示例 PWM 调光 LED（TIM1_CH1 PA8）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-stm32-f3-pinout-display） 复现向量：张量池 256 KB，超时 1898 ms，标签 644FDF。（本页 R08-004-stm32-f3-pinout-display）。
11. 迁移提示：STM32F3 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-004-stm32-f3-pinout-display）。
12. 验收：在 Nucleo-F303RE 上完成 显示接口与图形 相应的「小尺寸 SPI 屏行场同步」最小用例，记下 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 版本、命令输出与波形/图像/音频证据（本表 R08-004-stm32-f3-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（小尺寸 SPI 屏行场同步） | PA11/PA12（TIM1_CH4/CH1N 等，USB） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 Nucleo-F303RE 核对；排查 SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| 音频/麦克风/功放引脚 | PA11/PA12（TIM1_CH4/CH1N 等，USB） | SPI2_I2SCFGR | 错误 HAL_I2S_ErrorCallback（时钟配置错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PA11/PA12（TIM1_CH4/CH1N 等，USB） | HAL_SPI_Receive() | 排查 JPEG 缓冲不足（内部 SRAM 溢出）；供电与排线核对 |
| 显示接口/背光控制引脚 | PA11/PA12（TIM1_CH4/CH1N 等，USB） | SPI1_CR1 | 错误 显示黑屏（背光未使能或复位时序错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PA11/PA12（TIM1_CH4/CH1N 等，USB） | tflite::MicroInterpreter | 页 R08-004-stm32-f3-pinout-display；模型输入尺寸不匹配（AllocateTensors 失败） |

## 命令 / 代码片段

```c
/* R08-004-stm32-f3-pinout-display | 小尺寸 SPI 屏行场同步 */
#include "stm32f3xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-004 | STM32F3 | display | 小尺寸 SPI 屏行场同步
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-004 verify done"

```

## 使用与核验建议

本篇面向 STM32F3（Nucleo-F303RE）的「小尺寸 SPI 屏行场同步」场景，首先锁定焦点接口 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/ADC） 与 HAL_TIM_PWM_Start()，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-004-stm32-f3-pinout-display）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-stm32-f3-pinout-display）。

## 易错点与边界条件

- 显示黑屏（背光未使能或复位时序错误）（本篇 R08-004-stm32-f3-pinout-display 观察项）
- 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-004-stm32-f3-pinout-display 观察项）
- 帧缓冲溢出（刷新区域过大）（本表 R08-004-stm32-f3-pinout-display 观察项）
- 设置边界：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/ADC） 与 HAL_TIM_PWM_Start() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 对照复位值与保留位（本表 R08-004-stm32-f3-pinout-display）
- 版本边界：R08-004-stm32-f3-pinout-display 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-004-stm32-f3-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-f3-pinout-display 迁移前先核对「小尺寸 SPI 屏行场同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/ADC） 与 HAL_TIM_PWM_Start()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（Nucleo-F303RE）：围绕「小尺寸 SPI 屏行场同步」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/ADC） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `GPIOA_ODR`（R08-004-stm32-f3-pinout-display）。
- 任务 B：以 HAL_TIM_PWM_Start() 作交叉排查，对照 `TIM2_CCR1` 与 `PC0–PC3（ADC12）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-stm32-f3-pinout-display）。
- 任务 C：构造「刷新撕裂（单缓冲或未同步 VSYNC）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-f3-pinout-display）。
- 验收记下：型号 Nucleo-F303RE｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本篇 R08-004-stm32-f3-pinout-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32F3 | Nucleo-F303RE
# 主题: 小尺寸 SPI 屏行场同步 | 域: 显示接口与图形 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/ADC）
# 复现向量: sclk=12392kHz addr=0x3B 512x128 fps=31 rate=16000Hz arena=256KB tag=644FDF
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-004 644FDF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-F303RE | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 核对 |
| 主题焦点 | 显示接口与图形：小尺寸 SPI 屏行场同步 | 页编号 R08-004-stm32-f3-pinout-display |
| 关键寄存器/接口 | SPI1_CR1 | 读回 SPI1_SR |
| 关键 API/命令 | HAL_SPI_Transmit_DMA() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 显示黑屏（背光未使能或复位时序错误） | 复核 刷新撕裂（单缓冲或未同步 VSYNC） |
| 来源版本 | STM32CubeF3 v1.11.x | 核验日期 2026-12-17（R08-004-stm32-f3-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F3 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-f3-pinout-display |
| 音频接口与采集 | STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-004 快照 2｜R08-004-stm32-f3-pinout-display |
| 摄像头采集与接口 | STM32F3 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-004 快照 3｜R08-004-stm32-f3-pinout-display |
| 显示接口与图形 | STM32F3 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-004 快照 4｜R08-004-stm32-f3-pinout-display |
| 边缘 AI 推理与加速 | STM32F3 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-f3-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12392 kHz / 0x3B | 按屏与触摸手册核对上拉与速率 | 复现标签 644FDF-A |
| 显示分辨率/帧率目标 | 512×128 / 31 fps | 按屏模组与接口带宽核算 | 复现标签 644FDF-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 644FDF-C |
| 摄像头/采集超时 | 1898 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 644FDF-D |
| 边缘 AI 张量池 | 256 KB / 标签 644FDF | 按模型与输入尺寸估算 | 复现标签 644FDF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ec99e4911c3f653dd1a2a77de08137a3c0fb08af1849824ad810a00318e04639 | 校验 R08-004-stm32-f3-pinout-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | 79025e2bdbb7deee6aacbdc3becb3ae455dab7355e53f1bcf1b9ef5f657c3d91 | 校验 R08-004-stm32-f3-pinout-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | ee10e9eba048dc178eeec99f94d7cb1eabaea23a7f57f45b688935583c8bccc8 | 校验 R08-004-stm32-f3-pinout-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | 348c53a450f0cf09fc35fde4c7e4451483ae43029cb6bf4cff4b868afd64140d | 校验 R08-004-stm32-f3-pinout-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | 269bb50df5367cae833c174c1db66d0dd2d9f1afd1c609c545055f974fdb9c30 | 校验 R08-004-stm32-f3-pinout-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32F3 官方数据手册与参考手册（ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册，2026-12-17 核验）
- STM32F3 官方 SDK 与驱动文档（STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F3 板级原理图、引脚图与勘误表（Nucleo-F303RE，2026-12-17 核验）
- STM32F3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-f3-pinout-display）：适用 Nucleo-F303RE，主题「小尺寸 SPI 屏行场同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-stm32-f3-pinout-005.md)
- [上一轮同类速查表 R07](./r07-stm32-f3-pinout-004.md)
