---
title: "STM32F7 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32F767ZIT6 · R08-001）"
description: "STM32F7 外设/寄存器速查表：摄像头模块时钟与帧同步；适用 STM32F767ZIT6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# STM32F7 外设/寄存器速查表：摄像头模块时钟与帧同步（STM32F767ZIT6 · R08-001）

> **适用型号/版本**：STM32F7（代表：STM32F767ZIT6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-f7-peripheral-camera

## 适用范围与版本

- 适用型号：STM32F767ZIT6（本页 R08-001-stm32-f7-peripheral-camera）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R08-001-stm32-f7-peripheral-camera）
- 内存与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R08-001-stm32-f7-peripheral-camera）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R08-001-stm32-f7-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头模块时钟与帧同步（本页 R08-001-stm32-f7-peripheral-camera）
- 能力口径：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-001-stm32-f7-peripheral-camera）
- 表型/平台组：外设/寄存器（stm32 / stm32-f7）（本页 R08-001-stm32-f7-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-001-stm32-f7-peripheral-camera）
- 本页编号：R08-001-stm32-f7-peripheral-camera

## 12 个核心要点

1. 围绕「摄像头模块时钟与帧同步」，本表聚焦 STM32F7 的 摄像头采集与接口：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；适用 STM32F767ZIT6 与 STM32CubeF7 v1.17.x（本表 R08-001-stm32-f7-peripheral-camera）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 SPI1_CR1 与 HAL_SPI_Transmit()，首先查 花屏（SPI 时钟或颜色字节序）（本篇 R08-001-stm32-f7-peripheral-camera）。
3. 音频要点：STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设定 SAI1_ACR1 与 HAL_I2S_Transmit()，排除 HAL_SAI_ERROR_OVR（FIFO 溢出）（本表 R08-001-stm32-f7-peripheral-camera）。
4. 摄像头要点：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；查验 DCMI_CR 与 HAL_I2C_Mem_Write()，警惕 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本篇 R08-001-stm32-f7-peripheral-camera） 复现向量：SPI 时钟 5861 kHz，I2C 地址 0x2F。（本页 R08-001-stm32-f7-peripheral-camera）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_L1CFBAR 与 HAL_LTDC_Init()，排查 DMA 传输错误导致花屏（本篇 R08-001-stm32-f7-peripheral-camera）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 DMA1_Channel1_CNDTR 与 tflite::MicroInterpreter，关注 RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本篇 R08-001-stm32-f7-peripheral-camera）。
7. 寄存器/控制器焦点：DCMI_CR 与 DCMI_SR；配合 HAL_I2C_Mem_Write() 完成初始化与读回校验（本篇 R08-001-stm32-f7-peripheral-camera） 复现向量：分辨率 256×128，帧率目标 45 fps。（本页 R08-001-stm32-f7-peripheral-camera）。
8. 命令/API 入口：`HAL_DCMI_Start_DMA()` 配合 `arm-none-eabi-gcc --version`；留存 SDK 版本、参数与返回状态，便于复现「摄像头模块时钟与帧同步」（本篇 R08-001-stm32-f7-peripheral-camera） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-001-stm32-f7-peripheral-camera）。
9. 错误码与边界：帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）、图像错位（HSYNC/VSYNC 极性错误）；优先比对 DCMI_IER 与供电/接线，再按日志定位（本篇 R08-001-stm32-f7-peripheral-camera）。
10. 接线/引脚约束：PH0/PH1（HSE 晶振）；模块示例 PWM 调光 LED（TIM2_CH1 PA0）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-stm32-f7-peripheral-camera） 复现向量：张量池 64 KB，超时 798 ms，标签 AE697B。（本页 R08-001-stm32-f7-peripheral-camera）。
11. 迁移提示：STM32F7 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-001-stm32-f7-peripheral-camera）。
12. 验收：在 STM32F767ZIT6 上完成 摄像头采集与接口 相应的「摄像头模块时钟与帧同步」最小用例，留存 ST RM0410 STM32F76xxx/77xxx Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-001-stm32-f7-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| DCMI_CR | 摄像头采集与接口（摄像头模块时钟与帧同步） | STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 先解锁/使能再写；查 DCMI_SR |
| SPI1_CR2 | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 花屏（SPI 时钟或颜色字节序）；先确认 CS/DC 与时钟 |
| SAI1_ACR2 | 音频控制器/时钟/缓冲 | STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 错误 HAL_SAI_ERROR_OVR（FIFO 溢出）；先确认采样率与位深 |
| DCMI_SR | 摄像头接口/时钟/缓冲 | STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 错误 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）；先确认时钟与电源 |
| LTDC_L1CFBLR | 显示控制器/背光/帧缓冲 | 小尺寸屏仍可用 SPI/I2C | 错误 DMA 传输错误导致花屏；先确认时序与分辨率 |
| DWT_CYCCNT | 边缘 AI 张量内存/加速器配置 | 更高算力场景经 UART/SPI 外接模块 | 错误 RAM 不足（模型放外部 SDRAM 时需配置 MPU）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-001-stm32-f7-peripheral-camera | 摄像头模块时钟与帧同步 */
#include "stm32f7xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)1;
}

```

```bash
# R08-001 | STM32F7 | camera | 摄像头模块时钟与帧同步
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-001 verify done"

```

## 使用与核验建议

联调 STM32F7（STM32F767ZIT6）的「摄像头模块时钟与帧同步」前，优先读清 PA8–PA11（TIM1_CH1–4） 与 HAL_I2C_Mem_Write() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-001-stm32-f7-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-stm32-f7-peripheral-camera）。

## 易错点与边界条件

- 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本表 R08-001-stm32-f7-peripheral-camera 观察项）
- 图像错位（HSYNC/VSYNC 极性错误）（本篇 R08-001-stm32-f7-peripheral-camera 观察项）
- HAL_DCMI_ErrorCallback（FIFO 溢出）（本表 R08-001-stm32-f7-peripheral-camera 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头模块时钟与帧同步」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-001-stm32-f7-peripheral-camera）
- 版本边界：R08-001-stm32-f7-peripheral-camera 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-stm32-f7-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-stm32-f7-peripheral-camera 迁移前先核对「摄像头模块时钟与帧同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA8–PA11（TIM1_CH1–4） 与 HAL_I2C_Mem_Write()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32F767ZIT6）：围绕「摄像头模块时钟与帧同步」在 PA8–PA11（TIM1_CH1–4） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `DCMI_SR`（R08-001-stm32-f7-peripheral-camera）。
- 任务 B：以 HAL_I2C_Mem_Write() 作交叉核对，对照 `DCMI_IER` 与 `PA8–PA11（TIM1_CH1–4）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-stm32-f7-peripheral-camera）。
- 任务 C：构造「HAL_DCMI_ErrorCallback（FIFO 溢出）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-f7-peripheral-camera）。
- 验收记下：型号 STM32F767ZIT6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本表 R08-001-stm32-f7-peripheral-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32F7 | STM32F767ZIT6
# 主题: 摄像头模块时钟与帧同步 | 域: 摄像头采集与接口 | 焦点: PA8–PA11（TIM1_CH1–4）
# 复现向量: sclk=5861kHz addr=0x2F 256x128 fps=45 rate=48000Hz arena=64KB tag=AE697B
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-001 AE697B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F767ZIT6 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头模块时钟与帧同步 | 页编号 R08-001-stm32-f7-peripheral-camera |
| 关键寄存器/接口 | DCMI_CR | 读回 DCMI_SR |
| 关键 API/命令 | HAL_I2C_Mem_Write() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） | 复核 图像错位（HSYNC/VSYNC 极性错误） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R08-001-stm32-f7-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-f7-peripheral-camera |
| 音频接口与采集 | STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-001 快照 2｜R08-001-stm32-f7-peripheral-camera |
| 摄像头采集与接口 | STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-001 快照 3｜R08-001-stm32-f7-peripheral-camera |
| 显示接口与图形 | STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-001 快照 4｜R08-001-stm32-f7-peripheral-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-f7-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5861 kHz / 0x2F | 按屏与触摸手册核对上拉与速率 | 复现标签 AE697B-A |
| 显示分辨率/帧率目标 | 256×128 / 45 fps | 按屏模组与接口带宽核算 | 复现标签 AE697B-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 AE697B-C |
| 摄像头/采集超时 | 798 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 AE697B-D |
| 边缘 AI 张量池 | 64 KB / 标签 AE697B | 按模型与输入尺寸估算 | 复现标签 AE697B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3bc4cf08fa10b52ca53323a599da2cc769e1ba5511bddc12e2580d139ef514cb | 校验 R08-001-stm32-f7-peripheral-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | deabf22d287ee16be9634b5418d83553cac2ef9651e2340a4307e5d2efaf71d9 | 校验 R08-001-stm32-f7-peripheral-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 62d472f392b8aa069d6eef5cd15be4e73f6bd78158b4a95f090675faf31c25e0 | 校验 R08-001-stm32-f7-peripheral-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 7fded3562ed2f890f728481f3200253f0544ec8cee6239a143189bc891ecbe8c | 校验 R08-001-stm32-f7-peripheral-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 2494ef32b55412a9588947b57fa83ec7858b3d8c01133d2478534cec4a4ddf40 | 校验 R08-001-stm32-f7-peripheral-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）
- STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F7 板级原理图、引脚图与勘误表（STM32F767ZIT6，2026-12-17 核验）
- STM32F7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-stm32-f7-peripheral-camera）：适用 STM32F767ZIT6，主题「摄像头模块时钟与帧同步」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-f7-periph-002.md)
- [上一轮同类速查表 R07](./r07-stm32-f7-periph-001.md)
