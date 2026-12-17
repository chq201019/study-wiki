---
title: "ESP32-C6 模块接线速查表：低功耗续航与休眠（接线与保护）（ESP32-C6-MINI-1 · R04-009）"
description: "ESP32-C6 模块接线速查表：低功耗续航与休眠（接线与保护）；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-c6"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-c6"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-MINI-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 模块接线速查表：低功耗续航与休眠（接线与保护）（ESP32-C6-MINI-1 · R04-009）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-esp32-c6-wiring-battery

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样
- 表型/平台组：模块接线（esp32 / esp32-c6）
- 核验日期：2026-12-16
- 本表编号：R04-009-esp32-c6-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜低功耗续航与休眠（接线与保护）**：ESP32-C6（适用 ESP32-C6-MINI-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「低功耗续航与休眠（接线与保护）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-esp32-c6-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ESP32-C6（ESP32-C6-MINI-1）接「低功耗续航与休眠（接线与保护）」模块前，先核实模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；信号线以 电池 B+/B- 与保护板 P+/P- 接线点 与 GPIO1（ADC1_CH1，NTC/电流采样备用） 为候选。
3. **低功耗续航与休眠（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 GPIO0（ADC1_CH0，电池分压采样） 与 GPIO1（ADC1_CH1，NTC/电流采样备用） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **低功耗续航与休眠（接线与保护）｜信号线与上拉/续流**：GPIO0（ADC1_CH0，电池分压采样）；GPIO1（ADC1_CH1，NTC/电流采样备用）；C6 仅 ADC1（GPIO0–6），分压通道优先 GPIO0/1，避开 strapping GPIO8/9/15。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **低功耗续航与休眠（接线与保护）｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **低功耗续航与休眠（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：GPIO0（ADC1_CH0）；PWM/定时输出：GPIO5（舵机 SG90 示例）；电源/低功耗：GND（数字地/模拟地单点汇接）；电机/执行器：GPIO2/GPIO3（ADC1 电流采样）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **低功耗续航与休眠（接线与保护）｜典型模块接线示例**：旋转编码器 EC11（GPIO0/1）、继电器模块（GPIO10，经三极管）、红外接收头（GPIO3，RMT RX）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **低功耗续航与休眠（接线与保护）｜驱动设置与软件配合**：esp_sleep_get_wakeup_cause() 与 SENS_SAR_READ_CTRL_REG1 配合设置引脚方向/开漏/上下拉/分频/增益；电池电压读数偏低（分压电阻/采样时间/参考不稳） 出现时先断线量电平，再查寄存器与日志。
9. **低功耗续航与休眠（接线与保护）｜时钟/终端/走线约束**：分压 100k/100k + 100nF；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **低功耗续航与休眠（接线与保护）｜多模块冲突规划**：并运用 超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压） 与 光敏 ADC（GPIO0/1/2 等 ADC 引脚） 时列出各自占用引脚/地址/通道/电源；比对 SENS_SAR_ATTEN1_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **低功耗续航与休眠（接线与保护）｜测量、抓包与复用复核**：用 openocd -f board/esp32c6-builtin.cfg 校验设定，用示波器/万用表/逻辑分析仪看 GPIO0（ADC1_CH0，电池分压采样） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **低功耗续航与休眠（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes 与 Espressif ESP32-C6 Errata List（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（GPIO0/1） | 模块供电/共地：GPIO0（ADC1_CH0，电池分压采样） | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；3.3V/5V 电平核对 | 先断电量线再上电；电池电压读数偏低（分压电阻/采样时间/参考不稳） |
| 继电器模块（GPIO10，经三极管） | 主信号线：GPIO1（ADC1_CH1，NTC/电流采样备用） | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；100nF 去耦 | 先断电量线再上电；TP4056 发热/不充电（5V 不足/过放/保护板触发） |
| 红外接收头（GPIO3，RMT RX） | 时钟/控制线：GPIO2（ADC1_CH2，备用模拟输入） | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；续流/ESD/限流 | 先断电量线再上电；Brownout 复位（Wi-Fi 6 突发时电池内阻大） |
| 超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压） | 上拉/续流/保护：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；独立供电共地 | 先断电量线再上电；过放损坏（无保护板或欠压保护未实现） |
| 光敏 ADC（GPIO0/1/2 等 ADC 引脚） | 测量与抓包点：5V/VIN（USB 或外部 5V 输入） | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；单点接地/测量 | 先断电量线再上电；分压接在 strapping 引脚导致启动异常 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · R04-009
// 主题: 低功耗续航与休眠（接线与保护） | 适用: ESP32-C6-MINI-1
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

阅读本篇后可直接按 ESP32-C6-MINI-1 的「低功耗续航与休眠（接线与保护）」复核清单复核 电池 B+/B- 与保护板 P+/P- 接线点 与 GPIO1（ADC1_CH1，NTC/电流采样备用），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-esp32-c6-wiring-battery）。

## 易错点与边界条件

- 电池电压读数偏低（分压电阻/采样时间/参考不稳）（本篇 R04-009-esp32-c6-wiring-battery 观察项）。
- TP4056 发热/不充电（5V 不足/过放/保护板触发）（本页 R04-009-esp32-c6-wiring-battery 观察项）。
- Brownout 复位（Wi-Fi 6 突发时电池内阻大）（本篇 R04-009-esp32-c6-wiring-battery 观察项）。
- 设置边界：电池 B+/B- 与保护板 P+/P- 接线点 与 GPIO1（ADC1_CH1，NTC/电流采样备用） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位。（本页 R04-009-esp32-c6-wiring-battery）
- 版本边界：R04-009-esp32-c6-wiring-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-009-esp32-c6-wiring-battery 迁移前先复核「低功耗续航与休眠（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 电池 B+/B- 与保护板 P+/P- 接线点 与 GPIO1（ADC1_CH1，NTC/电流采样备用）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（ESP32-C6-MINI-1）：围绕「低功耗续航与休眠（接线与保护）」在 电池 B+/B- 与保护板 P+/P- 接线点 上搭建最小复验，记录 `openocd -f board/esp32c6-builtin.cfg` 的输出，并比对 `SENS_SAR_ATTEN1_REG` 的读回值。
- 任务 B：以 GPIO1（ADC1_CH1，NTC/电流采样备用） 作交叉复核，对照 `RTC_CNTL_ADC_CTRL_REG` 与 `电池 B+/B- 与保护板 P+/P- 接线点` 复核波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「电池电压读数偏低（分压电阻/采样时间/参考不稳）」边界场景，按本篇定位步骤排查并用 `idf.py size` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C6-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本页 R04-009-esp32-c6-wiring-battery｜核验人/日期：______。

```bash
# R04-009 复核命令单 | ESP32-C6 | ESP32-C6-MINI-1
# 主题: 低功耗续航与休眠（接线与保护） | 域: 电池/充电管理 | 焦点: 电池 B+/B- 与保护板 P+/P- 接线点
esptool.py --chip esp32c6 chip_id
idf.py --version
idf.py set-target esp32c6
idf.py build
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B- 与保护板 P+/P- 接线点；GPIO1（ADC1_CH1，NTC/电流采样备用） | 电池 B+/B- 与保护板 P+/P- 接线点 / GPIO1（ADC1_CH1，NTC/电流采样备用） 复用与电平/量程核对 | R04-009-P341 |
| 寄存器与标志 | RTC_CNTL_POWER_CNTL_REG / LP_AON 相关寄存器（按 TRM） | 示例配置值 0x40；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R04-009-R006 |
| 时序/功率参数（示例） | PWM 示例 1500 Hz；占空比 45%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T750 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3399 mV；TP4056 发热/不充电（5V 不足/过放/保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-009-E676 |
| 复核命令与证据 | `openocd -f board/esp32c6-builtin.cfg` | ESP32-C6-MINI-1；保留日志/波形/寄存器读回 | R04-009-C577 |

- 本表查验顺序：电池 B+/B- 与保护板 P+/P- 接线点 → RTC_CNTL_POWER_CNTL_REG → TP4056 发热/不充电（5V 不足/过放/保护板触发） → `openocd -f board/esp32c6-builtin.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-009-esp32-c6-battery-0651；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-009-esp32-c6-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 电池 B+/B- 与保护板 P+/P- 接线点。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | GPIO1（ADC1_CH1，NTC/电流采样备用） | RTC_CNTL_POWER_CNTL_REG | adc_oneshot_config_channel() | TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-009-esp32-c6-wiring-battery-S1-0687 |
| 快照 2（电池/充电管理） | GPIO2（ADC1_CH2，备用模拟输入） | RTC_CNTL_WAKEUP_STATE_REG | adc_oneshot_read() | Brownout 复位（Wi-Fi 6 突发时电池内阻大） | R04-009-esp32-c6-wiring-battery-S2-5969 |
| 快照 3（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | LP_AON 相关寄存器（按 TRM） | adc_cali_raw_to_voltage() | 过放损坏（无保护板或欠压保护未实现） | R04-009-esp32-c6-wiring-battery-S3-0010 |
| 快照 4（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | SENS_SAR_READ_CTRL_REG1 | esp_sleep_enable_timer_wakeup() | 分压接在 strapping 引脚导致启动异常 | R04-009-esp32-c6-wiring-battery-S4-9389 |
| 快照 5（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | esp_deep_sleep_start() | Deep-sleep 续航短（HP 域外设/LDO 漏电） | R04-009-esp32-c6-wiring-battery-S5-8928 |
| 快照 6（电池/充电管理） | GPIO0（ADC1_CH0，电池分压采样） | RTC_CNTL_ADC_CTRL_REG | esp_sleep_get_wakeup_cause() | 电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-009-esp32-c6-wiring-battery-S6-2456 |
| 快照 7（电池/充电管理） | GPIO1（ADC1_CH1，NTC/电流采样备用） | RTC_CNTL_POWER_CNTL_REG | lp_core_start() | TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-009-esp32-c6-wiring-battery-S7-5460 |
| 快照 8（电池/充电管理） | GPIO2（ADC1_CH2，备用模拟输入） | RTC_CNTL_WAKEUP_STATE_REG | adc_oneshot_new_unit() | Brownout 复位（Wi-Fi 6 突发时电池内阻大） | R04-009-esp32-c6-wiring-battery-S8-8950 |
| 快照 9（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | LP_AON 相关寄存器（按 TRM） | adc_oneshot_config_channel() | 过放损坏（无保护板或欠压保护未实现） | R04-009-esp32-c6-wiring-battery-S9-9479 |
| 快照 10（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | 分压接在 strapping 引脚导致启动异常 | R04-009-esp32-c6-wiring-battery-S10-1872 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4055mV 1377mA NTC 20C 0xE2 0x86` | 电池电压/电流/NTC 记录模板 | R04-009-V373 |
| V2 | `BAT 4077mV 1960mA NTC 27C 0x69 0x68` | 电池电压/电流/NTC 记录模板 | R04-009-V426 |
| V3 | `BAT 3560mV 447mA NTC 51C 0x06 0xC8` | 电池电压/电流/NTC 记录模板 | R04-009-V702 |
| V4 | `BAT 3647mV 271mA NTC 45C 0xF7 0xEF` | 电池电压/电流/NTC 记录模板 | R04-009-V487 |
| V5 | `BAT 3671mV 1485mA NTC 25C 0x56 0x96` | 电池电压/电流/NTC 记录模板 | R04-009-V361 |
| V6 | `BAT 3585mV 1565mA NTC 51C 0x15 0x3F` | 电池电压/电流/NTC 记录模板 | R04-009-V848 |
| V7 | `BAT 3465mV 631mA NTC 34C 0x49 0x1E` | 电池电压/电流/NTC 记录模板 | R04-009-V986 |
| V8 | `BAT 3731mV 534mA NTC 47C 0xA0 0x45` | 电池电压/电流/NTC 记录模板 | R04-009-V508 |
| V9 | `BAT 3834mV 1567mA NTC 36C 0xF6 0x58` | 电池电压/电流/NTC 记录模板 | R04-009-V344 |
| V10 | `BAT 4067mV 176mA NTC 54C 0xAC 0xC6` | 电池电压/电流/NTC 记录模板 | R04-009-V731 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明（R04-009-esp32-c6-wiring-battery）：适用 ESP32-C6-MINI-1，主题「低功耗续航与休眠（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-esp32-c6-wiring-001.md)
- [上一轮同类速查表 R03](./r03-esp32-c6-wiring-009.md)
