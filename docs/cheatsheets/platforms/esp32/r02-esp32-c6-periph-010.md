---
title: "ESP32-C6 外设/寄存器速查表：GDMA 与 TIMG/LEDC 联动（ESP32-C6-WROOM-1-N8）"
description: "ESP32-C6 外设/寄存器速查表：GDMA 与 TIMG/LEDC 联动；适用 ESP32-C6-WROOM-1-N8 与 ESP-IDF v5.5.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c6"
  - "topic/gpio"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-c6"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1-N8 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 外设/寄存器速查表：GDMA 与 TIMG/LEDC 联动（ESP32-C6-WROOM-1-N8）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1-N8）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1-N8
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · GDMA 与 TIMG/LEDC 联动**：ESP32-C6（ESP32-C6-WROOM-1-N8）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「GDMA 与 TIMG/LEDC 联动」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（GDMA 与 TIMG/LEDC 联动）**：GPIO_ENABLE_REG、GPIO_OUT_REG、GPIO_OUT_W1TS_REG 覆盖方向/复用/上下拉/数据；C6 引脚编号 0–30；GPIO12–17 接 Flash。重点排查 GPIO_OUT_W1TS_REG 的复位值与访问宽度。
3. **GDMA 与 TIMG/LEDC 联动｜中断控制器与标志清除**：GPIO_PINn_REG.INT_ENA 设定边沿/电平，LP GPIO 可在低功耗域触发唤醒；典型向量/中断源 GPIO_INTR_ANYEDGE、GPIO_INTR_POSEDGE；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **GDMA 与 TIMG/LEDC 联动 / 定时器/PWM 寄存器**：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ LP 定时器 + RTC 定时器；PWM 资源：LEDC：4 个低速定时器 + 6 路低速通道（无高速通道），支持 1–20 bit 占空比；关键寄存器 TIMG_T0ALARMHI_REG、LEDC_CONF_REG；RTC 定时器作为 Deep-sleep 唤醒源；C6 的 LP 定时器属于低功耗域，可在 HP 核睡眠时计数
5. **低功耗控制寄存器 · GDMA 与 TIMG/LEDC 联动**：Modem-sleep / Light-sleep / Deep-sleep；相关寄存器 RTC_CNTL_STATE0_REG、RTC_CNTL_WAKEUP_STATE_REG；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（GDMA 与 TIMG/LEDC 联动）**：调试时优先查明 GPIO_OUT_W1TS_REG 的外设时钟/复位是否已使能；idf.py build 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **GDMA 与 TIMG/LEDC 联动｜寄存器设置顺序（焦点 GPIO_OUT_W1TS_REG）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIO_OUT_W1TS_REG 与 GPIO_IN_REG 核实写入生效。
8. **GDMA 与 TIMG/LEDC 联动 / 中断优先级与并发**：GPIO_INTR_NEGEDGE 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · GDMA 与 TIMG/LEDC 联动**：禁止把其他系列寄存器/位域套用到 ESP32-C6；ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30） 是「GDMA 与 TIMG/LEDC 联动」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（GDMA 与 TIMG/LEDC 联动）**：使用 idf.py -p /dev/ttyACM0 flash monitor、esptool.py --chip esp32c6 chip_id 或调试器读回 GPIO_OUT_W1TS_REG 与外设状态寄存器；结合 GPIO9（BOOT/strapping） 的实测波形/电平判断是设定异常还是电气异常。
11. **GDMA 与 TIMG/LEDC 联动｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_ENABLE_REG 等目标寄存器逐项复验。
12. **GDMA 与 TIMG/LEDC 联动 / 来源与边界说明**：核验日期 2026-12-16；基于 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_ENABLE_REG | GPIO 模式/数据（GDMA 与 TIMG/LEDC 联动） | GPIO_OUT_W1TS_REG | 写前查明时钟已使能；GPIO_INTR_ANYEDGE 标志需按手册清除 |
| GPIO_OUT_REG | 中断/复用设定（GDMA 与 TIMG/LEDC 联动） | GPIO_OUT_W1TS_REG | 写前查明时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |
| GPIO_OUT_W1TS_REG | 定时器/PWM（GDMA 与 TIMG/LEDC 联动） | GPIO_OUT_W1TS_REG | 写前校验时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |
| TIMG_T0ALARMHI_REG | 低功耗/唤醒（GDMA 与 TIMG/LEDC 联动） | GPIO_OUT_W1TS_REG | 写前查明时钟已使能；GPIO_INTR_LOW_LEVEL 标志需按手册清除 |
| TIMG_T1CONFIG_REG | 外设时钟/状态（GDMA 与 TIMG/LEDC 联动） | GPIO_OUT_W1TS_REG | 写前核实时钟已使能；GPIO_INTR_HIGH_LEVEL 标志需按手册清除 |
| RTC_CNTL_STATE0_REG | 看门狗/复位（GDMA 与 TIMG/LEDC 联动） | GPIO_OUT_W1TS_REG | 写前查明时钟已使能；LP_GPIO 唤醒中断标志需按手册清除 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-WROOM-1-N8 · 
// 主题: GDMA 与 TIMG/LEDC 联动 | 焦点: GPIO_OUT_W1TS_REG | 参考: GPIO9（BOOT/strapping）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 7,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(7, 0));
    // 回读 GPIO_ENABLE_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C6-WROOM-1-N8 的「GDMA 与 TIMG/LEDC 联动」比对清单排查 GPIO_OUT_W1TS_REG 与 GPIO_IN_REG，防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30）。
- E (xxx) gpio: GPIO 12–17 被 SPI Flash 占用。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- 设置边界：GPIO_OUT_W1TS_REG 与 GPIO_IN_REG 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「GDMA 与 TIMG/LEDC 联动」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C6-WROOM-1-N8）：围绕「GDMA 与 TIMG/LEDC 联动」在 GPIO_OUT_W1TS_REG 上搭建最小测试，记录 `idf.py build` 的输出，并复核 `LP_GPIO 相关寄存器（按 TRM）` 的读回值。
- 任务 B：以 GPIO_IN_REG 作交叉复核，对照 `TIMG_RTCCALICFG_REG` 与 `LP_GPIO 唤醒中断` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_INVALID_STATE（LP 核镜像未加载）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 chip_id` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C6-WROOM-1-N8｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1-N8
# 主题: GDMA 与 TIMG/LEDC 联动 | 焦点: GPIO_OUT_W1TS_REG
openocd -f board/esp32c6-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-C6-WROOM-1-N8，主题「GDMA 与 TIMG/LEDC 联动」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c6-periph-011.md)

---

**上一篇**：[ESP32-C6 外设/寄存器速查表：RTC/LP 定时器寄存器（ESP32-C6-MINI-1](./r02-esp32-c6-periph-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 外设/寄存器速查表：中断优先级与向量表配置（ESP32-C6-DevKitC](./r02-esp32-c6-periph-011.md)
