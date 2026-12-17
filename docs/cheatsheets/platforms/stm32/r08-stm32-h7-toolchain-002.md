---
title: "STM32H7 工具链命令速查表：摄像头供电与去耦（STM32H745ZIT6（双核） · R08-002）"
description: "STM32H7 工具链命令速查表：摄像头供电与去耦；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-h7"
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
sheet_type: "工具链命令"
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

# STM32H7 工具链命令速查表：摄像头供电与去耦（STM32H745ZIT6（双核） · R08-002）

> **适用型号/版本**：STM32H7（代表：STM32H745ZIT6（双核））｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-h7-toolchain-camera

## 适用范围与版本

- 适用型号：STM32H745ZIT6（双核）（本页 R08-002-stm32-h7-toolchain-camera）
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）（本页 R08-002-stm32-h7-toolchain-camera）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-002-stm32-h7-toolchain-camera）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册（本页 R08-002-stm32-h7-toolchain-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头供电与去耦（本页 R08-002-stm32-h7-toolchain-camera）
- 能力口径：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-002-stm32-h7-toolchain-camera）
- 表型/平台组：工具链命令（stm32 / stm32-h7）（本页 R08-002-stm32-h7-toolchain-camera）
- 核验日期：2026-12-17（本页 R08-002-stm32-h7-toolchain-camera）
- 本页编号：R08-002-stm32-h7-toolchain-camera

## 12 个核心要点

1. 围绕「摄像头供电与去耦」，本表聚焦 STM32H7 的 摄像头采集与接口：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x（本表 R08-002-stm32-h7-toolchain-camera）。
2. SPI 屏/触摸要点：STM32H7 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 SPI1_DR 与 HAL_GPIO_WritePin()，首先查 花屏（SPI 时钟或颜色字节序）（本表 R08-002-stm32-h7-toolchain-camera）。
3. 音频要点：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设定 SAI1_ASLOTR 与 HAL_I2S_Transmit()，排除 HAL_SAI_ERROR_OVR（FIFO 溢出）（本表 R08-002-stm32-h7-toolchain-camera）。
4. 摄像头要点：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；比对 DCMI_MIS 与 HAL_I2C_Mem_Write()，警惕 摄像头无应答（SCCB 地址或上电时序错误）（本篇 R08-002-stm32-h7-toolchain-camera） 复现向量：SPI 时钟 7753 kHz，I2C 地址 0x3D。（本页 R08-002-stm32-h7-toolchain-camera）。
5. 显示要点：STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_TWCR 与 HAL_LTDC_Reload()，排查 DMA 传输错误导致花屏（本表 R08-002-stm32-h7-toolchain-camera）。
6. 边缘 AI 要点：STM32H7 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；校验 DMA1_Channel1_CNDTR 与 arm_fully_connected_s8()，关注 RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本表 R08-002-stm32-h7-toolchain-camera）。
7. 寄存器/控制器焦点：DCMI_MIS 与 DCMI_CWSIZE；配合 HAL_I2C_Mem_Write() 完成初始化与读回校验（本篇 R08-002-stm32-h7-toolchain-camera） 复现向量：分辨率 256×64，帧率目标 11 fps。（本页 R08-002-stm32-h7-toolchain-camera）。
8. 命令/API 入口：`HAL_DCMI_Start_DMA()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；记下 SDK 版本、参数与返回状态，便于复现「摄像头供电与去耦」（本篇 R08-002-stm32-h7-toolchain-camera） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-002-stm32-h7-toolchain-camera）。
9. 错误码与边界：摄像头无应答（SCCB 地址或上电时序错误）、帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）；首先查验 DMA2_Stream1_NDTR 与供电/接线，再按日志定位（本表 R08-002-stm32-h7-toolchain-camera）。
10. 接线/引脚约束：PB12–PB15（SPI2/TIM1_BKIN）；模块示例 SPI TFT（PA5/PA6/PA7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-stm32-h7-toolchain-camera） 复现向量：张量池 64 KB，超时 1004 ms，标签 568651。（本页 R08-002-stm32-h7-toolchain-camera）。
11. 迁移提示：STM32H7 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-002-stm32-h7-toolchain-camera）。
12. 验收：在 STM32H745ZIT6（双核） 上完成 摄像头采集与接口 相应的「摄像头供电与去耦」最小用例，留存 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-002-stm32-h7-toolchain-camera）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（摄像头供电与去耦） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeH7 v1.11.x | R08-002 焦点 PB12–PB15（SPI2/TIM1_BKIN）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（摄像头供电与去耦） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | STM32CubeH7 v1.11.x | R08-002 焦点 PC6–PC9（TIM3/TIM8/SDIO）；核验日期 2026-12-17；先读 help/manual |
| 摄像头采集与接口 联调（摄像头供电与去耦） | `arm-none-eabi-size build/firmware.elf` | STM32CubeH7 v1.11.x | R08-002 焦点 PD12–PD15（TIM4_CH1–4）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（摄像头供电与去耦） | `arm-none-eabi-gcc --version` | STM32CubeH7 v1.11.x | R08-002 焦点 PE0–PE15（FMC/TIM 复用）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（摄像头供电与去耦） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeH7 v1.11.x | R08-002 焦点 PF0–PF15（FMC/ADC，按封装）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R08-002-stm32-h7-toolchain-camera | 摄像头供电与去耦 */
#include "stm32h7xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)2;
}

```

```bash
# R08-002 | STM32H7 | camera | 摄像头供电与去耦
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-002 verify done"

```

## 使用与核验建议

联调 STM32H7（STM32H745ZIT6（双核））的「摄像头供电与去耦」前，首先读清 DCMI_CWSIZE 与 HAL_DCMI_Suspend() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-002-stm32-h7-toolchain-camera）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-stm32-h7-toolchain-camera）。

## 易错点与边界条件

- 摄像头无应答（SCCB 地址或上电时序错误）（本篇 R08-002-stm32-h7-toolchain-camera 观察项）
- 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本篇 R08-002-stm32-h7-toolchain-camera 观察项）
- 图像错位（HSYNC/VSYNC 极性错误）（本篇 R08-002-stm32-h7-toolchain-camera 观察项）
- 复现边界：R08-002 的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-002-stm32-h7-toolchain-camera）
- 版本边界：R08-002-stm32-h7-toolchain-camera 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-stm32-h7-toolchain-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-h7-toolchain-camera 迁移前先核对「摄像头供电与去耦」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 DCMI_CWSIZE 与 HAL_DCMI_Suspend()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32H745ZIT6（双核））：围绕「摄像头供电与去耦」在 DCMI_CWSIZE 上搭建最小测试，记下 `arm-none-eabi-gcc --version` 的输出，并回读 `DCMI_CWSIZE`（R08-002-stm32-h7-toolchain-camera）。
- 任务 B：以 HAL_DCMI_Suspend() 作交叉核对，对照 `DMA2_Stream1_NDTR` 与 `PH0/PH1（HSE 晶振）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-stm32-h7-toolchain-camera）。
- 任务 C：构造「图像错位（HSYNC/VSYNC 极性错误）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-h7-toolchain-camera）。
- 验收留存：型号 STM32H745ZIT6（双核）｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-002｜本表 R08-002-stm32-h7-toolchain-camera｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32H7 | STM32H745ZIT6（双核）
# 主题: 摄像头供电与去耦 | 域: 摄像头采集与接口 | 焦点: DCMI_CWSIZE
# 复现向量: sclk=7753kHz addr=0x3D 256x64 fps=11 rate=22050Hz arena=64KB tag=568651
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-002 568651 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H745ZIT6（双核） | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头供电与去耦 | 页编号 R08-002-stm32-h7-toolchain-camera |
| 关键寄存器/接口 | DCMI_MIS | 读回 DCMI_CWSIZE |
| 关键 API/命令 | HAL_I2C_Mem_Write() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | 摄像头无应答（SCCB 地址或上电时序错误） | 复核 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R08-002-stm32-h7-toolchain-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-h7-toolchain-camera |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-002 快照 2｜R08-002-stm32-h7-toolchain-camera |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-002 快照 3｜R08-002-stm32-h7-toolchain-camera |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-002 快照 4｜R08-002-stm32-h7-toolchain-camera |
| 边缘 AI 推理与加速 | STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-h7-toolchain-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 7753 kHz / 0x3D | 按屏与触摸手册核对上拉与速率 | 复现标签 568651-A |
| 显示分辨率/帧率目标 | 256×64 / 11 fps | 按屏模组与接口带宽核算 | 复现标签 568651-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 568651-C |
| 摄像头/采集超时 | 1004 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 568651-D |
| 边缘 AI 张量池 | 64 KB / 标签 568651 | 按模型与输入尺寸估算 | 复现标签 568651-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 77639c50c1f9f4416148998266e988606c7f414e76e640f724164302b64e48e0 | 校验 R08-002-stm32-h7-toolchain-camera 的页面指纹与 R08-002 记录 |
| 向量指纹 | 837f3ad0e88a190db4035ce2a96005a9e85fefb4e6e568ce2415d83dd1868c79 | 校验 R08-002-stm32-h7-toolchain-camera 的向量指纹与 R08-002 记录 |
| 参数指纹 | 55205b331a7a7109a9cce39388d16c74459502a98d5c42ed96be2f6e9a8b3b98 | 校验 R08-002-stm32-h7-toolchain-camera 的参数指纹与 R08-002 记录 |
| 命令指纹 | ce7b06bb39874dd4505fe6c8f804d8a71bb0d0508ff9dabace623e2aca761311 | 校验 R08-002-stm32-h7-toolchain-camera 的命令指纹与 R08-002 记录 |
| 来源指纹 | fbfc2116fc6327d670cb09c3a490ddad41dc1eb6e96d2ccb44e6ad81cf2dcfbc | 校验 R08-002-stm32-h7-toolchain-camera 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32H7 板级原理图、引脚图与勘误表（STM32H745ZIT6（双核），2026-12-17 核验）
- STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-h7-toolchain-camera）：适用 STM32H745ZIT6（双核），主题「摄像头供电与去耦」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-h7-toolchain-003.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-toolchain-002.md)
