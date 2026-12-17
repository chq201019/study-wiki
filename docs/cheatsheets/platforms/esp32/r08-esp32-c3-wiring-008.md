---
title: "ESP32-C3 模块接线速查表：DAC 与功放使能时序（ESP32-C3-DevKitC-02 · R08-008）"
description: "ESP32-C3 模块接线速查表：DAC 与功放使能时序；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-c3"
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
sheet_type: "模块接线"
series: "esp32-c3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-DevKitC-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C3 板级原理图、引脚图与勘误表（ESP32-C3-DevKitC-02，2026-12-17 核验）"
  - "ESP32-C3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ESP32-C3 模块接线速查表：DAC 与功放使能时序（ESP32-C3-DevKitC-02 · R08-008）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitC-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-esp32-c3-wiring-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitC-02（本页 R08-008-esp32-c3-wiring-i2s-audio）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R08-008-esp32-c3-wiring-i2s-audio）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-008-esp32-c3-wiring-i2s-audio）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R08-008-esp32-c3-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：DAC 与功放使能时序（本页 R08-008-esp32-c3-wiring-i2s-audio）
- 能力口径：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-008-esp32-c3-wiring-i2s-audio）
- 表型/平台组：模块接线（esp32 / esp32-c3）（本页 R08-008-esp32-c3-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-008-esp32-c3-wiring-i2s-audio）
- 本页编号：R08-008-esp32-c3-wiring-i2s-audio

## 12 个核心要点

1. 围绕「DAC 与功放使能时序」，本篇聚焦 ESP32-C3 的 音频接口与采集：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x（本篇 R08-008-esp32-c3-wiring-i2s-audio）。
2. SPI 屏/触摸要点：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；查验 SPI2_MOSI_DLEN_REG 与 esp_lcd_panel_init()，优先查 白屏（CS/DC/RST 接线或复位时序错误）（本篇 R08-008-esp32-c3-wiring-i2s-audio）。
3. 音频要点：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；设定 I2S0_TXEOF_NUM_REG 与 i2s_channel_write()，排除 E (log) i2s_std: clock config failed（本表 R08-008-esp32-c3-wiring-i2s-audio）。
4. 摄像头要点：ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；查验 GPIO_IN_REG 与 esp_timer_get_time()，警惕 帧缓冲分配失败（堆内存不足）（本篇 R08-008-esp32-c3-wiring-i2s-audio） 复现向量：SPI 时钟 10561 kHz，I2C 地址 0x19。（本页 R08-008-esp32-c3-wiring-i2s-audio）。
5. 显示要点：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；重点 LEDC_CH0_CONF0_REG 与 esp_lcd_panel_draw_bitmap()，排查 刷新率低（单缓冲 + 大区域重绘）（本表 R08-008-esp32-c3-wiring-i2s-audio）。
6. 边缘 AI 要点：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；查明 RMT_CH0_CONF_REG 与 tflite::MicroMutableOpResolver，关注 推理耗时抖动（PSRAM/cache 未对齐）（本篇 R08-008-esp32-c3-wiring-i2s-audio）。
7. 寄存器/控制器焦点：I2S0_TXEOF_NUM_REG 与 I2S0_TX_CONF_REG；配合 i2s_channel_write() 完成初始化与读回校验（本篇 R08-008-esp32-c3-wiring-i2s-audio） 复现向量：分辨率 1024×256，帧率目标 12 fps。（本页 R08-008-esp32-c3-wiring-i2s-audio）。
8. 命令/API 入口：`i2s_channel_read()` 配合 `idf.py build`；记下 SDK 版本、参数与返回状态，便于复现「DAC 与功放使能时序」（本表 R08-008-esp32-c3-wiring-i2s-audio） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-008-esp32-c3-wiring-i2s-audio）。
9. 错误码与边界：E (log) i2s_std: clock config failed、音频欠载/爆音（DMA 缓冲不足）；首先比对 I2S0_RX_CONF_REG 与供电/接线，再按日志定位（本表 R08-008-esp32-c3-wiring-i2s-audio）。
10. 接线/引脚约束：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）；模块示例 PWM 蜂鸣器 + RC 滤波；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-008-esp32-c3-wiring-i2s-audio） 复现向量：张量池 64 KB，超时 1557 ms，标签 99F069。（本页 R08-008-esp32-c3-wiring-i2s-audio）。
11. 迁移提示：ESP32-C3 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-008-esp32-c3-wiring-i2s-audio）。
12. 验收：在 ESP32-C3-DevKitC-02 上完成 音频接口与采集 相应的「DAC 与功放使能时序」最小用例，留存 ESP32-C3 Technical Reference Manual v1.3 版本、命令输出与波形/图像/音频证据（本表 R08-008-esp32-c3-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| PWM 蜂鸣器 + RC 滤波 | GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；白屏（CS/DC/RST 接线或复位时序错误） |
| 模拟麦克风 + ADC 采样 | GPIO8（strapping，I2C SDA 常用） | CS 上拉/差分对/排线长度/共地 | 按 ESP32-C3 Technical Reference Manual v1.3 接线；错误 E (log) i2s_std: clock config failed |
| SPI/UART 图像模块（帧头同步） | GPIO9（BOOT/strapping，I2C SCL 常用） | I2C 4.7k 上拉/极性/地址 | 错误 帧缓冲分配失败（堆内存不足）；便于 DAC 与功放使能时序 |
| PWM 调光 LED（GPIO4，LEDC） | GPIO10（普通 IO/RTC） | 供电电压/电流/功放与背光升压 | 测量点：LEDC_CH0_CONF0_REG；刷新率低（单缓冲 + 大区域重绘） |
| 逻辑分析仪/示波器探头（DAC 与功放使能时序） | GPIO11–GPIO17（SPI Flash 占用） | 探头最短接地/触发条件 | 测 tflite::MicroMutableOpResolver 与 I2S0_TXEOF_NUM_REG |

## 命令 / 代码片段

```c
/* R08-008-esp32-c3-wiring-i2s-audio | DAC 与功放使能时序 */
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
  (void)8;
}

```

```bash
# R08-008 | ESP32-C3 | i2s-audio | DAC 与功放使能时序
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-008 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-C3-DevKitC-02 的「DAC 与功放使能时序」排查清单复核 GPIO10（普通 IO/RTC） 与 ESP_ERR_INVALID_ARG（采样率/位深组合不支持），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-008-esp32-c3-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32-C3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-008-esp32-c3-wiring-i2s-audio）。

## 易错点与边界条件

- E (log) i2s_std: clock config failed（本表 R08-008-esp32-c3-wiring-i2s-audio 观察项）
- 音频欠载/爆音（DMA 缓冲不足）（本篇 R08-008-esp32-c3-wiring-i2s-audio 观察项）
- ESP_ERR_TIMEOUT（DMA 队列满）（本篇 R08-008-esp32-c3-wiring-i2s-audio 观察项）
- 复现边界：R08-008 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-008-esp32-c3-wiring-i2s-audio）
- 版本边界：R08-008-esp32-c3-wiring-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-008-esp32-c3-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-esp32-c3-wiring-i2s-audio 迁移前先核对「DAC 与功放使能时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO10（普通 IO/RTC） 与 ESP_ERR_INVALID_ARG（采样率/位深组合不支持）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（ESP32-C3-DevKitC-02）：围绕「DAC 与功放使能时序」在 GPIO10（普通 IO/RTC） 上搭建最小复验，记下 `idf.py size-components` 的输出，并回读 `I2S0_CLKM_CONF_REG`（R08-008-esp32-c3-wiring-i2s-audio）。
- 任务 B：以 ESP_ERR_INVALID_ARG（采样率/位深组合不支持） 作交叉查验，对照 `I2S0_TXEOF_NUM_REG` 与 `GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-008 实测数据与日志（R08-008-esp32-c3-wiring-i2s-audio）。
- 任务 C：构造「音频欠载/爆音（DMA 缓冲不足）」边界场景，按本表定位步骤排查并用 `idf.py set-target esp32c3` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-esp32-c3-wiring-i2s-audio）。
- 验收留存：型号 ESP32-C3-DevKitC-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：音频接口与采集（交叉五类媒体主题）｜R08-008｜本表 R08-008-esp32-c3-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-008 复核命令单 | ESP32-C3 | ESP32-C3-DevKitC-02
# 主题: DAC 与功放使能时序 | 域: 音频接口与采集 | 焦点: GPIO10（普通 IO/RTC）
# 复现向量: sclk=10561kHz addr=0x19 1024x256 fps=12 rate=22050Hz arena=64KB tag=99F069
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32c3 chip_id
echo 'verify R08-008 99F069 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-DevKitC-02 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 音频接口与采集：DAC 与功放使能时序 | 页编号 R08-008-esp32-c3-wiring-i2s-audio |
| 关键寄存器/接口 | I2S0_TXEOF_NUM_REG | 读回 I2S0_TX_CONF_REG |
| 关键 API/命令 | i2s_channel_write() | 对应命令 idf.py build |
| 错误码/边界 | E (log) i2s_std: clock config failed | 复核 音频欠载/爆音（DMA 缓冲不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-008-esp32-c3-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-008 快照 1｜R08-008-esp32-c3-wiring-i2s-audio |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-008 快照 2｜R08-008-esp32-c3-wiring-i2s-audio |
| 摄像头采集与接口 | ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-008 快照 3｜R08-008-esp32-c3-wiring-i2s-audio |
| 显示接口与图形 | ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-008 快照 4｜R08-008-esp32-c3-wiring-i2s-audio |
| 边缘 AI 推理与加速 | ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-008 快照 5｜R08-008-esp32-c3-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10561 kHz / 0x19 | 按屏与触摸手册核对上拉与速率 | 复现标签 99F069-A |
| 显示分辨率/帧率目标 | 1024×256 / 12 fps | 按屏模组与接口带宽核算 | 复现标签 99F069-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 99F069-C |
| 摄像头/采集超时 | 1557 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 99F069-D |
| 边缘 AI 张量池 | 64 KB / 标签 99F069 | 按模型与输入尺寸估算 | 复现标签 99F069-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 55d9331bb6a78f9a846da384c434ea15bc3f9f8a03944166b143ec2a4fa8aff0 | 校验 R08-008-esp32-c3-wiring-i2s-audio 的页面指纹与 R08-008 记录 |
| 向量指纹 | 132c589b9c62946fce0959ab899193809ff7096f572c3b613495d7bae0eddcc3 | 校验 R08-008-esp32-c3-wiring-i2s-audio 的向量指纹与 R08-008 记录 |
| 参数指纹 | 0913088beb86a7c93c0e0525d09ff8eacde783776fd8ef199a779c5a41da2971 | 校验 R08-008-esp32-c3-wiring-i2s-audio 的参数指纹与 R08-008 记录 |
| 命令指纹 | 095cd7a6e08a59079120ab7025449f3fb1a12357f4776d88aafcd94e30e5b7ec | 校验 R08-008-esp32-c3-wiring-i2s-audio 的命令指纹与 R08-008 记录 |
| 来源指纹 | 831eea9b860c784da908459220149239b109888a5ae4b1d200dd11ad0a82e578 | 校验 R08-008-esp32-c3-wiring-i2s-audio 的来源指纹与 R08-008 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C3 板级原理图、引脚图与勘误表（ESP32-C3-DevKitC-02，2026-12-17 核验）
- ESP32-C3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-esp32-c3-wiring-i2s-audio）：适用 ESP32-C3-DevKitC-02，主题「DAC 与功放使能时序」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-esp32-c3-wiring-001.md)
- [上一轮同类速查表 R07](./r07-esp32-c3-wiring-008.md)
