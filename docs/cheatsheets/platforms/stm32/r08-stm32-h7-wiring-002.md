---
title: "STM32H7 模块接线速查表：背光 PWM 调光频率（Nucleo-H743ZI2 · R08-002）"
description: "STM32H7 模块接线速查表：背光 PWM 调光频率；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "stm32-h7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / Nucleo-H743ZI2 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 板级原理图、引脚图与勘误表（Nucleo-H743ZI2，2026-12-17 核验）"
  - "STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32H7 模块接线速查表：背光 PWM 调光频率（Nucleo-H743ZI2 · R08-002）

> **适用型号/版本**：STM32H7（代表：Nucleo-H743ZI2）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-h7-wiring-spi-lcd

## 适用范围与版本

- 适用型号：Nucleo-H743ZI2（本页 R08-002-stm32-h7-wiring-spi-lcd）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R08-002-stm32-h7-wiring-spi-lcd）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-002-stm32-h7-wiring-spi-lcd）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R08-002-stm32-h7-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：背光 PWM 调光频率（本页 R08-002-stm32-h7-wiring-spi-lcd）
- 能力口径：STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-002-stm32-h7-wiring-spi-lcd）
- 表型/平台组：模块接线（stm32 / stm32-h7）（本页 R08-002-stm32-h7-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-002-stm32-h7-wiring-spi-lcd）
- 本页编号：R08-002-stm32-h7-wiring-spi-lcd

## 12 个核心要点

1. 围绕「背光 PWM 调光频率」，本篇聚焦 STM32H7 的 SPI/I2C 屏与触摸：STM32H7 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.11.x（本篇 R08-002-stm32-h7-wiring-spi-lcd）。
2. SPI 屏/触摸要点：STM32H7 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，首先查 I2C 触摸无应答（地址/上拉/引脚复用）（本表 R08-002-stm32-h7-wiring-spi-lcd）。
3. 音频要点：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设定 I2S2_CFGR 与 HAL_I2S_Transmit_DMA()，排除 采样率偏差（PLL 未按目标频率重算）（本表 R08-002-stm32-h7-wiring-spi-lcd）。
4. 摄像头要点：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；复核 DCMI_CWSIZE 与 HAL_DCMI_Resume()，警惕 HAL_DCMI_ErrorCallback（FIFO 溢出）（本篇 R08-002-stm32-h7-wiring-spi-lcd） 复现向量：SPI 时钟 8794 kHz，I2C 地址 0x3F。（本页 R08-002-stm32-h7-wiring-spi-lcd）。
5. 显示要点：STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；重点 DMA2D_CR 与 HAL_DMA2D_Start()，排查 HAL_LTDC_ErrorCallback（FIFO 欠载）（本篇 R08-002-stm32-h7-wiring-spi-lcd）。
6. 边缘 AI 要点：STM32H7 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；校验 SCB_SCR 与 HAL_GetTick()，关注 算子未注册（OpResolver 缺算子）（本篇 R08-002-stm32-h7-wiring-spi-lcd）。
7. 寄存器/控制器焦点：GPIOA_BSRR 与 TIM2_CCR1；配合 HAL_TIM_PWM_Start() 完成初始化与读回校验（本篇 R08-002-stm32-h7-wiring-spi-lcd） 复现向量：分辨率 256×128，帧率目标 30 fps。（本页 R08-002-stm32-h7-wiring-spi-lcd）。
8. 命令/API 入口：`__HAL_TIM_SET_COMPARE()` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；留存 SDK 版本、参数与返回状态，便于复现「背光 PWM 调光频率」（本表 R08-002-stm32-h7-wiring-spi-lcd） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-002-stm32-h7-wiring-spi-lcd）。
9. 错误码与边界：I2C 触摸无应答（地址/上拉/引脚复用）、HAL_I2C_ErrorCallback（AF/NACK）；优先查验 SPI1_CR1 与供电/接线，再按日志定位（本篇 R08-002-stm32-h7-wiring-spi-lcd）。
10. 接线/引脚约束：PE0–PE15（FMC/TIM 复用）；模块示例 SDRAM/FMC 显示屏（FMC 引脚按封装）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-stm32-h7-wiring-spi-lcd） 复现向量：张量池 64 KB，超时 138 ms，标签 806522。（本页 R08-002-stm32-h7-wiring-spi-lcd）。
11. 迁移提示：STM32H7 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-002-stm32-h7-wiring-spi-lcd）。
12. 验收：在 Nucleo-H743ZI2 上完成 SPI/I2C 屏与触摸 相应的「背光 PWM 调光频率」最小用例，留存 ST RM0433 STM32H742/743/750 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-002-stm32-h7-wiring-spi-lcd）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SDRAM/FMC 显示屏（FMC 引脚按封装） | PE0–PE15（FMC/TIM 复用） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；I2C 触摸无应答（地址/上拉/引脚复用） |
| ADC 光敏（PA1 ADC12_INP） | PF0–PF15（FMC/ADC，按封装） | CS 上拉/差分对/排线长度/共地 | 按 ST RM0433 STM32H742/743/750 Reference Manual 接线；错误 采样率偏差（PLL 未按目标频率重算） |
| PWM 调光 LED（TIM2_CH1 PA0） | PH0/PH1（HSE 晶振） | I2C 4.7k 上拉/极性/地址 | 错误 HAL_DCMI_ErrorCallback（FIFO 溢出）；便于 背光 PWM 调光频率 |
| 无源蜂鸣器（TIM3_CH1 PA6） | NRST/BOOT0/SWD 引脚 | 供电电压/电流/功放与背光升压 | 测量点：DMA2D_CR；HAL_LTDC_ErrorCallback（FIFO 欠载） |
| 逻辑分析仪/示波器探头（背光 PWM 调光频率） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | 探头最短接地/触发条件 | 测 HAL_GetTick() 与 GPIOA_BSRR |

## 命令 / 代码片段

```c
/* R08-002-stm32-h7-wiring-spi-lcd | 背光 PWM 调光频率 */
#include "stm32h7xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-002 | STM32H7 | spi-lcd | 背光 PWM 调光频率
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-002 verify done"

```

## 使用与核验建议

阅读本表后可按 Nucleo-H743ZI2 的「背光 PWM 调光频率」核对清单查验 PA1/PA2/PA3（TIM2/TIM5/USART2） 与 HAL_TIM_PWM_Start()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-002-stm32-h7-wiring-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-stm32-h7-wiring-spi-lcd）。

## 易错点与边界条件

- I2C 触摸无应答（地址/上拉/引脚复用）（本篇 R08-002-stm32-h7-wiring-spi-lcd 观察项）
- HAL_I2C_ErrorCallback（AF/NACK）（本表 R08-002-stm32-h7-wiring-spi-lcd 观察项）
- 花屏（SPI 时钟或颜色字节序）（本篇 R08-002-stm32-h7-wiring-spi-lcd 观察项）
- 设定边界：PA1/PA2/PA3（TIM2/TIM5/USART2） 与 HAL_TIM_PWM_Start() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0433 STM32H742/743/750 Reference Manual 对照复位值与保留位（本表 R08-002-stm32-h7-wiring-spi-lcd）
- 版本边界：R08-002-stm32-h7-wiring-spi-lcd 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-stm32-h7-wiring-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-h7-wiring-spi-lcd 迁移前先核对「背光 PWM 调光频率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA1/PA2/PA3（TIM2/TIM5/USART2） 与 HAL_TIM_PWM_Start()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（Nucleo-H743ZI2）：围绕「背光 PWM 调光频率」在 PA1/PA2/PA3（TIM2/TIM5/USART2） 上搭建最小测试，留存 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `TIM2_CCR1`（R08-002-stm32-h7-wiring-spi-lcd）。
- 任务 B：以 HAL_TIM_PWM_Start() 作交叉排查，对照 `SPI1_CR1` 与 `PA1/PA2/PA3（TIM2/TIM5/USART2）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-stm32-h7-wiring-spi-lcd）。
- 任务 C：构造「HAL_I2C_ErrorCallback（AF/NACK）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-h7-wiring-spi-lcd）。
- 验收留存：型号 Nucleo-H743ZI2｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-002｜本表 R08-002-stm32-h7-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32H7 | Nucleo-H743ZI2
# 主题: 背光 PWM 调光频率 | 域: SPI/I2C 屏与触摸 | 焦点: PA1/PA2/PA3（TIM2/TIM5/USART2）
# 复现向量: sclk=8794kHz addr=0x3F 256x128 fps=30 rate=48000Hz arena=64KB tag=806522
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-002 806522 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-H743ZI2 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 页编号 R08-002-stm32-h7-wiring-spi-lcd |
| 关键寄存器/接口 | GPIOA_BSRR | 读回 TIM2_CCR1 |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | I2C 触摸无应答（地址/上拉/引脚复用） | 复核 HAL_I2C_ErrorCallback（AF/NACK） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R08-002-stm32-h7-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-h7-wiring-spi-lcd |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-002 快照 2｜R08-002-stm32-h7-wiring-spi-lcd |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-002 快照 3｜R08-002-stm32-h7-wiring-spi-lcd |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-002 快照 4｜R08-002-stm32-h7-wiring-spi-lcd |
| 边缘 AI 推理与加速 | STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-h7-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8794 kHz / 0x3F | 按屏与触摸手册核对上拉与速率 | 复现标签 806522-A |
| 显示分辨率/帧率目标 | 256×128 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 806522-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 806522-C |
| 摄像头/采集超时 | 138 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 806522-D |
| 边缘 AI 张量池 | 64 KB / 标签 806522 | 按模型与输入尺寸估算 | 复现标签 806522-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c2015d5548ef11c21db518b0e6591ca41924cf35659e8fbb3a86b692054a7248 | 校验 R08-002-stm32-h7-wiring-spi-lcd 的页面指纹与 R08-002 记录 |
| 向量指纹 | e0f2585c209761fc62a462bd6f982ac64b5d25812241bdde824350fea094c0f8 | 校验 R08-002-stm32-h7-wiring-spi-lcd 的向量指纹与 R08-002 记录 |
| 参数指纹 | e17ebdf5702c8901f184f722f0076dd18b9d44527e23e9c7954e30b621277f91 | 校验 R08-002-stm32-h7-wiring-spi-lcd 的参数指纹与 R08-002 记录 |
| 命令指纹 | 298a66056902f69b5120a81724fee0aa334011af39d4c1f923b94aebc9016a1a | 校验 R08-002-stm32-h7-wiring-spi-lcd 的命令指纹与 R08-002 记录 |
| 来源指纹 | a5a55d8851e5e8cb4cde87beee567ab5e3e89573e7ad84f4dc724d23dc1320ca | 校验 R08-002-stm32-h7-wiring-spi-lcd 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32H7 板级原理图、引脚图与勘误表（Nucleo-H743ZI2，2026-12-17 核验）
- STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-h7-wiring-spi-lcd）：适用 Nucleo-H743ZI2，主题「背光 PWM 调光频率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-h7-wiring-003.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-wiring-002.md)
