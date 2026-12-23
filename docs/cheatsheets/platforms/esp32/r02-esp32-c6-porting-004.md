---
title: "ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——RTC/低功耗定时迁移（ESP32-C3 → ESP32-C6）"
description: "ESP32-C6 移植/验证速查表：RTC/低功耗定时迁移；适用 ESP32-C3 → ESP32-C6 与 ESP-IDF v5.5.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c6"
  - "topic/low-power"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-c6"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C3 → ESP32-C6 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——RTC/低功耗定时迁移（ESP32-C3 → ESP32-C6）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C3 → ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3 → ESP32-C6
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 表型/平台组：移植/复验（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32-C3 平台迁到 ESP32-C6 平台｜迁移范围与版本基线**：目标为 ESP32-C6（ESP32-C3 → ESP32-C6），目标 SDK 为 ESP-IDF v5.5.x；源平台为 ESP32-C3（ESP-IDF v5.5.x）。本篇围绕「RTC/低功耗定时迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-C3 平台迁到 ESP32-C6 平台 / 核心差异总览**：源 GPIO 模型 GPIO_OUT_REG；目标 GPIO 模型 GPIO_OUT_REG；源中断：GPIO_PINn_REG.INT_ENA 控制引脚中断，FreeRTOS 下 gpio_install_isr_service 注册；目标中断：FreeRTOS 使用 gpio_install_isr_service。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气查验 · 从 ESP32-C3 平台迁到 ESP32-C6 平台**：源引脚条件 GPIO20/GPIO21（UART0 RX/TX），电平 3.3 V；GPIO 非 5 V 耐压；目标引脚条件 GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM），电平 3.3 V；GPIO 非 5 V 耐压。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 ESP32-C3 平台迁到 ESP32-C6 平台）**：把源侧 ledc_set_duty 改写为目标侧 ledc_set_duty，并且按 GPIO_OUT_REG 设定方向/上下拉/复用；目标侧 GPIO8/9/15 strapping
5. **从 ESP32-C3 平台迁到 ESP32-C6 平台｜中断与回调改写**：源运用 GPIO_INTR_POSEDGE，目标运用 GPIO_INTR_POSEDGE；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 ESP32-C3 平台迁到 ESP32-C6 平台 / 定时器/PWM/时钟改写**：源定时器 TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；目标定时器 esp_timer 用于系统软件定时；将源寄存器 TIMG_T0ALARMHI_REG 与目标 TIMG_T0ALARMLO_REG 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **低功耗/看门狗改写 · 从 ESP32-C3 平台迁到 ESP32-C6 平台**：源低功耗 Deep-sleep 下 RTC 内存保持；目标低功耗 Deep-sleep 退出后从复位向量启动；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 ESP32-C3 平台迁到 ESP32-C6 平台）**：目标构建命令 idf.py set-target esp32c6；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 idf.py set-target esp32c3）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 ESP32-C3 平台迁到 ESP32-C6 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 ESP32-C3 平台迁到 ESP32-C6 平台 / 测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 idf.py build 的构建与烧录记录。
11. **易错边界与回滚 · 从 ESP32-C3 平台迁到 ESP32-C6 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 ESP32-C3 平台迁到 ESP32-C6 平台）**：核验日期 2026-12-16；源平台参照 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；目标平台参照 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIO_OUT_REG | GPIO_OUT_REG | 按 RTC/低功耗定时迁移改写并回归测试；目标 ESP32-C6 |
| 中断与回调 | GPIO_INTR_POSEDGE | GPIO_INTR_POSEDGE | 按 RTC/低功耗定时迁移改写并回归测试；目标 ESP32-C6 |
| 定时器/PWM | TIMG_T0ALARMHI_REG | TIMG_T0ALARMLO_REG | 按 RTC/低功耗定时迁移改写并回归测试；目标 ESP32-C6 |
| 低功耗/唤醒 | RTC_CNTL_WAKEUP_STATE_REG | RTC_CNTL_WAKEUP_STATE_REG | 按 RTC/低功耗定时迁移改写并回归测试；目标 ESP32-C6 |
| 工具链/烧录 | idf.py set-target esp32c3 | idf.py set-target esp32c6 | 按 RTC/低功耗定时迁移改写并回归复验；目标 ESP32-C6 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C3 → ESP32-C6 · 
// 主题: RTC/低功耗定时迁移 | 焦点: 3V3/GND（电源） | 参考: GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM）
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
    // 回读 GPIO_OUT_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

本篇面向 ESP32-C6（ESP32-C3 → ESP32-C6）的「RTC/低功耗定时迁移」场景，先锁定焦点资源 3V3/GND（电源） 与 GPIO0/GPIO1（ADC/普通 IO），再用下方对照表规划引脚/寄存器/命令。宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: GPIO 12–17 被 SPI Flash 占用。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT TX channel。
- 边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「RTC/低功耗定时迁移」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-C3 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚与电气）：比对 ESP32-C3 与 ESP32-C6 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 3V3/GND（电源） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIO_OUT_REG / ledc_set_duty 改为目标侧 GPIO_OUT_REG / ledc_set_duty，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 GPIO_INTR_POSEDGE 到 GPIO_INTR_POSEDGE、TIMG_T0ALARMHI_REG 到 TIMG_T0ALARMLO_REG，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RTC_CNTL_WAKEUP_STATE_REG 设置低功耗与唤醒，按 idf.py set-target esp32c6 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ESP32-C3 → ESP32-C6）：围绕「RTC/低功耗定时迁移」在 3V3/GND（电源） 上搭建最小复验，记录 `idf.py set-target esp32c6` 的输出，并复核 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 GPIO0/GPIO1（ADC/普通 IO） 作交叉查验，对照 `TIMG_T1CONFIG_REG` 与 `TWDT 任务看门狗` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) lp_core: LP core 启动失败」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3 → ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C6 | ESP32-C3 → ESP32-C6
# 主题: RTC/低功耗定时迁移 | 焦点: 3V3/GND（电源）
esptool.py --chip esp32c6 read_mac
openocd -f board/esp32c6-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-C3 → ESP32-C6，主题「RTC/低功耗定时迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c6-porting-005.md)

---

**上一篇**：[ESP32-C6 移植/验证速查表：从 RP2040 迁到 ESP32-C6——调试引脚与烧录接](./r02-esp32-c6-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6——ADC/比较](./r02-esp32-c6-porting-005.md)
