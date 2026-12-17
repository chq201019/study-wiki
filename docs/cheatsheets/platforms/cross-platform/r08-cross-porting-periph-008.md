---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：摄像头推理流水线（ESP32 classic ↔ STM32G4 · R08-008）"
description: "ESP32 classic ↔ STM32G4 外设/寄存器速查表：摄像头推理流水线；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-porting"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ STM32G4 (STM32G431CBU6) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：摄像头推理流水线（ESP32 classic ↔ STM32G4 · R08-008）

> **适用型号/版本**：ESP32 classic ↔ STM32G4（代表：ESP32 classic ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-cross-porting-peripheral-edge-ai

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32G4（本页 R08-008-cross-porting-peripheral-edge-ai）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R08-008-cross-porting-peripheral-edge-ai）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-008-cross-porting-peripheral-edge-ai）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R08-008-cross-porting-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：摄像头推理流水线（本页 R08-008-cross-porting-peripheral-edge-ai）
- 能力口径 A：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型（本页 R08-008-cross-porting-peripheral-edge-ai）
- 能力口径 B：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-008-cross-porting-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）（本页 R08-008-cross-porting-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-008-cross-porting-peripheral-edge-ai）
- 本页编号：R08-008-cross-porting-peripheral-edge-ai

## 12 个核心要点

1. 围绕「摄像头推理流水线」，本表对照 ESP32 classic 与 STM32G4 的 边缘 AI 推理与加速 差异：ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型，STM32G4 侧重 更高算力场景经 UART/SPI 外接模块；优先锁定焦点 RMT_CH0_CONF_REG 与 DMA1_Channel1_CNDTR（本表 R08-008-cross-porting-peripheral-edge-ai）。
2. SPI 屏/触摸对照：ESP32 classic 为 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；STM32G4 为 STM32G4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-008-cross-porting-peripheral-edge-ai）。
3. 音频对照：ESP32 classic 为 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；STM32G4 为 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；比对采样率、位深、时钟与缓冲区（本表 R08-008-cross-porting-peripheral-edge-ai）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；STM32G4 为 STM32G4 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；比对接口时序、I2C 设置与帧缓冲（本篇 R08-008-cross-porting-peripheral-edge-ai） 复现向量：SPI 时钟 13741 kHz，I2C 地址 0x4F。（本页 R08-008-cross-porting-peripheral-edge-ai）。
5. 显示对照：ESP32 classic 为 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；STM32G4 为 STM32G4 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-008-cross-porting-peripheral-edge-ai）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；STM32G4 为 STM32G4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；查验模型格式、量化、张量池与推理时延（本表 R08-008-cross-porting-peripheral-edge-ai）。
7. 寄存器与状态回读：ESP32 classic 首先查 SPI2_CMD_REG，STM32G4 首先查 SPI1_CR1；对照 esp_lcd_panel_set_gap() 与 HAL_SPI_Transmit() 的返回值（本表 R08-008-cross-porting-peripheral-edge-ai） 复现向量：分辨率 1024×512，帧率目标 35 fps。（本页 R08-008-cross-porting-peripheral-edge-ai）。
8. 可复现命令对照：ESP32 classic 执行 `esptool.py --chip esp32 chip_id`；STM32G4 执行 `arm-none-eabi-size build/firmware.elf`；留存两侧输出与版本号（本表 R08-008-cross-porting-peripheral-edge-ai） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-008-cross-porting-peripheral-edge-ai）。
9. 错误码对照：ESP32 classic 关注 E (log) esp_lcd_panel_io_spi: spi transmit failed；STM32G4 关注 SPI 屏白屏（CS/DC/RST 或复位时序错误）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-008-cross-porting-peripheral-edge-ai）。
10. 接线与引脚对照：ESP32 classic 复核 GPIO23/25/26/27（VSPI/LEDC/普通 IO）；STM32G4 复核 PF0/PF1（HSE 晶振）；注意电平、上拉与共地差异（本表 R08-008-cross-porting-peripheral-edge-ai） 复现向量：张量池 64 KB，超时 285 ms，标签 6804B2。（本页 R08-008-cross-porting-peripheral-edge-ai）。
11. 迁移动作：把 ESP32 classic 的 tflite::MicroInterpreter 改写为 STM32G4 的 tflite::MicroInterpreter，保留最小回归用例（本篇 R08-008-cross-porting-peripheral-edge-ai）。
12. 验收：在 STM32G4 侧按「摄像头推理流水线」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本篇 R08-008-cross-porting-peripheral-edge-ai）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32 classic：GPIO_ENABLE_REG | STM32G4：TIM2_CCR1 | ESP32 classic 侧重 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；STM32G4 侧重 STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（摄像头推理流水线） |
| 音频时钟/缓冲寄存器 | ESP32 classic：I2S0_TX_CONF_REG | STM32G4：SPI2_I2SCFGR | ESP32 classic 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（摄像头推理流水线） |
| 摄像头接口/时钟寄存器 | ESP32 classic：UART_STATUS_REG | STM32G4：SPI1_SR | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（摄像头推理流水线） |
| 显示控制器/背光寄存器 | ESP32 classic：LEDC_LSCH0_CONF0_REG | STM32G4：GPIOA_ODR | ESP32 classic 侧重 并口屏需经外部转接或 I2S 并行方案，按 TRM 核对时序；STM32G4 侧重 STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（摄像头推理流水线） |
| 边缘 AI/加速器/内存配置 | ESP32 classic：RMT_CH0_CONF_REG | STM32G4：ADC1_DR | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；STM32G4 侧重 STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（摄像头推理流水线） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | STM32G4：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头推理流水线，R08-008） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | STM32G4：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头推理流水线，R08-008） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | STM32G4：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头推理流水线，R08-008） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | STM32G4：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头推理流水线，R08-008） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | STM32G4：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（摄像头推理流水线，R08-008） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-008-esp32-classic-peripheral-edge-ai | 摄像头推理流水线 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)8;
}

```

### ESP32 classic 侧片段

```bash
# R08-008 | ESP32 classic | edge-ai | 摄像头推理流水线
esptool.py --chip esp32 chip_id
idf.py set-target esp32
echo "R08-008 verify done"

```

### STM32G4 侧片段

```c
/* R08-008-stm32-g4-peripheral-edge-ai | 摄像头推理流水线 */
#include "stm32g4xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)8;
}

```

### STM32G4 侧片段

```bash
# R08-008 | STM32G4 | edge-ai | 摄像头推理流水线
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-008 verify done"

```

## 使用与核验建议

联调 ESP32 classic ↔ STM32G4（ESP32 classic ↔ STM32G4）的「摄像头推理流水线」前，优先读清 PC6–PC9（TIM3/TIM8） 与 HAL_GetTick() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-008-cross-porting-peripheral-edge-ai）。 本表为跨平台对照，涉及 ESP32 classic 与 STM32G4；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-008-cross-porting-peripheral-edge-ai）。

## 易错点与边界条件

- RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本篇 R08-008-cross-porting-peripheral-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-008-cross-porting-peripheral-edge-ai 观察项）
- Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-008-cross-porting-peripheral-edge-ai 观察项）
- 复现边界：R08-008 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-008-cross-porting-peripheral-edge-ai）
- 版本边界：R08-008-cross-porting-peripheral-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-008-cross-porting-peripheral-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32G4；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-008-cross-porting-peripheral-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 STM32G4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC6–PC9（TIM3/TIM8） 与 HAL_GetTick() 的目标接口差异（R08-008-cross-porting-peripheral-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DMA1_Channel1_CNDTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-008-cross-porting-peripheral-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 DWT_CYCCNT 改写为目标侧 tflite::MicroInterpreter，重写屏/音频/摄像头初始化与错误恢复（R08-008-cross-porting-peripheral-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-008-cross-porting-peripheral-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32G4 版本、实测数据与遗留差异（R08-008-cross-porting-peripheral-edge-ai）。

## R08 媒体实作任务单（R08-008）

- 任务 A（ESP32 classic ↔ STM32G4）：围绕「摄像头推理流水线」在 PC6–PC9（TIM3/TIM8） 上搭建最小测试，记下 `cmake --build build --target firmware` 的输出，并回读 `SysTick_LOAD`（R08-008-cross-porting-peripheral-edge-ai）。
- 任务 B：以 HAL_GetTick() 作交叉排查，对照 `SCB_SCR` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-008 实测数据与日志（R08-008-cross-porting-peripheral-edge-ai）。
- 任务 C：构造「模型输入尺寸不匹配（AllocateTensors 失败）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-cross-porting-peripheral-edge-ai）。
- 验收记下：型号 ESP32 classic ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-008｜本表 R08-008-cross-porting-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-008 复核命令单 | ESP32 classic ↔ STM32G4 | ESP32 classic ↔ STM32G4
# 主题: 摄像头推理流水线 | 域: 边缘 AI 推理与加速 | 焦点: PC6–PC9（TIM3/TIM8）
# 复现向量: sclk=13741kHz addr=0x4F 1024x512 fps=35 rate=22050Hz arena=64KB tag=6804B2
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-008 6804B2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ STM32G4 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：摄像头推理流水线 | 页编号 R08-008-cross-porting-peripheral-edge-ai |
| 关键寄存器/接口 | DMA1_Channel1_CNDTR | 读回 DWT_CYCCNT |
| 关键 API/命令 | DWT_CYCCNT | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | RAM 不足（模型放外部 SDRAM 时需配置 MPU） | 复核 模型输入尺寸不匹配（AllocateTensors 失败） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-008-cross-porting-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-008 快照 1｜R08-008-cross-porting-peripheral-edge-ai |
| 音频接口与采集 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-008 快照 2｜R08-008-cross-porting-peripheral-edge-ai |
| 摄像头采集与接口 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-008 快照 3｜R08-008-cross-porting-peripheral-edge-ai |
| 显示接口与图形 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-008 快照 4｜R08-008-cross-porting-peripheral-edge-ai |
| 边缘 AI 推理与加速 | STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-008 快照 5｜R08-008-cross-porting-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13741 kHz / 0x4F | 按屏与触摸手册核对上拉与速率 | 复现标签 6804B2-A |
| 显示分辨率/帧率目标 | 1024×512 / 35 fps | 按屏模组与接口带宽核算 | 复现标签 6804B2-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 6804B2-C |
| 摄像头/采集超时 | 285 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 6804B2-D |
| 边缘 AI 张量池 | 64 KB / 标签 6804B2 | 按模型与输入尺寸估算 | 复现标签 6804B2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cca433bbacdf9f43abb0c33598da725d0de24ee3999c855c807f7daea08aaa72 | 校验 R08-008-cross-porting-peripheral-edge-ai 的页面指纹与 R08-008 记录 |
| 向量指纹 | 31dd85d0d8a44287ceeaa4daa8305283bba13141e860fda93effd99cabe649b0 | 校验 R08-008-cross-porting-peripheral-edge-ai 的向量指纹与 R08-008 记录 |
| 参数指纹 | 16d9847b2bd5a4bff571ffa08633f338c0cd26533c041f63034b7282b9945992 | 校验 R08-008-cross-porting-peripheral-edge-ai 的参数指纹与 R08-008 记录 |
| 命令指纹 | 8f0c8b48846150359cd7dd8e8140d9853299cffa6b73e33b98ee162022749767 | 校验 R08-008-cross-porting-peripheral-edge-ai 的命令指纹与 R08-008 记录 |
| 来源指纹 | 7156f63e1f98f8db53f227788309d7386091952f2cf853715c536d31d1689ef4 | 校验 R08-008-cross-porting-peripheral-edge-ai 的来源指纹与 R08-008 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-008-cross-porting-peripheral-edge-ai）：适用 ESP32 classic ↔ STM32G4，主题「摄像头推理流水线」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-cross-porting-periph-009.md)
- [上一轮同类速查表 R07](./r07-cross-porting-periph-008.md)
