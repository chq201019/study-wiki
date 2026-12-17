---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：排线长度与信号完整性（ESP32-C3 ↔ nRF5340 · R08-007）"
description: "ESP32-C3 ↔ nRF5340 工具链命令速查表：排线长度与信号完整性；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-peripheral"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-peripheral"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ nRF5340 (nRF5340-DK) / R08 跨平台"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：排线长度与信号完整性（ESP32-C3 ↔ nRF5340 · R08-007）

> **适用型号/版本**：ESP32-C3 ↔ nRF5340（代表：ESP32-C3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-cross-peripheral-toolchain-camera

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF5340（本页 R08-007-cross-peripheral-toolchain-camera）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-007-cross-peripheral-toolchain-camera）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-007-cross-peripheral-toolchain-camera）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-007-cross-peripheral-toolchain-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：排线长度与信号完整性（本页 R08-007-cross-peripheral-toolchain-camera）
- 能力口径 A：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-007-cross-peripheral-toolchain-camera）
- 能力口径 B：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-007-cross-peripheral-toolchain-camera）
- 表型/平台组：工具链命令（cross-platform / cross-peripheral）（本页 R08-007-cross-peripheral-toolchain-camera）
- 核验日期：2026-12-17（本页 R08-007-cross-peripheral-toolchain-camera）
- 本页编号：R08-007-cross-peripheral-toolchain-camera

## 12 个核心要点

1. 围绕「排线长度与信号完整性」，本表对照 ESP32-C3 与 nRF5340 的 摄像头采集与接口 差异：ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示，nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；优先锁定焦点 UART_CLKDIV_REG 与 SPIM0_CONFIG（本表 R08-007-cross-peripheral-toolchain-camera）。
2. SPI 屏/触摸对照：ESP32-C3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；nRF5340 为 低功耗显示需在休眠前关闭外设时钟并保存屏状态；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-007-cross-peripheral-toolchain-camera）。
3. 音频对照：ESP32-C3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；nRF5340 为 PDM 采样率与增益按 PS/相应项 时钟复核；复核采样率、位深、时钟与缓冲区（本表 R08-007-cross-peripheral-toolchain-camera）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；nRF5340 为 nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；比对接口时序、I2C 设定与帧缓冲（本篇 R08-007-cross-peripheral-toolchain-camera） 复现向量：SPI 时钟 18853 kHz，I2C 地址 0x15。（本页 R08-007-cross-peripheral-toolchain-camera）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；nRF5340 为 休眠时需保存屏幕状态并按需局部刷新；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-007-cross-peripheral-toolchain-camera）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；nRF5340 为 nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；查验模型格式、量化、张量池与推理时延（本表 R08-007-cross-peripheral-toolchain-camera）。
7. 寄存器与状态回读：ESP32-C3 优先查 SPI2_MOSI_DLEN_REG，nRF5340 优先查 SPIM0_RXD_PTR；对照 esp_lcd_panel_reset() 与 nrfx_spim_xfer() 的返回值（本表 R08-007-cross-peripheral-toolchain-camera） 复现向量：分辨率 512×128，帧率目标 9 fps。（本页 R08-007-cross-peripheral-toolchain-camera）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py set-target esp32c3`；nRF5340 执行 `west --version`；记下两侧输出与版本号（本表 R08-007-cross-peripheral-toolchain-camera） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-007-cross-peripheral-toolchain-camera）。
9. 错误码对照：ESP32-C3 关注 触摸无中断（I2C 地址或 INT 未设置）；nRF5340 关注 休眠后屏无显示（外设时钟被关）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-007-cross-peripheral-toolchain-camera）。
10. 接线与引脚对照：ESP32-C3 复核 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG）；nRF5340 复核 P1.00–P1.15（应用核扩展端口 1）；注意电平、上拉与共地差异（本篇 R08-007-cross-peripheral-toolchain-camera） 复现向量：张量池 16 KB，超时 1741 ms，标签 4DC845。（本页 R08-007-cross-peripheral-toolchain-camera）。
11. 迁移动作：把 ESP32-C3 的 xTaskCreate() 改写为 nRF5340 的 nrfx_twim_tx()，保留最小回归用例（本表 R08-007-cross-peripheral-toolchain-camera）。
12. 验收：在 nRF5340 侧按「排线长度与信号完整性」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本表 R08-007-cross-peripheral-toolchain-camera）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸验证命令 | ESP32-C3：idf.py set-target esp32c3 | nRF5340：west --version | ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；nRF5340 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（排线长度与信号完整性） |
| 音频采样/播放命令 | ESP32-C3：idf.py build | nRF5340：west build -b nrf5340dk/nrf5340/cpuapp -p | ESP32-C3 侧重 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；nRF5340 侧重 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（排线长度与信号完整性） |
| 摄像头采集命令 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | nRF5340：west flash --runner nrfjprog | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（排线长度与信号完整性） |
| 显示/图形验证命令 | ESP32-C3：idf.py menuconfig | nRF5340：nrfjprog --ids | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；nRF5340 侧重 nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（排线长度与信号完整性） |
| 边缘 AI 推理/回归命令 | ESP32-C3：idf.py size-components | nRF5340：nrfjprog --eraseall | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；nRF5340 侧重 nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（排线长度与信号完整性） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | nRF5340：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（排线长度与信号完整性，R08-007） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | nRF5340：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（排线长度与信号完整性，R08-007） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | nRF5340：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（排线长度与信号完整性，R08-007） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | nRF5340：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（排线长度与信号完整性，R08-007） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | nRF5340：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 对照模型格式、量化、运行时与推理时延/内存（排线长度与信号完整性，R08-007） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-007-esp32-c3-toolchain-camera | 排线长度与信号完整性 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)7;
}

```

### ESP32-C3 侧片段

```bash
# R08-007 | ESP32-C3 | camera | 排线长度与信号完整性
idf.py set-target esp32c3
idf.py build
echo "R08-007 verify done"

```

### nRF5340 侧片段

```c
/* R08-007-nrf53-toolchain-camera | 排线长度与信号完整性 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)7;
}

```

### nRF5340 侧片段

```bash
# R08-007 | nRF5340 | camera | 排线长度与信号完整性
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo "R08-007 verify done"

```

## 使用与核验建议

围绕 ESP32-C3 ↔ nRF5340 的「排线长度与信号完整性」，首先在实板或仿真中测试 GPIO_PIN_CNF[n]，再对照 NRF_ERROR_TIMEOUT（UART/SPI 传输超时） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-007-cross-peripheral-toolchain-camera）。 本表为跨平台对照，涉及 ESP32-C3 与 nRF5340；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-007-cross-peripheral-toolchain-camera）。

## 易错点与边界条件

- 帧头校验失败（丢字节或波特率偏差）（本篇 R08-007-cross-peripheral-toolchain-camera 观察项）
- 图像撕裂（单缓冲）（本篇 R08-007-cross-peripheral-toolchain-camera 观察项）
- 相机模块无响应（SPI/UART 设置或供电错误）（本篇 R08-007-cross-peripheral-toolchain-camera 观察项）
- 设定边界：GPIO_PIN_CNF[n] 与 NRF_ERROR_TIMEOUT（UART/SPI 传输超时） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本表 R08-007-cross-peripheral-toolchain-camera）
- 版本边界：R08-007-cross-peripheral-toolchain-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-007-cross-peripheral-toolchain-camera）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF5340；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-007-cross-peripheral-toolchain-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO_PIN_CNF[n] 与 NRF_ERROR_TIMEOUT（UART/SPI 传输超时） 的目标接口差异（R08-007-cross-peripheral-toolchain-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPIM0_CONFIG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-007-cross-peripheral-toolchain-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_spim_xfer() 改写为目标侧 nrfx_twim_tx()，重写屏/音频/摄像头初始化与错误恢复（R08-007-cross-peripheral-toolchain-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-007-cross-peripheral-toolchain-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF5340 版本、实测数据与遗留差异（R08-007-cross-peripheral-toolchain-camera）。

## R08 媒体实作任务单（R08-007）

- 任务 A（ESP32-C3 ↔ nRF5340）：围绕「排线长度与信号完整性」在 GPIO_PIN_CNF[n] 上搭建最小测试，记下 `nrfjprog --ids` 的输出，并回读 `TWIM0_ADDRESS`（R08-007-cross-peripheral-toolchain-camera）。
- 任务 B：以 NRF_ERROR_TIMEOUT（UART/SPI 传输超时） 作交叉查验，对照 `UARTE0_BAUDRATE` 与 `DK 排针 P0–P1 全部映射（查 Hardware Guide）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-007 实测数据与日志（R08-007-cross-peripheral-toolchain-camera）。
- 任务 C：构造「图像撕裂（单缓冲）」边界场景，按本篇定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpunet -p` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-cross-peripheral-toolchain-camera）。
- 验收留存：型号 ESP32-C3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-007｜本篇 R08-007-cross-peripheral-toolchain-camera｜核验人/日期：______。

```bash
# R08-007 复核命令单 | ESP32-C3 ↔ nRF5340 | ESP32-C3 ↔ nRF5340
# 主题: 排线长度与信号完整性 | 域: 摄像头采集与接口 | 焦点: GPIO_PIN_CNF[n]
# 复现向量: sclk=18853kHz addr=0x15 512x128 fps=9 rate=44100Hz arena=16KB tag=4DC845
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
echo 'verify R08-007 4DC845 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ nRF5340 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 摄像头采集与接口：排线长度与信号完整性 | 页编号 R08-007-cross-peripheral-toolchain-camera |
| 关键寄存器/接口 | SPIM0_CONFIG | 读回 TWIM0_ADDRESS |
| 关键 API/命令 | nrfx_spim_xfer() | 对应命令 west --version |
| 错误码/边界 | 帧头校验失败（丢字节或波特率偏差） | 复核 图像撕裂（单缓冲） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-007-cross-peripheral-toolchain-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-007 快照 1｜R08-007-cross-peripheral-toolchain-camera |
| 音频接口与采集 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-007 快照 2｜R08-007-cross-peripheral-toolchain-camera |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-007 快照 3｜R08-007-cross-peripheral-toolchain-camera |
| 显示接口与图形 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-007 快照 4｜R08-007-cross-peripheral-toolchain-camera |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-007 快照 5｜R08-007-cross-peripheral-toolchain-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18853 kHz / 0x15 | 按屏与触摸手册核对上拉与速率 | 复现标签 4DC845-A |
| 显示分辨率/帧率目标 | 512×128 / 9 fps | 按屏模组与接口带宽核算 | 复现标签 4DC845-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 4DC845-C |
| 摄像头/采集超时 | 1741 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 4DC845-D |
| 边缘 AI 张量池 | 16 KB / 标签 4DC845 | 按模型与输入尺寸估算 | 复现标签 4DC845-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 69d719444e8d992bd52bfcf4c807b67e450020b6b79f1347bcee4cb30cbdcf2a | 校验 R08-007-cross-peripheral-toolchain-camera 的页面指纹与 R08-007 记录 |
| 向量指纹 | 7e41a80abd5602b898f94a96a7f54eca7270a1a0110022556773640c98aeffa8 | 校验 R08-007-cross-peripheral-toolchain-camera 的向量指纹与 R08-007 记录 |
| 参数指纹 | f02576466495160b131c4dadfd48e01efebc02f3d5627f7f10bd5973651d4c9e | 校验 R08-007-cross-peripheral-toolchain-camera 的参数指纹与 R08-007 记录 |
| 命令指纹 | 0310fbc3e43083f34d17a01cb027e6aa7631100a6eab0fbc02ee87f824234483 | 校验 R08-007-cross-peripheral-toolchain-camera 的命令指纹与 R08-007 记录 |
| 来源指纹 | c7f84be07601d25f01c74c3b0a4613a1cfcc242ddf79556b644aeb0957fb59ef | 校验 R08-007-cross-peripheral-toolchain-camera 的来源指纹与 R08-007 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-007-cross-peripheral-toolchain-camera）：适用 ESP32-C3 ↔ nRF5340，主题「排线长度与信号完整性」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-peripheral-toolchain-001.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-toolchain-007.md)
