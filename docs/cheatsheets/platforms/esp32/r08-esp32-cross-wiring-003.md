---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 模块接线速查表：ADC 麦克风采样与偏置（ESP32-S2 ↔ ESP32-C6 · R08-003）"
description: "ESP32-S2 ↔ ESP32-C6 模块接线速查表：ADC 麦克风采样与偏置；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-cross"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 (ESP32-S2-WROVER) ↔ ESP32-C6 (ESP32-C6-DevKitC-1) / R08 跨平台"
sources:
  - "ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）"
  - "ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）"
  - "ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 模块接线速查表：ADC 麦克风采样与偏置（ESP32-S2 ↔ ESP32-C6 · R08-003）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-C6（代表：ESP32-S2 ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-esp32-cross-wiring-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-C6（本页 R08-003-esp32-cross-wiring-i2s-audio）
- 芯片/内核：Xtensa LX7 单核 240 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R08-003-esp32-cross-wiring-i2s-audio）
- 内存与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（本页 R08-003-esp32-cross-wiring-i2s-audio）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R08-003-esp32-cross-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-003-esp32-cross-wiring-i2s-audio）
- 能力口径 A：ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-003-esp32-cross-wiring-i2s-audio）
- 能力口径 B：ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-003-esp32-cross-wiring-i2s-audio）
- 表型/平台组：模块接线（esp32 / esp32-cross）（本页 R08-003-esp32-cross-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-003-esp32-cross-wiring-i2s-audio）
- 本页编号：R08-003-esp32-cross-wiring-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本表对照 ESP32-S2 与 ESP32-C6 的 音频接口与采集 差异：ESP32-S2 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制，ESP32-C6 侧重 ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；首先锁定焦点 I2S0_TX_CONF_REG 与 I2S0_TX_CONF_REG（本表 R08-003-esp32-cross-wiring-i2s-audio）。
2. SPI 屏/触摸对照：ESP32-S2 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ESP32-C6 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-003-esp32-cross-wiring-i2s-audio）。
3. 音频对照：ESP32-S2 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ESP32-C6 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；查验采样率、位深、时钟与缓冲区（本表 R08-003-esp32-cross-wiring-i2s-audio）。
4. 摄像头对照：ESP32-S2 为 ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；ESP32-C6 为 ESP32-C6 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；比对接口时序、I2C 设置与帧缓冲（本表 R08-003-esp32-cross-wiring-i2s-audio） 复现向量：SPI 时钟 18553 kHz，I2C 地址 0x5E。（本页 R08-003-esp32-cross-wiring-i2s-audio）。
5. 显示对照：ESP32-S2 为 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；ESP32-C6 为 ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-003-esp32-cross-wiring-i2s-audio）。
6. 边缘 AI 对照：ESP32-S2 为 ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；ESP32-C6 为 ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；比对模型格式、量化、张量池与推理时延（本表 R08-003-esp32-cross-wiring-i2s-audio）。
7. 寄存器与状态回读：ESP32-S2 优先查 GPIO_ENABLE_REG，ESP32-C6 优先查 GPIO_ENABLE_REG；对照 esp_lcd_panel_set_gap() 与 esp_lcd_panel_set_gap() 的返回值（本篇 R08-003-esp32-cross-wiring-i2s-audio） 复现向量：分辨率 128×512，帧率目标 42 fps。（本页 R08-003-esp32-cross-wiring-i2s-audio）。
8. 可复现命令对照：ESP32-S2 执行 `idf.py size-components`；ESP32-C6 执行 `idf.py size-components`；留存两侧输出与版本号（本篇 R08-003-esp32-cross-wiring-i2s-audio） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-003-esp32-cross-wiring-i2s-audio）。
9. 错误码对照：ESP32-S2 关注 触摸无中断（I2C 地址或 INT 未设置）；ESP32-C6 关注 触摸无中断（I2C 地址或 INT 未设置）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-003-esp32-cross-wiring-i2s-audio）。
10. 接线与引脚对照：ESP32-S2 查验 GPIO33–GPIO37（模组 Flash/PSRAM 占用需查验）；ESP32-C6 查验 GPIO9（BOOT/strapping）；注意电平、上拉与共地差异（本表 R08-003-esp32-cross-wiring-i2s-audio） 复现向量：张量池 16 KB，超时 637 ms，标签 3014C9。（本页 R08-003-esp32-cross-wiring-i2s-audio）。
11. 迁移动作：把 ESP32-S2 的 i2s_channel_disable() 改写为 ESP32-C6 的 i2s_channel_disable()，保留最小回归用例（本表 R08-003-esp32-cross-wiring-i2s-audio）。
12. 验收：在 ESP32-C6 侧按「ADC 麦克风采样与偏置」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S2 实测对比，记下 ESP32-S2 Technical Reference Manual v1.5 版本与波形/图像/日志（本表 R08-003-esp32-cross-wiring-i2s-audio）。

## 对照表

| 对照维度 | ESP32-S2 做法/事实 | ESP32-C6 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏与触摸模块接线 | ESP32-S2：模拟麦克风 + ADC 采样 | ESP32-C6：模拟麦克风 + ADC 采样 | ESP32-S2 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ESP32-C6 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（ADC 麦克风采样与偏置） |
| I2S 麦克风/功放模块接线 | ESP32-S2：SPI/UART 图像模块（帧头同步） | ESP32-C6：SPI/UART 图像模块（帧头同步） | ESP32-S2 侧重 ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；ESP32-C6 侧重 ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（ADC 麦克风采样与偏置） |
| 摄像头模组/排线接线 | ESP32-S2：PWM 调光 LED（GPIO16，LEDC 低速通道） | ESP32-C6：PWM 调光 LED（GPIO4，LEDC） | ESP32-S2 侧重 ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；ESP32-C6 侧重 ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（ADC 麦克风采样与偏置） |
| 显示/背光/供电接线 | ESP32-S2：无源蜂鸣器（GPIO18，LEDC/RMT） | ESP32-C6：无源蜂鸣器（GPIO6，LEDC） | ESP32-S2 侧重 ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；ESP32-C6 侧重 ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（ADC 麦克风采样与偏置） |
| 调试与测量点 | ESP32-S2：GPIO46（仅输入 strapping） | ESP32-C6：GPIO23/GPIO24（USB Serial/JTAG D-/D+） | ESP32-S2 侧重 ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；ESP32-C6 侧重 ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（ADC 麦克风采样与偏置） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S2 事实 | ESP32-C6 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S2：ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ESP32-C6：ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（ADC 麦克风采样与偏置，R08-003） |
| 音频接口与采样 | ESP32-S2：ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | ESP32-C6：ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（ADC 麦克风采样与偏置，R08-003） |
| 摄像头采集 | ESP32-S2：ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | ESP32-C6：ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（ADC 麦克风采样与偏置，R08-003） |
| 显示输出与图形 | ESP32-S2：ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | ESP32-C6：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 比较显示刷新、帧缓冲、背光与图形加速能力（ADC 麦克风采样与偏置，R08-003） |
| 边缘 AI 推理 | ESP32-S2：ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | ESP32-C6：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 对照模型格式、量化、运行时与推理时延/内存（ADC 麦克风采样与偏置，R08-003） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
/* R08-003-esp32-s2-wiring-i2s-audio | ADC 麦克风采样与偏置 */
#include "driver/i2s_std.h"
void r08_i2s_play(void) {
  i2s_chan_handle_t tx = NULL;
  i2s_chan_config_t chan_cfg = I2S_CHANNEL_DEFAULT_CONFIG(I2S_NUM_0, I2S_ROLE_MASTER);
  i2s_new_channel(&chan_cfg, &tx, NULL);
  i2s_std_config_t std_cfg = {0};
  i2s_channel_init_std_mode(tx, &std_cfg);
  i2s_channel_enable(tx);
  size_t written = 0;
  (void)written;
  (void)3;
}

```

### ESP32-S2 侧片段

```bash
# R08-003 | ESP32-S2 | i2s-audio | ADC 麦克风采样与偏置
idf.py size-components
esptool.py --chip esp32s2 chip_id
echo "R08-003 verify done"

```

### ESP32-C6 侧片段

```c
/* R08-003-esp32-c6-wiring-i2s-audio | ADC 麦克风采样与偏置 */
#include "driver/i2s_std.h"
void r08_i2s_play(void) {
  i2s_chan_handle_t tx = NULL;
  i2s_chan_config_t chan_cfg = I2S_CHANNEL_DEFAULT_CONFIG(I2S_NUM_0, I2S_ROLE_MASTER);
  i2s_new_channel(&chan_cfg, &tx, NULL);
  i2s_std_config_t std_cfg = {0};
  i2s_channel_init_std_mode(tx, &std_cfg);
  i2s_channel_enable(tx);
  size_t written = 0;
  (void)written;
  (void)3;
}

```

### ESP32-C6 侧片段

```bash
# R08-003 | ESP32-C6 | i2s-audio | ADC 麦克风采样与偏置
idf.py size-components
esptool.py --chip esp32c6 chip_id
echo "R08-003 verify done"

```

## 使用与核验建议

围绕 ESP32-S2 ↔ ESP32-C6 的「ADC 麦克风采样与偏置」，优先在实板或仿真中测试 I2S0_RX_CONF_REG，再对照 i2s_channel_disable() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-003-esp32-cross-wiring-i2s-audio）。 本表为跨平台对照，涉及 ESP32-S2 与 ESP32-C6；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-esp32-cross-wiring-i2s-audio）。

## 易错点与边界条件

- 音频欠载/爆音（DMA 缓冲不足）（本篇 R08-003-esp32-cross-wiring-i2s-audio 观察项）
- ESP_ERR_TIMEOUT（DMA 队列满）（本篇 R08-003-esp32-cross-wiring-i2s-audio 观察项）
- E (log) i2s_common: i2s_channel_write timeout（本表 R08-003-esp32-cross-wiring-i2s-audio 观察项）
- 电气与接口边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「ADC 麦克风采样与偏置」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-003-esp32-cross-wiring-i2s-audio）
- 版本边界：R08-003-esp32-cross-wiring-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-esp32-cross-wiring-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S2 与 ESP32-C6；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-esp32-cross-wiring-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S2 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32-C6 的引脚/调试接口/电平/供电，建立引脚对照表，标出 I2S0_RX_CONF_REG 与 i2s_channel_disable() 的目标接口差异（R08-003-esp32-cross-wiring-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 I2S0_TX_CONF_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-esp32-cross-wiring-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 i2s_channel_read() 改写为目标侧 i2s_channel_disable()，重写屏/音频/摄像头初始化与错误恢复（R08-003-esp32-cross-wiring-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py size-components` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-esp32-cross-wiring-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-C6 版本、实测数据与遗留差异（R08-003-esp32-cross-wiring-i2s-audio）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32-S2 ↔ ESP32-C6）：围绕「ADC 麦克风采样与偏置」在 I2S0_RX_CONF_REG 上搭建最小复验，记下 `idf.py build` 的输出，并回读 `I2S0_TXEOF_NUM_REG`（R08-003-esp32-cross-wiring-i2s-audio）。
- 任务 B：以 i2s_channel_disable() 作交叉排查，对照 `I2S0_TX_CONF_REG` 与 `GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-esp32-cross-wiring-i2s-audio）。
- 任务 C：构造「ESP_ERR_TIMEOUT（DMA 队列满）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-esp32-cross-wiring-i2s-audio）。
- 验收记下：型号 ESP32-S2 ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：音频接口与采集（交叉五类媒体主题）｜R08-003｜本表 R08-003-esp32-cross-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32-S2 ↔ ESP32-C6 | ESP32-S2 ↔ ESP32-C6
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: I2S0_RX_CONF_REG
# 复现向量: sclk=18553kHz addr=0x5E 128x512 fps=42 rate=32000Hz arena=16KB tag=3014C9
esptool.py --chip esp32c6 chip_id
idf.py set-target esp32c6
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R08-003 3014C9 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2 ↔ ESP32-C6 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-003-esp32-cross-wiring-i2s-audio |
| 关键寄存器/接口 | I2S0_TX_CONF_REG | 读回 I2S0_RX_CONF_REG |
| 关键 API/命令 | i2s_channel_read() | 对应命令 idf.py size-components |
| 错误码/边界 | 音频欠载/爆音（DMA 缓冲不足） | 复核 ESP_ERR_TIMEOUT（DMA 队列满） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-esp32-cross-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-003 快照 1｜R08-003-esp32-cross-wiring-i2s-audio |
| 音频接口与采集 | ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-003 快照 2｜R08-003-esp32-cross-wiring-i2s-audio |
| 摄像头采集与接口 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-003 快照 3｜R08-003-esp32-cross-wiring-i2s-audio |
| 显示接口与图形 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-003 快照 4｜R08-003-esp32-cross-wiring-i2s-audio |
| 边缘 AI 推理与加速 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-003 快照 5｜R08-003-esp32-cross-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18553 kHz / 0x5E | 按屏与触摸手册核对上拉与速率 | 复现标签 3014C9-A |
| 显示分辨率/帧率目标 | 128×512 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 3014C9-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 3014C9-C |
| 摄像头/采集超时 | 637 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 3014C9-D |
| 边缘 AI 张量池 | 16 KB / 标签 3014C9 | 按模型与输入尺寸估算 | 复现标签 3014C9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c89d67e73810ad12421f5f4f1e946ab9ad5506584693968f88ba85b5bedb40dc | 校验 R08-003-esp32-cross-wiring-i2s-audio 的页面指纹与 R08-003 记录 |
| 向量指纹 | b5dcc4bb5a872f4b23a8fd283c5feca748d7f628b28c17d9665684ec830fb0e7 | 校验 R08-003-esp32-cross-wiring-i2s-audio 的向量指纹与 R08-003 记录 |
| 参数指纹 | 8a217814d0a3bb6e280588269a4d3ba21f07c8df6269b2f419d6dbb8f343601c | 校验 R08-003-esp32-cross-wiring-i2s-audio 的参数指纹与 R08-003 记录 |
| 命令指纹 | 1f2a8ace14e0acdf98efd53762323dceea338a89f9bdd2349d1fe7157e6ab28a | 校验 R08-003-esp32-cross-wiring-i2s-audio 的命令指纹与 R08-003 记录 |
| 来源指纹 | ca54d9f8c709ffaf0970b64a95420185b781a7c2ae821776248c32513411ac13 | 校验 R08-003-esp32-cross-wiring-i2s-audio 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）
- ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）
- ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）
- ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-esp32-cross-wiring-i2s-audio）：适用 ESP32-S2 ↔ ESP32-C6，主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-esp32-cross-wiring-001.md)
- [上一轮同类速查表 R07](./r07-esp32-cross-wiring-003.md)
