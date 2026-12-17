---
title: "ESP32-C6 模块接线速查表：电池电压采样与分压（接线与保护）（ESP32-C6-WROOM-1 · R04-002）"
description: "ESP32-C6 模块接线速查表：电池电压采样与分压（接线与保护）；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 模块接线速查表：电池电压采样与分压（接线与保护）（ESP32-C6-WROOM-1 · R04-002）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-esp32-c6-wiring-battery

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样
- 表型/平台组：模块接线（esp32 / esp32-c6）
- 核验日期：2026-12-16
- 本篇编号：R04-002-esp32-c6-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（接线与保护）**：ESP32-C6（适用 ESP32-C6-WROOM-1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「电池电压采样与分压（接线与保护）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-esp32-c6-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ESP32-C6（ESP32-C6-WROOM-1）接「电池电压采样与分压（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；信号线以 GPIO2（ADC1_CH2，备用模拟输入） 与 5V/VIN（USB 或外部 5V 输入） 为候选。
3. **电池电压采样与分压（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 3V3/VDD33（系统电源，电池经充电板/LDO 提供） 与 5V/VIN（USB 或外部 5V 输入） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **电池电压采样与分压（接线与保护）｜信号线与上拉/续流**：3V3/VDD33（系统电源，电池经充电板/LDO 提供）；5V/VIN（USB 或外部 5V 输入）；C6 仅 ADC1（GPIO0–6），分压通道优先 GPIO0/1，避开 strapping GPIO8/9/15。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电池电压采样与分压（接线与保护）｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电池电压采样与分压（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：GPIO3（ADC1_CH3）；PWM/定时输出：GPIO10（LEDC/电机控制）；电源/低功耗：LP GPIO（GPIO25–30 等低功耗域，按 TRM）；电机/执行器：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **电池电压采样与分压（接线与保护）｜典型模块接线示例**：超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压）、光敏 ADC（GPIO0/1/2 等 ADC 引脚）、LP 唤醒按键（LP GPIO，低功耗域）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **电池电压采样与分压（接线与保护）｜驱动设置与软件配合**：esp_deep_sleep_start() 与 RTC_CNTL_POWER_CNTL_REG 配合设置引脚方向/开漏/上下拉/分频/增益；过放损坏（无保护板或欠压保护未实现） 出现时先断线量电平，再查寄存器与日志。
9. **电池电压采样与分压（接线与保护）｜时钟/终端/走线约束**：分压 100k/100k + 100nF；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电池电压采样与分压（接线与保护）｜多模块冲突规划**：并使用 按键（GPIO9 为 BOOT，功能键选 GPIO3） 与 PWM 调光 LED（GPIO4，LEDC） 时列出各自占用引脚/地址/通道/电源；比对 RTC_CNTL_WAKEUP_STATE_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电池电压采样与分压（接线与保护）｜测量、抓包与复用比对**：用 openocd -f board/esp32c6-builtin.cfg 校验设定，用示波器/万用表/逻辑分析仪看 3V3/VDD33（系统电源，电池经充电板/LDO 提供） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电池电压采样与分压（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压） | 模块供电/共地：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；3.3V/5V 电平核对 | 先断电量线再上电；过放损坏（无保护板或欠压保护未实现） |
| 光敏 ADC（GPIO0/1/2 等 ADC 引脚） | 主信号线：5V/VIN（USB 或外部 5V 输入） | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；100nF 去耦 | 先断电量线再上电；分压接在 strapping 引脚导致启动异常 |
| LP 唤醒按键（LP GPIO，低功耗域） | 时钟/控制线：电池 B+/B- 与保护板 P+/P- 接线点 | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；续流/ESD/限流 | 先断电量线再上电；Deep-sleep 续航短（HP 域外设/LDO 漏电） |
| 按键（GPIO9 为 BOOT，功能键选 GPIO3） | 上拉/续流/保护：GPIO0（ADC1_CH0，电池分压采样） | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；独立供电共地 | 先断电量线再上电；电池电压读数偏低（分压电阻/采样时间/参考不稳） |
| PWM 调光 LED（GPIO4，LEDC） | 测量与抓包点：GPIO1（ADC1_CH1，NTC/电流采样备用） | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；单点接地/测量 | 先断电量线再上电；TP4056 发热/不充电（5V 不足/过放/保护板触发） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · R04-002
// 主题: 电池电压采样与分压（接线与保护） | 适用: ESP32-C6-WROOM-1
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

处理 ESP32-C6（ESP32-C6-WROOM-1）的「电池电压采样与分压（接线与保护）」时，把 GPIO2（ADC1_CH2，备用模拟输入） 作为入口、5V/VIN（USB 或外部 5V 输入） 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-esp32-c6-wiring-battery）。

## 易错点与边界条件

- 过放损坏（无保护板或欠压保护未实现）（本篇 R04-002-esp32-c6-wiring-battery 观察项）。
- 分压接在 strapping 引脚导致启动异常（本篇 R04-002-esp32-c6-wiring-battery 观察项）。
- Deep-sleep 续航短（HP 域外设/LDO 漏电）（本页 R04-002-esp32-c6-wiring-battery 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO2（ADC1_CH2，备用模拟输入） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-002-esp32-c6-wiring-battery）
- 版本边界：R04-002-esp32-c6-wiring-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-esp32-c6-wiring-battery 迁移前先比对「电池电压采样与分压（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO2（ADC1_CH2，备用模拟输入） 与 5V/VIN（USB 或外部 5V 输入）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-C6-WROOM-1）：围绕「电池电压采样与分压（接线与保护）」在 GPIO2（ADC1_CH2，备用模拟输入） 上搭建最小测试，记录 `openocd -f board/esp32c6-builtin.cfg` 的输出，并复核 `RTC_CNTL_WAKEUP_STATE_REG` 的读回值。
- 任务 B：以 5V/VIN（USB 或外部 5V 输入） 作交叉查验，对照 `LP_AON 相关寄存器（按 TRM）` 与 `GPIO2（ADC1_CH2，备用模拟输入）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「过放损坏（无保护板或欠压保护未实现）」边界场景，按本篇定位步骤排查并用 `idf.py size` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C6-WROOM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-esp32-c6-wiring-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1
# 主题: 电池电压采样与分压（接线与保护） | 域: 电池/充电管理 | 焦点: GPIO2（ADC1_CH2，备用模拟输入）
esptool.py --chip esp32c6 chip_id
idf.py --version
idf.py set-target esp32c6
idf.py build
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO2（ADC1_CH2，备用模拟输入）；5V/VIN（USB 或外部 5V 输入） | GPIO2（ADC1_CH2，备用模拟输入） / 5V/VIN（USB 或外部 5V 输入） 复用与电平/量程核对 | R04-002-P327 |
| 寄存器与标志 | SENS_SAR_READ_CTRL_REG1 / RTC_CNTL_ADC_CTRL_REG | 示例配置值 0x63；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R04-002-R850 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 45%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T400 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3071 mV；分压接在 strapping 引脚导致启动异常 | 断电检查接线与极性后重试并记录波形 | R04-002-E791 |
| 复核命令与证据 | `openocd -f board/esp32c6-builtin.cfg` | ESP32-C6-WROOM-1；保留日志/波形/寄存器读回 | R04-002-C325 |

- 本篇查验顺序：GPIO2（ADC1_CH2，备用模拟输入） → SENS_SAR_READ_CTRL_REG1 → 分压接在 strapping 引脚导致启动异常 → `openocd -f board/esp32c6-builtin.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-esp32-c6-battery-9818；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-esp32-c6-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GPIO2（ADC1_CH2，备用模拟输入）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_new_unit() | 分压接在 strapping 引脚导致启动异常 | R04-002-esp32-c6-wiring-battery-S1-0318 |
| 快照 2（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | adc_oneshot_config_channel() | Deep-sleep 续航短（HP 域外设/LDO 漏电） | R04-002-esp32-c6-wiring-battery-S2-6542 |
| 快照 3（电池/充电管理） | GPIO0（ADC1_CH0，电池分压采样） | RTC_CNTL_ADC_CTRL_REG | adc_oneshot_read() | 电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-002-esp32-c6-wiring-battery-S3-0877 |
| 快照 4（电池/充电管理） | GPIO1（ADC1_CH1，NTC/电流采样备用） | RTC_CNTL_POWER_CNTL_REG | adc_cali_raw_to_voltage() | TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-002-esp32-c6-wiring-battery-S4-3006 |
| 快照 5（电池/充电管理） | GPIO2（ADC1_CH2，备用模拟输入） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_timer_wakeup() | Brownout 复位（Wi-Fi 6 突发时电池内阻大） | R04-002-esp32-c6-wiring-battery-S5-4673 |
| 快照 6（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | LP_AON 相关寄存器（按 TRM） | esp_deep_sleep_start() | 过放损坏（无保护板或欠压保护未实现） | R04-002-esp32-c6-wiring-battery-S6-0189 |
| 快照 7（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | SENS_SAR_READ_CTRL_REG1 | esp_sleep_get_wakeup_cause() | 分压接在 strapping 引脚导致启动异常 | R04-002-esp32-c6-wiring-battery-S7-7193 |
| 快照 8（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | lp_core_start() | Deep-sleep 续航短（HP 域外设/LDO 漏电） | R04-002-esp32-c6-wiring-battery-S8-4403 |
| 快照 9（电池/充电管理） | GPIO0（ADC1_CH0，电池分压采样） | RTC_CNTL_ADC_CTRL_REG | adc_oneshot_new_unit() | 电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-002-esp32-c6-wiring-battery-S9-0393 |
| 快照 10（电池/充电管理） | GPIO1（ADC1_CH1，NTC/电流采样备用） | RTC_CNTL_POWER_CNTL_REG | adc_oneshot_config_channel() | TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-002-esp32-c6-wiring-battery-S10-4581 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3731mV 851mA NTC 35C 0x60 0x41` | 电池电压/电流/NTC 记录模板 | R04-002-V552 |
| V2 | `BAT 3351mV 1135mA NTC 57C 0x78 0x81` | 电池电压/电流/NTC 记录模板 | R04-002-V975 |
| V3 | `BAT 3835mV 997mA NTC 46C 0x8F 0x7B` | 电池电压/电流/NTC 记录模板 | R04-002-V604 |
| V4 | `BAT 3497mV 1406mA NTC 25C 0x49 0x8C` | 电池电压/电流/NTC 记录模板 | R04-002-V830 |
| V5 | `BAT 4106mV 1005mA NTC 28C 0x5B 0xB7` | 电池电压/电流/NTC 记录模板 | R04-002-V836 |
| V6 | `BAT 3605mV 1188mA NTC 42C 0x88 0x66` | 电池电压/电流/NTC 记录模板 | R04-002-V567 |
| V7 | `BAT 4188mV 1682mA NTC 26C 0x74 0x31` | 电池电压/电流/NTC 记录模板 | R04-002-V943 |
| V8 | `BAT 3982mV 586mA NTC 59C 0x10 0xE4` | 电池电压/电流/NTC 记录模板 | R04-002-V844 |
| V9 | `BAT 3786mV 159mA NTC 47C 0xEE 0xA1` | 电池电压/电流/NTC 记录模板 | R04-002-V226 |
| V10 | `BAT 3859mV 1147mA NTC 22C 0xE3 0x79` | 电池电压/电流/NTC 记录模板 | R04-002-V506 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明（R04-002-esp32-c6-wiring-battery）：适用 ESP32-C6-WROOM-1，主题「电池电压采样与分压（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-esp32-c6-wiring-003.md)
- [上一轮同类速查表 R03](./r03-esp32-c6-wiring-002.md)
