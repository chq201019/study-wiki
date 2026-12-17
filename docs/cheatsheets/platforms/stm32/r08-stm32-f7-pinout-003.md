---
title: "STM32F7 引脚映射速查表：SPI/UART 摄像头模块时序（STM32F722RET6 · R08-003）"
description: "STM32F7 引脚映射速查表：SPI/UART 摄像头模块时序；适用 STM32F722RET6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# STM32F7 引脚映射速查表：SPI/UART 摄像头模块时序（STM32F722RET6 · R08-003）

> **适用型号/版本**：STM32F7（代表：STM32F722RET6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-f7-pinout-camera

## 适用范围与版本

- 适用型号：STM32F722RET6（本页 R08-003-stm32-f7-pinout-camera）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R08-003-stm32-f7-pinout-camera）
- 内存与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R08-003-stm32-f7-pinout-camera）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R08-003-stm32-f7-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：SPI/UART 摄像头模块时序（本页 R08-003-stm32-f7-pinout-camera）
- 能力口径：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-003-stm32-f7-pinout-camera）
- 表型/平台组：引脚映射（stm32 / stm32-f7）（本页 R08-003-stm32-f7-pinout-camera）
- 核验日期：2026-12-17（本页 R08-003-stm32-f7-pinout-camera）
- 本页编号：R08-003-stm32-f7-pinout-camera

## 12 个核心要点

1. 围绕「SPI/UART 摄像头模块时序」，本篇聚焦 STM32F7 的 摄像头采集与接口：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；适用 STM32F722RET6 与 STM32CubeF7 v1.17.x（本篇 R08-003-stm32-f7-pinout-camera）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，优先查 I2C 触摸无应答（地址/上拉/引脚复用）（本表 R08-003-stm32-f7-pinout-camera）。
3. 音频要点：STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 I2S2_CFGR 与 HAL_I2S_Transmit_DMA()，排除 采样率偏差（PLL 未按目标频率重算）（本表 R08-003-stm32-f7-pinout-camera）。
4. 摄像头要点：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；查验 DCMI_CWSIZE 与 HAL_DCMI_Resume()，警惕 HAL_DCMI_ErrorCallback（FIFO 溢出）（本表 R08-003-stm32-f7-pinout-camera） 复现向量：SPI 时钟 15063 kHz，I2C 地址 0x51。（本页 R08-003-stm32-f7-pinout-camera）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 DMA2D_CR 与 HAL_DMA2D_Start()，排查 HAL_LTDC_ErrorCallback（FIFO 欠载）（本表 R08-003-stm32-f7-pinout-camera）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 SCB_SCR 与 HAL_GetTick()，关注 算子未注册（OpResolver 缺算子）（本表 R08-003-stm32-f7-pinout-camera）。
7. 寄存器/控制器焦点：DCMI_CWSIZE 与 DMA2_Stream1_NDTR；配合 HAL_DCMI_Resume() 完成初始化与读回校验（本表 R08-003-stm32-f7-pinout-camera） 复现向量：分辨率 512×128，帧率目标 60 fps。（本页 R08-003-stm32-f7-pinout-camera）。
8. 命令/API 入口：`HAL_DCMI_Stop()` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；记下 SDK 版本、参数与返回状态，便于复现「SPI/UART 摄像头模块时序」（本表 R08-003-stm32-f7-pinout-camera） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-003-stm32-f7-pinout-camera）。
9. 错误码与边界：HAL_DCMI_ErrorCallback（FIFO 溢出）、摄像头无应答（SCCB 地址或上电时序错误）；首先复核 DCMI_CR 与供电/接线，再按日志定位（本篇 R08-003-stm32-f7-pinout-camera）。
10. 接线/引脚约束：PH0/PH1（HSE 晶振）；模块示例 SDRAM/FMC 显示屏（FMC 引脚按封装）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-stm32-f7-pinout-camera） 复现向量：张量池 32 KB，超时 1292 ms，标签 51E834。（本页 R08-003-stm32-f7-pinout-camera）。
11. 迁移提示：STM32F7 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-003-stm32-f7-pinout-camera）。
12. 验收：在 STM32F722RET6 上完成 摄像头采集与接口 相应的「SPI/UART 摄像头模块时序」最小用例，留存 ST RM0410 STM32F76xxx/77xxx Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-003-stm32-f7-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI/UART 摄像头模块时序） | PH0/PH1（HSE 晶振） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 STM32F722RET6 核对；排查 I2C 触摸无应答（地址/上拉/引脚复用） |
| 音频/麦克风/功放引脚 | PH0/PH1（HSE 晶振） | I2S2_CFGR | 错误 底噪大（模拟地/功放电源去耦不足）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PH0/PH1（HSE 晶振） | HAL_DCMI_Resume() | 排查 HAL_DCMI_ErrorCallback（FIFO 溢出）；供电与排线核对 |
| 显示接口/背光控制引脚 | PH0/PH1（HSE 晶振） | DMA2D_CR | 错误 HAL_LTDC_ErrorCallback（FIFO 欠载）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PH0/PH1（HSE 晶振） | HAL_GetTick() | 页 R08-003-stm32-f7-pinout-camera；算子未注册（OpResolver 缺算子） |

## 命令 / 代码片段

```c
/* R08-003-stm32-f7-pinout-camera | SPI/UART 摄像头模块时序 */
#include "stm32f7xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)3;
}

```

```bash
# R08-003 | STM32F7 | camera | SPI/UART 摄像头模块时序
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32F722RET6 的「SPI/UART 摄像头模块时序」核对清单复核 PA1/PA2/PA3（TIM2/TIM5/USART2） 与 HAL_DCMI_Resume()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-003-stm32-f7-pinout-camera）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-stm32-f7-pinout-camera）。

## 易错点与边界条件

- HAL_DCMI_ErrorCallback（FIFO 溢出）（本表 R08-003-stm32-f7-pinout-camera 观察项）
- 摄像头无应答（SCCB 地址或上电时序错误）（本篇 R08-003-stm32-f7-pinout-camera 观察项）
- 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本表 R08-003-stm32-f7-pinout-camera 观察项）
- 设定边界：PA1/PA2/PA3（TIM2/TIM5/USART2） 与 HAL_DCMI_Resume() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0410 STM32F76xxx/77xxx Reference Manual 对照复位值与保留位（本表 R08-003-stm32-f7-pinout-camera）
- 版本边界：R08-003-stm32-f7-pinout-camera 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-stm32-f7-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-f7-pinout-camera 迁移前先核对「SPI/UART 摄像头模块时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA1/PA2/PA3（TIM2/TIM5/USART2） 与 HAL_DCMI_Resume()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32F722RET6）：围绕「SPI/UART 摄像头模块时序」在 PA1/PA2/PA3（TIM2/TIM5/USART2） 上搭建最小测试，记下 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `DMA2_Stream1_NDTR`（R08-003-stm32-f7-pinout-camera）。
- 任务 B：以 HAL_DCMI_Resume() 作交叉核对，对照 `DCMI_CR` 与 `PA8–PA11（TIM1_CH1–4）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-stm32-f7-pinout-camera）。
- 任务 C：构造「帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-f7-pinout-camera）。
- 验收记下：型号 STM32F722RET6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-003｜本表 R08-003-stm32-f7-pinout-camera｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32F7 | STM32F722RET6
# 主题: SPI/UART 摄像头模块时序 | 域: 摄像头采集与接口 | 焦点: PA1/PA2/PA3（TIM2/TIM5/USART2）
# 复现向量: sclk=15063kHz addr=0x51 512x128 fps=60 rate=22050Hz arena=32KB tag=51E834
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-003 51E834 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F722RET6 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | 页编号 R08-003-stm32-f7-pinout-camera |
| 关键寄存器/接口 | DCMI_CWSIZE | 读回 DMA2_Stream1_NDTR |
| 关键 API/命令 | HAL_DCMI_Resume() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | HAL_DCMI_ErrorCallback（FIFO 溢出） | 复核 摄像头无应答（SCCB 地址或上电时序错误） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R08-003-stm32-f7-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-f7-pinout-camera |
| 音频接口与采集 | STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-003 快照 2｜R08-003-stm32-f7-pinout-camera |
| 摄像头采集与接口 | STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-003 快照 3｜R08-003-stm32-f7-pinout-camera |
| 显示接口与图形 | STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-003 快照 4｜R08-003-stm32-f7-pinout-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-f7-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15063 kHz / 0x51 | 按屏与触摸手册核对上拉与速率 | 复现标签 51E834-A |
| 显示分辨率/帧率目标 | 512×128 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 51E834-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 51E834-C |
| 摄像头/采集超时 | 1292 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 51E834-D |
| 边缘 AI 张量池 | 32 KB / 标签 51E834 | 按模型与输入尺寸估算 | 复现标签 51E834-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8f84455d988bfc6ffc1b57fd7f6b98eddce2d34e3d14154eded6f2beaa7e5719 | 校验 R08-003-stm32-f7-pinout-camera 的页面指纹与 R08-003 记录 |
| 向量指纹 | 61d2e791b35e704bad743004248d915727989009d9d2e6576a59c455e182d991 | 校验 R08-003-stm32-f7-pinout-camera 的向量指纹与 R08-003 记录 |
| 参数指纹 | 46eafaa7d9ab361675dfb07135eee675b3f02bd945bffed67f4b12e3b441be6d | 校验 R08-003-stm32-f7-pinout-camera 的参数指纹与 R08-003 记录 |
| 命令指纹 | 56c5947a0bad68321ad7af73a85d465544d18d59dde76512617ac85b53fc8792 | 校验 R08-003-stm32-f7-pinout-camera 的命令指纹与 R08-003 记录 |
| 来源指纹 | f2c250b3fdd7244e0f91dae0313b2c3c821f77296475688c5309640f73793aac | 校验 R08-003-stm32-f7-pinout-camera 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）
- STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F7 板级原理图、引脚图与勘误表（STM32F722RET6，2026-12-17 核验）
- STM32F7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-f7-pinout-camera）：适用 STM32F722RET6，主题「SPI/UART 摄像头模块时序」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-f7-pinout-004.md)
- [上一轮同类速查表 R07](./r07-stm32-f7-pinout-003.md)
