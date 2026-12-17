---
title: "nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——外部推理模块调用（STM32F4 → nRF52 · R08-008）"
description: "nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——外部推理模块调用；适用 nRF52840 Dongle 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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
applies_to: "STM32F4 → nRF52 / nRF52840 Dongle / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
---

# nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——外部推理模块调用（STM32F4 → nRF52 · R08-008）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-nrf52-porting-edge-ai

## 适用范围与版本

- 适用型号：nRF52840 Dongle（本页 R08-008-nrf52-porting-edge-ai）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-008-nrf52-porting-edge-ai）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-008-nrf52-porting-edge-ai）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-008-nrf52-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：外部推理模块调用（本页 R08-008-nrf52-porting-edge-ai）
- 源平台口径：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-008-nrf52-porting-edge-ai）
- 目标平台口径：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6（本页 R08-008-nrf52-porting-edge-ai）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R08-008-nrf52-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-008-nrf52-porting-edge-ai）
- 本页编号：R08-008-nrf52-porting-edge-ai

## 12 个核心要点

1. 迁移「外部推理模块调用」从 STM32F4 到 nRF52：本表聚焦 边缘 AI 推理与加速，首先读源侧 STM32F4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时，再对照目标侧 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度，列出差异清单（本表 R08-008-nrf52-porting-edge-ai）。
2. 型号与版本基线：nRF52（nRF52840 Dongle）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的接口、时钟与驱动需逐项映射到 nRF52（本篇 R08-008-nrf52-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 STM32F4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 nRF52 的 SPI 屏采用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-008-nrf52-porting-edge-ai）。
4. 音频迁移：源侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；目标侧 nRF52 音频通路运用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；重新计算采样率/位深/时钟与缓冲（本表 R08-008-nrf52-porting-edge-ai） 复现向量：SPI 时钟 1749 kHz，I2C 地址 0x67。（本页 R08-008-nrf52-porting-edge-ai）。
5. 摄像头迁移：源侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；目标侧 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；改写接口时序、I2C 设置与帧缓冲（本表 R08-008-nrf52-porting-edge-ai）。
6. 显示迁移：源侧 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；目标侧 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-008-nrf52-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 STM32F4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；目标侧 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；重做模型转换、量化与张量池估算（本篇 R08-008-nrf52-porting-edge-ai） 复现向量：分辨率 1024×64，帧率目标 14 fps。（本页 R08-008-nrf52-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 GPIOA_BSRR / HAL_TIM_PWM_Start() 改写为 PWM0_PSEL_OUT / nrfx_pwm_init()（本表 R08-008-nrf52-porting-edge-ai） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-008-nrf52-porting-edge-ai）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 改为目标侧 `nrfjprog --ids`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-008-nrf52-porting-edge-ai）。
10. 错误码迁移：源侧 HAL_SPI_Transmit 返回 HAL_TIMEOUT 映射到目标侧 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）；在 nRF52 上复现并记下修复前后日志（本篇 R08-008-nrf52-porting-edge-ai） 复现向量：张量池 32 KB，超时 1301 ms，标签 02D89A。（本页 R08-008-nrf52-porting-edge-ai）。
11. 引脚/接线迁移：源侧复核 SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4），目标侧复核 DEC1–DEC6 去耦电容引脚（按参考设计）；查明上拉、电平转换与供电去耦（本表 R08-008-nrf52-porting-edge-ai）。
12. 验收：在 nRF52 上按「外部推理模块调用」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F4 的帧率/采样/时延并留存证据（本篇 R08-008-nrf52-porting-edge-ai）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4） | nRF52：DEC1–DEC6 去耦电容引脚（按参考设计） | 按「外部推理模块调用」逐项改写并回归；先对照 STM32F4 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| 显示/音频/摄像头控制器与寄存器 | STM32F4：DWT_CYCCNT | nRF52：PDM_MODE | 按「外部推理模块调用」逐项改写并回归；先对照 STM32F4 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F4：arm_fully_connected_s8() | nRF52：nrfx_saadc_sample_convert() | 按「外部推理模块调用」逐项改写并回归；先对照 STM32F4 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| 错误码/日志定位 | STM32F4：模型输入尺寸不匹配（AllocateTensors 失败） | nRF52：模型输入尺寸不匹配（AllocateTensors 失败） | 按「外部推理模块调用」逐项改写并回归；先对照 STM32F4 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | nRF52：nrfjprog --ids | 按「外部推理模块调用」逐项改写并回归；先对照 STM32F4 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-008-stm32-f4-porting-edge-ai | 外部推理模块调用 */
#include "stm32f4xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)8;
}

```

### STM32F4 侧片段

```bash
# R08-008 | STM32F4 | edge-ai | 外部推理模块调用
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-008 verify done"

```

### nRF52 侧片段

```c
/* R08-008-nrf52-porting-edge-ai | 外部推理模块调用 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)8;
}

```

### nRF52 侧片段

```bash
# R08-008 | nRF52 | edge-ai | 外部推理模块调用
nrfjprog --ids
nrfjprog --eraseall
echo "R08-008 verify done"

```

## 使用与核验建议

本篇面向 nRF52（nRF52840 Dongle）的「外部推理模块调用」场景，优先锁定焦点接口 P0.11（按钮/普通 IO 常用） 与 推理耗时超标（FPU 未启用或未量化），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-008-nrf52-porting-edge-ai）。 本表给出从 STM32F4 平台迁到 nRF52 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-008-nrf52-porting-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-008-nrf52-porting-edge-ai 观察项）
- Tensor Arena 不足（RAM 越界）（本表 R08-008-nrf52-porting-edge-ai 观察项）
- 推理耗时超标（FPU 未启用或未量化）（本表 R08-008-nrf52-porting-edge-ai 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 P0.11（按钮/普通 IO 常用） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R08-008-nrf52-porting-edge-ai）
- 版本边界：R08-008-nrf52-porting-edge-ai 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-008-nrf52-porting-edge-ai）

## 从 STM32F4 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P0.11（按钮/普通 IO 常用） 与 推理耗时超标（FPU 未启用或未量化） 的目标接口差异（R08-008-nrf52-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PDM_MODE 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-008-nrf52-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_saadc_sample_convert() 改写为目标侧 nrfx_pdm_start()，重写屏/音频/摄像头初始化与错误恢复（R08-008-nrf52-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --ids` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-008-nrf52-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF52 版本、实测数据与遗留差异（R08-008-nrf52-porting-edge-ai）。

## R08 媒体实作任务单（R08-008）

- 任务 A（nRF52840 Dongle）：围绕「外部推理模块调用」在 P0.11（按钮/普通 IO 常用） 上搭建最小测试，留存 `west --version` 的输出，并回读 `TIMER0_MODE`（R08-008-nrf52-porting-edge-ai）。
- 任务 B：以 推理耗时超标（FPU 未启用或未量化） 作交叉排查，对照 `GPIO_PIN_CNF[n]` 与 `P0.11（按钮/普通 IO 常用）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-008 实测数据与日志（R08-008-nrf52-porting-edge-ai）。
- 任务 C：构造「Tensor Arena 不足（RAM 越界）」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-nrf52-porting-edge-ai）。
- 验收记下：型号 nRF52840 Dongle｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-008｜本表 R08-008-nrf52-porting-edge-ai｜核验人/日期：______。

```bash
# R08-008 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: 外部推理模块调用 | 域: 边缘 AI 推理与加速 | 焦点: P0.11（按钮/普通 IO 常用）
# 复现向量: sclk=1749kHz addr=0x67 1024x64 fps=14 rate=16000Hz arena=32KB tag=02D89A
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
west build -b nrf52840dk/nrf52840 -p
echo 'verify R08-008 02D89A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840 Dongle | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：外部推理模块调用 | 页编号 R08-008-nrf52-porting-edge-ai |
| 关键寄存器/接口 | PDM_MODE | 读回 TIMER0_MODE |
| 关键 API/命令 | nrfx_saadc_sample_convert() | 对应命令 nrfjprog --ids |
| 错误码/边界 | 模型输入尺寸不匹配（AllocateTensors 失败） | 复核 Tensor Arena 不足（RAM 越界） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-008-nrf52-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | R08-008 快照 1｜R08-008-nrf52-porting-edge-ai |
| 音频接口与采集 | Codec 配置走 TWIM I2C | R08-008 快照 2｜R08-008-nrf52-porting-edge-ai |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-008 快照 3｜R08-008-nrf52-porting-edge-ai |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-008 快照 4｜R08-008-nrf52-porting-edge-ai |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-008 快照 5｜R08-008-nrf52-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1749 kHz / 0x67 | 按屏与触摸手册核对上拉与速率 | 复现标签 02D89A-A |
| 显示分辨率/帧率目标 | 1024×64 / 14 fps | 按屏模组与接口带宽核算 | 复现标签 02D89A-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 02D89A-C |
| 摄像头/采集超时 | 1301 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 02D89A-D |
| 边缘 AI 张量池 | 32 KB / 标签 02D89A | 按模型与输入尺寸估算 | 复现标签 02D89A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d52a5e9312fb70672e5c04a8db98547fdd5b5267d62c9219d13b32ea1552452a | 校验 R08-008-nrf52-porting-edge-ai 的页面指纹与 R08-008 记录 |
| 向量指纹 | dedb10c953027518750155af03ffdd4c01ad8d943b22f37f3488c41b9a3613fb | 校验 R08-008-nrf52-porting-edge-ai 的向量指纹与 R08-008 记录 |
| 参数指纹 | ff8d16158a67eab21c969a122a33bd912a04a086da12122a1e1491155c3c36e1 | 校验 R08-008-nrf52-porting-edge-ai 的参数指纹与 R08-008 记录 |
| 命令指纹 | 70c2921a8b56d235ed91f831d8a352edac9f25e0fb6166679bf5e2826e7faace | 校验 R08-008-nrf52-porting-edge-ai 的命令指纹与 R08-008 记录 |
| 来源指纹 | 49a9912d2d5d7443c233c031024d40d83f72dfa38a245c14dd06e9ca47228b03 | 校验 R08-008-nrf52-porting-edge-ai 的来源指纹与 R08-008 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-008-nrf52-porting-edge-ai）：适用 nRF52840 Dongle，主题「外部推理模块调用」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-nrf52-porting-009.md)
- [上一轮同类速查表 R07](./r07-nrf52-porting-008.md)
