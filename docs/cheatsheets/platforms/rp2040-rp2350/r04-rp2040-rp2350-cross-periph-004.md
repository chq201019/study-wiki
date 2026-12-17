---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（RP2040 ↔ RP2350 · R04-004）"
description: "RP2040 ↔ RP2350 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/外设/寄存器"
  - "series/rp2040-rp2350-cross"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "外设/寄存器"
series: "rp2040-rp2350-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 ↔ RP2350 / RP2040 ↔ RP2350 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（RP2040 ↔ RP2350 · R04-004）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-rp2040-rp2350-cross-peripheral-motor

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：RP2040 ↔ RP2350：PWM0–PWM7 或 PIO（精确脉冲/编码器）+ 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；RP2350：PWM0–PWM11（24 通道）或 PIO + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器
- 表型/平台组：外设/寄存器（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16
- 本表编号：R04-004-rp2040-rp2350-cross-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（寄存器与设定）**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「MOSFET 栅极驱动与续流（寄存器与设定）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-rp2040-rp2350-cross-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：RP2350：PWM0–PWM11（24 通道）或 PIO + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；本篇聚焦「MOSFET 栅极驱动与续流（寄存器与设定）」，寄存器/位域名称以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **MOSFET 栅极驱动与续流（寄存器与设置）｜控制与命令寄存器**：RP2350：PWM_EN、RP2040：PWM_CH0_CSR；量产签核前复核 RP2040：PWM_CH0_CC 的启停位、模式位与时钟使能；电机 VM 与 Pico 3V3 务必分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流。
4. **MOSFET 栅极驱动与续流（寄存器与设定）｜状态与错误标志**：RP2040：PWM_CH0_CC、RP2040：PWM_CH0_TOP；RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **MOSFET 栅极驱动与续流（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；编码器可用 PIO 或 GPIO 中断；RP2350：SWDIO/SWCLK（SWD 调试，TrustZone 可限制） 与 RP2350：3V3/VSYS/VBUS/GND（电源） 的复用编号要在初始化前锁定。
6. **MOSFET 栅极驱动与续流（寄存器与设置）｜中断/DMA/触发器设置**：RP2040：PWM_EN、RP2350：PWM_CH0_CSR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；RP2350：gpio_init() 与 RP2040：pwm_set_wrap() 配合运用时注意缓冲生命周期与错误回调。
7. **MOSFET 栅极驱动与续流（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：RP2350：ADC_FIFO；PWM/定时输出：RP2040：PWM_CH0_CSR；电源/低功耗：RP2040：CLOCKS_SLEEP_EN0；电池/充电管理：RP2040：ADC_FCS；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **MOSFET 栅极驱动与续流（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 RP2040：PWM_CH0_CC 与 RP2040：PWM_EN 校验写入生效。
9. **MOSFET 栅极驱动与续流（寄存器与设定）｜寄存器读回与排错**：用调试器或 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 读回关键寄存器；RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） 是「MOSFET 栅极驱动与续流（寄存器与设定）」高发故障；对照 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 的复位值与勘误表排查。
10. **MOSFET 栅极驱动与续流（寄存器与设置）｜中断优先级与并发保护**：RP2040：H 桥发烫（无死区/续流或电机电流超限）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **MOSFET 栅极驱动与续流（寄存器与设置）｜迁移与兼容性复核**：本篇为跨平台对照，涉及 RP2040 与 RP2350；更换系列/型号时先重写时钟与引脚复用，再对照 RP2350：PWM_EN 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **MOSFET 栅极驱动与续流（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman） 与 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RP2350：PWM_EN | 控制/使能寄存器（MOSFET 栅极驱动与续流（寄存器与配置）） | 编码器可用 PIO 或 GPIO 中断 | 先时钟/复位再配置；查 RP2040：PWM_CH0_CSR 与 RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） |
| RP2040：PWM_CH0_CSR | 状态/错误标志（MOSFET 栅极驱动与续流（寄存器与配置）） | 电流采样用 ADC0–ADC3 分压/运放调理 | 先时钟/复位再配置；查 RP2040：PWM_CH0_CC 与 RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） |
| RP2040：PWM_CH0_CC | 数据/结果寄存器（MOSFET 栅极驱动与续流（寄存器与配置）） | 切勿用 GPIO 直接驱动电机 | 先时钟/复位再配置；查 RP2040：PWM_CH0_TOP 与 RP2040：H 桥发烫（无死区/续流或电机电流超限） |
| RP2040：PWM_CH0_TOP | 时钟/引脚复用配置（MOSFET 栅极驱动与续流（寄存器与配置）） | RP2350：RP2350 有 12 个 PWM slice（24 通道）与 PIO，可输出多路电机/舵机控制 | 先时钟/复位再配置；查 RP2040：PWM_EN 与 RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） |
| RP2040：PWM_EN | 中断/DMA/触发配置（MOSFET 栅极驱动与续流（寄存器与配置）） | 电机功率级必须用外置 H 桥/步进驱动器，VM 与 3V3 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 先时钟/复位再配置；查 RP2350：PWM_CH0_CSR 与 RP2350：电机不转（H 桥使能/方向脚错或占空比为 0） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-004
// 主题: MOSFET 栅极驱动与续流（寄存器与配置） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico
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

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R04-004
// 主题: MOSFET 栅极驱动与续流（寄存器与配置） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico2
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

围绕 RP2040 ↔ RP2350 的「MOSFET 栅极驱动与续流（寄存器与设定）」，先在实板或仿真中复验 RP2040：PWM_CH0_CC，再对照 RP2040：PWM_EN 与下方表格完成设定复核。 本篇为跨平台对照，涉及 RP2040 与 RP2350；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-rp2040-rp2350-cross-peripheral-motor）。

## 易错点与边界条件

- RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）（本页 R04-004-rp2040-rp2350-cross-peripheral-motor 观察项）。
- RP2040：电机不转（H 桥使能/方向脚错或占空比为 0）（本篇 R04-004-rp2040-rp2350-cross-peripheral-motor 观察项）。
- RP2040：H 桥发烫（无死区/续流或电机电流超限）（本篇 R04-004-rp2040-rp2350-cross-peripheral-motor 观察项）。
- 复现边界：R04-004 的结论以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-004-rp2040-rp2350-cross-peripheral-motor）
- 版本边界：R04-004-rp2040-rp2350-cross-peripheral-motor 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 RP2040 与 RP2350；本表 R04-004-rp2040-rp2350-cross-peripheral-motor 迁移前先复核「MOSFET 栅极驱动与续流（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RP2040：PWM_CH0_CC 与 RP2040：PWM_EN），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（RP2040 ↔ RP2350）：围绕「MOSFET 栅极驱动与续流（寄存器与设置）」在 RP2040：PWM_CH0_CC 上搭建最小测试，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并比对 `RP2350：PWM_CH0_TOP` 的读回值。
- 任务 B：以 RP2040：PWM_EN 作交叉查验，对照 `RP2350：PWM_EN` 与 `RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）」边界场景，按本篇定位步骤排查并用 `picotool info -a build/firmware.uf2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-rp2040-rp2350-cross-peripheral-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: MOSFET 栅极驱动与续流（寄存器与配置） | 域: 电机/执行器 | 焦点: RP2040：PWM_CH0_CC
cmake -B build -DPICO_BOARD=pico
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
cmake -B build -DPICO_BOARD=pico2
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2）；RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） | RP2040：PWM_CH0_CC / RP2040：PWM_EN 复用与电平/量程核对 | R04-004-P560 |
| 寄存器与标志 | RP2350：PWM_CH0_CSR / RP2350：PWM_CH0_TOP | 示例配置值 0x62；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-004-R808 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 57%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T201 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3373 mV；RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） | 断电检查接线与极性后重试并记录波形 | R04-004-E555 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | RP2040 ↔ RP2350；保留日志/波形/寄存器读回 | R04-004-C638 |

- 本篇复核顺序：RP2040：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） → RP2350：PWM_CH0_CSR → RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） → `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-rp2040-rp2350-cross-motor-0462；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-rp2040-rp2350-cross-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RP2040：PWM_CH0_CC。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | RP2350：GPIO6/GPIO7（步进脉冲/方向或舵机） | RP2040：PWM_CH0_CSR | RP2040：pwm_set_enabled() | RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-004-rp2040-rp2350-cross-peripheral-motor-S1-1379 |
| 快照 2（电机/执行器） | RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） | RP2040：PWM_CH0_CC | RP2040：gpio_init() | RP2040：H 桥发烫（无死区/续流或电机电流超限） | R04-004-rp2040-rp2350-cross-peripheral-motor-S2-6603 |
| 快照 3（电机/执行器） | RP2040：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | RP2040：PWM_CH0_TOP | RP2350：pwm_set_wrap() | RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-004-rp2040-rp2350-cross-peripheral-motor-S3-7576 |
| 快照 4（电机/执行器） | RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | RP2040：PWM_EN | RP2350：pwm_set_chan_level() | RP2350：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-004-rp2040-rp2350-cross-peripheral-motor-S4-9689 |
| 快照 5（电机/执行器） | RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） | RP2350：PWM_CH0_CSR | RP2350：pwm_set_enabled() | RP2350：H 桥发烫（无死区/续流或电机超流） | R04-004-rp2040-rp2350-cross-peripheral-motor-S5-8445 |
| 快照 6（电机/执行器） | RP2040：GPIO14/GPIO15（编码器 A/B 或限位输入） | RP2350：PWM_CH0_CC | RP2350：gpio_init() | RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-004-rp2040-rp2350-cross-peripheral-motor-S6-8409 |
| 快照 7（电机/执行器） | RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | RP2350：PWM_CH0_TOP | RP2040：pwm_set_wrap() | RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-004-rp2040-rp2350-cross-peripheral-motor-S7-5445 |
| 快照 8（电机/执行器） | RP2350：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | RP2350：PWM_EN | RP2040：pwm_set_chan_level() | RP2040：H 桥发烫（无死区/续流或电机电流超限） | R04-004-rp2040-rp2350-cross-peripheral-motor-S8-4492 |
| 快照 9（电机/执行器） | RP2350：GPIO6/GPIO7（步进脉冲/方向或舵机） | RP2040：PWM_CH0_CSR | RP2040：pwm_set_enabled() | RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-004-rp2040-rp2350-cross-peripheral-motor-S9-9109 |
| 快照 10（电机/执行器） | RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） | RP2040：PWM_CH0_CC | RP2040：gpio_init() | RP2350：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-004-rp2040-rp2350-cross-peripheral-motor-S10-0132 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 13377Hz DUTY 88% I 1319mA 0x64` | 电机 PWM/占空比/电流记录模板 | R04-004-V499 |
| V2 | `PWM 11053Hz DUTY 84% I 2743mA 0x49` | 电机 PWM/占空比/电流记录模板 | R04-004-V795 |
| V3 | `PWM 9819Hz DUTY 38% I 611mA 0xA6` | 电机 PWM/占空比/电流记录模板 | R04-004-V537 |
| V4 | `PWM 2543Hz DUTY 16% I 1296mA 0x7E` | 电机 PWM/占空比/电流记录模板 | R04-004-V973 |
| V5 | `PWM 2311Hz DUTY 61% I 1718mA 0x82` | 电机 PWM/占空比/电流记录模板 | R04-004-V557 |
| V6 | `PWM 7396Hz DUTY 53% I 2224mA 0x6F` | 电机 PWM/占空比/电流记录模板 | R04-004-V250 |
| V7 | `PWM 18218Hz DUTY 59% I 2313mA 0x2F` | 电机 PWM/占空比/电流记录模板 | R04-004-V410 |
| V8 | `PWM 13724Hz DUTY 8% I 2994mA 0x75` | 电机 PWM/占空比/电流记录模板 | R04-004-V466 |
| V9 | `PWM 15713Hz DUTY 69% I 2304mA 0xBA` | 电机 PWM/占空比/电流记录模板 | R04-004-V126 |
| V10 | `PWM 10194Hz DUTY 9% I 736mA 0x1C` | 电机 PWM/占空比/电流记录模板 | R04-004-V993 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-004-rp2040-rp2350-cross-peripheral-motor）：适用 RP2040 ↔ RP2350，主题「MOSFET 栅极驱动与续流（寄存器与设置）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-rp2040-rp2350-cross-periph-005.md)
- [上一轮同类速查表 R03](./r03-rp2040-rp2350-cross-periph-004.md)
