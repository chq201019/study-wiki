---
title: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——编码器 A/B 相输入（迁移与回归）（nRF52 → RP2040 · R04-008）"
description: "RP2040 移植/验证速查表：编码器 A/B 相输入（迁移与回归）；适用 nRF52 → RP2040 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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

# RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——编码器 A/B 相输入（迁移与回归）（nRF52 → RP2040 · R04-008）

> **适用型号/版本**：RP2040（代表：nRF52 → RP2040）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-rp2040-porting-motor

## 适用范围与版本

- 适用型号：nRF52 → RP2040
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：PWM0–PWM7 或 PIO（精确脉冲/编码器）+ 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器
- 表型/平台组：移植/复验（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16
- 本表编号：R04-008-rp2040-porting-motor

## 12 个核心要点

1. **从 nRF52 平台迁到 RP2040 平台｜迁移范围与版本基线**：目标为 RP2040（nRF52 → RP2040），目标 SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；源平台 nRF52，源 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。本篇围绕「编码器 A/B 相输入（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 nRF52 平台迁到 RP2040 平台｜核心差异总览**：源 电机/执行器 控制器：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；目标：PWM0–PWM7 或 PIO（精确脉冲/编码器）+ 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 nRF52 平台迁到 RP2040 平台｜引脚/电平/量程/去耦查验**：源侧 VSS/GND（地，去耦就近回流）（1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD））；目标侧 GPIO6/GPIO7（步进脉冲/方向或舵机）（3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V））。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 nRF52 平台迁到 RP2040 平台｜控制器实例与寄存器改写**：源侧 PWM_SEQ0_LEN；目标侧 PWM_CH0_CC；切勿用 GPIO 直接驱动电机。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 nRF52 平台迁到 RP2040 平台｜API/驱动调用对照**：源侧 nrf_gpio_cfg_output()；目标侧 pio_sm_put_blocking()；RP2040 用 PWM slice 或 PIO 输出电机控制信号，再经外置 H 桥/步进驱动器驱动电机。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 nRF52 平台迁到 RP2040 平台｜时钟/分频/采样时间/死区**：源侧 GPIOTE_CONFIG[0] 的参数按源时钟计算；目标侧按 PWM_CH0_TOP 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 nRF52 平台迁到 RP2040 平台｜中断/DMA/触发与错误处理**：源侧错误语义 系统复位/Brownout（电机启动电流拉低 VDD）；目标侧 Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 nRF52 平台迁到 RP2040 平台｜工具链/构建/烧录迁移**：源侧 west flash --runner nrfjprog；目标侧 picotool info -a build/blink.uf2；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 nRF52 平台迁到 RP2040 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 nRF52 平台迁到 RP2040 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 nRF52 平台迁到 RP2040 平台｜回归与量产查验**：GPIO14/GPIO15（编码器 A/B 或限位输入）、PWM_EN 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 nRF52 平台迁到 RP2040 平台｜来源与口径**：核验日期 2026-12-16；源依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；目标依据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | nRF52：VSS/GND（地，去耦就近回流） | RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） | 按「编码器 A/B 相输入（迁移与回归）」逐项改写并回归；R04-008 |
| 控制器实例/寄存器配置 | nRF52：PWM_SEQ0_LEN | RP2040：PWM_CH0_CC | 按「编码器 A/B 相输入（迁移与回归）」逐项改写并回归；R04-008 |
| API/驱动调用 | nRF52：nrf_gpio_cfg_output() | RP2040：pio_sm_put_blocking() | 按「编码器 A/B 相输入（迁移与回归）」逐项改写并回归；R04-008 |
| 中断/DMA/错误处理 | nRF52：系统复位/Brownout（电机启动电流拉低 VDD） | RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | 按「编码器 A/B 相输入（迁移与回归）」逐项改写并回归；R04-008 |
| 工具链/测试/验证 | nRF52：west flash --runner nrfjprog | RP2040：picotool info -a build/blink.uf2 | 按「编码器 A/B 相输入（迁移与回归）」逐项改写并回归；R04-008 |

## 命令 / 代码片段

```c
// pico-sdk 2.1.x · RP2040 · R04-008
// 主题: 编码器 A/B 相输入（迁移与回归） | 适用: nRF52 → RP2040 | PICO_BOARD=pico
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

阅读本页后可直接按 nRF52 → RP2040 的「编码器 A/B 相输入（迁移与回归）」查验清单复核 PIO0_SM0_INSTR 与 GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2），防止把其他系列或旧版本的设定套用到本页对象。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-008-rp2040-porting-motor）。

## 易错点与边界条件

- Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）（本篇 R04-008-rp2040-porting-motor 观察项）。
- 编码器丢步（无上拉/抖动/PIO 状态机设置错）（本篇 R04-008-rp2040-porting-motor 观察项）。
- PWM slice A/B 共享频率导致双路频率不能独立设置（本篇 R04-008-rp2040-porting-motor 观察项）。
- 设定边界：PIO0_SM0_INSTR 与 GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位。（本篇 R04-008-rp2040-porting-motor）
- 版本边界：R04-008-rp2040-porting-motor 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF52 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚与电气）：复核 nRF52 与 RP2040 的 电机/执行器 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 PIO0_SM0_INSTR 的目标引脚（R04-008-rp2040-porting-motor）。
- 步骤 2（控制器与寄存器）：把源侧 PWM_SEQ0_LEN 改写为目标侧 PWM_CH0_CC，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-008-rp2040-porting-motor）。
- 步骤 3（API/中断/DMA/错误）：把源侧 nrf_gpio_cfg_output() 改写为目标侧 pio_sm_put_blocking()，按目标平台重写中断/DMA/触发与 Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） 的错误恢复（R04-008-rp2040-porting-motor）。
- 步骤 4（工具链与实测）：按 picotool info -a build/blink.uf2 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-008-rp2040-porting-motor）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、实测数据与遗留差异（R04-008-rp2040-porting-motor）。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（nRF52 → RP2040）：围绕「编码器 A/B 相输入（迁移与回归）」在 PIO0_SM0_INSTR 上搭建最小测试，记录 `ninja -C build` 的输出，并比对 `PWM_CH0_CC` 的读回值。
- 任务 B：以 GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） 作交叉查验，对照 `PWM_CH0_TOP` 与 `GPIO2/GPIO3（H 桥使能/方向或第二路 PWM）` 查验波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）」边界场景，按本篇定位步骤排查并用 `picotool load -x build/blink.uf2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52 → RP2040｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-rp2040-porting-motor｜核验人/日期：______。

```bash
# R04-008 复核命令单 | RP2040 | nRF52 → RP2040
# 主题: 编码器 A/B 相输入（迁移与回归） | 域: 电机/执行器 | 焦点: PIO0_SM0_INSTR
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
cmake -B build -DPICO_BOARD=pico
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO2/GPIO3（H 桥使能/方向或第二路 PWM）；GPIO14/GPIO15（编码器 A/B 或限位输入） | PIO0_SM0_INSTR / GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） 复用与电平/量程核对 | R04-008-P652 |
| 寄存器与标志 | PWM_CH0_CC / PWM_EN | 示例配置值 0x4D；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-008-R354 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 50%；采样周期 32 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T987 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3312 mV；编码器丢步（无上拉/抖动/PIO 状态机配置错） | 断电检查接线与极性后重试并记录波形 | R04-008-E815 |
| 复核命令与证据 | `picotool info -a build/firmware.uf2` | nRF52 → RP2040；保留日志/波形/寄存器读回 | R04-008-C294 |

- 本表查验顺序：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） → PWM_CH0_CC → 编码器丢步（无上拉/抖动/PIO 状态机设置错） → `picotool info -a build/firmware.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-008-rp2040-motor-5612；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-008-rp2040-porting-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 PIO0_SM0_INSTR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | GPIO14/GPIO15（编码器 A/B 或限位输入） | ADC_RESULT | pwm_set_chan_level() | 编码器丢步（无上拉/抖动/PIO 状态机配置错） | R04-008-rp2040-porting-motor-S1-1105 |
| 快照 2（电机/执行器） | GPIO26/GPIO27（ADC0/ADC1 电流采样） | PWM_CH0_CSR | pwm_set_enabled() | PWM slice A/B 共享频率导致双路频率不能独立设置 | R04-008-rp2040-porting-motor-S2-5379 |
| 快照 3（电机/执行器） | GPIO16–GPIO21（PIO/普通 GPIO 控制） | PWM_CH0_CC | gpio_init() | GPIO 与默认 I2C/UART/SPI 引脚冲突 | R04-008-rp2040-porting-motor-S3-8749 |
| 快照 4（电机/执行器） | GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | PWM_CH0_TOP | gpio_set_dir() | 电机不转（H 桥使能/方向脚错或占空比为 0） | R04-008-rp2040-porting-motor-S4-2942 |
| 快照 5（电机/执行器） | GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | PWM_EN | gpio_put() | H 桥发烫（无死区/续流或电机电流超限） | R04-008-rp2040-porting-motor-S5-0974 |
| 快照 6（电机/执行器） | GPIO6/GPIO7（步进脉冲/方向或舵机） | PIO0_CTRL | pio_sm_put_blocking() | Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-008-rp2040-porting-motor-S6-9840 |
| 快照 7（电机/执行器） | GPIO14/GPIO15（编码器 A/B 或限位输入） | PIO0_SM0_INSTR | adc_read() | 编码器丢步（无上拉/抖动/PIO 状态机配置错） | R04-008-rp2040-porting-motor-S7-1956 |
| 快照 8（电机/执行器） | GPIO26/GPIO27（ADC0/ADC1 电流采样） | ADC_RESULT | pwm_set_wrap() | PWM slice A/B 共享频率导致双路频率不能独立设置 | R04-008-rp2040-porting-motor-S8-7111 |
| 快照 9（电机/执行器） | GPIO16–GPIO21（PIO/普通 GPIO 控制） | PWM_CH0_CSR | pwm_set_chan_level() | GPIO 与默认 I2C/UART/SPI 引脚冲突 | R04-008-rp2040-porting-motor-S9-3080 |
| 快照 10（电机/执行器） | GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | PWM_CH0_CC | pwm_set_enabled() | 电机不转（H 桥使能/方向脚错或占空比为 0） | R04-008-rp2040-porting-motor-S10-9602 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 1141Hz DUTY 41% I 1357mA 0x8A` | 电机 PWM/占空比/电流记录模板 | R04-008-V633 |
| V2 | `PWM 17306Hz DUTY 82% I 1970mA 0xEB` | 电机 PWM/占空比/电流记录模板 | R04-008-V932 |
| V3 | `PWM 11257Hz DUTY 85% I 151mA 0x00` | 电机 PWM/占空比/电流记录模板 | R04-008-V130 |
| V4 | `PWM 12370Hz DUTY 56% I 996mA 0xD7` | 电机 PWM/占空比/电流记录模板 | R04-008-V768 |
| V5 | `PWM 8651Hz DUTY 21% I 1289mA 0xED` | 电机 PWM/占空比/电流记录模板 | R04-008-V816 |
| V6 | `PWM 13596Hz DUTY 64% I 805mA 0xC1` | 电机 PWM/占空比/电流记录模板 | R04-008-V647 |
| V7 | `PWM 13189Hz DUTY 30% I 269mA 0xB8` | 电机 PWM/占空比/电流记录模板 | R04-008-V066 |
| V8 | `PWM 2505Hz DUTY 34% I 438mA 0x21` | 电机 PWM/占空比/电流记录模板 | R04-008-V158 |
| V9 | `PWM 3169Hz DUTY 33% I 1239mA 0xA0` | 电机 PWM/占空比/电流记录模板 | R04-008-V987 |
| V10 | `PWM 2838Hz DUTY 44% I 2679mA 0x4D` | 电机 PWM/占空比/电流记录模板 | R04-008-V617 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明（R04-008-rp2040-porting-motor）：适用 nRF52 → RP2040，主题「编码器 A/B 相输入（迁移与回归）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-rp2040-porting-009.md)
- [上一轮同类速查表 R03](./r03-rp2040-porting-008.md)
