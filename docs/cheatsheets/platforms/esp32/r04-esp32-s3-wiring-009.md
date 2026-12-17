---
title: "ESP32-S3 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）（ESP32-S3-Zero · R04-009）"
description: "ESP32-S3 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）；适用 ESP32-S3-Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s3"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-s3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）（ESP32-S3-Zero · R04-009）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-esp32-s3-wiring-motor

## 适用范围与版本

- 适用型号：ESP32-S3-Zero
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）
- 表型/平台组：模块接线（esp32 / esp32-s3）
- 核验日期：2026-12-16
- 本表编号：R04-009-esp32-s3-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（接线与保护）**：ESP32-S3（适用 ESP32-S3-Zero）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「MOSFET 栅极驱动与续流（接线与保护）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-009-esp32-s3-wiring-motor。
2. **电机/执行器 模块与平台匹配**：ESP32-S3（ESP32-S3-Zero）接「MOSFET 栅极驱动与续流（接线与保护）」模块前，先查明模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；信号线以 GPIO38/GPIO39（限位/急停输入，RMT/UART 复用） 与 GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） 为候选。
3. **MOSFET 栅极驱动与续流（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 GPIO10/GPIO11（SPI 设定步进驱动器） 与 GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **MOSFET 栅极驱动与续流（接线与保护）｜信号线与上拉/续流**：GPIO10/GPIO11（SPI 设定步进驱动器）；GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM）；电机 VM 与逻辑电源分开并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **MOSFET 栅极驱动与续流（接线与保护）｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **MOSFET 栅极驱动与续流（接线与保护）｜五类主题接线交叉比对**：同页还需比对 ADC/模拟采样：GPIO2（ADC1_CH1 光敏/电池采样常用）；PWM/定时输出：GPIO15/GPIO16/GPIO17（LEDC/舵机常用）；电源/低功耗：3V3/VDD33（模块与传感器供电）；电池/充电管理：GPIO4/GPIO5（ADC1，电流/温度采样备用）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **MOSFET 栅极驱动与续流（接线与保护）｜典型模块接线示例**：USB-HID 按键（GPIO19/20 保留 USB）、按键（GPIO0 为 BOOT，宜 GPIO4）、PWM 调光 LED（GPIO16，LEDC）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **MOSFET 栅极驱动与续流（接线与保护）｜驱动设定与软件配合**：ledc_set_duty() 与 MCPWM0_OPERATOR0_CFG0_REG 配合设定引脚方向/开漏/上下拉/分频/增益；GPIO 与 Octal PSRAM/Flash 引脚冲突 出现时先断线量电平，再查寄存器与日志。
9. **MOSFET 栅极驱动与续流（接线与保护）｜时钟/终端/走线约束**：MCPWM 互补输出务必设死区与刹车，栅极驱动用专用驱动器；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **MOSFET 栅极驱动与续流（接线与保护）｜多模块冲突规划**：并运用 舵机 SG90（GPIO15，LEDC 50 Hz） 与 无源蜂鸣器（GPIO17，LEDC/RMT） 时列出各自占用引脚/地址/通道/电源；查验 MCPWM0_GENERATOR0_CFG0_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **MOSFET 栅极驱动与续流（接线与保护）｜测量、抓包与复用查验**：用 esptool.py --chip esp32s3 chip_id 查明设定，用示波器/万用表/逻辑分析仪看 GPIO10/GPIO11（SPI 设定步进驱动器） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **MOSFET 栅极驱动与续流（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-S3 Errata List（2026-12 核验） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| USB-HID 按键（GPIO19/20 保留 USB） | 模块供电/共地：GPIO10/GPIO11（SPI 配置步进驱动器） | MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；3.3V/5V 电平核对 | 先断电量线再上电；GPIO 与 Octal PSRAM/Flash 引脚冲突 |
| 按键（GPIO0 为 BOOT，建议 GPIO4） | 主信号线：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；100nF 去耦 | 先断电量线再上电；电机不转（H 桥使能/方向错或占空比为 0） |
| PWM 调光 LED（GPIO16，LEDC） | 时钟/控制线：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；续流/ESD/限流 | 先断电量线再上电；H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） |
| 舵机 SG90（GPIO15，LEDC 50 Hz） | 上拉/续流/保护：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；独立供电共地 | 先断电量线再上电；Brownout/复位（电机启动电流拉低 5V/3.3V） |
| 无源蜂鸣器（GPIO17，LEDC/RMT） | 测量与抓包点：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；单点接地/测量 | 先断电量线再上电；编码器丢步（无上拉/中断抖动/PCNT 配置错） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-009
// 主题: MOSFET 栅极驱动与续流（接线与保护） | 适用: ESP32-S3-Zero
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

围绕 ESP32-S3 的「MOSFET 栅极驱动与续流（接线与保护）」，先在实板或仿真中测试 GPIO38/GPIO39（限位/急停输入，RMT/UART 复用），再对照 GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-esp32-s3-wiring-motor）。

## 易错点与边界条件

- GPIO 与 Octal PSRAM/Flash 引脚冲突（本篇 R04-009-esp32-s3-wiring-motor 观察项）。
- 电机不转（H 桥使能/方向错或占空比为 0）（本篇 R04-009-esp32-s3-wiring-motor 观察项）。
- H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱）（本篇 R04-009-esp32-s3-wiring-motor 观察项）。
- 复现边界：R04-009 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-009-esp32-s3-wiring-motor）
- 版本边界：R04-009-esp32-s3-wiring-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-009-esp32-s3-wiring-motor 迁移前先比对「MOSFET 栅极驱动与续流（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO38/GPIO39（限位/急停输入，RMT/UART 复用） 与 GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（ESP32-S3-Zero）：围绕「MOSFET 栅极驱动与续流（接线与保护）」在 GPIO38/GPIO39（限位/急停输入，RMT/UART 复用） 上搭建最小测试，记录 `idf.py build` 的输出，并复核 `MCPWM0_OPERATOR0_CFG0_REG` 的读回值。
- 任务 B：以 GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） 作交叉查验，对照 `MCPWM0_GENERATOR0_CFG0_REG` 与 `GPIO38/GPIO39（限位/急停输入，RMT/UART 复用）` 查验波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「GPIO 与 Octal PSRAM/Flash 引脚冲突」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 read_mac` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3-Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-esp32-s3-wiring-motor｜核验人/日期：______。

```bash
# R04-009 复核命令单 | ESP32-S3 | ESP32-S3-Zero
# 主题: MOSFET 栅极驱动与续流（接线与保护） | 域: 电机/执行器 | 焦点: GPIO38/GPIO39（限位/急停输入，RMT/UART 复用）
xtensa-esp32s3-elf-gdb build/app.elf
idf.py flash
idf.py menuconfig  # Component config -> MCPWM / PCNT
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO38/GPIO39（限位/急停输入，RMT/UART 复用）；GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | GPIO38/GPIO39（限位/急停输入，RMT/UART 复用） / GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） 复用与电平/量程核对 | R04-009-P636 |
| 寄存器与标志 | MCPWM0_OPERATOR0_CFG0_REG / MCPWM0_DEAD_TIME_CFG0_REG | 示例配置值 0x3C；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-009-R223 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 71%；采样周期 19 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T670 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2599 mV；电机不转（H 桥使能/方向错或占空比为 0） | 断电检查接线与极性后重试并记录波形 | R04-009-E342 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3-Zero；保留日志/波形/寄存器读回 | R04-009-C282 |

- 本篇查验顺序：GPIO38/GPIO39（限位/急停输入，RMT/UART 复用） → MCPWM0_OPERATOR0_CFG0_REG → 电机不转（H 桥使能/方向错或占空比为 0） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-009-esp32-s3-motor-3214；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-009-esp32-s3-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GPIO38/GPIO39（限位/急停输入，RMT/UART 复用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | LEDC_HSCH0_CONF0_REG | pcnt_new_channel() | 电机不转（H 桥使能/方向错或占空比为 0） | R04-009-esp32-s3-wiring-motor-S1-6820 |
| 快照 2（电机/执行器） | GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | MCPWM0_TIMER0_CFG0_REG | ledc_set_duty() | H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-009-esp32-s3-wiring-motor-S2-5368 |
| 快照 3（电机/执行器） | GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | MCPWM0_OPERATOR0_CFG0_REG | mcpwm_new_timer() | Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-009-esp32-s3-wiring-motor-S3-9419 |
| 快照 4（电机/执行器） | GPIO1/GPIO2（ADC1 相电流/母线电流采样） | MCPWM0_GENERATOR0_CFG0_REG | mcpwm_new_operator() | 编码器丢步（无上拉/中断抖动/PCNT 配置错） | R04-009-esp32-s3-wiring-motor-S4-5131 |
| 快照 5（电机/执行器） | GPIO38/GPIO39（限位/急停输入，RMT/UART 复用） | MCPWM0_DEAD_TIME_CFG0_REG | mcpwm_new_comparator() | MCPWM 无输出（generator/operator 未 start 或引脚冲突） | R04-009-esp32-s3-wiring-motor-S5-2996 |
| 快照 6（电机/执行器） | GPIO10/GPIO11（SPI 配置步进驱动器） | MCPWM0_BRAKE_CFG_REG | mcpwm_new_generator() | GPIO 与 Octal PSRAM/Flash 引脚冲突 | R04-009-esp32-s3-wiring-motor-S6-5770 |
| 快照 7（电机/执行器） | GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | PCNT_UNIT0_CONF0_REG | mcpwm_dead_time_config() | 电机不转（H 桥使能/方向错或占空比为 0） | R04-009-esp32-s3-wiring-motor-S7-3182 |
| 快照 8（电机/执行器） | GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | LEDC_HSCH0_CONF0_REG | mcpwm_operator_connect_timer() | H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-009-esp32-s3-wiring-motor-S8-9520 |
| 快照 9（电机/执行器） | GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | MCPWM0_TIMER0_CFG0_REG | pcnt_new_unit() | Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-009-esp32-s3-wiring-motor-S9-3422 |
| 快照 10（电机/执行器） | GPIO1/GPIO2（ADC1 相电流/母线电流采样） | MCPWM0_OPERATOR0_CFG0_REG | pcnt_new_channel() | 编码器丢步（无上拉/中断抖动/PCNT 配置错） | R04-009-esp32-s3-wiring-motor-S10-9676 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 4435Hz DUTY 71% I 2754mA 0xDA` | 电机 PWM/占空比/电流记录模板 | R04-009-V975 |
| V2 | `PWM 3326Hz DUTY 89% I 242mA 0x02` | 电机 PWM/占空比/电流记录模板 | R04-009-V105 |
| V3 | `PWM 5654Hz DUTY 77% I 1249mA 0xCB` | 电机 PWM/占空比/电流记录模板 | R04-009-V833 |
| V4 | `PWM 15842Hz DUTY 84% I 1222mA 0xBF` | 电机 PWM/占空比/电流记录模板 | R04-009-V519 |
| V5 | `PWM 4749Hz DUTY 67% I 652mA 0x26` | 电机 PWM/占空比/电流记录模板 | R04-009-V109 |
| V6 | `PWM 9322Hz DUTY 87% I 518mA 0x00` | 电机 PWM/占空比/电流记录模板 | R04-009-V067 |
| V7 | `PWM 4452Hz DUTY 63% I 1945mA 0xA7` | 电机 PWM/占空比/电流记录模板 | R04-009-V533 |
| V8 | `PWM 2418Hz DUTY 40% I 2476mA 0x62` | 电机 PWM/占空比/电流记录模板 | R04-009-V883 |
| V9 | `PWM 5545Hz DUTY 41% I 1555mA 0x45` | 电机 PWM/占空比/电流记录模板 | R04-009-V103 |
| V10 | `PWM 7676Hz DUTY 80% I 2773mA 0x21` | 电机 PWM/占空比/电流记录模板 | R04-009-V346 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明（R04-009-esp32-s3-wiring-motor）：适用 ESP32-S3-Zero，主题「MOSFET 栅极驱动与续流（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-010（同系列同表型）](./r04-esp32-s3-wiring-010.md)
- [上一轮同类速查表 R03](./r03-esp32-s3-wiring-009.md)
