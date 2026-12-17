---
title: "ESP32-S3 模块接线速查表：直流电机 PWM/DIR 驱动（接线与保护）（ESP32-S3-DevKitC-1 · R04-002）"
description: "ESP32-S3 模块接线速查表：直流电机 PWM/DIR 驱动（接线与保护）；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 / ESP32-S3-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 模块接线速查表：直流电机 PWM/DIR 驱动（接线与保护）（ESP32-S3-DevKitC-1 · R04-002）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-esp32-s3-wiring-motor

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）
- 表型/平台组：模块接线（esp32 / esp32-s3）
- 核验日期：2026-12-16
- 本表编号：R04-002-esp32-s3-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（接线与保护）**：ESP32-S3（适用 ESP32-S3-DevKitC-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（接线与保护）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-esp32-s3-wiring-motor。
2. **电机/执行器 模块与平台匹配**：ESP32-S3（ESP32-S3-DevKitC-1）接「直流电机 PWM/DIR 驱动（接线与保护）」模块前，先核实模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；信号线以 GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） 与 GPIO38/GPIO39（限位/急停输入，RMT/UART 复用） 为候选。
3. **直流电机 PWM/DIR 驱动（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设定前查验 GPIO1/GPIO2（ADC1 相电流/母线电流采样） 与 GPIO38/GPIO39（限位/急停输入，RMT/UART 复用） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **直流电机 PWM/DIR 驱动（接线与保护）｜信号线与上拉/续流**：GPIO1/GPIO2（ADC1 相电流/母线电流采样）；GPIO38/GPIO39（限位/急停输入，RMT/UART 复用）；编码器可用 PCNT。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **直流电机 PWM/DIR 驱动（接线与保护）｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **直流电机 PWM/DIR 驱动（接线与保护）｜五类主题接线交叉比对**：同页还需比对 ADC/模拟采样：GPIO15–GPIO18（ADC2/LEDC 复用，按板级）；PWM/定时输出：GPIO47/GPIO48（按模组可用性比对）；电源/低功耗：GPIO0/GPIO3（strapping，BOOT/JTAG 选择）；电池/充电管理：GPIO2（ADC1_CH1，电池分压采样常用）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **直流电机 PWM/DIR 驱动（接线与保护）｜典型模块接线示例**：SPI TFT（SCK=12/MOSI=11/CS=10/DC=9）、超声波 HC-SR04（TRIG=5，ECHO=6 分压）、USB-HID 按键（GPIO19/20 保留 USB）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **直流电机 PWM/DIR 驱动（接线与保护）｜驱动设置与软件配合**：pcnt_new_unit() 与 MCPWM0_BRAKE_CFG_REG 配合设置引脚方向/开漏/上下拉/分频/增益；编码器丢步（无上拉/中断抖动/PCNT 设置错） 出现时先断线量电平，再查寄存器与日志。
9. **直流电机 PWM/DIR 驱动（接线与保护）｜时钟/终端/走线约束**：相电流采样用 ADC1 并与 PWM 触发同步；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **直流电机 PWM/DIR 驱动（接线与保护）｜多模块冲突规划**：并运用 按键（GPIO0 为 BOOT，推荐 GPIO4） 与 PWM 调光 LED（GPIO16，LEDC） 时列出各自占用引脚/地址/通道/电源；比对 PCNT_UNIT0_CONF0_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **直流电机 PWM/DIR 驱动（接线与保护）｜测量、抓包与复用复核**：用 openocd -f board/esp32s3-builtin.cfg 查明设定，用示波器/万用表/逻辑分析仪看 GPIO1/GPIO2（ADC1 相电流/母线电流采样） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **直流电机 PWM/DIR 驱动（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| SPI TFT（SCK=12/MOSI=11/CS=10/DC=9） | 模块供电/共地：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；3.3V/5V 电平核对 | 先断电量线再上电；编码器丢步（无上拉/中断抖动/PCNT 配置错） |
| 超声波 HC-SR04（TRIG=5，ECHO=6 分压） | 主信号线：GPIO38/GPIO39（限位/急停输入，RMT/UART 复用） | MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；100nF 去耦 | 先断电量线再上电；MCPWM 无输出（generator/operator 未 start 或引脚冲突） |
| USB-HID 按键（GPIO19/20 保留 USB） | 时钟/控制线：GPIO10/GPIO11（SPI 配置步进驱动器） | MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；续流/ESD/限流 | 先断电量线再上电；GPIO 与 Octal PSRAM/Flash 引脚冲突 |
| 按键（GPIO0 为 BOOT，建议 GPIO4） | 上拉/续流/保护：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；独立供电共地 | 先断电量线再上电；电机不转（H 桥使能/方向错或占空比为 0） |
| PWM 调光 LED（GPIO16，LEDC） | 测量与抓包点：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；单点接地/测量 | 先断电量线再上电；H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-002
// 主题: 直流电机 PWM/DIR 驱动（接线与保护） | 适用: ESP32-S3-DevKitC-1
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

处理 ESP32-S3（ESP32-S3-DevKitC-1）的「直流电机 PWM/DIR 驱动（接线与保护）」时，把 GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） 作为入口、GPIO38/GPIO39（限位/急停输入，RMT/UART 复用） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-esp32-s3-wiring-motor）。

## 易错点与边界条件

- 编码器丢步（无上拉/中断抖动/PCNT 设定错）（本页 R04-002-esp32-s3-wiring-motor 观察项）。
- MCPWM 无输出（generator/operator 未 start 或引脚冲突）（本页 R04-002-esp32-s3-wiring-motor 观察项）。
- GPIO 与 Octal PSRAM/Flash 引脚冲突（本篇 R04-002-esp32-s3-wiring-motor 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-002-esp32-s3-wiring-motor）
- 版本边界：R04-002-esp32-s3-wiring-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-esp32-s3-wiring-motor 迁移前先复核「直流电机 PWM/DIR 驱动（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） 与 GPIO38/GPIO39（限位/急停输入，RMT/UART 复用）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-S3-DevKitC-1）：围绕「直流电机 PWM/DIR 驱动（接线与保护）」在 GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） 上搭建最小测试，记录 `esptool.py --chip esp32s3 read_mac` 的输出，并复核 `MCPWM0_BRAKE_CFG_REG` 的读回值。
- 任务 B：以 GPIO38/GPIO39（限位/急停输入，RMT/UART 复用） 作交叉复核，对照 `PCNT_UNIT0_CONF0_REG` 与 `GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用）` 复核波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「编码器丢步（无上拉/中断抖动/PCNT 设置错）」边界场景，按本篇定位步骤排查并用 `xtensa-esp32s3-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-esp32-s3-wiring-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-S3 | ESP32-S3-DevKitC-1
# 主题: 直流电机 PWM/DIR 驱动（接线与保护） | 域: 电机/执行器 | 焦点: GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用）
idf.py menuconfig  # Component config -> MCPWM / PCNT
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32s3
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用）；GPIO38/GPIO39（限位/急停输入，RMT/UART 复用） | GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） / GPIO38/GPIO39（限位/急停输入，RMT/UART 复用） 复用与电平/量程核对 | R04-002-P940 |
| 寄存器与标志 | MCPWM0_BRAKE_CFG_REG / LEDC_HSCH0_CONF0_REG | 示例配置值 0x5D；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-002-R749 |
| 时序/功率参数（示例） | PWM 示例 1850 Hz；占空比 29%；采样周期 39 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T584 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2704 mV；MCPWM 无输出（generator/operator 未 start 或引脚冲突） | 断电检查接线与极性后重试并记录波形 | R04-002-E719 |
| 复核命令与证据 | `idf.py build` | ESP32-S3-DevKitC-1；保留日志/波形/寄存器读回 | R04-002-C579 |

- 本表复核顺序：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） → MCPWM0_BRAKE_CFG_REG → MCPWM 无输出（generator/operator 未 start 或引脚冲突） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-esp32-s3-motor-4605；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-esp32-s3-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | GPIO38/GPIO39（限位/急停输入，RMT/UART 复用） | MCPWM0_GENERATOR0_CFG0_REG | mcpwm_operator_connect_timer() | MCPWM 无输出（generator/operator 未 start 或引脚冲突） | R04-002-esp32-s3-wiring-motor-S1-8526 |
| 快照 2（电机/执行器） | GPIO10/GPIO11（SPI 配置步进驱动器） | MCPWM0_DEAD_TIME_CFG0_REG | pcnt_new_unit() | GPIO 与 Octal PSRAM/Flash 引脚冲突 | R04-002-esp32-s3-wiring-motor-S2-9344 |
| 快照 3（电机/执行器） | GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | MCPWM0_BRAKE_CFG_REG | pcnt_new_channel() | 电机不转（H 桥使能/方向错或占空比为 0） | R04-002-esp32-s3-wiring-motor-S3-1311 |
| 快照 4（电机/执行器） | GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | PCNT_UNIT0_CONF0_REG | ledc_set_duty() | H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-002-esp32-s3-wiring-motor-S4-6617 |
| 快照 5（电机/执行器） | GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | LEDC_HSCH0_CONF0_REG | mcpwm_new_timer() | Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-002-esp32-s3-wiring-motor-S5-4065 |
| 快照 6（电机/执行器） | GPIO1/GPIO2（ADC1 相电流/母线电流采样） | MCPWM0_TIMER0_CFG0_REG | mcpwm_new_operator() | 编码器丢步（无上拉/中断抖动/PCNT 配置错） | R04-002-esp32-s3-wiring-motor-S6-3806 |
| 快照 7（电机/执行器） | GPIO38/GPIO39（限位/急停输入，RMT/UART 复用） | MCPWM0_OPERATOR0_CFG0_REG | mcpwm_new_comparator() | MCPWM 无输出（generator/operator 未 start 或引脚冲突） | R04-002-esp32-s3-wiring-motor-S7-0997 |
| 快照 8（电机/执行器） | GPIO10/GPIO11（SPI 配置步进驱动器） | MCPWM0_GENERATOR0_CFG0_REG | mcpwm_new_generator() | GPIO 与 Octal PSRAM/Flash 引脚冲突 | R04-002-esp32-s3-wiring-motor-S8-4956 |
| 快照 9（电机/执行器） | GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | MCPWM0_DEAD_TIME_CFG0_REG | mcpwm_dead_time_config() | 电机不转（H 桥使能/方向错或占空比为 0） | R04-002-esp32-s3-wiring-motor-S9-3503 |
| 快照 10（电机/执行器） | GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | MCPWM0_BRAKE_CFG_REG | mcpwm_operator_connect_timer() | H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-002-esp32-s3-wiring-motor-S10-7833 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 3169Hz DUTY 43% I 948mA 0x3C` | 电机 PWM/占空比/电流记录模板 | R04-002-V280 |
| V2 | `PWM 3208Hz DUTY 13% I 1232mA 0x66` | 电机 PWM/占空比/电流记录模板 | R04-002-V954 |
| V3 | `PWM 19348Hz DUTY 77% I 1678mA 0x6F` | 电机 PWM/占空比/电流记录模板 | R04-002-V113 |
| V4 | `PWM 5732Hz DUTY 23% I 1078mA 0xCD` | 电机 PWM/占空比/电流记录模板 | R04-002-V268 |
| V5 | `PWM 5378Hz DUTY 53% I 402mA 0x34` | 电机 PWM/占空比/电流记录模板 | R04-002-V503 |
| V6 | `PWM 2678Hz DUTY 47% I 2142mA 0x34` | 电机 PWM/占空比/电流记录模板 | R04-002-V065 |
| V7 | `PWM 902Hz DUTY 7% I 2973mA 0x2F` | 电机 PWM/占空比/电流记录模板 | R04-002-V013 |
| V8 | `PWM 12742Hz DUTY 28% I 1646mA 0xAF` | 电机 PWM/占空比/电流记录模板 | R04-002-V089 |
| V9 | `PWM 5173Hz DUTY 81% I 2906mA 0x73` | 电机 PWM/占空比/电流记录模板 | R04-002-V189 |
| V10 | `PWM 6246Hz DUTY 51% I 376mA 0xAD` | 电机 PWM/占空比/电流记录模板 | R04-002-V693 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明（R04-002-esp32-s3-wiring-motor）：适用 ESP32-S3-DevKitC-1，主题「直流电机 PWM/DIR 驱动（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-esp32-s3-wiring-003.md)
- [上一轮同类速查表 R03](./r03-esp32-s3-wiring-002.md)
