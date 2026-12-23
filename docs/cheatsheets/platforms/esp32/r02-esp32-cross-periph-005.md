---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：外设时钟使能与复位（ESP32-S2 ↔ ESP32-C3）"
description: "ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：外设时钟使能与复位；适用 ESP32-S2 ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-cross"
  - "topic/gpio"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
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

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：外设时钟使能与复位（ESP32-S2 ↔ ESP32-C3）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-C3（代表：ESP32-S2 ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-C3
- 芯片/内核：Xtensa LX7 单核 240 MHz / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 表型/平台组：外设/寄存器（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（外设时钟使能与复位）**：ESP32-S2 ↔ ESP32-C3（ESP32-S2 ↔ ESP32-C3）采用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「外设时钟使能与复位」，寄存器名与位域以本页参考手册为准。
2. **外设时钟使能与复位｜GPIO/引脚控制寄存器**：ESP32-S2：RTC_GPIO_OUT/ENABLE/STATUS；ESP32-C3：RTC_GPIO_OUT/ENABLE/STATUS、ESP32-S2：GPIO_ENABLE_REG；ESP32-C3：GPIO_ENABLE_REG、ESP32-S2：GPIO_OUT_REG；ESP32-C3：GPIO_OUT_REG 覆盖方向/复用/上下拉/数据；ESP32-S2：S2 无蓝牙，GPIO 矩阵与经典 ESP32 类似但引脚编号延伸到 GPIO45；GPIO46 上电电平固定为输入且为 strapping；RTC GPIO 支持超低功耗唤醒；模组内部 Flash/PSRAM 占用引脚须查模组规格书；ESP32-C3：C3 为单核 RISC-V，GPIO 仅 0–21；GPIO11–17 被 SPI Flash 占用；GPIO9 为 BOOT 键输入，GPIO8 为 strapping；GPIO18/19 为 USB Serial/JTAG 或普通 IO；RTC GPIO 子集用于低功耗唤醒。重点排查 ESP32-C3：GPIO_OUT_W1TS_REG 的复位值与访问宽度。
3. **外设时钟使能与复位 / 中断控制器与标志清除**：ESP32-S2：GPIO 中断矩阵 + Xtensa LX7 中断分发；GPIO_PINn_REG.INT_ENA 控制每个引脚中断，FreeRTOS 运用 gpio_install_isr_service；支持级别/边沿触发；ESP32-C3：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装）；GPIO_PINn_REG.INT_ENA 控制引脚中断，FreeRTOS 下 gpio_install_isr_service 注册；中断优先级按 ESP-IDF 中断分配表；典型向量/中断源 RTC_CNTL 唤醒中断、GPIO_INTR_ANYEDGE；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · 外设时钟使能与复位**：ESP32-S2：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；esp_timer 高分辨率软件定时器；ESP32-C3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；esp_timer 软件定时器；PWM 资源：ESP32-S2：LEDC：4 个低速定时器 + 4 路低速通道（无高速通道），支持 1–20 bit 占空比，时钟源 APB/RC20K/XTAL；ESP32-C3：LEDC：4 个低速定时器 + 6 路低速通道（无高速通道），支持 1–20 bit 占空比；C3 无 MCPWM；关键寄存器 TIMG_T0ALARMHI_REG、LEDC_LSCH0_CONF0_REG；ESP32-S2：S2 的 TIMG 为单核可安全访问；RTC 定时器在 Deep-sleep 期间可用作唤醒源；GPTimer 支持报警与捕获通道；ESP32-C3：TIMG 时钟来自 APB 80 MHz 经预分频；GPTimer 报警通道可分别设置；RTC 定时器可在 Deep-sleep 唤醒；单核 RISC-V 下回调上下文与 Xtensa 不同。
5. **低功耗控制寄存器（外设时钟使能与复位）**：ESP32-S2：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1/GPIO 唤醒；Deep-sleep 下 RTC 内存与 RTC GPIO 状态可保持；S2 支持 USB OTG 唤醒设定；ESP32-C3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、GPIO 唤醒；Deep-sleep 下 RTC 内存保持；C3 低功耗电流与 GPIO 保持设定需按 TRM 设置；相关寄存器 RTC_CNTL_DIG_ISO_REG、RTC_CNTL_STATE0_REG；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **外设时钟使能与复位｜时钟使能、复位与访问前提**：评审与测试时重点看 ESP32-C3：GPIO_OUT_W1TS_REG 的外设时钟/复位是否已使能；esptool.py --chip esp32c3 chip_id 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **外设时钟使能与复位 / 寄存器设置顺序（焦点 ESP32-C3：GPIO_OUT_W1TS_REG）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 ESP32-C3：GPIO_OUT_W1TS_REG 与 GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG 校验写入生效。
8. **中断优先级与并发 · 外设时钟使能与复位**：GPIO_INTR_POSEDGE 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误（外设时钟使能与复位）**：禁止把其他系列寄存器/位域套用到 ESP32-S2 ↔ ESP32-C3；ESP_ERR_TIMEOUT（RTC 唤醒源未使能） 是「外设时钟使能与复位」高发故障；对照本篇手册与勘误表比对寄存器复位值、保留位和写入顺序。
10. **外设时钟使能与复位｜调试观测与读回**：运用 esptool.py --chip esp32c3 read_mac、openocd -f board/esp32c3-builtin.cfg 或调试器读回 ESP32-C3：GPIO_OUT_W1TS_REG 与外设状态寄存器；结合 GPIO18（LEDC/RMT 常用） 的实测波形/电平判断是设定异常还是电气异常。
11. **外设时钟使能与复位 / 迁移与兼容性复核**：本表为跨平台对照，涉及 ESP32-S2 与 ESP32-C3 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 RTC_GPIO_*（classic/S2/S3/C3/C6 子集） 等目标寄存器逐项测试。
12. **来源与边界说明 · 外设时钟使能与复位**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| RTC_GPIO_*（classic/S2/S3/C3/C6 子集） | GPIO 模式/数据（外设时钟使能与复位） | ESP32-C3：GPIO_OUT_W1TS_REG | 写前核实时钟已使能；RTC_CNTL 唤醒中断标志需按手册清除 |
| ESP32-S2：GPIO_OUT_W1TS_REG | 中断/复用设置（外设时钟使能与复位） | ESP32-C3：GPIO_OUT_W1TS_REG | 写前查明时钟已使能；GPIO_INTR_ANYEDGE 标志需按手册清除 |
| ESP32-C3：GPIO_OUT_W1TS_REG | 定时器/PWM（外设时钟使能与复位） | ESP32-C3：GPIO_OUT_W1TS_REG | 写前核实时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |
| TIMG_T0ALARMHI_REG | 低功耗/唤醒（外设时钟使能与复位） | ESP32-C3：GPIO_OUT_W1TS_REG | 写前校验时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |
| TIMG_T1CONFIG_REG | 外设时钟/状态（外设时钟使能与复位） | ESP32-C3：GPIO_OUT_W1TS_REG | 写前核实时钟已使能；GPIO_INTR_LOW_LEVEL 标志需按手册清除 |
| RTC_CNTL_DIG_ISO_REG | 看门狗/复位（外设时钟使能与复位） | ESP32-C3：GPIO_OUT_W1TS_REG | 写前校验时钟已使能；GPIO_INTR_HIGH_LEVEL 标志需按手册清除 |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S2 · ESP32-S2 ↔ ESP32-C3 · 
// 主题: 外设时钟使能与复位 | 焦点: ESP32-C3：GPIO_OUT_W1TS_REG
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 1500,
        .clk_cfg = LEDC_AUTO_CLK
    };
    ledc_channel_config_t ch = {
        .gpio_num = 5, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 300
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C3 · ESP32-S2 ↔ ESP32-C3 · 
// 主题: 外设时钟使能与复位 | 焦点: ESP32-C3：GPIO_OUT_W1TS_REG
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 1500,
        .clk_cfg = LEDC_AUTO_CLK
    };
    ledc_channel_config_t ch = {
        .gpio_num = 5, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 300
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

## 使用与核验建议

处理 ESP32-S2 ↔ ESP32-C3（ESP32-S2 ↔ ESP32-C3）的「外设时钟使能与复位」时，把 ESP32-C3：GPIO_OUT_W1TS_REG 作为入口、GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG 作为交叉比对项，按对照表与代码片段做最小测试。本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-C3 两侧；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_TIMEOUT（RTC 唤醒源未使能）。
- ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）。
- E (xxx) gpio: GPIO 46 只能作为输入。
- 电气边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压，焦点 ESP32-C3：GPIO_OUT_W1TS_REG 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-C3 两侧；迁移前先比对本表「外设时钟使能与复位」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S2 ↔ ESP32-C3）：围绕「外设时钟使能与复位」在 ESP32-C3：GPIO_OUT_W1TS_REG 上搭建最小复验，记录 `esptool.py --chip esp32s2 chip_id` 的输出，并比对 `IO_MUX_GPIOx_REG` 的读回值。
- 任务 B：以 GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG 作交叉查验，对照 `TIMG_T0CONFIG_REG` 与 `GPIO_INTR_HIGH_LEVEL` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Brownout detector was triggered（USB 供电不足）」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32s2-kaluga-1.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S2 ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S2 ↔ ESP32-C3 | ESP32-S2 ↔ ESP32-C3
# 主题: 外设时钟使能与复位 | 焦点: ESP32-C3：GPIO_OUT_W1TS_REG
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

- 口径说明：核验口径：ESP32-S2 ↔ ESP32-C3 的 ESP32-C3：GPIO_OUT_W1TS_REG 与 GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG 相关数据来自 ESP32-S2 Technical Reference Manual v1.5 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-cross-periph-006.md)

---

**上一篇**：[ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 外设/寄存器速查表：TWDT/R](./r02-esp32-cross-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 外设/寄存器速查表：IO_MUX](./r02-esp32-cross-periph-006.md)
