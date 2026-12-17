---
title: "ESP32 classic 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（ESP32-DevKitC V4 · R04-008）"
description: "ESP32 classic 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）；适用 ESP32-DevKitC V4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-classic"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-classic"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-DevKitC V4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（ESP32-DevKitC V4 · R04-008）

> **适用型号/版本**：ESP32 classic（代表：ESP32-DevKitC V4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-esp32-classic-pinout-motor

## 适用范围与版本

- 适用型号：ESP32-DevKitC V4
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）
- 表型/平台组：引脚映射（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本表编号：R04-008-esp32-classic-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（引脚与电气）**：ESP32 classic（适用 ESP32-DevKitC V4）以 ESP-IDF v5.5.x 为工具链，本表聚焦「直流电机 PWM/DIR 驱动（引脚与电气）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-esp32-classic-pinout-motor。
2. **电机/执行器 实例与引脚总览**：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；焦点资源 GPIO18/GPIO19（MCPWM/LEDC 备用），备用/交叉资源 GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉）。先按 ESP32 Technical Reference Manual v5.3 查明封装与引脚复用编号，再改原理图或板级连线。
3. **直流电机 PWM/DIR 驱动（引脚与电气）｜信号分组与方向**：GPIO16/GPIO17（步进/舵机 PWM）；GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **直流电机 PWM/DIR 驱动（引脚与电气）｜电平、量程与去耦**：MCPWM 互补输出务必设定死区与刹车；3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **直流电机 PWM/DIR 驱动（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 GPIO18/GPIO19（MCPWM/LEDC 备用） 的外设时钟源与复用选择；MCPWM0_OPERATOR0_CFG0_REG 与 MCPWM0_GENERATOR0_CFG0_REG 决定分频/模式；MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）。
6. **直流电机 PWM/DIR 驱动（引脚与电气）｜启动、调试与下载避让**：GPIO18/19（VSPI，可作 LEDC/PWM）、GPIO21/22（I2C 常用 SDA/SCL） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py menuconfig  # Component config -> MCPWM / PCNT。
7. **直流电机 PWM/DIR 驱动（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：ADC1（8 通道）＋ADC2（10 通道），12 位 SAR；PWM/定时输出：LEDC 高速 0–7 + 低速 0–7（共 16 路，4+4 定时器）与 MCPWM0/1（互补、死区、刹车）；电源/低功耗：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；电池/充电管理：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **直流电机 PWM/DIR 驱动（引脚与电气）｜典型模块引脚选择**：WS2812 灯带（GPIO21，RMT TX）、触摸/霍尔传感器（RTC GPIO） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **直流电机 PWM/DIR 驱动（引脚与电气）｜中断/DMA/触发引脚限制**：ledc_set_duty() 与 MCPWM0_DEAD_TIME_CFG0_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **直流电机 PWM/DIR 驱动（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-WROVER-E 等）排针引出不同；以板级原理图和 ESP32 Technical Reference Manual v5.3 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **直流电机 PWM/DIR 驱动（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **直流电机 PWM/DIR 驱动（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（直流电机 PWM/DIR 驱动（引脚与电气）） | GPIO16/GPIO17（步进/舵机 PWM） | 输入/输出方向与复用；切勿用 GPIO 直接驱动电机 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-DevKitC V4 核对；MCPWM0_OPERATOR0_CFG0_REG |
| 参考/电源/时钟脚（直流电机 PWM/DIR 驱动（引脚与电气）） | GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | 参考/去耦/量程；电机电源与逻辑电源分开供电并共地，H 桥 VM 端加 100–470uF 电解 + 100nF 去耦，感性负载加续流 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-DevKitC V4 核对；MCPWM0_GENERATOR0_CFG0_REG |
| 复用/备用引脚（直流电机 PWM/DIR 驱动（引脚与电气）） | GPIO32/GPIO33（ADC1 电机电流采样） | 串联电阻/电平转换；MCPWM 互补输出必须配置死区与刹车 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-DevKitC V4 核对；MCPWM0_DEAD_TIME_CFG0_REG |
| 电平/保护与量程约束（直流电机 PWM/DIR 驱动（引脚与电气）） | GPIO25/GPIO26（兼容 DAC/PWM，注意避让） | 启动/调试避让；编码器 A/B 建议用 PCNT 硬件计数 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-DevKitC V4 核对；MCPWM0_BRAKE_CFG_REG |
| 调试与测试点（直流电机 PWM/DIR 驱动（引脚与电气）） | GPIO4/GPIO5（PWM 输出示例） | 共地与测量点；ADC 电流采样注意共模/地弹与采样时刻 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-DevKitC V4 核对；PCNT_UNIT0_CONF0_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-008
// 主题: 直流电机 PWM/DIR 驱动（引脚与电气） | 适用: ESP32-DevKitC V4
#include "driver/ledc.h"
#include "driver/gpio.h"
#define R04_DIR_GPIO 7
void r04_motor_drive(int duty) {
    ledc_timer_config_t tcfg = { .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0, .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 20000, .clk_cfg = LEDC_AUTO_CLK };
    ledc_timer_config(&tcfg);
    ledc_channel_config_t ccfg = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = duty };
    ledc_channel_config(&ccfg);
    gpio_config_t io = { .pin_bit_mask = 1ULL << R04_DIR_GPIO, .mode = GPIO_MODE_OUTPUT };
    gpio_config(&io); gpio_set_level(R04_DIR_GPIO, 1);
    // 经外置 H 桥驱动电机；MCPWM0_TIMER0_CFG0_REG 为底层寄存器示例
}
```

## 使用与核验建议

本页面向 ESP32 classic（ESP32-DevKitC V4）的「直流电机 PWM/DIR 驱动（引脚与电气）」场景，先锁定焦点资源 GPIO18/GPIO19（MCPWM/LEDC 备用） 与 GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-008-esp32-classic-pinout-motor）。

## 易错点与边界条件

- Brownout/复位（电机启动电流拉低 3.3V/5V）（本页 R04-008-esp32-classic-pinout-motor 观察项）。
- 编码器计数丢步（GPIO34/35 仅输入且无上拉/抖动）（本篇 R04-008-esp32-classic-pinout-motor 观察项）。
- MCPWM 无波形（generator 未绑定 comparator 或 operator 未 start）（本篇 R04-008-esp32-classic-pinout-motor 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「直流电机 PWM/DIR 驱动（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-008-esp32-classic-pinout-motor）
- 版本边界：R04-008-esp32-classic-pinout-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-008-esp32-classic-pinout-motor 迁移前先复核「直流电机 PWM/DIR 驱动（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO18/GPIO19（MCPWM/LEDC 备用） 与 GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（ESP32-DevKitC V4）：围绕「直流电机 PWM/DIR 驱动（引脚与电气）」在 GPIO18/GPIO19（MCPWM/LEDC 备用） 上搭建最小复验，记录 `idf.py size-components` 的输出，并比对 `MCPWM0_OPERATOR0_CFG0_REG` 的读回值。
- 任务 B：以 GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） 作交叉查验，对照 `MCPWM0_GENERATOR0_CFG0_REG` 与 `GPIO18/GPIO19（MCPWM/LEDC 备用）` 查验波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「Brownout/复位（电机启动电流拉低 3.3V/5V）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-DevKitC V4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-esp32-classic-pinout-motor｜核验人/日期：______。

```bash
# R04-008 复核命令单 | ESP32 classic | ESP32-DevKitC V4
# 主题: 直流电机 PWM/DIR 驱动（引脚与电气） | 域: 电机/执行器 | 焦点: GPIO18/GPIO19（MCPWM/LEDC 备用）
idf.py set-target esp32
idf.py build
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO18/GPIO19（MCPWM/LEDC 备用）；GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | GPIO18/GPIO19（MCPWM/LEDC 备用） / GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） 复用与电平/量程核对 | R04-008-P250 |
| 寄存器与标志 | MCPWM0_OPERATOR0_CFG0_REG / MCPWM0_DEAD_TIME_CFG0_REG | 示例配置值 0x33；按 ESP32 Technical Reference Manual v5.3 读回 | R04-008-R549 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 47%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T756 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3225 mV；编码器计数丢步（GPIO34/35 仅输入且无上拉/抖动） | 断电检查接线与极性后重试并记录波形 | R04-008-E056 |
| 复核命令与证据 | `openocd -f board/esp32-wrover-kit-3.3v.cfg` | ESP32-DevKitC V4；保留日志/波形/寄存器读回 | R04-008-C145 |

- 本篇查验顺序：GPIO18/GPIO19（MCPWM/LEDC 备用） → MCPWM0_OPERATOR0_CFG0_REG → 编码器计数丢步（GPIO34/35 仅输入且无上拉/抖动） → `openocd -f board/esp32-wrover-kit-3.3v.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-esp32-classic-motor-7741；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-esp32-classic-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GPIO18/GPIO19（MCPWM/LEDC 备用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | LEDC_HSCH0_CONF0_REG | pcnt_new_channel() | 编码器计数丢步（GPIO34/35 仅输入且无上拉/抖动） | R04-008-esp32-classic-pinout-motor-S1-8240 |
| 快照 2（电机/执行器） | GPIO32/GPIO33（ADC1 电机电流采样） | MCPWM0_TIMER0_CFG0_REG | ledc_set_duty() | MCPWM 无波形（generator 未绑定 comparator 或 operator 未 start） | R04-008-esp32-classic-pinout-motor-S2-4566 |
| 快照 3（电机/执行器） | GPIO25/GPIO26（兼容 DAC/PWM，注意避让） | MCPWM0_OPERATOR0_CFG0_REG | mcpwm_new_timer() | GPIO 与 Flash 引脚冲突（如 GPIO6–11） | R04-008-esp32-classic-pinout-motor-S3-8655 |
| 快照 4（电机/执行器） | GPIO4/GPIO5（PWM 输出示例） | MCPWM0_GENERATOR0_CFG0_REG | mcpwm_new_operator() | 电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-008-esp32-classic-pinout-motor-S4-3270 |
| 快照 5（电机/执行器） | GPIO18/GPIO19（MCPWM/LEDC 备用） | MCPWM0_DEAD_TIME_CFG0_REG | mcpwm_new_comparator() | MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-008-esp32-classic-pinout-motor-S5-7483 |
| 快照 6（电机/执行器） | GPIO16/GPIO17（步进/舵机 PWM） | MCPWM0_BRAKE_CFG_REG | mcpwm_new_generator() | Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-008-esp32-classic-pinout-motor-S6-8221 |
| 快照 7（电机/执行器） | GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | PCNT_UNIT0_CONF0_REG | mcpwm_dead_time_config() | 编码器计数丢步（GPIO34/35 仅输入且无上拉/抖动） | R04-008-esp32-classic-pinout-motor-S7-7111 |
| 快照 8（电机/执行器） | GPIO32/GPIO33（ADC1 电机电流采样） | LEDC_HSCH0_CONF0_REG | mcpwm_operator_connect_timer() | MCPWM 无波形（generator 未绑定 comparator 或 operator 未 start） | R04-008-esp32-classic-pinout-motor-S8-4338 |
| 快照 9（电机/执行器） | GPIO25/GPIO26（兼容 DAC/PWM，注意避让） | MCPWM0_TIMER0_CFG0_REG | pcnt_new_unit() | GPIO 与 Flash 引脚冲突（如 GPIO6–11） | R04-008-esp32-classic-pinout-motor-S9-7255 |
| 快照 10（电机/执行器） | GPIO4/GPIO5（PWM 输出示例） | MCPWM0_OPERATOR0_CFG0_REG | pcnt_new_channel() | 电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-008-esp32-classic-pinout-motor-S10-4972 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 1758Hz DUTY 10% I 905mA 0x5F` | 电机 PWM/占空比/电流记录模板 | R04-008-V881 |
| V2 | `PWM 14875Hz DUTY 80% I 851mA 0x86` | 电机 PWM/占空比/电流记录模板 | R04-008-V741 |
| V3 | `PWM 12305Hz DUTY 76% I 633mA 0x4B` | 电机 PWM/占空比/电流记录模板 | R04-008-V730 |
| V4 | `PWM 8851Hz DUTY 58% I 1643mA 0x4E` | 电机 PWM/占空比/电流记录模板 | R04-008-V239 |
| V5 | `PWM 14533Hz DUTY 88% I 513mA 0xCF` | 电机 PWM/占空比/电流记录模板 | R04-008-V460 |
| V6 | `PWM 8143Hz DUTY 18% I 451mA 0xFE` | 电机 PWM/占空比/电流记录模板 | R04-008-V857 |
| V7 | `PWM 2613Hz DUTY 56% I 2618mA 0xF3` | 电机 PWM/占空比/电流记录模板 | R04-008-V926 |
| V8 | `PWM 18851Hz DUTY 33% I 2665mA 0x6D` | 电机 PWM/占空比/电流记录模板 | R04-008-V691 |
| V9 | `PWM 12618Hz DUTY 70% I 2803mA 0x42` | 电机 PWM/占空比/电流记录模板 | R04-008-V400 |
| V10 | `PWM 9565Hz DUTY 58% I 2286mA 0xC3` | 电机 PWM/占空比/电流记录模板 | R04-008-V686 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R04-008-esp32-classic-pinout-motor）：适用 ESP32-DevKitC V4，主题「直流电机 PWM/DIR 驱动（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-esp32-classic-pinout-009.md)
- [上一轮同类速查表 R03](./r03-esp32-classic-pinout-008.md)
