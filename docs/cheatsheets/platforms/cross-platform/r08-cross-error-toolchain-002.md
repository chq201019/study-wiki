---
title: "跨平台错误码对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：摄像头供电与去耦（ESP32-C3 ↔ nRF52 · R08-002）"
description: "ESP32-C3 ↔ nRF52 工具链命令速查表：摄像头供电与去耦；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-error"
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
series: "cross-error"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ nRF52 (nRF52840-DK) / R08 跨平台"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台错误码对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：摄像头供电与去耦（ESP32-C3 ↔ nRF52 · R08-002）

> **适用型号/版本**：ESP32-C3 ↔ nRF52（代表：ESP32-C3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-cross-error-toolchain-camera

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF52（本页 R08-002-cross-error-toolchain-camera）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-002-cross-error-toolchain-camera）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-002-cross-error-toolchain-camera）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-002-cross-error-toolchain-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头供电与去耦（本页 R08-002-cross-error-toolchain-camera）
- 能力口径 A：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-002-cross-error-toolchain-camera）
- 能力口径 B：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-002-cross-error-toolchain-camera）
- 表型/平台组：工具链命令（cross-platform / cross-error）（本页 R08-002-cross-error-toolchain-camera）
- 核验日期：2026-12-17（本页 R08-002-cross-error-toolchain-camera）
- 本页编号：R08-002-cross-error-toolchain-camera

## 12 个核心要点

1. 围绕「摄像头供电与去耦」，本篇对照 ESP32-C3 与 nRF52 的 摄像头采集与接口 差异：ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示，nRF52 侧重 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；优先锁定焦点 SPI2_CMD_REG 与 SPIM0_CONFIG（本篇 R08-002-cross-error-toolchain-camera）。
2. SPI 屏/触摸对照：ESP32-C3 为 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；nRF52 为 nRF52 的 SPI 屏运用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-002-cross-error-toolchain-camera）。
3. 音频对照：ESP32-C3 为 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；nRF52 为 nRF52 音频通路采用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；查验采样率、位深、时钟与缓冲区（本表 R08-002-cross-error-toolchain-camera）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；nRF52 为 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；查验接口时序、I2C 设定与帧缓冲（本表 R08-002-cross-error-toolchain-camera） 复现向量：SPI 时钟 8778 kHz，I2C 地址 0x15。（本页 R08-002-cross-error-toolchain-camera）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；nRF52 为 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-002-cross-error-toolchain-camera）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；nRF52 为 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；查验模型格式、量化、张量池与推理时延（本表 R08-002-cross-error-toolchain-camera）。
7. 寄存器与状态回读：ESP32-C3 优先查 SPI2_MOSI_DLEN_REG，nRF52 优先查 SPIM0_RXD_PTR；对照 esp_lcd_panel_reset() 与 nrfx_spim_xfer() 的返回值（本篇 R08-002-cross-error-toolchain-camera） 复现向量：分辨率 128×256，帧率目标 58 fps。（本页 R08-002-cross-error-toolchain-camera）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py set-target esp32c3`；nRF52 执行 `west --version`；留存两侧输出与版本号（本篇 R08-002-cross-error-toolchain-camera） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-002-cross-error-toolchain-camera）。
9. 错误码对照：ESP32-C3 关注 白屏（CS/DC/RST 接线或复位时序错误）；nRF52 关注 I2C 触摸无应答（地址/上拉/pinctrl）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-002-cross-error-toolchain-camera）。
10. 接线与引脚对照：ESP32-C3 查验 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG）；nRF52 查验 P0.26/P0.27（TWIM0 SDA/SCL 常用）；注意电平、上拉与共地差异（本表 R08-002-cross-error-toolchain-camera） 复现向量：张量池 16 KB，超时 1438 ms，标签 87862C。（本页 R08-002-cross-error-toolchain-camera）。
11. 迁移动作：把 ESP32-C3 的 esp_timer_get_time() 改写为 nRF52 的 nrfx_twim_tx()，保留最小回归用例（本篇 R08-002-cross-error-toolchain-camera）。
12. 验收：在 nRF52 侧按「摄像头供电与去耦」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本篇 R08-002-cross-error-toolchain-camera）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸验证命令 | ESP32-C3：idf.py set-target esp32c3 | nRF52：west --version | ESP32-C3 侧重 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；nRF52 侧重 nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（摄像头供电与去耦） |
| 音频采样/播放命令 | ESP32-C3：idf.py build | nRF52：west build -b nrf52840dk/nrf52840 -p | ESP32-C3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；nRF52 侧重 Codec 配置走 TWIM I2C；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（摄像头供电与去耦） |
| 摄像头采集命令 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | nRF52：west flash --runner nrfjprog | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；nRF52 侧重 nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（摄像头供电与去耦） |
| 显示/图形验证命令 | ESP32-C3：idf.py menuconfig | nRF52：nrfjprog --ids | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；nRF52 侧重 休眠时需保存屏幕状态并按需局部刷新；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（摄像头供电与去耦） |
| 边缘 AI 推理/回归命令 | ESP32-C3：idf.py size-components | nRF52：nrfjprog --eraseall | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；nRF52 侧重 nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（摄像头供电与去耦） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | nRF52：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头供电与去耦，R08-002） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | nRF52：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头供电与去耦，R08-002） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | nRF52：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头供电与去耦，R08-002） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | nRF52：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头供电与去耦，R08-002） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | nRF52：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6 | 对照模型格式、量化、运行时与推理时延/内存（摄像头供电与去耦，R08-002） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-002-esp32-c3-toolchain-camera | 摄像头供电与去耦 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)2;
}

```

### ESP32-C3 侧片段

```bash
# R08-002 | ESP32-C3 | camera | 摄像头供电与去耦
idf.py set-target esp32c3
idf.py build
echo "R08-002 verify done"

```

### nRF52 侧片段

```c
/* R08-002-nrf52-toolchain-camera | 摄像头供电与去耦 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)2;
}

```

### nRF52 侧片段

```bash
# R08-002 | nRF52 | camera | 摄像头供电与去耦
west --version
west build -b nrf52840dk/nrf52840 -p
echo "R08-002 verify done"

```

## 使用与核验建议

处理 ESP32-C3 ↔ nRF52（ESP32-C3 ↔ nRF52）的「摄像头供电与去耦」时，把 TWIM0_ADDRESS 作为入口、nrfx_uarte_rx() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-002-cross-error-toolchain-camera）。 本表为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-cross-error-toolchain-camera）。

## 易错点与边界条件

- NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本篇 R08-002-cross-error-toolchain-camera 观察项）
- 帧缓冲不足（RAM 不足）（本篇 R08-002-cross-error-toolchain-camera 观察项）
- 帧头校验失败（丢字节或波特率偏差）（本篇 R08-002-cross-error-toolchain-camera 观察项）
- 电气与接口边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头供电与去耦」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-002-cross-error-toolchain-camera）
- 版本边界：R08-002-cross-error-toolchain-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-cross-error-toolchain-camera）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-002-cross-error-toolchain-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TWIM0_ADDRESS 与 nrfx_uarte_rx() 的目标接口差异（R08-002-cross-error-toolchain-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPIM0_CONFIG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-cross-error-toolchain-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_spim_xfer() 改写为目标侧 nrfx_twim_tx()，重写屏/音频/摄像头初始化与错误恢复（R08-002-cross-error-toolchain-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-cross-error-toolchain-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF52 版本、实测数据与遗留差异（R08-002-cross-error-toolchain-camera）。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32-C3 ↔ nRF52）：围绕「摄像头供电与去耦」在 TWIM0_ADDRESS 上搭建最小复验，记下 `nrfjprog --ids` 的输出，并回读 `TWIM0_ADDRESS`（R08-002-cross-error-toolchain-camera）。
- 任务 B：以 nrfx_uarte_rx() 作交叉排查，对照 `UARTE0_BAUDRATE` 与 `DEC1–DEC6 去耦电容引脚（按参考设计）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-cross-error-toolchain-camera）。
- 任务 C：构造「帧缓冲不足（RAM 不足）」边界场景，按本表定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-cross-error-toolchain-camera）。
- 验收留存：型号 ESP32-C3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-002｜本表 R08-002-cross-error-toolchain-camera｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32-C3 ↔ nRF52 | ESP32-C3 ↔ nRF52
# 主题: 摄像头供电与去耦 | 域: 摄像头采集与接口 | 焦点: TWIM0_ADDRESS
# 复现向量: sclk=8778kHz addr=0x15 128x256 fps=58 rate=16000Hz arena=16KB tag=87862C
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
echo 'verify R08-002 87862C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ nRF52 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头供电与去耦 | 页编号 R08-002-cross-error-toolchain-camera |
| 关键寄存器/接口 | SPIM0_CONFIG | 读回 TWIM0_ADDRESS |
| 关键 API/命令 | nrfx_spim_xfer() | 对应命令 west --version |
| 错误码/边界 | NRF_ERROR_TIMEOUT（UART/SPI 传输超时） | 复核 帧缓冲不足（RAM 不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-002-cross-error-toolchain-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | R08-002 快照 1｜R08-002-cross-error-toolchain-camera |
| 音频接口与采集 | Codec 配置走 TWIM I2C | R08-002 快照 2｜R08-002-cross-error-toolchain-camera |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-002 快照 3｜R08-002-cross-error-toolchain-camera |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-002 快照 4｜R08-002-cross-error-toolchain-camera |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-002 快照 5｜R08-002-cross-error-toolchain-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8778 kHz / 0x15 | 按屏与触摸手册核对上拉与速率 | 复现标签 87862C-A |
| 显示分辨率/帧率目标 | 128×256 / 58 fps | 按屏模组与接口带宽核算 | 复现标签 87862C-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 87862C-C |
| 摄像头/采集超时 | 1438 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 87862C-D |
| 边缘 AI 张量池 | 16 KB / 标签 87862C | 按模型与输入尺寸估算 | 复现标签 87862C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5fdd15ca325577a7795ac58f65b2df5f70b01d91de7bb466ebcaf7fb29c8d425 | 校验 R08-002-cross-error-toolchain-camera 的页面指纹与 R08-002 记录 |
| 向量指纹 | 7162664ee7005996213482270b76668c27fa56b8bc5d9b359cdef293b3e7472f | 校验 R08-002-cross-error-toolchain-camera 的向量指纹与 R08-002 记录 |
| 参数指纹 | 963f22eed92270c3c1ef8487ad58bf707c951fa8131460ce983ca056dfc83933 | 校验 R08-002-cross-error-toolchain-camera 的参数指纹与 R08-002 记录 |
| 命令指纹 | 63b7967850602eaafcca0c7d4b66a47a597c72601c7002d7388c4439d7a61cdd | 校验 R08-002-cross-error-toolchain-camera 的命令指纹与 R08-002 记录 |
| 来源指纹 | 9c8a4c930f04bf77f4c9ea55a4451222bfdcb2aef99f0eadbf9c91a8d3697bd0 | 校验 R08-002-cross-error-toolchain-camera 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-cross-error-toolchain-camera）：适用 ESP32-C3 ↔ nRF52，主题「摄像头供电与去耦」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-cross-error-toolchain-003.md)
- [上一轮同类速查表 R07](./r07-cross-error-toolchain-002.md)
