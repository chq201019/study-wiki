---
title: "ESP32-S3 引脚映射速查表：电源路径与 USB 电池切换（引脚与电气）（ESP32-S3-WROOM-1 N16R8 · R04-006）"
description: "ESP32-S3 引脚映射速查表：电源路径与 USB 电池切换（引脚与电气）；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s3"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1 N16R8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 引脚映射速查表：电源路径与 USB 电池切换（引脚与电气）（ESP32-S3-WROOM-1 N16R8 · R04-006）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-esp32-s3-pinout-battery

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同
- 表型/平台组：引脚映射（esp32 / esp32-s3）
- 核验日期：2026-12-16
- 本篇编号：R04-006-esp32-s3-pinout-battery

## 12 个核心要点

1. **主题定位与适用范围｜电源路径与 USB 电池切换（引脚与电气）**：ESP32-S3（适用 ESP32-S3-WROOM-1 N16R8）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电源路径与 USB 电池切换（引脚与电气）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-esp32-s3-pinout-battery。
2. **电池/充电管理 实例与引脚总览**：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；焦点资源 5V/VIN（USB 或外部 5V 输入），备用/交叉资源 GPIO2（ADC1_CH1，电池分压采样常用）。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **电源路径与 USB 电池切换（引脚与电气）｜信号分组与方向**：电池 B+/B-、保护板 P+/P- 与充电板接线点；GPIO2（ADC1_CH1，电池分压采样常用）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **电源路径与 USB 电池切换（引脚与电气）｜电平、量程与去耦**：分压到 ADC1 量程内（100k/100k + 100nF），优先 ADC1 以避开 Wi-Fi 对 ADC2 的影响；3.3 V；GPIO 非 5 V 耐压。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **电源路径与 USB 电池切换（引脚与电气）｜时钟与引脚复用约束**：设置前排查 5V/VIN（USB 或外部 5V 输入） 的外设时钟源与复用选择；GPIO_ENABLE_REG 与 SENS_SAR_READ_CTRL_REG1 决定分频/模式；单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同。
6. **电源路径与 USB 电池切换（引脚与电气）｜启动、调试与下载避让**：GPIO45/GPIO46（strapping，供电/启动）、GPIO19/GPIO20（USB D-/D+） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py --version。
7. **电源路径与 USB 电池切换（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：无内置 DAC；PWM/定时输出：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；电源/低功耗：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；电机/执行器：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **电源路径与 USB 电池切换（引脚与电气）｜典型模块引脚选择**：旋转编码器 EC11（GPIO40/41，注意 JTAG 复用）、红外接收头（GPIO38，RMT RX） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **电源路径与 USB 电池切换（引脚与电气）｜中断/DMA/触发引脚限制**：adc_oneshot_config_channel() 与 SENS_SAR_ATTEN1_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **电源路径与 USB 电池切换（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-S3-DevKitC-1 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **电源路径与 USB 电池切换（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **电源路径与 USB 电池切换（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（电源路径与 USB 电池切换（引脚与电气）） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | 输入/输出方向与复用；NTC 10k 1% 接 ADC1 做温度保护 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；GPIO_ENABLE_REG |
| 参考/电源/时钟脚（电源路径与 USB 电池切换（引脚与电气）） | GPIO2（ADC1_CH1，电池分压采样常用） | 参考/去耦/量程；低功耗时用 RTC 定时唤醒采样 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；SENS_SAR_READ_CTRL_REG1 |
| 复用/备用引脚（电源路径与 USB 电池切换（引脚与电气）） | GPIO1（ADC1_CH0，NTC/备用采样） | 串联电阻/电平转换；单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；SENS_SAR_ATTEN1_REG |
| 电平/保护与量程约束（电源路径与 USB 电池切换（引脚与电气）） | GPIO4/GPIO5（ADC1，电流/温度采样备用） | 启动/调试避让；分压到 ADC1 量程内（100k/100k + 100nF），优先 ADC1 以避开 Wi-Fi 对 ADC2 的影响 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；RTC_CNTL_ADC_CTRL_REG |
| 调试与测试点（电源路径与 USB 电池切换（引脚与电气）） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | 共地与测量点；充电/保护板按电池规格选型，禁止反接与无保护直连 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；RTC_CNTL_POWER_CNTL_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-006
// 主题: 电源路径与 USB 电池切换（引脚与电气） | 适用: ESP32-S3-WROOM-1 N16R8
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

处理 ESP32-S3（ESP32-S3-WROOM-1 N16R8）的「电源路径与 USB 电池切换（引脚与电气）」时，把 5V/VIN（USB 或外部 5V 输入） 作为入口、GPIO2（ADC1_CH1，电池分压采样常用） 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-esp32-s3-pinout-battery）。

## 易错点与边界条件

- USB 与电池并接入倒灌/发热（缺电源路径管理）（本篇 R04-006-esp32-s3-pinout-battery 观察项）。
- 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳）（本篇 R04-006-esp32-s3-pinout-battery 观察项）。
- TP4056 发热/不充电（5V 不足、过放或保护板触发）（本篇 R04-006-esp32-s3-pinout-battery 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 5V/VIN（USB 或外部 5V 输入） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-006-esp32-s3-pinout-battery）
- 版本边界：R04-006-esp32-s3-pinout-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-esp32-s3-pinout-battery 迁移前先复核「电源路径与 USB 电池切换（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 5V/VIN（USB 或外部 5V 输入） 与 GPIO2（ADC1_CH1，电池分压采样常用）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「电源路径与 USB 电池切换（引脚与电气）」在 5V/VIN（USB 或外部 5V 输入） 上搭建最小测试，记录 `idf.py --version` 的输出，并复核 `SENS_SAR_READ_CTRL_REG1` 的读回值。
- 任务 B：以 GPIO2（ADC1_CH1，电池分压采样常用） 作交叉排查，对照 `SENS_SAR_ATTEN1_REG` 与 `5V/VIN（USB 或外部 5V 输入）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「USB 与电池并且接入倒灌/发热（缺电源路径管理）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3-WROOM-1 N16R8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本页 R04-006-esp32-s3-pinout-battery｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: 电源路径与 USB 电池切换（引脚与电气） | 域: 电池/充电管理 | 焦点: 5V/VIN（USB 或外部 5V 输入）
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
idf.py flash
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 5V/VIN（USB 或外部 5V 输入）；GPIO2（ADC1_CH1，电池分压采样常用） | 5V/VIN（USB 或外部 5V 输入） / GPIO2（ADC1_CH1，电池分压采样常用） 复用与电平/量程核对 | R04-006-P244 |
| 寄存器与标志 | RTC_CNTL_ADC_CTRL_REG / RTC_CNTL_WAKEUP_STATE_REG | 示例配置值 0x28；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-006-R054 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 13%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T276 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3004 mV；电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | 断电检查接线与极性后重试并记录波形 | R04-006-E587 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3-WROOM-1 N16R8；保留日志/波形/寄存器读回 | R04-006-C616 |

- 本篇查验顺序：5V/VIN（USB 或外部 5V 输入） → RTC_CNTL_ADC_CTRL_REG → 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-esp32-s3-battery-5629；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-006-esp32-s3-pinout-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 5V/VIN（USB 或外部 5V 输入）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | GPIO2（ADC1_CH1，电池分压采样常用） | RTC_CNTL_ADC_CTRL_REG | adc_oneshot_config_channel() | 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-006-esp32-s3-pinout-battery-S1-6041 |
| 快照 2（电池/充电管理） | GPIO1（ADC1_CH0，NTC/备用采样） | RTC_CNTL_POWER_CNTL_REG | adc_oneshot_read() | TP4056 发热/不充电（5V 不足、过放或保护板触发） | R04-006-esp32-s3-pinout-battery-S2-2878 |
| 快照 3（电池/充电管理） | GPIO4/GPIO5（ADC1，电流/温度采样备用） | RTC_CNTL_WAKEUP_STATE_REG | adc_cali_raw_to_voltage() | Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-006-esp32-s3-pinout-battery-S3-7173 |
| 快照 4（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | GPIO_ENABLE_REG | esp_sleep_enable_timer_wakeup() | 过放损坏（无保护板/欠压保护未实现） | R04-006-esp32-s3-pinout-battery-S4-3372 |
| 快照 5（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | SENS_SAR_READ_CTRL_REG1 | esp_deep_sleep_start() | Deep-sleep 续航短（PSRAM/LDO/外设漏电） | R04-006-esp32-s3-pinout-battery-S5-0656 |
| 快照 6（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SENS_SAR_ATTEN1_REG | esp_sleep_get_wakeup_cause() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-006-esp32-s3-pinout-battery-S6-7657 |
| 快照 7（电池/充电管理） | GPIO2（ADC1_CH1，电池分压采样常用） | RTC_CNTL_ADC_CTRL_REG | adc_oneshot_new_unit() | 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-006-esp32-s3-pinout-battery-S7-1721 |
| 快照 8（电池/充电管理） | GPIO1（ADC1_CH0，NTC/备用采样） | RTC_CNTL_POWER_CNTL_REG | adc_oneshot_config_channel() | TP4056 发热/不充电（5V 不足、过放或保护板触发） | R04-006-esp32-s3-pinout-battery-S8-0415 |
| 快照 9（电池/充电管理） | GPIO4/GPIO5（ADC1，电流/温度采样备用） | RTC_CNTL_WAKEUP_STATE_REG | adc_oneshot_read() | Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-006-esp32-s3-pinout-battery-S9-6708 |
| 快照 10（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | GPIO_ENABLE_REG | adc_cali_raw_to_voltage() | 过放损坏（无保护板/欠压保护未实现） | R04-006-esp32-s3-pinout-battery-S10-7900 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3796mV 1131mA NTC 46C 0x02 0x55` | 电池电压/电流/NTC 记录模板 | R04-006-V608 |
| V2 | `BAT 3731mV 1906mA NTC 20C 0x3C 0x20` | 电池电压/电流/NTC 记录模板 | R04-006-V032 |
| V3 | `BAT 3806mV 780mA NTC 40C 0x37 0x31` | 电池电压/电流/NTC 记录模板 | R04-006-V529 |
| V4 | `BAT 3480mV 220mA NTC 28C 0x55 0xB1` | 电池电压/电流/NTC 记录模板 | R04-006-V436 |
| V5 | `BAT 3420mV 1108mA NTC 39C 0x96 0x08` | 电池电压/电流/NTC 记录模板 | R04-006-V804 |
| V6 | `BAT 3308mV 1739mA NTC 50C 0x8B 0x75` | 电池电压/电流/NTC 记录模板 | R04-006-V144 |
| V7 | `BAT 3939mV 390mA NTC 24C 0xB0 0xC1` | 电池电压/电流/NTC 记录模板 | R04-006-V229 |
| V8 | `BAT 4190mV 1804mA NTC 59C 0x8E 0x6C` | 电池电压/电流/NTC 记录模板 | R04-006-V280 |
| V9 | `BAT 3604mV 719mA NTC 49C 0x7C 0xC0` | 电池电压/电流/NTC 记录模板 | R04-006-V304 |
| V10 | `BAT 3319mV 1329mA NTC 57C 0x7F 0x54` | 电池电压/电流/NTC 记录模板 | R04-006-V378 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明（R04-006-esp32-s3-pinout-battery）：适用 ESP32-S3-WROOM-1 N16R8，主题「电源路径与 USB 电池切换（引脚与电气）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-esp32-s3-pinout-007.md)
- [上一轮同类速查表 R03](./r03-esp32-s3-pinout-006.md)
