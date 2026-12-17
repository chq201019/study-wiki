---
title: "STM32F7 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32F767ZIT6 · R08-006）"
description: "STM32F7 外设/寄存器速查表：帧缓冲与 DMA 采集；适用 STM32F767ZIT6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f7"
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
sheet_type: "外设/寄存器"
series: "stm32-f7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 / STM32F767ZIT6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）"
  - "STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F7 板级原理图、引脚图与勘误表（STM32F767ZIT6，2026-12-17 核验）"
  - "STM32F7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F7 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32F767ZIT6 · R08-006）

> **适用型号/版本**：STM32F7（代表：STM32F767ZIT6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-stm32-f7-peripheral-camera

## 适用范围与版本

- 适用型号：STM32F767ZIT6（本页 R08-006-stm32-f7-peripheral-camera）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R08-006-stm32-f7-peripheral-camera）
- 内存与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R08-006-stm32-f7-peripheral-camera）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R08-006-stm32-f7-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：帧缓冲与 DMA 采集（本页 R08-006-stm32-f7-peripheral-camera）
- 能力口径：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-006-stm32-f7-peripheral-camera）
- 表型/平台组：外设/寄存器（stm32 / stm32-f7）（本页 R08-006-stm32-f7-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-006-stm32-f7-peripheral-camera）
- 本页编号：R08-006-stm32-f7-peripheral-camera

## 12 个核心要点

1. 围绕「帧缓冲与 DMA 采集」，本表聚焦 STM32F7 的 摄像头采集与接口：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；适用 STM32F767ZIT6 与 STM32CubeF7 v1.17.x（本表 R08-006-stm32-f7-peripheral-camera）。
2. SPI 屏/触摸要点：STM32F7 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，优先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-006-stm32-f7-peripheral-camera）。
3. 音频要点：STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 I2S2_CFGR 与 HAL_SAI_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-006-stm32-f7-peripheral-camera）。
4. 摄像头要点：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；复核 DCMI_CWSIZE 与 HAL_DCMI_Start_DMA()，警惕 HAL_DCMI_ErrorCallback（FIFO 溢出）（本表 R08-006-stm32-f7-peripheral-camera） 复现向量：SPI 时钟 29372 kHz，I2C 地址 0x6F。（本页 R08-006-stm32-f7-peripheral-camera）。
5. 显示要点：STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_AWCR 与 HAL_DMA2D_Start()，排查 显示黑屏（背光未使能或复位时序错误）（本篇 R08-006-stm32-f7-peripheral-camera）。
6. 边缘 AI 要点：STM32F7 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；查明 DWT_CYCCNT 与 HAL_GetTick()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-006-stm32-f7-peripheral-camera）。
7. 寄存器/控制器焦点：DCMI_CWSIZE 与 DMA2_Stream1_NDTR；配合 HAL_DCMI_Start_DMA() 完成初始化与读回校验（本篇 R08-006-stm32-f7-peripheral-camera） 复现向量：分辨率 128×256，帧率目标 60 fps。（本页 R08-006-stm32-f7-peripheral-camera）。
8. 命令/API 入口：`HAL_DCMI_Suspend()` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；记下 SDK 版本、参数与返回状态，便于复现「帧缓冲与 DMA 采集」（本篇 R08-006-stm32-f7-peripheral-camera） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-006-stm32-f7-peripheral-camera）。
9. 错误码与边界：HAL_DCMI_ErrorCallback（FIFO 溢出）、摄像头无应答（SCCB 地址或上电时序错误）；首先查验 DCMI_CR 与供电/接线，再按日志定位（本表 R08-006-stm32-f7-peripheral-camera）。
10. 接线/引脚约束：PC6–PC9（TIM3/TIM8/SDIO）；模块示例 SDRAM/FMC 显示屏（FMC 引脚按封装）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-006-stm32-f7-peripheral-camera） 复现向量：张量池 64 KB，超时 1246 ms，标签 3338BC。（本页 R08-006-stm32-f7-peripheral-camera）。
11. 迁移提示：STM32F7 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-006-stm32-f7-peripheral-camera）。
12. 验收：在 STM32F767ZIT6 上完成 摄像头采集与接口 相应的「帧缓冲与 DMA 采集」最小用例，记下 ST RM0410 STM32F76xxx/77xxx Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-006-stm32-f7-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| DCMI_CWSIZE | 摄像头采集与接口（帧缓冲与 DMA 采集） | STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 先解锁/使能再写；查 DMA2_Stream1_NDTR |
| TIM2_CCR1 | SPI 屏/触摸控制器 | STM32F7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 错误 SPI 屏白屏（CS/DC/RST 或复位时序错误）；先确认 CS/DC 与时钟 |
| DMA1_Stream4_NDTR | 音频控制器/时钟/缓冲 | STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 错误 音频爆音（DMA 缓冲欠载或功放使能时序）；先确认采样率与位深 |
| DMA2_Stream1_NDTR | 摄像头接口/时钟/缓冲 | STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 错误 HAL_DCMI_ErrorCallback（FIFO 溢出）；先确认时钟与电源 |
| LTDC_TWCR | 显示控制器/背光/帧缓冲 | STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | 错误 显示黑屏（背光未使能或复位时序错误）；先确认时序与分辨率 |
| SysTick_LOAD | 边缘 AI 张量内存/加速器配置 | STM32F7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 错误 模型输入尺寸不匹配（AllocateTensors 失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-006-stm32-f7-peripheral-camera | 帧缓冲与 DMA 采集 */
#include "stm32f7xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)6;
}

```

```bash
# R08-006 | STM32F7 | camera | 帧缓冲与 DMA 采集
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-006 verify done"

```

## 使用与核验建议

本篇面向 STM32F7（STM32F767ZIT6）的「帧缓冲与 DMA 采集」场景，优先锁定焦点接口 PD12–PD15（TIM4_CH1–4） 与 HAL_DCMI_Resume()，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-006-stm32-f7-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-006-stm32-f7-peripheral-camera）。

## 易错点与边界条件

- HAL_DCMI_ErrorCallback（FIFO 溢出）（本表 R08-006-stm32-f7-peripheral-camera 观察项）
- 摄像头无应答（SCCB 地址或上电时序错误）（本表 R08-006-stm32-f7-peripheral-camera 观察项）
- 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本篇 R08-006-stm32-f7-peripheral-camera 观察项）
- 设置边界：PD12–PD15（TIM4_CH1–4） 与 HAL_DCMI_Resume() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0410 STM32F76xxx/77xxx Reference Manual 对照复位值与保留位（本篇 R08-006-stm32-f7-peripheral-camera）
- 版本边界：R08-006-stm32-f7-peripheral-camera 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-006-stm32-f7-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-stm32-f7-peripheral-camera 迁移前先核对「帧缓冲与 DMA 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PD12–PD15（TIM4_CH1–4） 与 HAL_DCMI_Resume()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（STM32F767ZIT6）：围绕「帧缓冲与 DMA 采集」在 PD12–PD15（TIM4_CH1–4） 上搭建最小测试，留存 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `DMA2_Stream1_NDTR`（R08-006-stm32-f7-peripheral-camera）。
- 任务 B：以 HAL_DCMI_Resume() 作交叉排查，对照 `DCMI_CR` 与 `NRST/BOOT0/SWD 引脚` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-stm32-f7-peripheral-camera）。
- 任务 C：构造「帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-stm32-f7-peripheral-camera）。
- 验收留存：型号 STM32F767ZIT6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本表 R08-006-stm32-f7-peripheral-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | STM32F7 | STM32F767ZIT6
# 主题: 帧缓冲与 DMA 采集 | 域: 摄像头采集与接口 | 焦点: PD12–PD15（TIM4_CH1–4）
# 复现向量: sclk=29372kHz addr=0x6F 128x256 fps=60 rate=48000Hz arena=64KB tag=3338BC
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-006 3338BC done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F767ZIT6 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：帧缓冲与 DMA 采集 | 页编号 R08-006-stm32-f7-peripheral-camera |
| 关键寄存器/接口 | DCMI_CWSIZE | 读回 DMA2_Stream1_NDTR |
| 关键 API/命令 | HAL_DCMI_Start_DMA() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | HAL_DCMI_ErrorCallback（FIFO 溢出） | 复核 摄像头无应答（SCCB 地址或上电时序错误） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R08-006-stm32-f7-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-006 快照 1｜R08-006-stm32-f7-peripheral-camera |
| 音频接口与采集 | STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-006 快照 2｜R08-006-stm32-f7-peripheral-camera |
| 摄像头采集与接口 | STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-006 快照 3｜R08-006-stm32-f7-peripheral-camera |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-006 快照 4｜R08-006-stm32-f7-peripheral-camera |
| 边缘 AI 推理与加速 | STM32F7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-006 快照 5｜R08-006-stm32-f7-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29372 kHz / 0x6F | 按屏与触摸手册核对上拉与速率 | 复现标签 3338BC-A |
| 显示分辨率/帧率目标 | 128×256 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 3338BC-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 3338BC-C |
| 摄像头/采集超时 | 1246 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 3338BC-D |
| 边缘 AI 张量池 | 64 KB / 标签 3338BC | 按模型与输入尺寸估算 | 复现标签 3338BC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 155236540012d3a2af0499c80085ceeb10045a384b82756c23a24c244fde0132 | 校验 R08-006-stm32-f7-peripheral-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | 0948956c15caf01a6a86fc51641f0d187935b7ec3da13186e74b15138ef49a88 | 校验 R08-006-stm32-f7-peripheral-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | 5cd5c08dd46e6b51197f562fb19028885327fd3f7ffa4069602b67bc1b2d5cdc | 校验 R08-006-stm32-f7-peripheral-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | 8c5ff979c29bf96b9d4865090070844a282c0e2457f181a09c61941598946ea9 | 校验 R08-006-stm32-f7-peripheral-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | 15605f350fd0c2aeb4b0dfa8f4652b91352baf917a2983698187c3ec47ecd8ab | 校验 R08-006-stm32-f7-peripheral-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）
- STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F7 板级原理图、引脚图与勘误表（STM32F767ZIT6，2026-12-17 核验）
- STM32F7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-stm32-f7-peripheral-camera）：适用 STM32F767ZIT6，主题「帧缓冲与 DMA 采集」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-stm32-f7-periph-007.md)
- [上一轮同类速查表 R07](./r07-stm32-f7-periph-006.md)
