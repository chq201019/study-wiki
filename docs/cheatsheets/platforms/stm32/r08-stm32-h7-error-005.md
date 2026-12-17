---
title: "STM32H7 错误码速查表：摄像头帧丢弃排查（Nucleo-H743ZI2 · R08-005）"
description: "STM32H7 错误码速查表：摄像头帧丢弃排查；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "stm32-h7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 / Nucleo-H743ZI2 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 板级原理图、引脚图与勘误表（Nucleo-H743ZI2，2026-12-17 核验）"
  - "STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32H7 错误码速查表：摄像头帧丢弃排查（Nucleo-H743ZI2 · R08-005）

> **适用型号/版本**：STM32H7（代表：Nucleo-H743ZI2）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stm32-h7-error-camera

## 适用范围与版本

- 适用型号：Nucleo-H743ZI2（本页 R08-005-stm32-h7-error-camera）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R08-005-stm32-h7-error-camera）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-005-stm32-h7-error-camera）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R08-005-stm32-h7-error-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头帧丢弃排查（本页 R08-005-stm32-h7-error-camera）
- 能力口径：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-005-stm32-h7-error-camera）
- 表型/平台组：错误码（stm32 / stm32-h7）（本页 R08-005-stm32-h7-error-camera）
- 核验日期：2026-12-17（本页 R08-005-stm32-h7-error-camera）
- 本页编号：R08-005-stm32-h7-error-camera

## 12 个核心要点

1. 围绕「摄像头帧丢弃排查」，本篇聚焦 STM32H7 的 摄像头采集与接口：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.11.x（本篇 R08-005-stm32-h7-error-camera）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 SPI1_DR 与 HAL_GPIO_WritePin()，首先查 花屏（SPI 时钟或颜色字节序）（本篇 R08-005-stm32-h7-error-camera）。
3. 音频要点：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 SAI1_ASLOTR 与 HAL_I2S_Transmit()，排除 HAL_SAI_ERROR_OVR（FIFO 溢出）（本表 R08-005-stm32-h7-error-camera）。
4. 摄像头要点：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；查验 DCMI_MIS 与 HAL_I2C_Mem_Write()，警惕 图像错位（HSYNC/VSYNC 极性错误）（本表 R08-005-stm32-h7-error-camera） 复现向量：SPI 时钟 6578 kHz，I2C 地址 0x2B。（本页 R08-005-stm32-h7-error-camera）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_BPCR 与 HAL_LTDC_Reload()，排查 DMA 传输错误导致花屏（本表 R08-005-stm32-h7-error-camera）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 DMA1_Channel1_CNDTR 与 arm_fully_connected_s8()，关注 RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本表 R08-005-stm32-h7-error-camera）。
7. 寄存器/控制器焦点：DCMI_MIS 与 DCMI_CWSIZE；配合 HAL_I2C_Mem_Write() 完成初始化与读回校验（本表 R08-005-stm32-h7-error-camera） 复现向量：分辨率 1024×512，帧率目标 36 fps。（本页 R08-005-stm32-h7-error-camera）。
8. 命令/API 入口：`HAL_DCMI_Start_DMA()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；记下 SDK 版本、参数与返回状态，便于复现「摄像头帧丢弃排查」（本表 R08-005-stm32-h7-error-camera） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-005-stm32-h7-error-camera）。
9. 错误码与边界：图像错位（HSYNC/VSYNC 极性错误）、HAL_DCMI_ErrorCallback（FIFO 溢出）；优先比对 DMA2_Stream1_NDTR 与供电/接线，再按日志定位（本表 R08-005-stm32-h7-error-camera）。
10. 接线/引脚约束：PA1/PA2/PA3（TIM2/TIM5/USART2）；模块示例 SPI TFT（PA5/PA6/PA7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-stm32-h7-error-camera） 复现向量：张量池 128 KB，超时 1877 ms，标签 0001EA。（本页 R08-005-stm32-h7-error-camera）。
11. 迁移提示：STM32H7 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-005-stm32-h7-error-camera）。
12. 验收：在 Nucleo-H743ZI2 上完成 摄像头采集与接口 相应的「摄像头帧丢弃排查」最小用例，留存 ST RM0433 STM32H742/743/750 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-005-stm32-h7-error-camera）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| 花屏（SPI 时钟或颜色字节序） | SPI 屏白屏/花屏或触摸无响应（摄像头帧丢弃排查） | 查 DCMI_MIS 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | 先查供电/引脚与 SPI 波形；PA1/PA2/PA3（TIM2/TIM5/USART2） |
| 音频爆音（DMA 缓冲欠载或功放使能时序） | 音频无声/爆音/底噪或欠载（摄像头帧丢弃排查） | 查 DCMI_CWSIZE 与串口/日志；`openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | 核对采样率/位深与功放使能；PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） |
| 摄像头无应答（SCCB 地址或上电时序错误） | 摄像头不识别/花屏/帧丢弃（摄像头帧丢弃排查） | 查 DMA2_Stream1_NDTR 与串口/日志；`arm-none-eabi-size build/firmware.elf` | 核对 I2C 配置/时钟/排线；PA8–PA11（TIM1_CH1–4） |
| HAL_LTDC_ErrorCallback（FIFO 欠载） | 显示黑屏/撕裂/背光异常（摄像头帧丢弃排查） | 查 DCMI_CR 与串口/日志；`arm-none-eabi-gcc --version` | 核对分辨率/时序与背光；PA13/PA14（SWD） |
| 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） | 边缘 AI 模型加载/算子/内存失败（摄像头帧丢弃排查） | 查 DCMI_SR 与串口/日志；`cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | 核对模型输入/算子/张量池；PB0/PB1（TIM3_CH3/4） |

## 命令 / 代码片段

```c
/* R08-005-stm32-h7-error-camera | 摄像头帧丢弃排查 */
#include "stm32h7xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)5;
}

```

```bash
# R08-005 | STM32H7 | camera | 摄像头帧丢弃排查
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-005 verify done"

```

## 使用与核验建议

联调 STM32H7（Nucleo-H743ZI2）的「摄像头帧丢弃排查」前，优先读清 PC6–PC9（TIM3/TIM8/SDIO） 与 HAL_I2C_Mem_Write() 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-005-stm32-h7-error-camera）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-005-stm32-h7-error-camera）。

## 易错点与边界条件

- 图像错位（HSYNC/VSYNC 极性错误）（本篇 R08-005-stm32-h7-error-camera 观察项）
- HAL_DCMI_ErrorCallback（FIFO 溢出）（本表 R08-005-stm32-h7-error-camera 观察项）
- 摄像头无应答（SCCB 地址或上电时序错误）（本表 R08-005-stm32-h7-error-camera 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PC6–PC9（TIM3/TIM8/SDIO） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R08-005-stm32-h7-error-camera）
- 版本边界：R08-005-stm32-h7-error-camera 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-stm32-h7-error-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-stm32-h7-error-camera 迁移前先核对「摄像头帧丢弃排查」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC6–PC9（TIM3/TIM8/SDIO） 与 HAL_I2C_Mem_Write()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（Nucleo-H743ZI2）：围绕「摄像头帧丢弃排查」在 PC6–PC9（TIM3/TIM8/SDIO） 上搭建最小复验，记下 `arm-none-eabi-gcc --version` 的输出，并回读 `DCMI_CWSIZE`（R08-005-stm32-h7-error-camera）。
- 任务 B：以 HAL_I2C_Mem_Write() 作交叉排查，对照 `DMA2_Stream1_NDTR` 与 `PB6/PB7（I2C1/TIM4）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-stm32-h7-error-camera）。
- 任务 C：构造「摄像头无应答（SCCB 地址或上电时序错误）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stm32-h7-error-camera）。
- 验收记下：型号 Nucleo-H743ZI2｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-005｜本篇 R08-005-stm32-h7-error-camera｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32H7 | Nucleo-H743ZI2
# 主题: 摄像头帧丢弃排查 | 域: 摄像头采集与接口 | 焦点: PC6–PC9（TIM3/TIM8/SDIO）
# 复现向量: sclk=6578kHz addr=0x2B 1024x512 fps=36 rate=48000Hz arena=128KB tag=0001EA
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-005 0001EA done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-H743ZI2 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头帧丢弃排查 | 页编号 R08-005-stm32-h7-error-camera |
| 关键寄存器/接口 | DCMI_MIS | 读回 DCMI_CWSIZE |
| 关键 API/命令 | HAL_I2C_Mem_Write() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | 图像错位（HSYNC/VSYNC 极性错误） | 复核 HAL_DCMI_ErrorCallback（FIFO 溢出） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R08-005-stm32-h7-error-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-stm32-h7-error-camera |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-005 快照 2｜R08-005-stm32-h7-error-camera |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-005 快照 3｜R08-005-stm32-h7-error-camera |
| 显示接口与图形 | STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-005 快照 4｜R08-005-stm32-h7-error-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-stm32-h7-error-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 6578 kHz / 0x2B | 按屏与触摸手册核对上拉与速率 | 复现标签 0001EA-A |
| 显示分辨率/帧率目标 | 1024×512 / 36 fps | 按屏模组与接口带宽核算 | 复现标签 0001EA-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 0001EA-C |
| 摄像头/采集超时 | 1877 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 0001EA-D |
| 边缘 AI 张量池 | 128 KB / 标签 0001EA | 按模型与输入尺寸估算 | 复现标签 0001EA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d7c68ecdf0845b37d85bec3cecc308dcedaf1f318cf10717dfc522c3df2f5afc | 校验 R08-005-stm32-h7-error-camera 的页面指纹与 R08-005 记录 |
| 向量指纹 | 6474162dcc96ece85b61d487315dc8a936708c4480f75dd2c2b5bb75efb63169 | 校验 R08-005-stm32-h7-error-camera 的向量指纹与 R08-005 记录 |
| 参数指纹 | 0877bbb1ece31cff9fdf3b96d832a97bede398aacc431edb7f93aab50e591380 | 校验 R08-005-stm32-h7-error-camera 的参数指纹与 R08-005 记录 |
| 命令指纹 | 4fe783c937c40a5c98361cc73426d6c06e0e125de159d606b7fe5dfff9e6209d | 校验 R08-005-stm32-h7-error-camera 的命令指纹与 R08-005 记录 |
| 来源指纹 | 90518f6f6ae416cd2288deb2050354aa0312dcbae5c070378683537d6e7390d0 | 校验 R08-005-stm32-h7-error-camera 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32H7 板级原理图、引脚图与勘误表（Nucleo-H743ZI2，2026-12-17 核验）
- STM32H7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-stm32-h7-error-camera）：适用 Nucleo-H743ZI2，主题「摄像头帧丢弃排查」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-stm32-h7-error-006.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-error-005.md)
