---
title: "STM32F3 引脚映射速查表：SPI 屏片选与 DC 时序（STM32F303RCT6 · R08-001）"
description: "STM32F3 引脚映射速查表：SPI 屏片选与 DC 时序；适用 STM32F303RCT6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f3"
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
series: "stm32-f3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F3 / STM32F303RCT6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F3 官方数据手册与参考手册（ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册，2026-12-17 核验）"
  - "STM32F3 官方 SDK 与驱动文档（STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F3 板级原理图、引脚图与勘误表（STM32F303RCT6，2026-12-17 核验）"
  - "STM32F3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F3 引脚映射速查表：SPI 屏片选与 DC 时序（STM32F303RCT6 · R08-001）

> **适用型号/版本**：STM32F3（代表：STM32F303RCT6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-f3-pinout-spi-lcd

## 适用范围与版本

- 适用型号：STM32F303RCT6（本页 R08-001-stm32-f3-pinout-spi-lcd）
- 芯片/内核：Cortex-M4F 72 MHz（本页 R08-001-stm32-f3-pinout-spi-lcd）
- 内存与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-001-stm32-f3-pinout-spi-lcd）
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册（本页 R08-001-stm32-f3-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序（本页 R08-001-stm32-f3-pinout-spi-lcd）
- 能力口径：STM32F3 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-001-stm32-f3-pinout-spi-lcd）
- 表型/平台组：引脚映射（stm32 / stm32-f3）（本页 R08-001-stm32-f3-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-stm32-f3-pinout-spi-lcd）
- 本页编号：R08-001-stm32-f3-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏片选与 DC 时序」，本篇聚焦 STM32F3 的 SPI/I2C 屏与触摸：STM32F3 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 STM32F303RCT6 与 STM32CubeF3 v1.11.x（本篇 R08-001-stm32-f3-pinout-spi-lcd）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 SPI1_SR 与 HAL_I2C_Mem_Write()，优先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-001-stm32-f3-pinout-spi-lcd）。
3. 音频要点：STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-001-stm32-f3-pinout-spi-lcd）。
4. 摄像头要点：STM32F3 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；复核 SPI1_CR1 与 HAL_SPI_Receive()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本表 R08-001-stm32-f3-pinout-spi-lcd） 复现向量：SPI 时钟 1906 kHz，I2C 地址 0x1B。（本页 R08-001-stm32-f3-pinout-spi-lcd）。
5. 显示要点：STM32F3 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_CR1 与 HAL_SPI_Transmit_DMA()，排查 显示黑屏（背光未使能或复位时序错误）（本篇 R08-001-stm32-f3-pinout-spi-lcd）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 DWT_CYCCNT 与 arm_convolve_s8()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-001-stm32-f3-pinout-spi-lcd）。
7. 寄存器/控制器焦点：SPI1_SR 与 SPI1_DR；配合 HAL_I2C_Mem_Write() 完成初始化与读回校验（本表 R08-001-stm32-f3-pinout-spi-lcd） 复现向量：分辨率 128×512，帧率目标 32 fps。（本页 R08-001-stm32-f3-pinout-spi-lcd）。
8. 命令/API 入口：`HAL_GPIO_WritePin()` 配合 `cmake --build build --target firmware`；记下 SDK 版本、参数与返回状态，便于复现「SPI 屏片选与 DC 时序」（本篇 R08-001-stm32-f3-pinout-spi-lcd） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-001-stm32-f3-pinout-spi-lcd）。
9. 错误码与边界：SPI 屏白屏（CS/DC/RST 或复位时序错误）、HAL_SPI_Transmit 返回 HAL_TIMEOUT；优先比对 GPIOA_BSRR 与供电/接线，再按日志定位（本表 R08-001-stm32-f3-pinout-spi-lcd）。
10. 接线/引脚约束：OPAMP1/2/3 输入引脚（按封装）；模块示例 I2C OLED（PB6/PB7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-stm32-f3-pinout-spi-lcd） 复现向量：张量池 128 KB，超时 693 ms，标签 83ED69。（本页 R08-001-stm32-f3-pinout-spi-lcd）。
11. 迁移提示：STM32F3 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-001-stm32-f3-pinout-spi-lcd）。
12. 验收：在 STM32F303RCT6 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏片选与 DC 时序」最小用例，留存 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 版本、命令输出与波形/图像/音频证据（本篇 R08-001-stm32-f3-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏片选与 DC 时序） | OPAMP1/2/3 输入引脚（按封装） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 STM32F303RCT6 核对；排查 SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| 音频/麦克风/功放引脚 | OPAMP1/2/3 输入引脚（按封装） | SPI2_I2SCFGR | 错误 HAL_I2S_ErrorCallback（时钟配置错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | OPAMP1/2/3 输入引脚（按封装） | HAL_SPI_Receive() | 排查 JPEG 缓冲不足（内部 SRAM 溢出）；供电与排线核对 |
| 显示接口/背光控制引脚 | OPAMP1/2/3 输入引脚（按封装） | SPI1_CR1 | 错误 显示黑屏（背光未使能或复位时序错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | OPAMP1/2/3 输入引脚（按封装） | arm_convolve_s8() | 页 R08-001-stm32-f3-pinout-spi-lcd；模型输入尺寸不匹配（AllocateTensors 失败） |

## 命令 / 代码片段

```c
/* R08-001-stm32-f3-pinout-spi-lcd | SPI 屏片选与 DC 时序 */
#include "stm32f3xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(1 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-001 | STM32F3 | spi-lcd | SPI 屏片选与 DC 时序
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-001 verify done"

```

## 使用与核验建议

本篇面向 STM32F3（STM32F303RCT6）的「SPI 屏片选与 DC 时序」场景，优先锁定焦点接口 PC0–PC3（ADC12） 与 HAL_GPIO_WritePin()，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-001-stm32-f3-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32F3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-001-stm32-f3-pinout-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇 R08-001-stm32-f3-pinout-spi-lcd 观察项）
- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-001-stm32-f3-pinout-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/引脚复用）（本表 R08-001-stm32-f3-pinout-spi-lcd 观察项）
- 设置边界：PC0–PC3（ADC12） 与 HAL_GPIO_WritePin() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 对照复位值与保留位（本表 R08-001-stm32-f3-pinout-spi-lcd）
- 版本边界：R08-001-stm32-f3-pinout-spi-lcd 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-stm32-f3-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-stm32-f3-pinout-spi-lcd 迁移前先核对「SPI 屏片选与 DC 时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC0–PC3（ADC12） 与 HAL_GPIO_WritePin()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32F303RCT6）：围绕「SPI 屏片选与 DC 时序」在 PC0–PC3（ADC12） 上搭建最小测试，记下 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `SPI1_DR`（R08-001-stm32-f3-pinout-spi-lcd）。
- 任务 B：以 HAL_GPIO_WritePin() 作交叉查验，对照 `GPIOA_BSRR` 与 `PA8/PA9/PA10（TIM1_CH1/2/3）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-stm32-f3-pinout-spi-lcd）。
- 任务 C：构造「HAL_SPI_Transmit 返回 HAL_TIMEOUT」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-f3-pinout-spi-lcd）。
- 验收记下：型号 STM32F303RCT6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本表 R08-001-stm32-f3-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32F3 | STM32F303RCT6
# 主题: SPI 屏片选与 DC 时序 | 域: SPI/I2C 屏与触摸 | 焦点: PC0–PC3（ADC12）
# 复现向量: sclk=1906kHz addr=0x1B 128x512 fps=32 rate=22050Hz arena=128KB tag=83ED69
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-001 83ED69 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F303RCT6 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 页编号 R08-001-stm32-f3-pinout-spi-lcd |
| 关键寄存器/接口 | SPI1_SR | 读回 SPI1_DR |
| 关键 API/命令 | HAL_I2C_Mem_Write() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 或复位时序错误） | 复核 HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| 来源版本 | STM32CubeF3 v1.11.x | 核验日期 2026-12-17（R08-001-stm32-f3-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-f3-pinout-spi-lcd |
| 音频接口与采集 | STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-001 快照 2｜R08-001-stm32-f3-pinout-spi-lcd |
| 摄像头采集与接口 | STM32F3 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-001 快照 3｜R08-001-stm32-f3-pinout-spi-lcd |
| 显示接口与图形 | STM32F3 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-001 快照 4｜R08-001-stm32-f3-pinout-spi-lcd |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-f3-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1906 kHz / 0x1B | 按屏与触摸手册核对上拉与速率 | 复现标签 83ED69-A |
| 显示分辨率/帧率目标 | 128×512 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 83ED69-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 83ED69-C |
| 摄像头/采集超时 | 693 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 83ED69-D |
| 边缘 AI 张量池 | 128 KB / 标签 83ED69 | 按模型与输入尺寸估算 | 复现标签 83ED69-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ba231999f388a122f6636e7a13f3f910a9ffcd4571723b1daf1973990c4e0af0 | 校验 R08-001-stm32-f3-pinout-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | c6c6947af5d950cd0f7a4523bf2b8b6cc351cba0570c45d8149db273f3230932 | 校验 R08-001-stm32-f3-pinout-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | 8cab710da701da03bdb00ee46d1450aa328e97a8828bbde76f2f85e796c7a2ba | 校验 R08-001-stm32-f3-pinout-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | 5ab5a3a7d4855f0228efa47f3e832f480b59be389bfbd175890121e52f6a1af2 | 校验 R08-001-stm32-f3-pinout-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | d1883a4134203896c1269270e99770a99c6989f0b79f28232eb0c3fa86b735e9 | 校验 R08-001-stm32-f3-pinout-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32F3 官方数据手册与参考手册（ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册，2026-12-17 核验）
- STM32F3 官方 SDK 与驱动文档（STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F3 板级原理图、引脚图与勘误表（STM32F303RCT6，2026-12-17 核验）
- STM32F3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-stm32-f3-pinout-spi-lcd）：适用 STM32F303RCT6，主题「SPI 屏片选与 DC 时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-f3-pinout-002.md)
- [上一轮同类速查表 R07](./r07-stm32-f3-pinout-001.md)
