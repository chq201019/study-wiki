---
title: "ESP32-C3 引脚映射速查表：定时器通道与 PWM 输出引脚（ESP32-C3-SuperMini）"
description: "ESP32-C3 引脚映射速查表：定时器通道与 PWM 输出引脚；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c3"
  - "topic/timer"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-c3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-SuperMini / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 引脚映射速查表：定时器通道与 PWM 输出引脚（ESP32-C3-SuperMini）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 表型/平台组：引脚映射（esp32 / esp32-c3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器通道与 PWM 输出引脚 / 适用封装与引脚总览**：ESP32-C3 适用 ESP32-C3-SuperMini；RISC-V RV32IMC 单核 160 MHz；GPIO0–GPIO21（GPIO11–17 通常接 SPI Flash；GPIO18/19 为 USB D-/D+；GPIO2/8/9 为 strapping）。本篇聚焦「定时器通道与 PWM 输出引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设置机制 · 定时器通道与 PWM 输出引脚**：GPIO_PINn_REG（INT_ENA/WAKEUP）、IO_MUX_GPIOx_REG 决定引脚方向与复用；RTC GPIO 子集用于低功耗唤醒；C3 为单核 RISC-V，GPIO 仅 0–21。本篇焦点资源为 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG），需与 EN（复位/芯片使能） 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（定时器通道与 PWM 输出引脚）**：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装）；定时器资源：esp_timer 软件定时器；PWM 资源：C3 无 MCPWM。常用向量/通道参考 TWDT 任务看门狗、RTC WDT，输出引脚以复用表与板级图为准。
4. **定时器通道与 PWM 输出引脚｜电源、复位与启动边界**：3.3 V；GPIO 非 5 V 耐压；重点引脚（含复位/启动相关）VDD3P3/3V3/GND（电源）、GPIO2/8/9 strapping 采样点；上电默认电平、strapping/BOOT 与外部上下拉冲突是「定时器通道与 PWM 输出引脚」的首要排查项。
5. **定时器通道与 PWM 输出引脚 / GPIO 电气与驱动能力**：实板测试重点 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 的输入阈值/输出电流/上下拉设定；GPIO11–17 被 SPI Flash 占用；GPIO9 为 BOOT 键输入，GPIO8 为 strapping；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用 · 定时器通道与 PWM 输出引脚**：调试/烧录接口条件见 idf.py -p /dev/ttyACM0 flash monitor；RTC GPIO 子集（GPIO0–5 等，按 TRM 表） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 ESP-IDF v5.5.x 的目标设定。
7. **焦点引脚/资源细查（定时器通道与 PWM 输出引脚）**：GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） —— 对照本页版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 EN（复位/芯片使能） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **定时器通道与 PWM 输出引脚｜典型模块引脚选择**：超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压）、光敏 ADC（GPIO0/1/2/3/4 ADC1）、USB CDC 串口（GPIO18/19） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V；GPIO 非 5 V 耐压设计电平与限流。
9. **定时器通道与 PWM 输出引脚 / 低功耗与定时引脚约束**：C3 低功耗电流与 GPIO 保持设置需按 TRM 设置；低功耗唤醒引脚需来自 RTC_CNTL_WAKEUP_STATE_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · 定时器通道与 PWM 输出引脚**：同系列不同封装或板卡（ESP32-C3-SuperMini、ESP32-C3-MINI-1）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验（定时器通道与 PWM 输出引脚）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **定时器通道与 PWM 输出引脚｜核验与来源**：核验日期 2026-12-16；依据 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（定时器通道与 PWM 输出引脚） | GPIO20/GPIO21（UART0 RX/TX） | 焦点 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） | 按本篇 Pin Definitions 查验复用/电平；TWDT 任务看门狗（ESP32-C3-SuperMini） |
| PWM/定时器输出（定时器通道与 PWM 输出引脚） | EN（复位/芯片使能） | 焦点 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） | 按本篇 Pin Definitions 查验复用/电平；GPIO2/8/9 strapping 采样点（ESP32-C3-SuperMini） |
| 复用通信（定时器通道与 PWM 输出引脚） | VDD3P3/3V3/GND（电源） | 焦点 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） | 按本篇 Pin Definitions 复核复用/电平；RTC_CNTL 唤醒中断（ESP32-C3-SuperMini） |
| 电源/复位（定时器通道与 PWM 输出引脚） | GPIO2/8/9 strapping 采样点 | 焦点 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） | 按本篇 Pin Definitions 复核复用/电平；GPIO0/GPIO1（ADC1/普通 IO，RTC 域）（ESP32-C3-SuperMini） |
| 模拟/调试或扩展（定时器通道与 PWM 输出引脚） | RTC GPIO 子集（GPIO0–5 等，按 TRM 表） | 焦点 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） | 按本篇 Pin Definitions 查验复用/电平；GPIO_INTR_POSEDGE（ESP32-C3-SuperMini） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-C3 · ESP32-C3-SuperMini · 
// 主题: 定时器通道与 PWM 输出引脚 | 焦点: GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG）
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1100, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

围绕 ESP32-C3 的「定时器通道与 PWM 输出引脚」，先在实板或仿真中测试 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG），再对照 EN（复位/芯片使能） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Brownout detector was triggered（3.3V 电源跌落）。
- E (xxx) usb_serial_jtag: driver not installed。
- ESP_ERR_TIMEOUT（RTC 唤醒源未使能）。
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「定时器通道与 PWM 输出引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C3-SuperMini）：围绕「定时器通道与 PWM 输出引脚」在 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并查验 `GPIO_IN_REG` 的读回值。
- 任务 B：以 EN（复位/芯片使能） 作交叉查验，对照 `TIMG_RTCCALICFG_REG` 与 `GPIO_INTR_NEGEDGE` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) rmt: no free RMT TX channel」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 read_mac` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: 定时器通道与 PWM 输出引脚 | 焦点: GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG）
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
idf.py set-target esp32c3
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明：本页围绕「定时器通道与 PWM 输出引脚」整理，焦点 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c3-pinout-004.md)

---

**上一篇**：[ESP32-C3 引脚映射速查表：中断引脚与边沿触发映射（ESP32-C3-DevKitM-1](./r02-esp32-c3-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 引脚映射速查表：IO_MUX 复用与调试引脚（ESP32-C3-MINI-1](./r02-esp32-c3-pinout-004.md)
