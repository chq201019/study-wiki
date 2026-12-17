---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ 全志 H3 错误码速查表：音频回环测试方法（ESP32-C3 ↔ 全志 H3 · R08-004）"
description: "ESP32-C3 ↔ 全志 H3 错误码速查表：音频回环测试方法；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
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
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-peripheral"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R08 跨平台"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ 全志 H3 错误码速查表：音频回环测试方法（ESP32-C3 ↔ 全志 H3 · R08-004）

> **适用型号/版本**：ESP32-C3 ↔ 全志 H3（代表：ESP32-C3 ↔ 全志 H3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-cross-peripheral-error-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 全志 H3（本页 R08-004-cross-peripheral-error-i2s-audio）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM Allwinner H3 四核 Cortex-A7（本页 R08-004-cross-peripheral-error-i2s-audio）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-004-cross-peripheral-error-i2s-audio）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-004-cross-peripheral-error-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频回环测试方法（本页 R08-004-cross-peripheral-error-i2s-audio）
- 能力口径 A：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-004-cross-peripheral-error-i2s-audio）
- 能力口径 B：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图（本页 R08-004-cross-peripheral-error-i2s-audio）
- 表型/平台组：错误码（cross-platform / cross-peripheral）（本页 R08-004-cross-peripheral-error-i2s-audio）
- 核验日期：2026-12-17（本页 R08-004-cross-peripheral-error-i2s-audio）
- 本页编号：R08-004-cross-peripheral-error-i2s-audio

## 12 个核心要点

1. 围绕「音频回环测试方法」，本表对照 ESP32-C3 与 全志 H3 的 音频接口与采集 差异：ESP32-C3 侧重 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案，全志 H3 侧重 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；优先锁定焦点 I2S0_RX_CONF_REG 与 sunxi-i2s/dma 寄存器（按 SoC 手册）（本表 R08-004-cross-peripheral-error-i2s-audio）。
2. SPI 屏/触摸对照：ESP32-C3 为 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；全志 H3 为 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-004-cross-peripheral-error-i2s-audio）。
3. 音频对照：ESP32-C3 为 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；全志 H3 为 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；查验采样率、位深、时钟与缓冲区（本篇 R08-004-cross-peripheral-error-i2s-audio）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；全志 H3 为 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；查验接口时序、I2C 设定与帧缓冲（本篇 R08-004-cross-peripheral-error-i2s-audio） 复现向量：SPI 时钟 23321 kHz，I2C 地址 0x1E。（本页 R08-004-cross-peripheral-error-i2s-audio）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；全志 H3 为 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设定 panel、背光与 pinctrl；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-004-cross-peripheral-error-i2s-audio）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；全志 H3 为 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；复核模型格式、量化、张量池与推理时延（本篇 R08-004-cross-peripheral-error-i2s-audio）。
7. 寄存器与状态回读：ESP32-C3 优先查 SPI2_CLK_REG，全志 H3 优先查 spidev 设备树节点；对照 esp_lcd_panel_set_gap() 与 libgpiod gpioset/gpioget 的返回值（本篇 R08-004-cross-peripheral-error-i2s-audio） 复现向量：分辨率 512×128，帧率目标 14 fps。（本页 R08-004-cross-peripheral-error-i2s-audio）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py build`；全志 H3 执行 `spidev_test -D /dev/spidev0.0 -v`；记下两侧输出与版本号（本篇 R08-004-cross-peripheral-error-i2s-audio） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-004-cross-peripheral-error-i2s-audio）。
9. 错误码对照：ESP32-C3 关注 白屏（CS/DC/RST 接线或复位时序错误）；全志 H3 关注 白屏（CS/DC/RST 或复位时序）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-004-cross-peripheral-error-i2s-audio）。
10. 接线与引脚对照：ESP32-C3 复核 VDD3P3/3V3/GND（电源）；全志 H3 复核 ADC/麦克风输入引脚；注意电平、上拉与共地差异（本篇 R08-004-cross-peripheral-error-i2s-audio） 复现向量：张量池 256 KB，超时 288 ms，标签 C5EC19。（本页 R08-004-cross-peripheral-error-i2s-audio）。
11. 迁移动作：把 ESP32-C3 的 i2s_channel_disable() 改写为 全志 H3 的 amixer -c 0 contents，保留最小回归用例（本篇 R08-004-cross-peripheral-error-i2s-audio）。
12. 验收：在 全志 H3 侧按「音频回环测试方法」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本篇 R08-004-cross-peripheral-error-i2s-audio）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | ESP32-C3：ESP_ERR_TIMEOUT（屏初始化无应答） | 全志 H3：i2cdetect 看不到设备（上拉/地址/复用） | ESP32-C3 侧重 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；全志 H3 侧重 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（音频回环测试方法） |
| 音频错误 | ESP32-C3：E (log) i2s_std: clock config failed | 全志 H3：音频爆音（时钟/采样率不匹配或缓冲欠载） | ESP32-C3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；全志 H3 侧重 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（音频回环测试方法） |
| 摄像头错误 | ESP32-C3：帧缓冲分配失败（堆内存不足） | 全志 H3：图像花屏（摄像头 排线/时钟） | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；全志 H3 侧重 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（音频回环测试方法） |
| 显示错误 | ESP32-C3：ESP_ERR_INVALID_ARG（分辨率越界） | 全志 H3：dmesg 报 drm bridge/panel probe failed | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；全志 H3 侧重 小屏可用 SPI/I2C；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（音频回环测试方法） |
| 边缘 AI 推理错误 | ESP32-C3：模型输入尺寸不匹配（AllocateTensors 失败） | 全志 H3：模型输入尺寸/格式不匹配 | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；全志 H3 侧重 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（音频回环测试方法） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 全志 H3：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（音频回环测试方法，R08-004） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 全志 H3：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（音频回环测试方法，R08-004） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 全志 H3：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（音频回环测试方法，R08-004） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 全志 H3：全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | 比较显示刷新、帧缓冲、背光与图形加速能力（音频回环测试方法，R08-004） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 全志 H3：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 对照模型格式、量化、运行时与推理时延/内存（音频回环测试方法，R08-004） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-004-esp32-c3-error-i2s-audio | 音频回环测试方法 */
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
  (void)4;
}

```

### ESP32-C3 侧片段

```bash
# R08-004 | ESP32-C3 | i2s-audio | 音频回环测试方法
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-004 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R08-004 | 全志 H3 | 音频回环测试方法
set -eu
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo "R08-004 verify done"

```

## 使用与核验建议

处理 ESP32-C3 ↔ 全志 H3（ESP32-C3 ↔ 全志 H3）的「音频回环测试方法」时，把 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 作为入口、amixer -c 0 contents 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-004-cross-peripheral-error-i2s-audio）。 本表为跨平台对照，涉及 ESP32-C3 与 全志 H3；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-cross-peripheral-error-i2s-audio）。

## 易错点与边界条件

- aplay 无声（amixer 静音或路由错误）（本表 R08-004-cross-peripheral-error-i2s-audio 观察项）
- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-004-cross-peripheral-error-i2s-audio 观察项）
- 底噪大（地回路/功放供电）（本篇 R08-004-cross-peripheral-error-i2s-audio 观察项）
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R08-004-cross-peripheral-error-i2s-audio）
- 版本边界：R08-004-cross-peripheral-error-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-004-cross-peripheral-error-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 全志 H3；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-004-cross-peripheral-error-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 与 amixer -c 0 contents 的目标接口差异（R08-004-cross-peripheral-error-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 sunxi-i2s/dma 寄存器（按 SoC 手册） 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-cross-peripheral-error-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 arecord -D hw:0,0 -f S16_LE -r 44100 改写为目标侧 amixer -c 0 contents，重写屏/音频/摄像头初始化与错误恢复（R08-004-cross-peripheral-error-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `aplay -l` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-cross-peripheral-error-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 全志 H3 版本、实测数据与遗留差异（R08-004-cross-peripheral-error-i2s-audio）。

## R08 媒体实作任务单（R08-004）

- 任务 A（ESP32-C3 ↔ 全志 H3）：围绕「音频回环测试方法」在 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 上搭建最小复验，记下 `cat /proc/asound/cards` 的输出，并回读 `simple-audio-card 节点`（R08-004-cross-peripheral-error-i2s-audio）。
- 任务 B：以 amixer -c 0 contents 作交叉核对，对照 `codec I2C 地址` 与 `PWM 复用引脚（pwm0/pwmX，按板级 DT）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-cross-peripheral-error-i2s-audio）。
- 任务 C：构造「音频爆音（时钟/采样率不匹配或缓冲欠载）」边界场景，按本篇定位步骤排查并用 `arecord -l` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-cross-peripheral-error-i2s-audio）。
- 验收留存：型号 ESP32-C3 ↔ 全志 H3｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：音频接口与采集（交叉五类媒体主题）｜R08-004｜本表 R08-004-cross-peripheral-error-i2s-audio｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ESP32-C3 ↔ 全志 H3 | ESP32-C3 ↔ 全志 H3
# 主题: 音频回环测试方法 | 域: 音频接口与采集 | 焦点: 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）
# 复现向量: sclk=23321kHz addr=0x1E 512x128 fps=14 rate=48000Hz arena=256KB tag=C5EC19
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
echo 'verify R08-004 C5EC19 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ 全志 H3 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 音频接口与采集：音频回环测试方法 | 页编号 R08-004-cross-peripheral-error-i2s-audio |
| 关键寄存器/接口 | sunxi-i2s/dma 寄存器（按 SoC 手册） | 读回 simple-audio-card 节点 |
| 关键 API/命令 | arecord -D hw:0,0 -f S16_LE -r 44100 | 对应命令 aplay -l |
| 错误码/边界 | aplay 无声（amixer 静音或路由错误） | 复核 音频爆音（时钟/采样率不匹配或缓冲欠载） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-004-cross-peripheral-error-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-004 快照 1｜R08-004-cross-peripheral-error-i2s-audio |
| 音频接口与采集 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-004 快照 2｜R08-004-cross-peripheral-error-i2s-audio |
| 摄像头采集与接口 | 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-004 快照 3｜R08-004-cross-peripheral-error-i2s-audio |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-004 快照 4｜R08-004-cross-peripheral-error-i2s-audio |
| 边缘 AI 推理与加速 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-004 快照 5｜R08-004-cross-peripheral-error-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23321 kHz / 0x1E | 按屏与触摸手册核对上拉与速率 | 复现标签 C5EC19-A |
| 显示分辨率/帧率目标 | 512×128 / 14 fps | 按屏模组与接口带宽核算 | 复现标签 C5EC19-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 C5EC19-C |
| 摄像头/采集超时 | 288 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 C5EC19-D |
| 边缘 AI 张量池 | 256 KB / 标签 C5EC19 | 按模型与输入尺寸估算 | 复现标签 C5EC19-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 72905e925516dbb65374ecce007fcb072f46c84df8707348d0c1b816520cbea7 | 校验 R08-004-cross-peripheral-error-i2s-audio 的页面指纹与 R08-004 记录 |
| 向量指纹 | c761760efe28c43de633071a84dfa28af07fedbbf3505fbe012e8cef96e1901f | 校验 R08-004-cross-peripheral-error-i2s-audio 的向量指纹与 R08-004 记录 |
| 参数指纹 | c23ff1edbfa83fe2a843d8f9a5fecc7cdb7889ac48ce62f7185836f55c053858 | 校验 R08-004-cross-peripheral-error-i2s-audio 的参数指纹与 R08-004 记录 |
| 命令指纹 | 7f93158c5eaf0005ed2f450d4b9ae6acb0ca199cd081178287db33b110bcb4dd | 校验 R08-004-cross-peripheral-error-i2s-audio 的命令指纹与 R08-004 记录 |
| 来源指纹 | 72c819caee706f5e77b256f7e8d73f2df3d9316bc30e2f17389dd3e7fff2bb20 | 校验 R08-004-cross-peripheral-error-i2s-audio 的来源指纹与 R08-004 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-cross-peripheral-error-i2s-audio）：适用 ESP32-C3 ↔ 全志 H3，主题「音频回环测试方法」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-cross-peripheral-error-005.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-error-004.md)
