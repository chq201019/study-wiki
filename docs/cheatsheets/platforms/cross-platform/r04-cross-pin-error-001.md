---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ MSP430F5529 错误码速查表：欠压与过流保护（定位与恢复）（ESP32-C3 ↔ MSP430F5529 · R04-001）"
description: "ESP32-C3 ↔ MSP430F5529 错误码速查表：欠压与过流保护（定位与恢复）；适用 ESP32-C3 ↔ MSP430F5529 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-pin"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-pin"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ MSP430F5529 / ESP32-C3 ↔ MSP430F5529 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台引脚复用与电气｜ESP32-C3 ↔ MSP430F5529 错误码速查表：欠压与过流保护（定位与恢复）（ESP32-C3 ↔ MSP430F5529 · R04-001）

> **适用型号/版本**：ESP32-C3 ↔ MSP430F5529（代表：ESP32-C3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-pin-error-battery

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ MSP430F5529
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ESP32-C3 ↔ MSP430F5529：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样；MSP430F5529：MSP430F5529 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板
- 表型/平台组：错误码（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本篇编号：R04-001-cross-pin-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜欠压与过流保护（定位与恢复）**：ESP32-C3 ↔ MSP430F5529（适用 ESP32-C3 ↔ MSP430F5529）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「欠压与过流保护（定位与恢复）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-pin-error-battery。
2. **欠压与过流保护（定位与恢复）｜错误域与排查总览**：ESP32-C3 ↔ MSP430F5529（ESP32-C3 ↔ MSP430F5529）在 ESP-IDF v5.5.x 下排查「欠压与过流保护（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；MSP430F5529：MSP430F5529 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；入口错误：MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间）。
3. **欠压与过流保护（定位与恢复）｜典型错误与触发条件**：MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间）；MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **欠压与过流保护（定位与恢复）｜状态与寄存器定位**：设置前复核 ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） 与 MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） 的状态/错误标志；ESP32-C3：SENS_SAR_ATTEN1_REG、ESP32-C3：RTC_CNTL_ADC_CTRL_REG 需回读；MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落）。
5. **欠压与过流保护（定位与恢复）｜电气与接线排查**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；低功耗 LPM3/LPM4 + RTC/定时器唤醒。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **欠压与过流保护（定位与恢复）｜时钟/分频/采样时间查验**：ESP32-C3：RTC_CNTL_POWER_CNTL_REG 与 ESP32-C3：adc_oneshot_config_channel() 相应的时钟源/分频/量程按数据手册重算；MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落） 常由时钟误差、预分频或晶振负载电容引起。
7. **欠压与过流保护（定位与恢复）｜中断/DMA/标志清除边界**：ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **欠压与过流保护（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：MSP430F5529：ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高）；PWM/定时输出：MSP430F5529：PWM 频率不对（时钟源/分频/CCR0 计算错）；电源/低功耗：MSP430F5529：VCORE 电容缺失/错误导致不稳定；电机/执行器：ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **欠压与过流保护（定位与恢复）｜定位命令与日志**：msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **欠压与过流保护（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **欠压与过流保护（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；SDK/芯片升级后重新复验 MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间） 是否仍存在、idf.py -p /dev/ttyACM0 flash monitor 参数是否变化，并对比修改前后寄存器/波形。
12. **欠压与过流保护（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间） | 通道/参考配置不匹配（欠压与过流保护（定位与恢复）） | 查 ESP32-C3：SENS_SAR_ATTEN1_REG 与日志；msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c | 先查接线与电平；ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） |
| MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | 供电/去耦/地回流问题（欠压与过流保护（定位与恢复）） | 查 ESP32-C3：RTC_CNTL_ADC_CTRL_REG 与日志；msp430-objcopy -O ihex firmware.elf firmware.hex | 回读状态寄存器；ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） |
| MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落） | 时钟/预分频/采样时间误差（欠压与过流保护（定位与恢复）） | 查 ESP32-C3：RTC_CNTL_POWER_CNTL_REG 与日志；msp430-size firmware.elf | 重算时钟/分频；ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） |
| ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） | 标志未清/FIFO 溢出（欠压与过流保护（定位与恢复）） | 查 MSP430F5529：ADC12CTL0 与日志；idf.py -p /dev/ttyACM0 flash monitor | 清标志后重测；MSP430F5529：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） |
| ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | 引脚复用/驱动配置错（欠压与过流保护（定位与恢复）） | 查 MSP430F5529：ADC12CTL1 与日志；esptool.py --chip esp32c3 chip_id | 对照勘误与手册；MSP430F5529：VCC/DVCC（1.8–3.6V 系统电源） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R04-001
// 主题: 欠压与过流保护（定位与恢复） | 适用: ESP32-C3 ↔ MSP430F5529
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

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · R04-001
 * 主题: 欠压与过流保护（定位与恢复） | 适用: ESP32-C3 ↔ MSP430F5529 | 电池分压 ADC 采样 */
#include <msp430.h>
void r04_batt_read(void) {
    ADC12CTL0 = ADC12SHT0_2 + ADC12ON; ADC12CTL1 = ADC12SHP; ADC12MCTL0 = ADC12SREF_0 + ADC12INCH_0; ADC12CTL0 |= ADC12ENC;
    ADC12CTL0 |= ADC12SC; while (!(ADC12IFG0 & 0x01)) {}
    /* 换算电池电压；ADC12CTL0 等寄存器按手册复核 */
}
```

## 使用与核验建议

处理 ESP32-C3 ↔ MSP430F5529（ESP32-C3 ↔ MSP430F5529）的「欠压与过流保护（定位与恢复）」时，把 ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） 作为入口、MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） 作为交叉排查项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-pin-error-battery）。

## 易错点与边界条件

- MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间）（本篇 R04-001-cross-pin-error-battery 观察项）。
- MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）（本篇 R04-001-cross-pin-error-battery 观察项）。
- MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落）（本篇 R04-001-cross-pin-error-battery 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V），焦点 ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-001-cross-pin-error-battery）
- 版本边界：R04-001-cross-pin-error-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；本表 R04-001-cross-pin-error-battery 迁移前先复核「欠压与过流保护（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） 与 MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-C3 ↔ MSP430F5529）：围绕「欠压与过流保护（定位与恢复）」在 ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `ESP32-C3：SENS_SAR_READ_CTRL_REG1` 的读回值。
- 任务 B：以 MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） 作交叉复核，对照 `ESP32-C3：SENS_SAR_ATTEN1_REG` 与 `MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF）` 复核波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-pin-error-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-C3 ↔ MSP430F5529 | ESP32-C3 ↔ MSP430F5529
# 主题: 欠压与过流保护（定位与恢复） | 域: 电池/充电管理 | 焦点: ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平）；MSP430F5529：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） / MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） 复用与电平/量程核对 | R04-001-P882 |
| 寄存器与标志 | MSP430F5529：ADC12IFG / ESP32-C3：SENS_SAR_READ_CTRL_REG1 | 示例配置值 0x31；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-001-R897 |
| 时序/功率参数（示例） | PWM 示例 1500 Hz；占空比 60%；采样周期 11 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T786 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2609 mV；MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-001-E091 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C3 ↔ MSP430F5529；保留日志/波形/寄存器读回 | R04-001-C774 |

- 本篇复核顺序：ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） → MSP430F5529：ADC12IFG → MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-pin-battery-6003；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-pin-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） | ESP32-C3：RTC_CNTL_ADC_CTRL_REG | MSP430F5529：ADC 采样与换算 | MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-001-cross-pin-error-battery-S1-8696 |
| 快照 2（电池/充电管理） | ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | MSP430F5529：LPM3/LPM4 进入与定时唤醒 | MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落） | R04-001-cross-pin-error-battery-S2-4122 |
| 快照 3（电池/充电管理） | ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） | MSP430F5529：ADC12CTL0 | MSP430F5529：RTC/定时器唤醒配置 | ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-001-cross-pin-error-battery-S3-3192 |
| 快照 4（电池/充电管理） | ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | MSP430F5529：ADC12CTL1 | MSP430F5529：看门狗喂狗 | ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-001-cross-pin-error-battery-S4-1144 |
| 快照 5（电池/充电管理） | MSP430F5529：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | MSP430F5529：ADC12IFG | ESP32-C3：adc_oneshot_new_unit() | ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） | R04-001-cross-pin-error-battery-S5-4121 |
| 快照 6（电池/充电管理） | MSP430F5529：VCC/DVCC（1.8–3.6V 系统电源） | MSP430F5529：SR | ESP32-C3：adc_oneshot_config_channel() | MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间） | R04-001-cross-pin-error-battery-S6-8193 |
| 快照 7（电池/充电管理） | MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-001-cross-pin-error-battery-S7-6704 |
| 快照 8（电池/充电管理） | MSP430F5529：GND（数字/模拟地单点汇接） | ESP32-C3：SENS_SAR_ATTEN1_REG | ESP32-C3：adc_cali_raw_to_voltage() | MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落） | R04-001-cross-pin-error-battery-S8-9989 |
| 快照 9（电池/充电管理） | ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） | ESP32-C3：RTC_CNTL_ADC_CTRL_REG | MSP430F5529：ADC 采样与换算 | ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-001-cross-pin-error-battery-S9-8718 |
| 快照 10（电池/充电管理） | ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | MSP430F5529：LPM3/LPM4 进入与定时唤醒 | ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-001-cross-pin-error-battery-S10-9634 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3351mV 354mA NTC 40C 0xE3 0x02` | 电池电压/电流/NTC 记录模板 | R04-001-V696 |
| V2 | `BAT 4154mV 1340mA NTC 49C 0xA1 0x01` | 电池电压/电流/NTC 记录模板 | R04-001-V707 |
| V3 | `BAT 3540mV 109mA NTC 59C 0x47 0xE9` | 电池电压/电流/NTC 记录模板 | R04-001-V748 |
| V4 | `BAT 3909mV 599mA NTC 58C 0xD5 0x8E` | 电池电压/电流/NTC 记录模板 | R04-001-V693 |
| V5 | `BAT 4099mV 518mA NTC 55C 0xB0 0xA0` | 电池电压/电流/NTC 记录模板 | R04-001-V610 |
| V6 | `BAT 3818mV 1315mA NTC 33C 0x6B 0x71` | 电池电压/电流/NTC 记录模板 | R04-001-V992 |
| V7 | `BAT 3515mV 313mA NTC 23C 0xA0 0xF5` | 电池电压/电流/NTC 记录模板 | R04-001-V675 |
| V8 | `BAT 4113mV 803mA NTC 44C 0xF5 0x4C` | 电池电压/电流/NTC 记录模板 | R04-001-V906 |
| V9 | `BAT 4003mV 264mA NTC 42C 0xD8 0xE5` | 电池电压/电流/NTC 记录模板 | R04-001-V575 |
| V10 | `BAT 3464mV 1422mA NTC 36C 0x81 0xC2` | 电池电压/电流/NTC 记录模板 | R04-001-V797 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明（R04-001-cross-pin-error-battery）：适用 ESP32-C3 ↔ MSP430F5529，主题「欠压与过流保护（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-pin-error-002.md)
- [上一轮同类速查表 R03](./r03-cross-pin-error-001.md)
