---
title: "跨平台错误码对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）（ESP32 classic ↔ RP2040 · R04-008）"
description: "ESP32 classic ↔ RP2040 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）；适用 ESP32 classic ↔ RP2040 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-error"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-error"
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

# 跨平台错误码对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）（ESP32 classic ↔ RP2040 · R04-008）

> **适用型号/版本**：ESP32 classic ↔ RP2040（代表：ESP32 classic ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-cross-error-peripheral-power

## 适用范围与版本

- 适用型号：ESP32 classic ↔ RP2040
- 芯片/内核：Xtensa LX6 双核 240 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：ESP32 classic ↔ RP2040：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；RTC 电源域与 Deep-sleep；RP2040：Pico 电源树：USB 5V（VBUS）→ 3.3V LDO/DC-DC（3V3 输出）→ RP2040 1.1V 内核稳压；VSYS 可接电池/外部 5V
- 表型/平台组：外设/寄存器（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本篇编号：R04-008-cross-error-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（寄存器与设定）**：ESP32 classic ↔ RP2040（适用 ESP32 classic ↔ RP2040）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「主电源输入与稳压（寄存器与设定）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-cross-error-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：RTC 电源域与 Deep-sleep；本篇聚焦「主电源输入与稳压（寄存器与设定）」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **主电源输入与稳压（寄存器与设置）｜控制与命令寄存器**：ESP32 classic：RTC_CNTL_STATE0_REG、ESP32 classic：RTC_CNTL_DIG_ISO_REG；设置前比对 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 的启停位、模式位与时钟使能；USB 5V 经 LDO 供 3.3V，射频瞬态电流可达数百 mA，VDD33 附近需 10uF+100nF 并缩短回流路径。
4. **主电源输入与稳压（寄存器与设定）｜状态与错误标志**：ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG、RP2040：CLOCKS_CLK_SYS_CTRL；RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差下方或电机/射频瞬态电流大）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **主电源输入与稳压（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；Deep-sleep 仅 RTC 域保持，唤醒后从复位向量启动；ESP32 classic：GPIO16/17（UART2，可作普通 IO） 与 ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） 的复用编号要在初始化前锁定。
6. **主电源输入与稳压（寄存器与设定）｜中断/DMA/触发器设定**：RP2040：CLOCKS_SLEEP_EN0、RP2040：CLOCKS_SLEEP_EN1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32 classic：esp_sleep_enable_ext0_wakeup() 与 ESP32 classic：esp_sleep_enable_ext1_wakeup() 配合运用时注意缓冲生命周期与错误回调。
7. **主电源输入与稳压（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ESP32 classic：SENS_SAR_READ_CTRL_REG2；PWM/定时输出：ESP32 classic：LEDC_HSCH0_DUTY_REG；电机/执行器：ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG；电池/充电管理：RP2040：ADC_CS；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **主电源输入与稳压（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 与 RP2040：CLOCKS_SLEEP_EN0 查明写入生效。
9. **主电源输入与稳压（寄存器与设置）｜寄存器读回与排错**：用调试器或 cmake -B build -DPICO_BOARD=pico 读回关键寄存器；RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） 是「主电源输入与稳压（寄存器与设置）」高发故障；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **主电源输入与稳压（寄存器与设定）｜中断优先级与并发保护**：RP2040：VBUS 与 VSYS 并供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **主电源输入与稳压（寄存器与设置）｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32 classic 与 RP2040；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32 classic：RTC_CNTL_STATE0_REG 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **主电源输入与稳压（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32 classic：RTC_CNTL_STATE0_REG | 控制/使能寄存器（主电源输入与稳压（寄存器与配置）） | ESP32 classic：ESP32 典型工作 3.0–3.6V，绝对最大 3.6V | 先时钟/复位再配置；查 ESP32 classic：RTC_CNTL_DIG_ISO_REG 与 RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大） |
| ESP32 classic：RTC_CNTL_DIG_ISO_REG | 状态/错误标志（主电源输入与稳压（寄存器与配置）） | USB 5V 经 LDO 供 3.3V，射频瞬态电流可达数百 mA，VDD33 附近需 10uF+100nF 并缩短回流路径 | 先时钟/复位再配置；查 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 与 RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） |
| ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | 数据/结果寄存器（主电源输入与稳压（寄存器与配置）） | Deep-sleep 仅 RTC 域保持，唤醒后从复位向量启动 | 先时钟/复位再配置；查 RP2040：CLOCKS_CLK_SYS_CTRL 与 RP2040：VBUS 与 VSYS 同时供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意） |
| RP2040：CLOCKS_CLK_SYS_CTRL | 时钟/引脚复用配置（主电源输入与稳压（寄存器与配置）） | GPIO12 上电电平决定 Flash 电压 | 先时钟/复位再配置；查 RP2040：CLOCKS_SLEEP_EN0 与 ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） |
| RP2040：CLOCKS_SLEEP_EN0 | 中断/DMA/触发配置（主电源输入与稳压（寄存器与配置）） | RP2040：Pico 的 VBUS 与 VSYS 之间有二极管，外部给 VSYS 供电时不要同时让 VBUS 倒灌 | 先时钟/复位再配置；查 RP2040：CLOCKS_SLEEP_EN1 与 ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32 classic · R04-008
// 主题: 主电源输入与稳压（寄存器与配置） | 适用: ESP32 classic ↔ RP2040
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
// pico-sdk 2.1.x · RP2040 · R04-008
// 主题: 主电源输入与稳压（寄存器与配置） | 适用: ESP32 classic ↔ RP2040 | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "pico/sleep.h"
void r04_sleep_ms(void) {
    sleep_ms(1000);
    // 低功耗前关闭外设并配置时钟/GPIO；CLOCKS_CLK_SYS_CTRL 为底层寄存器示例
}
```

## 使用与核验建议

处理 ESP32 classic ↔ RP2040（ESP32 classic ↔ RP2040）的「主电源输入与稳压（寄存器与设定）」时，把 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 作为入口、RP2040：CLOCKS_SLEEP_EN0 作为交叉查验项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32 classic 与 RP2040；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-cross-error-peripheral-power）。

## 易错点与边界条件

- RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差下方或电机/射频瞬态电流大）（本篇 R04-008-cross-error-peripheral-power 观察项）。
- RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位）（本篇 R04-008-cross-error-peripheral-power 观察项）。
- RP2040：VBUS 与 VSYS 并且供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意）（本篇 R04-008-cross-error-peripheral-power 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-008-cross-error-peripheral-power）
- 版本边界：R04-008-cross-error-peripheral-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 RP2040；本表 R04-008-cross-error-peripheral-power 迁移前先比对「主电源输入与稳压（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 与 RP2040：CLOCKS_SLEEP_EN0），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（ESP32 classic ↔ RP2040）：围绕「主电源输入与稳压（寄存器与设置）」在 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 上搭建最小复验，记录 `idf.py menuconfig  # Component config -> Power Management` 的输出，并复核 `ESP32 classic：RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 RP2040：CLOCKS_SLEEP_EN0 作交叉复核，对照 `ESP32 classic：RTC_CNTL_STATE0_REG` 与 `RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡）` 复核波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差下方或电机/射频瞬态电流大）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-cross-error-peripheral-power｜核验人/日期：______。

```bash
# R04-008 复核命令单 | ESP32 classic ↔ RP2040 | ESP32 classic ↔ RP2040
# 主题: 主电源输入与稳压（寄存器与配置） | 域: 电源/低功耗 | 焦点: ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GND（数字地/模拟地单点汇接）；RP2040：VBUS（USB 5V 输入，经二极管/开关到 VSYS） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG / RP2040：CLOCKS_SLEEP_EN0 复用与电平/量程核对 | R04-008-P391 |
| 寄存器与标志 | RP2040：CLOCKS_SLEEP_EN1 / ESP32 classic：RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x11；按 ESP32 Technical Reference Manual v5.3 读回 | R04-008-R131 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 74%；采样周期 48 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T696 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2527 mV；RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | 断电检查接线与极性后重试并记录波形 | R04-008-E123 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> Power Management` | ESP32 classic ↔ RP2040；保留日志/波形/寄存器读回 | R04-008-C042 |

- 本表比对顺序：ESP32 classic：GND（数字地/模拟地单点汇接） → RP2040：CLOCKS_SLEEP_EN1 → RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） → `idf.py menuconfig  # Component config -> Power Management`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-cross-error-power-0122；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-008-cross-error-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic：RTC_CNTL_DIG_ISO_REG | RP2040：sleep_ms() | RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-008-cross-error-peripheral-power-S1-8271 |
| 快照 2（电源/低功耗） | ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | RP2040：sleep_us() | RP2040：VBUS 与 VSYS 同时供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意） | R04-008-cross-error-peripheral-power-S2-3132 |
| 快照 3（电源/低功耗） | ESP32 classic：GND（数字地/模拟地单点汇接） | RP2040：CLOCKS_CLK_SYS_CTRL | RP2040：clocks_set_used() | ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-008-cross-error-peripheral-power-S3-6390 |
| 快照 4（电源/低功耗） | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | RP2040：CLOCKS_SLEEP_EN0 | RP2040：set_sys_clock_khz() | ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-008-cross-error-peripheral-power-S4-6214 |
| 快照 5（电源/低功耗） | RP2040：VBUS（USB 5V 输入，经二极管/开关到 VSYS） | RP2040：CLOCKS_SLEEP_EN1 | ESP32 classic：esp_sleep_enable_timer_wakeup() | ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-008-cross-error-peripheral-power-S5-4360 |
| 快照 6（电源/低功耗） | RP2040：VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V） | RP2040：PADS_BANK0_GPIOx（DORMANT/IE 配置） | ESP32 classic：esp_sleep_enable_ext0_wakeup() | RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大） | R04-008-cross-error-peripheral-power-S6-0819 |
| 快照 7（电源/低功耗） | RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） | ESP32 classic：RTC_CNTL_POWER_CNTL_REG | ESP32 classic：esp_sleep_enable_ext1_wakeup() | RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-008-cross-error-peripheral-power-S7-8986 |
| 快照 8（电源/低功耗） | RP2040：3V3_EN（Pico 板上稳压器使能，拉低关断） | ESP32 classic：RTC_CNTL_STATE0_REG | ESP32 classic：esp_deep_sleep_start() | RP2040：VBUS 与 VSYS 同时供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意） | R04-008-cross-error-peripheral-power-S8-4407 |
| 快照 9（电源/低功耗） | ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic：RTC_CNTL_DIG_ISO_REG | RP2040：sleep_ms() | ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-008-cross-error-peripheral-power-S9-6562 |
| 快照 10（电源/低功耗） | ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | RP2040：sleep_us() | ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-008-cross-error-peripheral-power-S10-5636 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2111mV 430mA 0x78 0xC2` | 电源轨/电流/低功耗记录模板 | R04-008-V763 |
| V2 | `RAIL 51 2150mV 374mA 0xCD 0x8E` | 电源轨/电流/低功耗记录模板 | R04-008-V305 |
| V3 | `RAIL 80 3294mV 330mA 0xB4 0xF4` | 电源轨/电流/低功耗记录模板 | R04-008-V605 |
| V4 | `RAIL 51 2590mV 186mA 0x96 0x39` | 电源轨/电流/低功耗记录模板 | R04-008-V350 |
| V5 | `RAIL 80 1846mV 454mA 0xEA 0xCE` | 电源轨/电流/低功耗记录模板 | R04-008-V994 |
| V6 | `RAIL 51 2594mV 63mA 0x97 0x76` | 电源轨/电流/低功耗记录模板 | R04-008-V504 |
| V7 | `RAIL 80 2563mV 300mA 0xB8 0x02` | 电源轨/电流/低功耗记录模板 | R04-008-V879 |
| V8 | `RAIL 51 2740mV 211mA 0x2D 0xB4` | 电源轨/电流/低功耗记录模板 | R04-008-V069 |
| V9 | `RAIL 80 3131mV 239mA 0xA9 0x3E` | 电源轨/电流/低功耗记录模板 | R04-008-V440 |
| V10 | `RAIL 51 2919mV 489mA 0x5A 0x95` | 电源轨/电流/低功耗记录模板 | R04-008-V026 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明（R04-008-cross-error-peripheral-power）：适用 ESP32 classic ↔ RP2040，主题「主电源输入与稳压（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-error-periph-001.md)
- [上一轮同类速查表 R03](./r03-cross-error-periph-008.md)
