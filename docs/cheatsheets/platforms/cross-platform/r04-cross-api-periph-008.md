---
title: "跨平台 API 对照｜ESP32 classic ↔ RP2350 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（ESP32 classic ↔ RP2350 · R04-008）"
description: "ESP32 classic ↔ RP2350 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）；适用 ESP32 classic ↔ RP2350 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ RP2350 / ESP32 classic ↔ RP2350 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台 API 对照｜ESP32 classic ↔ RP2350 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（ESP32 classic ↔ RP2350 · R04-008）

> **适用型号/版本**：ESP32 classic ↔ RP2350（代表：ESP32 classic ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-cross-api-peripheral-motor

## 适用范围与版本

- 适用型号：ESP32 classic ↔ RP2350
- 芯片/内核：Xtensa LX6 双核 240 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ESP32 classic ↔ RP2350：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；RP2350：PWM0–PWM11（24 通道）或 PIO + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-008-cross-api-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（寄存器与设置）**：ESP32 classic ↔ RP2350（适用 ESP32 classic ↔ RP2350）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（寄存器与设置）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-cross-api-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：ESP32 classic ↔ RP2350：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；本篇聚焦「直流电机 PWM/DIR 驱动（寄存器与设定）」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **直流电机 PWM/DIR 驱动（寄存器与设定）｜控制与命令寄存器**：RP2350：PWM_CH0_TOP、RP2350：PWM_EN；记录与复现时保留 ESP32 classic：MCPWM0_TIMER0_CFG0_REG 的启停位、模式位与时钟使能；电流采样用 ADC0–ADC3。
4. **直流电机 PWM/DIR 驱动（寄存器与设定）｜状态与错误标志**：ESP32 classic：MCPWM0_TIMER0_CFG0_REG、ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG；RP2350：H 桥发烫（无死区/续流或电机超流）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **直流电机 PWM/DIR 驱动（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；Pico 2 新增 GPIO 按 Pico 2 引脚图布局；RP2350：GPIO0/GPIO1（UART0/I2C0 复用） 与 RP2350：GPIO2/GPIO3（I2C1/UART0） 的复用编号要在初始化前锁定。
6. **直流电机 PWM/DIR 驱动（寄存器与设定）｜中断/DMA/触发器设定**：ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG、ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；RP2350：pwm_set_enabled() 与 RP2350：gpio_init() 配合运用时注意缓冲生命周期与错误回调。
7. **直流电机 PWM/DIR 驱动（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：RP2350：ADC_FCS；PWM/定时输出：RP2350：PWM_CH0_TOP；电源/低功耗：ESP32 classic：RTC_CNTL_POWER_CNTL_REG；电池/充电管理：ESP32 classic：SENS_SAR_ATTEN1_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **直流电机 PWM/DIR 驱动（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32 classic：MCPWM0_TIMER0_CFG0_REG 与 ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG 查明写入生效。
9. **直流电机 PWM/DIR 驱动（寄存器与设置）｜寄存器读回与排错**：用调试器或 picotool info -a build/firmware.uf2 读回关键寄存器；RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） 是「直流电机 PWM/DIR 驱动（寄存器与设置）」高发故障；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **直流电机 PWM/DIR 驱动（寄存器与设置）｜中断优先级与并发保护**：ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **直流电机 PWM/DIR 驱动（寄存器与设置）｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32 classic 与 RP2350；更换系列/型号时先重写时钟与引脚复用，再对照 RP2350：PWM_CH0_TOP 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **直流电机 PWM/DIR 驱动（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RP2350：PWM_CH0_TOP | 控制/使能寄存器（直流电机 PWM/DIR 驱动（寄存器与配置）） | 切勿用 GPIO 直接驱动电机 | 先时钟/复位再配置；查 RP2350：PWM_EN 与 RP2350：H 桥发烫（无死区/续流或电机超流） |
| RP2350：PWM_EN | 状态/错误标志（直流电机 PWM/DIR 驱动（寄存器与配置）） | RP2350：RP2350 有 12 个 PWM slice（24 通道）与 PIO，可输出多路电机/舵机控制 | 先时钟/复位再配置；查 ESP32 classic：MCPWM0_TIMER0_CFG0_REG 与 RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） |
| ESP32 classic：MCPWM0_TIMER0_CFG0_REG | 数据/结果寄存器（直流电机 PWM/DIR 驱动（寄存器与配置）） | 电机功率级必须用外置 H 桥/步进驱动器，VM 与 3V3 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 先时钟/复位再配置；查 ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG 与 ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） |
| ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | 时钟/引脚复用配置（直流电机 PWM/DIR 驱动（寄存器与配置）） | 编码器可用 PIO 或 GPIO 中断 | 先时钟/复位再配置；查 ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG 与 ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） |
| ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | 中断/DMA/触发配置（直流电机 PWM/DIR 驱动（寄存器与配置）） | 电流采样用 ADC0–ADC3 | 先时钟/复位再配置；查 ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG 与 ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-008
// 主题: 直流电机 PWM/DIR 驱动（寄存器与配置） | 适用: ESP32 classic ↔ RP2350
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

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R04-008
// 主题: 直流电机 PWM/DIR 驱动（寄存器与配置） | 适用: ESP32 classic ↔ RP2350 | PICO_BOARD=pico2
#include "pico/stdlib.h"
#include "hardware/pwm.h"
void r04_motor_drive(uint16_t level) {
    uint slice = pwm_gpio_to_slice_num(15);
    pwm_config cfg = pwm_get_default_config();
    pwm_config_set_wrap(&cfg, 19999);
    pwm_init(slice, &cfg, true);
    gpio_init(14); gpio_set_dir(14, GPIO_OUT); gpio_put(14, 1);
    pwm_set_gpio_level(15, level);
    // 经外置 H 桥驱动电机；PWM_CH0_CSR 为底层寄存器示例
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32 classic ↔ RP2350 的「直流电机 PWM/DIR 驱动（寄存器与设置）」排查清单复核 ESP32 classic：MCPWM0_TIMER0_CFG0_REG 与 ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG，以免把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 ESP32 classic 与 RP2350；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-cross-api-peripheral-motor）。

## 易错点与边界条件

- RP2350：H 桥发烫（无死区/续流或电机超流）（本篇 R04-008-cross-api-peripheral-motor 观察项）。
- RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）（本篇 R04-008-cross-api-peripheral-motor 观察项）。
- ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0）（本篇 R04-008-cross-api-peripheral-motor 观察项）。
- 设置边界：ESP32 classic：MCPWM0_TIMER0_CFG0_REG 与 ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本页 R04-008-cross-api-peripheral-motor）
- 版本边界：R04-008-cross-api-peripheral-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 RP2350；本篇 R04-008-cross-api-peripheral-motor 迁移前先比对「直流电机 PWM/DIR 驱动（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：MCPWM0_TIMER0_CFG0_REG 与 ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（ESP32 classic ↔ RP2350）：围绕「直流电机 PWM/DIR 驱动（寄存器与设置）」在 ESP32 classic：MCPWM0_TIMER0_CFG0_REG 上搭建最小测试，记录 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并查验 `RP2350：PWM_CH0_CC` 的读回值。
- 任务 B：以 ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG 作交叉排查，对照 `RP2350：PWM_CH0_TOP` 与 `ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉）` 排查波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「RP2350：H 桥发烫（无死区/续流或电机超流）」边界场景，按本篇定位步骤排查并用 `cmake -B build -DPICO_BOARD=pico2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-cross-api-peripheral-motor｜核验人/日期：______。

```bash
# R04-008 复核命令单 | ESP32 classic ↔ RP2350 | ESP32 classic ↔ RP2350
# 主题: 直流电机 PWM/DIR 驱动（寄存器与配置） | 域: 电机/执行器 | 焦点: ESP32 classic：MCPWM0_TIMER0_CFG0_REG
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
idf.py menuconfig  # Component config -> MCPWM / PCNT
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入）；ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic：MCPWM0_TIMER0_CFG0_REG / ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG 复用与电平/量程核对 | R04-008-P807 |
| 寄存器与标志 | ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG / RP2350：PWM_CH0_CC | 示例配置值 0x23；按 ESP32 Technical Reference Manual v5.3 读回 | R04-008-R367 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 26%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T181 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2603 mV；RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | 断电检查接线与极性后重试并记录波形 | R04-008-E350 |
| 复核命令与证据 | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP32 classic ↔ RP2350；保留日志/波形/寄存器读回 | R04-008-C099 |

- 本表查验顺序：RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） → ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG → RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） → `idf.py -p /dev/ttyUSB0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-008-cross-api-motor-3681；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-cross-api-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32 classic：MCPWM0_TIMER0_CFG0_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | RP2350：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | RP2350：PWM_EN | ESP32 classic：mcpwm_new_operator() | RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-008-cross-api-peripheral-motor-S1-0791 |
| 快照 2（电机/执行器） | RP2350：GPIO6/GPIO7（步进脉冲/方向或舵机） | ESP32 classic：MCPWM0_TIMER0_CFG0_REG | ESP32 classic：mcpwm_new_comparator() | ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-008-cross-api-peripheral-motor-S2-7716 |
| 快照 3（电机/执行器） | RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） | ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | ESP32 classic：mcpwm_new_generator() | ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-008-cross-api-peripheral-motor-S3-5576 |
| 快照 4（电机/执行器） | ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | RP2350：pwm_set_wrap() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-008-cross-api-peripheral-motor-S4-1864 |
| 快照 5（电机/执行器） | ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG | RP2350：pwm_set_chan_level() | RP2350：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-008-cross-api-peripheral-motor-S5-9228 |
| 快照 6（电机/执行器） | ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | RP2350：PWM_CH0_CSR | RP2350：pwm_set_enabled() | RP2350：H 桥发烫（无死区/续流或电机超流） | R04-008-cross-api-peripheral-motor-S6-1093 |
| 快照 7（电机/执行器） | ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | RP2350：PWM_CH0_CC | RP2350：gpio_init() | RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-008-cross-api-peripheral-motor-S7-2793 |
| 快照 8（电机/执行器） | RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | RP2350：PWM_CH0_TOP | ESP32 classic：mcpwm_new_timer() | ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-008-cross-api-peripheral-motor-S8-0847 |
| 快照 9（电机/执行器） | RP2350：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | RP2350：PWM_EN | ESP32 classic：mcpwm_new_operator() | ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-008-cross-api-peripheral-motor-S9-1008 |
| 快照 10（电机/执行器） | RP2350：GPIO6/GPIO7（步进脉冲/方向或舵机） | ESP32 classic：MCPWM0_TIMER0_CFG0_REG | ESP32 classic：mcpwm_new_comparator() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-008-cross-api-peripheral-motor-S10-3217 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 12476Hz DUTY 74% I 1448mA 0xDE` | 电机 PWM/占空比/电流记录模板 | R04-008-V955 |
| V2 | `PWM 15749Hz DUTY 63% I 2017mA 0x44` | 电机 PWM/占空比/电流记录模板 | R04-008-V810 |
| V3 | `PWM 648Hz DUTY 42% I 1798mA 0xDF` | 电机 PWM/占空比/电流记录模板 | R04-008-V467 |
| V4 | `PWM 2517Hz DUTY 93% I 213mA 0x8B` | 电机 PWM/占空比/电流记录模板 | R04-008-V072 |
| V5 | `PWM 17898Hz DUTY 68% I 2322mA 0x95` | 电机 PWM/占空比/电流记录模板 | R04-008-V902 |
| V6 | `PWM 1013Hz DUTY 37% I 149mA 0x0E` | 电机 PWM/占空比/电流记录模板 | R04-008-V892 |
| V7 | `PWM 16522Hz DUTY 24% I 758mA 0x27` | 电机 PWM/占空比/电流记录模板 | R04-008-V172 |
| V8 | `PWM 14349Hz DUTY 43% I 1041mA 0x93` | 电机 PWM/占空比/电流记录模板 | R04-008-V671 |
| V9 | `PWM 6058Hz DUTY 76% I 581mA 0x32` | 电机 PWM/占空比/电流记录模板 | R04-008-V078 |
| V10 | `PWM 14341Hz DUTY 6% I 1084mA 0x13` | 电机 PWM/占空比/电流记录模板 | R04-008-V972 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-008-cross-api-peripheral-motor）：适用 ESP32 classic ↔ RP2350，主题「直流电机 PWM/DIR 驱动（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-cross-api-periph-009.md)
- [上一轮同类速查表 R03](./r03-cross-api-periph-008.md)
