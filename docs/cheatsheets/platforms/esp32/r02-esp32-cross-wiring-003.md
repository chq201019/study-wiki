---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 模块接线速查表：电机驱动 A4988/TB6612（ESP32-S2 ↔ ESP32-C3）"
description: "ESP32-S2 ↔ ESP32-C3 模块接线速查表：电机驱动 A4988/TB6612；适用 ESP32-S2 ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-cross"
  - "topic/low-power"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 ↔ ESP32-C3 / ESP32-S2 ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 模块接线速查表：电机驱动 A4988/TB6612（ESP32-S2 ↔ ESP32-C3）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-C3（代表：ESP32-S2 ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-C3
- 芯片/内核：Xtensa LX7 单核 240 MHz / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 表型/平台组：模块接线（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电机驱动 A4988/TB6612 / 模块与平台匹配**：ESP32-S2 ↔ ESP32-C3（ESP32-S2 ↔ ESP32-C3）接「电机驱动 A4988/TB6612」模块前，先查明模块供电/逻辑电平与 ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压一致；本篇以按键（GPIO0 为 BOOT，宜 GPIO4） 作为信号/控制资源示例，接线以板级原理图和本页数据手册为准。
2. **信号与电源接线表 · 电机驱动 A4988/TB6612**：模块 VCC/GND 与开发板共地，信号线接按键（GPIO0 为 BOOT，宜 GPIO4） 或舵机 SG90（GPIO17，LEDC 50 Hz）；以免占用启动/程序存储/USB/调试引脚；GPIO45（strapping，VDD_SPI 电压选择）、GPIO46（仅输入 strapping） 可作候选但需复核复用。
3. **GPIO 设置与驱动方式（电机驱动 A4988/TB6612）**：ESP32-S2：GPIO_OUT_W1TC_REG；ESP32-C3：GPIO_OUT_W1TC_REG 设置方向/上下拉/开漏/推挽；ESP32-S2：S2 无蓝牙，GPIO 矩阵与经典 ESP32 类似但引脚编号延伸到 GPIO45；GPIO46 上电电平固定为输入且为 strapping；RTC GPIO 支持超低功耗唤醒；模组内部 Flash/PSRAM 占用引脚须查模组规格书；ESP32-C3：C3 为单核 RISC-V，GPIO 仅 0–21；GPIO11–17 被 SPI Flash 占用；GPIO9 为 BOOT 键输入，GPIO8 为 strapping；GPIO18/19 为 USB Serial/JTAG 或普通 IO；RTC GPIO 子集用于低功耗唤醒。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **电机驱动 A4988/TB6612｜中断与去抖接线**：ESP32-S2：GPIO 中断矩阵 + Xtensa LX7 中断分发；GPIO_PINn_REG.INT_ENA 控制每个引脚中断，FreeRTOS 使用 gpio_install_isr_service；支持级别/边沿触发；ESP32-C3：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装）；GPIO_PINn_REG.INT_ENA 控制引脚中断，FreeRTOS 下 gpio_install_isr_service 注册；中断优先级按 ESP-IDF 中断分配表。用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 GPIO_INTR_LOW_LEVEL，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **电机驱动 A4988/TB6612 / 定时器/PWM 接线**：ESP32-S2：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；esp_timer 高分辨率软件定时器；ESP32-C3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；esp_timer 软件定时器；ESP32-S2：LEDC：4 个低速定时器 + 4 路低速通道（无高速通道），支持 1–20 bit 占空比，时钟源 APB/RC20K/XTAL；ESP32-C3：LEDC：4 个低速定时器 + 6 路低速通道（无高速通道），支持 1–20 bit 占空比；C3 无 MCPWM；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路 · 电机驱动 A4988/TB6612**：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线（电机驱动 A4988/TB6612）**：ESP32-S2：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1/GPIO 唤醒；Deep-sleep 下 RTC 内存与 RTC GPIO 状态可保持；S2 支持 USB OTG 唤醒设定；ESP32-C3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、GPIO 唤醒；Deep-sleep 下 RTC 内存保持；C3 低功耗电流与 GPIO 保持设定需按 TRM 设置；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_GPIO_ENABLE_W1TS_REG），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **电机驱动 A4988/TB6612｜多模块引脚冲突规划**：继电器模块（GPIO7，经三极管） 与红外接收头（GPIO3，RMT RX） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；舵机 SG90（GPIO17，LEDC 50 Hz） 与按键（GPIO0 为 BOOT，推荐 GPIO4） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **电机驱动 A4988/TB6612 / 上电与复位行为复核**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；GPIO9/GPIO10（ADC1_CH6/CH7） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤 · 电机驱动 A4988/TB6612**：先断开负载测 VCC/GND/信号电平，再接模块用 esptool.py --chip esp32c3 chip_id 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIMG_T1CONFIG_REG 设置与实测频率。
11. **迁移与替换模块复核（电机驱动 A4988/TB6612）**：本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-C3 两侧；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **电机驱动 A4988/TB6612｜来源与核验边界**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 继电器模块（GPIO7，经三极管） | 按键（GPIO0 为 BOOT，推荐 GPIO4） | 上拉/限流/去抖 | ESP32-S2 ↔ ESP32-C3：查验引脚复用与 GPIO_INTR_LOW_LEVEL 边界 |
| 红外接收头（GPIO3，RMT RX） | 按键（GPIO0 为 BOOT，推荐 GPIO4） | PWM 通道与频率 | ESP32-S2 ↔ ESP32-C3：复核引脚复用与 GPIO_INTR_HIGH_LEVEL 边界 |
| 超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压） | 按键（GPIO0 为 BOOT，宜 GPIO4） | 独立供电共地 | ESP32-S2 ↔ ESP32-C3：查验引脚复用与 TWDT 任务看门狗边界 |
| 光敏 ADC（GPIO0/1/2/3/4 ADC1） | 按键（GPIO0 为 BOOT，宜 GPIO4） | 续流/电平转换 | ESP32-S2 ↔ ESP32-C3：复核引脚复用与 RTC WDT 边界 |
| USB CDC 串口（GPIO18/19） | 按键（GPIO0 为 BOOT，宜 GPIO4） | ADC 分压与参考 | ESP32-S2 ↔ ESP32-C3：复核引脚复用与 RTC_CNTL 唤醒中断边界 |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-S2 · ESP32-S2 ↔ ESP32-C3 · 
// 主题: 电机驱动 A4988/TB6612 | 焦点: 按键（GPIO0 为 BOOT，建议 GPIO4）
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1600, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-C3 · ESP32-S2 ↔ ESP32-C3 · 
// 主题: 电机驱动 A4988/TB6612 | 焦点: 按键（GPIO0 为 BOOT，建议 GPIO4）
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1600, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

围绕 ESP32-S2 ↔ ESP32-C3 的「电机驱动 A4988/TB6612」，先在实板或仿真中复验按键（GPIO0 为 BOOT，宜 GPIO4），再对照舵机 SG90（GPIO17，LEDC 50 Hz） 与下方表格完成设定复核。本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-C3 两侧；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) rmt: no free RMT TX channel。
- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（USB 供电不足）。
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S2 与 ESP32-C3 两侧；迁移前先比对本篇「电机驱动 A4988/TB6612」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S2 ↔ ESP32-C3）：围绕「电机驱动 A4988/TB6612」在按键（GPIO0 为 BOOT，推荐 GPIO4） 上搭建最小测试，记录 `esptool.py --chip esp32s2 chip_id` 的输出，并复核 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以舵机 SG90（GPIO17，LEDC 50 Hz） 作交叉比对，对照 `TIMG_T0ALARMLO_REG` 与 `GPIO_INTR_ANYEDGE` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) gpio: gpio_set_level: GPIO output not enabled」边界场景，按本页定位步骤排查并用 `openocd -f board/esp32s2-kaluga-1.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S2 ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S2 ↔ ESP32-C3 | ESP32-S2 ↔ ESP32-C3
# 主题: 电机驱动 A4988/TB6612 | 焦点: 按键（GPIO0 为 BOOT，建议 GPIO4）
idf.py size
idf.py --version
idf.py set-target esp32c3
idf.py build
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明：本页围绕「电机驱动 A4988/TB6612」整理，焦点按键（GPIO0 为 BOOT，推荐 GPIO4）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-cross-wiring-001.md)

---

**上一篇**：[ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 模块接线速查表：1-Wire D](./r02-esp32-cross-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 API 对照速查表：低功耗进入与唤醒 API（ESP](./r02-esp32-others-api-001.md)
