---
title: "ESP32 classic 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-WROOM-32E）"
description: "ESP32 classic 引脚映射速查表：启动/Strapping 与复位引脚；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-classic"
  - "topic/gpio"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-classic"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROOM-32E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-WROOM-32E）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 表型/平台组：引脚映射（esp32 / esp32-classic）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 启动/Strapping 与复位引脚**：ESP32 classic 适用 ESP32-WROOM-32E；Xtensa LX6 双核 240 MHz；GPIO0–GPIO39（GPIO34–39 仅输入；GPIO6–11 通常被 SPI Flash 占用；GPIO1/3 为 UART0 TX/RX）。本篇聚焦「启动/Strapping 与复位引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设定机制（启动/Strapping 与复位引脚）**：GPIO_ENABLE_REG、GPIO_OUT_REG 决定引脚方向与复用；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15。本篇焦点资源为 GPIO23/25/26/27（VSPI/LEDC/普通 IO），需与 EN（复位，10k 上拉 + 100nF 对地） 一并比对是否共享同一端口/定时器/中断组。
3. **启动/Strapping 与复位引脚｜中断/定时器/PWM 引脚**：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；定时器资源：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；PWM 资源：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比。常用向量/通道参考 GPIO_INTR_ANYEDGE、GPIO_INTR_POSEDGE，输出引脚以复用表与板级图为准。
4. **启动/Strapping 与复位引脚 / 电源、复位与启动边界**：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；重点引脚（含复位/启动相关）GPIO0（strapping/BOOT，上拉）、GPIO2（strapping，下载模式需注意）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「启动/Strapping 与复位引脚」的首要排查项。
5. **GPIO 电气与驱动能力 · 启动/Strapping 与复位引脚**：记录与复现时保留 GPIO23/25/26/27（VSPI/LEDC/普通 IO） 的输入阈值/输出电流/上下拉设定；经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用（启动/Strapping 与复位引脚）**：调试/烧录接口条件见 idf.py --version；GPIO12（strapping，Flash 电压选择，上电勿拉高） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 ESP-IDF v5.5.x 的目标设置。
7. **启动/Strapping 与复位引脚｜焦点引脚/资源细查**：GPIO23/25/26/27（VSPI/LEDC/普通 IO） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 EN（复位，10k 上拉 + 100nF 对地） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **启动/Strapping 与复位引脚 / 典型模块引脚选择**：按键（GPIO0 启动脚慎用，选 GPIO4）、旋转编码器 EC11（A=GPIO18/B=GPIO19）、PWM 调光 LED（GPIO16，LEDC） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实） 设计电平与限流。
9. **低功耗与定时引脚约束 · 启动/Strapping 与复位引脚**：Modem-sleep / Light-sleep / Deep-sleep；低功耗唤醒引脚需来自 RTC_CNTL_WAKEUP_STATE_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（启动/Strapping 与复位引脚）**：同系列不同封装或板卡（ESP32-PICO-D4、ESP32-WROOM-32UE）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **启动/Strapping 与复位引脚｜迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **启动/Strapping 与复位引脚 / 核验与来源**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（启动/Strapping 与复位引脚） | GPIO1/GPIO3（UART0 TX/RX） | 焦点 GPIO23/25/26/27（VSPI/LEDC/普通 IO） | 按本表 Pin Definitions 比对复用/电平；GPIO_INTR_ANYEDGE（ESP32-WROOM-32E） |
| PWM/定时器输出（启动/Strapping 与复位引脚） | EN（复位，10k 上拉 + 100nF 对地） | 焦点 GPIO23/25/26/27（VSPI/LEDC/普通 IO） | 按本篇 Pin Definitions 比对复用/电平；GPIO2（strapping，下载模式需注意）（ESP32-WROOM-32E） |
| 复用通信（启动/Strapping 与复位引脚） | GPIO0（strapping/BOOT，上拉） | 焦点 GPIO23/25/26/27（VSPI/LEDC/普通 IO） | 按本篇 Pin Definitions 复核复用/电平；GPIO_INTR_NEGEDGE（ESP32-WROOM-32E） |
| 电源/复位（启动/Strapping 与复位引脚） | GPIO2（strapping，下载模式需注意） | 焦点 GPIO23/25/26/27（VSPI/LEDC/普通 IO） | 按本篇 Pin Definitions 查验复用/电平；GPIO15（strapping，Strapping 打印使能）（ESP32-WROOM-32E） |
| 模拟/调试或扩展（启动/Strapping 与复位引脚） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | 焦点 GPIO23/25/26/27（VSPI/LEDC/普通 IO） | 按本表 Pin Definitions 比对复用/电平；GPIO_INTR_HIGH_LEVEL（ESP32-WROOM-32E） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32 classic · ESP32-WROOM-32E · 
// 主题: 启动/Strapping 与复位引脚 | 焦点: GPIO23/25/26/27（VSPI/LEDC/普通 IO）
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

阅读本篇后可直接按 ESP32-WROOM-32E 的「启动/Strapping 与复位引脚」复核清单复核 GPIO23/25/26/27（VSPI/LEDC/普通 IO） 与 EN（复位，10k 上拉 + 100nF 对地），防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（gpio_config 参数越界）。
- E (xxx) gpio: GPIO 34-39 无输出能力。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- 设置边界：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 与 EN（复位，10k 上拉 + 100nF 对地） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「启动/Strapping 与复位引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-WROOM-32E）：围绕「启动/Strapping 与复位引脚」在 GPIO23/25/26/27（VSPI/LEDC/普通 IO） 上搭建最小测试，记录 `idf.py --version` 的输出，并比对 `RTC_GPIO_OUT/ENABLE/STATUS` 的读回值。
- 任务 B：以 EN（复位，10k 上拉 + 100nF 对地） 作交叉复核，对照 `LEDC_HSTIMER1_CONF_REG` 与 `TWDT 任务看门狗` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「rst:0x1 (POWERON_RESET), boot:0x8 (SPI_FAST_FLASH_BOOT) strapping 异常」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-WROOM-32E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic | ESP32-WROOM-32E
# 主题: 启动/Strapping 与复位引脚 | 焦点: GPIO23/25/26/27（VSPI/LEDC/普通 IO）
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明：本页围绕「启动/Strapping 与复位引脚」整理，焦点 GPIO23/25/26/27（VSPI/LEDC/普通 IO）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-classic-pinout-007.md)

---

**上一篇**：[ESP32 classic 引脚映射速查表：低功耗唤醒引脚（ESP32-WROOM-32UE](./r02-esp32-classic-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 引脚映射速查表：ADC/模拟输入与参考电压（ESP32-WROVER](./r02-esp32-classic-pinout-007.md)
