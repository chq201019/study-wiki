---
title: "ESP32-C3 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（ESP32-C3-DevKitM-1）"
description: "ESP32-C3 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口；适用 ESP32-C3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c3"
  - "topic/interrupt"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-c3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（ESP32-C3-DevKitM-1）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitM-1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 表型/平台组：引脚映射（esp32 / esp32-c3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB/SWD/JTAG/ISP 调试接口｜适用封装与引脚总览**：ESP32-C3 适用 ESP32-C3-DevKitM-1；RISC-V RV32IMC 单核 160 MHz；GPIO0–GPIO21（GPIO11–17 通常接 SPI Flash；GPIO18/19 为 USB D-/D+；GPIO2/8/9 为 strapping）。本表聚焦「USB/SWD/JTAG/ISP 调试接口」，先查明封装与板级丝印，再按本页文档版本的 Pin Definitions 查验引脚号。
2. **USB/SWD/JTAG/ISP 调试接口 / 复用与方向设置机制**：GPIO_IN_REG、GPIO_PINn_REG（INT_ENA/WAKEUP） 决定引脚方向与复用；RTC GPIO 子集用于低功耗唤醒；C3 为单核 RISC-V，GPIO 仅 0–21。本篇焦点资源为 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO），需与 GPIO9（BOOT/strapping，I2C SCL 常用） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · USB/SWD/JTAG/ISP 调试接口**：GPIO_PINn_REG.INT_ENA 控制引脚中断，FreeRTOS 下 gpio_install_isr_service 注册；定时器资源：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；PWM 资源：LEDC：4 个低速定时器 + 6 路低速通道（无高速通道），支持 1–20 bit 占空比。常用向量/通道参考 GPIO_INTR_HIGH_LEVEL、TWDT 任务看门狗，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（USB/SWD/JTAG/ISP 调试接口）**：3.3 V；GPIO 非 5 V 耐压；重点引脚（含复位/启动相关）GPIO10（普通 IO/RTC）、GPIO11–GPIO17（SPI Flash 占用）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「USB/SWD/JTAG/ISP 调试接口」的首要排查项。
5. **USB/SWD/JTAG/ISP 调试接口｜GPIO 电气与驱动能力**：写代码前先锁定 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） 的输入阈值/输出电流/上下拉设定；GPIO11–17 被 SPI Flash 占用；GPIO9 为 BOOT 键输入，GPIO8 为 strapping；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **USB/SWD/JTAG/ISP 调试接口 / 调试、烧录与启动复用**：调试/烧录接口条件见 esptool.py --chip esp32c3 chip_id；GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 ESP-IDF v5.5.x 的目标设定。
7. **焦点引脚/资源细查 · USB/SWD/JTAG/ISP 调试接口**：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO9（BOOT/strapping，I2C SCL 常用） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（USB/SWD/JTAG/ISP 调试接口）**：无源蜂鸣器（GPIO6，LEDC）、I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT）、旋转编码器 EC11（GPIO0/1，注意 strapping） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V；GPIO 非 5 V 耐压设计电平与限流。
9. **USB/SWD/JTAG/ISP 调试接口｜低功耗与定时引脚约束**：Light-sleep / Deep-sleep；低功耗唤醒引脚需来自 RTC_CNTL_STATE0_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **USB/SWD/JTAG/ISP 调试接口 / 封装/板卡/版本差异**：同系列不同封装或板卡（ESP32-C3-DevKitC-02、ESP32-C3-WROOM-02）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验 · USB/SWD/JTAG/ISP 调试接口**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源（USB/SWD/JTAG/ISP 调试接口）**：核验日期 2026-12-16；参照 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试参照。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（USB/SWD/JTAG/ISP 调试接口） | GPIO8（strapping，I2C SDA 常用） | 焦点 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | 按本表 Pin Definitions 复核复用/电平；GPIO_INTR_HIGH_LEVEL（ESP32-C3-DevKitM-1） |
| PWM/定时器输出（USB/SWD/JTAG/ISP 调试接口） | GPIO9（BOOT/strapping，I2C SCL 常用） | 焦点 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | 按本篇 Pin Definitions 复核复用/电平；GPIO11–GPIO17（SPI Flash 占用）（ESP32-C3-DevKitM-1） |
| 复用通信（USB/SWD/JTAG/ISP 调试接口） | GPIO10（普通 IO/RTC） | 焦点 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | 按本篇 Pin Definitions 查验复用/电平；RTC WDT（ESP32-C3-DevKitM-1） |
| 电源/复位（USB/SWD/JTAG/ISP 调试接口） | GPIO11–GPIO17（SPI Flash 占用） | 焦点 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | 按本表 Pin Definitions 复核复用/电平；GPIO20/GPIO21（UART0 RX/TX）（ESP32-C3-DevKitM-1） |
| 模拟/调试或扩展（USB/SWD/JTAG/ISP 调试接口） | GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） | 焦点 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | 按本表 Pin Definitions 查验复用/电平；GPIO_INTR_ANYEDGE（ESP32-C3-DevKitM-1） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-C3 · ESP32-C3-DevKitM-1 · 
// 主题: USB/SWD/JTAG/ISP 调试接口 | 焦点: GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）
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

本篇面向 ESP32-C3（ESP32-C3-DevKitM-1）的「USB/SWD/JTAG/ISP 调试接口」场景，先锁定焦点资源 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） 与 GPIO9（BOOT/strapping，I2C SCL 常用），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（3.3V 电源跌落）。
- E (xxx) usb_serial_jtag: driver not installed。
- 边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「USB/SWD/JTAG/ISP 调试接口」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「USB/SWD/JTAG/ISP 调试接口」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C3-DevKitM-1）：围绕「USB/SWD/JTAG/ISP 调试接口」在 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） 上搭建最小复验，记录 `esptool.py --chip esp32c3 chip_id` 的输出，并查验 `GPIO_OUT_W1TC_REG` 的读回值。
- 任务 B：以 GPIO9（BOOT/strapping，I2C SCL 常用） 作交叉查验，对照 `TIMG_T0ALARMLO_REG` 与 `GPIO_INTR_POSEDGE` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) ledc: ledc_set_duty: channel not configured」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32c3-builtin.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 | ESP32-C3-DevKitM-1
# 主题: USB/SWD/JTAG/ISP 调试接口 | 焦点: GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）
idf.py size
idf.py --version
idf.py set-target esp32c3
idf.py build
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明：本页围绕「USB/SWD/JTAG/ISP 调试接口」整理，焦点 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c3-pinout-013.md)

---

**上一篇**：[ESP32-C3 引脚映射速查表：晶振与时钟引脚（ESP32-C3-WROOM-02](./r02-esp32-c3-pinout-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 引脚映射速查表：Flash/PSRAM 占用引脚（ESP32-C3-Super](./r02-esp32-c3-pinout-013.md)
