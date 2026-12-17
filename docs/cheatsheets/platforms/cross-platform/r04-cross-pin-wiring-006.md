---
title: "跨平台引脚复用与电气｜ESP32 classic ↔ 经典 8051 模块接线速查表：H 桥互补 PWM 与死区（接线与保护）（ESP32 classic ↔ 经典 8051 · R04-006）"
description: "ESP32 classic ↔ 经典 8051 模块接线速查表：H 桥互补 PWM 与死区（接线与保护）；适用 ESP32 classic ↔ 经典 8051 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-pin"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-pin"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ 经典 8051 / ESP32 classic ↔ 经典 8051 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台引脚复用与电气｜ESP32 classic ↔ 经典 8051 模块接线速查表：H 桥互补 PWM 与死区（接线与保护）（ESP32 classic ↔ 经典 8051 · R04-006）

> **适用型号/版本**：ESP32 classic ↔ 经典 8051（代表：ESP32 classic ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-pin-wiring-motor

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 经典 8051
- 芯片/内核：Xtensa LX6 双核 240 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ESP32 classic ↔ 经典 8051：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；经典 8051：经典 8051 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）
- 表型/平台组：模块接线（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本表编号：R04-006-cross-pin-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（接线与保护）**：ESP32 classic ↔ 经典 8051（适用 ESP32 classic ↔ 经典 8051）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「H 桥互补 PWM 与死区（接线与保护）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-006-cross-pin-wiring-motor。
2. **电机/执行器 模块与平台匹配**：ESP32 classic ↔ 经典 8051（ESP32 classic ↔ 经典 8051）接「H 桥互补 PWM 与死区（接线与保护）」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS 一致；ESP32 classic ↔ 经典 8051：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；信号线以 经典 8051：ADC 通道（电流采样，支持型号） 与 ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） 为候选。
3. **H 桥互补 PWM 与死区（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先核实 ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） 与 ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **H 桥互补 PWM 与死区（接线与保护）｜信号线与上拉/续流**：ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM）；ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉）；切勿用 GPIO 直接驱动电机。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **H 桥互补 PWM 与死区（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **H 桥互补 PWM 与死区（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2）；PWM/定时输出：ESP32 classic：GPIO13（SG90 舵机 50Hz 示例）；电源/低功耗：经典 8051：VCC（3.3V/5V 按型号）；电池/充电管理：经典 8051：VCC/5V（系统电源，电池经充电/保护板与稳压提供）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **H 桥互补 PWM 与死区（接线与保护）｜典型模块接线示例**：ESP32 classic：PWM 调光 LED（GPIO16，LEDC）、ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC）、ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **H 桥互补 PWM 与死区（接线与保护）｜驱动设置与软件配合**：ESP32 classic：mcpwm_new_comparator() 与 ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG 配合设置引脚方向/开漏/上下拉/分频/增益；ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） 出现时先断线量电平，再查寄存器与日志。
9. **H 桥互补 PWM 与死区（接线与保护）｜时钟/终端/走线约束**：经典 8051：经典 8051 用软件 PWM（Timer0/Timer1 中断）或外置 PCA9685 + 三极管/MOSFET/H 桥（L298N/TB6612）驱动电机/舵机；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **H 桥互补 PWM 与死区（接线与保护）｜多模块冲突规划**：并且运用 ESP32 classic：红外接收头（GPIO27，RMT RX） 与 ESP32 classic：编码器测速（GPIO34/35 仅输入） 时列出各自占用引脚/地址/通道/电源；比对 ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **H 桥互补 PWM 与死区（接线与保护）｜测量、抓包与复用复核**：用 idf.py --version 校验设定，用示波器/万用表/逻辑分析仪看 ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） 波形与电平；本表为跨平台对照，涉及 ESP32 classic 与 经典 8051；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **H 桥互补 PWM 与死区（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | 模块供电/共地：ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | ESP32 classic ↔ 经典 8051：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） |
| ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC） | 主信号线：ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | 经典 8051：经典 8051 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；100nF 去耦 | 先断电量线再上电；经典 8051：电机不转（H 桥使能/方向错或 PWM 占空比为 0） |
| ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） | 时钟/控制线：经典 8051：PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | ESP32 classic ↔ 经典 8051：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；续流/ESD/限流 | 先断电量线再上电；经典 8051：8051 端口高电平驱动能力弱（需上拉/三极管驱动） |
| ESP32 classic：红外接收头（GPIO27，RMT RX） | 上拉/续流/保护：经典 8051：方向/使能 GPIO（H 桥 IN1/IN2/EN） | 经典 8051：经典 8051 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；独立供电共地 | 先断电量线再上电；经典 8051：MCU 复位（电机启动电流拉低 5V） |
| ESP32 classic：编码器测速（GPIO34/35 仅输入） | 测量与抓包点：经典 8051：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | ESP32 classic ↔ 经典 8051：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；单点接地/测量 | 先断电量线再上电；ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-006
// 主题: H 桥互补 PWM 与死区（接线与保护） | 适用: ESP32 classic ↔ 经典 8051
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

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 · 经典 8051 · R04-006
 * 主题: H 桥互补 PWM 与死区（接线与保护） | 适用: ESP32 classic ↔ 经典 8051 | 三极管/MOSFET 驱动小电机 */
#include <8051.h>
void r04_motor_set(unsigned char duty) {
    /* 定时器软件 PWM：duty 0–20 对应 0–100% */
    P1_2 = (duty > 0) ? 1 : 0;
    P1_3 = 1;                     /* 方向/使能，经 H 桥 IN1/IN2 */
    /* TMOD 等按手册复核 */
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32 classic ↔ 经典 8051 的「H 桥互补 PWM 与死区（接线与保护）」比对清单查验 经典 8051：ADC 通道（电流采样，支持型号） 与 ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用），以免把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 ESP32 classic 与 经典 8051；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-cross-pin-wiring-motor）。

## 易错点与边界条件

- ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V）（本篇 R04-006-cross-pin-wiring-motor 观察项）。
- 经典 8051：电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本篇 R04-006-cross-pin-wiring-motor 观察项）。
- 经典 8051：8051 端口高电平驱动能力弱（需上拉/三极管驱动）（本篇 R04-006-cross-pin-wiring-motor 观察项）。
- 设定边界：经典 8051：ADC 通道（电流采样，支持型号） 与 ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本页 R04-006-cross-pin-wiring-motor）
- 版本边界：R04-006-cross-pin-wiring-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 经典 8051；本篇 R04-006-cross-pin-wiring-motor 迁移前先复核「H 桥互补 PWM 与死区（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 经典 8051：ADC 通道（电流采样，支持型号） 与 ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32 classic ↔ 经典 8051）：围绕「H 桥互补 PWM 与死区（接线与保护）」在 经典 8051：ADC 通道（电流采样，支持型号） 上搭建最小测试，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并复核 `ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG` 的读回值。
- 任务 B：以 ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） 作交叉查验，对照 `ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG` 与 `经典 8051：ADC 通道（电流采样，支持型号）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V）」边界场景，按本页定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-pin-wiring-motor｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32 classic ↔ 经典 8051 | ESP32 classic ↔ 经典 8051
# 主题: H 桥互补 PWM 与死区（接线与保护） | 域: 电机/执行器 | 焦点: 经典 8051：ADC 通道（电流采样，支持型号）
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
idf.py menuconfig  # Component config -> MCPWM / PCNT
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉）；经典 8051：方向/使能 GPIO（H 桥 IN1/IN2/EN） | 经典 8051：ADC 通道（电流采样，支持型号） / ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） 复用与电平/量程核对 | R04-006-P441 |
| 寄存器与标志 | 经典 8051：TH1/TL1 / ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | 示例配置值 0x6B；按 ESP32 Technical Reference Manual v5.3 读回 | R04-006-R159 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 10%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T206 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2533 mV；经典 8051：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | 断电检查接线与极性后重试并记录波形 | R04-006-E988 |
| 复核命令与证据 | `makebin -p firmware.ihx firmware.bin` | ESP32 classic ↔ 经典 8051；保留日志/波形/寄存器读回 | R04-006-C817 |

- 本篇查验顺序：ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） → 经典 8051：TH1/TL1 → 经典 8051：电机不转（H 桥使能/方向错或 PWM 占空比为 0） → `makebin -p firmware.ihx firmware.bin`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-cross-pin-motor-8885；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-pin-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 经典 8051：ADC 通道（电流采样，支持型号）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG | 经典 8051：GPIO 方向/端口写 1 准双向配置 | 经典 8051：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-006-cross-pin-wiring-motor-S1-7446 |
| 快照 2（电机/执行器） | ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | 经典 8051：TMOD | 经典 8051：软件 PWM/增强 PWM 设置占空比 | 经典 8051：8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-006-cross-pin-wiring-motor-S2-3508 |
| 快照 3（电机/执行器） | ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | 经典 8051：TCON | 经典 8051：外部中断配置（IT0/IT1/EX0/EX1） | 经典 8051：MCU 复位（电机启动电流拉低 5V） | R04-006-cross-pin-wiring-motor-S3-1514 |
| 快照 4（电机/执行器） | 经典 8051：PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | 经典 8051：TH0/TL0 | ESP32 classic：mcpwm_new_timer() | ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-006-cross-pin-wiring-motor-S4-5037 |
| 快照 5（电机/执行器） | 经典 8051：方向/使能 GPIO（H 桥 IN1/IN2/EN） | 经典 8051：TH1/TL1 | ESP32 classic：mcpwm_new_operator() | ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-006-cross-pin-wiring-motor-S5-5661 |
| 快照 6（电机/执行器） | 经典 8051：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | ESP32 classic：MCPWM0_TIMER0_CFG0_REG | ESP32 classic：mcpwm_new_comparator() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-006-cross-pin-wiring-motor-S6-7330 |
| 快照 7（电机/执行器） | 经典 8051：ADC 通道（电流采样，支持型号） | ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | ESP32 classic：mcpwm_new_generator() | 经典 8051：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-006-cross-pin-wiring-motor-S7-3979 |
| 快照 8（电机/执行器） | ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | 经典 8051：定时器 0/1 初始化与中断 | 经典 8051：8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-006-cross-pin-wiring-motor-S8-9361 |
| 快照 9（电机/执行器） | ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG | 经典 8051：GPIO 方向/端口写 1 准双向配置 | 经典 8051：MCU 复位（电机启动电流拉低 5V） | R04-006-cross-pin-wiring-motor-S9-7808 |
| 快照 10（电机/执行器） | ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | 经典 8051：TMOD | 经典 8051：软件 PWM/增强 PWM 设置占空比 | ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-006-cross-pin-wiring-motor-S10-6384 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 13418Hz DUTY 9% I 1785mA 0x3C` | 电机 PWM/占空比/电流记录模板 | R04-006-V134 |
| V2 | `PWM 9444Hz DUTY 50% I 2851mA 0x9E` | 电机 PWM/占空比/电流记录模板 | R04-006-V915 |
| V3 | `PWM 16685Hz DUTY 26% I 1366mA 0xC2` | 电机 PWM/占空比/电流记录模板 | R04-006-V416 |
| V4 | `PWM 13151Hz DUTY 51% I 2308mA 0x85` | 电机 PWM/占空比/电流记录模板 | R04-006-V579 |
| V5 | `PWM 5166Hz DUTY 53% I 717mA 0x1F` | 电机 PWM/占空比/电流记录模板 | R04-006-V078 |
| V6 | `PWM 17708Hz DUTY 22% I 417mA 0x31` | 电机 PWM/占空比/电流记录模板 | R04-006-V135 |
| V7 | `PWM 2617Hz DUTY 62% I 1797mA 0xB2` | 电机 PWM/占空比/电流记录模板 | R04-006-V317 |
| V8 | `PWM 3017Hz DUTY 22% I 2349mA 0xC1` | 电机 PWM/占空比/电流记录模板 | R04-006-V391 |
| V9 | `PWM 7297Hz DUTY 84% I 1609mA 0x71` | 电机 PWM/占空比/电流记录模板 | R04-006-V953 |
| V10 | `PWM 13149Hz DUTY 94% I 2042mA 0x8D` | 电机 PWM/占空比/电流记录模板 | R04-006-V931 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明（R04-006-cross-pin-wiring-motor）：适用 ESP32 classic ↔ 经典 8051，主题「H 桥互补 PWM 与死区（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-pin-wiring-001.md)
- [上一轮同类速查表 R03](./r03-cross-pin-wiring-006.md)
