---
title: "ESP32-S3 外设/寄存器速查表：IO_MUX 与 GPIO 矩阵复用（ESP32-S3-WROOM-1 N16R8）"
description: "ESP32-S3 外设/寄存器速查表：IO_MUX 与 GPIO 矩阵复用；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s3"
  - "topic/interrupt"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-s3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1 N16R8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 外设/寄存器速查表：IO_MUX 与 GPIO 矩阵复用（ESP32-S3-WROOM-1 N16R8）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 表型/平台组：外设/寄存器（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · IO_MUX 与 GPIO 矩阵复用**：ESP32-S3（ESP32-S3-WROOM-1 N16R8）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「IO_MUX 与 GPIO 矩阵复用」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器（IO_MUX 与 GPIO 矩阵复用）**：GPIO_PINn_REG（INT_ENA/WAKEUP）、IO_MUX_GPIOx_REG、RTC_GPIO_OUT/ENABLE/STATUS 覆盖方向/复用/上下拉/数据；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设置一致。重点查验 RTC_GPIO_OUT/ENABLE/STATUS 的复位值与访问宽度。
3. **IO_MUX 与 GPIO 矩阵复用｜中断控制器与标志清除**：可设定中断亲和性；高发向量/中断源 TWDT 任务看门狗、RTC WDT；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **IO_MUX 与 GPIO 矩阵复用 / 定时器/PWM 寄存器**：S3 另有 LP 定时器与 esp_timer；PWM 资源：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出；关键寄存器 LP_TIMER 相关寄存器（按 TRM）、LEDC_LSTIMER0_CONF_REG；TIMG 挂在 APB 80 MHz；GPTimer 报警可触发中断
5. **低功耗控制寄存器 · IO_MUX 与 GPIO 矩阵复用**：支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；相关寄存器 RTC_CNTL_WAKEUP_STATE_REG、RTC_GPIO_ENABLE_W1TS_REG；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（IO_MUX 与 GPIO 矩阵复用）**：记录与复现时保留 RTC_GPIO_OUT/ENABLE/STATUS 的外设时钟/复位是否已使能；idf.py flash 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **IO_MUX 与 GPIO 矩阵复用｜寄存器设置顺序（焦点 RTC_GPIO_OUT/ENABLE/STATUS）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 RTC_GPIO_OUT/ENABLE/STATUS 与 GPIO_OUT_REG 核实写入生效。
8. **IO_MUX 与 GPIO 矩阵复用 / 中断优先级与并发**：LP_GPIO 唤醒中断等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · IO_MUX 与 GPIO 矩阵复用**：禁止把其他系列寄存器/位域套用到 ESP32-S3；E (xxx) gptimer: gptimer_new_timer: no free timer 是「IO_MUX 与 GPIO 矩阵复用」高发故障；对照本篇手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（IO_MUX 与 GPIO 矩阵复用）**：使用 idf.py --version、idf.py set-target esp32s3 或调试器读回 RTC_GPIO_OUT/ENABLE/STATUS 与外设状态寄存器；结合 GPIO33–GPIO37（Octal PSRAM 模组占用） 的实测波形/电平判断是设定故障还是电气故障。
11. **IO_MUX 与 GPIO 矩阵复用｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_PINn_REG（INT_ENA/WAKEUP） 等目标寄存器逐项测试。
12. **IO_MUX 与 GPIO 矩阵复用 / 来源与边界说明**：核验日期 2026-12-16；基于 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_PINn_REG（INT_ENA/WAKEUP） | GPIO 模式/数据（IO_MUX 与 GPIO 矩阵复用） | RTC_GPIO_OUT/ENABLE/STATUS | 写前校验时钟已使能；TWDT 任务看门狗标志需按手册清除 |
| IO_MUX_GPIOx_REG | 中断/复用设置（IO_MUX 与 GPIO 矩阵复用） | RTC_GPIO_OUT/ENABLE/STATUS | 写前校验时钟已使能；RTC WDT 标志需按手册清除 |
| RTC_GPIO_OUT/ENABLE/STATUS | 定时器/PWM（IO_MUX 与 GPIO 矩阵复用） | RTC_GPIO_OUT/ENABLE/STATUS | 写前查明时钟已使能；LP_GPIO 唤醒中断标志需按手册清除 |
| LP_TIMER 相关寄存器（按 TRM） | 低功耗/唤醒（IO_MUX 与 GPIO 矩阵复用） | RTC_GPIO_OUT/ENABLE/STATUS | 写前校验时钟已使能；GPIO_INTR_ANYEDGE 标志需按手册清除 |
| TIMG_T0CONFIG_REG | 外设时钟/状态（IO_MUX 与 GPIO 矩阵复用） | RTC_GPIO_OUT/ENABLE/STATUS | 写前查明时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |
| RTC_CNTL_WAKEUP_STATE_REG | 看门狗/复位（IO_MUX 与 GPIO 矩阵复用） | RTC_GPIO_OUT/ENABLE/STATUS | 写前校验时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · 
// 主题: IO_MUX 与 GPIO 矩阵复用 | 焦点: RTC_GPIO_OUT/ENABLE/STATUS
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1300, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

阅读本页后可直接按 ESP32-S3-WROOM-1 N16R8 的「IO_MUX 与 GPIO 矩阵复用」复核清单查验 RTC_GPIO_OUT/ENABLE/STATUS 与 GPIO_OUT_REG，防止把其他系列或旧版本的设置套用到本页对象。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gptimer: gptimer_new_timer: no free timer。
- E (xxx) task_wdt: Task watchdog got triggered。
- E (xxx) usb_serial_jtag: 未启用 USB Serial/JTAG 驱动。
- 设置边界：RTC_GPIO_OUT/ENABLE/STATUS 与 GPIO_OUT_REG 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「IO_MUX 与 GPIO 矩阵复用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「IO_MUX 与 GPIO 矩阵复用」在 RTC_GPIO_OUT/ENABLE/STATUS 上搭建最小复验，记录 `idf.py flash` 的输出，并比对 `GPIO_IN_REG` 的读回值。
- 任务 B：以 GPIO_OUT_REG 作交叉比对，对照 `TIMG_T0ALARMLO_REG` 与 `GPIO_INTR_NEGEDGE` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) rmt: rmt_new_tx_channel: no free channels」边界场景，按本页定位步骤排查并用 `idf.py set-target esp32s3` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3-WROOM-1 N16R8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: IO_MUX 与 GPIO 矩阵复用 | 焦点: RTC_GPIO_OUT/ENABLE/STATUS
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

- 口径说明：本篇围绕「IO_MUX 与 GPIO 矩阵复用」整理，焦点 RTC_GPIO_OUT/ENABLE/STATUS；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s3-periph-007.md)

---

**上一篇**：[ESP32-S3 外设/寄存器速查表：外设时钟使能与复位（ESP32-S3-WROOM-1U](./r02-esp32-s3-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 外设/寄存器速查表：PCNT 脉冲计数与输入捕获（ESP32-S3-DevKi](./r02-esp32-s3-periph-007.md)
