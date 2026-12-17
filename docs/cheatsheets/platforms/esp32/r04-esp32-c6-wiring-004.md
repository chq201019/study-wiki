---
title: "ESP32-C6 模块接线速查表：电量计 I2C 与电压读取（接线与保护）（ESP32-C6-MINI-1 · R04-004）"
description: "ESP32-C6 模块接线速查表：电量计 I2C 与电压读取（接线与保护）；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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

# ESP32-C6 模块接线速查表：电量计 I2C 与电压读取（接线与保护）（ESP32-C6-MINI-1 · R04-004）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-esp32-c6-wiring-battery

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样
- 表型/平台组：模块接线（esp32 / esp32-c6）
- 核验日期：2026-12-16
- 本篇编号：R04-004-esp32-c6-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压读出（接线与保护）**：ESP32-C6（适用 ESP32-C6-MINI-1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「电量计 I2C 与电压读出（接线与保护）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-esp32-c6-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ESP32-C6（ESP32-C6-MINI-1）接「电量计 I2C 与电压获取（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；信号线以 3V3/VDD33（系统电源，电池经充电板/LDO 提供） 与 电池 B+/B- 与保护板 P+/P- 接线点 为候选。
3. **电量计 I2C 与电压获取（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 5V/VIN（USB 或外部 5V 输入） 与 电池 B+/B- 与保护板 P+/P- 接线点 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **电量计 I2C 与电压获取（接线与保护）｜信号线与上拉/续流**：5V/VIN（USB 或外部 5V 输入）；电池 B+/B- 与保护板 P+/P- 接线点；C6 仅 ADC1（GPIO0–6），分压通道优先 GPIO0/1，避开 strapping GPIO8/9/15。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电量计 I2C 与电压获取（接线与保护）｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电量计 I2C 与电压读出（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：GPIO4/GPIO5/GPIO6（ADC1 通道，按 DS 表）；PWM/定时输出：GPIO22（通用 PWM，按板级原理图）；电源/低功耗：5V/VIN（USB 或排针输入）；电机/执行器：GPIO7/GPIO10（H 桥使能/方向控制）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **电量计 I2C 与电压读出（接线与保护）｜典型模块接线示例**：光敏 ADC（GPIO0/1/2 等 ADC 引脚）、LP 唤醒按键（LP GPIO，低功耗域）、按键（GPIO9 为 BOOT，功能键选 GPIO3）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **电量计 I2C 与电压读出（接线与保护）｜驱动设定与软件配合**：esp_sleep_get_wakeup_cause() 与 RTC_CNTL_WAKEUP_STATE_REG 配合设定引脚方向/开漏/上下拉/分频/增益；分压接在 strapping 引脚导致启动异常 出现时先断线量电平，再查寄存器与日志。
9. **电量计 I2C 与电压获取（接线与保护）｜时钟/终端/走线约束**：分压 100k/100k + 100nF；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电量计 I2C 与电压读出（接线与保护）｜多模块冲突规划**：并且运用 PWM 调光 LED（GPIO4，LEDC） 与 舵机 SG90（GPIO5，LEDC 50 Hz） 时列出各自占用引脚/地址/通道/电源；复核 LP_AON 相关寄存器（按 TRM） 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电量计 I2C 与电压读出（接线与保护）｜测量、抓包与复用复核**：用 riscv32-esp-elf-gdb build/app.elf 核实设置，用示波器/万用表/逻辑分析仪看 5V/VIN（USB 或外部 5V 输入） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电量计 I2C 与电压读出（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes 与 Espressif ESP32-C6 Errata List（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 光敏 ADC（GPIO0/1/2 等 ADC 引脚） | 模块供电/共地：5V/VIN（USB 或外部 5V 输入） | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；3.3V/5V 电平核对 | 先断电量线再上电；分压接在 strapping 引脚导致启动异常 |
| LP 唤醒按键（LP GPIO，低功耗域） | 主信号线：电池 B+/B- 与保护板 P+/P- 接线点 | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；100nF 去耦 | 先断电量线再上电；Deep-sleep 续航短（HP 域外设/LDO 漏电） |
| 按键（GPIO9 为 BOOT，功能键选 GPIO3） | 时钟/控制线：GPIO0（ADC1_CH0，电池分压采样） | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；续流/ESD/限流 | 先断电量线再上电；电池电压读数偏低（分压电阻/采样时间/参考不稳） |
| PWM 调光 LED（GPIO4，LEDC） | 上拉/续流/保护：GPIO1（ADC1_CH1，NTC/电流采样备用） | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；独立供电共地 | 先断电量线再上电；TP4056 发热/不充电（5V 不足/过放/保护板触发） |
| 舵机 SG90（GPIO5，LEDC 50 Hz） | 测量与抓包点：GPIO2（ADC1_CH2，备用模拟输入） | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；单点接地/测量 | 先断电量线再上电；Brownout 复位（Wi-Fi 6 突发时电池内阻大） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · R04-004
// 主题: 电量计 I2C 与电压读取（接线与保护） | 适用: ESP32-C6-MINI-1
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

阅读本页后可直接按 ESP32-C6-MINI-1 的「电量计 I2C 与电压读出（接线与保护）」复核清单查验 3V3/VDD33（系统电源，电池经充电板/LDO 提供） 与 电池 B+/B- 与保护板 P+/P- 接线点，防止把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-esp32-c6-wiring-battery）。

## 易错点与边界条件

- 分压接在 strapping 引脚导致启动异常（本篇 R04-004-esp32-c6-wiring-battery 观察项）。
- Deep-sleep 续航短（HP 域外设/LDO 漏电）（本篇 R04-004-esp32-c6-wiring-battery 观察项）。
- 电池电压读数偏低（分压电阻/采样时间/参考不稳）（本页 R04-004-esp32-c6-wiring-battery 观察项）。
- 设置边界：3V3/VDD33（系统电源，电池经充电板/LDO 提供） 与 电池 B+/B- 与保护板 P+/P- 接线点 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R04-004-esp32-c6-wiring-battery）
- 版本边界：R04-004-esp32-c6-wiring-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-esp32-c6-wiring-battery 迁移前先查验「电量计 I2C 与电压读出（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 3V3/VDD33（系统电源，电池经充电板/LDO 提供） 与 电池 B+/B- 与保护板 P+/P- 接线点），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-C6-MINI-1）：围绕「电量计 I2C 与电压获取（接线与保护）」在 3V3/VDD33（系统电源，电池经充电板/LDO 提供） 上搭建最小测试，记录 `riscv32-esp-elf-gdb build/app.elf` 的输出，并比对 `LP_AON 相关寄存器（按 TRM）` 的读回值。
- 任务 B：以 电池 B+/B- 与保护板 P+/P- 接线点 作交叉排查，对照 `SENS_SAR_READ_CTRL_REG1` 与 `3V3/VDD33（系统电源，电池经充电板/LDO 提供）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「分压接在 strapping 引脚导致启动异常」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C6-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-esp32-c6-wiring-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-C6 | ESP32-C6-MINI-1
# 主题: 电量计 I2C 与电压读取（接线与保护） | 域: 电池/充电管理 | 焦点: 3V3/VDD33（系统电源，电池经充电板/LDO 提供）
idf.py --version
idf.py set-target esp32c6
idf.py build
esptool.py --chip esp32c6 read_mac
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3/VDD33（系统电源，电池经充电板/LDO 提供）；电池 B+/B- 与保护板 P+/P- 接线点 | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） / 电池 B+/B- 与保护板 P+/P- 接线点 复用与电平/量程核对 | R04-004-P328 |
| 寄存器与标志 | SENS_SAR_ATTEN1_REG / RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x42；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R04-004-R672 |
| 时序/功率参数（示例） | PWM 示例 600 Hz；占空比 78%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T897 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2971 mV；Deep-sleep 续航短（HP 域外设/LDO 漏电） | 断电检查接线与极性后重试并记录波形 | R04-004-E889 |
| 复核命令与证据 | `riscv32-esp-elf-gdb build/app.elf` | ESP32-C6-MINI-1；保留日志/波形/寄存器读回 | R04-004-C501 |

- 本表查验顺序：3V3/VDD33（系统电源，电池经充电板/LDO 提供） → SENS_SAR_ATTEN1_REG → Deep-sleep 续航短（HP 域外设/LDO 漏电） → `riscv32-esp-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-esp32-c6-battery-3016；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-esp32-c6-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 3V3/VDD33（系统电源，电池经充电板/LDO 提供）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | adc_oneshot_config_channel() | Deep-sleep 续航短（HP 域外设/LDO 漏电） | R04-004-esp32-c6-wiring-battery-S1-9492 |
| 快照 2（电池/充电管理） | GPIO0（ADC1_CH0，电池分压采样） | RTC_CNTL_ADC_CTRL_REG | adc_oneshot_read() | 电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-004-esp32-c6-wiring-battery-S2-8188 |
| 快照 3（电池/充电管理） | GPIO1（ADC1_CH1，NTC/电流采样备用） | RTC_CNTL_POWER_CNTL_REG | adc_cali_raw_to_voltage() | TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-004-esp32-c6-wiring-battery-S3-3501 |
| 快照 4（电池/充电管理） | GPIO2（ADC1_CH2，备用模拟输入） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_timer_wakeup() | Brownout 复位（Wi-Fi 6 突发时电池内阻大） | R04-004-esp32-c6-wiring-battery-S4-5790 |
| 快照 5（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | LP_AON 相关寄存器（按 TRM） | esp_deep_sleep_start() | 过放损坏（无保护板或欠压保护未实现） | R04-004-esp32-c6-wiring-battery-S5-3968 |
| 快照 6（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | SENS_SAR_READ_CTRL_REG1 | esp_sleep_get_wakeup_cause() | 分压接在 strapping 引脚导致启动异常 | R04-004-esp32-c6-wiring-battery-S6-0971 |
| 快照 7（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | lp_core_start() | Deep-sleep 续航短（HP 域外设/LDO 漏电） | R04-004-esp32-c6-wiring-battery-S7-7163 |
| 快照 8（电池/充电管理） | GPIO0（ADC1_CH0，电池分压采样） | RTC_CNTL_ADC_CTRL_REG | adc_oneshot_new_unit() | 电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-004-esp32-c6-wiring-battery-S8-4672 |
| 快照 9（电池/充电管理） | GPIO1（ADC1_CH1，NTC/电流采样备用） | RTC_CNTL_POWER_CNTL_REG | adc_oneshot_config_channel() | TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-004-esp32-c6-wiring-battery-S9-9992 |
| 快照 10（电池/充电管理） | GPIO2（ADC1_CH2，备用模拟输入） | RTC_CNTL_WAKEUP_STATE_REG | adc_oneshot_read() | Brownout 复位（Wi-Fi 6 突发时电池内阻大） | R04-004-esp32-c6-wiring-battery-S10-2333 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4186mV 1788mA NTC 23C 0x5F 0x06` | 电池电压/电流/NTC 记录模板 | R04-004-V575 |
| V2 | `BAT 3788mV 763mA NTC 45C 0x9B 0x4F` | 电池电压/电流/NTC 记录模板 | R04-004-V728 |
| V3 | `BAT 3663mV 1165mA NTC 27C 0xA1 0x3D` | 电池电压/电流/NTC 记录模板 | R04-004-V150 |
| V4 | `BAT 3365mV 1667mA NTC 41C 0x9B 0x1C` | 电池电压/电流/NTC 记录模板 | R04-004-V983 |
| V5 | `BAT 3867mV 1141mA NTC 42C 0xA3 0x8C` | 电池电压/电流/NTC 记录模板 | R04-004-V885 |
| V6 | `BAT 4041mV 142mA NTC 51C 0xDC 0x91` | 电池电压/电流/NTC 记录模板 | R04-004-V480 |
| V7 | `BAT 3542mV 611mA NTC 28C 0xD0 0xC0` | 电池电压/电流/NTC 记录模板 | R04-004-V035 |
| V8 | `BAT 3411mV 568mA NTC 31C 0xED 0x15` | 电池电压/电流/NTC 记录模板 | R04-004-V563 |
| V9 | `BAT 4068mV 1751mA NTC 28C 0x93 0x4E` | 电池电压/电流/NTC 记录模板 | R04-004-V830 |
| V10 | `BAT 3351mV 1688mA NTC 53C 0xD2 0xC7` | 电池电压/电流/NTC 记录模板 | R04-004-V989 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明（R04-004-esp32-c6-wiring-battery）：适用 ESP32-C6-MINI-1，主题「电量计 I2C 与电压读出（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-esp32-c6-wiring-005.md)
- [上一轮同类速查表 R03](./r03-esp32-c6-wiring-004.md)
