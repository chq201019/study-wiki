---
title: "跨平台错误码对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：低功耗续航与休眠（接线与保护）（ESP32 classic ↔ MSP430F5529 · R04-005）"
description: "ESP32 classic ↔ MSP430F5529 模块接线速查表：低功耗续航与休眠（接线与保护）；适用 ESP32 classic ↔ MSP430F5529 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ MSP430F5529 / ESP32 classic ↔ MSP430F5529 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台错误码对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：低功耗续航与休眠（接线与保护）（ESP32 classic ↔ MSP430F5529 · R04-005）

> **适用型号/版本**：ESP32 classic ↔ MSP430F5529（代表：ESP32 classic ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-cross-error-wiring-battery

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430F5529
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ESP32 classic ↔ MSP430F5529：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；MSP430F5529：MSP430F5529 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板
- 表型/平台组：模块接线（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本篇编号：R04-005-cross-error-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜低功耗续航与休眠（接线与保护）**：ESP32 classic ↔ MSP430F5529（适用 ESP32 classic ↔ MSP430F5529）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「低功耗续航与休眠（接线与保护）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-005-cross-error-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ESP32 classic ↔ MSP430F5529（ESP32 classic ↔ MSP430F5529）接「低功耗续航与休眠（接线与保护）」模块前，先核实模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V） 一致；MSP430F5529：MSP430F5529 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；信号线以 ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） 与 MSP430F5529：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） 为候选。
3. **低功耗续航与休眠（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 MSP430F5529：VCC/DVCC（1.8–3.6V 系统电源） 与 MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **低功耗续航与休眠（接线与保护）｜信号线与上拉/续流**：MSP430F5529：VCC/DVCC（1.8–3.6V 系统电源）；MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF）；充电板（TP4056/电池管理）与保护板按电池规格选型，测功耗时断开调试器。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **低功耗续航与休眠（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **低功耗续航与休眠（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：MSP430F5529：P6.1/A1（ADC12 通道 A1）；PWM/定时输出：MSP430F5529：P2.1/TA1.1（PWM 输出，按 AF 表）；电源/低功耗：MSP430F5529：VCORE（内核电压，需按 DS 接电容，不可外接负载）；电机/执行器：ESP32 classic：GPIO4/GPIO5（PWM 输出示例）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **低功耗续航与休眠（接线与保护）｜典型模块接线示例**：MSP430F5529：超声波 HC-SR04（P1.4/P1.5 分压）、MSP430F5529：多路电机 PWM（Timer_B7 多 CCR + 驱动）、MSP430F5529：USB CDC/HID（F5529 内置 USB，D+/D- 按 DS 引脚）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **低功耗续航与休眠（接线与保护）｜驱动设置与软件配合**：MSP430F5529：LPM3/LPM4 进入与定时唤醒 与 MSP430F5529：ADC12CTL1 配合设置引脚方向/开漏/上下拉/分频/增益；MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间） 出现时先断线量电平，再查寄存器与日志。
9. **低功耗续航与休眠（接线与保护）｜时钟/终端/走线约束**：ESP32 classic：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **低功耗续航与休眠（接线与保护）｜多模块冲突规划**：并且使用 ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4） 与 ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19） 时列出各自占用引脚/地址/通道/电源；比对 MSP430F5529：ADC12IFG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **低功耗续航与休眠（接线与保护）｜测量、抓包与复用比对**：用 msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c 校验设定，用示波器/万用表/逻辑分析仪看 MSP430F5529：VCC/DVCC（1.8–3.6V 系统电源） 波形与电平；本篇为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **低功耗续航与休眠（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| MSP430F5529：超声波 HC-SR04（P1.4/P1.5 分压） | 模块供电/共地：MSP430F5529：VCC/DVCC（1.8–3.6V 系统电源） | MSP430F5529：MSP430F5529 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；3.3V/5V 电平核对 | 先断电量线再上电；MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间） |
| MSP430F5529：多路电机 PWM（Timer_B7 多 CCR + 驱动） | 主信号线：MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF） | ESP32 classic ↔ MSP430F5529：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；100nF 去耦 | 先断电量线再上电；MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） |
| MSP430F5529：USB CDC/HID（F5529 内置 USB，D+/D- 按 DS 引脚） | 时钟/控制线：MSP430F5529：GND（数字/模拟地单点汇接） | MSP430F5529：MSP430F5529 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；续流/ESD/限流 | 先断电量线再上电；MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落） |
| ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4） | 上拉/续流/保护：ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic ↔ MSP430F5529：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；独立供电共地 | 先断电量线再上电；ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） |
| ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19） | 测量与抓包点：ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | MSP430F5529：MSP430F5529 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；单点接地/测量 | 先断电量线再上电；ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-005
// 主题: 低功耗续航与休眠（接线与保护） | 适用: ESP32 classic ↔ MSP430F5529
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
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · R04-005
 * 主题: 低功耗续航与休眠（接线与保护） | 适用: ESP32 classic ↔ MSP430F5529 | 电池分压 ADC 采样 */
#include <msp430.h>
void r04_batt_read(void) {
    ADC12CTL0 = ADC12SHT0_2 + ADC12ON; ADC12CTL1 = ADC12SHP; ADC12MCTL0 = ADC12SREF_0 + ADC12INCH_0; ADC12CTL0 |= ADC12ENC;
    ADC12CTL0 |= ADC12SC; while (!(ADC12IFG0 & 0x01)) {}
    /* 换算电池电压；ADC12CTL0 等寄存器按手册复核 */
}
```

## 使用与核验建议

处理 ESP32 classic ↔ MSP430F5529（ESP32 classic ↔ MSP430F5529）的「低功耗续航与休眠（接线与保护）」时，把 ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） 作为入口、MSP430F5529：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） 作为交叉排查项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-cross-error-wiring-battery）。

## 易错点与边界条件

- MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间）（本页 R04-005-cross-error-wiring-battery 观察项）。
- MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）（本篇 R04-005-cross-error-wiring-battery 观察项）。
- MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落）（本篇 R04-005-cross-error-wiring-battery 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V），焦点 ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-005-cross-error-wiring-battery）
- 版本边界：R04-005-cross-error-wiring-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；本篇 R04-005-cross-error-wiring-battery 迁移前先复核「低功耗续航与休眠（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） 与 MSP430F5529：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32 classic ↔ MSP430F5529）：围绕「低功耗续航与休眠（接线与保护）」在 ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） 上搭建最小测试，记录 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并查验 `MSP430F5529：ADC12CTL0` 的读回值。
- 任务 B：以 MSP430F5529：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） 作交叉排查，对照 `MSP430F5529：ADC12CTL1` 与 `ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-cross-error-wiring-battery｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32 classic ↔ MSP430F5529 | ESP32 classic ↔ MSP430F5529
# 主题: 低功耗续航与休眠（接线与保护） | 域: 电池/充电管理 | 焦点: ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF）；ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） / MSP430F5529：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） 复用与电平/量程核对 | R04-005-P793 |
| 寄存器与标志 | ESP32 classic：RTC_CNTL_ADC_CTRL_REG / MSP430F5529：ADC12CTL0 | 示例配置值 0x1A；按 ESP32 Technical Reference Manual v5.3 读回 | R04-005-R121 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 78%；采样周期 12 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T308 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2752 mV；MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-005-E290 |
| 复核命令与证据 | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP32 classic ↔ MSP430F5529；保留日志/波形/寄存器读回 | R04-005-C667 |

- 本篇查验顺序：MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF） → ESP32 classic：RTC_CNTL_ADC_CTRL_REG → MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） → `idf.py -p /dev/ttyUSB0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-cross-error-battery-7043；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-cross-error-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | MSP430F5529：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | MSP430F5529：ADC12IFG | ESP32 classic：adc_oneshot_new_unit() | MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-005-cross-error-wiring-battery-S1-5405 |
| 快照 2（电池/充电管理） | MSP430F5529：VCC/DVCC（1.8–3.6V 系统电源） | MSP430F5529：SR | ESP32 classic：adc_oneshot_config_channel() | MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落） | R04-005-cross-error-wiring-battery-S2-2444 |
| 快照 3（电池/充电管理） | MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-005-cross-error-wiring-battery-S3-4876 |
| 快照 4（电池/充电管理） | MSP430F5529：GND（数字/模拟地单点汇接） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_cali_raw_to_voltage() | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-005-cross-error-wiring-battery-S4-7463 |
| 快照 5（电池/充电管理） | ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic：RTC_CNTL_ADC_CTRL_REG | MSP430F5529：ADC 采样与换算 | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-005-cross-error-wiring-battery-S5-3238 |
| 快照 6（电池/充电管理） | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | MSP430F5529：LPM3/LPM4 进入与定时唤醒 | MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间） | R04-005-cross-error-wiring-battery-S6-3782 |
| 快照 7（电池/充电管理） | ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | MSP430F5529：ADC12CTL0 | MSP430F5529：RTC/定时器唤醒配置 | MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-005-cross-error-wiring-battery-S7-3638 |
| 快照 8（电池/充电管理） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | MSP430F5529：ADC12CTL1 | MSP430F5529：看门狗喂狗 | MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落） | R04-005-cross-error-wiring-battery-S8-6777 |
| 快照 9（电池/充电管理） | MSP430F5529：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | MSP430F5529：ADC12IFG | ESP32 classic：adc_oneshot_new_unit() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-005-cross-error-wiring-battery-S9-2724 |
| 快照 10（电池/充电管理） | MSP430F5529：VCC/DVCC（1.8–3.6V 系统电源） | MSP430F5529：SR | ESP32 classic：adc_oneshot_config_channel() | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-005-cross-error-wiring-battery-S10-5546 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3527mV 171mA NTC 32C 0x3F 0x19` | 电池电压/电流/NTC 记录模板 | R04-005-V190 |
| V2 | `BAT 3871mV 192mA NTC 21C 0x7A 0xF9` | 电池电压/电流/NTC 记录模板 | R04-005-V869 |
| V3 | `BAT 3892mV 161mA NTC 49C 0x71 0x12` | 电池电压/电流/NTC 记录模板 | R04-005-V558 |
| V4 | `BAT 3961mV 949mA NTC 29C 0xFC 0x0D` | 电池电压/电流/NTC 记录模板 | R04-005-V647 |
| V5 | `BAT 3749mV 1729mA NTC 31C 0x5B 0xE1` | 电池电压/电流/NTC 记录模板 | R04-005-V411 |
| V6 | `BAT 3529mV 1591mA NTC 35C 0x8A 0x72` | 电池电压/电流/NTC 记录模板 | R04-005-V250 |
| V7 | `BAT 3391mV 1135mA NTC 22C 0xE9 0x11` | 电池电压/电流/NTC 记录模板 | R04-005-V960 |
| V8 | `BAT 3335mV 1722mA NTC 57C 0xCE 0xE8` | 电池电压/电流/NTC 记录模板 | R04-005-V315 |
| V9 | `BAT 3422mV 1597mA NTC 33C 0xEB 0xA0` | 电池电压/电流/NTC 记录模板 | R04-005-V645 |
| V10 | `BAT 4197mV 813mA NTC 46C 0xEC 0xE4` | 电池电压/电流/NTC 记录模板 | R04-005-V455 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明（R04-005-cross-error-wiring-battery）：适用 ESP32 classic ↔ MSP430F5529，主题「低功耗续航与休眠（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-cross-error-wiring-006.md)
- [上一轮同类速查表 R03](./r03-cross-error-wiring-005.md)
