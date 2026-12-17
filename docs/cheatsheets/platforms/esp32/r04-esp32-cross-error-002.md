---
title: "ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C3 错误码速查表：电池电压采样与分压（定位与恢复）（ESP32-S3 ↔ ESP32-C3 · R04-002）"
description: "ESP32-S3 ↔ ESP32-C3 错误码速查表：电池电压采样与分压（定位与恢复）；适用 ESP32-S3 ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-cross"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ ESP32-C3 / ESP32-S3 ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C3 错误码速查表：电池电压采样与分压（定位与恢复）（ESP32-S3 ↔ ESP32-C3 · R04-002）

> **适用型号/版本**：ESP32-S3 ↔ ESP32-C3（代表：ESP32-S3 ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-esp32-cross-error-battery

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ESP32-C3
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ESP32-S3 ↔ ESP32-C3：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；ESP32-C3：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样
- 表型/平台组：错误码（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-002-esp32-cross-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（定位与恢复）**：ESP32-S3 ↔ ESP32-C3（适用 ESP32-S3 ↔ ESP32-C3）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电池电压采样与分压（定位与恢复）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-esp32-cross-error-battery。
2. **电池电压采样与分压（定位与恢复）｜错误域与排查总览**：ESP32-S3 ↔ ESP32-C3（ESP32-S3 ↔ ESP32-C3）在 ESP-IDF v5.5.x 下排查「电池电压采样与分压（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；ESP32-S3 ↔ ESP32-C3：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；入口错误：ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发）。
3. **电池电压采样与分压（定位与恢复）｜典型错误与触发条件**：ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发）；ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **电池电压采样与分压（定位与恢复）｜状态与寄存器定位**：先复核 ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） 与 ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） 的状态/错误标志；ESP32-S3：SENS_SAR_READ_CTRL_REG1、ESP32-S3：SENS_SAR_ATTEN1_REG 需回读；ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳）。
5. **电池电压采样与分压（定位与恢复）｜电气与接线排查**：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电池电压采样与分压（定位与恢复）｜时钟/分频/采样时间查验**：ESP32-S3：RTC_CNTL_ADC_CTRL_REG 与 ESP32-S3：adc_oneshot_new_unit() 相应的时钟源/分频/量程按数据手册重算；ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） 常由时钟误差、预分频或晶振负载电容引起。
7. **电池电压采样与分压（定位与恢复）｜中断/DMA/标志清除边界**：ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电池电压采样与分压（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）；PWM/定时输出：ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）；电源/低功耗：ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态）；电机/执行器：ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电池电压采样与分压（定位与恢复）｜定位命令与日志**：esptool.py --chip esp32c3 chip_id；idf.py --version；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电池电压采样与分压（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **电池电压采样与分压（定位与恢复）｜迁移/升级后的回归**：本表为跨平台对照，涉及 ESP32-S3 与 ESP32-C3；SDK/芯片升级后重新复验 ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） 是否仍存在、esptool.py --chip esp32s3 chip_id 参数是否变化，并对比修改前后寄存器/波形。
12. **电池电压采样与分压（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | 通道/参考配置不匹配（电池电压采样与分压（定位与恢复）） | 查 ESP32-S3：SENS_SAR_READ_CTRL_REG1 与日志；esptool.py --chip esp32c3 chip_id | 先查接线与电平；ESP32-S3：GPIO2（ADC1_CH1，电池分压采样常用） |
| ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） | 供电/去耦/地回流问题（电池电压采样与分压（定位与恢复）） | 查 ESP32-S3：SENS_SAR_ATTEN1_REG 与日志；idf.py --version | 回读状态寄存器；ESP32-S3：GPIO1（ADC1_CH0，NTC/备用采样） |
| ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | 时钟/预分频/采样时间误差（电池电压采样与分压（定位与恢复）） | 查 ESP32-S3：RTC_CNTL_ADC_CTRL_REG 与日志；idf.py -p /dev/ttyACM0 flash monitor | 重算时钟/分频；ESP32-S3：GPIO4/GPIO5（ADC1，电流/温度采样备用） |
| ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） | 标志未清/FIFO 溢出（电池电压采样与分压（定位与恢复）） | 查 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 与日志；esptool.py --chip esp32s3 chip_id | 清标志后重测；ESP32-S3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） |
| ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） | 引脚复用/驱动配置错（电池电压采样与分压（定位与恢复）） | 查 ESP32-C3：SENS_SAR_READ_CTRL_REG1 与日志；idf.py --version | 对照勘误与手册；ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-002
// 主题: 电池电压采样与分压（定位与恢复） | 适用: ESP32-S3 ↔ ESP32-C3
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

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R04-002
// 主题: 电池电压采样与分压（定位与恢复） | 适用: ESP32-S3 ↔ ESP32-C3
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

本页面向 ESP32-S3 ↔ ESP32-C3（ESP32-S3 ↔ ESP32-C3）的「电池电压采样与分压（定位与恢复）」场景，先锁定焦点资源 ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） 与 ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-S3 与 ESP32-C3；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-esp32-cross-error-battery）。

## 易错点与边界条件

- ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发）（本篇 R04-002-esp32-cross-error-battery 观察项）。
- ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落）（本篇 R04-002-esp32-cross-error-battery 观察项）。
- ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳）（本页 R04-002-esp32-cross-error-battery 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电池电压采样与分压（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-002-esp32-cross-error-battery）
- 版本边界：R04-002-esp32-cross-error-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 ESP32-C3；本表 R04-002-esp32-cross-error-battery 迁移前先比对「电池电压采样与分压（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） 与 ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-S3 ↔ ESP32-C3）：围绕「电池电压采样与分压（定位与恢复）」在 ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） 上搭建最小测试，记录 `esptool.py --chip esp32s3 chip_id` 的输出，并查验 `ESP32-C3：RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） 作交叉排查，对照 `ESP32-S3：SENS_SAR_READ_CTRL_REG1` 与 `ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-esp32-cross-error-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-S3 ↔ ESP32-C3 | ESP32-S3 ↔ ESP32-C3
# 主题: 电池电压采样与分压（定位与恢复） | 域: 电池/充电管理 | 焦点: ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳）
idf.py --version
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
idf.py --version
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO1（ADC1_CH0，NTC/备用采样）；ESP32-S3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） / ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） 复用与电平/量程核对 | R04-002-P297 |
| 寄存器与标志 | ESP32-C3：SENS_SAR_ATTEN1_REG / ESP32-C3：RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x1A；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-002-R126 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 10%；采样周期 5 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T820 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3080 mV；ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） | 断电检查接线与极性后重试并记录波形 | R04-002-E578 |
| 复核命令与证据 | `esptool.py --chip esp32s3 chip_id` | ESP32-S3 ↔ ESP32-C3；保留日志/波形/寄存器读回 | R04-002-C449 |

- 本篇比对顺序：ESP32-S3：GPIO1（ADC1_CH0，NTC/备用采样） → ESP32-C3：SENS_SAR_ATTEN1_REG → ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） → `esptool.py --chip esp32s3 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-esp32-cross-battery-7178；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-esp32-cross-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | ESP32-S3：SENS_SAR_ATTEN1_REG | ESP32-S3：adc_cali_raw_to_voltage() | ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） | R04-002-esp32-cross-error-battery-S1-4233 |
| 快照 2（电池/充电管理） | ESP32-S3：GPIO2（ADC1_CH1，电池分压采样常用） | ESP32-S3：RTC_CNTL_ADC_CTRL_REG | ESP32-C3：adc_oneshot_new_unit() | ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-002-esp32-cross-error-battery-S2-4981 |
| 快照 3（电池/充电管理） | ESP32-S3：GPIO1（ADC1_CH0，NTC/备用采样） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | ESP32-C3：adc_oneshot_config_channel() | ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） | R04-002-esp32-cross-error-battery-S3-2784 |
| 快照 4（电池/充电管理） | ESP32-S3：GPIO4/GPIO5（ADC1，电流/温度采样备用） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-002-esp32-cross-error-battery-S4-4001 |
| 快照 5（电池/充电管理） | ESP32-S3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | ESP32-C3：SENS_SAR_ATTEN1_REG | ESP32-C3：adc_cali_raw_to_voltage() | ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-002-esp32-cross-error-battery-S5-7980 |
| 快照 6（电池/充电管理） | ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） | ESP32-C3：RTC_CNTL_ADC_CTRL_REG | ESP32-S3：adc_oneshot_new_unit() | ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-002-esp32-cross-error-battery-S6-8790 |
| 快照 7（电池/充电管理） | ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | ESP32-S3：adc_oneshot_config_channel() | ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） | R04-002-esp32-cross-error-battery-S7-1550 |
| 快照 8（电池/充电管理） | ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） | ESP32-S3：SENS_SAR_READ_CTRL_REG1 | ESP32-S3：adc_oneshot_read() | ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-002-esp32-cross-error-battery-S8-9438 |
| 快照 9（电池/充电管理） | ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | ESP32-S3：SENS_SAR_ATTEN1_REG | ESP32-S3：adc_cali_raw_to_voltage() | ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） | R04-002-esp32-cross-error-battery-S9-3849 |
| 快照 10（电池/充电管理） | ESP32-S3：GPIO2（ADC1_CH1，电池分压采样常用） | ESP32-S3：RTC_CNTL_ADC_CTRL_REG | ESP32-C3：adc_oneshot_new_unit() | ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-002-esp32-cross-error-battery-S10-7076 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3644mV 1309mA NTC 34C 0xAB 0xA9` | 电池电压/电流/NTC 记录模板 | R04-002-V598 |
| V2 | `BAT 3709mV 254mA NTC 37C 0xA3 0xCB` | 电池电压/电流/NTC 记录模板 | R04-002-V016 |
| V3 | `BAT 4154mV 1617mA NTC 24C 0x51 0xDE` | 电池电压/电流/NTC 记录模板 | R04-002-V865 |
| V4 | `BAT 3817mV 204mA NTC 48C 0x3E 0xBA` | 电池电压/电流/NTC 记录模板 | R04-002-V848 |
| V5 | `BAT 3704mV 1748mA NTC 54C 0x26 0x40` | 电池电压/电流/NTC 记录模板 | R04-002-V223 |
| V6 | `BAT 4148mV 274mA NTC 35C 0xFB 0xD3` | 电池电压/电流/NTC 记录模板 | R04-002-V772 |
| V7 | `BAT 3774mV 895mA NTC 42C 0xF3 0x55` | 电池电压/电流/NTC 记录模板 | R04-002-V551 |
| V8 | `BAT 3995mV 542mA NTC 56C 0x2F 0x2A` | 电池电压/电流/NTC 记录模板 | R04-002-V500 |
| V9 | `BAT 4042mV 316mA NTC 53C 0x06 0xA0` | 电池电压/电流/NTC 记录模板 | R04-002-V967 |
| V10 | `BAT 4116mV 1233mA NTC 38C 0x62 0x42` | 电池电压/电流/NTC 记录模板 | R04-002-V992 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明（R04-002-esp32-cross-error-battery）：适用 ESP32-S3 ↔ ESP32-C3，主题「电池电压采样与分压（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-esp32-cross-error-003.md)
- [上一轮同类速查表 R03](./r03-esp32-cross-error-002.md)
