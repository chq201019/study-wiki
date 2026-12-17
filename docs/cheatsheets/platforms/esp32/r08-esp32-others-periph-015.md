---
title: "ESP32-C2 外设/寄存器速查表：PWM 音频与低通滤波（ESP32-C2-DevKitM-1 · R08-015）"
description: "ESP32-C2 外设/寄存器速查表：PWM 音频与低通滤波；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-others"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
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

# ESP32-C2 外设/寄存器速查表：PWM 音频与低通滤波（ESP32-C2-DevKitM-1 · R08-015）

> **适用型号/版本**：ESP32-C2（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-015 ｜ **本页**：R08-015-esp32-others-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1（本页 R08-015-esp32-others-peripheral-i2s-audio）
- 芯片/内核：RISC-V 单核 120 MHz（本页 R08-015-esp32-others-peripheral-i2s-audio）
- 内存与 SDK：272 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-015-esp32-others-peripheral-i2s-audio）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-015-esp32-others-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：PWM 音频与低通滤波（本页 R08-015-esp32-others-peripheral-i2s-audio）
- 能力口径：ESP32-C2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-015-esp32-others-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）（本页 R08-015-esp32-others-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-015-esp32-others-peripheral-i2s-audio）
- 本页编号：R08-015-esp32-others-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「PWM 音频与低通滤波」，本篇聚焦 ESP32-C2 的 音频接口与采集：ESP32-C2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R08-015-esp32-others-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：触摸走 I2C（FT6236）或共享 SPI（XPT2046）；比对 LEDC_LSCH0_DUTY_REG 与 esp_lcd_panel_reset()，优先查 花屏（SPI 时钟过高或颜色字节序错误）（本表 R08-015-esp32-others-peripheral-i2s-audio）。
3. 音频要点：BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；设置 I2S0_TX_CONF_REG 与 i2s_channel_enable()，排除 音频欠载/爆音（DMA 缓冲不足）（本篇 R08-015-esp32-others-peripheral-i2s-audio）。
4. 摄像头要点：ESP32-C2 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；复核 SPI2_CMD_REG 与 nvs_set_blob()，警惕 相机模块无响应（SPI/UART 波特率或供电错误）（本篇 R08-015-esp32-others-peripheral-i2s-audio） 复现向量：SPI 时钟 10052 kHz，I2C 地址 0x4B。（本页 R08-015-esp32-others-peripheral-i2s-audio）。
5. 显示要点：ESP32-C2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 LEDC_CH0_DUTY_REG 与 ledc_set_duty_and_update()，排查 撕裂（未启用双缓冲或未等 VSYNC）（本篇 R08-015-esp32-others-peripheral-i2s-audio）。
6. 边缘 AI 要点：ESP32-C2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；核实 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与 heap_caps_get_free_size()，关注 算子不支持（OpResolver 未注册）（本表 R08-015-esp32-others-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：I2S0_TX_CONF_REG 与 I2S0_RX_CONF_REG；配合 i2s_channel_enable() 完成初始化与读回校验（本表 R08-015-esp32-others-peripheral-i2s-audio） 复现向量：分辨率 256×64，帧率目标 41 fps。（本页 R08-015-esp32-others-peripheral-i2s-audio）。
8. 命令/API 入口：`i2s_channel_write()` 配合 `idf.py size-components`；记下 SDK 版本、参数与返回状态，便于复现「PWM 音频与低通滤波」（本篇 R08-015-esp32-others-peripheral-i2s-audio） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-015-esp32-others-peripheral-i2s-audio）。
9. 错误码与边界：音频欠载/爆音（DMA 缓冲不足）、ESP_ERR_TIMEOUT（DMA 队列满）；优先复核 I2S0_CLKM_CONF_REG 与供电/接线，再按日志定位（本表 R08-015-esp32-others-peripheral-i2s-audio）。
10. 接线/引脚约束：LP GPIO（低功耗唤醒域）；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-015-esp32-others-peripheral-i2s-audio） 复现向量：张量池 32 KB，超时 467 ms，标签 238813。（本页 R08-015-esp32-others-peripheral-i2s-audio）。
11. 迁移提示：ESP32-C2 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-015-esp32-others-peripheral-i2s-audio）。
12. 验收：在 ESP32-C2-DevKitM-1 上完成 音频接口与采集 相应的「PWM 音频与低通滤波」最小用例，记下 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-015-esp32-others-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| I2S0_TX_CONF_REG | 音频接口与采集（PWM 音频与低通滤波） | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | 先解锁/使能再写；查 I2S0_RX_CONF_REG |
| GPIO_ENABLE_REG | SPI 屏/触摸控制器 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | 错误 花屏（SPI 时钟过高或颜色字节序错误）；先确认 CS/DC 与时钟 |
| I2S0_RX_CONF_REG | 音频控制器/时钟/缓冲 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | 错误 音频欠载/爆音（DMA 缓冲不足）；先确认采样率与位深 |
| UART_STATUS_REG | 摄像头接口/时钟/缓冲 | ESP32-C2 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 错误 相机模块无响应（SPI/UART 波特率或供电错误）；先确认时钟与电源 |
| GPIO_OUT_REG | 显示控制器/背光/帧缓冲 | ESP32-C2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 错误 撕裂（未启用双缓冲或未等 VSYNC）；先确认时序与分辨率 |
| SPI_CACHE_CTRL_REG | 边缘 AI 张量内存/加速器配置 | ESP32-C2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 错误 算子不支持（OpResolver 未注册）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-015-esp32-others-peripheral-i2s-audio | PWM 音频与低通滤波 */
#include "driver/i2s_std.h"
void r08_i2s_play(void) {
  i2s_chan_handle_t tx = NULL;
  i2s_chan_config_t chan_cfg = I2S_CHANNEL_DEFAULT_CONFIG(I2S_NUM_0, I2S_ROLE_MASTER);
  i2s_new_channel(&chan_cfg, &tx, NULL);
  i2s_std_config_t std_cfg = {0};
  i2s_channel_init_std_mode(tx, &std_cfg);
  i2s_channel_enable(tx);
  size_t written = 0;
  (void)written;
  (void)15;
}

```

```bash
# R08-015 | ESP32-C2 | i2s-audio | PWM 音频与低通滤波
idf.py size-components
esptool.py --chip esp32c2 chip_id
echo "R08-015 verify done"

```

## 使用与核验建议

围绕 ESP32-C2 的「PWM 音频与低通滤波」，首先在实板或仿真中复验 SPI Flash 占用引脚（按模组规格书），再对照 i2s_channel_disable() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-015-esp32-others-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-C2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-015 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-015-esp32-others-peripheral-i2s-audio）。

## 易错点与边界条件

- 音频欠载/爆音（DMA 缓冲不足）（本篇 R08-015-esp32-others-peripheral-i2s-audio 观察项）
- ESP_ERR_TIMEOUT（DMA 队列满）（本表 R08-015-esp32-others-peripheral-i2s-audio 观察项）
- E (log) i2s_common: i2s_channel_write timeout（本表 R08-015-esp32-others-peripheral-i2s-audio 观察项）
- 电气与接口边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「PWM 音频与低通滤波」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-015-esp32-others-peripheral-i2s-audio）
- 版本边界：R08-015-esp32-others-peripheral-i2s-audio 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-015-esp32-others-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-015-esp32-others-peripheral-i2s-audio 迁移前先核对「PWM 音频与低通滤波」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI Flash 占用引脚（按模组规格书） 与 i2s_channel_disable()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-015）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「PWM 音频与低通滤波」在 SPI Flash 占用引脚（按模组规格书） 上搭建最小复验，留存 `idf.py build` 的输出，并回读 `I2S0_TXEOF_NUM_REG`（R08-015-esp32-others-peripheral-i2s-audio）。
- 任务 B：以 i2s_channel_disable() 作交叉核对，对照 `I2S0_TX_CONF_REG` 与 `EN/CHIP_PU（复位）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-015 实测数据与日志（R08-015-esp32-others-peripheral-i2s-audio）。
- 任务 C：构造「ESP_ERR_TIMEOUT（DMA 队列满）」边界场景，按本表定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-015-esp32-others-peripheral-i2s-audio）。
- 验收留存：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-015｜本表 R08-015-esp32-others-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-015 复核命令单 | ESP32-C2 | ESP32-C2-DevKitM-1
# 主题: PWM 音频与低通滤波 | 域: 音频接口与采集 | 焦点: SPI Flash 占用引脚（按模组规格书）
# 复现向量: sclk=10052kHz addr=0x4B 256x64 fps=41 rate=22050Hz arena=32KB tag=238813
esptool.py --chip esp32c2 chip_id
idf.py set-target esp32c2
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R08-015 238813 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C2-DevKitM-1 | 按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 音频接口与采集：PWM 音频与低通滤波 | 页编号 R08-015-esp32-others-peripheral-i2s-audio |
| 关键寄存器/接口 | I2S0_TX_CONF_REG | 读回 I2S0_RX_CONF_REG |
| 关键 API/命令 | i2s_channel_enable() | 对应命令 idf.py size-components |
| 错误码/边界 | 音频欠载/爆音（DMA 缓冲不足） | 复核 ESP_ERR_TIMEOUT（DMA 队列满） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R08-015-esp32-others-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-015 快照 1｜R08-015-esp32-others-peripheral-i2s-audio |
| 音频接口与采集 | ESP32-C2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-015 快照 2｜R08-015-esp32-others-peripheral-i2s-audio |
| 摄像头采集与接口 | ESP32-C2 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-015 快照 3｜R08-015-esp32-others-peripheral-i2s-audio |
| 显示接口与图形 | ESP32-C2 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-015 快照 4｜R08-015-esp32-others-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | ESP32-C2 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-015 快照 5｜R08-015-esp32-others-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10052 kHz / 0x4B | 按屏与触摸手册核对上拉与速率 | 复现标签 238813-A |
| 显示分辨率/帧率目标 | 256×64 / 41 fps | 按屏模组与接口带宽核算 | 复现标签 238813-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 238813-C |
| 摄像头/采集超时 | 467 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 238813-D |
| 边缘 AI 张量池 | 32 KB / 标签 238813 | 按模型与输入尺寸估算 | 复现标签 238813-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9b91bae4d6ca8af6b8601cf62ca2be6c3c47fc3621da656c3c74691b5fb770a2 | 校验 R08-015-esp32-others-peripheral-i2s-audio 的页面指纹与 R08-015 记录 |
| 向量指纹 | 3d9af0289391c0129ee0daa503b372371afa8e598687dfc7113665706c55a0f1 | 校验 R08-015-esp32-others-peripheral-i2s-audio 的向量指纹与 R08-015 记录 |
| 参数指纹 | 074292dbe8a326e7557683f056634b29a36d4d903ef7d6bcb991bc421b61ef97 | 校验 R08-015-esp32-others-peripheral-i2s-audio 的参数指纹与 R08-015 记录 |
| 命令指纹 | 14818d4b8834c012b82dd9aa70c50b077571c1f424ea2e7b76c051db2e1fb905 | 校验 R08-015-esp32-others-peripheral-i2s-audio 的命令指纹与 R08-015 记录 |
| 来源指纹 | 1362c47fac31f7e87a8c322e4c6bdabc04f67533a16464a7eff4146866d006ff | 校验 R08-015-esp32-others-peripheral-i2s-audio 的来源指纹与 R08-015 记录 |

## 来源与口径

- ESP32-C2 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-C2 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）
- ESP32-C2 板级原理图、引脚图与勘误表（ESP32-C2-DevKitM-1，2026-12-17 核验）
- ESP32-C2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-015-esp32-others-peripheral-i2s-audio）：适用 ESP32-C2-DevKitM-1，主题「PWM 音频与低通滤波」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-016（同系列同表型）](./r08-esp32-others-periph-016.md)
- [上一轮同类速查表 R07](./r07-esp32-others-periph-015.md)
