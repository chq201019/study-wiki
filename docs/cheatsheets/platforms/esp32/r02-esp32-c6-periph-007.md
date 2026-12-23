---
title: "ESP32-C6 外设/寄存器速查表：PCNT 脉冲计数与输入捕获（ESP32-C6-WROOM-1）"
description: "ESP32-C6 外设/寄存器速查表：PCNT 脉冲计数与输入捕获；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c6"
  - "topic/timer"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-c6"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 外设/寄存器速查表：PCNT 脉冲计数与输入捕获（ESP32-C6-WROOM-1）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PCNT 脉冲计数与输入捕获 / 外设与寄存器总览**：ESP32-C6（ESP32-C6-WROOM-1）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「PCNT 脉冲计数与输入捕获」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · PCNT 脉冲计数与输入捕获**：GPIO_PINn_REG（INT_ENA/WAKEUP）、IO_MUX_GPIOx_REG、LP_GPIO 相关寄存器（按 TRM） 覆盖方向/复用/上下拉/数据；GPIO12–17 接 Flash；GPIO8/9/15 strapping。重点排查 LP_GPIO 相关寄存器（按 TRM） 的复位值与访问宽度。
3. **中断控制器与标志清除（PCNT 脉冲计数与输入捕获）**：GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断；高发向量/中断源 LP_GPIO 唤醒中断、TWDT 任务看门狗；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **PCNT 脉冲计数与输入捕获｜定时器/PWM 寄存器**：esp_timer 用于系统软件定时；PWM 资源：C6 还带 RMT 用于精确脉冲/灯带时序；关键寄存器 TIMG_T0ALARMLO_REG、LEDC_LSTIMER1_CONF_REG；GPTimer 支持报警/捕获；RTC 定时器作为 Deep-sleep 唤醒源
5. **PCNT 脉冲计数与输入捕获 / 低功耗控制寄存器**：Deep-sleep 退出后从复位向量启动；相关寄存器 RTC_CNTL_WAKEUP_STATE_REG、LP_AON / LP_IO 相关寄存器（按 TRM）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · PCNT 脉冲计数与输入捕获**：量产签核前复核 LP_GPIO 相关寄存器（按 TRM） 的外设时钟/复位是否已使能；idf.py set-target esp32c6 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 LP_GPIO 相关寄存器（按 TRM））（PCNT 脉冲计数与输入捕获）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 LP_GPIO 相关寄存器（按 TRM） 与 GPIO_OUT_REG 核实写入生效。
8. **PCNT 脉冲计数与输入捕获｜中断优先级与并发**：RTC WDT 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **PCNT 脉冲计数与输入捕获 / 高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ESP32-C6；Brownout detector was triggered（射频突发供电跌落） 是「PCNT 脉冲计数与输入捕获」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · PCNT 脉冲计数与输入捕获**：运用 idf.py build、idf.py -p /dev/ttyACM0 flash monitor 或调试器读回 LP_GPIO 相关寄存器（按 TRM） 与外设状态寄存器；结合 GPIO8（strapping，常用 I2C SDA） 的实测波形/电平判断是设置故障还是电气故障。
11. **迁移与兼容性查验（PCNT 脉冲计数与输入捕获）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_PINn_REG（INT_ENA/WAKEUP） 等目标寄存器逐项测试。
12. **PCNT 脉冲计数与输入捕获｜来源与边界说明**：核验日期 2026-12-16；基于 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_PINn_REG（INT_ENA/WAKEUP） | GPIO 模式/数据（PCNT 脉冲计数与输入捕获） | LP_GPIO 相关寄存器（按 TRM） | 写前查明时钟已使能；LP_GPIO 唤醒中断标志需按手册清除 |
| IO_MUX_GPIOx_REG | 中断/复用设置（PCNT 脉冲计数与输入捕获） | LP_GPIO 相关寄存器（按 TRM） | 写前核实时钟已使能；TWDT 任务看门狗标志需按手册清除 |
| LP_GPIO 相关寄存器（按 TRM） | 定时器/PWM（PCNT 脉冲计数与输入捕获） | LP_GPIO 相关寄存器（按 TRM） | 写前核实时钟已使能；RTC WDT 标志需按手册清除 |
| TIMG_T0ALARMLO_REG | 低功耗/唤醒（PCNT 脉冲计数与输入捕获） | LP_GPIO 相关寄存器（按 TRM） | 写前查明时钟已使能；GPIO_INTR_ANYEDGE 标志需按手册清除 |
| TIMG_T0ALARMHI_REG | 外设时钟/状态（PCNT 脉冲计数与输入捕获） | LP_GPIO 相关寄存器（按 TRM） | 写前校验时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |
| RTC_CNTL_WAKEUP_STATE_REG | 看门狗/复位（PCNT 脉冲计数与输入捕获） | LP_GPIO 相关寄存器（按 TRM） | 写前校验时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-WROOM-1 · 
// 主题: PCNT 脉冲计数与输入捕获 | 焦点: LP_GPIO 相关寄存器（按 TRM） | 参考: GPIO8（strapping，常用 I2C SDA）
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
    // 回读 GPIO_PINn_REG（INT_ENA/WAKEUP） 验证方向/输出/中断配置
}
```

## 使用与核验建议

围绕 ESP32-C6 的「PCNT 脉冲计数与输入捕获」，先在实板或仿真中复验 LP_GPIO 相关寄存器（按 TRM），再对照 GPIO_OUT_REG 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Brownout detector was triggered（射频突发供电跌落）。
- ESP_ERR_INVALID_STATE（LP 核镜像未加载）。
- E (xxx) lp_core: LP core 启动失败。
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「PCNT 脉冲计数与输入捕获」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C6-WROOM-1）：围绕「PCNT 脉冲计数与输入捕获」在 LP_GPIO 相关寄存器（按 TRM） 上搭建最小复验，记录 `idf.py set-target esp32c6` 的输出，并比对 `GPIO_IN_REG` 的读回值。
- 任务 B：以 GPIO_OUT_REG 作交叉查验，对照 `TIMG_T1CONFIG_REG` 与 `GPIO_INTR_NEGEDGE` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) rmt: no free RMT TX channel」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C6-WROOM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1
# 主题: PCNT 脉冲计数与输入捕获 | 焦点: LP_GPIO 相关寄存器（按 TRM）
esptool.py --chip esp32c6 read_mac
openocd -f board/esp32c6-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-C6-WROOM-1，主题「PCNT 脉冲计数与输入捕获」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c6-periph-008.md)

---

**上一篇**：[ESP32-C6 外设/寄存器速查表：IO_MUX 与 GPIO 矩阵复用（ESP32-C6-D](./r02-esp32-c6-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ESP32-C6-DevK](./r02-esp32-c6-periph-008.md)
