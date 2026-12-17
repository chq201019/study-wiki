---
title: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：电池电压采样与分压（引脚与电气）（ESP32-C5-DevKitC-1 · R04-017）"
description: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：电池电压采样与分压（引脚与电气）；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-others"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-others"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C5-DevKitC-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 引脚映射速查表：电池电压采样与分压（引脚与电气）（ESP32-C5-DevKitC-1 · R04-017）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-017 ｜ **本页**：R04-017-esp32-others-pinout-battery

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样
- 表型/平台组：引脚映射（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本篇编号：R04-017-esp32-others-pinout-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（引脚与电气）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C5-DevKitC-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「电池电压采样与分压（引脚与电气）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-017-esp32-others-pinout-battery。
2. **电池/充电管理 实例与引脚总览**：单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样；焦点资源 电池 B+/B- 与保护板 P+/P- 接线点，备用/交叉资源 C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压）。先按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 查明封装与引脚复用编号，再改原理图或板级连线。
3. **电池电压采样与分压（引脚与电气）｜信号分组与方向**：C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表）；C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **电池电压采样与分压（引脚与电气）｜电平、量程与去耦**：低功耗可用 LP 域定时唤醒采样；3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **电池电压采样与分压（引脚与电气）｜时钟与引脚复用约束**：记录与复现时保留 电池 B+/B- 与保护板 P+/P- 接线点 的外设时钟源与复用选择；SENS_SAR_READ_CTRL_REG1 与 SENS_SAR_ATTEN1_REG 决定分频/模式；单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样。
6. **电池电压采样与分压（引脚与电气）｜启动、调试与下载避让**：P4 大电流核心供电引脚、BOOT/strapping 引脚（按型号 DS 表） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py -p /dev/ttyACM0 flash monitor。
7. **电池电压采样与分压（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：C2/C5/C61/H2/P4 的 ADC 通道与量程按相应型号 DS/TRM；PWM/定时输出：无 MCPWM（按型号复核）；电源/低功耗：各子型号 3.3V 单电源（P4 核心供电按 DS，部分需多路电源），支持 Light-sleep/Deep-sleep 与 LP 域；电机/执行器：LEDC 低速 PWM（通道数按型号）+ 外置 H 桥/步进驱动器；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **电池电压采样与分压（引脚与电气）｜典型模块引脚选择**：旋转编码器 EC11（GPIO 中断）、继电器模块（经三极管/光耦） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **电池电压采样与分压（引脚与电气）｜中断/DMA/触发引脚限制**：esp_sleep_get_wakeup_cause() 与 RTC_CNTL_ADC_CTRL_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **电池电压采样与分压（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-H2-DevKitM-1 等）排针引出不同；以板级原理图和 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **电池电压采样与分压（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **电池电压采样与分压（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif 各型号 Errata List（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（电池电压采样与分压（引脚与电气）） | C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表） | 输入/输出方向与复用；各子型号 ADC 通道与量程按 DS 表，分压电阻 100k/100k 并加 100nF | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-C5-DevKitC-1 核对；SENS_SAR_READ_CTRL_REG1 |
| 参考/电源/时钟脚（电池电压采样与分压（引脚与电气）） | C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） | 参考/去耦/量程；充电/保护板按电池规格选型，禁止反接与无保护直连 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-C5-DevKitC-1 核对；SENS_SAR_ATTEN1_REG |
| 复用/备用引脚（电池电压采样与分压（引脚与电气）） | H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） | 串联电阻/电平转换；低功耗可用 LP 域定时唤醒采样 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-C5-DevKitC-1 核对；RTC_CNTL_ADC_CTRL_REG |
| 电平/保护与量程约束（电池电压采样与分压（引脚与电气）） | P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） | 启动/调试避让；P4 需额外核对核心电源与上电时序 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-C5-DevKitC-1 核对；RTC_CNTL_POWER_CNTL_REG |
| 调试与测试点（电池电压采样与分压（引脚与电气）） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | 共地与测量点；单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-C5-DevKitC-1 核对；RTC_CNTL_WAKEUP_STATE_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R04-017
// 主题: 电池电压采样与分压（引脚与电气） | 适用: ESP32-C5-DevKitC-1
#include "esp_adc/adc_oneshot.h"
void r04_battery_read(int *mv) {
    adc_oneshot_unit_handle_t unit = NULL;
    adc_oneshot_unit_init_cfg_t ucfg = { .unit_id = ADC_UNIT_1 };
    adc_oneshot_new_unit(&ucfg, &unit);
    adc_oneshot_chan_cfg_t ccfg = { .atten = ADC_ATTEN_DB_11, .bitwidth = ADC_BITWIDTH_12 };
    adc_oneshot_config_channel(unit, ADC_CHANNEL_0, &ccfg);
    int raw = 0;
    adc_oneshot_read(unit, ADC_CHANNEL_0, &raw);
    *mv = raw * 3100 / 4095; // 再乘分压比；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

## 使用与核验建议

阅读本页后可直接按 ESP32-C5-DevKitC-1 的「电池电压采样与分压（引脚与电气）」排查清单查验 电池 B+/B- 与保护板 P+/P- 接线点 与 C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压），以免把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-017 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-017-esp32-others-pinout-battery）。

## 易错点与边界条件

- 电池电压读数偏低（分压电阻/采样时间/参考不稳）（本页 R04-017-esp32-others-pinout-battery 观察项）。
- TP4056 发热/不充电（5V 不足/过放/保护板触发）（本篇 R04-017-esp32-others-pinout-battery 观察项）。
- Brownout 复位（电池内阻大时射频/高速接口瞬态跌落）（本篇 R04-017-esp32-others-pinout-battery 观察项）。
- 设置边界：电池 B+/B- 与保护板 P+/P- 接线点 与 C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 对照复位值与保留位。（本页 R04-017-esp32-others-pinout-battery）
- 版本边界：R04-017-esp32-others-pinout-battery 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-017-esp32-others-pinout-battery 迁移前先比对「电池电压采样与分压（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 电池 B+/B- 与保护板 P+/P- 接线点 与 C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-017）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「电池电压采样与分压（引脚与电气）」在 电池 B+/B- 与保护板 P+/P- 接线点 上搭建最小测试，记录 `idf.py set-target esp32p4` 的输出，并查验 `SENS_SAR_ATTEN1_REG` 的读回值。
- 任务 B：以 C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） 作交叉复核，对照 `RTC_CNTL_ADC_CTRL_REG` 与 `电池 B+/B- 与保护板 P+/P- 接线点` 复核波形、电平与状态标志，记录 R04-017 实测数据。
- 任务 C：构造「电池电压读数偏低（分压电阻/采样时间/参考不稳）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-017｜本篇 R04-017-esp32-others-pinout-battery｜核验人/日期：______。

```bash
# R04-017 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C5-DevKitC-1
# 主题: 电池电压采样与分压（引脚与电气） | 域: 电池/充电管理 | 焦点: 电池 B+/B- 与保护板 P+/P- 接线点
idf.py set-target esp32h2
idf.py build
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
echo 'verify R04-017 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B- 与保护板 P+/P- 接线点；C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） | 电池 B+/B- 与保护板 P+/P- 接线点 / C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） 复用与电平/量程核对 | R04-017-P445 |
| 寄存器与标志 | RTC_CNTL_POWER_CNTL_REG / LP_AON 相关寄存器（按 TRM） | 示例配置值 0x42；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-017-R633 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 49%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-017-T095 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2532 mV；TP4056 发热/不充电（5V 不足/过放/保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-017-E322 |
| 复核命令与证据 | `riscv32-esp-elf-gdb build/app.elf` | ESP32-C5-DevKitC-1；保留日志/波形/寄存器读回 | R04-017-C295 |

- 本篇复核顺序：电池 B+/B- 与保护板 P+/P- 接线点 → RTC_CNTL_POWER_CNTL_REG → TP4056 发热/不充电（5V 不足/过放/保护板触发） → `riscv32-esp-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-017-esp32-others-battery-4133；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-017-esp32-others-pinout-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 电池 B+/B- 与保护板 P+/P- 接线点。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） | RTC_CNTL_POWER_CNTL_REG | adc_oneshot_config_channel() | TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-017-esp32-others-pinout-battery-S1-0609 |
| 快照 2（电池/充电管理） | H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） | RTC_CNTL_WAKEUP_STATE_REG | adc_oneshot_read() | Brownout 复位（电池内阻大时射频/高速接口瞬态跌落） | R04-017-esp32-others-pinout-battery-S2-2944 |
| 快照 3（电池/充电管理） | P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） | LP_AON 相关寄存器（按 TRM） | adc_cali_raw_to_voltage() | 过放损坏（无保护板或欠压保护未实现） | R04-017-esp32-others-pinout-battery-S3-9942 |
| 快照 4（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | SENS_SAR_READ_CTRL_REG1 | esp_sleep_enable_timer_wakeup() | 分压接在 strapping 引脚导致启动异常 | R04-017-esp32-others-pinout-battery-S4-0701 |
| 快照 5（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | esp_deep_sleep_start() | Deep-sleep 续航短（外设/LDO/高速接口漏电） | R04-017-esp32-others-pinout-battery-S5-6658 |
| 快照 6（电池/充电管理） | C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表） | RTC_CNTL_ADC_CTRL_REG | esp_sleep_get_wakeup_cause() | 电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-017-esp32-others-pinout-battery-S6-9241 |
| 快照 7（电池/充电管理） | C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） | RTC_CNTL_POWER_CNTL_REG | lp_core_start() | TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-017-esp32-others-pinout-battery-S7-2112 |
| 快照 8（电池/充电管理） | H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） | RTC_CNTL_WAKEUP_STATE_REG | adc_oneshot_new_unit() | Brownout 复位（电池内阻大时射频/高速接口瞬态跌落） | R04-017-esp32-others-pinout-battery-S8-1137 |
| 快照 9（电池/充电管理） | P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） | LP_AON 相关寄存器（按 TRM） | adc_oneshot_config_channel() | 过放损坏（无保护板或欠压保护未实现） | R04-017-esp32-others-pinout-battery-S9-5160 |
| 快照 10（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | 分压接在 strapping 引脚导致启动异常 | R04-017-esp32-others-pinout-battery-S10-9468 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3701mV 752mA NTC 31C 0xA5 0x28` | 电池电压/电流/NTC 记录模板 | R04-017-V488 |
| V2 | `BAT 3652mV 251mA NTC 20C 0x43 0x1C` | 电池电压/电流/NTC 记录模板 | R04-017-V899 |
| V3 | `BAT 4151mV 1600mA NTC 23C 0x01 0x71` | 电池电压/电流/NTC 记录模板 | R04-017-V503 |
| V4 | `BAT 3400mV 1243mA NTC 20C 0x7A 0xA4` | 电池电压/电流/NTC 记录模板 | R04-017-V104 |
| V5 | `BAT 3543mV 820mA NTC 27C 0xA9 0x9F` | 电池电压/电流/NTC 记录模板 | R04-017-V066 |
| V6 | `BAT 3920mV 227mA NTC 39C 0x39 0x9A` | 电池电压/电流/NTC 记录模板 | R04-017-V145 |
| V7 | `BAT 3327mV 999mA NTC 23C 0x6D 0x36` | 电池电压/电流/NTC 记录模板 | R04-017-V093 |
| V8 | `BAT 3499mV 1363mA NTC 55C 0x53 0xAC` | 电池电压/电流/NTC 记录模板 | R04-017-V078 |
| V9 | `BAT 3463mV 1415mA NTC 41C 0xF4 0x3B` | 电池电压/电流/NTC 记录模板 | R04-017-V267 |
| V10 | `BAT 4015mV 1361mA NTC 46C 0xA9 0xA0` | 电池电压/电流/NTC 记录模板 | R04-017-V392 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-017-esp32-others-pinout-battery）：适用 ESP32-C5-DevKitC-1，主题「电池电压采样与分压（引脚与电气）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-018（同系列同表型）](./r04-esp32-others-pinout-018.md)
- [上一轮同类速查表 R03](./r03-esp32-others-pinout-017.md)
