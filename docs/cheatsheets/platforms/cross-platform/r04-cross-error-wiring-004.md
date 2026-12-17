---
title: "跨平台错误码对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：电源路径与 USB 电池切换（接线与保护）（ESP32 classic ↔ MSP430G2 LaunchPad · R04-004）"
description: "ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：电源路径与 USB 电池切换（接线与保护）；适用 ESP32 classic ↔ MSP430G2 LaunchPad 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ MSP430G2 LaunchPad / ESP32 classic ↔ MSP430G2 LaunchPad / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台错误码对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：电源路径与 USB 电池切换（接线与保护）（ESP32 classic ↔ MSP430G2 LaunchPad · R04-004）

> **适用型号/版本**：ESP32 classic ↔ MSP430G2 LaunchPad（代表：ESP32 classic ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-error-wiring-battery

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430G2 LaunchPad
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ESP32 classic ↔ MSP430G2 LaunchPad：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；MSP430G2 LaunchPad：MSP430G2 LaunchPad 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板
- 表型/平台组：模块接线（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本篇编号：R04-004-cross-error-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜电源路径与 USB 电池切换（接线与保护）**：ESP32 classic ↔ MSP430G2 LaunchPad（适用 ESP32 classic ↔ MSP430G2 LaunchPad）以 ESP-IDF v5.5.x 为工具链，本表聚焦「电源路径与 USB 电池切换（接线与保护）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-cross-error-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ESP32 classic ↔ MSP430G2 LaunchPad（ESP32 classic ↔ MSP430G2 LaunchPad）接「电源路径与 USB 电池切换（接线与保护）」模块前，先核实模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V） 一致；ESP32 classic ↔ MSP430G2 LaunchPad：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；信号线以 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） 与 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 为候选。
3. **电源路径与 USB 电池切换（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 MSP430G2 LaunchPad：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） 与 MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **电源路径与 USB 电池切换（接线与保护）｜信号线与上拉/续流**：MSP430G2 LaunchPad：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号）；MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源）；低功耗 LPM3/LPM4 + 定时唤醒，测电流时断开 LaunchPad 隔离跳线并拔掉调试器。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电源路径与 USB 电池切换（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电源路径与 USB 电池切换（接线与保护）｜五类主题接线交叉复核**：同页还需复核 ADC/模拟采样：MSP430G2 LaunchPad：P1.0/A0（ADC10 通道 0，电池/光敏采样常用）；PWM/定时输出：MSP430G2 LaunchPad：P1.6（TA0.1 或 TA1 复用，按型号/板级）；电源/低功耗：MSP430G2 LaunchPad：AVCC（模拟电源，去耦 100nF+10uF）；电机/执行器：MSP430G2 LaunchPad：限位/急停输入（上拉 + 去抖）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **电源路径与 USB 电池切换（接线与保护）｜典型模块接线示例**：MSP430G2 LaunchPad：串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5）、MSP430G2 LaunchPad：超声波 HC-SR04（P1.1/P1.2，注意 5V 分压）、MSP430G2 LaunchPad：光敏 ADC（P1.0/A0 或 P1.3/A3）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **电源路径与 USB 电池切换（接线与保护）｜驱动设置与软件配合**：MSP430G2 LaunchPad：ADC 采样与换算 与 MSP430G2 LaunchPad：ADC10CTL0 配合设置引脚方向/开漏/上下拉/分频/增益；ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） 出现时先断线量电平，再查寄存器与日志。
9. **电源路径与 USB 电池切换（接线与保护）｜时钟/终端/走线约束**：注意板载 LED/按键漏电；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电源路径与 USB 电池切换（接线与保护）｜多模块冲突规划**：并且运用 MSP430G2 LaunchPad：低功耗唤醒按键（P1.3 中断 + LPM3） 与 ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4） 时列出各自占用引脚/地址/通道/电源；查验 MSP430G2 LaunchPad：ADC10CTL1 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电源路径与 USB 电池切换（接线与保护）｜测量、抓包与复用查验**：用 idf.py --version 校验设置，用示波器/万用表/逻辑分析仪看 MSP430G2 LaunchPad：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） 波形与电平；本篇为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电源路径与 USB 电池切换（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| MSP430G2 LaunchPad：串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） | 模块供电/共地：MSP430G2 LaunchPad：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | ESP32 classic ↔ MSP430G2 LaunchPad：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） |
| MSP430G2 LaunchPad：超声波 HC-SR04（P1.1/P1.2，注意 5V 分压） | 主信号线：MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源） | MSP430G2 LaunchPad：MSP430G2 LaunchPad 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；100nF 去耦 | 先断电量线再上电；MSP430G2 LaunchPad：电池电压读数偏差（分压电阻/参考/采样时间） |
| MSP430G2 LaunchPad：光敏 ADC（P1.0/A0 或 P1.3/A3） | 时钟/控制线：MSP430G2 LaunchPad：AVCC（模拟电源，去耦 100nF+10uF） | ESP32 classic ↔ MSP430G2 LaunchPad：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；续流/ESD/限流 | 先断电量线再上电；MSP430G2 LaunchPad：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） |
| MSP430G2 LaunchPad：低功耗唤醒按键（P1.3 中断 + LPM3） | 上拉/续流/保护：MSP430G2 LaunchPad：GND（数字/模拟地单点汇接） | MSP430G2 LaunchPad：MSP430G2 LaunchPad 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；独立供电共地 | 先断电量线再上电；MSP430G2 LaunchPad：MCU 复位（电池内阻大或 LDO 跌落） |
| ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4） | 测量与抓包点：ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic ↔ MSP430G2 LaunchPad：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；单点接地/测量 | 先断电量线再上电；ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-004
// 主题: 电源路径与 USB 电池切换（接线与保护） | 适用: ESP32 classic ↔ MSP430G2 LaunchPad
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

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-004
 * 主题: 电源路径与 USB 电池切换（接线与保护） | 适用: ESP32 classic ↔ MSP430G2 LaunchPad | 电池分压 ADC 采样 */
#include <msp430.h>
void r04_batt_read(void) {
    ADC10CTL1 = INCH_0; ADC10CTL0 = SREF_0 + ADC10SHT_2 + ADC10ON; ADC10AE0 |= 0x01;
    ADC10CTL0 |= ENC + ADC10SC; while (!(ADC10CTL0 & ADC10IFG)) {}
    /* 换算电池电压；ADC10CTL0 等寄存器按手册复核 */
}
```

## 使用与核验建议

本页面向 ESP32 classic ↔ MSP430G2 LaunchPad（ESP32 classic ↔ MSP430G2 LaunchPad）的「电源路径与 USB 电池切换（接线与保护）」场景，先锁定焦点资源 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） 与 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-cross-error-wiring-battery）。

## 易错点与边界条件

- ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落）（本篇 R04-004-cross-error-wiring-battery 观察项）。
- MSP430G2 LaunchPad：电池电压读数偏差（分压电阻/参考/采样时间）（本篇 R04-004-cross-error-wiring-battery 观察项）。
- MSP430G2 LaunchPad：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）（本篇 R04-004-cross-error-wiring-battery 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电源路径与 USB 电池切换（接线与保护）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-004-cross-error-wiring-battery）
- 版本边界：R04-004-cross-error-wiring-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；本表 R04-004-cross-error-wiring-battery 迁移前先复核「电源路径与 USB 电池切换（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） 与 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32 classic ↔ MSP430G2 LaunchPad）：围绕「电源路径与 USB 电池切换（接线与保护）」在 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并比对 `ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG` 的读回值。
- 任务 B：以 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 作交叉查验，对照 `MSP430G2 LaunchPad：ADC10CTL0` 与 `ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32 chip_id` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-error-wiring-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32 classic ↔ MSP430G2 LaunchPad | ESP32 classic ↔ MSP430G2 LaunchPad
# 主题: 电源路径与 USB 电池切换（接线与保护） | 域: 电池/充电管理 | 焦点: ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源）；MSP430G2 LaunchPad：GND（数字/模拟地单点汇接） | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） / ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 复用与电平/量程核对 | R04-004-P816 |
| 寄存器与标志 | ESP32 classic：SENS_SAR_ATTEN1_REG / ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | 示例配置值 0x1E；按 ESP32 Technical Reference Manual v5.3 读回 | R04-004-R296 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 85%；采样周期 12 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T167 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2523 mV；MSP430G2 LaunchPad：电池电压读数偏差（分压电阻/参考/采样时间） | 断电检查接线与极性后重试并记录波形 | R04-004-E239 |
| 复核命令与证据 | `msp430-size firmware.elf` | ESP32 classic ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回 | R04-004-C823 |

- 本篇查验顺序：MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源） → ESP32 classic：SENS_SAR_ATTEN1_REG → MSP430G2 LaunchPad：电池电压读数偏差（分压电阻/参考/采样时间） → `msp430-size firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-cross-error-battery-2500；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-error-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | MSP430G2 LaunchPad：ADC10CTL1 | MSP430G2 LaunchPad：看门狗喂狗 | MSP430G2 LaunchPad：电池电压读数偏差（分压电阻/参考/采样时间） | R04-004-cross-error-wiring-battery-S1-8282 |
| 快照 2（电池/充电管理） | MSP430G2 LaunchPad：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | MSP430G2 LaunchPad：ADC10SA | ESP32 classic：adc_oneshot_new_unit() | MSP430G2 LaunchPad：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-004-cross-error-wiring-battery-S2-5697 |
| 快照 3（电池/充电管理） | MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源） | MSP430G2 LaunchPad：SR | ESP32 classic：adc_oneshot_config_channel() | MSP430G2 LaunchPad：MCU 复位（电池内阻大或 LDO 跌落） | R04-004-cross-error-wiring-battery-S3-1585 |
| 快照 4（电池/充电管理） | MSP430G2 LaunchPad：AVCC（模拟电源，去耦 100nF+10uF） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-004-cross-error-wiring-battery-S4-0494 |
| 快照 5（电池/充电管理） | MSP430G2 LaunchPad：GND（数字/模拟地单点汇接） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_cali_raw_to_voltage() | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-004-cross-error-wiring-battery-S5-2051 |
| 快照 6（电池/充电管理） | ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic：RTC_CNTL_ADC_CTRL_REG | MSP430G2 LaunchPad：ADC 采样与换算 | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-004-cross-error-wiring-battery-S6-8715 |
| 快照 7（电池/充电管理） | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | MSP430G2 LaunchPad：LPM3/LPM4 进入与定时唤醒 | MSP430G2 LaunchPad：电池电压读数偏差（分压电阻/参考/采样时间） | R04-004-cross-error-wiring-battery-S7-4663 |
| 快照 8（电池/充电管理） | ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | MSP430G2 LaunchPad：ADC10CTL0 | MSP430G2 LaunchPad：RTC/定时器唤醒配置 | MSP430G2 LaunchPad：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-004-cross-error-wiring-battery-S8-4229 |
| 快照 9（电池/充电管理） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | MSP430G2 LaunchPad：ADC10CTL1 | MSP430G2 LaunchPad：看门狗喂狗 | MSP430G2 LaunchPad：MCU 复位（电池内阻大或 LDO 跌落） | R04-004-cross-error-wiring-battery-S9-4924 |
| 快照 10（电池/充电管理） | MSP430G2 LaunchPad：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | MSP430G2 LaunchPad：ADC10SA | ESP32 classic：adc_oneshot_new_unit() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-004-cross-error-wiring-battery-S10-7195 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4191mV 1696mA NTC 50C 0x67 0xC1` | 电池电压/电流/NTC 记录模板 | R04-004-V357 |
| V2 | `BAT 3796mV 1830mA NTC 41C 0xF1 0xC9` | 电池电压/电流/NTC 记录模板 | R04-004-V703 |
| V3 | `BAT 3730mV 421mA NTC 52C 0x8B 0x08` | 电池电压/电流/NTC 记录模板 | R04-004-V703 |
| V4 | `BAT 3321mV 1432mA NTC 28C 0x9F 0x79` | 电池电压/电流/NTC 记录模板 | R04-004-V305 |
| V5 | `BAT 3832mV 1828mA NTC 28C 0x9C 0x68` | 电池电压/电流/NTC 记录模板 | R04-004-V371 |
| V6 | `BAT 3728mV 1228mA NTC 51C 0x7F 0xEB` | 电池电压/电流/NTC 记录模板 | R04-004-V402 |
| V7 | `BAT 3728mV 131mA NTC 40C 0x2E 0x05` | 电池电压/电流/NTC 记录模板 | R04-004-V631 |
| V8 | `BAT 3831mV 1280mA NTC 24C 0xC3 0x14` | 电池电压/电流/NTC 记录模板 | R04-004-V591 |
| V9 | `BAT 4080mV 1144mA NTC 30C 0xDD 0x97` | 电池电压/电流/NTC 记录模板 | R04-004-V362 |
| V10 | `BAT 3844mV 1750mA NTC 21C 0xEA 0x34` | 电池电压/电流/NTC 记录模板 | R04-004-V722 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明（R04-004-cross-error-wiring-battery）：适用 ESP32 classic ↔ MSP430G2 LaunchPad，主题「电源路径与 USB 电池切换（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-error-wiring-005.md)
- [上一轮同类速查表 R03](./r03-cross-error-wiring-004.md)
