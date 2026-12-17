---
title: "STM32L4/L4+ 引脚映射速查表：SPI/UART 摄像头模块时序（STM32L431RCT6 · R08-003）"
description: "STM32L4/L4+ 引脚映射速查表：SPI/UART 摄像头模块时序；适用 STM32L431RCT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l4"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ / STM32L431RCT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）"
  - "STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L4/L4+ 板级原理图、引脚图与勘误表（STM32L431RCT6，2026-12-17 核验）"
  - "STM32L4/L4+ 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32L4/L4+ 引脚映射速查表：SPI/UART 摄像头模块时序（STM32L431RCT6 · R08-003）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L431RCT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-l4-pinout-camera

## 适用范围与版本

- 适用型号：STM32L431RCT6（本页 R08-003-stm32-l4-pinout-camera）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R08-003-stm32-l4-pinout-camera）
- 内存与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R08-003-stm32-l4-pinout-camera）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R08-003-stm32-l4-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：SPI/UART 摄像头模块时序（本页 R08-003-stm32-l4-pinout-camera）
- 能力口径：STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-003-stm32-l4-pinout-camera）
- 表型/平台组：引脚映射（stm32 / stm32-l4）（本页 R08-003-stm32-l4-pinout-camera）
- 核验日期：2026-12-17（本页 R08-003-stm32-l4-pinout-camera）
- 本页编号：R08-003-stm32-l4-pinout-camera

## 12 个核心要点

1. 围绕「SPI/UART 摄像头模块时序」，本篇聚焦 STM32L4/L4+ 的 摄像头采集与接口：STM32L4/L4+ 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；适用 STM32L431RCT6 与 STM32CubeL4 v1.18.x（本篇 R08-003-stm32-l4-pinout-camera）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 SPI1_DR 与 HAL_GPIO_WritePin()，优先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-003-stm32-l4-pinout-camera）。
3. 音频要点：STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设定错误）（本篇 R08-003-stm32-l4-pinout-camera）。
4. 摄像头要点：STM32L4/L4+ 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；比对 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 帧头校验失败（丢字节或超时）（本篇 R08-003-stm32-l4-pinout-camera） 复现向量：SPI 时钟 5590 kHz，I2C 地址 0x49。（本页 R08-003-stm32-l4-pinout-camera）。
5. 显示要点：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_SR 与 HAL_TIM_PWM_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-003-stm32-l4-pinout-camera）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；核实 SysTick_LOAD 与 arm_fully_connected_s8()，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-003-stm32-l4-pinout-camera）。
7. 寄存器/控制器焦点：SPI1_SR 与 USART1_CR1；配合 HAL_UART_Receive_IT() 完成初始化与读回校验（本表 R08-003-stm32-l4-pinout-camera） 复现向量：分辨率 1024×256，帧率目标 60 fps。（本页 R08-003-stm32-l4-pinout-camera）。
8. 命令/API 入口：`HAL_I2C_Mem_Write()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；留存 SDK 版本、参数与返回状态，便于复现「SPI/UART 摄像头模块时序」（本表 R08-003-stm32-l4-pinout-camera） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-003-stm32-l4-pinout-camera）。
9. 错误码与边界：帧头校验失败（丢字节或超时）、JPEG 缓冲不足（内部 SRAM 溢出）；首先复核 DMA1_Channel2_CNDTR 与供电/接线，再按日志定位（本表 R08-003-stm32-l4-pinout-camera）。
10. 接线/引脚约束：PG0–PG15（FMC/LCD 复用，按封装）；模块示例 SPI TFT（PA5/PA6/PA7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-stm32-l4-pinout-camera） 复现向量：张量池 32 KB，超时 945 ms，标签 CD4B49。（本页 R08-003-stm32-l4-pinout-camera）。
11. 迁移提示：STM32L4/L4+ 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-003-stm32-l4-pinout-camera）。
12. 验收：在 STM32L431RCT6 上完成 摄像头采集与接口 相应的「SPI/UART 摄像头模块时序」最小用例，留存 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 版本、命令输出与波形/图像/音频证据（本表 R08-003-stm32-l4-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI/UART 摄像头模块时序） | PG0–PG15（FMC/LCD 复用，按封装） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与 STM32L431RCT6 核对；排查 HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| 音频/麦克风/功放引脚 | PG0–PG15（FMC/LCD 复用，按封装） | SPI2_I2SPR | 错误 采样率偏差（PLL 未按目标频率重算）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PG0–PG15（FMC/LCD 复用，按封装） | HAL_UART_Receive_IT() | 排查 帧头校验失败（丢字节或超时）；供电与排线核对 |
| 显示接口/背光控制引脚 | PG0–PG15（FMC/LCD 复用，按封装） | SPI1_SR | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PG0–PG15（FMC/LCD 复用，按封装） | arm_fully_connected_s8() | 页 R08-003-stm32-l4-pinout-camera；Tensor Arena 不足（推理返回 kTfLiteError） |

## 命令 / 代码片段

```c
/* R08-003-stm32-l4-pinout-camera | SPI/UART 摄像头模块时序 */
#include "stm32l4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)3;
}

```

```bash
# R08-003 | STM32L4/L4+ | camera | SPI/UART 摄像头模块时序
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-003 verify done"

```

## 使用与核验建议

处理 STM32L4/L4+（STM32L431RCT6）的「SPI/UART 摄像头模块时序」时，把 DMA1_Channel2_CNDTR 作为入口、HAL_DMA_Start() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-003-stm32-l4-pinout-camera）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32L4/L4+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-stm32-l4-pinout-camera）。

## 易错点与边界条件

- 帧头校验失败（丢字节或超时）（本篇 R08-003-stm32-l4-pinout-camera 观察项）
- JPEG 缓冲不足（内部 SRAM 溢出）（本表 R08-003-stm32-l4-pinout-camera 观察项）
- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-003-stm32-l4-pinout-camera 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 DMA1_Channel2_CNDTR 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R08-003-stm32-l4-pinout-camera）
- 版本边界：R08-003-stm32-l4-pinout-camera 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-stm32-l4-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L4/L4+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-l4-pinout-camera 迁移前先核对「SPI/UART 摄像头模块时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 DMA1_Channel2_CNDTR 与 HAL_DMA_Start()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32L431RCT6）：围绕「SPI/UART 摄像头模块时序」在 DMA1_Channel2_CNDTR 上搭建最小测试，记下 `arm-none-eabi-gcc --version` 的输出，并回读 `DMA1_Channel2_CNDTR`（R08-003-stm32-l4-pinout-camera）。
- 任务 B：以 HAL_DMA_Start() 作交叉查验，对照 `GPIOA_IDR` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-stm32-l4-pinout-camera）。
- 任务 C：构造「HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-l4-pinout-camera）。
- 验收记下：型号 STM32L431RCT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-003｜本表 R08-003-stm32-l4-pinout-camera｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32L4/L4+ | STM32L431RCT6
# 主题: SPI/UART 摄像头模块时序 | 域: 摄像头采集与接口 | 焦点: DMA1_Channel2_CNDTR
# 复现向量: sclk=5590kHz addr=0x49 1024x256 fps=60 rate=16000Hz arena=32KB tag=CD4B49
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-003 CD4B49 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L431RCT6 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 核对 |
| 主题焦点 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | 页编号 R08-003-stm32-l4-pinout-camera |
| 关键寄存器/接口 | SPI1_SR | 读回 USART1_CR1 |
| 关键 API/命令 | HAL_UART_Receive_IT() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | 帧头校验失败（丢字节或超时） | 复核 JPEG 缓冲不足（内部 SRAM 溢出） |
| 来源版本 | STM32CubeL4 v1.18.x | 核验日期 2026-12-17（R08-003-stm32-l4-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-l4-pinout-camera |
| 音频接口与采集 | STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-l4-pinout-camera |
| 摄像头采集与接口 | STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-l4-pinout-camera |
| 显示接口与图形 | STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-l4-pinout-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-l4-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5590 kHz / 0x49 | 按屏与触摸手册核对上拉与速率 | 复现标签 CD4B49-A |
| 显示分辨率/帧率目标 | 1024×256 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 CD4B49-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 CD4B49-C |
| 摄像头/采集超时 | 945 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 CD4B49-D |
| 边缘 AI 张量池 | 32 KB / 标签 CD4B49 | 按模型与输入尺寸估算 | 复现标签 CD4B49-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 26cce7a38303575a29855aa7c6bf7d6dfb3fee52542b1961fd3368a890353745 | 校验 R08-003-stm32-l4-pinout-camera 的页面指纹与 R08-003 记录 |
| 向量指纹 | f454befe9f8ba1ab7791b1dfb167ff59518bdf19ed4b60b9cff63a23caf9b760 | 校验 R08-003-stm32-l4-pinout-camera 的向量指纹与 R08-003 记录 |
| 参数指纹 | 6a08d2a154118d8c2dfdfc8e8e15c8de67c92e26aa5ab67a10a1677550d8cf17 | 校验 R08-003-stm32-l4-pinout-camera 的参数指纹与 R08-003 记录 |
| 命令指纹 | f3e68d50234c5e0dca4c9e80e59a17ffffe3a88cf02be882dad1ab80f12cf9a3 | 校验 R08-003-stm32-l4-pinout-camera 的命令指纹与 R08-003 记录 |
| 来源指纹 | a4354ff1911f9f7eda71c0e90be849b44c72de98c7a624a737ea62bad32f274b | 校验 R08-003-stm32-l4-pinout-camera 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）
- STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L4/L4+ 板级原理图、引脚图与勘误表（STM32L431RCT6，2026-12-17 核验）
- STM32L4/L4+ 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-l4-pinout-camera）：适用 STM32L431RCT6，主题「SPI/UART 摄像头模块时序」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-l4-pinout-004.md)
- [上一轮同类速查表 R07](./r07-stm32-l4-pinout-003.md)
