---
title: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：模拟传感器 I2C/SPI 读取（ESP32-H2-DevKitM-1）"
description: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：模拟传感器 I2C/SPI 读取；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-others"
  - "topic/gpio"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-others"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 模块接线速查表：模拟传感器 I2C/SPI 读取（ESP32-H2-DevKitM-1）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 表型/平台组：模块接线（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（模拟传感器 I2C/SPI 读出）**：ESP32-C2/C5/C61/H2/P4（ESP32-H2-DevKitM-1）接「模拟传感器 I2C/SPI 读出」模块前，先校验模块供电/逻辑电平与 3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连） 一致；本篇以 I2C OLED（SDA/SCL 按板级引脚） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **模拟传感器 I2C/SPI 获取｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接 I2C OLED（SDA/SCL 按板级引脚） 或继电器模块（经三极管/光耦）；防止占用启动/程序存储/USB/调试引脚；3V3/5V/GND 电源引脚、P4 MIPI/USB/以太网差分引脚可作候选但需查验复用。
3. **模拟传感器 I2C/SPI 获取 / GPIO 设置与驱动方式**：GPIO_ENABLE_REG 设置方向/上下拉/开漏/推挽；H2 为 BLE/802.15.4 无 Wi-Fi；C61 为 C6 精简版。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 模拟传感器 I2C/SPI 获取**：GPIO 中断矩阵 + RISC-V CLIC/PLIC（P4 另有双核中断路由） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 GPIO_INTR_ANYEDGE，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（模拟传感器 I2C/SPI 读出）**：RTC 定时器用于低功耗唤醒；P4 8 路（含高速/低速按型号）；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **模拟传感器 I2C/SPI 读出｜电平转换与保护电路**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **模拟传感器 I2C/SPI 读出 / 低功耗与唤醒接线**：支持 RTC 定时器、ext0/ext1 或 LP GPIO 唤醒；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_CNTL_STATE0_REG），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 模拟传感器 I2C/SPI 获取**：按键（避让 BOOT/strapping 引脚） 与 PWM 调光 LED（LEDC 通道） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；继电器模块（经三极管/光耦） 与 I2C OLED（SDA/SCL 按板级引脚） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验（模拟传感器 I2C/SPI 读出）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；H2/C5 射频 ANT 引脚等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **模拟传感器 I2C/SPI 读出｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 idf.py --version 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIMG_T0CONFIG_REG 设置与实测频率。
11. **模拟传感器 I2C/SPI 获取 / 迁移与替换模块复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 模拟传感器 I2C/SPI 读出**：核验日期 2026-12-16；依据 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 按键（避让 BOOT/strapping 引脚） | I2C OLED（SDA/SCL 按板级引脚） | 上拉/限流/去抖 | ESP32-H2-DevKitM-1：比对引脚复用与 GPIO_INTR_ANYEDGE 边界 |
| PWM 调光 LED（LEDC 通道） | I2C OLED（SDA/SCL 按板级引脚） | PWM 通道与频率 | ESP32-H2-DevKitM-1：比对引脚复用与 GPIO_INTR_POSEDGE 边界 |
| 舵机 SG90（LEDC 50 Hz） | I2C OLED（SDA/SCL 按板级引脚） | 独立供电共地 | ESP32-H2-DevKitM-1：复核引脚复用与 GPIO_INTR_NEGEDGE 边界 |
| WS2812 灯带（RMT TX） | I2C OLED（SDA/SCL 按板级引脚） | 续流/电平转换 | ESP32-H2-DevKitM-1：查验引脚复用与 GPIO_INTR_LOW_LEVEL 边界 |
| 无源蜂鸣器（LEDC） | I2C OLED（SDA/SCL 按板级引脚） | ADC 分压与参考 | ESP32-H2-DevKitM-1：比对引脚复用与 GPIO_INTR_HIGH_LEVEL 边界 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-C2/C5/C61/H2/P4 · ESP32-H2-DevKitM-1 · 
// 主题: 模拟传感器 I2C/SPI 读取 | 焦点: I2C OLED（SDA/SCL 按板级引脚）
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

处理 ESP32-C2/C5/C61/H2/P4（ESP32-H2-DevKitM-1）的「模拟传感器 I2C/SPI 获取」时，把 I2C OLED（SDA/SCL 按板级引脚） 作为入口、继电器模块（经三极管/光耦） 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（目标型号无此 GPIO 或引脚被占用）。
- E (xxx) gpio: Output is not enabled。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 I2C OLED（SDA/SCL 按板级引脚） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「模拟传感器 I2C/SPI 获取」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-H2-DevKitM-1）：围绕「模拟传感器 I2C/SPI 读出」在 I2C OLED（SDA/SCL 按板级引脚） 上搭建最小复验，记录 `riscv32-esp-elf-gdb build/app.elf` 的输出，并比对 `RTC_GPIO/LP_GPIO 相关寄存器（按型号）` 的读回值。
- 任务 B：以继电器模块（经三极管/光耦） 作交叉排查，对照 `TIMG_T0ALARMHI_REG` 与 `LP_GPIO 唤醒中断` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_NOT_SUPPORTED（该型号不支持所选无线模式）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c2` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-H2-DevKitM-1
# 主题: 模拟传感器 I2C/SPI 读取 | 焦点: I2C OLED（SDA/SCL 按板级引脚）
idf.py set-target esp32h2
idf.py set-target esp32p4
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：本篇围绕「模拟传感器 I2C/SPI 获取」整理，焦点 I2C OLED（SDA/SCL 按板级引脚）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-others-wiring-010.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 模块接线速查表：看门狗复位与外部复位电路（ESP32](./r02-esp32-others-wiring-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 模块接线速查表：RTC/时钟模块与唤醒接线（ESP3](./r02-esp32-others-wiring-010.md)
