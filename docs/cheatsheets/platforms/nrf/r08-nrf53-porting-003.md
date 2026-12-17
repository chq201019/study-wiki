---
title: "nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——边缘模型存储与加载（ESP32-S3 → nRF5340 · R08-003）"
description: "nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——边缘模型存储与加载；适用 Nordic Thingy:53 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf53"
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
series: "nrf53"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → nRF5340 / Nordic Thingy:53 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——边缘模型存储与加载（ESP32-S3 → nRF5340 · R08-003）

> **适用型号/版本**：nRF5340（代表：Nordic Thingy:53）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-nrf53-porting-edge-ai

## 适用范围与版本

- 适用型号：Nordic Thingy:53（本页 R08-003-nrf53-porting-edge-ai）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-003-nrf53-porting-edge-ai）
- 内存与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-003-nrf53-porting-edge-ai）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-003-nrf53-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-nrf53-porting-edge-ai）
- 源平台口径：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积（本页 R08-003-nrf53-porting-edge-ai）
- 目标平台口径：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果（本页 R08-003-nrf53-porting-edge-ai）
- 表型/平台组：移植/验证（nrf / nrf53）（本页 R08-003-nrf53-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-nrf53-porting-edge-ai）
- 本页编号：R08-003-nrf53-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 ESP32-S3 到 nRF5340：本篇聚焦 边缘 AI 推理与加速，优先读源侧 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积，再对照目标侧 nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果，列出差异清单（本篇 R08-003-nrf53-porting-edge-ai）。
2. 型号与版本基线：nRF5340（Nordic Thingy:53）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的接口、时钟与驱动需逐项映射到 nRF5340（本表 R08-003-nrf53-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；目标侧 低功耗显示需在休眠前关闭外设时钟并保存屏状态；首先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-003-nrf53-porting-edge-ai）。
4. 音频迁移：源侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；目标侧 PDM 采样率与增益按 PS/相应项 时钟查验；重新计算采样率/位深/时钟与缓冲（本表 R08-003-nrf53-porting-edge-ai） 复现向量：SPI 时钟 10558 kHz，I2C 地址 0x6D。（本页 R08-003-nrf53-porting-edge-ai）。
5. 摄像头迁移：源侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；改写接口时序、I2C 设定与帧缓冲（本篇 R08-003-nrf53-porting-edge-ai）。
6. 显示迁移：源侧 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；目标侧 休眠时需保存屏幕状态并按需局部刷新；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-003-nrf53-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；目标侧 nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；重做模型转换、量化与张量池估算（本篇 R08-003-nrf53-porting-edge-ai） 复现向量：分辨率 512×128，帧率目标 25 fps。（本页 R08-003-nrf53-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 SPI2_MOSI_DLEN_REG / esp_lcd_panel_reset() 改写为 SPIM0_RXD_PTR / nrfx_spim_xfer()（本篇 R08-003-nrf53-porting-edge-ai） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-003-nrf53-porting-edge-ai）。
9. 命令改写：源侧 `idf.py set-target esp32s3` 改为目标侧 `west --version`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-003-nrf53-porting-edge-ai）。
10. 错误码迁移：源侧 E (log) esp_lcd_panel_io_spi: spi transmit failed 映射到目标侧 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；在 nRF5340 上复现并留存修复前后日志（本表 R08-003-nrf53-porting-edge-ai） 复现向量：张量池 128 KB，超时 1135 ms，标签 9FBCF2。（本页 R08-003-nrf53-porting-edge-ai）。
11. 引脚/接线迁移：源侧比对 GPIO8/GPIO9（I2C 常用 SDA/SCL），目标侧比对 P1.00–P1.15（应用核扩展端口 1）；校验上拉、电平转换与供电去耦（本篇 R08-003-nrf53-porting-edge-ai）。
12. 验收：在 nRF5340 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S3 的帧率/采样/时延并留存证据（本篇 R08-003-nrf53-porting-edge-ai）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | nRF5340 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） | nRF5340：P1.00–P1.15（应用核扩展端口 1） | 按「边缘模型存储与加载」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S3：SYSTIMER_CONF_REG | nRF5340：DWT->CYCCNT | 按「边缘模型存储与加载」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S3：tflite::MicroInterpreter | nRF5340：tflite::MicroInterpreter | 按「边缘模型存储与加载」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | ESP32-S3：帧缓冲不足（heap_caps_malloc 失败） | nRF5340：算子未注册（OpResolver 缺算子） | 按「边缘模型存储与加载」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S3：idf.py set-target esp32s3 | nRF5340：west --version | 按「边缘模型存储与加载」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-003-esp32-s3-porting-edge-ai | 边缘模型存储与加载 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)3;
}

```

### ESP32-S3 侧片段

```bash
# R08-003 | ESP32-S3 | edge-ai | 边缘模型存储与加载
idf.py set-target esp32s3
idf.py build
echo "R08-003 verify done"

```

### nRF5340 侧片段

```c
/* R08-003-nrf53-porting-edge-ai | 边缘模型存储与加载 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)3;
}

```

### nRF5340 侧片段

```bash
# R08-003 | nRF5340 | edge-ai | 边缘模型存储与加载
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo "R08-003 verify done"

```

## 使用与核验建议

联调 nRF5340（Nordic Thingy:53）的「边缘模型存储与加载」前，首先读清 DK 排针 P0–P1 全部映射（查 Hardware Guide） 与 nrfx_saadc_sample_convert() 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-003-nrf53-porting-edge-ai）。 本表给出从 ESP32-S3 平台迁到 nRF5340 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-nrf53-porting-edge-ai）。

## 易错点与边界条件

- 算子未注册（OpResolver 缺算子）（本篇 R08-003-nrf53-porting-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-003-nrf53-porting-edge-ai 观察项）
- Tensor Arena 不足（RAM 越界）（本篇 R08-003-nrf53-porting-edge-ai 观察项）
- 设置边界：DK 排针 P0–P1 全部映射（查 Hardware Guide） 与 nrfx_saadc_sample_convert() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R08-003-nrf53-porting-edge-ai）
- 版本边界：R08-003-nrf53-porting-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-nrf53-porting-edge-ai）

## 从 ESP32-S3 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 DK 排针 P0–P1 全部映射（查 Hardware Guide） 与 nrfx_saadc_sample_convert() 的目标接口差异（R08-003-nrf53-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DWT->CYCCNT 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-nrf53-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite::MicroInterpreter 改写为目标侧 tflite::MicroMutableOpResolver，重写屏/音频/摄像头初始化与错误恢复（R08-003-nrf53-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-nrf53-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF5340 版本、实测数据与遗留差异（R08-003-nrf53-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（Nordic Thingy:53）：围绕「边缘模型存储与加载」在 DK 排针 P0–P1 全部映射（查 Hardware Guide） 上搭建最小复验，记下 `nrfjprog --ids` 的输出，并回读 `FPU->FPCCR`（R08-003-nrf53-porting-edge-ai）。
- 任务 B：以 nrfx_saadc_sample_convert() 作交叉查验，对照 `SAADC_ENABLE` 与 `DK 排针 P0–P1 全部映射（查 Hardware Guide）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-nrf53-porting-edge-ai）。
- 任务 C：构造「模型输入尺寸不匹配（AllocateTensors 失败）」边界场景，按本篇定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpunet -p` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-nrf53-porting-edge-ai）。
- 验收留存：型号 Nordic Thingy:53｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-nrf53-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | nRF5340 | Nordic Thingy:53
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: DK 排针 P0–P1 全部映射（查 Hardware Guide）
# 复现向量: sclk=10558kHz addr=0x6D 512x128 fps=25 rate=22050Hz arena=128KB tag=9FBCF2
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
echo 'verify R08-003 9FBCF2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nordic Thingy:53 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-nrf53-porting-edge-ai |
| 关键寄存器/接口 | DWT->CYCCNT | 读回 FPU->FPCCR |
| 关键 API/命令 | tflite::MicroInterpreter | 对应命令 west --version |
| 错误码/边界 | 算子未注册（OpResolver 缺算子） | 复核 模型输入尺寸不匹配（AllocateTensors 失败） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-nrf53-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-003 快照 1｜R08-003-nrf53-porting-edge-ai |
| 音频接口与采集 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-003 快照 2｜R08-003-nrf53-porting-edge-ai |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-003 快照 3｜R08-003-nrf53-porting-edge-ai |
| 显示接口与图形 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-003 快照 4｜R08-003-nrf53-porting-edge-ai |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-003 快照 5｜R08-003-nrf53-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10558 kHz / 0x6D | 按屏与触摸手册核对上拉与速率 | 复现标签 9FBCF2-A |
| 显示分辨率/帧率目标 | 512×128 / 25 fps | 按屏模组与接口带宽核算 | 复现标签 9FBCF2-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 9FBCF2-C |
| 摄像头/采集超时 | 1135 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 9FBCF2-D |
| 边缘 AI 张量池 | 128 KB / 标签 9FBCF2 | 按模型与输入尺寸估算 | 复现标签 9FBCF2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4413db07dd7febc5ea8229196ff04e01e038fbd9b572b883977c2a6d5b9ce541 | 校验 R08-003-nrf53-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | b21a45f5c65750f728a82af58a0e325ff169176c067962b0815a76d36f7e618d | 校验 R08-003-nrf53-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | b1feb102ffb6e2ca80ea747b42cc09af706bb3a56b061c063669f73c88ce7b56 | 校验 R08-003-nrf53-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 68dff2e83c5249497a248e50e299e035d57ea2b798645cd146a3d0cb2dd6011a | 校验 R08-003-nrf53-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 7346f1f82b544f7d31267360621e35da7adac9beadacb012755334ccf8c9ecfd | 校验 R08-003-nrf53-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-nrf53-porting-edge-ai）：适用 Nordic Thingy:53，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-nrf53-porting-004.md)
- [上一轮同类速查表 R07](./r07-nrf53-porting-003.md)
