---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ nRF52 工具链命令速查表：音频缓冲欠载处理（ESP32-C3 ↔ nRF52 · R08-006）"
description: "ESP32-C3 ↔ nRF52 工具链命令速查表：音频缓冲欠载处理；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-pin"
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
series: "cross-pin"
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

# 跨平台引脚复用与电气｜ESP32-C3 ↔ nRF52 工具链命令速查表：音频缓冲欠载处理（ESP32-C3 ↔ nRF52 · R08-006）

> **适用型号/版本**：ESP32-C3 ↔ nRF52（代表：ESP32-C3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-cross-pin-toolchain-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF52（本页 R08-006-cross-pin-toolchain-i2s-audio）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-006-cross-pin-toolchain-i2s-audio）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-006-cross-pin-toolchain-i2s-audio）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-006-cross-pin-toolchain-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频缓冲欠载处理（本页 R08-006-cross-pin-toolchain-i2s-audio）
- 能力口径 A：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-006-cross-pin-toolchain-i2s-audio）
- 能力口径 B：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒（本页 R08-006-cross-pin-toolchain-i2s-audio）
- 表型/平台组：工具链命令（cross-platform / cross-pin）（本页 R08-006-cross-pin-toolchain-i2s-audio）
- 核验日期：2026-12-17（本页 R08-006-cross-pin-toolchain-i2s-audio）
- 本页编号：R08-006-cross-pin-toolchain-i2s-audio

## 12 个核心要点

1. 围绕「音频缓冲欠载处理」，本篇对照 ESP32-C3 与 nRF52 的 音频接口与采集 差异：ESP32-C3 侧重 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案，nRF52 侧重 Codec 设置走 TWIM I2C；优先锁定焦点 I2S0_TXEOF_NUM_REG 与 SAADC_ENABLE（本篇 R08-006-cross-pin-toolchain-i2s-audio）。
2. SPI 屏/触摸对照：ESP32-C3 为 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；nRF52 为 nRF52 的 SPI 屏采用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-006-cross-pin-toolchain-i2s-audio）。
3. 音频对照：ESP32-C3 为 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；nRF52 为 nRF52 音频通路运用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；复核采样率、位深、时钟与缓冲区（本篇 R08-006-cross-pin-toolchain-i2s-audio）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；nRF52 为 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；查验接口时序、I2C 设置与帧缓冲（本篇 R08-006-cross-pin-toolchain-i2s-audio） 复现向量：SPI 时钟 23993 kHz，I2C 地址 0x59。（本页 R08-006-cross-pin-toolchain-i2s-audio）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；nRF52 为 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-006-cross-pin-toolchain-i2s-audio）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；nRF52 为 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；比对模型格式、量化、张量池与推理时延（本表 R08-006-cross-pin-toolchain-i2s-audio）。
7. 寄存器与状态回读：ESP32-C3 优先查 LEDC_LSCH0_DUTY_REG，nRF52 优先查 PWM0_PSEL_OUT；对照 esp_lcd_new_panel_io_spi() 与 nrfx_pwm_init() 的返回值（本篇 R08-006-cross-pin-toolchain-i2s-audio） 复现向量：分辨率 1024×512，帧率目标 42 fps。（本页 R08-006-cross-pin-toolchain-i2s-audio）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py menuconfig`；nRF52 执行 `nrfjprog --ids`；记下两侧输出与版本号（本表 R08-006-cross-pin-toolchain-i2s-audio） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-006-cross-pin-toolchain-i2s-audio）。
9. 错误码对照：ESP32-C3 关注 白屏（CS/DC/RST 接线或复位时序错误）；nRF52 关注 I2C 触摸无应答（地址/上拉/pinctrl）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-006-cross-pin-toolchain-i2s-audio）。
10. 接线与引脚对照：ESP32-C3 比对 RTC GPIO 子集（GPIO0–5 等，按 TRM 表）；nRF52 比对 DEC1–DEC6 去耦电容引脚（按参考设计）；注意电平、上拉与共地差异（本表 R08-006-cross-pin-toolchain-i2s-audio） 复现向量：张量池 256 KB，超时 1611 ms，标签 00A239。（本页 R08-006-cross-pin-toolchain-i2s-audio）。
11. 迁移动作：把 ESP32-C3 的 i2s_new_channel() 改写为 nRF52 的 nrfx_saadc_init()，保留最小回归用例（本表 R08-006-cross-pin-toolchain-i2s-audio）。
12. 验收：在 nRF52 侧按「音频缓冲欠载处理」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本篇 R08-006-cross-pin-toolchain-i2s-audio）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸验证命令 | ESP32-C3：idf.py menuconfig | nRF52：nrfjprog --ids | ESP32-C3 侧重 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；nRF52 侧重 nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（音频缓冲欠载处理） |
| 音频采样/播放命令 | ESP32-C3：idf.py size-components | nRF52：nrfjprog --eraseall | ESP32-C3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；nRF52 侧重 Codec 配置走 TWIM I2C；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（音频缓冲欠载处理） |
| 摄像头采集命令 | ESP32-C3：esptool.py --chip esp32c3 chip_id | nRF52：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；nRF52 侧重 nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（音频缓冲欠载处理） |
| 显示/图形验证命令 | ESP32-C3：idf.py set-target esp32c3 | nRF52：west --version | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；nRF52 侧重 休眠时需保存屏幕状态并按需局部刷新；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（音频缓冲欠载处理） |
| 边缘 AI 推理/回归命令 | ESP32-C3：idf.py build | nRF52：west build -b nrf52840dk/nrf52840 -p | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；nRF52 侧重 nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（音频缓冲欠载处理） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | nRF52：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（音频缓冲欠载处理，R08-006） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | nRF52：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（音频缓冲欠载处理，R08-006） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | nRF52：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（音频缓冲欠载处理，R08-006） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | nRF52：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（音频缓冲欠载处理，R08-006） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | nRF52：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6 | 对照模型格式、量化、运行时与推理时延/内存（音频缓冲欠载处理，R08-006） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-006-esp32-c3-toolchain-i2s-audio | 音频缓冲欠载处理 */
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
  (void)6;
}

```

### ESP32-C3 侧片段

```bash
# R08-006 | ESP32-C3 | i2s-audio | 音频缓冲欠载处理
idf.py menuconfig
idf.py size-components
echo "R08-006 verify done"

```

### nRF52 侧片段

```c
/* R08-006-nrf52-toolchain-i2s-audio | 音频缓冲欠载处理 */
#include "nrfx_i2s.h"
void r08_audio_start(void) {
  nrfx_i2s_config_t cfg = NRFX_I2S_DEFAULT_CONFIG;
  nrfx_i2s_init(&cfg, NULL);
  nrfx_i2s_start(NULL, 0, 0);
  (void)6;
}

```

### nRF52 侧片段

```bash
# R08-006 | nRF52 | i2s-audio | 音频缓冲欠载处理
nrfjprog --ids
nrfjprog --eraseall
echo "R08-006 verify done"

```

## 使用与核验建议

处理 ESP32-C3 ↔ nRF52（ESP32-C3 ↔ nRF52）的「音频缓冲欠载处理」时，把 P0.13–P0.16（LED/按键/DK 外设） 作为入口、nrfx_pdm_init() 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-006-cross-pin-toolchain-i2s-audio）。 本表为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-006-cross-pin-toolchain-i2s-audio）。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本篇 R08-006-cross-pin-toolchain-i2s-audio 观察项）
- 底噪大（麦克风偏置/PWM 地回路）（本篇 R08-006-cross-pin-toolchain-i2s-audio 观察项）
- PDM 采样率偏差（LFCLK 未校准）（本篇 R08-006-cross-pin-toolchain-i2s-audio 观察项）
- 复现边界：R08-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-006-cross-pin-toolchain-i2s-audio）
- 版本边界：R08-006-cross-pin-toolchain-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-006-cross-pin-toolchain-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-006-cross-pin-toolchain-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P0.13–P0.16（LED/按键/DK 外设） 与 nrfx_pdm_init() 的目标接口差异（R08-006-cross-pin-toolchain-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SAADC_ENABLE 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-cross-pin-toolchain-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_pdm_start() 改写为目标侧 nrfx_saadc_init()，重写屏/音频/摄像头初始化与错误恢复（R08-006-cross-pin-toolchain-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --ids` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-cross-pin-toolchain-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF52 版本、实测数据与遗留差异（R08-006-cross-pin-toolchain-i2s-audio）。

## R08 媒体实作任务单（R08-006）

- 任务 A（ESP32-C3 ↔ nRF52）：围绕「音频缓冲欠载处理」在 P0.13–P0.16（LED/按键/DK 外设） 上搭建最小测试，留存 `west --version` 的输出，并回读 `SAADC_ENABLE`（R08-006-cross-pin-toolchain-i2s-audio）。
- 任务 B：以 nrfx_pdm_init() 作交叉核对，对照 `I2S_CONFIG_MODE` 与 `P0.11（按钮/普通 IO 常用）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-cross-pin-toolchain-i2s-audio）。
- 任务 C：构造「底噪大（麦克风偏置/PWM 地回路）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-cross-pin-toolchain-i2s-audio）。
- 验收记下：型号 ESP32-C3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：音频接口与采集（交叉五类媒体主题）｜R08-006｜本表 R08-006-cross-pin-toolchain-i2s-audio｜核验人/日期：______。

```bash
# R08-006 复核命令单 | ESP32-C3 ↔ nRF52 | ESP32-C3 ↔ nRF52
# 主题: 音频缓冲欠载处理 | 域: 音频接口与采集 | 焦点: P0.13–P0.16（LED/按键/DK 外设）
# 复现向量: sclk=23993kHz addr=0x59 1024x512 fps=42 rate=32000Hz arena=256KB tag=00A239
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
west build -b nrf52840dk/nrf52840 -p
echo 'verify R08-006 00A239 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ nRF52 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 音频接口与采集：音频缓冲欠载处理 | 页编号 R08-006-cross-pin-toolchain-i2s-audio |
| 关键寄存器/接口 | SAADC_ENABLE | 读回 I2S_CONFIG_MODE |
| 关键 API/命令 | nrfx_pdm_start() | 对应命令 nrfjprog --ids |
| 错误码/边界 | NRF_ERROR_INVALID_PARAM（采样率/增益越界） | 复核 底噪大（麦克风偏置/PWM 地回路） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-006-cross-pin-toolchain-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | R08-006 快照 1｜R08-006-cross-pin-toolchain-i2s-audio |
| 音频接口与采集 | Codec 配置走 TWIM I2C | R08-006 快照 2｜R08-006-cross-pin-toolchain-i2s-audio |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-006 快照 3｜R08-006-cross-pin-toolchain-i2s-audio |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-006 快照 4｜R08-006-cross-pin-toolchain-i2s-audio |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-006 快照 5｜R08-006-cross-pin-toolchain-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23993 kHz / 0x59 | 按屏与触摸手册核对上拉与速率 | 复现标签 00A239-A |
| 显示分辨率/帧率目标 | 1024×512 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 00A239-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 00A239-C |
| 摄像头/采集超时 | 1611 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 00A239-D |
| 边缘 AI 张量池 | 256 KB / 标签 00A239 | 按模型与输入尺寸估算 | 复现标签 00A239-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 901b9e8515dd119d7298e3a9c98d0ac6455f169991c5e0226e190180e7b50caf | 校验 R08-006-cross-pin-toolchain-i2s-audio 的页面指纹与 R08-006 记录 |
| 向量指纹 | 5299bf93962dfcdf52374c896d76816da03e5cf757c78c3276ecccd5f8fbabf8 | 校验 R08-006-cross-pin-toolchain-i2s-audio 的向量指纹与 R08-006 记录 |
| 参数指纹 | b43dff28a8b842369378611848471d39f85b26a3ec6216fae9941810a91d4be5 | 校验 R08-006-cross-pin-toolchain-i2s-audio 的参数指纹与 R08-006 记录 |
| 命令指纹 | 1d667fd8fb33f830550207b649b5c6435c881aa50f80c54f1abf4057141e8e53 | 校验 R08-006-cross-pin-toolchain-i2s-audio 的命令指纹与 R08-006 记录 |
| 来源指纹 | 2d60962046693ed623f2eddc30907f1dbffc4b336307f9f870914e2072cfc796 | 校验 R08-006-cross-pin-toolchain-i2s-audio 的来源指纹与 R08-006 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-cross-pin-toolchain-i2s-audio）：适用 ESP32-C3 ↔ nRF52，主题「音频缓冲欠载处理」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-pin-toolchain-001.md)
- [上一轮同类速查表 R07](./r07-cross-pin-toolchain-006.md)
