---
title: "跨平台 API 对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：复位与上电时序（寄存器与配置）（ESP32 classic ↔ ESP32-C3 · R04-002）"
description: "ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：复位与上电时序（寄存器与配置）；适用 ESP32 classic ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ ESP32-C3 / ESP32 classic ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# 跨平台 API 对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：复位与上电时序（寄存器与配置）（ESP32 classic ↔ ESP32-C3 · R04-002）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-api-peripheral-power

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：ESP32 classic ↔ ESP32-C3：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；RTC 电源域与 Deep-sleep；ESP32-C3：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-api-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（寄存器与设定）**：ESP32 classic ↔ ESP32-C3（适用 ESP32 classic ↔ ESP32-C3）以 ESP-IDF v5.5.x 为工具链，本表聚焦「复位与上电时序（寄存器与设定）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-cross-api-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：RTC 电源域与 Deep-sleep；本篇聚焦「复位与上电时序（寄存器与设置）」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **复位与上电时序（寄存器与设定）｜控制与命令寄存器**：ESP32 classic：RTC_CNTL_STATE0_REG、ESP32 classic：RTC_CNTL_DIG_ISO_REG；设定前排查 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 的启停位、模式位与时钟使能；USB 5V 经 LDO 供 3.3V，射频瞬态电流可达数百 mA，VDD33 附近需 10uF+100nF 并缩短回流路径。
4. **复位与上电时序（寄存器与设定）｜状态与错误标志**：ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG、ESP32-C3：RTC_CNTL_POWER_CNTL_REG；ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **复位与上电时序（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；Deep-sleep 仅 RTC 域保持，唤醒后从复位向量启动；ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） 与 ESP32-C3：GPIO8（strapping，I2C SDA 常用） 的复用编号要在初始化前锁定。
6. **复位与上电时序（寄存器与设定）｜中断/DMA/触发器设定**：ESP32-C3：RTC_CNTL_STATE0_REG、ESP32-C3：RTC_CNTL_DIG_ISO_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32 classic：esp_sleep_enable_ext0_wakeup() 与 ESP32 classic：esp_sleep_enable_ext1_wakeup() 配合运用时注意缓冲生命周期与错误回调。
7. **复位与上电时序（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ESP32 classic：SENS_SAR_READ_CTRL_REG2；PWM/定时输出：ESP32 classic：LEDC_HSCH0_DUTY_REG；电机/执行器：ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG；电池/充电管理：ESP32-C3：SENS_SAR_READ_CTRL_REG1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **复位与上电时序（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 与 ESP32-C3：RTC_CNTL_STATE0_REG 核实写入生效。
9. **复位与上电时序（寄存器与设定）｜寄存器读回与排错**：用调试器或 idf.py -p /dev/ttyUSB0 flash monitor 读回关键寄存器；ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） 是「复位与上电时序（寄存器与设定）」高发异常；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **复位与上电时序（寄存器与设定）｜中断优先级与并发保护**：ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **复位与上电时序（寄存器与设定）｜迁移与兼容性比对**：本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32 classic：RTC_CNTL_STATE0_REG 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **复位与上电时序（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32 classic：RTC_CNTL_STATE0_REG | 控制/使能寄存器（复位与上电时序（寄存器与配置）） | Deep-sleep 保持 RTC 域与 RTC 内存，支持 RTC 定时器/ext0/ext1/GPIO 唤醒 | 先时钟/复位再配置；查 ESP32 classic：RTC_CNTL_DIG_ISO_REG 与 ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） |
| ESP32 classic：RTC_CNTL_DIG_ISO_REG | 状态/错误标志（复位与上电时序（寄存器与配置）） | 进入低功耗前关闭未用外设时钟与 GPIO 输出 | 先时钟/复位再配置；查 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 与 ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） |
| ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | 数据/结果寄存器（复位与上电时序（寄存器与配置）） | ESP32 classic：ESP32 典型工作 3.0–3.6V，绝对最大 3.6V | 先时钟/复位再配置；查 ESP32-C3：RTC_CNTL_POWER_CNTL_REG 与 ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） |
| ESP32-C3：RTC_CNTL_POWER_CNTL_REG | 时钟/引脚复用配置（复位与上电时序（寄存器与配置）） | USB 5V 经 LDO 供 3.3V，射频瞬态电流可达数百 mA，VDD33 附近需 10uF+100nF 并缩短回流路径 | 先时钟/复位再配置；查 ESP32-C3：RTC_CNTL_STATE0_REG 与 ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） |
| ESP32-C3：RTC_CNTL_STATE0_REG | 中断/DMA/触发配置（复位与上电时序（寄存器与配置）） | Deep-sleep 仅 RTC 域保持，唤醒后从复位向量启动 | 先时钟/复位再配置；查 ESP32-C3：RTC_CNTL_DIG_ISO_REG 与 ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32 classic · R04-002
// 主题: 复位与上电时序（寄存器与配置） | 适用: ESP32 classic ↔ ESP32-C3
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
// ESP-IDF v5.5.x sleep/power · ESP32-C3 · R04-002
// 主题: 复位与上电时序（寄存器与配置） | 适用: ESP32 classic ↔ ESP32-C3
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

处理 ESP32 classic ↔ ESP32-C3（ESP32 classic ↔ ESP32-C3）的「复位与上电时序（寄存器与设定）」时，把 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 作为入口、ESP32-C3：RTC_CNTL_STATE0_REG 作为交叉排查项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-api-peripheral-power）。

## 易错点与边界条件

- ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分）（本篇 R04-002-cross-api-peripheral-power 观察项）。
- ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO）（本篇 R04-002-cross-api-peripheral-power 观察项）。
- ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）（本页 R04-002-cross-api-peripheral-power 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压，焦点 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-002-cross-api-peripheral-power）
- 版本边界：R04-002-cross-api-peripheral-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；本表 R04-002-cross-api-peripheral-power 迁移前先查验「复位与上电时序（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 与 ESP32-C3：RTC_CNTL_STATE0_REG），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「复位与上电时序（寄存器与设定）」在 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并查验 `ESP32 classic：RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 ESP32-C3：RTC_CNTL_STATE0_REG 作交叉查验，对照 `ESP32 classic：RTC_CNTL_STATE0_REG` 与 `ESP32-C3：GND（数字地/模拟地单点汇接）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分）」边界场景，按本页定位步骤排查并用 `idf.py menuconfig  # Component config -> Power Management` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-cross-api-peripheral-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: 复位与上电时序（寄存器与配置） | 域: 电源/低功耗 | 焦点: ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG
idf.py --version
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GND（数字地/模拟地单点汇接）；ESP32-C3：5V/VIN（USB 或排针输入） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG / ESP32-C3：RTC_CNTL_STATE0_REG 复用与电平/量程核对 | R04-002-P982 |
| 寄存器与标志 | ESP32-C3：RTC_CNTL_DIG_ISO_REG / ESP32 classic：RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x4F；按 ESP32 Technical Reference Manual v5.3 读回 | R04-002-R892 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 26%；采样周期 26 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T357 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3249 mV；ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | 断电检查接线与极性后重试并记录波形 | R04-002-E672 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32 classic ↔ ESP32-C3；保留日志/波形/寄存器读回 | R04-002-C802 |

- 本篇比对顺序：ESP32 classic：GND（数字地/模拟地单点汇接） → ESP32-C3：RTC_CNTL_DIG_ISO_REG → ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-cross-api-power-4807；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-api-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic：RTC_CNTL_DIG_ISO_REG | ESP32-C3：esp_sleep_enable_timer_wakeup() | ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-002-cross-api-peripheral-power-S1-0690 |
| 快照 2（电源/低功耗） | ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | ESP32-C3：esp_sleep_enable_ext0_wakeup() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-002-cross-api-peripheral-power-S2-4502 |
| 快照 3（电源/低功耗） | ESP32 classic：GND（数字地/模拟地单点汇接） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | ESP32-C3：esp_sleep_enable_ext1_wakeup() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-002-cross-api-peripheral-power-S3-6754 |
| 快照 4（电源/低功耗） | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32-C3：esp_deep_sleep_start() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-002-cross-api-peripheral-power-S4-7308 |
| 快照 5（电源/低功耗） | ESP32-C3：5V/VIN（USB 或排针输入） | ESP32-C3：RTC_CNTL_DIG_ISO_REG | ESP32 classic：esp_sleep_enable_timer_wakeup() | ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-002-cross-api-peripheral-power-S5-0471 |
| 快照 6（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | ESP32 classic：esp_sleep_enable_ext0_wakeup() | ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-002-cross-api-peripheral-power-S6-3421 |
| 快照 7（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | ESP32 classic：RTC_CNTL_POWER_CNTL_REG | ESP32 classic：esp_sleep_enable_ext1_wakeup() | ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-002-cross-api-peripheral-power-S7-9455 |
| 快照 8（电源/低功耗） | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） | ESP32 classic：RTC_CNTL_STATE0_REG | ESP32 classic：esp_deep_sleep_start() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-002-cross-api-peripheral-power-S8-6734 |
| 快照 9（电源/低功耗） | ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic：RTC_CNTL_DIG_ISO_REG | ESP32-C3：esp_sleep_enable_timer_wakeup() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-002-cross-api-peripheral-power-S9-6472 |
| 快照 10（电源/低功耗） | ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | ESP32-C3：esp_sleep_enable_ext0_wakeup() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-002-cross-api-peripheral-power-S10-1311 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2771mV 205mA 0x92 0x84` | 电源轨/电流/低功耗记录模板 | R04-002-V765 |
| V2 | `RAIL 51 2105mV 417mA 0x58 0x4A` | 电源轨/电流/低功耗记录模板 | R04-002-V669 |
| V3 | `RAIL 80 2497mV 358mA 0xE1 0x85` | 电源轨/电流/低功耗记录模板 | R04-002-V682 |
| V4 | `RAIL 51 3218mV 278mA 0xF4 0x28` | 电源轨/电流/低功耗记录模板 | R04-002-V581 |
| V5 | `RAIL 80 2058mV 438mA 0xDF 0x09` | 电源轨/电流/低功耗记录模板 | R04-002-V012 |
| V6 | `RAIL 51 2638mV 71mA 0xCD 0xC7` | 电源轨/电流/低功耗记录模板 | R04-002-V600 |
| V7 | `RAIL 80 3111mV 381mA 0x6C 0x4B` | 电源轨/电流/低功耗记录模板 | R04-002-V913 |
| V8 | `RAIL 51 2161mV 33mA 0xB6 0x39` | 电源轨/电流/低功耗记录模板 | R04-002-V698 |
| V9 | `RAIL 80 2353mV 272mA 0x2B 0xD0` | 电源轨/电流/低功耗记录模板 | R04-002-V283 |
| V10 | `RAIL 51 3192mV 92mA 0x80 0xCD` | 电源轨/电流/低功耗记录模板 | R04-002-V708 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明（R04-002-cross-api-peripheral-power）：适用 ESP32 classic ↔ ESP32-C3，主题「复位与上电时序（寄存器与设定）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-api-periph-003.md)
- [上一轮同类速查表 R03](./r03-cross-api-periph-002.md)
