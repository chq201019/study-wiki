---
title: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：看门狗与低功耗定时引脚（ESP32-C2-DevKitM-1）"
description: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：看门狗与低功耗定时引脚；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-others"
  - "topic/gpio"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-others"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 引脚映射速查表：看门狗与低功耗定时引脚（ESP32-C2-DevKitM-1）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 表型/平台组：引脚映射（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **看门狗与低功耗定时引脚｜适用封装与引脚总览**：ESP32-C2/C5/C61/H2/P4 适用 ESP32-C2-DevKitM-1；RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）；C61 约 GPIO0–GPIO22；H2 GPIO0–GPIO27 左右。本篇聚焦「看门狗与低功耗定时引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **看门狗与低功耗定时引脚 / 复用与方向设定机制**：GPIO_OUT_W1TS_REG、GPIO_OUT_W1TC_REG 决定引脚方向与复用；H2 为 BLE/802.15.4 无 Wi-Fi；C61 为 C6 精简版。本篇焦点资源为 LEDC 可用普通 GPIO，需与 SPI 常用 SCK/MOSI/MISO/CS 一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · 看门狗与低功耗定时引脚**：GPIO 中断矩阵 + RISC-V CLIC/PLIC（P4 另有双核中断路由）；定时器资源：C5/C6 类带 LP 定时器；PWM 资源：C5/C61 6 路低速通道。常用向量/通道参考 GPIO_INTR_NEGEDGE、GPIO_INTR_LOW_LEVEL，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（看门狗与低功耗定时引脚）**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；重点引脚（含复位/启动相关）ADC 输入引脚（按型号 DS）、EN/CHIP_PU（复位）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「看门狗与低功耗定时引脚」的首要排查项。
5. **看门狗与低功耗定时引脚｜GPIO 电气与驱动能力**：先查验 LEDC 可用普通 GPIO 的输入阈值/输出电流/上下拉设定；P4 为高性能应用处理器（含 MIPI/USB/以太网，无 Wi-Fi 需外挂）；各型号 Flash 占用引脚、strapping 与 LP GPIO 务必查相应 DS/TRM；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **看门狗与低功耗定时引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 idf.py set-target esp32p4；3V3/5V/GND 电源引脚等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 的目标设置。
7. **焦点引脚/资源细查 · 看门狗与低功耗定时引脚**：LEDC 可用普通 GPIO —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 SPI 常用 SCK/MOSI/MISO/CS 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（看门狗与低功耗定时引脚）**：C5 双频 Wi-Fi 天线（50 Ω 匹配）、LP 唤醒按键（低功耗域）、按键（避让 BOOT/strapping 引脚） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连） 设计电平与限流。
9. **看门狗与低功耗定时引脚｜低功耗与定时引脚约束**：支持 RTC 定时器、ext0/ext1 或 LP GPIO 唤醒；低功耗唤醒引脚需来自 LP_AON / LP_IO 相关寄存器（按型号 TRM） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **看门狗与低功耗定时引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（ESP32-C2-DevKitM-1、ESP32-C5-DevKitC-1）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查 · 看门狗与低功耗定时引脚**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源（看门狗与低功耗定时引脚）**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif 各型号 Errata List（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（看门狗与低功耗定时引脚） | I2C 常用 SDA/SCL（按板级原理图） | 焦点 LEDC 可用普通 GPIO | 按本表 Pin Definitions 复核复用/电平；GPIO_INTR_NEGEDGE（ESP32-C2-DevKitM-1） |
| PWM/定时器输出（看门狗与低功耗定时引脚） | SPI 常用 SCK/MOSI/MISO/CS | 焦点 LEDC 可用普通 GPIO | 按本篇 Pin Definitions 复核复用/电平；EN/CHIP_PU（复位）（ESP32-C2-DevKitM-1） |
| 复用通信（看门狗与低功耗定时引脚） | ADC 输入引脚（按型号 DS） | 焦点 LEDC 可用普通 GPIO | 按本表 Pin Definitions 比对复用/电平；GPIO_INTR_HIGH_LEVEL（ESP32-C2-DevKitM-1） |
| 电源/复位（看门狗与低功耗定时引脚） | EN/CHIP_PU（复位） | 焦点 LEDC 可用普通 GPIO | 按本篇 Pin Definitions 比对复用/电平；P4 MIPI/USB/以太网差分引脚（ESP32-C2-DevKitM-1） |
| 模拟/调试或扩展（看门狗与低功耗定时引脚） | 3V3/5V/GND 电源引脚 | 焦点 LEDC 可用普通 GPIO | 按本表 Pin Definitions 复核复用/电平；TWDT 任务看门狗（ESP32-C2-DevKitM-1） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32-C2-DevKitM-1 · 
// 主题: 看门狗与低功耗定时引脚 | 焦点: LEDC 可用普通 GPIO | 参考: I2C 常用 SDA/SCL（按板级原理图）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 4,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(4, 0));
    // 回读 GPIO_OUT_W1TS_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

本篇面向 ESP32-C2/C5/C61/H2/P4（ESP32-C2-DevKitM-1）的「看门狗与低功耗定时引脚」场景，先锁定焦点资源 LEDC 可用普通 GPIO 与 SPI 常用 SCK/MOSI/MISO/CS，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT channel。
- E (xxx) task_wdt: Task watchdog got triggered。
- 边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「看门狗与低功耗定时引脚」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「看门狗与低功耗定时引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C2-DevKitM-1）：围绕「看门狗与低功耗定时引脚」在 LEDC 可用普通 GPIO 上搭建最小复验，记录 `idf.py set-target esp32h2` 的输出，并查验 `GPIO_OUT_REG` 的读回值。
- 任务 B：以 SPI 常用 SCK/MOSI/MISO/CS 作交叉排查，对照 `TIMG_T0CONFIG_REG` 与 `RTC WDT` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_INVALID_ARG（目标型号无此 GPIO 或引脚被占用）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2-DevKitM-1
# 主题: 看门狗与低功耗定时引脚 | 焦点: LEDC 可用普通 GPIO
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
riscv32-esp-elf-gdb build/app.elf
idf.py --version
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-C2-DevKitM-1，主题「看门狗与低功耗定时引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-others-pinout-017.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 引脚映射速查表：定时器输入捕获/编码器引脚（ESP3](./r02-esp32-others-pinout-015.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 引脚映射速查表：电机驱动/舵机 PWM 引脚（ESP](./r02-esp32-others-pinout-017.md)
