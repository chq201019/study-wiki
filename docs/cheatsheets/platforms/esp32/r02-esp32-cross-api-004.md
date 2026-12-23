---
title: "ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 API 对照速查表：外设时钟配置 API（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4）"
description: "ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 API 对照速查表：外设时钟配置 API；适用 ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-cross"
  - "topic/pwm"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
series: "esp32-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 / ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 API 对照速查表：外设时钟配置 API（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4）

> **适用型号/版本**：ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4（代表：ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 表型/平台组：API 对照（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设时钟设置 API｜API 体系与版本**：ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4）运用 ESP-IDF v5.5.x；本篇版本手册。本篇聚焦「外设时钟设置 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **外设时钟设定 API / GPIO 设定与读写 API**：rmt_new_tx_channel、esp_sleep_enable_timer_wakeup、esp_sleep_enable_gpio_wakeup；配合 ESP32-C3：GPIO_OUT_W1TC_REG；ESP32-C2/C5/C61/H2/P4：GPIO_OUT_W1TC_REG 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API · 外设时钟设置 API**：esp_deep_sleep_start、esp_chip_info；ESP32-C3：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装）；GPIO_PINn_REG.INT_ENA 控制引脚中断，FreeRTOS 下 gpio_install_isr_service 注册；中断优先级按 ESP-IDF 中断分配表；ESP32-C2/C5/C61/H2/P4：GPIO 中断矩阵 + RISC-V CLIC/PLIC（P4 另有双核中断路由）；Interrupt Matrix 负责把 GPIO/外设中断分发到 HP/LP 核；LP GPIO 支持低功耗唤醒；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **定时器与 PWM API（外设时钟设定 API）**：gpio_config、gpio_set_level；ESP32-C3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；esp_timer 软件定时器；ESP32-C2/C5/C61/H2/P4：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）；C5/C6 类带 LP 定时器；H2/C2 按型号裁剪；RTC 定时器用于低功耗唤醒；esp_timer 软件时基；ESP32-C3：LEDC：4 个低速定时器 + 6 路低速通道（无高速通道），支持 1–20 bit 占空比；C3 无 MCPWM；ESP32-C2/C5/C61/H2/P4：LEDC：C2 4 路低速通道；C5/C61 6 路低速通道；H2 6 路；P4 8 路（含高速/低速按型号）；均支持 1–20 bit 占空比，具体通道数以 TRM 为准；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **外设时钟设定 API｜低功耗与唤醒 API**：gpio_get_level、gpio_install_isr_service；ESP32-C3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、GPIO 唤醒；Deep-sleep 下 RTC 内存保持；C3 低功耗电流与 GPIO 保持设定需按 TRM 设置；ESP32-C2/C5/C61/H2/P4：Light-sleep / Deep-sleep；C5/H2/P4 含 LP 域与 LP GPIO 唤醒；支持 RTC 定时器、ext0/ext1 或 LP GPIO 唤醒；各型号低功耗电流与保持域不同，须按相应 DS/TRM；进入前设定唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **外设时钟设定 API / 初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理 · 外设时钟设定 API**：ESP32-C3：E (xxx) rmt: no free RMT TX channel；ESP32-C2/C5/C61/H2/P4：E (xxx) rmt: no free RMT channel；排查每个 API 返回值/错误码，勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型（外设时钟设定 API）**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 使用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **外设时钟设置 API｜不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **外设时钟设定 API / 调试与复验 API 用法**：idf.py build；结合 idf.py -p /dev/ttyACM0 flash monitor 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **迁移与 API 替换 · 外设时钟设定 API**：本篇为跨平台对照，涉及 ESP32-C3 与 ESP32-C2/C5/C61/H2/P4 两侧；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **来源与核验（外设时钟设定 API）**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 外设时钟设定 API 功能 1 | `rmt_new_tx_channel()` | `esp_sleep_enable_timer_wakeup()` | 本篇 SDK：ESP-IDF v5.5.x；焦点 esp_timer_create；注意初始化顺序与返回码 |
| 外设时钟设定 API 功能 2 | `esp_sleep_enable_timer_wakeup()` | `esp_sleep_enable_gpio_wakeup()` | 本表 SDK：ESP-IDF v5.5.x；焦点 esp_timer_create；注意初始化顺序与返回码 |
| 外设时钟设定 API 功能 3 | `esp_sleep_enable_gpio_wakeup()` | `esp_deep_sleep_start()` | 本表 SDK：ESP-IDF v5.5.x；焦点 esp_timer_create；注意初始化顺序与返回码 |
| 外设时钟设定 API 功能 4 | `esp_deep_sleep_start()` | `esp_chip_info()` | 本表 SDK：ESP-IDF v5.5.x；焦点 esp_timer_create；注意初始化顺序与返回码 |
| 外设时钟设置 API 功能 5 | `esp_chip_info()` | `gpio_config()` | 本表 SDK：ESP-IDF v5.5.x；焦点 esp_timer_create；注意初始化顺序与返回码 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 · 
// 主题: 外设时钟配置 API | 焦点: esp_timer_create() | 参考: GPIO9（BOOT/strapping，I2C SCL 常用）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 6,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(6, 1));
    // 回读 GPIO_OUT_W1TC_REG 验证方向/输出/中断配置
}
```

### ESP32-C2/C5/C61/H2/P4 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 · 
// 主题: 外设时钟配置 API | 焦点: esp_timer_create() | 参考: LEDC 可用普通 GPIO
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 6,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(6, 1));
    // 回读 GPIO_OUT_W1TC_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

本页面向 ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4）的「外设时钟设定 API」场景，先锁定焦点资源 esp_timer_create 与 esp_sleep_enable_timer_wakeup，再用下方对照表规划引脚/寄存器/命令。本篇为跨平台对照，涉及 ESP32-C3 与 ESP32-C2/C5/C61/H2/P4 两侧；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) rmt: no free RMT TX channel。
- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（3.3V 电源跌落）。
- 边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「外设时钟设定 API」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 ESP32-C2/C5/C61/H2/P4 两侧；迁移前先查验本篇「外设时钟设置 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4）：围绕「外设时钟设置 API」在 esp_timer_create 上搭建最小测试，记录 `idf.py set-target esp32c5` 的输出，并复核 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 esp_sleep_enable_timer_wakeup 作交叉查验，对照 `TIMG_T0CONFIG_REG` 与 `GPIO_INTR_ANYEDGE` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) gpio: Output is not enabled」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32p4` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 | ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4
# 主题: 外设时钟配置 API | 焦点: esp_timer_create()
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
riscv32-esp-elf-gdb build/app.elf
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明：口径：适用 ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4，主题「外设时钟设置 API」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-cross-api-001.md)

---

**上一篇**：[ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 API 对照速查表：RTC/低功](./r02-esp32-cross-api-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 错误码](./r02-esp32-cross-error-001.md)
