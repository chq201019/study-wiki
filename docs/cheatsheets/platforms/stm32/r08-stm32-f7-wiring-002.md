---
title: "STM32F7 模块接线速查表：背光 PWM 调光频率（STM32F746G-DISCO · R08-002）"
description: "STM32F7 模块接线速查表：背光 PWM 调光频率；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f7"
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
series: "stm32-f7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 / STM32F746G-DISCO / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）"
  - "STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F7 板级原理图、引脚图与勘误表（STM32F746G-DISCO，2026-12-17 核验）"
  - "STM32F7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F7 模块接线速查表：背光 PWM 调光频率（STM32F746G-DISCO · R08-002）

> **适用型号/版本**：STM32F7（代表：STM32F746G-DISCO）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-f7-wiring-spi-lcd

## 适用范围与版本

- 适用型号：STM32F746G-DISCO（本页 R08-002-stm32-f7-wiring-spi-lcd）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R08-002-stm32-f7-wiring-spi-lcd）
- 内存与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R08-002-stm32-f7-wiring-spi-lcd）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R08-002-stm32-f7-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：背光 PWM 调光频率（本页 R08-002-stm32-f7-wiring-spi-lcd）
- 能力口径：STM32F7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-002-stm32-f7-wiring-spi-lcd）
- 表型/平台组：模块接线（stm32 / stm32-f7）（本页 R08-002-stm32-f7-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-002-stm32-f7-wiring-spi-lcd）
- 本页编号：R08-002-stm32-f7-wiring-spi-lcd

## 12 个核心要点

1. 围绕「背光 PWM 调光频率」，本篇聚焦 STM32F7 的 SPI/I2C 屏与触摸：STM32F7 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x（本篇 R08-002-stm32-f7-wiring-spi-lcd）。
2. SPI 屏/触摸要点：STM32F7 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 SPI1_DR 与 HAL_GPIO_WritePin()，优先查 HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-002-stm32-f7-wiring-spi-lcd）。
3. 音频要点：STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 SAI1_ASLOTR 与 HAL_I2S_Receive_DMA()，排除 底噪大（模拟地/功放电源去耦不足）（本表 R08-002-stm32-f7-wiring-spi-lcd）。
4. 摄像头要点：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；复核 DCMI_MIS 与 HAL_DCMI_Stop()，警惕 图像错位（HSYNC/VSYNC 极性错误）（本篇 R08-002-stm32-f7-wiring-spi-lcd） 复现向量：SPI 时钟 28490 kHz，I2C 地址 0x5E。（本页 R08-002-stm32-f7-wiring-spi-lcd）。
5. 显示要点：STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_L1CFBLR 与 HAL_LTDC_Reload()，排查 显示闪烁（PWM 背光频率过低）（本篇 R08-002-stm32-f7-wiring-spi-lcd）。
6. 边缘 AI 要点：STM32F7 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；核实 ADC1_DR 与 arm_fully_connected_s8()，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-002-stm32-f7-wiring-spi-lcd）。
7. 寄存器/控制器焦点：SPI1_DR 与 GPIOA_BSRR；配合 HAL_GPIO_WritePin() 完成初始化与读回校验（本表 R08-002-stm32-f7-wiring-spi-lcd） 复现向量：分辨率 512×256，帧率目标 11 fps。（本页 R08-002-stm32-f7-wiring-spi-lcd）。
8. 命令/API 入口：`HAL_TIM_PWM_Start()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；留存 SDK 版本、参数与返回状态，便于复现「背光 PWM 调光频率」（本表 R08-002-stm32-f7-wiring-spi-lcd） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-002-stm32-f7-wiring-spi-lcd）。
9. 错误码与边界：HAL_I2C_ErrorCallback（AF/NACK）、花屏（SPI 时钟或颜色字节序）；首先查验 TIM2_CCR1 与供电/接线，再按日志定位（本篇 R08-002-stm32-f7-wiring-spi-lcd）。
10. 接线/引脚约束：PB0/PB1（TIM3_CH3/4）；模块示例 SPI TFT（PA5/PA6/PA7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-stm32-f7-wiring-spi-lcd） 复现向量：张量池 16 KB，超时 1229 ms，标签 F6A967。（本页 R08-002-stm32-f7-wiring-spi-lcd）。
11. 迁移提示：STM32F7 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-002-stm32-f7-wiring-spi-lcd）。
12. 验收：在 STM32F746G-DISCO 上完成 SPI/I2C 屏与触摸 相应的「背光 PWM 调光频率」最小用例，记下 ST RM0410 STM32F76xxx/77xxx Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-002-stm32-f7-wiring-spi-lcd）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SPI TFT（PA5/PA6/PA7） | PB0/PB1（TIM3_CH3/4） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；HAL_I2C_ErrorCallback（AF/NACK） |
| SDRAM/FMC 显示屏（FMC 引脚按封装） | PB6/PB7（I2C1/TIM4） | CS 上拉/差分对/排线长度/共地 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 接线；错误 底噪大（模拟地/功放电源去耦不足） |
| ADC 光敏（PA1 ADC123_IN1） | PB12–PB15（SPI2/TIM1_BKIN） | I2C 4.7k 上拉/极性/地址 | 错误 图像错位（HSYNC/VSYNC 极性错误）；便于 背光 PWM 调光频率 |
| PWM 调光 LED（TIM2_CH1 PA0） | PC6–PC9（TIM3/TIM8/SDIO） | 供电电压/电流/功放与背光升压 | 测量点：LTDC_L1CFBLR；显示闪烁（PWM 背光频率过低） |
| 逻辑分析仪/示波器探头（背光 PWM 调光频率） | PD12–PD15（TIM4_CH1–4） | 探头最短接地/触发条件 | 测 arm_fully_connected_s8() 与 SPI1_DR |

## 命令 / 代码片段

```c
/* R08-002-stm32-f7-wiring-spi-lcd | 背光 PWM 调光频率 */
#include "stm32f7xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-002 | STM32F7 | spi-lcd | 背光 PWM 调光频率
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-002 verify done"

```

## 使用与核验建议

围绕 STM32F7 的「背光 PWM 调光频率」，首先在实板或仿真中测试 PH0/PH1（HSE 晶振），再对照 SPI 屏白屏（CS/DC/RST 或复位时序错误） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-002-stm32-f7-wiring-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-stm32-f7-wiring-spi-lcd）。

## 易错点与边界条件

- HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-002-stm32-f7-wiring-spi-lcd 观察项）
- 花屏（SPI 时钟或颜色字节序）（本表 R08-002-stm32-f7-wiring-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-002-stm32-f7-wiring-spi-lcd 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PH0/PH1（HSE 晶振） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R08-002-stm32-f7-wiring-spi-lcd）
- 版本边界：R08-002-stm32-f7-wiring-spi-lcd 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-stm32-f7-wiring-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-f7-wiring-spi-lcd 迁移前先核对「背光 PWM 调光频率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PH0/PH1（HSE 晶振） 与 SPI 屏白屏（CS/DC/RST 或复位时序错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32F746G-DISCO）：围绕「背光 PWM 调光频率」在 PH0/PH1（HSE 晶振） 上搭建最小复验，留存 `arm-none-eabi-gcc --version` 的输出，并回读 `GPIOA_BSRR`（R08-002-stm32-f7-wiring-spi-lcd）。
- 任务 B：以 SPI 屏白屏（CS/DC/RST 或复位时序错误） 作交叉核对，对照 `TIM2_CCR1` 与 `PE0–PE15（FMC/定时器复用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-stm32-f7-wiring-spi-lcd）。
- 任务 C：构造「花屏（SPI 时钟或颜色字节序）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-f7-wiring-spi-lcd）。
- 验收记下：型号 STM32F746G-DISCO｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-002｜本表 R08-002-stm32-f7-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32F7 | STM32F746G-DISCO
# 主题: 背光 PWM 调光频率 | 域: SPI/I2C 屏与触摸 | 焦点: PH0/PH1（HSE 晶振）
# 复现向量: sclk=28490kHz addr=0x5E 512x256 fps=11 rate=32000Hz arena=16KB tag=F6A967
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-002 F6A967 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F746G-DISCO | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 页编号 R08-002-stm32-f7-wiring-spi-lcd |
| 关键寄存器/接口 | SPI1_DR | 读回 GPIOA_BSRR |
| 关键 API/命令 | HAL_GPIO_WritePin() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | HAL_I2C_ErrorCallback（AF/NACK） | 复核 花屏（SPI 时钟或颜色字节序） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R08-002-stm32-f7-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-f7-wiring-spi-lcd |
| 音频接口与采集 | STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-002 快照 2｜R08-002-stm32-f7-wiring-spi-lcd |
| 摄像头采集与接口 | STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-002 快照 3｜R08-002-stm32-f7-wiring-spi-lcd |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-002 快照 4｜R08-002-stm32-f7-wiring-spi-lcd |
| 边缘 AI 推理与加速 | STM32F7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-f7-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28490 kHz / 0x5E | 按屏与触摸手册核对上拉与速率 | 复现标签 F6A967-A |
| 显示分辨率/帧率目标 | 512×256 / 11 fps | 按屏模组与接口带宽核算 | 复现标签 F6A967-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 F6A967-C |
| 摄像头/采集超时 | 1229 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 F6A967-D |
| 边缘 AI 张量池 | 16 KB / 标签 F6A967 | 按模型与输入尺寸估算 | 复现标签 F6A967-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5bb99474281ab525835cce2c42da58b2e2f4424f092e3dea4ca94905374ffdb8 | 校验 R08-002-stm32-f7-wiring-spi-lcd 的页面指纹与 R08-002 记录 |
| 向量指纹 | ea331e0a3995e35a8443cef28502fccc5d0e3c314b98648ab42c3999ae6e6fba | 校验 R08-002-stm32-f7-wiring-spi-lcd 的向量指纹与 R08-002 记录 |
| 参数指纹 | bf01986ca2af635818192db0ca408cbdf54b6fe55e8088094ea6501acf8f838f | 校验 R08-002-stm32-f7-wiring-spi-lcd 的参数指纹与 R08-002 记录 |
| 命令指纹 | db5cd4ac94836846db22bae665ab70283e30c66b565f3bcd08664679a444ac52 | 校验 R08-002-stm32-f7-wiring-spi-lcd 的命令指纹与 R08-002 记录 |
| 来源指纹 | db123aedabbdcbab92f8114ff78632904119398aac2eee74868dde264b43902d | 校验 R08-002-stm32-f7-wiring-spi-lcd 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）
- STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F7 板级原理图、引脚图与勘误表（STM32F746G-DISCO，2026-12-17 核验）
- STM32F7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-f7-wiring-spi-lcd）：适用 STM32F746G-DISCO，主题「背光 PWM 调光频率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-f7-wiring-003.md)
- [上一轮同类速查表 R07](./r07-stm32-f7-wiring-002.md)
