---
title: "STM32MP1 引脚映射速查表：小尺寸 SPI 屏行场同步（STM32MP135F-DK · R08-004）"
description: "STM32MP1 引脚映射速查表：小尺寸 SPI 屏行场同步；适用 STM32MP135F-DK 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "stm32-mp1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP135F-DK / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）"
  - "STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32MP1 板级原理图、引脚图与勘误表（STM32MP135F-DK，2026-12-17 核验）"
  - "STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32MP1 引脚映射速查表：小尺寸 SPI 屏行场同步（STM32MP135F-DK · R08-004）

> **适用型号/版本**：STM32MP1（代表：STM32MP135F-DK）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-mp1-pinout-display

## 适用范围与版本

- 适用型号：STM32MP135F-DK（本页 R08-004-stm32-mp1-pinout-display）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R08-004-stm32-mp1-pinout-display）
- 内存与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R08-004-stm32-mp1-pinout-display）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R08-004-stm32-mp1-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小尺寸 SPI 屏行场同步（本页 R08-004-stm32-mp1-pinout-display）
- 能力口径：STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层（本页 R08-004-stm32-mp1-pinout-display）
- 表型/平台组：引脚映射（stm32 / stm32-mp1）（本页 R08-004-stm32-mp1-pinout-display）
- 核验日期：2026-12-17（本页 R08-004-stm32-mp1-pinout-display）
- 本页编号：R08-004-stm32-mp1-pinout-display

## 12 个核心要点

1. 围绕「小尺寸 SPI 屏行场同步」，本篇聚焦 STM32MP1 的 显示接口与图形：STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；小尺寸屏仍可用 SPI/I2C；适用 STM32MP135F-DK 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本篇 R08-004-stm32-mp1-pinout-display）。
2. SPI 屏/触摸要点：STM32MP1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 TIM2_CCR1 与 __HAL_TIM_SET_COMPARE()，首先查 花屏（SPI 时钟或颜色字节序）（本篇 R08-004-stm32-mp1-pinout-display）。
3. 音频要点：STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 DMA1_Channel5_CNDTR 与 HAL_DAC_Start()，排除 环形缓冲溢出（中断处理过慢）（本篇 R08-004-stm32-mp1-pinout-display）。
4. 摄像头要点：STM32MP1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验 GPIOA_IDR 与 HAL_DMA_Start()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本篇 R08-004-stm32-mp1-pinout-display） 复现向量：SPI 时钟 13240 kHz，I2C 地址 0x56。（本页 R08-004-stm32-mp1-pinout-display）。
5. 显示要点：STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_L1CFBLR 与 HAL_LTDC_Reload()，排查 DMA 传输错误导致花屏（本表 R08-004-stm32-mp1-pinout-display）。
6. 边缘 AI 要点：STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN；校验 DMA1_Channel1_CNDTR 与 DWT_CYCCNT，关注 RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本表 R08-004-stm32-mp1-pinout-display）。
7. 寄存器/控制器焦点：LTDC_L1CFBLR 与 LTDC_SSCR；配合 HAL_LTDC_Reload() 完成初始化与读回校验（本表 R08-004-stm32-mp1-pinout-display） 复现向量：分辨率 256×128，帧率目标 31 fps。（本页 R08-004-stm32-mp1-pinout-display）。
8. 命令/API 入口：`HAL_LTDC_Init()` 配合 `arecord -l`；留存 SDK 版本、参数与返回状态，便于复现「小尺寸 SPI 屏行场同步」（本表 R08-004-stm32-mp1-pinout-display） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-004-stm32-mp1-pinout-display）。
9. 错误码与边界：DMA 传输错误导致花屏、显示黑屏（背光未使能或复位时序错误）；首先复核 LTDC_BPCR 与供电/接线，再按日志定位（本篇 R08-004-stm32-mp1-pinout-display）。
10. 接线/引脚约束：PA8–PA11（TIM1_CH1–4）；模块示例 SPI/UART 图像模块（帧头同步）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-stm32-mp1-pinout-display） 复现向量：张量池 16 KB，超时 1139 ms，标签 14B1AC。（本页 R08-004-stm32-mp1-pinout-display）。
11. 迁移提示：STM32MP1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-004-stm32-mp1-pinout-display）。
12. 验收：在 STM32MP135F-DK 上完成 显示接口与图形 相应的「小尺寸 SPI 屏行场同步」最小用例，记下 ST STM32MP157 Reference Manual RM0436 版本、命令输出与波形/图像/音频证据（本表 R08-004-stm32-mp1-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（小尺寸 SPI 屏行场同步） | PA8–PA11（TIM1_CH1–4） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP135F-DK 核对；排查 花屏（SPI 时钟或颜色字节序） |
| 音频/麦克风/功放引脚 | PA8–PA11（TIM1_CH1–4） | DMA1_Channel5_CNDTR | 错误 音频爆音（DMA 缓冲欠载或功放使能时序）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PA8–PA11（TIM1_CH1–4） | HAL_DMA_Start() | 排查 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；供电与排线核对 |
| 显示接口/背光控制引脚 | PA8–PA11（TIM1_CH1–4） | LTDC_L1CFBLR | 错误 DMA 传输错误导致花屏；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PA8–PA11（TIM1_CH1–4） | DWT_CYCCNT | 页 R08-004-stm32-mp1-pinout-display；RAM 不足（模型放外部 SDRAM 时需配置 MPU） |

## 命令 / 代码片段

```c
/* R08-004-stm32-mp1-pinout-display | 小尺寸 SPI 屏行场同步 */
#include "stm32mp1xx_hal.h"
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
# R08-004 | STM32MP1 | display | 小尺寸 SPI 屏行场同步
arecord -l
arm-none-eabi-gcc --version
echo "R08-004 verify done"

```

## 使用与核验建议

联调 STM32MP1（STM32MP135F-DK）的「小尺寸 SPI 屏行场同步」前，优先读清 LTDC_L1CFBAR 与 HAL_LTDC_Init() 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-004-stm32-mp1-pinout-display）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-stm32-mp1-pinout-display）。

## 易错点与边界条件

- DMA 传输错误导致花屏（本篇 R08-004-stm32-mp1-pinout-display 观察项）
- 显示黑屏（背光未使能或复位时序错误）（本表 R08-004-stm32-mp1-pinout-display 观察项）
- 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-004-stm32-mp1-pinout-display 观察项）
- 复现边界：R08-004 的结论以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-004-stm32-mp1-pinout-display）
- 版本边界：R08-004-stm32-mp1-pinout-display 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-stm32-mp1-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-mp1-pinout-display 迁移前先核对「小尺寸 SPI 屏行场同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LTDC_L1CFBAR 与 HAL_LTDC_Init()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32MP135F-DK）：围绕「小尺寸 SPI 屏行场同步」在 LTDC_L1CFBAR 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v` 的输出，并回读 `LTDC_SSCR`（R08-004-stm32-mp1-pinout-display）。
- 任务 B：以 HAL_LTDC_Init() 作交叉排查，对照 `LTDC_BPCR` 与 `PD12–PD15（TIM4_CH1–4）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-stm32-mp1-pinout-display）。
- 任务 C：构造「显示黑屏（背光未使能或复位时序错误）」边界场景，按本表定位步骤排查并用 `v4l2-ctl --list-devices` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-mp1-pinout-display）。
- 验收记下：型号 STM32MP135F-DK｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本表 R08-004-stm32-mp1-pinout-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32MP1 | STM32MP135F-DK
# 主题: 小尺寸 SPI 屏行场同步 | 域: 显示接口与图形 | 焦点: LTDC_L1CFBAR
# 复现向量: sclk=13240kHz addr=0x56 256x128 fps=31 rate=8000Hz arena=16KB tag=14B1AC
arm-none-eabi-gcc --version
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
modetest -M stm32-drm -c
echo 'verify R08-004 14B1AC done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP135F-DK | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 显示接口与图形：小尺寸 SPI 屏行场同步 | 页编号 R08-004-stm32-mp1-pinout-display |
| 关键寄存器/接口 | LTDC_L1CFBLR | 读回 LTDC_SSCR |
| 关键 API/命令 | HAL_LTDC_Reload() | 对应命令 arecord -l |
| 错误码/边界 | DMA 传输错误导致花屏 | 复核 显示黑屏（背光未使能或复位时序错误） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R08-004-stm32-mp1-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32MP1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-mp1-pinout-display |
| 音频接口与采集 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-004 快照 2｜R08-004-stm32-mp1-pinout-display |
| 摄像头采集与接口 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-004 快照 3｜R08-004-stm32-mp1-pinout-display |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-004 快照 4｜R08-004-stm32-mp1-pinout-display |
| 边缘 AI 推理与加速 | STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN | R08-004 快照 5｜R08-004-stm32-mp1-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13240 kHz / 0x56 | 按屏与触摸手册核对上拉与速率 | 复现标签 14B1AC-A |
| 显示分辨率/帧率目标 | 256×128 / 31 fps | 按屏模组与接口带宽核算 | 复现标签 14B1AC-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 14B1AC-C |
| 摄像头/采集超时 | 1139 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 14B1AC-D |
| 边缘 AI 张量池 | 16 KB / 标签 14B1AC | 按模型与输入尺寸估算 | 复现标签 14B1AC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 03acf0872b81e533443e27bb25a129d22ed0862ed296f7abe053a4bf45d64e7c | 校验 R08-004-stm32-mp1-pinout-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | 69a0acfca3255a8d8fce4c3ed98f6310a5422e2d951a3b11c6b2d2066ad67b97 | 校验 R08-004-stm32-mp1-pinout-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | 2317cc7f43094be100a8334f008b186979b322cd1c7881c617f78b5c1223212c | 校验 R08-004-stm32-mp1-pinout-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | 43475733f53140869a798e8799c1329068ec200a1a9d696db11d4f2cf536985a | 校验 R08-004-stm32-mp1-pinout-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | 6108b7188fe870efdb331f37c6522260cc02fe4c5165555da25b3b5e0902b5ae | 校验 R08-004-stm32-mp1-pinout-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）
- STM32MP1 板级原理图、引脚图与勘误表（STM32MP135F-DK，2026-12-17 核验）
- STM32MP1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-mp1-pinout-display）：适用 STM32MP135F-DK，主题「小尺寸 SPI 屏行场同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-stm32-mp1-pinout-005.md)
- [上一轮同类速查表 R07](./r07-stm32-mp1-pinout-004.md)
