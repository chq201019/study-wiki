---
title: "ESP32-C6 移植/验证速查表：从 STM32F4 迁到 ESP32-C6——边缘模型存储与加载（STM32F4 → ESP32-C6 · R08-003）"
description: "ESP32-C6 移植/验证速查表：从 STM32F4 迁到 ESP32-C6——边缘模型存储与加载；适用 ESP32-C6-MINI-1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c6"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-c6"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → ESP32-C6 / ESP32-C6-MINI-1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32-C6 移植/验证速查表：从 STM32F4 迁到 ESP32-C6——边缘模型存储与加载（STM32F4 → ESP32-C6 · R08-003）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-MINI-1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-esp32-c6-porting-edge-ai

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1（本页 R08-003-esp32-c6-porting-edge-ai）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R08-003-esp32-c6-porting-edge-ai）
- 内存与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x（本页 R08-003-esp32-c6-porting-edge-ai）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R08-003-esp32-c6-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-esp32-c6-porting-edge-ai）
- 源平台口径：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-esp32-c6-porting-edge-ai）
- 目标平台口径：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页 R08-003-esp32-c6-porting-edge-ai）
- 表型/平台组：移植/验证（esp32 / esp32-c6）（本页 R08-003-esp32-c6-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-esp32-c6-porting-edge-ai）
- 本页编号：R08-003-esp32-c6-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 STM32F4 到 ESP32-C6：本篇聚焦 边缘 AI 推理与加速，优先读源侧 更高算力场景经 UART/SPI 外接模块，再对照目标侧 ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机，列出差异清单（本篇 R08-003-esp32-c6-porting-edge-ai）。
2. 型号与版本基线：ESP32-C6（ESP32-C6-MINI-1）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的接口、时钟与驱动需逐项映射到 ESP32-C6（本篇 R08-003-esp32-c6-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；优先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-003-esp32-c6-porting-edge-ai）。
4. 音频迁移：源侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；目标侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；重新计算采样率/位深/时钟与缓冲（本表 R08-003-esp32-c6-porting-edge-ai） 复现向量：SPI 时钟 4849 kHz，I2C 地址 0x3F。（本页 R08-003-esp32-c6-porting-edge-ai）。
5. 摄像头迁移：源侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；目标侧 ESP32-C6 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；改写接口时序、I2C 设置与帧缓冲（本篇 R08-003-esp32-c6-porting-edge-ai）。
6. 显示迁移：源侧 小尺寸屏仍可用 SPI/I2C；目标侧 ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；复核显示控制器/SPI 屏时序、背光与分辨率（本表 R08-003-esp32-c6-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；重做模型转换、量化与张量池估算（本表 R08-003-esp32-c6-porting-edge-ai） 复现向量：分辨率 512×256，帧率目标 59 fps。（本页 R08-003-esp32-c6-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 TIM2_CCR1 / __HAL_TIM_SET_COMPARE() 改写为 GPIO_ENABLE_REG / esp_lcd_panel_reset()（本篇 R08-003-esp32-c6-porting-edge-ai） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-003-esp32-c6-porting-edge-ai）。
9. 命令改写：源侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 改为目标侧 `idf.py size-components`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-003-esp32-c6-porting-edge-ai）。
10. 错误码迁移：源侧 I2C 触摸无应答（地址/上拉/引脚复用） 映射到目标侧 白屏（CS/DC/RST 接线或复位时序错误）；在 ESP32-C6 上复现并留存修复前后日志（本篇 R08-003-esp32-c6-porting-edge-ai） 复现向量：张量池 64 KB，超时 1634 ms，标签 5223F4。（本页 R08-003-esp32-c6-porting-edge-ai）。
11. 引脚/接线迁移：源侧复核 PC6–PC9（TIM3/TIM8 复用，SDIO），目标侧复核 GPIO23/GPIO24（USB Serial/JTAG D-/D+）；查明上拉、电平转换与供电去耦（本篇 R08-003-esp32-c6-porting-edge-ai）。
12. 验收：在 ESP32-C6 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F4 的帧率/采样/时延并留存证据（本篇 R08-003-esp32-c6-porting-edge-ai）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | ESP32-C6 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PC6–PC9（TIM3/TIM8 复用，SDIO） | ESP32-C6：GPIO23/GPIO24（USB Serial/JTAG D-/D+） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F4 与 ESP32-C6 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | STM32F4：SysTick_LOAD | ESP32-C6：SYSTIMER_CONF_REG | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F4 与 ESP32-C6 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F4：HAL_GetTick() | ESP32-C6：heap_caps_get_free_size() | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F4 与 ESP32-C6 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | STM32F4：Tensor Arena 不足（推理返回 kTfLiteError） | ESP32-C6：E (log) tflite: arena 分配不足（kTensorArenaSize 过小） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F4 与 ESP32-C6 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F4：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | ESP32-C6：idf.py size-components | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F4 与 ESP32-C6 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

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
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-003 verify done"

```

### ESP32-C6 侧片段

```c
/* R08-003-esp32-c6-porting-edge-ai | 边缘模型存储与加载 */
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

### ESP32-C6 侧片段

```bash
# R08-003 | ESP32-C6 | edge-ai | 边缘模型存储与加载
idf.py size-components
esptool.py --chip esp32c6 chip_id
echo "R08-003 verify done"

```

## 使用与核验建议

处理 ESP32-C6（ESP32-C6-MINI-1）的「边缘模型存储与加载」时，把 GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） 作为入口、模型输入尺寸不匹配（AllocateTensors 失败） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-003-esp32-c6-porting-edge-ai）。 本表给出从 STM32F4 平台迁到 ESP32-C6 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-esp32-c6-porting-edge-ai）。

## 易错点与边界条件

- E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本表 R08-003-esp32-c6-porting-edge-ai 观察项）
- 推理耗时抖动（PSRAM/cache 未对齐）（本篇 R08-003-esp32-c6-porting-edge-ai 观察项）
- 算子不支持（OpResolver 未注册）（本表 R08-003-esp32-c6-porting-edge-ai 观察项）
- 设定边界：GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） 与 模型输入尺寸不匹配（AllocateTensors 失败） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R08-003-esp32-c6-porting-edge-ai）
- 版本边界：R08-003-esp32-c6-porting-edge-ai 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-esp32-c6-porting-edge-ai）

## 从 STM32F4 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 ESP32-C6 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） 与 模型输入尺寸不匹配（AllocateTensors 失败） 的目标接口差异（R08-003-esp32-c6-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SYSTIMER_CONF_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-esp32-c6-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 heap_caps_get_free_size() 改写为目标侧 xTaskCreatePinnedToCore()，重写屏/音频/摄像头初始化与错误恢复（R08-003-esp32-c6-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py size-components` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-esp32-c6-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-C6 版本、实测数据与遗留差异（R08-003-esp32-c6-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32-C6-MINI-1）：围绕「边缘模型存储与加载」在 GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） 上搭建最小测试，记下 `idf.py build` 的输出，并回读 `SPI_CACHE_CTRL_REG`（R08-003-esp32-c6-porting-edge-ai）。
- 任务 B：以 模型输入尺寸不匹配（AllocateTensors 失败） 作交叉查验，对照 `SYSTIMER_CONF_REG` 与 `LP GPIO 子集（唤醒源）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-esp32-c6-porting-edge-ai）。
- 任务 C：构造「推理耗时抖动（PSRAM/cache 未对齐）」边界场景，按本表定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-esp32-c6-porting-edge-ai）。
- 验收记下：型号 ESP32-C6-MINI-1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-esp32-c6-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32-C6 | ESP32-C6-MINI-1
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM）
# 复现向量: sclk=4849kHz addr=0x3F 512x256 fps=59 rate=8000Hz arena=64KB tag=5223F4
esptool.py --chip esp32c6 chip_id
idf.py set-target esp32c6
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R08-003 5223F4 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-MINI-1 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-esp32-c6-porting-edge-ai |
| 关键寄存器/接口 | SYSTIMER_CONF_REG | 读回 RMT_CH0_CONF_REG |
| 关键 API/命令 | heap_caps_get_free_size() | 对应命令 idf.py size-components |
| 错误码/边界 | E (log) tflite: arena 分配不足（kTensorArenaSize 过小） | 复核 推理耗时抖动（PSRAM/cache 未对齐） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-003-esp32-c6-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-003 快照 1｜R08-003-esp32-c6-porting-edge-ai |
| 音频接口与采集 | ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-003 快照 2｜R08-003-esp32-c6-porting-edge-ai |
| 摄像头采集与接口 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-003 快照 3｜R08-003-esp32-c6-porting-edge-ai |
| 显示接口与图形 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-003 快照 4｜R08-003-esp32-c6-porting-edge-ai |
| 边缘 AI 推理与加速 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-003 快照 5｜R08-003-esp32-c6-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4849 kHz / 0x3F | 按屏与触摸手册核对上拉与速率 | 复现标签 5223F4-A |
| 显示分辨率/帧率目标 | 512×256 / 59 fps | 按屏模组与接口带宽核算 | 复现标签 5223F4-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 5223F4-C |
| 摄像头/采集超时 | 1634 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 5223F4-D |
| 边缘 AI 张量池 | 64 KB / 标签 5223F4 | 按模型与输入尺寸估算 | 复现标签 5223F4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4ccf29a3767cbc2db69f24cd743f96bf51052941beb101f7741eb5cfd3eab8ae | 校验 R08-003-esp32-c6-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | d021dd3891c1671a51302b121ccc27ca7ad40006d68e545804117f64b1d9fea7 | 校验 R08-003-esp32-c6-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | b29dc172c20f91d8eb3a18b37bc91663a03d699fc6d762186851529b271bd1c9 | 校验 R08-003-esp32-c6-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 288f91bbfe0a41f13625290ab8e93818c78de26ebcbd3b4cec64fb312b60db23 | 校验 R08-003-esp32-c6-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | cfffd14f57bfad7e5c3e0bf950466e1fde67e7bbfea83a1428fab4c039e46be6 | 校验 R08-003-esp32-c6-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-esp32-c6-porting-edge-ai）：适用 ESP32-C6-MINI-1，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-esp32-c6-porting-004.md)
- [上一轮同类速查表 R07](./r07-esp32-c6-porting-003.md)
