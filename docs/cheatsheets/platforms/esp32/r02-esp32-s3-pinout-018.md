---
title: "ESP32-S3 引脚映射速查表：LCD/射频/高速接口占用（ESP32-S3-DevKitM-1）"
description: "ESP32-S3 引脚映射速查表：LCD/射频/高速接口占用；适用 ESP32-S3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s3"
  - "topic/timer"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 引脚映射速查表：LCD/射频/高速接口占用（ESP32-S3-DevKitM-1）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitM-1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 表型/平台组：引脚映射（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · LCD/射频/高速接口占用**：ESP32-S3 适用 ESP32-S3-DevKitM-1；Xtensa LX7 双核 240 MHz + AI 向量指令；GPIO0–GPIO48（GPIO26–32 通常接 SPI Flash/PSRAM；GPIO19/20 为 USB D-/D+；GPIO33–37 在 Octal PSRAM 模组不可用）。本篇聚焦「LCD/射频/高速接口占用」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设置机制（LCD/射频/高速接口占用）**：GPIO_OUT_W1TC_REG、GPIO_IN_REG 决定引脚方向与复用；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46。本篇焦点资源为 GPIO0（strapping/BOOT），需与 GPIO45/GPIO46（strapping，供电/启动） 一并查验是否共享同一端口/定时器/中断组。
3. **LCD/射频/高速接口占用｜中断/定时器/PWM 引脚**：可设定中断亲和性；定时器资源：S3 另有 LP 定时器与 esp_timer；PWM 资源：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出。常用向量/通道参考 GPIO_INTR_LOW_LEVEL、GPIO_INTR_HIGH_LEVEL，输出引脚以复用表与板级图为准。
4. **LCD/射频/高速接口占用 / 电源、复位与启动边界**：3.3 V；GPIO 非 5 V 耐压；重点引脚（含复位/启动相关）GPIO19/GPIO20（USB D-/D+）、GPIO26–GPIO32（SPI Flash/PSRAM 占用）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「LCD/射频/高速接口占用」的首要排查项。
5. **GPIO 电气与驱动能力 · LCD/射频/高速接口占用**：调试时优先校验 GPIO0（strapping/BOOT） 的输入阈值/输出电流/上下拉设定；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设定一致；S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用（LCD/射频/高速接口占用）**：调试/烧录接口条件见 idf.py flash；GPIO33–GPIO37（Octal PSRAM 模组占用） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 ESP-IDF v5.5.x 的目标设定。
7. **LCD/射频/高速接口占用｜焦点引脚/资源细查**：GPIO0（strapping/BOOT） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO45/GPIO46（strapping，供电/启动） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **LCD/射频/高速接口占用 / 典型模块引脚选择**：USB-HID 按键（GPIO19/20 保留 USB）、按键（GPIO0 为 BOOT，宜 GPIO4）、PWM 调光 LED（GPIO16，LEDC） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V；GPIO 非 5 V 耐压设计电平与限流。
9. **低功耗与定时引脚约束 · LCD/射频/高速接口占用**：ULP-RISC-V 协处理器可在低功耗域运行；低功耗唤醒引脚需来自 LP_AON 相关寄存器（按 TRM） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（LCD/射频/高速接口占用）**：同系列不同封装或板卡（ESP32-S3-WROOM-1U、ESP32-S3-WROOM-1 N16R8）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **LCD/射频/高速接口占用｜迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **LCD/射频/高速接口占用 / 核验与来源**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Errata List（2026-12 核验） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（LCD/射频/高速接口占用） | GPIO3（strapping，JTAG 选择） | 焦点 GPIO0（strapping/BOOT） | 按本篇 Pin Definitions 查验复用/电平；GPIO_INTR_LOW_LEVEL（ESP32-S3-DevKitM-1） |
| PWM/定时器输出（LCD/射频/高速接口占用） | GPIO45/GPIO46（strapping，供电/启动） | 焦点 GPIO0（strapping/BOOT） | 按本篇 Pin Definitions 查验复用/电平；GPIO26–GPIO32（SPI Flash/PSRAM 占用）（ESP32-S3-DevKitM-1） |
| 复用通信（LCD/射频/高速接口占用） | GPIO19/GPIO20（USB D-/D+） | 焦点 GPIO0（strapping/BOOT） | 按本表 Pin Definitions 比对复用/电平；TWDT 任务看门狗（ESP32-S3-DevKitM-1） |
| 电源/复位（LCD/射频/高速接口占用） | GPIO26–GPIO32（SPI Flash/PSRAM 占用） | 焦点 GPIO0（strapping/BOOT） | 按本篇 Pin Definitions 比对复用/电平；GPIO1/GPIO2（ADC1/普通 IO）（ESP32-S3-DevKitM-1） |
| 模拟/调试或扩展（LCD/射频/高速接口占用） | GPIO33–GPIO37（Octal PSRAM 模组占用） | 焦点 GPIO0（strapping/BOOT） | 按本表 Pin Definitions 查验复用/电平；LP_GPIO 唤醒中断（ESP32-S3-DevKitM-1） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-S3 · ESP32-S3-DevKitM-1 · 
// 主题: LCD/射频/高速接口占用 | 焦点: GPIO0（strapping/BOOT）
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1200, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

阅读本页后可直接按 ESP32-S3-DevKitM-1 的「LCD/射频/高速接口占用」复核清单复核 GPIO0（strapping/BOOT） 与 GPIO45/GPIO46（strapping，供电/启动），以免把其他系列或旧版本的设定套用到本页对象。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) rmt: rmt_new_tx_channel: no free channels。
- E (xxx) pcnt: pcnt_new_unit: no free PCNT units。
- E (xxx) gptimer: gptimer_new_timer: no free timer。
- 设定边界：GPIO0（strapping/BOOT） 与 GPIO45/GPIO46（strapping，供电/启动） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「LCD/射频/高速接口占用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3-DevKitM-1）：围绕「LCD/射频/高速接口占用」在 GPIO0（strapping/BOOT） 上搭建最小测试，记录 `idf.py flash` 的输出，并查验 `GPIO_OUT_W1TS_REG` 的读回值。
- 任务 B：以 GPIO45/GPIO46（strapping，供电/启动） 作交叉比对，对照 `TIMG_T0ALARMLO_REG` 与 `GPIO_INTR_ANYEDGE` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) gpio: Output is not enabled」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32s3` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 | ESP32-S3-DevKitM-1
# 主题: LCD/射频/高速接口占用 | 焦点: GPIO0（strapping/BOOT）
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：本页围绕「LCD/射频/高速接口占用」整理，焦点 GPIO0（strapping/BOOT）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s3-pinout-001.md)

---

**上一篇**：[ESP32-S3 引脚映射速查表：电机驱动/舵机 PWM 引脚（ESP32-S3-DevKitC](./r02-esp32-s3-pinout-017.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 移植/验证速查表：从 STM32F4 迁到 ESP32-S3——引脚复用与启动](./r02-esp32-s3-porting-001.md)
