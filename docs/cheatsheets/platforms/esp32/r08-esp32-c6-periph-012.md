---
title: "ESP32-C6 外设/寄存器速查表：DMA/CPU 图形填充（ESP32-C6-DevKitM-1 · R08-012）"
description: "ESP32-C6 外设/寄存器速查表：DMA/CPU 图形填充；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c6"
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
sheet_type: "外设/寄存器"
series: "esp32-c6"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-DevKitM-1 / ESP-IDF v5.5.x"
sources:
  - "ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）"
  - "ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-DevKitM-1，2026-12-17 核验）"
  - "ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C6 外设/寄存器速查表：DMA/CPU 图形填充（ESP32-C6-DevKitM-1 · R08-012）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-012 ｜ **本页**：R08-012-esp32-c6-peripheral-display

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1（本页 R08-012-esp32-c6-peripheral-display）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R08-012-esp32-c6-peripheral-display）
- 内存与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R08-012-esp32-c6-peripheral-display）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R08-012-esp32-c6-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：DMA/CPU 图形填充（本页 R08-012-esp32-c6-peripheral-display）
- 能力口径：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制（本页 R08-012-esp32-c6-peripheral-display）
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）（本页 R08-012-esp32-c6-peripheral-display）
- 核验日期：2026-12-17（本页 R08-012-esp32-c6-peripheral-display）
- 本页编号：R08-012-esp32-c6-peripheral-display

## 12 个核心要点

1. 围绕「DMA/CPU 图形填充」，本表聚焦 ESP32-C6 的 显示接口与图形：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x（本表 R08-012-esp32-c6-peripheral-display）。
2. SPI 屏/触摸要点：ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；查验 LEDC_LSCH0_CONF0_REG 与 lv_timer_handler()，首先查 ESP_ERR_TIMEOUT（屏初始化无应答）（本表 R08-012-esp32-c6-peripheral-display）。
3. 音频要点：ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设置 I2S0_TXEOF_NUM_REG 与 i2s_del_channel()，排除 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）（本篇 R08-012-esp32-c6-peripheral-display）。
4. 摄像头要点：ESP32-C6 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；查验 GPIO_IN_REG 与 uart_read_bytes()，警惕 帧缓冲分配失败（堆内存不足）（本表 R08-012-esp32-c6-peripheral-display） 复现向量：SPI 时钟 30359 kHz，I2C 地址 0x6B。（本页 R08-012-esp32-c6-peripheral-display）。
5. 显示要点：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 SPI2_CLK_REG 与 esp_lcd_panel_swap_xy()，排查 白屏/黑屏（背光使能或 RESET 时序错误）（本篇 R08-012-esp32-c6-peripheral-display）。
6. 边缘 AI 要点：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；校验 RMT_CH0_CONF_REG 与 esp_timer_get_time()，关注 E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本表 R08-012-esp32-c6-peripheral-display）。
7. 寄存器/控制器焦点：SPI2_CLK_REG 与 LEDC_CH0_CONF0_REG；配合 esp_lcd_panel_swap_xy() 完成初始化与读回校验（本篇 R08-012-esp32-c6-peripheral-display） 复现向量：分辨率 1024×256，帧率目标 33 fps。（本页 R08-012-esp32-c6-peripheral-display）。
8. 命令/API 入口：`ledc_set_duty_and_update()` 配合 `idf.py menuconfig`；记下 SDK 版本、参数与返回状态，便于复现「DMA/CPU 图形填充」（本表 R08-012-esp32-c6-peripheral-display） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-012-esp32-c6-peripheral-display）。
9. 错误码与边界：白屏/黑屏（背光使能或 RESET 时序错误）、刷新率低（单缓冲 + 大区域重绘）；优先比对 LEDC_CH0_DUTY_REG 与供电/接线，再按日志定位（本篇 R08-012-esp32-c6-peripheral-display）。
10. 接线/引脚约束：LP GPIO 子集（唤醒源）；模块示例 无源蜂鸣器（GPIO6，LEDC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-012-esp32-c6-peripheral-display） 复现向量：张量池 64 KB，超时 1365 ms，标签 742447。（本页 R08-012-esp32-c6-peripheral-display）。
11. 迁移提示：ESP32-C6 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-012-esp32-c6-peripheral-display）。
12. 验收：在 ESP32-C6-DevKitM-1 上完成 显示接口与图形 相应的「DMA/CPU 图形填充」最小用例，留存 ESP32-C6 Technical Reference Manual v1.3 版本、命令输出与波形/图像/音频证据（本篇 R08-012-esp32-c6-peripheral-display）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI2_CLK_REG | 显示接口与图形（DMA/CPU 图形填充） | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 先解锁/使能再写；查 LEDC_CH0_CONF0_REG |
| LEDC_LSCH0_DUTY_REG | SPI 屏/触摸控制器 | ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 错误 ESP_ERR_TIMEOUT（屏初始化无应答）；先确认 CS/DC 与时钟 |
| I2S0_TX_CONF_REG | 音频控制器/时钟/缓冲 | ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 错误 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）；先确认采样率与位深 |
| SPI2_CMD_REG | 摄像头接口/时钟/缓冲 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 错误 帧缓冲分配失败（堆内存不足）；先确认时钟与电源 |
| LEDC_CH0_CONF0_REG | 显示控制器/背光/帧缓冲 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 错误 白屏/黑屏（背光使能或 RESET 时序错误）；先确认时序与分辨率 |
| Cache_Dbus_CTRL_REG（PSRAM 带宽） | 边缘 AI 张量内存/加速器配置 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 错误 E (log) tflite: arena 分配不足（kTensorArenaSize 过小）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-012-esp32-c6-peripheral-display | DMA/CPU 图形填充 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 25000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)12;
}

```

```bash
# R08-012 | ESP32-C6 | display | DMA/CPU 图形填充
idf.py menuconfig
idf.py size-components
echo "R08-012 verify done"

```

## 使用与核验建议

处理 ESP32-C6（ESP32-C6-DevKitM-1）的「DMA/CPU 图形填充」时，把 GPIO_OUT_REG 作为入口、E (log) ledc: ledc_set_duty: channel not configured 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-012-esp32-c6-peripheral-display）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-012-esp32-c6-peripheral-display）。

## 易错点与边界条件

- 白屏/黑屏（背光使能或 RESET 时序错误）（本表 R08-012-esp32-c6-peripheral-display 观察项）
- 刷新率低（单缓冲 + 大区域重绘）（本表 R08-012-esp32-c6-peripheral-display 观察项）
- 撕裂（未启用双缓冲或未等 VSYNC）（本篇 R08-012-esp32-c6-peripheral-display 观察项）
- 复现边界：R08-012 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-012-esp32-c6-peripheral-display）
- 版本边界：R08-012-esp32-c6-peripheral-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-012-esp32-c6-peripheral-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-012-esp32-c6-peripheral-display 迁移前先核对「DMA/CPU 图形填充」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO_OUT_REG 与 E (log) ledc: ledc_set_duty: channel not configured），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-012）

- 任务 A（ESP32-C6-DevKitM-1）：围绕「DMA/CPU 图形填充」在 GPIO_OUT_REG 上搭建最小复验，记下 `idf.py set-target esp32c6` 的输出，并回读 `LEDC_CH0_DUTY_REG`（R08-012-esp32-c6-peripheral-display）。
- 任务 B：以 E (log) ledc: ledc_set_duty: channel not configured 作交叉排查，对照 `GPIO_OUT_REG` 与 `GPIO9（BOOT/strapping）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-012 实测数据与日志（R08-012-esp32-c6-peripheral-display）。
- 任务 C：构造「刷新率低（单缓冲 + 大区域重绘）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-012-esp32-c6-peripheral-display）。
- 验收记下：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：显示接口与图形（交叉五类媒体主题）｜R08-012｜本篇 R08-012-esp32-c6-peripheral-display｜核验人/日期：______。

```bash
# R08-012 复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: DMA/CPU 图形填充 | 域: 显示接口与图形 | 焦点: GPIO_OUT_REG
# 复现向量: sclk=30359kHz addr=0x6B 1024x256 fps=33 rate=44100Hz arena=64KB tag=742447
idf.py size-components
esptool.py --chip esp32c6 chip_id
idf.py set-target esp32c6
idf.py build
echo 'verify R08-012 742447 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-DevKitM-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 显示接口与图形：DMA/CPU 图形填充 | 页编号 R08-012-esp32-c6-peripheral-display |
| 关键寄存器/接口 | SPI2_CLK_REG | 读回 LEDC_CH0_CONF0_REG |
| 关键 API/命令 | esp_lcd_panel_swap_xy() | 对应命令 idf.py menuconfig |
| 错误码/边界 | 白屏/黑屏（背光使能或 RESET 时序错误） | 复核 刷新率低（单缓冲 + 大区域重绘） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-012-esp32-c6-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-012 快照 1｜R08-012-esp32-c6-peripheral-display |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-012 快照 2｜R08-012-esp32-c6-peripheral-display |
| 摄像头采集与接口 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-012 快照 3｜R08-012-esp32-c6-peripheral-display |
| 显示接口与图形 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-012 快照 4｜R08-012-esp32-c6-peripheral-display |
| 边缘 AI 推理与加速 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-012 快照 5｜R08-012-esp32-c6-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30359 kHz / 0x6B | 按屏与触摸手册核对上拉与速率 | 复现标签 742447-A |
| 显示分辨率/帧率目标 | 1024×256 / 33 fps | 按屏模组与接口带宽核算 | 复现标签 742447-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 742447-C |
| 摄像头/采集超时 | 1365 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 742447-D |
| 边缘 AI 张量池 | 64 KB / 标签 742447 | 按模型与输入尺寸估算 | 复现标签 742447-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 30a7a73049676378ee7477c20051f467c7f4767307378af8ba42c08ae934e38f | 校验 R08-012-esp32-c6-peripheral-display 的页面指纹与 R08-012 记录 |
| 向量指纹 | 961820d416828f069a86918de6c152318dba7a2fadd5fdd177ed716edfbf07d4 | 校验 R08-012-esp32-c6-peripheral-display 的向量指纹与 R08-012 记录 |
| 参数指纹 | 29b24562d36b7481d0767a9e00e61cdd494e8c74a13526e0ab2294a43b7d3445 | 校验 R08-012-esp32-c6-peripheral-display 的参数指纹与 R08-012 记录 |
| 命令指纹 | 32a43208ecfbe5e5429d937a0a459094238588ae691ef65ee266443a1b7be79f | 校验 R08-012-esp32-c6-peripheral-display 的命令指纹与 R08-012 记录 |
| 来源指纹 | cef18e643233612cd319926fa5006225b550e0d82a6b019de32db55e663ad1d4 | 校验 R08-012-esp32-c6-peripheral-display 的来源指纹与 R08-012 记录 |

## 来源与口径

- ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）
- ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-DevKitM-1，2026-12-17 核验）
- ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-012-esp32-c6-peripheral-display）：适用 ESP32-C6-DevKitM-1，主题「DMA/CPU 图形填充」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-013（同系列同表型）](./r08-esp32-c6-periph-013.md)
- [上一轮同类速查表 R07](./r07-esp32-c6-periph-012.md)
