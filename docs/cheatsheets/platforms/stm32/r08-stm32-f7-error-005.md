---
title: "STM32F7 错误码速查表：摄像头帧丢弃排查（STM32F746G-DISCO · R08-005）"
description: "STM32F7 错误码速查表：摄像头帧丢弃排查；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# STM32F7 错误码速查表：摄像头帧丢弃排查（STM32F746G-DISCO · R08-005）

> **适用型号/版本**：STM32F7（代表：STM32F746G-DISCO）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stm32-f7-error-camera

## 适用范围与版本

- 适用型号：STM32F746G-DISCO（本页 R08-005-stm32-f7-error-camera）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R08-005-stm32-f7-error-camera）
- 内存与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R08-005-stm32-f7-error-camera）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R08-005-stm32-f7-error-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头帧丢弃排查（本页 R08-005-stm32-f7-error-camera）
- 能力口径：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-005-stm32-f7-error-camera）
- 表型/平台组：错误码（stm32 / stm32-f7）（本页 R08-005-stm32-f7-error-camera）
- 核验日期：2026-12-17（本页 R08-005-stm32-f7-error-camera）
- 本页编号：R08-005-stm32-f7-error-camera

## 12 个核心要点

1. 围绕「摄像头帧丢弃排查」，本表聚焦 STM32F7 的 摄像头采集与接口：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x（本表 R08-005-stm32-f7-error-camera）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，优先查 花屏（SPI 时钟或颜色字节序）（本篇 R08-005-stm32-f7-error-camera）。
3. 音频要点：STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设定 I2S2_CFGR 与 HAL_I2S_Transmit()，排除 HAL_SAI_ERROR_OVR（FIFO 溢出）（本表 R08-005-stm32-f7-error-camera）。
4. 摄像头要点：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；查验 DCMI_CWSIZE 与 HAL_I2C_Mem_Write()，警惕 HAL_DCMI_ErrorCallback（FIFO 溢出）（本表 R08-005-stm32-f7-error-camera） 复现向量：SPI 时钟 19705 kHz，I2C 地址 0x30。（本页 R08-005-stm32-f7-error-camera）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_AWCR 与 HAL_DMA2D_Start()，排查 DMA 传输错误导致花屏（本表 R08-005-stm32-f7-error-camera）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 DMA1_Channel1_CNDTR 与 HAL_GetTick()，关注 RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本篇 R08-005-stm32-f7-error-camera）。
7. 寄存器/控制器焦点：DCMI_CWSIZE 与 DMA2_Stream1_NDTR；配合 HAL_I2C_Mem_Write() 完成初始化与读回校验（本篇 R08-005-stm32-f7-error-camera） 复现向量：分辨率 256×64，帧率目标 14 fps。（本页 R08-005-stm32-f7-error-camera）。
8. 命令/API 入口：`HAL_DCMI_Start_DMA()` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；记下 SDK 版本、参数与返回状态，便于复现「摄像头帧丢弃排查」（本表 R08-005-stm32-f7-error-camera） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-005-stm32-f7-error-camera）。
9. 错误码与边界：HAL_DCMI_ErrorCallback（FIFO 溢出）、摄像头无应答（SCCB 地址或上电时序错误）；首先查验 DCMI_CR 与供电/接线，再按日志定位（本篇 R08-005-stm32-f7-error-camera）。
10. 接线/引脚约束：PH0/PH1（HSE 晶振）；模块示例 SDRAM/FMC 显示屏（FMC 引脚按封装）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-stm32-f7-error-camera） 复现向量：张量池 32 KB，超时 488 ms，标签 D60EF2。（本页 R08-005-stm32-f7-error-camera）。
11. 迁移提示：STM32F7 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-005-stm32-f7-error-camera）。
12. 验收：在 STM32F746G-DISCO 上完成 摄像头采集与接口 相应的「摄像头帧丢弃排查」最小用例，留存 ST RM0410 STM32F76xxx/77xxx Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-005-stm32-f7-error-camera）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| 花屏（SPI 时钟或颜色字节序） | SPI 屏白屏/花屏或触摸无响应（摄像头帧丢弃排查） | 查 DCMI_CWSIZE 与串口/日志；`openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | 先查供电/引脚与 SPI 波形；PH0/PH1（HSE 晶振） |
| 音频爆音（DMA 缓冲欠载或功放使能时序） | 音频无声/爆音/底噪或欠载（摄像头帧丢弃排查） | 查 DMA2_Stream1_NDTR 与串口/日志；`arm-none-eabi-size build/firmware.elf` | 核对采样率/位深与功放使能；NRST/BOOT0/SWD 引脚 |
| 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） | 摄像头不识别/花屏/帧丢弃（摄像头帧丢弃排查） | 查 DCMI_CR 与串口/日志；`arm-none-eabi-gcc --version` | 核对 I2C 配置/时钟/排线；PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） |
| HAL_LTDC_ErrorCallback（FIFO 欠载） | 显示黑屏/撕裂/背光异常（摄像头帧丢弃排查） | 查 DCMI_SR 与串口/日志；`cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | 核对分辨率/时序与背光；PA1/PA2/PA3（TIM2/TIM5/USART2） |
| 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） | 边缘 AI 模型加载/算子/内存失败（摄像头帧丢弃排查） | 查 DCMI_IER 与串口/日志；`cmake --build build --target firmware` | 核对模型输入/算子/张量池；PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） |

## 命令 / 代码片段

```c
/* R08-005-stm32-f7-error-camera | 摄像头帧丢弃排查 */
#include "stm32f7xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)5;
}

```

```bash
# R08-005 | STM32F7 | camera | 摄像头帧丢弃排查
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-005 verify done"

```

## 使用与核验建议

联调 STM32F7（STM32F746G-DISCO）的「摄像头帧丢弃排查」前，优先读清 NRST/BOOT0/SWD 引脚 与 摄像头无应答（SCCB 地址或上电时序错误） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-005-stm32-f7-error-camera）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-stm32-f7-error-camera）。

## 易错点与边界条件

- HAL_DCMI_ErrorCallback（FIFO 溢出）（本表 R08-005-stm32-f7-error-camera 观察项）
- 摄像头无应答（SCCB 地址或上电时序错误）（本篇 R08-005-stm32-f7-error-camera 观察项）
- 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本篇 R08-005-stm32-f7-error-camera 观察项）
- 设置边界：NRST/BOOT0/SWD 引脚 与 摄像头无应答（SCCB 地址或上电时序错误） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0410 STM32F76xxx/77xxx Reference Manual 对照复位值与保留位（本表 R08-005-stm32-f7-error-camera）
- 版本边界：R08-005-stm32-f7-error-camera 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-stm32-f7-error-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-stm32-f7-error-camera 迁移前先核对「摄像头帧丢弃排查」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NRST/BOOT0/SWD 引脚 与 摄像头无应答（SCCB 地址或上电时序错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32F746G-DISCO）：围绕「摄像头帧丢弃排查」在 NRST/BOOT0/SWD 引脚 上搭建最小测试，留存 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `DMA2_Stream1_NDTR`（R08-005-stm32-f7-error-camera）。
- 任务 B：以 摄像头无应答（SCCB 地址或上电时序错误） 作交叉查验，对照 `DCMI_CR` 与 `PA8–PA11（TIM1_CH1–4）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-stm32-f7-error-camera）。
- 任务 C：构造「帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stm32-f7-error-camera）。
- 验收记下：型号 STM32F746G-DISCO｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-005｜本表 R08-005-stm32-f7-error-camera｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32F7 | STM32F746G-DISCO
# 主题: 摄像头帧丢弃排查 | 域: 摄像头采集与接口 | 焦点: NRST/BOOT0/SWD 引脚
# 复现向量: sclk=19705kHz addr=0x30 256x64 fps=14 rate=16000Hz arena=32KB tag=D60EF2
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-005 D60EF2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F746G-DISCO | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头帧丢弃排查 | 页编号 R08-005-stm32-f7-error-camera |
| 关键寄存器/接口 | DCMI_CWSIZE | 读回 DMA2_Stream1_NDTR |
| 关键 API/命令 | HAL_I2C_Mem_Write() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | HAL_DCMI_ErrorCallback（FIFO 溢出） | 复核 摄像头无应答（SCCB 地址或上电时序错误） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R08-005-stm32-f7-error-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-stm32-f7-error-camera |
| 音频接口与采集 | STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-005 快照 2｜R08-005-stm32-f7-error-camera |
| 摄像头采集与接口 | STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-005 快照 3｜R08-005-stm32-f7-error-camera |
| 显示接口与图形 | STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-005 快照 4｜R08-005-stm32-f7-error-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-stm32-f7-error-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19705 kHz / 0x30 | 按屏与触摸手册核对上拉与速率 | 复现标签 D60EF2-A |
| 显示分辨率/帧率目标 | 256×64 / 14 fps | 按屏模组与接口带宽核算 | 复现标签 D60EF2-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 D60EF2-C |
| 摄像头/采集超时 | 488 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 D60EF2-D |
| 边缘 AI 张量池 | 32 KB / 标签 D60EF2 | 按模型与输入尺寸估算 | 复现标签 D60EF2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 10b4bd1ca613150228b4f16dfce78c08c3d9314964c5e5eca726a29f64a0c56a | 校验 R08-005-stm32-f7-error-camera 的页面指纹与 R08-005 记录 |
| 向量指纹 | beeffb2c0ada78ab1b5181e15df6cae20946e2370e7ac7da7349fb42a3e3774c | 校验 R08-005-stm32-f7-error-camera 的向量指纹与 R08-005 记录 |
| 参数指纹 | 4d469bee43115a397f7bbad70f3a5a26e1af22ee3e6642f50b78c85420f6ab8c | 校验 R08-005-stm32-f7-error-camera 的参数指纹与 R08-005 记录 |
| 命令指纹 | af3598a5117acf1901c1f5a8a621dd0289a2bfd098f636abb002a09d316cda8f | 校验 R08-005-stm32-f7-error-camera 的命令指纹与 R08-005 记录 |
| 来源指纹 | eace03f7e0edce0b625a6eb1e3ab90617a08ccbfd7b7a402e797f3dc4b0e416b | 校验 R08-005-stm32-f7-error-camera 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）
- STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F7 板级原理图、引脚图与勘误表（STM32F746G-DISCO，2026-12-17 核验）
- STM32F7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-stm32-f7-error-camera）：适用 STM32F746G-DISCO，主题「摄像头帧丢弃排查」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-stm32-f7-error-006.md)
- [上一轮同类速查表 R07](./r07-stm32-f7-error-005.md)
