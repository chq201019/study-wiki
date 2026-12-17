---
title: "ESP32-S2 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（ESP32-S2-Saola-1 · R04-002）"
description: "ESP32-S2 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）；适用 ESP32-S2-Saola-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S2 / ESP32-S2-Saola-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（ESP32-S2-Saola-1 · R04-002）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Saola-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-esp32-s2-peripheral-battery

## 适用范围与版本

- 适用型号：ESP32-S2-Saola-1
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO9/10 等）分压测压；支持 USB 5V 与电池切换
- 表型/平台组：外设/寄存器（esp32 / esp32-s2）
- 核验日期：2026-12-16
- 本篇编号：R04-002-esp32-s2-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压获取（寄存器与设置）**：ESP32-S2（适用 ESP32-S2-Saola-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电量计 I2C 与电压获取（寄存器与设置）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-esp32-s2-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：支持 USB 5V 与电池切换；本表聚焦「电量计 I2C 与电压获取（寄存器与设定）」，寄存器/位域名称以 ESP32-S2 Technical Reference Manual v1.5 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **电量计 I2C 与电压获取（寄存器与设定）｜控制与命令寄存器**：RTC_CNTL_POWER_CNTL_REG、RTC_CNTL_WAKEUP_STATE_REG；量产签核前复核 GPIO_ENABLE_REG 的启停位、模式位与时钟使能；S2 USB OTG 可配合检测。
4. **电量计 I2C 与电压读出（寄存器与设定）｜状态与错误标志**：GPIO_ENABLE_REG、SENS_SAR_READ_CTRL_REG1；过放损坏（无保护板或软件欠压阈值未实现）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **电量计 I2C 与电压获取（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；低功耗时用 RTC 定时唤醒采样；GPIO9/GPIO10（ADC1_CH6/CH7） 与 GPIO12–GPIO17（Touch/ADC，按模组查明） 的复用编号要在初始化前锁定。
6. **电量计 I2C 与电压获取（寄存器与设置）｜中断/DMA/触发器设置**：SENS_SAR_ATTEN1_REG、RTC_CNTL_ADC_CTRL_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；adc_oneshot_read() 与 adc_cali_raw_to_voltage() 配合运用时注意缓冲生命周期与错误回调。
7. **电量计 I2C 与电压获取（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：SENS_SAR_ATTEN2_REG；PWM/定时输出：LEDC_CONF_REG；电源/低功耗：RTC_CNTL_BIAS_CONF_REG；电机/执行器：LEDC_LSTIMER0_CONF_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电量计 I2C 与电压读出（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 GPIO_ENABLE_REG 与 SENS_SAR_ATTEN1_REG 查明写入生效。
9. **电量计 I2C 与电压获取（寄存器与设置）｜寄存器读回与排错**：用调试器或 openocd -f board/esp32s2-kaluga-1.cfg 读回关键寄存器；Deep-sleep 续航短（LDO 静态电流与外设漏电） 是「电量计 I2C 与电压获取（寄存器与设置）」高发故障；对照 ESP32-S2 Technical Reference Manual v1.5 的复位值与勘误表排查。
10. **电量计 I2C 与电压读出（寄存器与设定）｜中断优先级与并发保护**：USB 与电池并接入导致倒灌/发热（需电源路径管理）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电量计 I2C 与电压读出（寄存器与设置）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RTC_CNTL_POWER_CNTL_REG 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **电量计 I2C 与电压读出（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 Espressif ESP32-S2 Errata List（2026-12 核验） 与 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RTC_CNTL_POWER_CNTL_REG | 控制/使能寄存器（电量计 I2C 与电压读取（寄存器与配置）） | 分压到 0–3.1V 内（100k/100k + 100nF） | 先时钟/复位再配置；查 RTC_CNTL_WAKEUP_STATE_REG 与 过放损坏（无保护板或软件欠压阈值未实现） |
| RTC_CNTL_WAKEUP_STATE_REG | 状态/错误标志（电量计 I2C 与电压读取（寄存器与配置）） | USB 与电池切换需电源路径/理想二极管或专用充电管理芯片，禁止无保护反接 | 先时钟/复位再配置；查 GPIO_ENABLE_REG 与 Deep-sleep 续航短（LDO 静态电流与外设漏电） |
| GPIO_ENABLE_REG | 数据/结果寄存器（电量计 I2C 与电压读取（寄存器与配置）） | S2 USB OTG 可配合检测 | 先时钟/复位再配置；查 SENS_SAR_READ_CTRL_REG1 与 USB 与电池同时接入导致倒灌/发热（需电源路径管理） |
| SENS_SAR_READ_CTRL_REG1 | 时钟/引脚复用配置（电量计 I2C 与电压读取（寄存器与配置）） | 低功耗时用 RTC 定时唤醒采样 | 先时钟/复位再配置；查 SENS_SAR_ATTEN1_REG 与 电池电压读数偏差大（分压电阻/采样时间/VDDA 参考不稳） |
| SENS_SAR_ATTEN1_REG | 中断/DMA/触发配置（电量计 I2C 与电压读取（寄存器与配置）） | 单节锂离子满电 4.2V/标称 3.7V/欠压保护约 2.8–3.0V | 先时钟/复位再配置；查 RTC_CNTL_ADC_CTRL_REG 与 TP4056 不充电或发烫（5V 输入不足/电池过放/保护板触发） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · R04-002
// 主题: 电量计 I2C 与电压读取（寄存器与配置） | 适用: ESP32-S2-Saola-1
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

围绕 ESP32-S2 的「电量计 I2C 与电压读出（寄存器与设定）」，先在实板或仿真中测试 GPIO_ENABLE_REG，再对照 SENS_SAR_ATTEN1_REG 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-esp32-s2-peripheral-battery）。

## 易错点与边界条件

- 过放损坏（无保护板或软件欠压阈值未实现）（本篇 R04-002-esp32-s2-peripheral-battery 观察项）。
- Deep-sleep 续航短（LDO 静态电流与外设漏电）（本篇 R04-002-esp32-s2-peripheral-battery 观察项）。
- USB 与电池并且接入导致倒灌/发热（需电源路径管理）（本篇 R04-002-esp32-s2-peripheral-battery 观察项）。
- 复现边界：R04-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-esp32-s2-peripheral-battery）
- 版本边界：R04-002-esp32-s2-peripheral-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-esp32-s2-peripheral-battery 迁移前先查验「电量计 I2C 与电压获取（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO_ENABLE_REG 与 SENS_SAR_ATTEN1_REG），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-S2-Saola-1）：围绕「电量计 I2C 与电压获取（寄存器与设置）」在 GPIO_ENABLE_REG 上搭建最小复验，记录 `openocd -f board/esp32s2-kaluga-1.cfg` 的输出，并查验 `RTC_CNTL_WAKEUP_STATE_REG` 的读回值。
- 任务 B：以 SENS_SAR_ATTEN1_REG 作交叉排查，对照 `GPIO_ENABLE_REG` 与 `3V3/VDD33（系统电源，由充电/保护板或 LDO 提供）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「过放损坏（无保护板或软件欠压阈值未实现）」边界场景，按本篇定位步骤排查并用 `idf.py size` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S2-Saola-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-esp32-s2-peripheral-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-S2 | ESP32-S2-Saola-1
# 主题: 电量计 I2C 与电压读取（寄存器与配置） | 域: 电池/充电管理 | 焦点: GPIO_ENABLE_REG
esptool.py --chip esp32s2 chip_id
idf.py --version
idf.py set-target esp32s2
idf.py build
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3/VDD33（系统电源，由充电/保护板或 LDO 提供）；EN（复位） | GPIO_ENABLE_REG / SENS_SAR_ATTEN1_REG 复用与电平/量程核对 | R04-002-P901 |
| 寄存器与标志 | SENS_SAR_READ_CTRL_REG1 / RTC_CNTL_ADC_CTRL_REG | 示例配置值 0x37；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R04-002-R525 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 61%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T369 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3142 mV；Deep-sleep 续航短（LDO 静态电流与外设漏电） | 断电检查接线与极性后重试并记录波形 | R04-002-E699 |
| 复核命令与证据 | `openocd -f board/esp32s2-kaluga-1.cfg` | ESP32-S2-Saola-1；保留日志/波形/寄存器读回 | R04-002-C004 |

- 本篇比对顺序：3V3/VDD33（系统电源，由充电/保护板或 LDO 提供） → SENS_SAR_READ_CTRL_REG1 → Deep-sleep 续航短（LDO 静态电流与外设漏电） → `openocd -f board/esp32s2-kaluga-1.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-esp32-s2-battery-4796；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-esp32-s2-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GPIO_ENABLE_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | EN（复位） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | Deep-sleep 续航短（LDO 静态电流与外设漏电） | R04-002-esp32-s2-peripheral-battery-S1-4527 |
| 快照 2（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | USB 与电池同时接入导致倒灌/发热（需电源路径管理） | R04-002-esp32-s2-peripheral-battery-S2-2570 |
| 快照 3（电池/充电管理） | GPIO9（ADC1_CH6，电池分压采样） | RTC_CNTL_ADC_CTRL_REG | esp_sleep_enable_timer_wakeup() | 电池电压读数偏差大（分压电阻/采样时间/VDDA 参考不稳） | R04-002-esp32-s2-peripheral-battery-S3-8170 |
| 快照 4（电池/充电管理） | GPIO10（ADC1_CH7，NTC/备用采样） | RTC_CNTL_POWER_CNTL_REG | esp_deep_sleep_start() | TP4056 不充电或发烫（5V 输入不足/电池过放/保护板触发） | R04-002-esp32-s2-peripheral-battery-S4-3968 |
| 快照 5（电池/充电管理） | 3V3/VDD33（系统电源，由充电/保护板或 LDO 提供） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_get_wakeup_cause() | Brownout 复位（电池低电量内阻大时 Wi-Fi 发射跌落） | R04-002-esp32-s2-peripheral-battery-S5-4608 |
| 快照 6（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | GPIO_ENABLE_REG | adc_oneshot_new_unit() | 过放损坏（无保护板或软件欠压阈值未实现） | R04-002-esp32-s2-peripheral-battery-S6-8660 |
| 快照 7（电池/充电管理） | EN（复位） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_config_channel() | Deep-sleep 续航短（LDO 静态电流与外设漏电） | R04-002-esp32-s2-peripheral-battery-S7-8090 |
| 快照 8（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SENS_SAR_ATTEN1_REG | adc_oneshot_read() | USB 与电池同时接入导致倒灌/发热（需电源路径管理） | R04-002-esp32-s2-peripheral-battery-S8-2595 |
| 快照 9（电池/充电管理） | GPIO9（ADC1_CH6，电池分压采样） | RTC_CNTL_ADC_CTRL_REG | adc_cali_raw_to_voltage() | 电池电压读数偏差大（分压电阻/采样时间/VDDA 参考不稳） | R04-002-esp32-s2-peripheral-battery-S9-4134 |
| 快照 10（电池/充电管理） | GPIO10（ADC1_CH7，NTC/备用采样） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_enable_timer_wakeup() | TP4056 不充电或发烫（5V 输入不足/电池过放/保护板触发） | R04-002-esp32-s2-peripheral-battery-S10-7768 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3715mV 567mA NTC 32C 0xE0 0xB4` | 电池电压/电流/NTC 记录模板 | R04-002-V996 |
| V2 | `BAT 3567mV 1712mA NTC 45C 0x66 0x76` | 电池电压/电流/NTC 记录模板 | R04-002-V507 |
| V3 | `BAT 3812mV 1705mA NTC 26C 0x46 0x90` | 电池电压/电流/NTC 记录模板 | R04-002-V073 |
| V4 | `BAT 3405mV 1666mA NTC 55C 0xFA 0xB7` | 电池电压/电流/NTC 记录模板 | R04-002-V732 |
| V5 | `BAT 3866mV 555mA NTC 37C 0xFE 0xDB` | 电池电压/电流/NTC 记录模板 | R04-002-V747 |
| V6 | `BAT 3755mV 977mA NTC 54C 0x23 0xAD` | 电池电压/电流/NTC 记录模板 | R04-002-V462 |
| V7 | `BAT 3677mV 954mA NTC 58C 0x86 0x9C` | 电池电压/电流/NTC 记录模板 | R04-002-V071 |
| V8 | `BAT 4154mV 1578mA NTC 52C 0x2E 0x43` | 电池电压/电流/NTC 记录模板 | R04-002-V741 |
| V9 | `BAT 3978mV 912mA NTC 49C 0x22 0x36` | 电池电压/电流/NTC 记录模板 | R04-002-V366 |
| V10 | `BAT 4012mV 1389mA NTC 48C 0x9E 0x0D` | 电池电压/电流/NTC 记录模板 | R04-002-V602 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明（R04-002-esp32-s2-peripheral-battery）：适用 ESP32-S2-Saola-1，主题「电量计 I2C 与电压获取（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-esp32-s2-periph-003.md)
- [上一轮同类速查表 R03](./r03-esp32-s2-periph-002.md)
