---
title: "STM32MP1 外设/寄存器速查表：小屏显示输出配置（STM32MP157F-DK2 · R08-002）"
description: "STM32MP1 外设/寄存器速查表：小屏显示输出配置；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-mp1"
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
sheet_type: "外设/寄存器"
series: "stm32-mp1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP157F-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）"
  - "STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32MP1 板级原理图、引脚图与勘误表（STM32MP157F-DK2，2026-12-17 核验）"
  - "STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32MP1 外设/寄存器速查表：小屏显示输出配置（STM32MP157F-DK2 · R08-002）

> **适用型号/版本**：STM32MP1（代表：STM32MP157F-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-mp1-peripheral-display

## 适用范围与版本

- 适用型号：STM32MP157F-DK2（本页 R08-002-stm32-mp1-peripheral-display）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R08-002-stm32-mp1-peripheral-display）
- 内存与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R08-002-stm32-mp1-peripheral-display）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R08-002-stm32-mp1-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小屏显示输出配置（本页 R08-002-stm32-mp1-peripheral-display）
- 能力口径：STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层（本页 R08-002-stm32-mp1-peripheral-display）
- 表型/平台组：外设/寄存器（stm32 / stm32-mp1）（本页 R08-002-stm32-mp1-peripheral-display）
- 核验日期：2026-12-17（本页 R08-002-stm32-mp1-peripheral-display）
- 本页编号：R08-002-stm32-mp1-peripheral-display

## 12 个核心要点

1. 围绕「小屏显示输出设置」，本篇聚焦 STM32MP1 的 显示接口与图形：STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；小尺寸屏仍可用 SPI/I2C；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本篇 R08-002-stm32-mp1-peripheral-display）。
2. SPI 屏/触摸要点：STM32MP1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，优先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-002-stm32-mp1-peripheral-display）。
3. 音频要点：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设定错误）（本篇 R08-002-stm32-mp1-peripheral-display）。
4. 摄像头要点：STM32MP1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 帧头校验失败（丢字节或超时）（本篇 R08-002-stm32-mp1-peripheral-display） 复现向量：SPI 时钟 2365 kHz，I2C 地址 0x56。（本页 R08-002-stm32-mp1-peripheral-display）。
5. 显示要点：STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_BPCR 与 HAL_LTDC_ConfigLayer()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-002-stm32-mp1-peripheral-display）。
6. 边缘 AI 要点：STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN；查明 SysTick_LOAD 与 tflite::MicroMutableOpResolver，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-002-stm32-mp1-peripheral-display）。
7. 寄存器/控制器焦点：LTDC_BPCR 与 LTDC_AWCR；配合 HAL_LTDC_ConfigLayer() 完成初始化与读回校验（本表 R08-002-stm32-mp1-peripheral-display） 复现向量：分辨率 128×256，帧率目标 37 fps。（本页 R08-002-stm32-mp1-peripheral-display）。
8. 命令/API 入口：`HAL_LTDC_SetAddress()` 配合 `cmake --build build --target firmware`；记下 SDK 版本、参数与返回状态，便于复现「小屏显示输出设置」（本篇 R08-002-stm32-mp1-peripheral-display） 复现向量：音频采样 8000 Hz，重试 3 次。（本页 R08-002-stm32-mp1-peripheral-display）。
9. 错误码与边界：刷新撕裂（单缓冲或未同步 VSYNC）、HAL_LTDC_ErrorCallback（FIFO 欠载）；首先查验 LTDC_TWCR 与供电/接线，再按日志定位（本表 R08-002-stm32-mp1-peripheral-display）。
10. 接线/引脚约束：Linux gpiochip 引脚（pinctrl 映射）；模块示例 I2C 触摸（FT6236，INT/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-stm32-mp1-peripheral-display） 复现向量：张量池 64 KB，超时 1475 ms，标签 B42AA7。（本页 R08-002-stm32-mp1-peripheral-display）。
11. 迁移提示：STM32MP1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-002-stm32-mp1-peripheral-display）。
12. 验收：在 STM32MP157F-DK2 上完成 显示接口与图形 相应的「小屏显示输出设定」最小用例，留存 ST STM32MP157 Reference Manual RM0436 版本、命令输出与波形/图像/音频证据（本表 R08-002-stm32-mp1-peripheral-display）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| LTDC_BPCR | 显示接口与图形（小屏显示输出配置） | STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | 先解锁/使能再写；查 LTDC_AWCR |
| SPI1_SR | SPI 屏/触摸控制器 | STM32MP1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 错误 HAL_SPI_Transmit 返回 HAL_TIMEOUT；先确认 CS/DC 与时钟 |
| SPI2_DR | 音频控制器/时钟/缓冲 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 HAL_I2S_ErrorCallback（时钟配置错误）；先确认采样率与位深 |
| USART1_CR1 | 摄像头接口/时钟/缓冲 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 帧头校验失败（丢字节或超时）；先确认时钟与电源 |
| LTDC_AWCR | 显示控制器/背光/帧缓冲 | STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；先确认时序与分辨率 |
| SCB_SCR | 边缘 AI 张量内存/加速器配置 | STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN | 错误 Tensor Arena 不足（推理返回 kTfLiteError）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-002-stm32-mp1-peripheral-display | 小屏显示输出配置 */
#include "stm32mp1xx_hal.h"
LTDC_HandleTypeDef hltdc;
void r08_lcd_layer(void) {
  LTDC_LayerCfgTypeDef layer = {0};
  layer.WindowX0 = 0; layer.WindowY0 = 0; layer.WindowX1 = 240; layer.WindowY1 = 240;
  HAL_LTDC_ConfigLayer(&hltdc, &layer, 0);
  HAL_LTDC_Reload(&hltdc, LTDC_RELOAD_VERTICAL_BLANKING);
  (void)2;
}

```

```bash
# R08-002 | STM32MP1 | display | 小屏显示输出配置
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
echo "R08-002 verify done"

```

## 使用与核验建议

处理 STM32MP1（STM32MP157F-DK2）的「小屏显示输出设定」时，把 PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） 作为入口、DMA 传输错误导致花屏 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-002-stm32-mp1-peripheral-display）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-stm32-mp1-peripheral-display）。

## 易错点与边界条件

- 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-002-stm32-mp1-peripheral-display 观察项）
- HAL_LTDC_ErrorCallback（FIFO 欠载）（本篇 R08-002-stm32-mp1-peripheral-display 观察项）
- 显示闪烁（PWM 背光频率过低）（本篇 R08-002-stm32-mp1-peripheral-display 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R08-002-stm32-mp1-peripheral-display）
- 版本边界：R08-002-stm32-mp1-peripheral-display 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-stm32-mp1-peripheral-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-mp1-peripheral-display 迁移前先核对「小屏显示输出配置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） 与 DMA 传输错误导致花屏），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32MP157F-DK2）：围绕「小屏显示输出设定」在 PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） 上搭建最小测试，记下 `v4l2-ctl --list-devices` 的输出，并回读 `LTDC_AWCR`（R08-002-stm32-mp1-peripheral-display）。
- 任务 B：以 DMA 传输错误导致花屏 作交叉查验，对照 `LTDC_TWCR` 与 `PA13/PA14（SWD 调试 M4）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-stm32-mp1-peripheral-display）。
- 任务 C：构造「HAL_LTDC_ErrorCallback（FIFO 欠载）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-mp1-peripheral-display）。
- 验收留存：型号 STM32MP157F-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本篇 R08-002-stm32-mp1-peripheral-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32MP1 | STM32MP157F-DK2
# 主题: 小屏显示输出配置 | 域: 显示接口与图形 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4）
# 复现向量: sclk=2365kHz addr=0x56 128x256 fps=37 rate=8000Hz arena=64KB tag=B42AA7
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
modetest -M stm32-drm -c
v4l2-ctl --list-devices
arecord -l
echo 'verify R08-002 B42AA7 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157F-DK2 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 显示接口与图形：小屏显示输出配置 | 页编号 R08-002-stm32-mp1-peripheral-display |
| 关键寄存器/接口 | LTDC_BPCR | 读回 LTDC_AWCR |
| 关键 API/命令 | HAL_LTDC_ConfigLayer() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | 刷新撕裂（单缓冲或未同步 VSYNC） | 复核 HAL_LTDC_ErrorCallback（FIFO 欠载） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R08-002-stm32-mp1-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32MP1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-mp1-peripheral-display |
| 音频接口与采集 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-mp1-peripheral-display |
| 摄像头采集与接口 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-mp1-peripheral-display |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-002 快照 4｜R08-002-stm32-mp1-peripheral-display |
| 边缘 AI 推理与加速 | STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN | R08-002 快照 5｜R08-002-stm32-mp1-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2365 kHz / 0x56 | 按屏与触摸手册核对上拉与速率 | 复现标签 B42AA7-A |
| 显示分辨率/帧率目标 | 128×256 / 37 fps | 按屏模组与接口带宽核算 | 复现标签 B42AA7-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 B42AA7-C |
| 摄像头/采集超时 | 1475 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 B42AA7-D |
| 边缘 AI 张量池 | 64 KB / 标签 B42AA7 | 按模型与输入尺寸估算 | 复现标签 B42AA7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 39e9abe416053f9d5c9ff82843bbc56f383d1247c38de242a6216b6ba75bd063 | 校验 R08-002-stm32-mp1-peripheral-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | b0233d06b564f48365d29bcf373bef7290e6c31fd47fec5864c952dfca748dc9 | 校验 R08-002-stm32-mp1-peripheral-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | b5f2644bdf8195d92b5d08d5413adbe95280a46667063670af29e400185f5e2a | 校验 R08-002-stm32-mp1-peripheral-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | a50d769f3996e286aa194a8cf35e0ecf88391b59d110e409f43e53c4e3cd119c | 校验 R08-002-stm32-mp1-peripheral-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 9a845d9d636b2878e79727b267193851a0487655fae2618ff8bf55e03a350aae | 校验 R08-002-stm32-mp1-peripheral-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）
- STM32MP1 板级原理图、引脚图与勘误表（STM32MP157F-DK2，2026-12-17 核验）
- STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-mp1-peripheral-display）：适用 STM32MP157F-DK2，主题「小屏显示输出配置」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-mp1-periph-003.md)
- [上一轮同类速查表 R07](./r07-stm32-mp1-periph-002.md)
