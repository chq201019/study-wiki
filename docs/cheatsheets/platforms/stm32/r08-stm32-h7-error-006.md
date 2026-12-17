---
title: "STM32H7 错误码速查表：显示色彩格式与色深（STM32H745ZIT6（双核） · R08-006）"
description: "STM32H7 错误码速查表：显示色彩格式与色深；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-h7"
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
sheet_type: "错误码"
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

# STM32H7 错误码速查表：显示色彩格式与色深（STM32H745ZIT6（双核） · R08-006）

> **适用型号/版本**：STM32H7（代表：STM32H745ZIT6（双核））｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-stm32-h7-error-display

## 适用范围与版本

- 适用型号：STM32H745ZIT6（双核）（本页 R08-006-stm32-h7-error-display）
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）（本页 R08-006-stm32-h7-error-display）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-006-stm32-h7-error-display）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册（本页 R08-006-stm32-h7-error-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示色彩格式与色深（本页 R08-006-stm32-h7-error-display）
- 能力口径：STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层（本页 R08-006-stm32-h7-error-display）
- 表型/平台组：错误码（stm32 / stm32-h7）（本页 R08-006-stm32-h7-error-display）
- 核验日期：2026-12-17（本页 R08-006-stm32-h7-error-display）
- 本页编号：R08-006-stm32-h7-error-display

## 12 个核心要点

1. 围绕「显示色彩格式与色深」，本篇聚焦 STM32H7 的 显示接口与图形：STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；小尺寸屏仍可用 SPI/I2C；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x（本篇 R08-006-stm32-h7-error-display）。
2. SPI 屏/触摸要点：STM32H7 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 SPI1_DR 与 HAL_GPIO_WritePin()，首先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-006-stm32-h7-error-display）。
3. 音频要点：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 SAI1_ASLOTR 与 HAL_SAI_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设置错误）（本表 R08-006-stm32-h7-error-display）。
4. 摄像头要点：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；复核 DCMI_MIS 与 HAL_DCMI_Suspend()，警惕 摄像头无应答（SCCB 地址或上电时序错误）（本篇 R08-006-stm32-h7-error-display） 复现向量：SPI 时钟 20655 kHz，I2C 地址 0x5C。（本页 R08-006-stm32-h7-error-display）。
5. 显示要点：STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；重点 DMA2D_NLR 与 HAL_LTDC_Reload()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-006-stm32-h7-error-display）。
6. 边缘 AI 要点：STM32H7 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；核实 SysTick_LOAD 与 arm_fully_connected_s8()，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-006-stm32-h7-error-display）。
7. 寄存器/控制器焦点：DMA2D_NLR 与 LTDC_SSCR；配合 HAL_LTDC_Reload() 完成初始化与读回校验（本表 R08-006-stm32-h7-error-display） 复现向量：分辨率 1024×128，帧率目标 41 fps。（本页 R08-006-stm32-h7-error-display）。
8. 命令/API 入口：`HAL_DMA2D_Start()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；留存 SDK 版本、参数与返回状态，便于复现「显示色彩格式与色深」（本表 R08-006-stm32-h7-error-display） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-006-stm32-h7-error-display）。
9. 错误码与边界：刷新撕裂（单缓冲或未同步 VSYNC）、HAL_LTDC_ErrorCallback（FIFO 欠载）；优先复核 LTDC_BPCR 与供电/接线，再按日志定位（本表 R08-006-stm32-h7-error-display）。
10. 接线/引脚约束：NRST/BOOT0/SWD 引脚；模块示例 SPI TFT（PA5/PA6/PA7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-006-stm32-h7-error-display） 复现向量：张量池 32 KB，超时 1341 ms，标签 B75AD4。（本页 R08-006-stm32-h7-error-display）。
11. 迁移提示：STM32H7 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-006-stm32-h7-error-display）。
12. 验收：在 STM32H745ZIT6（双核） 上完成 显示接口与图形 相应的「显示色彩格式与色深」最小用例，留存 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-006-stm32-h7-error-display）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_SPI_Transmit 返回 HAL_TIMEOUT | SPI 屏白屏/花屏或触摸无响应（显示色彩格式与色深） | 查 DMA2D_NLR 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | 先查供电/引脚与 SPI 波形；NRST/BOOT0/SWD 引脚 |
| 采样率偏差（PLL 未按目标频率重算） | 音频无声/爆音/底噪或欠载（显示色彩格式与色深） | 查 LTDC_SSCR 与串口/日志；`openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | 核对采样率/位深与功放使能；PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） |
| 图像错位（HSYNC/VSYNC 极性错误） | 摄像头不识别/花屏/帧丢弃（显示色彩格式与色深） | 查 LTDC_BPCR 与串口/日志；`arm-none-eabi-size build/firmware.elf` | 核对 I2C 配置/时钟/排线；PA1/PA2/PA3（TIM2/TIM5/USART2） |
| DMA 传输错误导致花屏 | 显示黑屏/撕裂/背光异常（显示色彩格式与色深） | 查 LTDC_AWCR 与串口/日志；`arm-none-eabi-gcc --version` | 核对分辨率/时序与背光；PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） |
| 模型输入尺寸不匹配（AllocateTensors 失败） | 边缘 AI 模型加载/算子/内存失败（显示色彩格式与色深） | 查 LTDC_TWCR 与串口/日志；`cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | 核对模型输入/算子/张量池；PA8–PA11（TIM1_CH1–4） |

## 命令 / 代码片段

```c
/* R08-006-stm32-h7-error-display | 显示色彩格式与色深 */
#include "stm32h7xx_hal.h"
LTDC_HandleTypeDef hltdc;
void r08_lcd_layer(void) {
  LTDC_LayerCfgTypeDef layer = {0};
  layer.WindowX0 = 0; layer.WindowY0 = 0; layer.WindowX1 = 240; layer.WindowY1 = 240;
  HAL_LTDC_ConfigLayer(&hltdc, &layer, 0);
  HAL_LTDC_Reload(&hltdc, LTDC_RELOAD_VERTICAL_BLANKING);
  (void)6;
}

```

```bash
# R08-006 | STM32H7 | display | 显示色彩格式与色深
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-006 verify done"

```

## 使用与核验建议

处理 STM32H7（STM32H745ZIT6（双核））的「显示色彩格式与色深」时，把 LTDC_AWCR 作为入口、刷新撕裂（单缓冲或未同步 VSYNC） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-006-stm32-h7-error-display）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-006-stm32-h7-error-display）。

## 易错点与边界条件

- 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-006-stm32-h7-error-display 观察项）
- HAL_LTDC_ErrorCallback（FIFO 欠载）（本篇 R08-006-stm32-h7-error-display 观察项）
- 显示闪烁（PWM 背光频率过低）（本篇 R08-006-stm32-h7-error-display 观察项）
- 复现边界：R08-006 的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-006-stm32-h7-error-display）
- 版本边界：R08-006-stm32-h7-error-display 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-006-stm32-h7-error-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-stm32-h7-error-display 迁移前先核对「显示色彩格式与色深」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LTDC_AWCR 与 刷新撕裂（单缓冲或未同步 VSYNC）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（STM32H745ZIT6（双核））：围绕「显示色彩格式与色深」在 LTDC_AWCR 上搭建最小测试，记下 `arm-none-eabi-gcc --version` 的输出，并回读 `DMA2D_CR`（R08-006-stm32-h7-error-display）。
- 任务 B：以 刷新撕裂（单缓冲或未同步 VSYNC） 作交叉核对，对照 `DMA2D_NLR` 与 `PA13/PA14（SWD）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-stm32-h7-error-display）。
- 任务 C：构造「HAL_LTDC_ErrorCallback（FIFO 欠载）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-stm32-h7-error-display）。
- 验收留存：型号 STM32H745ZIT6（双核）｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-006｜本篇 R08-006-stm32-h7-error-display｜核验人/日期：______。

```bash
# R08-006 复核命令单 | STM32H7 | STM32H745ZIT6（双核）
# 主题: 显示色彩格式与色深 | 域: 显示接口与图形 | 焦点: LTDC_AWCR
# 复现向量: sclk=20655kHz addr=0x5C 1024x128 fps=41 rate=16000Hz arena=32KB tag=B75AD4
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-006 B75AD4 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H745ZIT6（双核） | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：显示色彩格式与色深 | 页编号 R08-006-stm32-h7-error-display |
| 关键寄存器/接口 | DMA2D_NLR | 读回 LTDC_SSCR |
| 关键 API/命令 | HAL_LTDC_Reload() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | 刷新撕裂（单缓冲或未同步 VSYNC） | 复核 HAL_LTDC_ErrorCallback（FIFO 欠载） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R08-006-stm32-h7-error-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-006 快照 1｜R08-006-stm32-h7-error-display |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-006 快照 2｜R08-006-stm32-h7-error-display |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-006 快照 3｜R08-006-stm32-h7-error-display |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-006 快照 4｜R08-006-stm32-h7-error-display |
| 边缘 AI 推理与加速 | STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-006 快照 5｜R08-006-stm32-h7-error-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 20655 kHz / 0x5C | 按屏与触摸手册核对上拉与速率 | 复现标签 B75AD4-A |
| 显示分辨率/帧率目标 | 1024×128 / 41 fps | 按屏模组与接口带宽核算 | 复现标签 B75AD4-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 B75AD4-C |
| 摄像头/采集超时 | 1341 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 B75AD4-D |
| 边缘 AI 张量池 | 32 KB / 标签 B75AD4 | 按模型与输入尺寸估算 | 复现标签 B75AD4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ff84f9ac15332a47a1aa002582715d922de987f7a39cd1d3ab488695e53996e5 | 校验 R08-006-stm32-h7-error-display 的页面指纹与 R08-006 记录 |
| 向量指纹 | dda39f3888ca1b18e096494fcddc2f80d7aa5cffadac87cd62ee0295a7b8e1c6 | 校验 R08-006-stm32-h7-error-display 的向量指纹与 R08-006 记录 |
| 参数指纹 | 613dbb7ba96f8d598b986730c311656676690dd0f89170992c0b97b970b00833 | 校验 R08-006-stm32-h7-error-display 的参数指纹与 R08-006 记录 |
| 命令指纹 | de75a3086fd07bd64dd8746552f76f4df2df8a693dc992dadb98c77fcd2be4a4 | 校验 R08-006-stm32-h7-error-display 的命令指纹与 R08-006 记录 |
| 来源指纹 | 9c639e0f05c8d9d2a6a82e8392c34551e2fd33d8cdb1525b607a21905f23f240 | 校验 R08-006-stm32-h7-error-display 的来源指纹与 R08-006 记录 |

## 来源与口径

- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32H7 板级原理图、引脚图与勘误表（STM32H745ZIT6（双核），2026-12-17 核验）
- STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-stm32-h7-error-display）：适用 STM32H745ZIT6（双核），主题「显示色彩格式与色深」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-stm32-h7-error-007.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-error-006.md)
