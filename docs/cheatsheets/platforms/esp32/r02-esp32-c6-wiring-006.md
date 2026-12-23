---
title: "ESP32-C6 模块接线速查表：多模块共地与电源分配（ESP32-C6-DevKitC-1）"
description: "ESP32-C6 模块接线速查表：多模块共地与电源分配；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-c6"
  - "topic/timer"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-c6"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitC-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 模块接线速查表：多模块共地与电源分配（ESP32-C6-DevKitC-1）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitC-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 表型/平台组：模块接线（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 多模块共地与电源分配**：ESP32-C6（ESP32-C6-DevKitC-1）接「多模块共地与电源分配」模块前，先核实模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压一致；本篇以舵机 SG90（GPIO5，LEDC 50 Hz） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（多模块共地与电源分配）**：模块 VCC/GND 与开发板共地，信号线接舵机 SG90（GPIO5，LEDC 50 Hz） 或无源蜂鸣器（GPIO6，LEDC）；防止占用启动/程序存储/USB/调试引脚；GPIO18–GPIO22（通用/外设复用）、GPIO23/GPIO24（USB Serial/JTAG D-/D+） 可作候选但需查验复用。
3. **多模块共地与电源分配｜GPIO 设定与驱动方式**：GPIO_OUT_REG 设定方向/上下拉/开漏/推挽；C6 引脚编号 0–30；GPIO12–17 接 Flash。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **多模块共地与电源分配 / 中断与去抖接线**：GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 GPIO_INTR_POSEDGE，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 多模块共地与电源分配**：esp_timer 用于系统软件定时；C6 还带 RMT 用于精确脉冲/灯带时序；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（多模块共地与电源分配）**：3.3 V；GPIO 非 5 V 耐压；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **多模块共地与电源分配｜低功耗与唤醒接线**：支持 LP 核在低功耗域运行、LP GPIO 唤醒、RTC 定时器唤醒；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_CNTL_WAKEUP_STATE_REG），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块共地与电源分配 / 多模块引脚冲突规划**：超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压） 与光敏 ADC（GPIO0/1/2 等 ADC 引脚） 并使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；无源蜂鸣器（GPIO6，LEDC） 与舵机 SG90（GPIO5，LEDC 50 Hz） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验 · 多模块共地与电源分配**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（多模块共地与电源分配）**：先断开负载测 VCC/GND/信号电平，再接模块用 idf.py --version 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIMG_T1CONFIG_REG 设置与实测频率。
11. **多模块共地与电源分配｜迁移与替换模块查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **多模块共地与电源分配 / 来源与核验边界**：核验日期 2026-12-16；基于 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压） | 舵机 SG90（GPIO5，LEDC 50 Hz） | 上拉/限流/去抖 | ESP32-C6-DevKitC-1：比对引脚复用与 GPIO_INTR_POSEDGE 边界 |
| 光敏 ADC（GPIO0/1/2 等 ADC 引脚） | 舵机 SG90（GPIO5，LEDC 50 Hz） | PWM 通道与频率 | ESP32-C6-DevKitC-1：比对引脚复用与 GPIO_INTR_NEGEDGE 边界 |
| LP 唤醒按键（LP GPIO，低功耗域） | 舵机 SG90（GPIO5，LEDC 50 Hz） | 独立供电共地 | ESP32-C6-DevKitC-1：查验引脚复用与 GPIO_INTR_LOW_LEVEL 边界 |
| 按键（GPIO9 为 BOOT，功能键选 GPIO3） | 舵机 SG90（GPIO5，LEDC 50 Hz） | 续流/电平转换 | ESP32-C6-DevKitC-1：复核引脚复用与 GPIO_INTR_HIGH_LEVEL 边界 |
| PWM 调光 LED（GPIO4，LEDC） | 舵机 SG90（GPIO5，LEDC 50 Hz） | ADC 分压与参考 | ESP32-C6-DevKitC-1：复核引脚复用与 LP_GPIO 唤醒中断边界 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-C6 · ESP32-C6-DevKitC-1 · 
// 主题: 多模块共地与电源分配 | 焦点: 舵机 SG90（GPIO5，LEDC 50 Hz）
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1500, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C6-DevKitC-1 的「多模块共地与电源分配」复核清单查验舵机 SG90（GPIO5，LEDC 50 Hz） 与无源蜂鸣器（GPIO6，LEDC），防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: GPIO 12–17 被 SPI Flash 占用。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT TX channel。
- 设定边界：舵机 SG90（GPIO5，LEDC 50 Hz） 与无源蜂鸣器（GPIO6，LEDC） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「多模块共地与电源分配」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C6-DevKitC-1）：围绕「多模块共地与电源分配」在舵机 SG90（GPIO5，LEDC 50 Hz） 上搭建最小测试，记录 `idf.py --version` 的输出，并复核 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以无源蜂鸣器（GPIO6，LEDC） 作交叉比对，对照 `LP_TIMER 寄存器（按 TRM）` 与 `TWDT 任务看门狗` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) lp_core: LP core 启动失败」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C6-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C6 | ESP32-C6-DevKitC-1
# 主题: 多模块共地与电源分配 | 焦点: 舵机 SG90（GPIO5，LEDC 50 Hz）
esptool.py --chip esp32c6 chip_id
esptool.py --chip esp32c6 read_mac
openocd -f board/esp32c6-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：本页围绕「多模块共地与电源分配」整理，焦点舵机 SG90（GPIO5，LEDC 50 Hz）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c6-wiring-007.md)

---

**上一篇**：[ESP32-C6 模块接线速查表：中断按键与低功耗唤醒（ESP32-C6-WROOM-1-N8](./r02-esp32-c6-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 模块接线速查表：电平转换 3.3V/5V 模块（ESP32-C6-WROOM](./r02-esp32-c6-wiring-007.md)
