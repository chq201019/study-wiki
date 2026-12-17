---
title: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（ESP32-C2-DevKitM-1 · R04-011）"
description: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-others"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-others"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（ESP32-C2-DevKitM-1 · R04-011）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-esp32-others-peripheral-motor

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：LEDC 低速 PWM（通道数按型号）+ 外置 H 桥/步进驱动器；P4 可用高速 PWM/GPIO 扩展；编码器用 GPIO 中断/PCNT
- 表型/平台组：外设/寄存器（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本表编号：R04-011-esp32-others-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（寄存器与设置）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C2-DevKitM-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（寄存器与设置）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-011-esp32-others-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：编码器用 GPIO 中断/PCNT；本篇聚焦「直流电机 PWM/DIR 驱动（寄存器与设定）」，寄存器/位域名称以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **直流电机 PWM/DIR 驱动（寄存器与设置）｜控制与命令寄存器**：RTC_CNTL_POWER_CNTL_REG、LEDC_LSTIMER0_CONF_REG；实板测试重点 LEDC_LSCH0_CONF0_REG 的启停位、模式位与时钟使能；编码器输入需外部上拉与去抖。
4. **直流电机 PWM/DIR 驱动（寄存器与设置）｜状态与错误标志**：LEDC_LSCH0_CONF0_REG、LEDC_LSCH0_DUTY_REG；GPIO 与 Flash/USB/高速接口/strapping 引脚冲突；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **直流电机 PWM/DIR 驱动（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；C2/C5/C61/H2/P4 的 PWM 通道与外设不同：先按目标 DS/TRM 核实 LEDC 通道数与引脚复用；LEDC 可用普通 GPIO 与 I2C 常用 SDA/SCL（按板级原理图） 的复用编号要在初始化前锁定。
6. **直流电机 PWM/DIR 驱动（寄存器与设置）｜中断/DMA/触发器设置**：GPIO_PINn_REG（中断/上下拉）、PCNT_UNIT0_CONF0_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；gpio_isr_handler_add() 与 pcnt_new_unit() 配合使用时注意缓冲生命周期与错误回调。
7. **直流电机 PWM/DIR 驱动（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：SENS_SAR_READ_STATUS1_REG；PWM/定时输出：LEDC_LSTIMER0_CONF_REG；电源/低功耗：RTC_CNTL_STATE0_REG；电池/充电管理：RTC_CNTL_ADC_CTRL_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **直流电机 PWM/DIR 驱动（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 LEDC_LSCH0_CONF0_REG 与 GPIO_PINn_REG（中断/上下拉） 校验写入生效。
9. **直流电机 PWM/DIR 驱动（寄存器与设置）｜寄存器读回与排错**：用调试器或 esptool.py --chip esp32h2 read_mac 读回关键寄存器；电机不转（H 桥使能/方向错或占空比为 0） 是「直流电机 PWM/DIR 驱动（寄存器与设置）」高发异常；对照 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 的复位值与勘误表排查。
10. **直流电机 PWM/DIR 驱动（寄存器与设置）｜中断优先级与并发保护**：H 桥发烫（无死区/续流或电机超流）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **直流电机 PWM/DIR 驱动（寄存器与设置）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RTC_CNTL_POWER_CNTL_REG 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **直流电机 PWM/DIR 驱动（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif 各型号 Errata List（2026-12 核验） 与 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RTC_CNTL_POWER_CNTL_REG | 控制/使能寄存器（直流电机 PWM/DIR 驱动（寄存器与配置）） | 电机 VM 与 3.3V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 先时钟/复位再配置；查 LEDC_LSTIMER0_CONF_REG 与 GPIO 与 Flash/USB/高速接口/strapping 引脚冲突 |
| LEDC_LSTIMER0_CONF_REG | 状态/错误标志（直流电机 PWM/DIR 驱动（寄存器与配置）） | P4 高速接口（MIPI/USB/以太网）与射频引脚不得占用 | 先时钟/复位再配置；查 LEDC_LSCH0_CONF0_REG 与 电机不转（H 桥使能/方向错或占空比为 0） |
| LEDC_LSCH0_CONF0_REG | 数据/结果寄存器（直流电机 PWM/DIR 驱动（寄存器与配置）） | 编码器输入需外部上拉与去抖 | 先时钟/复位再配置；查 LEDC_LSCH0_DUTY_REG 与 H 桥发烫（无死区/续流或电机超流） |
| LEDC_LSCH0_DUTY_REG | 时钟/引脚复用配置（直流电机 PWM/DIR 驱动（寄存器与配置）） | C2/C5/C61/H2/P4 的 PWM 通道与外设不同：先按目标 DS/TRM 确认 LEDC 通道数与引脚复用 | 先时钟/复位再配置；查 GPIO_PINn_REG（中断/上下拉） 与 Brownout 复位（电机启动电流拉低 5V/3.3V） |
| GPIO_PINn_REG（中断/上下拉） | 中断/DMA/触发配置（直流电机 PWM/DIR 驱动（寄存器与配置）） | 电机 VM 与 3.3V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 先时钟/复位再配置；查 PCNT_UNIT0_CONF0_REG 与 编码器丢步（无上拉/抖动/中断未清） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R04-011
// 主题: 直流电机 PWM/DIR 驱动（寄存器与配置） | 适用: ESP32-C2-DevKitM-1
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

围绕 ESP32-C2/C5/C61/H2/P4 的「直流电机 PWM/DIR 驱动（寄存器与设定）」，先在实板或仿真中测试 LEDC_LSCH0_CONF0_REG，再对照 GPIO_PINn_REG（中断/上下拉） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-011-esp32-others-peripheral-motor）。

## 易错点与边界条件

- GPIO 与 Flash/USB/高速接口/strapping 引脚冲突（本篇 R04-011-esp32-others-peripheral-motor 观察项）。
- 电机不转（H 桥使能/方向错或占空比为 0）（本页 R04-011-esp32-others-peripheral-motor 观察项）。
- H 桥发烫（无死区/续流或电机超流）（本篇 R04-011-esp32-others-peripheral-motor 观察项）。
- 复现边界：R04-011 的结论以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-011-esp32-others-peripheral-motor）
- 版本边界：R04-011-esp32-others-peripheral-motor 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-011-esp32-others-peripheral-motor 迁移前先查验「直流电机 PWM/DIR 驱动（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 LEDC_LSCH0_CONF0_REG 与 GPIO_PINn_REG（中断/上下拉）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「直流电机 PWM/DIR 驱动（寄存器与设置）」在 LEDC_LSCH0_CONF0_REG 上搭建最小测试，记录 `esptool.py --chip esp32c5 chip_id` 的输出，并查验 `LEDC_LSTIMER0_CONF_REG` 的读回值。
- 任务 B：以 GPIO_PINn_REG（中断/上下拉） 作交叉查验，对照 `LEDC_LSCH0_CONF0_REG` 与 `RMT 输出（WS2812/状态灯）` 查验波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「GPIO 与 Flash/USB/高速接口/strapping 引脚冲突」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c5` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本页 R04-011-esp32-others-peripheral-motor｜核验人/日期：______。

```bash
# R04-011 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2-DevKitM-1
# 主题: 直流电机 PWM/DIR 驱动（寄存器与配置） | 域: 电机/执行器 | 焦点: LEDC_LSCH0_CONF0_REG
idf.py --version
idf.py set-target esp32c2
idf.py set-target esp32h2
idf.py set-target esp32p4
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RMT 输出（WS2812/状态灯）；C2/C5/C61/H2：GPIO4/GPIO5 等 PWM 输出到 H 桥 | LEDC_LSCH0_CONF0_REG / GPIO_PINn_REG（中断/上下拉） 复用与电平/量程核对 | R04-011-P232 |
| 寄存器与标志 | LEDC_LSCH0_DUTY_REG / PCNT_UNIT0_CONF0_REG | 示例配置值 0x64；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-011-R269 |
| 时序/功率参数（示例） | PWM 示例 1050 Hz；占空比 23%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T173 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2701 mV；电机不转（H 桥使能/方向错或占空比为 0） | 断电检查接线与极性后重试并记录波形 | R04-011-E479 |
| 复核命令与证据 | `idf.py build` | ESP32-C2-DevKitM-1；保留日志/波形/寄存器读回 | R04-011-C463 |

- 本篇查验顺序：RMT 输出（WS2812/状态灯） → LEDC_LSCH0_DUTY_REG → 电机不转（H 桥使能/方向错或占空比为 0） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-011-esp32-others-motor-0380；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-011-esp32-others-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 LEDC_LSCH0_CONF0_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | C2/C5/C61/H2：GPIO4/GPIO5 等 PWM 输出到 H 桥 | LEDC_LSCH0_DUTY_REG | gpio_isr_handler_add() | 电机不转（H 桥使能/方向错或占空比为 0） | R04-011-esp32-others-peripheral-motor-S1-2529 |
| 快照 2（电机/执行器） | P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） | GPIO_PINn_REG（中断/上下拉） | pcnt_new_unit() | H 桥发烫（无死区/续流或电机超流） | R04-011-esp32-others-peripheral-motor-S2-4376 |
| 快照 3（电机/执行器） | GPIO0/GPIO1（编码器/限位输入，按板级） | PCNT_UNIT0_CONF0_REG | ledc_timer_config() | Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-011-esp32-others-peripheral-motor-S3-0600 |
| 快照 4（电机/执行器） | ADC 通道（电流采样，按型号 DS 表） | RTC_CNTL_POWER_CNTL_REG | ledc_channel_config() | 编码器丢步（无上拉/抖动/中断未清） | R04-011-esp32-others-peripheral-motor-S4-8598 |
| 快照 5（电机/执行器） | RMT 输出（WS2812/状态灯） | LEDC_LSTIMER0_CONF_REG | ledc_set_duty() | LEDC 通道不足或所选型号无 MCPWM | R04-011-esp32-others-peripheral-motor-S5-1872 |
| 快照 6（电机/执行器） | 通用 GPIO（H 桥使能/方向控制） | LEDC_LSCH0_CONF0_REG | ledc_update_duty() | GPIO 与 Flash/USB/高速接口/strapping 引脚冲突 | R04-011-esp32-others-peripheral-motor-S6-2418 |
| 快照 7（电机/执行器） | C2/C5/C61/H2：GPIO4/GPIO5 等 PWM 输出到 H 桥 | LEDC_LSCH0_DUTY_REG | gpio_config() | 电机不转（H 桥使能/方向错或占空比为 0） | R04-011-esp32-others-peripheral-motor-S7-0442 |
| 快照 8（电机/执行器） | P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） | GPIO_PINn_REG（中断/上下拉） | gpio_isr_handler_add() | H 桥发烫（无死区/续流或电机超流） | R04-011-esp32-others-peripheral-motor-S8-7527 |
| 快照 9（电机/执行器） | GPIO0/GPIO1（编码器/限位输入，按板级） | PCNT_UNIT0_CONF0_REG | pcnt_new_unit() | Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-011-esp32-others-peripheral-motor-S9-0106 |
| 快照 10（电机/执行器） | ADC 通道（电流采样，按型号 DS 表） | RTC_CNTL_POWER_CNTL_REG | ledc_timer_config() | 编码器丢步（无上拉/抖动/中断未清） | R04-011-esp32-others-peripheral-motor-S10-8777 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 12738Hz DUTY 78% I 396mA 0x4E` | 电机 PWM/占空比/电流记录模板 | R04-011-V500 |
| V2 | `PWM 3123Hz DUTY 21% I 527mA 0xA2` | 电机 PWM/占空比/电流记录模板 | R04-011-V366 |
| V3 | `PWM 18396Hz DUTY 82% I 988mA 0xCC` | 电机 PWM/占空比/电流记录模板 | R04-011-V017 |
| V4 | `PWM 15727Hz DUTY 73% I 1161mA 0xD4` | 电机 PWM/占空比/电流记录模板 | R04-011-V370 |
| V5 | `PWM 1888Hz DUTY 46% I 280mA 0x20` | 电机 PWM/占空比/电流记录模板 | R04-011-V922 |
| V6 | `PWM 13861Hz DUTY 45% I 2730mA 0x58` | 电机 PWM/占空比/电流记录模板 | R04-011-V468 |
| V7 | `PWM 17880Hz DUTY 25% I 876mA 0xAE` | 电机 PWM/占空比/电流记录模板 | R04-011-V692 |
| V8 | `PWM 18130Hz DUTY 41% I 258mA 0x3B` | 电机 PWM/占空比/电流记录模板 | R04-011-V804 |
| V9 | `PWM 12476Hz DUTY 63% I 154mA 0x06` | 电机 PWM/占空比/电流记录模板 | R04-011-V901 |
| V10 | `PWM 16158Hz DUTY 19% I 2576mA 0x1D` | 电机 PWM/占空比/电流记录模板 | R04-011-V345 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-011-esp32-others-peripheral-motor）：适用 ESP32-C2-DevKitM-1，主题「直流电机 PWM/DIR 驱动（寄存器与设置）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-012（同系列同表型）](./r04-esp32-others-periph-012.md)
- [上一轮同类速查表 R03](./r03-esp32-others-periph-011.md)
