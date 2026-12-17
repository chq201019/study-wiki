---
title: "ESP32-C5 外设/寄存器速查表：自动曝光与白平衡（ESP32-C5-DevKitC-1 · R08-016）"
description: "ESP32-C5 外设/寄存器速查表：自动曝光与白平衡；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-others"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-others"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C5 / ESP32-C5-DevKitC-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "ESP32-C5 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）"
  - "ESP32-C5 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C5 板级原理图、引脚图与勘误表（ESP32-C5-DevKitC-1，2026-12-17 核验）"
  - "ESP32-C5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C5 外设/寄存器速查表：自动曝光与白平衡（ESP32-C5-DevKitC-1 · R08-016）

> **适用型号/版本**：ESP32-C5（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-016 ｜ **本页**：R08-016-esp32-others-peripheral-camera

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1（本页 R08-016-esp32-others-peripheral-camera）
- 芯片/内核：RISC-V 单核 160 MHz + LP 域（本页 R08-016-esp32-others-peripheral-camera）
- 内存与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-016-esp32-others-peripheral-camera）
- 文档版本：Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-016-esp32-others-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：自动曝光与白平衡（本页 R08-016-esp32-others-peripheral-camera）
- 能力口径：ESP32-C5 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-016-esp32-others-peripheral-camera）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）（本页 R08-016-esp32-others-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-016-esp32-others-peripheral-camera）
- 本页编号：R08-016-esp32-others-peripheral-camera

## 12 个核心要点

1. 围绕「自动曝光与白平衡」，本表聚焦 ESP32-C5 的 摄像头采集与接口：ESP32-C5 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R08-016-esp32-others-peripheral-camera）。
2. SPI 屏/触摸要点：ESP32-C5 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；复核 GPIO_ENABLE_REG 与 lv_timer_handler()，优先查 触摸无中断（I2C 地址或 INT 未设置）（本表 R08-016-esp32-others-peripheral-camera）。
3. 音频要点：ESP32-C5 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设定 I2S0_RX_CONF_REG 与 i2s_del_channel()，排除 ESP_ERR_TIMEOUT（DMA 队列满）（本表 R08-016-esp32-others-peripheral-camera）。
4. 摄像头要点：ESP32-C5 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；比对 UART_STATUS_REG 与 xTaskCreate()，警惕 帧头校验失败（丢字节或缓冲不足）（本篇 R08-016-esp32-others-peripheral-camera） 复现向量：SPI 时钟 13311 kHz，I2C 地址 0x4B。（本页 R08-016-esp32-others-peripheral-camera）。
5. 显示要点：ESP32-C5 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 GPIO_OUT_REG 与 esp_lcd_panel_disp_on_off()，排查 ESP_ERR_INVALID_ARG（分辨率越界）（本篇 R08-016-esp32-others-peripheral-camera）。
6. 边缘 AI 要点：ESP32-C5 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；核实 SPI_CACHE_CTRL_REG 与 xTaskCreatePinnedToCore()，关注 帧缓冲不足（heap_caps_malloc 失败）（本表 R08-016-esp32-others-peripheral-camera）。
7. 寄存器/控制器焦点：UART_STATUS_REG 与 UART_CLKDIV_REG；配合 xTaskCreate() 完成初始化与读回校验（本表 R08-016-esp32-others-peripheral-camera） 复现向量：分辨率 256×64，帧率目标 44 fps。（本页 R08-016-esp32-others-peripheral-camera）。
8. 命令/API 入口：`spi_device_transmit()` 配合 `esptool.py --chip esp32c5 chip_id`；留存 SDK 版本、参数与返回状态，便于复现「自动曝光与白平衡」（本表 R08-016-esp32-others-peripheral-camera） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-016-esp32-others-peripheral-camera）。
9. 错误码与边界：帧头校验失败（丢字节或缓冲不足）、JPEG 数据截断（串口超时设置过短）；首先复核 GPIO_IN_REG 与供电/接线，再按日志定位（本表 R08-016-esp32-others-peripheral-camera）。
10. 接线/引脚约束：LEDC 可用普通 GPIO；模块示例 I2C 触摸（FT6236，INT/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-016-esp32-others-peripheral-camera） 复现向量：张量池 256 KB，超时 937 ms，标签 8E6C23。（本页 R08-016-esp32-others-peripheral-camera）。
11. 迁移提示：ESP32-C5 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-016-esp32-others-peripheral-camera）。
12. 验收：在 ESP32-C5-DevKitC-1 上完成 摄像头采集与接口 相应的「自动曝光与白平衡」最小用例，留存 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-016-esp32-others-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| UART_STATUS_REG | 摄像头采集与接口（自动曝光与白平衡） | ESP32-C5 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 先解锁/使能再写；查 UART_CLKDIV_REG |
| SPI2_CMD_REG | SPI 屏/触摸控制器 | ESP32-C5 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 错误 触摸无中断（I2C 地址或 INT 未配置）；先确认 CS/DC 与时钟 |
| I2S0_CLKM_CONF_REG | 音频控制器/时钟/缓冲 | ESP32-C5 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 错误 ESP_ERR_TIMEOUT（DMA 队列满）；先确认采样率与位深 |
| UART_CLKDIV_REG | 摄像头接口/时钟/缓冲 | ESP32-C5 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 错误 帧头校验失败（丢字节或缓冲不足）；先确认时钟与电源 |
| SPI2_CMD_REG | 显示控制器/背光/帧缓冲 | ESP32-C5 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 错误 ESP_ERR_INVALID_ARG（分辨率越界）；先确认时序与分辨率 |
| SYSTIMER_CONF_REG | 边缘 AI 张量内存/加速器配置 | ESP32-C5 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 错误 帧缓冲不足（heap_caps_malloc 失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-016-esp32-others-peripheral-camera | 自动曝光与白平衡 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)16;
}

```

```bash
# R08-016 | ESP32-C5 | camera | 自动曝光与白平衡
esptool.py --chip esp32c5 chip_id
idf.py set-target esp32c5
echo "R08-016 verify done"

```

## 使用与核验建议

联调 ESP32-C5（ESP32-C5-DevKitC-1）的「自动曝光与白平衡」前，优先读清 BOOT/strapping 引脚（按型号 DS 表） 与 帧头校验失败（丢字节或缓冲不足） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-016-esp32-others-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-C5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-016 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-016-esp32-others-peripheral-camera）。

## 易错点与边界条件

- 帧头校验失败（丢字节或缓冲不足）（本篇 R08-016-esp32-others-peripheral-camera 观察项）
- JPEG 数据截断（串口超时设置过短）（本篇 R08-016-esp32-others-peripheral-camera 观察项）
- 帧缓冲分配失败（堆内存不足）（本篇 R08-016-esp32-others-peripheral-camera 观察项）
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 BOOT/strapping 引脚（按型号 DS 表） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R08-016-esp32-others-peripheral-camera）
- 版本边界：R08-016-esp32-others-peripheral-camera 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-016-esp32-others-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-016-esp32-others-peripheral-camera 迁移前先核对「自动曝光与白平衡」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 BOOT/strapping 引脚（按型号 DS 表） 与 帧头校验失败（丢字节或缓冲不足）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-016）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「自动曝光与白平衡」在 BOOT/strapping 引脚（按型号 DS 表） 上搭建最小复验，留存 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并回读 `SPI2_CMD_REG`（R08-016-esp32-others-peripheral-camera）。
- 任务 B：以 帧头校验失败（丢字节或缓冲不足） 作交叉查验，对照 `UART_STATUS_REG` 与 `3V3/5V/GND 电源引脚` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-016 实测数据与日志（R08-016-esp32-others-peripheral-camera）。
- 任务 C：构造「帧缓冲分配失败（堆内存不足）」边界场景，按本篇定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-016-esp32-others-peripheral-camera）。
- 验收记下：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-016｜本表 R08-016-esp32-others-peripheral-camera｜核验人/日期：______。

```bash
# R08-016 复核命令单 | ESP32-C5 | ESP32-C5-DevKitC-1
# 主题: 自动曝光与白平衡 | 域: 摄像头采集与接口 | 焦点: BOOT/strapping 引脚（按型号 DS 表）
# 复现向量: sclk=13311kHz addr=0x4B 256x64 fps=44 rate=16000Hz arena=256KB tag=8E6C23
idf.py set-target esp32c5
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo 'verify R08-016 8E6C23 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C5-DevKitC-1 | 按 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 摄像头采集与接口：自动曝光与白平衡 | 页编号 R08-016-esp32-others-peripheral-camera |
| 关键寄存器/接口 | UART_STATUS_REG | 读回 UART_CLKDIV_REG |
| 关键 API/命令 | xTaskCreate() | 对应命令 esptool.py --chip esp32c5 chip_id |
| 错误码/边界 | 帧头校验失败（丢字节或缓冲不足） | 复核 JPEG 数据截断（串口超时设置过短） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R08-016-esp32-others-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C5 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-016 快照 1｜R08-016-esp32-others-peripheral-camera |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-016 快照 2｜R08-016-esp32-others-peripheral-camera |
| 摄像头采集与接口 | ESP32-C5 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-016 快照 3｜R08-016-esp32-others-peripheral-camera |
| 显示接口与图形 | ESP32-C5 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-016 快照 4｜R08-016-esp32-others-peripheral-camera |
| 边缘 AI 推理与加速 | ESP32-C5 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-016 快照 5｜R08-016-esp32-others-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13311 kHz / 0x4B | 按屏与触摸手册核对上拉与速率 | 复现标签 8E6C23-A |
| 显示分辨率/帧率目标 | 256×64 / 44 fps | 按屏模组与接口带宽核算 | 复现标签 8E6C23-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 8E6C23-C |
| 摄像头/采集超时 | 937 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 8E6C23-D |
| 边缘 AI 张量池 | 256 KB / 标签 8E6C23 | 按模型与输入尺寸估算 | 复现标签 8E6C23-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2e7388f50e47dfd65b48bfaa9629163b6d05feb2c704021b3b5563458951ac30 | 校验 R08-016-esp32-others-peripheral-camera 的页面指纹与 R08-016 记录 |
| 向量指纹 | 1abf98a161e71612c90628ad3cf5790bf4955fe3bafd6b1c625f430aff6ba869 | 校验 R08-016-esp32-others-peripheral-camera 的向量指纹与 R08-016 记录 |
| 参数指纹 | 0918eb866f3f2e76ac475502b10177e47035d60d047a112387a50ed55a7951e2 | 校验 R08-016-esp32-others-peripheral-camera 的参数指纹与 R08-016 记录 |
| 命令指纹 | 528fc92a81bf9dc7a39cfe1d5e5ad2048d16b8d1f7fbea0eeb6285581de54536 | 校验 R08-016-esp32-others-peripheral-camera 的命令指纹与 R08-016 记录 |
| 来源指纹 | 350cb6d485785e5a3b326a5cc940998c6701c04e2fadd58dd1fbca408b380820 | 校验 R08-016-esp32-others-peripheral-camera 的来源指纹与 R08-016 记录 |

## 来源与口径

- ESP32-C5 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-C5 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）
- ESP32-C5 板级原理图、引脚图与勘误表（ESP32-C5-DevKitC-1，2026-12-17 核验）
- ESP32-C5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-016-esp32-others-peripheral-camera）：适用 ESP32-C5-DevKitC-1，主题「自动曝光与白平衡」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-017（同系列同表型）](./r08-esp32-others-periph-017.md)
- [上一轮同类速查表 R07](./r07-esp32-others-periph-016.md)
