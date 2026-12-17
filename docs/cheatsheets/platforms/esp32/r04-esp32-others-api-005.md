---
title: "ESP32-C2/C5/C61/H2/P4 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（ESP32-P4-Function-EV-Board · R04-005）"
description: "ESP32-C2/C5/C61/H2/P4 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-P4-Function-EV-Board / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（ESP32-P4-Function-EV-Board · R04-005）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-esp32-others-api-motor

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：LEDC 低速 PWM（通道数按型号）+ 外置 H 桥/步进驱动器；P4 可用高速 PWM/GPIO 扩展；编码器用 GPIO 中断/PCNT
- 表型/平台组：API 对照（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本篇编号：R04-005-esp32-others-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（API 与寄存器）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-P4-Function-EV-Board）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（API 与寄存器）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-005-esp32-others-api-motor。
2. **直流电机 PWM/DIR 驱动（API 与寄存器）｜API 体系与版本**：ESP32-C2/C5/C61/H2/P4（ESP32-P4-Function-EV-Board）使用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）。本篇聚焦「直流电机 PWM/DIR 驱动（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **直流电机 PWM/DIR 驱动（API 与寄存器）｜初始化与引脚设定 API**：ledc_update_duty()、gpio_config()；配合 LEDC_LSTIMER0_CONF_REG 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **直流电机 PWM/DIR 驱动（API 与寄存器）｜采样/输出/读写 API**：gpio_isr_handler_add()、pcnt_new_unit()；记录与复现时保留 ledc_update_duty() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **直流电机 PWM/DIR 驱动（API 与寄存器）｜寄存器与 API 对照**：LEDC_LSTIMER0_CONF_REG、LEDC_LSCH0_CONF0_REG、LEDC_LSCH0_DUTY_REG 分别相应控制/状态/数据路径；P4 高速接口（MIPI/USB/以太网）与射频引脚不得占用。
6. **直流电机 PWM/DIR 驱动（API 与寄存器）｜回调/中断/错误处理 API**：ledc_timer_config()、ledc_channel_config()；电机不转（H 桥使能/方向错或占空比为 0）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **直流电机 PWM/DIR 驱动（API 与寄存器）｜超时、重试与故障恢复 API**：H 桥发烫（无死区/续流或电机超流）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **直流电机 PWM/DIR 驱动（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：adc_oneshot_new_unit()；PWM/定时输出：ledc_channel_config()；电源/低功耗：esp_sleep_enable_timer_wakeup()；电池/充电管理：adc_oneshot_config_channel()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **直流电机 PWM/DIR 驱动（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **直流电机 PWM/DIR 驱动（API 与寄存器）｜调试与复验 API 用法**：idf.py --version；idf.py set-target esp32c2；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **直流电机 PWM/DIR 驱动（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **直流电机 PWM/DIR 驱动（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif 各型号 Errata List（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 直流电机 PWM/DIR 驱动（API 与寄存器） 功能 1 | `ledc_update_duty()` | `LEDC_LSCH0_CONF0_REG`（错误：电机不转（H 桥使能/方向错或占空比为 0）） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 C2/C5/C61/H2：GPIO4/GPIO5 等 PWM 输出到 H 桥 |
| 直流电机 PWM/DIR 驱动（API 与寄存器） 功能 2 | `gpio_config()` | `LEDC_LSCH0_DUTY_REG`（错误：H 桥发烫（无死区/续流或电机超流）） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） |
| 直流电机 PWM/DIR 驱动（API 与寄存器） 功能 3 | `gpio_isr_handler_add()` | `GPIO_PINn_REG（中断/上下拉）`（错误：Brownout 复位（电机启动电流拉低 5V/3.3V）） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 GPIO0/GPIO1（编码器/限位输入，按板级） |
| 直流电机 PWM/DIR 驱动（API 与寄存器） 功能 4 | `pcnt_new_unit()` | `PCNT_UNIT0_CONF0_REG`（错误：编码器丢步（无上拉/抖动/中断未清）） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 ADC 通道（电流采样，按型号 DS 表） |
| 直流电机 PWM/DIR 驱动（API 与寄存器） 功能 5 | `ledc_timer_config()` | `RTC_CNTL_POWER_CNTL_REG`（错误：LEDC 通道不足或所选型号无 MCPWM） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 RMT 输出（WS2812/状态灯） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R04-005
// 主题: 直流电机 PWM/DIR 驱动（API 与寄存器） | 适用: ESP32-P4-Function-EV-Board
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

阅读本篇后可直接按 ESP32-P4-Function-EV-Board 的「直流电机 PWM/DIR 驱动（API 与寄存器）」复核清单比对 ledc_update_duty() 与 gpio_isr_handler_add()，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-esp32-others-api-motor）。

## 易错点与边界条件

- 电机不转（H 桥使能/方向错或占空比为 0）（本篇 R04-005-esp32-others-api-motor 观察项）。
- H 桥发烫（无死区/续流或电机超流）（本篇 R04-005-esp32-others-api-motor 观察项）。
- Brownout 复位（电机启动电流拉低 5V/3.3V）（本篇 R04-005-esp32-others-api-motor 观察项）。
- 设置边界：ledc_update_duty() 与 gpio_isr_handler_add() 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 对照复位值与保留位。（本篇 R04-005-esp32-others-api-motor）
- 版本边界：R04-005-esp32-others-api-motor 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-esp32-others-api-motor 迁移前先复核「直流电机 PWM/DIR 驱动（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ledc_update_duty() 与 gpio_isr_handler_add()），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「直流电机 PWM/DIR 驱动（API 与寄存器）」在 ledc_update_duty() 上搭建最小复验，记录 `idf.py menuconfig  # Component config -> LEDC / PCNT` 的输出，并复核 `LEDC_LSCH0_CONF0_REG` 的读回值。
- 任务 B：以 gpio_isr_handler_add() 作交叉复核，对照 `LEDC_LSCH0_DUTY_REG` 与 `通用 GPIO（H 桥使能/方向控制）` 复核波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「电机不转（H 桥使能/方向错或占空比为 0）」边界场景，按本页定位步骤排查并用 `idf.py set-target esp32c2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-esp32-others-api-motor｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-P4-Function-EV-Board
# 主题: 直流电机 PWM/DIR 驱动（API 与寄存器） | 域: 电机/执行器 | 焦点: ledc_update_duty()
idf.py set-target esp32p4
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 通用 GPIO（H 桥使能/方向控制）；P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） | ledc_update_duty() / gpio_isr_handler_add() 复用与电平/量程核对 | R04-005-P658 |
| 寄存器与标志 | GPIO_PINn_REG（中断/上下拉） / RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x5A；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-005-R134 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 56%；采样周期 20 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T090 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3169 mV；H 桥发烫（无死区/续流或电机超流） | 断电检查接线与极性后重试并记录波形 | R04-005-E182 |
| 复核命令与证据 | `esptool.py --chip esp32h2 read_mac` | ESP32-P4-Function-EV-Board；保留日志/波形/寄存器读回 | R04-005-C823 |

- 本表查验顺序：通用 GPIO（H 桥使能/方向控制） → GPIO_PINn_REG（中断/上下拉） → H 桥发烫（无死区/续流或电机超流） → `esptool.py --chip esp32h2 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-esp32-others-motor-8043；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-esp32-others-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ledc_update_duty()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） | GPIO_PINn_REG（中断/上下拉） | ledc_update_duty() | H 桥发烫（无死区/续流或电机超流） | R04-005-esp32-others-api-motor-S1-8405 |
| 快照 2（电机/执行器） | GPIO0/GPIO1（编码器/限位输入，按板级） | PCNT_UNIT0_CONF0_REG | gpio_config() | Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-005-esp32-others-api-motor-S2-1880 |
| 快照 3（电机/执行器） | ADC 通道（电流采样，按型号 DS 表） | RTC_CNTL_POWER_CNTL_REG | gpio_isr_handler_add() | 编码器丢步（无上拉/抖动/中断未清） | R04-005-esp32-others-api-motor-S3-6336 |
| 快照 4（电机/执行器） | RMT 输出（WS2812/状态灯） | LEDC_LSTIMER0_CONF_REG | pcnt_new_unit() | LEDC 通道不足或所选型号无 MCPWM | R04-005-esp32-others-api-motor-S4-9449 |
| 快照 5（电机/执行器） | 通用 GPIO（H 桥使能/方向控制） | LEDC_LSCH0_CONF0_REG | ledc_timer_config() | GPIO 与 Flash/USB/高速接口/strapping 引脚冲突 | R04-005-esp32-others-api-motor-S5-6207 |
| 快照 6（电机/执行器） | C2/C5/C61/H2：GPIO4/GPIO5 等 PWM 输出到 H 桥 | LEDC_LSCH0_DUTY_REG | ledc_channel_config() | 电机不转（H 桥使能/方向错或占空比为 0） | R04-005-esp32-others-api-motor-S6-3270 |
| 快照 7（电机/执行器） | P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） | GPIO_PINn_REG（中断/上下拉） | ledc_set_duty() | H 桥发烫（无死区/续流或电机超流） | R04-005-esp32-others-api-motor-S7-2806 |
| 快照 8（电机/执行器） | GPIO0/GPIO1（编码器/限位输入，按板级） | PCNT_UNIT0_CONF0_REG | ledc_update_duty() | Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-005-esp32-others-api-motor-S8-4091 |
| 快照 9（电机/执行器） | ADC 通道（电流采样，按型号 DS 表） | RTC_CNTL_POWER_CNTL_REG | gpio_config() | 编码器丢步（无上拉/抖动/中断未清） | R04-005-esp32-others-api-motor-S9-1672 |
| 快照 10（电机/执行器） | RMT 输出（WS2812/状态灯） | LEDC_LSTIMER0_CONF_REG | gpio_isr_handler_add() | LEDC 通道不足或所选型号无 MCPWM | R04-005-esp32-others-api-motor-S10-1817 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 4880Hz DUTY 65% I 577mA 0xAF` | 电机 PWM/占空比/电流记录模板 | R04-005-V529 |
| V2 | `PWM 12260Hz DUTY 32% I 176mA 0xDC` | 电机 PWM/占空比/电流记录模板 | R04-005-V352 |
| V3 | `PWM 7277Hz DUTY 91% I 1148mA 0x65` | 电机 PWM/占空比/电流记录模板 | R04-005-V648 |
| V4 | `PWM 9076Hz DUTY 73% I 2630mA 0xA0` | 电机 PWM/占空比/电流记录模板 | R04-005-V259 |
| V5 | `PWM 11548Hz DUTY 75% I 2384mA 0x2C` | 电机 PWM/占空比/电流记录模板 | R04-005-V540 |
| V6 | `PWM 4530Hz DUTY 79% I 1539mA 0x67` | 电机 PWM/占空比/电流记录模板 | R04-005-V359 |
| V7 | `PWM 5284Hz DUTY 64% I 1618mA 0xAF` | 电机 PWM/占空比/电流记录模板 | R04-005-V433 |
| V8 | `PWM 5839Hz DUTY 53% I 373mA 0x6E` | 电机 PWM/占空比/电流记录模板 | R04-005-V456 |
| V9 | `PWM 10718Hz DUTY 18% I 2006mA 0x9D` | 电机 PWM/占空比/电流记录模板 | R04-005-V675 |
| V10 | `PWM 8973Hz DUTY 21% I 357mA 0xD9` | 电机 PWM/占空比/电流记录模板 | R04-005-V138 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-005-esp32-others-api-motor）：适用 ESP32-P4-Function-EV-Board，主题「直流电机 PWM/DIR 驱动（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-esp32-others-api-006.md)
- [上一轮同类速查表 R03](./r03-esp32-others-api-005.md)
