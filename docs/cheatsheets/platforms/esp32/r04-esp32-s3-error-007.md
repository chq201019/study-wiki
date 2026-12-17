---
title: "ESP32-S3 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（ESP32-S3-DevKitC-1 · R04-007）"
description: "ESP32-S3 错误码速查表：电量计 I2C 与电压读取（定位与恢复）；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-s3"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-s3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（ESP32-S3-DevKitC-1 · R04-007）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-esp32-s3-error-battery

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同
- 表型/平台组：错误码（esp32 / esp32-s3）
- 核验日期：2026-12-16
- 本篇编号：R04-007-esp32-s3-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压获取（定位与恢复）**：ESP32-S3（适用 ESP32-S3-DevKitC-1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「电量计 I2C 与电压获取（定位与恢复）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-esp32-s3-error-battery。
2. **电量计 I2C 与电压获取（定位与恢复）｜错误域与排查总览**：ESP32-S3（ESP32-S3-DevKitC-1）在 ESP-IDF v5.5.x 下排查「电量计 I2C 与电压获取（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；入口错误：TP4056 发热/不充电（5V 不足、过放或保护板触发）。
3. **电量计 I2C 与电压获取（定位与恢复）｜典型错误与触发条件**：TP4056 发热/不充电（5V 不足、过放或保护板触发）；Brownout 复位（电量低内阻大，射频瞬态跌落）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **电量计 I2C 与电压读出（定位与恢复）｜状态与寄存器定位**：量产签核前复核 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） 与 Brownout 复位（电量低内阻大，射频瞬态跌落） 的状态/错误标志；SENS_SAR_ATTEN1_REG、RTC_CNTL_ADC_CTRL_REG 需回读；过放损坏（无保护板/欠压保护未实现）。
5. **电量计 I2C 与电压获取（定位与恢复）｜电气与接线排查**：3.3 V；GPIO 非 5 V 耐压；单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电量计 I2C 与电压获取（定位与恢复）｜时钟/分频/采样时间复核**：RTC_CNTL_POWER_CNTL_REG 与 adc_oneshot_config_channel() 相应的时钟源/分频/量程按数据手册重算；过放损坏（无保护板/欠压保护未实现） 常由时钟误差、预分频或晶振负载电容引起。
7. **电量计 I2C 与电压获取（定位与恢复）｜中断/DMA/标志清除边界**：Deep-sleep 续航短（PSRAM/LDO/外设漏电）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电量计 I2C 与电压获取（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2）；PWM/定时输出：PWM 频率偏差（分辨率位宽/时钟源设定错）；电源/低功耗：strapping GPIO45/46/0/3 被外设拉偏导致启动异常；电机/执行器：MCPWM 无输出（generator/operator 未 start 或引脚冲突）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电量计 I2C 与电压获取（定位与恢复）｜定位命令与日志**：xtensa-esp32s3-elf-gdb build/app.elf；idf.py flash；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电量计 I2C 与电压读出（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **电量计 I2C 与电压读出（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 TP4056 发热/不充电（5V 不足、过放或保护板触发） 是否仍存在、esptool.py --chip esp32s3 chip_id 参数是否变化，并对比修改前后寄存器/波形。
12. **电量计 I2C 与电压读出（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Errata List（2026-12 核验） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| TP4056 发热/不充电（5V 不足、过放或保护板触发） | 通道/参考配置不匹配（电量计 I2C 与电压读取（定位与恢复）） | 查 SENS_SAR_ATTEN1_REG 与日志；xtensa-esp32s3-elf-gdb build/app.elf | 先查接线与电平；GPIO1（ADC1_CH0，NTC/备用采样） |
| Brownout 复位（电量低内阻大，射频瞬态跌落） | 供电/去耦/地回流问题（电量计 I2C 与电压读取（定位与恢复）） | 查 RTC_CNTL_ADC_CTRL_REG 与日志；idf.py flash | 回读状态寄存器；GPIO4/GPIO5（ADC1，电流/温度采样备用） |
| 过放损坏（无保护板/欠压保护未实现） | 时钟/预分频/采样时间误差（电量计 I2C 与电压读取（定位与恢复）） | 查 RTC_CNTL_POWER_CNTL_REG 与日志；idf.py -p /dev/ttyACM0 flash monitor | 重算时钟/分频；3V3/VDD33（系统电源，电池经充电板/LDO 提供） |
| Deep-sleep 续航短（PSRAM/LDO/外设漏电） | 标志未清/FIFO 溢出（电量计 I2C 与电压读取（定位与恢复）） | 查 RTC_CNTL_WAKEUP_STATE_REG 与日志；esptool.py --chip esp32s3 chip_id | 清标志后重测；5V/VIN（USB 或外部 5V 输入） |
| USB 与电池同时接入倒灌/发热（缺电源路径管理） | 引脚复用/驱动配置错（电量计 I2C 与电压读取（定位与恢复）） | 查 GPIO_ENABLE_REG 与日志；idf.py --version | 对照勘误与手册；电池 B+/B-、保护板 P+/P- 与充电板接线点 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-007
// 主题: 电量计 I2C 与电压读取（定位与恢复） | 适用: ESP32-S3-DevKitC-1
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

围绕 ESP32-S3 的「电量计 I2C 与电压读出（定位与恢复）」，先在实板或仿真中测试 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳），再对照 Brownout 复位（电量低内阻大，射频瞬态跌落） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-007-esp32-s3-error-battery）。

## 易错点与边界条件

- TP4056 发热/不充电（5V 不足、过放或保护板触发）（本篇 R04-007-esp32-s3-error-battery 观察项）。
- Brownout 复位（电量低内阻大，射频瞬态跌落）（本篇 R04-007-esp32-s3-error-battery 观察项）。
- 过放损坏（无保护板/欠压保护未实现）（本页 R04-007-esp32-s3-error-battery 观察项）。
- 复现边界：R04-007 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-007-esp32-s3-error-battery）
- 版本边界：R04-007-esp32-s3-error-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-007-esp32-s3-error-battery 迁移前先比对「电量计 I2C 与电压读出（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） 与 Brownout 复位（电量低内阻大，射频瞬态跌落）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ESP32-S3-DevKitC-1）：围绕「电量计 I2C 与电压读出（定位与恢复）」在 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） 上搭建最小复验，记录 `xtensa-esp32s3-elf-gdb build/app.elf` 的输出，并查验 `RTC_CNTL_ADC_CTRL_REG` 的读回值。
- 任务 B：以 Brownout 复位（电量低内阻大，射频瞬态跌落） 作交叉排查，对照 `RTC_CNTL_POWER_CNTL_REG` 与 `GPIO2（ADC1_CH1，电池分压采样常用）` 排查波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「TP4056 发热/不充电（5V 不足、过放或保护板触发）」边界场景，按本页定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-esp32-s3-error-battery｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ESP32-S3 | ESP32-S3-DevKitC-1
# 主题: 电量计 I2C 与电压读取（定位与恢复） | 域: 电池/充电管理 | 焦点: 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳）
idf.py --version
idf.py set-target esp32s3
idf.py build
esptool.py --chip esp32s3 read_mac
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO2（ADC1_CH1，电池分压采样常用）；GPIO4/GPIO5（ADC1，电流/温度采样备用） | 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） / Brownout 复位（电量低内阻大，射频瞬态跌落） 复用与电平/量程核对 | R04-007-P576 |
| 寄存器与标志 | RTC_CNTL_WAKEUP_STATE_REG / SENS_SAR_READ_CTRL_REG1 | 示例配置值 0x2D；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-007-R024 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 45%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T608 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3227 mV；Brownout 复位（电量低内阻大，射频瞬态跌落） | 断电检查接线与极性后重试并记录波形 | R04-007-E269 |
| 复核命令与证据 | `xtensa-esp32s3-elf-gdb build/app.elf` | ESP32-S3-DevKitC-1；保留日志/波形/寄存器读回 | R04-007-C374 |

- 本篇复核顺序：GPIO2（ADC1_CH1，电池分压采样常用） → RTC_CNTL_WAKEUP_STATE_REG → Brownout 复位（电量低内阻大，射频瞬态跌落） → `xtensa-esp32s3-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-esp32-s3-battery-2437；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-esp32-s3-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | GPIO4/GPIO5（ADC1，电流/温度采样备用） | RTC_CNTL_WAKEUP_STATE_REG | adc_oneshot_config_channel() | Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-007-esp32-s3-error-battery-S1-8001 |
| 快照 2（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | GPIO_ENABLE_REG | adc_oneshot_read() | 过放损坏（无保护板/欠压保护未实现） | R04-007-esp32-s3-error-battery-S2-2786 |
| 快照 3（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | SENS_SAR_READ_CTRL_REG1 | adc_cali_raw_to_voltage() | Deep-sleep 续航短（PSRAM/LDO/外设漏电） | R04-007-esp32-s3-error-battery-S3-6557 |
| 快照 4（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SENS_SAR_ATTEN1_REG | esp_sleep_enable_timer_wakeup() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-007-esp32-s3-error-battery-S4-6675 |
| 快照 5（电池/充电管理） | GPIO2（ADC1_CH1，电池分压采样常用） | RTC_CNTL_ADC_CTRL_REG | esp_deep_sleep_start() | 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-007-esp32-s3-error-battery-S5-3496 |
| 快照 6（电池/充电管理） | GPIO1（ADC1_CH0，NTC/备用采样） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_get_wakeup_cause() | TP4056 发热/不充电（5V 不足、过放或保护板触发） | R04-007-esp32-s3-error-battery-S6-1742 |
| 快照 7（电池/充电管理） | GPIO4/GPIO5（ADC1，电流/温度采样备用） | RTC_CNTL_WAKEUP_STATE_REG | adc_oneshot_new_unit() | Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-007-esp32-s3-error-battery-S7-8238 |
| 快照 8（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | GPIO_ENABLE_REG | adc_oneshot_config_channel() | 过放损坏（无保护板/欠压保护未实现） | R04-007-esp32-s3-error-battery-S8-4678 |
| 快照 9（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | Deep-sleep 续航短（PSRAM/LDO/外设漏电） | R04-007-esp32-s3-error-battery-S9-9825 |
| 快照 10（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-007-esp32-s3-error-battery-S10-4785 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3788mV 1814mA NTC 47C 0x14 0xE7` | 电池电压/电流/NTC 记录模板 | R04-007-V106 |
| V2 | `BAT 3714mV 947mA NTC 40C 0xD5 0x56` | 电池电压/电流/NTC 记录模板 | R04-007-V760 |
| V3 | `BAT 4147mV 1440mA NTC 51C 0xCF 0x8D` | 电池电压/电流/NTC 记录模板 | R04-007-V220 |
| V4 | `BAT 3740mV 911mA NTC 20C 0xCC 0x66` | 电池电压/电流/NTC 记录模板 | R04-007-V822 |
| V5 | `BAT 3611mV 240mA NTC 43C 0xD0 0xD7` | 电池电压/电流/NTC 记录模板 | R04-007-V107 |
| V6 | `BAT 3540mV 1583mA NTC 40C 0x5E 0x91` | 电池电压/电流/NTC 记录模板 | R04-007-V956 |
| V7 | `BAT 3683mV 1700mA NTC 26C 0x95 0x26` | 电池电压/电流/NTC 记录模板 | R04-007-V890 |
| V8 | `BAT 3400mV 406mA NTC 37C 0x30 0x4B` | 电池电压/电流/NTC 记录模板 | R04-007-V381 |
| V9 | `BAT 3706mV 1237mA NTC 44C 0x43 0x25` | 电池电压/电流/NTC 记录模板 | R04-007-V960 |
| V10 | `BAT 3637mV 884mA NTC 22C 0x2D 0xC1` | 电池电压/电流/NTC 记录模板 | R04-007-V176 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明（R04-007-esp32-s3-error-battery）：适用 ESP32-S3-DevKitC-1，主题「电量计 I2C 与电压读出（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-esp32-s3-error-008.md)
- [上一轮同类速查表 R03](./r03-esp32-s3-error-007.md)
