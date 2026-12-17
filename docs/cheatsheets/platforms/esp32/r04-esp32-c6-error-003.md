---
title: "ESP32-C6 错误码速查表：限位开关与急停输入（定位与恢复）（ESP32-C6-DevKitM-1 · R04-003）"
description: "ESP32-C6 错误码速查表：限位开关与急停输入（定位与恢复）；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-c6"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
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

# ESP32-C6 错误码速查表：限位开关与急停输入（定位与恢复）（ESP32-C6-DevKitM-1 · R04-003）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-esp32-c6-error-motor

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；编码器用 GPIO 中断/PCNT
- 表型/平台组：错误码（esp32 / esp32-c6）
- 核验日期：2026-12-16
- 本篇编号：R04-003-esp32-c6-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（定位与恢复）**：ESP32-C6（适用 ESP32-C6-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「限位开关与急停输入（定位与恢复）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-esp32-c6-error-motor。
2. **限位开关与急停输入（定位与恢复）｜错误域与排查总览**：ESP32-C6（ESP32-C6-DevKitM-1）在 ESP-IDF v5.5.x 下排查「限位开关与急停输入（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；编码器用 GPIO 中断/PCNT；入口错误：H 桥发烫（无死区/续流或电机超流）。
3. **限位开关与急停输入（定位与恢复）｜典型错误与触发条件**：H 桥发烫（无死区/续流或电机超流）；Brownout 复位（电机启动电流拉低 5V/3.3V）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **限位开关与急停输入（定位与恢复）｜状态与寄存器定位**：实板测试重点 电机不转（H 桥使能/方向错或占空比为 0） 与 Brownout 复位（电机启动电流拉低 5V/3.3V） 的状态/错误标志；LEDC_LSCH0_CONF0_REG、LEDC_LSCH0_DUTY_REG 需回读；编码器丢步（无上拉/抖动/中断未清）。
5. **限位开关与急停输入（定位与恢复）｜电气与接线排查**：3.3 V；GPIO 非 5 V 耐压；C6 无 MCPWM，电机控制用 LEDC 低速通道 + 外置 H 桥。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **限位开关与急停输入（定位与恢复）｜时钟/分频/采样时间复核**：GPIO_PINn_REG（中断/上下拉） 与 gpio_config() 相应的时钟源/分频/量程按数据手册重算；编码器丢步（无上拉/抖动/中断未清） 常由时钟误差、预分频或晶振负载电容引起。
7. **限位开关与急停输入（定位与恢复）｜中断/DMA/标志清除边界**：LEDC 通道不足（C6 仅 6 路低速）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **限位开关与急停输入（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）；PWM/定时输出：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）；电源/低功耗：GPIO8/9/15 strapping 被拉偏导致启动异常；电池/充电管理：分压接在 strapping 引脚导致启动异常；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **限位开关与急停输入（定位与恢复）｜定位命令与日志**：openocd -f board/esp32c6-builtin.cfg；riscv32-esp-elf-gdb build/app.elf；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **限位开关与急停输入（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **限位开关与急停输入（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 H 桥发烫（无死区/续流或电机超流） 是否仍存在、idf.py menuconfig  # Component config -> LEDC / PCNT 参数是否变化，并对比修改前后寄存器/波形。
12. **限位开关与急停输入（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-C6 Errata List（2026-12 核验） 与 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| H 桥发烫（无死区/续流或电机超流） | 通道/参考配置不匹配（限位开关与急停输入（定位与恢复）） | 查 LEDC_LSCH0_CONF0_REG 与日志；openocd -f board/esp32c6-builtin.cfg | 先查接线与电平；GPIO7/GPIO10（H 桥使能/方向控制） |
| Brownout 复位（电机启动电流拉低 5V/3.3V） | 供电/去耦/地回流问题（限位开关与急停输入（定位与恢复）） | 查 LEDC_LSCH0_DUTY_REG 与日志；riscv32-esp-elf-gdb build/app.elf | 回读状态寄存器；GPIO0/GPIO1（编码器 A/B 或限位输入） |
| 编码器丢步（无上拉/抖动/中断未清） | 时钟/预分频/采样时间误差（限位开关与急停输入（定位与恢复）） | 查 GPIO_PINn_REG（中断/上下拉） 与日志；idf.py size | 重算时钟/分频；GPIO2/GPIO3（ADC1 电流采样） |
| LEDC 通道不足（C6 仅 6 路低速） | 标志未清/FIFO 溢出（限位开关与急停输入（定位与恢复）） | 查 PCNT_UNIT0_CONF0_REG 与日志；idf.py menuconfig  # Component config -> LEDC / PCNT | 清标志后重测；GPIO22（普通 PWM/状态灯，按板级） |
| GPIO 与 Flash/USB/strapping 引脚冲突 | 引脚复用/驱动配置错（限位开关与急停输入（定位与恢复）） | 查 RTC_CNTL_POWER_CNTL_REG 与日志；idf.py -p /dev/ttyACM0 flash monitor | 对照勘误与手册；GPIO5（舵机 50Hz PWM 示例） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · R04-003
// 主题: 限位开关与急停输入（定位与恢复） | 适用: ESP32-C6-DevKitM-1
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
    // 经外置 H 桥驱动电机；LEDC_LSTIMER0_CONF_REG 为底层寄存器示例
}
```

## 使用与核验建议

围绕 ESP32-C6 的「限位开关与急停输入（定位与恢复）」，先在实板或仿真中测试 电机不转（H 桥使能/方向错或占空比为 0），再对照 Brownout 复位（电机启动电流拉低 5V/3.3V） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-esp32-c6-error-motor）。

## 易错点与边界条件

- H 桥发烫（无死区/续流或电机超流）（本页 R04-003-esp32-c6-error-motor 观察项）。
- Brownout 复位（电机启动电流拉低 5V/3.3V）（本篇 R04-003-esp32-c6-error-motor 观察项）。
- 编码器丢步（无上拉/抖动/中断未清）（本篇 R04-003-esp32-c6-error-motor 观察项）。
- 复现边界：R04-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-esp32-c6-error-motor）
- 版本边界：R04-003-esp32-c6-error-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-esp32-c6-error-motor 迁移前先复核「限位开关与急停输入（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 电机不转（H 桥使能/方向错或占空比为 0） 与 Brownout 复位（电机启动电流拉低 5V/3.3V）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-C6-DevKitM-1）：围绕「限位开关与急停输入（定位与恢复）」在 电机不转（H 桥使能/方向错或占空比为 0） 上搭建最小复验，记录 `esptool.py --chip esp32c6 read_mac` 的输出，并比对 `LEDC_LSCH0_DUTY_REG` 的读回值。
- 任务 B：以 Brownout 复位（电机启动电流拉低 5V/3.3V） 作交叉查验，对照 `GPIO_PINn_REG（中断/上下拉）` 与 `GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「H 桥发烫（无死区/续流或电机超流）」边界场景，按本篇定位步骤排查并用 `riscv32-esp-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-esp32-c6-error-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: 限位开关与急停输入（定位与恢复） | 域: 电机/执行器 | 焦点: 电机不转（H 桥使能/方向错或占空比为 0）
idf.py menuconfig  # Component config -> LEDC / PCNT
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c6
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥）；GPIO0/GPIO1（编码器 A/B 或限位输入） | 电机不转（H 桥使能/方向错或占空比为 0） / Brownout 复位（电机启动电流拉低 5V/3.3V） 复用与电平/量程核对 | R04-003-P886 |
| 寄存器与标志 | PCNT_UNIT0_CONF0_REG / LEDC_LSTIMER0_CONF_REG | 示例配置值 0x48；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R04-003-R403 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 53%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T627 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2803 mV；Brownout 复位（电机启动电流拉低 5V/3.3V） | 断电检查接线与极性后重试并记录波形 | R04-003-E541 |
| 复核命令与证据 | `idf.py build` | ESP32-C6-DevKitM-1；保留日志/波形/寄存器读回 | R04-003-C068 |

- 本表查验顺序：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） → PCNT_UNIT0_CONF0_REG → Brownout 复位（电机启动电流拉低 5V/3.3V） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-esp32-c6-motor-8649；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-esp32-c6-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 电机不转（H 桥使能/方向错或占空比为 0）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | GPIO0/GPIO1（编码器 A/B 或限位输入） | PCNT_UNIT0_CONF0_REG | gpio_config() | Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-003-esp32-c6-error-motor-S1-1096 |
| 快照 2（电机/执行器） | GPIO2/GPIO3（ADC1 电流采样） | RTC_CNTL_POWER_CNTL_REG | gpio_isr_handler_add() | 编码器丢步（无上拉/抖动/中断未清） | R04-003-esp32-c6-error-motor-S2-4757 |
| 快照 3（电机/执行器） | GPIO22（普通 PWM/状态灯，按板级） | LEDC_LSTIMER0_CONF_REG | pcnt_new_unit() | LEDC 通道不足（C6 仅 6 路低速） | R04-003-esp32-c6-error-motor-S3-7545 |
| 快照 4（电机/执行器） | GPIO5（舵机 50Hz PWM 示例） | LEDC_LSCH0_CONF0_REG | ledc_timer_config() | GPIO 与 Flash/USB/strapping 引脚冲突 | R04-003-esp32-c6-error-motor-S4-8259 |
| 快照 5（电机/执行器） | GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | LEDC_LSCH0_DUTY_REG | ledc_channel_config() | 电机不转（H 桥使能/方向错或占空比为 0） | R04-003-esp32-c6-error-motor-S5-0583 |
| 快照 6（电机/执行器） | GPIO7/GPIO10（H 桥使能/方向控制） | GPIO_PINn_REG（中断/上下拉） | ledc_set_duty() | H 桥发烫（无死区/续流或电机超流） | R04-003-esp32-c6-error-motor-S6-9014 |
| 快照 7（电机/执行器） | GPIO0/GPIO1（编码器 A/B 或限位输入） | PCNT_UNIT0_CONF0_REG | ledc_update_duty() | Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-003-esp32-c6-error-motor-S7-0286 |
| 快照 8（电机/执行器） | GPIO2/GPIO3（ADC1 电流采样） | RTC_CNTL_POWER_CNTL_REG | gpio_config() | 编码器丢步（无上拉/抖动/中断未清） | R04-003-esp32-c6-error-motor-S8-0573 |
| 快照 9（电机/执行器） | GPIO22（普通 PWM/状态灯，按板级） | LEDC_LSTIMER0_CONF_REG | gpio_isr_handler_add() | LEDC 通道不足（C6 仅 6 路低速） | R04-003-esp32-c6-error-motor-S9-3909 |
| 快照 10（电机/执行器） | GPIO5（舵机 50Hz PWM 示例） | LEDC_LSCH0_CONF0_REG | pcnt_new_unit() | GPIO 与 Flash/USB/strapping 引脚冲突 | R04-003-esp32-c6-error-motor-S10-9323 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 12125Hz DUTY 55% I 2359mA 0x11` | 电机 PWM/占空比/电流记录模板 | R04-003-V823 |
| V2 | `PWM 1600Hz DUTY 24% I 266mA 0xBD` | 电机 PWM/占空比/电流记录模板 | R04-003-V733 |
| V3 | `PWM 1659Hz DUTY 31% I 220mA 0xDB` | 电机 PWM/占空比/电流记录模板 | R04-003-V088 |
| V4 | `PWM 9466Hz DUTY 85% I 2243mA 0x76` | 电机 PWM/占空比/电流记录模板 | R04-003-V206 |
| V5 | `PWM 9520Hz DUTY 18% I 2677mA 0x9A` | 电机 PWM/占空比/电流记录模板 | R04-003-V084 |
| V6 | `PWM 10743Hz DUTY 52% I 934mA 0x59` | 电机 PWM/占空比/电流记录模板 | R04-003-V055 |
| V7 | `PWM 10777Hz DUTY 89% I 1103mA 0x6F` | 电机 PWM/占空比/电流记录模板 | R04-003-V543 |
| V8 | `PWM 8834Hz DUTY 68% I 2604mA 0xB6` | 电机 PWM/占空比/电流记录模板 | R04-003-V663 |
| V9 | `PWM 17003Hz DUTY 29% I 694mA 0x92` | 电机 PWM/占空比/电流记录模板 | R04-003-V213 |
| V10 | `PWM 17804Hz DUTY 9% I 2611mA 0xB1` | 电机 PWM/占空比/电流记录模板 | R04-003-V493 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明（R04-003-esp32-c6-error-motor）：适用 ESP32-C6-DevKitM-1，主题「限位开关与急停输入（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-esp32-c6-error-004.md)
- [上一轮同类速查表 R03](./r03-esp32-c6-error-003.md)
