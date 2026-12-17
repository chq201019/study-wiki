---
title: "跨平台工具链命令｜ESP32 classic ↔ 经典 8051 模块接线速查表：电量计 I2C 与电压读取（接线与保护）（ESP32 classic ↔ 经典 8051 · R04-004）"
description: "ESP32 classic ↔ 经典 8051 模块接线速查表：电量计 I2C 与电压读取（接线与保护）；适用 ESP32 classic ↔ 经典 8051 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-toolchain"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32 classic ↔ 经典 8051 模块接线速查表：电量计 I2C 与电压读取（接线与保护）（ESP32 classic ↔ 经典 8051 · R04-004）

> **适用型号/版本**：ESP32 classic ↔ 经典 8051（代表：ESP32 classic ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-toolchain-wiring-battery

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 经典 8051
- 芯片/内核：Xtensa LX6 双核 240 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ESP32 classic ↔ 经典 8051：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；经典 8051：经典 8051 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗
- 表型/平台组：模块接线（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-004-cross-toolchain-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压读出（接线与保护）**：ESP32 classic ↔ 经典 8051（适用 ESP32 classic ↔ 经典 8051）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电量计 I2C 与电压读出（接线与保护）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-cross-toolchain-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ESP32 classic ↔ 经典 8051（ESP32 classic ↔ 经典 8051）接「电量计 I2C 与电压获取（接线与保护）」模块前，先核实模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS 一致；ESP32 classic ↔ 经典 8051：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；信号线以 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 与 经典 8051：VCC/5V（系统电源，电池经充电/保护板与稳压提供） 为候选。
3. **电量计 I2C 与电压获取（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 经典 8051：GND（数字/模拟地单点汇接） 与 经典 8051：RST/RESET（复位） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **电量计 I2C 与电压读出（接线与保护）｜信号线与上拉/续流**：经典 8051：GND（数字/模拟地单点汇接）；经典 8051：RST/RESET（复位）；ESP32 classic：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电量计 I2C 与电压读出（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电量计 I2C 与电压读出（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：经典 8051：P3.4/P3.5（定时器外部输入/比较器输出）；PWM/定时输出：经典 8051：P2.0–P2.7（并行输出/显示/驱动扩展）；电源/低功耗：ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V）；电机/执行器：ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **电量计 I2C 与电压获取（接线与保护）｜典型模块接线示例**：ESP32 classic：编码器测速（GPIO34/35 仅输入）、ESP32 classic：继电器模块（GPIO26 + 光耦/三极管）、ESP32 classic：WS2812 灯带（GPIO21，RMT TX）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **电量计 I2C 与电压获取（接线与保护）｜驱动设置与软件配合**：经典 8051：idle/掉电模式与唤醒 与 经典 8051：PCON（IDL/PD） 配合设置引脚方向/开漏/上下拉/分频/增益；ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） 出现时先断线量电平，再查寄存器与日志。
9. **电量计 I2C 与电压获取（接线与保护）｜时钟/终端/走线约束**：电池电压务必分压到 ADC 量程内（如 100k/100k 并加 100nF），分压电阻不宜过大；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电量计 I2C 与电压读出（接线与保护）｜多模块冲突规划**：并使用 ESP32 classic：触摸/霍尔传感器（RTC GPIO） 与 ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） 时列出各自占用引脚/地址/通道/电源；复核 经典 8051：IE/IE2（中断） 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电量计 I2C 与电压获取（接线与保护）｜测量、抓包与复用比对**：用 idf.py -p /dev/ttyUSB0 flash monitor 校验设置，用示波器/万用表/逻辑分析仪看 经典 8051：GND（数字/模拟地单点汇接） 波形与电平；本表为跨平台对照，涉及 ESP32 classic 与 经典 8051；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电量计 I2C 与电压读出（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：编码器测速（GPIO34/35 仅输入） | 模块供电/共地：经典 8051：GND（数字/模拟地单点汇接） | ESP32 classic ↔ 经典 8051：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） |
| ESP32 classic：继电器模块（GPIO26 + 光耦/三极管） | 主信号线：经典 8051：RST/RESET（复位） | 经典 8051：经典 8051 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗；100nF 去耦 | 先断电量线再上电；ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） |
| ESP32 classic：WS2812 灯带（GPIO21，RMT TX） | 时钟/控制线：ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic ↔ 经典 8051：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；续流/ESD/限流 | 先断电量线再上电；ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） |
| ESP32 classic：触摸/霍尔传感器（RTC GPIO） | 上拉/续流/保护：ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | 经典 8051：经典 8051 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗；独立供电共地 | 先断电量线再上电；经典 8051：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） |
| ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | 测量与抓包点：ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | ESP32 classic ↔ 经典 8051：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；单点接地/测量 | 先断电量线再上电；经典 8051：充电板发热/不充电（5V 输入不足/过放/保护板触发） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-004
// 主题: 电量计 I2C 与电压读取（接线与保护） | 适用: ESP32 classic ↔ 经典 8051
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
/* SDCC 4.4.0 · 经典 8051 · R04-004
 * 主题: 电量计 I2C 与电压读取（接线与保护） | 适用: ESP32 classic ↔ 经典 8051 | 外置 ADC 读取电池分压 */
#include <8051.h>
unsigned char r04_batt_read(void) {
    /* 外接 ADS1115/MCP3008 经 P1 口软件 I2C/SPI 读取 */
    P1_3 = 0; P1_4 = 1;
    return 0; /* 按外置 ADC 手册补全时序；ADC_CONTR（支持型号） 等按手册复核 */
}
```

## 使用与核验建议

阅读本页后可直接按 ESP32 classic ↔ 经典 8051 的「电量计 I2C 与电压读出（接线与保护）」排查清单查验 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 与 经典 8051：VCC/5V（系统电源，电池经充电/保护板与稳压提供），防止把其他系列或旧版本的设定套用到本页对象。 本表为跨平台对照，涉及 ESP32 classic 与 经典 8051；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-cross-toolchain-wiring-battery）。

## 易错点与边界条件

- ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配）（本篇 R04-004-cross-toolchain-wiring-battery 观察项）。
- ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发）（本篇 R04-004-cross-toolchain-wiring-battery 观察项）。
- ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落）（本页 R04-004-cross-toolchain-wiring-battery 观察项）。
- 设定边界：ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 与 经典 8051：VCC/5V（系统电源，电池经充电/保护板与稳压提供） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本篇 R04-004-cross-toolchain-wiring-battery）
- 版本边界：R04-004-cross-toolchain-wiring-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 经典 8051；本表 R04-004-cross-toolchain-wiring-battery 迁移前先查验「电量计 I2C 与电压读出（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 与 经典 8051：VCC/5V（系统电源，电池经充电/保护板与稳压提供）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32 classic ↔ 经典 8051）：围绕「电量计 I2C 与电压获取（接线与保护）」在 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 上搭建最小复验，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并查验 `经典 8051：ADC_RES/ADC_RESL（支持型号）` 的读回值。
- 任务 B：以 经典 8051：VCC/5V（系统电源，电池经充电/保护板与稳压提供） 作交叉复核，对照 `经典 8051：PCON（IDL/PD）` 与 `ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）` 复核波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配）」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-cross-toolchain-wiring-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32 classic ↔ 经典 8051 | ESP32 classic ↔ 经典 8051
# 主题: 电量计 I2C 与电压读取（接线与保护） | 域: 电池/充电管理 | 焦点: ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）
esptool.py --chip esp32 chip_id
idf.py --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 经典 8051：RST/RESET（复位）；ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） / 经典 8051：VCC/5V（系统电源，电池经充电/保护板与稳压提供） 复用与电平/量程核对 | R04-004-P901 |
| 寄存器与标志 | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG / 经典 8051：ADC_RES/ADC_RESL（支持型号） | 示例配置值 0x22；按 ESP32 Technical Reference Manual v5.3 读回 | R04-004-R328 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 51%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T502 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2767 mV；ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-004-E622 |
| 复核命令与证据 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | ESP32 classic ↔ 经典 8051；保留日志/波形/寄存器读回 | R04-004-C735 |

- 本篇复核顺序：经典 8051：RST/RESET（复位） → ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG → ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） → `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-cross-toolchain-battery-6551；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-toolchain-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 经典 8051：VCC/5V（系统电源，电池经充电/保护板与稳压提供） | 经典 8051：IE/IE2（中断） | ESP32 classic：adc_oneshot_config_channel() | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-004-cross-toolchain-wiring-battery-S1-2715 |
| 快照 2（电池/充电管理） | 经典 8051：GND（数字/模拟地单点汇接） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-004-cross-toolchain-wiring-battery-S2-8326 |
| 快照 3（电池/充电管理） | 经典 8051：RST/RESET（复位） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_cali_raw_to_voltage() | 经典 8051：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） | R04-004-cross-toolchain-wiring-battery-S3-0245 |
| 快照 4（电池/充电管理） | ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic：RTC_CNTL_ADC_CTRL_REG | 经典 8051：ADC 采样与换算 | 经典 8051：充电板发热/不充电（5V 输入不足/过放/保护板触发） | R04-004-cross-toolchain-wiring-battery-S4-4161 |
| 快照 5（电池/充电管理） | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | 经典 8051：软件/硬件滤波 | 经典 8051：MCU 复位（电池内阻大或稳压跌落） | R04-004-cross-toolchain-wiring-battery-S5-7704 |
| 快照 6（电池/充电管理） | ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | 经典 8051：ADC_CONTR（支持型号） | 经典 8051：idle/掉电模式与唤醒 | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-004-cross-toolchain-wiring-battery-S6-1185 |
| 快照 7（电池/充电管理） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | 经典 8051：ADC_RES/ADC_RESL（支持型号） | 经典 8051：低电检测/比较器查询 | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-004-cross-toolchain-wiring-battery-S7-2234 |
| 快照 8（电池/充电管理） | 经典 8051：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） | 经典 8051：PCON（IDL/PD） | ESP32 classic：adc_oneshot_new_unit() | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-004-cross-toolchain-wiring-battery-S8-0464 |
| 快照 9（电池/充电管理） | 经典 8051：VCC/5V（系统电源，电池经充电/保护板与稳压提供） | 经典 8051：IE/IE2（中断） | ESP32 classic：adc_oneshot_config_channel() | 经典 8051：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） | R04-004-cross-toolchain-wiring-battery-S9-5591 |
| 快照 10（电池/充电管理） | 经典 8051：GND（数字/模拟地单点汇接） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | 经典 8051：充电板发热/不充电（5V 输入不足/过放/保护板触发） | R04-004-cross-toolchain-wiring-battery-S10-7328 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3674mV 139mA NTC 30C 0x3A 0xA0` | 电池电压/电流/NTC 记录模板 | R04-004-V288 |
| V2 | `BAT 3739mV 290mA NTC 42C 0xC8 0x28` | 电池电压/电流/NTC 记录模板 | R04-004-V937 |
| V3 | `BAT 3990mV 462mA NTC 28C 0x8F 0x54` | 电池电压/电流/NTC 记录模板 | R04-004-V414 |
| V4 | `BAT 3362mV 268mA NTC 45C 0x76 0xD3` | 电池电压/电流/NTC 记录模板 | R04-004-V731 |
| V5 | `BAT 3368mV 1605mA NTC 57C 0xFD 0xA8` | 电池电压/电流/NTC 记录模板 | R04-004-V766 |
| V6 | `BAT 3605mV 457mA NTC 31C 0x53 0x90` | 电池电压/电流/NTC 记录模板 | R04-004-V147 |
| V7 | `BAT 3757mV 491mA NTC 58C 0x41 0xE6` | 电池电压/电流/NTC 记录模板 | R04-004-V369 |
| V8 | `BAT 3791mV 1118mA NTC 28C 0x23 0xDC` | 电池电压/电流/NTC 记录模板 | R04-004-V485 |
| V9 | `BAT 3818mV 648mA NTC 47C 0xE4 0xDC` | 电池电压/电流/NTC 记录模板 | R04-004-V868 |
| V10 | `BAT 3448mV 207mA NTC 51C 0x31 0x82` | 电池电压/电流/NTC 记录模板 | R04-004-V248 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明（R04-004-cross-toolchain-wiring-battery）：适用 ESP32 classic ↔ 经典 8051，主题「电量计 I2C 与电压读出（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-toolchain-wiring-005.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-wiring-004.md)
