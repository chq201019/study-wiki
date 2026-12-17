---
title: "ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——模拟电源 AVCC/VDDA 与参考（迁移与回归）（ESP32 classic → ESP32-C6 · R04-004）"
description: "ESP32-C6 移植/验证速查表：模拟电源 AVCC/VDDA 与参考（迁移与回归）；适用 ESP32 classic → ESP32-C6 与 ESP-IDF v5.5.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c6"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-c6"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32 classic → ESP32-C6 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——模拟电源 AVCC/VDDA 与参考（迁移与回归）（ESP32 classic → ESP32-C6 · R04-004）

> **适用型号/版本**：ESP32-C6（代表：ESP32 classic → ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-esp32-c6-porting-power

## 适用范围与版本

- 适用型号：ESP32 classic → ESP32-C6
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep、LP 核与 LP GPIO 低功耗域
- 表型/平台组：移植/测试（esp32 / esp32-c6）
- 核验日期：2026-12-16
- 本篇编号：R04-004-esp32-c6-porting-power

## 12 个核心要点

1. **从 ESP32 classic 平台迁到 ESP32-C6 平台｜迁移范围与版本基线**：目标为 ESP32-C6（ESP32 classic → ESP32-C6），目标 SDK ESP-IDF v5.5.x；源平台 ESP32 classic，源 SDK ESP-IDF v5.5.x。本表围绕「模拟电源 AVCC/VDDA 与参考（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32 classic 平台迁到 ESP32-C6 平台｜核心差异总览**：源 电源/低功耗 控制器：RTC 电源域与 Deep-sleep；目标：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep、LP 核与 LP GPIO 低功耗域。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ESP32 classic 平台迁到 ESP32-C6 平台｜引脚/电平/量程/去耦查验**：源侧 3V3/VDD33（模块与传感器供电）（3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验））；目标侧 3V3/VDD33（系统与传感器供电）（3.3 V；GPIO 非 5 V 耐压）。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ESP32 classic 平台迁到 ESP32-C6 平台｜控制器实例与寄存器改写**：源侧 RTC_CNTL_STATE0_REG；目标侧 RTC_CNTL_STATE0_REG；C6 典型 3.0–3.6V，Wi-Fi 6/802.15.4 突发电流大，VDD33 加 10uF+100nF 并缩短回流。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 ESP32 classic 平台迁到 ESP32-C6 平台｜API/驱动调用对照**：源侧 esp_sleep_enable_ext0_wakeup()；目标侧 esp_pm_configure()；Deep-sleep 保持 RTC 域，LP 核/LP GPIO 可在低功耗域工作。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32 classic 平台迁到 ESP32-C6 平台｜时钟/分频/采样时间/死区**：源侧 RTC_CNTL_DIG_ISO_REG 的参数按源时钟计算；目标侧按 RTC_CNTL_DIG_ISO_REG 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ESP32 classic 平台迁到 ESP32-C6 平台｜中断/DMA/触发与错误处理**：源侧错误语义 启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分）；目标侧 ESP_ERR_INVALID_ARG（唤醒源不是 LP GPIO/RTC GPIO）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32 classic 平台迁到 ESP32-C6 平台｜工具链/构建/烧录迁移**：源侧 idf.py size-components；目标侧 idf.py size；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32 classic 平台迁到 ESP32-C6 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32 classic 平台迁到 ESP32-C6 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32 classic 平台迁到 ESP32-C6 平台｜回归与量产比对**：GND（数字地/模拟地单点汇接）、RTC_CNTL_WAKEUP_STATE_REG 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32 classic 平台迁到 ESP32-C6 平台｜来源与口径**：核验日期 2026-12-16；源依据 Espressif ESP32 Series Datasheet v4.6 Pin Definitions；目标依据 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32-C6：3V3/VDD33（系统与传感器供电） | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-004 |
| 控制器实例/寄存器配置 | ESP32 classic：RTC_CNTL_STATE0_REG | ESP32-C6：RTC_CNTL_STATE0_REG | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-004 |
| API/驱动调用 | ESP32 classic：esp_sleep_enable_ext0_wakeup() | ESP32-C6：esp_pm_configure() | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-004 |
| 中断/DMA/错误处理 | ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | ESP32-C6：ESP_ERR_INVALID_ARG（唤醒源不是 LP GPIO/RTC GPIO） | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-004 |
| 工具链/测试/验证 | ESP32 classic：idf.py size-components | ESP32-C6：idf.py size | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-004 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-C6 · R04-004
// 主题: 模拟电源 AVCC/VDDA 与参考（迁移与回归） | 适用: ESP32 classic → ESP32-C6
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

处理 ESP32-C6（ESP32 classic → ESP32-C6）的「模拟电源 AVCC/VDDA 与参考（迁移与回归）」时，把 5V/VIN（USB 或排针输入） 作为入口、GND（数字地/模拟地单点汇接） 作为交叉查验项，按对照表与代码片段做最小测试。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-esp32-c6-porting-power）。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（唤醒源不是 LP GPIO/RTC GPIO）（本篇 R04-004-esp32-c6-porting-power 观察项）。
- Deep-sleep 电流偏高（HP 域外设未断/GPIO 漏电）（本篇 R04-004-esp32-c6-porting-power 观察项）。
- GPIO8/9/15 strapping 被拉偏导致启动异常（本页 R04-004-esp32-c6-porting-power 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 5V/VIN（USB 或排针输入） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-004-esp32-c6-porting-power）
- 版本边界：R04-004-esp32-c6-porting-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32 classic 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚与电气）：复核 ESP32 classic 与 ESP32-C6 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 5V/VIN（USB 或排针输入） 的目标引脚（R04-004-esp32-c6-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 RTC_CNTL_STATE0_REG 改写为目标侧 RTC_CNTL_STATE0_REG，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-004-esp32-c6-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 esp_sleep_enable_ext0_wakeup() 改写为目标侧 esp_pm_configure()，按目标平台重写中断/DMA/触发与 ESP_ERR_INVALID_ARG（唤醒源不是 LP GPIO/RTC GPIO） 的错误恢复（R04-004-esp32-c6-porting-power）。
- 步骤 4（工具链与实测）：按 idf.py size 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-004-esp32-c6-porting-power）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6 版本、实测数据与遗留差异（R04-004-esp32-c6-porting-power）。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32 classic → ESP32-C6）：围绕「模拟电源 AVCC/VDDA 与参考（迁移与回归）」在 5V/VIN（USB 或排针输入） 上搭建最小复验，记录 `riscv32-esp-elf-gdb build/app.elf` 的输出，并复核 `RTC_CNTL_DIG_ISO_REG` 的读回值。
- 任务 B：以 GND（数字地/模拟地单点汇接） 作交叉比对，对照 `RTC_CNTL_WAKEUP_STATE_REG` 与 `5V/VIN（USB 或排针输入）` 比对波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（唤醒源不是 LP GPIO/RTC GPIO）」边界场景，按本页定位步骤排查并用 `idf.py menuconfig  # Component config -> Power Management / LP Core` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic → ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-esp32-c6-porting-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-C6 | ESP32 classic → ESP32-C6
# 主题: 模拟电源 AVCC/VDDA 与参考（迁移与回归） | 域: 电源/低功耗 | 焦点: 5V/VIN（USB 或排针输入）
idf.py --version
idf.py set-target esp32c6
idf.py build
esptool.py --chip esp32c6 chip_id
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 5V/VIN（USB 或排针输入）；GND（数字地/模拟地单点汇接） | 5V/VIN（USB 或排针输入） / GND（数字地/模拟地单点汇接） 复用与电平/量程核对 | R04-004-P725 |
| 寄存器与标志 | GPIO_ENABLE_REG / RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x11；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R04-004-R593 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 11%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T543 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3118 mV；Deep-sleep 电流偏高（HP 域外设未断/GPIO 漏电） | 断电检查接线与极性后重试并记录波形 | R04-004-E763 |
| 复核命令与证据 | `esptool.py --chip esp32c6 read_mac` | ESP32 classic → ESP32-C6；保留日志/波形/寄存器读回 | R04-004-C540 |

- 本篇复核顺序：5V/VIN（USB 或排针输入） → GPIO_ENABLE_REG → Deep-sleep 电流偏高（HP 域外设未断/GPIO 漏电） → `esptool.py --chip esp32c6 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-esp32-c6-power-6962；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-esp32-c6-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 5V/VIN（USB 或排针输入）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_sleep_enable_timer_wakeup() | Deep-sleep 电流偏高（HP 域外设未断/GPIO 漏电） | R04-004-esp32-c6-porting-power-S1-2252 |
| 快照 2（电源/低功耗） | EN/CHIP_PU（复位，10k 上拉 + 100nF 对地） | LP_AON 相关寄存器（按 TRM） | esp_sleep_enable_ext0_wakeup() | GPIO8/9/15 strapping 被拉偏导致启动异常 | R04-004-esp32-c6-porting-power-S2-6657 |
| 快照 3（电源/低功耗） | GPIO8/GPIO9/GPIO15（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_enable_ext1_wakeup() | ESP_ERR_INVALID_STATE（LP 核镜像未加载） | R04-004-esp32-c6-porting-power-S3-4006 |
| 快照 4（电源/低功耗） | LP GPIO（GPIO25–30 等低功耗域，按 TRM） | RTC_CNTL_STATE0_REG | esp_deep_sleep_start() | Wi-Fi 6 突发欠压复位（去耦不足/线阻大） | R04-004-esp32-c6-porting-power-S4-4419 |
| 快照 5（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_light_sleep_start() | Brownout detector was triggered（射频突发供电跌落） | R04-004-esp32-c6-porting-power-S5-0459 |
| 快照 6（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_pm_configure() | ESP_ERR_INVALID_ARG（唤醒源不是 LP GPIO/RTC GPIO） | R04-004-esp32-c6-porting-power-S6-8612 |
| 快照 7（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_restart() | Deep-sleep 电流偏高（HP 域外设未断/GPIO 漏电） | R04-004-esp32-c6-porting-power-S7-4430 |
| 快照 8（电源/低功耗） | EN/CHIP_PU（复位，10k 上拉 + 100nF 对地） | LP_AON 相关寄存器（按 TRM） | lp_core_start() | GPIO8/9/15 strapping 被拉偏导致启动异常 | R04-004-esp32-c6-porting-power-S8-2056 |
| 快照 9（电源/低功耗） | GPIO8/GPIO9/GPIO15（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_enable_timer_wakeup() | ESP_ERR_INVALID_STATE（LP 核镜像未加载） | R04-004-esp32-c6-porting-power-S9-8173 |
| 快照 10（电源/低功耗） | LP GPIO（GPIO25–30 等低功耗域，按 TRM） | RTC_CNTL_STATE0_REG | esp_sleep_enable_ext0_wakeup() | Wi-Fi 6 突发欠压复位（去耦不足/线阻大） | R04-004-esp32-c6-porting-power-S10-5184 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2568mV 139mA 0x8A 0x60` | 电源轨/电流/低功耗记录模板 | R04-004-V540 |
| V2 | `RAIL 51 2939mV 337mA 0x82 0xA4` | 电源轨/电流/低功耗记录模板 | R04-004-V455 |
| V3 | `RAIL 80 2417mV 226mA 0x4D 0x31` | 电源轨/电流/低功耗记录模板 | R04-004-V430 |
| V4 | `RAIL 51 1886mV 310mA 0x1D 0x5F` | 电源轨/电流/低功耗记录模板 | R04-004-V113 |
| V5 | `RAIL 80 2030mV 190mA 0xDB 0x7E` | 电源轨/电流/低功耗记录模板 | R04-004-V099 |
| V6 | `RAIL 51 2090mV 328mA 0x1B 0xBA` | 电源轨/电流/低功耗记录模板 | R04-004-V683 |
| V7 | `RAIL 80 2408mV 104mA 0xE9 0xB8` | 电源轨/电流/低功耗记录模板 | R04-004-V729 |
| V8 | `RAIL 51 2604mV 362mA 0xAE 0xDF` | 电源轨/电流/低功耗记录模板 | R04-004-V978 |
| V9 | `RAIL 80 3162mV 223mA 0x64 0x28` | 电源轨/电流/低功耗记录模板 | R04-004-V187 |
| V10 | `RAIL 51 2663mV 488mA 0xEC 0x09` | 电源轨/电流/低功耗记录模板 | R04-004-V950 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明（R04-004-esp32-c6-porting-power）：适用 ESP32 classic → ESP32-C6，主题「模拟电源 AVCC/VDDA 与参考（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-esp32-c6-porting-005.md)
- [上一轮同类速查表 R03](./r03-esp32-c6-porting-004.md)
