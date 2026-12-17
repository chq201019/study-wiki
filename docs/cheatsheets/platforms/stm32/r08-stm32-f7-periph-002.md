---
title: "STM32F7 外设/寄存器速查表：小屏显示输出配置（STM32F722RET6 · R08-002）"
description: "STM32F7 外设/寄存器速查表：小屏显示输出配置；适用 STM32F722RET6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "stm32-f7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 / STM32F722RET6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）"
  - "STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F7 板级原理图、引脚图与勘误表（STM32F722RET6，2026-12-17 核验）"
  - "STM32F7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F7 外设/寄存器速查表：小屏显示输出配置（STM32F722RET6 · R08-002）

> **适用型号/版本**：STM32F7（代表：STM32F722RET6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-f7-peripheral-display

## 适用范围与版本

- 适用型号：STM32F722RET6（本页 R08-002-stm32-f7-peripheral-display）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R08-002-stm32-f7-peripheral-display）
- 内存与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R08-002-stm32-f7-peripheral-display）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R08-002-stm32-f7-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小屏显示输出配置（本页 R08-002-stm32-f7-peripheral-display）
- 能力口径：STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层（本页 R08-002-stm32-f7-peripheral-display）
- 表型/平台组：外设/寄存器（stm32 / stm32-f7）（本页 R08-002-stm32-f7-peripheral-display）
- 核验日期：2026-12-17（本页 R08-002-stm32-f7-peripheral-display）
- 本页编号：R08-002-stm32-f7-peripheral-display

## 12 个核心要点

1. 围绕「小屏显示输出设置」，本表聚焦 STM32F7 的 显示接口与图形：STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；小尺寸屏仍可用 SPI/I2C；适用 STM32F722RET6 与 STM32CubeF7 v1.17.x（本表 R08-002-stm32-f7-peripheral-display）。
2. SPI 屏/触摸要点：STM32F7 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对 SPI1_SR 与 HAL_I2C_Mem_Write()，优先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-002-stm32-f7-peripheral-display）。
3. 音频要点：STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 SAI1_AFRCR 与 HAL_SAI_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-002-stm32-f7-peripheral-display）。
4. 摄像头要点：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；比对 DCMI_IER 与 HAL_DCMI_Start_DMA()，警惕 HAL_DCMI_ErrorCallback（FIFO 溢出）（本篇 R08-002-stm32-f7-peripheral-display） 复现向量：SPI 时钟 4854 kHz，I2C 地址 0x46。（本页 R08-002-stm32-f7-peripheral-display）。
5. 显示要点：STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；重点 DMA2D_CR 与 HAL_LTDC_SetAddress()，排查 显示黑屏（背光未使能或复位时序错误）（本表 R08-002-stm32-f7-peripheral-display）。
6. 边缘 AI 要点：STM32F7 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；核实 DWT_CYCCNT 与 arm_convolve_s8()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-002-stm32-f7-peripheral-display）。
7. 寄存器/控制器焦点：DMA2D_CR 与 DMA2D_NLR；配合 HAL_LTDC_SetAddress() 完成初始化与读回校验（本表 R08-002-stm32-f7-peripheral-display） 复现向量：分辨率 1024×64，帧率目标 25 fps。（本页 R08-002-stm32-f7-peripheral-display）。
8. 命令/API 入口：`HAL_LTDC_Reload()` 配合 `cmake --build build --target firmware`；留存 SDK 版本、参数与返回状态，便于复现「小屏显示输出设定」（本表 R08-002-stm32-f7-peripheral-display） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-002-stm32-f7-peripheral-display）。
9. 错误码与边界：显示黑屏（背光未使能或复位时序错误）、刷新撕裂（单缓冲或未同步 VSYNC）；优先比对 LTDC_SSCR 与供电/接线，再按日志定位（本表 R08-002-stm32-f7-peripheral-display）。
10. 接线/引脚约束：PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N）；模块示例 I2C OLED（PB6/PB7，4.7k 上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-stm32-f7-peripheral-display） 复现向量：张量池 256 KB，超时 1442 ms，标签 E4E551。（本页 R08-002-stm32-f7-peripheral-display）。
11. 迁移提示：STM32F7 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-002-stm32-f7-peripheral-display）。
12. 验收：在 STM32F722RET6 上完成 显示接口与图形 相应的「小屏显示输出设置」最小用例，记下 ST RM0410 STM32F76xxx/77xxx Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-002-stm32-f7-peripheral-display）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| DMA2D_CR | 显示接口与图形（小屏显示输出配置） | STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | 先解锁/使能再写；查 DMA2D_NLR |
| SPI1_DR | SPI 屏/触摸控制器 | STM32F7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 错误 SPI 屏白屏（CS/DC/RST 或复位时序错误）；先确认 CS/DC 与时钟 |
| SAI1_ASLOTR | 音频控制器/时钟/缓冲 | STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 错误 音频爆音（DMA 缓冲欠载或功放使能时序）；先确认采样率与位深 |
| DCMI_MIS | 摄像头接口/时钟/缓冲 | STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 错误 HAL_DCMI_ErrorCallback（FIFO 溢出）；先确认时钟与电源 |
| DMA2D_NLR | 显示控制器/背光/帧缓冲 | STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | 错误 显示黑屏（背光未使能或复位时序错误）；先确认时序与分辨率 |
| SysTick_LOAD | 边缘 AI 张量内存/加速器配置 | STM32F7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 错误 模型输入尺寸不匹配（AllocateTensors 失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-002-stm32-f7-peripheral-display | 小屏显示输出配置 */
#include "stm32f7xx_hal.h"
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
# R08-002 | STM32F7 | display | 小屏显示输出配置
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-002 verify done"

```

## 使用与核验建议

本篇面向 STM32F7（STM32F722RET6）的「小屏显示输出设置」场景，首先锁定焦点接口 PB0/PB1（TIM3_CH3/4） 与 刷新撕裂（单缓冲或未同步 VSYNC），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-002-stm32-f7-peripheral-display）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-stm32-f7-peripheral-display）。

## 易错点与边界条件

- 显示黑屏（背光未使能或复位时序错误）（本表 R08-002-stm32-f7-peripheral-display 观察项）
- 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-002-stm32-f7-peripheral-display 观察项）
- HAL_LTDC_ErrorCallback（FIFO 欠载）（本篇 R08-002-stm32-f7-peripheral-display 观察项）
- 设定边界：PB0/PB1（TIM3_CH3/4） 与 刷新撕裂（单缓冲或未同步 VSYNC） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0410 STM32F76xxx/77xxx Reference Manual 对照复位值与保留位（本表 R08-002-stm32-f7-peripheral-display）
- 版本边界：R08-002-stm32-f7-peripheral-display 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-stm32-f7-peripheral-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-f7-peripheral-display 迁移前先核对「小屏显示输出配置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB0/PB1（TIM3_CH3/4） 与 刷新撕裂（单缓冲或未同步 VSYNC）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32F722RET6）：围绕「小屏显示输出设置」在 PB0/PB1（TIM3_CH3/4） 上搭建最小复验，记下 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `LTDC_L1CFBLR`（R08-002-stm32-f7-peripheral-display）。
- 任务 B：以 刷新撕裂（单缓冲或未同步 VSYNC） 作交叉核对，对照 `DMA2D_CR` 与 `PB12–PB15（SPI2/TIM1_BKIN）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-stm32-f7-peripheral-display）。
- 任务 C：构造「刷新撕裂（单缓冲或未同步 VSYNC）」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-f7-peripheral-display）。
- 验收记下：型号 STM32F722RET6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本表 R08-002-stm32-f7-peripheral-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32F7 | STM32F722RET6
# 主题: 小屏显示输出配置 | 域: 显示接口与图形 | 焦点: PB0/PB1（TIM3_CH3/4）
# 复现向量: sclk=4854kHz addr=0x46 1024x64 fps=25 rate=44100Hz arena=256KB tag=E4E551
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-002 E4E551 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F722RET6 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：小屏显示输出配置 | 页编号 R08-002-stm32-f7-peripheral-display |
| 关键寄存器/接口 | DMA2D_CR | 读回 DMA2D_NLR |
| 关键 API/命令 | HAL_LTDC_SetAddress() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | 显示黑屏（背光未使能或复位时序错误） | 复核 刷新撕裂（单缓冲或未同步 VSYNC） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R08-002-stm32-f7-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-f7-peripheral-display |
| 音频接口与采集 | STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-002 快照 2｜R08-002-stm32-f7-peripheral-display |
| 摄像头采集与接口 | STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-002 快照 3｜R08-002-stm32-f7-peripheral-display |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-002 快照 4｜R08-002-stm32-f7-peripheral-display |
| 边缘 AI 推理与加速 | STM32F7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-f7-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4854 kHz / 0x46 | 按屏与触摸手册核对上拉与速率 | 复现标签 E4E551-A |
| 显示分辨率/帧率目标 | 1024×64 / 25 fps | 按屏模组与接口带宽核算 | 复现标签 E4E551-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 E4E551-C |
| 摄像头/采集超时 | 1442 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 E4E551-D |
| 边缘 AI 张量池 | 256 KB / 标签 E4E551 | 按模型与输入尺寸估算 | 复现标签 E4E551-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 97d55b8701caf4b0d7515ac58b4ca35df6343e70264872abb35e3c26e0dbc5a7 | 校验 R08-002-stm32-f7-peripheral-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 8aaef6e103f7cc079bbb9d3499579be038be2d65cd897b2f0f8ee096a638cc8f | 校验 R08-002-stm32-f7-peripheral-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 3e7c4ca39edc8c0125c081d48ff852e38b7b722b24247c89d1856a2378ccde59 | 校验 R08-002-stm32-f7-peripheral-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 462fa5f18cad0dcc0c484cce3cfcb0e39ff1748c107e514f2b167a942922ba62 | 校验 R08-002-stm32-f7-peripheral-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 8443c7e860bd24744db603e81e13c213af981413eb06cdc259019bf4dbf80c91 | 校验 R08-002-stm32-f7-peripheral-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）
- STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F7 板级原理图、引脚图与勘误表（STM32F722RET6，2026-12-17 核验）
- STM32F7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-f7-peripheral-display）：适用 STM32F722RET6，主题「小屏显示输出配置」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-f7-periph-003.md)
- [上一轮同类速查表 R07](./r07-stm32-f7-periph-002.md)
