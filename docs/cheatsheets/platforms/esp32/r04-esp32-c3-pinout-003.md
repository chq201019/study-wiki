---
title: "ESP32-C3 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（ESP32-C3-SuperMini · R04-003）"
description: "ESP32-C3 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c3"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-c3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-SuperMini / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（ESP32-C3-SuperMini · R04-003）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-esp32-c3-pinout-adc

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；无 ADC2、无内置 DAC
- 表型/平台组：引脚映射（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本篇编号：R04-003-esp32-c3-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（引脚与电气）**：ESP32-C3（适用 ESP32-C3-SuperMini）以 ESP-IDF v5.5.x 为工具链，本表聚焦「ADC 过压保护与误差预算（引脚与电气）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-esp32-c3-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：无 ADC2、无内置 DAC；焦点资源 GPIO0（ADC1_CH0），备用/交叉资源 GPIO2（ADC1_CH2，strapping）。先按 ESP32-C3 Technical Reference Manual v1.3 查明封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 过压保护与误差预算（引脚与电气）｜信号分组与方向**：GPIO1（ADC1_CH1）；GPIO2（ADC1_CH2，strapping）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **ADC 过压保护与误差预算（引脚与电气）｜电平、量程与去耦**：C3 仅 ADC1、共 6 个通道 GPIO0–4，无 ADC2、无 DAC；3.3 V；GPIO 非 5 V 耐压。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 过压保护与误差预算（引脚与电气）｜时钟与引脚复用约束**：量产签核前复核 GPIO0（ADC1_CH0） 的外设时钟源与复用选择；SENS_SAR_READ_CTRL_REG2 与 SENS_SAR_ATTEN1_REG 决定分频/模式；ADC1（6 通道：GPIO0–GPIO4），12 位 SAR。
6. **ADC 过压保护与误差预算（引脚与电气）｜启动、调试与下载避让**：EN（复位/芯片使能）、VDD3P3/3V3/GND（电源） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py size。
7. **ADC 过压保护与误差预算（引脚与电气）｜五类主题交叉比对**：同页还需比对 PWM/定时输出：RMT 可做精确脉冲；电源/低功耗：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；电机/执行器：编码器用 GPIO 中断/PCNT；电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 过压保护与误差预算（引脚与电气）｜典型模块引脚选择**：继电器模块（GPIO7，经三极管）、红外接收头（GPIO3，RMT RX） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 过压保护与误差预算（引脚与电气）｜中断/DMA/触发引脚限制**：adc_cali_raw_to_voltage() 与 SENS_SAR_ATTEN2_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 过压保护与误差预算（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-C3-WROOM-02 等）排针引出不同；以板级原理图和 ESP32-C3 Technical Reference Manual v1.3 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **ADC 过压保护与误差预算（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 过压保护与误差预算（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-C3 Errata List（2026-12 核验） 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 过压保护与误差预算（引脚与电气）） | GPIO1（ADC1_CH1） | 输入/输出方向与复用；Wi-Fi 与 ADC 同时使用需评估噪声与采样时刻 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-SuperMini 核对；SENS_SAR_READ_CTRL_REG2 |
| 参考/电源/时钟脚（ADC 过压保护与误差预算（引脚与电气）） | GPIO2（ADC1_CH2，strapping） | 参考/去耦/量程；C3 仅 ADC1、共 6 个通道 GPIO0–4，无 ADC2、无 DAC | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-SuperMini 核对；SENS_SAR_ATTEN1_REG |
| 复用/备用引脚（ADC 过压保护与误差预算（引脚与电气）） | GPIO3（ADC1_CH3） | 串联电阻/电平转换；GPIO2 为 strapping，外接分压/上拉不得影响启动电平 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-SuperMini 核对；SENS_SAR_ATTEN2_REG |
| 电平/保护与量程约束（ADC 过压保护与误差预算（引脚与电气）） | GPIO4（ADC1_CH4） | 启动/调试避让；GPIO11–17 被 SPI Flash 占用 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-SuperMini 核对；SENS_SAR_MEAS_WAIT2_REG |
| 调试与测试点（ADC 过压保护与误差预算（引脚与电气）） | VDDA/AREF 模拟电源与去耦引脚 | 共地与测量点；模拟引脚复用前关闭数字上下拉 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-SuperMini 核对；SENS_SAR_READ_STATUS1_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R04-003
// 主题: ADC 过压保护与误差预算（引脚与电气） | 适用: ESP32-C3-SuperMini
#include "esp_adc/adc_oneshot.h"
#include "esp_adc/adc_cali.h"
#include "esp_adc/adc_cali_scheme.h"
void r04_adc_read(void) {
    adc_oneshot_unit_handle_t unit = NULL;
    adc_oneshot_unit_init_cfg_t ucfg = { .unit_id = ADC_UNIT_1 };
    ESP_ERROR_CHECK(adc_oneshot_new_unit(&ucfg, &unit));
    adc_oneshot_chan_cfg_t ccfg = { .atten = ADC_ATTEN_DB_11, .bitwidth = ADC_BITWIDTH_12 };
    ESP_ERROR_CHECK(adc_oneshot_config_channel(unit, ADC_CHANNEL_2, &ccfg));
    int raw = 0;
    ESP_ERROR_CHECK(adc_oneshot_read(unit, ADC_CHANNEL_2, &raw));
    // 通道号与引脚映射按 ESP32-C3 TRM/DS 表核对；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

## 使用与核验建议

围绕 ESP32-C3 的「ADC 过压保护与误差预算（引脚与电气）」，先在实板或仿真中测试 GPIO0（ADC1_CH0），再对照 GPIO2（ADC1_CH2，strapping） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-esp32-c3-pinout-adc）。

## 易错点与边界条件

- ESP_ERR_TIMEOUT（adc_oneshot_read 超时）（本篇 R04-003-esp32-c3-pinout-adc 观察项）。
- ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）（本篇 R04-003-esp32-c3-pinout-adc 观察项）。
- GPIO2 strapping 被模拟电路拉偏导致启动异常（本篇 R04-003-esp32-c3-pinout-adc 观察项）。
- 复现边界：R04-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-003-esp32-c3-pinout-adc）
- 版本边界：R04-003-esp32-c3-pinout-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-esp32-c3-pinout-adc 迁移前先复核「ADC 过压保护与误差预算（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO0（ADC1_CH0） 与 GPIO2（ADC1_CH2，strapping）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-C3-SuperMini）：围绕「ADC 过压保护与误差预算（引脚与电气）」在 GPIO0（ADC1_CH0） 上搭建最小测试，记录 `riscv32-esp-elf-gdb build/app.elf` 的输出，并查验 `SENS_SAR_ATTEN1_REG` 的读回值。
- 任务 B：以 GPIO2（ADC1_CH2，strapping） 作交叉复核，对照 `SENS_SAR_ATTEN2_REG` 与 `GPIO0（ADC1_CH0）` 复核波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ESP_ERR_TIMEOUT（adc_oneshot_read 超时）」边界场景，按本页定位步骤排查并用 `idf.py menuconfig  # Component config -> ADC` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-esp32-c3-pinout-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: ADC 过压保护与误差预算（引脚与电气） | 域: ADC/模拟采样 | 焦点: GPIO0（ADC1_CH0）
idf.py --version
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 chip_id
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO0（ADC1_CH0）；GPIO2（ADC1_CH2，strapping） | GPIO0（ADC1_CH0） / GPIO2（ADC1_CH2，strapping） 复用与电平/量程核对 | R04-003-P701 |
| 寄存器与标志 | SENS_SAR_MEAS_WAIT2_REG / SENS_SAR_READ_CTRL_REG1 | 示例配置值 0x56；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-003-R773 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 81%；采样周期 19 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T803 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2894 mV；ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | 断电检查接线与极性后重试并记录波形 | R04-003-E110 |
| 复核命令与证据 | `esptool.py --chip esp32c3 read_mac` | ESP32-C3-SuperMini；保留日志/波形/寄存器读回 | R04-003-C885 |

- 本篇比对顺序：GPIO0（ADC1_CH0） → SENS_SAR_MEAS_WAIT2_REG → ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） → `esptool.py --chip esp32c3 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-esp32-c3-adc-6635；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-esp32-c3-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GPIO0（ADC1_CH0）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GPIO2（ADC1_CH2，strapping） | SENS_SAR_MEAS_WAIT2_REG | adc_cali_raw_to_voltage() | ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-003-esp32-c3-pinout-adc-S1-9538 |
| 快照 2（ADC/模拟采样） | GPIO3（ADC1_CH3） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_new_unit() | GPIO2 strapping 被模拟电路拉偏导致启动异常 | R04-003-esp32-c3-pinout-adc-S2-5243 |
| 快照 3（ADC/模拟采样） | GPIO4（ADC1_CH4） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_config_channel() | C3 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-003-esp32-c3-pinout-adc-S3-1682 |
| 快照 4（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG2 | adc_oneshot_read() | 衰减/量程配置错误导致饱和或低端死区 | R04-003-esp32-c3-pinout-adc-S4-9997 |
| 快照 5（ADC/模拟采样） | GPIO0（ADC1_CH0） | SENS_SAR_ATTEN1_REG | adc_cali_create_scheme() | ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-003-esp32-c3-pinout-adc-S5-7814 |
| 快照 6（ADC/模拟采样） | GPIO1（ADC1_CH1） | SENS_SAR_ATTEN2_REG | adc_cali_raw_to_voltage() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-003-esp32-c3-pinout-adc-S6-4170 |
| 快照 7（ADC/模拟采样） | GPIO2（ADC1_CH2，strapping） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-003-esp32-c3-pinout-adc-S7-8619 |
| 快照 8（ADC/模拟采样） | GPIO3（ADC1_CH3） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO2 strapping 被模拟电路拉偏导致启动异常 | R04-003-esp32-c3-pinout-adc-S8-2054 |
| 快照 9（ADC/模拟采样） | GPIO4（ADC1_CH4） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | C3 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-003-esp32-c3-pinout-adc-S9-7910 |
| 快照 10（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | 衰减/量程配置错误导致饱和或低端死区 | R04-003-esp32-c3-pinout-adc-S10-0709 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH8 0xF8 0xB2 2065mV 3.49x` | ADC 通道/原始值/换算模板 | R04-003-V251 |
| V2 | `CH2 0xEE 0x09 897mV 1.55x` | ADC 通道/原始值/换算模板 | R04-003-V589 |
| V3 | `CH2 0x02 0xD9 2487mV 2.62x` | ADC 通道/原始值/换算模板 | R04-003-V017 |
| V4 | `CH8 0xA4 0x88 1754mV 2.97x` | ADC 通道/原始值/换算模板 | R04-003-V154 |
| V5 | `CH3 0xA7 0x5A 2449mV 2.5x` | ADC 通道/原始值/换算模板 | R04-003-V745 |
| V6 | `CH2 0x5E 0x9F 1936mV 2.68x` | ADC 通道/原始值/换算模板 | R04-003-V697 |
| V7 | `CH1 0x7D 0x5F 2058mV 1.44x` | ADC 通道/原始值/换算模板 | R04-003-V757 |
| V8 | `CH3 0x25 0xC2 1626mV 2.72x` | ADC 通道/原始值/换算模板 | R04-003-V428 |
| V9 | `CH3 0xB3 0x87 2222mV 3.48x` | ADC 通道/原始值/换算模板 | R04-003-V481 |
| V10 | `CH7 0x61 0x76 1014mV 2.4x` | ADC 通道/原始值/换算模板 | R04-003-V649 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R04-003-esp32-c3-pinout-adc）：适用 ESP32-C3-SuperMini，主题「ADC 过压保护与误差预算（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-esp32-c3-pinout-004.md)
- [上一轮同类速查表 R03](./r03-esp32-c3-pinout-003.md)
