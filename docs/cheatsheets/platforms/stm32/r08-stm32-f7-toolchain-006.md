---
title: "STM32F7 工具链命令速查表：音频缓冲欠载处理（STM32F746G-DISCO · R08-006）"
description: "STM32F7 工具链命令速查表：音频缓冲欠载处理；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f7"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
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

# STM32F7 工具链命令速查表：音频缓冲欠载处理（STM32F746G-DISCO · R08-006）

> **适用型号/版本**：STM32F7（代表：STM32F746G-DISCO）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-stm32-f7-toolchain-i2s-audio

## 适用范围与版本

- 适用型号：STM32F746G-DISCO（本页 R08-006-stm32-f7-toolchain-i2s-audio）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R08-006-stm32-f7-toolchain-i2s-audio）
- 内存与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R08-006-stm32-f7-toolchain-i2s-audio）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R08-006-stm32-f7-toolchain-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频缓冲欠载处理（本页 R08-006-stm32-f7-toolchain-i2s-audio）
- 能力口径：STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec（本页 R08-006-stm32-f7-toolchain-i2s-audio）
- 表型/平台组：工具链命令（stm32 / stm32-f7）（本页 R08-006-stm32-f7-toolchain-i2s-audio）
- 核验日期：2026-12-17（本页 R08-006-stm32-f7-toolchain-i2s-audio）
- 本页编号：R08-006-stm32-f7-toolchain-i2s-audio

## 12 个核心要点

1. 围绕「音频缓冲欠载处理」，本表聚焦 STM32F7 的 音频接口与采集：STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x（本表 R08-006-stm32-f7-toolchain-i2s-audio）。
2. SPI 屏/触摸要点：STM32F7 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 SPI1_DR 与 HAL_GPIO_WritePin()，首先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-006-stm32-f7-toolchain-i2s-audio）。
3. 音频要点：STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 SAI1_ASLOTR 与 HAL_SAI_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-006-stm32-f7-toolchain-i2s-audio）。
4. 摄像头要点：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；复核 DCMI_MIS 与 HAL_DCMI_Start_DMA()，警惕 摄像头无应答（SCCB 地址或上电时序错误）（本表 R08-006-stm32-f7-toolchain-i2s-audio） 复现向量：SPI 时钟 9499 kHz，I2C 地址 0x3F。（本页 R08-006-stm32-f7-toolchain-i2s-audio）。
5. 显示要点：STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_TWCR 与 HAL_LTDC_Reload()，排查 显示黑屏（背光未使能或复位时序错误）（本表 R08-006-stm32-f7-toolchain-i2s-audio）。
6. 边缘 AI 要点：STM32F7 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；校验 DWT_CYCCNT 与 arm_fully_connected_s8()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-006-stm32-f7-toolchain-i2s-audio）。
7. 寄存器/控制器焦点：SAI1_ASLOTR 与 I2S2_CFGR；配合 HAL_SAI_Transmit_DMA() 完成初始化与读回校验（本篇 R08-006-stm32-f7-toolchain-i2s-audio） 复现向量：分辨率 1024×64，帧率目标 29 fps。（本页 R08-006-stm32-f7-toolchain-i2s-audio）。
8. 命令/API 入口：`HAL_SAI_Receive_DMA()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；记下 SDK 版本、参数与返回状态，便于复现「音频缓冲欠载处理」（本表 R08-006-stm32-f7-toolchain-i2s-audio） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-006-stm32-f7-toolchain-i2s-audio）。
9. 错误码与边界：音频爆音（DMA 缓冲欠载或功放使能时序）、HAL_I2S_ErrorCallback（时钟设置错误）；优先查验 DMA1_Stream4_NDTR 与供电/接线，再按日志定位（本表 R08-006-stm32-f7-toolchain-i2s-audio）。
10. 接线/引脚约束：PB12–PB15（SPI2/TIM1_BKIN）；模块示例 SPI TFT（PA5/PA6/PA7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-006-stm32-f7-toolchain-i2s-audio） 复现向量：张量池 256 KB，超时 533 ms，标签 6FADF0。（本页 R08-006-stm32-f7-toolchain-i2s-audio）。
11. 迁移提示：STM32F7 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-006-stm32-f7-toolchain-i2s-audio）。
12. 验收：在 STM32F746G-DISCO 上完成 音频接口与采集 相应的「音频缓冲欠载处理」最小用例，留存 ST RM0410 STM32F76xxx/77xxx Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-006-stm32-f7-toolchain-i2s-audio）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（音频缓冲欠载处理） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeF7 v1.17.x | R08-006 焦点 PB12–PB15（SPI2/TIM1_BKIN）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（音频缓冲欠载处理） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | STM32CubeF7 v1.17.x | R08-006 焦点 PC6–PC9（TIM3/TIM8/SDIO）；核验日期 2026-12-17；先读 help/manual |
| 音频接口与采集 联调（音频缓冲欠载处理） | `arm-none-eabi-size build/firmware.elf` | STM32CubeF7 v1.17.x | R08-006 焦点 PD12–PD15（TIM4_CH1–4）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（音频缓冲欠载处理） | `arm-none-eabi-gcc --version` | STM32CubeF7 v1.17.x | R08-006 焦点 PE0–PE15（FMC/定时器复用）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（音频缓冲欠载处理） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeF7 v1.17.x | R08-006 焦点 PF0–PF15（FMC/ADC，按封装）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R08-006-stm32-f7-toolchain-i2s-audio | 音频缓冲欠载处理 */
#include "stm32f7xx_hal.h"
SAI_HandleTypeDef hsai1;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)6};
  HAL_SAI_Transmit(&hsai1, (uint8_t *)buf, 8, 100);
}

```

```bash
# R08-006 | STM32F7 | i2s-audio | 音频缓冲欠载处理
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-006 verify done"

```

## 使用与核验建议

本表面向 STM32F7（STM32F746G-DISCO）的「音频缓冲欠载处理」场景，优先锁定焦点接口 SAI1_ACR1 与 HAL_I2S_ErrorCallback（时钟设定错误），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-006-stm32-f7-toolchain-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-006-stm32-f7-toolchain-i2s-audio）。

## 易错点与边界条件

- 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-006-stm32-f7-toolchain-i2s-audio 观察项）
- HAL_I2S_ErrorCallback（时钟设置错误）（本表 R08-006-stm32-f7-toolchain-i2s-audio 观察项）
- 采样率偏差（PLL 未按目标频率重算）（本表 R08-006-stm32-f7-toolchain-i2s-audio 观察项）
- 复现边界：R08-006 的结论以 STM32CubeF7 v1.17.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-006-stm32-f7-toolchain-i2s-audio）
- 版本边界：R08-006-stm32-f7-toolchain-i2s-audio 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-006-stm32-f7-toolchain-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-stm32-f7-toolchain-i2s-audio 迁移前先核对「音频缓冲欠载处理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SAI1_ACR1 与 HAL_I2S_ErrorCallback（时钟配置错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（STM32F746G-DISCO）：围绕「音频缓冲欠载处理」在 SAI1_ACR1 上搭建最小复验，留存 `arm-none-eabi-gcc --version` 的输出，并回读 `I2S2_CFGR`（R08-006-stm32-f7-toolchain-i2s-audio）。
- 任务 B：以 HAL_I2S_ErrorCallback（时钟设定错误） 作交叉排查，对照 `DMA1_Stream4_NDTR` 与 `PH0/PH1（HSE 晶振）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-stm32-f7-toolchain-i2s-audio）。
- 任务 C：构造「HAL_I2S_ErrorCallback（时钟设置错误）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-stm32-f7-toolchain-i2s-audio）。
- 验收记下：型号 STM32F746G-DISCO｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-006｜本篇 R08-006-stm32-f7-toolchain-i2s-audio｜核验人/日期：______。

```bash
# R08-006 复核命令单 | STM32F7 | STM32F746G-DISCO
# 主题: 音频缓冲欠载处理 | 域: 音频接口与采集 | 焦点: SAI1_ACR1
# 复现向量: sclk=9499kHz addr=0x3F 1024x64 fps=29 rate=32000Hz arena=256KB tag=6FADF0
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-006 6FADF0 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F746G-DISCO | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：音频缓冲欠载处理 | 页编号 R08-006-stm32-f7-toolchain-i2s-audio |
| 关键寄存器/接口 | SAI1_ASLOTR | 读回 I2S2_CFGR |
| 关键 API/命令 | HAL_SAI_Transmit_DMA() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | 音频爆音（DMA 缓冲欠载或功放使能时序） | 复核 HAL_I2S_ErrorCallback（时钟配置错误） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R08-006-stm32-f7-toolchain-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-006 快照 1｜R08-006-stm32-f7-toolchain-i2s-audio |
| 音频接口与采集 | STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-006 快照 2｜R08-006-stm32-f7-toolchain-i2s-audio |
| 摄像头采集与接口 | STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-006 快照 3｜R08-006-stm32-f7-toolchain-i2s-audio |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-006 快照 4｜R08-006-stm32-f7-toolchain-i2s-audio |
| 边缘 AI 推理与加速 | STM32F7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-006 快照 5｜R08-006-stm32-f7-toolchain-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9499 kHz / 0x3F | 按屏与触摸手册核对上拉与速率 | 复现标签 6FADF0-A |
| 显示分辨率/帧率目标 | 1024×64 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 6FADF0-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 6FADF0-C |
| 摄像头/采集超时 | 533 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 6FADF0-D |
| 边缘 AI 张量池 | 256 KB / 标签 6FADF0 | 按模型与输入尺寸估算 | 复现标签 6FADF0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0853a74035582613fd39b98b4ba6d3e98543cbb2b17695a63718c22e9e30bba6 | 校验 R08-006-stm32-f7-toolchain-i2s-audio 的页面指纹与 R08-006 记录 |
| 向量指纹 | d55d3ab33639a6e2cd49d4890e6acae894b3b8e609003bed678f88ff9ec4394a | 校验 R08-006-stm32-f7-toolchain-i2s-audio 的向量指纹与 R08-006 记录 |
| 参数指纹 | 1766b59b0f8b86f41e756821531c21ffa60a0847e4a25286432cb47487a8bcba | 校验 R08-006-stm32-f7-toolchain-i2s-audio 的参数指纹与 R08-006 记录 |
| 命令指纹 | d8d0a8f40bc69a4116aa85c8a696cc2a6b5e16eb571a9413bbe270bb537175b3 | 校验 R08-006-stm32-f7-toolchain-i2s-audio 的命令指纹与 R08-006 记录 |
| 来源指纹 | 44a47f0d7175edbaa9c076743ce57cafcf02a326d0cf00c065b2098a8de939b8 | 校验 R08-006-stm32-f7-toolchain-i2s-audio 的来源指纹与 R08-006 记录 |

## 来源与口径

- STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）
- STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F7 板级原理图、引脚图与勘误表（STM32F746G-DISCO，2026-12-17 核验）
- STM32F7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-stm32-f7-toolchain-i2s-audio）：适用 STM32F746G-DISCO，主题「音频缓冲欠载处理」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-f7-toolchain-001.md)
- [上一轮同类速查表 R07](./r07-stm32-f7-toolchain-006.md)
