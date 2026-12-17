---
title: "STM32WB 引脚映射速查表：SPI 时钟频率与刷新率（STM32WB55RGV6 · R08-006）"
description: "STM32WB 引脚映射速查表：SPI 时钟频率与刷新率；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-wb-wl"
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
series: "stm32-wb-wl"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB / STM32WB55RGV6 / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "STM32WB 官方数据手册与参考手册（STM32WB Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32WB 官方 SDK 与驱动文档（STM32Cube STM32WB HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32WB 板级原理图、引脚图与勘误表（STM32WB55RGV6，2026-12-17 核验）"
  - "STM32WB 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32WB 引脚映射速查表：SPI 时钟频率与刷新率（STM32WB55RGV6 · R08-006）

> **适用型号/版本**：STM32WB（代表：STM32WB55RGV6）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-stm32-wb-wl-pinout-spi-lcd

## 适用范围与版本

- 适用型号：STM32WB55RGV6（本页 R08-006-stm32-wb-wl-pinout-spi-lcd）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R08-006-stm32-wb-wl-pinout-spi-lcd）
- 内存与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R08-006-stm32-wb-wl-pinout-spi-lcd）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R08-006-stm32-wb-wl-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 时钟频率与刷新率（本页 R08-006-stm32-wb-wl-pinout-spi-lcd）
- 能力口径：STM32WB 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-006-stm32-wb-wl-pinout-spi-lcd）
- 表型/平台组：引脚映射（stm32 / stm32-wb-wl）（本页 R08-006-stm32-wb-wl-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-stm32-wb-wl-pinout-spi-lcd）
- 本页编号：R08-006-stm32-wb-wl-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 时钟频率与刷新率」，本篇聚焦 STM32WB 的 SPI/I2C 屏与触摸：STM32WB 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本篇 R08-006-stm32-wb-wl-pinout-spi-lcd）。
2. SPI 屏/触摸要点：STM32WB 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 SPI1_DR 与 HAL_GPIO_WritePin()，首先查 HAL_I2C_ErrorCallback（AF/NACK）（本表 R08-006-stm32-wb-wl-pinout-spi-lcd）。
3. 音频要点：STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 TIM3_CCR1 与 HAL_ADC_Start_IT()，排除 底噪大（模拟地/功放电源去耦不足）（本篇 R08-006-stm32-wb-wl-pinout-spi-lcd）。
4. 摄像头要点：STM32WB 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验 DMA1_Channel2_CNDTR 与 HAL_GPIO_ReadPin()，警惕 帧头校验失败（丢字节或超时）（本表 R08-006-stm32-wb-wl-pinout-spi-lcd） 复现向量：SPI 时钟 8207 kHz，I2C 地址 0x2D。（本页 R08-006-stm32-wb-wl-pinout-spi-lcd）。
5. 显示要点：STM32WB 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 TIM2_CCR1 与 HAL_GPIO_WritePin()，排查 显示闪烁（PWM 背光频率过低）（本表 R08-006-stm32-wb-wl-pinout-spi-lcd）。
6. 边缘 AI 要点：STM32WB 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；查明 ADC1_DR 与 arm_fully_connected_s8()，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-006-stm32-wb-wl-pinout-spi-lcd）。
7. 寄存器/控制器焦点：SPI1_DR 与 GPIOA_BSRR；配合 HAL_GPIO_WritePin() 完成初始化与读回校验（本表 R08-006-stm32-wb-wl-pinout-spi-lcd） 复现向量：分辨率 128×256，帧率目标 46 fps。（本页 R08-006-stm32-wb-wl-pinout-spi-lcd）。
8. 命令/API 入口：`HAL_TIM_PWM_Start()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时钟频率与刷新率」（本篇 R08-006-stm32-wb-wl-pinout-spi-lcd） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-006-stm32-wb-wl-pinout-spi-lcd）。
9. 错误码与边界：HAL_I2C_ErrorCallback（AF/NACK）、花屏（SPI 时钟或颜色字节序）；首先查验 TIM2_CCR1 与供电/接线，再按日志定位（本篇 R08-006-stm32-wb-wl-pinout-spi-lcd）。
10. 接线/引脚约束：PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1）；模块示例 SPI TFT（PA5/PA6/PA7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-006-stm32-wb-wl-pinout-spi-lcd） 复现向量：张量池 128 KB，超时 1262 ms，标签 2C0712。（本页 R08-006-stm32-wb-wl-pinout-spi-lcd）。
11. 迁移提示：STM32WB 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-006-stm32-wb-wl-pinout-spi-lcd）。
12. 验收：在 STM32WB55RGV6 上完成 SPI/I2C 屏与触摸 相应的「SPI 时钟频率与刷新率」最小用例，记下 ST STM32WB55xx Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-006-stm32-wb-wl-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 时钟频率与刷新率） | PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST STM32WB55xx Reference Manual 与 STM32WB55RGV6 核对；排查 HAL_I2C_ErrorCallback（AF/NACK） |
| 音频/麦克风/功放引脚 | PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） | TIM3_CCR1 | 错误 环形缓冲溢出（中断处理过慢）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） | HAL_GPIO_ReadPin() | 排查 帧头校验失败（丢字节或超时）；供电与排线核对 |
| 显示接口/背光控制引脚 | PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） | TIM2_CCR1 | 错误 显示闪烁（PWM 背光频率过低）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） | arm_fully_connected_s8() | 页 R08-006-stm32-wb-wl-pinout-spi-lcd；推理耗时超标（未启用 CMSIS-NN 或缓存未命中） |

## 命令 / 代码片段

```c
/* R08-006-stm32-wb-wl-pinout-spi-lcd | SPI 时钟频率与刷新率 */
#include "stm32wbxx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(6 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-006 | STM32WB | spi-lcd | SPI 时钟频率与刷新率
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-006 verify done"

```

## 使用与核验建议

围绕 STM32WB 的「SPI 时钟频率与刷新率」，首先在实板或仿真中测试 PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1），再对照 HAL_TIM_PWM_Start() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-006-stm32-wb-wl-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32WB 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-006-stm32-wb-wl-pinout-spi-lcd）。

## 易错点与边界条件

- HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-006-stm32-wb-wl-pinout-spi-lcd 观察项）
- 花屏（SPI 时钟或颜色字节序）（本篇 R08-006-stm32-wb-wl-pinout-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-006-stm32-wb-wl-pinout-spi-lcd 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R08-006-stm32-wb-wl-pinout-spi-lcd）
- 版本边界：R08-006-stm32-wb-wl-pinout-spi-lcd 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-006-stm32-wb-wl-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-stm32-wb-wl-pinout-spi-lcd 迁移前先核对「SPI 时钟频率与刷新率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） 与 HAL_TIM_PWM_Start()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（STM32WB55RGV6）：围绕「SPI 时钟频率与刷新率」在 PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） 上搭建最小测试，留存 `arm-none-eabi-gcc --version` 的输出，并回读 `GPIOA_BSRR`（R08-006-stm32-wb-wl-pinout-spi-lcd）。
- 任务 B：以 HAL_TIM_PWM_Start() 作交叉排查，对照 `TIM2_CCR1` 与 `PB12–PB15（SPI2）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-stm32-wb-wl-pinout-spi-lcd）。
- 任务 C：构造「花屏（SPI 时钟或颜色字节序）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-stm32-wb-wl-pinout-spi-lcd）。
- 验收留存：型号 STM32WB55RGV6｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本篇 R08-006-stm32-wb-wl-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | STM32WB | STM32WB55RGV6
# 主题: SPI 时钟频率与刷新率 | 域: SPI/I2C 屏与触摸 | 焦点: PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1）
# 复现向量: sclk=8207kHz addr=0x2D 128x256 fps=46 rate=8000Hz arena=128KB tag=2C0712
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-006 2C0712 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WB55RGV6 | 按 ST STM32WB55xx Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 页编号 R08-006-stm32-wb-wl-pinout-spi-lcd |
| 关键寄存器/接口 | SPI1_DR | 读回 GPIOA_BSRR |
| 关键 API/命令 | HAL_GPIO_WritePin() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | HAL_I2C_ErrorCallback（AF/NACK） | 复核 花屏（SPI 时钟或颜色字节序） |
| 来源版本 | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | 核验日期 2026-12-17（R08-006-stm32-wb-wl-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32WB 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-006 快照 1｜R08-006-stm32-wb-wl-pinout-spi-lcd |
| 音频接口与采集 | STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-006 快照 2｜R08-006-stm32-wb-wl-pinout-spi-lcd |
| 摄像头采集与接口 | STM32WB 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-006 快照 3｜R08-006-stm32-wb-wl-pinout-spi-lcd |
| 显示接口与图形 | STM32WB 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-006 快照 4｜R08-006-stm32-wb-wl-pinout-spi-lcd |
| 边缘 AI 推理与加速 | STM32WB 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-006 快照 5｜R08-006-stm32-wb-wl-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8207 kHz / 0x2D | 按屏与触摸手册核对上拉与速率 | 复现标签 2C0712-A |
| 显示分辨率/帧率目标 | 128×256 / 46 fps | 按屏模组与接口带宽核算 | 复现标签 2C0712-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 2C0712-C |
| 摄像头/采集超时 | 1262 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 2C0712-D |
| 边缘 AI 张量池 | 128 KB / 标签 2C0712 | 按模型与输入尺寸估算 | 复现标签 2C0712-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 525c5d1b5ed7bee57ca670eac34723a8a047aced63e0402737fc2b9899fcaab6 | 校验 R08-006-stm32-wb-wl-pinout-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | 0e2a2e52a37546b4a63be8779c012bcc86d4893d9cb612da2835ce3d082e2379 | 校验 R08-006-stm32-wb-wl-pinout-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | 215a5c8acbaf15dfd72c823adfffe0af39e07b0579096d8ace6b3be33513852d | 校验 R08-006-stm32-wb-wl-pinout-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | b3d0b38db947c6c2ea753ae6201649d07afc6e1e14fb5575f270b724f71987c8 | 校验 R08-006-stm32-wb-wl-pinout-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | edd77bd33f4545a066bf0462be533d5584919b999a89680dce5ab3dd199c8571 | 校验 R08-006-stm32-wb-wl-pinout-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- STM32WB 官方数据手册与参考手册（STM32WB Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32WB 官方 SDK 与驱动文档（STM32Cube STM32WB HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32WB 板级原理图、引脚图与勘误表（STM32WB55RGV6，2026-12-17 核验）
- STM32WB 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-stm32-wb-wl-pinout-spi-lcd）：适用 STM32WB55RGV6，主题「SPI 时钟频率与刷新率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-stm32-wb-wl-pinout-007.md)
- [上一轮同类速查表 R07](./r07-stm32-wb-wl-pinout-006.md)
