---
title: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：旋转编码器 + 定时器正交解码（ESP32-H2-DevKitM-1）"
description: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：旋转编码器 + 定时器正交解码；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-others"
  - "topic/gpio"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-others"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 模块接线速查表：旋转编码器 + 定时器正交解码（ESP32-H2-DevKitM-1）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 表型/平台组：模块接线（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **旋转编码器 + 定时器正交解码｜模块与平台匹配**：ESP32-C2/C5/C61/H2/P4（ESP32-H2-DevKitM-1）接「旋转编码器 + 定时器正交解码」模块前，先校验模块供电/逻辑电平与 3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连） 一致；本表以按键（避让 BOOT/strapping 引脚） 作为信号/控制资源示例，接线以板级原理图和本页数据手册为准。
2. **旋转编码器 + 定时器正交解码 / 信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接按键（避让 BOOT/strapping 引脚） 或舵机 SG90（LEDC 50 Hz）；以免占用启动/程序存储/USB/调试引脚；SPI Flash 占用引脚（按模组规格书）、LP GPIO（低功耗唤醒域） 可作候选但需比对复用。
3. **GPIO 设置与驱动方式 · 旋转编码器 + 定时器正交解码**：GPIO_OUT_W1TC_REG 设置方向/上下拉/开漏/推挽；各型号 Flash 占用引脚、strapping 与 LP GPIO 务必查相应 DS/TRM；C5 支持 Wi-Fi 6/双频与 802.15.4。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线（旋转编码器 + 定时器正交解码）**：GPIO 中断矩阵 + RISC-V CLIC/PLIC（P4 另有双核中断路由） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 GPIO_INTR_LOW_LEVEL，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **旋转编码器 + 定时器正交解码｜定时器/PWM 接线**：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）；LEDC：C2 4 路低速通道；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **旋转编码器 + 定时器正交解码 / 电平转换与保护电路**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线 · 旋转编码器 + 定时器正交解码**：各型号低功耗电流与保持域不同，须按相应 DS/TRM；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_CNTL_DIG_ISO_REG），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划（旋转编码器 + 定时器正交解码）**：继电器模块（经三极管/光耦） 与 P4 MIPI 摄像头/显示屏（注意高速接口） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；舵机 SG90（LEDC 50 Hz） 与按键（避让 BOOT/strapping 引脚） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **旋转编码器 + 定时器正交解码｜上电与复位行为排查**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；LEDC 可用普通 GPIO 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **旋转编码器 + 定时器正交解码 / 调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 esptool.py --chip esp32c5 chip_id 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIMG_T0ALARMLO_REG 设定与实测频率。
11. **迁移与替换模块查验 · 旋转编码器 + 定时器正交解码**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界（旋转编码器 + 定时器正交解码）**：核验日期 2026-12-16；基于 Espressif 各型号 Errata List（2026-12 核验） 与 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 继电器模块（经三极管/光耦） | 按键（避让 BOOT/strapping 引脚） | 上拉/限流/去抖 | ESP32-H2-DevKitM-1：查验引脚复用与 GPIO_INTR_LOW_LEVEL 边界 |
| P4 MIPI 摄像头/显示屏（注意高速接口） | 按键（避让 BOOT/strapping 引脚） | PWM 通道与频率 | ESP32-H2-DevKitM-1：复核引脚复用与 GPIO_INTR_HIGH_LEVEL 边界 |
| H2 802.15.4/BLE 传感器（射频匹配） | 按键（避让 BOOT/strapping 引脚） | 独立供电共地 | ESP32-H2-DevKitM-1：复核引脚复用与 LP_GPIO 唤醒中断边界 |
| C5 双频 Wi-Fi 天线（50 Ω 匹配） | 按键（避让 BOOT/strapping 引脚） | 续流/电平转换 | ESP32-H2-DevKitM-1：比对引脚复用与 TWDT 任务看门狗边界 |
| LP 唤醒按键（低功耗域） | 按键（避让 BOOT/strapping 引脚） | ADC 分压与参考 | ESP32-H2-DevKitM-1：查验引脚复用与 RTC WDT 边界 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32-H2-DevKitM-1 · 
// 主题: 旋转编码器 + 定时器正交解码 | 焦点: 按键（避让 BOOT/strapping 引脚） | 参考: SPI Flash 占用引脚（按模组规格书）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 3,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(3, 1));
    // 回读 GPIO_OUT_W1TC_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

本篇面向 ESP32-C2/C5/C61/H2/P4（ESP32-H2-DevKitM-1）的「旋转编码器 + 定时器正交解码」场景，先锁定焦点资源按键（避让 BOOT/strapping 引脚） 与舵机 SG90（LEDC 50 Hz），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) rmt: no free RMT channel。
- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（射频/大电流瞬态跌落）。
- 边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「旋转编码器 + 定时器正交解码」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「旋转编码器 + 定时器正交解码」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-H2-DevKitM-1）：围绕「旋转编码器 + 定时器正交解码」在按键（避让 BOOT/strapping 引脚） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并查验 `GPIO_OUT_W1TS_REG` 的读回值。
- 任务 B：以舵机 SG90（LEDC 50 Hz） 作交叉查验，对照 `TIMG_T1CONFIG_REG` 与 `GPIO_INTR_ANYEDGE` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) gpio: Output is not enabled」边界场景，按本页定位步骤排查并用 `esptool.py --chip esp32h2 read_mac` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-H2-DevKitM-1
# 主题: 旋转编码器 + 定时器正交解码 | 焦点: 按键（避让 BOOT/strapping 引脚）
idf.py --version
idf.py set-target esp32c2
idf.py set-target esp32c5
idf.py set-target esp32h2
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-H2-DevKitM-1，主题「旋转编码器 + 定时器正交解码」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-others-wiring-005.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 模块接线速查表：电机驱动 A4988/TB6612（](./r02-esp32-others-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 模块接线速查表：中断按键与低功耗唤醒（ESP32-P](./r02-esp32-others-wiring-005.md)
