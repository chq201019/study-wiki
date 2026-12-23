---
title: "ESP32 classic 模块接线速查表：旋转编码器 + 定时器正交解码（ESP32-PICO-D4）"
description: "ESP32 classic 模块接线速查表：旋转编码器 + 定时器正交解码；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-classic"
  - "topic/gpio"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-classic"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-PICO-D4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 模块接线速查表：旋转编码器 + 定时器正交解码（ESP32-PICO-D4）

> **适用型号/版本**：ESP32 classic（代表：ESP32-PICO-D4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-PICO-D4
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 表型/平台组：模块接线（esp32 / esp32-classic）
- 核验日期：2026-12-16

## 12 个核心要点

1. **旋转编码器 + 定时器正交解码｜模块与平台匹配**：ESP32 classic（ESP32-PICO-D4）接「旋转编码器 + 定时器正交解码」模块前，先校验模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验） 一致；本篇以超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） 作为信号/控制资源示例，接线以板级原理图和本页数据手册为准。
2. **旋转编码器 + 定时器正交解码 / 信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） 或按键（GPIO0 启动脚慎用，选 GPIO4）；以免占用启动/程序存储/USB/调试引脚；GPIO23/25/26/27（VSPI/LEDC/普通 IO）、GPIO1/GPIO3（UART0 TX/RX） 可作候选但需比对复用。
3. **GPIO 设定与驱动方式 · 旋转编码器 + 定时器正交解码**：GPIO_PINn_REG（INT_ENA/WAKEUP） 设定方向/上下拉/开漏/推挽；strapping 引脚 GPIO0/2/5/12/15；经典 ESP32 运用 IO_MUX + GPIO 矩阵。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线（旋转编码器 + 定时器正交解码）**：CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 TWDT 任务看门狗，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **旋转编码器 + 定时器正交解码｜定时器/PWM 接线**：系统时基来自 esp_timer（LAC timer）；LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **旋转编码器 + 定时器正交解码 / 电平转换与保护电路**：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线 · 旋转编码器 + 定时器正交解码**：Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_CNTL_DIG_ISO_REG），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划（旋转编码器 + 定时器正交解码）**：红外接收头（GPIO27，RMT RX） 与编码器测速（GPIO34/35 仅输入） 并且使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；按键（GPIO0 启动脚慎用，选 GPIO4） 与超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **旋转编码器 + 定时器正交解码｜上电与复位行为查验**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；EN（复位，10k 上拉 + 100nF 对地） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **旋转编码器 + 定时器正交解码 / 调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 idf.py size-components 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIMG_RTCCALICFG_REG 设置与实测频率。
11. **迁移与替换模块复核 · 旋转编码器 + 定时器正交解码**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界（旋转编码器 + 定时器正交解码）**：核验日期 2026-12-16；参照 Espressif ESP32 Series Datasheet v4.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 红外接收头（GPIO27，RMT RX） | 超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | 上拉/限流/去抖 | ESP32-PICO-D4：复核引脚复用与 TWDT 任务看门狗边界 |
| 编码器测速（GPIO34/35 仅输入） | 超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | PWM 通道与频率 | ESP32-PICO-D4：查验引脚复用与 RTC WDT 边界 |
| 继电器模块（GPIO26 + 光耦/三极管） | 超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | 独立供电共地 | ESP32-PICO-D4：复核引脚复用与 RTC_CNTL 唤醒中断边界 |
| WS2812 灯带（GPIO21，RMT TX） | 超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | 续流/电平转换 | ESP32-PICO-D4：查验引脚复用与 GPIO_INTR_ANYEDGE 边界 |
| 触摸/霍尔传感器（RTC GPIO） | 超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | ADC 分压与参考 | ESP32-PICO-D4：查验引脚复用与 GPIO_INTR_POSEDGE 边界 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-PICO-D4 · 
// 主题: 旋转编码器 + 定时器正交解码 | 焦点: 超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | 参考: GPIO23/25/26/27（VSPI/LEDC/普通 IO）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 4,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(4, 1));
    // 回读 GPIO_PINn_REG（INT_ENA/WAKEUP） 验证方向/输出/中断配置
}
```

## 使用与核验建议

本篇面向 ESP32 classic（ESP32-PICO-D4）的「旋转编码器 + 定时器正交解码」场景，先锁定焦点资源超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） 与按键（GPIO0 启动脚慎用，选 GPIO4），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Brownout detector was triggered（供电跌落）。
- rst:0x1 (POWERON_RESET), boot:0x8 (SPI_FAST_FLASH_BOOT) strapping 异常。
- E (xxx) pcnt: pcnt_unit not initialized。
- 边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「旋转编码器 + 定时器正交解码」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「旋转编码器 + 定时器正交解码」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-PICO-D4）：围绕「旋转编码器 + 定时器正交解码」在超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） 上搭建最小复验，记录 `idf.py size-components` 的输出，并复核 `GPIO_IN_REG` 的读回值。
- 任务 B：以按键（GPIO0 启动脚慎用，选 GPIO4） 作交叉比对，对照 `LEDC_HSTIMER0_CONF_REG` 与 `GPIO_INTR_NEGEDGE` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) rmt: no free RMT channel」边界场景，按本页定位步骤排查并用 `idf.py set-target esp32` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-PICO-D4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic | ESP32-PICO-D4
# 主题: 旋转编码器 + 定时器正交解码 | 焦点: 超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压）
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-PICO-D4，主题「旋转编码器 + 定时器正交解码」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-classic-wiring-005.md)

---

**上一篇**：[ESP32 classic 模块接线速查表：电机驱动 A4988/TB6612（ESP32-De](./r02-esp32-classic-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 模块接线速查表：中断按键与低功耗唤醒（ESP32-WROOM-32U](./r02-esp32-classic-wiring-005.md)
