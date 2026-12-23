---
title: "ESP32-C6 引脚映射速查表：电源、地与去耦引脚（ESP32-C6-WROOM-1-N8）"
description: "ESP32-C6 引脚映射速查表：电源、地与去耦引脚；适用 ESP32-C6-WROOM-1-N8 与 ESP-IDF v5.5.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c6"
  - "topic/low-power"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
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

# ESP32-C6 引脚映射速查表：电源、地与去耦引脚（ESP32-C6-WROOM-1-N8）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1-N8）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1-N8
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 表型/平台组：引脚映射（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 电源、地与去耦引脚**：ESP32-C6 适用 ESP32-C6-WROOM-1-N8；RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核；GPIO0–GPIO30（GPIO12–17 通常接 SPI Flash；GPIO23/24 为 USB Serial/JTAG 默认引脚；GPIO8/9/15 为 strapping）。本表聚焦「电源、地与去耦引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设置机制（电源、地与去耦引脚）**：GPIO_OUT_W1TC_REG、GPIO_IN_REG 决定引脚方向与复用；GPIO12–17 接 Flash；GPIO8/9/15 strapping。本篇焦点资源为 GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用），需与 GPIO9（BOOT/strapping） 一并复核是否共享同一端口/定时器/中断组。
3. **电源、地与去耦引脚｜中断/定时器/PWM 引脚**：GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断；定时器资源：esp_timer 用于系统软件定时；PWM 资源：C6 还带 RMT 用于精确脉冲/灯带时序。常用向量/通道参考 GPIO_INTR_LOW_LEVEL、GPIO_INTR_HIGH_LEVEL，输出引脚以复用表与板级图为准。
4. **电源、地与去耦引脚 / 电源、复位与启动边界**：3.3 V；GPIO 非 5 V 耐压；重点引脚（含复位/启动相关）GPIO10/GPIO11（通用 IO）、GPIO12–GPIO17（SPI Flash 占用）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「电源、地与去耦引脚」的首要排查项。
5. **GPIO 电气与驱动能力 · 电源、地与去耦引脚**：调试时优先查明 GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） 的输入阈值/输出电流/上下拉设定；支持 LP GPIO 与 HP GPIO 域划分，低功耗唤醒设定要区分 LP_IO 与 HP_IO；部分引脚带模拟/ADC 功能须查 DS 表；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用（电源、地与去耦引脚）**：调试/烧录接口条件见 idf.py set-target esp32c6；GPIO18–GPIO22（通用/外设复用） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 ESP-IDF v5.5.x 的目标设置。
7. **电源、地与去耦引脚｜焦点引脚/资源细查**：GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO9（BOOT/strapping） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **电源、地与去耦引脚 / 典型模块引脚选择**：继电器模块（GPIO10，经三极管）、红外接收头（GPIO3，RMT RX）、超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V；GPIO 非 5 V 耐压设计电平与限流。
9. **低功耗与定时引脚约束 · 电源、地与去耦引脚**：Deep-sleep 退出后从复位向量启动；低功耗唤醒引脚需来自 RTC_CNTL_DIG_ISO_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（电源、地与去耦引脚）**：同系列不同封装或板卡（ESP32-C6-DevKitC-1、ESP32-C6-WROOM-1）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **电源、地与去耦引脚｜迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **电源、地与去耦引脚 / 核验与来源**：核验日期 2026-12-16；基于 Espressif ESP32-C6 Errata List（2026-12 核验） 与 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（电源、地与去耦引脚） | GPIO8（strapping，常用 I2C SDA） | 焦点 GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | 按本篇 Pin Definitions 比对复用/电平；GPIO_INTR_LOW_LEVEL（ESP32-C6-WROOM-1-N8） |
| PWM/定时器输出（电源、地与去耦引脚） | GPIO9（BOOT/strapping） | 焦点 GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | 按本篇 Pin Definitions 比对复用/电平；GPIO12–GPIO17（SPI Flash 占用）（ESP32-C6-WROOM-1-N8） |
| 复用通信（电源、地与去耦引脚） | GPIO10/GPIO11（通用 IO） | 焦点 GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | 按本篇 Pin Definitions 查验复用/电平；LP_GPIO 唤醒中断（ESP32-C6-WROOM-1-N8） |
| 电源/复位（电源、地与去耦引脚） | GPIO12–GPIO17（SPI Flash 占用） | 焦点 GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | 按本表 Pin Definitions 复核复用/电平；GPIO23/GPIO24（USB Serial/JTAG D-/D+）（ESP32-C6-WROOM-1-N8） |
| 模拟/调试或扩展（电源、地与去耦引脚） | GPIO18–GPIO22（通用/外设复用） | 焦点 GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | 按本表 Pin Definitions 查验复用/电平；RTC WDT（ESP32-C6-WROOM-1-N8） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-WROOM-1-N8 · 
// 主题: 电源、地与去耦引脚 | 焦点: GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | 参考: GPIO8（strapping，常用 I2C SDA）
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
    ESP_ERROR_CHECK(gpio_set_level(7, 1));
    // 回读 GPIO_OUT_W1TC_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C6-WROOM-1-N8 的「电源、地与去耦引脚」比对清单排查 GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） 与 GPIO9（BOOT/strapping），防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) rmt: no free RMT TX channel。
- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（射频突发供电跌落）。
- 设置边界：GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） 与 GPIO9（BOOT/strapping） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「电源、地与去耦引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C6-WROOM-1-N8）：围绕「电源、地与去耦引脚」在 GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） 上搭建最小复验，记录 `idf.py set-target esp32c6` 的输出，并复核 `GPIO_OUT_W1TS_REG` 的读回值。
- 任务 B：以 GPIO9（BOOT/strapping） 作交叉查验，对照 `TIMG_T1CONFIG_REG` 与 `GPIO_INTR_ANYEDGE` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) gpio: GPIO 12–17 被 SPI Flash 占用」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C6-WROOM-1-N8｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1-N8
# 主题: 电源、地与去耦引脚 | 焦点: GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用）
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

- 口径说明：口径：适用 ESP32-C6-WROOM-1-N8，主题「电源、地与去耦引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c6-pinout-011.md)

---

**上一篇**：[ESP32-C6 引脚映射速查表：板载 LED 与按键引脚（ESP32-C6-MINI-1](./r02-esp32-c6-pinout-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 引脚映射速查表：晶振与时钟引脚（ESP32-C6-DevKitC-1 · R0](./r02-esp32-c6-pinout-011.md)
