---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）"
description: "ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 模块接线速查表：光敏/LDR 与 ADC 分压；适用 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-cross"
  - "topic/timer"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 / ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（代表：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 表型/平台组：模块接线（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（光敏/LDR 与 ADC 分压）**：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）接「光敏/LDR 与 ADC 分压」模块前，先校验模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连） 一致；本篇以舵机 SG90（LEDC 50 Hz） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **光敏/LDR 与 ADC 分压｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接舵机 SG90（LEDC 50 Hz） 或无源蜂鸣器（LEDC）；防止占用启动/程序存储/USB/调试引脚；SPI 常用 SCK/MOSI/MISO/CS、ADC 输入引脚（按型号 DS） 可作候选但需比对复用。
3. **光敏/LDR 与 ADC 分压 / GPIO 设置与驱动方式**：ESP32 classic：GPIO_OUT_REG；ESP32-C2/C5/C61/H2/P4：GPIO_OUT_REG 设置方向/上下拉/开漏/推挽；ESP32 classic：经典 ESP32 使用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；ESP32-C2/C5/C61/H2/P4：C5 支持 Wi-Fi 6/双频与 802.15.4；C2 为成本型 Wi-Fi/BLE；H2 为 BLE/802.15.4 无 Wi-Fi；C61 为 C6 精简版；P4 为高性能应用处理器（含 MIPI/USB/以太网，无 Wi-Fi 需外挂）。各型号 Flash 占用引脚、strapping 与 LP GPIO 务必查相应 DS/TRM。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 光敏/LDR 与 ADC 分压**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；ESP32-C2/C5/C61/H2/P4：GPIO 中断矩阵 + RISC-V CLIC/PLIC（P4 另有双核中断路由）；Interrupt Matrix 负责把 GPIO/外设中断分发到 HP/LP 核；LP GPIO 支持低功耗唤醒。用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 GPIO_INTR_POSEDGE，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（光敏/LDR 与 ADC 分压）**：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；ESP32-C2/C5/C61/H2/P4：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）；C5/C6 类带 LP 定时器；H2/C2 按型号裁剪；RTC 定时器用于低功耗唤醒；esp_timer 软件时基；ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；ESP32-C2/C5/C61/H2/P4：LEDC：C2 4 路低速通道；C5/C61 6 路低速通道；H2 6 路；P4 8 路（含高速/低速按型号）；均支持 1–20 bit 占空比，具体通道数以 TRM 为准；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **光敏/LDR 与 ADC 分压｜电平转换与保护电路**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **光敏/LDR 与 ADC 分压 / 低功耗与唤醒接线**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；ESP32-C2/C5/C61/H2/P4：Light-sleep / Deep-sleep；C5/H2/P4 含 LP 域与 LP GPIO 唤醒；支持 RTC 定时器、ext0/ext1 或 LP GPIO 唤醒；各型号低功耗电流与保持域不同，须按相应 DS/TRM；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_CNTL_WAKEUP_STATE_REG），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 光敏/LDR 与 ADC 分压**：触摸/霍尔传感器（RTC GPIO） 与超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；无源蜂鸣器（LEDC） 与舵机 SG90（LEDC 50 Hz） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查（光敏/LDR 与 ADC 分压）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；EN/CHIP_PU（复位） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **光敏/LDR 与 ADC 分压｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 idf.py set-target esp32 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 LEDC_HSTIMER0_CONF_REG 设置与实测频率。
11. **光敏/LDR 与 ADC 分压 / 迁移与替换模块复核**：本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4 两侧；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 光敏/LDR 与 ADC 分压**：核验日期 2026-12-16；参照 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 触摸/霍尔传感器（RTC GPIO） | 舵机 SG90（LEDC 50 Hz） | 上拉/限流/去抖 | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4：比对引脚复用与 GPIO_INTR_POSEDGE 边界 |
| 超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | 舵机 SG90（LEDC 50 Hz） | PWM 通道与频率 | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4：比对引脚复用与 GPIO_INTR_NEGEDGE 边界 |
| 光敏/LDR 模拟输入（GPIO34 ADC1） | 舵机 SG90（LEDC 50 Hz） | 独立供电共地 | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4：查验引脚复用与 GPIO_INTR_LOW_LEVEL 边界 |
| 按键（避让 BOOT/strapping 引脚） | 舵机 SG90（LEDC 50 Hz） | 续流/电平转换 | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4：比对引脚复用与 GPIO_INTR_HIGH_LEVEL 边界 |
| PWM 调光 LED（LEDC 通道） | 舵机 SG90（LEDC 50 Hz） | ADC 分压与参考 | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4：复核引脚复用与 LP_GPIO 唤醒中断边界 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · 
// 主题: 光敏/LDR 与 ADC 分压 | 焦点: 舵机 SG90（LEDC 50 Hz） | 参考: GPIO6–GPIO11（SPI Flash 占用）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 7,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(7, 1));
    // 回读 GPIO_OUT_REG 验证方向/输出/中断配置
}
```

### ESP32-C2/C5/C61/H2/P4 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · 
// 主题: 光敏/LDR 与 ADC 分压 | 焦点: 舵机 SG90（LEDC 50 Hz） | 参考: SPI 常用 SCK/MOSI/MISO/CS
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 7,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(7, 1));
    // 回读 GPIO_OUT_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

处理 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）的「光敏/LDR 与 ADC 分压」时，把舵机 SG90（LEDC 50 Hz） 作为入口、无源蜂鸣器（LEDC） 作为交叉比对项，按对照表与代码片段做最小复验。本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4 两侧；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: Output is not enabled。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT channel。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点舵机 SG90（LEDC 50 Hz） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4 两侧；迁移前先查验本篇「光敏/LDR 与 ADC 分压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）：围绕「光敏/LDR 与 ADC 分压」在舵机 SG90（LEDC 50 Hz） 上搭建最小复验，记录 `idf.py set-target esp32c2` 的输出，并复核 `ESP32 classic：RTC_GPIO_OUT/ENABLE/STATUS` 的读回值。
- 任务 B：以无源蜂鸣器（LEDC） 作交叉排查，对照 `TIMG_T0CONFIG_REG` 与 `TWDT 任务看门狗` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「idf.py: Target 'esp32c5' not found（IDF 版本过旧）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32h2` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4
# 主题: 光敏/LDR 与 ADC 分压 | 焦点: 舵机 SG90（LEDC 50 Hz）
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明：口径：适用 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4，主题「光敏/LDR 与 ADC 分压」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-cross-wiring-002.md)

---

**上一篇**：[ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C3 工具链命令速查表：批量编译与复现](./r02-esp32-cross-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 模块接线速查表：1-Wire D](./r02-esp32-cross-wiring-002.md)
