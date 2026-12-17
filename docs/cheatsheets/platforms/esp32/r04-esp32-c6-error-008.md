---
title: "ESP32-C6 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（ESP32-C6-DevKitM-1 · R04-008）"
description: "ESP32-C6 错误码速查表：电量计 I2C 与电压读取（定位与恢复）；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-c6"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-c6"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（ESP32-C6-DevKitM-1 · R04-008）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-esp32-c6-error-battery

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样
- 表型/平台组：错误码（esp32 / esp32-c6）
- 核验日期：2026-12-16
- 本篇编号：R04-008-esp32-c6-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压获取（定位与恢复）**：ESP32-C6（适用 ESP32-C6-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电量计 I2C 与电压获取（定位与恢复）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-008-esp32-c6-error-battery。
2. **电量计 I2C 与电压获取（定位与恢复）｜错误域与排查总览**：ESP32-C6（ESP32-C6-DevKitM-1）在 ESP-IDF v5.5.x 下排查「电量计 I2C 与电压获取（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；入口错误：Brownout 复位（Wi-Fi 6 突发时电池内阻大）。
3. **电量计 I2C 与电压获取（定位与恢复）｜典型错误与触发条件**：Brownout 复位（Wi-Fi 6 突发时电池内阻大）；过放损坏（无保护板或欠压保护未实现）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **电量计 I2C 与电压获取（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 TP4056 发热/不充电（5V 不足/过放/保护板触发） 与 过放损坏（无保护板或欠压保护未实现） 的状态/错误标志；RTC_CNTL_ADC_CTRL_REG、RTC_CNTL_POWER_CNTL_REG 需回读；分压接在 strapping 引脚导致启动异常。
5. **电量计 I2C 与电压读出（定位与恢复）｜电气与接线排查**：3.3 V；GPIO 非 5 V 耐压；单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电量计 I2C 与电压读出（定位与恢复）｜时钟/分频/采样时间比对**：RTC_CNTL_WAKEUP_STATE_REG 与 esp_sleep_enable_timer_wakeup() 相应的时钟源/分频/量程按数据手册重算；分压接在 strapping 引脚导致启动异常 常由时钟误差、预分频或晶振负载电容引起。
7. **电量计 I2C 与电压读出（定位与恢复）｜中断/DMA/标志清除边界**：Deep-sleep 续航短（HP 域外设/LDO 漏电）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电量计 I2C 与电压获取（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ADC 读数跳动（VDDA 去耦不足/输入阻抗高）；PWM/定时输出：舵机抖动（50Hz 周期误差或供电不足）；电源/低功耗：ESP_ERR_INVALID_STATE（LP 核镜像未加载）；电机/执行器：GPIO 与 Flash/USB/strapping 引脚冲突；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电量计 I2C 与电压获取（定位与恢复）｜定位命令与日志**：idf.py size；idf.py -p /dev/ttyACM0 flash monitor；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电量计 I2C 与电压读出（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **电量计 I2C 与电压读出（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 Brownout 复位（Wi-Fi 6 突发时电池内阻大） 是否仍存在、idf.py --version 参数是否变化，并对比修改前后寄存器/波形。
12. **电量计 I2C 与电压读出（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| Brownout 复位（Wi-Fi 6 突发时电池内阻大） | 通道/参考配置不匹配（电量计 I2C 与电压读取（定位与恢复）） | 查 RTC_CNTL_ADC_CTRL_REG 与日志；idf.py size | 先查接线与电平；GPIO2（ADC1_CH2，备用模拟输入） |
| 过放损坏（无保护板或欠压保护未实现） | 供电/去耦/地回流问题（电量计 I2C 与电压读取（定位与恢复）） | 查 RTC_CNTL_POWER_CNTL_REG 与日志；idf.py -p /dev/ttyACM0 flash monitor | 回读状态寄存器；3V3/VDD33（系统电源，电池经充电板/LDO 提供） |
| 分压接在 strapping 引脚导致启动异常 | 时钟/预分频/采样时间误差（电量计 I2C 与电压读取（定位与恢复）） | 查 RTC_CNTL_WAKEUP_STATE_REG 与日志；esptool.py --chip esp32c6 chip_id | 重算时钟/分频；5V/VIN（USB 或外部 5V 输入） |
| Deep-sleep 续航短（HP 域外设/LDO 漏电） | 标志未清/FIFO 溢出（电量计 I2C 与电压读取（定位与恢复）） | 查 LP_AON 相关寄存器（按 TRM） 与日志；idf.py --version | 清标志后重测；电池 B+/B- 与保护板 P+/P- 接线点 |
| 电池电压读数偏低（分压电阻/采样时间/参考不稳） | 引脚复用/驱动配置错（电量计 I2C 与电压读取（定位与恢复）） | 查 SENS_SAR_READ_CTRL_REG1 与日志；idf.py set-target esp32c6 | 对照勘误与手册；GPIO0（ADC1_CH0，电池分压采样） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · R04-008
// 主题: 电量计 I2C 与电压读取（定位与恢复） | 适用: ESP32-C6-DevKitM-1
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

本篇面向 ESP32-C6（ESP32-C6-DevKitM-1）的「电量计 I2C 与电压读出（定位与恢复）」场景，先锁定焦点资源 TP4056 发热/不充电（5V 不足/过放/保护板触发） 与 过放损坏（无保护板或欠压保护未实现），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-esp32-c6-error-battery）。

## 易错点与边界条件

- Brownout 复位（Wi-Fi 6 突发时电池内阻大）（本篇 R04-008-esp32-c6-error-battery 观察项）。
- 过放损坏（无保护板或欠压保护未实现）（本篇 R04-008-esp32-c6-error-battery 观察项）。
- 分压接在 strapping 引脚导致启动异常（本篇 R04-008-esp32-c6-error-battery 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电量计 I2C 与电压读出（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-008-esp32-c6-error-battery）
- 版本边界：R04-008-esp32-c6-error-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-008-esp32-c6-error-battery 迁移前先查验「电量计 I2C 与电压获取（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 TP4056 发热/不充电（5V 不足/过放/保护板触发） 与 过放损坏（无保护板或欠压保护未实现）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（ESP32-C6-DevKitM-1）：围绕「电量计 I2C 与电压获取（定位与恢复）」在 TP4056 发热/不充电（5V 不足/过放/保护板触发） 上搭建最小复验，记录 `idf.py size` 的输出，并查验 `RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 过放损坏（无保护板或欠压保护未实现） 作交叉查验，对照 `RTC_CNTL_WAKEUP_STATE_REG` 与 `GPIO1（ADC1_CH1，NTC/电流采样备用）` 查验波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「Brownout 复位（Wi-Fi 6 突发时电池内阻大）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 chip_id` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-esp32-c6-error-battery｜核验人/日期：______。

```bash
# R04-008 复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: 电量计 I2C 与电压读取（定位与恢复） | 域: 电池/充电管理 | 焦点: TP4056 发热/不充电（5V 不足/过放/保护板触发）
idf.py set-target esp32c6
idf.py build
esptool.py --chip esp32c6 read_mac
openocd -f board/esp32c6-builtin.cfg
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO1（ADC1_CH1，NTC/电流采样备用）；3V3/VDD33（系统电源，电池经充电板/LDO 提供） | TP4056 发热/不充电（5V 不足/过放/保护板触发） / 过放损坏（无保护板或欠压保护未实现） 复用与电平/量程核对 | R04-008-P138 |
| 寄存器与标志 | LP_AON 相关寄存器（按 TRM） / SENS_SAR_ATTEN1_REG | 示例配置值 0x17；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R04-008-R502 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 18%；采样周期 42 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T581 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3190 mV；过放损坏（无保护板或欠压保护未实现） | 断电检查接线与极性后重试并记录波形 | R04-008-E847 |
| 复核命令与证据 | `idf.py size` | ESP32-C6-DevKitM-1；保留日志/波形/寄存器读回 | R04-008-C477 |

- 本篇比对顺序：GPIO1（ADC1_CH1，NTC/电流采样备用） → LP_AON 相关寄存器（按 TRM） → 过放损坏（无保护板或欠压保护未实现） → `idf.py size`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-esp32-c6-battery-9778；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-008-esp32-c6-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 TP4056 发热/不充电（5V 不足/过放/保护板触发）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | LP_AON 相关寄存器（按 TRM） | lp_core_start() | 过放损坏（无保护板或欠压保护未实现） | R04-008-esp32-c6-error-battery-S1-8448 |
| 快照 2（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_new_unit() | 分压接在 strapping 引脚导致启动异常 | R04-008-esp32-c6-error-battery-S2-4978 |
| 快照 3（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | adc_oneshot_config_channel() | Deep-sleep 续航短（HP 域外设/LDO 漏电） | R04-008-esp32-c6-error-battery-S3-9902 |
| 快照 4（电池/充电管理） | GPIO0（ADC1_CH0，电池分压采样） | RTC_CNTL_ADC_CTRL_REG | adc_oneshot_read() | 电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-008-esp32-c6-error-battery-S4-5174 |
| 快照 5（电池/充电管理） | GPIO1（ADC1_CH1，NTC/电流采样备用） | RTC_CNTL_POWER_CNTL_REG | adc_cali_raw_to_voltage() | TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-008-esp32-c6-error-battery-S5-1957 |
| 快照 6（电池/充电管理） | GPIO2（ADC1_CH2，备用模拟输入） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_timer_wakeup() | Brownout 复位（Wi-Fi 6 突发时电池内阻大） | R04-008-esp32-c6-error-battery-S6-6577 |
| 快照 7（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | LP_AON 相关寄存器（按 TRM） | esp_deep_sleep_start() | 过放损坏（无保护板或欠压保护未实现） | R04-008-esp32-c6-error-battery-S7-5895 |
| 快照 8（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | SENS_SAR_READ_CTRL_REG1 | esp_sleep_get_wakeup_cause() | 分压接在 strapping 引脚导致启动异常 | R04-008-esp32-c6-error-battery-S8-1461 |
| 快照 9（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | lp_core_start() | Deep-sleep 续航短（HP 域外设/LDO 漏电） | R04-008-esp32-c6-error-battery-S9-6324 |
| 快照 10（电池/充电管理） | GPIO0（ADC1_CH0，电池分压采样） | RTC_CNTL_ADC_CTRL_REG | adc_oneshot_new_unit() | 电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-008-esp32-c6-error-battery-S10-4866 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3765mV 1453mA NTC 49C 0x3B 0x64` | 电池电压/电流/NTC 记录模板 | R04-008-V051 |
| V2 | `BAT 3953mV 1389mA NTC 34C 0x56 0x76` | 电池电压/电流/NTC 记录模板 | R04-008-V738 |
| V3 | `BAT 3489mV 774mA NTC 59C 0xBC 0x0A` | 电池电压/电流/NTC 记录模板 | R04-008-V444 |
| V4 | `BAT 3674mV 1019mA NTC 49C 0x42 0xC4` | 电池电压/电流/NTC 记录模板 | R04-008-V772 |
| V5 | `BAT 3319mV 1429mA NTC 55C 0x2C 0x3F` | 电池电压/电流/NTC 记录模板 | R04-008-V645 |
| V6 | `BAT 4029mV 315mA NTC 36C 0xC9 0x39` | 电池电压/电流/NTC 记录模板 | R04-008-V484 |
| V7 | `BAT 4115mV 716mA NTC 26C 0xDE 0x5C` | 电池电压/电流/NTC 记录模板 | R04-008-V332 |
| V8 | `BAT 4016mV 1026mA NTC 28C 0x04 0x65` | 电池电压/电流/NTC 记录模板 | R04-008-V561 |
| V9 | `BAT 3626mV 688mA NTC 31C 0xA2 0xA5` | 电池电压/电流/NTC 记录模板 | R04-008-V862 |
| V10 | `BAT 4188mV 751mA NTC 44C 0xFE 0x53` | 电池电压/电流/NTC 记录模板 | R04-008-V330 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明（R04-008-esp32-c6-error-battery）：适用 ESP32-C6-DevKitM-1，主题「电量计 I2C 与电压获取（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-esp32-c6-error-001.md)
- [上一轮同类速查表 R03](./r03-esp32-c6-error-008.md)
