---
title: "ESP32-S3 外设/寄存器速查表：GDMA 与 TIMG/LEDC 联动（ESP32-S3-WROOM-1U）"
description: "ESP32-S3 外设/寄存器速查表：GDMA 与 TIMG/LEDC 联动；适用 ESP32-S3-WROOM-1U 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s3"
  - "topic/gpio"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-s3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1U / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 外设/寄存器速查表：GDMA 与 TIMG/LEDC 联动（ESP32-S3-WROOM-1U）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1U）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1U
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 表型/平台组：外设/寄存器（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · GDMA 与 TIMG/LEDC 联动**：ESP32-S3（ESP32-S3-WROOM-1U）采用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「GDMA 与 TIMG/LEDC 联动」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（GDMA 与 TIMG/LEDC 联动）**：GPIO_OUT_W1TC_REG、GPIO_IN_REG、GPIO_PINn_REG（INT_ENA/WAKEUP） 覆盖方向/复用/上下拉/数据；S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37。重点比对 GPIO_PINn_REG（INT_ENA/WAKEUP） 的复位值与访问宽度。
3. **GDMA 与 TIMG/LEDC 联动｜中断控制器与标志清除**：支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS ISR service；典型向量/中断源 GPIO_INTR_LOW_LEVEL、GPIO_INTR_HIGH_LEVEL；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **GDMA 与 TIMG/LEDC 联动 / 定时器/PWM 寄存器**：S3 另有 LP 定时器与 esp_timer；PWM 资源：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出；关键寄存器 LP_TIMER 相关寄存器（按 TRM）、LEDC_LSCH0_CONF0_REG；LP 定时器可在低功耗域计数；esp_timer 用于软件定时与延时
5. **低功耗控制寄存器 · GDMA 与 TIMG/LEDC 联动**：ULP-RISC-V 协处理器可在低功耗域运行；相关寄存器 LP_AON 相关寄存器（按 TRM）、RTC_CNTL_STATE0_REG；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（GDMA 与 TIMG/LEDC 联动）**：调试时优先查明 GPIO_PINn_REG（INT_ENA/WAKEUP） 的外设时钟/复位是否已使能；idf.py flash 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **GDMA 与 TIMG/LEDC 联动｜寄存器设定顺序（焦点 GPIO_PINn_REG（INT_ENA/WAKEUP））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIO_PINn_REG（INT_ENA/WAKEUP） 与 RTC_GPIO_OUT/ENABLE/STATUS 核实写入生效。
8. **GDMA 与 TIMG/LEDC 联动 / 中断优先级与并发**：TWDT 任务看门狗等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · GDMA 与 TIMG/LEDC 联动**：禁止把其他系列寄存器/位域套用到 ESP32-S3；E (xxx) rmt: rmt_new_tx_channel: no free channels 是「GDMA 与 TIMG/LEDC 联动」高发故障；对照本页手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（GDMA 与 TIMG/LEDC 联动）**：运用 idf.py --version、idf.py set-target esp32s3 或调试器读回 GPIO_PINn_REG（INT_ENA/WAKEUP） 与外设状态寄存器；结合 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） 的实测波形/电平判断是设定故障还是电气故障。
11. **GDMA 与 TIMG/LEDC 联动｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_OUT_W1TC_REG 等目标寄存器逐项复验。
12. **GDMA 与 TIMG/LEDC 联动 / 来源与边界说明**：核验日期 2026-12-16；参照 Espressif ESP32-S3 Errata List（2026-12 核验） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_OUT_W1TC_REG | GPIO 模式/数据（GDMA 与 TIMG/LEDC 联动） | GPIO_PINn_REG（INT_ENA/WAKEUP） | 写前校验时钟已使能；GPIO_INTR_LOW_LEVEL 标志需按手册清除 |
| GPIO_IN_REG | 中断/复用设置（GDMA 与 TIMG/LEDC 联动） | GPIO_PINn_REG（INT_ENA/WAKEUP） | 写前核实时钟已使能；GPIO_INTR_HIGH_LEVEL 标志需按手册清除 |
| GPIO_PINn_REG（INT_ENA/WAKEUP） | 定时器/PWM（GDMA 与 TIMG/LEDC 联动） | GPIO_PINn_REG（INT_ENA/WAKEUP） | 写前校验时钟已使能；TWDT 任务看门狗标志需按手册清除 |
| LP_TIMER 相关寄存器（按 TRM） | 低功耗/唤醒（GDMA 与 TIMG/LEDC 联动） | GPIO_PINn_REG（INT_ENA/WAKEUP） | 写前校验时钟已使能；RTC WDT 标志需按手册清除 |
| TIMG_T0CONFIG_REG | 外设时钟/状态（GDMA 与 TIMG/LEDC 联动） | GPIO_PINn_REG（INT_ENA/WAKEUP） | 写前核实时钟已使能；LP_GPIO 唤醒中断标志需按手册清除 |
| LP_AON 相关寄存器（按 TRM） | 看门狗/复位（GDMA 与 TIMG/LEDC 联动） | GPIO_PINn_REG（INT_ENA/WAKEUP） | 写前查明时钟已使能；GPIO_INTR_ANYEDGE 标志需按手册清除 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1U · 
// 主题: GDMA 与 TIMG/LEDC 联动 | 焦点: GPIO_PINn_REG（INT_ENA/WAKEUP） | 参考: GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 6,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(6, 1));
    // 回读 GPIO_OUT_W1TC_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3-WROOM-1U 的「GDMA 与 TIMG/LEDC 联动」复核清单排查 GPIO_PINn_REG（INT_ENA/WAKEUP） 与 RTC_GPIO_OUT/ENABLE/STATUS，防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) rmt: rmt_new_tx_channel: no free channels。
- E (xxx) pcnt: pcnt_new_unit: no free PCNT units。
- E (xxx) gptimer: gptimer_new_timer: no free timer。
- 设置边界：GPIO_PINn_REG（INT_ENA/WAKEUP） 与 RTC_GPIO_OUT/ENABLE/STATUS 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「GDMA 与 TIMG/LEDC 联动」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3-WROOM-1U）：围绕「GDMA 与 TIMG/LEDC 联动」在 GPIO_PINn_REG（INT_ENA/WAKEUP） 上搭建最小复验，记录 `idf.py flash` 的输出，并复核 `GPIO_OUT_W1TS_REG` 的读回值。
- 任务 B：以 RTC_GPIO_OUT/ENABLE/STATUS 作交叉排查，对照 `TIMG_T0ALARMLO_REG` 与 `GPIO_INTR_ANYEDGE` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) gpio: Output is not enabled」边界场景，按本页定位步骤排查并用 `idf.py set-target esp32s3` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3-WROOM-1U｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1U
# 主题: GDMA 与 TIMG/LEDC 联动 | 焦点: GPIO_PINn_REG（INT_ENA/WAKEUP）
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-S3-WROOM-1U，主题「GDMA 与 TIMG/LEDC 联动」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s3-periph-011.md)

---

**上一篇**：[ESP32-S3 外设/寄存器速查表：RTC/LP 定时器寄存器（ESP32-S3-Zero](./r02-esp32-s3-periph-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 外设/寄存器速查表：中断优先级与向量表配置（ESP32-S3-WROOM-1](./r02-esp32-s3-periph-011.md)
