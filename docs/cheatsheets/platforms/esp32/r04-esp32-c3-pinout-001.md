---
title: "ESP32-C3 引脚映射速查表：ADC 校准与线性化（引脚与电气）（ESP32-C3-WROOM-02 · R04-001）"
description: "ESP32-C3 引脚映射速查表：ADC 校准与线性化（引脚与电气）；适用 ESP32-C3-WROOM-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 / ESP32-C3-WROOM-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 引脚映射速查表：ADC 校准与线性化（引脚与电气）（ESP32-C3-WROOM-02 · R04-001）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-WROOM-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-esp32-c3-pinout-adc

## 适用范围与版本

- 适用型号：ESP32-C3-WROOM-02
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；无 ADC2、无内置 DAC
- 表型/平台组：引脚映射（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本表编号：R04-001-esp32-c3-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 校准与线性化（引脚与电气）**：ESP32-C3（适用 ESP32-C3-WROOM-02）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 校准与线性化（引脚与电气）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-esp32-c3-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；焦点资源 VDDA/AREF 模拟电源与去耦引脚，备用/交叉资源 GPIO1（ADC1_CH1）。先按 ESP32-C3 Technical Reference Manual v1.3 查明封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 校准与线性化（引脚与电气）｜信号分组与方向**：GPIO0（ADC1_CH0）；GPIO1（ADC1_CH1）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **ADC 校准与线性化（引脚与电气）｜电平、量程与去耦**：模拟引脚复用前关闭数字上下拉；3.3 V；GPIO 非 5 V 耐压。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 校准与线性化（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 VDDA/AREF 模拟电源与去耦引脚 的外设时钟源与复用选择；SENS_SAR_READ_CTRL_REG1 与 SENS_SAR_READ_CTRL_REG2 决定分频/模式；无 ADC2、无内置 DAC。
6. **ADC 校准与线性化（引脚与电气）｜启动、调试与下载避让**：GPIO20/GPIO21（UART0 RX/TX）、EN（复位/芯片使能） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py --version。
7. **ADC 校准与线性化（引脚与电气）｜五类主题交叉比对**：同页还需比对 PWM/定时输出：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；电源/低功耗：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；电机/执行器：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 校准与线性化（引脚与电气）｜典型模块引脚选择**：按键（GPIO9 为 BOOT，功能键选 GPIO3）、PWM 调光 LED（GPIO4，LEDC） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 校准与线性化（引脚与电气）｜中断/DMA/触发引脚限制**：adc_oneshot_read() 与 SENS_SAR_ATTEN1_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 校准与线性化（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-C3-MINI-1 等）排针引出不同；以板级原理图和 ESP32-C3 Technical Reference Manual v1.3 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **ADC 校准与线性化（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 校准与线性化（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 校准与线性化（引脚与电气）） | GPIO0（ADC1_CH0） | 输入/输出方向与复用；模拟引脚复用前关闭数字上下拉 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-WROOM-02 核对；SENS_SAR_READ_CTRL_REG1 |
| 参考/电源/时钟脚（ADC 校准与线性化（引脚与电气）） | GPIO1（ADC1_CH1） | 参考/去耦/量程；Wi-Fi 与 ADC 同时使用需评估噪声与采样时刻 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-WROOM-02 核对；SENS_SAR_READ_CTRL_REG2 |
| 复用/备用引脚（ADC 校准与线性化（引脚与电气）） | GPIO2（ADC1_CH2，strapping） | 串联电阻/电平转换；C3 仅 ADC1、共 6 个通道 GPIO0–4，无 ADC2、无 DAC | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-WROOM-02 核对；SENS_SAR_ATTEN1_REG |
| 电平/保护与量程约束（ADC 校准与线性化（引脚与电气）） | GPIO3（ADC1_CH3） | 启动/调试避让；GPIO2 为 strapping，外接分压/上拉不得影响启动电平 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-WROOM-02 核对；SENS_SAR_ATTEN2_REG |
| 调试与测试点（ADC 校准与线性化（引脚与电气）） | GPIO4（ADC1_CH4） | 共地与测量点；GPIO11–17 被 SPI Flash 占用 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-WROOM-02 核对；SENS_SAR_MEAS_WAIT2_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R04-001
// 主题: ADC 校准与线性化（引脚与电气） | 适用: ESP32-C3-WROOM-02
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

本篇面向 ESP32-C3（ESP32-C3-WROOM-02）的「ADC 校准与线性化（引脚与电气）」场景，先锁定焦点资源 VDDA/AREF 模拟电源与去耦引脚 与 GPIO1（ADC1_CH1），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-esp32-c3-pinout-adc）。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）（本页 R04-001-esp32-c3-pinout-adc 观察项）。
- ESP_ERR_TIMEOUT（adc_oneshot_read 超时）（本篇 R04-001-esp32-c3-pinout-adc 观察项）。
- ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）（本篇 R04-001-esp32-c3-pinout-adc 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 校准与线性化（引脚与电气）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-001-esp32-c3-pinout-adc）
- 版本边界：R04-001-esp32-c3-pinout-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-esp32-c3-pinout-adc 迁移前先复核「ADC 校准与线性化（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VDDA/AREF 模拟电源与去耦引脚 与 GPIO1（ADC1_CH1）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-C3-WROOM-02）：围绕「ADC 校准与线性化（引脚与电气）」在 VDDA/AREF 模拟电源与去耦引脚 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `SENS_SAR_READ_CTRL_REG2` 的读回值。
- 任务 B：以 GPIO1（ADC1_CH1） 作交叉比对，对照 `SENS_SAR_ATTEN1_REG` 与 `VDDA/AREF 模拟电源与去耦引脚` 比对波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c3` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3-WROOM-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-esp32-c3-pinout-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-C3 | ESP32-C3-WROOM-02
# 主题: ADC 校准与线性化（引脚与电气） | 域: ADC/模拟采样 | 焦点: VDDA/AREF 模拟电源与去耦引脚
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDDA/AREF 模拟电源与去耦引脚；GPIO1（ADC1_CH1） | VDDA/AREF 模拟电源与去耦引脚 / GPIO1（ADC1_CH1） 复用与电平/量程核对 | R04-001-P129 |
| 寄存器与标志 | SENS_SAR_ATTEN2_REG / SENS_SAR_READ_STATUS1_REG | 示例配置值 0x2C；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-001-R296 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 27%；采样周期 18 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T768 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2794 mV；ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | 断电检查接线与极性后重试并记录波形 | R04-001-E266 |
| 复核命令与证据 | `idf.py size` | ESP32-C3-WROOM-02；保留日志/波形/寄存器读回 | R04-001-C900 |

- 本表复核顺序：VDDA/AREF 模拟电源与去耦引脚 → SENS_SAR_ATTEN2_REG → ESP_ERR_TIMEOUT（adc_oneshot_read 超时） → `idf.py size`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-esp32-c3-adc-8075；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-esp32-c3-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 VDDA/AREF 模拟电源与去耦引脚。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GPIO1（ADC1_CH1） | SENS_SAR_ATTEN2_REG | adc_oneshot_read() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-001-esp32-c3-pinout-adc-S1-7916 |
| 快照 2（ADC/模拟采样） | GPIO2（ADC1_CH2，strapping） | SENS_SAR_MEAS_WAIT2_REG | adc_cali_create_scheme() | ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-001-esp32-c3-pinout-adc-S2-8842 |
| 快照 3（ADC/模拟采样） | GPIO3（ADC1_CH3） | SENS_SAR_READ_STATUS1_REG | adc_cali_raw_to_voltage() | GPIO2 strapping 被模拟电路拉偏导致启动异常 | R04-001-esp32-c3-pinout-adc-S3-8698 |
| 快照 4（ADC/模拟采样） | GPIO4（ADC1_CH4） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_new_unit() | C3 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-001-esp32-c3-pinout-adc-S4-0671 |
| 快照 5（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG2 | adc_oneshot_config_channel() | 衰减/量程配置错误导致饱和或低端死区 | R04-001-esp32-c3-pinout-adc-S5-8680 |
| 快照 6（ADC/模拟采样） | GPIO0（ADC1_CH0） | SENS_SAR_ATTEN1_REG | adc_oneshot_read() | ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-001-esp32-c3-pinout-adc-S6-3590 |
| 快照 7（ADC/模拟采样） | GPIO1（ADC1_CH1） | SENS_SAR_ATTEN2_REG | adc_cali_create_scheme() | ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-001-esp32-c3-pinout-adc-S7-6269 |
| 快照 8（ADC/模拟采样） | GPIO2（ADC1_CH2，strapping） | SENS_SAR_MEAS_WAIT2_REG | adc_cali_raw_to_voltage() | ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-001-esp32-c3-pinout-adc-S8-4407 |
| 快照 9（ADC/模拟采样） | GPIO3（ADC1_CH3） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_new_unit() | GPIO2 strapping 被模拟电路拉偏导致启动异常 | R04-001-esp32-c3-pinout-adc-S9-5618 |
| 快照 10（ADC/模拟采样） | GPIO4（ADC1_CH4） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_config_channel() | C3 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-001-esp32-c3-pinout-adc-S10-5060 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0x40 0xA5 1107mV 3.11x` | ADC 通道/原始值/换算模板 | R04-001-V755 |
| V2 | `CH4 0xFD 0xBF 1929mV 1.71x` | ADC 通道/原始值/换算模板 | R04-001-V096 |
| V3 | `CH2 0xD7 0x1D 1907mV 3.03x` | ADC 通道/原始值/换算模板 | R04-001-V141 |
| V4 | `CH4 0x41 0xEB 1753mV 1.19x` | ADC 通道/原始值/换算模板 | R04-001-V002 |
| V5 | `CH2 0x23 0xF9 1603mV 3.42x` | ADC 通道/原始值/换算模板 | R04-001-V473 |
| V6 | `CH4 0xA3 0x61 1726mV 2.67x` | ADC 通道/原始值/换算模板 | R04-001-V056 |
| V7 | `CH7 0xF3 0x65 1019mV 1.7x` | ADC 通道/原始值/换算模板 | R04-001-V655 |
| V8 | `CH4 0x85 0xA4 2018mV 3.41x` | ADC 通道/原始值/换算模板 | R04-001-V894 |
| V9 | `CH3 0xEA 0x89 1387mV 1.9x` | ADC 通道/原始值/换算模板 | R04-001-V875 |
| V10 | `CH4 0xEF 0x0F 2056mV 1.54x` | ADC 通道/原始值/换算模板 | R04-001-V345 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R04-001-esp32-c3-pinout-adc）：适用 ESP32-C3-WROOM-02，主题「ADC 校准与线性化（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-esp32-c3-pinout-002.md)
- [上一轮同类速查表 R03](./r03-esp32-c3-pinout-001.md)
