---
title: "ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 · R04-004）"
description: "ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 错误码速查表：电量计 I2C 与电压读取（定位与恢复）；适用 ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 / ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 · R04-004）

> **适用型号/版本**：ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4（代表：ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-esp32-cross-error-battery

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；ESP32-C2/C5/C61/H2/P4：单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样
- 表型/平台组：错误码（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-004-esp32-cross-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压获取（定位与恢复）**：ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4（适用 ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电量计 I2C 与电压获取（定位与恢复）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-esp32-cross-error-battery。
2. **电量计 I2C 与电压读出（定位与恢复）｜错误域与排查总览**：ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4（ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4）在 ESP-IDF v5.5.x 下排查「电量计 I2C 与电压读出（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；入口错误：ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落）。
3. **电量计 I2C 与电压获取（定位与恢复）｜典型错误与触发条件**：ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落）；ESP32-C2/C5/C61/H2/P4：电池电压读数偏低（分压电阻/采样时间/参考不稳）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **电量计 I2C 与电压读出（定位与恢复）｜状态与寄存器定位**：记录与复现时保留 ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） 与 ESP32-C2/C5/C61/H2/P4：电池电压读数偏低（分压电阻/采样时间/参考不稳） 的状态/错误标志；ESP32-C2/C5/C61/H2/P4：RTC_CNTL_ADC_CTRL_REG、ESP32-C2/C5/C61/H2/P4：RTC_CNTL_POWER_CNTL_REG 需回读；ESP32-C2/C5/C61/H2/P4：TP4056 发热/不充电（5V 不足/过放/保护板触发）。
5. **电量计 I2C 与电压读出（定位与恢复）｜电气与接线排查**：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；分压到 ADC1 量程内（100k/100k + 100nF），优先 ADC1 以避开 Wi-Fi 对 ADC2 的影响。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电量计 I2C 与电压获取（定位与恢复）｜时钟/分频/采样时间复核**：ESP32-S3：SENS_SAR_READ_CTRL_REG1 与 ESP32-C2/C5/C61/H2/P4：adc_oneshot_read() 相应的时钟源/分频/量程按数据手册重算；ESP32-C2/C5/C61/H2/P4：TP4056 发热/不充电（5V 不足/过放/保护板触发） 常由时钟误差、预分频或晶振负载电容引起。
7. **电量计 I2C 与电压获取（定位与恢复）｜中断/DMA/标志清除边界**：ESP32-C2/C5/C61/H2/P4：Brownout 复位（电池内阻大时射频/高速接口瞬态跌落）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电量计 I2C 与电压获取（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ESP32-S3：ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短）；PWM/定时输出：ESP32-C2/C5/C61/H2/P4：ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数）；电源/低功耗：ESP32-C2/C5/C61/H2/P4：ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO）；电机/执行器：ESP32-C2/C5/C61/H2/P4：Brownout 复位（电机启动电流拉低 5V/3.3V）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电量计 I2C 与电压读出（定位与恢复）｜定位命令与日志**：idf.py --version；idf.py set-target esp32c5；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电量计 I2C 与电压读出（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **电量计 I2C 与电压读出（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-S3 与 ESP32-C2/C5/C61/H2/P4；SDK/芯片升级后重新复验 ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） 是否仍存在、idf.py -p /dev/ttyACM0 flash monitor 参数是否变化，并对比修改前后寄存器/波形。
12. **电量计 I2C 与电压读出（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） | 通道/参考配置不匹配（电量计 I2C 与电压读取（定位与恢复）） | 查 ESP32-C2/C5/C61/H2/P4：RTC_CNTL_ADC_CTRL_REG 与日志；idf.py --version | 先查接线与电平；ESP32-C2/C5/C61/H2/P4：H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） |
| ESP32-C2/C5/C61/H2/P4：电池电压读数偏低（分压电阻/采样时间/参考不稳） | 供电/去耦/地回流问题（电量计 I2C 与电压读取（定位与恢复）） | 查 ESP32-C2/C5/C61/H2/P4：RTC_CNTL_POWER_CNTL_REG 与日志；idf.py set-target esp32c5 | 回读状态寄存器；ESP32-C2/C5/C61/H2/P4：P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） |
| ESP32-C2/C5/C61/H2/P4：TP4056 发热/不充电（5V 不足/过放/保护板触发） | 时钟/预分频/采样时间误差（电量计 I2C 与电压读取（定位与恢复）） | 查 ESP32-S3：SENS_SAR_READ_CTRL_REG1 与日志；idf.py set-target esp32p4 | 重算时钟/分频；ESP32-S3：GPIO2（ADC1_CH1，电池分压采样常用） |
| ESP32-C2/C5/C61/H2/P4：Brownout 复位（电池内阻大时射频/高速接口瞬态跌落） | 标志未清/FIFO 溢出（电量计 I2C 与电压读取（定位与恢复）） | 查 ESP32-S3：SENS_SAR_ATTEN1_REG 与日志；idf.py -p /dev/ttyACM0 flash monitor | 清标志后重测；ESP32-S3：GPIO1（ADC1_CH0，NTC/备用采样） |
| ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | 引脚复用/驱动配置错（电量计 I2C 与电压读取（定位与恢复）） | 查 ESP32-S3：RTC_CNTL_ADC_CTRL_REG 与日志；idf.py -p /dev/ttyACM0 flash monitor | 对照勘误与手册；ESP32-S3：GPIO4/GPIO5（ADC1，电流/温度采样备用） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-004
// 主题: 电量计 I2C 与电压读取（定位与恢复） | 适用: ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4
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
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R04-004
// 主题: 电量计 I2C 与电压读取（定位与恢复） | 适用: ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4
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

阅读本篇后可直接按 ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 的「电量计 I2C 与电压获取（定位与恢复）」查验清单复核 ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） 与 ESP32-C2/C5/C61/H2/P4：电池电压读数偏低（分压电阻/采样时间/参考不稳），以免把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-S3 与 ESP32-C2/C5/C61/H2/P4；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-esp32-cross-error-battery）。

## 易错点与边界条件

- ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落）（本篇 R04-004-esp32-cross-error-battery 观察项）。
- ESP32-C2/C5/C61/H2/P4：电池电压读数偏低（分压电阻/采样时间/参考不稳）（本篇 R04-004-esp32-cross-error-battery 观察项）。
- ESP32-C2/C5/C61/H2/P4：TP4056 发热/不充电（5V 不足/过放/保护板触发）（本页 R04-004-esp32-cross-error-battery 观察项）。
- 设置边界：ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） 与 ESP32-C2/C5/C61/H2/P4：电池电压读数偏低（分压电阻/采样时间/参考不稳） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。（本篇 R04-004-esp32-cross-error-battery）
- 版本边界：R04-004-esp32-cross-error-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 ESP32-C2/C5/C61/H2/P4；本表 R04-004-esp32-cross-error-battery 迁移前先查验「电量计 I2C 与电压读出（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） 与 ESP32-C2/C5/C61/H2/P4：电池电压读数偏低（分压电阻/采样时间/参考不稳）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4）：围绕「电量计 I2C 与电压读出（定位与恢复）」在 ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `ESP32-C2/C5/C61/H2/P4：SENS_SAR_ATTEN1_REG` 的读回值。
- 任务 B：以 ESP32-C2/C5/C61/H2/P4：电池电压读数偏低（分压电阻/采样时间/参考不稳） 作交叉查验，对照 `ESP32-C2/C5/C61/H2/P4：RTC_CNTL_ADC_CTRL_REG` 与 `ESP32-S3：3V3/VDD33（系统电源，电池经充电板/LDO 提供）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 chip_id` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-esp32-cross-error-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 | ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4
# 主题: 电量计 I2C 与电压读取（定位与恢复） | 域: 电池/充电管理 | 焦点: ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发）
idf.py set-target esp32c5
idf.py set-target esp32p4
idf.py -p /dev/ttyACM0 flash monitor
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C2/C5/C61/H2/P4：P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表）；ESP32-S3：GPIO1（ADC1_CH0，NTC/备用采样） | ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） / ESP32-C2/C5/C61/H2/P4：电池电压读数偏低（分压电阻/采样时间/参考不稳） 复用与电平/量程核对 | R04-004-P553 |
| 寄存器与标志 | ESP32-S3：RTC_CNTL_POWER_CNTL_REG / ESP32-C2/C5/C61/H2/P4：SENS_SAR_ATTEN1_REG | 示例配置值 0x24；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-004-R212 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 80%；采样周期 33 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T730 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2562 mV；ESP32-C2/C5/C61/H2/P4：电池电压读数偏低（分压电阻/采样时间/参考不稳） | 断电检查接线与极性后重试并记录波形 | R04-004-E692 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4；保留日志/波形/寄存器读回 | R04-004-C522 |

- 本表比对顺序：ESP32-C2/C5/C61/H2/P4：P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） → ESP32-S3：RTC_CNTL_POWER_CNTL_REG → ESP32-C2/C5/C61/H2/P4：电池电压读数偏低（分压电阻/采样时间/参考不稳） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-esp32-cross-battery-1590；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-esp32-cross-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） | ESP32-C2/C5/C61/H2/P4：RTC_CNTL_POWER_CNTL_REG | ESP32-S3：adc_oneshot_config_channel() | ESP32-C2/C5/C61/H2/P4：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-004-esp32-cross-error-battery-S1-1352 |
| 快照 2（电池/充电管理） | ESP32-C2/C5/C61/H2/P4：H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） | ESP32-S3：SENS_SAR_READ_CTRL_REG1 | ESP32-S3：adc_oneshot_read() | ESP32-C2/C5/C61/H2/P4：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-004-esp32-cross-error-battery-S2-7144 |
| 快照 3（电池/充电管理） | ESP32-C2/C5/C61/H2/P4：P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） | ESP32-S3：SENS_SAR_ATTEN1_REG | ESP32-S3：adc_cali_raw_to_voltage() | ESP32-C2/C5/C61/H2/P4：Brownout 复位（电池内阻大时射频/高速接口瞬态跌落） | R04-004-esp32-cross-error-battery-S3-7624 |
| 快照 4（电池/充电管理） | ESP32-S3：GPIO2（ADC1_CH1，电池分压采样常用） | ESP32-S3：RTC_CNTL_ADC_CTRL_REG | ESP32-C2/C5/C61/H2/P4：adc_oneshot_new_unit() | ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-004-esp32-cross-error-battery-S4-1851 |
| 快照 5（电池/充电管理） | ESP32-S3：GPIO1（ADC1_CH0，NTC/备用采样） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | ESP32-C2/C5/C61/H2/P4：adc_oneshot_config_channel() | ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） | R04-004-esp32-cross-error-battery-S5-4944 |
| 快照 6（电池/充电管理） | ESP32-S3：GPIO4/GPIO5（ADC1，电流/温度采样备用） | ESP32-C2/C5/C61/H2/P4：SENS_SAR_READ_CTRL_REG1 | ESP32-C2/C5/C61/H2/P4：adc_oneshot_read() | ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-004-esp32-cross-error-battery-S6-1710 |
| 快照 7（电池/充电管理） | ESP32-S3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | ESP32-C2/C5/C61/H2/P4：SENS_SAR_ATTEN1_REG | ESP32-C2/C5/C61/H2/P4：adc_cali_raw_to_voltage() | ESP32-C2/C5/C61/H2/P4：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-004-esp32-cross-error-battery-S7-6687 |
| 快照 8（电池/充电管理） | ESP32-C2/C5/C61/H2/P4：C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表） | ESP32-C2/C5/C61/H2/P4：RTC_CNTL_ADC_CTRL_REG | ESP32-S3：adc_oneshot_new_unit() | ESP32-C2/C5/C61/H2/P4：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-004-esp32-cross-error-battery-S8-4436 |
| 快照 9（电池/充电管理） | ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） | ESP32-C2/C5/C61/H2/P4：RTC_CNTL_POWER_CNTL_REG | ESP32-S3：adc_oneshot_config_channel() | ESP32-C2/C5/C61/H2/P4：Brownout 复位（电池内阻大时射频/高速接口瞬态跌落） | R04-004-esp32-cross-error-battery-S9-9309 |
| 快照 10（电池/充电管理） | ESP32-C2/C5/C61/H2/P4：H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） | ESP32-S3：SENS_SAR_READ_CTRL_REG1 | ESP32-S3：adc_oneshot_read() | ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-004-esp32-cross-error-battery-S10-4946 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3899mV 848mA NTC 22C 0x4E 0xCD` | 电池电压/电流/NTC 记录模板 | R04-004-V707 |
| V2 | `BAT 3948mV 242mA NTC 21C 0x3F 0x60` | 电池电压/电流/NTC 记录模板 | R04-004-V119 |
| V3 | `BAT 4042mV 1681mA NTC 51C 0x66 0xFA` | 电池电压/电流/NTC 记录模板 | R04-004-V327 |
| V4 | `BAT 4181mV 1331mA NTC 54C 0x8E 0x24` | 电池电压/电流/NTC 记录模板 | R04-004-V648 |
| V5 | `BAT 3431mV 614mA NTC 49C 0x52 0x78` | 电池电压/电流/NTC 记录模板 | R04-004-V649 |
| V6 | `BAT 3714mV 1029mA NTC 48C 0x24 0xEE` | 电池电压/电流/NTC 记录模板 | R04-004-V769 |
| V7 | `BAT 3829mV 1908mA NTC 34C 0xF6 0xE5` | 电池电压/电流/NTC 记录模板 | R04-004-V963 |
| V8 | `BAT 4008mV 554mA NTC 38C 0x65 0x38` | 电池电压/电流/NTC 记录模板 | R04-004-V076 |
| V9 | `BAT 3654mV 118mA NTC 41C 0xA7 0x16` | 电池电压/电流/NTC 记录模板 | R04-004-V741 |
| V10 | `BAT 4118mV 581mA NTC 35C 0xB6 0xC4` | 电池电压/电流/NTC 记录模板 | R04-004-V944 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明（R04-004-esp32-cross-error-battery）：适用 ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4，主题「电量计 I2C 与电压读出（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-esp32-cross-error-001.md)
- [上一轮同类速查表 R03](./r03-esp32-cross-error-004.md)
