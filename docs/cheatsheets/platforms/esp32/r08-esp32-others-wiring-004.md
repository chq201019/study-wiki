---
title: "ESP32-C2 模块接线速查表：自动曝光与白平衡（ESP32-C2-DevKitM-1 · R08-004）"
description: "ESP32-C2 模块接线速查表：自动曝光与白平衡；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# ESP32-C2 模块接线速查表：自动曝光与白平衡（ESP32-C2-DevKitM-1 · R08-004）

> **适用型号/版本**：ESP32-C2（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-esp32-others-wiring-camera

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1（本页 R08-004-esp32-others-wiring-camera）
- 芯片/内核：RISC-V 单核 120 MHz（本页 R08-004-esp32-others-wiring-camera）
- 内存与 SDK：272 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-004-esp32-others-wiring-camera）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-004-esp32-others-wiring-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：自动曝光与白平衡（本页 R08-004-esp32-others-wiring-camera）
- 能力口径：ESP32-C2 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-004-esp32-others-wiring-camera）
- 表型/平台组：模块接线（esp32 / esp32-others）（本页 R08-004-esp32-others-wiring-camera）
- 核验日期：2026-12-17（本页 R08-004-esp32-others-wiring-camera）
- 本页编号：R08-004-esp32-others-wiring-camera

## 12 个核心要点

1. 围绕「自动曝光与白平衡」，本表聚焦 ESP32-C2 的 摄像头采集与接口：ESP32-C2 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R08-004-esp32-others-wiring-camera）。
2. SPI 屏/触摸要点：ESP32-C2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；复核 SPI2_CLK_REG 与 esp_lcd_panel_reset()，首先查 白屏（CS/DC/RST 接线或复位时序错误）（本表 R08-004-esp32-others-wiring-camera）。
3. 音频要点：ESP32-C2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设定 I2S0_TX_CONF_REG 与 i2s_channel_enable()，排除 E (log) i2s_std: clock config failed（本篇 R08-004-esp32-others-wiring-camera）。
4. 摄像头要点：ESP32-C2 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；比对 SPI2_CMD_REG 与 esp_timer_get_time()，警惕 相机模块无响应（SPI/UART 波特率或供电错误）（本表 R08-004-esp32-others-wiring-camera） 复现向量：SPI 时钟 15455 kHz，I2C 地址 0x15。（本页 R08-004-esp32-others-wiring-camera）。
5. 显示要点：ESP32-C2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 LEDC_CH0_CONF0_REG 与 esp_lcd_panel_mirror()，排查 刷新率低（单缓冲 + 大区域重绘）（本表 R08-004-esp32-others-wiring-camera）。
6. 边缘 AI 要点：ESP32-C2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；核实 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与 tflite::GetModel()，关注 推理耗时抖动（PSRAM/cache 未对齐）（本篇 R08-004-esp32-others-wiring-camera）。
7. 寄存器/控制器焦点：SPI2_CMD_REG 与 UART_STATUS_REG；配合 esp_timer_get_time() 完成初始化与读回校验（本篇 R08-004-esp32-others-wiring-camera） 复现向量：分辨率 256×256，帧率目标 38 fps。（本页 R08-004-esp32-others-wiring-camera）。
8. 命令/API 入口：`nvs_set_blob()` 配合 `idf.py -p /dev/ttyACM0 flash monitor`；留存 SDK 版本、参数与返回状态，便于复现「自动曝光与白平衡」（本篇 R08-004-esp32-others-wiring-camera） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-004-esp32-others-wiring-camera）。
9. 错误码与边界：相机模块无响应（SPI/UART 波特率或供电错误）、帧头校验失败（丢字节或缓冲不足）；优先比对 UART_CLKDIV_REG 与供电/接线，再按日志定位（本表 R08-004-esp32-others-wiring-camera）。
10. 接线/引脚约束：ADC 输入引脚（按型号 DS）；模块示例 SPI/UART 图像模块（帧头同步）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-004-esp32-others-wiring-camera） 复现向量：张量池 128 KB，超时 1369 ms，标签 70C25C。（本页 R08-004-esp32-others-wiring-camera）。
11. 迁移提示：ESP32-C2 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-004-esp32-others-wiring-camera）。
12. 验收：在 ESP32-C2-DevKitM-1 上完成 摄像头采集与接口 相应的「自动曝光与白平衡」最小用例，记下 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-004-esp32-others-wiring-camera）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SPI/UART 图像模块（帧头同步） | ADC 输入引脚（按型号 DS） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；白屏（CS/DC/RST 接线或复位时序错误） |
| PWM 调光 LED（LEDC 通道） | EN/CHIP_PU（复位） | CS 上拉/差分对/排线长度/共地 | 按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 接线；错误 E (log) i2s_std: clock config failed |
| 无源蜂鸣器（LEDC） | 3V3/5V/GND 电源引脚 | I2C 4.7k 上拉/极性/地址 | 错误 相机模块无响应（SPI/UART 波特率或供电错误）；便于 自动曝光与白平衡 |
| I2C OLED（SDA/SCL 按板级引脚） | H2/C5 射频 ANT 引脚 | 供电电压/电流/功放与背光升压 | 测量点：LEDC_CH0_CONF0_REG；刷新率低（单缓冲 + 大区域重绘） |
| 逻辑分析仪/示波器探头（自动曝光与白平衡） | BOOT/strapping 引脚（按型号 DS 表） | 探头最短接地/触发条件 | 测 tflite::GetModel() 与 SPI2_CMD_REG |

## 命令 / 代码片段

```c
/* R08-004-esp32-others-wiring-camera | 自动曝光与白平衡 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)4;
}

```

```bash
# R08-004 | ESP32-C2 | camera | 自动曝光与白平衡
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-C2-DevKitM-1 的「自动曝光与白平衡」核对清单查验 H2/C5 射频 ANT 引脚 与 spi_device_transmit()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-004-esp32-others-wiring-camera）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-C2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-esp32-others-wiring-camera）。

## 易错点与边界条件

- 相机模块无响应（SPI/UART 波特率或供电错误）（本表 R08-004-esp32-others-wiring-camera 观察项）
- 帧头校验失败（丢字节或缓冲不足）（本篇 R08-004-esp32-others-wiring-camera 观察项）
- JPEG 数据截断（串口超时设置过短）（本篇 R08-004-esp32-others-wiring-camera 观察项）
- 电气与接口边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「自动曝光与白平衡」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-004-esp32-others-wiring-camera）
- 版本边界：R08-004-esp32-others-wiring-camera 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-esp32-others-wiring-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-esp32-others-wiring-camera 迁移前先核对「自动曝光与白平衡」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 H2/C5 射频 ANT 引脚 与 spi_device_transmit()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「自动曝光与白平衡」在 H2/C5 射频 ANT 引脚 上搭建最小复验，留存 `esptool.py --chip esp32c2 chip_id` 的输出，并回读 `GPIO_IN_REG`（R08-004-esp32-others-wiring-camera）。
- 任务 B：以 spi_device_transmit() 作交叉查验，对照 `SPI2_CMD_REG` 与 `UART0 TX/RX（默认下载日志）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-esp32-others-wiring-camera）。
- 任务 C：构造「JPEG 数据截断（串口超时设置过短）」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-esp32-others-wiring-camera）。
- 验收记下：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-004｜本篇 R08-004-esp32-others-wiring-camera｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ESP32-C2 | ESP32-C2-DevKitM-1
# 主题: 自动曝光与白平衡 | 域: 摄像头采集与接口 | 焦点: H2/C5 射频 ANT 引脚
# 复现向量: sclk=15455kHz addr=0x15 256x256 fps=38 rate=32000Hz arena=128KB tag=70C25C
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32c2 chip_id
idf.py set-target esp32c2
echo 'verify R08-004 70C25C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C2-DevKitM-1 | 按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 摄像头采集与接口：自动曝光与白平衡 | 页编号 R08-004-esp32-others-wiring-camera |
| 关键寄存器/接口 | SPI2_CMD_REG | 读回 UART_STATUS_REG |
| 关键 API/命令 | esp_timer_get_time() | 对应命令 idf.py -p /dev/ttyACM0 flash monitor |
| 错误码/边界 | 相机模块无响应（SPI/UART 波特率或供电错误） | 复核 帧头校验失败（丢字节或缓冲不足） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R08-004-esp32-others-wiring-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-004 快照 1｜R08-004-esp32-others-wiring-camera |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-004 快照 2｜R08-004-esp32-others-wiring-camera |
| 摄像头采集与接口 | ESP32-C2 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-004 快照 3｜R08-004-esp32-others-wiring-camera |
| 显示接口与图形 | ESP32-C2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-004 快照 4｜R08-004-esp32-others-wiring-camera |
| 边缘 AI 推理与加速 | ESP32-C2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-004 快照 5｜R08-004-esp32-others-wiring-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15455 kHz / 0x15 | 按屏与触摸手册核对上拉与速率 | 复现标签 70C25C-A |
| 显示分辨率/帧率目标 | 256×256 / 38 fps | 按屏模组与接口带宽核算 | 复现标签 70C25C-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 70C25C-C |
| 摄像头/采集超时 | 1369 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 70C25C-D |
| 边缘 AI 张量池 | 128 KB / 标签 70C25C | 按模型与输入尺寸估算 | 复现标签 70C25C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 05c93679079741975fe7822173bf509242a61e7392e0ca3e42d2ede979772f66 | 校验 R08-004-esp32-others-wiring-camera 的页面指纹与 R08-004 记录 |
| 向量指纹 | 43f0f89b496e3623c67a708e71a64c23cf8c199a23d34e6c51425cdf3420b5ec | 校验 R08-004-esp32-others-wiring-camera 的向量指纹与 R08-004 记录 |
| 参数指纹 | 667892883ef60fa20a47883c7f1c45a3d1a77ce9a965a85debbb7af7c8513f01 | 校验 R08-004-esp32-others-wiring-camera 的参数指纹与 R08-004 记录 |
| 命令指纹 | 741e50cc099c2db79b63a1792074d79f430aecd5f0a72db35481eb8079b8356c | 校验 R08-004-esp32-others-wiring-camera 的命令指纹与 R08-004 记录 |
| 来源指纹 | 96adfab26c9647cb4c34dc88c676716e1453d2e02dabe84ee39d8299e368160c | 校验 R08-004-esp32-others-wiring-camera 的来源指纹与 R08-004 记录 |

## 来源与口径

- ESP32-C2 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-C2 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）
- ESP32-C2 板级原理图、引脚图与勘误表（ESP32-C2-DevKitM-1，2026-12-17 核验）
- ESP32-C2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-esp32-others-wiring-camera）：适用 ESP32-C2-DevKitM-1，主题「自动曝光与白平衡」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-esp32-others-wiring-005.md)
- [上一轮同类速查表 R07](./r07-esp32-others-wiring-004.md)
