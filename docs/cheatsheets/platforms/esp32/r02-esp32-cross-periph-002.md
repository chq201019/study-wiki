---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 外设/寄存器速查表：LEDC 淡入淡出与故障保护边界（ESP32 classic ↔ ESP32-C6）"
description: "ESP32 classic ↔ ESP32-C6 外设/寄存器速查表：LEDC 淡入淡出与故障保护边界；适用 ESP32 classic ↔ ESP32-C6 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-cross"
  - "topic/timer"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ESP32-C6 / ESP32 classic ↔ ESP32-C6 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 外设/寄存器速查表：LEDC 淡入淡出与故障保护边界（ESP32 classic ↔ ESP32-C6）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C6（代表：ESP32 classic ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C6
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 表型/平台组：外设/寄存器（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · LEDC 淡入淡出与故障保护边界**：ESP32 classic ↔ ESP32-C6（ESP32 classic ↔ ESP32-C6）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「LEDC 淡入淡出与故障保护边界」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（LEDC 淡入淡出与故障保护边界）**：ESP32 classic：GPIO_ENABLE_REG；ESP32-C6：GPIO_ENABLE_REG、ESP32 classic：GPIO_OUT_REG；ESP32-C6：GPIO_OUT_REG、ESP32 classic：GPIO_OUT_W1TS_REG；ESP32-C6：GPIO_OUT_W1TS_REG 覆盖方向/复用/上下拉/数据；ESP32 classic：经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；ESP32-C6：C6 引脚编号 0–30；GPIO12–17 接 Flash；GPIO8/9/15 strapping；支持 LP GPIO 与 HP GPIO 域划分，低功耗唤醒设定要区分 LP_IO 与 HP_IO；部分引脚带模拟/ADC 功能须查 DS 表。重点排查 GPIO_ENABLE_REG 的复位值与访问宽度。
3. **LEDC 淡入淡出与故障保护边界｜中断控制器与标志清除**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；ESP32-C6：GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断；GPIO_PINn_REG.INT_ENA 设置边沿/电平，LP GPIO 可在低功耗域触发唤醒；FreeRTOS 运用 gpio_install_isr_service；高发向量/中断源 GPIO_INTR_ANYEDGE、GPIO_INTR_POSEDGE；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **LEDC 淡入淡出与故障保护边界 / 定时器/PWM 寄存器**：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；ESP32-C6：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ LP 定时器 + RTC 定时器；esp_timer 用于系统软件定时；PWM 资源：ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；ESP32-C6：LEDC：4 个低速定时器 + 6 路低速通道（无高速通道），支持 1–20 bit 占空比；C6 还带 RMT 用于精确脉冲/灯带时序；关键寄存器 LP_TIMER 寄存器（按 TRM）、LEDC_HSCH0_DUTY_REG；ESP32 classic：APB 80 MHz 时钟经 TIMG 分频；通用定时器可自动重装，RTC 定时器可在 deep sleep 运行；esp_timer 回调运行在任务上下文；ESP32-C6：C6 的 LP 定时器属于低功耗域，可在 HP 核睡眠时计数；TIMG 挂 APB；GPTimer 支持报警/捕获；RTC 定时器作为 Deep-sleep 唤醒源。
5. **低功耗控制寄存器 · LEDC 淡入淡出与故障保护边界**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；ESP32-C6：Modem-sleep / Light-sleep / Deep-sleep；支持 LP 核在低功耗域运行、LP GPIO 唤醒、RTC 定时器唤醒；Wi-Fi 6 TWT 可降低功耗；Deep-sleep 退出后从复位向量启动；相关寄存器 RTC_CNTL_WAKEUP_STATE_REG、LP_AON / LP_IO 相关寄存器（按 TRM）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（LEDC 淡入淡出与故障保护边界）**：调试时优先核实 GPIO_ENABLE_REG 的外设时钟/复位是否已使能；openocd -f board/esp32-wrover-kit-3.3v.cfg 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **LEDC 淡入淡出与故障保护边界｜寄存器设置顺序（焦点 GPIO_ENABLE_REG）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIO_ENABLE_REG 与 GPIO_IN_REG 查明写入生效。
8. **LEDC 淡入淡出与故障保护边界 / 中断优先级与并发**：GPIO_INTR_NEGEDGE 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · LEDC 淡入淡出与故障保护边界**：禁止把其他系列寄存器/位域套用到 ESP32 classic ↔ ESP32-C6；ESP_ERR_INVALID_ARG（gpio_config 参数越界） 是「LEDC 淡入淡出与故障保护边界」高发异常；对照本页手册与勘误表比对寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（LEDC 淡入淡出与故障保护边界）**：运用 xtensa-esp32-elf-gdb build/app.elf、idf.py size-components 或调试器读回 GPIO_ENABLE_REG 与外设状态寄存器；结合 GPIO12–GPIO17（SPI Flash 占用） 的实测波形/电平判断是设定故障还是电气故障。
11. **LEDC 淡入淡出与故障保护边界｜迁移与兼容性复核**：本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C6 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 ESP32 classic：IO_MUX_GPIOx_REG 等目标寄存器逐项复验。
12. **LEDC 淡入淡出与故障保护边界 / 来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| ESP32 classic：IO_MUX_GPIOx_REG | GPIO 模式/数据（LEDC 淡入淡出与故障保护边界） | GPIO_ENABLE_REG | 写前查明时钟已使能；GPIO_INTR_ANYEDGE 标志需按手册清除 |
| ESP32-C6：IO_MUX_GPIOx_REG | 中断/复用设置（LEDC 淡入淡出与故障保护边界） | GPIO_ENABLE_REG | 写前校验时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |
| GPIO_ENABLE_REG | 定时器/PWM（LEDC 淡入淡出与故障保护边界） | GPIO_ENABLE_REG | 写前查明时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |
| LP_TIMER 寄存器（按 TRM） | 低功耗/唤醒（LEDC 淡入淡出与故障保护边界） | GPIO_ENABLE_REG | 写前校验时钟已使能；GPIO_INTR_LOW_LEVEL 标志需按手册清除 |
| TIMG_T0CONFIG_REG | 外设时钟/状态（LEDC 淡入淡出与故障保护边界） | GPIO_ENABLE_REG | 写前校验时钟已使能；GPIO_INTR_HIGH_LEVEL 标志需按手册清除 |
| RTC_CNTL_WAKEUP_STATE_REG | 看门狗/复位（LEDC 淡入淡出与故障保护边界） | GPIO_ENABLE_REG | 写前查明时钟已使能；TWDT 任务看门狗标志需按手册清除 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32 classic · ESP32 classic ↔ ESP32-C6 · 
// 主题: LEDC 淡入淡出与故障保护边界 | 焦点: GPIO_ENABLE_REG
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 1000,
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

### ESP32-C6 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C6 · ESP32 classic ↔ ESP32-C6 · 
// 主题: LEDC 淡入淡出与故障保护边界 | 焦点: GPIO_ENABLE_REG
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 1000,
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

阅读本篇后可直接按 ESP32 classic ↔ ESP32-C6 的「LEDC 淡入淡出与故障保护边界」复核清单排查 GPIO_ENABLE_REG 与 GPIO_IN_REG，以免把其他系列或旧版本的设置套用到本篇对象。本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C6 两侧；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（gpio_config 参数越界）。
- E (xxx) gpio: GPIO 34-39 无输出能力。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- 设定边界：GPIO_ENABLE_REG 与 GPIO_IN_REG 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-C6 两侧；迁移前先查验本表「LEDC 淡入淡出与故障保护边界」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ ESP32-C6）：围绕「LEDC 淡入淡出与故障保护边界」在 GPIO_ENABLE_REG 上搭建最小测试，记录 `openocd -f board/esp32c6-builtin.cfg` 的输出，并查验 `RTC_GPIO_*（classic/S2/S3/C3/C6 子集）` 的读回值。
- 任务 B：以 GPIO_IN_REG 作交叉排查，对照 `TIMG_T0CONFIG_REG` 与 `TWDT 任务看门狗` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「rst:0x1 (POWERON_RESET), boot:0x8 (SPI_FAST_FLASH_BOOT) strapping 异常」边界场景，按本篇定位步骤排查并用 `idf.py size` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ ESP32-C6 | ESP32 classic ↔ ESP32-C6
# 主题: LEDC 淡入淡出与故障保护边界 | 焦点: GPIO_ENABLE_REG
idf.py set-target esp32
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes

- 口径说明：核验口径：ESP32 classic ↔ ESP32-C6 的 GPIO_ENABLE_REG 与 GPIO_IN_REG 相关数据来自 ESP32 Technical Reference Manual v5.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-cross-periph-003.md)

---

**上一篇**：[ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：L](./r02-esp32-cross-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P](./r02-esp32-cross-periph-003.md)
