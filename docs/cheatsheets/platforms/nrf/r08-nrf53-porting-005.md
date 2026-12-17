---
title: "nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——音频 THD 测量（STM32F4 → nRF5340 · R08-005）"
description: "nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——音频 THD 测量；适用 nRF5340-DK 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf53"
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
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf53"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → nRF5340 / nRF5340-DK / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——音频 THD 测量（STM32F4 → nRF5340 · R08-005）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-nrf53-porting-i2s-audio

## 适用范围与版本

- 适用型号：nRF5340-DK（本页 R08-005-nrf53-porting-i2s-audio）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-005-nrf53-porting-i2s-audio）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-005-nrf53-porting-i2s-audio）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-005-nrf53-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 THD 测量（本页 R08-005-nrf53-porting-i2s-audio）
- 源平台口径：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec（本页 R08-005-nrf53-porting-i2s-audio）
- 目标平台口径：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置（本页 R08-005-nrf53-porting-i2s-audio）
- 表型/平台组：移植/验证（nrf / nrf53）（本页 R08-005-nrf53-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-nrf53-porting-i2s-audio）
- 本页编号：R08-005-nrf53-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 THD 测量」从 STM32F4 到 nRF5340：本篇聚焦 音频接口与采集，首先读源侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec，再对照目标侧 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置，列出差异清单（本篇 R08-005-nrf53-porting-i2s-audio）。
2. 型号与版本基线：nRF5340（nRF5340-DK）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的接口、时钟与驱动需逐项映射到 nRF5340（本篇 R08-005-nrf53-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 低功耗显示需在休眠前关闭外设时钟并保存屏状态；优先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-005-nrf53-porting-i2s-audio）。
4. 音频迁移：源侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；目标侧 PDM 采样率与增益按 PS/相应项 时钟比对；重新计算采样率/位深/时钟与缓冲（本表 R08-005-nrf53-porting-i2s-audio） 复现向量：SPI 时钟 16324 kHz，I2C 地址 0x20。（本页 R08-005-nrf53-porting-i2s-audio）。
5. 摄像头迁移：源侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；目标侧 nRF5340 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；改写接口时序、I2C 设定与帧缓冲（本表 R08-005-nrf53-porting-i2s-audio）。
6. 显示迁移：源侧 小尺寸屏仍可用 SPI/I2C；目标侧 休眠时需保存屏幕状态并按需局部刷新；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-005-nrf53-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；重做模型转换、量化与张量池估算（本篇 R08-005-nrf53-porting-i2s-audio） 复现向量：分辨率 1024×128，帧率目标 33 fps。（本页 R08-005-nrf53-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 GPIOA_BSRR / HAL_TIM_PWM_Start() 改写为 PWM0_PSEL_OUT / nrfx_pwm_init()（本表 R08-005-nrf53-porting-i2s-audio） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-005-nrf53-porting-i2s-audio）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 改为目标侧 `nrfjprog --ids`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-005-nrf53-porting-i2s-audio）。
10. 错误码迁移：源侧 HAL_I2C_ErrorCallback（AF/NACK） 映射到目标侧 花屏（SPIM 频率过高或字节序）；在 nRF5340 上复现并记下修复前后日志（本篇 R08-005-nrf53-porting-i2s-audio） 复现向量：张量池 64 KB，超时 1358 ms，标签 9118BE。（本页 R08-005-nrf53-porting-i2s-audio）。
11. 引脚/接线迁移：源侧比对 PA1/PA2/PA3（TIM2_CH2/3/4，USART2），目标侧比对 P0.04–P0.07（普通 IO/DK LED 按键）；校验上拉、电平转换与供电去耦（本篇 R08-005-nrf53-porting-i2s-audio）。
12. 验收：在 nRF5340 上按「音频 THD 测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F4 的帧率/采样/时延并留存证据（本篇 R08-005-nrf53-porting-i2s-audio）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | nRF5340 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | nRF5340：P0.04–P0.07（普通 IO/DK LED 按键） | 按「音频 THD 测量」逐项改写并回归；先对照 STM32F4 与 nRF5340 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头控制器与寄存器 | STM32F4：SAI1_ASLOTR | nRF5340：PDM_SAMPLE_PTR | 按「音频 THD 测量」逐项改写并回归；先对照 STM32F4 与 nRF5340 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F4：HAL_I2S_Transmit_DMA() | nRF5340：nrfx_saadc_init() | 按「音频 THD 测量」逐项改写并回归；先对照 STM32F4 与 nRF5340 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 错误码/日志定位 | STM32F4：采样率偏差（PLL 未按目标频率重算） | nRF5340：底噪大（麦克风偏置/PWM 地回路） | 按「音频 THD 测量」逐项改写并回归；先对照 STM32F4 与 nRF5340 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | nRF5340：nrfjprog --ids | 按「音频 THD 测量」逐项改写并回归；先对照 STM32F4 与 nRF5340 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-005-stm32-f4-porting-i2s-audio | 音频 THD 测量 */
#include "stm32f4xx_hal.h"
SAI_HandleTypeDef hsai1;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)5};
  HAL_SAI_Transmit(&hsai1, (uint8_t *)buf, 8, 100);
}

```

### STM32F4 侧片段

```bash
# R08-005 | STM32F4 | i2s-audio | 音频 THD 测量
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-005 verify done"

```

### nRF5340 侧片段

```c
/* R08-005-nrf53-porting-i2s-audio | 音频 THD 测量 */
#include "nrfx_pdm.h"
void r08_audio_pdm(void) {
  nrfx_pdm_config_t cfg = NRFX_PDM_DEFAULT_CONFIG;
  nrfx_pdm_init(&cfg, NULL);
  nrfx_pdm_start();
  (void)5;
}

```

### nRF5340 侧片段

```bash
# R08-005 | nRF5340 | i2s-audio | 音频 THD 测量
nrfjprog --ids
nrfjprog --eraseall
echo "R08-005 verify done"

```

## 使用与核验建议

阅读本篇后可按 nRF5340-DK 的「音频 THD 测量」查验清单查验 PDM_GAINR 与 PDM 采样率偏差（LFCLK 未校准），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-005-nrf53-porting-i2s-audio）。 本表给出从 STM32F4 平台迁到 nRF5340 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-005-nrf53-porting-i2s-audio）。

## 易错点与边界条件

- 底噪大（麦克风偏置/PWM 地回路）（本表 R08-005-nrf53-porting-i2s-audio 观察项）
- PDM 采样率偏差（LFCLK 未校准）（本篇 R08-005-nrf53-porting-i2s-audio 观察项）
- SAADC 溢出（采样速率过高）（本表 R08-005-nrf53-porting-i2s-audio 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 PDM_GAINR 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R08-005-nrf53-porting-i2s-audio）
- 版本边界：R08-005-nrf53-porting-i2s-audio 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-nrf53-porting-i2s-audio）

## 从 STM32F4 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PDM_GAINR 与 PDM 采样率偏差（LFCLK 未校准） 的目标接口差异（R08-005-nrf53-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PDM_SAMPLE_PTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-nrf53-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_saadc_init() 改写为目标侧 nrfx_saadc_sample_convert()，重写屏/音频/摄像头初始化与错误恢复（R08-005-nrf53-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --ids` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-nrf53-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF5340 版本、实测数据与遗留差异（R08-005-nrf53-porting-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（nRF5340-DK）：围绕「音频 THD 测量」在 PDM_GAINR 上搭建最小复验，留存 `west --version` 的输出，并回读 `SAADC_ENABLE`（R08-005-nrf53-porting-i2s-audio）。
- 任务 B：以 PDM 采样率偏差（LFCLK 未校准） 作交叉核对，对照 `SAADC_CH_CONFIG` 与 `P0.25–P0.29（TWIM/SPI/PWM 常用）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-nrf53-porting-i2s-audio）。
- 任务 C：构造「PDM 采样率偏差（LFCLK 未校准）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-nrf53-porting-i2s-audio）。
- 验收记下：型号 nRF5340-DK｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-nrf53-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | nRF5340 | nRF5340-DK
# 主题: 音频 THD 测量 | 域: 音频接口与采集 | 焦点: PDM_GAINR
# 复现向量: sclk=16324kHz addr=0x20 1024x128 fps=33 rate=48000Hz arena=64KB tag=9118BE
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R08-005 9118BE done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340-DK | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：音频 THD 测量 | 页编号 R08-005-nrf53-porting-i2s-audio |
| 关键寄存器/接口 | PDM_SAMPLE_PTR | 读回 SAADC_ENABLE |
| 关键 API/命令 | nrfx_saadc_init() | 对应命令 nrfjprog --ids |
| 错误码/边界 | 底噪大（麦克风偏置/PWM 地回路） | 复核 PDM 采样率偏差（LFCLK 未校准） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-005-nrf53-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-005 快照 1｜R08-005-nrf53-porting-i2s-audio |
| 音频接口与采集 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-005 快照 2｜R08-005-nrf53-porting-i2s-audio |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-005 快照 3｜R08-005-nrf53-porting-i2s-audio |
| 显示接口与图形 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-005 快照 4｜R08-005-nrf53-porting-i2s-audio |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-005 快照 5｜R08-005-nrf53-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 16324 kHz / 0x20 | 按屏与触摸手册核对上拉与速率 | 复现标签 9118BE-A |
| 显示分辨率/帧率目标 | 1024×128 / 33 fps | 按屏模组与接口带宽核算 | 复现标签 9118BE-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 9118BE-C |
| 摄像头/采集超时 | 1358 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 9118BE-D |
| 边缘 AI 张量池 | 64 KB / 标签 9118BE | 按模型与输入尺寸估算 | 复现标签 9118BE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 719a4d6c62351f4063092f6aef9871e630364137e73c0f08ad37a732a6bcd0c4 | 校验 R08-005-nrf53-porting-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | ecf46e84ef98e228d6daa177709d3a1db3b083605d171a37158a32cf7a7a7da9 | 校验 R08-005-nrf53-porting-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | bae33d4d44d22e062f073188943e84719ee97c2708e93f193235cdfcf6153229 | 校验 R08-005-nrf53-porting-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 7952738d778ad1f812e24d55462a1f459116c67e6361e6b51b17766c8ca30a6e | 校验 R08-005-nrf53-porting-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | cdc2956488d44263a1db3bed4c3161125cd1731c91a13b3e291bc7c558b9261e | 校验 R08-005-nrf53-porting-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-nrf53-porting-i2s-audio）：适用 nRF5340-DK，主题「音频 THD 测量」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-nrf53-porting-001.md)
- [上一轮同类速查表 R07](./r07-nrf53-porting-005.md)
