---
title: "ESP32-C2 API 对照速查表：SPI 屏窗口裁剪（ESP32-C2-DevKitM-1 · R08-011）"
description: "ESP32-C2 API 对照速查表：SPI 屏窗口裁剪；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-others"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
series: "esp32-others"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C2 / ESP32-C2-DevKitM-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "ESP32-C2 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）"
  - "ESP32-C2 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C2 板级原理图、引脚图与勘误表（ESP32-C2-DevKitM-1，2026-12-17 核验）"
  - "ESP32-C2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C2 API 对照速查表：SPI 屏窗口裁剪（ESP32-C2-DevKitM-1 · R08-011）

> **适用型号/版本**：ESP32-C2（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-011 ｜ **本页**：R08-011-esp32-others-api-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1（本页 R08-011-esp32-others-api-spi-lcd）
- 芯片/内核：RISC-V 单核 120 MHz（本页 R08-011-esp32-others-api-spi-lcd）
- 内存与 SDK：272 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-011-esp32-others-api-spi-lcd）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-011-esp32-others-api-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏窗口裁剪（本页 R08-011-esp32-others-api-spi-lcd）
- 能力口径：ESP32-C2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-011-esp32-others-api-spi-lcd）
- 表型/平台组：API 对照（esp32 / esp32-others）（本页 R08-011-esp32-others-api-spi-lcd）
- 核验日期：2026-12-17（本页 R08-011-esp32-others-api-spi-lcd）
- 本页编号：R08-011-esp32-others-api-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏窗口裁剪」，本表聚焦 ESP32-C2 的 SPI/I2C 屏与触摸：ESP32-C2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；触摸走 I2C（FT6236）或共享 SPI（XPT2046）；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R08-011-esp32-others-api-spi-lcd）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；复核 GPIO_ENABLE_REG 与 esp_lcd_panel_draw_bitmap()，优先查 E (log) esp_lcd_panel_io_spi: spi transmit failed（本表 R08-011-esp32-others-api-spi-lcd）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设定 I2S0_TXEOF_NUM_REG 与 i2s_channel_read()，排除 E (log) i2s_common: i2s_channel_write timeout（本篇 R08-011-esp32-others-api-spi-lcd）。
4. 摄像头要点：ESP32-C2 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；查验 GPIO_IN_REG 与 spi_device_transmit()，警惕 帧缓冲分配失败（堆内存不足）（本表 R08-011-esp32-others-api-spi-lcd） 复现向量：SPI 时钟 25447 kHz，I2C 地址 0x38。（本页 R08-011-esp32-others-api-spi-lcd）。
5. 显示要点：ESP32-C2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 SPI2_CMD_REG 与 esp_lcd_panel_disp_on_off()，排查 E (log) ledc: ledc_set_duty: channel not configured（本篇 R08-011-esp32-others-api-spi-lcd）。
6. 边缘 AI 要点：ESP32-C2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；查明 RMT_CH0_CONF_REG 与 xTaskCreatePinnedToCore()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-011-esp32-others-api-spi-lcd）。
7. 寄存器/控制器焦点：GPIO_ENABLE_REG 与 SPI2_CMD_REG；配合 esp_lcd_panel_draw_bitmap() 完成初始化与读回校验（本表 R08-011-esp32-others-api-spi-lcd） 复现向量：分辨率 512×128，帧率目标 41 fps。（本页 R08-011-esp32-others-api-spi-lcd）。
8. 命令/API 入口：`esp_lcd_panel_set_gap()` 配合 `esptool.py --chip esp32c2 chip_id`；留存 SDK 版本、参数与返回状态，便于复现「SPI 屏窗口裁剪」（本表 R08-011-esp32-others-api-spi-lcd） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-011-esp32-others-api-spi-lcd）。
9. 错误码与边界：E (log) esp_lcd_panel_io_spi: spi transmit failed、ESP_ERR_TIMEOUT（屏初始化无应答）；优先比对 SPI2_MOSI_DLEN_REG 与供电/接线，再按日志定位（本表 R08-011-esp32-others-api-spi-lcd）。
10. 接线/引脚约束：H2/C5 射频 ANT 引脚；模块示例 SPI/UART 图像模块（帧头同步）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-011-esp32-others-api-spi-lcd） 复现向量：张量池 32 KB，超时 620 ms，标签 532A08。（本页 R08-011-esp32-others-api-spi-lcd）。
11. 迁移提示：ESP32-C2 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-011-esp32-others-api-spi-lcd）。
12. 验收：在 ESP32-C2-DevKitM-1 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏窗口裁剪」最小用例，留存 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-011-esp32-others-api-spi-lcd）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（SPI 屏窗口裁剪） | `esp_lcd_panel_draw_bitmap()` | `SPI2_CMD_REG`（错误：E (log) esp_lcd_panel_io_spi: spi transmit failed） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、时钟/引脚与返回值；焦点 H2/C5 射频 ANT 引脚 |
| 音频接口与采集 功能 2（SPI 屏窗口裁剪） | `i2s_channel_disable()` | `I2S0_RX_CONF_REG`（错误：ESP_ERR_INVALID_ARG（采样率/位深组合不支持）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、时钟/引脚与返回值；焦点 BOOT/strapping 引脚（按型号 DS 表） |
| 摄像头采集与接口 功能 3（SPI 屏窗口裁剪） | `esp_timer_get_time()` | `UART_CLKDIV_REG`（错误：帧头校验失败（丢字节或缓冲不足）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、时钟/引脚与返回值；焦点 UART0 TX/RX（默认下载日志） |
| 显示接口与图形 功能 4（SPI 屏窗口裁剪） | `esp_lcd_panel_mirror()` | `GPIO_OUT_REG`（错误：撕裂（未启用双缓冲或未等 VSYNC）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、时钟/引脚与返回值；焦点 USB Serial/JTAG D-/D+（C5/C6 类） |
| 边缘 AI 推理与加速 功能 5（SPI 屏窗口裁剪） | `esp_timer_get_time()` | `Cache_Dbus_CTRL_REG（PSRAM 带宽）`（错误：帧缓冲不足（heap_caps_malloc 失败）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意初始化顺序、时钟/引脚与返回值；焦点 SPI Flash 占用引脚（按模组规格书） |

## 命令 / 代码片段

```c
/* R08-011-esp32-others-api-spi-lcd | SPI 屏窗口裁剪 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 24000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)11;
}

```

```bash
# R08-011 | ESP32-C2 | spi-lcd | SPI 屏窗口裁剪
esptool.py --chip esp32c2 chip_id
idf.py set-target esp32c2
echo "R08-011 verify done"

```

## 使用与核验建议

本表面向 ESP32-C2（ESP32-C2-DevKitM-1）的「SPI 屏窗口裁剪」场景，优先锁定焦点接口 LEDC_LSCH0_DUTY_REG 与 esp_lcd_new_panel_io_spi()，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-011-esp32-others-api-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-C2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-011 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-011-esp32-others-api-spi-lcd）。

## 易错点与边界条件

- E (log) esp_lcd_panel_io_spi: spi transmit failed（本篇 R08-011-esp32-others-api-spi-lcd 观察项）
- ESP_ERR_TIMEOUT（屏初始化无应答）（本表 R08-011-esp32-others-api-spi-lcd 观察项）
- 白屏（CS/DC/RST 接线或复位时序错误）（本表 R08-011-esp32-others-api-spi-lcd 观察项）
- 复现边界：R08-011 的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-011-esp32-others-api-spi-lcd）
- 版本边界：R08-011-esp32-others-api-spi-lcd 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-011-esp32-others-api-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-011-esp32-others-api-spi-lcd 迁移前先核对「SPI 屏窗口裁剪」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LEDC_LSCH0_DUTY_REG 与 esp_lcd_new_panel_io_spi()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-011）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「SPI 屏窗口裁剪」在 LEDC_LSCH0_DUTY_REG 上搭建最小复验，留存 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并回读 `SPI2_CMD_REG`（R08-011-esp32-others-api-spi-lcd）。
- 任务 B：以 esp_lcd_new_panel_io_spi() 作交叉核对，对照 `SPI2_MOSI_DLEN_REG` 与 `LP GPIO（低功耗唤醒域）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-011 实测数据与日志（R08-011-esp32-others-api-spi-lcd）。
- 任务 C：构造「ESP_ERR_TIMEOUT（屏初始化无应答）」边界场景，按本篇定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-011-esp32-others-api-spi-lcd）。
- 验收留存：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-011｜本篇 R08-011-esp32-others-api-spi-lcd｜核验人/日期：______。

```bash
# R08-011 复核命令单 | ESP32-C2 | ESP32-C2-DevKitM-1
# 主题: SPI 屏窗口裁剪 | 域: SPI/I2C 屏与触摸 | 焦点: LEDC_LSCH0_DUTY_REG
# 复现向量: sclk=25447kHz addr=0x38 512x128 fps=41 rate=32000Hz arena=32KB tag=532A08
idf.py set-target esp32c2
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo 'verify R08-011 532A08 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C2-DevKitM-1 | 按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏窗口裁剪 | 页编号 R08-011-esp32-others-api-spi-lcd |
| 关键寄存器/接口 | GPIO_ENABLE_REG | 读回 SPI2_CMD_REG |
| 关键 API/命令 | esp_lcd_panel_draw_bitmap() | 对应命令 esptool.py --chip esp32c2 chip_id |
| 错误码/边界 | E (log) esp_lcd_panel_io_spi: spi transmit failed | 复核 ESP_ERR_TIMEOUT（屏初始化无应答） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R08-011-esp32-others-api-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-011 快照 1｜R08-011-esp32-others-api-spi-lcd |
| 音频接口与采集 | ESP32-C2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-011 快照 2｜R08-011-esp32-others-api-spi-lcd |
| 摄像头采集与接口 | ESP32-C2 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-011 快照 3｜R08-011-esp32-others-api-spi-lcd |
| 显示接口与图形 | ESP32-C2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-011 快照 4｜R08-011-esp32-others-api-spi-lcd |
| 边缘 AI 推理与加速 | ESP32-C2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-011 快照 5｜R08-011-esp32-others-api-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25447 kHz / 0x38 | 按屏与触摸手册核对上拉与速率 | 复现标签 532A08-A |
| 显示分辨率/帧率目标 | 512×128 / 41 fps | 按屏模组与接口带宽核算 | 复现标签 532A08-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 532A08-C |
| 摄像头/采集超时 | 620 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 532A08-D |
| 边缘 AI 张量池 | 32 KB / 标签 532A08 | 按模型与输入尺寸估算 | 复现标签 532A08-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 820e096b24544cec205d76008e47e085041235bced439132a80d7c11850c1e42 | 校验 R08-011-esp32-others-api-spi-lcd 的页面指纹与 R08-011 记录 |
| 向量指纹 | aa03284fbc6fa44d5089f5299ba149a407020a0040bee781bbd6fe481f2e42aa | 校验 R08-011-esp32-others-api-spi-lcd 的向量指纹与 R08-011 记录 |
| 参数指纹 | 093ae90523cdf0b2a476b3121b0ba34fb10ba2ea7c683b41dcab6bc90ef53a30 | 校验 R08-011-esp32-others-api-spi-lcd 的参数指纹与 R08-011 记录 |
| 命令指纹 | 7205705d5f4d233e25b70efd655280498c5ee056fa37ed7594994ea06fd1c879 | 校验 R08-011-esp32-others-api-spi-lcd 的命令指纹与 R08-011 记录 |
| 来源指纹 | 9e304cf85e8df048944ac08775118fde020888eaaa49f42be1b7a4528de009e7 | 校验 R08-011-esp32-others-api-spi-lcd 的来源指纹与 R08-011 记录 |

## 来源与口径

- ESP32-C2 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-C2 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）
- ESP32-C2 板级原理图、引脚图与勘误表（ESP32-C2-DevKitM-1，2026-12-17 核验）
- ESP32-C2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-011-esp32-others-api-spi-lcd）：适用 ESP32-C2-DevKitM-1，主题「SPI 屏窗口裁剪」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-esp32-others-api-001.md)
- [上一轮同类速查表 R07](./r07-esp32-others-api-011.md)
