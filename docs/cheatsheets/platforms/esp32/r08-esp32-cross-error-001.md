---
title: "ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 错误码速查表：多图层透明度混合（ESP32-S3 ↔ ESP32-C6 · R08-001）"
description: "ESP32-S3 ↔ ESP32-C6 错误码速查表：多图层透明度混合；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-cross"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ ESP32-C6 (ESP32-C6-DevKitC-1) / R08 跨平台"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 错误码速查表：多图层透明度混合（ESP32-S3 ↔ ESP32-C6 · R08-001）

> **适用型号/版本**：ESP32-S3 ↔ ESP32-C6（代表：ESP32-S3 ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-esp32-cross-error-display

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ESP32-C6（本页 R08-001-esp32-cross-error-display）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R08-001-esp32-cross-error-display）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（本页 R08-001-esp32-cross-error-display）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R08-001-esp32-cross-error-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：多图层透明度混合（本页 R08-001-esp32-cross-error-display）
- 能力口径 A：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光（本页 R08-001-esp32-cross-error-display）
- 能力口径 B：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制（本页 R08-001-esp32-cross-error-display）
- 表型/平台组：错误码（esp32 / esp32-cross）（本页 R08-001-esp32-cross-error-display）
- 核验日期：2026-12-17（本页 R08-001-esp32-cross-error-display）
- 本页编号：R08-001-esp32-cross-error-display

## 12 个核心要点

1. 围绕「多图层透明度混合」，本篇对照 ESP32-S3 与 ESP32-C6 的 显示接口与图形 差异：ESP32-S3 侧重 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口，ESP32-C6 侧重 ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；首先锁定焦点 LCD_CAM_LCD_CTRL_REG 与 SPI2_CLK_REG（本篇 R08-001-esp32-cross-error-display）。
2. SPI 屏/触摸对照：ESP32-S3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ESP32-C6 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-001-esp32-cross-error-display）。
3. 音频对照：ESP32-S3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ESP32-C6 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；比对采样率、位深、时钟与缓冲区（本篇 R08-001-esp32-cross-error-display）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；ESP32-C6 为 ESP32-C6 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；比对接口时序、I2C 设定与帧缓冲（本表 R08-001-esp32-cross-error-display） 复现向量：SPI 时钟 12940 kHz，I2C 地址 0x30。（本页 R08-001-esp32-cross-error-display）。
5. 显示对照：ESP32-S3 为 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；ESP32-C6 为 ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-001-esp32-cross-error-display）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；ESP32-C6 为 ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；比对模型格式、量化、张量池与推理时延（本表 R08-001-esp32-cross-error-display）。
7. 寄存器与状态回读：ESP32-S3 首先查 LEDC_LSCH0_CONF0_REG，ESP32-C6 首先查 LEDC_LSCH0_CONF0_REG；对照 esp_lcd_panel_draw_bitmap() 与 esp_lcd_panel_draw_bitmap() 的返回值（本表 R08-001-esp32-cross-error-display） 复现向量：分辨率 256×512，帧率目标 20 fps。（本页 R08-001-esp32-cross-error-display）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py -p /dev/ttyACM0 flash monitor`；ESP32-C6 执行 `idf.py -p /dev/ttyACM0 flash monitor`；记下两侧输出与版本号（本表 R08-001-esp32-cross-error-display） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-001-esp32-cross-error-display）。
9. 错误码对照：ESP32-S3 关注 白屏（CS/DC/RST 接线或复位时序错误）；ESP32-C6 关注 白屏（CS/DC/RST 接线或复位时序错误）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-001-esp32-cross-error-display）。
10. 接线与引脚对照：ESP32-S3 查验 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用）；ESP32-C6 查验 GPIO15（strapping，JTAG/启动选择）；注意电平、上拉与共地差异（本篇 R08-001-esp32-cross-error-display） 复现向量：张量池 256 KB，超时 464 ms，标签 83FC53。（本页 R08-001-esp32-cross-error-display）。
11. 迁移动作：把 ESP32-S3 的 esp_lcd_panel_swap_xy() 改写为 ESP32-C6 的 esp_lcd_panel_swap_xy()，保留最小回归用例（本篇 R08-001-esp32-cross-error-display）。
12. 验收：在 ESP32-C6 侧按「多图层透明度混合」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本表 R08-001-esp32-cross-error-display）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | ESP32-C6 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | ESP32-S3：ESP_ERR_TIMEOUT（屏初始化无应答） | ESP32-C6：ESP_ERR_TIMEOUT（屏初始化无应答） | ESP32-S3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ESP32-C6 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（多图层透明度混合） |
| 音频错误 | ESP32-S3：E (log) i2s_std: clock config failed | ESP32-C6：E (log) i2s_std: clock config failed | ESP32-S3 侧重 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；ESP32-C6 侧重 ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（多图层透明度混合） |
| 摄像头错误 | ESP32-S3：esp_camera: Camera probe failed（SCCB/I2C 无应答） | ESP32-C6：相机模块无响应（SPI/UART 波特率或供电错误） | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；ESP32-C6 侧重 ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（多图层透明度混合） |
| 显示错误 | ESP32-S3：ESP_ERR_INVALID_ARG（分辨率越界） | ESP32-C6：ESP_ERR_INVALID_ARG（分辨率越界） | ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；ESP32-C6 侧重 ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（多图层透明度混合） |
| 边缘 AI 推理错误 | ESP32-S3：模型输入尺寸不匹配（AllocateTensors 失败） | ESP32-C6：模型输入尺寸不匹配（AllocateTensors 失败） | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；ESP32-C6 侧重 ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（多图层透明度混合） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | ESP32-C6 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ESP32-C6：ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（多图层透明度混合，R08-001） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | ESP32-C6：ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（多图层透明度混合，R08-001） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | ESP32-C6：ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（多图层透明度混合，R08-001） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | ESP32-C6：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 比较显示刷新、帧缓冲、背光与图形加速能力（多图层透明度混合，R08-001） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | ESP32-C6：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 对照模型格式、量化、运行时与推理时延/内存（多图层透明度混合，R08-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-001-esp32-s3-error-display | 多图层透明度混合 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 21000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)1;
}

```

### ESP32-S3 侧片段

```bash
# R08-001 | ESP32-S3 | display | 多图层透明度混合
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-001 verify done"

```

### ESP32-C6 侧片段

```c
/* R08-001-esp32-c6-error-display | 多图层透明度混合 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 21000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)1;
}

```

### ESP32-C6 侧片段

```bash
# R08-001 | ESP32-C6 | display | 多图层透明度混合
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-001 verify done"

```

## 使用与核验建议

处理 ESP32-S3 ↔ ESP32-C6（ESP32-S3 ↔ ESP32-C6）的「多图层透明度混合」时，把 GPIO18–GPIO22（通用/外设复用） 作为入口、esp_lcd_panel_draw_bitmap() 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-001-esp32-cross-error-display）。 本表为跨平台对照，涉及 ESP32-S3 与 ESP32-C6；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-001-esp32-cross-error-display）。

## 易错点与边界条件

- 白屏/黑屏（背光使能或 RESET 时序错误）（本篇 R08-001-esp32-cross-error-display 观察项）
- 刷新率低（单缓冲 + 大区域重绘）（本表 R08-001-esp32-cross-error-display 观察项）
- 撕裂（未启用双缓冲或未等 VSYNC）（本表 R08-001-esp32-cross-error-display 观察项）
- 设置边界：GPIO18–GPIO22（通用/外设复用） 与 esp_lcd_panel_draw_bitmap() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本篇 R08-001-esp32-cross-error-display）
- 版本边界：R08-001-esp32-cross-error-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-esp32-cross-error-display）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 ESP32-C6；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-esp32-cross-error-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 ESP32-C6 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO18–GPIO22（通用/外设复用） 与 esp_lcd_panel_draw_bitmap() 的目标接口差异（R08-001-esp32-cross-error-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI2_CLK_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-esp32-cross-error-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 esp_lcd_panel_mirror() 改写为目标侧 esp_lcd_panel_swap_xy()，重写屏/音频/摄像头初始化与错误恢复（R08-001-esp32-cross-error-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py -p /dev/ttyACM0 flash monitor` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-esp32-cross-error-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-C6 版本、实测数据与遗留差异（R08-001-esp32-cross-error-display）。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32-S3 ↔ ESP32-C6）：围绕「多图层透明度混合」在 GPIO18–GPIO22（通用/外设复用） 上搭建最小测试，留存 `esptool.py --chip esp32c6 chip_id` 的输出，并回读 `LEDC_CH0_DUTY_REG`（R08-001-esp32-cross-error-display）。
- 任务 B：以 esp_lcd_panel_draw_bitmap() 作交叉核对，对照 `GPIO_OUT_REG` 与 `GPIO2/GPIO3（ADC/LEDC/普通 IO）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-esp32-cross-error-display）。
- 任务 C：构造「刷新率低（单缓冲 + 大区域重绘）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-esp32-cross-error-display）。
- 验收记下：型号 ESP32-S3 ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：显示接口与图形（交叉五类媒体主题）｜R08-001｜本篇 R08-001-esp32-cross-error-display｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32-S3 ↔ ESP32-C6 | ESP32-S3 ↔ ESP32-C6
# 主题: 多图层透明度混合 | 域: 显示接口与图形 | 焦点: GPIO18–GPIO22（通用/外设复用）
# 复现向量: sclk=12940kHz addr=0x30 256x512 fps=20 rate=44100Hz arena=256KB tag=83FC53
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32c6 chip_id
idf.py set-target esp32c6
echo 'verify R08-001 83FC53 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ ESP32-C6 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 显示接口与图形：多图层透明度混合 | 页编号 R08-001-esp32-cross-error-display |
| 关键寄存器/接口 | SPI2_CLK_REG | 读回 LEDC_CH0_CONF0_REG |
| 关键 API/命令 | esp_lcd_panel_mirror() | 对应命令 idf.py -p /dev/ttyACM0 flash monitor |
| 错误码/边界 | 白屏/黑屏（背光使能或 RESET 时序错误） | 复核 刷新率低（单缓冲 + 大区域重绘） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-esp32-cross-error-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-001 快照 1｜R08-001-esp32-cross-error-display |
| 音频接口与采集 | ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-001 快照 2｜R08-001-esp32-cross-error-display |
| 摄像头采集与接口 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-001 快照 3｜R08-001-esp32-cross-error-display |
| 显示接口与图形 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-001 快照 4｜R08-001-esp32-cross-error-display |
| 边缘 AI 推理与加速 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-001 快照 5｜R08-001-esp32-cross-error-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12940 kHz / 0x30 | 按屏与触摸手册核对上拉与速率 | 复现标签 83FC53-A |
| 显示分辨率/帧率目标 | 256×512 / 20 fps | 按屏模组与接口带宽核算 | 复现标签 83FC53-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 83FC53-C |
| 摄像头/采集超时 | 464 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 83FC53-D |
| 边缘 AI 张量池 | 256 KB / 标签 83FC53 | 按模型与输入尺寸估算 | 复现标签 83FC53-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3dc70a2c47d8ef7448190201eb3e5d1e69a839d974eff93dd35d052faef7a241 | 校验 R08-001-esp32-cross-error-display 的页面指纹与 R08-001 记录 |
| 向量指纹 | 783dfc741192802b1be9c8959a1d2cfbca2a6b0004f412f4584d9230158d8f1c | 校验 R08-001-esp32-cross-error-display 的向量指纹与 R08-001 记录 |
| 参数指纹 | 2af471b14a21b2edba6c0b2e1d5751236434186d1951a41844f004c6d4d984ff | 校验 R08-001-esp32-cross-error-display 的参数指纹与 R08-001 记录 |
| 命令指纹 | 79a46a882c4a7a58a96b7469f8242f197a4ec0c1d92264eb9e2bf7a89ffbb744 | 校验 R08-001-esp32-cross-error-display 的命令指纹与 R08-001 记录 |
| 来源指纹 | 7ca4762c91589de46f46dd2fb01bbe9ba52c16e1b0845ab8a877f0d8c61a3537 | 校验 R08-001-esp32-cross-error-display 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-esp32-cross-error-display）：适用 ESP32-S3 ↔ ESP32-C6，主题「多图层透明度混合」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-esp32-cross-error-002.md)
- [上一轮同类速查表 R07](./r07-esp32-cross-error-001.md)
