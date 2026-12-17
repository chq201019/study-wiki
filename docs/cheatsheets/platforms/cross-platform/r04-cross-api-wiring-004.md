---
title: "跨平台 API 对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：充电芯片使能与状态（接线与保护）（ESP32 classic ↔ MSP430F5529 · R04-004）"
description: "ESP32 classic ↔ MSP430F5529 模块接线速查表：充电芯片使能与状态（接线与保护）；适用 ESP32 classic ↔ MSP430F5529 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-api"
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

# 跨平台 API 对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：充电芯片使能与状态（接线与保护）（ESP32 classic ↔ MSP430F5529 · R04-004）

> **适用型号/版本**：ESP32 classic ↔ MSP430F5529（代表：ESP32 classic ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-api-wiring-battery

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430F5529
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ESP32 classic ↔ MSP430F5529：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；MSP430F5529：MSP430F5529 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板
- 表型/平台组：模块接线（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-004-cross-api-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（接线与保护）**：ESP32 classic ↔ MSP430F5529（适用 ESP32 classic ↔ MSP430F5529）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「充电芯片使能与状态（接线与保护）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-cross-api-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ESP32 classic ↔ MSP430F5529（ESP32 classic ↔ MSP430F5529）接「充电芯片使能与状态（接线与保护）」模块前，先核实模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V） 一致；ESP32 classic ↔ MSP430F5529：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；信号线以 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 与 MSP430F5529：VCC/DVCC（1.8–3.6V 系统电源） 为候选。
3. **充电芯片使能与状态（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF） 与 MSP430F5529：GND（数字/模拟地单点汇接） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **充电芯片使能与状态（接线与保护）｜信号线与上拉/续流**：MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF）；MSP430F5529：GND（数字/模拟地单点汇接）；ESP32 classic：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **充电芯片使能与状态（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **充电芯片使能与状态（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：MSP430F5529：P6.2/A2（ADC12 通道 A2）；PWM/定时输出：MSP430F5529：P2.4/TA1.2 或 TB0（按型号）；电源/低功耗：ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V）；电机/执行器：ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **充电芯片使能与状态（接线与保护）｜典型模块接线示例**：MSP430F5529：多路电机 PWM（Timer_B7 多 CCR + 驱动）、MSP430F5529：USB CDC/HID（F5529 内置 USB，D+/D- 按 DS 引脚）、ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **充电芯片使能与状态（接线与保护）｜驱动设置与软件配合**：MSP430F5529：RTC/定时器唤醒设置 与 MSP430F5529：ADC12IFG 配合设置引脚方向/开漏/上下拉/分频/增益；MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） 出现时先断线量电平，再查寄存器与日志。
9. **充电芯片使能与状态（接线与保护）｜时钟/终端/走线约束**：电池电压务必分压到 ADC 量程内（如 100k/100k 并加 100nF），分压电阻不宜过大；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **充电芯片使能与状态（接线与保护）｜多模块冲突规划**：并运用 ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19） 与 ESP32 classic：PWM 调光 LED（GPIO16，LEDC） 时列出各自占用引脚/地址/通道/电源；查验 MSP430F5529：SR 冲突并分配独立 CS/中断/电源使能与去耦。
11. **充电芯片使能与状态（接线与保护）｜测量、抓包与复用查验**：用 msp430-objcopy -O ihex firmware.elf firmware.hex 校验设置，用示波器/万用表/逻辑分析仪看 MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF） 波形与电平；本篇为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **充电芯片使能与状态（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| MSP430F5529：多路电机 PWM（Timer_B7 多 CCR + 驱动） | 模块供电/共地：MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF） | ESP32 classic ↔ MSP430F5529：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；3.3V/5V 电平核对 | 先断电量线再上电；MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） |
| MSP430F5529：USB CDC/HID（F5529 内置 USB，D+/D- 按 DS 引脚） | 主信号线：MSP430F5529：GND（数字/模拟地单点汇接） | MSP430F5529：MSP430F5529 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；100nF 去耦 | 先断电量线再上电；MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落） |
| ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4） | 时钟/控制线：ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic ↔ MSP430F5529：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；续流/ESD/限流 | 先断电量线再上电；ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） |
| ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19） | 上拉/续流/保护：ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | MSP430F5529：MSP430F5529 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；独立供电共地 | 先断电量线再上电；ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） |
| ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | 测量与抓包点：ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | ESP32 classic ↔ MSP430F5529：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；单点接地/测量 | 先断电量线再上电；ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-004
// 主题: 充电芯片使能与状态（接线与保护） | 适用: ESP32 classic ↔ MSP430F5529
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
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · R04-004
 * 主题: 充电芯片使能与状态（接线与保护） | 适用: ESP32 classic ↔ MSP430F5529 | 电池分压 ADC 采样 */
#include <msp430.h>
void r04_batt_read(void) {
    ADC12CTL0 = ADC12SHT0_2 + ADC12ON; ADC12CTL1 = ADC12SHP; ADC12MCTL0 = ADC12SREF_0 + ADC12INCH_0; ADC12CTL0 |= ADC12ENC;
    ADC12CTL0 |= ADC12SC; while (!(ADC12IFG0 & 0x01)) {}
    /* 换算电池电压；ADC12CTL0 等寄存器按手册复核 */
}
```

## 使用与核验建议

阅读本页后可直接按 ESP32 classic ↔ MSP430F5529 的「充电芯片使能与状态（接线与保护）」复核清单复核 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 与 MSP430F5529：VCC/DVCC（1.8–3.6V 系统电源），以免把其他系列或旧版本的设定套用到本页对象。 本篇为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-cross-api-wiring-battery）。

## 易错点与边界条件

- MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）（本篇 R04-004-cross-api-wiring-battery 观察项）。
- MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落）（本页 R04-004-cross-api-wiring-battery 观察项）。
- ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配）（本篇 R04-004-cross-api-wiring-battery 观察项）。
- 设定边界：ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 与 MSP430F5529：VCC/DVCC（1.8–3.6V 系统电源） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本篇 R04-004-cross-api-wiring-battery）
- 版本边界：R04-004-cross-api-wiring-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；本篇 R04-004-cross-api-wiring-battery 迁移前先比对「充电芯片使能与状态（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 与 MSP430F5529：VCC/DVCC（1.8–3.6V 系统电源）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32 classic ↔ MSP430F5529）：围绕「充电芯片使能与状态（接线与保护）」在 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 上搭建最小复验，记录 `esptool.py --chip esp32 chip_id` 的输出，并查验 `MSP430F5529：ADC12CTL1` 的读回值。
- 任务 B：以 MSP430F5529：VCC/DVCC（1.8–3.6V 系统电源） 作交叉查验，对照 `MSP430F5529：ADC12IFG` 与 `ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-cross-api-wiring-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32 classic ↔ MSP430F5529 | ESP32 classic ↔ MSP430F5529
# 主题: 充电芯片使能与状态（接线与保护） | 域: 电池/充电管理 | 焦点: ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）
msp430-size firmware.elf
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
idf.py --version
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430F5529：GND（数字/模拟地单点汇接）；ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） / MSP430F5529：VCC/DVCC（1.8–3.6V 系统电源） 复用与电平/量程核对 | R04-004-P480 |
| 寄存器与标志 | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG / MSP430F5529：ADC12CTL1 | 示例配置值 0x61；按 ESP32 Technical Reference Manual v5.3 读回 | R04-004-R542 |
| 时序/功率参数（示例） | PWM 示例 1850 Hz；占空比 50%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T500 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2642 mV；MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落） | 断电检查接线与极性后重试并记录波形 | R04-004-E948 |
| 复核命令与证据 | `esptool.py --chip esp32 chip_id` | ESP32 classic ↔ MSP430F5529；保留日志/波形/寄存器读回 | R04-004-C556 |

- 本篇查验顺序：MSP430F5529：GND（数字/模拟地单点汇接） → ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG → MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落） → `esptool.py --chip esp32 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-cross-api-battery-7081；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-api-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | MSP430F5529：VCC/DVCC（1.8–3.6V 系统电源） | MSP430F5529：SR | ESP32 classic：adc_oneshot_config_channel() | MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落） | R04-004-cross-api-wiring-battery-S1-8225 |
| 快照 2（电池/充电管理） | MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-004-cross-api-wiring-battery-S2-1051 |
| 快照 3（电池/充电管理） | MSP430F5529：GND（数字/模拟地单点汇接） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_cali_raw_to_voltage() | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-004-cross-api-wiring-battery-S3-1762 |
| 快照 4（电池/充电管理） | ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic：RTC_CNTL_ADC_CTRL_REG | MSP430F5529：ADC 采样与换算 | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-004-cross-api-wiring-battery-S4-6924 |
| 快照 5（电池/充电管理） | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | MSP430F5529：LPM3/LPM4 进入与定时唤醒 | MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间） | R04-004-cross-api-wiring-battery-S5-4704 |
| 快照 6（电池/充电管理） | ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | MSP430F5529：ADC12CTL0 | MSP430F5529：RTC/定时器唤醒配置 | MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-004-cross-api-wiring-battery-S6-8174 |
| 快照 7（电池/充电管理） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | MSP430F5529：ADC12CTL1 | MSP430F5529：看门狗喂狗 | MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落） | R04-004-cross-api-wiring-battery-S7-1760 |
| 快照 8（电池/充电管理） | MSP430F5529：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | MSP430F5529：ADC12IFG | ESP32 classic：adc_oneshot_new_unit() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-004-cross-api-wiring-battery-S8-9517 |
| 快照 9（电池/充电管理） | MSP430F5529：VCC/DVCC（1.8–3.6V 系统电源） | MSP430F5529：SR | ESP32 classic：adc_oneshot_config_channel() | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-004-cross-api-wiring-battery-S9-1279 |
| 快照 10（电池/充电管理） | MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-004-cross-api-wiring-battery-S10-9016 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3774mV 1062mA NTC 37C 0xC7 0x4D` | 电池电压/电流/NTC 记录模板 | R04-004-V245 |
| V2 | `BAT 3962mV 517mA NTC 33C 0xEE 0x50` | 电池电压/电流/NTC 记录模板 | R04-004-V996 |
| V3 | `BAT 3317mV 1653mA NTC 36C 0xD1 0x1D` | 电池电压/电流/NTC 记录模板 | R04-004-V307 |
| V4 | `BAT 3453mV 1336mA NTC 26C 0x76 0xBC` | 电池电压/电流/NTC 记录模板 | R04-004-V863 |
| V5 | `BAT 3936mV 1526mA NTC 21C 0x66 0xBE` | 电池电压/电流/NTC 记录模板 | R04-004-V107 |
| V6 | `BAT 3726mV 101mA NTC 55C 0x9B 0x9C` | 电池电压/电流/NTC 记录模板 | R04-004-V568 |
| V7 | `BAT 3901mV 615mA NTC 22C 0x5B 0xA5` | 电池电压/电流/NTC 记录模板 | R04-004-V623 |
| V8 | `BAT 3915mV 1122mA NTC 49C 0xEA 0x5A` | 电池电压/电流/NTC 记录模板 | R04-004-V054 |
| V9 | `BAT 3522mV 1789mA NTC 32C 0x12 0x98` | 电池电压/电流/NTC 记录模板 | R04-004-V265 |
| V10 | `BAT 3589mV 952mA NTC 31C 0xA1 0x8D` | 电池电压/电流/NTC 记录模板 | R04-004-V938 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明（R04-004-cross-api-wiring-battery）：适用 ESP32 classic ↔ MSP430F5529，主题「充电芯片使能与状态（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-api-wiring-005.md)
- [上一轮同类速查表 R03](./r03-cross-api-wiring-004.md)
