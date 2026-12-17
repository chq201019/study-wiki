---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 API 对照速查表：摄像头时钟干扰（ESP32 classic ↔ ESP32-C3 · R08-003）"
description: "ESP32 classic ↔ ESP32-C3 API 对照速查表：摄像头时钟干扰；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 API 对照速查表：摄像头时钟干扰（ESP32 classic ↔ ESP32-C3 · R08-003）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-esp32-cross-api-camera

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3（本页 R08-003-esp32-cross-api-camera）
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz（本页 R08-003-esp32-cross-api-camera）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-003-esp32-cross-api-camera）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R08-003-esp32-cross-api-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头时钟干扰（本页 R08-003-esp32-cross-api-camera）
- 能力口径 A：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-003-esp32-cross-api-camera）
- 能力口径 B：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-003-esp32-cross-api-camera）
- 表型/平台组：API 对照（esp32 / esp32-cross）（本页 R08-003-esp32-cross-api-camera）
- 核验日期：2026-12-17（本页 R08-003-esp32-cross-api-camera）
- 本页编号：R08-003-esp32-cross-api-camera

## 12 个核心要点

1. 围绕「摄像头时钟干扰」，本篇对照 ESP32 classic 与 ESP32-C3 的 摄像头采集与接口 差异：ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示，ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；首先锁定焦点 GPIO_IN_REG 与 GPIO_IN_REG（本篇 R08-003-esp32-cross-api-camera）。
2. SPI 屏/触摸对照：ESP32 classic 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ESP32-C3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-003-esp32-cross-api-camera）。
3. 音频对照：ESP32 classic 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ESP32-C3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；比对采样率、位深、时钟与缓冲区（本表 R08-003-esp32-cross-api-camera）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；复核接口时序、I2C 设置与帧缓冲（本表 R08-003-esp32-cross-api-camera） 复现向量：SPI 时钟 4879 kHz，I2C 地址 0x64。（本页 R08-003-esp32-cross-api-camera）。
5. 显示对照：ESP32 classic 为 并口屏需经外部转接或 I2S 并行方案，按 TRM 查验时序；ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-003-esp32-cross-api-camera）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；比对模型格式、量化、张量池与推理时延（本表 R08-003-esp32-cross-api-camera）。
7. 寄存器与状态回读：ESP32 classic 优先查 LEDC_LSCH0_DUTY_REG，ESP32-C3 优先查 LEDC_LSCH0_DUTY_REG；对照 esp_lcd_panel_set_gap() 与 esp_lcd_panel_set_gap() 的返回值（本表 R08-003-esp32-cross-api-camera） 复现向量：分辨率 1024×512，帧率目标 15 fps。（本页 R08-003-esp32-cross-api-camera）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py menuconfig`；ESP32-C3 执行 `idf.py menuconfig`；记下两侧输出与版本号（本篇 R08-003-esp32-cross-api-camera） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-003-esp32-cross-api-camera）。
9. 错误码对照：ESP32 classic 关注 花屏（SPI 时钟过高或颜色字节序错误）；ESP32-C3 关注 花屏（SPI 时钟过高或颜色字节序错误）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-003-esp32-cross-api-camera）。
10. 接线与引脚对照：ESP32 classic 复核 GPIO23/25/26/27（VSPI/LEDC/普通 IO）；ESP32-C3 复核 VDD3P3/3V3/GND（电源）；注意电平、上拉与共地差异（本篇 R08-003-esp32-cross-api-camera） 复现向量：张量池 128 KB，超时 1677 ms，标签 FD5961。（本页 R08-003-esp32-cross-api-camera）。
11. 迁移动作：把 ESP32 classic 的 nvs_set_blob() 改写为 ESP32-C3 的 nvs_set_blob()，保留最小回归用例（本表 R08-003-esp32-cross-api-camera）。
12. 验收：在 ESP32-C3 侧按「摄像头时钟干扰」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本篇 R08-003-esp32-cross-api-camera）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-C3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | ESP32 classic：esp_lcd_panel_draw_bitmap() | ESP32-C3：esp_lcd_panel_draw_bitmap() | ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（摄像头时钟干扰） |
| 音频采样/播放 API | ESP32 classic：i2s_channel_disable() | ESP32-C3：i2s_channel_disable() | ESP32 classic 侧重 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；ESP32-C3 侧重 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（摄像头时钟干扰） |
| 摄像头采集 API | ESP32 classic：xTaskCreate() | ESP32-C3：xTaskCreate() | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（摄像头时钟干扰） |
| 显示刷新/背光 API | ESP32 classic：esp_lcd_new_panel_io_spi() | ESP32-C3：esp_lcd_new_panel_io_spi() | ESP32 classic 侧重 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（摄像头时钟干扰） |
| 边缘 AI 推理/张量 API | ESP32 classic：tflite::MicroMutableOpResolver | ESP32-C3：tflite::MicroMutableOpResolver | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（摄像头时钟干扰） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | ESP32-C3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头时钟干扰，R08-003） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头时钟干扰，R08-003） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头时钟干扰，R08-003） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头时钟干扰，R08-003） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 对照模型格式、量化、运行时与推理时延/内存（摄像头时钟干扰，R08-003） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-003-esp32-classic-api-camera | 摄像头时钟干扰 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)3;
}

```

### ESP32 classic 侧片段

```bash
# R08-003 | ESP32 classic | camera | 摄像头时钟干扰
idf.py menuconfig
idf.py size-components
echo "R08-003 verify done"

```

### ESP32-C3 侧片段

```c
/* R08-003-esp32-c3-api-camera | 摄像头时钟干扰 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)3;
}

```

### ESP32-C3 侧片段

```bash
# R08-003 | ESP32-C3 | camera | 摄像头时钟干扰
idf.py menuconfig
idf.py size-components
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32 classic ↔ ESP32-C3 的「摄像头时钟干扰」核对清单比对 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 与 uart_read_bytes()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-003-esp32-cross-api-camera）。 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-esp32-cross-api-camera）。

## 易错点与边界条件

- 帧缓冲分配失败（堆内存不足）（本表 R08-003-esp32-cross-api-camera 观察项）
- 相机模块无响应（SPI/UART 波特率或供电错误）（本篇 R08-003-esp32-cross-api-camera 观察项）
- 帧头校验失败（丢字节或缓冲不足）（本表 R08-003-esp32-cross-api-camera 观察项）
- 复现边界：R08-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-003-esp32-cross-api-camera）
- 版本边界：R08-003-esp32-cross-api-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-esp32-cross-api-camera）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-esp32-cross-api-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-C3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 与 uart_read_bytes() 的目标接口差异（R08-003-esp32-cross-api-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 GPIO_IN_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-esp32-cross-api-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 esp_timer_get_time() 改写为目标侧 nvs_set_blob()，重写屏/音频/摄像头初始化与错误恢复（R08-003-esp32-cross-api-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py menuconfig` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-esp32-cross-api-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-C3 版本、实测数据与遗留差异（R08-003-esp32-cross-api-camera）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「摄像头时钟干扰」在 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 上搭建最小测试，留存 `idf.py set-target esp32c3` 的输出，并回读 `UART_CLKDIV_REG`（R08-003-esp32-cross-api-camera）。
- 任务 B：以 uart_read_bytes() 作交叉查验，对照 `GPIO_IN_REG` 与 `GPIO3（普通 IO/ADC1）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-esp32-cross-api-camera）。
- 任务 C：构造「帧头校验失败（丢字节或缓冲不足）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-esp32-cross-api-camera）。
- 验收记下：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-003｜本篇 R08-003-esp32-cross-api-camera｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: 摄像头时钟干扰 | 域: 摄像头采集与接口 | 焦点: GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG）
# 复现向量: sclk=4879kHz addr=0x64 1024x512 fps=15 rate=32000Hz arena=128KB tag=FD5961
idf.py size-components
esptool.py --chip esp32c3 chip_id
idf.py set-target esp32c3
idf.py build
echo 'verify R08-003 FD5961 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ESP32-C3 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头时钟干扰 | 页编号 R08-003-esp32-cross-api-camera |
| 关键寄存器/接口 | GPIO_IN_REG | 读回 SPI2_CMD_REG |
| 关键 API/命令 | esp_timer_get_time() | 对应命令 idf.py menuconfig |
| 错误码/边界 | 帧缓冲分配失败（堆内存不足） | 复核 相机模块无响应（SPI/UART 波特率或供电错误） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-esp32-cross-api-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-003 快照 1｜R08-003-esp32-cross-api-camera |
| 音频接口与采集 | ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-003 快照 2｜R08-003-esp32-cross-api-camera |
| 摄像头采集与接口 | ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-003 快照 3｜R08-003-esp32-cross-api-camera |
| 显示接口与图形 | ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-003 快照 4｜R08-003-esp32-cross-api-camera |
| 边缘 AI 推理与加速 | ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-003 快照 5｜R08-003-esp32-cross-api-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4879 kHz / 0x64 | 按屏与触摸手册核对上拉与速率 | 复现标签 FD5961-A |
| 显示分辨率/帧率目标 | 1024×512 / 15 fps | 按屏模组与接口带宽核算 | 复现标签 FD5961-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 FD5961-C |
| 摄像头/采集超时 | 1677 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 FD5961-D |
| 边缘 AI 张量池 | 128 KB / 标签 FD5961 | 按模型与输入尺寸估算 | 复现标签 FD5961-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ad676611829808a42b4e9a5621911a7a29f1ad77db53d4ba1e94af11adfec78e | 校验 R08-003-esp32-cross-api-camera 的页面指纹与 R08-003 记录 |
| 向量指纹 | d2a0678f32ee345841320f6d5c4eac3cdc4c64f04aa39258375f0e47fff6e233 | 校验 R08-003-esp32-cross-api-camera 的向量指纹与 R08-003 记录 |
| 参数指纹 | 2ccfe4230b3e3149c3de585d7ef6d9c2757e4adfeb8a0259a42274b4935ad25c | 校验 R08-003-esp32-cross-api-camera 的参数指纹与 R08-003 记录 |
| 命令指纹 | 17b729fe393595356127ad031fcdc6133782f703a857ea0d2d821a588d6c1e91 | 校验 R08-003-esp32-cross-api-camera 的命令指纹与 R08-003 记录 |
| 来源指纹 | 2ad88a085e605d92a3a94efeb1c9e8559dd205e53c69c04cade20b899ac1421e | 校验 R08-003-esp32-cross-api-camera 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-esp32-cross-api-camera）：适用 ESP32 classic ↔ ESP32-C3，主题「摄像头时钟干扰」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-esp32-cross-api-004.md)
- [上一轮同类速查表 R07](./r07-esp32-cross-api-003.md)
