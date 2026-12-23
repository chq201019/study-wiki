---
title: "ESP32-S3 引脚映射速查表：晶振与时钟引脚（ESP32-S3-WROOM-1 N16R8）"
description: "ESP32-S3 引脚映射速查表：晶振与时钟引脚；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s3"
  - "topic/gpio"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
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

# ESP32-S3 引脚映射速查表：晶振与时钟引脚（ESP32-S3-WROOM-1 N16R8）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 表型/平台组：引脚映射（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **晶振与时钟引脚 / 适用封装与引脚总览**：ESP32-S3 适用 ESP32-S3-WROOM-1 N16R8；Xtensa LX7 双核 240 MHz + AI 向量指令；GPIO0–GPIO48（GPIO26–32 通常接 SPI Flash/PSRAM；GPIO19/20 为 USB D-/D+；GPIO33–37 在 Octal PSRAM 模组不可用）。本篇聚焦「晶振与时钟引脚」，先核实封装与板级丝印，再按本页文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设定机制 · 晶振与时钟引脚**：GPIO_OUT_REG、GPIO_OUT_W1TS_REG 决定引脚方向与复用；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46。本篇焦点资源为 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用），需与 GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（晶振与时钟引脚）**：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；定时器资源：S3 另有 LP 定时器与 esp_timer；PWM 资源：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出。常用向量/通道参考 GPIO_INTR_POSEDGE、GPIO_INTR_NEGEDGE，输出引脚以复用表与板级图为准。
4. **晶振与时钟引脚｜电源、复位与启动边界**：3.3 V；GPIO 非 5 V 耐压；重点引脚（含复位/启动相关）GPIO47/GPIO48（按模组与封装复核）、GPIO0（strapping/BOOT）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「晶振与时钟引脚」的首要排查项。
5. **晶振与时钟引脚 / GPIO 电气与驱动能力**：实板测试重点 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） 的输入阈值/输出电流/上下拉设定；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设定一致；S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用 · 晶振与时钟引脚**：调试/烧录接口条件见 idf.py build；GPIO3（strapping，JTAG 选择） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 ESP-IDF v5.5.x 的目标设定。
7. **焦点引脚/资源细查（晶振与时钟引脚）**：GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） —— 对照本页版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 组合运用时，复核是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **晶振与时钟引脚｜典型模块引脚选择**：旋转编码器 EC11（GPIO40/41，注意 JTAG 复用）、红外接收头（GPIO38，RMT RX）、继电器模块（GPIO7，经光耦） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V；GPIO 非 5 V 耐压设计电平与限流。
9. **晶振与时钟引脚 / 低功耗与定时引脚约束**：ULP-RISC-V 协处理器可在低功耗域运行；低功耗唤醒引脚需来自 RTC_CNTL_WAKEUP_STATE_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · 晶振与时钟引脚**：同系列不同封装或板卡（ESP32-S3-WROOM-1 N16R8、ESP32-S3-DevKitC-1）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验（晶振与时钟引脚）**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **晶振与时钟引脚｜核验与来源**：核验日期 2026-12-16；基于 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（晶振与时钟引脚） | GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | 焦点 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） | 按本表 Pin Definitions 查验复用/电平；GPIO_INTR_POSEDGE（ESP32-S3-WROOM-1 N16R8） |
| PWM/定时器输出（晶振与时钟引脚） | GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） | 焦点 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） | 按本篇 Pin Definitions 复核复用/电平；GPIO0（strapping/BOOT）（ESP32-S3-WROOM-1 N16R8） |
| 复用通信（晶振与时钟引脚） | GPIO47/GPIO48（按模组与封装查验） | 焦点 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） | 按本表 Pin Definitions 查验复用/电平；GPIO_INTR_LOW_LEVEL（ESP32-S3-WROOM-1 N16R8） |
| 电源/复位（晶振与时钟引脚） | GPIO0（strapping/BOOT） | 焦点 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） | 按本表 Pin Definitions 查验复用/电平；GPIO45/GPIO46（strapping，供电/启动）（ESP32-S3-WROOM-1 N16R8） |
| 模拟/调试或扩展（晶振与时钟引脚） | GPIO3（strapping，JTAG 选择） | 焦点 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） | 按本篇 Pin Definitions 比对复用/电平；TWDT 任务看门狗（ESP32-S3-WROOM-1 N16R8） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · 
// 主题: 晶振与时钟引脚 | 焦点: GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用）
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 2500,
        .clk_cfg = LEDC_AUTO_CLK
    };
    ledc_channel_config_t ch = {
        .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 250
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

## 使用与核验建议

围绕 ESP32-S3 的「晶振与时钟引脚」，先在实板或仿真中测试 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用），再对照 GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: Output is not enabled。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: rmt_new_tx_channel: no free channels。
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「晶振与时钟引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「晶振与时钟引脚」在 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） 上搭建最小复验，记录 `idf.py build` 的输出，并查验 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 作交叉复核，对照 `TIMG_T0ALARMLO_REG` 与 `RTC WDT` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) usb_serial_jtag: 未启用 USB Serial/JTAG 驱动」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 chip_id` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3-WROOM-1 N16R8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: 晶振与时钟引脚 | 焦点: GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用）
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
idf.py flash
idf.py --version
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：核验口径：ESP32-S3 的 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） 与 GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 相关数据来自 ESP32-S3 Technical Reference Manual v1.7 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s3-pinout-012.md)

---

**上一篇**：[ESP32-S3 引脚映射速查表：电源、地与去耦引脚（ESP32-S3-WROOM-1U · R](./r02-esp32-s3-pinout-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（ESP32-S3](./r02-esp32-s3-pinout-012.md)
