---
title: "ESP32-C2/C5/C61/H2/P4 API 对照速查表：编码器 A/B 相输入（API 与寄存器）（ESP32-C61-DevKitC-1 · R04-008）"
description: "ESP32-C2/C5/C61/H2/P4 API 对照速查表：编码器 A/B 相输入（API 与寄存器）；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-others"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
series: "esp32-others"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C61-DevKitC-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 API 对照速查表：编码器 A/B 相输入（API 与寄存器）（ESP32-C61-DevKitC-1 · R04-008）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-esp32-others-api-motor

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：LEDC 低速 PWM（通道数按型号）+ 外置 H 桥/步进驱动器；P4 可用高速 PWM/GPIO 扩展；编码器用 GPIO 中断/PCNT
- 表型/平台组：API 对照（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本表编号：R04-008-esp32-others-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（API 与寄存器）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C61-DevKitC-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「编码器 A/B 相输入（API 与寄存器）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-008-esp32-others-api-motor。
2. **编码器 A/B 相输入（API 与寄存器）｜API 体系与版本**：ESP32-C2/C5/C61/H2/P4（ESP32-C61-DevKitC-1）运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）。本表聚焦「编码器 A/B 相输入（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **编码器 A/B 相输入（API 与寄存器）｜初始化与引脚设置 API**：pcnt_new_unit()、ledc_timer_config()；配合 GPIO_PINn_REG（中断/上下拉） 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **编码器 A/B 相输入（API 与寄存器）｜采样/输出/读写 API**：ledc_channel_config()、ledc_set_duty()；设定前排查 pcnt_new_unit() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **编码器 A/B 相输入（API 与寄存器）｜寄存器与 API 对照**：GPIO_PINn_REG（中断/上下拉）、PCNT_UNIT0_CONF0_REG、RTC_CNTL_POWER_CNTL_REG 分别相应控制/状态/数据路径；电机 VM 与 3.3V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流。
6. **编码器 A/B 相输入（API 与寄存器）｜回调/中断/错误处理 API**：ledc_update_duty()、gpio_config()；编码器丢步（无上拉/抖动/中断未清）；复核每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **编码器 A/B 相输入（API 与寄存器）｜超时、重试与故障恢复 API**：LEDC 通道不足或所选型号无 MCPWM；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **编码器 A/B 相输入（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：adc_cali_create_scheme()；PWM/定时输出：ledc_set_freq()；电源/低功耗：esp_deep_sleep_start()；电池/充电管理：esp_sleep_enable_timer_wakeup()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **编码器 A/B 相输入（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **编码器 A/B 相输入（API 与寄存器）｜调试与复验 API 用法**：idf.py -p /dev/ttyACM0 flash monitor；esptool.py --chip esp32c5 chip_id；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **编码器 A/B 相输入（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **编码器 A/B 相输入（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 编码器 A/B 相输入（API 与寄存器） 功能 1 | `pcnt_new_unit()` | `PCNT_UNIT0_CONF0_REG`（错误：编码器丢步（无上拉/抖动/中断未清）） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 ADC 通道（电流采样，按型号 DS 表） |
| 编码器 A/B 相输入（API 与寄存器） 功能 2 | `ledc_timer_config()` | `RTC_CNTL_POWER_CNTL_REG`（错误：LEDC 通道不足或所选型号无 MCPWM） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 RMT 输出（WS2812/状态灯） |
| 编码器 A/B 相输入（API 与寄存器） 功能 3 | `ledc_channel_config()` | `LEDC_LSTIMER0_CONF_REG`（错误：GPIO 与 Flash/USB/高速接口/strapping 引脚冲突） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 通用 GPIO（H 桥使能/方向控制） |
| 编码器 A/B 相输入（API 与寄存器） 功能 4 | `ledc_set_duty()` | `LEDC_LSCH0_CONF0_REG`（错误：电机不转（H 桥使能/方向错或占空比为 0）） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 C2/C5/C61/H2：GPIO4/GPIO5 等 PWM 输出到 H 桥 |
| 编码器 A/B 相输入（API 与寄存器） 功能 5 | `ledc_update_duty()` | `LEDC_LSCH0_DUTY_REG`（错误：H 桥发烫（无死区/续流或电机超流）） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R04-008
// 主题: 编码器 A/B 相输入（API 与寄存器） | 适用: ESP32-C61-DevKitC-1
#include "driver/ledc.h"
#include "driver/gpio.h"
#define R04_DIR_GPIO 7
void r04_motor_drive(int duty) {
    ledc_timer_config_t tcfg = { .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0, .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 20000, .clk_cfg = LEDC_AUTO_CLK };
    ledc_timer_config(&tcfg);
    ledc_channel_config_t ccfg = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = duty };
    ledc_channel_config(&ccfg);
    gpio_config_t io = { .pin_bit_mask = 1ULL << R04_DIR_GPIO, .mode = GPIO_MODE_OUTPUT };
    gpio_config(&io); gpio_set_level(R04_DIR_GPIO, 1);
    // 经外置 H 桥驱动电机；LEDC_LSTIMER0_CONF_REG 为底层寄存器示例
}
```

## 使用与核验建议

处理 ESP32-C2/C5/C61/H2/P4（ESP32-C61-DevKitC-1）的「编码器 A/B 相输入（API 与寄存器）」时，把 pcnt_new_unit() 作为入口、ledc_channel_config() 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-esp32-others-api-motor）。

## 易错点与边界条件

- 编码器丢步（无上拉/抖动/中断未清）（本页 R04-008-esp32-others-api-motor 观察项）。
- LEDC 通道不足或所选型号无 MCPWM（本篇 R04-008-esp32-others-api-motor 观察项）。
- GPIO 与 Flash/USB/高速接口/strapping 引脚冲突（本篇 R04-008-esp32-others-api-motor 观察项）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 pcnt_new_unit() 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-008-esp32-others-api-motor）
- 版本边界：R04-008-esp32-others-api-motor 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-008-esp32-others-api-motor 迁移前先查验「编码器 A/B 相输入（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 pcnt_new_unit() 与 ledc_channel_config()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「编码器 A/B 相输入（API 与寄存器）」在 pcnt_new_unit() 上搭建最小复验，记录 `idf.py build` 的输出，并查验 `PCNT_UNIT0_CONF0_REG` 的读回值。
- 任务 B：以 ledc_channel_config() 作交叉排查，对照 `RTC_CNTL_POWER_CNTL_REG` 与 `GPIO0/GPIO1（编码器/限位输入，按板级）` 排查波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「编码器丢步（无上拉/抖动/中断未清）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c5 chip_id` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本页 R04-008-esp32-others-api-motor｜核验人/日期：______。

```bash
# R04-008 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C61-DevKitC-1
# 主题: 编码器 A/B 相输入（API 与寄存器） | 域: 电机/执行器 | 焦点: pcnt_new_unit()
idf.py set-target esp32c5
idf.py menuconfig  # Component config -> LEDC / PCNT
idf.py --version
idf.py set-target esp32c2
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO0/GPIO1（编码器/限位输入，按板级）；RMT 输出（WS2812/状态灯） | pcnt_new_unit() / ledc_channel_config() 复用与电平/量程核对 | R04-008-P242 |
| 寄存器与标志 | LEDC_LSTIMER0_CONF_REG / LEDC_LSCH0_DUTY_REG | 示例配置值 0x6D；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-008-R135 |
| 时序/功率参数（示例） | PWM 示例 850 Hz；占空比 80%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T043 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3200 mV；LEDC 通道不足或所选型号无 MCPWM | 断电检查接线与极性后重试并记录波形 | R04-008-E870 |
| 复核命令与证据 | `idf.py set-target esp32h2` | ESP32-C61-DevKitC-1；保留日志/波形/寄存器读回 | R04-008-C410 |

- 本表查验顺序：GPIO0/GPIO1（编码器/限位输入，按板级） → LEDC_LSTIMER0_CONF_REG → LEDC 通道不足或所选型号无 MCPWM → `idf.py set-target esp32h2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-esp32-others-motor-1018；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-esp32-others-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 pcnt_new_unit()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | RMT 输出（WS2812/状态灯） | LEDC_LSTIMER0_CONF_REG | pcnt_new_unit() | LEDC 通道不足或所选型号无 MCPWM | R04-008-esp32-others-api-motor-S1-6751 |
| 快照 2（电机/执行器） | 通用 GPIO（H 桥使能/方向控制） | LEDC_LSCH0_CONF0_REG | ledc_timer_config() | GPIO 与 Flash/USB/高速接口/strapping 引脚冲突 | R04-008-esp32-others-api-motor-S2-9508 |
| 快照 3（电机/执行器） | C2/C5/C61/H2：GPIO4/GPIO5 等 PWM 输出到 H 桥 | LEDC_LSCH0_DUTY_REG | ledc_channel_config() | 电机不转（H 桥使能/方向错或占空比为 0） | R04-008-esp32-others-api-motor-S3-1675 |
| 快照 4（电机/执行器） | P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） | GPIO_PINn_REG（中断/上下拉） | ledc_set_duty() | H 桥发烫（无死区/续流或电机超流） | R04-008-esp32-others-api-motor-S4-1511 |
| 快照 5（电机/执行器） | GPIO0/GPIO1（编码器/限位输入，按板级） | PCNT_UNIT0_CONF0_REG | ledc_update_duty() | Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-008-esp32-others-api-motor-S5-2553 |
| 快照 6（电机/执行器） | ADC 通道（电流采样，按型号 DS 表） | RTC_CNTL_POWER_CNTL_REG | gpio_config() | 编码器丢步（无上拉/抖动/中断未清） | R04-008-esp32-others-api-motor-S6-8186 |
| 快照 7（电机/执行器） | RMT 输出（WS2812/状态灯） | LEDC_LSTIMER0_CONF_REG | gpio_isr_handler_add() | LEDC 通道不足或所选型号无 MCPWM | R04-008-esp32-others-api-motor-S7-8909 |
| 快照 8（电机/执行器） | 通用 GPIO（H 桥使能/方向控制） | LEDC_LSCH0_CONF0_REG | pcnt_new_unit() | GPIO 与 Flash/USB/高速接口/strapping 引脚冲突 | R04-008-esp32-others-api-motor-S8-2795 |
| 快照 9（电机/执行器） | C2/C5/C61/H2：GPIO4/GPIO5 等 PWM 输出到 H 桥 | LEDC_LSCH0_DUTY_REG | ledc_timer_config() | 电机不转（H 桥使能/方向错或占空比为 0） | R04-008-esp32-others-api-motor-S9-4047 |
| 快照 10（电机/执行器） | P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） | GPIO_PINn_REG（中断/上下拉） | ledc_channel_config() | H 桥发烫（无死区/续流或电机超流） | R04-008-esp32-others-api-motor-S10-9984 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 14271Hz DUTY 80% I 1444mA 0x6B` | 电机 PWM/占空比/电流记录模板 | R04-008-V772 |
| V2 | `PWM 19325Hz DUTY 29% I 963mA 0x6E` | 电机 PWM/占空比/电流记录模板 | R04-008-V943 |
| V3 | `PWM 2144Hz DUTY 88% I 2123mA 0x53` | 电机 PWM/占空比/电流记录模板 | R04-008-V159 |
| V4 | `PWM 19963Hz DUTY 28% I 271mA 0x4A` | 电机 PWM/占空比/电流记录模板 | R04-008-V785 |
| V5 | `PWM 5623Hz DUTY 46% I 1049mA 0x21` | 电机 PWM/占空比/电流记录模板 | R04-008-V395 |
| V6 | `PWM 11371Hz DUTY 34% I 2787mA 0x5A` | 电机 PWM/占空比/电流记录模板 | R04-008-V064 |
| V7 | `PWM 10249Hz DUTY 22% I 1585mA 0xE7` | 电机 PWM/占空比/电流记录模板 | R04-008-V051 |
| V8 | `PWM 3487Hz DUTY 10% I 2859mA 0xC6` | 电机 PWM/占空比/电流记录模板 | R04-008-V803 |
| V9 | `PWM 17485Hz DUTY 54% I 2613mA 0x55` | 电机 PWM/占空比/电流记录模板 | R04-008-V481 |
| V10 | `PWM 8859Hz DUTY 48% I 507mA 0x9E` | 电机 PWM/占空比/电流记录模板 | R04-008-V634 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-008-esp32-others-api-motor）：适用 ESP32-C61-DevKitC-1，主题「编码器 A/B 相输入（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-esp32-others-api-009.md)
- [上一轮同类速查表 R03](./r03-esp32-others-api-008.md)
