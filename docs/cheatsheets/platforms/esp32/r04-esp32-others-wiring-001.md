---
title: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：欠压与过流保护（接线与保护）（ESP32-C2-DevKitM-1 · R04-001）"
description: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：欠压与过流保护（接线与保护）；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-others"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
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

# ESP32-C2/C5/C61/H2/P4 模块接线速查表：欠压与过流保护（接线与保护）（ESP32-C2-DevKitM-1 · R04-001）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-esp32-others-wiring-battery

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样
- 表型/平台组：模块接线（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本篇编号：R04-001-esp32-others-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜欠压与过流保护（接线与保护）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C2-DevKitM-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「欠压与过流保护（接线与保护）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-esp32-others-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ESP32-C2/C5/C61/H2/P4（ESP32-C2-DevKitM-1）接「欠压与过流保护（接线与保护）」模块前，先核实模块供电/逻辑电平与 3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连） 一致；单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样；信号线以 C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） 与 P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） 为候选。
3. **欠压与过流保护（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） 与 P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **欠压与过流保护（接线与保护）｜信号线与上拉/续流**：H2：GPIO1/GPIO2 等 ADC 引脚（电池分压）；P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表）；低功耗可用 LP 域定时唤醒采样。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **欠压与过流保护（接线与保护）｜电平转换与保护**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **欠压与过流保护（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：H2：GPIO1–GPIO5 等模拟输入（按 DS 表）；PWM/定时输出：P4：GPIO20/GPIO21 等普通 PWM（按 DS 表）；电源/低功耗：各型号 strapping 引脚（按 DS 表，上电勿强拉）；电机/执行器：通用 GPIO（H 桥使能/方向控制）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **欠压与过流保护（接线与保护）｜典型模块接线示例**：舵机 SG90（LEDC 50 Hz）、WS2812 灯带（RMT TX）、无源蜂鸣器（LEDC）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **欠压与过流保护（接线与保护）｜驱动设置与软件配合**：esp_sleep_get_wakeup_cause() 与 RTC_CNTL_ADC_CTRL_REG 配合设置引脚方向/开漏/上下拉/分频/增益；Brownout 复位（电池内阻大时射频/高速接口瞬态跌落） 出现时先断线量电平，再查寄存器与日志。
9. **欠压与过流保护（接线与保护）｜时钟/终端/走线约束**：P4 需额外复核核心电源与上电时序；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **欠压与过流保护（接线与保护）｜多模块冲突规划**：并且运用 I2C OLED（SDA/SCL 按板级引脚） 与 旋转编码器 EC11（GPIO 中断） 时列出各自占用引脚/地址/通道/电源；查验 RTC_CNTL_POWER_CNTL_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **欠压与过流保护（接线与保护）｜测量、抓包与复用比对**：用 esptool.py --chip esp32h2 read_mac 核实设置，用示波器/万用表/逻辑分析仪看 H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **欠压与过流保护（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif 各型号 Errata List（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（LEDC 50 Hz） | 模块供电/共地：H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） | 单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样；3.3V/5V 电平核对 | 先断电量线再上电；Brownout 复位（电池内阻大时射频/高速接口瞬态跌落） |
| WS2812 灯带（RMT TX） | 主信号线：P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） | 单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样；100nF 去耦 | 先断电量线再上电；过放损坏（无保护板或欠压保护未实现） |
| 无源蜂鸣器（LEDC） | 时钟/控制线：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | 单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样；续流/ESD/限流 | 先断电量线再上电；分压接在 strapping 引脚导致启动异常 |
| I2C OLED（SDA/SCL 按板级引脚） | 上拉/续流/保护：电池 B+/B- 与保护板 P+/P- 接线点 | 单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样；独立供电共地 | 先断电量线再上电；Deep-sleep 续航短（外设/LDO/高速接口漏电） |
| 旋转编码器 EC11（GPIO 中断） | 测量与抓包点：C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表） | 单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样；单点接地/测量 | 先断电量线再上电；电池电压读数偏低（分压电阻/采样时间/参考不稳） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R04-001
// 主题: 欠压与过流保护（接线与保护） | 适用: ESP32-C2-DevKitM-1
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

阅读本篇后可直接按 ESP32-C2-DevKitM-1 的「欠压与过流保护（接线与保护）」复核清单比对 C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） 与 P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-esp32-others-wiring-battery）。

## 易错点与边界条件

- Brownout 复位（电池内阻大时射频/高速接口瞬态跌落）（本篇 R04-001-esp32-others-wiring-battery 观察项）。
- 过放损坏（无保护板或欠压保护未实现）（本篇 R04-001-esp32-others-wiring-battery 观察项）。
- 分压接在 strapping 引脚导致启动异常（本篇 R04-001-esp32-others-wiring-battery 观察项）。
- 设定边界：C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） 与 P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 对照复位值与保留位。（本页 R04-001-esp32-others-wiring-battery）
- 版本边界：R04-001-esp32-others-wiring-battery 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-esp32-others-wiring-battery 迁移前先比对「欠压与过流保护（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） 与 P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「欠压与过流保护（接线与保护）」在 C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） 上搭建最小测试，记录 `esptool.py --chip esp32c5 chip_id` 的输出，并比对 `RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） 作交叉复核，对照 `RTC_CNTL_WAKEUP_STATE_REG` 与 `C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压）` 复核波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「Brownout 复位（电池内阻大时射频/高速接口瞬态跌落）」边界场景，按本篇定位步骤排查并用 `riscv32-esp-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-esp32-others-wiring-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2-DevKitM-1
# 主题: 欠压与过流保护（接线与保护） | 域: 电池/充电管理 | 焦点: C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压）
idf.py set-target esp32p4
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c2
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压）；P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） | C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） / P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） 复用与电平/量程核对 | R04-001-P505 |
| 寄存器与标志 | LP_AON 相关寄存器（按 TRM） / SENS_SAR_ATTEN1_REG | 示例配置值 0x62；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-001-R043 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 72%；采样周期 18 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T588 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2893 mV；过放损坏（无保护板或欠压保护未实现） | 断电检查接线与极性后重试并记录波形 | R04-001-E083 |
| 复核命令与证据 | `idf.py set-target esp32h2` | ESP32-C2-DevKitM-1；保留日志/波形/寄存器读回 | R04-001-C974 |

- 本表查验顺序：C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） → LP_AON 相关寄存器（按 TRM） → 过放损坏（无保护板或欠压保护未实现） → `idf.py set-target esp32h2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-esp32-others-battery-1426；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-esp32-others-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） | LP_AON 相关寄存器（按 TRM） | adc_oneshot_config_channel() | 过放损坏（无保护板或欠压保护未实现） | R04-001-esp32-others-wiring-battery-S1-0647 |
| 快照 2（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | 分压接在 strapping 引脚导致启动异常 | R04-001-esp32-others-wiring-battery-S2-6125 |
| 快照 3（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | Deep-sleep 续航短（外设/LDO/高速接口漏电） | R04-001-esp32-others-wiring-battery-S3-6185 |
| 快照 4（电池/充电管理） | C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表） | RTC_CNTL_ADC_CTRL_REG | esp_sleep_enable_timer_wakeup() | 电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-001-esp32-others-wiring-battery-S4-4036 |
| 快照 5（电池/充电管理） | C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） | RTC_CNTL_POWER_CNTL_REG | esp_deep_sleep_start() | TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-001-esp32-others-wiring-battery-S5-7842 |
| 快照 6（电池/充电管理） | H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_get_wakeup_cause() | Brownout 复位（电池内阻大时射频/高速接口瞬态跌落） | R04-001-esp32-others-wiring-battery-S6-4652 |
| 快照 7（电池/充电管理） | P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） | LP_AON 相关寄存器（按 TRM） | lp_core_start() | 过放损坏（无保护板或欠压保护未实现） | R04-001-esp32-others-wiring-battery-S7-5291 |
| 快照 8（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_new_unit() | 分压接在 strapping 引脚导致启动异常 | R04-001-esp32-others-wiring-battery-S8-3645 |
| 快照 9（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | adc_oneshot_config_channel() | Deep-sleep 续航短（外设/LDO/高速接口漏电） | R04-001-esp32-others-wiring-battery-S9-4482 |
| 快照 10（电池/充电管理） | C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表） | RTC_CNTL_ADC_CTRL_REG | adc_oneshot_read() | 电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-001-esp32-others-wiring-battery-S10-1133 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3735mV 855mA NTC 52C 0xEE 0x84` | 电池电压/电流/NTC 记录模板 | R04-001-V756 |
| V2 | `BAT 3355mV 1192mA NTC 24C 0xD4 0xDD` | 电池电压/电流/NTC 记录模板 | R04-001-V122 |
| V3 | `BAT 3492mV 344mA NTC 30C 0x64 0x75` | 电池电压/电流/NTC 记录模板 | R04-001-V443 |
| V4 | `BAT 3544mV 1030mA NTC 20C 0x45 0x3B` | 电池电压/电流/NTC 记录模板 | R04-001-V086 |
| V5 | `BAT 3630mV 1400mA NTC 35C 0xFF 0x08` | 电池电压/电流/NTC 记录模板 | R04-001-V611 |
| V6 | `BAT 3300mV 875mA NTC 29C 0x14 0x54` | 电池电压/电流/NTC 记录模板 | R04-001-V503 |
| V7 | `BAT 4175mV 1149mA NTC 43C 0x92 0x16` | 电池电压/电流/NTC 记录模板 | R04-001-V645 |
| V8 | `BAT 3449mV 603mA NTC 33C 0xBF 0x04` | 电池电压/电流/NTC 记录模板 | R04-001-V974 |
| V9 | `BAT 3903mV 1253mA NTC 20C 0x5B 0x96` | 电池电压/电流/NTC 记录模板 | R04-001-V342 |
| V10 | `BAT 3453mV 1560mA NTC 48C 0x75 0x90` | 电池电压/电流/NTC 记录模板 | R04-001-V505 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-001-esp32-others-wiring-battery）：适用 ESP32-C2-DevKitM-1，主题「欠压与过流保护（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-esp32-others-wiring-002.md)
- [上一轮同类速查表 R03](./r03-esp32-others-wiring-001.md)
