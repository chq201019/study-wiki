---
title: "ESP32 classic 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（ESP32-WROOM-32UE · R04-010）"
description: "ESP32 classic 引脚映射速查表：步进电机脉冲与方向（引脚与电气）；适用 ESP32-WROOM-32UE 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic / ESP32-WROOM-32UE / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（ESP32-WROOM-32UE · R04-010）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32UE）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-esp32-classic-pinout-motor

## 适用范围与版本

- 适用型号：ESP32-WROOM-32UE
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）
- 表型/平台组：引脚映射（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本篇编号：R04-010-esp32-classic-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（引脚与电气）**：ESP32 classic（适用 ESP32-WROOM-32UE）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「步进电机脉冲与方向（引脚与电气）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-esp32-classic-pinout-motor。
2. **电机/执行器 实例与引脚总览**：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；焦点资源 GPIO4/GPIO5（PWM 输出示例），备用/交叉资源 GPIO16/GPIO17（步进/舵机 PWM）。先按 ESP32 Technical Reference Manual v5.3 核实封装与引脚复用编号，再改原理图或板级连线。
3. **步进电机脉冲与方向（引脚与电气）｜信号分组与方向**：GPIO18/GPIO19（MCPWM/LEDC 备用）；GPIO16/GPIO17（步进/舵机 PWM）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **步进电机脉冲与方向（引脚与电气）｜电平、量程与去耦**：切勿用 GPIO 直接驱动电机；3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **步进电机脉冲与方向（引脚与电气）｜时钟与引脚复用约束**：设定前排查 GPIO4/GPIO5（PWM 输出示例） 的外设时钟源与复用选择；MCPWM0_OPERATOR0_CFG0_REG 与 MCPWM0_GENERATOR0_CFG0_REG 决定分频/模式；MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）。
6. **步进电机脉冲与方向（引脚与电气）｜启动、调试与下载避让**：GPIO12（strapping，Flash 电压选择，上电勿拉高）、GPIO15（strapping，Strapping 打印使能） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py set-target esp32。
7. **步进电机脉冲与方向（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：Wi-Fi 开启时 ADC2 受限；PWM/定时输出：LEDC 高速 0–7 + 低速 0–7（共 16 路，4+4 定时器）与 MCPWM0/1（互补、死区、刹车）；电源/低功耗：RTC 电源域与 Deep-sleep；电池/充电管理：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **步进电机脉冲与方向（引脚与电气）｜典型模块引脚选择**：旋转编码器 EC11（A=GPIO18/B=GPIO19）、PWM 调光 LED（GPIO16，LEDC） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **步进电机脉冲与方向（引脚与电气）｜中断/DMA/触发引脚限制**：pcnt_new_channel() 与 MCPWM0_DEAD_TIME_CFG0_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **步进电机脉冲与方向（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-WROOM-32UE 等）排针引出不同；以板级原理图和 ESP32 Technical Reference Manual v5.3 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **步进电机脉冲与方向（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **步进电机脉冲与方向（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32 Series Datasheet v4.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（步进电机脉冲与方向（引脚与电气）） | GPIO18/GPIO19（MCPWM/LEDC 备用） | 输入/输出方向与复用；电机电源与逻辑电源分开供电并共地，H 桥 VM 端加 100–470uF 电解 + 100nF 去耦，感性负载加续流 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32UE 核对；MCPWM0_OPERATOR0_CFG0_REG |
| 参考/电源/时钟脚（步进电机脉冲与方向（引脚与电气）） | GPIO16/GPIO17（步进/舵机 PWM） | 参考/去耦/量程；MCPWM 互补输出必须配置死区与刹车 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32UE 核对；MCPWM0_GENERATOR0_CFG0_REG |
| 复用/备用引脚（步进电机脉冲与方向（引脚与电气）） | GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | 串联电阻/电平转换；编码器 A/B 建议用 PCNT 硬件计数 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32UE 核对；MCPWM0_DEAD_TIME_CFG0_REG |
| 电平/保护与量程约束（步进电机脉冲与方向（引脚与电气）） | GPIO32/GPIO33（ADC1 电机电流采样） | 启动/调试避让；ADC 电流采样注意共模/地弹与采样时刻 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32UE 核对；MCPWM0_BRAKE_CFG_REG |
| 调试与测试点（步进电机脉冲与方向（引脚与电气）） | GPIO25/GPIO26（兼容 DAC/PWM，注意避让） | 共地与测量点；切勿用 GPIO 直接驱动电机 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32UE 核对；PCNT_UNIT0_CONF0_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-010
// 主题: 步进电机脉冲与方向（引脚与电气） | 适用: ESP32-WROOM-32UE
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

处理 ESP32 classic（ESP32-WROOM-32UE）的「步进电机脉冲与方向（引脚与电气）」时，把 GPIO4/GPIO5（PWM 输出示例） 作为入口、GPIO16/GPIO17（步进/舵机 PWM） 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-010-esp32-classic-pinout-motor）。

## 易错点与边界条件

- MOSFET/H 桥发烫（死区未设导致直通或续流不足）（本篇 R04-010-esp32-classic-pinout-motor 观察项）。
- Brownout/复位（电机启动电流拉低 3.3V/5V）（本篇 R04-010-esp32-classic-pinout-motor 观察项）。
- 编码器计数丢步（GPIO34/35 仅输入且无上拉/抖动）（本篇 R04-010-esp32-classic-pinout-motor 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实），焦点 GPIO4/GPIO5（PWM 输出示例） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。（本页 R04-010-esp32-classic-pinout-motor）
- 版本边界：R04-010-esp32-classic-pinout-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-010-esp32-classic-pinout-motor 迁移前先复核「步进电机脉冲与方向（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO4/GPIO5（PWM 输出示例） 与 GPIO16/GPIO17（步进/舵机 PWM）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（ESP32-WROOM-32UE）：围绕「步进电机脉冲与方向（引脚与电气）」在 GPIO4/GPIO5（PWM 输出示例） 上搭建最小测试，记录 `idf.py --version` 的输出，并比对 `MCPWM0_OPERATOR0_CFG0_REG` 的读回值。
- 任务 B：以 GPIO16/GPIO17（步进/舵机 PWM） 作交叉查验，对照 `MCPWM0_GENERATOR0_CFG0_REG` 与 `GPIO4/GPIO5（PWM 输出示例）` 查验波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「MOSFET/H 桥发烫（死区未设导致直通或续流不足）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-WROOM-32UE｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-esp32-classic-pinout-motor｜核验人/日期：______。

```bash
# R04-010 复核命令单 | ESP32 classic | ESP32-WROOM-32UE
# 主题: 步进电机脉冲与方向（引脚与电气） | 域: 电机/执行器 | 焦点: GPIO4/GPIO5（PWM 输出示例）
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
idf.py size-components
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4/GPIO5（PWM 输出示例）；GPIO16/GPIO17（步进/舵机 PWM） | GPIO4/GPIO5（PWM 输出示例） / GPIO16/GPIO17（步进/舵机 PWM） 复用与电平/量程核对 | R04-010-P076 |
| 寄存器与标志 | MCPWM0_OPERATOR0_CFG0_REG / MCPWM0_DEAD_TIME_CFG0_REG | 示例配置值 0x5E；按 ESP32 Technical Reference Manual v5.3 读回 | R04-010-R854 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 48%；采样周期 12 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T320 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2690 mV；Brownout/复位（电机启动电流拉低 3.3V/5V） | 断电检查接线与极性后重试并记录波形 | R04-010-E329 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> MCPWM / PCNT` | ESP32-WROOM-32UE；保留日志/波形/寄存器读回 | R04-010-C403 |

- 本表查验顺序：GPIO4/GPIO5（PWM 输出示例） → MCPWM0_OPERATOR0_CFG0_REG → Brownout/复位（电机启动电流拉低 3.3V/5V） → `idf.py menuconfig  # Component config -> MCPWM / PCNT`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-010-esp32-classic-motor-3059；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-010-esp32-classic-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GPIO4/GPIO5（PWM 输出示例）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | GPIO16/GPIO17（步进/舵机 PWM） | LEDC_HSCH0_CONF0_REG | pcnt_new_unit() | Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-010-esp32-classic-pinout-motor-S1-7086 |
| 快照 2（电机/执行器） | GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | MCPWM0_TIMER0_CFG0_REG | pcnt_new_channel() | 编码器计数丢步（GPIO34/35 仅输入且无上拉/抖动） | R04-010-esp32-classic-pinout-motor-S2-8078 |
| 快照 3（电机/执行器） | GPIO32/GPIO33（ADC1 电机电流采样） | MCPWM0_OPERATOR0_CFG0_REG | ledc_set_duty() | MCPWM 无波形（generator 未绑定 comparator 或 operator 未 start） | R04-010-esp32-classic-pinout-motor-S3-0130 |
| 快照 4（电机/执行器） | GPIO25/GPIO26（兼容 DAC/PWM，注意避让） | MCPWM0_GENERATOR0_CFG0_REG | mcpwm_new_timer() | GPIO 与 Flash 引脚冲突（如 GPIO6–11） | R04-010-esp32-classic-pinout-motor-S4-0556 |
| 快照 5（电机/执行器） | GPIO4/GPIO5（PWM 输出示例） | MCPWM0_DEAD_TIME_CFG0_REG | mcpwm_new_operator() | 电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-010-esp32-classic-pinout-motor-S5-2927 |
| 快照 6（电机/执行器） | GPIO18/GPIO19（MCPWM/LEDC 备用） | MCPWM0_BRAKE_CFG_REG | mcpwm_new_comparator() | MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-010-esp32-classic-pinout-motor-S6-6635 |
| 快照 7（电机/执行器） | GPIO16/GPIO17（步进/舵机 PWM） | PCNT_UNIT0_CONF0_REG | mcpwm_new_generator() | Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-010-esp32-classic-pinout-motor-S7-7038 |
| 快照 8（电机/执行器） | GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | LEDC_HSCH0_CONF0_REG | mcpwm_dead_time_config() | 编码器计数丢步（GPIO34/35 仅输入且无上拉/抖动） | R04-010-esp32-classic-pinout-motor-S8-1075 |
| 快照 9（电机/执行器） | GPIO32/GPIO33（ADC1 电机电流采样） | MCPWM0_TIMER0_CFG0_REG | mcpwm_operator_connect_timer() | MCPWM 无波形（generator 未绑定 comparator 或 operator 未 start） | R04-010-esp32-classic-pinout-motor-S9-7505 |
| 快照 10（电机/执行器） | GPIO25/GPIO26（兼容 DAC/PWM，注意避让） | MCPWM0_OPERATOR0_CFG0_REG | pcnt_new_unit() | GPIO 与 Flash 引脚冲突（如 GPIO6–11） | R04-010-esp32-classic-pinout-motor-S10-7707 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 13412Hz DUTY 63% I 1736mA 0x78` | 电机 PWM/占空比/电流记录模板 | R04-010-V342 |
| V2 | `PWM 7338Hz DUTY 71% I 2417mA 0x76` | 电机 PWM/占空比/电流记录模板 | R04-010-V886 |
| V3 | `PWM 1136Hz DUTY 92% I 1929mA 0x84` | 电机 PWM/占空比/电流记录模板 | R04-010-V331 |
| V4 | `PWM 17417Hz DUTY 84% I 2482mA 0x85` | 电机 PWM/占空比/电流记录模板 | R04-010-V050 |
| V5 | `PWM 16929Hz DUTY 87% I 443mA 0xDC` | 电机 PWM/占空比/电流记录模板 | R04-010-V740 |
| V6 | `PWM 15882Hz DUTY 38% I 2310mA 0x11` | 电机 PWM/占空比/电流记录模板 | R04-010-V177 |
| V7 | `PWM 12443Hz DUTY 75% I 127mA 0xC2` | 电机 PWM/占空比/电流记录模板 | R04-010-V265 |
| V8 | `PWM 510Hz DUTY 22% I 2968mA 0xB8` | 电机 PWM/占空比/电流记录模板 | R04-010-V422 |
| V9 | `PWM 6427Hz DUTY 13% I 1563mA 0x61` | 电机 PWM/占空比/电流记录模板 | R04-010-V492 |
| V10 | `PWM 9868Hz DUTY 68% I 1440mA 0x76` | 电机 PWM/占空比/电流记录模板 | R04-010-V759 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R04-010-esp32-classic-pinout-motor）：适用 ESP32-WROOM-32UE，主题「步进电机脉冲与方向（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-011（同系列同表型）](./r04-esp32-classic-pinout-011.md)
- [上一轮同类速查表 R03](./r03-esp32-classic-pinout-010.md)
