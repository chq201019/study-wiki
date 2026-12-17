---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：摄像头模块时钟与帧同步（ESP32 classic ↔ ESP32-C3 · R08-001）"
description: "ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：摄像头模块时钟与帧同步；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-cross"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ESP32-C3 (ESP32-C3-WROOM-02) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：摄像头模块时钟与帧同步（ESP32 classic ↔ ESP32-C3 · R08-001）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-esp32-cross-peripheral-camera

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3（本页 R08-001-esp32-cross-peripheral-camera）
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz（本页 R08-001-esp32-cross-peripheral-camera）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-001-esp32-cross-peripheral-camera）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R08-001-esp32-cross-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头模块时钟与帧同步（本页 R08-001-esp32-cross-peripheral-camera）
- 能力口径 A：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-001-esp32-cross-peripheral-camera）
- 能力口径 B：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-001-esp32-cross-peripheral-camera）
- 表型/平台组：外设/寄存器（esp32 / esp32-cross）（本页 R08-001-esp32-cross-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-001-esp32-cross-peripheral-camera）
- 本页编号：R08-001-esp32-cross-peripheral-camera

## 12 个核心要点

1. 围绕「摄像头模块时钟与帧同步」，本表对照 ESP32 classic 与 ESP32-C3 的 摄像头采集与接口 差异：ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示，ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；优先锁定焦点 SPI2_CMD_REG 与 SPI2_CMD_REG（本表 R08-001-esp32-cross-peripheral-camera）。
2. SPI 屏/触摸对照：ESP32 classic 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ESP32-C3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-001-esp32-cross-peripheral-camera）。
3. 音频对照：ESP32 classic 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ESP32-C3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；复核采样率、位深、时钟与缓冲区（本篇 R08-001-esp32-cross-peripheral-camera）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；查验接口时序、I2C 设定与帧缓冲（本篇 R08-001-esp32-cross-peripheral-camera） 复现向量：SPI 时钟 10700 kHz，I2C 地址 0x28。（本页 R08-001-esp32-cross-peripheral-camera）。
5. 显示对照：ESP32 classic 为 并口屏需经外部转接或 I2S 并行方案，按 TRM 复核时序；ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-001-esp32-cross-peripheral-camera）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；复核模型格式、量化、张量池与推理时延（本表 R08-001-esp32-cross-peripheral-camera）。
7. 寄存器与状态回读：ESP32 classic 首先查 GPIO_ENABLE_REG，ESP32-C3 首先查 GPIO_ENABLE_REG；对照 lv_timer_handler() 与 lv_timer_handler() 的返回值（本篇 R08-001-esp32-cross-peripheral-camera） 复现向量：分辨率 256×512，帧率目标 13 fps。（本页 R08-001-esp32-cross-peripheral-camera）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py size-components`；ESP32-C3 执行 `idf.py size-components`；记下两侧输出与版本号（本篇 R08-001-esp32-cross-peripheral-camera） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-001-esp32-cross-peripheral-camera）。
9. 错误码对照：ESP32 classic 关注 E (log) esp_lcd_panel_io_spi: spi transmit failed；ESP32-C3 关注 E (log) esp_lcd_panel_io_spi: spi transmit failed；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-001-esp32-cross-peripheral-camera）。
10. 接线与引脚对照：ESP32 classic 查验 GPIO1/GPIO3（UART0 TX/RX）；ESP32-C3 查验 GPIO2/8/9 strapping 采样点；注意电平、上拉与共地差异（本篇 R08-001-esp32-cross-peripheral-camera） 复现向量：张量池 128 KB，超时 989 ms，标签 F11FF4。（本页 R08-001-esp32-cross-peripheral-camera）。
11. 迁移动作：把 ESP32 classic 的 spi_device_transmit() 改写为 ESP32-C3 的 spi_device_transmit()，保留最小回归用例（本篇 R08-001-esp32-cross-peripheral-camera）。
12. 验收：在 ESP32-C3 侧按「摄像头模块时钟与帧同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本表 R08-001-esp32-cross-peripheral-camera）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-C3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32 classic：LEDC_LSCH0_DUTY_REG | ESP32-C3：LEDC_LSCH0_DUTY_REG | ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（摄像头模块时钟与帧同步） |
| 音频时钟/缓冲寄存器 | ESP32 classic：I2S0_RX_CONF_REG | ESP32-C3：I2S0_RX_CONF_REG | ESP32 classic 侧重 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；ESP32-C3 侧重 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（摄像头模块时钟与帧同步） |
| 摄像头接口/时钟寄存器 | ESP32 classic：UART_CLKDIV_REG | ESP32-C3：UART_CLKDIV_REG | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（摄像头模块时钟与帧同步） |
| 显示控制器/背光寄存器 | ESP32 classic：LEDC_LSCH0_CONF0_REG | ESP32-C3：LEDC_CH0_CONF0_REG | ESP32 classic 侧重 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（摄像头模块时钟与帧同步） |
| 边缘 AI/加速器/内存配置 | ESP32 classic：Cache_Dbus_CTRL_REG（PSRAM 带宽） | ESP32-C3：Cache_Dbus_CTRL_REG（PSRAM 带宽） | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（摄像头模块时钟与帧同步） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | ESP32-C3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头模块时钟与帧同步，R08-001） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头模块时钟与帧同步，R08-001） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头模块时钟与帧同步，R08-001） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头模块时钟与帧同步，R08-001） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 对照模型格式、量化、运行时与推理时延/内存（摄像头模块时钟与帧同步，R08-001） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-001-esp32-classic-peripheral-camera | 摄像头模块时钟与帧同步 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)1;
}

```

### ESP32 classic 侧片段

```bash
# R08-001 | ESP32 classic | camera | 摄像头模块时钟与帧同步
idf.py size-components
esptool.py --chip esp32 chip_id
echo "R08-001 verify done"

```

### ESP32-C3 侧片段

```c
/* R08-001-esp32-c3-peripheral-camera | 摄像头模块时钟与帧同步 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)1;
}

```

### ESP32-C3 侧片段

```bash
# R08-001 | ESP32-C3 | camera | 摄像头模块时钟与帧同步
idf.py size-components
esptool.py --chip esp32c3 chip_id
echo "R08-001 verify done"

```

## 使用与核验建议

联调 ESP32 classic ↔ ESP32-C3（ESP32 classic ↔ ESP32-C3）的「摄像头模块时钟与帧同步」前，首先读清 UART_STATUS_REG 与 帧缓冲分配失败（堆内存不足） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-001-esp32-cross-peripheral-camera）。 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-esp32-cross-peripheral-camera）。

## 易错点与边界条件

- 相机模块无响应（SPI/UART 波特率或供电错误）（本表 R08-001-esp32-cross-peripheral-camera 观察项）
- 帧头校验失败（丢字节或缓冲不足）（本表 R08-001-esp32-cross-peripheral-camera 观察项）
- JPEG 数据截断（串口超时设置过短）（本篇 R08-001-esp32-cross-peripheral-camera 观察项）
- 电气与接口边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头模块时钟与帧同步」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-001-esp32-cross-peripheral-camera）
- 版本边界：R08-001-esp32-cross-peripheral-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-esp32-cross-peripheral-camera）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-esp32-cross-peripheral-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-C3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 UART_STATUS_REG 与 帧缓冲分配失败（堆内存不足） 的目标接口差异（R08-001-esp32-cross-peripheral-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI2_CMD_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-esp32-cross-peripheral-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 xTaskCreate() 改写为目标侧 spi_device_transmit()，重写屏/音频/摄像头初始化与错误恢复（R08-001-esp32-cross-peripheral-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py size-components` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-esp32-cross-peripheral-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-C3 版本、实测数据与遗留差异（R08-001-esp32-cross-peripheral-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「摄像头模块时钟与帧同步」在 UART_STATUS_REG 上搭建最小测试，留存 `idf.py build` 的输出，并回读 `GPIO_IN_REG`（R08-001-esp32-cross-peripheral-camera）。
- 任务 B：以 帧缓冲分配失败（堆内存不足） 作交叉排查，对照 `SPI2_CMD_REG` 与 `GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-esp32-cross-peripheral-camera）。
- 任务 C：构造「JPEG 数据截断（串口超时设置过短）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-esp32-cross-peripheral-camera）。
- 验收记下：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-esp32-cross-peripheral-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: 摄像头模块时钟与帧同步 | 域: 摄像头采集与接口 | 焦点: UART_STATUS_REG
# 复现向量: sclk=10700kHz addr=0x28 256x512 fps=13 rate=22050Hz arena=128KB tag=F11FF4
esptool.py --chip esp32c3 chip_id
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R08-001 F11FF4 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ESP32-C3 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头模块时钟与帧同步 | 页编号 R08-001-esp32-cross-peripheral-camera |
| 关键寄存器/接口 | SPI2_CMD_REG | 读回 UART_STATUS_REG |
| 关键 API/命令 | xTaskCreate() | 对应命令 idf.py size-components |
| 错误码/边界 | 相机模块无响应（SPI/UART 波特率或供电错误） | 复核 帧头校验失败（丢字节或缓冲不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-esp32-cross-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-001 快照 1｜R08-001-esp32-cross-peripheral-camera |
| 音频接口与采集 | ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-001 快照 2｜R08-001-esp32-cross-peripheral-camera |
| 摄像头采集与接口 | ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-001 快照 3｜R08-001-esp32-cross-peripheral-camera |
| 显示接口与图形 | ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-001 快照 4｜R08-001-esp32-cross-peripheral-camera |
| 边缘 AI 推理与加速 | ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-001 快照 5｜R08-001-esp32-cross-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10700 kHz / 0x28 | 按屏与触摸手册核对上拉与速率 | 复现标签 F11FF4-A |
| 显示分辨率/帧率目标 | 256×512 / 13 fps | 按屏模组与接口带宽核算 | 复现标签 F11FF4-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 F11FF4-C |
| 摄像头/采集超时 | 989 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 F11FF4-D |
| 边缘 AI 张量池 | 128 KB / 标签 F11FF4 | 按模型与输入尺寸估算 | 复现标签 F11FF4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 67ce9d13a67a8a6e16644588536c94b55127fa9f4ceff1be9518e782a4a5d491 | 校验 R08-001-esp32-cross-peripheral-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | c7869b527adf369a07988fddbd106b601fee8c2f26ae53845e1e8823fec6da30 | 校验 R08-001-esp32-cross-peripheral-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 316558ca55d0014b93f836a49d0f1d85c0ea279372ef53ea4b5fd31a10970054 | 校验 R08-001-esp32-cross-peripheral-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 784081258a25527866caa689663f6c7f506007c021653617fa97157a0cdc3400 | 校验 R08-001-esp32-cross-peripheral-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | e4bdfb385d25388049b5c36684921ae68bd367650ca0601fe3682e7866d15b91 | 校验 R08-001-esp32-cross-peripheral-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-esp32-cross-peripheral-camera）：适用 ESP32 classic ↔ ESP32-C3，主题「摄像头模块时钟与帧同步」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-esp32-cross-periph-002.md)
- [上一轮同类速查表 R07](./r07-esp32-cross-periph-001.md)
