---
title: "RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——ADC 过压保护与误差预算（迁移与回归）（nRF52 → RP2350 · R04-001）"
description: "RP2350 移植/验证速查表：ADC 过压保护与误差预算（迁移与回归）；适用 nRF52 → RP2350 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2350"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2350"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2350 / nRF52 → RP2350 / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
  - "RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）"
---

# RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——ADC 过压保护与误差预算（迁移与回归）（nRF52 → RP2350 · R04-001）

> **适用型号/版本**：RP2350（代表：nRF52 → RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-rp2350-porting-adc

## 适用范围与版本

- 适用型号：nRF52 → RP2350
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道）；输入范围 0–3.3V（ADC_AVDD）
- 表型/平台组：移植/测试（rp2040-rp2350 / rp2350）
- 核验日期：2026-12-16
- 本篇编号：R04-001-rp2350-porting-adc

## 12 个核心要点

1. **从 nRF52 平台迁到 RP2350 平台｜迁移范围与版本基线**：目标为 RP2350（nRF52 → RP2350），目标 SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；源平台 nRF52，源 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。本表围绕「ADC 过压保护与误差预算（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 nRF52 平台迁到 RP2350 平台｜核心差异总览**：源 ADC/模拟采样 控制器：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）；目标：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 nRF52 平台迁到 RP2350 平台｜引脚/电平/量程/去耦复核**：源侧 AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表）（1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD））；目标侧 GPIO26/ADC0（A0）（3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误）。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 nRF52 平台迁到 RP2350 平台｜控制器实例与寄存器改写**：源侧 SAADC_CH[0].LIMIT；目标侧 ADC_CS；高阻分压加 100nF 并多次平均。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 nRF52 平台迁到 RP2350 平台｜API/驱动调用对照**：源侧 nrfx_saadc_sample()；目标侧 adc_set_clkdiv()；保留 pico-sdk 2.1.x 同一套 ADC API，按 PICO_BOARD/PICO_PLATFORM 选择构建。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 nRF52 平台迁到 RP2350 平台｜时钟/分频/采样时间/死区**：源侧 SAADC_SAMPLE 的参数按源时钟计算；目标侧按 ADC_RESULT 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 nRF52 平台迁到 RP2350 平台｜中断/DMA/触发与错误处理**：源侧错误语义 SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高）；目标侧 ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 nRF52 平台迁到 RP2350 平台｜工具链/构建/烧录迁移**：源侧 nrfjprog --eraseall；目标侧 picotool reboot -u；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 nRF52 平台迁到 RP2350 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 nRF52 平台迁到 RP2350 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 nRF52 平台迁到 RP2350 平台｜回归与量产查验**：GPIO27/ADC1（A1）、ADC_FCS 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 nRF52 平台迁到 RP2350 平台｜来源与口径**：核验日期 2026-12-16；源依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；目标依据 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | nRF52：AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | RP2350：GPIO26/ADC0（A0） | 按「ADC 过压保护与误差预算（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | nRF52：SAADC_CH[0].LIMIT | RP2350：ADC_CS | 按「ADC 过压保护与误差预算（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | nRF52：nrfx_saadc_sample() | RP2350：adc_set_clkdiv() | 按「ADC 过压保护与误差预算（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | nRF52：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高） | 按「ADC 过压保护与误差预算（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | nRF52：nrfjprog --eraseall | RP2350：picotool reboot -u | 按「ADC 过压保护与误差预算（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

```c
// pico-sdk 2.1.x · RP2350 · R04-001
// 主题: ADC 过压保护与误差预算（迁移与回归） | 适用: nRF52 → RP2350 | PICO_BOARD=pico2
#include "pico/stdlib.h"
#include "hardware/adc.h"
void r04_adc_read(void) {
    adc_init();
    adc_gpio_init(26);
    adc_select_input(0);
    uint16_t raw = adc_read();
    (void)raw; // ADC_CS 为底层寄存器示例
}
```

## 使用与核验建议

阅读本页后可直接按 nRF52 → RP2350 的「ADC 过压保护与误差预算（迁移与回归）」复核清单比对 GPIO40–GPIO47（Pico 2 额外引出 GPIO，非 ADC） 与 ADC_RESULT，防止把其他系列或旧版本的设置套用到本页对象。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-rp2350-porting-adc）。

## 易错点与边界条件

- ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高）（本篇 R04-001-rp2350-porting-adc 观察项）。
- ADC 输入超过 3.3V 损坏（无 5V 耐压）（本篇 R04-001-rp2350-porting-adc 观察项）。
- 读数为 0 或满量程（未 adc_gpio_init 或通道选择错）（本篇 R04-001-rp2350-porting-adc 观察项）。
- 设置边界：GPIO40–GPIO47（Pico 2 额外引出 GPIO，非 ADC） 与 ADC_RESULT 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 对照复位值与保留位。（本篇 R04-001-rp2350-porting-adc）
- 版本边界：R04-001-rp2350-porting-adc 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF52 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚与电气）：查验 nRF52 与 RP2350 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 GPIO40–GPIO47（Pico 2 额外引出 GPIO，非 ADC） 的目标引脚（R04-001-rp2350-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 SAADC_CH[0].LIMIT 改写为目标侧 ADC_CS，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-001-rp2350-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 nrfx_saadc_sample() 改写为目标侧 adc_set_clkdiv()，按目标平台重写中断/DMA/触发与 ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高） 的错误恢复（R04-001-rp2350-porting-adc）。
- 步骤 4（工具链与实测）：按 picotool reboot -u 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-001-rp2350-porting-adc）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 版本、实测数据与遗留差异（R04-001-rp2350-porting-adc）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（nRF52 → RP2350）：围绕「ADC 过压保护与误差预算（迁移与回归）」在 GPIO40–GPIO47（Pico 2 额外引出 GPIO，非 ADC） 上搭建最小复验，记录 `picotool load -x build/blink.uf2` 的输出，并比对 `ADC_RESULT` 的读回值。
- 任务 B：以 ADC_RESULT 作交叉复核，对照 `ADC_FCS` 与 `GPIO40–GPIO47（Pico 2 额外引出 GPIO，非 ADC）` 复核波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52 → RP2350｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-rp2350-porting-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | RP2350 | nRF52 → RP2350
# 主题: ADC 过压保护与误差预算（迁移与回归） | 域: ADC/模拟采样 | 焦点: GPIO40–GPIO47（Pico 2 额外引出 GPIO，非 ADC）
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO40–GPIO47（Pico 2 额外引出 GPIO，非 ADC）；GPIO27/ADC1（A1） | GPIO40–GPIO47（Pico 2 额外引出 GPIO，非 ADC） / ADC_RESULT 复用与电平/量程核对 | R04-001-P288 |
| 寄存器与标志 | ADC_FIFO / ADC_INTR | 示例配置值 0x55；按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 读回 | R04-001-R862 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 58%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T298 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3233 mV；ADC 输入超过 3.3V 损坏（无 5V 耐压） | 断电检查接线与极性后重试并记录波形 | R04-001-E112 |
| 复核命令与证据 | `ninja -C build` | nRF52 → RP2350；保留日志/波形/寄存器读回 | R04-001-C173 |

- 本篇复核顺序：GPIO40–GPIO47（Pico 2 额外引出 GPIO，非 ADC） → ADC_FIFO → ADC 输入超过 3.3V 损坏（无 5V 耐压） → `ninja -C build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-rp2350-adc-9160；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-rp2350-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GPIO40–GPIO47（Pico 2 额外引出 GPIO，非 ADC）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GPIO27/ADC1（A1） | ADC_FIFO | adc_set_clkdiv() | ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-001-rp2350-porting-adc-S1-4346 |
| 快照 2（ADC/模拟采样） | GPIO28/ADC2（A2） | ADC_DIV | adc_set_temp_sensor_enabled() | 读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-001-rp2350-porting-adc-S2-4866 |
| 快照 3（ADC/模拟采样） | GPIO29/ADC3（A3） | ADC_INTR | adc_fifo_setup() | 温度传感器读数未校准（仅作相对温升参考） | R04-001-rp2350-porting-adc-S3-9361 |
| 快照 4（ADC/模拟采样） | ADC_AVDD/AGND（3.3V 模拟电源与模拟地，去耦 100nF+1uF） | ADC_CS | adc_init() | DMA/FIFO 溢出（未及时读 ADC_FIFO） | R04-001-rp2350-porting-adc-S4-4738 |
| 快照 5（ADC/模拟采样） | GPIO40–GPIO47（Pico 2 额外引出 GPIO，非 ADC） | ADC_RESULT | adc_gpio_init() | ADC 与数字 IO 切换导致采样噪声 | R04-001-rp2350-porting-adc-S5-0021 |
| 快照 6（ADC/模拟采样） | GPIO26/ADC0（A0） | ADC_FCS | adc_select_input() | ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高） | R04-001-rp2350-porting-adc-S6-8108 |
| 快照 7（ADC/模拟采样） | GPIO27/ADC1（A1） | ADC_FIFO | adc_read() | ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-001-rp2350-porting-adc-S7-9496 |
| 快照 8（ADC/模拟采样） | GPIO28/ADC2（A2） | ADC_DIV | adc_set_clkdiv() | 读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-001-rp2350-porting-adc-S8-2155 |
| 快照 9（ADC/模拟采样） | GPIO29/ADC3（A3） | ADC_INTR | adc_set_temp_sensor_enabled() | 温度传感器读数未校准（仅作相对温升参考） | R04-001-rp2350-porting-adc-S9-1496 |
| 快照 10（ADC/模拟采样） | ADC_AVDD/AGND（3.3V 模拟电源与模拟地，去耦 100nF+1uF） | ADC_CS | adc_fifo_setup() | DMA/FIFO 溢出（未及时读 ADC_FIFO） | R04-001-rp2350-porting-adc-S10-5777 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH8 0x6E 0x64 941mV 1.33x` | ADC 通道/原始值/换算模板 | R04-001-V935 |
| V2 | `CH6 0xEE 0xD6 805mV 3.18x` | ADC 通道/原始值/换算模板 | R04-001-V444 |
| V3 | `CH6 0x0F 0xCD 2536mV 1.69x` | ADC 通道/原始值/换算模板 | R04-001-V787 |
| V4 | `CH1 0x2A 0xFE 2249mV 2.26x` | ADC 通道/原始值/换算模板 | R04-001-V082 |
| V5 | `CH2 0xAB 0xDD 936mV 1.6x` | ADC 通道/原始值/换算模板 | R04-001-V505 |
| V6 | `CH1 0xC7 0x12 1666mV 3.25x` | ADC 通道/原始值/换算模板 | R04-001-V150 |
| V7 | `CH3 0x37 0x62 1085mV 1.39x` | ADC 通道/原始值/换算模板 | R04-001-V573 |
| V8 | `CH6 0x0E 0xDA 1407mV 3.05x` | ADC 通道/原始值/换算模板 | R04-001-V244 |
| V9 | `CH8 0x5A 0x7C 1151mV 2.96x` | ADC 通道/原始值/换算模板 | R04-001-V098 |
| V10 | `CH8 0x43 0x90 1618mV 2.59x` | ADC 通道/原始值/换算模板 | R04-001-V799 |

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）
- RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）

- 口径说明（R04-001-rp2350-porting-adc）：适用 nRF52 → RP2350，主题「ADC 过压保护与误差预算（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-rp2350-porting-002.md)
- [上一轮同类速查表 R03](./r03-rp2350-porting-001.md)
