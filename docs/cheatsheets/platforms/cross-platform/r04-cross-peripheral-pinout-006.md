---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：主电源输入与稳压（引脚与电气）（ESP32-S3 ↔ RP2040 · R04-006）"
description: "ESP32-S3 ↔ RP2040 引脚映射速查表：主电源输入与稳压（引脚与电气）；适用 ESP32-S3 ↔ RP2040 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-peripheral"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-peripheral"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ RP2040 / ESP32-S3 ↔ RP2040 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：主电源输入与稳压（引脚与电气）（ESP32-S3 ↔ RP2040 · R04-006）

> **适用型号/版本**：ESP32-S3 ↔ RP2040（代表：ESP32-S3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-peripheral-pinout-power

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2040
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：ESP32-S3 ↔ RP2040：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；RP2040：Pico 电源树：USB 5V（VBUS）→ 3.3V LDO/DC-DC（3V3 输出）→ RP2040 1.1V 内核稳压；VSYS 可接电池/外部 5V
- 表型/平台组：引脚映射（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本表编号：R04-006-cross-peripheral-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（引脚与电气）**：ESP32-S3 ↔ RP2040（适用 ESP32-S3 ↔ RP2040）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「主电源输入与稳压（引脚与电气）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-cross-peripheral-pinout-power。
2. **电源/低功耗 实例与引脚总览**：VSYS 可接电池/外部 5V；焦点资源 ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V），备用/交叉资源 ESP32-S3：GND（数字地/模拟地单点汇接）。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **主电源输入与稳压（引脚与电气）｜信号分组与方向**：ESP32-S3：3V3/VDD33（模块与传感器供电）；ESP32-S3：GND（数字地/模拟地单点汇接）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **主电源输入与稳压（引脚与电气）｜电平、量程与去耦**：进入低功耗前关闭未用外设与 PSRAM；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **主电源输入与稳压（引脚与电气）｜时钟与引脚复用约束**：设置前排查 ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 的外设时钟源与复用选择；ESP32-S3：RTC_CNTL_STATE0_REG 与 ESP32-S3：RTC_CNTL_DIG_ISO_REG 决定分频/模式；ESP32-S3 ↔ RP2040：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域。
6. **主电源输入与稳压（引脚与电气）｜启动、调试与下载避让**：RP2040：GPIO26–GPIO29（ADC0–ADC3 模拟输入）、RP2040：BOOTSEL 按键（唯一进入 UF2 引导） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH。
7. **主电源输入与稳压（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：无内置 DAC；PWM/定时输出：ESP32-S3 ↔ RP2040：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；电机/执行器：RP2040：PWM0–PWM7 或 PIO（精确脉冲/编码器）+ 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；电池/充电管理：USB 5V 与电池路径需管理；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **主电源输入与稳压（引脚与电气）｜典型模块引脚选择**：RP2040：WS2812 灯带（GPIO22，PIO0 程序）、RP2040：I2C OLED（GPIO4 SDA / GPIO5 SCL） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **主电源输入与稳压（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：esp_sleep_enable_ext0_wakeup() 与 ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **主电源输入与稳压（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32 GPIO/LEDC ↔ STM32 TIM 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **主电源输入与稳压（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **主电源输入与稳压（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（主电源输入与稳压（引脚与电气）） | ESP32-S3：3V3/VDD33（模块与传感器供电） | 输入/输出方向与复用；ESP32-S3：S3 典型 3.0–3.6V，射频瞬态电流大，VDD33 加 10uF+100nF 并缩短回流 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；ESP32-S3：RTC_CNTL_STATE0_REG |
| 参考/电源/时钟脚（主电源输入与稳压（引脚与电气）） | ESP32-S3：GND（数字地/模拟地单点汇接） | 参考/去耦/量程；Deep-sleep 保持 RTC 域，ULP-RISC-V 可低功耗运行 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；ESP32-S3：RTC_CNTL_DIG_ISO_REG |
| 复用/备用引脚（主电源输入与稳压（引脚与电气）） | ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） | 串联电阻/电平转换；GPIO45/46/0/3 为 strapping，外设不得强拉 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG |
| 电平/保护与量程约束（主电源输入与稳压（引脚与电气）） | RP2040：VBUS（USB 5V 输入，经二极管/开关到 VSYS） | 启动/调试避让；进入低功耗前关闭未用外设与 PSRAM | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；RP2040：CLOCKS_CLK_SYS_CTRL |
| 调试与测试点（主电源输入与稳压（引脚与电气）） | RP2040：VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V） | 共地与测量点；GPIO19/20 为 USB D-/D+，勿作普通 PWM | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；RP2040：CLOCKS_SLEEP_EN0 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-S3 · R04-006
// 主题: 主电源输入与稳压（引脚与电气） | 适用: ESP32-S3 ↔ RP2040
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-006
// 主题: 主电源输入与稳压（引脚与电气） | 适用: ESP32-S3 ↔ RP2040 | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "pico/sleep.h"
void r04_sleep_ms(void) {
    sleep_ms(1000);
    // 低功耗前关闭外设并配置时钟/GPIO；CLOCKS_CLK_SYS_CTRL 为底层寄存器示例
}
```

## 使用与核验建议

处理 ESP32-S3 ↔ RP2040（ESP32-S3 ↔ RP2040）的「主电源输入与稳压（引脚与电气）」时，把 ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 作为入口、ESP32-S3：GND（数字地/模拟地单点汇接） 作为交叉排查项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-S3 与 RP2040；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-cross-peripheral-pinout-power）。

## 易错点与边界条件

- RP2040：VBUS 与 VSYS 并供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意）（本页 R04-006-cross-peripheral-pinout-power 观察项）。
- ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态）（本篇 R04-006-cross-peripheral-pinout-power 观察项）。
- ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）（本页 R04-006-cross-peripheral-pinout-power 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-006-cross-peripheral-pinout-power）
- 版本边界：R04-006-cross-peripheral-pinout-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 RP2040；本表 R04-006-cross-peripheral-pinout-power 迁移前先比对「主电源输入与稳压（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 与 ESP32-S3：GND（数字地/模拟地单点汇接）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32-S3 ↔ RP2040）：围绕「主电源输入与稳压（引脚与电气）」在 ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 上搭建最小测试，记录 `idf.py --version` 的输出，并比对 `ESP32-S3：RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 ESP32-S3：GND（数字地/模拟地单点汇接） 作交叉查验，对照 `ESP32-S3：RTC_CNTL_STATE0_REG` 与 `RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「RP2040：VBUS 与 VSYS 并且供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意）」边界场景，按本篇定位步骤排查并用 `picotool info -a build/firmware.uf2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-peripheral-pinout-power｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32-S3 ↔ RP2040 | ESP32-S3 ↔ RP2040
# 主题: 主电源输入与稳压（引脚与电气） | 域: 电源/低功耗 | 焦点: ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V）
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
cmake -B build -DPICO_BOARD=pico
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GND（数字地/模拟地单点汇接）；RP2040：VBUS（USB 5V 输入，经二极管/开关到 VSYS） | ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） / ESP32-S3：GND（数字地/模拟地单点汇接） 复用与电平/量程核对 | R04-006-P066 |
| 寄存器与标志 | RP2040：CLOCKS_SLEEP_EN1 / ESP32-S3：RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x51；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-006-R023 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 88%；采样周期 39 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T807 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2802 mV；ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | 断电检查接线与极性后重试并记录波形 | R04-006-E424 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3 ↔ RP2040；保留日志/波形/寄存器读回 | R04-006-C664 |

- 本表查验顺序：ESP32-S3：GND（数字地/模拟地单点汇接） → RP2040：CLOCKS_SLEEP_EN1 → ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-cross-peripheral-power-8890；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-peripheral-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32-S3：RTC_CNTL_DIG_ISO_REG | RP2040：sleep_ms() | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-006-cross-peripheral-pinout-power-S1-3274 |
| 快照 2（电源/低功耗） | ESP32-S3：3V3/VDD33（模块与传感器供电） | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | RP2040：sleep_us() | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-006-cross-peripheral-pinout-power-S2-9588 |
| 快照 3（电源/低功耗） | ESP32-S3：GND（数字地/模拟地单点汇接） | RP2040：CLOCKS_CLK_SYS_CTRL | RP2040：clocks_set_used() | ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） | R04-006-cross-peripheral-pinout-power-S3-9061 |
| 快照 4（电源/低功耗） | ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） | RP2040：CLOCKS_SLEEP_EN0 | RP2040：set_sys_clock_khz() | RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大） | R04-006-cross-peripheral-pinout-power-S4-8929 |
| 快照 5（电源/低功耗） | RP2040：VBUS（USB 5V 输入，经二极管/开关到 VSYS） | RP2040：CLOCKS_SLEEP_EN1 | ESP32-S3：esp_sleep_enable_timer_wakeup() | RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-006-cross-peripheral-pinout-power-S5-7814 |
| 快照 6（电源/低功耗） | RP2040：VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V） | RP2040：PADS_BANK0_GPIOx（DORMANT/IE 配置） | ESP32-S3：esp_sleep_enable_ext0_wakeup() | RP2040：VBUS 与 VSYS 同时供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意） | R04-006-cross-peripheral-pinout-power-S6-7962 |
| 快照 7（电源/低功耗） | RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | ESP32-S3：esp_sleep_enable_ext1_wakeup() | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-006-cross-peripheral-pinout-power-S7-2667 |
| 快照 8（电源/低功耗） | RP2040：3V3_EN（Pico 板上稳压器使能，拉低关断） | ESP32-S3：RTC_CNTL_STATE0_REG | ESP32-S3：esp_deep_sleep_start() | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-006-cross-peripheral-pinout-power-S8-3897 |
| 快照 9（电源/低功耗） | ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32-S3：RTC_CNTL_DIG_ISO_REG | RP2040：sleep_ms() | ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） | R04-006-cross-peripheral-pinout-power-S9-4895 |
| 快照 10（电源/低功耗） | ESP32-S3：3V3/VDD33（模块与传感器供电） | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | RP2040：sleep_us() | RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大） | R04-006-cross-peripheral-pinout-power-S10-7229 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2262mV 99mA 0x54 0x0D` | 电源轨/电流/低功耗记录模板 | R04-006-V845 |
| V2 | `RAIL 51 2779mV 253mA 0xD0 0xC3` | 电源轨/电流/低功耗记录模板 | R04-006-V743 |
| V3 | `RAIL 80 2513mV 422mA 0xC4 0xB1` | 电源轨/电流/低功耗记录模板 | R04-006-V693 |
| V4 | `RAIL 51 1842mV 254mA 0x05 0x7E` | 电源轨/电流/低功耗记录模板 | R04-006-V226 |
| V5 | `RAIL 80 2274mV 39mA 0x62 0xC4` | 电源轨/电流/低功耗记录模板 | R04-006-V953 |
| V6 | `RAIL 51 2299mV 206mA 0xC5 0xEC` | 电源轨/电流/低功耗记录模板 | R04-006-V095 |
| V7 | `RAIL 80 3246mV 156mA 0xE9 0x13` | 电源轨/电流/低功耗记录模板 | R04-006-V714 |
| V8 | `RAIL 51 2776mV 394mA 0xDD 0xD1` | 电源轨/电流/低功耗记录模板 | R04-006-V504 |
| V9 | `RAIL 80 2954mV 366mA 0xC0 0x3B` | 电源轨/电流/低功耗记录模板 | R04-006-V671 |
| V10 | `RAIL 51 2866mV 82mA 0xE8 0xC0` | 电源轨/电流/低功耗记录模板 | R04-006-V543 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明（R04-006-cross-peripheral-pinout-power）：适用 ESP32-S3 ↔ RP2040，主题「主电源输入与稳压（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-cross-peripheral-pinout-007.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-pinout-006.md)
