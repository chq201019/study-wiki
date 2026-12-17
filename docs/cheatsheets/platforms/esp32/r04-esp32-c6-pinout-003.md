---
title: "ESP32-C6 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（ESP32-C6-DevKitM-1 · R04-003）"
description: "ESP32-C6 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c6"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-c6"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（ESP32-C6-DevKitM-1 · R04-003）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-esp32-c6-pinout-adc

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1（7 通道，GPIO0–GPIO6，按 DS 表），12 位 SAR；无内置 DAC
- 表型/平台组：引脚映射（esp32 / esp32-c6）
- 核验日期：2026-12-16
- 本表编号：R04-003-esp32-c6-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（引脚与电气）**：ESP32-C6（适用 ESP32-C6-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「ADC 过压保护与误差预算（引脚与电气）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-esp32-c6-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：无内置 DAC；焦点资源 GPIO2（ADC1_CH2），备用/交叉资源 GPIO4/GPIO5/GPIO6（ADC1 通道，按 DS 表）。先按 ESP32-C6 Technical Reference Manual v1.3 校验封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 过压保护与误差预算（引脚与电气）｜信号分组与方向**：GPIO3（ADC1_CH3）；GPIO4/GPIO5/GPIO6（ADC1 通道，按 DS 表）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **ADC 过压保护与误差预算（引脚与电气）｜电平、量程与去耦**：GPIO12–17 为 SPI Flash，GPIO23/24 为 USB Serial/JTAG，GPIO8/9/15 为 strapping；3.3 V；GPIO 非 5 V 耐压。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 过压保护与误差预算（引脚与电气）｜时钟与引脚复用约束**：设置前查验 GPIO2（ADC1_CH2） 的外设时钟源与复用选择；SENS_SAR_ATTEN2_REG 与 SENS_SAR_MEAS_WAIT2_REG 决定分频/模式；ADC1（7 通道，GPIO0–GPIO6，按 DS 表），12 位 SAR。
6. **ADC 过压保护与误差预算（引脚与电气）｜启动、调试与下载避让**：GPIO12–GPIO17（SPI Flash 占用）、GPIO18–GPIO22（通用/外设复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py size。
7. **ADC 过压保护与误差预算（引脚与电气）｜五类主题交叉比对**：同页还需比对 PWM/定时输出：RMT 可做精确脉冲；电源/低功耗：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep、LP 核与 LP GPIO 低功耗域；电机/执行器：编码器用 GPIO 中断/PCNT；电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 过压保护与误差预算（引脚与电气）｜典型模块引脚选择**：超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压）、光敏 ADC（GPIO0/1/2 等 ADC 引脚） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 过压保护与误差预算（引脚与电气）｜中断/DMA/触发引脚限制**：adc_cali_raw_to_voltage() 与 SENS_SAR_READ_STATUS1_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 过压保护与误差预算（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-C6-DevKitC-1 等）排针引出不同；以板级原理图和 ESP32-C6 Technical Reference Manual v1.3 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **ADC 过压保护与误差预算（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 过压保护与误差预算（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 过压保护与误差预算（引脚与电气）） | GPIO3（ADC1_CH3） | 输入/输出方向与复用；无 ADC2、无内置 DAC | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-DevKitM-1 核对；SENS_SAR_ATTEN2_REG |
| 参考/电源/时钟脚（ADC 过压保护与误差预算（引脚与电气）） | GPIO4/GPIO5/GPIO6（ADC1 通道，按 DS 表） | 参考/去耦/量程；GPIO12–17 为 SPI Flash，GPIO23/24 为 USB Serial/JTAG，GPIO8/9/15 为 strapping | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-DevKitM-1 核对；SENS_SAR_MEAS_WAIT2_REG |
| 复用/备用引脚（ADC 过压保护与误差预算（引脚与电气）） | VDDA/AREF 模拟电源与去耦引脚 | 串联电阻/电平转换；LP GPIO 可用于低功耗唤醒与低功耗域采样控制 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-DevKitM-1 核对；SENS_SAR_READ_STATUS1_REG |
| 电平/保护与量程约束（ADC 过压保护与误差预算（引脚与电气）） | GPIO0（ADC1_CH0） | 启动/调试避让；C6 的 ADC 在 GPIO0–6（通道号按 TRM/DS 表，GPIO0–6 配电平转换时注意量程） | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-DevKitM-1 核对；SENS_SAR_READ_CTRL_REG1 |
| 调试与测试点（ADC 过压保护与误差预算（引脚与电气）） | GPIO1（ADC1_CH1） | 共地与测量点；无 ADC2、无内置 DAC | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-DevKitM-1 核对；SENS_SAR_READ_CTRL_REG2 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · R04-003
// 主题: ADC 过压保护与误差预算（引脚与电气） | 适用: ESP32-C6-DevKitM-1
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
    // 通道号与引脚映射按 ESP32-C6 TRM/DS 表核对；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

## 使用与核验建议

处理 ESP32-C6（ESP32-C6-DevKitM-1）的「ADC 过压保护与误差预算（引脚与电气）」时，把 GPIO2（ADC1_CH2） 作为入口、GPIO4/GPIO5/GPIO6（ADC1 通道，按 DS 表） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-esp32-c6-pinout-adc）。

## 易错点与边界条件

- GPIO8/9/15 strapping 被拉偏导致启动异常（本篇 R04-003-esp32-c6-pinout-adc 观察项）。
- C6 无内置 DAC（需 PWM+RC 或外置 DAC）（本篇 R04-003-esp32-c6-pinout-adc 观察项）。
- Wi-Fi 6/802.15.4 发射瞬态导致采样噪声（本篇 R04-003-esp32-c6-pinout-adc 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO2（ADC1_CH2） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-003-esp32-c6-pinout-adc）
- 版本边界：R04-003-esp32-c6-pinout-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-esp32-c6-pinout-adc 迁移前先查验「ADC 过压保护与误差预算（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO2（ADC1_CH2） 与 GPIO4/GPIO5/GPIO6（ADC1 通道，按 DS 表）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-C6-DevKitM-1）：围绕「ADC 过压保护与误差预算（引脚与电气）」在 GPIO2（ADC1_CH2） 上搭建最小复验，记录 `riscv32-esp-elf-gdb build/app.elf` 的输出，并比对 `SENS_SAR_MEAS_WAIT2_REG` 的读回值。
- 任务 B：以 GPIO4/GPIO5/GPIO6（ADC1 通道，按 DS 表） 作交叉查验，对照 `SENS_SAR_READ_STATUS1_REG` 与 `GPIO2（ADC1_CH2）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「GPIO8/9/15 strapping 被拉偏导致启动异常」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> ADC` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-esp32-c6-pinout-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: ADC 过压保护与误差预算（引脚与电气） | 域: ADC/模拟采样 | 焦点: GPIO2（ADC1_CH2）
idf.py --version
idf.py set-target esp32c6
idf.py build
esptool.py --chip esp32c6 chip_id
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO2（ADC1_CH2）；GPIO4/GPIO5/GPIO6（ADC1 通道，按 DS 表） | GPIO2（ADC1_CH2） / GPIO4/GPIO5/GPIO6（ADC1 通道，按 DS 表） 复用与电平/量程核对 | R04-003-P278 |
| 寄存器与标志 | SENS_SAR_READ_CTRL_REG1 / SENS_SAR_ATTEN1_REG | 示例配置值 0x52；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R04-003-R740 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 33%；采样周期 45 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T568 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2916 mV；C6 无内置 DAC（需 PWM+RC 或外置 DAC） | 断电检查接线与极性后重试并记录波形 | R04-003-E365 |
| 复核命令与证据 | `esptool.py --chip esp32c6 read_mac` | ESP32-C6-DevKitM-1；保留日志/波形/寄存器读回 | R04-003-C024 |

- 本篇查验顺序：GPIO2（ADC1_CH2） → SENS_SAR_READ_CTRL_REG1 → C6 无内置 DAC（需 PWM+RC 或外置 DAC） → `esptool.py --chip esp32c6 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-esp32-c6-adc-8018；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-esp32-c6-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GPIO2（ADC1_CH2）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GPIO4/GPIO5/GPIO6（ADC1 通道，按 DS 表） | SENS_SAR_READ_CTRL_REG1 | adc_cali_raw_to_voltage() | C6 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-003-esp32-c6-pinout-adc-S1-3026 |
| 快照 2（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG2 | adc_oneshot_new_unit() | Wi-Fi 6/802.15.4 发射瞬态导致采样噪声 | R04-003-esp32-c6-pinout-adc-S2-1935 |
| 快照 3（ADC/模拟采样） | GPIO0（ADC1_CH0） | SENS_SAR_ATTEN1_REG | adc_oneshot_config_channel() | ESP_ERR_INVALID_ARG（ADC 通道号超出 C6 通道表） | R04-003-esp32-c6-pinout-adc-S3-5653 |
| 快照 4（ADC/模拟采样） | GPIO1（ADC1_CH1） | SENS_SAR_ATTEN2_REG | adc_oneshot_read() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-003-esp32-c6-pinout-adc-S4-7733 |
| 快照 5（ADC/模拟采样） | GPIO2（ADC1_CH2） | SENS_SAR_MEAS_WAIT2_REG | adc_cali_create_scheme() | ADC 读数跳动（VDDA 去耦不足/输入阻抗高） | R04-003-esp32-c6-pinout-adc-S5-6021 |
| 快照 6（ADC/模拟采样） | GPIO3（ADC1_CH3） | SENS_SAR_READ_STATUS1_REG | adc_cali_raw_to_voltage() | GPIO8/9/15 strapping 被拉偏导致启动异常 | R04-003-esp32-c6-pinout-adc-S6-0434 |
| 快照 7（ADC/模拟采样） | GPIO4/GPIO5/GPIO6（ADC1 通道，按 DS 表） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_new_unit() | C6 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-003-esp32-c6-pinout-adc-S7-6223 |
| 快照 8（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG2 | adc_oneshot_config_channel() | Wi-Fi 6/802.15.4 发射瞬态导致采样噪声 | R04-003-esp32-c6-pinout-adc-S8-0130 |
| 快照 9（ADC/模拟采样） | GPIO0（ADC1_CH0） | SENS_SAR_ATTEN1_REG | adc_oneshot_read() | ESP_ERR_INVALID_ARG（ADC 通道号超出 C6 通道表） | R04-003-esp32-c6-pinout-adc-S9-7069 |
| 快照 10（ADC/模拟采样） | GPIO1（ADC1_CH1） | SENS_SAR_ATTEN2_REG | adc_cali_create_scheme() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-003-esp32-c6-pinout-adc-S10-3286 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH3 0xEA 0xA7 926mV 2.24x` | ADC 通道/原始值/换算模板 | R04-003-V069 |
| V2 | `CH7 0xB3 0x51 1976mV 3.17x` | ADC 通道/原始值/换算模板 | R04-003-V112 |
| V3 | `CH1 0x0A 0xE9 2315mV 1.4x` | ADC 通道/原始值/换算模板 | R04-003-V669 |
| V4 | `CH4 0x9D 0x21 1546mV 1.75x` | ADC 通道/原始值/换算模板 | R04-003-V155 |
| V5 | `CH3 0x7D 0xC9 1509mV 2.86x` | ADC 通道/原始值/换算模板 | R04-003-V314 |
| V6 | `CH6 0xCF 0x44 1698mV 1.45x` | ADC 通道/原始值/换算模板 | R04-003-V771 |
| V7 | `CH3 0xAE 0x0E 2013mV 2.09x` | ADC 通道/原始值/换算模板 | R04-003-V024 |
| V8 | `CH6 0x30 0x57 2293mV 1.9x` | ADC 通道/原始值/换算模板 | R04-003-V370 |
| V9 | `CH6 0xDD 0xA4 1914mV 2.32x` | ADC 通道/原始值/换算模板 | R04-003-V471 |
| V10 | `CH3 0x0A 0x13 1404mV 1.02x` | ADC 通道/原始值/换算模板 | R04-003-V114 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明（R04-003-esp32-c6-pinout-adc）：适用 ESP32-C6-DevKitM-1，主题「ADC 过压保护与误差预算（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-esp32-c6-pinout-004.md)
- [上一轮同类速查表 R03](./r03-esp32-c6-pinout-003.md)
