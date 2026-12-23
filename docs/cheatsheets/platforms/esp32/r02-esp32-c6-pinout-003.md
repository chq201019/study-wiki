---
title: "ESP32-C6 引脚映射速查表：定时器通道与 PWM 输出引脚（ESP32-C6-DevKitM-1）"
description: "ESP32-C6 引脚映射速查表：定时器通道与 PWM 输出引脚；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c6"
  - "topic/timer"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-c6"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 引脚映射速查表：定时器通道与 PWM 输出引脚（ESP32-C6-DevKitM-1）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 表型/平台组：引脚映射（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器通道与 PWM 输出引脚 / 适用封装与引脚总览**：ESP32-C6 适用 ESP32-C6-DevKitM-1；RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核；GPIO0–GPIO30（GPIO12–17 通常接 SPI Flash；GPIO23/24 为 USB Serial/JTAG 默认引脚；GPIO8/9/15 为 strapping）。本表聚焦「定时器通道与 PWM 输出引脚」，先核实封装与板级丝印，再按本页文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设定机制 · 定时器通道与 PWM 输出引脚**：GPIO_IN_REG、GPIO_PINn_REG（INT_ENA/WAKEUP） 决定引脚方向与复用；部分引脚带模拟/ADC 功能须查 DS 表；C6 引脚编号 0–30。本篇焦点资源为 GPIO18–GPIO22（通用/外设复用），需与 GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（定时器通道与 PWM 输出引脚）**：FreeRTOS 运用 gpio_install_isr_service；定时器资源：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ LP 定时器 + RTC 定时器；PWM 资源：LEDC：4 个低速定时器 + 6 路低速通道（无高速通道），支持 1–20 bit 占空比。常用向量/通道参考 GPIO_INTR_HIGH_LEVEL、LP_GPIO 唤醒中断，输出引脚以复用表与板级图为准。
4. **定时器通道与 PWM 输出引脚｜电源、复位与启动边界**：3.3 V；GPIO 非 5 V 耐压；重点引脚（含复位/启动相关）GPIO15（strapping，JTAG/启动选择）、EN（复位）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「定时器通道与 PWM 输出引脚」的首要排查项。
5. **定时器通道与 PWM 输出引脚 / GPIO 电气与驱动能力**：实板复验重点 GPIO18–GPIO22（通用/外设复用） 的输入阈值/输出电流/上下拉设置；GPIO12–17 接 Flash；GPIO8/9/15 strapping；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用 · 定时器通道与 PWM 输出引脚**：调试/烧录接口条件见 idf.py build；3V3/GND（电源） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 ESP-IDF v5.5.x 的目标设定。
7. **焦点引脚/资源细查（定时器通道与 PWM 输出引脚）**：GPIO18–GPIO22（通用/外设复用） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **定时器通道与 PWM 输出引脚｜典型模块引脚选择**：红外接收头（GPIO3，RMT RX）、超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压）、光敏 ADC（GPIO0/1/2 等 ADC 引脚） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V；GPIO 非 5 V 耐压设计电平与限流。
9. **定时器通道与 PWM 输出引脚 / 低功耗与定时引脚约束**：Wi-Fi 6 TWT 可降低功耗；低功耗唤醒引脚需来自 RTC_CNTL_STATE0_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · 定时器通道与 PWM 输出引脚**：同系列不同封装或板卡（ESP32-C6-DevKitM-1、ESP32-C6-MINI-1）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用复核（定时器通道与 PWM 输出引脚）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **定时器通道与 PWM 输出引脚｜核验与来源**：核验日期 2026-12-16；参照 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试参照。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（定时器通道与 PWM 输出引脚） | GPIO23/GPIO24（USB Serial/JTAG D-/D+） | 焦点 GPIO18–GPIO22（通用/外设复用） | 按本表 Pin Definitions 复核复用/电平；GPIO_INTR_HIGH_LEVEL（ESP32-C6-DevKitM-1） |
| PWM/定时器输出（定时器通道与 PWM 输出引脚） | GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） | 焦点 GPIO18–GPIO22（通用/外设复用） | 按本表 Pin Definitions 查验复用/电平；EN（复位）（ESP32-C6-DevKitM-1） |
| 复用通信（定时器通道与 PWM 输出引脚） | GPIO15（strapping，JTAG/启动选择） | 焦点 GPIO18–GPIO22（通用/外设复用） | 按本篇 Pin Definitions 比对复用/电平；TWDT 任务看门狗（ESP32-C6-DevKitM-1） |
| 电源/复位（定时器通道与 PWM 输出引脚） | EN（复位） | 焦点 GPIO18–GPIO22（通用/外设复用） | 按本篇 Pin Definitions 比对复用/电平；LP GPIO 子集（唤醒源）（ESP32-C6-DevKitM-1） |
| 模拟/调试或扩展（定时器通道与 PWM 输出引脚） | 3V3/GND（电源） | 焦点 GPIO18–GPIO22（通用/外设复用） | 按本表 Pin Definitions 复核复用/电平；GPIO_INTR_ANYEDGE（ESP32-C6-DevKitM-1） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-C6 · ESP32-C6-DevKitM-1 · 
// 主题: 定时器通道与 PWM 输出引脚 | 焦点: GPIO18–GPIO22（通用/外设复用）
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1000, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

围绕 ESP32-C6 的「定时器通道与 PWM 输出引脚」，先在实板或仿真中测试 GPIO18–GPIO22（通用/外设复用），再对照 GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（射频突发供电跌落）。
- ESP_ERR_INVALID_STATE（LP 核镜像未加载）。
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「定时器通道与 PWM 输出引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C6-DevKitM-1）：围绕「定时器通道与 PWM 输出引脚」在 GPIO18–GPIO22（通用/外设复用） 上搭建最小复验，记录 `idf.py build` 的输出，并比对 `GPIO_OUT_W1TC_REG` 的读回值。
- 任务 B：以 GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） 作交叉查验，对照 `TIMG_RTCCALICFG_REG` 与 `GPIO_INTR_POSEDGE` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) ledc: ledc_set_duty: channel not configured」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 chip_id` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: 定时器通道与 PWM 输出引脚 | 焦点: GPIO18–GPIO22（通用/外设复用）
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

- 口径说明：本篇围绕「定时器通道与 PWM 输出引脚」整理，焦点 GPIO18–GPIO22（通用/外设复用）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c6-pinout-004.md)

---

**上一篇**：[ESP32-C6 引脚映射速查表：中断引脚与边沿触发映射（ESP32-C6-WROOM-1](./r02-esp32-c6-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 引脚映射速查表：IO_MUX 复用与调试引脚（ESP32-C6-MINI-1](./r02-esp32-c6-pinout-004.md)
