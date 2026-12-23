---
title: "ESP32-C6 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（ESP32-C6-WROOM-1）"
description: "ESP32-C6 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c6"
  - "topic/interrupt"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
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

# ESP32-C6 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（ESP32-C6-WROOM-1）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 表型/平台组：引脚映射（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB/SWD/JTAG/ISP 调试接口｜适用封装与引脚总览**：ESP32-C6 适用 ESP32-C6-WROOM-1；RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核；GPIO0–GPIO30（GPIO12–17 通常接 SPI Flash；GPIO23/24 为 USB Serial/JTAG 默认引脚；GPIO8/9/15 为 strapping）。本表聚焦「USB/SWD/JTAG/ISP 调试接口」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **USB/SWD/JTAG/ISP 调试接口 / 复用与方向设定机制**：GPIO_OUT_W1TC_REG、GPIO_IN_REG 决定引脚方向与复用；GPIO12–17 接 Flash；GPIO8/9/15 strapping。本篇焦点资源为 GPIO9（BOOT/strapping），需与 GPIO12–GPIO17（SPI Flash 占用） 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · USB/SWD/JTAG/ISP 调试接口**：FreeRTOS 运用 gpio_install_isr_service；定时器资源：esp_timer 用于系统软件定时；PWM 资源：C6 还带 RMT 用于精确脉冲/灯带时序。常用向量/通道参考 GPIO_INTR_LOW_LEVEL、GPIO_INTR_HIGH_LEVEL，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（USB/SWD/JTAG/ISP 调试接口）**：3.3 V；GPIO 非 5 V 耐压；重点引脚（含复位/启动相关）GPIO18–GPIO22（通用/外设复用）、GPIO23/GPIO24（USB Serial/JTAG D-/D+）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「USB/SWD/JTAG/ISP 调试接口」的首要排查项。
5. **USB/SWD/JTAG/ISP 调试接口｜GPIO 电气与驱动能力**：写代码前先锁定 GPIO9（BOOT/strapping） 的输入阈值/输出电流/上下拉设定；支持 LP GPIO 与 HP GPIO 域划分，低功耗唤醒设定要区分 LP_IO 与 HP_IO；部分引脚带模拟/ADC 功能须查 DS 表；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **USB/SWD/JTAG/ISP 调试接口 / 调试、烧录与启动复用**：调试/烧录接口条件见 esptool.py --chip esp32c6 read_mac；GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 ESP-IDF v5.5.x 的目标设定。
7. **焦点引脚/资源细查 · USB/SWD/JTAG/ISP 调试接口**：GPIO9（BOOT/strapping） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO12–GPIO17（SPI Flash 占用） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（USB/SWD/JTAG/ISP 调试接口）**：LP 唤醒按键（LP GPIO，低功耗域）、按键（GPIO9 为 BOOT，功能键选 GPIO3）、PWM 调光 LED（GPIO4，LEDC） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V；GPIO 非 5 V 耐压设计电平与限流。
9. **USB/SWD/JTAG/ISP 调试接口｜低功耗与定时引脚约束**：Deep-sleep 退出后从复位向量启动；低功耗唤醒引脚需来自 RTC_CNTL_DIG_ISO_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **USB/SWD/JTAG/ISP 调试接口 / 封装/板卡/版本差异**：同系列不同封装或板卡（ESP32-C6-WROOM-1、ESP32-C6-DevKitM-1）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查 · USB/SWD/JTAG/ISP 调试接口**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源（USB/SWD/JTAG/ISP 调试接口）**：核验日期 2026-12-16；参照 Espressif ESP32-C6 Errata List（2026-12 核验） 与 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验参照。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（USB/SWD/JTAG/ISP 调试接口） | GPIO10/GPIO11（通用 IO） | 焦点 GPIO9（BOOT/strapping） | 按本表 Pin Definitions 比对复用/电平；GPIO_INTR_LOW_LEVEL（ESP32-C6-WROOM-1） |
| PWM/定时器输出（USB/SWD/JTAG/ISP 调试接口） | GPIO12–GPIO17（SPI Flash 占用） | 焦点 GPIO9（BOOT/strapping） | 按本表 Pin Definitions 查验复用/电平；GPIO23/GPIO24（USB Serial/JTAG D-/D+）（ESP32-C6-WROOM-1） |
| 复用通信（USB/SWD/JTAG/ISP 调试接口） | GPIO18–GPIO22（通用/外设复用） | 焦点 GPIO9（BOOT/strapping） | 按本表 Pin Definitions 比对复用/电平；LP_GPIO 唤醒中断（ESP32-C6-WROOM-1） |
| 电源/复位（USB/SWD/JTAG/ISP 调试接口） | GPIO23/GPIO24（USB Serial/JTAG D-/D+） | 焦点 GPIO9（BOOT/strapping） | 按本篇 Pin Definitions 复核复用/电平；GPIO15（strapping，JTAG/启动选择）（ESP32-C6-WROOM-1） |
| 模拟/调试或扩展（USB/SWD/JTAG/ISP 调试接口） | GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） | 焦点 GPIO9（BOOT/strapping） | 按本篇 Pin Definitions 查验复用/电平；RTC WDT（ESP32-C6-WROOM-1） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-C6 · ESP32-C6-WROOM-1 · 
// 主题: USB/SWD/JTAG/ISP 调试接口 | 焦点: GPIO9（BOOT/strapping）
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

本篇面向 ESP32-C6（ESP32-C6-WROOM-1）的「USB/SWD/JTAG/ISP 调试接口」场景，先锁定焦点资源 GPIO9（BOOT/strapping） 与 GPIO12–GPIO17（SPI Flash 占用），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) rmt: no free RMT TX channel。
- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（射频突发供电跌落）。
- 边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「USB/SWD/JTAG/ISP 调试接口」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「USB/SWD/JTAG/ISP 调试接口」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C6-WROOM-1）：围绕「USB/SWD/JTAG/ISP 调试接口」在 GPIO9（BOOT/strapping） 上搭建最小测试，记录 `esptool.py --chip esp32c6 read_mac` 的输出，并比对 `GPIO_OUT_W1TS_REG` 的读回值。
- 任务 B：以 GPIO12–GPIO17（SPI Flash 占用） 作交叉查验，对照 `TIMG_T0ALARMLO_REG` 与 `GPIO_INTR_ANYEDGE` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) gpio: GPIO 12–17 被 SPI Flash 占用」边界场景，按本篇定位步骤排查并用 `riscv32-esp-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C6-WROOM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1
# 主题: USB/SWD/JTAG/ISP 调试接口 | 焦点: GPIO9（BOOT/strapping）
idf.py --version
idf.py set-target esp32c6
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：本页围绕「USB/SWD/JTAG/ISP 调试接口」整理，焦点 GPIO9（BOOT/strapping）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c6-pinout-013.md)

---

**上一篇**：[ESP32-C6 引脚映射速查表：晶振与时钟引脚（ESP32-C6-DevKitC-1 · R0](./r02-esp32-c6-pinout-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 引脚映射速查表：Flash/PSRAM 占用引脚（ESP32-C6-DevKi](./r02-esp32-c6-pinout-013.md)
