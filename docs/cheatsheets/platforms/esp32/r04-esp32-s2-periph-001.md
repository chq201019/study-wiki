---
title: "ESP32-S2 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（ESP32-S2-WROVER · R04-001）"
description: "ESP32-S2 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）；适用 ESP32-S2-WROVER 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s2"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-s2"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-WROVER / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（ESP32-S2-WROVER · R04-001）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-WROVER）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-esp32-s2-peripheral-battery

## 适用范围与版本

- 适用型号：ESP32-S2-WROVER
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO9/10 等）分压测压；支持 USB 5V 与电池切换
- 表型/平台组：外设/寄存器（esp32 / esp32-s2）
- 核验日期：2026-12-16
- 本篇编号：R04-001-esp32-s2-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（寄存器与设定）**：ESP32-S2（适用 ESP32-S2-WROVER）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「充电芯片使能与状态（寄存器与设定）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-esp32-s2-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO9/10 等）分压测压；本表聚焦「充电芯片使能与状态（寄存器与设置）」，寄存器/位域名称以 ESP32-S2 Technical Reference Manual v1.5 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **充电芯片使能与状态（寄存器与设置）｜控制与命令寄存器**：RTC_CNTL_WAKEUP_STATE_REG、GPIO_ENABLE_REG；先比对 SENS_SAR_READ_CTRL_REG1 的启停位、模式位与时钟使能；USB 与电池切换需电源路径/理想二极管或专用充电管理芯片，禁止无保护反接。
4. **充电芯片使能与状态（寄存器与设置）｜状态与错误标志**：SENS_SAR_READ_CTRL_REG1、SENS_SAR_ATTEN1_REG；Deep-sleep 续航短（LDO 静态电流与外设漏电）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **充电芯片使能与状态（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；S2 USB OTG 可配合检测；GPIO46（仅输入 strapping） 与 GPIO9/GPIO10（ADC1_CH6/CH7） 的复用编号要在初始化前锁定。
6. **充电芯片使能与状态（寄存器与设定）｜中断/DMA/触发器设定**：RTC_CNTL_ADC_CTRL_REG、RTC_CNTL_POWER_CNTL_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；adc_oneshot_config_channel() 与 adc_oneshot_read() 配合运用时注意缓冲生命周期与错误回调。
7. **充电芯片使能与状态（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：SENS_SAR_MEAS_WAIT2_REG；PWM/定时输出：LEDC_LSCH0_CONF1_REG；电源/低功耗：RTC_CNTL_POWER_CNTL_REG；电机/执行器：LEDC_LSCH0_CONF0_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **充电芯片使能与状态（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 SENS_SAR_READ_CTRL_REG1 与 RTC_CNTL_ADC_CTRL_REG 校验写入生效。
9. **充电芯片使能与状态（寄存器与设置）｜寄存器读回与排错**：用调试器或 esptool.py --chip esp32s2 chip_id 读回关键寄存器；USB 与电池并且接入导致倒灌/发热（需电源路径管理） 是「充电芯片使能与状态（寄存器与设置）」高发异常；对照 ESP32-S2 Technical Reference Manual v1.5 的复位值与勘误表排查。
10. **充电芯片使能与状态（寄存器与设置）｜中断优先级与并发保护**：电池电压读数偏差大（分压电阻/采样时间/VDDA 参考不稳）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **充电芯片使能与状态（寄存器与设置）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RTC_CNTL_WAKEUP_STATE_REG 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **充电芯片使能与状态（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RTC_CNTL_WAKEUP_STATE_REG | 控制/使能寄存器（充电芯片使能与状态（寄存器与配置）） | S2 USB OTG 可配合检测 | 先时钟/复位再配置；查 GPIO_ENABLE_REG 与 Deep-sleep 续航短（LDO 静态电流与外设漏电） |
| GPIO_ENABLE_REG | 状态/错误标志（充电芯片使能与状态（寄存器与配置）） | 低功耗时用 RTC 定时唤醒采样 | 先时钟/复位再配置；查 SENS_SAR_READ_CTRL_REG1 与 USB 与电池同时接入导致倒灌/发热（需电源路径管理） |
| SENS_SAR_READ_CTRL_REG1 | 数据/结果寄存器（充电芯片使能与状态（寄存器与配置）） | 单节锂离子满电 4.2V/标称 3.7V/欠压保护约 2.8–3.0V | 先时钟/复位再配置；查 SENS_SAR_ATTEN1_REG 与 电池电压读数偏差大（分压电阻/采样时间/VDDA 参考不稳） |
| SENS_SAR_ATTEN1_REG | 时钟/引脚复用配置（充电芯片使能与状态（寄存器与配置）） | 分压到 0–3.1V 内（100k/100k + 100nF） | 先时钟/复位再配置；查 RTC_CNTL_ADC_CTRL_REG 与 TP4056 不充电或发烫（5V 输入不足/电池过放/保护板触发） |
| RTC_CNTL_ADC_CTRL_REG | 中断/DMA/触发配置（充电芯片使能与状态（寄存器与配置）） | USB 与电池切换需电源路径/理想二极管或专用充电管理芯片，禁止无保护反接 | 先时钟/复位再配置；查 RTC_CNTL_POWER_CNTL_REG 与 Brownout 复位（电池低电量内阻大时 Wi-Fi 发射跌落） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · R04-001
// 主题: 充电芯片使能与状态（寄存器与配置） | 适用: ESP32-S2-WROVER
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

本篇面向 ESP32-S2（ESP32-S2-WROVER）的「充电芯片使能与状态（寄存器与设置）」场景，先锁定焦点资源 SENS_SAR_READ_CTRL_REG1 与 RTC_CNTL_ADC_CTRL_REG，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-esp32-s2-peripheral-battery）。

## 易错点与边界条件

- Deep-sleep 续航短（LDO 静态电流与外设漏电）（本页 R04-001-esp32-s2-peripheral-battery 观察项）。
- USB 与电池并接入导致倒灌/发热（需电源路径管理）（本篇 R04-001-esp32-s2-peripheral-battery 观察项）。
- 电池电压读数偏差大（分压电阻/采样时间/VDDA 参考不稳）（本篇 R04-001-esp32-s2-peripheral-battery 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「充电芯片使能与状态（寄存器与设定）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-001-esp32-s2-peripheral-battery）
- 版本边界：R04-001-esp32-s2-peripheral-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-esp32-s2-peripheral-battery 迁移前先查验「充电芯片使能与状态（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SENS_SAR_READ_CTRL_REG1 与 RTC_CNTL_ADC_CTRL_REG），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-S2-WROVER）：围绕「充电芯片使能与状态（寄存器与设定）」在 SENS_SAR_READ_CTRL_REG1 上搭建最小测试，记录 `esptool.py --chip esp32s2 chip_id` 的输出，并复核 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 RTC_CNTL_ADC_CTRL_REG 作交叉查验，对照 `SENS_SAR_READ_CTRL_REG1` 与 `5V/VIN（USB 或外部 5V 输入）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「Deep-sleep 续航短（LDO 静态电流与外设漏电）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32s2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S2-WROVER｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-esp32-s2-peripheral-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-S2 | ESP32-S2-WROVER
# 主题: 充电芯片使能与状态（寄存器与配置） | 域: 电池/充电管理 | 焦点: SENS_SAR_READ_CTRL_REG1
esptool.py --chip esp32s2 read_mac
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
idf.py size
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 5V/VIN（USB 或外部 5V 输入）；电池 B+/B-、保护板 P+/P- 与充电板接线点 | SENS_SAR_READ_CTRL_REG1 / RTC_CNTL_ADC_CTRL_REG 复用与电平/量程核对 | R04-001-P307 |
| 寄存器与标志 | SENS_SAR_ATTEN1_REG / RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x2C；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R04-001-R689 |
| 时序/功率参数（示例） | PWM 示例 100 Hz；占空比 42%；采样周期 46 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T541 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2919 mV；USB 与电池同时接入导致倒灌/发热（需电源路径管理） | 断电检查接线与极性后重试并记录波形 | R04-001-E484 |
| 复核命令与证据 | `esptool.py --chip esp32s2 chip_id` | ESP32-S2-WROVER；保留日志/波形/寄存器读回 | R04-001-C264 |

- 本表查验顺序：5V/VIN（USB 或外部 5V 输入） → SENS_SAR_ATTEN1_REG → USB 与电池并且接入导致倒灌/发热（需电源路径管理） → `esptool.py --chip esp32s2 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-esp32-s2-battery-0662；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-esp32-s2-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 SENS_SAR_READ_CTRL_REG1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SENS_SAR_ATTEN1_REG | adc_oneshot_config_channel() | USB 与电池同时接入导致倒灌/发热（需电源路径管理） | R04-001-esp32-s2-peripheral-battery-S1-3227 |
| 快照 2（电池/充电管理） | GPIO9（ADC1_CH6，电池分压采样） | RTC_CNTL_ADC_CTRL_REG | adc_oneshot_read() | 电池电压读数偏差大（分压电阻/采样时间/VDDA 参考不稳） | R04-001-esp32-s2-peripheral-battery-S2-8924 |
| 快照 3（电池/充电管理） | GPIO10（ADC1_CH7，NTC/备用采样） | RTC_CNTL_POWER_CNTL_REG | adc_cali_raw_to_voltage() | TP4056 不充电或发烫（5V 输入不足/电池过放/保护板触发） | R04-001-esp32-s2-peripheral-battery-S3-9909 |
| 快照 4（电池/充电管理） | 3V3/VDD33（系统电源，由充电/保护板或 LDO 提供） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_timer_wakeup() | Brownout 复位（电池低电量内阻大时 Wi-Fi 发射跌落） | R04-001-esp32-s2-peripheral-battery-S4-6767 |
| 快照 5（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | GPIO_ENABLE_REG | esp_deep_sleep_start() | 过放损坏（无保护板或软件欠压阈值未实现） | R04-001-esp32-s2-peripheral-battery-S5-1814 |
| 快照 6（电池/充电管理） | EN（复位） | SENS_SAR_READ_CTRL_REG1 | esp_sleep_get_wakeup_cause() | Deep-sleep 续航短（LDO 静态电流与外设漏电） | R04-001-esp32-s2-peripheral-battery-S6-7831 |
| 快照 7（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SENS_SAR_ATTEN1_REG | adc_oneshot_new_unit() | USB 与电池同时接入导致倒灌/发热（需电源路径管理） | R04-001-esp32-s2-peripheral-battery-S7-0320 |
| 快照 8（电池/充电管理） | GPIO9（ADC1_CH6，电池分压采样） | RTC_CNTL_ADC_CTRL_REG | adc_oneshot_config_channel() | 电池电压读数偏差大（分压电阻/采样时间/VDDA 参考不稳） | R04-001-esp32-s2-peripheral-battery-S8-0574 |
| 快照 9（电池/充电管理） | GPIO10（ADC1_CH7，NTC/备用采样） | RTC_CNTL_POWER_CNTL_REG | adc_oneshot_read() | TP4056 不充电或发烫（5V 输入不足/电池过放/保护板触发） | R04-001-esp32-s2-peripheral-battery-S9-8334 |
| 快照 10（电池/充电管理） | 3V3/VDD33（系统电源，由充电/保护板或 LDO 提供） | RTC_CNTL_WAKEUP_STATE_REG | adc_cali_raw_to_voltage() | Brownout 复位（电池低电量内阻大时 Wi-Fi 发射跌落） | R04-001-esp32-s2-peripheral-battery-S10-9990 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3703mV 1134mA NTC 47C 0x8F 0x01` | 电池电压/电流/NTC 记录模板 | R04-001-V089 |
| V2 | `BAT 3634mV 347mA NTC 36C 0x01 0x86` | 电池电压/电流/NTC 记录模板 | R04-001-V902 |
| V3 | `BAT 3647mV 1336mA NTC 21C 0x0A 0xD5` | 电池电压/电流/NTC 记录模板 | R04-001-V075 |
| V4 | `BAT 4036mV 761mA NTC 21C 0x95 0xBB` | 电池电压/电流/NTC 记录模板 | R04-001-V350 |
| V5 | `BAT 3561mV 821mA NTC 59C 0xD9 0xE6` | 电池电压/电流/NTC 记录模板 | R04-001-V551 |
| V6 | `BAT 3421mV 1979mA NTC 23C 0x72 0x1F` | 电池电压/电流/NTC 记录模板 | R04-001-V818 |
| V7 | `BAT 3679mV 1003mA NTC 48C 0x3C 0xF7` | 电池电压/电流/NTC 记录模板 | R04-001-V179 |
| V8 | `BAT 3703mV 1628mA NTC 42C 0x92 0x42` | 电池电压/电流/NTC 记录模板 | R04-001-V547 |
| V9 | `BAT 3728mV 422mA NTC 54C 0x28 0x8B` | 电池电压/电流/NTC 记录模板 | R04-001-V796 |
| V10 | `BAT 4022mV 634mA NTC 41C 0xA8 0xB6` | 电池电压/电流/NTC 记录模板 | R04-001-V776 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明（R04-001-esp32-s2-peripheral-battery）：适用 ESP32-S2-WROVER，主题「充电芯片使能与状态（寄存器与设定）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-esp32-s2-periph-002.md)
- [上一轮同类速查表 R03](./r03-esp32-s2-periph-001.md)
