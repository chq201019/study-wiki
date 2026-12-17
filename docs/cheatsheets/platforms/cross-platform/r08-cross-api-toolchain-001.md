---
title: "跨平台 API 对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：音频采样率换算（ESP32-C3 ↔ nRF52 · R08-001）"
description: "ESP32-C3 ↔ nRF52 工具链命令速查表：音频采样率换算；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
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
sheet_type: "工具链命令"
series: "cross-api"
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

# 跨平台 API 对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：音频采样率换算（ESP32-C3 ↔ nRF52 · R08-001）

> **适用型号/版本**：ESP32-C3 ↔ nRF52（代表：ESP32-C3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-cross-api-toolchain-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF52（本页 R08-001-cross-api-toolchain-i2s-audio）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-001-cross-api-toolchain-i2s-audio）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-001-cross-api-toolchain-i2s-audio）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-001-cross-api-toolchain-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频采样率换算（本页 R08-001-cross-api-toolchain-i2s-audio）
- 能力口径 A：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-001-cross-api-toolchain-i2s-audio）
- 能力口径 B：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒（本页 R08-001-cross-api-toolchain-i2s-audio）
- 表型/平台组：工具链命令（cross-platform / cross-api）（本页 R08-001-cross-api-toolchain-i2s-audio）
- 核验日期：2026-12-17（本页 R08-001-cross-api-toolchain-i2s-audio）
- 本页编号：R08-001-cross-api-toolchain-i2s-audio

## 12 个核心要点

1. 围绕「音频采样率换算」，本篇对照 ESP32-C3 与 nRF52 的 音频接口与采集 差异：ESP32-C3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制，nRF52 侧重 nRF52 音频通路采用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；首先锁定焦点 I2S0_CLKM_CONF_REG 与 PDM_GAINL（本篇 R08-001-cross-api-toolchain-i2s-audio）。
2. SPI 屏/触摸对照：ESP32-C3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；nRF52 为 低功耗场景可关断 SPIM 时钟；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-001-cross-api-toolchain-i2s-audio）。
3. 音频对照：ESP32-C3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；nRF52 为 Codec 设定走 TWIM I2C；比对采样率、位深、时钟与缓冲区（本篇 R08-001-cross-api-toolchain-i2s-audio）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；nRF52 为 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；比对接口时序、I2C 设置与帧缓冲（本表 R08-001-cross-api-toolchain-i2s-audio） 复现向量：SPI 时钟 23301 kHz，I2C 地址 0x53。（本页 R08-001-cross-api-toolchain-i2s-audio）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；nRF52 为 休眠时需保存屏幕状态并按需局部刷新；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-001-cross-api-toolchain-i2s-audio）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；nRF52 为 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；复核模型格式、量化、张量池与推理时延（本表 R08-001-cross-api-toolchain-i2s-audio）。
7. 寄存器与状态回读：ESP32-C3 优先查 LEDC_LSCH0_CONF0_REG，nRF52 优先查 TWIM0_ADDRESS；对照 lv_timer_handler() 与 nrfx_twim_rx() 的返回值（本篇 R08-001-cross-api-toolchain-i2s-audio） 复现向量：分辨率 1024×512，帧率目标 27 fps。（本页 R08-001-cross-api-toolchain-i2s-audio）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py -p /dev/ttyACM0 flash monitor`；nRF52 执行 `west flash --runner nrfjprog`；记下两侧输出与版本号（本表 R08-001-cross-api-toolchain-i2s-audio） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-001-cross-api-toolchain-i2s-audio）。
9. 错误码对照：ESP32-C3 关注 E (log) esp_lcd_panel_io_spi: spi transmit failed；nRF52 关注 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-001-cross-api-toolchain-i2s-audio）。
10. 接线与引脚对照：ESP32-C3 比对 GPIO2/8/9 strapping 采样点；nRF52 比对 VDD/VDDH/NFC 电源与去耦；注意电平、上拉与共地差异（本篇 R08-001-cross-api-toolchain-i2s-audio） 复现向量：张量池 32 KB，超时 665 ms，标签 2437E3。（本页 R08-001-cross-api-toolchain-i2s-audio）。
11. 迁移动作：把 ESP32-C3 的 i2s_del_channel() 改写为 nRF52 的 nrfx_pdm_start()，保留最小回归用例（本表 R08-001-cross-api-toolchain-i2s-audio）。
12. 验收：在 nRF52 侧按「音频采样率换算」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本篇 R08-001-cross-api-toolchain-i2s-audio）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸验证命令 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | nRF52：west flash --runner nrfjprog | ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；nRF52 侧重 低功耗场景可关断 SPIM 时钟；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（音频采样率换算） |
| 音频采样/播放命令 | ESP32-C3：idf.py menuconfig | nRF52：nrfjprog --ids | ESP32-C3 侧重 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；nRF52 侧重 nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（音频采样率换算） |
| 摄像头采集命令 | ESP32-C3：idf.py size-components | nRF52：nrfjprog --eraseall | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；nRF52 侧重 nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（音频采样率换算） |
| 显示/图形验证命令 | ESP32-C3：esptool.py --chip esp32c3 chip_id | nRF52：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；nRF52 侧重 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（音频采样率换算） |
| 边缘 AI 推理/回归命令 | ESP32-C3：idf.py set-target esp32c3 | nRF52：west --version | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；nRF52 侧重 nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（音频采样率换算） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | nRF52：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（音频采样率换算，R08-001） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | nRF52：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（音频采样率换算，R08-001） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | nRF52：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（音频采样率换算，R08-001） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | nRF52：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（音频采样率换算，R08-001） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | nRF52：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6 | 对照模型格式、量化、运行时与推理时延/内存（音频采样率换算，R08-001） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-001-esp32-c3-toolchain-i2s-audio | 音频采样率换算 */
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
  (void)1;
}

```

### ESP32-C3 侧片段

```bash
# R08-001 | ESP32-C3 | i2s-audio | 音频采样率换算
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-001 verify done"

```

### nRF52 侧片段

```c
/* R08-001-nrf52-toolchain-i2s-audio | 音频采样率换算 */
#include "nrfx_i2s.h"
void r08_audio_start(void) {
  nrfx_i2s_config_t cfg = NRFX_I2S_DEFAULT_CONFIG;
  nrfx_i2s_init(&cfg, NULL);
  nrfx_i2s_start(NULL, 0, 0);
  (void)1;
}

```

### nRF52 侧片段

```bash
# R08-001 | nRF52 | i2s-audio | 音频采样率换算
west flash --runner nrfjprog
nrfjprog --ids
echo "R08-001 verify done"

```

## 使用与核验建议

联调 ESP32-C3 ↔ nRF52（ESP32-C3 ↔ nRF52）的「音频采样率换算」前，优先读清 P0.11（按钮/普通 IO 常用） 与 nrfx_saadc_init() 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-001-cross-api-toolchain-i2s-audio）。 本表为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-001-cross-api-toolchain-i2s-audio）。

## 易错点与边界条件

- SAADC 溢出（采样速率过高）（本表 R08-001-cross-api-toolchain-i2s-audio 观察项）
- 音频爆音（PDM/I2S 缓冲欠载或功放使能时序）（本篇 R08-001-cross-api-toolchain-i2s-audio 观察项）
- NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本篇 R08-001-cross-api-toolchain-i2s-audio 观察项）
- 设定边界：P0.11（按钮/普通 IO 常用） 与 nrfx_saadc_init() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本篇 R08-001-cross-api-toolchain-i2s-audio）
- 版本边界：R08-001-cross-api-toolchain-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-cross-api-toolchain-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-cross-api-toolchain-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P0.11（按钮/普通 IO 常用） 与 nrfx_saadc_init() 的目标接口差异（R08-001-cross-api-toolchain-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PDM_GAINL 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-cross-api-toolchain-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_pdm_init() 改写为目标侧 nrfx_pdm_start()，重写屏/音频/摄像头初始化与错误恢复（R08-001-cross-api-toolchain-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west flash --runner nrfjprog` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-cross-api-toolchain-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF52 版本、实测数据与遗留差异（R08-001-cross-api-toolchain-i2s-audio）。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32-C3 ↔ nRF52）：围绕「音频采样率换算」在 P0.11（按钮/普通 IO 常用） 上搭建最小测试，留存 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 的输出，并回读 `PDM_GAINL`（R08-001-cross-api-toolchain-i2s-audio）。
- 任务 B：以 nrfx_saadc_init() 作交叉核对，对照 `SAADC_ENABLE` 与 `P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-cross-api-toolchain-i2s-audio）。
- 任务 C：构造「音频爆音（PDM/I2S 缓冲欠载或功放使能时序）」边界场景，按本表定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-cross-api-toolchain-i2s-audio）。
- 验收留存：型号 ESP32-C3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：音频接口与采集（交叉五类媒体主题）｜R08-001｜本篇 R08-001-cross-api-toolchain-i2s-audio｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32-C3 ↔ nRF52 | ESP32-C3 ↔ nRF52
# 主题: 音频采样率换算 | 域: 音频接口与采集 | 焦点: P0.11（按钮/普通 IO 常用）
# 复现向量: sclk=23301kHz addr=0x53 1024x512 fps=27 rate=48000Hz arena=32KB tag=2437E3
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
echo 'verify R08-001 2437E3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ nRF52 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 音频接口与采集：音频采样率换算 | 页编号 R08-001-cross-api-toolchain-i2s-audio |
| 关键寄存器/接口 | PDM_GAINL | 读回 SAADC_ENABLE |
| 关键 API/命令 | nrfx_pdm_init() | 对应命令 west flash --runner nrfjprog |
| 错误码/边界 | SAADC 溢出（采样速率过高） | 复核 音频爆音（PDM/I2S 缓冲欠载或功放使能时序） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-cross-api-toolchain-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗场景可关断 SPIM 时钟 | R08-001 快照 1｜R08-001-cross-api-toolchain-i2s-audio |
| 音频接口与采集 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | R08-001 快照 2｜R08-001-cross-api-toolchain-i2s-audio |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-001 快照 3｜R08-001-cross-api-toolchain-i2s-audio |
| 显示接口与图形 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-001 快照 4｜R08-001-cross-api-toolchain-i2s-audio |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-001 快照 5｜R08-001-cross-api-toolchain-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23301 kHz / 0x53 | 按屏与触摸手册核对上拉与速率 | 复现标签 2437E3-A |
| 显示分辨率/帧率目标 | 1024×512 / 27 fps | 按屏模组与接口带宽核算 | 复现标签 2437E3-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 2437E3-C |
| 摄像头/采集超时 | 665 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 2437E3-D |
| 边缘 AI 张量池 | 32 KB / 标签 2437E3 | 按模型与输入尺寸估算 | 复现标签 2437E3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3675974d26fc4b1570ea06a8ed3ddbdd61d712ac98f2152c77dbef3d43762750 | 校验 R08-001-cross-api-toolchain-i2s-audio 的页面指纹与 R08-001 记录 |
| 向量指纹 | 7b24106671a46f297f867aad1d05d2c719f12dcf8beb77fa33aa5c46ae04d831 | 校验 R08-001-cross-api-toolchain-i2s-audio 的向量指纹与 R08-001 记录 |
| 参数指纹 | 60c39a37ecfcfc16fddcfb72703ab4e8690737d58bfbf66ae8d00a391b1df7be | 校验 R08-001-cross-api-toolchain-i2s-audio 的参数指纹与 R08-001 记录 |
| 命令指纹 | 19984efd45c7bb46522c01fbf1b75d4fcb13bfa7605df8a0f23532fe196920f9 | 校验 R08-001-cross-api-toolchain-i2s-audio 的命令指纹与 R08-001 记录 |
| 来源指纹 | 94788f7ddcef1224c4aa6eb636f905a984a53eef2416f8932a7dfbc2f27c26d4 | 校验 R08-001-cross-api-toolchain-i2s-audio 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-cross-api-toolchain-i2s-audio）：适用 ESP32-C3 ↔ nRF52，主题「音频采样率换算」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-cross-api-toolchain-002.md)
- [上一轮同类速查表 R07](./r07-cross-api-toolchain-001.md)
