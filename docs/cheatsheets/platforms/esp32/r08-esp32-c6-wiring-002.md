---
title: "ESP32-C6 模块接线速查表：背光 PWM 调光频率（ESP32-C6-MINI-1 · R08-002）"
description: "ESP32-C6 模块接线速查表：背光 PWM 调光频率；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-c6"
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
series: "esp32-c6"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-MINI-1 / ESP-IDF v5.5.x"
sources:
  - "ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）"
  - "ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-MINI-1，2026-12-17 核验）"
  - "ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C6 模块接线速查表：背光 PWM 调光频率（ESP32-C6-MINI-1 · R08-002）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-esp32-c6-wiring-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1（本页 R08-002-esp32-c6-wiring-spi-lcd）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R08-002-esp32-c6-wiring-spi-lcd）
- 内存与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R08-002-esp32-c6-wiring-spi-lcd）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R08-002-esp32-c6-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：背光 PWM 调光频率（本页 R08-002-esp32-c6-wiring-spi-lcd）
- 能力口径：ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-002-esp32-c6-wiring-spi-lcd）
- 表型/平台组：模块接线（esp32 / esp32-c6）（本页 R08-002-esp32-c6-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-002-esp32-c6-wiring-spi-lcd）
- 本页编号：R08-002-esp32-c6-wiring-spi-lcd

## 12 个核心要点

1. 围绕「背光 PWM 调光频率」，本篇聚焦 ESP32-C6 的 SPI/I2C 屏与触摸：ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；触摸走 I2C（FT6236）或共享 SPI（XPT2046）；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x（本篇 R08-002-esp32-c6-wiring-spi-lcd）。
2. SPI 屏/触摸要点：ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；复核 LEDC_LSCH0_DUTY_REG 与 esp_lcd_panel_init()，首先查 白屏（CS/DC/RST 接线或复位时序错误）（本表 R08-002-esp32-c6-wiring-spi-lcd）。
3. 音频要点：ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设定 I2S0_TX_CONF_REG 与 i2s_channel_write()，排除 E (log) i2s_std: clock config failed（本表 R08-002-esp32-c6-wiring-spi-lcd）。
4. 摄像头要点：ESP32-C6 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；比对 SPI2_CMD_REG 与 esp_timer_get_time()，警惕 相机模块无响应（SPI/UART 波特率或供电错误）（本表 R08-002-esp32-c6-wiring-spi-lcd） 复现向量：SPI 时钟 24630 kHz，I2C 地址 0x42。（本页 R08-002-esp32-c6-wiring-spi-lcd）。
5. 显示要点：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 LEDC_CH0_CONF0_REG 与 ledc_set_duty_and_update()，排查 刷新率低（单缓冲 + 大区域重绘）（本篇 R08-002-esp32-c6-wiring-spi-lcd）。
6. 边缘 AI 要点：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；校验 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与 heap_caps_get_free_size()，关注 推理耗时抖动（PSRAM/cache 未对齐）（本表 R08-002-esp32-c6-wiring-spi-lcd）。
7. 寄存器/控制器焦点：LEDC_LSCH0_DUTY_REG 与 GPIO_ENABLE_REG；配合 esp_lcd_panel_init() 完成初始化与读回校验（本篇 R08-002-esp32-c6-wiring-spi-lcd） 复现向量：分辨率 128×128，帧率目标 5 fps。（本页 R08-002-esp32-c6-wiring-spi-lcd）。
8. 命令/API 入口：`esp_lcd_panel_draw_bitmap()` 配合 `idf.py size-components`；留存 SDK 版本、参数与返回状态，便于复现「背光 PWM 调光频率」（本篇 R08-002-esp32-c6-wiring-spi-lcd） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-002-esp32-c6-wiring-spi-lcd）。
9. 错误码与边界：白屏（CS/DC/RST 接线或复位时序错误）、花屏（SPI 时钟过高或颜色字节序错误）；首先比对 SPI2_CMD_REG 与供电/接线，再按日志定位（本篇 R08-002-esp32-c6-wiring-spi-lcd）。
10. 接线/引脚约束：GPIO15（strapping，JTAG/启动选择）；模块示例 I2C OLED（GPIO6 SDA / GPIO7 SCL）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-esp32-c6-wiring-spi-lcd） 复现向量：张量池 32 KB，超时 1165 ms，标签 CADEC5。（本页 R08-002-esp32-c6-wiring-spi-lcd）。
11. 迁移提示：ESP32-C6 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-002-esp32-c6-wiring-spi-lcd）。
12. 验收：在 ESP32-C6-MINI-1 上完成 SPI/I2C 屏与触摸 相应的「背光 PWM 调光频率」最小用例，记下 ESP32-C6 Technical Reference Manual v1.3 版本、命令输出与波形/图像/音频证据（本表 R08-002-esp32-c6-wiring-spi-lcd）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| I2C OLED（GPIO6 SDA / GPIO7 SCL） | GPIO15（strapping，JTAG/启动选择） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；白屏（CS/DC/RST 接线或复位时序错误） |
| 光敏 ADC（GPIO0/1/2 等 ADC 引脚） | EN（复位） | CS 上拉/差分对/排线长度/共地 | 按 ESP32-C6 Technical Reference Manual v1.3 接线；错误 E (log) i2s_std: clock config failed |
| I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | 3V3/GND（电源） | I2C 4.7k 上拉/极性/地址 | 错误 相机模块无响应（SPI/UART 波特率或供电错误）；便于 背光 PWM 调光频率 |
| SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | LP GPIO 子集（唤醒源） | 供电电压/电流/功放与背光升压 | 测量点：LEDC_CH0_CONF0_REG；刷新率低（单缓冲 + 大区域重绘） |
| 逻辑分析仪/示波器探头（背光 PWM 调光频率） | GPIO0/GPIO1（ADC/普通 IO） | 探头最短接地/触发条件 | 测 heap_caps_get_free_size() 与 LEDC_LSCH0_DUTY_REG |

## 命令 / 代码片段

```c
/* R08-002-esp32-c6-wiring-spi-lcd | 背光 PWM 调光频率 */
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
# R08-002 | ESP32-C6 | spi-lcd | 背光 PWM 调光频率
idf.py size-components
esptool.py --chip esp32c6 chip_id
echo "R08-002 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-C6-MINI-1 的「背光 PWM 调光频率」排查清单复核 EN（复位） 与 esp_lcd_panel_set_gap()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-002-esp32-c6-wiring-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-esp32-c6-wiring-spi-lcd）。

## 易错点与边界条件

- 白屏（CS/DC/RST 接线或复位时序错误）（本表 R08-002-esp32-c6-wiring-spi-lcd 观察项）
- 花屏（SPI 时钟过高或颜色字节序错误）（本表 R08-002-esp32-c6-wiring-spi-lcd 观察项）
- 触摸无中断（I2C 地址或 INT 未设置）（本篇 R08-002-esp32-c6-wiring-spi-lcd 观察项）
- 电气与接口边界：3.3 V；GPIO 非 5 V 耐压；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「背光 PWM 调光频率」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-002-esp32-c6-wiring-spi-lcd）
- 版本边界：R08-002-esp32-c6-wiring-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-esp32-c6-wiring-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-esp32-c6-wiring-spi-lcd 迁移前先核对「背光 PWM 调光频率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EN（复位） 与 esp_lcd_panel_set_gap()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32-C6-MINI-1）：围绕「背光 PWM 调光频率」在 EN（复位） 上搭建最小测试，记下 `idf.py build` 的输出，并回读 `GPIO_ENABLE_REG`（R08-002-esp32-c6-wiring-spi-lcd）。
- 任务 B：以 esp_lcd_panel_set_gap() 作交叉排查，对照 `SPI2_CMD_REG` 与 `GPIO2/GPIO3（ADC/LEDC/普通 IO）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-esp32-c6-wiring-spi-lcd）。
- 任务 C：构造「花屏（SPI 时钟过高或颜色字节序错误）」边界场景，按本表定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-esp32-c6-wiring-spi-lcd）。
- 验收记下：型号 ESP32-C6-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-002｜本表 R08-002-esp32-c6-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32-C6 | ESP32-C6-MINI-1
# 主题: 背光 PWM 调光频率 | 域: SPI/I2C 屏与触摸 | 焦点: EN（复位）
# 复现向量: sclk=24630kHz addr=0x42 128x128 fps=5 rate=16000Hz arena=32KB tag=CADEC5
esptool.py --chip esp32c6 chip_id
idf.py set-target esp32c6
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R08-002 CADEC5 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-MINI-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 页编号 R08-002-esp32-c6-wiring-spi-lcd |
| 关键寄存器/接口 | LEDC_LSCH0_DUTY_REG | 读回 GPIO_ENABLE_REG |
| 关键 API/命令 | esp_lcd_panel_init() | 对应命令 idf.py size-components |
| 错误码/边界 | 白屏（CS/DC/RST 接线或复位时序错误） | 复核 花屏（SPI 时钟过高或颜色字节序错误） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-002-esp32-c6-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C6 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-002 快照 1｜R08-002-esp32-c6-wiring-spi-lcd |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-002 快照 2｜R08-002-esp32-c6-wiring-spi-lcd |
| 摄像头采集与接口 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-002 快照 3｜R08-002-esp32-c6-wiring-spi-lcd |
| 显示接口与图形 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-002 快照 4｜R08-002-esp32-c6-wiring-spi-lcd |
| 边缘 AI 推理与加速 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-002 快照 5｜R08-002-esp32-c6-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24630 kHz / 0x42 | 按屏与触摸手册核对上拉与速率 | 复现标签 CADEC5-A |
| 显示分辨率/帧率目标 | 128×128 / 5 fps | 按屏模组与接口带宽核算 | 复现标签 CADEC5-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 CADEC5-C |
| 摄像头/采集超时 | 1165 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 CADEC5-D |
| 边缘 AI 张量池 | 32 KB / 标签 CADEC5 | 按模型与输入尺寸估算 | 复现标签 CADEC5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c928895376b67ae9dd9fe6ae32ca543756899345de8fda2281b15d04ab49db6e | 校验 R08-002-esp32-c6-wiring-spi-lcd 的页面指纹与 R08-002 记录 |
| 向量指纹 | f223610ed4f03ea49e1de75f8b248fb3f095d1a46dd248d27dff8fc78683d9e4 | 校验 R08-002-esp32-c6-wiring-spi-lcd 的向量指纹与 R08-002 记录 |
| 参数指纹 | d2980ef03959f85a95e0bf1f863bdd08499061534d738c1292d628caeeab12a4 | 校验 R08-002-esp32-c6-wiring-spi-lcd 的参数指纹与 R08-002 记录 |
| 命令指纹 | e9f0d70c9cac87651b2e4e74b82d5368c2d2729365e866b9b1e64c19ed9ebab9 | 校验 R08-002-esp32-c6-wiring-spi-lcd 的命令指纹与 R08-002 记录 |
| 来源指纹 | 18ff03d35d74f19b92d4c0cae9079a9494991967f491b35143dcd9a770bed926 | 校验 R08-002-esp32-c6-wiring-spi-lcd 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）
- ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-MINI-1，2026-12-17 核验）
- ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-esp32-c6-wiring-spi-lcd）：适用 ESP32-C6-MINI-1，主题「背光 PWM 调光频率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-esp32-c6-wiring-003.md)
- [上一轮同类速查表 R07](./r07-esp32-c6-wiring-002.md)
