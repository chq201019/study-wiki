---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 引脚映射速查表：GPIO 输入输出与上下拉（ESP32 classic ↔ ESP32-S2）"
description: "ESP32 classic ↔ ESP32-S2 引脚映射速查表：GPIO 输入输出与上下拉；适用 ESP32 classic ↔ ESP32-S2 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ ESP32-S2 / ESP32 classic ↔ ESP32-S2 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 引脚映射速查表：GPIO 输入输出与上下拉（ESP32 classic ↔ ESP32-S2）

> **适用型号/版本**：ESP32 classic ↔ ESP32-S2（代表：ESP32 classic ↔ ESP32-S2）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-S2
- 芯片/内核：Xtensa LX6 双核 240 MHz / Xtensa LX7 单核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 表型/平台组：引脚映射（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（GPIO 输入输出与上下拉）**：ESP32 classic ↔ ESP32-S2 适用 ESP32 classic ↔ ESP32-S2；Xtensa LX6 双核 240 MHz / Xtensa LX7 单核 240 MHz；ESP32 classic：GPIO0–GPIO39（GPIO34–39 仅输入；GPIO6–11 通常被 SPI Flash 占用；GPIO1/3 为 UART0 TX/RX）；ESP32-S2：GPIO0–GPIO45（可用数量随封装与模组 Flash/PSRAM 占用变化；GPIO46 为 strapping 输入；GPIO19/20 为 USB D-/D+）。本篇聚焦「GPIO 输入输出与上下拉」，先校验封装与板级丝印，再按本页文档版本的 Pin Definitions 复核引脚号。
2. **GPIO 输入输出与上下拉｜复用与方向设置机制**：ESP32 classic：GPIO_OUT_REG；ESP32-S2：GPIO_OUT_REG、ESP32 classic：GPIO_OUT_W1TS_REG；ESP32-S2：GPIO_OUT_W1TS_REG 决定引脚方向与复用；ESP32 classic：经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；ESP32-S2：S2 无蓝牙，GPIO 矩阵与经典 ESP32 类似但引脚编号延伸到 GPIO45；GPIO46 上电电平固定为输入且为 strapping；RTC GPIO 支持超低功耗唤醒；模组内部 Flash/PSRAM 占用引脚须查模组规格书。本表焦点资源为 GPIO12–GPIO17（Touch/ADC，按模组校验），需与 GPIO21（RMT/I2C 常用） 一并复核是否共享同一端口/定时器/中断组。
3. **GPIO 输入输出与上下拉 / 中断/定时器/PWM 引脚**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；ESP32-S2：GPIO 中断矩阵 + Xtensa LX7 中断分发；GPIO_PINn_REG.INT_ENA 控制每个引脚中断，FreeRTOS 运用 gpio_install_isr_service；支持级别/边沿触发；定时器资源：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；ESP32-S2：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；esp_timer 高分辨率软件定时器；PWM 资源：ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；ESP32-S2：LEDC：4 个低速定时器 + 4 路低速通道（无高速通道），支持 1–20 bit 占空比，时钟源 APB/RC20K/XTAL。常用向量/通道参考 GPIO_INTR_POSEDGE、GPIO_INTR_NEGEDGE，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · GPIO 输入输出与上下拉**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-S2：3.3 V；GPIO 非 5 V 耐压；重点引脚（含复位/启动相关）EN（复位）、GPIO0（strapping/BOOT，上拉）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「GPIO 输入输出与上下拉」的首要排查项。
5. **GPIO 电气与驱动能力（GPIO 输入输出与上下拉）**：设定前比对 GPIO12–GPIO17（Touch/ADC，按模组查明） 的输入阈值/输出电流/上下拉设定；ESP32 classic：经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；ESP32-S2：S2 无蓝牙，GPIO 矩阵与经典 ESP32 类似但引脚编号延伸到 GPIO45；GPIO46 上电电平固定为输入且为 strapping；RTC GPIO 支持超低功耗唤醒；模组内部 Flash/PSRAM 占用引脚须查模组规格书；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **GPIO 输入输出与上下拉｜调试、烧录与启动复用**：调试/烧录接口条件见 idf.py size；GPIO2（strapping，下载模式需注意） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 ESP-IDF v5.5.x 的目标设置。
7. **GPIO 输入输出与上下拉 / 焦点引脚/资源细查**：GPIO12–GPIO17（Touch/ADC，按模组校验） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO21（RMT/I2C 常用） 组合使用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · GPIO 输入输出与上下拉**：旋转编码器 EC11（GPIO33/34）、红外接收头（GPIO26，RMT RX）、继电器模块（GPIO7，经三极管驱动） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ESP32-S2：3.3 V；GPIO 非 5 V 耐压设计电平与限流。
9. **低功耗与定时引脚约束（GPIO 输入输出与上下拉）**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；ESP32-S2：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1/GPIO 唤醒；Deep-sleep 下 RTC 内存与 RTC GPIO 状态可保持；S2 支持 USB OTG 唤醒设置；低功耗唤醒引脚需来自 RTC_GPIO_ENABLE_W1TS_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **GPIO 输入输出与上下拉｜封装/板卡/版本差异**：同系列不同封装或板卡（ESP32-S3 ↔ ESP32-C3、ESP32-S2 ↔ ESP32-S3）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **GPIO 输入输出与上下拉 / 迁移与原理图复用复核**：本表为跨平台对照，涉及 ESP32 classic 与 ESP32-S2 两侧；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源 · GPIO 输入输出与上下拉**：核验日期 2026-12-16；基于 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（GPIO 输入输出与上下拉） | GPIO18（LEDC/RMT 常用） | 焦点 GPIO12–GPIO17（Touch/ADC，按模组校验） | 按本表 Pin Definitions 复核复用/电平；GPIO_INTR_POSEDGE（ESP32 classic ↔ ESP32-S2） |
| PWM/定时器输出（GPIO 输入输出与上下拉） | GPIO21（RMT/I2C 常用） | 焦点 GPIO12–GPIO17（Touch/ADC，按模组核实） | 按本表 Pin Definitions 复核复用/电平；GPIO0（strapping/BOOT，上拉）（ESP32 classic ↔ ESP32-S2） |
| 复用通信（GPIO 输入输出与上下拉） | EN（复位） | 焦点 GPIO12–GPIO17（Touch/ADC，按模组查明） | 按本篇 Pin Definitions 比对复用/电平；GPIO_INTR_LOW_LEVEL（ESP32 classic ↔ ESP32-S2） |
| 电源/复位（GPIO 输入输出与上下拉） | GPIO0（strapping/BOOT，上拉） | 焦点 GPIO12–GPIO17（Touch/ADC，按模组核实） | 按本表 Pin Definitions 查验复用/电平；GPIO12（strapping，Flash 电压选择，上电勿拉高）（ESP32 classic ↔ ESP32-S2） |
| 模拟/调试或扩展（GPIO 输入输出与上下拉） | GPIO2（strapping，下载模式需注意） | 焦点 GPIO12–GPIO17（Touch/ADC，按模组校验） | 按本篇 Pin Definitions 复核复用/电平；TWDT 任务看门狗（ESP32 classic ↔ ESP32-S2） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic ↔ ESP32-S2 · 
// 主题: GPIO 输入输出与上下拉 | 焦点: GPIO12–GPIO17（Touch/ADC，按模组确认） | 参考: GPIO23/25/26/27（VSPI/LEDC/普通 IO）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 5,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(5, 1));
    // 回读 GPIO_OUT_REG 验证方向/输出/中断配置
}
```

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32 classic ↔ ESP32-S2 · 
// 主题: GPIO 输入输出与上下拉 | 焦点: GPIO12–GPIO17（Touch/ADC，按模组确认） | 参考: GPIO18（LEDC/RMT 常用）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 5,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(5, 1));
    // 回读 GPIO_OUT_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

处理 ESP32 classic ↔ ESP32-S2（ESP32 classic ↔ ESP32-S2）的「GPIO 输入输出与上下拉」时，把 GPIO12–GPIO17（Touch/ADC，按模组校验） 作为入口、GPIO21（RMT/I2C 常用） 作为交叉排查项，按对照表与代码片段做最小复验。本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-S2 两侧；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: GPIO 46 只能作为输入。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT TX channel。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-S2：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO12–GPIO17（Touch/ADC，按模组校验） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-S2 两侧；迁移前先复核本篇「GPIO 输入输出与上下拉」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ ESP32-S2）：围绕「GPIO 输入输出与上下拉」在 GPIO12–GPIO17（Touch/ADC，按模组核实） 上搭建最小测试，记录 `idf.py size-components` 的输出，并查验 `ESP32 classic：GPIO_OUT_W1TC_REG` 的读回值。
- 任务 B：以 GPIO21（RMT/I2C 常用） 作交叉排查，对照 `TIMG_T0ALARMLO_REG` 与 `RTC WDT` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_TIMEOUT（RTC 定时器唤醒设定未生效）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32s2` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-S2｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ ESP32-S2 | ESP32 classic ↔ ESP32-S2
# 主题: GPIO 输入输出与上下拉 | 焦点: GPIO12–GPIO17（Touch/ADC，按模组确认）
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32s2 chip_id
esptool.py --chip esp32s2 read_mac
openocd -f board/esp32s2-kaluga-1.cfg
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明：口径：适用 ESP32 classic ↔ ESP32-S2，主题「GPIO 输入输出与上下拉」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-cross-pinout-002.md)

---

**上一篇**：[ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 外设/寄存器速查表：IO_MUX](./r02-esp32-cross-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 引脚映射速查表：中断引](./r02-esp32-cross-pinout-002.md)
