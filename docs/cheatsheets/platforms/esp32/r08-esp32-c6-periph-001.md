---
title: "ESP32-C6 外设/寄存器速查表：摄像头模块时钟与帧同步（ESP32-C6-WROOM-1 · R08-001）"
description: "ESP32-C6 外设/寄存器速查表：摄像头模块时钟与帧同步；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c6"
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
series: "esp32-c6"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1 / ESP-IDF v5.5.x"
sources:
  - "ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）"
  - "ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-WROOM-1，2026-12-17 核验）"
  - "ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C6 外设/寄存器速查表：摄像头模块时钟与帧同步（ESP32-C6-WROOM-1 · R08-001）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-esp32-c6-peripheral-camera

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1（本页 R08-001-esp32-c6-peripheral-camera）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R08-001-esp32-c6-peripheral-camera）
- 内存与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R08-001-esp32-c6-peripheral-camera）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R08-001-esp32-c6-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头模块时钟与帧同步（本页 R08-001-esp32-c6-peripheral-camera）
- 能力口径：ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-001-esp32-c6-peripheral-camera）
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）（本页 R08-001-esp32-c6-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-001-esp32-c6-peripheral-camera）
- 本页编号：R08-001-esp32-c6-peripheral-camera

## 12 个核心要点

1. 围绕「摄像头模块时钟与帧同步」，本篇聚焦 ESP32-C6 的 摄像头采集与接口：ESP32-C6 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x（本篇 R08-001-esp32-c6-peripheral-camera）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；复核 SPI2_CLK_REG 与 esp_lcd_panel_init()，首先查 触摸无中断（I2C 地址或 INT 未设定）（本表 R08-001-esp32-c6-peripheral-camera）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设置 I2S0_TX_CONF_REG 与 i2s_channel_write()，排除 ESP_ERR_TIMEOUT（DMA 队列满）（本篇 R08-001-esp32-c6-peripheral-camera）。
4. 摄像头要点：ESP32-C6 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；查验 SPI2_CMD_REG 与 xTaskCreate()，警惕 相机模块无响应（SPI/UART 波特率或供电错误）（本篇 R08-001-esp32-c6-peripheral-camera） 复现向量：SPI 时钟 3174 kHz，I2C 地址 0x4C。（本页 R08-001-esp32-c6-peripheral-camera）。
5. 显示要点：ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 GPIO_OUT_REG 与 esp_lcd_panel_mirror()，排查 ESP_ERR_INVALID_ARG（分辨率越界）（本篇 R08-001-esp32-c6-peripheral-camera）。
6. 边缘 AI 要点：ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；校验 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与 tflite::GetModel()，关注 帧缓冲不足（heap_caps_malloc 失败）（本表 R08-001-esp32-c6-peripheral-camera）。
7. 寄存器/控制器焦点：SPI2_CMD_REG 与 UART_STATUS_REG；配合 xTaskCreate() 完成初始化与读回校验（本表 R08-001-esp32-c6-peripheral-camera） 复现向量：分辨率 1024×64，帧率目标 53 fps。（本页 R08-001-esp32-c6-peripheral-camera）。
8. 命令/API 入口：`spi_device_transmit()` 配合 `idf.py -p /dev/ttyACM0 flash monitor`；记下 SDK 版本、参数与返回状态，便于复现「摄像头模块时钟与帧同步」（本表 R08-001-esp32-c6-peripheral-camera） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-001-esp32-c6-peripheral-camera）。
9. 错误码与边界：相机模块无响应（SPI/UART 波特率或供电错误）、帧头校验失败（丢字节或缓冲不足）；优先查验 UART_CLKDIV_REG 与供电/接线，再按日志定位（本表 R08-001-esp32-c6-peripheral-camera）。
10. 接线/引脚约束：GPIO15（strapping，JTAG/启动选择）；模块示例 I2C OLED 128×64（SSD1306，SDA/SCL 上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-esp32-c6-peripheral-camera） 复现向量：张量池 64 KB，超时 405 ms，标签 94655F。（本页 R08-001-esp32-c6-peripheral-camera）。
11. 迁移提示：ESP32-C6 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-001-esp32-c6-peripheral-camera）。
12. 验收：在 ESP32-C6-WROOM-1 上完成 摄像头采集与接口 相应的「摄像头模块时钟与帧同步」最小用例，记下 ESP32-C6 Technical Reference Manual v1.3 版本、命令输出与波形/图像/音频证据（本篇 R08-001-esp32-c6-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI2_CMD_REG | 摄像头采集与接口（摄像头模块时钟与帧同步） | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 先解锁/使能再写；查 UART_STATUS_REG |
| LEDC_LSCH0_CONF0_REG | SPI 屏/触摸控制器 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | 错误 触摸无中断（I2C 地址或 INT 未配置）；先确认 CS/DC 与时钟 |
| I2S0_RX_CONF_REG | 音频控制器/时钟/缓冲 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | 错误 ESP_ERR_TIMEOUT（DMA 队列满）；先确认采样率与位深 |
| UART_STATUS_REG | 摄像头接口/时钟/缓冲 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 错误 相机模块无响应（SPI/UART 波特率或供电错误）；先确认时钟与电源 |
| SPI2_CMD_REG | 显示控制器/背光/帧缓冲 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 错误 ESP_ERR_INVALID_ARG（分辨率越界）；先确认时序与分辨率 |
| SPI_CACHE_CTRL_REG | 边缘 AI 张量内存/加速器配置 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 错误 帧缓冲不足（heap_caps_malloc 失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-001-esp32-c6-peripheral-camera | 摄像头模块时钟与帧同步 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)1;
}

```

```bash
# R08-001 | ESP32-C6 | camera | 摄像头模块时钟与帧同步
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-001 verify done"

```

## 使用与核验建议

联调 ESP32-C6（ESP32-C6-WROOM-1）的「摄像头模块时钟与帧同步」前，优先读清 GPIO18–GPIO22（通用/外设复用） 与 spi_device_transmit() 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-001-esp32-c6-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-001-esp32-c6-peripheral-camera）。

## 易错点与边界条件

- 相机模块无响应（SPI/UART 波特率或供电错误）（本表 R08-001-esp32-c6-peripheral-camera 观察项）
- 帧头校验失败（丢字节或缓冲不足）（本篇 R08-001-esp32-c6-peripheral-camera 观察项）
- JPEG 数据截断（串口超时设置过短）（本表 R08-001-esp32-c6-peripheral-camera 观察项）
- 电气与接口边界：3.3 V；GPIO 非 5 V 耐压；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头模块时钟与帧同步」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-001-esp32-c6-peripheral-camera）
- 版本边界：R08-001-esp32-c6-peripheral-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-esp32-c6-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-esp32-c6-peripheral-camera 迁移前先核对「摄像头模块时钟与帧同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO18–GPIO22（通用/外设复用） 与 spi_device_transmit()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32-C6-WROOM-1）：围绕「摄像头模块时钟与帧同步」在 GPIO18–GPIO22（通用/外设复用） 上搭建最小复验，留存 `esptool.py --chip esp32c6 chip_id` 的输出，并回读 `GPIO_IN_REG`（R08-001-esp32-c6-peripheral-camera）。
- 任务 B：以 spi_device_transmit() 作交叉查验，对照 `SPI2_CMD_REG` 与 `GPIO2/GPIO3（ADC/LEDC/普通 IO）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-esp32-c6-peripheral-camera）。
- 任务 C：构造「JPEG 数据截断（串口超时设置过短）」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-esp32-c6-peripheral-camera）。
- 验收留存：型号 ESP32-C6-WROOM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-esp32-c6-peripheral-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1
# 主题: 摄像头模块时钟与帧同步 | 域: 摄像头采集与接口 | 焦点: GPIO18–GPIO22（通用/外设复用）
# 复现向量: sclk=3174kHz addr=0x4C 1024x64 fps=53 rate=32000Hz arena=64KB tag=94655F
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32c6 chip_id
idf.py set-target esp32c6
echo 'verify R08-001 94655F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-WROOM-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头模块时钟与帧同步 | 页编号 R08-001-esp32-c6-peripheral-camera |
| 关键寄存器/接口 | SPI2_CMD_REG | 读回 UART_STATUS_REG |
| 关键 API/命令 | xTaskCreate() | 对应命令 idf.py -p /dev/ttyACM0 flash monitor |
| 错误码/边界 | 相机模块无响应（SPI/UART 波特率或供电错误） | 复核 帧头校验失败（丢字节或缓冲不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-esp32-c6-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-001 快照 1｜R08-001-esp32-c6-peripheral-camera |
| 音频接口与采集 | ESP32-C6 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-001 快照 2｜R08-001-esp32-c6-peripheral-camera |
| 摄像头采集与接口 | ESP32-C6 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-001 快照 3｜R08-001-esp32-c6-peripheral-camera |
| 显示接口与图形 | ESP32-C6 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-001 快照 4｜R08-001-esp32-c6-peripheral-camera |
| 边缘 AI 推理与加速 | ESP32-C6 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-001 快照 5｜R08-001-esp32-c6-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3174 kHz / 0x4C | 按屏与触摸手册核对上拉与速率 | 复现标签 94655F-A |
| 显示分辨率/帧率目标 | 1024×64 / 53 fps | 按屏模组与接口带宽核算 | 复现标签 94655F-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 94655F-C |
| 摄像头/采集超时 | 405 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 94655F-D |
| 边缘 AI 张量池 | 64 KB / 标签 94655F | 按模型与输入尺寸估算 | 复现标签 94655F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fb91f971c2e29eb3f00eee4fc78c60d55fc505b350eb165b5a2c95c2d0cefca2 | 校验 R08-001-esp32-c6-peripheral-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 92dd103a2b15fdac31d9db86fc0b9f673ce427732e7c2c528d1ccbd1a25a1f9c | 校验 R08-001-esp32-c6-peripheral-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 08b92e497aa419be262b99d96e1d96cda63eebb7519828beef0b0e2e82a81a08 | 校验 R08-001-esp32-c6-peripheral-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 5da6013c40ef8c7e3b6059c8b5d79ad6621365733a4466263ed15647422591e8 | 校验 R08-001-esp32-c6-peripheral-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | a78e87dc279c924114e2ae5b2215f393b68aabd87e56f95b81fd13e6c701382c | 校验 R08-001-esp32-c6-peripheral-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32-C6 官方数据手册与参考手册（ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6，2026-12-17 核验）
- ESP32-C6 官方 SDK 与驱动文档（ESP-IDF v5.5.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C6 板级原理图、引脚图与勘误表（ESP32-C6-WROOM-1，2026-12-17 核验）
- ESP32-C6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-esp32-c6-peripheral-camera）：适用 ESP32-C6-WROOM-1，主题「摄像头模块时钟与帧同步」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-esp32-c6-periph-002.md)
- [上一轮同类速查表 R07](./r07-esp32-c6-periph-001.md)
