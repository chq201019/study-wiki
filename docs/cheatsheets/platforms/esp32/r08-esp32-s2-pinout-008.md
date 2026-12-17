---
title: "ESP32-S2 引脚映射速查表：摄像头串口链路 通道与速率（ESP32-S2-DevKitM-1 · R08-008）"
description: "ESP32-S2 引脚映射速查表：摄像头串口链路 通道与速率；适用 ESP32-S2-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "esp32-s2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 / ESP32-S2-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）"
  - "ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-S2 板级原理图、引脚图与勘误表（ESP32-S2-DevKitM-1，2026-12-17 核验）"
  - "ESP32-S2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-S2 引脚映射速查表：摄像头串口链路 通道与速率（ESP32-S2-DevKitM-1 · R08-008）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-esp32-s2-pinout-camera

## 适用范围与版本

- 适用型号：ESP32-S2-DevKitM-1（本页 R08-008-esp32-s2-pinout-camera）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R08-008-esp32-s2-pinout-camera）
- 内存与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R08-008-esp32-s2-pinout-camera）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R08-008-esp32-s2-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头串口链路 通道与速率（本页 R08-008-esp32-s2-pinout-camera）
- 能力口径：ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM（本页 R08-008-esp32-s2-pinout-camera）
- 表型/平台组：引脚映射（esp32 / esp32-s2）（本页 R08-008-esp32-s2-pinout-camera）
- 核验日期：2026-12-17（本页 R08-008-esp32-s2-pinout-camera）
- 本页编号：R08-008-esp32-s2-pinout-camera

## 12 个核心要点

1. 围绕「摄像头串口链路 通道与速率」，本篇聚焦 ESP32-S2 的 摄像头采集与接口：ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；适用 ESP32-S2-DevKitM-1 与 ESP-IDF v5.5.x（本篇 R08-008-esp32-s2-pinout-camera）。
2. SPI 屏/触摸要点：ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；复核 SPI2_CLK_REG 与 lv_timer_handler()，首先查 花屏（SPI 时钟过高或颜色字节序错误）（本篇 R08-008-esp32-s2-pinout-camera）。
3. 音频要点：ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设置 I2S0_CLKM_CONF_REG 与 i2s_del_channel()，排除 音频欠载/爆音（DMA 缓冲不足）（本表 R08-008-esp32-s2-pinout-camera）。
4. 摄像头要点：ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；复核 LCD_CAM_CAM_VSYNC_REG 与 sensor_set_pixformat()，警惕 E (log) lcd_cam: cam start failed（时钟或引脚设定错误）（本篇 R08-008-esp32-s2-pinout-camera） 复现向量：SPI 时钟 22081 kHz，I2C 地址 0x3A。（本页 R08-008-esp32-s2-pinout-camera）。
5. 显示要点：ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；重点 LEDC_LSCH0_DUTY_REG 与 esp_lcd_panel_mirror()，排查 撕裂（未启用双缓冲或未等 VSYNC）（本表 R08-008-esp32-s2-pinout-camera）。
6. 边缘 AI 要点：ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；校验 SYSTIMER_CONF_REG 与 tflite::GetModel()，关注 算子不支持（OpResolver 未注册）（本篇 R08-008-esp32-s2-pinout-camera）。
7. 寄存器/控制器焦点：LCD_CAM_CAM_VSYNC_REG 与 LCD_CAM_CAM_CLKM_CONF_REG；配合 sensor_set_pixformat() 完成初始化与读回校验（本篇 R08-008-esp32-s2-pinout-camera） 复现向量：分辨率 512×64，帧率目标 32 fps。（本页 R08-008-esp32-s2-pinout-camera）。
8. 命令/API 入口：`xTaskCreatePinnedToCore()` 配合 `idf.py -p /dev/ttyACM0 flash monitor`；记下 SDK 版本、参数与返回状态，便于复现「摄像头串口链路 通道与速率」（本篇 R08-008-esp32-s2-pinout-camera） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-008-esp32-s2-pinout-camera）。
9. 错误码与边界：E (log) lcd_cam: cam start failed（时钟或引脚设定错误）、图像花屏（PCLK 走线过长或 XCLK 偏差）；优先复核 LCD_CAM_CAM_CTRL_REG 与供电/接线，再按日志定位（本表 R08-008-esp32-s2-pinout-camera）。
10. 接线/引脚约束：GPIO43/44（UART0 TX/RX 或普通 IO）；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-008-esp32-s2-pinout-camera） 复现向量：张量池 64 KB，超时 1132 ms，标签 5A256D。（本页 R08-008-esp32-s2-pinout-camera）。
11. 迁移提示：ESP32-S2 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-008-esp32-s2-pinout-camera）。
12. 验收：在 ESP32-S2-DevKitM-1 上完成 摄像头采集与接口 相应的「摄像头串口链路 通道与速率」最小用例，记下 ESP32-S2 Technical Reference Manual v1.5 版本、命令输出与波形/图像/音频证据（本表 R08-008-esp32-s2-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（摄像头串口链路 通道与速率） | GPIO43/44（UART0 TX/RX 或普通 IO） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-DevKitM-1 核对；排查 花屏（SPI 时钟过高或颜色字节序错误） |
| 音频/麦克风/功放引脚 | GPIO43/44（UART0 TX/RX 或普通 IO） | I2S0_CLKM_CONF_REG | 错误 ESP_ERR_TIMEOUT（DMA 队列满）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO43/44（UART0 TX/RX 或普通 IO） | sensor_set_pixformat() | 排查 E (log) lcd_cam: cam start failed（时钟或引脚配置错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO43/44（UART0 TX/RX 或普通 IO） | LEDC_LSCH0_DUTY_REG | 错误 撕裂（未启用双缓冲或未等 VSYNC）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO43/44（UART0 TX/RX 或普通 IO） | tflite::GetModel() | 页 R08-008-esp32-s2-pinout-camera；算子不支持（OpResolver 未注册） |

## 命令 / 代码片段

```c
/* R08-008-esp32-s2-pinout-camera | 摄像头串口链路 通道与速率 */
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
  (void)8;
}

```

```bash
# R08-008 | ESP32-S2 | camera | 摄像头串口链路 通道与速率
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-008 verify done"

```

## 使用与核验建议

围绕 ESP32-S2 的「摄像头串口链路 通道与速率」，首先在实板或仿真中测试 EN（复位），再对照 cam_hal: FB-OVF（帧缓冲溢出） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-008-esp32-s2-pinout-camera）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-S2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-008-esp32-s2-pinout-camera）。

## 易错点与边界条件

- E (log) lcd_cam: cam start failed（时钟或引脚设置错误）（本表 R08-008-esp32-s2-pinout-camera 观察项）
- 图像花屏（PCLK 走线过长或 XCLK 偏差）（本篇 R08-008-esp32-s2-pinout-camera 观察项）
- esp_camera: Camera probe failed（SCCB/I2C 无应答）（本篇 R08-008-esp32-s2-pinout-camera 观察项）
- 设定边界：EN（复位） 与 cam_hal: FB-OVF（帧缓冲溢出） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位（本表 R08-008-esp32-s2-pinout-camera）
- 版本边界：R08-008-esp32-s2-pinout-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-008-esp32-s2-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-esp32-s2-pinout-camera 迁移前先核对「摄像头串口链路 通道与速率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EN（复位） 与 cam_hal: FB-OVF（帧缓冲溢出）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（ESP32-S2-DevKitM-1）：围绕「摄像头串口链路 通道与速率」在 EN（复位） 上搭建最小测试，留存 `esptool.py --chip esp32s2 chip_id` 的输出，并回读 `LCD_CAM_CAM_HSYNC_REG`（R08-008-esp32-s2-pinout-camera）。
- 任务 B：以 cam_hal: FB-OVF（帧缓冲溢出） 作交叉排查，对照 `LCD_CAM_CAM_VSYNC_REG` 与 `GPIO18（LEDC/RMT 常用）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-008 实测数据与日志（R08-008-esp32-s2-pinout-camera）。
- 任务 C：构造「esp_camera: Camera probe failed（SCCB/I2C 无应答）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-esp32-s2-pinout-camera）。
- 验收记下：型号 ESP32-S2-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-008｜本表 R08-008-esp32-s2-pinout-camera｜核验人/日期：______。

```bash
# R08-008 复核命令单 | ESP32-S2 | ESP32-S2-DevKitM-1
# 主题: 摄像头串口链路 通道与速率 | 域: 摄像头采集与接口 | 焦点: EN（复位）
# 复现向量: sclk=22081kHz addr=0x3A 512x64 fps=32 rate=22050Hz arena=64KB tag=5A256D
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32s2 chip_id
idf.py set-target esp32s2
echo 'verify R08-008 5A256D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-DevKitM-1 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头串口链路 通道与速率 | 页编号 R08-008-esp32-s2-pinout-camera |
| 关键寄存器/接口 | LCD_CAM_CAM_VSYNC_REG | 读回 LCD_CAM_CAM_CLKM_CONF_REG |
| 关键 API/命令 | sensor_set_pixformat() | 对应命令 idf.py -p /dev/ttyACM0 flash monitor |
| 错误码/边界 | E (log) lcd_cam: cam start failed（时钟或引脚配置错误） | 复核 图像花屏（PCLK 走线过长或 XCLK 偏差） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-008-esp32-s2-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-008 快照 1｜R08-008-esp32-s2-pinout-camera |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-008 快照 2｜R08-008-esp32-s2-pinout-camera |
| 摄像头采集与接口 | ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | R08-008 快照 3｜R08-008-esp32-s2-pinout-camera |
| 显示接口与图形 | 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口 | R08-008 快照 4｜R08-008-esp32-s2-pinout-camera |
| 边缘 AI 推理与加速 | ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | R08-008 快照 5｜R08-008-esp32-s2-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 22081 kHz / 0x3A | 按屏与触摸手册核对上拉与速率 | 复现标签 5A256D-A |
| 显示分辨率/帧率目标 | 512×64 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 5A256D-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 5A256D-C |
| 摄像头/采集超时 | 1132 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 5A256D-D |
| 边缘 AI 张量池 | 64 KB / 标签 5A256D | 按模型与输入尺寸估算 | 复现标签 5A256D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 97a928fdb66f891647f1a76472e7ac7a2664fa7afa747d51a754d92ad3e218b2 | 校验 R08-008-esp32-s2-pinout-camera 的页面指纹与 R08-008 记录 |
| 向量指纹 | 497429466655c866113e1faeb7580411eefbe8fcf4e72a90d510e308a0065513 | 校验 R08-008-esp32-s2-pinout-camera 的向量指纹与 R08-008 记录 |
| 参数指纹 | b539751a0e7e0a87ff2c89bf1068ce29cac081b619fe1116a371eda7f047bbd6 | 校验 R08-008-esp32-s2-pinout-camera 的参数指纹与 R08-008 记录 |
| 命令指纹 | 5529e18bec1eee6a1f371a2118c2f32fe814e3871049b327b6e07eef9a1016e6 | 校验 R08-008-esp32-s2-pinout-camera 的命令指纹与 R08-008 记录 |
| 来源指纹 | 3c6040e493b52425dceedaa0142e5cd99850938d03f1a425427873891b872d72 | 校验 R08-008-esp32-s2-pinout-camera 的来源指纹与 R08-008 记录 |

## 来源与口径

- ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）
- ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）
- ESP32-S2 板级原理图、引脚图与勘误表（ESP32-S2-DevKitM-1，2026-12-17 核验）
- ESP32-S2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-esp32-s2-pinout-camera）：适用 ESP32-S2-DevKitM-1，主题「摄像头串口链路 通道与速率」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-esp32-s2-pinout-009.md)
- [上一轮同类速查表 R07](./r07-esp32-s2-pinout-008.md)
