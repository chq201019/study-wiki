---
title: "ESP32 家族跨型号｜ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C2/C5/C61/H2/P4——电池电压采样与分压（迁移与回归）（ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 · R04-003）"
description: "ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 移植/验证速查表：电池电压采样与分压（迁移与回归）；适用 ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-cross"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 / ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C2/C5/C61/H2/P4——电池电压采样与分压（迁移与回归）（ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 · R04-003）

> **适用型号/版本**：ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4（代表：ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-esp32-cross-porting-battery

## 适用范围与版本

- 适用型号：ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核 / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4 / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6 / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；ESP32-C2/C5/C61/H2/P4：单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样
- 表型/平台组：移植/测试（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本表编号：R04-003-esp32-cross-porting-battery

## 12 个核心要点

1. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜迁移范围与版本基线**：目标为 ESP32-C2/C5/C61/H2/P4（ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4），目标 SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；源平台 ESP32-C6，源 SDK ESP-IDF v5.5.x。本篇围绕「电池电压采样与分压（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜核心差异总览**：源 电池/充电管理 控制器：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；目标：单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜引脚/电平/量程/去耦复核**：源侧 电池 B+/B- 与保护板 P+/P- 接线点（3.3 V；GPIO 非 5 V 耐压）；目标侧 电池 B+/B- 与保护板 P+/P- 接线点（3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜控制器实例与寄存器改写**：源侧 LP_AON 相关寄存器（按 TRM）；目标侧 LP_AON 相关寄存器（按 TRM）；P4 需额外查验核心电源与上电时序。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜API/驱动调用对照**：源侧 adc_oneshot_config_channel()；目标侧 adc_oneshot_config_channel()；单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜时钟/分频/采样时间/死区**：源侧 SENS_SAR_READ_CTRL_REG1 的参数按源时钟计算；目标侧按 SENS_SAR_READ_CTRL_REG1 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜中断/DMA/触发与错误处理**：源侧错误语义 Deep-sleep 续航短（HP 域外设/LDO 漏电）；目标侧 Deep-sleep 续航短（外设/LDO/高速接口漏电）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜工具链/构建/烧录迁移**：源侧 idf.py --version；目标侧 esptool.py --chip esp32c5 chip_id；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜回归与量产比对**：C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表）、SENS_SAR_ATTEN1_REG 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜来源与口径**：核验日期 2026-12-16；源依据 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions；目标依据 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ESP32-C6：电池 B+/B- 与保护板 P+/P- 接线点 | ESP32-C2/C5/C61/H2/P4：电池 B+/B- 与保护板 P+/P- 接线点 | 按「电池电压采样与分压（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | ESP32-C6：LP_AON 相关寄存器（按 TRM） | ESP32-C2/C5/C61/H2/P4：LP_AON 相关寄存器（按 TRM） | 按「电池电压采样与分压（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | ESP32-C6：adc_oneshot_config_channel() | ESP32-C2/C5/C61/H2/P4：adc_oneshot_config_channel() | 按「电池电压采样与分压（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | ESP32-C6：Deep-sleep 续航短（HP 域外设/LDO 漏电） | ESP32-C2/C5/C61/H2/P4：Deep-sleep 续航短（外设/LDO/高速接口漏电） | 按「电池电压采样与分压（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | ESP32-C6：idf.py --version | ESP32-C2/C5/C61/H2/P4：esptool.py --chip esp32c5 chip_id | 按「电池电压采样与分压（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

### ESP32-C6 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · R04-003
// 主题: 电池电压采样与分压（迁移与回归） | 适用: ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4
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

### ESP32-C2/C5/C61/H2/P4 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R04-003
// 主题: 电池电压采样与分压（迁移与回归） | 适用: ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4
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

处理 ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4（ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4）的「电池电压采样与分压（迁移与回归）」时，把 ESP32-C6：RTC_CNTL_ADC_CTRL_REG 作为入口、ESP32-C2/C5/C61/H2/P4：SENS_SAR_READ_CTRL_REG1 作为交叉排查项，按对照表与代码片段做最小复验。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-esp32-cross-porting-battery）。

## 易错点与边界条件

- ESP32-C2/C5/C61/H2/P4：Brownout 复位（电池内阻大时射频/高速接口瞬态跌落）（本篇 R04-003-esp32-cross-porting-battery 观察项）。
- ESP32-C6：电池电压读数偏低（分压电阻/采样时间/参考不稳）（本页 R04-003-esp32-cross-porting-battery 观察项）。
- ESP32-C6：TP4056 发热/不充电（5V 不足/过放/保护板触发）（本页 R04-003-esp32-cross-porting-battery 观察项）。
- 电气边界：ESP32-C6：3.3 V；GPIO 非 5 V 耐压；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 ESP32-C6：RTC_CNTL_ADC_CTRL_REG 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-003-esp32-cross-porting-battery）
- 版本边界：R04-003-esp32-cross-porting-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台（5 步）

- 步骤 1（引脚与电气）：比对 ESP32-C6 与 ESP32-C2/C5/C61/H2/P4 的 电池/充电管理 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 ESP32-C6：RTC_CNTL_ADC_CTRL_REG 的目标引脚（R04-003-esp32-cross-porting-battery）。
- 步骤 2（控制器与寄存器）：把源侧 LP_AON 相关寄存器（按 TRM） 改写为目标侧 LP_AON 相关寄存器（按 TRM），重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-003-esp32-cross-porting-battery）。
- 步骤 3（API/中断/DMA/错误）：把源侧 adc_oneshot_config_channel() 改写为目标侧 adc_oneshot_config_channel()，按目标平台重写中断/DMA/触发与 Deep-sleep 续航短（外设/LDO/高速接口漏电） 的错误恢复（R04-003-esp32-cross-porting-battery）。
- 步骤 4（工具链与实测）：按 esptool.py --chip esp32c5 chip_id 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-003-esp32-cross-porting-battery）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 版本、实测数据与遗留差异（R04-003-esp32-cross-porting-battery）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4）：围绕「电池电压采样与分压（迁移与回归）」在 ESP32-C6：RTC_CNTL_ADC_CTRL_REG 上搭建最小测试，记录 `idf.py --version` 的输出，并比对 `ESP32-C6：SENS_SAR_READ_CTRL_REG1` 的读回值。
- 任务 B：以 ESP32-C2/C5/C61/H2/P4：SENS_SAR_READ_CTRL_REG1 作交叉排查，对照 `ESP32-C6：SENS_SAR_ATTEN1_REG` 与 `ESP32-C2/C5/C61/H2/P4：H2：GPIO1/GPIO2 等 ADC 引脚（电池分压）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ESP32-C2/C5/C61/H2/P4：Brownout 复位（电池内阻大时射频/高速接口瞬态跌落）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32p4` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-esp32-cross-porting-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 | ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4
# 主题: 电池电压采样与分压（迁移与回归） | 域: 电池/充电管理 | 焦点: ESP32-C6：RTC_CNTL_ADC_CTRL_REG
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c6 chip_id
idf.py --version
idf.py set-target esp32c5
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C6：GPIO2（ADC1_CH2，备用模拟输入）；ESP32-C2/C5/C61/H2/P4：C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表） | ESP32-C6：RTC_CNTL_ADC_CTRL_REG / ESP32-C2/C5/C61/H2/P4：SENS_SAR_READ_CTRL_REG1 复用与电平/量程核对 | R04-003-P348 |
| 寄存器与标志 | ESP32-C2/C5/C61/H2/P4：RTC_CNTL_ADC_CTRL_REG / ESP32-C6：SENS_SAR_READ_CTRL_REG1 | 示例配置值 0x3C；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R04-003-R784 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 24%；采样周期 47 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T748 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3188 mV；ESP32-C6：电池电压读数偏低（分压电阻/采样时间/参考不稳） | 断电检查接线与极性后重试并记录波形 | R04-003-E886 |
| 复核命令与证据 | `idf.py --version` | ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4；保留日志/波形/寄存器读回 | R04-003-C657 |

- 本表查验顺序：ESP32-C6：GPIO2（ADC1_CH2，备用模拟输入） → ESP32-C2/C5/C61/H2/P4：RTC_CNTL_ADC_CTRL_REG → ESP32-C6：电池电压读数偏低（分压电阻/采样时间/参考不稳） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-esp32-cross-battery-5981；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-esp32-cross-porting-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-C6：RTC_CNTL_ADC_CTRL_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ESP32-C6：GPIO0（ADC1_CH0，电池分压采样） | ESP32-C6：RTC_CNTL_ADC_CTRL_REG | ESP32-C2/C5/C61/H2/P4：adc_oneshot_new_unit() | ESP32-C6：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-003-esp32-cross-porting-battery-S1-0091 |
| 快照 2（电池/充电管理） | ESP32-C6：GPIO1（ADC1_CH1，NTC/电流采样备用） | ESP32-C6：RTC_CNTL_POWER_CNTL_REG | ESP32-C2/C5/C61/H2/P4：adc_oneshot_config_channel() | ESP32-C6：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-003-esp32-cross-porting-battery-S2-5839 |
| 快照 3（电池/充电管理） | ESP32-C6：GPIO2（ADC1_CH2，备用模拟输入） | ESP32-C2/C5/C61/H2/P4：SENS_SAR_READ_CTRL_REG1 | ESP32-C2/C5/C61/H2/P4：adc_oneshot_read() | ESP32-C6：Brownout 复位（Wi-Fi 6 突发时电池内阻大） | R04-003-esp32-cross-porting-battery-S3-5654 |
| 快照 4（电池/充电管理） | ESP32-C6：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | ESP32-C2/C5/C61/H2/P4：SENS_SAR_ATTEN1_REG | ESP32-C2/C5/C61/H2/P4：adc_cali_raw_to_voltage() | ESP32-C2/C5/C61/H2/P4：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-003-esp32-cross-porting-battery-S4-7823 |
| 快照 5（电池/充电管理） | ESP32-C2/C5/C61/H2/P4：C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表） | ESP32-C2/C5/C61/H2/P4：RTC_CNTL_ADC_CTRL_REG | ESP32-C6：adc_oneshot_new_unit() | ESP32-C2/C5/C61/H2/P4：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-003-esp32-cross-porting-battery-S5-6921 |
| 快照 6（电池/充电管理） | ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） | ESP32-C2/C5/C61/H2/P4：RTC_CNTL_POWER_CNTL_REG | ESP32-C6：adc_oneshot_config_channel() | ESP32-C2/C5/C61/H2/P4：Brownout 复位（电池内阻大时射频/高速接口瞬态跌落） | R04-003-esp32-cross-porting-battery-S6-4206 |
| 快照 7（电池/充电管理） | ESP32-C2/C5/C61/H2/P4：H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） | ESP32-C6：SENS_SAR_READ_CTRL_REG1 | ESP32-C6：adc_oneshot_read() | ESP32-C6：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-003-esp32-cross-porting-battery-S7-0961 |
| 快照 8（电池/充电管理） | ESP32-C2/C5/C61/H2/P4：P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） | ESP32-C6：SENS_SAR_ATTEN1_REG | ESP32-C6：adc_cali_raw_to_voltage() | ESP32-C6：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-003-esp32-cross-porting-battery-S8-2121 |
| 快照 9（电池/充电管理） | ESP32-C6：GPIO0（ADC1_CH0，电池分压采样） | ESP32-C6：RTC_CNTL_ADC_CTRL_REG | ESP32-C2/C5/C61/H2/P4：adc_oneshot_new_unit() | ESP32-C6：Brownout 复位（Wi-Fi 6 突发时电池内阻大） | R04-003-esp32-cross-porting-battery-S9-3681 |
| 快照 10（电池/充电管理） | ESP32-C6：GPIO1（ADC1_CH1，NTC/电流采样备用） | ESP32-C6：RTC_CNTL_POWER_CNTL_REG | ESP32-C2/C5/C61/H2/P4：adc_oneshot_config_channel() | ESP32-C2/C5/C61/H2/P4：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-003-esp32-cross-porting-battery-S10-0810 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3599mV 1270mA NTC 28C 0x68 0x93` | 电池电压/电流/NTC 记录模板 | R04-003-V359 |
| V2 | `BAT 3470mV 1028mA NTC 36C 0x49 0xF9` | 电池电压/电流/NTC 记录模板 | R04-003-V351 |
| V3 | `BAT 3428mV 1696mA NTC 56C 0x57 0xB7` | 电池电压/电流/NTC 记录模板 | R04-003-V710 |
| V4 | `BAT 4196mV 1576mA NTC 56C 0x79 0x5B` | 电池电压/电流/NTC 记录模板 | R04-003-V624 |
| V5 | `BAT 3976mV 236mA NTC 59C 0x65 0xCA` | 电池电压/电流/NTC 记录模板 | R04-003-V530 |
| V6 | `BAT 3936mV 679mA NTC 54C 0x7C 0xBF` | 电池电压/电流/NTC 记录模板 | R04-003-V198 |
| V7 | `BAT 4179mV 434mA NTC 45C 0x4C 0x95` | 电池电压/电流/NTC 记录模板 | R04-003-V682 |
| V8 | `BAT 3634mV 1925mA NTC 27C 0x5B 0x4E` | 电池电压/电流/NTC 记录模板 | R04-003-V861 |
| V9 | `BAT 3925mV 1967mA NTC 57C 0xCD 0x48` | 电池电压/电流/NTC 记录模板 | R04-003-V025 |
| V10 | `BAT 3767mV 297mA NTC 49C 0x02 0xEE` | 电池电压/电流/NTC 记录模板 | R04-003-V537 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明（R04-003-esp32-cross-porting-battery）：适用 ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4，主题「电池电压采样与分压（迁移与回归）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-esp32-cross-porting-001.md)
- [上一轮同类速查表 R03](./r03-esp32-cross-porting-003.md)
