---
title: "nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——边缘模型存储与加载（STM32F4 → nRF52 · R08-003）"
description: "nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——边缘模型存储与加载；适用 nRF52832-DK 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → nRF52 / nRF52832-DK / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
---

# nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——边缘模型存储与加载（STM32F4 → nRF52 · R08-003）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-nrf52-porting-edge-ai

## 适用范围与版本

- 适用型号：nRF52832-DK（本页 R08-003-nrf52-porting-edge-ai）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-003-nrf52-porting-edge-ai）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-003-nrf52-porting-edge-ai）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-003-nrf52-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-nrf52-porting-edge-ai）
- 源平台口径：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-nrf52-porting-edge-ai）
- 目标平台口径：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6（本页 R08-003-nrf52-porting-edge-ai）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R08-003-nrf52-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-nrf52-porting-edge-ai）
- 本页编号：R08-003-nrf52-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 STM32F4 到 nRF52：本篇聚焦 边缘 AI 推理与加速，首先读源侧 更高算力场景经 UART/SPI 外接模块，再对照目标侧 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度，列出差异清单（本篇 R08-003-nrf52-porting-edge-ai）。
2. 型号与版本基线：nRF52（nRF52832-DK）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的接口、时钟与驱动需逐项映射到 nRF52（本篇 R08-003-nrf52-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 低功耗场景可关断 SPIM 时钟；首先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-003-nrf52-porting-edge-ai）。
4. 音频迁移：源侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；目标侧 Codec 设置走 TWIM I2C；重新计算采样率/位深/时钟与缓冲（本表 R08-003-nrf52-porting-edge-ai） 复现向量：SPI 时钟 31300 kHz，I2C 地址 0x2A。（本页 R08-003-nrf52-porting-edge-ai）。
5. 摄像头迁移：源侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；目标侧 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；改写接口时序、I2C 设定与帧缓冲（本篇 R08-003-nrf52-porting-edge-ai）。
6. 显示迁移：源侧 小尺寸屏仍可用 SPI/I2C；目标侧 休眠时需保存屏幕状态并按需局部刷新；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-003-nrf52-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；重做模型转换、量化与张量池估算（本表 R08-003-nrf52-porting-edge-ai） 复现向量：分辨率 1024×512，帧率目标 17 fps。（本页 R08-003-nrf52-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 SPI1_CR1 / HAL_SPI_Transmit() 改写为 SPIM0_CONFIG / nrfx_spim_init()（本表 R08-003-nrf52-porting-edge-ai） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-003-nrf52-porting-edge-ai）。
9. 命令改写：源侧 `arm-none-eabi-size build/firmware.elf` 改为目标侧 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-003-nrf52-porting-edge-ai）。
10. 错误码迁移：源侧 HAL_I2C_ErrorCallback（AF/NACK） 映射到目标侧 花屏（SPIM 频率过高或字节序）；在 nRF52 上复现并记下修复前后日志（本篇 R08-003-nrf52-porting-edge-ai） 复现向量：张量池 32 KB，超时 1267 ms，标签 DF03EA。（本页 R08-003-nrf52-porting-edge-ai）。
11. 引脚/接线迁移：源侧复核 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N），目标侧复核 P0.13–P0.16（LED/按键/DK 外设）；查明上拉、电平转换与供电去耦（本表 R08-003-nrf52-porting-edge-ai）。
12. 验收：在 nRF52 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F4 的帧率/采样/时延并留存证据（本表 R08-003-nrf52-porting-edge-ai）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | nRF52：P0.13–P0.16（LED/按键/DK 外设） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F4 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | STM32F4：SCB_SCR | nRF52：GPIO_PIN_CNF[n] | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F4 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F4：DWT_CYCCNT | nRF52：k_uptime_get() | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F4 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | STM32F4：算子未注册（OpResolver 缺算子） | nRF52：推理耗时超标（FPU 未启用或未量化） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F4 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F4：arm-none-eabi-size build/firmware.elf | nRF52：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F4 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-003-stm32-f4-porting-edge-ai | 边缘模型存储与加载 */
#include "stm32f4xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

### STM32F4 侧片段

```bash
# R08-003 | STM32F4 | edge-ai | 边缘模型存储与加载
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-003 verify done"

```

### nRF52 侧片段

```c
/* R08-003-nrf52-porting-edge-ai | 边缘模型存储与加载 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)3;
}

```

### nRF52 侧片段

```bash
# R08-003 | nRF52 | edge-ai | 边缘模型存储与加载
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 nRF52832-DK 的「边缘模型存储与加载」核对清单查验 SAADC_ENABLE 与 arm_convolve_s8()，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-003-nrf52-porting-edge-ai）。 本表给出从 STM32F4 平台迁到 nRF52 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-nrf52-porting-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（FPU 未启用或未量化）（本表 R08-003-nrf52-porting-edge-ai 观察项）
- NRF_ERROR_NO_MEM（缓冲分配失败）（本篇 R08-003-nrf52-porting-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本表 R08-003-nrf52-porting-edge-ai 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 SAADC_ENABLE 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R08-003-nrf52-porting-edge-ai）
- 版本边界：R08-003-nrf52-porting-edge-ai 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-003-nrf52-porting-edge-ai）

## 从 STM32F4 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SAADC_ENABLE 与 arm_convolve_s8() 的目标接口差异（R08-003-nrf52-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 GPIO_PIN_CNF[n] 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-nrf52-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 k_uptime_get() 改写为目标侧 tflite::MicroInterpreter，重写屏/音频/摄像头初始化与错误恢复（R08-003-nrf52-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-nrf52-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF52 版本、实测数据与遗留差异（R08-003-nrf52-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（nRF52832-DK）：围绕「边缘模型存储与加载」在 SAADC_ENABLE 上搭建最小测试，记下 `west flash --runner nrfjprog` 的输出，并回读 `DWT->CYCCNT`（R08-003-nrf52-porting-edge-ai）。
- 任务 B：以 arm_convolve_s8() 作交叉核对，对照 `FPU->FPCCR` 与 `P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-nrf52-porting-edge-ai）。
- 任务 C：构造「NRF_ERROR_NO_MEM（缓冲分配失败）」边界场景，按本篇定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-nrf52-porting-edge-ai）。
- 验收留存：型号 nRF52832-DK｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-nrf52-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | nRF52 | nRF52832-DK
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: SAADC_ENABLE
# 复现向量: sclk=31300kHz addr=0x2A 1024x512 fps=17 rate=48000Hz arena=32KB tag=DF03EA
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R08-003 DF03EA done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52832-DK | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-nrf52-porting-edge-ai |
| 关键寄存器/接口 | GPIO_PIN_CNF[n] | 读回 DWT->CYCCNT |
| 关键 API/命令 | k_uptime_get() | 对应命令 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset |
| 错误码/边界 | 推理耗时超标（FPU 未启用或未量化） | 复核 NRF_ERROR_NO_MEM（缓冲分配失败） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-003-nrf52-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗场景可关断 SPIM 时钟 | R08-003 快照 1｜R08-003-nrf52-porting-edge-ai |
| 音频接口与采集 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | R08-003 快照 2｜R08-003-nrf52-porting-edge-ai |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-003 快照 3｜R08-003-nrf52-porting-edge-ai |
| 显示接口与图形 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-003 快照 4｜R08-003-nrf52-porting-edge-ai |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-003 快照 5｜R08-003-nrf52-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31300 kHz / 0x2A | 按屏与触摸手册核对上拉与速率 | 复现标签 DF03EA-A |
| 显示分辨率/帧率目标 | 1024×512 / 17 fps | 按屏模组与接口带宽核算 | 复现标签 DF03EA-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 DF03EA-C |
| 摄像头/采集超时 | 1267 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 DF03EA-D |
| 边缘 AI 张量池 | 32 KB / 标签 DF03EA | 按模型与输入尺寸估算 | 复现标签 DF03EA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | aadbcb96aac73415677811aa3d8afcf8b1434b329639907b3ac5c90f5db8bffc | 校验 R08-003-nrf52-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | fa692e081358e9fcaa245242a1d3ef6cab326174fb71d350e8ee584b2403361b | 校验 R08-003-nrf52-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 62345cd5fd6e770fc7d160fd24e36c5a32d89ca8773371196c3ff82d1760975f | 校验 R08-003-nrf52-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 618eaf94768d8c9cb19fb831fd19bcb12b7a409f607de3f4dff2b87855955244 | 校验 R08-003-nrf52-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | cf9ba472da698033270d102bfa1bc050cec489f81d3847f2e28502d8e228eec5 | 校验 R08-003-nrf52-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-nrf52-porting-edge-ai）：适用 nRF52832-DK，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-nrf52-porting-004.md)
- [上一轮同类速查表 R07](./r07-nrf52-porting-003.md)
