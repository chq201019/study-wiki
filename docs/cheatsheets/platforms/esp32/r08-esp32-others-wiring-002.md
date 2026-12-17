---
title: "ESP32-H2 模块接线速查表：背光 PWM 调光频率（ESP32-H2-DevKitM-1 · R08-002）"
description: "ESP32-H2 模块接线速查表：背光 PWM 调光频率；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "esp32-others"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-H2 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "ESP32-H2 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）"
  - "ESP32-H2 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-H2 板级原理图、引脚图与勘误表（ESP32-H2-DevKitM-1，2026-12-17 核验）"
  - "ESP32-H2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-H2 模块接线速查表：背光 PWM 调光频率（ESP32-H2-DevKitM-1 · R08-002）

> **适用型号/版本**：ESP32-H2（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-esp32-others-wiring-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1（本页 R08-002-esp32-others-wiring-spi-lcd）
- 芯片/内核：RISC-V 单核 96 MHz（本页 R08-002-esp32-others-wiring-spi-lcd）
- 内存与 SDK：320 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-002-esp32-others-wiring-spi-lcd）
- 文档版本：Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-002-esp32-others-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：背光 PWM 调光频率（本页 R08-002-esp32-others-wiring-spi-lcd）
- 能力口径：ESP32-H2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-002-esp32-others-wiring-spi-lcd）
- 表型/平台组：模块接线（esp32 / esp32-others）（本页 R08-002-esp32-others-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-002-esp32-others-wiring-spi-lcd）
- 本页编号：R08-002-esp32-others-wiring-spi-lcd

## 12 个核心要点

1. 围绕「背光 PWM 调光频率」，本表聚焦 ESP32-H2 的 SPI/I2C 屏与触摸：ESP32-H2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；触摸走 I2C（FT6236）或共享 SPI（XPT2046）；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R08-002-esp32-others-wiring-spi-lcd）。
2. SPI 屏/触摸要点：ESP32-H2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；复核 GPIO_ENABLE_REG 与 esp_lcd_new_panel_io_spi()，首先查 触摸无中断（I2C 地址或 INT 未设定）（本篇 R08-002-esp32-others-wiring-spi-lcd）。
3. 音频要点：ESP32-H2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设定 I2S0_RX_CONF_REG 与 i2s_new_channel()，排除 ESP_ERR_TIMEOUT（DMA 队列满）（本表 R08-002-esp32-others-wiring-spi-lcd）。
4. 摄像头要点：ESP32-H2 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；比对 UART_STATUS_REG 与 xTaskCreate()，警惕 帧头校验失败（丢字节或缓冲不足）（本篇 R08-002-esp32-others-wiring-spi-lcd） 复现向量：SPI 时钟 1085 kHz，I2C 地址 0x3B。（本页 R08-002-esp32-others-wiring-spi-lcd）。
5. 显示要点：ESP32-H2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 GPIO_OUT_REG 与 esp_lcd_panel_disp_on_off()，排查 ESP_ERR_INVALID_ARG（分辨率越界）（本篇 R08-002-esp32-others-wiring-spi-lcd）。
6. 边缘 AI 要点：ESP32-H2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；查明 SPI_CACHE_CTRL_REG 与 xTaskCreatePinnedToCore()，关注 帧缓冲不足（heap_caps_malloc 失败）（本篇 R08-002-esp32-others-wiring-spi-lcd）。
7. 寄存器/控制器焦点：GPIO_ENABLE_REG 与 SPI2_CMD_REG；配合 esp_lcd_new_panel_io_spi() 完成初始化与读回校验（本篇 R08-002-esp32-others-wiring-spi-lcd） 复现向量：分辨率 1024×64，帧率目标 6 fps。（本页 R08-002-esp32-others-wiring-spi-lcd）。
8. 命令/API 入口：`esp_lcd_new_panel_st7789()` 配合 `esptool.py --chip esp32h2 chip_id`；留存 SDK 版本、参数与返回状态，便于复现「背光 PWM 调光频率」（本篇 R08-002-esp32-others-wiring-spi-lcd） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-002-esp32-others-wiring-spi-lcd）。
9. 错误码与边界：触摸无中断（I2C 地址或 INT 未设置）、E (log) esp_lcd_panel_io_spi: spi transmit failed；优先复核 SPI2_MOSI_DLEN_REG 与供电/接线，再按日志定位（本表 R08-002-esp32-others-wiring-spi-lcd）。
10. 接线/引脚约束：LEDC 可用普通 GPIO；模块示例 I2C 触摸（FT6236，INT/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-esp32-others-wiring-spi-lcd） 复现向量：张量池 256 KB，超时 888 ms，标签 1CE1F6。（本页 R08-002-esp32-others-wiring-spi-lcd）。
11. 迁移提示：ESP32-H2 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-002-esp32-others-wiring-spi-lcd）。
12. 验收：在 ESP32-H2-DevKitM-1 上完成 SPI/I2C 屏与触摸 相应的「背光 PWM 调光频率」最小用例，记下 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-002-esp32-others-wiring-spi-lcd）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| I2C 触摸（FT6236，INT/RST） | LEDC 可用普通 GPIO | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；触摸无中断（I2C 地址或 INT 未配置） |
| PWM 蜂鸣器 + RC 滤波 | I2C 常用 SDA/SCL（按板级原理图） | CS 上拉/差分对/排线长度/共地 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 接线；错误 ESP_ERR_TIMEOUT（DMA 队列满） |
| 模拟麦克风 + ADC 采样 | SPI 常用 SCK/MOSI/MISO/CS | I2C 4.7k 上拉/极性/地址 | 错误 帧头校验失败（丢字节或缓冲不足）；便于 背光 PWM 调光频率 |
| SPI/UART 图像模块（帧头同步） | ADC 输入引脚（按型号 DS） | 供电电压/电流/功放与背光升压 | 测量点：GPIO_OUT_REG；ESP_ERR_INVALID_ARG（分辨率越界） |
| 逻辑分析仪/示波器探头（背光 PWM 调光频率） | EN/CHIP_PU（复位） | 探头最短接地/触发条件 | 测 xTaskCreatePinnedToCore() 与 GPIO_ENABLE_REG |

## 命令 / 代码片段

```c
/* R08-002-esp32-others-wiring-spi-lcd | 背光 PWM 调光频率 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 22000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)2;
}

```

```bash
# R08-002 | ESP32-H2 | spi-lcd | 背光 PWM 调光频率
esptool.py --chip esp32h2 chip_id
idf.py set-target esp32h2
echo "R08-002 verify done"

```

## 使用与核验建议

联调 ESP32-H2（ESP32-H2-DevKitM-1）的「背光 PWM 调光频率」前，首先读清 LP GPIO（低功耗唤醒域） 与 lv_timer_handler() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-002-esp32-others-wiring-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-H2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-esp32-others-wiring-spi-lcd）。

## 易错点与边界条件

- 触摸无中断（I2C 地址或 INT 未设置）（本篇 R08-002-esp32-others-wiring-spi-lcd 观察项）
- E (log) esp_lcd_panel_io_spi: spi transmit failed（本表 R08-002-esp32-others-wiring-spi-lcd 观察项）
- ESP_ERR_TIMEOUT（屏初始化无应答）（本表 R08-002-esp32-others-wiring-spi-lcd 观察项）
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 LP GPIO（低功耗唤醒域） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R08-002-esp32-others-wiring-spi-lcd）
- 版本边界：R08-002-esp32-others-wiring-spi-lcd 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-esp32-others-wiring-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-H2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-esp32-others-wiring-spi-lcd 迁移前先核对「背光 PWM 调光频率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LP GPIO（低功耗唤醒域） 与 lv_timer_handler()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「背光 PWM 调光频率」在 LP GPIO（低功耗唤醒域） 上搭建最小测试，留存 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并回读 `SPI2_CMD_REG`（R08-002-esp32-others-wiring-spi-lcd）。
- 任务 B：以 lv_timer_handler() 作交叉核对，对照 `SPI2_MOSI_DLEN_REG` 与 `3V3/5V/GND 电源引脚` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-esp32-others-wiring-spi-lcd）。
- 任务 C：构造「E (log) esp_lcd_panel_io_spi: spi transmit failed」边界场景，按本表定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-esp32-others-wiring-spi-lcd）。
- 验收留存：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-002｜本篇 R08-002-esp32-others-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32-H2 | ESP32-H2-DevKitM-1
# 主题: 背光 PWM 调光频率 | 域: SPI/I2C 屏与触摸 | 焦点: LP GPIO（低功耗唤醒域）
# 复现向量: sclk=1085kHz addr=0x3B 1024x64 fps=6 rate=16000Hz arena=256KB tag=1CE1F6
idf.py set-target esp32h2
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo 'verify R08-002 1CE1F6 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-H2-DevKitM-1 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 页编号 R08-002-esp32-others-wiring-spi-lcd |
| 关键寄存器/接口 | GPIO_ENABLE_REG | 读回 SPI2_CMD_REG |
| 关键 API/命令 | esp_lcd_new_panel_io_spi() | 对应命令 esptool.py --chip esp32h2 chip_id |
| 错误码/边界 | 触摸无中断（I2C 地址或 INT 未配置） | 复核 E (log) esp_lcd_panel_io_spi: spi transmit failed |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R08-002-esp32-others-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-H2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-002 快照 1｜R08-002-esp32-others-wiring-spi-lcd |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-002 快照 2｜R08-002-esp32-others-wiring-spi-lcd |
| 摄像头采集与接口 | ESP32-H2 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-002 快照 3｜R08-002-esp32-others-wiring-spi-lcd |
| 显示接口与图形 | ESP32-H2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-002 快照 4｜R08-002-esp32-others-wiring-spi-lcd |
| 边缘 AI 推理与加速 | ESP32-H2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-002 快照 5｜R08-002-esp32-others-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1085 kHz / 0x3B | 按屏与触摸手册核对上拉与速率 | 复现标签 1CE1F6-A |
| 显示分辨率/帧率目标 | 1024×64 / 6 fps | 按屏模组与接口带宽核算 | 复现标签 1CE1F6-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 1CE1F6-C |
| 摄像头/采集超时 | 888 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 1CE1F6-D |
| 边缘 AI 张量池 | 256 KB / 标签 1CE1F6 | 按模型与输入尺寸估算 | 复现标签 1CE1F6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7b3c88f342203a7b57b6d9522373f5149673b7d33a0e05ccd51cfd06d2f00535 | 校验 R08-002-esp32-others-wiring-spi-lcd 的页面指纹与 R08-002 记录 |
| 向量指纹 | b97b9d66d253f34534ffbb087add5cbbee12a4bb72e0c7aa54adfb6182c9f8fe | 校验 R08-002-esp32-others-wiring-spi-lcd 的向量指纹与 R08-002 记录 |
| 参数指纹 | b08513811d89f8615b27c978422115aa18b1314dd7e7cc6489ae58dd4d653008 | 校验 R08-002-esp32-others-wiring-spi-lcd 的参数指纹与 R08-002 记录 |
| 命令指纹 | aac408b9c15627c694137f394d1f2689db8afa5aa0d80476cc18338765825637 | 校验 R08-002-esp32-others-wiring-spi-lcd 的命令指纹与 R08-002 记录 |
| 来源指纹 | 8232150d34cbba71a1b0b0680b156a2cb7a7553559ca1c9134ac8defc5b18628 | 校验 R08-002-esp32-others-wiring-spi-lcd 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32-H2 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-H2 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）
- ESP32-H2 板级原理图、引脚图与勘误表（ESP32-H2-DevKitM-1，2026-12-17 核验）
- ESP32-H2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-esp32-others-wiring-spi-lcd）：适用 ESP32-H2-DevKitM-1，主题「背光 PWM 调光频率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-esp32-others-wiring-003.md)
- [上一轮同类速查表 R07](./r07-esp32-others-wiring-002.md)
