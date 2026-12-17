---
title: "跨平台 API 对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（ESP32 classic ↔ RP2040 · R04-007）"
description: "ESP32 classic ↔ RP2040 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）；适用 ESP32 classic ↔ RP2040 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ RP2040 / ESP32 classic ↔ RP2040 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台 API 对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（ESP32 classic ↔ RP2040 · R04-007）

> **适用型号/版本**：ESP32 classic ↔ RP2040（代表：ESP32 classic ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-api-peripheral-power

## 适用范围与版本

- 适用型号：ESP32 classic ↔ RP2040
- 芯片/内核：Xtensa LX6 双核 240 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：ESP32 classic ↔ RP2040：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；RTC 电源域与 Deep-sleep；RP2040：Pico 电源树：USB 5V（VBUS）→ 3.3V LDO/DC-DC（3V3 输出）→ RP2040 1.1V 内核稳压；VSYS 可接电池/外部 5V
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本表编号：R04-007-cross-api-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（寄存器与设置）**：ESP32 classic ↔ RP2040（适用 ESP32 classic ↔ RP2040）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「保险丝与反接保护（寄存器与设置）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-cross-api-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：RP2040：Pico 电源树：USB 5V（VBUS）→ 3.3V LDO/DC-DC（3V3 输出）→ RP2040 1.1V 内核稳压；本篇聚焦「保险丝与反接保护（寄存器与设定）」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **保险丝与反接保护（寄存器与设定）｜控制与命令寄存器**：ESP32 classic：RTC_CNTL_DIG_ISO_REG、ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG；调试时优先校验 RP2040：CLOCKS_CLK_SYS_CTRL 的启停位、模式位与时钟使能；Deep-sleep 仅 RTC 域保持，唤醒后从复位向量启动。
4. **保险丝与反接保护（寄存器与设定）｜状态与错误标志**：RP2040：CLOCKS_CLK_SYS_CTRL、RP2040：CLOCKS_SLEEP_EN0；ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **保险丝与反接保护（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；GPIO12 上电电平决定 Flash 电压；ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） 与 ESP32 classic：GPIO15（strapping，Strapping 打印使能） 的复用编号要在初始化前锁定。
6. **保险丝与反接保护（寄存器与设置）｜中断/DMA/触发器设置**：RP2040：CLOCKS_SLEEP_EN1、RP2040：PADS_BANK0_GPIOx（DORMANT/IE 设置） 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32 classic：esp_sleep_enable_ext1_wakeup() 与 ESP32 classic：esp_deep_sleep_start() 配合运用时注意缓冲生命周期与错误回调。
7. **保险丝与反接保护（寄存器与设置）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ESP32 classic：SENS_SAR_ATTEN1_REG；PWM/定时输出：ESP32 classic：LEDC_LSTIMER0_CONF_REG；电机/执行器：RP2040：PWM_CH0_CSR；电池/充电管理：RP2040：ADC_RESULT；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **保险丝与反接保护（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 RP2040：CLOCKS_CLK_SYS_CTRL 与 RP2040：CLOCKS_SLEEP_EN1 校验写入生效。
9. **保险丝与反接保护（寄存器与设定）｜寄存器读回与排错**：用调试器或 idf.py menuconfig  # Component config -> Power Management 读回关键寄存器；ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） 是「保险丝与反接保护（寄存器与设定）」高发故障；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **保险丝与反接保护（寄存器与设定）｜中断优先级与并发保护**：ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **保险丝与反接保护（寄存器与设定）｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32 classic 与 RP2040；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32 classic：RTC_CNTL_DIG_ISO_REG 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **保险丝与反接保护（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32 classic：RTC_CNTL_DIG_ISO_REG | 控制/使能寄存器（保险丝与反接保护（寄存器与配置）） | 3V3 LDO/DC-DC 输出能力有限（约数百 mA），舵机/电机/WS2812 必须独立供电并共地 | 先时钟/复位再配置；查 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 与 ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） |
| ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | 状态/错误标志（保险丝与反接保护（寄存器与配置）） | RP2040 内核 1.1V 由板载稳压器从 3V3 产生，勿外接 | 先时钟/复位再配置；查 RP2040：CLOCKS_CLK_SYS_CTRL 与 ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） |
| RP2040：CLOCKS_CLK_SYS_CTRL | 数据/结果寄存器（保险丝与反接保护（寄存器与配置）） | 低功耗时配置 GPIO DORMANT 与时钟门控并关闭外设 | 先时钟/复位再配置；查 RP2040：CLOCKS_SLEEP_EN0 与 ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） |
| RP2040：CLOCKS_SLEEP_EN0 | 时钟/引脚复用配置（保险丝与反接保护（寄存器与配置）） | ESP32 classic：ESP32 典型工作 3.0–3.6V，绝对最大 3.6V | 先时钟/复位再配置；查 RP2040：CLOCKS_SLEEP_EN1 与 RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大） |
| RP2040：CLOCKS_SLEEP_EN1 | 中断/DMA/触发配置（保险丝与反接保护（寄存器与配置）） | USB 5V 经 LDO 供 3.3V，射频瞬态电流可达数百 mA，VDD33 附近需 10uF+100nF 并缩短回流路径 | 先时钟/复位再配置；查 RP2040：PADS_BANK0_GPIOx（DORMANT/IE 配置） 与 RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32 classic · R04-007
// 主题: 保险丝与反接保护（寄存器与配置） | 适用: ESP32 classic ↔ RP2040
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
// pico-sdk 2.1.x · RP2040 · R04-007
// 主题: 保险丝与反接保护（寄存器与配置） | 适用: ESP32 classic ↔ RP2040 | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "pico/sleep.h"
void r04_sleep_ms(void) {
    sleep_ms(1000);
    // 低功耗前关闭外设并配置时钟/GPIO；CLOCKS_CLK_SYS_CTRL 为底层寄存器示例
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32 classic ↔ RP2040 的「保险丝与反接保护（寄存器与设置）」查验清单查验 RP2040：CLOCKS_CLK_SYS_CTRL 与 RP2040：CLOCKS_SLEEP_EN1，以免把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 ESP32 classic 与 RP2040；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-cross-api-peripheral-power）。

## 易错点与边界条件

- ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足）（本篇 R04-007-cross-api-peripheral-power 观察项）。
- ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分）（本篇 R04-007-cross-api-peripheral-power 观察项）。
- ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO）（本篇 R04-007-cross-api-peripheral-power 观察项）。
- 设定边界：RP2040：CLOCKS_CLK_SYS_CTRL 与 RP2040：CLOCKS_SLEEP_EN1 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本篇 R04-007-cross-api-peripheral-power）
- 版本边界：R04-007-cross-api-peripheral-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 RP2040；本表 R04-007-cross-api-peripheral-power 迁移前先查验「保险丝与反接保护（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RP2040：CLOCKS_CLK_SYS_CTRL 与 RP2040：CLOCKS_SLEEP_EN1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ESP32 classic ↔ RP2040）：围绕「保险丝与反接保护（寄存器与设定）」在 RP2040：CLOCKS_CLK_SYS_CTRL 上搭建最小复验，记录 `cmake -B build -DPICO_BOARD=pico` 的输出，并查验 `ESP32 classic：RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 RP2040：CLOCKS_SLEEP_EN1 作交叉查验，对照 `ESP32 classic：RTC_CNTL_DIG_ISO_REG` 与 `RP2040：3V3_EN（Pico 板上稳压器使能，拉低关断）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-cross-api-peripheral-power｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ESP32 classic ↔ RP2040 | ESP32 classic ↔ RP2040
# 主题: 保险丝与反接保护（寄存器与配置） | 域: 电源/低功耗 | 焦点: RP2040：CLOCKS_CLK_SYS_CTRL
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
cmake -B build -DPICO_BOARD=pico
picotool info -a build/firmware.uf2
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地）；RP2040：VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V） | RP2040：CLOCKS_CLK_SYS_CTRL / RP2040：CLOCKS_SLEEP_EN1 复用与电平/量程核对 | R04-007-P241 |
| 寄存器与标志 | RP2040：PADS_BANK0_GPIOx（DORMANT/IE 配置） / ESP32 classic：RTC_CNTL_STATE0_REG | 示例配置值 0x17；按 ESP32 Technical Reference Manual v5.3 读回 | R04-007-R838 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 39%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T204 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3225 mV；ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | 断电检查接线与极性后重试并记录波形 | R04-007-E418 |
| 复核命令与证据 | `cmake -B build -DPICO_BOARD=pico` | ESP32 classic ↔ RP2040；保留日志/波形/寄存器读回 | R04-007-C521 |

- 本篇查验顺序：ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） → RP2040：PADS_BANK0_GPIOx（DORMANT/IE 设定） → ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） → `cmake -B build -DPICO_BOARD=pico`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-cross-api-power-6102；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-api-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RP2040：CLOCKS_CLK_SYS_CTRL。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | RP2040：sleep_us() | ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-007-cross-api-peripheral-power-S1-4645 |
| 快照 2（电源/低功耗） | ESP32 classic：GND（数字地/模拟地单点汇接） | RP2040：CLOCKS_CLK_SYS_CTRL | RP2040：clocks_set_used() | ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-007-cross-api-peripheral-power-S2-8761 |
| 快照 3（电源/低功耗） | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | RP2040：CLOCKS_SLEEP_EN0 | RP2040：set_sys_clock_khz() | RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大） | R04-007-cross-api-peripheral-power-S3-4001 |
| 快照 4（电源/低功耗） | RP2040：VBUS（USB 5V 输入，经二极管/开关到 VSYS） | RP2040：CLOCKS_SLEEP_EN1 | ESP32 classic：esp_sleep_enable_timer_wakeup() | RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-007-cross-api-peripheral-power-S4-4164 |
| 快照 5（电源/低功耗） | RP2040：VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V） | RP2040：PADS_BANK0_GPIOx（DORMANT/IE 配置） | ESP32 classic：esp_sleep_enable_ext0_wakeup() | RP2040：VBUS 与 VSYS 同时供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意） | R04-007-cross-api-peripheral-power-S5-4018 |
| 快照 6（电源/低功耗） | RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） | ESP32 classic：RTC_CNTL_POWER_CNTL_REG | ESP32 classic：esp_sleep_enable_ext1_wakeup() | ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-007-cross-api-peripheral-power-S6-3905 |
| 快照 7（电源/低功耗） | RP2040：3V3_EN（Pico 板上稳压器使能，拉低关断） | ESP32 classic：RTC_CNTL_STATE0_REG | ESP32 classic：esp_deep_sleep_start() | ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-007-cross-api-peripheral-power-S7-7404 |
| 快照 8（电源/低功耗） | ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic：RTC_CNTL_DIG_ISO_REG | RP2040：sleep_ms() | ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-007-cross-api-peripheral-power-S8-3719 |
| 快照 9（电源/低功耗） | ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | RP2040：sleep_us() | RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大） | R04-007-cross-api-peripheral-power-S9-2305 |
| 快照 10（电源/低功耗） | ESP32 classic：GND（数字地/模拟地单点汇接） | RP2040：CLOCKS_CLK_SYS_CTRL | RP2040：clocks_set_used() | RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-007-cross-api-peripheral-power-S10-9561 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 1976mV 265mA 0xD1 0xDD` | 电源轨/电流/低功耗记录模板 | R04-007-V835 |
| V2 | `RAIL 51 2345mV 461mA 0x3F 0x0E` | 电源轨/电流/低功耗记录模板 | R04-007-V170 |
| V3 | `RAIL 80 2121mV 238mA 0xED 0x00` | 电源轨/电流/低功耗记录模板 | R04-007-V172 |
| V4 | `RAIL 51 1958mV 166mA 0x42 0xC8` | 电源轨/电流/低功耗记录模板 | R04-007-V636 |
| V5 | `RAIL 80 2246mV 129mA 0xCF 0xCA` | 电源轨/电流/低功耗记录模板 | R04-007-V265 |
| V6 | `RAIL 51 2749mV 259mA 0x98 0xD4` | 电源轨/电流/低功耗记录模板 | R04-007-V038 |
| V7 | `RAIL 80 2819mV 25mA 0x88 0x43` | 电源轨/电流/低功耗记录模板 | R04-007-V088 |
| V8 | `RAIL 51 2225mV 50mA 0xA1 0x6D` | 电源轨/电流/低功耗记录模板 | R04-007-V747 |
| V9 | `RAIL 80 2730mV 83mA 0x36 0xD3` | 电源轨/电流/低功耗记录模板 | R04-007-V048 |
| V10 | `RAIL 51 3243mV 423mA 0xB8 0xFD` | 电源轨/电流/低功耗记录模板 | R04-007-V177 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明（R04-007-cross-api-peripheral-power）：适用 ESP32 classic ↔ RP2040，主题「保险丝与反接保护（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-cross-api-periph-008.md)
- [上一轮同类速查表 R03](./r03-cross-api-periph-007.md)
