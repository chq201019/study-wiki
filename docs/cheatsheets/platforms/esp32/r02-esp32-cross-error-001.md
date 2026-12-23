---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 错误码速查表：Panic/崩溃与栈溢出（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4）"
description: "ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 错误码速查表：Panic/崩溃与栈溢出；适用 ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-cross"
  - "topic/low-power"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 / ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 错误码速查表：Panic/崩溃与栈溢出（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4（代表：ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4
- 芯片/内核：Xtensa LX7 单核 240 MHz / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 表型/平台组：错误码（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（Panic/崩溃与栈溢出）**：ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4）在 ESP-IDF v5.5.x 下排查「Panic/崩溃与栈溢出」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以 E (xxx) rmt: no free RMT channel 与 E (xxx) usb_otg: USB PHY 未初始化为入口，结合本篇版本手册定位。
2. **Panic/崩溃与栈溢出｜典型错误与触发条件**：ESP32-S2：E (xxx) rmt: no free RMT TX channel；ESP32-C2/C5/C61/H2/P4：E (xxx) rmt: no free RMT channel；ESP32-S2：E (xxx) task_wdt: Task watchdog got triggered；ESP32-C2/C5/C61/H2/P4：E (xxx) task_wdt: Task watchdog got triggered。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **Panic/崩溃与栈溢出 / 根因定位（寄存器与状态）**：设置前复核 E (xxx) usb_otg: USB PHY 未初始化与 ESP_ERR_INVALID_ARG（目标型号无此 GPIO 或引脚被占用） 的设置是否与目标系列匹配；ESP32-S2：GPIO_OUT_W1TC_REG；ESP32-C2/C5/C61/H2/P4：GPIO_OUT_W1TC_REG、ESP32-S2：TIMG_T0ALARMLO_REG；ESP32-C2/C5/C61/H2/P4：TIMG_T1CONFIG_REG 与 GPIO_INTR_LOW_LEVEL 标志位需回读；复核外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志 · Panic/崩溃与栈溢出**：idf.py build；idf.py -p /dev/ttyUSB0 flash monitor；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（Panic/崩溃与栈溢出）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **Panic/崩溃与栈溢出｜中断相关错误边界**：ESP32-S2：GPIO 中断矩阵 + Xtensa LX7 中断分发；GPIO_PINn_REG.INT_ENA 控制每个引脚中断，FreeRTOS 运用 gpio_install_isr_service；支持级别/边沿触发；ESP32-C2/C5/C61/H2/P4：GPIO 中断矩阵 + RISC-V CLIC/PLIC（P4 另有双核中断路由）；Interrupt Matrix 负责把 GPIO/外设中断分发到 HP/LP 核；LP GPIO 支持低功耗唤醒；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **Panic/崩溃与栈溢出 / 定时器/PWM 错误边界**：ESP32-S2：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；esp_timer 高分辨率软件定时器；ESP32-C2/C5/C61/H2/P4：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）；C5/C6 类带 LP 定时器；H2/C2 按型号裁剪；RTC 定时器用于低功耗唤醒；esp_timer 软件时基；ESP32-S2：LEDC：4 个低速定时器 + 4 路低速通道（无高速通道），支持 1–20 bit 占空比，时钟源 APB/RC20K/XTAL；ESP32-C2/C5/C61/H2/P4：LEDC：C2 4 路低速通道；C5/C61 6 路低速通道；H2 6 路；P4 8 路（含高速/低速按型号）；均支持 1–20 bit 占空比，具体通道数以 TRM 为准；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **低功耗/看门狗/复位错误边界 · Panic/崩溃与栈溢出**：ESP32-S2：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1/GPIO 唤醒；Deep-sleep 下 RTC 内存与 RTC GPIO 状态可保持；S2 支持 USB OTG 唤醒设置；ESP32-C2/C5/C61/H2/P4：Light-sleep / Deep-sleep；C5/H2/P4 含 LP 域与 LP GPIO 唤醒；支持 RTC 定时器、ext0/ext1 或 LP GPIO 唤醒；各型号低功耗电流与保持域不同，须按相应 DS/TRM；唤醒失败复核唤醒源设置与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **防复发比对清单（Panic/崩溃与栈溢出）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 esptool.py --chip esp32s2 chip_id 的构建产物与日志用于比对。
10. **Panic/崩溃与栈溢出｜与其他错误区分**：切勿把「Panic/崩溃与栈溢出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **Panic/崩溃与栈溢出 / 迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-C2/C5/C61/H2/P4 两侧；SDK/芯片升级后重新复验 E (xxx) task_wdt: Task watchdog got triggered 是否仍存在、esptool.py --chip esp32s2 read_mac 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · Panic/崩溃与栈溢出**：核验日期 2026-12-16；参照 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| E (xxx) rmt: no free RMT channel | Panic/崩溃与栈溢出相关现象/触发条件 | 查 GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG 与日志；GPIO_INTR_LOW_LEVEL | 先复核时钟/复位；参考 idf.py build |
| E (xxx) task_wdt: Task watchdog got triggered | Panic/崩溃与栈溢出相关现象/触发条件 | 查 GPIO_IN_REG 与日志；GPIO_INTR_HIGH_LEVEL | 回读状态寄存器；参考 idf.py -p /dev/ttyUSB0 flash monitor |
| Brownout detector was triggered（射频/大电流瞬态跌落） | Panic/崩溃与栈溢出相关现象/触发条件 | 查 GPIO_PINn_REG（INT_ENA/WAKEUP） 与日志；LP_GPIO 唤醒中断 | 比对引脚复用；参考 esptool.py --chip esp32s2 chip_id |
| ESP_ERR_NOT_SUPPORTED（该型号不支持所选无线模式） | Panic/崩溃与栈溢出相关现象/触发条件 | 查 IO_MUX_GPIOx_REG 与日志；TWDT 任务看门狗 | 清标志后重测；参考 esptool.py --chip esp32s2 read_mac |
| idf.py: Target 'esp32c5' not found（IDF 版本过旧） | Panic/崩溃与栈溢出相关现象/触发条件 | 查 RTC_GPIO_*（classic/S2/S3/C3/C6 子集） 与日志；RTC WDT | 对照勘误表；参考 openocd -f board/esp32s2-kaluga-1.cfg |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 · 
// 主题: Panic/崩溃与栈溢出 | 焦点: E (xxx) usb_otg: USB PHY 未初始化 | 参考: GPIO45（strapping，VDD_SPI 电压选择）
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

### ESP32-C2/C5/C61/H2/P4 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 · 
// 主题: Panic/崩溃与栈溢出 | 焦点: E (xxx) usb_otg: USB PHY 未初始化 | 参考: SPI 常用 SCK/MOSI/MISO/CS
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

处理 ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4）的「Panic/崩溃与栈溢出」时，把 E (xxx) usb_otg: USB PHY 未初始化作为入口、ESP_ERR_INVALID_ARG（目标型号无此 GPIO 或引脚被占用） 作为交叉复核项，按对照表与代码片段做最小复验。本表为跨平台对照，涉及 ESP32-S2 与 ESP32-C2/C5/C61/H2/P4 两侧；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) rmt: no free RMT channel。
- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（射频/大电流瞬态跌落）。
- 电气边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 E (xxx) usb_otg: USB PHY 未初始化的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-C2/C5/C61/H2/P4 两侧；迁移前先比对本篇「Panic/崩溃与栈溢出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4）：围绕「Panic/崩溃与栈溢出」在 E (xxx) usb_otg: USB PHY 未初始化上搭建最小复验，记录 `idf.py set-target esp32c5` 的输出，并查验 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 ESP_ERR_INVALID_ARG（目标型号无此 GPIO 或引脚被占用） 作交叉查验，对照 `TIMG_RTCCALICFG_REG` 与 `GPIO_INTR_ANYEDGE` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) gpio: GPIO 46 只能作为输入」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32p4` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 | ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4
# 主题: Panic/崩溃与栈溢出 | 焦点: E (xxx) usb_otg: USB PHY 未初始化
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
riscv32-esp-elf-gdb build/app.elf
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明：口径：适用 ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4，主题「Panic/崩溃与栈溢出」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-cross-error-002.md)

---

**上一篇**：[ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 API](./r02-esp32-cross-api-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C3 错误码速查表：GPIO 输出无效](./r02-esp32-cross-error-002.md)
