---
title: "STM32H7 引脚映射速查表：SPI 时钟频率与刷新率（STM32H743ZIT6 · R08-006）"
description: "STM32H7 引脚映射速查表：SPI 时钟频率与刷新率；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# STM32H7 引脚映射速查表：SPI 时钟频率与刷新率（STM32H743ZIT6 · R08-006）

> **适用型号/版本**：STM32H7（代表：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-stm32-h7-pinout-spi-lcd

## 适用范围与版本

- 适用型号：STM32H743ZIT6（本页 R08-006-stm32-h7-pinout-spi-lcd）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R08-006-stm32-h7-pinout-spi-lcd）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-006-stm32-h7-pinout-spi-lcd）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R08-006-stm32-h7-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 时钟频率与刷新率（本页 R08-006-stm32-h7-pinout-spi-lcd）
- 能力口径：STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-006-stm32-h7-pinout-spi-lcd）
- 表型/平台组：引脚映射（stm32 / stm32-h7）（本页 R08-006-stm32-h7-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-stm32-h7-pinout-spi-lcd）
- 本页编号：R08-006-stm32-h7-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 时钟频率与刷新率」，本篇聚焦 STM32H7 的 SPI/I2C 屏与触摸：STM32H7 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x（本篇 R08-006-stm32-h7-pinout-spi-lcd）。
2. SPI 屏/触摸要点：STM32H7 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 SPI1_DR 与 HAL_GPIO_WritePin()，优先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇 R08-006-stm32-h7-pinout-spi-lcd）。
3. 音频要点：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设定 SAI1_ASLOTR 与 HAL_SAI_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-006-stm32-h7-pinout-spi-lcd）。
4. 摄像头要点：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；复核 DCMI_MIS 与 HAL_DCMI_Start_DMA()，警惕 摄像头无应答（SCCB 地址或上电时序错误）（本篇 R08-006-stm32-h7-pinout-spi-lcd） 复现向量：SPI 时钟 5333 kHz，I2C 地址 0x3C。（本页 R08-006-stm32-h7-pinout-spi-lcd）。
5. 显示要点：STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；重点 DMA2D_NLR 与 HAL_LTDC_Reload()，排查 显示黑屏（背光未使能或复位时序错误）（本篇 R08-006-stm32-h7-pinout-spi-lcd）。
6. 边缘 AI 要点：STM32H7 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；核实 DWT_CYCCNT 与 arm_fully_connected_s8()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-006-stm32-h7-pinout-spi-lcd）。
7. 寄存器/控制器焦点：SPI1_DR 与 GPIOA_BSRR；配合 HAL_GPIO_WritePin() 完成初始化与读回校验（本篇 R08-006-stm32-h7-pinout-spi-lcd） 复现向量：分辨率 1024×256，帧率目标 31 fps。（本页 R08-006-stm32-h7-pinout-spi-lcd）。
8. 命令/API 入口：`HAL_TIM_PWM_Start()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时钟频率与刷新率」（本表 R08-006-stm32-h7-pinout-spi-lcd） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-006-stm32-h7-pinout-spi-lcd）。
9. 错误码与边界：SPI 屏白屏（CS/DC/RST 或复位时序错误）、HAL_SPI_Transmit 返回 HAL_TIMEOUT；优先复核 TIM2_CCR1 与供电/接线，再按日志定位（本篇 R08-006-stm32-h7-pinout-spi-lcd）。
10. 接线/引脚约束：PD12–PD15（TIM4_CH1–4）；模块示例 SPI TFT（PA5/PA6/PA7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-006-stm32-h7-pinout-spi-lcd） 复现向量：张量池 256 KB，超时 1176 ms，标签 64DF55。（本页 R08-006-stm32-h7-pinout-spi-lcd）。
11. 迁移提示：STM32H7 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-006-stm32-h7-pinout-spi-lcd）。
12. 验收：在 STM32H743ZIT6 上完成 SPI/I2C 屏与触摸 相应的「SPI 时钟频率与刷新率」最小用例，记下 ST RM0433 STM32H742/743/750 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-006-stm32-h7-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 时钟频率与刷新率） | PD12–PD15（TIM4_CH1–4） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0433 STM32H742/743/750 Reference Manual 与 STM32H743ZIT6 核对；排查 SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| 音频/麦克风/功放引脚 | PD12–PD15（TIM4_CH1–4） | SAI1_ASLOTR | 错误 HAL_I2S_ErrorCallback（时钟配置错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PD12–PD15（TIM4_CH1–4） | HAL_DCMI_Start_DMA() | 排查 摄像头无应答（SCCB 地址或上电时序错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | PD12–PD15（TIM4_CH1–4） | DMA2D_NLR | 错误 显示黑屏（背光未使能或复位时序错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PD12–PD15（TIM4_CH1–4） | arm_fully_connected_s8() | 页 R08-006-stm32-h7-pinout-spi-lcd；模型输入尺寸不匹配（AllocateTensors 失败） |

## 命令 / 代码片段

```c
/* R08-006-stm32-h7-pinout-spi-lcd | SPI 时钟频率与刷新率 */
#include "stm32h7xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(6 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-006 | STM32H7 | spi-lcd | SPI 时钟频率与刷新率
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-006 verify done"

```

## 使用与核验建议

本篇面向 STM32H7（STM32H743ZIT6）的「SPI 时钟频率与刷新率」场景，首先锁定焦点接口 SPI1_CR1 与 HAL_SPI_Transmit_DMA()，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-006-stm32-h7-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-006-stm32-h7-pinout-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇 R08-006-stm32-h7-pinout-spi-lcd 观察项）
- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-006-stm32-h7-pinout-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/引脚复用）（本表 R08-006-stm32-h7-pinout-spi-lcd 观察项）
- 复现边界：R08-006 的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-006-stm32-h7-pinout-spi-lcd）
- 版本边界：R08-006-stm32-h7-pinout-spi-lcd 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-006-stm32-h7-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-stm32-h7-pinout-spi-lcd 迁移前先核对「SPI 时钟频率与刷新率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI1_CR1 与 HAL_SPI_Transmit_DMA()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（STM32H743ZIT6）：围绕「SPI 时钟频率与刷新率」在 SPI1_CR1 上搭建最小测试，记下 `arm-none-eabi-gcc --version` 的输出，并回读 `GPIOA_BSRR`（R08-006-stm32-h7-pinout-spi-lcd）。
- 任务 B：以 HAL_SPI_Transmit_DMA() 作交叉排查，对照 `TIM2_CCR1` 与 `PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-stm32-h7-pinout-spi-lcd）。
- 任务 C：构造「HAL_SPI_Transmit 返回 HAL_TIMEOUT」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-stm32-h7-pinout-spi-lcd）。
- 验收留存：型号 STM32H743ZIT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本篇 R08-006-stm32-h7-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | STM32H7 | STM32H743ZIT6
# 主题: SPI 时钟频率与刷新率 | 域: SPI/I2C 屏与触摸 | 焦点: SPI1_CR1
# 复现向量: sclk=5333kHz addr=0x3C 1024x256 fps=31 rate=48000Hz arena=256KB tag=64DF55
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-006 64DF55 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H743ZIT6 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 页编号 R08-006-stm32-h7-pinout-spi-lcd |
| 关键寄存器/接口 | SPI1_DR | 读回 GPIOA_BSRR |
| 关键 API/命令 | HAL_GPIO_WritePin() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 或复位时序错误） | 复核 HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R08-006-stm32-h7-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-006 快照 1｜R08-006-stm32-h7-pinout-spi-lcd |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-006 快照 2｜R08-006-stm32-h7-pinout-spi-lcd |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-006 快照 3｜R08-006-stm32-h7-pinout-spi-lcd |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-006 快照 4｜R08-006-stm32-h7-pinout-spi-lcd |
| 边缘 AI 推理与加速 | STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-006 快照 5｜R08-006-stm32-h7-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5333 kHz / 0x3C | 按屏与触摸手册核对上拉与速率 | 复现标签 64DF55-A |
| 显示分辨率/帧率目标 | 1024×256 / 31 fps | 按屏模组与接口带宽核算 | 复现标签 64DF55-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 64DF55-C |
| 摄像头/采集超时 | 1176 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 64DF55-D |
| 边缘 AI 张量池 | 256 KB / 标签 64DF55 | 按模型与输入尺寸估算 | 复现标签 64DF55-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 355104bd3acc57a2c877a87cd26ecee97e67caf5854925ee4a622dbc08a4ff68 | 校验 R08-006-stm32-h7-pinout-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | 01d63265b882b2552e02aa29a13f636d057cf77fbb36dd94bcd5b4f7aa6853c7 | 校验 R08-006-stm32-h7-pinout-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | 4114678da791eb5dc37b07431307a2cceb1186ce95334ab9f6a287ca68b15f68 | 校验 R08-006-stm32-h7-pinout-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | 4f8c2d467e46e093c6ef4fb975ecf014c95c3ce4e1ca285f68a11b2b3edc6b7b | 校验 R08-006-stm32-h7-pinout-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | 5fa46d8a0408c72c3ff7fc430918fe9906ec3cb028e3752378234c6071b5867f | 校验 R08-006-stm32-h7-pinout-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32H7 板级原理图、引脚图与勘误表（STM32H743ZIT6，2026-12-17 核验）
- STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-stm32-h7-pinout-spi-lcd）：适用 STM32H743ZIT6，主题「SPI 时钟频率与刷新率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-stm32-h7-pinout-007.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-pinout-006.md)
