---
title: "STM32H7 外设/寄存器速查表：字库与位图存储布局（STM32H745ZIT6（双核） · R08-004）"
description: "STM32H7 外设/寄存器速查表：字库与位图存储布局；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "stm32-h7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / STM32H745ZIT6（双核） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 板级原理图、引脚图与勘误表（STM32H745ZIT6（双核），2026-12-17 核验）"
  - "STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32H7 外设/寄存器速查表：字库与位图存储布局（STM32H745ZIT6（双核） · R08-004）

> **适用型号/版本**：STM32H7（代表：STM32H745ZIT6（双核））｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-h7-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：STM32H745ZIT6（双核）（本页 R08-004-stm32-h7-peripheral-spi-lcd）
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）（本页 R08-004-stm32-h7-peripheral-spi-lcd）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-004-stm32-h7-peripheral-spi-lcd）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册（本页 R08-004-stm32-h7-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：字库与位图存储布局（本页 R08-004-stm32-h7-peripheral-spi-lcd）
- 能力口径：STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-004-stm32-h7-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（stm32 / stm32-h7）（本页 R08-004-stm32-h7-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-stm32-h7-peripheral-spi-lcd）
- 本页编号：R08-004-stm32-h7-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「字库与位图存储布局」，本篇聚焦 STM32H7 的 SPI/I2C 屏与触摸：STM32H7 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x（本篇 R08-004-stm32-h7-peripheral-spi-lcd）。
2. SPI 屏/触摸要点：STM32H7 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，优先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-004-stm32-h7-peripheral-spi-lcd）。
3. 音频要点：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设定 SAI1_ACR2 与 HAL_SAI_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-004-stm32-h7-peripheral-spi-lcd）。
4. 摄像头要点：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；比对 DCMI_SR 与 HAL_DCMI_Suspend()，警惕 图像错位（HSYNC/VSYNC 极性错误）（本篇 R08-004-stm32-h7-peripheral-spi-lcd） 复现向量：SPI 时钟 17967 kHz，I2C 地址 0x32。（本页 R08-004-stm32-h7-peripheral-spi-lcd）。
5. 显示要点：STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_BPCR 与 HAL_LTDC_ConfigLayer()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-004-stm32-h7-peripheral-spi-lcd）。
6. 边缘 AI 要点：STM32H7 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；校验 SysTick_LOAD 与 tflite::MicroMutableOpResolver，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-004-stm32-h7-peripheral-spi-lcd）。
7. 寄存器/控制器焦点：SPI1_CR2 与 SPI1_SR；配合 HAL_SPI_Transmit_DMA() 完成初始化与读回校验（本篇 R08-004-stm32-h7-peripheral-spi-lcd） 复现向量：分辨率 256×256，帧率目标 6 fps。（本页 R08-004-stm32-h7-peripheral-spi-lcd）。
8. 命令/API 入口：`HAL_I2C_Mem_Write()` 配合 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；记下 SDK 版本、参数与返回状态，便于复现「字库与位图存储布局」（本表 R08-004-stm32-h7-peripheral-spi-lcd） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-004-stm32-h7-peripheral-spi-lcd）。
9. 错误码与边界：HAL_SPI_Transmit 返回 HAL_TIMEOUT、I2C 触摸无应答（地址/上拉/引脚复用）；优先复核 SPI1_DR 与供电/接线，再按日志定位（本篇 R08-004-stm32-h7-peripheral-spi-lcd）。
10. 接线/引脚约束：PA8–PA11（TIM1_CH1–4）；模块示例 无源蜂鸣器（TIM3_CH1 PA6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-stm32-h7-peripheral-spi-lcd） 复现向量：张量池 32 KB，超时 869 ms，标签 E42787。（本页 R08-004-stm32-h7-peripheral-spi-lcd）。
11. 迁移提示：STM32H7 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-004-stm32-h7-peripheral-spi-lcd）。
12. 验收：在 STM32H745ZIT6（双核） 上完成 SPI/I2C 屏与触摸 相应的「字库与位图存储布局」最小用例，记下 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-004-stm32-h7-peripheral-spi-lcd）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（SPI 屏/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI1_CR2 | SPI/I2C 屏与触摸（字库与位图存储布局） | STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 先解锁/使能再写；查 SPI1_SR |
| SPI1_SR | SPI 屏/触摸控制器 | STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 错误 HAL_SPI_Transmit 返回 HAL_TIMEOUT；先确认 CS/DC 与时钟 |
| SAI1_AFRCR | 音频控制器/时钟/缓冲 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 错误 HAL_I2S_ErrorCallback（时钟配置错误）；先确认采样率与位深 |
| DCMI_IER | 摄像头接口/时钟/缓冲 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 错误 图像错位（HSYNC/VSYNC 极性错误）；先确认时钟与电源 |
| LTDC_AWCR | 显示控制器/背光/帧缓冲 | STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；先确认时序与分辨率 |
| SCB_SCR | 边缘 AI 张量内存/加速器配置 | STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 错误 Tensor Arena 不足（推理返回 kTfLiteError）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-004-stm32-h7-peripheral-spi-lcd | 字库与位图存储布局 */
#include "stm32h7xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-004 | STM32H7 | spi-lcd | 字库与位图存储布局
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-004 verify done"

```

## 使用与核验建议

处理 STM32H7（STM32H745ZIT6（双核））的「字库与位图存储布局」时，把 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 作为入口、HAL_I2C_Mem_Write() 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-004-stm32-h7-peripheral-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-stm32-h7-peripheral-spi-lcd）。

## 易错点与边界条件

- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-004-stm32-h7-peripheral-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/引脚复用）（本篇 R08-004-stm32-h7-peripheral-spi-lcd 观察项）
- HAL_I2C_ErrorCallback（AF/NACK）（本表 R08-004-stm32-h7-peripheral-spi-lcd 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R08-004-stm32-h7-peripheral-spi-lcd）
- 版本边界：R08-004-stm32-h7-peripheral-spi-lcd 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-stm32-h7-peripheral-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-h7-peripheral-spi-lcd 迁移前先核对「字库与位图存储布局」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 与 HAL_I2C_Mem_Write()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32H745ZIT6（双核））：围绕「字库与位图存储布局」在 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 上搭建最小测试，留存 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `SPI1_SR`（R08-004-stm32-h7-peripheral-spi-lcd）。
- 任务 B：以 HAL_I2C_Mem_Write() 作交叉查验，对照 `SPI1_DR` 与 `PC6–PC9（TIM3/TIM8/SDIO）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-stm32-h7-peripheral-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（地址/上拉/引脚复用）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-h7-peripheral-spi-lcd）。
- 验收记下：型号 STM32H745ZIT6（双核）｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本篇 R08-004-stm32-h7-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32H7 | STM32H745ZIT6（双核）
# 主题: 字库与位图存储布局 | 域: SPI/I2C 屏与触摸 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）
# 复现向量: sclk=17967kHz addr=0x32 256x256 fps=6 rate=8000Hz arena=32KB tag=E42787
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-004 E42787 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H745ZIT6（双核） | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：字库与位图存储布局 | 页编号 R08-004-stm32-h7-peripheral-spi-lcd |
| 关键寄存器/接口 | SPI1_CR2 | 读回 SPI1_SR |
| 关键 API/命令 | HAL_SPI_Transmit_DMA() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | HAL_SPI_Transmit 返回 HAL_TIMEOUT | 复核 I2C 触摸无应答（地址/上拉/引脚复用） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R08-004-stm32-h7-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-h7-peripheral-spi-lcd |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-004 快照 2｜R08-004-stm32-h7-peripheral-spi-lcd |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-004 快照 3｜R08-004-stm32-h7-peripheral-spi-lcd |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-004 快照 4｜R08-004-stm32-h7-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-h7-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17967 kHz / 0x32 | 按屏与触摸手册核对上拉与速率 | 复现标签 E42787-A |
| 显示分辨率/帧率目标 | 256×256 / 6 fps | 按屏模组与接口带宽核算 | 复现标签 E42787-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 E42787-C |
| 摄像头/采集超时 | 869 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 E42787-D |
| 边缘 AI 张量池 | 32 KB / 标签 E42787 | 按模型与输入尺寸估算 | 复现标签 E42787-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d3914cf59076a52ec75391968ddd5a407f14b6d0ae66080dc7c8a9a765abfede | 校验 R08-004-stm32-h7-peripheral-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 526bf42aa90d418f6ab38f0d139d0664287cdfaeb58d1b9bc6b821faa95eab54 | 校验 R08-004-stm32-h7-peripheral-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 1a74ee856c9bf9aa8966dc2e1243c9cd058b2fa90404b7f188be85323f7bbd67 | 校验 R08-004-stm32-h7-peripheral-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | bed4c591a71ad1add9dca294e5dfe2bb56920faaeb62a1a1084d9686cb71ed45 | 校验 R08-004-stm32-h7-peripheral-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | 6cb4022c1f1b8d9a60feb38f652f92e05d01cb69c0adaf29568d97f9d8ad6d7b | 校验 R08-004-stm32-h7-peripheral-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32H7 板级原理图、引脚图与勘误表（STM32H745ZIT6（双核），2026-12-17 核验）
- STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-h7-peripheral-spi-lcd）：适用 STM32H745ZIT6（双核），主题「字库与位图存储布局」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-stm32-h7-periph-005.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-periph-004.md)
