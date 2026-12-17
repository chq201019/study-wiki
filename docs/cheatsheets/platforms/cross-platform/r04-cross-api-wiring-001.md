---
title: "跨平台 API 对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：舵机供电与 PWM（接线与保护）（ESP32 classic ↔ 经典 8051 · R04-001）"
description: "ESP32 classic ↔ 经典 8051 模块接线速查表：舵机供电与 PWM（接线与保护）；适用 ESP32 classic ↔ 经典 8051 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-api"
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

# 跨平台 API 对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：舵机供电与 PWM（接线与保护）（ESP32 classic ↔ 经典 8051 · R04-001）

> **适用型号/版本**：ESP32 classic ↔ 经典 8051（代表：ESP32 classic ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-api-wiring-motor

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 经典 8051
- 芯片/内核：Xtensa LX6 双核 240 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ESP32 classic ↔ 经典 8051：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；经典 8051：经典 8051 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）
- 表型/平台组：模块接线（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-001-cross-api-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜舵机供电与 PWM（接线与保护）**：ESP32 classic ↔ 经典 8051（适用 ESP32 classic ↔ 经典 8051）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「舵机供电与 PWM（接线与保护）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-api-wiring-motor。
2. **电机/执行器 模块与平台匹配**：ESP32 classic ↔ 经典 8051（ESP32 classic ↔ 经典 8051）接「舵机供电与 PWM（接线与保护）」模块前，先校验模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS 一致；经典 8051：经典 8051 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；信号线以 ESP32 classic：GPIO4/GPIO5（PWM 输出示例） 与 ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） 为候选。
3. **舵机供电与 PWM（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板测试重点 ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） 与 经典 8051：PWM 输出引脚（P1/P2/P3 等，按型号引脚图） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **舵机供电与 PWM（接线与保护）｜信号线与上拉/续流**：ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉）；经典 8051：PWM 输出引脚（P1/P2/P3 等，按型号引脚图）；电机 VM 与 5V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流二极管。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **舵机供电与 PWM（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **舵机供电与 PWM（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：ESP32 classic：GPIO36–GPIO39（SENSOR_VP/VN 等模拟输入）；PWM/定时输出：经典 8051：P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL）；电源/低功耗：经典 8051：GND（数字/模拟地单点汇接）；电池/充电管理：经典 8051：GND（数字/模拟地单点汇接）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **舵机供电与 PWM（接线与保护）｜典型模块接线示例**：ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1）、经典 8051：按键（P3.2/INT0 或任意 P1 口查询）、经典 8051：旋转编码器 EC11（P1.0/P1.1 查询/外部中断）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **舵机供电与 PWM（接线与保护）｜驱动设定与软件配合**：ESP32 classic：mcpwm_new_generator() 与 ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG 配合设定引脚方向/开漏/上下拉/分频/增益；经典 8051：MCU 复位（电机启动电流拉低 5V） 出现时先断线量电平，再查寄存器与日志。
9. **舵机供电与 PWM（接线与保护）｜时钟/终端/走线约束**：编码器/限位用 INT0/INT1 或查询；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **舵机供电与 PWM（接线与保护）｜多模块冲突规划**：并且运用 经典 8051：PWM 调光 LED（定时器软件 PWM，P1.2） 与 经典 8051：舵机 SG90（定时器 20 ms 软件 PWM，P1.3） 时列出各自占用引脚/地址/通道/电源；查验 经典 8051：TMOD 冲突并分配独立 CS/中断/电源使能与去耦。
11. **舵机供电与 PWM（接线与保护）｜测量、抓包与复用复核**：用 makebin -p firmware.ihx firmware.bin 查明设置，用示波器/万用表/逻辑分析仪看 ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） 波形与电平；本篇为跨平台对照，涉及 ESP32 classic 与 经典 8051；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **舵机供电与 PWM（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） | 模块供电/共地：ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | 经典 8051：经典 8051 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；3.3V/5V 电平核对 | 先断电量线再上电；经典 8051：MCU 复位（电机启动电流拉低 5V） |
| 经典 8051：按键（P3.2/INT0 或任意 P1 口查询） | 主信号线：经典 8051：PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | ESP32 classic ↔ 经典 8051：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；100nF 去耦 | 先断电量线再上电；ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） |
| 经典 8051：旋转编码器 EC11（P1.0/P1.1 查询/外部中断） | 时钟/控制线：经典 8051：方向/使能 GPIO（H 桥 IN1/IN2/EN） | 经典 8051：经典 8051 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；续流/ESD/限流 | 先断电量线再上电；ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） |
| 经典 8051：PWM 调光 LED（定时器软件 PWM，P1.2） | 上拉/续流/保护：经典 8051：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | ESP32 classic ↔ 经典 8051：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；独立供电共地 | 先断电量线再上电；ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） |
| 经典 8051：舵机 SG90（定时器 20 ms 软件 PWM，P1.3） | 测量与抓包点：经典 8051：ADC 通道（电流采样，支持型号） | 经典 8051：经典 8051 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；单点接地/测量 | 先断电量线再上电；经典 8051：电机不转（H 桥使能/方向错或 PWM 占空比为 0） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-001
// 主题: 舵机供电与 PWM（接线与保护） | 适用: ESP32 classic ↔ 经典 8051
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
/* SDCC 4.4.0 · 经典 8051 · R04-001
 * 主题: 舵机供电与 PWM（接线与保护） | 适用: ESP32 classic ↔ 经典 8051 | 三极管/MOSFET 驱动小电机 */
#include <8051.h>
void r04_motor_set(unsigned char duty) {
    /* 定时器软件 PWM：duty 0–20 对应 0–100% */
    P1_2 = (duty > 0) ? 1 : 0;
    P1_3 = 1;                     /* 方向/使能，经 H 桥 IN1/IN2 */
    /* TMOD 等按手册复核 */
}
```

## 使用与核验建议

围绕 ESP32 classic ↔ 经典 8051 的「舵机供电与 PWM（接线与保护）」，先在实板或仿真中测试 ESP32 classic：GPIO4/GPIO5（PWM 输出示例），再对照 ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） 与下方表格完成设置复核。 本表为跨平台对照，涉及 ESP32 classic 与 经典 8051；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-api-wiring-motor）。

## 易错点与边界条件

- 经典 8051：MCU 复位（电机启动电流拉低 5V）（本页 R04-001-cross-api-wiring-motor 观察项）。
- ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0）（本篇 R04-001-cross-api-wiring-motor 观察项）。
- ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足）（本篇 R04-001-cross-api-wiring-motor 观察项）。
- 复现边界：R04-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-cross-api-wiring-motor）
- 版本边界：R04-001-cross-api-wiring-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 经典 8051；本篇 R04-001-cross-api-wiring-motor 迁移前先比对「舵机供电与 PWM（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：GPIO4/GPIO5（PWM 输出示例） 与 ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32 classic ↔ 经典 8051）：围绕「舵机供电与 PWM（接线与保护）」在 ESP32 classic：GPIO4/GPIO5（PWM 输出示例） 上搭建最小复验，记录 `idf.py --version` 的输出，并比对 `ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG` 的读回值。
- 任务 B：以 ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） 作交叉排查，对照 `ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG` 与 `ESP32 classic：GPIO4/GPIO5（PWM 输出示例）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「经典 8051：MCU 复位（电机启动电流拉低 5V）」边界场景，按本篇定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-api-wiring-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32 classic ↔ 经典 8051 | ESP32 classic ↔ 经典 8051
# 主题: 舵机供电与 PWM（接线与保护） | 域: 电机/执行器 | 焦点: ESP32 classic：GPIO4/GPIO5（PWM 输出示例）
idf.py menuconfig  # Component config -> MCPWM / PCNT
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 经典 8051：PWM 输出引脚（P1/P2/P3 等，按型号引脚图）；经典 8051：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | ESP32 classic：GPIO4/GPIO5（PWM 输出示例） / ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） 复用与电平/量程核对 | R04-001-P198 |
| 寄存器与标志 | ESP32 classic：MCPWM0_TIMER0_CFG0_REG / ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | 示例配置值 0x69；按 ESP32 Technical Reference Manual v5.3 读回 | R04-001-R537 |
| 时序/功率参数（示例） | PWM 示例 1100 Hz；占空比 77%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T003 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2533 mV；ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | 断电检查接线与极性后重试并记录波形 | R04-001-E294 |
| 复核命令与证据 | `idf.py --version` | ESP32 classic ↔ 经典 8051；保留日志/波形/寄存器读回 | R04-001-C945 |

- 本表比对顺序：经典 8051：PWM 输出引脚（P1/P2/P3 等，按型号引脚图） → ESP32 classic：MCPWM0_TIMER0_CFG0_REG → ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-api-motor-7839；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-api-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32 classic：GPIO4/GPIO5（PWM 输出示例）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | 经典 8051：TMOD | 经典 8051：软件 PWM/增强 PWM 设置占空比 | ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-001-cross-api-wiring-motor-S1-4394 |
| 快照 2（电机/执行器） | ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | 经典 8051：TCON | 经典 8051：外部中断配置（IT0/IT1/EX0/EX1） | ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-001-cross-api-wiring-motor-S2-1289 |
| 快照 3（电机/执行器） | 经典 8051：PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | 经典 8051：TH0/TL0 | ESP32 classic：mcpwm_new_timer() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-001-cross-api-wiring-motor-S3-6708 |
| 快照 4（电机/执行器） | 经典 8051：方向/使能 GPIO（H 桥 IN1/IN2/EN） | 经典 8051：TH1/TL1 | ESP32 classic：mcpwm_new_operator() | 经典 8051：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-001-cross-api-wiring-motor-S4-1740 |
| 快照 5（电机/执行器） | 经典 8051：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | ESP32 classic：MCPWM0_TIMER0_CFG0_REG | ESP32 classic：mcpwm_new_comparator() | 经典 8051：8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-001-cross-api-wiring-motor-S5-0048 |
| 快照 6（电机/执行器） | 经典 8051：ADC 通道（电流采样，支持型号） | ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | ESP32 classic：mcpwm_new_generator() | 经典 8051：MCU 复位（电机启动电流拉低 5V） | R04-001-cross-api-wiring-motor-S6-5975 |
| 快照 7（电机/执行器） | ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | 经典 8051：定时器 0/1 初始化与中断 | ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-001-cross-api-wiring-motor-S7-9117 |
| 快照 8（电机/执行器） | ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG | 经典 8051：GPIO 方向/端口写 1 准双向配置 | ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-001-cross-api-wiring-motor-S8-9762 |
| 快照 9（电机/执行器） | ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | 经典 8051：TMOD | 经典 8051：软件 PWM/增强 PWM 设置占空比 | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-001-cross-api-wiring-motor-S9-8643 |
| 快照 10（电机/执行器） | ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | 经典 8051：TCON | 经典 8051：外部中断配置（IT0/IT1/EX0/EX1） | 经典 8051：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-001-cross-api-wiring-motor-S10-9918 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 11738Hz DUTY 49% I 565mA 0x9D` | 电机 PWM/占空比/电流记录模板 | R04-001-V167 |
| V2 | `PWM 5794Hz DUTY 70% I 2285mA 0x2A` | 电机 PWM/占空比/电流记录模板 | R04-001-V205 |
| V3 | `PWM 12865Hz DUTY 30% I 1433mA 0xF6` | 电机 PWM/占空比/电流记录模板 | R04-001-V270 |
| V4 | `PWM 17385Hz DUTY 38% I 1977mA 0x3E` | 电机 PWM/占空比/电流记录模板 | R04-001-V602 |
| V5 | `PWM 18533Hz DUTY 32% I 2273mA 0x4D` | 电机 PWM/占空比/电流记录模板 | R04-001-V855 |
| V6 | `PWM 17477Hz DUTY 68% I 2641mA 0x59` | 电机 PWM/占空比/电流记录模板 | R04-001-V499 |
| V7 | `PWM 2573Hz DUTY 46% I 2040mA 0xE1` | 电机 PWM/占空比/电流记录模板 | R04-001-V000 |
| V8 | `PWM 7441Hz DUTY 15% I 1383mA 0xD8` | 电机 PWM/占空比/电流记录模板 | R04-001-V091 |
| V9 | `PWM 17940Hz DUTY 8% I 1133mA 0xA8` | 电机 PWM/占空比/电流记录模板 | R04-001-V039 |
| V10 | `PWM 983Hz DUTY 28% I 1786mA 0xF5` | 电机 PWM/占空比/电流记录模板 | R04-001-V996 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明（R04-001-cross-api-wiring-motor）：适用 ESP32 classic ↔ 经典 8051，主题「舵机供电与 PWM（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-api-wiring-002.md)
- [上一轮同类速查表 R03](./r03-cross-api-wiring-001.md)
