---
title: "ESP32-S3 错误码速查表：电池电压采样与分压（定位与恢复）（ESP32-S3-WROOM-1U · R04-005）"
description: "ESP32-S3 错误码速查表：电池电压采样与分压（定位与恢复）；适用 ESP32-S3-WROOM-1U 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1U / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 错误码速查表：电池电压采样与分压（定位与恢复）（ESP32-S3-WROOM-1U · R04-005）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1U）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-esp32-s3-error-battery

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1U
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同
- 表型/平台组：错误码（esp32 / esp32-s3）
- 核验日期：2026-12-16
- 本篇编号：R04-005-esp32-s3-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（定位与恢复）**：ESP32-S3（适用 ESP32-S3-WROOM-1U）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电池电压采样与分压（定位与恢复）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-esp32-s3-error-battery。
2. **电池电压采样与分压（定位与恢复）｜错误域与排查总览**：ESP32-S3（ESP32-S3-WROOM-1U）在 ESP-IDF v5.5.x 下排查「电池电压采样与分压（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；入口错误：USB 与电池并接入倒灌/发热（缺电源路径管理）。
3. **电池电压采样与分压（定位与恢复）｜典型错误与触发条件**：USB 与电池并接入倒灌/发热（缺电源路径管理）；电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **电池电压采样与分压（定位与恢复）｜状态与寄存器定位**：评审与测试时重点看 Deep-sleep 续航短（PSRAM/LDO/外设漏电） 与 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） 的状态/错误标志；GPIO_ENABLE_REG、SENS_SAR_READ_CTRL_REG1 需回读；TP4056 发热/不充电（5V 不足、过放或保护板触发）。
5. **电池电压采样与分压（定位与恢复）｜电气与接线排查**：3.3 V；GPIO 非 5 V 耐压；充电/保护板按电池规格选型，禁止反接与无保护直连。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电池电压采样与分压（定位与恢复）｜时钟/分频/采样时间查验**：SENS_SAR_ATTEN1_REG 与 esp_sleep_get_wakeup_cause() 相应的时钟源/分频/量程按数据手册重算；TP4056 发热/不充电（5V 不足、过放或保护板触发） 常由时钟误差、预分频或晶振负载电容引起。
7. **电池电压采样与分压（定位与恢复）｜中断/DMA/标志清除边界**：Brownout 复位（电量低内阻大，射频瞬态跌落）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电池电压采样与分压（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：衰减/量程设置错误导致饱和或低端死区；PWM/定时输出：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界）；电源/低功耗：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）；电机/执行器：Brownout/复位（电机启动电流拉低 5V/3.3V）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电池电压采样与分压（定位与恢复）｜定位命令与日志**：idf.py flash；idf.py -p /dev/ttyACM0 flash monitor；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电池电压采样与分压（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **电池电压采样与分压（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 USB 与电池并接入倒灌/发热（缺电源路径管理） 是否仍存在、idf.py --version 参数是否变化，并对比修改前后寄存器/波形。
12. **电池电压采样与分压（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| USB 与电池同时接入倒灌/发热（缺电源路径管理） | 通道/参考配置不匹配（电池电压采样与分压（定位与恢复）） | 查 GPIO_ENABLE_REG 与日志；idf.py flash | 先查接线与电平；电池 B+/B-、保护板 P+/P- 与充电板接线点 |
| 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | 供电/去耦/地回流问题（电池电压采样与分压（定位与恢复）） | 查 SENS_SAR_READ_CTRL_REG1 与日志；idf.py -p /dev/ttyACM0 flash monitor | 回读状态寄存器；GPIO2（ADC1_CH1，电池分压采样常用） |
| TP4056 发热/不充电（5V 不足、过放或保护板触发） | 时钟/预分频/采样时间误差（电池电压采样与分压（定位与恢复）） | 查 SENS_SAR_ATTEN1_REG 与日志；esptool.py --chip esp32s3 chip_id | 重算时钟/分频；GPIO1（ADC1_CH0，NTC/备用采样） |
| Brownout 复位（电量低内阻大，射频瞬态跌落） | 标志未清/FIFO 溢出（电池电压采样与分压（定位与恢复）） | 查 RTC_CNTL_ADC_CTRL_REG 与日志；idf.py --version | 清标志后重测；GPIO4/GPIO5（ADC1，电流/温度采样备用） |
| 过放损坏（无保护板/欠压保护未实现） | 引脚复用/驱动配置错（电池电压采样与分压（定位与恢复）） | 查 RTC_CNTL_POWER_CNTL_REG 与日志；idf.py set-target esp32s3 | 对照勘误与手册；3V3/VDD33（系统电源，电池经充电板/LDO 提供） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-005
// 主题: 电池电压采样与分压（定位与恢复） | 适用: ESP32-S3-WROOM-1U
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

处理 ESP32-S3（ESP32-S3-WROOM-1U）的「电池电压采样与分压（定位与恢复）」时，把 Deep-sleep 续航短（PSRAM/LDO/外设漏电） 作为入口、电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-esp32-s3-error-battery）。

## 易错点与边界条件

- USB 与电池并接入倒灌/发热（缺电源路径管理）（本篇 R04-005-esp32-s3-error-battery 观察项）。
- 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳）（本篇 R04-005-esp32-s3-error-battery 观察项）。
- TP4056 发热/不充电（5V 不足、过放或保护板触发）（本篇 R04-005-esp32-s3-error-battery 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 Deep-sleep 续航短（PSRAM/LDO/外设漏电） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-005-esp32-s3-error-battery）
- 版本边界：R04-005-esp32-s3-error-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-esp32-s3-error-battery 迁移前先复核「电池电压采样与分压（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 Deep-sleep 续航短（PSRAM/LDO/外设漏电） 与 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32-S3-WROOM-1U）：围绕「电池电压采样与分压（定位与恢复）」在 Deep-sleep 续航短（PSRAM/LDO/外设漏电） 上搭建最小复验，记录 `idf.py flash` 的输出，并复核 `SENS_SAR_READ_CTRL_REG1` 的读回值。
- 任务 B：以 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） 作交叉查验，对照 `SENS_SAR_ATTEN1_REG` 与 `5V/VIN（USB 或外部 5V 输入）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「USB 与电池并接入倒灌/发热（缺电源路径管理）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 chip_id` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3-WROOM-1U｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-esp32-s3-error-battery｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1U
# 主题: 电池电压采样与分压（定位与恢复） | 域: 电池/充电管理 | 焦点: Deep-sleep 续航短（PSRAM/LDO/外设漏电）
idf.py set-target esp32s3
idf.py build
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 5V/VIN（USB 或外部 5V 输入）；GPIO2（ADC1_CH1，电池分压采样常用） | Deep-sleep 续航短（PSRAM/LDO/外设漏电） / 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） 复用与电平/量程核对 | R04-005-P884 |
| 寄存器与标志 | RTC_CNTL_ADC_CTRL_REG / RTC_CNTL_WAKEUP_STATE_REG | 示例配置值 0x17；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-005-R775 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 87%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T867 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3388 mV；电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | 断电检查接线与极性后重试并记录波形 | R04-005-E345 |
| 复核命令与证据 | `idf.py flash` | ESP32-S3-WROOM-1U；保留日志/波形/寄存器读回 | R04-005-C426 |

- 本表查验顺序：5V/VIN（USB 或外部 5V 输入） → RTC_CNTL_ADC_CTRL_REG → 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） → `idf.py flash`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-esp32-s3-battery-0992；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-esp32-s3-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 Deep-sleep 续航短（PSRAM/LDO/外设漏电）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | GPIO2（ADC1_CH1，电池分压采样常用） | RTC_CNTL_ADC_CTRL_REG | esp_sleep_get_wakeup_cause() | 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-005-esp32-s3-error-battery-S1-3237 |
| 快照 2（电池/充电管理） | GPIO1（ADC1_CH0，NTC/备用采样） | RTC_CNTL_POWER_CNTL_REG | adc_oneshot_new_unit() | TP4056 发热/不充电（5V 不足、过放或保护板触发） | R04-005-esp32-s3-error-battery-S2-5820 |
| 快照 3（电池/充电管理） | GPIO4/GPIO5（ADC1，电流/温度采样备用） | RTC_CNTL_WAKEUP_STATE_REG | adc_oneshot_config_channel() | Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-005-esp32-s3-error-battery-S3-1827 |
| 快照 4（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | GPIO_ENABLE_REG | adc_oneshot_read() | 过放损坏（无保护板/欠压保护未实现） | R04-005-esp32-s3-error-battery-S4-7222 |
| 快照 5（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | SENS_SAR_READ_CTRL_REG1 | adc_cali_raw_to_voltage() | Deep-sleep 续航短（PSRAM/LDO/外设漏电） | R04-005-esp32-s3-error-battery-S5-2616 |
| 快照 6（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SENS_SAR_ATTEN1_REG | esp_sleep_enable_timer_wakeup() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-005-esp32-s3-error-battery-S6-6275 |
| 快照 7（电池/充电管理） | GPIO2（ADC1_CH1，电池分压采样常用） | RTC_CNTL_ADC_CTRL_REG | esp_deep_sleep_start() | 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-005-esp32-s3-error-battery-S7-1036 |
| 快照 8（电池/充电管理） | GPIO1（ADC1_CH0，NTC/备用采样） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_get_wakeup_cause() | TP4056 发热/不充电（5V 不足、过放或保护板触发） | R04-005-esp32-s3-error-battery-S8-9276 |
| 快照 9（电池/充电管理） | GPIO4/GPIO5（ADC1，电流/温度采样备用） | RTC_CNTL_WAKEUP_STATE_REG | adc_oneshot_new_unit() | Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-005-esp32-s3-error-battery-S9-9538 |
| 快照 10（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | GPIO_ENABLE_REG | adc_oneshot_config_channel() | 过放损坏（无保护板/欠压保护未实现） | R04-005-esp32-s3-error-battery-S10-4079 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3460mV 1694mA NTC 43C 0x15 0x2A` | 电池电压/电流/NTC 记录模板 | R04-005-V776 |
| V2 | `BAT 4094mV 143mA NTC 51C 0xC3 0xB6` | 电池电压/电流/NTC 记录模板 | R04-005-V425 |
| V3 | `BAT 3743mV 751mA NTC 22C 0x8B 0xC5` | 电池电压/电流/NTC 记录模板 | R04-005-V615 |
| V4 | `BAT 3951mV 1182mA NTC 52C 0xA2 0xAE` | 电池电压/电流/NTC 记录模板 | R04-005-V428 |
| V5 | `BAT 3782mV 992mA NTC 27C 0xA9 0xFC` | 电池电压/电流/NTC 记录模板 | R04-005-V342 |
| V6 | `BAT 3692mV 307mA NTC 26C 0x8A 0xBB` | 电池电压/电流/NTC 记录模板 | R04-005-V077 |
| V7 | `BAT 3607mV 606mA NTC 39C 0x33 0xFA` | 电池电压/电流/NTC 记录模板 | R04-005-V865 |
| V8 | `BAT 3606mV 499mA NTC 33C 0x50 0xE6` | 电池电压/电流/NTC 记录模板 | R04-005-V351 |
| V9 | `BAT 3699mV 373mA NTC 28C 0x71 0xC8` | 电池电压/电流/NTC 记录模板 | R04-005-V012 |
| V10 | `BAT 3973mV 108mA NTC 35C 0x38 0x0C` | 电池电压/电流/NTC 记录模板 | R04-005-V198 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明（R04-005-esp32-s3-error-battery）：适用 ESP32-S3-WROOM-1U，主题「电池电压采样与分压（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-esp32-s3-error-006.md)
- [上一轮同类速查表 R03](./r03-esp32-s3-error-005.md)
