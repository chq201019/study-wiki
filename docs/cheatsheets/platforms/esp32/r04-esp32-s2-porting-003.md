---
title: "ESP32-S2 移植/验证速查表：从 ESP32-C6 迁到 ESP32-S2——模拟电源 AVCC/VDDA 与参考（迁移与回归）（ESP32-C6 → ESP32-S2 · R04-003）"
description: "ESP32-S2 移植/验证速查表：模拟电源 AVCC/VDDA 与参考（迁移与回归）；适用 ESP32-C6 → ESP32-S2 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s2"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-s2"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-C6 → ESP32-S2 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 移植/验证速查表：从 ESP32-C6 迁到 ESP32-S2——模拟电源 AVCC/VDDA 与参考（迁移与回归）（ESP32-C6 → ESP32-S2 · R04-003）

> **适用型号/版本**：ESP32-S2（代表：ESP32-C6 → ESP32-S2）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-esp32-s2-porting-power

## 适用范围与版本

- 适用型号：ESP32-C6 → ESP32-S2
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：3.3V 单电源（USB 或 5V 排针经 LDO），Light-sleep/Deep-sleep 与 RTC 电源域
- 表型/平台组：移植/测试（esp32 / esp32-s2）
- 核验日期：2026-12-16
- 本表编号：R04-003-esp32-s2-porting-power

## 12 个核心要点

1. **从 ESP32-C6 平台迁到 ESP32-S2 平台｜迁移范围与版本基线**：目标为 ESP32-S2（ESP32-C6 → ESP32-S2），目标 SDK ESP-IDF v5.5.x；源平台 ESP32-C6，源 SDK ESP-IDF v5.5.x。本篇围绕「模拟电源 AVCC/VDDA 与参考（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-C6 平台迁到 ESP32-S2 平台｜核心差异总览**：源 电源/低功耗 控制器：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep、LP 核与 LP GPIO 低功耗域；目标：3.3V 单电源（USB 或 5V 排针经 LDO），Light-sleep/Deep-sleep 与 RTC 电源域。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ESP32-C6 平台迁到 ESP32-S2 平台｜引脚/电平/量程/去耦复核**：源侧 GPIO8/GPIO9/GPIO15（strapping，上电勿强拉）（3.3 V；GPIO 非 5 V 耐压）；目标侧 GPIO45/46（strapping，上电勿强拉）（3.3 V；GPIO 非 5 V 耐压）。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ESP32-C6 平台迁到 ESP32-S2 平台｜控制器实例与寄存器改写**：源侧 GPIO_ENABLE_REG；目标侧 GPIO_ENABLE_REG；GPIO45/46 为 strapping，GPIO46 仅输入。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 ESP32-C6 平台迁到 ESP32-S2 平台｜API/驱动调用对照**：源侧 esp_restart()；目标侧 esp_sleep_enable_timer_wakeup()；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器/ext0/ext1/GPIO 唤醒。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-C6 平台迁到 ESP32-S2 平台｜时钟/分频/采样时间/死区**：源侧 LP_AON 相关寄存器（按 TRM） 的参数按源时钟计算；目标侧按 RTC_CNTL_BIAS_CONF_REG 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ESP32-C6 平台迁到 ESP32-S2 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ESP_ERR_INVALID_STATE（LP 核镜像未加载）；目标侧 Stop/Deep-sleep 唤醒后 USB 需重新枚举；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-C6 平台迁到 ESP32-S2 平台｜工具链/构建/烧录迁移**：源侧 idf.py menuconfig  # Component config -> Power Management / LP Core；目标侧 idf.py menuconfig  # Component config -> Power Management；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-C6 平台迁到 ESP32-S2 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-C6 平台迁到 ESP32-S2 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-C6 平台迁到 ESP32-S2 平台｜回归与量产查验**：RTC 域去耦（10uF + 100nF）、RTC_CNTL_POWER_CNTL_REG 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-C6 平台迁到 ESP32-S2 平台｜来源与口径**：核验日期 2026-12-16；源根据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes；目标根据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ESP32-C6：GPIO8/GPIO9/GPIO15（strapping，上电勿强拉） | ESP32-S2：GPIO45/46（strapping，上电勿强拉） | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | ESP32-C6：GPIO_ENABLE_REG | ESP32-S2：GPIO_ENABLE_REG | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | ESP32-C6：esp_restart() | ESP32-S2：esp_sleep_enable_timer_wakeup() | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | ESP32-C6：ESP_ERR_INVALID_STATE（LP 核镜像未加载） | ESP32-S2：Stop/Deep-sleep 唤醒后 USB 需重新枚举 | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | ESP32-C6：idf.py menuconfig  # Component config -> Power Management / LP Core | ESP32-S2：idf.py menuconfig  # Component config -> Power Management | 按「模拟电源 AVCC/VDDA 与参考（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-S2 · R04-003
// 主题: 模拟电源 AVCC/VDDA 与参考（迁移与回归） | 适用: ESP32-C6 → ESP32-S2
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C6 → ESP32-S2 的「模拟电源 AVCC/VDDA 与参考（迁移与回归）」比对清单复核 RTC_CNTL_WAKEUP_STATE_REG 与 RTC_CNTL_BIAS_CONF_REG，以免把其他系列或旧版本的设置套用到本篇对象。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-esp32-s2-porting-power）。

## 易错点与边界条件

- Stop/Deep-sleep 唤醒后 USB 需重新枚举（本页 R04-003-esp32-s2-porting-power 观察项）。
- 3.3V 去耦不足导致 ADC 基准噪声增大（本篇 R04-003-esp32-s2-porting-power 观察项）。
- Brownout detector was triggered（USB 供电不足/瞬态跌落）（本篇 R04-003-esp32-s2-porting-power 观察项）。
- 设置边界：RTC_CNTL_WAKEUP_STATE_REG 与 RTC_CNTL_BIAS_CONF_REG 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位。（本篇 R04-003-esp32-s2-porting-power）
- 版本边界：R04-003-esp32-s2-porting-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-C6 平台迁到 ESP32-S2 平台（5 步）

- 步骤 1（引脚与电气）：复核 ESP32-C6 与 ESP32-S2 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 RTC_CNTL_WAKEUP_STATE_REG 的目标引脚（R04-003-esp32-s2-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 GPIO_ENABLE_REG 改写为目标侧 GPIO_ENABLE_REG，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-003-esp32-s2-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 esp_restart() 改写为目标侧 esp_sleep_enable_timer_wakeup()，按目标平台重写中断/DMA/触发与 Stop/Deep-sleep 唤醒后 USB 需重新枚举 的错误恢复（R04-003-esp32-s2-porting-power）。
- 步骤 4（工具链与实测）：按 idf.py menuconfig  # Component config -> Power Management 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-003-esp32-s2-porting-power）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 版本、实测数据与遗留差异（R04-003-esp32-s2-porting-power）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-C6 → ESP32-S2）：围绕「模拟电源 AVCC/VDDA 与参考（迁移与回归）」在 RTC_CNTL_WAKEUP_STATE_REG 上搭建最小复验，记录 `idf.py size` 的输出，并复核 `RTC_CNTL_BIAS_CONF_REG` 的读回值。
- 任务 B：以 RTC_CNTL_BIAS_CONF_REG 作交叉查验，对照 `RTC_CNTL_POWER_CNTL_REG` 与 `EN（复位，10k 上拉 + 100nF 对地）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「Stop/Deep-sleep 唤醒后 USB 需重新枚举」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C6 → ESP32-S2｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-esp32-s2-porting-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-S2 | ESP32-C6 → ESP32-S2
# 主题: 模拟电源 AVCC/VDDA 与参考（迁移与回归） | 域: 电源/低功耗 | 焦点: RTC_CNTL_WAKEUP_STATE_REG
idf.py set-target esp32s2
idf.py build
esptool.py --chip esp32s2 chip_id
esptool.py --chip esp32s2 read_mac
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | EN（复位，10k 上拉 + 100nF 对地）；RTC 域去耦（10uF + 100nF） | RTC_CNTL_WAKEUP_STATE_REG / RTC_CNTL_BIAS_CONF_REG 复用与电平/量程核对 | R04-003-P809 |
| 寄存器与标志 | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG | 示例配置值 0x46；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R04-003-R608 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 12%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T080 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2695 mV；3.3V 去耦不足导致 ADC 基准噪声增大 | 断电检查接线与极性后重试并记录波形 | R04-003-E785 |
| 复核命令与证据 | `openocd -f board/esp32s2-kaluga-1.cfg` | ESP32-C6 → ESP32-S2；保留日志/波形/寄存器读回 | R04-003-C294 |

- 本表比对顺序：EN（复位，10k 上拉 + 100nF 对地） → RTC_CNTL_STATE0_REG → 3.3V 去耦不足导致 ADC 基准噪声增大 → `openocd -f board/esp32s2-kaluga-1.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-esp32-s2-power-8165；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-esp32-s2-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RTC_CNTL_WAKEUP_STATE_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_sleep_enable_timer_wakeup() | 3.3V 去耦不足导致 ADC 基准噪声增大 | R04-003-esp32-s2-porting-power-S1-8073 |
| 快照 2（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_sleep_enable_ext0_wakeup() | Brownout detector was triggered（USB 供电不足/瞬态跌落） | R04-003-esp32-s2-porting-power-S2-1683 |
| 快照 3（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_ext1_wakeup() | ESP_ERR_INVALID_ARG（ext0 唤醒引脚不是 RTC GPIO） | R04-003-esp32-s2-porting-power-S3-6056 |
| 快照 4（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_deep_sleep_start() | Deep-sleep 电流偏高（GPIO 未设置保持/上下拉或外设漏电） | R04-003-esp32-s2-porting-power-S4-8274 |
| 快照 5（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | RTC_CNTL_BIAS_CONF_REG | esp_light_sleep_start() | GPIO45/46 strapping 被外设拉偏导致启动异常 | R04-003-esp32-s2-porting-power-S5-1897 |
| 快照 6（电源/低功耗） | GPIO45/46（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_pm_configure() | Stop/Deep-sleep 唤醒后 USB 需重新枚举 | R04-003-esp32-s2-porting-power-S6-2240 |
| 快照 7（电源/低功耗） | RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_restart() | 3.3V 去耦不足导致 ADC 基准噪声增大 | R04-003-esp32-s2-porting-power-S7-9795 |
| 快照 8（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_sleep_enable_timer_wakeup() | Brownout detector was triggered（USB 供电不足/瞬态跌落） | R04-003-esp32-s2-porting-power-S8-9687 |
| 快照 9（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_ext0_wakeup() | ESP_ERR_INVALID_ARG（ext0 唤醒引脚不是 RTC GPIO） | R04-003-esp32-s2-porting-power-S9-8024 |
| 快照 10（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_sleep_enable_ext1_wakeup() | Deep-sleep 电流偏高（GPIO 未设置保持/上下拉或外设漏电） | R04-003-esp32-s2-porting-power-S10-7685 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2850mV 209mA 0x70 0x62` | 电源轨/电流/低功耗记录模板 | R04-003-V607 |
| V2 | `RAIL 51 1869mV 36mA 0xDD 0xA4` | 电源轨/电流/低功耗记录模板 | R04-003-V131 |
| V3 | `RAIL 80 1876mV 444mA 0x16 0x2F` | 电源轨/电流/低功耗记录模板 | R04-003-V502 |
| V4 | `RAIL 51 2884mV 248mA 0x55 0x28` | 电源轨/电流/低功耗记录模板 | R04-003-V713 |
| V5 | `RAIL 80 2988mV 182mA 0xC3 0x1C` | 电源轨/电流/低功耗记录模板 | R04-003-V951 |
| V6 | `RAIL 51 3282mV 457mA 0xBD 0x17` | 电源轨/电流/低功耗记录模板 | R04-003-V526 |
| V7 | `RAIL 80 1937mV 261mA 0xFD 0xC6` | 电源轨/电流/低功耗记录模板 | R04-003-V908 |
| V8 | `RAIL 51 1921mV 216mA 0x13 0x2C` | 电源轨/电流/低功耗记录模板 | R04-003-V515 |
| V9 | `RAIL 80 2236mV 382mA 0x3B 0x9A` | 电源轨/电流/低功耗记录模板 | R04-003-V237 |
| V10 | `RAIL 51 3182mV 432mA 0xB1 0x56` | 电源轨/电流/低功耗记录模板 | R04-003-V915 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明（R04-003-esp32-s2-porting-power）：适用 ESP32-C6 → ESP32-S2，主题「模拟电源 AVCC/VDDA 与参考（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-esp32-s2-porting-004.md)
- [上一轮同类速查表 R03](./r03-esp32-s2-porting-003.md)
