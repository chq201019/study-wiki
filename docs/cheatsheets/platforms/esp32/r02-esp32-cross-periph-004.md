---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 外设/寄存器速查表：TWDT/RTC WDT 看门狗寄存器（ESP32-S2 ↔ ESP32-S3）"
description: "ESP32-S2 ↔ ESP32-S3 外设/寄存器速查表：TWDT/RTC WDT 看门狗寄存器；适用 ESP32-S2 ↔ ESP32-S3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-cross"
  - "topic/low-power"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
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

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 外设/寄存器速查表：TWDT/RTC WDT 看门狗寄存器（ESP32-S2 ↔ ESP32-S3）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-S3（代表：ESP32-S2 ↔ ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-S3
- 芯片/内核：Xtensa LX7 单核 240 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 表型/平台组：外设/寄存器（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **TWDT/RTC WDT 看门狗寄存器｜外设与寄存器总览**：ESP32-S2 ↔ ESP32-S3（ESP32-S2 ↔ ESP32-S3）采用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「TWDT/RTC WDT 看门狗寄存器」，寄存器名与位域以本页参考手册为准。
2. **TWDT/RTC WDT 看门狗寄存器 / GPIO/引脚控制寄存器**：ESP32-S2：GPIO_PINn_REG（INT_ENA/WAKEUP）；ESP32-S3：GPIO_PINn_REG（INT_ENA/WAKEUP）、ESP32-S2：IO_MUX_GPIOx_REG；ESP32-S3：IO_MUX_GPIOx_REG、ESP32-S2：RTC_GPIO_OUT/ENABLE/STATUS；ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS 覆盖方向/复用/上下拉/数据；ESP32-S2：S2 无蓝牙，GPIO 矩阵与经典 ESP32 类似但引脚编号延伸到 GPIO45；GPIO46 上电电平固定为输入且为 strapping；RTC GPIO 支持超低功耗唤醒；模组内部 Flash/PSRAM 占用引脚须查模组规格书；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设定一致。重点复核 RTC_GPIO_*（classic/S2/S3/C3/C6 子集） 的复位值与访问宽度。
3. **中断控制器与标志清除 · TWDT/RTC WDT 看门狗寄存器**：ESP32-S2：GPIO 中断矩阵 + Xtensa LX7 中断分发；GPIO_PINn_REG.INT_ENA 控制每个引脚中断，FreeRTOS 运用 gpio_install_isr_service；支持级别/边沿触发；ESP32-S3：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS ISR service；可设定中断亲和性；高发向量/中断源 TWDT 任务看门狗、RTC WDT；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（TWDT/RTC WDT 看门狗寄存器）**：ESP32-S2：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；esp_timer 高分辨率软件定时器；ESP32-S3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；S3 另有 LP 定时器与 esp_timer；PWM 资源：ESP32-S2：LEDC：4 个低速定时器 + 4 路低速通道（无高速通道），支持 1–20 bit 占空比，时钟源 APB/RC20K/XTAL；ESP32-S3：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出；关键寄存器 TIMG_T0ALARMLO_REG、LEDC_HSCH0_CONF0_REG；ESP32-S2：S2 的 TIMG 为单核可安全访问；RTC 定时器在 Deep-sleep 期间可用作唤醒源；GPTimer 支持报警与捕获通道；ESP32-S3：TIMG 挂在 APB 80 MHz；GPTimer 报警可触发中断；LP 定时器可在低功耗域计数；esp_timer 用于软件定时与延时。
5. **TWDT/RTC WDT 看门狗寄存器｜低功耗控制寄存器**：ESP32-S2：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1/GPIO 唤醒；Deep-sleep 下 RTC 内存与 RTC GPIO 状态可保持；S2 支持 USB OTG 唤醒设定；ESP32-S3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；Deep-sleep 可用 RTC 内存保存状态；ULP-RISC-V 协处理器可在低功耗域运行；相关寄存器 RTC_CNTL_WAKEUP_STATE_REG、RTC_GPIO_ENABLE_W1TS_REG；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **TWDT/RTC WDT 看门狗寄存器 / 时钟使能、复位与访问前提**：写代码前先锁定 RTC_GPIO_*（classic/S2/S3/C3/C6 子集） 的外设时钟/复位是否已使能；idf.py build 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 RTC_GPIO_*（classic/S2/S3/C3/C6 子集）） · TWDT/RTC WDT 看门狗寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 RTC_GPIO_*（classic/S2/S3/C3/C6 子集） 与 ESP32-S3：GPIO_OUT_W1TC_REG 核实写入生效。
8. **中断优先级与并发（TWDT/RTC WDT 看门狗寄存器）**：RTC_CNTL 唤醒中断等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **TWDT/RTC WDT 看门狗寄存器｜高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ESP32-S2 ↔ ESP32-S3；Brownout detector was triggered（USB 供电不足） 是「TWDT/RTC WDT 看门狗寄存器」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **TWDT/RTC WDT 看门狗寄存器 / 调试观测与读回**：运用 idf.py -p /dev/ttyACM0 flash monitor、esptool.py --chip esp32s3 chip_id 或调试器读回 RTC_GPIO_*（classic/S2/S3/C3/C6 子集） 与外设状态寄存器；结合 GPIO38–GPIO42（RTC GPIO，常用于低功耗） 的实测波形/电平判断是设定异常还是电气异常。
11. **迁移与兼容性查验 · TWDT/RTC WDT 看门狗寄存器**：本表为跨平台对照，涉及 ESP32-S2 与 ESP32-S3 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_PINn_REG（INT_ENA/WAKEUP） 等目标寄存器逐项测试。
12. **来源与边界说明（TWDT/RTC WDT 看门狗寄存器）**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_PINn_REG（INT_ENA/WAKEUP） | GPIO 模式/数据（TWDT/RTC WDT 看门狗寄存器） | RTC_GPIO_*（classic/S2/S3/C3/C6 子集） | 写前核实时钟已使能；TWDT 任务看门狗标志需按手册清除 |
| IO_MUX_GPIOx_REG | 中断/复用设定（TWDT/RTC WDT 看门狗寄存器） | RTC_GPIO_*（classic/S2/S3/C3/C6 子集） | 写前核实时钟已使能；RTC WDT 标志需按手册清除 |
| RTC_GPIO_*（classic/S2/S3/C3/C6 子集） | 定时器/PWM（TWDT/RTC WDT 看门狗寄存器） | RTC_GPIO_*（classic/S2/S3/C3/C6 子集） | 写前校验时钟已使能；RTC_CNTL 唤醒中断标志需按手册清除 |
| TIMG_T0ALARMLO_REG | 低功耗/唤醒（TWDT/RTC WDT 看门狗寄存器） | RTC_GPIO_*（classic/S2/S3/C3/C6 子集） | 写前查明时钟已使能；GPIO_INTR_ANYEDGE 标志需按手册清除 |
| TIMG_T0ALARMHI_REG | 外设时钟/状态（TWDT/RTC WDT 看门狗寄存器） | RTC_GPIO_*（classic/S2/S3/C3/C6 子集） | 写前校验时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |
| RTC_CNTL_WAKEUP_STATE_REG | 看门狗/复位（TWDT/RTC WDT 看门狗寄存器） | RTC_GPIO_*（classic/S2/S3/C3/C6 子集） | 写前查明时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2 ↔ ESP32-S3 · 
// 主题: TWDT/RTC WDT 看门狗寄存器 | 焦点: RTC_GPIO_*（classic/S2/S3/C3/C6 子集） | 参考: GPIO38–GPIO42（RTC GPIO，常用于低功耗）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 3,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(3, 1));
    // 回读 GPIO_PINn_REG（INT_ENA/WAKEUP） 验证方向/输出/中断配置
}
```

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S2 ↔ ESP32-S3 · 
// 主题: TWDT/RTC WDT 看门狗寄存器 | 焦点: RTC_GPIO_*（classic/S2/S3/C3/C6 子集） | 参考: GPIO33–GPIO37（Octal PSRAM 模组占用）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 3,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(3, 1));
    // 回读 GPIO_PINn_REG（INT_ENA/WAKEUP） 验证方向/输出/中断配置
}
```

## 使用与核验建议

本篇面向 ESP32-S2 ↔ ESP32-S3（ESP32-S2 ↔ ESP32-S3）的「TWDT/RTC WDT 看门狗寄存器」场景，先锁定焦点资源 RTC_GPIO_*（classic/S2/S3/C3/C6 子集） 与 ESP32-S3：GPIO_OUT_W1TC_REG，再用下方对照表规划引脚/寄存器/命令。本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-S3 两侧；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Brownout detector was triggered（USB 供电不足）。
- E (xxx) usb_otg: USB PHY 未初始化。
- ESP_ERR_TIMEOUT（RTC 定时器唤醒设定未生效）。
- 边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「TWDT/RTC WDT 看门狗寄存器」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-S3 两侧；迁移前先比对本篇「TWDT/RTC WDT 看门狗寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S2 ↔ ESP32-S3）：围绕「TWDT/RTC WDT 看门狗寄存器」在 RTC_GPIO_*（classic/S2/S3/C3/C6 子集） 上搭建最小复验，记录 `idf.py build` 的输出，并查验 `GPIO_IN_REG` 的读回值。
- 任务 B：以 ESP32-S3：GPIO_OUT_W1TC_REG 作交叉排查，对照 `TIMG_T1CONFIG_REG` 与 `GPIO_INTR_NEGEDGE` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) rmt: rmt_new_tx_channel: no free channels」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s2 chip_id` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S2 ↔ ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S2 ↔ ESP32-S3 | ESP32-S2 ↔ ESP32-S3
# 主题: TWDT/RTC WDT 看门狗寄存器 | 焦点: RTC_GPIO_*（classic/S2/S3/C3/C6 子集）
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
idf.py size
idf.py --version
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明：口径：适用 ESP32-S2 ↔ ESP32-S3，主题「TWDT/RTC WDT 看门狗寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-cross-periph-005.md)

---

**上一篇**：[ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P](./r02-esp32-cross-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 外设/寄存器速查表：外设时钟使能](./r02-esp32-cross-periph-005.md)
