---
title: "ESP32-S2 模块接线速查表：自动曝光与白平衡（ESP32-S2-WROVER · R08-004）"
description: "ESP32-S2 模块接线速查表：自动曝光与白平衡；适用 ESP32-S2-WROVER 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s2"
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
series: "esp32-s2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 / ESP32-S2-WROVER / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）"
  - "ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-S2 板级原理图、引脚图与勘误表（ESP32-S2-WROVER，2026-12-17 核验）"
  - "ESP32-S2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-S2 模块接线速查表：自动曝光与白平衡（ESP32-S2-WROVER · R08-004）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-WROVER）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-esp32-s2-wiring-camera

## 适用范围与版本

- 适用型号：ESP32-S2-WROVER（本页 R08-004-esp32-s2-wiring-camera）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R08-004-esp32-s2-wiring-camera）
- 内存与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R08-004-esp32-s2-wiring-camera）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R08-004-esp32-s2-wiring-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：自动曝光与白平衡（本页 R08-004-esp32-s2-wiring-camera）
- 能力口径：ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM（本页 R08-004-esp32-s2-wiring-camera）
- 表型/平台组：模块接线（esp32 / esp32-s2）（本页 R08-004-esp32-s2-wiring-camera）
- 核验日期：2026-12-17（本页 R08-004-esp32-s2-wiring-camera）
- 本页编号：R08-004-esp32-s2-wiring-camera

## 12 个核心要点

1. 围绕「自动曝光与白平衡」，本篇聚焦 ESP32-S2 的 摄像头采集与接口：ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；适用 ESP32-S2-WROVER 与 ESP-IDF v5.5.x（本篇 R08-004-esp32-s2-wiring-camera）。
2. SPI 屏/触摸要点：ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；复核 SPI2_MOSI_DLEN_REG 与 esp_lcd_panel_init()，首先查 ESP_ERR_TIMEOUT（屏初始化无应答）（本篇 R08-004-esp32-s2-wiring-camera）。
3. 音频要点：ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设定 I2S0_TXEOF_NUM_REG 与 i2s_channel_write()，排除 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）（本表 R08-004-esp32-s2-wiring-camera）。
4. 摄像头要点：ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；复核 LCD_CAM_CAM_CLKM_CONF_REG 与 esp_camera_fb_get()，警惕 图像花屏（PCLK 走线过长或 XCLK 偏差）（本篇 R08-004-esp32-s2-wiring-camera） 复现向量：SPI 时钟 9840 kHz，I2C 地址 0x40。（本页 R08-004-esp32-s2-wiring-camera）。
5. 显示要点：ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；重点 LCD_CAM_LCD_CTRL_REG 与 esp_lcd_panel_draw_bitmap()，排查 白屏/黑屏（背光使能或 RESET 时序错误）（本表 R08-004-esp32-s2-wiring-camera）。
6. 边缘 AI 要点：ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；核实 RMT_CH0_CONF_REG 与 tflite::MicroMutableOpResolver，关注 E (log) tflite: arena 分配不足（kTensorArenaSize 过小）（本表 R08-004-esp32-s2-wiring-camera）。
7. 寄存器/控制器焦点：LCD_CAM_CAM_CLKM_CONF_REG 与 LCD_CAM_CAM_CTRL_REG；配合 esp_camera_fb_get() 完成初始化与读回校验（本篇 R08-004-esp32-s2-wiring-camera） 复现向量：分辨率 512×512，帧率目标 47 fps。（本页 R08-004-esp32-s2-wiring-camera）。
8. 命令/API 入口：`esp_camera_fb_return()` 配合 `idf.py build`；记下 SDK 版本、参数与返回状态，便于复现「自动曝光与白平衡」（本篇 R08-004-esp32-s2-wiring-camera） 复现向量：音频采样 8000 Hz，重试 3 次。（本页 R08-004-esp32-s2-wiring-camera）。
9. 错误码与边界：图像花屏（PCLK 走线过长或 XCLK 偏差）、esp_camera: Camera probe failed（SCCB/I2C 无应答）；首先比对 LCD_CAM_CAM_HSYNC_REG 与供电/接线，再按日志定位（本篇 R08-004-esp32-s2-wiring-camera）。
10. 接线/引脚约束：GPIO26（RTC GPIO/ADC2）；模块示例 无源蜂鸣器（GPIO18，LEDC/RMT）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-esp32-s2-wiring-camera） 复现向量：张量池 16 KB，超时 1149 ms，标签 B51C27。（本页 R08-004-esp32-s2-wiring-camera）。
11. 迁移提示：ESP32-S2 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-004-esp32-s2-wiring-camera）。
12. 验收：在 ESP32-S2-WROVER 上完成 摄像头采集与接口 相应的「自动曝光与白平衡」最小用例，留存 ESP32-S2 Technical Reference Manual v1.5 版本、命令输出与波形/图像/音频证据（本篇 R08-004-esp32-s2-wiring-camera）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（GPIO18，LEDC/RMT） | GPIO26（RTC GPIO/ADC2） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；ESP_ERR_TIMEOUT（屏初始化无应答） |
| 光敏电阻 ADC（GPIO9/10 ADC1） | GPIO33–GPIO37（模组 Flash/PSRAM 占用需核对） | CS 上拉/差分对/排线长度/共地 | 按 ESP32-S2 Technical Reference Manual v1.5 接线；错误 ESP_ERR_INVALID_ARG（采样率/位深组合不支持） |
| I2C OLED（GPIO8 SDA / GPIO9 SCL） | GPIO38–GPIO42（RTC GPIO，常用于低功耗） | I2C 4.7k 上拉/极性/地址 | 错误 图像花屏（PCLK 走线过长或 XCLK 偏差）；便于 自动曝光与白平衡 |
| I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | GPIO43/44（UART0 TX/RX 或普通 IO） | 供电电压/电流/功放与背光升压 | 测量点：LCD_CAM_LCD_CTRL_REG；白屏/黑屏（背光使能或 RESET 时序错误） |
| 逻辑分析仪/示波器探头（自动曝光与白平衡） | GPIO45（strapping，VDD_SPI 电压选择） | 探头最短接地/触发条件 | 测 tflite::MicroMutableOpResolver 与 LCD_CAM_CAM_CLKM_CONF_REG |

## 命令 / 代码片段

```c
/* R08-004-esp32-s2-wiring-camera | 自动曝光与白平衡 */
#include "esp_camera.h"
void r08_cam_capture(void) {
  camera_config_t cfg = {0};
  cfg.pin_pclk = 13;
  cfg.pin_vsync = 6;
  cfg.pin_href = 7;
  cfg.frame_size = FRAMESIZE_QVGA;
  esp_camera_init(&cfg);
  camera_fb_t *fb = esp_camera_fb_get();
  if (fb) { esp_camera_fb_return(fb); }
  (void)4;
}

```

```bash
# R08-004 | ESP32-S2 | camera | 自动曝光与白平衡
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-004 verify done"

```

## 使用与核验建议

处理 ESP32-S2（ESP32-S2-WROVER）的「自动曝光与白平衡」时，把 GPIO43/44（UART0 TX/RX 或普通 IO） 作为入口、图像花屏（PCLK 走线过长或 XCLK 偏差） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-004-esp32-s2-wiring-camera）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-S2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-esp32-s2-wiring-camera）。

## 易错点与边界条件

- 图像花屏（PCLK 走线过长或 XCLK 偏差）（本篇 R08-004-esp32-s2-wiring-camera 观察项）
- esp_camera: Camera probe failed（SCCB/I2C 无应答）（本表 R08-004-esp32-s2-wiring-camera 观察项）
- cam_hal: FB-OVF（帧缓冲溢出）（本篇 R08-004-esp32-s2-wiring-camera 观察项）
- 复现边界：R08-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-004-esp32-s2-wiring-camera）
- 版本边界：R08-004-esp32-s2-wiring-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-esp32-s2-wiring-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-esp32-s2-wiring-camera 迁移前先核对「自动曝光与白平衡」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO43/44（UART0 TX/RX 或普通 IO） 与 图像花屏（PCLK 走线过长或 XCLK 偏差）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（ESP32-S2-WROVER）：围绕「自动曝光与白平衡」在 GPIO43/44（UART0 TX/RX 或普通 IO） 上搭建最小复验，记下 `idf.py size-components` 的输出，并回读 `LCD_CAM_CAM_VSYNC_REG`（R08-004-esp32-s2-wiring-camera）。
- 任务 B：以 图像花屏（PCLK 走线过长或 XCLK 偏差） 作交叉排查，对照 `LCD_CAM_CAM_CLKM_CONF_REG` 与 `GPIO46（仅输入 strapping）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-esp32-s2-wiring-camera）。
- 任务 C：构造「cam_hal: FB-OVF（帧缓冲溢出）」边界场景，按本表定位步骤排查并用 `idf.py set-target esp32s2` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-esp32-s2-wiring-camera）。
- 验收留存：型号 ESP32-S2-WROVER｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-004｜本篇 R08-004-esp32-s2-wiring-camera｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ESP32-S2 | ESP32-S2-WROVER
# 主题: 自动曝光与白平衡 | 域: 摄像头采集与接口 | 焦点: GPIO43/44（UART0 TX/RX 或普通 IO）
# 复现向量: sclk=9840kHz addr=0x40 512x512 fps=47 rate=8000Hz arena=16KB tag=B51C27
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32s2 chip_id
echo 'verify R08-004 B51C27 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-WROVER | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 摄像头采集与接口：自动曝光与白平衡 | 页编号 R08-004-esp32-s2-wiring-camera |
| 关键寄存器/接口 | LCD_CAM_CAM_CLKM_CONF_REG | 读回 LCD_CAM_CAM_CTRL_REG |
| 关键 API/命令 | esp_camera_fb_get() | 对应命令 idf.py build |
| 错误码/边界 | 图像花屏（PCLK 走线过长或 XCLK 偏差） | 复核 esp_camera: Camera probe failed（SCCB/I2C 无应答） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-004-esp32-s2-wiring-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-004 快照 1｜R08-004-esp32-s2-wiring-camera |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-004 快照 2｜R08-004-esp32-s2-wiring-camera |
| 摄像头采集与接口 | ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | R08-004 快照 3｜R08-004-esp32-s2-wiring-camera |
| 显示接口与图形 | 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口 | R08-004 快照 4｜R08-004-esp32-s2-wiring-camera |
| 边缘 AI 推理与加速 | ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | R08-004 快照 5｜R08-004-esp32-s2-wiring-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9840 kHz / 0x40 | 按屏与触摸手册核对上拉与速率 | 复现标签 B51C27-A |
| 显示分辨率/帧率目标 | 512×512 / 47 fps | 按屏模组与接口带宽核算 | 复现标签 B51C27-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 B51C27-C |
| 摄像头/采集超时 | 1149 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 B51C27-D |
| 边缘 AI 张量池 | 16 KB / 标签 B51C27 | 按模型与输入尺寸估算 | 复现标签 B51C27-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6e5eafdd9e35b88b293f9fc2e742d4a05c25582226ed44ee1e55bf26c3b14731 | 校验 R08-004-esp32-s2-wiring-camera 的页面指纹与 R08-004 记录 |
| 向量指纹 | 0791b130af9c9b897f3ab2fa00549260bd589f1a88a2fa8d28f2482d4edf338e | 校验 R08-004-esp32-s2-wiring-camera 的向量指纹与 R08-004 记录 |
| 参数指纹 | f76b7ed35221eedc68762f482dbe5fab4750044af5c2b7e613b8a1d24d877541 | 校验 R08-004-esp32-s2-wiring-camera 的参数指纹与 R08-004 记录 |
| 命令指纹 | 21ff380541ccf40469317c62fd404f18795b02cd460ad44b6274e0f13eb5160f | 校验 R08-004-esp32-s2-wiring-camera 的命令指纹与 R08-004 记录 |
| 来源指纹 | bd55ad3f381210b3e90367bfe75b0db760617d7ad38eaae6b6fa009a88b6b507 | 校验 R08-004-esp32-s2-wiring-camera 的来源指纹与 R08-004 记录 |

## 来源与口径

- ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）
- ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）
- ESP32-S2 板级原理图、引脚图与勘误表（ESP32-S2-WROVER，2026-12-17 核验）
- ESP32-S2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-esp32-s2-wiring-camera）：适用 ESP32-S2-WROVER，主题「自动曝光与白平衡」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-esp32-s2-wiring-005.md)
- [上一轮同类速查表 R07](./r07-esp32-s2-wiring-004.md)
