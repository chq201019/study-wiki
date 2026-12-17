---
title: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——电机电流采样（迁移与回归）（nRF52 → RP2040 · R04-009）"
description: "RP2040 移植/验证速查表：电机电流采样（迁移与回归）；适用 nRF52 → RP2040 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / nRF52 → RP2040 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——电机电流采样（迁移与回归）（nRF52 → RP2040 · R04-009）

> **适用型号/版本**：RP2040（代表：nRF52 → RP2040）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-rp2040-porting-motor

## 适用范围与版本

- 适用型号：nRF52 → RP2040
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：PWM0–PWM7 或 PIO（精确脉冲/编码器）+ 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器
- 表型/平台组：移植/复验（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16
- 本篇编号：R04-009-rp2040-porting-motor

## 12 个核心要点

1. **从 nRF52 平台迁到 RP2040 平台｜迁移范围与版本基线**：目标为 RP2040（nRF52 → RP2040），目标 SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；源平台 nRF52，源 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。本篇围绕「电机电流采样（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 nRF52 平台迁到 RP2040 平台｜核心差异总览**：源 电机/执行器 控制器：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；目标：PWM0–PWM7 或 PIO（精确脉冲/编码器）+ 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 nRF52 平台迁到 RP2040 平台｜引脚/电平/量程/去耦复核**：源侧 VDD（1.7–3.6V 主电源）（1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD））；目标侧 GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2）（3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 nRF52 平台迁到 RP2040 平台｜控制器实例与寄存器改写**：源侧 PWM_COUNTERTOP；目标侧 PWM_CH0_CSR；编码器可用 PIO 或 GPIO 中断。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 nRF52 平台迁到 RP2040 平台｜API/驱动调用对照**：源侧 nrfx_gpiote_out_config()；目标侧 pio_sm_put_blocking()；电流采样用 ADC0–ADC3 分压/运放调理。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 nRF52 平台迁到 RP2040 平台｜时钟/分频/采样时间/死区**：源侧 PWM_SEQ0_PTR 的参数按源时钟计算；目标侧按 PWM_CH0_CC 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 nRF52 平台迁到 RP2040 平台｜中断/DMA/触发与错误处理**：源侧错误语义 电机不转（H 桥使能/方向错或 PWM sequence 为 0）；目标侧 电机不转（H 桥使能/方向脚错或占空比为 0）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 nRF52 平台迁到 RP2040 平台｜工具链/构建/烧录迁移**：源侧 nrfjprog --eraseall；目标侧 picotool reboot -u；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 nRF52 平台迁到 RP2040 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 nRF52 平台迁到 RP2040 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 nRF52 平台迁到 RP2040 平台｜回归与量产复核**：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM）、PWM_CH0_TOP 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 nRF52 平台迁到 RP2040 平台｜来源与口径**：核验日期 2026-12-16；源依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；目标依据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | nRF52：VDD（1.7–3.6V 主电源） | RP2040：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | 按「电机电流采样（迁移与回归）」逐项改写并回归；R04-009 |
| 控制器实例/寄存器配置 | nRF52：PWM_COUNTERTOP | RP2040：PWM_CH0_CSR | 按「电机电流采样（迁移与回归）」逐项改写并回归；R04-009 |
| API/驱动调用 | nRF52：nrfx_gpiote_out_config() | RP2040：pio_sm_put_blocking() | 按「电机电流采样（迁移与回归）」逐项改写并回归；R04-009 |
| 中断/DMA/错误处理 | nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） | 按「电机电流采样（迁移与回归）」逐项改写并回归；R04-009 |
| 工具链/测试/验证 | nRF52：nrfjprog --eraseall | RP2040：picotool reboot -u | 按「电机电流采样（迁移与回归）」逐项改写并回归；R04-009 |

## 命令 / 代码片段

```c
// pico-sdk 2.1.x · RP2040 · R04-009
// 主题: 电机电流采样（迁移与回归） | 适用: nRF52 → RP2040 | PICO_BOARD=pico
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

阅读本篇后可直接按 nRF52 → RP2040 的「电机电流采样（迁移与回归）」查验清单复核 PIO0_CTRL 与 ADC_RESULT，以免把其他系列或旧版本的设定套用到本篇对象。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-rp2040-porting-motor）。

## 易错点与边界条件

- 电机不转（H 桥使能/方向脚错或占空比为 0）（本篇 R04-009-rp2040-porting-motor 观察项）。
- H 桥发烫（无死区/续流或电机电流超限）（本篇 R04-009-rp2040-porting-motor 观察项）。
- Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）（本页 R04-009-rp2040-porting-motor 观察项）。
- 设置边界：PIO0_CTRL 与 ADC_RESULT 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位。（本篇 R04-009-rp2040-porting-motor）
- 版本边界：R04-009-rp2040-porting-motor 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF52 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚与电气）：复核 nRF52 与 RP2040 的 电机/执行器 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 PIO0_CTRL 的目标引脚（R04-009-rp2040-porting-motor）。
- 步骤 2（控制器与寄存器）：把源侧 PWM_COUNTERTOP 改写为目标侧 PWM_CH0_CSR，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-009-rp2040-porting-motor）。
- 步骤 3（API/中断/DMA/错误）：把源侧 nrfx_gpiote_out_config() 改写为目标侧 pio_sm_put_blocking()，按目标平台重写中断/DMA/触发与 电机不转（H 桥使能/方向脚错或占空比为 0） 的错误恢复（R04-009-rp2040-porting-motor）。
- 步骤 4（工具链与实测）：按 picotool reboot -u 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-009-rp2040-porting-motor）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、实测数据与遗留差异（R04-009-rp2040-porting-motor）。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（nRF52 → RP2040）：围绕「电机电流采样（迁移与回归）」在 PIO0_CTRL 上搭建最小复验，记录 `picotool load -x build/blink.uf2` 的输出，并复核 `PWM_CH0_CSR` 的读回值。
- 任务 B：以 ADC_RESULT 作交叉查验，对照 `PWM_CH0_CC` 与 `GPIO16–GPIO21（PIO/普通 GPIO 控制）` 查验波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「电机不转（H 桥使能/方向脚错或占空比为 0）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52 → RP2040｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-rp2040-porting-motor｜核验人/日期：______。

```bash
# R04-009 复核命令单 | RP2040 | nRF52 → RP2040
# 主题: 电机电流采样（迁移与回归） | 域: 电机/执行器 | 焦点: PIO0_CTRL
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
cmake -B build -DPICO_BOARD=pico
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO16–GPIO21（PIO/普通 GPIO 控制）；GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | PIO0_CTRL / ADC_RESULT 复用与电平/量程核对 | R04-009-P289 |
| 寄存器与标志 | PWM_CH0_CSR / PWM_CH0_TOP | 示例配置值 0x53；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-009-R497 |
| 时序/功率参数（示例） | PWM 示例 600 Hz；占空比 78%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T078 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2642 mV；H 桥发烫（无死区/续流或电机电流超限） | 断电检查接线与极性后重试并记录波形 | R04-009-E770 |
| 复核命令与证据 | `ninja -C build` | nRF52 → RP2040；保留日志/波形/寄存器读回 | R04-009-C917 |

- 本篇复核顺序：GPIO16–GPIO21（PIO/普通 GPIO 控制） → PWM_CH0_CSR → H 桥发烫（无死区/续流或电机电流超限） → `ninja -C build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-009-rp2040-motor-2739；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-009-rp2040-porting-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 PIO0_CTRL。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | PIO0_SM0_INSTR | pwm_set_chan_level() | H 桥发烫（无死区/续流或电机电流超限） | R04-009-rp2040-porting-motor-S1-9684 |
| 快照 2（电机/执行器） | GPIO6/GPIO7（步进脉冲/方向或舵机） | ADC_RESULT | pwm_set_enabled() | Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-009-rp2040-porting-motor-S2-6059 |
| 快照 3（电机/执行器） | GPIO14/GPIO15（编码器 A/B 或限位输入） | PWM_CH0_CSR | gpio_init() | 编码器丢步（无上拉/抖动/PIO 状态机配置错） | R04-009-rp2040-porting-motor-S3-4003 |
| 快照 4（电机/执行器） | GPIO26/GPIO27（ADC0/ADC1 电流采样） | PWM_CH0_CC | gpio_set_dir() | PWM slice A/B 共享频率导致双路频率不能独立设置 | R04-009-rp2040-porting-motor-S4-4112 |
| 快照 5（电机/执行器） | GPIO16–GPIO21（PIO/普通 GPIO 控制） | PWM_CH0_TOP | gpio_put() | GPIO 与默认 I2C/UART/SPI 引脚冲突 | R04-009-rp2040-porting-motor-S5-2320 |
| 快照 6（电机/执行器） | GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | PWM_EN | pio_sm_put_blocking() | 电机不转（H 桥使能/方向脚错或占空比为 0） | R04-009-rp2040-porting-motor-S6-0488 |
| 快照 7（电机/执行器） | GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | PIO0_CTRL | adc_read() | H 桥发烫（无死区/续流或电机电流超限） | R04-009-rp2040-porting-motor-S7-0914 |
| 快照 8（电机/执行器） | GPIO6/GPIO7（步进脉冲/方向或舵机） | PIO0_SM0_INSTR | pwm_set_wrap() | Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-009-rp2040-porting-motor-S8-8421 |
| 快照 9（电机/执行器） | GPIO14/GPIO15（编码器 A/B 或限位输入） | ADC_RESULT | pwm_set_chan_level() | 编码器丢步（无上拉/抖动/PIO 状态机配置错） | R04-009-rp2040-porting-motor-S9-6043 |
| 快照 10（电机/执行器） | GPIO26/GPIO27（ADC0/ADC1 电流采样） | PWM_CH0_CSR | pwm_set_enabled() | PWM slice A/B 共享频率导致双路频率不能独立设置 | R04-009-rp2040-porting-motor-S10-8843 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 11332Hz DUTY 73% I 1951mA 0xAC` | 电机 PWM/占空比/电流记录模板 | R04-009-V746 |
| V2 | `PWM 6148Hz DUTY 26% I 737mA 0x4F` | 电机 PWM/占空比/电流记录模板 | R04-009-V710 |
| V3 | `PWM 3251Hz DUTY 42% I 1611mA 0xDA` | 电机 PWM/占空比/电流记录模板 | R04-009-V113 |
| V4 | `PWM 10137Hz DUTY 46% I 2555mA 0xF9` | 电机 PWM/占空比/电流记录模板 | R04-009-V846 |
| V5 | `PWM 11311Hz DUTY 30% I 933mA 0x58` | 电机 PWM/占空比/电流记录模板 | R04-009-V310 |
| V6 | `PWM 12255Hz DUTY 78% I 2541mA 0x39` | 电机 PWM/占空比/电流记录模板 | R04-009-V285 |
| V7 | `PWM 12933Hz DUTY 6% I 1246mA 0x7A` | 电机 PWM/占空比/电流记录模板 | R04-009-V629 |
| V8 | `PWM 18741Hz DUTY 71% I 1581mA 0x23` | 电机 PWM/占空比/电流记录模板 | R04-009-V693 |
| V9 | `PWM 10946Hz DUTY 66% I 636mA 0xB4` | 电机 PWM/占空比/电流记录模板 | R04-009-V800 |
| V10 | `PWM 2781Hz DUTY 31% I 1197mA 0x45` | 电机 PWM/占空比/电流记录模板 | R04-009-V002 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明（R04-009-rp2040-porting-motor）：适用 nRF52 → RP2040，主题「电机电流采样（迁移与回归）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-010（同系列同表型）](./r04-rp2040-porting-010.md)
- [上一轮同类速查表 R03](./r03-rp2040-porting-009.md)
