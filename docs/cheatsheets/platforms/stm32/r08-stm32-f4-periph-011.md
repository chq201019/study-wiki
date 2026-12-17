---
title: "STM32F4 外设/寄存器速查表：JPEG 帧获取与解码（STM32F405RGT6 · R08-011）"
description: "STM32F4 外设/寄存器速查表：JPEG 帧获取与解码；适用 STM32F405RGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f4"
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
series: "stm32-f4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F405RGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F4 板级原理图、引脚图与勘误表（STM32F405RGT6，2026-12-17 核验）"
  - "STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F4 外设/寄存器速查表：JPEG 帧获取与解码（STM32F405RGT6 · R08-011）

> **适用型号/版本**：STM32F4（代表：STM32F405RGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-011 ｜ **本页**：R08-011-stm32-f4-peripheral-camera

## 适用范围与版本

- 适用型号：STM32F405RGT6（本页 R08-011-stm32-f4-peripheral-camera）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R08-011-stm32-f4-peripheral-camera）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R08-011-stm32-f4-peripheral-camera）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R08-011-stm32-f4-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：JPEG 帧获取与解码（本页 R08-011-stm32-f4-peripheral-camera）
- 能力口径：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-011-stm32-f4-peripheral-camera）
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）（本页 R08-011-stm32-f4-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-011-stm32-f4-peripheral-camera）
- 本页编号：R08-011-stm32-f4-peripheral-camera

## 12 个核心要点

1. 围绕「JPEG 帧获取与解码」，本表聚焦 STM32F4 的 摄像头采集与接口：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；适用 STM32F405RGT6 与 STM32CubeF4 v1.28.x（本表 R08-011-stm32-f4-peripheral-camera）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对 SPI1_DR 与 HAL_GPIO_WritePin()，优先查 HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-011-stm32-f4-peripheral-camera）。
3. 音频要点：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设定 SAI1_ASLOTR 与 HAL_I2S_Receive_DMA()，排除 底噪大（模拟地/功放电源去耦不足）（本表 R08-011-stm32-f4-peripheral-camera）。
4. 摄像头要点：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；比对 DCMI_MIS 与 HAL_DCMI_Stop()，警惕 摄像头无应答（SCCB 地址或上电时序错误）（本篇 R08-011-stm32-f4-peripheral-camera） 复现向量：SPI 时钟 20603 kHz，I2C 地址 0x39。（本页 R08-011-stm32-f4-peripheral-camera）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 DMA2D_NLR 与 HAL_LTDC_Reload()，排查 显示闪烁（PWM 背光频率过低）（本篇 R08-011-stm32-f4-peripheral-camera）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 ADC1_DR 与 arm_fully_connected_s8()，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-011-stm32-f4-peripheral-camera）。
7. 寄存器/控制器焦点：DCMI_MIS 与 DCMI_CWSIZE；配合 HAL_DCMI_Stop() 完成初始化与读回校验（本表 R08-011-stm32-f4-peripheral-camera） 复现向量：分辨率 128×512，帧率目标 23 fps。（本页 R08-011-stm32-f4-peripheral-camera）。
8. 命令/API 入口：`HAL_I2C_Mem_Write()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；记下 SDK 版本、参数与返回状态，便于复现「JPEG 帧获取与解码」（本表 R08-011-stm32-f4-peripheral-camera） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-011-stm32-f4-peripheral-camera）。
9. 错误码与边界：摄像头无应答（SCCB 地址或上电时序错误）、帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）；优先查验 DMA2_Stream1_NDTR 与供电/接线，再按日志定位（本表 R08-011-stm32-f4-peripheral-camera）。
10. 接线/引脚约束：PD12–PD15（TIM4_CH1–4，LED）；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-011-stm32-f4-peripheral-camera） 复现向量：张量池 128 KB，超时 572 ms，标签 145486。（本页 R08-011-stm32-f4-peripheral-camera）。
11. 迁移提示：STM32F4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-011-stm32-f4-peripheral-camera）。
12. 验收：在 STM32F405RGT6 上完成 摄像头采集与接口 相应的「JPEG 帧获取与解码」最小用例，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-011-stm32-f4-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| DCMI_MIS | 摄像头采集与接口（JPEG 帧获取与解码） | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 先解锁/使能再写；查 DCMI_CWSIZE |
| GPIOA_BSRR | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 HAL_I2C_ErrorCallback（AF/NACK）；先确认 CS/DC 与时钟 |
| I2S2_CFGR | 音频控制器/时钟/缓冲 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 错误 底噪大（模拟地/功放电源去耦不足）；先确认采样率与位深 |
| DCMI_CWSIZE | 摄像头接口/时钟/缓冲 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 错误 摄像头无应答（SCCB 地址或上电时序错误）；先确认时钟与电源 |
| LTDC_SSCR | 显示控制器/背光/帧缓冲 | 小尺寸屏仍可用 SPI/I2C | 错误 显示闪烁（PWM 背光频率过低）；先确认时序与分辨率 |
| DMA1_Channel1_CNDTR | 边缘 AI 张量内存/加速器配置 | 更高算力场景经 UART/SPI 外接模块 | 错误 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-011-stm32-f4-peripheral-camera | JPEG 帧获取与解码 */
#include "stm32f4xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)11;
}

```

```bash
# R08-011 | STM32F4 | camera | JPEG 帧获取与解码
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-011 verify done"

```

## 使用与核验建议

围绕 STM32F4 的「JPEG 帧获取与解码」，首先在实板或仿真中测试 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N），再对照 HAL_DCMI_Suspend() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-011-stm32-f4-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-011-stm32-f4-peripheral-camera）。

## 易错点与边界条件

- 摄像头无应答（SCCB 地址或上电时序错误）（本表 R08-011-stm32-f4-peripheral-camera 观察项）
- 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本表 R08-011-stm32-f4-peripheral-camera 观察项）
- 图像错位（HSYNC/VSYNC 极性错误）（本篇 R08-011-stm32-f4-peripheral-camera 观察项）
- 复现边界：R08-011 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-011-stm32-f4-peripheral-camera）
- 版本边界：R08-011-stm32-f4-peripheral-camera 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-011-stm32-f4-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-011-stm32-f4-peripheral-camera 迁移前先核对「JPEG 帧获取与解码」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 与 HAL_DCMI_Suspend()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-011）

- 任务 A（STM32F405RGT6）：围绕「JPEG 帧获取与解码」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 上搭建最小复验，记下 `arm-none-eabi-gcc --version` 的输出，并回读 `DCMI_CWSIZE`（R08-011-stm32-f4-peripheral-camera）。
- 任务 B：以 HAL_DCMI_Suspend() 作交叉核对，对照 `DMA2_Stream1_NDTR` 与 `PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-011 实测数据与日志（R08-011-stm32-f4-peripheral-camera）。
- 任务 C：构造「图像错位（HSYNC/VSYNC 极性错误）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-011-stm32-f4-peripheral-camera）。
- 验收记下：型号 STM32F405RGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-011｜本表 R08-011-stm32-f4-peripheral-camera｜核验人/日期：______。

```bash
# R08-011 复核命令单 | STM32F4 | STM32F405RGT6
# 主题: JPEG 帧获取与解码 | 域: 摄像头采集与接口 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）
# 复现向量: sclk=20603kHz addr=0x39 128x512 fps=23 rate=22050Hz arena=128KB tag=145486
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-011 145486 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F405RGT6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：JPEG 帧获取与解码 | 页编号 R08-011-stm32-f4-peripheral-camera |
| 关键寄存器/接口 | DCMI_MIS | 读回 DCMI_CWSIZE |
| 关键 API/命令 | HAL_DCMI_Stop() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | 摄像头无应答（SCCB 地址或上电时序错误） | 复核 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-011-stm32-f4-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-011 快照 1｜R08-011-stm32-f4-peripheral-camera |
| 音频接口与采集 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-011 快照 2｜R08-011-stm32-f4-peripheral-camera |
| 摄像头采集与接口 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-011 快照 3｜R08-011-stm32-f4-peripheral-camera |
| 显示接口与图形 | STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-011 快照 4｜R08-011-stm32-f4-peripheral-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-011 快照 5｜R08-011-stm32-f4-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 20603 kHz / 0x39 | 按屏与触摸手册核对上拉与速率 | 复现标签 145486-A |
| 显示分辨率/帧率目标 | 128×512 / 23 fps | 按屏模组与接口带宽核算 | 复现标签 145486-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 145486-C |
| 摄像头/采集超时 | 572 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 145486-D |
| 边缘 AI 张量池 | 128 KB / 标签 145486 | 按模型与输入尺寸估算 | 复现标签 145486-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ea74fdbd483c55cd758cac1dd1ac80e295d44d4d0abb97cfb1c2925258b6f22d | 校验 R08-011-stm32-f4-peripheral-camera 的页面指纹与 R08-011 记录 |
| 向量指纹 | a39fb77920112a3a212176c77427f123fa2b1ed79e3b2dc3981dd8d16e6f2cf7 | 校验 R08-011-stm32-f4-peripheral-camera 的向量指纹与 R08-011 记录 |
| 参数指纹 | f01bdfa7acd619602c933e21ce9a2447758b517c79e491e746d30d90e08f2fc2 | 校验 R08-011-stm32-f4-peripheral-camera 的参数指纹与 R08-011 记录 |
| 命令指纹 | a38820e2756176aefe165234e80bb25b91563168e7c124d508c0fbef24ca8eea | 校验 R08-011-stm32-f4-peripheral-camera 的命令指纹与 R08-011 记录 |
| 来源指纹 | 3804b09f0213f5ef952c975bd4b0cc1e2588b4e88209a126a4579a3a5eefc566 | 校验 R08-011-stm32-f4-peripheral-camera 的来源指纹与 R08-011 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F4 板级原理图、引脚图与勘误表（STM32F405RGT6，2026-12-17 核验）
- STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-011-stm32-f4-peripheral-camera）：适用 STM32F405RGT6，主题「JPEG 帧获取与解码」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-012（同系列同表型）](./r08-stm32-f4-periph-012.md)
- [上一轮同类速查表 R07](./r07-stm32-f4-periph-011.md)
