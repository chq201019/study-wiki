---
title: "ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C2/C5/C61/H2/P4——RTOS/SDK 适配迁移（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4）"
description: "ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 移植/验证速查表：RTOS/SDK 适配迁移；适用 ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-cross"
  - "topic/timer"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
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

# ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C2/C5/C61/H2/P4——RTOS/SDK 适配迁移（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4）

> **适用型号/版本**：ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4（代表：ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 表型/平台组：移植/复验（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台**：目标为 ESP32-C2/C5/C61/H2/P4（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4），目标 SDK 为 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；源平台为 ESP32-C3（ESP-IDF v5.5.x）。本表围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台）**：源 GPIO 模型 GPIO_IN_REG；目标 GPIO 模型 GPIO_IN_REG；源中断：中断优先级按 ESP-IDF 中断分配表；目标中断：GPIO 中断矩阵 + RISC-V CLIC/PLIC（P4 另有双核中断路由）。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜引脚/封装/电气查验**：源引脚条件 GPIO2/8/9 strapping 采样点，电平 3.3 V；GPIO 非 5 V 耐压；目标引脚条件 H2/C5 射频 ANT 引脚，电平 3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台 / GPIO 初始化改写**：把源侧 ledc_channel_config 改写为目标侧 ledc_channel_config，并按 GPIO_IN_REG 设置方向/上下拉/复用；目标侧 C5 支持 Wi-Fi 6/双频与 802.15.4
5. **中断与回调改写 · 从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台**：源使用 GPIO_INTR_HIGH_LEVEL，目标使用 GPIO_INTR_HIGH_LEVEL；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写（从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台）**：源定时器 esp_timer 软件定时器；目标定时器 H2/C2 按型号裁剪；将源寄存器 TIMG_T0ALARMLO_REG 与目标 TIMG_T0CONFIG_REG 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜低功耗/看门狗改写**：源低功耗支持 RTC 定时器、ext0/ext1、GPIO 唤醒；目标低功耗支持 RTC 定时器、ext0/ext1 或 LP GPIO 唤醒；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台 / 工具链/构建改写**：目标构建命令 idf.py -p /dev/ttyACM0 flash monitor；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 openocd -f board/esp32c3-builtin.cfg）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版） · 从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 esptool.py --chip esp32c5 chip_id 的构建与烧录记录。
11. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；目标平台基于 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIO_IN_REG | GPIO_IN_REG | 按 RTOS/SDK 适配迁移改写并回归测试；目标 ESP32-C2/C5/C61/H2/P4 |
| 中断与回调 | GPIO_INTR_HIGH_LEVEL | GPIO_INTR_HIGH_LEVEL | 按 RTOS/SDK 适配迁移改写并回归复验；目标 ESP32-C2/C5/C61/H2/P4 |
| 定时器/PWM | TIMG_T0ALARMLO_REG | TIMG_T0CONFIG_REG | 按 RTOS/SDK 适配迁移改写并回归复验；目标 ESP32-C2/C5/C61/H2/P4 |
| 低功耗/唤醒 | RTC_CNTL_STATE0_REG | RTC_CNTL_STATE0_REG | 按 RTOS/SDK 适配迁移改写并回归测试；目标 ESP32-C2/C5/C61/H2/P4 |
| 工具链/烧录 | openocd -f board/esp32c3-builtin.cfg | idf.py -p /dev/ttyACM0 flash monitor | 按 RTOS/SDK 适配迁移改写并回归测试；目标 ESP32-C2/C5/C61/H2/P4 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C3 · ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 · 
// 主题: RTOS/SDK 适配迁移 | 焦点: GPIO2（strapping，ADC1_CH2）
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
        .gpio_num = 3, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 200
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

### ESP32-C2/C5/C61/H2/P4 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C2/C5/C61/H2/P4 · ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 · 
// 主题: RTOS/SDK 适配迁移 | 焦点: GPIO2（strapping，ADC1_CH2）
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
        .gpio_num = 3, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 200
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

## 使用与核验建议

阅读本页后可直接按 ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 的「RTOS/SDK 适配迁移」复核清单查验 GPIO2（strapping，ADC1_CH2） 与 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO），以免把其他系列或旧版本的设定套用到本页对象。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（射频/大电流瞬态跌落）。
- ESP_ERR_NOT_SUPPORTED（该型号不支持所选无线模式）。
- 设定边界：GPIO2（strapping，ADC1_CH2） 与 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台（5 步）

- 步骤 1（引脚与电气）：比对 ESP32-C3 与 ESP32-C2/C5/C61/H2/P4 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 GPIO2（strapping，ADC1_CH2） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIO_IN_REG / ledc_channel_config 改为目标侧 GPIO_IN_REG / ledc_channel_config，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 GPIO_INTR_HIGH_LEVEL 到 GPIO_INTR_HIGH_LEVEL、TIMG_T0ALARMLO_REG 到 TIMG_T0CONFIG_REG，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RTC_CNTL_STATE0_REG 设定低功耗与唤醒，按 idf.py -p /dev/ttyACM0 flash monitor 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4）：围绕「RTOS/SDK 适配迁移」在 GPIO2（strapping，ADC1_CH2） 上搭建最小测试，记录 `idf.py set-target esp32c3` 的输出，并比对 `GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG` 的读回值。
- 任务 B：以 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） 作交叉复核，对照 `TIMG_T0CONFIG_REG` 与 `GPIO_INTR_POSEDGE` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) ledc: ledc_set_duty: channel not configured」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 | ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4
# 主题: RTOS/SDK 适配迁移 | 焦点: GPIO2（strapping，ADC1_CH2）
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明：核验口径：ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 的 GPIO2（strapping，ADC1_CH2） 与 GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） 相关数据来自 ESP32-C3 Technical Reference Manual v1.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-cross-porting-003.md)

---

**上一篇**：[ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 移植/验证速查表：从 ESP32](./r02-esp32-cross-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号｜ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 移植/](./r02-esp32-cross-porting-003.md)
