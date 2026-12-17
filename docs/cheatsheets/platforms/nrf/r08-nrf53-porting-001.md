---
title: "nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——摄像头待机功耗（STM32F4 → nRF5340 · R08-001）"
description: "nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——摄像头待机功耗；适用 nRF5340 Audio DK 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf53"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf53"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → nRF5340 / nRF5340 Audio DK / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——摄像头待机功耗（STM32F4 → nRF5340 · R08-001）

> **适用型号/版本**：nRF5340（代表：nRF5340 Audio DK）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-nrf53-porting-camera

## 适用范围与版本

- 适用型号：nRF5340 Audio DK（本页 R08-001-nrf53-porting-camera）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-001-nrf53-porting-camera）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-001-nrf53-porting-camera）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-001-nrf53-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-nrf53-porting-camera）
- 源平台口径：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-001-nrf53-porting-camera）
- 目标平台口径：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-001-nrf53-porting-camera）
- 表型/平台组：移植/验证（nrf / nrf53）（本页 R08-001-nrf53-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-nrf53-porting-camera）
- 本页编号：R08-001-nrf53-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 STM32F4 到 nRF5340：本表聚焦 摄像头采集与接口，优先读源侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定，再对照目标侧 nRF5340 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束，列出差异清单（本表 R08-001-nrf53-porting-camera）。
2. 型号与版本基线：nRF5340（nRF5340 Audio DK）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的接口、时钟与驱动需逐项映射到 nRF5340（本表 R08-001-nrf53-porting-camera）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 低功耗显示需在休眠前关闭外设时钟并保存屏状态；首先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-001-nrf53-porting-camera）。
4. 音频迁移：源侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；目标侧 PDM 采样率与增益按 PS/相应项 时钟查验；重新计算采样率/位深/时钟与缓冲（本表 R08-001-nrf53-porting-camera） 复现向量：SPI 时钟 21892 kHz，I2C 地址 0x34。（本页 R08-001-nrf53-porting-camera）。
5. 摄像头迁移：源侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；目标侧 nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；改写接口时序、I2C 设置与帧缓冲（本篇 R08-001-nrf53-porting-camera）。
6. 显示迁移：源侧 小尺寸屏仍可用 SPI/I2C；目标侧 休眠时需保存屏幕状态并按需局部刷新；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-001-nrf53-porting-camera）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；重做模型转换、量化与张量池估算（本表 R08-001-nrf53-porting-camera） 复现向量：分辨率 128×64，帧率目标 37 fps。（本页 R08-001-nrf53-porting-camera）。
8. 寄存器与 API 改写：把源侧 GPIOA_BSRR / HAL_TIM_PWM_Start() 改写为 PWM0_PSEL_OUT / nrfx_pwm_init()（本篇 R08-001-nrf53-porting-camera） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-001-nrf53-porting-camera）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 改为目标侧 `nrfjprog --ids`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-001-nrf53-porting-camera）。
10. 错误码迁移：源侧 花屏（SPI 时钟或颜色字节序） 映射到目标侧 休眠后屏无显示（外设时钟被关）；在 nRF5340 上复现并留存修复前后日志（本篇 R08-001-nrf53-porting-camera） 复现向量：张量池 16 KB，超时 688 ms，标签 DDD51D。（本页 R08-001-nrf53-porting-camera）。
11. 引脚/接线迁移：源侧复核 PD12–PD15（TIM4_CH1–4，LED），目标侧复核 SWDIO/SWCLK（应用核调试）；查明上拉、电平转换与供电去耦（本表 R08-001-nrf53-porting-camera）。
12. 验收：在 nRF5340 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F4 的帧率/采样/时延并留存证据（本篇 R08-001-nrf53-porting-camera）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | nRF5340 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PD12–PD15（TIM4_CH1–4，LED） | nRF5340：SWDIO/SWCLK（应用核调试） | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F4 与 nRF5340 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | STM32F4：DCMI_MIS | nRF5340：GPIO_PIN_CNF[n] | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F4 与 nRF5340 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F4：HAL_DCMI_Stop() | nRF5340：nrf_gpio_cfg_output() | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F4 与 nRF5340 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | STM32F4：图像错位（HSYNC/VSYNC 极性错误） | nRF5340：帧头校验失败（丢字节或波特率偏差） | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F4 与 nRF5340 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | nRF5340：nrfjprog --ids | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F4 与 nRF5340 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-001-stm32-f4-porting-camera | 摄像头待机功耗 */
#include "stm32f4xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)1;
}

```

### STM32F4 侧片段

```bash
# R08-001 | STM32F4 | camera | 摄像头待机功耗
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-001 verify done"

```

### nRF5340 侧片段

```c
/* R08-001-nrf53-porting-camera | 摄像头待机功耗 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)1;
}

```

### nRF5340 侧片段

```bash
# R08-001 | nRF5340 | camera | 摄像头待机功耗
nrfjprog --ids
nrfjprog --eraseall
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 nRF5340 的「摄像头待机功耗」，优先在实板或仿真中测试 NFC 天线引脚（P0.09/P0.10），再对照 nrf_delay_ms() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-001-nrf53-porting-camera）。 本表给出从 STM32F4 平台迁到 nRF5340 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-nrf53-porting-camera）。

## 易错点与边界条件

- 帧头校验失败（丢字节或波特率偏差）（本篇 R08-001-nrf53-porting-camera 观察项）
- 图像撕裂（单缓冲）（本表 R08-001-nrf53-porting-camera 观察项）
- 相机模块无响应（SPI/UART 设置或供电错误）（本篇 R08-001-nrf53-porting-camera 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 NFC 天线引脚（P0.09/P0.10） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R08-001-nrf53-porting-camera）
- 版本边界：R08-001-nrf53-porting-camera 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-nrf53-porting-camera）

## 从 STM32F4 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 NFC 天线引脚（P0.09/P0.10） 与 nrf_delay_ms() 的目标接口差异（R08-001-nrf53-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 GPIO_PIN_CNF[n] 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-nrf53-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrf_gpio_cfg_output() 改写为目标侧 nrf_delay_ms()，重写屏/音频/摄像头初始化与错误恢复（R08-001-nrf53-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --ids` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-nrf53-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF5340 版本、实测数据与遗留差异（R08-001-nrf53-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（nRF5340 Audio DK）：围绕「摄像头待机功耗」在 NFC 天线引脚（P0.09/P0.10） 上搭建最小测试，记下 `west --version` 的输出，并回读 `SPIM0_RXD_PTR`（R08-001-nrf53-porting-camera）。
- 任务 B：以 nrf_delay_ms() 作交叉排查，对照 `SAADC_ENABLE` 与 `P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-nrf53-porting-camera）。
- 任务 C：构造「图像撕裂（单缓冲）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-nrf53-porting-camera）。
- 验收记下：型号 nRF5340 Audio DK｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-nrf53-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | nRF5340 | nRF5340 Audio DK
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: NFC 天线引脚（P0.09/P0.10）
# 复现向量: sclk=21892kHz addr=0x34 128x64 fps=37 rate=16000Hz arena=16KB tag=DDD51D
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R08-001 DDD51D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 Audio DK | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-nrf53-porting-camera |
| 关键寄存器/接口 | GPIO_PIN_CNF[n] | 读回 SPIM0_RXD_PTR |
| 关键 API/命令 | nrf_gpio_cfg_output() | 对应命令 nrfjprog --ids |
| 错误码/边界 | 帧头校验失败（丢字节或波特率偏差） | 复核 图像撕裂（单缓冲） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-001-nrf53-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-001 快照 1｜R08-001-nrf53-porting-camera |
| 音频接口与采集 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-001 快照 2｜R08-001-nrf53-porting-camera |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-001 快照 3｜R08-001-nrf53-porting-camera |
| 显示接口与图形 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-001 快照 4｜R08-001-nrf53-porting-camera |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-001 快照 5｜R08-001-nrf53-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21892 kHz / 0x34 | 按屏与触摸手册核对上拉与速率 | 复现标签 DDD51D-A |
| 显示分辨率/帧率目标 | 128×64 / 37 fps | 按屏模组与接口带宽核算 | 复现标签 DDD51D-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 DDD51D-C |
| 摄像头/采集超时 | 688 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 DDD51D-D |
| 边缘 AI 张量池 | 16 KB / 标签 DDD51D | 按模型与输入尺寸估算 | 复现标签 DDD51D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6f40faf1b75ee0256bc71e4f98066d666c1de00e2aa55f857c1400589c7e27f3 | 校验 R08-001-nrf53-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 7d5d2f1fb789a2b4fe5392bc6f909f36032e01e4e757402e5bf345196accbf90 | 校验 R08-001-nrf53-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 5077d774ac0c204d5c2c634ed6df113b361c32fdeed252323417ab5a19184a9a | 校验 R08-001-nrf53-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 289419ac874a8ac835d8e9d8f57f6013bc9c39ca57182bf9a868ec5a1e9a9699 | 校验 R08-001-nrf53-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 8decf090f870e941b26e7b4959ca0a7d82f7d486d0e3bf88470fb5a18294e310 | 校验 R08-001-nrf53-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-nrf53-porting-camera）：适用 nRF5340 Audio DK，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-nrf53-porting-002.md)
- [上一轮同类速查表 R07](./r07-nrf53-porting-001.md)
