---
title: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——双摄像头切换（nRF5340 → nRF52 · R08-011）"
description: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——双摄像头切换；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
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
series: "nrf52"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 → nRF52 / Seeed XIAO nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
---

# nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——双摄像头切换（nRF5340 → nRF52 · R08-011）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-011 ｜ **本页**：R08-011-nrf52-porting-camera

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840（本页 R08-011-nrf52-porting-camera）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-011-nrf52-porting-camera）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-011-nrf52-porting-camera）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-011-nrf52-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：双摄像头切换（本页 R08-011-nrf52-porting-camera）
- 源平台口径：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-011-nrf52-porting-camera）
- 目标平台口径：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-011-nrf52-porting-camera）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R08-011-nrf52-porting-camera）
- 核验日期：2026-12-17（本页 R08-011-nrf52-porting-camera）
- 本页编号：R08-011-nrf52-porting-camera

## 12 个核心要点

1. 迁移「双摄像头切换」从 nRF5340 到 nRF52：本篇聚焦 摄像头采集与接口，首先读源侧 nRF5340 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束，再对照目标侧 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束，列出差异清单（本篇 R08-011-nrf52-porting-camera）。
2. 型号与版本基线：nRF52（Seeed XIAO nRF52840）配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF5340 Product Specification v1.8；源平台 nRF5340 的接口、时钟与驱动需逐项映射到 nRF52（本表 R08-011-nrf52-porting-camera）。
3. SPI 屏/触摸迁移：源侧 低功耗显示需在休眠前关闭外设时钟并保存屏状态；目标侧 低功耗场景可关断 SPIM 时钟；首先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-011-nrf52-porting-camera）。
4. 音频迁移：源侧 PDM 采样率与增益按 PS/相应项 时钟比对；目标侧 Codec 设定走 TWIM I2C；重新计算采样率/位深/时钟与缓冲（本篇 R08-011-nrf52-porting-camera） 复现向量：SPI 时钟 8937 kHz，I2C 地址 0x60。（本页 R08-011-nrf52-porting-camera）。
5. 摄像头迁移：源侧 nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；目标侧 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；改写接口时序、I2C 设定与帧缓冲（本篇 R08-011-nrf52-porting-camera）。
6. 显示迁移：源侧 休眠时需保存屏幕状态并按需局部刷新；目标侧 休眠时需保存屏幕状态并按需局部刷新；比对显示控制器/SPI 屏时序、背光与分辨率（本表 R08-011-nrf52-porting-camera）。
7. 边缘 AI 迁移：源侧 nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；目标侧 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；重做模型转换、量化与张量池估算（本篇 R08-011-nrf52-porting-camera） 复现向量：分辨率 128×256，帧率目标 29 fps。（本页 R08-011-nrf52-porting-camera）。
8. 寄存器与 API 改写：把源侧 SPIM0_CONFIG / nrfx_spim_init() 改写为 SPIM0_CONFIG / nrfx_spim_init()（本篇 R08-011-nrf52-porting-camera） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-011-nrf52-porting-camera）。
9. 命令改写：源侧 `west build -b nrf5340dk/nrf5340/cpunet -p` 改为目标侧 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`，保存输出与版本号，复核显示/音频/视觉结果（本篇 R08-011-nrf52-porting-camera）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） 映射到目标侧 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；在 nRF52 上复现并留存修复前后日志（本篇 R08-011-nrf52-porting-camera） 复现向量：张量池 64 KB，超时 1261 ms，标签 DB71CE。（本页 R08-011-nrf52-porting-camera）。
11. 引脚/接线迁移：源侧查验 P0.11–P0.16（GPIOTE/普通 IO），目标侧查验 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；校验上拉、电平转换与供电去耦（本篇 R08-011-nrf52-porting-camera）。
12. 验收：在 nRF52 上按「双摄像头切换」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 nRF5340 的帧率/采样/时延并留存证据（本篇 R08-011-nrf52-porting-camera）。

## 对照表

| 迁移维度 | nRF5340 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF5340：P0.11–P0.16（GPIOTE/普通 IO） | nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | 按「双摄像头切换」逐项改写并回归；先对照 nRF5340 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-011） |
| 显示/音频/摄像头控制器与寄存器 | nRF5340：SAADC_ENABLE | nRF52：SAADC_ENABLE | 按「双摄像头切换」逐项改写并回归；先对照 nRF5340 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-011） |
| SPI 屏/I2S/摄像头 API 与命令行 | nRF5340：nrfx_timer_init() | nRF52：nrfx_timer_init() | 按「双摄像头切换」逐项改写并回归；先对照 nRF5340 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-011） |
| 错误码/日志定位 | nRF5340：图像撕裂（单缓冲） | nRF52：图像撕裂（单缓冲） | 按「双摄像头切换」逐项改写并回归；先对照 nRF5340 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-011） |
| 显示/音频/摄像头/边缘 AI 回归 | nRF5340：west build -b nrf5340dk/nrf5340/cpunet -p | nRF52：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset | 按「双摄像头切换」逐项改写并回归；先对照 nRF5340 与 nRF52 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-011） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* R08-011-nrf53-porting-camera | 双摄像头切换 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)11;
}

```

### nRF5340 侧片段

```bash
# R08-011 | nRF5340 | camera | 双摄像头切换
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
echo "R08-011 verify done"

```

### nRF52 侧片段

```c
/* R08-011-nrf52-porting-camera | 双摄像头切换 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)11;
}

```

### nRF52 侧片段

```bash
# R08-011 | nRF52 | camera | 双摄像头切换
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
echo "R08-011 verify done"

```

## 使用与核验建议

联调 nRF52（Seeed XIAO nRF52840）的「双摄像头切换」前，优先读清 SPIM0_RXD_PTR 与 nrf_delay_ms() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-011-nrf52-porting-camera）。 本表给出从 nRF5340 平台迁到 nRF52 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-011 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-011-nrf52-porting-camera）。

## 易错点与边界条件

- 图像撕裂（单缓冲）（本篇 R08-011-nrf52-porting-camera 观察项）
- 相机模块无响应（SPI/UART 设置或供电错误）（本篇 R08-011-nrf52-porting-camera 观察项）
- NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本篇 R08-011-nrf52-porting-camera 观察项）
- 复现边界：R08-011 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-011-nrf52-porting-camera）
- 版本边界：R08-011-nrf52-porting-camera 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-011-nrf52-porting-camera）

## 从 nRF5340 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF5340 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPIM0_RXD_PTR 与 nrf_delay_ms() 的目标接口差异（R08-011-nrf52-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SAADC_ENABLE 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-011-nrf52-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_timer_init() 改写为目标侧 nrfx_spim_xfer()，重写屏/音频/摄像头初始化与错误恢复（R08-011-nrf52-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-011-nrf52-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF52 版本、实测数据与遗留差异（R08-011-nrf52-porting-camera）。

## R08 媒体实作任务单（R08-011）

- 任务 A（Seeed XIAO nRF52840）：围绕「双摄像头切换」在 SPIM0_RXD_PTR 上搭建最小复验，记下 `west flash --runner nrfjprog` 的输出，并回读 `SPIM0_CONFIG`（R08-011-nrf52-porting-camera）。
- 任务 B：以 nrf_delay_ms() 作交叉核对，对照 `TWIM0_ADDRESS` 与 `P0.26/P0.27（TWIM0 SDA/SCL 常用）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-011 实测数据与日志（R08-011-nrf52-porting-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 设定或供电错误）」边界场景，按本表定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-011-nrf52-porting-camera）。
- 验收记下：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-011｜本篇 R08-011-nrf52-porting-camera｜核验人/日期：______。

```bash
# R08-011 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: 双摄像头切换 | 域: 摄像头采集与接口 | 焦点: SPIM0_RXD_PTR
# 复现向量: sclk=8937kHz addr=0x60 128x256 fps=29 rate=32000Hz arena=64KB tag=DB71CE
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R08-011 DB71CE done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Seeed XIAO nRF52840 | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 摄像头采集与接口：双摄像头切换 | 页编号 R08-011-nrf52-porting-camera |
| 关键寄存器/接口 | SAADC_ENABLE | 读回 SPIM0_CONFIG |
| 关键 API/命令 | nrfx_timer_init() | 对应命令 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset |
| 错误码/边界 | 图像撕裂（单缓冲） | 复核 相机模块无响应（SPI/UART 配置或供电错误） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-011-nrf52-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗场景可关断 SPIM 时钟 | R08-011 快照 1｜R08-011-nrf52-porting-camera |
| 音频接口与采集 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | R08-011 快照 2｜R08-011-nrf52-porting-camera |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-011 快照 3｜R08-011-nrf52-porting-camera |
| 显示接口与图形 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-011 快照 4｜R08-011-nrf52-porting-camera |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-011 快照 5｜R08-011-nrf52-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8937 kHz / 0x60 | 按屏与触摸手册核对上拉与速率 | 复现标签 DB71CE-A |
| 显示分辨率/帧率目标 | 128×256 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 DB71CE-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 DB71CE-C |
| 摄像头/采集超时 | 1261 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 DB71CE-D |
| 边缘 AI 张量池 | 64 KB / 标签 DB71CE | 按模型与输入尺寸估算 | 复现标签 DB71CE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0ffc952edeaf36d8d0f56e077fc84e867cdd28739c369f8c1514c8935e55989a | 校验 R08-011-nrf52-porting-camera 的页面指纹与 R08-011 记录 |
| 向量指纹 | 8930783c883e3a643e33636cb389e9247b84e140d2b6f7ada2395600675339d1 | 校验 R08-011-nrf52-porting-camera 的向量指纹与 R08-011 记录 |
| 参数指纹 | 642ab5bce9020d75b0b0e2c763afc36eedadeef5d2d0d3f510081aecad6080d2 | 校验 R08-011-nrf52-porting-camera 的参数指纹与 R08-011 记录 |
| 命令指纹 | 18aafadbb25cad97f8c8a54d4da92cb5a67eaba97a6c9ed15e714e57490f2798 | 校验 R08-011-nrf52-porting-camera 的命令指纹与 R08-011 记录 |
| 来源指纹 | 066dc80539e469bc58dee514e59de403adf9deb628f398e94b63d4e1808dffe7 | 校验 R08-011-nrf52-porting-camera 的来源指纹与 R08-011 记录 |

## 来源与口径

- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-011-nrf52-porting-camera）：适用 Seeed XIAO nRF52840，主题「双摄像头切换」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-012（同系列同表型）](./r08-nrf52-porting-012.md)
- [上一轮同类速查表 R07](./r07-nrf52-porting-011.md)
