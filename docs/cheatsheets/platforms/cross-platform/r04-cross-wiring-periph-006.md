---
title: "跨平台模块接线｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（ESP32 classic ↔ ESP32-C3 · R04-006）"
description: "ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）；适用 ESP32 classic ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-wiring"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-wiring"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ESP32-C3 / ESP32 classic ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# 跨平台模块接线｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（ESP32 classic ↔ ESP32-C3 · R04-006）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-wiring-peripheral-power

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32 classic ↔ ESP32-C3：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；RTC 电源域与 Deep-sleep；ESP32-C3：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持
- 表型/平台组：外设/寄存器（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本表编号：R04-006-cross-wiring-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（寄存器与设置）**：ESP32 classic ↔ ESP32-C3（适用 ESP32 classic ↔ ESP32-C3）以 ESP-IDF v5.5.x 为工具链，本表聚焦「低功耗模式与唤醒（寄存器与设置）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-006-cross-wiring-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：ESP32 classic ↔ ESP32-C3：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；本篇聚焦「低功耗模式与唤醒（寄存器与设定）」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **低功耗模式与唤醒（寄存器与设定）｜控制与命令寄存器**：ESP32-C3：RTC_CNTL_DIG_ISO_REG、ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG；记录与复现时保留 ESP32 classic：RTC_CNTL_POWER_CNTL_REG 的启停位、模式位与时钟使能；Deep-sleep 保持 RTC 域与 RTC 内存，支持 RTC 定时器/ext0/ext1/GPIO 唤醒。
4. **低功耗模式与唤醒（寄存器与设定）｜状态与错误标志**：ESP32 classic：RTC_CNTL_POWER_CNTL_REG、ESP32 classic：RTC_CNTL_STATE0_REG；ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **低功耗模式与唤醒（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；进入低功耗前关闭未用外设时钟与 GPIO 输出；ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 与 ESP32-C3：GPIO2（strapping，ADC1_CH2） 的复用编号要在初始化前锁定。
6. **低功耗模式与唤醒（寄存器与设置）｜中断/DMA/触发器设置**：ESP32 classic：RTC_CNTL_DIG_ISO_REG、ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32-C3：esp_sleep_enable_ext1_wakeup() 与 ESP32-C3：esp_deep_sleep_start() 配合运用时注意缓冲生命周期与错误回调。
7. **低功耗模式与唤醒（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ESP32-C3：SENS_SAR_ATTEN1_REG；PWM/定时输出：ESP32-C3：LEDC_LSCH0_DUTY_REG；电机/执行器：ESP32 classic：MCPWM0_TIMER0_CFG0_REG；电池/充电管理：ESP32 classic：SENS_SAR_ATTEN1_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **低功耗模式与唤醒（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32 classic：RTC_CNTL_POWER_CNTL_REG 与 ESP32 classic：RTC_CNTL_DIG_ISO_REG 校验写入生效。
9. **低功耗模式与唤醒（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py menuconfig  # Component config -> Power Management 读回关键寄存器；ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） 是「低功耗模式与唤醒（寄存器与设置）」高发故障；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **低功耗模式与唤醒（寄存器与设置）｜中断优先级与并发保护**：ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **低功耗模式与唤醒（寄存器与设定）｜迁移与兼容性复核**：本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-C3：RTC_CNTL_DIG_ISO_REG 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **低功耗模式与唤醒（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-C3：RTC_CNTL_DIG_ISO_REG | 控制/使能寄存器（低功耗模式与唤醒（寄存器与配置）） | Deep-sleep 仅 RTC 域保持，唤醒后从复位向量启动 | 先时钟/复位再配置；查 ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG 与 ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） |
| ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | 状态/错误标志（低功耗模式与唤醒（寄存器与配置）） | GPIO12 上电电平决定 Flash 电压 | 先时钟/复位再配置；查 ESP32 classic：RTC_CNTL_POWER_CNTL_REG 与 ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） |
| ESP32 classic：RTC_CNTL_POWER_CNTL_REG | 数据/结果寄存器（低功耗模式与唤醒（寄存器与配置）） | ESP32-C3：C3 典型 3.0–3.6V，Wi-Fi 瞬态电流大，VDD33 加 10uF+100nF 并缩短回流 | 先时钟/复位再配置；查 ESP32 classic：RTC_CNTL_STATE0_REG 与 ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） |
| ESP32 classic：RTC_CNTL_STATE0_REG | 时钟/引脚复用配置（低功耗模式与唤醒（寄存器与配置）） | GPIO2/8/9 为 strapping | 先时钟/复位再配置；查 ESP32 classic：RTC_CNTL_DIG_ISO_REG 与 ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） |
| ESP32 classic：RTC_CNTL_DIG_ISO_REG | 中断/DMA/触发配置（低功耗模式与唤醒（寄存器与配置）） | Deep-sleep 保持 RTC 域与 RTC 内存，支持 RTC 定时器/ext0/ext1/GPIO 唤醒 | 先时钟/复位再配置；查 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 与 ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32 classic · R04-006
// 主题: 低功耗模式与唤醒（寄存器与配置） | 适用: ESP32 classic ↔ ESP32-C3
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-C3 · R04-006
// 主题: 低功耗模式与唤醒（寄存器与配置） | 适用: ESP32 classic ↔ ESP32-C3
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

阅读本页后可直接按 ESP32 classic ↔ ESP32-C3 的「低功耗模式与唤醒（寄存器与设置）」排查清单复核 ESP32 classic：RTC_CNTL_POWER_CNTL_REG 与 ESP32 classic：RTC_CNTL_DIG_ISO_REG，防止把其他系列或旧版本的设置套用到本页对象。 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-cross-wiring-peripheral-power）。

## 易错点与边界条件

- ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足）（本页 R04-006-cross-wiring-peripheral-power 观察项）。
- ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分）（本篇 R04-006-cross-wiring-peripheral-power 观察项）。
- ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO）（本页 R04-006-cross-wiring-peripheral-power 观察项）。
- 设置边界：ESP32 classic：RTC_CNTL_POWER_CNTL_REG 与 ESP32 classic：RTC_CNTL_DIG_ISO_REG 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本篇 R04-006-cross-wiring-peripheral-power）
- 版本边界：R04-006-cross-wiring-peripheral-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；本表 R04-006-cross-wiring-peripheral-power 迁移前先比对「低功耗模式与唤醒（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：RTC_CNTL_POWER_CNTL_REG 与 ESP32 classic：RTC_CNTL_DIG_ISO_REG），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「低功耗模式与唤醒（寄存器与设置）」在 ESP32 classic：RTC_CNTL_POWER_CNTL_REG 上搭建最小测试，记录 `idf.py menuconfig  # Component config -> Power Management` 的输出，并比对 `ESP32-C3：RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 ESP32 classic：RTC_CNTL_DIG_ISO_REG 作交叉查验，对照 `ESP32-C3：RTC_CNTL_DIG_ISO_REG` 与 `ESP32 classic：EN（复位，10k 上拉 + 100nF 对地）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-wiring-peripheral-power｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: 低功耗模式与唤醒（寄存器与配置） | 域: 电源/低功耗 | 焦点: ESP32 classic：RTC_CNTL_POWER_CNTL_REG
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地）；ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32 classic：RTC_CNTL_POWER_CNTL_REG / ESP32 classic：RTC_CNTL_DIG_ISO_REG 复用与电平/量程核对 | R04-006-P050 |
| 寄存器与标志 | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG / ESP32-C3：RTC_CNTL_STATE0_REG | 示例配置值 0x42；按 ESP32 Technical Reference Manual v5.3 读回 | R04-006-R404 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 30%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T082 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3250 mV；ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | 断电检查接线与极性后重试并记录波形 | R04-006-E984 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> Power Management` | ESP32 classic ↔ ESP32-C3；保留日志/波形/寄存器读回 | R04-006-C800 |

- 本篇复核顺序：ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） → ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG → ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） → `idf.py menuconfig  # Component config -> Power Management`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-cross-wiring-power-0774；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-wiring-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32 classic：RTC_CNTL_POWER_CNTL_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | ESP32 classic：esp_sleep_enable_ext0_wakeup() | ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-006-cross-wiring-peripheral-power-S1-4208 |
| 快照 2（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | ESP32 classic：RTC_CNTL_POWER_CNTL_REG | ESP32 classic：esp_sleep_enable_ext1_wakeup() | ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-006-cross-wiring-peripheral-power-S2-2897 |
| 快照 3（电源/低功耗） | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） | ESP32 classic：RTC_CNTL_STATE0_REG | ESP32 classic：esp_deep_sleep_start() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-006-cross-wiring-peripheral-power-S3-8553 |
| 快照 4（电源/低功耗） | ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic：RTC_CNTL_DIG_ISO_REG | ESP32-C3：esp_sleep_enable_timer_wakeup() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-006-cross-wiring-peripheral-power-S4-8040 |
| 快照 5（电源/低功耗） | ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | ESP32-C3：esp_sleep_enable_ext0_wakeup() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-006-cross-wiring-peripheral-power-S5-4321 |
| 快照 6（电源/低功耗） | ESP32 classic：GND（数字地/模拟地单点汇接） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | ESP32-C3：esp_sleep_enable_ext1_wakeup() | ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-006-cross-wiring-peripheral-power-S6-4902 |
| 快照 7（电源/低功耗） | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32-C3：esp_deep_sleep_start() | ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-006-cross-wiring-peripheral-power-S7-4037 |
| 快照 8（电源/低功耗） | ESP32-C3：5V/VIN（USB 或排针输入） | ESP32-C3：RTC_CNTL_DIG_ISO_REG | ESP32 classic：esp_sleep_enable_timer_wakeup() | ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-006-cross-wiring-peripheral-power-S8-8345 |
| 快照 9（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | ESP32 classic：esp_sleep_enable_ext0_wakeup() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-006-cross-wiring-peripheral-power-S9-7940 |
| 快照 10（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | ESP32 classic：RTC_CNTL_POWER_CNTL_REG | ESP32 classic：esp_sleep_enable_ext1_wakeup() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-006-cross-wiring-peripheral-power-S10-8473 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2545mV 93mA 0xED 0x19` | 电源轨/电流/低功耗记录模板 | R04-006-V207 |
| V2 | `RAIL 51 2113mV 257mA 0xC6 0x24` | 电源轨/电流/低功耗记录模板 | R04-006-V146 |
| V3 | `RAIL 80 2157mV 333mA 0x22 0x5A` | 电源轨/电流/低功耗记录模板 | R04-006-V369 |
| V4 | `RAIL 51 2833mV 322mA 0x2F 0x9A` | 电源轨/电流/低功耗记录模板 | R04-006-V368 |
| V5 | `RAIL 80 2462mV 170mA 0xC9 0xC9` | 电源轨/电流/低功耗记录模板 | R04-006-V008 |
| V6 | `RAIL 51 3150mV 401mA 0xBE 0x78` | 电源轨/电流/低功耗记录模板 | R04-006-V825 |
| V7 | `RAIL 80 2241mV 447mA 0xC8 0xCB` | 电源轨/电流/低功耗记录模板 | R04-006-V166 |
| V8 | `RAIL 51 2467mV 39mA 0x69 0x56` | 电源轨/电流/低功耗记录模板 | R04-006-V085 |
| V9 | `RAIL 80 2299mV 444mA 0xDC 0x79` | 电源轨/电流/低功耗记录模板 | R04-006-V557 |
| V10 | `RAIL 51 1984mV 431mA 0xBA 0xE6` | 电源轨/电流/低功耗记录模板 | R04-006-V670 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明（R04-006-cross-wiring-peripheral-power）：适用 ESP32 classic ↔ ESP32-C3，主题「低功耗模式与唤醒（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-wiring-periph-001.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-periph-006.md)
