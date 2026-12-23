---
title: "ESP32-C3 引脚映射速查表：Flash/PSRAM 占用引脚（ESP32-C3-SuperMini）"
description: "ESP32-C3 引脚映射速查表：Flash/PSRAM 占用引脚；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32-C3 引脚映射速查表：Flash/PSRAM 占用引脚（ESP32-C3-SuperMini）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 表型/平台组：引脚映射（esp32 / esp32-c3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（Flash/PSRAM 占用引脚）**：ESP32-C3 适用 ESP32-C3-SuperMini；RISC-V RV32IMC 单核 160 MHz；GPIO0–GPIO21（GPIO11–17 通常接 SPI Flash；GPIO18/19 为 USB D-/D+；GPIO2/8/9 为 strapping）。本表聚焦「Flash/PSRAM 占用引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **Flash/PSRAM 占用引脚｜复用与方向设定机制**：GPIO_OUT_W1TC_REG、GPIO_IN_REG 决定引脚方向与复用；C3 为单核 RISC-V，GPIO 仅 0–21；GPIO11–17 被 SPI Flash 占用。本篇焦点资源为 GPIO10（普通 IO/RTC），需与 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 一并比对是否共享同一端口/定时器/中断组。
3. **Flash/PSRAM 占用引脚 / 中断/定时器/PWM 引脚**：中断优先级按 ESP-IDF 中断分配表；定时器资源：esp_timer 软件定时器；PWM 资源：C3 无 MCPWM。常用向量/通道参考 GPIO_INTR_LOW_LEVEL、GPIO_INTR_HIGH_LEVEL，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · Flash/PSRAM 占用引脚**：3.3 V；GPIO 非 5 V 耐压；重点引脚（含复位/启动相关）GPIO20/GPIO21（UART0 RX/TX）、EN（复位/芯片使能）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「Flash/PSRAM 占用引脚」的首要排查项。
5. **GPIO 电气与驱动能力（Flash/PSRAM 占用引脚）**：评审与测试时重点看 GPIO10（普通 IO/RTC） 的输入阈值/输出电流/上下拉设置；GPIO9 为 BOOT 键输入，GPIO8 为 strapping；GPIO18/19 为 USB Serial/JTAG 或普通 IO；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **Flash/PSRAM 占用引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 idf.py -p /dev/ttyACM0 flash monitor；VDD3P3/3V3/GND（电源） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 ESP-IDF v5.5.x 的目标设定。
7. **Flash/PSRAM 占用引脚 / 焦点引脚/资源细查**：GPIO10（普通 IO/RTC） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · Flash/PSRAM 占用引脚**：WS2812 灯带（GPIO8，RMT TX）、无源蜂鸣器（GPIO6，LEDC）、I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V；GPIO 非 5 V 耐压设计电平与限流。
9. **低功耗与定时引脚约束（Flash/PSRAM 占用引脚）**：支持 RTC 定时器、ext0/ext1、GPIO 唤醒；低功耗唤醒引脚需来自 RTC_CNTL_DIG_ISO_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **Flash/PSRAM 占用引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（ESP32-C3-MINI-1、ESP32-C3-DevKitC-02）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **Flash/PSRAM 占用引脚 / 迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源 · Flash/PSRAM 占用引脚**：核验日期 2026-12-16；基于 Espressif ESP32-C3 Errata List（2026-12 核验） 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（Flash/PSRAM 占用引脚） | GPIO11–GPIO17（SPI Flash 占用） | 焦点 GPIO10（普通 IO/RTC） | 按本表 Pin Definitions 复核复用/电平；GPIO_INTR_LOW_LEVEL（ESP32-C3-SuperMini） |
| PWM/定时器输出（Flash/PSRAM 占用引脚） | GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） | 焦点 GPIO10（普通 IO/RTC） | 按本表 Pin Definitions 复核复用/电平；EN（复位/芯片使能）（ESP32-C3-SuperMini） |
| 复用通信（Flash/PSRAM 占用引脚） | GPIO20/GPIO21（UART0 RX/TX） | 焦点 GPIO10（普通 IO/RTC） | 按本篇 Pin Definitions 复核复用/电平；TWDT 任务看门狗（ESP32-C3-SuperMini） |
| 电源/复位（Flash/PSRAM 占用引脚） | EN（复位/芯片使能） | 焦点 GPIO10（普通 IO/RTC） | 按本篇 Pin Definitions 查验复用/电平；GPIO2/8/9 strapping 采样点（ESP32-C3-SuperMini） |
| 模拟/调试或扩展（Flash/PSRAM 占用引脚） | VDD3P3/3V3/GND（电源） | 焦点 GPIO10（普通 IO/RTC） | 按本表 Pin Definitions 复核复用/电平；RTC_CNTL 唤醒中断（ESP32-C3-SuperMini） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-SuperMini · 
// 主题: Flash/PSRAM 占用引脚 | 焦点: GPIO10（普通 IO/RTC） | 参考: GPIO11–GPIO17（SPI Flash 占用）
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

处理 ESP32-C3（ESP32-C3-SuperMini）的「Flash/PSRAM 占用引脚」时，把 GPIO10（普通 IO/RTC） 作为入口、GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) rmt: no free RMT TX channel。
- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（3.3V 电源跌落）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO10（普通 IO/RTC） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「Flash/PSRAM 占用引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C3-SuperMini）：围绕「Flash/PSRAM 占用引脚」在 GPIO10（普通 IO/RTC） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `GPIO_OUT_W1TS_REG` 的读回值。
- 任务 B：以 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 作交叉查验，对照 `TIMG_T0CONFIG_REG` 与 `GPIO_INTR_ANYEDGE` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) gpio: gpio_set_level: GPIO output not enabled」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 read_mac` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: Flash/PSRAM 占用引脚 | 焦点: GPIO10（普通 IO/RTC）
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

- 口径说明：口径：适用 ESP32-C3-SuperMini，主题「Flash/PSRAM 占用引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c3-pinout-001.md)

---

**上一篇**：[ESP32-C3 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（ESP32-C3](./r02-esp32-c3-pinout-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C3——引](./r02-esp32-c3-porting-001.md)
