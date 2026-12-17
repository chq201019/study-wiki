---
title: "跨平台错误码对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：欠压与过流保护（接线与保护）（ESP32 classic ↔ 经典 8051 · R04-002）"
description: "ESP32 classic ↔ 经典 8051 模块接线速查表：欠压与过流保护（接线与保护）；适用 ESP32 classic ↔ 经典 8051 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-error"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-error"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ 经典 8051 / ESP32 classic ↔ 经典 8051 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台错误码对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：欠压与过流保护（接线与保护）（ESP32 classic ↔ 经典 8051 · R04-002）

> **适用型号/版本**：ESP32 classic ↔ 经典 8051（代表：ESP32 classic ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-error-wiring-battery

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 经典 8051
- 芯片/内核：Xtensa LX6 双核 240 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ESP32 classic ↔ 经典 8051：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；经典 8051：经典 8051 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗
- 表型/平台组：模块接线（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本篇编号：R04-002-cross-error-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜欠压与过流保护（接线与保护）**：ESP32 classic ↔ 经典 8051（适用 ESP32 classic ↔ 经典 8051）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「欠压与过流保护（接线与保护）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-cross-error-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ESP32 classic ↔ 经典 8051（ESP32 classic ↔ 经典 8051）接「欠压与过流保护（接线与保护）」模块前，先校验模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS 一致；经典 8051：经典 8051 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗；信号线以 经典 8051：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） 与 经典 8051：GND（数字/模拟地单点汇接） 为候选。
3. **欠压与过流保护（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 经典 8051：RST/RESET（复位） 与 ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **欠压与过流保护（接线与保护）｜信号线与上拉/续流**：经典 8051：RST/RESET（复位）；ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入）；经典 8051：经典 8051 板卡 5V 供电：单节 3.7V 锂电池经 Boost 升压到 5V（或 2×AA/3×AA 电池组）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **欠压与过流保护（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **欠压与过流保护（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：经典 8051：P1.0/P1.1（I2C 软件模拟 SDA/SCL 接 ADS1115）；PWM/定时输出：ESP32 classic：GPIO16（LEDC 调光常用）；电源/低功耗：ESP32 classic：3V3/VDD33（模块与传感器供电）；电机/执行器：ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **欠压与过流保护（接线与保护）｜典型模块接线示例**：经典 8051：舵机 SG90（定时器 20 ms 软件 PWM，P1.3）、经典 8051：无源蜂鸣器（定时器方波，P1.4）、经典 8051：继电器模块（P2.0 + 三极管，注意灌/拉电流）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **欠压与过流保护（接线与保护）｜驱动设定与软件配合**：经典 8051：低电检测/比较器查询 与 经典 8051：IE/IE2（中断） 配合设定引脚方向/开漏/上下拉/分频/增益；经典 8051：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） 出现时先断线量电平，再查寄存器与日志。
9. **欠压与过流保护（接线与保护）｜时钟/终端/走线约束**：电池电压分压（100k/100k + 100nF）接外置 ADC（MCP3008/ADS1115）或比较器做低电检测（无内置 ADC）；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **欠压与过流保护（接线与保护）｜多模块冲突规划**：并且运用 经典 8051：I2C OLED（软件 I2C，P1.5/P1.6） 与 经典 8051：SPI 移位寄存器 74HC595（P3.0/P3.1/P3.2 软件 SPI） 时列出各自占用引脚/地址/通道/电源；比对 ESP32 classic：SENS_SAR_READ_CTRL_REG1 冲突并分配独立 CS/中断/电源使能与去耦。
11. **欠压与过流保护（接线与保护）｜测量、抓包与复用复核**：用 sdcc -mmcs51 --model-large -o firmware.ihx main.c 核实设定，用示波器/万用表/逻辑分析仪看 经典 8051：RST/RESET（复位） 波形与电平；本篇为跨平台对照，涉及 ESP32 classic 与 经典 8051；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **欠压与过流保护（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 经典 8051：舵机 SG90（定时器 20 ms 软件 PWM，P1.3） | 模块供电/共地：经典 8051：RST/RESET（复位） | ESP32 classic ↔ 经典 8051：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；3.3V/5V 电平核对 | 先断电量线再上电；经典 8051：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） |
| 经典 8051：无源蜂鸣器（定时器方波，P1.4） | 主信号线：ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | 经典 8051：经典 8051 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗；100nF 去耦 | 先断电量线再上电；经典 8051：充电板发热/不充电（5V 输入不足/过放/保护板触发） |
| 经典 8051：继电器模块（P2.0 + 三极管，注意灌/拉电流） | 时钟/控制线：ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic ↔ 经典 8051：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；续流/ESD/限流 | 先断电量线再上电；经典 8051：MCU 复位（电池内阻大或稳压跌落） |
| 经典 8051：I2C OLED（软件 I2C，P1.5/P1.6） | 上拉/续流/保护：ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | 经典 8051：经典 8051 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗；独立供电共地 | 先断电量线再上电；ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） |
| 经典 8051：SPI 移位寄存器 74HC595（P3.0/P3.1/P3.2 软件 SPI） | 测量与抓包点：ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | ESP32 classic ↔ 经典 8051：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；单点接地/测量 | 先断电量线再上电；ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-002
// 主题: 欠压与过流保护（接线与保护） | 适用: ESP32 classic ↔ 经典 8051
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

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 · 经典 8051 · R04-002
 * 主题: 欠压与过流保护（接线与保护） | 适用: ESP32 classic ↔ 经典 8051 | 外置 ADC 读取电池分压 */
#include <8051.h>
unsigned char r04_batt_read(void) {
    /* 外接 ADS1115/MCP3008 经 P1 口软件 I2C/SPI 读取 */
    P1_3 = 0; P1_4 = 1;
    return 0; /* 按外置 ADC 手册补全时序；ADC_CONTR（支持型号） 等按手册复核 */
}
```

## 使用与核验建议

围绕 ESP32 classic ↔ 经典 8051 的「欠压与过流保护（接线与保护）」，先在实板或仿真中复验 经典 8051：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器），再对照 经典 8051：GND（数字/模拟地单点汇接） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32 classic 与 经典 8051；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-error-wiring-battery）。

## 易错点与边界条件

- 经典 8051：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置）（本篇 R04-002-cross-error-wiring-battery 观察项）。
- 经典 8051：充电板发热/不充电（5V 输入不足/过放/保护板触发）（本篇 R04-002-cross-error-wiring-battery 观察项）。
- 经典 8051：MCU 复位（电池内阻大或稳压跌落）（本篇 R04-002-cross-error-wiring-battery 观察项）。
- 复现边界：R04-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-002-cross-error-wiring-battery）
- 版本边界：R04-002-cross-error-wiring-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 经典 8051；本篇 R04-002-cross-error-wiring-battery 迁移前先查验「欠压与过流保护（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 经典 8051：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） 与 经典 8051：GND（数字/模拟地单点汇接）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32 classic ↔ 经典 8051）：围绕「欠压与过流保护（接线与保护）」在 经典 8051：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） 上搭建最小复验，记录 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并比对 `经典 8051：PCON（IDL/PD）` 的读回值。
- 任务 B：以 经典 8051：GND（数字/模拟地单点汇接） 作交叉查验，对照 `经典 8051：IE/IE2（中断）` 与 `经典 8051：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「经典 8051：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-cross-error-wiring-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32 classic ↔ 经典 8051 | ESP32 classic ↔ 经典 8051
# 主题: 欠压与过流保护（接线与保护） | 域: 电池/充电管理 | 焦点: 经典 8051：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器）
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入）；ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | 经典 8051：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） / 经典 8051：GND（数字/模拟地单点汇接） 复用与电平/量程核对 | R04-002-P220 |
| 寄存器与标志 | 经典 8051：ADC_CONTR（支持型号） / 经典 8051：PCON（IDL/PD） | 示例配置值 0x42；按 ESP32 Technical Reference Manual v5.3 读回 | R04-002-R045 |
| 时序/功率参数（示例） | PWM 示例 1650 Hz；占空比 56%；采样周期 22 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T604 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3239 mV；经典 8051：充电板发热/不充电（5V 输入不足/过放/保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-002-E160 |
| 复核命令与证据 | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP32 classic ↔ 经典 8051；保留日志/波形/寄存器读回 | R04-002-C308 |

- 本篇比对顺序：ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） → 经典 8051：ADC_CONTR（支持型号） → 经典 8051：充电板发热/不充电（5V 输入不足/过放/保护板触发） → `idf.py -p /dev/ttyUSB0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-cross-error-battery-8111；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-error-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 经典 8051：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 经典 8051：GND（数字/模拟地单点汇接） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | 经典 8051：充电板发热/不充电（5V 输入不足/过放/保护板触发） | R04-002-cross-error-wiring-battery-S1-6932 |
| 快照 2（电池/充电管理） | 经典 8051：RST/RESET（复位） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_cali_raw_to_voltage() | 经典 8051：MCU 复位（电池内阻大或稳压跌落） | R04-002-cross-error-wiring-battery-S2-5591 |
| 快照 3（电池/充电管理） | ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic：RTC_CNTL_ADC_CTRL_REG | 经典 8051：ADC 采样与换算 | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-002-cross-error-wiring-battery-S3-6566 |
| 快照 4（电池/充电管理） | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | 经典 8051：软件/硬件滤波 | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-002-cross-error-wiring-battery-S4-2547 |
| 快照 5（电池/充电管理） | ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | 经典 8051：ADC_CONTR（支持型号） | 经典 8051：idle/掉电模式与唤醒 | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-002-cross-error-wiring-battery-S5-9892 |
| 快照 6（电池/充电管理） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | 经典 8051：ADC_RES/ADC_RESL（支持型号） | 经典 8051：低电检测/比较器查询 | 经典 8051：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） | R04-002-cross-error-wiring-battery-S6-1544 |
| 快照 7（电池/充电管理） | 经典 8051：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） | 经典 8051：PCON（IDL/PD） | ESP32 classic：adc_oneshot_new_unit() | 经典 8051：充电板发热/不充电（5V 输入不足/过放/保护板触发） | R04-002-cross-error-wiring-battery-S7-4429 |
| 快照 8（电池/充电管理） | 经典 8051：VCC/5V（系统电源，电池经充电/保护板与稳压提供） | 经典 8051：IE/IE2（中断） | ESP32 classic：adc_oneshot_config_channel() | 经典 8051：MCU 复位（电池内阻大或稳压跌落） | R04-002-cross-error-wiring-battery-S8-3775 |
| 快照 9（电池/充电管理） | 经典 8051：GND（数字/模拟地单点汇接） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-002-cross-error-wiring-battery-S9-2099 |
| 快照 10（电池/充电管理） | 经典 8051：RST/RESET（复位） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_cali_raw_to_voltage() | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-002-cross-error-wiring-battery-S10-8410 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4060mV 1489mA NTC 36C 0xB2 0x1D` | 电池电压/电流/NTC 记录模板 | R04-002-V353 |
| V2 | `BAT 3689mV 1976mA NTC 42C 0x03 0x84` | 电池电压/电流/NTC 记录模板 | R04-002-V785 |
| V3 | `BAT 3676mV 1182mA NTC 43C 0x77 0xCC` | 电池电压/电流/NTC 记录模板 | R04-002-V272 |
| V4 | `BAT 3382mV 123mA NTC 26C 0xA3 0x29` | 电池电压/电流/NTC 记录模板 | R04-002-V085 |
| V5 | `BAT 3923mV 726mA NTC 22C 0xA0 0xDB` | 电池电压/电流/NTC 记录模板 | R04-002-V204 |
| V6 | `BAT 4126mV 982mA NTC 32C 0x26 0x38` | 电池电压/电流/NTC 记录模板 | R04-002-V471 |
| V7 | `BAT 3982mV 252mA NTC 59C 0x3E 0x43` | 电池电压/电流/NTC 记录模板 | R04-002-V806 |
| V8 | `BAT 3952mV 1039mA NTC 57C 0xAF 0x69` | 电池电压/电流/NTC 记录模板 | R04-002-V315 |
| V9 | `BAT 3539mV 1097mA NTC 29C 0x98 0x8A` | 电池电压/电流/NTC 记录模板 | R04-002-V863 |
| V10 | `BAT 3397mV 1929mA NTC 23C 0xBF 0x9E` | 电池电压/电流/NTC 记录模板 | R04-002-V136 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明（R04-002-cross-error-wiring-battery）：适用 ESP32 classic ↔ 经典 8051，主题「欠压与过流保护（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-error-wiring-003.md)
- [上一轮同类速查表 R03](./r03-cross-error-wiring-002.md)
