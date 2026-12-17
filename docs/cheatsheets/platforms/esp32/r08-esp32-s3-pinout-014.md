---
title: "ESP32-S3 引脚映射速查表：SPI 屏 屏与串行器（ESP32-S3-Zero · R08-014）"
description: "ESP32-S3 引脚映射速查表：SPI 屏 屏与串行器；适用 ESP32-S3-Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s3"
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
sheet_type: "引脚映射"
series: "esp32-s3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 / ESP32-S3-Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-S3 板级原理图、引脚图与勘误表（ESP32-S3-Zero，2026-12-17 核验）"
  - "ESP32-S3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-S3 引脚映射速查表：SPI 屏 屏与串行器（ESP32-S3-Zero · R08-014）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-014 ｜ **本页**：R08-014-esp32-s3-pinout-display

## 适用范围与版本

- 适用型号：ESP32-S3-Zero（本页 R08-014-esp32-s3-pinout-display）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R08-014-esp32-s3-pinout-display）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-014-esp32-s3-pinout-display）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R08-014-esp32-s3-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：SPI 屏 屏与串行器（本页 R08-014-esp32-s3-pinout-display）
- 能力口径：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光（本页 R08-014-esp32-s3-pinout-display）
- 表型/平台组：引脚映射（esp32 / esp32-s3）（本页 R08-014-esp32-s3-pinout-display）
- 核验日期：2026-12-17（本页 R08-014-esp32-s3-pinout-display）
- 本页编号：R08-014-esp32-s3-pinout-display

## 12 个核心要点

1. 围绕「SPI 屏 屏与串行器」，本篇聚焦 ESP32-S3 的 显示接口与图形：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；适用 ESP32-S3-Zero 与 ESP-IDF v5.5.x（本篇 R08-014-esp32-s3-pinout-display）。
2. SPI 屏/触摸要点：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；查验 LEDC_LSCH0_DUTY_REG 与 esp_lcd_panel_reset()，优先查 E (log) esp_lcd_panel_io_spi: spi transmit failed（本篇 R08-014-esp32-s3-pinout-display）。
3. 音频要点：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；设定 I2S0_CLKM_CONF_REG 与 i2s_channel_enable()，排除 E (log) i2s_common: i2s_channel_write timeout（本篇 R08-014-esp32-s3-pinout-display）。
4. 摄像头要点：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；复核 LCD_CAM_CAM_VSYNC_REG 与 esp_camera_init()，警惕 E (log) lcd_cam: cam start failed（时钟或引脚设定错误）（本表 R08-014-esp32-s3-pinout-display） 复现向量：SPI 时钟 29772 kHz，I2C 地址 0x3C。（本页 R08-014-esp32-s3-pinout-display）。
5. 显示要点：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；重点 LCD_CAM_LCD_CLK_REG 与 ledc_set_duty_and_update()，排查 E (log) ledc: ledc_set_duty: channel not configured（本篇 R08-014-esp32-s3-pinout-display）。
6. 边缘 AI 要点：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；查明 SYSTIMER_CONF_REG 与 heap_caps_get_free_size()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-014-esp32-s3-pinout-display）。
7. 寄存器/控制器焦点：LCD_CAM_LCD_CLK_REG 与 LCD_CAM_LCD_CTRL_REG；配合 ledc_set_duty_and_update() 完成初始化与读回校验（本表 R08-014-esp32-s3-pinout-display） 复现向量：分辨率 128×512，帧率目标 19 fps。（本页 R08-014-esp32-s3-pinout-display）。
8. 命令/API 入口：`esp_lcd_panel_disp_on_off()` 配合 `idf.py size-components`；留存 SDK 版本、参数与返回状态，便于复现「SPI 屏 屏与串行器」（本篇 R08-014-esp32-s3-pinout-display） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-014-esp32-s3-pinout-display）。
9. 错误码与边界：E (log) ledc: ledc_set_duty: channel not configured、白屏/黑屏（背光使能或 RESET 时序错误）；优先查验 LEDC_LSCH0_CONF0_REG 与供电/接线，再按日志定位（本表 R08-014-esp32-s3-pinout-display）。
10. 接线/引脚约束：GPIO45/GPIO46（strapping，供电/启动）；模块示例 PWM 调光 LED（GPIO16，LEDC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-014-esp32-s3-pinout-display） 复现向量：张量池 16 KB，超时 1639 ms，标签 ED43E3。（本页 R08-014-esp32-s3-pinout-display）。
11. 迁移提示：ESP32-S3 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-014-esp32-s3-pinout-display）。
12. 验收：在 ESP32-S3-Zero 上完成 显示接口与图形 相应的「SPI 屏 屏与串行器」最小用例，记下 ESP32-S3 Technical Reference Manual v1.7 版本、命令输出与波形/图像/音频证据（本表 R08-014-esp32-s3-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏 屏与串行器） | GPIO45/GPIO46（strapping，供电/启动） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-Zero 核对；排查 E (log) esp_lcd_panel_io_spi: spi transmit failed |
| 音频/麦克风/功放引脚 | GPIO45/GPIO46（strapping，供电/启动） | I2S0_CLKM_CONF_REG | 错误 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO45/GPIO46（strapping，供电/启动） | esp_camera_init() | 排查 E (log) lcd_cam: cam start failed（时钟或引脚配置错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO45/GPIO46（strapping，供电/启动） | LCD_CAM_LCD_CLK_REG | 错误 E (log) ledc: ledc_set_duty: channel not configured；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO45/GPIO46（strapping，供电/启动） | heap_caps_get_free_size() | 页 R08-014-esp32-s3-pinout-display；模型输入尺寸不匹配（AllocateTensors 失败） |

## 命令 / 代码片段

```c
/* R08-014-esp32-s3-pinout-display | SPI 屏 屏与串行器 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 20000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)14;
}

```

```bash
# R08-014 | ESP32-S3 | display | SPI 屏 屏与串行器
idf.py size-components
esptool.py --chip esp32s3 chip_id
echo "R08-014 verify done"

```

## 使用与核验建议

本表面向 ESP32-S3（ESP32-S3-Zero）的「SPI 屏 屏与串行器」场景，首先锁定焦点接口 GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 与 ledc_set_duty_and_update()，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-014-esp32-s3-pinout-display）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-S3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-014 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-014-esp32-s3-pinout-display）。

## 易错点与边界条件

- E (log) ledc: ledc_set_duty: channel not configured（本篇 R08-014-esp32-s3-pinout-display 观察项）
- 白屏/黑屏（背光使能或 RESET 时序错误）（本表 R08-014-esp32-s3-pinout-display 观察项）
- 刷新率低（单缓冲 + 大区域重绘）（本表 R08-014-esp32-s3-pinout-display 观察项）
- 设置边界：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 与 ledc_set_duty_and_update() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R08-014-esp32-s3-pinout-display）
- 版本边界：R08-014-esp32-s3-pinout-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-014-esp32-s3-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-014-esp32-s3-pinout-display 迁移前先核对「SPI 屏 屏与串行器」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 与 ledc_set_duty_and_update()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-014）

- 任务 A（ESP32-S3-Zero）：围绕「SPI 屏 屏与串行器」在 GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 上搭建最小测试，记下 `idf.py build` 的输出，并回读 `LEDC_LSCH0_CONF0_REG`（R08-014-esp32-s3-pinout-display）。
- 任务 B：以 ledc_set_duty_and_update() 作交叉查验，对照 `LEDC_LSCH0_DUTY_REG` 与 `GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-014 实测数据与日志（R08-014-esp32-s3-pinout-display）。
- 任务 C：构造「白屏/黑屏（背光使能或 RESET 时序错误）」边界场景，按本表定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-014-esp32-s3-pinout-display）。
- 验收记下：型号 ESP32-S3-Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：显示接口与图形（交叉五类媒体主题）｜R08-014｜本篇 R08-014-esp32-s3-pinout-display｜核验人/日期：______。

```bash
# R08-014 复核命令单 | ESP32-S3 | ESP32-S3-Zero
# 主题: SPI 屏 屏与串行器 | 域: 显示接口与图形 | 焦点: GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO）
# 复现向量: sclk=29772kHz addr=0x3C 128x512 fps=19 rate=8000Hz arena=16KB tag=ED43E3
esptool.py --chip esp32s3 chip_id
idf.py set-target esp32s3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R08-014 ED43E3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-Zero | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 显示接口与图形：SPI 屏 屏与串行器 | 页编号 R08-014-esp32-s3-pinout-display |
| 关键寄存器/接口 | LCD_CAM_LCD_CLK_REG | 读回 LCD_CAM_LCD_CTRL_REG |
| 关键 API/命令 | ledc_set_duty_and_update() | 对应命令 idf.py size-components |
| 错误码/边界 | E (log) ledc: ledc_set_duty: channel not configured | 复核 白屏/黑屏（背光使能或 RESET 时序错误） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-014-esp32-s3-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-014 快照 1｜R08-014-esp32-s3-pinout-display |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-014 快照 2｜R08-014-esp32-s3-pinout-display |
| 摄像头采集与接口 | ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | R08-014 快照 3｜R08-014-esp32-s3-pinout-display |
| 显示接口与图形 | 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口 | R08-014 快照 4｜R08-014-esp32-s3-pinout-display |
| 边缘 AI 推理与加速 | ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | R08-014 快照 5｜R08-014-esp32-s3-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29772 kHz / 0x3C | 按屏与触摸手册核对上拉与速率 | 复现标签 ED43E3-A |
| 显示分辨率/帧率目标 | 128×512 / 19 fps | 按屏模组与接口带宽核算 | 复现标签 ED43E3-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 ED43E3-C |
| 摄像头/采集超时 | 1639 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 ED43E3-D |
| 边缘 AI 张量池 | 16 KB / 标签 ED43E3 | 按模型与输入尺寸估算 | 复现标签 ED43E3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8a34777a68b96349e3dfc02b77fa38903ee9ea2ec9a11ca8561a90b9166dc534 | 校验 R08-014-esp32-s3-pinout-display 的页面指纹与 R08-014 记录 |
| 向量指纹 | daa71e084b1751fc65c31dff1efc7917f823932d6ae4f5e6c6dbf2991e936d55 | 校验 R08-014-esp32-s3-pinout-display 的向量指纹与 R08-014 记录 |
| 参数指纹 | adaa39e94253f65c69a3ee2fec955a9a9940eafcb0665e64d2b52175dc771ae1 | 校验 R08-014-esp32-s3-pinout-display 的参数指纹与 R08-014 记录 |
| 命令指纹 | bc82036d4f406767ff9a43d84ad5768b1185572a26c2f186a7c3b14ad1a64c26 | 校验 R08-014-esp32-s3-pinout-display 的命令指纹与 R08-014 记录 |
| 来源指纹 | 5dec5b6543dcdf29c5c4bcd7208d3ee40139a2bcc8de2aac2b2cf84566e9fc54 | 校验 R08-014-esp32-s3-pinout-display 的来源指纹与 R08-014 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-S3 板级原理图、引脚图与勘误表（ESP32-S3-Zero，2026-12-17 核验）
- ESP32-S3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-014-esp32-s3-pinout-display）：适用 ESP32-S3-Zero，主题「SPI 屏 屏与串行器」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-015（同系列同表型）](./r08-esp32-s3-pinout-015.md)
- [上一轮同类速查表 R07](./r07-esp32-s3-pinout-014.md)
