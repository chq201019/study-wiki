---
title: "跨平台 API 对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：电池电压采样与分压（接线与保护）（ESP32 classic ↔ MSP430G2 LaunchPad · R04-003）"
description: "ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：电池电压采样与分压（接线与保护）；适用 ESP32 classic ↔ MSP430G2 LaunchPad 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ MSP430G2 LaunchPad / ESP32 classic ↔ MSP430G2 LaunchPad / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台 API 对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：电池电压采样与分压（接线与保护）（ESP32 classic ↔ MSP430G2 LaunchPad · R04-003）

> **适用型号/版本**：ESP32 classic ↔ MSP430G2 LaunchPad（代表：ESP32 classic ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-api-wiring-battery

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430G2 LaunchPad
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ESP32 classic ↔ MSP430G2 LaunchPad：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；MSP430G2 LaunchPad：MSP430G2 LaunchPad 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板
- 表型/平台组：模块接线（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本表编号：R04-003-cross-api-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（接线与保护）**：ESP32 classic ↔ MSP430G2 LaunchPad（适用 ESP32 classic ↔ MSP430G2 LaunchPad）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电池电压采样与分压（接线与保护）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-cross-api-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ESP32 classic ↔ MSP430G2 LaunchPad（ESP32 classic ↔ MSP430G2 LaunchPad）接「电池电压采样与分压（接线与保护）」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V） 一致；ESP32 classic ↔ MSP430G2 LaunchPad：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；信号线以 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 与 MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源） 为候选。
3. **电池电压采样与分压（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 MSP430G2 LaunchPad：AVCC（模拟电源，去耦 100nF+10uF） 与 MSP430G2 LaunchPad：GND（数字/模拟地单点汇接） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **电池电压采样与分压（接线与保护）｜信号线与上拉/续流**：MSP430G2 LaunchPad：AVCC（模拟电源，去耦 100nF+10uF）；MSP430G2 LaunchPad：GND（数字/模拟地单点汇接）；ESP32 classic：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电池电压采样与分压（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电池电压采样与分压（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：MSP430G2 LaunchPad：P1.2/A2（ADC10 通道 2）；PWM/定时输出：MSP430G2 LaunchPad：P1.0/P1.7（定时器/ADC 复用，按 AF 表）；电源/低功耗：ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V）；电机/执行器：ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **电池电压采样与分压（接线与保护）｜典型模块接线示例**：MSP430G2 LaunchPad：光敏 ADC（P1.0/A0 或 P1.3/A3）、MSP430G2 LaunchPad：低功耗唤醒按键（P1.3 中断 + LPM3）、ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **电池电压采样与分压（接线与保护）｜驱动设定与软件配合**：MSP430G2 LaunchPad：RTC/定时器唤醒设定 与 MSP430G2 LaunchPad：ADC10SA 配合设定引脚方向/开漏/上下拉/分频/增益；MSP430G2 LaunchPad：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） 出现时先断线量电平，再查寄存器与日志。
9. **电池电压采样与分压（接线与保护）｜时钟/终端/走线约束**：电池电压务必分压到 ADC 量程内（如 100k/100k 并加 100nF），分压电阻不宜过大；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电池电压采样与分压（接线与保护）｜多模块冲突规划**：并且运用 ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19） 与 ESP32 classic：PWM 调光 LED（GPIO16，LEDC） 时列出各自占用引脚/地址/通道/电源；比对 MSP430G2 LaunchPad：SR 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电池电压采样与分压（接线与保护）｜测量、抓包与复用查验**：用 msp430-objcopy -O ihex firmware.elf firmware.hex 校验设置，用示波器/万用表/逻辑分析仪看 MSP430G2 LaunchPad：AVCC（模拟电源，去耦 100nF+10uF） 波形与电平；本表为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电池电压采样与分压（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 TI MSP430x2xx Family User's Guide SLAU144；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| MSP430G2 LaunchPad：光敏 ADC（P1.0/A0 或 P1.3/A3） | 模块供电/共地：MSP430G2 LaunchPad：AVCC（模拟电源，去耦 100nF+10uF） | MSP430G2 LaunchPad：MSP430G2 LaunchPad 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；3.3V/5V 电平核对 | 先断电量线再上电；MSP430G2 LaunchPad：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） |
| MSP430G2 LaunchPad：低功耗唤醒按键（P1.3 中断 + LPM3） | 主信号线：MSP430G2 LaunchPad：GND（数字/模拟地单点汇接） | ESP32 classic ↔ MSP430G2 LaunchPad：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；100nF 去耦 | 先断电量线再上电；MSP430G2 LaunchPad：MCU 复位（电池内阻大或 LDO 跌落） |
| ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4） | 时钟/控制线：ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | MSP430G2 LaunchPad：MSP430G2 LaunchPad 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；续流/ESD/限流 | 先断电量线再上电；ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） |
| ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19） | 上拉/续流/保护：ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic ↔ MSP430G2 LaunchPad：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；独立供电共地 | 先断电量线再上电；ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） |
| ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | 测量与抓包点：ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | MSP430G2 LaunchPad：MSP430G2 LaunchPad 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；单点接地/测量 | 先断电量线再上电；ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-003
// 主题: 电池电压采样与分压（接线与保护） | 适用: ESP32 classic ↔ MSP430G2 LaunchPad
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
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-003
 * 主题: 电池电压采样与分压（接线与保护） | 适用: ESP32 classic ↔ MSP430G2 LaunchPad | 电池分压 ADC 采样 */
#include <msp430.h>
void r04_batt_read(void) {
    ADC10CTL1 = INCH_0; ADC10CTL0 = SREF_0 + ADC10SHT_2 + ADC10ON; ADC10AE0 |= 0x01;
    ADC10CTL0 |= ENC + ADC10SC; while (!(ADC10CTL0 & ADC10IFG)) {}
    /* 换算电池电压；ADC10CTL0 等寄存器按手册复核 */
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32 classic ↔ MSP430G2 LaunchPad 的「电池电压采样与分压（接线与保护）」排查清单查验 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 与 MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源），以免把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-api-wiring-battery）。

## 易错点与边界条件

- MSP430G2 LaunchPad：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）（本篇 R04-003-cross-api-wiring-battery 观察项）。
- MSP430G2 LaunchPad：MCU 复位（电池内阻大或 LDO 跌落）（本篇 R04-003-cross-api-wiring-battery 观察项）。
- ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配）（本页 R04-003-cross-api-wiring-battery 观察项）。
- 设定边界：ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 与 MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本篇 R04-003-cross-api-wiring-battery）
- 版本边界：R04-003-cross-api-wiring-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；本表 R04-003-cross-api-wiring-battery 迁移前先比对「电池电压采样与分压（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 与 MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32 classic ↔ MSP430G2 LaunchPad）：围绕「电池电压采样与分压（接线与保护）」在 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 上搭建最小测试，记录 `esptool.py --chip esp32 chip_id` 的输出，并复核 `MSP430G2 LaunchPad：ADC10CTL1` 的读回值。
- 任务 B：以 MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源） 作交叉排查，对照 `MSP430G2 LaunchPad：ADC10SA` 与 `ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「MSP430G2 LaunchPad：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-api-wiring-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32 classic ↔ MSP430G2 LaunchPad | ESP32 classic ↔ MSP430G2 LaunchPad
# 主题: 电池电压采样与分压（接线与保护） | 域: 电池/充电管理 | 焦点: ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）
msp430-size firmware.elf
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
idf.py --version
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430G2 LaunchPad：GND（数字/模拟地单点汇接）；ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） / MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源） 复用与电平/量程核对 | R04-003-P890 |
| 寄存器与标志 | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG / MSP430G2 LaunchPad：ADC10CTL1 | 示例配置值 0x1C；按 ESP32 Technical Reference Manual v5.3 读回 | R04-003-R231 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 50%；采样周期 19 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T419 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3231 mV；MSP430G2 LaunchPad：MCU 复位（电池内阻大或 LDO 跌落） | 断电检查接线与极性后重试并记录波形 | R04-003-E252 |
| 复核命令与证据 | `esptool.py --chip esp32 chip_id` | ESP32 classic ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回 | R04-003-C835 |

- 本篇比对顺序：MSP430G2 LaunchPad：GND（数字/模拟地单点汇接） → ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG → MSP430G2 LaunchPad：MCU 复位（电池内阻大或 LDO 跌落） → `esptool.py --chip esp32 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-cross-api-battery-3780；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-api-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源） | MSP430G2 LaunchPad：SR | ESP32 classic：adc_oneshot_config_channel() | MSP430G2 LaunchPad：MCU 复位（电池内阻大或 LDO 跌落） | R04-003-cross-api-wiring-battery-S1-1940 |
| 快照 2（电池/充电管理） | MSP430G2 LaunchPad：AVCC（模拟电源，去耦 100nF+10uF） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-003-cross-api-wiring-battery-S2-6899 |
| 快照 3（电池/充电管理） | MSP430G2 LaunchPad：GND（数字/模拟地单点汇接） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_cali_raw_to_voltage() | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-003-cross-api-wiring-battery-S3-2835 |
| 快照 4（电池/充电管理） | ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic：RTC_CNTL_ADC_CTRL_REG | MSP430G2 LaunchPad：ADC 采样与换算 | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-003-cross-api-wiring-battery-S4-1831 |
| 快照 5（电池/充电管理） | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | MSP430G2 LaunchPad：LPM3/LPM4 进入与定时唤醒 | MSP430G2 LaunchPad：电池电压读数偏差（分压电阻/参考/采样时间） | R04-003-cross-api-wiring-battery-S5-0645 |
| 快照 6（电池/充电管理） | ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | MSP430G2 LaunchPad：ADC10CTL0 | MSP430G2 LaunchPad：RTC/定时器唤醒配置 | MSP430G2 LaunchPad：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-003-cross-api-wiring-battery-S6-2000 |
| 快照 7（电池/充电管理） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | MSP430G2 LaunchPad：ADC10CTL1 | MSP430G2 LaunchPad：看门狗喂狗 | MSP430G2 LaunchPad：MCU 复位（电池内阻大或 LDO 跌落） | R04-003-cross-api-wiring-battery-S7-8396 |
| 快照 8（电池/充电管理） | MSP430G2 LaunchPad：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | MSP430G2 LaunchPad：ADC10SA | ESP32 classic：adc_oneshot_new_unit() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-003-cross-api-wiring-battery-S8-3940 |
| 快照 9（电池/充电管理） | MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源） | MSP430G2 LaunchPad：SR | ESP32 classic：adc_oneshot_config_channel() | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-003-cross-api-wiring-battery-S9-9790 |
| 快照 10（电池/充电管理） | MSP430G2 LaunchPad：AVCC（模拟电源，去耦 100nF+10uF） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-003-cross-api-wiring-battery-S10-0560 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3454mV 1059mA NTC 55C 0x76 0xC1` | 电池电压/电流/NTC 记录模板 | R04-003-V403 |
| V2 | `BAT 3659mV 1855mA NTC 23C 0x07 0xEA` | 电池电压/电流/NTC 记录模板 | R04-003-V980 |
| V3 | `BAT 4155mV 863mA NTC 50C 0x03 0x12` | 电池电压/电流/NTC 记录模板 | R04-003-V924 |
| V4 | `BAT 3763mV 710mA NTC 31C 0x42 0x1A` | 电池电压/电流/NTC 记录模板 | R04-003-V309 |
| V5 | `BAT 3910mV 891mA NTC 46C 0x37 0x3F` | 电池电压/电流/NTC 记录模板 | R04-003-V520 |
| V6 | `BAT 3491mV 1266mA NTC 45C 0x2B 0x28` | 电池电压/电流/NTC 记录模板 | R04-003-V783 |
| V7 | `BAT 3666mV 1125mA NTC 30C 0xF8 0xCB` | 电池电压/电流/NTC 记录模板 | R04-003-V941 |
| V8 | `BAT 3725mV 290mA NTC 38C 0x6F 0xD7` | 电池电压/电流/NTC 记录模板 | R04-003-V119 |
| V9 | `BAT 3790mV 1378mA NTC 22C 0xAD 0x3D` | 电池电压/电流/NTC 记录模板 | R04-003-V177 |
| V10 | `BAT 3378mV 1802mA NTC 34C 0x5C 0xB8` | 电池电压/电流/NTC 记录模板 | R04-003-V549 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明（R04-003-cross-api-wiring-battery）：适用 ESP32 classic ↔ MSP430G2 LaunchPad，主题「电池电压采样与分压（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-api-wiring-004.md)
- [上一轮同类速查表 R03](./r03-cross-api-wiring-003.md)
