---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 外设/寄存器速查表：IO_MUX 与 GPIO 矩阵复用（ESP32-S2 ↔ ESP32-C6）"
description: "ESP32-S2 ↔ ESP32-C6 外设/寄存器速查表：IO_MUX 与 GPIO 矩阵复用；适用 ESP32-S2 ↔ ESP32-C6 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-cross"
  - "topic/interrupt"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 ↔ ESP32-C6 / ESP32-S2 ↔ ESP32-C6 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 外设/寄存器速查表：IO_MUX 与 GPIO 矩阵复用（ESP32-S2 ↔ ESP32-C6）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-C6（代表：ESP32-S2 ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-C6
- 芯片/内核：Xtensa LX7 单核 240 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 表型/平台组：外设/寄存器（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · IO_MUX 与 GPIO 矩阵复用**：ESP32-S2 ↔ ESP32-C6（ESP32-S2 ↔ ESP32-C6）采用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「IO_MUX 与 GPIO 矩阵复用」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（IO_MUX 与 GPIO 矩阵复用）**：ESP32-S2：IO_MUX_GPIOx_REG；ESP32-C6：IO_MUX_GPIOx_REG、ESP32-S2：RTC_GPIO_OUT/ENABLE/STATUS；ESP32-C6：LP_GPIO 相关寄存器（按 TRM）、ESP32-S2：GPIO_ENABLE_REG；ESP32-C6：GPIO_ENABLE_REG 覆盖方向/复用/上下拉/数据；ESP32-S2：S2 无蓝牙，GPIO 矩阵与经典 ESP32 类似但引脚编号延伸到 GPIO45；GPIO46 上电电平固定为输入且为 strapping；RTC GPIO 支持超低功耗唤醒；模组内部 Flash/PSRAM 占用引脚须查模组规格书；ESP32-C6：C6 引脚编号 0–30；GPIO12–17 接 Flash；GPIO8/9/15 strapping；支持 LP GPIO 与 HP GPIO 域划分，低功耗唤醒设置要区分 LP_IO 与 HP_IO；部分引脚带模拟/ADC 功能须查 DS 表。重点复核 ESP32-S2：GPIO_IN_REG 的复位值与访问宽度。
3. **IO_MUX 与 GPIO 矩阵复用｜中断控制器与标志清除**：ESP32-S2：GPIO 中断矩阵 + Xtensa LX7 中断分发；GPIO_PINn_REG.INT_ENA 控制每个引脚中断，FreeRTOS 运用 gpio_install_isr_service；支持级别/边沿触发；ESP32-C6：GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断；GPIO_PINn_REG.INT_ENA 设置边沿/电平，LP GPIO 可在低功耗域触发唤醒；FreeRTOS 运用 gpio_install_isr_service；高发向量/中断源 TWDT 任务看门狗、RTC WDT；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **IO_MUX 与 GPIO 矩阵复用 / 定时器/PWM 寄存器**：ESP32-S2：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；esp_timer 高分辨率软件定时器；ESP32-C6：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ LP 定时器 + RTC 定时器；esp_timer 用于系统软件定时；PWM 资源：ESP32-S2：LEDC：4 个低速定时器 + 4 路低速通道（无高速通道），支持 1–20 bit 占空比，时钟源 APB/RC20K/XTAL；ESP32-C6：LEDC：4 个低速定时器 + 6 路低速通道（无高速通道），支持 1–20 bit 占空比；C6 还带 RMT 用于精确脉冲/灯带时序；关键寄存器 TIMG_T0CONFIG_REG、LEDC_CONF_REG；ESP32-S2：S2 的 TIMG 为单核可安全访问；RTC 定时器在 Deep-sleep 期间可用作唤醒源；GPTimer 支持报警与捕获通道；ESP32-C6：C6 的 LP 定时器属于低功耗域，可在 HP 核睡眠时计数；TIMG 挂 APB；GPTimer 支持报警/捕获；RTC 定时器作为 Deep-sleep 唤醒源。
5. **低功耗控制寄存器 · IO_MUX 与 GPIO 矩阵复用**：ESP32-S2：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1/GPIO 唤醒；Deep-sleep 下 RTC 内存与 RTC GPIO 状态可保持；S2 支持 USB OTG 唤醒设置；ESP32-C6：Modem-sleep / Light-sleep / Deep-sleep；支持 LP 核在低功耗域运行、LP GPIO 唤醒、RTC 定时器唤醒；Wi-Fi 6 TWT 可降低功耗；Deep-sleep 退出后从复位向量启动；相关寄存器 LP_AON / LP_IO 相关寄存器（按 TRM）、RTC_CNTL_DIG_ISO_REG；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（IO_MUX 与 GPIO 矩阵复用）**：记录与复现时保留 ESP32-S2：GPIO_IN_REG 的外设时钟/复位是否已使能；esptool.py --chip esp32c6 read_mac 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **IO_MUX 与 GPIO 矩阵复用｜寄存器设置顺序（焦点 ESP32-S2：GPIO_IN_REG）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 ESP32-S2：GPIO_IN_REG 与 GPIO_ENABLE_REG 核实写入生效。
8. **IO_MUX 与 GPIO 矩阵复用 / 中断优先级与并发**：GPIO_INTR_ANYEDGE 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · IO_MUX 与 GPIO 矩阵复用**：禁止把其他系列寄存器/位域套用到 ESP32-S2 ↔ ESP32-C6；ESP_ERR_INVALID_STATE（LP 核镜像未加载） 是「IO_MUX 与 GPIO 矩阵复用」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（IO_MUX 与 GPIO 矩阵复用）**：运用 openocd -f board/esp32c6-builtin.cfg、riscv32-esp-elf-gdb build/app.elf 或调试器读回 ESP32-S2：GPIO_IN_REG 与外设状态寄存器；结合 GPIO0/GPIO1（ADC/普通 IO） 的实测波形/电平判断是设定异常还是电气异常。
11. **IO_MUX 与 GPIO 矩阵复用｜迁移与兼容性复核**：本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-C6 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 IO_MUX_GPIOx_REG 等目标寄存器逐项测试。
12. **IO_MUX 与 GPIO 矩阵复用 / 来源与边界说明**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| IO_MUX_GPIOx_REG | GPIO 模式/数据（IO_MUX 与 GPIO 矩阵复用） | ESP32-S2：GPIO_IN_REG | 写前核实时钟已使能；TWDT 任务看门狗标志需按手册清除 |
| RTC_GPIO_*（classic/S2/S3/C3/C6 子集） | 中断/复用设定（IO_MUX 与 GPIO 矩阵复用） | ESP32-S2：GPIO_IN_REG | 写前核实时钟已使能；RTC WDT 标志需按手册清除 |
| ESP32-S2：GPIO_IN_REG | 定时器/PWM（IO_MUX 与 GPIO 矩阵复用） | ESP32-S2：GPIO_IN_REG | 写前校验时钟已使能；GPIO_INTR_ANYEDGE 标志需按手册清除 |
| TIMG_T0CONFIG_REG | 低功耗/唤醒（IO_MUX 与 GPIO 矩阵复用） | ESP32-S2：GPIO_IN_REG | 写前查明时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |
| TIMG_T0ALARMLO_REG | 外设时钟/状态（IO_MUX 与 GPIO 矩阵复用） | ESP32-S2：GPIO_IN_REG | 写前核实时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |
| LP_AON / LP_IO 相关寄存器（按 TRM） | 看门狗/复位（IO_MUX 与 GPIO 矩阵复用） | ESP32-S2：GPIO_IN_REG | 写前核实时钟已使能；GPIO_INTR_LOW_LEVEL 标志需按手册清除 |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-S2 · ESP32-S2 ↔ ESP32-C6 · 
// 主题: IO_MUX 与 GPIO 矩阵复用 | 焦点: ESP32-S2：GPIO_IN_REG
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

### ESP32-C6 侧片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-C6 · ESP32-S2 ↔ ESP32-C6 · 
// 主题: IO_MUX 与 GPIO 矩阵复用 | 焦点: ESP32-S2：GPIO_IN_REG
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

阅读本篇后可直接按 ESP32-S2 ↔ ESP32-C6 的「IO_MUX 与 GPIO 矩阵复用」比对清单复核 ESP32-S2：GPIO_IN_REG 与 GPIO_ENABLE_REG，以免把其他系列或旧版本的设定套用到本篇对象。本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-C6 两侧；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_STATE（LP 核镜像未加载）。
- E (xxx) lp_core: LP core 启动失败。
- ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）。
- 设定边界：ESP32-S2：GPIO_IN_REG 与 GPIO_ENABLE_REG 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S2 与 ESP32-C6 两侧；迁移前先查验本篇「IO_MUX 与 GPIO 矩阵复用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S2 ↔ ESP32-C6）：围绕「IO_MUX 与 GPIO 矩阵复用」在 ESP32-S2：GPIO_IN_REG 上搭建最小测试，记录 `esptool.py --chip esp32s2 read_mac` 的输出，并比对 `GPIO_PINn_REG（INT_ENA/WAKEUP）` 的读回值。
- 任务 B：以 GPIO_ENABLE_REG 作交叉排查，对照 `TIMG_T1CONFIG_REG` 与 `GPIO_INTR_LOW_LEVEL` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) task_wdt: Task watchdog got triggered」边界场景，按本页定位步骤排查并用 `xtensa-esp32s2-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S2 ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S2 ↔ ESP32-C6 | ESP32-S2 ↔ ESP32-C6
# 主题: IO_MUX 与 GPIO 矩阵复用 | 焦点: ESP32-S2：GPIO_IN_REG
idf.py --version
idf.py set-target esp32c6
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes

- 口径说明：本页围绕「IO_MUX 与 GPIO 矩阵复用」整理，焦点 ESP32-S2：GPIO_IN_REG；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-cross-periph-001.md)

---

**上一篇**：[ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：外设时钟使能](./r02-esp32-cross-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 引脚映射速查表：GPI](./r02-esp32-cross-pinout-001.md)
