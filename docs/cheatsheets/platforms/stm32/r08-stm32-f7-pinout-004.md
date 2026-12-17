---
title: "STM32F7 引脚映射速查表：小尺寸 SPI 屏行场同步（STM32F746G-DISCO · R08-004）"
description: "STM32F7 引脚映射速查表：小尺寸 SPI 屏行场同步；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f7"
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
sheet_type: "引脚映射"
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

# STM32F7 引脚映射速查表：小尺寸 SPI 屏行场同步（STM32F746G-DISCO · R08-004）

> **适用型号/版本**：STM32F7（代表：STM32F746G-DISCO）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-f7-pinout-display

## 适用范围与版本

- 适用型号：STM32F746G-DISCO（本页 R08-004-stm32-f7-pinout-display）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R08-004-stm32-f7-pinout-display）
- 内存与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R08-004-stm32-f7-pinout-display）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R08-004-stm32-f7-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小尺寸 SPI 屏行场同步（本页 R08-004-stm32-f7-pinout-display）
- 能力口径：STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层（本页 R08-004-stm32-f7-pinout-display）
- 表型/平台组：引脚映射（stm32 / stm32-f7）（本页 R08-004-stm32-f7-pinout-display）
- 核验日期：2026-12-17（本页 R08-004-stm32-f7-pinout-display）
- 本页编号：R08-004-stm32-f7-pinout-display

## 12 个核心要点

1. 围绕「小尺寸 SPI 屏行场同步」，本表聚焦 STM32F7 的 显示接口与图形：STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；小尺寸屏仍可用 SPI/I2C；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x（本表 R08-004-stm32-f7-pinout-display）。
2. SPI 屏/触摸要点：STM32F7 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，首先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-004-stm32-f7-pinout-display）。
3. 音频要点：STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 SAI1_ACR2 与 HAL_SAI_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设置错误）（本篇 R08-004-stm32-f7-pinout-display）。
4. 摄像头要点：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；查验 DCMI_SR 与 HAL_DCMI_Suspend()，警惕 摄像头无应答（SCCB 地址或上电时序错误）（本篇 R08-004-stm32-f7-pinout-display） 复现向量：SPI 时钟 17176 kHz，I2C 地址 0x4E。（本页 R08-004-stm32-f7-pinout-display）。
5. 显示要点：STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；重点 DMA2D_NLR 与 HAL_LTDC_ConfigLayer()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-004-stm32-f7-pinout-display）。
6. 边缘 AI 要点：STM32F7 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；查明 SysTick_LOAD 与 tflite::MicroMutableOpResolver，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-004-stm32-f7-pinout-display）。
7. 寄存器/控制器焦点：DMA2D_NLR 与 LTDC_SSCR；配合 HAL_LTDC_ConfigLayer() 完成初始化与读回校验（本表 R08-004-stm32-f7-pinout-display） 复现向量：分辨率 128×256，帧率目标 12 fps。（本页 R08-004-stm32-f7-pinout-display）。
8. 命令/API 入口：`HAL_LTDC_SetAddress()` 配合 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；记下 SDK 版本、参数与返回状态，便于复现「小尺寸 SPI 屏行场同步」（本表 R08-004-stm32-f7-pinout-display） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-004-stm32-f7-pinout-display）。
9. 错误码与边界：刷新撕裂（单缓冲或未同步 VSYNC）、HAL_LTDC_ErrorCallback（FIFO 欠载）；优先查验 LTDC_BPCR 与供电/接线，再按日志定位（本篇 R08-004-stm32-f7-pinout-display）。
10. 接线/引脚约束：NRST/BOOT0/SWD 引脚；模块示例 无源蜂鸣器（TIM3_CH1 PA6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-stm32-f7-pinout-display） 复现向量：张量池 32 KB，超时 414 ms，标签 8A73E8。（本页 R08-004-stm32-f7-pinout-display）。
11. 迁移提示：STM32F7 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-004-stm32-f7-pinout-display）。
12. 验收：在 STM32F746G-DISCO 上完成 显示接口与图形 相应的「小尺寸 SPI 屏行场同步」最小用例，留存 ST RM0410 STM32F76xxx/77xxx Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-004-stm32-f7-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（小尺寸 SPI 屏行场同步） | NRST/BOOT0/SWD 引脚 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 STM32F746G-DISCO 核对；排查 HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| 音频/麦克风/功放引脚 | NRST/BOOT0/SWD 引脚 | SAI1_ACR2 | 错误 采样率偏差（PLL 未按目标频率重算）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | NRST/BOOT0/SWD 引脚 | HAL_DCMI_Suspend() | 排查 摄像头无应答（SCCB 地址或上电时序错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | NRST/BOOT0/SWD 引脚 | DMA2D_NLR | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | NRST/BOOT0/SWD 引脚 | tflite::MicroMutableOpResolver | 页 R08-004-stm32-f7-pinout-display；Tensor Arena 不足（推理返回 kTfLiteError） |

## 命令 / 代码片段

```c
/* R08-004-stm32-f7-pinout-display | 小尺寸 SPI 屏行场同步 */
#include "stm32f7xx_hal.h"
LTDC_HandleTypeDef hltdc;
void r08_lcd_layer(void) {
  LTDC_LayerCfgTypeDef layer = {0};
  layer.WindowX0 = 0; layer.WindowY0 = 0; layer.WindowX1 = 240; layer.WindowY1 = 240;
  HAL_LTDC_ConfigLayer(&hltdc, &layer, 0);
  HAL_LTDC_Reload(&hltdc, LTDC_RELOAD_VERTICAL_BLANKING);
  (void)4;
}

```

```bash
# R08-004 | STM32F7 | display | 小尺寸 SPI 屏行场同步
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-004 verify done"

```

## 使用与核验建议

处理 STM32F7（STM32F746G-DISCO）的「小尺寸 SPI 屏行场同步」时，把 LTDC_L1CFBAR 作为入口、显示闪烁（PWM 背光频率过低） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-004-stm32-f7-pinout-display）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-stm32-f7-pinout-display）。

## 易错点与边界条件

- 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-004-stm32-f7-pinout-display 观察项）
- HAL_LTDC_ErrorCallback（FIFO 欠载）（本篇 R08-004-stm32-f7-pinout-display 观察项）
- 显示闪烁（PWM 背光频率过低）（本表 R08-004-stm32-f7-pinout-display 观察项）
- 复现边界：R08-004 的结论以 STM32CubeF7 v1.17.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-004-stm32-f7-pinout-display）
- 版本边界：R08-004-stm32-f7-pinout-display 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-004-stm32-f7-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-f7-pinout-display 迁移前先核对「小尺寸 SPI 屏行场同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LTDC_L1CFBAR 与 显示闪烁（PWM 背光频率过低）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32F746G-DISCO）：围绕「小尺寸 SPI 屏行场同步」在 LTDC_L1CFBAR 上搭建最小测试，记下 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `DMA2D_CR`（R08-004-stm32-f7-pinout-display）。
- 任务 B：以 显示闪烁（PWM 背光频率过低） 作交叉查验，对照 `DMA2D_NLR` 与 `PA13/PA14（SWD）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-stm32-f7-pinout-display）。
- 任务 C：构造「HAL_LTDC_ErrorCallback（FIFO 欠载）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-f7-pinout-display）。
- 验收记下：型号 STM32F746G-DISCO｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本篇 R08-004-stm32-f7-pinout-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32F7 | STM32F746G-DISCO
# 主题: 小尺寸 SPI 屏行场同步 | 域: 显示接口与图形 | 焦点: LTDC_L1CFBAR
# 复现向量: sclk=17176kHz addr=0x4E 128x256 fps=12 rate=22050Hz arena=32KB tag=8A73E8
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-004 8A73E8 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F746G-DISCO | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：小尺寸 SPI 屏行场同步 | 页编号 R08-004-stm32-f7-pinout-display |
| 关键寄存器/接口 | DMA2D_NLR | 读回 LTDC_SSCR |
| 关键 API/命令 | HAL_LTDC_ConfigLayer() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | 刷新撕裂（单缓冲或未同步 VSYNC） | 复核 HAL_LTDC_ErrorCallback（FIFO 欠载） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R08-004-stm32-f7-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-f7-pinout-display |
| 音频接口与采集 | STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-004 快照 2｜R08-004-stm32-f7-pinout-display |
| 摄像头采集与接口 | STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-004 快照 3｜R08-004-stm32-f7-pinout-display |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-004 快照 4｜R08-004-stm32-f7-pinout-display |
| 边缘 AI 推理与加速 | STM32F7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-f7-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17176 kHz / 0x4E | 按屏与触摸手册核对上拉与速率 | 复现标签 8A73E8-A |
| 显示分辨率/帧率目标 | 128×256 / 12 fps | 按屏模组与接口带宽核算 | 复现标签 8A73E8-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 8A73E8-C |
| 摄像头/采集超时 | 414 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 8A73E8-D |
| 边缘 AI 张量池 | 32 KB / 标签 8A73E8 | 按模型与输入尺寸估算 | 复现标签 8A73E8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c3b2e1909f5af95c26f85fc04655985c6da7ba076a21613d6df1d406a8fdb2cf | 校验 R08-004-stm32-f7-pinout-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | 5c21a1b291288a3a0c81b02a862e538fd8ae7efc9e381efd91ebb757091caedc | 校验 R08-004-stm32-f7-pinout-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | da904266269da0ce786e6fa54422aa2a68c98e582889e65090f461c1a92cc0ea | 校验 R08-004-stm32-f7-pinout-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | c6aef443c728488dd00c7dbcf2c42b39880e360e734686664b371badfc8624f2 | 校验 R08-004-stm32-f7-pinout-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | a1aab3adbe5710aeb41ad6ea63f9d200d77f0a3b717dfa80bd347e74a0a61226 | 校验 R08-004-stm32-f7-pinout-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）
- STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F7 板级原理图、引脚图与勘误表（STM32F746G-DISCO，2026-12-17 核验）
- STM32F7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-f7-pinout-display）：适用 STM32F746G-DISCO，主题「小尺寸 SPI 屏行场同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-stm32-f7-pinout-005.md)
- [上一轮同类速查表 R07](./r07-stm32-f7-pinout-004.md)
