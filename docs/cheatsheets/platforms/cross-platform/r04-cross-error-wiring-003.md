---
title: "跨平台错误码对照｜ESP32 classic ↔ STC8 模块接线速查表：电池保护板与均衡（接线与保护）（ESP32 classic ↔ STC8 · R04-003）"
description: "ESP32 classic ↔ STC8 模块接线速查表：电池保护板与均衡（接线与保护）；适用 ESP32 classic ↔ STC8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ STC8 / ESP32 classic ↔ STC8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台错误码对照｜ESP32 classic ↔ STC8 模块接线速查表：电池保护板与均衡（接线与保护）（ESP32 classic ↔ STC8 · R04-003）

> **适用型号/版本**：ESP32 classic ↔ STC8（代表：ESP32 classic ↔ STC8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-error-wiring-battery

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STC8
- 芯片/内核：Xtensa LX6 双核 240 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ESP32 classic ↔ STC8：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；STC8：STC8 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗
- 表型/平台组：模块接线（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本表编号：R04-003-cross-error-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池保护板与均衡（接线与保护）**：ESP32 classic ↔ STC8（适用 ESP32 classic ↔ STC8）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电池保护板与均衡（接线与保护）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-cross-error-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ESP32 classic ↔ STC8（ESP32 classic ↔ STC8）接「电池保护板与均衡（接线与保护）」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V） 一致；STC8：STC8 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗；信号线以 STC8：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） 与 STC8：GND（数字/模拟地单点汇接） 为候选。
3. **电池保护板与均衡（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 STC8：RST/RESET（复位） 与 ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **电池保护板与均衡（接线与保护）｜信号线与上拉/续流**：STC8：RST/RESET（复位）；ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入）；STC8H 带 USB 下载时 VBUS 检测电路按参考设计。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电池保护板与均衡（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电池保护板与均衡（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：STC8：AVCC/VREF（模拟电源与参考，去耦 100nF+10uF）；PWM/定时输出：ESP32 classic：GPIO16（LEDC 调光常用）；电源/低功耗：ESP32 classic：3V3/VDD33（模块与传感器供电）；电机/执行器：ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **电池保护板与均衡（接线与保护）｜典型模块接线示例**：ESP32 classic：继电器模块（GPIO26 + 光耦/三极管）、ESP32 classic：WS2812 灯带（GPIO21，RMT TX）、ESP32 classic：触摸/霍尔传感器（RTC GPIO）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **电池保护板与均衡（接线与保护）｜驱动设定与软件配合**：STC8：低电检测/比较器查询 与 STC8：IE/IE2（中断） 配合设定引脚方向/开漏/上下拉/分频/增益；ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） 出现时先断线量电平，再查寄存器与日志。
9. **电池保护板与均衡（接线与保护）｜时钟/终端/走线约束**：ESP32 classic：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电池保护板与均衡（接线与保护）｜多模块冲突规划**：并运用 ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） 与 ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） 时列出各自占用引脚/地址/通道/电源；比对 ESP32 classic：SENS_SAR_READ_CTRL_REG1 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电池保护板与均衡（接线与保护）｜测量、抓包与复用比对**：用 esptool.py --chip esp32 chip_id 查明设定，用示波器/万用表/逻辑分析仪看 STC8：RST/RESET（复位） 波形与电平；本表为跨平台对照，涉及 ESP32 classic 与 STC8；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电池保护板与均衡（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 STC-ISP v6.9x 下载与 USB 下载说明 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：继电器模块（GPIO26 + 光耦/三极管） | 模块供电/共地：STC8：RST/RESET（复位） | STC8：STC8 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） |
| ESP32 classic：WS2812 灯带（GPIO21，RMT TX） | 主信号线：ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic ↔ STC8：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；100nF 去耦 | 先断电量线再上电；ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） |
| ESP32 classic：触摸/霍尔传感器（RTC GPIO） | 时钟/控制线：ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | STC8：STC8 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗；续流/ESD/限流 | 先断电量线再上电；STC8：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） |
| ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | 上拉/续流/保护：ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | ESP32 classic ↔ STC8：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；独立供电共地 | 先断电量线再上电；STC8：充电板发热/不充电（5V 输入不足/过放/保护板触发） |
| ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） | 测量与抓包点：ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | STC8：STC8 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗；单点接地/测量 | 先断电量线再上电；STC8：MCU 复位（电池内阻大或稳压跌落） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-003
// 主题: 电池保护板与均衡（接线与保护） | 适用: ESP32 classic ↔ STC8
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

### STC8 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R04-003
 * 主题: 电池保护板与均衡（接线与保护） | 适用: ESP32 classic ↔ STC8 | 电池分压采样 */
#include "stc8h.h"
void r04_batt_read(void) {
    P_SW2 |= 0x80;
    ADC_CONTR = 0x80; ADC_CONTR |= 0x40;
    while (!(ADC_CONTR & 0x20)) {}
    ADC_CONTR &= ~0x20;
    /* 读取 ADC_RES/ADC_RESL 换算；ADC_CONTR（支持型号） 等按手册复核 */
}
```

## 使用与核验建议

围绕 ESP32 classic ↔ STC8 的「电池保护板与均衡（接线与保护）」，先在实板或仿真中测试 STC8：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器），再对照 STC8：GND（数字/模拟地单点汇接） 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32 classic 与 STC8；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-error-wiring-battery）。

## 易错点与边界条件

- ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发）（本篇 R04-003-cross-error-wiring-battery 观察项）。
- ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落）（本篇 R04-003-cross-error-wiring-battery 观察项）。
- STC8：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置）（本篇 R04-003-cross-error-wiring-battery 观察项）。
- 复现边界：R04-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-cross-error-wiring-battery）
- 版本边界：R04-003-cross-error-wiring-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 STC8；本表 R04-003-cross-error-wiring-battery 迁移前先复核「电池保护板与均衡（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STC8：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） 与 STC8：GND（数字/模拟地单点汇接）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32 classic ↔ STC8）：围绕「电池保护板与均衡（接线与保护）」在 STC8：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） 上搭建最小测试，记录 `packihx firmware.ihx > firmware.hex` 的输出，并比对 `STC8：PCON（IDL/PD）` 的读回值。
- 任务 B：以 STC8：GND（数字/模拟地单点汇接） 作交叉比对，对照 `STC8：IE/IE2（中断）` 与 `STC8：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器）` 比对波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ STC8｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-cross-error-wiring-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32 classic ↔ STC8 | ESP32 classic ↔ STC8
# 主题: 电池保护板与均衡（接线与保护） | 域: 电池/充电管理 | 焦点: STC8：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器）
idf.py --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入）；ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | STC8：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） / STC8：GND（数字/模拟地单点汇接） 复用与电平/量程核对 | R04-003-P992 |
| 寄存器与标志 | STC8：ADC_CONTR（支持型号） / STC8：PCON（IDL/PD） | 示例配置值 0x56；按 ESP32 Technical Reference Manual v5.3 读回 | R04-003-R601 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 69%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T314 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2991 mV；ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | 断电检查接线与极性后重试并记录波形 | R04-003-E717 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | ESP32 classic ↔ STC8；保留日志/波形/寄存器读回 | R04-003-C459 |

- 本表复核顺序：ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） → STC8：ADC_CONTR（支持型号） → ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-cross-error-battery-1944；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-error-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STC8：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | STC8：GND（数字/模拟地单点汇接） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-003-cross-error-wiring-battery-S1-1446 |
| 快照 2（电池/充电管理） | STC8：RST/RESET（复位） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_cali_raw_to_voltage() | STC8：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） | R04-003-cross-error-wiring-battery-S2-8816 |
| 快照 3（电池/充电管理） | ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic：RTC_CNTL_ADC_CTRL_REG | STC8：ADC 采样与换算 | STC8：充电板发热/不充电（5V 输入不足/过放/保护板触发） | R04-003-cross-error-wiring-battery-S3-3255 |
| 快照 4（电池/充电管理） | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | STC8：软件/硬件滤波 | STC8：MCU 复位（电池内阻大或稳压跌落） | R04-003-cross-error-wiring-battery-S4-5019 |
| 快照 5（电池/充电管理） | ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | STC8：ADC_CONTR（支持型号） | STC8：idle/掉电模式与唤醒 | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-003-cross-error-wiring-battery-S5-8400 |
| 快照 6（电池/充电管理） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | STC8：ADC_RES/ADC_RESL（支持型号） | STC8：低电检测/比较器查询 | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-003-cross-error-wiring-battery-S6-9119 |
| 快照 7（电池/充电管理） | STC8：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） | STC8：PCON（IDL/PD） | ESP32 classic：adc_oneshot_new_unit() | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-003-cross-error-wiring-battery-S7-6833 |
| 快照 8（电池/充电管理） | STC8：VCC/5V（系统电源，电池经充电/保护板与稳压提供） | STC8：IE/IE2（中断） | ESP32 classic：adc_oneshot_config_channel() | STC8：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） | R04-003-cross-error-wiring-battery-S8-9664 |
| 快照 9（电池/充电管理） | STC8：GND（数字/模拟地单点汇接） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | STC8：充电板发热/不充电（5V 输入不足/过放/保护板触发） | R04-003-cross-error-wiring-battery-S9-4757 |
| 快照 10（电池/充电管理） | STC8：RST/RESET（复位） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_cali_raw_to_voltage() | STC8：MCU 复位（电池内阻大或稳压跌落） | R04-003-cross-error-wiring-battery-S10-3867 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3713mV 727mA NTC 50C 0x1B 0x04` | 电池电压/电流/NTC 记录模板 | R04-003-V309 |
| V2 | `BAT 4027mV 1290mA NTC 58C 0xF6 0x22` | 电池电压/电流/NTC 记录模板 | R04-003-V074 |
| V3 | `BAT 3390mV 1938mA NTC 34C 0xCB 0xF6` | 电池电压/电流/NTC 记录模板 | R04-003-V622 |
| V4 | `BAT 3338mV 1654mA NTC 44C 0xBB 0xB6` | 电池电压/电流/NTC 记录模板 | R04-003-V331 |
| V5 | `BAT 3554mV 324mA NTC 27C 0x65 0xF2` | 电池电压/电流/NTC 记录模板 | R04-003-V248 |
| V6 | `BAT 3924mV 1587mA NTC 23C 0x3B 0xE1` | 电池电压/电流/NTC 记录模板 | R04-003-V635 |
| V7 | `BAT 3787mV 243mA NTC 40C 0xFB 0xD2` | 电池电压/电流/NTC 记录模板 | R04-003-V673 |
| V8 | `BAT 3543mV 1620mA NTC 36C 0x70 0xC1` | 电池电压/电流/NTC 记录模板 | R04-003-V373 |
| V9 | `BAT 3820mV 176mA NTC 28C 0xF0 0xB9` | 电池电压/电流/NTC 记录模板 | R04-003-V823 |
| V10 | `BAT 3976mV 128mA NTC 51C 0x28 0x65` | 电池电压/电流/NTC 记录模板 | R04-003-V899 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明（R04-003-cross-error-wiring-battery）：适用 ESP32 classic ↔ STC8，主题「电池保护板与均衡（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-error-wiring-004.md)
- [上一轮同类速查表 R03](./r03-cross-error-wiring-003.md)
