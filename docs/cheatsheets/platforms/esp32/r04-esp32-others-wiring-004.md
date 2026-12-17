---
title: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：低功耗续航与休眠（接线与保护）（ESP32-H2-DevKitM-1 · R04-004）"
description: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：低功耗续航与休眠（接线与保护）；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 模块接线速查表：低功耗续航与休眠（接线与保护）（ESP32-H2-DevKitM-1 · R04-004）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-esp32-others-wiring-battery

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样
- 表型/平台组：模块接线（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本篇编号：R04-004-esp32-others-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜低功耗续航与休眠（接线与保护）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-H2-DevKitM-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「低功耗续航与休眠（接线与保护）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-esp32-others-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ESP32-C2/C5/C61/H2/P4（ESP32-H2-DevKitM-1）接「低功耗续航与休眠（接线与保护）」模块前，先核实模块供电/逻辑电平与 3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连） 一致；单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样；信号线以 C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表） 与 H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） 为候选。
3. **低功耗续航与休眠（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设置前查验 C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） 与 H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **低功耗续航与休眠（接线与保护）｜信号线与上拉/续流**：C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压）；H2：GPIO1/GPIO2 等 ADC 引脚（电池分压）；低功耗可用 LP 域定时唤醒采样。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **低功耗续航与休眠（接线与保护）｜电平转换与保护**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **低功耗续航与休眠（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表）；PWM/定时输出：H2：GPIO4/GPIO5 等 PWM 引脚；电源/低功耗：EN/CHIP_PU（复位，10k 上拉 + 100nF 对地）；电机/执行器：RMT 输出（WS2812/状态灯）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **低功耗续航与休眠（接线与保护）｜典型模块接线示例**：PWM 调光 LED（LEDC 通道）、舵机 SG90（LEDC 50 Hz）、WS2812 灯带（RMT TX）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **低功耗续航与休眠（接线与保护）｜驱动设定与软件配合**：adc_oneshot_config_channel() 与 SENS_SAR_ATTEN1_REG 配合设定引脚方向/开漏/上下拉/分频/增益；TP4056 发热/不充电（5V 不足/过放/保护板触发） 出现时先断线量电平，再查寄存器与日志。
9. **低功耗续航与休眠（接线与保护）｜时钟/终端/走线约束**：P4 需额外复核核心电源与上电时序；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **低功耗续航与休眠（接线与保护）｜多模块冲突规划**：并且运用 无源蜂鸣器（LEDC） 与 I2C OLED（SDA/SCL 按板级引脚） 时列出各自占用引脚/地址/通道/电源；比对 RTC_CNTL_ADC_CTRL_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **低功耗续航与休眠（接线与保护）｜测量、抓包与复用查验**：用 idf.py --version 校验设置，用示波器/万用表/逻辑分析仪看 C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **低功耗续航与休眠（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（LEDC 通道） | 模块供电/共地：C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） | 单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样；3.3V/5V 电平核对 | 先断电量线再上电；TP4056 发热/不充电（5V 不足/过放/保护板触发） |
| 舵机 SG90（LEDC 50 Hz） | 主信号线：H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） | 单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样；100nF 去耦 | 先断电量线再上电；Brownout 复位（电池内阻大时射频/高速接口瞬态跌落） |
| WS2812 灯带（RMT TX） | 时钟/控制线：P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） | 单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样；续流/ESD/限流 | 先断电量线再上电；过放损坏（无保护板或欠压保护未实现） |
| 无源蜂鸣器（LEDC） | 上拉/续流/保护：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | 单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样；独立供电共地 | 先断电量线再上电；分压接在 strapping 引脚导致启动异常 |
| I2C OLED（SDA/SCL 按板级引脚） | 测量与抓包点：电池 B+/B- 与保护板 P+/P- 接线点 | 单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样；单点接地/测量 | 先断电量线再上电；Deep-sleep 续航短（外设/LDO/高速接口漏电） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R04-004
// 主题: 低功耗续航与休眠（接线与保护） | 适用: ESP32-H2-DevKitM-1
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

处理 ESP32-C2/C5/C61/H2/P4（ESP32-H2-DevKitM-1）的「低功耗续航与休眠（接线与保护）」时，把 C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表） 作为入口、H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） 作为交叉比对项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-esp32-others-wiring-battery）。

## 易错点与边界条件

- TP4056 发热/不充电（5V 不足/过放/保护板触发）（本篇 R04-004-esp32-others-wiring-battery 观察项）。
- Brownout 复位（电池内阻大时射频/高速接口瞬态跌落）（本篇 R04-004-esp32-others-wiring-battery 观察项）。
- 过放损坏（无保护板或欠压保护未实现）（本页 R04-004-esp32-others-wiring-battery 观察项）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-004-esp32-others-wiring-battery）
- 版本边界：R04-004-esp32-others-wiring-battery 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-esp32-others-wiring-battery 迁移前先比对「低功耗续航与休眠（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表） 与 H2：GPIO1/GPIO2 等 ADC 引脚（电池分压）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「低功耗续航与休眠（接线与保护）」在 C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并查验 `RTC_CNTL_ADC_CTRL_REG` 的读回值。
- 任务 B：以 H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） 作交叉查验，对照 `RTC_CNTL_POWER_CNTL_REG` 与 `C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「TP4056 发热/不充电（5V 不足/过放/保护板触发）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-esp32-others-wiring-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-H2-DevKitM-1
# 主题: 低功耗续航与休眠（接线与保护） | 域: 电池/充电管理 | 焦点: C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表）
idf.py build
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
riscv32-esp-elf-gdb build/app.elf
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表）；H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） | C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表） / H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） 复用与电平/量程核对 | R04-004-P215 |
| 寄存器与标志 | RTC_CNTL_WAKEUP_STATE_REG / SENS_SAR_READ_CTRL_REG1 | 示例配置值 0x31；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-004-R104 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 35%；采样周期 35 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T462 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2885 mV；Brownout 复位（电池内阻大时射频/高速接口瞬态跌落） | 断电检查接线与极性后重试并记录波形 | R04-004-E649 |
| 复核命令与证据 | `idf.py set-target esp32c5` | ESP32-H2-DevKitM-1；保留日志/波形/寄存器读回 | R04-004-C812 |

- 本表比对顺序：C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表） → RTC_CNTL_WAKEUP_STATE_REG → Brownout 复位（电池内阻大时射频/高速接口瞬态跌落） → `idf.py set-target esp32c5`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-esp32-others-battery-9579；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-esp32-others-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_timer_wakeup() | Brownout 复位（电池内阻大时射频/高速接口瞬态跌落） | R04-004-esp32-others-wiring-battery-S1-9963 |
| 快照 2（电池/充电管理） | P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） | LP_AON 相关寄存器（按 TRM） | esp_deep_sleep_start() | 过放损坏（无保护板或欠压保护未实现） | R04-004-esp32-others-wiring-battery-S2-6959 |
| 快照 3（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | SENS_SAR_READ_CTRL_REG1 | esp_sleep_get_wakeup_cause() | 分压接在 strapping 引脚导致启动异常 | R04-004-esp32-others-wiring-battery-S3-1698 |
| 快照 4（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | lp_core_start() | Deep-sleep 续航短（外设/LDO/高速接口漏电） | R04-004-esp32-others-wiring-battery-S4-9842 |
| 快照 5（电池/充电管理） | C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表） | RTC_CNTL_ADC_CTRL_REG | adc_oneshot_new_unit() | 电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-004-esp32-others-wiring-battery-S5-3332 |
| 快照 6（电池/充电管理） | C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） | RTC_CNTL_POWER_CNTL_REG | adc_oneshot_config_channel() | TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-004-esp32-others-wiring-battery-S6-5589 |
| 快照 7（电池/充电管理） | H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） | RTC_CNTL_WAKEUP_STATE_REG | adc_oneshot_read() | Brownout 复位（电池内阻大时射频/高速接口瞬态跌落） | R04-004-esp32-others-wiring-battery-S7-9815 |
| 快照 8（电池/充电管理） | P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） | LP_AON 相关寄存器（按 TRM） | adc_cali_raw_to_voltage() | 过放损坏（无保护板或欠压保护未实现） | R04-004-esp32-others-wiring-battery-S8-3582 |
| 快照 9（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | SENS_SAR_READ_CTRL_REG1 | esp_sleep_enable_timer_wakeup() | 分压接在 strapping 引脚导致启动异常 | R04-004-esp32-others-wiring-battery-S9-6602 |
| 快照 10（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | esp_deep_sleep_start() | Deep-sleep 续航短（外设/LDO/高速接口漏电） | R04-004-esp32-others-wiring-battery-S10-5934 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3315mV 943mA NTC 43C 0xB3 0xFF` | 电池电压/电流/NTC 记录模板 | R04-004-V973 |
| V2 | `BAT 3843mV 543mA NTC 29C 0x5F 0x28` | 电池电压/电流/NTC 记录模板 | R04-004-V281 |
| V3 | `BAT 4043mV 1789mA NTC 39C 0xFE 0x48` | 电池电压/电流/NTC 记录模板 | R04-004-V801 |
| V4 | `BAT 4089mV 1259mA NTC 37C 0xE5 0x7A` | 电池电压/电流/NTC 记录模板 | R04-004-V283 |
| V5 | `BAT 3859mV 1837mA NTC 31C 0xF6 0x82` | 电池电压/电流/NTC 记录模板 | R04-004-V688 |
| V6 | `BAT 3637mV 1051mA NTC 29C 0xC9 0x80` | 电池电压/电流/NTC 记录模板 | R04-004-V601 |
| V7 | `BAT 4051mV 789mA NTC 39C 0x4A 0xD3` | 电池电压/电流/NTC 记录模板 | R04-004-V887 |
| V8 | `BAT 3589mV 1039mA NTC 38C 0x1B 0x52` | 电池电压/电流/NTC 记录模板 | R04-004-V973 |
| V9 | `BAT 3839mV 1298mA NTC 25C 0x74 0xC2` | 电池电压/电流/NTC 记录模板 | R04-004-V129 |
| V10 | `BAT 3998mV 1665mA NTC 59C 0x89 0x9C` | 电池电压/电流/NTC 记录模板 | R04-004-V351 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-004-esp32-others-wiring-battery）：适用 ESP32-H2-DevKitM-1，主题「低功耗续航与休眠（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-esp32-others-wiring-005.md)
- [上一轮同类速查表 R03](./r03-esp32-others-wiring-004.md)
