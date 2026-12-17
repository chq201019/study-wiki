---
title: "跨平台 API 对照｜ESP32 classic ↔ STC8 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）（ESP32 classic ↔ STC8 · R04-002）"
description: "ESP32 classic ↔ STC8 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）；适用 ESP32 classic ↔ STC8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ STC8 / ESP32 classic ↔ STC8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台 API 对照｜ESP32 classic ↔ STC8 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）（ESP32 classic ↔ STC8 · R04-002）

> **适用型号/版本**：ESP32 classic ↔ STC8（代表：ESP32 classic ↔ STC8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-api-wiring-motor

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STC8
- 芯片/内核：Xtensa LX6 双核 240 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ESP32 classic ↔ STC8：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；STC8：STC8 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）
- 表型/平台组：模块接线（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-api-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（接线与保护）**：ESP32 classic ↔ STC8（适用 ESP32 classic ↔ STC8）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「MOSFET 栅极驱动与续流（接线与保护）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-cross-api-wiring-motor。
2. **电机/执行器 模块与平台匹配**：ESP32 classic ↔ STC8（ESP32 classic ↔ STC8）接「MOSFET 栅极驱动与续流（接线与保护）」模块前，先核实模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V） 一致；STC8：STC8 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；信号线以 STC8：PWM 输出引脚（P1/P2/P3 等，按型号引脚图） 与 STC8：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） 为候选。
3. **MOSFET 栅极驱动与续流（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 STC8：ADC 通道（电流采样，支持型号） 与 ESP32 classic：GPIO4/GPIO5（PWM 输出示例） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **MOSFET 栅极驱动与续流（接线与保护）｜信号线与上拉/续流**：STC8：ADC 通道（电流采样，支持型号）；ESP32 classic：GPIO4/GPIO5（PWM 输出示例）；MCPWM 互补输出务必设定死区与刹车。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **MOSFET 栅极驱动与续流（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **MOSFET 栅极驱动与续流（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：STC8：AVCC/VREF（模拟电源与参考，去耦 100nF+10uF）；PWM/定时输出：ESP32 classic：GPIO16（LEDC 调光常用）；电源/低功耗：ESP32 classic：3V3/VDD33（模块与传感器供电）；电池/充电管理：ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **MOSFET 栅极驱动与续流（接线与保护）｜典型模块接线示例**：ESP32 classic：继电器模块（GPIO26 + 光耦/三极管）、ESP32 classic：WS2812 灯带（GPIO21，RMT TX）、ESP32 classic：触摸/霍尔传感器（RTC GPIO）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **MOSFET 栅极驱动与续流（接线与保护）｜驱动设定与软件配合**：STC8：外部中断设定（IT0/IT1/EX0/EX1） 与 STC8：TH1/TL1 配合设定引脚方向/开漏/上下拉/分频/增益；ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） 出现时先断线量电平，再查寄存器与日志。
9. **MOSFET 栅极驱动与续流（接线与保护）｜时钟/终端/走线约束**：编码器 A/B 宜用 PCNT 硬件计数；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **MOSFET 栅极驱动与续流（接线与保护）｜多模块冲突规划**：并且运用 ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） 与 ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） 时列出各自占用引脚/地址/通道/电源；查验 ESP32 classic：MCPWM0_TIMER0_CFG0_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **MOSFET 栅极驱动与续流（接线与保护）｜测量、抓包与复用复核**：用 idf.py -p /dev/ttyUSB0 flash monitor 查明设定，用示波器/万用表/逻辑分析仪看 STC8：ADC 通道（电流采样，支持型号） 波形与电平；本篇为跨平台对照，涉及 ESP32 classic 与 STC8；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **MOSFET 栅极驱动与续流（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 STC-ISP v6.9x 下载与 USB 下载说明 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：继电器模块（GPIO26 + 光耦/三极管） | 模块供电/共地：STC8：ADC 通道（电流采样，支持型号） | ESP32 classic ↔ STC8：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） |
| ESP32 classic：WS2812 灯带（GPIO21，RMT TX） | 主信号线：ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | STC8：STC8 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；100nF 去耦 | 先断电量线再上电；ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） |
| ESP32 classic：触摸/霍尔传感器（RTC GPIO） | 时钟/控制线：ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic ↔ STC8：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；续流/ESD/限流 | 先断电量线再上电；STC8：电机不转（H 桥使能/方向错或 PWM 占空比为 0） |
| ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | 上拉/续流/保护：ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | STC8：STC8 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；独立供电共地 | 先断电量线再上电；STC8：8051 端口高电平驱动能力弱（需上拉/三极管驱动） |
| ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） | 测量与抓包点：ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | ESP32 classic ↔ STC8：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；单点接地/测量 | 先断电量线再上电；STC8：MCU 复位（电机启动电流拉低 5V） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-002
// 主题: MOSFET 栅极驱动与续流（接线与保护） | 适用: ESP32 classic ↔ STC8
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

### STC8 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R04-002
 * 主题: MOSFET 栅极驱动与续流（接线与保护） | 适用: ESP32 classic ↔ STC8 | 增强 PWM + 外置 H 桥 */
#include "stc8h.h"
void r04_motor_set(void) {
    P_SW2 |= 0x80;
    PWMCFG = 0x00; PWMCKS = 0x00;
    PWMC = 0x1000; PWM2T1 = 0x0800; PWM2T2 = 0x0800;
    P1_3 = 1;                     /* 方向/使能经驱动芯片 */
    /* TMOD 等按手册复核 */
}
```

## 使用与核验建议

围绕 ESP32 classic ↔ STC8 的「MOSFET 栅极驱动与续流（接线与保护）」，先在实板或仿真中测试 STC8：PWM 输出引脚（P1/P2/P3 等，按型号引脚图），再对照 STC8：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32 classic 与 STC8；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-api-wiring-motor）。

## 易错点与边界条件

- ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足）（本篇 R04-002-cross-api-wiring-motor 观察项）。
- ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V）（本页 R04-002-cross-api-wiring-motor 观察项）。
- STC8：电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本篇 R04-002-cross-api-wiring-motor 观察项）。
- 复现边界：R04-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-cross-api-wiring-motor）
- 版本边界：R04-002-cross-api-wiring-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 STC8；本篇 R04-002-cross-api-wiring-motor 迁移前先查验「MOSFET 栅极驱动与续流（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STC8：PWM 输出引脚（P1/P2/P3 等，按型号引脚图） 与 STC8：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32 classic ↔ STC8）：围绕「MOSFET 栅极驱动与续流（接线与保护）」在 STC8：PWM 输出引脚（P1/P2/P3 等，按型号引脚图） 上搭建最小测试，记录 `packihx firmware.ihx > firmware.hex` 的输出，并比对 `STC8：TH0/TL0` 的读回值。
- 任务 B：以 STC8：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） 作交叉查验，对照 `STC8：TH1/TL1` 与 `STC8：PWM 输出引脚（P1/P2/P3 等，按型号引脚图）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> MCPWM / PCNT` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ STC8｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-cross-api-wiring-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32 classic ↔ STC8 | ESP32 classic ↔ STC8
# 主题: MOSFET 栅极驱动与续流（接线与保护） | 域: 电机/执行器 | 焦点: STC8：PWM 输出引脚（P1/P2/P3 等，按型号引脚图）
idf.py --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO4/GPIO5（PWM 输出示例）；ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | STC8：PWM 输出引脚（P1/P2/P3 等，按型号引脚图） / STC8：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） 复用与电平/量程核对 | R04-002-P802 |
| 寄存器与标志 | STC8：TMOD / STC8：TH0/TL0 | 示例配置值 0x39；按 ESP32 Technical Reference Manual v5.3 读回 | R04-002-R619 |
| 时序/功率参数（示例） | PWM 示例 1650 Hz；占空比 20%；采样周期 33 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T140 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2864 mV；ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | 断电检查接线与极性后重试并记录波形 | R04-002-E994 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | ESP32 classic ↔ STC8；保留日志/波形/寄存器读回 | R04-002-C264 |

- 本表复核顺序：ESP32 classic：GPIO4/GPIO5（PWM 输出示例） → STC8：TMOD → ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-cross-api-motor-0269；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-api-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STC8：PWM 输出引脚（P1/P2/P3 等，按型号引脚图）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | STC8：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | ESP32 classic：MCPWM0_TIMER0_CFG0_REG | ESP32 classic：mcpwm_new_comparator() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-002-cross-api-wiring-motor-S1-5094 |
| 快照 2（电机/执行器） | STC8：ADC 通道（电流采样，支持型号） | ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | ESP32 classic：mcpwm_new_generator() | STC8：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-002-cross-api-wiring-motor-S2-3362 |
| 快照 3（电机/执行器） | ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | STC8：定时器 0/1 初始化与中断 | STC8：8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-002-cross-api-wiring-motor-S3-1539 |
| 快照 4（电机/执行器） | ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG | STC8：GPIO 方向/端口写 1 准双向配置 | STC8：MCU 复位（电机启动电流拉低 5V） | R04-002-cross-api-wiring-motor-S4-1578 |
| 快照 5（电机/执行器） | ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | STC8：TMOD | STC8：软件 PWM/增强 PWM 设置占空比 | ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-002-cross-api-wiring-motor-S5-3218 |
| 快照 6（电机/执行器） | ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | STC8：TCON | STC8：外部中断配置（IT0/IT1/EX0/EX1） | ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-002-cross-api-wiring-motor-S6-5302 |
| 快照 7（电机/执行器） | STC8：PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | STC8：TH0/TL0 | ESP32 classic：mcpwm_new_timer() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-002-cross-api-wiring-motor-S7-1256 |
| 快照 8（电机/执行器） | STC8：方向/使能 GPIO（H 桥 IN1/IN2/EN） | STC8：TH1/TL1 | ESP32 classic：mcpwm_new_operator() | STC8：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-002-cross-api-wiring-motor-S8-2585 |
| 快照 9（电机/执行器） | STC8：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | ESP32 classic：MCPWM0_TIMER0_CFG0_REG | ESP32 classic：mcpwm_new_comparator() | STC8：8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-002-cross-api-wiring-motor-S9-3853 |
| 快照 10（电机/执行器） | STC8：ADC 通道（电流采样，支持型号） | ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | ESP32 classic：mcpwm_new_generator() | STC8：MCU 复位（电机启动电流拉低 5V） | R04-002-cross-api-wiring-motor-S10-3647 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 15656Hz DUTY 40% I 109mA 0x1E` | 电机 PWM/占空比/电流记录模板 | R04-002-V587 |
| V2 | `PWM 13825Hz DUTY 84% I 1713mA 0x93` | 电机 PWM/占空比/电流记录模板 | R04-002-V745 |
| V3 | `PWM 11709Hz DUTY 38% I 2240mA 0x8E` | 电机 PWM/占空比/电流记录模板 | R04-002-V035 |
| V4 | `PWM 8513Hz DUTY 45% I 2928mA 0x39` | 电机 PWM/占空比/电流记录模板 | R04-002-V862 |
| V5 | `PWM 11940Hz DUTY 33% I 2321mA 0xB3` | 电机 PWM/占空比/电流记录模板 | R04-002-V711 |
| V6 | `PWM 1728Hz DUTY 26% I 1134mA 0xB8` | 电机 PWM/占空比/电流记录模板 | R04-002-V162 |
| V7 | `PWM 14021Hz DUTY 69% I 2020mA 0xE1` | 电机 PWM/占空比/电流记录模板 | R04-002-V573 |
| V8 | `PWM 8634Hz DUTY 35% I 354mA 0x61` | 电机 PWM/占空比/电流记录模板 | R04-002-V477 |
| V9 | `PWM 3020Hz DUTY 29% I 503mA 0x4F` | 电机 PWM/占空比/电流记录模板 | R04-002-V522 |
| V10 | `PWM 16754Hz DUTY 88% I 2912mA 0x95` | 电机 PWM/占空比/电流记录模板 | R04-002-V683 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明（R04-002-cross-api-wiring-motor）：适用 ESP32 classic ↔ STC8，主题「MOSFET 栅极驱动与续流（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-api-wiring-003.md)
- [上一轮同类速查表 R03](./r03-cross-api-wiring-002.md)
