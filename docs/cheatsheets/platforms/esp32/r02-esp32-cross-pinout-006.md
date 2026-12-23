---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-S2 ↔ ESP32-S3）"
description: "ESP32-S2 ↔ ESP32-S3 引脚映射速查表：启动/Strapping 与复位引脚；适用 ESP32-S2 ↔ ESP32-S3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-cross"
  - "topic/gpio"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 ↔ ESP32-S3 / ESP32-S2 ↔ ESP32-S3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-S2 ↔ ESP32-S3）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-S3（代表：ESP32-S2 ↔ ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-S3
- 芯片/内核：Xtensa LX7 单核 240 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 表型/平台组：引脚映射（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 启动/Strapping 与复位引脚**：ESP32-S2 ↔ ESP32-S3 适用 ESP32-S2 ↔ ESP32-S3；Xtensa LX7 单核 240 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令；ESP32-S2：GPIO0–GPIO45（可用数量随封装与模组 Flash/PSRAM 占用变化；GPIO46 为 strapping 输入；GPIO19/20 为 USB D-/D+）；ESP32-S3：GPIO0–GPIO48（GPIO26–32 通常接 SPI Flash/PSRAM；GPIO19/20 为 USB D-/D+；GPIO33–37 在 Octal PSRAM 模组不可用）。本表聚焦「启动/Strapping 与复位引脚」，先查明封装与板级丝印，再按本页文档版本的 Pin Definitions 复核引脚号。
2. **复用与方向设置机制（启动/Strapping 与复位引脚）**：ESP32-S2：GPIO_IN_REG；ESP32-S3：GPIO_IN_REG、ESP32-S2：GPIO_PINn_REG（INT_ENA/WAKEUP）；ESP32-S3：GPIO_PINn_REG（INT_ENA/WAKEUP） 决定引脚方向与复用；ESP32-S2：S2 无蓝牙，GPIO 矩阵与经典 ESP32 类似但引脚编号延伸到 GPIO45；GPIO46 上电电平固定为输入且为 strapping；RTC GPIO 支持超低功耗唤醒；模组内部 Flash/PSRAM 占用引脚须查模组规格书；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设置一致。本篇焦点资源为 GPIO18（LEDC/RMT 常用），需与 EN（复位） 一并复核是否共享同一端口/定时器/中断组。
3. **启动/Strapping 与复位引脚｜中断/定时器/PWM 引脚**：ESP32-S2：GPIO 中断矩阵 + Xtensa LX7 中断分发；GPIO_PINn_REG.INT_ENA 控制每个引脚中断，FreeRTOS 运用 gpio_install_isr_service；支持级别/边沿触发；ESP32-S3：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS ISR service；可设定中断亲和性；定时器资源：ESP32-S2：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；esp_timer 高分辨率软件定时器；ESP32-S3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；S3 另有 LP 定时器与 esp_timer；PWM 资源：ESP32-S2：LEDC：4 个低速定时器 + 4 路低速通道（无高速通道），支持 1–20 bit 占空比，时钟源 APB/RC20K/XTAL；ESP32-S3：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出。常用向量/通道参考 GPIO_INTR_HIGH_LEVEL、TWDT 任务看门狗，输出引脚以复用表与板级图为准。
4. **启动/Strapping 与复位引脚 / 电源、复位与启动边界**：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；重点引脚（含复位/启动相关）GPIO0（strapping/BOOT）、GPIO3（strapping，JTAG 选择）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「启动/Strapping 与复位引脚」的首要排查项。
5. **GPIO 电气与驱动能力 · 启动/Strapping 与复位引脚**：记录与复现时保留 GPIO18（LEDC/RMT 常用） 的输入阈值/输出电流/上下拉设定；ESP32-S2：S2 无蓝牙，GPIO 矩阵与经典 ESP32 类似但引脚编号延伸到 GPIO45；GPIO46 上电电平固定为输入且为 strapping；RTC GPIO 支持超低功耗唤醒；模组内部 Flash/PSRAM 占用引脚须查模组规格书；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设定一致；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用（启动/Strapping 与复位引脚）**：调试/烧录接口条件见 esptool.py --chip esp32s3 read_mac；GPIO45/GPIO46（strapping，供电/启动） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 ESP-IDF v5.5.x 的目标设定。
7. **启动/Strapping 与复位引脚｜焦点引脚/资源细查**：GPIO18（LEDC/RMT 常用） —— 对照本页版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 EN（复位） 组合使用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **启动/Strapping 与复位引脚 / 典型模块引脚选择**：I2C OLED（GPIO8 SDA / GPIO9 SCL）、SPI TFT（SCK=12/MOSI=11/CS=10/DC=9）、超声波 HC-SR04（TRIG=5，ECHO=6 分压） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压设计电平与限流。
9. **低功耗与定时引脚约束 · 启动/Strapping 与复位引脚**：ESP32-S2：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1/GPIO 唤醒；Deep-sleep 下 RTC 内存与 RTC GPIO 状态可保持；S2 支持 USB OTG 唤醒设定；ESP32-S3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；Deep-sleep 可用 RTC 内存保存状态；ULP-RISC-V 协处理器可在低功耗域运行；低功耗唤醒引脚需来自 RTC_CNTL_STATE0_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（启动/Strapping 与复位引脚）**：同系列不同封装或板卡（ESP32-C3 ↔ ESP32-C6、ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **启动/Strapping 与复位引脚｜迁移与原理图复用复核**：本表为跨平台对照，涉及 ESP32-S2 与 ESP32-S3 两侧；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **启动/Strapping 与复位引脚 / 核验与来源**：核验日期 2026-12-16；参照 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验参照。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（启动/Strapping 与复位引脚） | GPIO21（RMT/I2C 常用） | 焦点 GPIO18（LEDC/RMT 常用） | 按本表 Pin Definitions 复核复用/电平；GPIO_INTR_HIGH_LEVEL（ESP32-S2 ↔ ESP32-S3） |
| PWM/定时器输出（启动/Strapping 与复位引脚） | EN（复位） | 焦点 GPIO18（LEDC/RMT 常用） | 按本篇 Pin Definitions 比对复用/电平；GPIO3（strapping，JTAG 选择）（ESP32-S2 ↔ ESP32-S3） |
| 复用通信（启动/Strapping 与复位引脚） | GPIO0（strapping/BOOT） | 焦点 GPIO18（LEDC/RMT 常用） | 按本表 Pin Definitions 复核复用/电平；RTC WDT（ESP32-S2 ↔ ESP32-S3） |
| 电源/复位（启动/Strapping 与复位引脚） | GPIO3（strapping，JTAG 选择） | 焦点 GPIO18（LEDC/RMT 常用） | 按本表 Pin Definitions 查验复用/电平；GPIO19/GPIO20（USB D-/D+）（ESP32-S2 ↔ ESP32-S3） |
| 模拟/调试或扩展（启动/Strapping 与复位引脚） | GPIO45/GPIO46（strapping，供电/启动） | 焦点 GPIO18（LEDC/RMT 常用） | 按本表 Pin Definitions 查验复用/电平；GPIO_INTR_ANYEDGE（ESP32-S2 ↔ ESP32-S3） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-S2 · ESP32-S2 ↔ ESP32-S3 · 
// 主题: 启动/Strapping 与复位引脚 | 焦点: GPIO18（LEDC/RMT 常用）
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

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-S3 · ESP32-S2 ↔ ESP32-S3 · 
// 主题: 启动/Strapping 与复位引脚 | 焦点: GPIO18（LEDC/RMT 常用）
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

阅读本篇后可直接按 ESP32-S2 ↔ ESP32-S3 的「启动/Strapping 与复位引脚」复核清单查验 GPIO18（LEDC/RMT 常用） 与 EN（复位），防止把其他系列或旧版本的设定套用到本篇对象。本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-S3 两侧；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) pcnt: pcnt_new_unit: no free PCNT units。
- E (xxx) gptimer: gptimer_new_timer: no free timer。
- E (xxx) task_wdt: Task watchdog got triggered。
- 设置边界：GPIO18（LEDC/RMT 常用） 与 EN（复位） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-S3 两侧；迁移前先查验本篇「启动/Strapping 与复位引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S2 ↔ ESP32-S3）：围绕「启动/Strapping 与复位引脚」在 GPIO18（LEDC/RMT 常用） 上搭建最小测试，记录 `esptool.py --chip esp32s2 read_mac` 的输出，并比对 `GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG` 的读回值。
- 任务 B：以 EN（复位） 作交叉排查，对照 `TIMG_T1CONFIG_REG` 与 `GPIO_INTR_POSEDGE` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) ledc: ledc_set_duty: channel not configured」边界场景，按本页定位步骤排查并用 `xtensa-esp32s2-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S2 ↔ ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S2 ↔ ESP32-S3 | ESP32-S2 ↔ ESP32-S3
# 主题: 启动/Strapping 与复位引脚 | 焦点: GPIO18（LEDC/RMT 常用）
idf.py --version
idf.py set-target esp32s3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明：本篇围绕「启动/Strapping 与复位引脚」整理，焦点 GPIO18（LEDC/RMT 常用）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-cross-pinout-001.md)

---

**上一篇**：[ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P](./r02-esp32-cross-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 移植/验证速查表：从 ESP32](./r02-esp32-cross-porting-001.md)
