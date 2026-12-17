---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（RP2040 ↔ RP2350 · R04-001）"
description: "RP2040 ↔ RP2350 错误码速查表：ADC 过压保护与误差预算（定位与恢复）；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/错误码"
  - "series/rp2040-rp2350-cross"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "错误码"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（RP2040 ↔ RP2350 · R04-001）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-rp2040-rp2350-cross-error-adc

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：RP2040 ↔ RP2350：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道 4）；输入范围 0–3.3V（ADC_AVDD）；RP2350：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道）；输入范围 0–3.3V（ADC_AVDD）
- 表型/平台组：错误码（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16
- 本表编号：R04-001-rp2040-rp2350-cross-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（定位与恢复）**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「ADC 过压保护与误差预算（定位与恢复）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-rp2040-rp2350-cross-error-adc。
2. **ADC 过压保护与误差预算（定位与恢复）｜错误域与排查总览**：RP2040 ↔ RP2350（RP2040 ↔ RP2350）在 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 下排查「ADC 过压保护与误差预算（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；输入范围 0–3.3V（ADC_AVDD）；入口错误：RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高）。
3. **ADC 过压保护与误差预算（定位与恢复）｜典型错误与触发条件**：RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高）；RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **ADC 过压保护与误差预算（定位与恢复）｜状态与寄存器定位**：设置前排查 RP2040：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） 与 RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） 的状态/错误标志；RP2040：ADC_RESULT、RP2040：ADC_FCS 需回读；RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错）。
5. **ADC 过压保护与误差预算（定位与恢复）｜电气与接线排查**：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；GPIO26–29 并且也是普通数字 IO，模拟运用时防止数字切换。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **ADC 过压保护与误差预算（定位与恢复）｜时钟/分频/采样时间比对**：RP2040：ADC_FIFO 与 RP2040：adc_gpio_init() 相应的时钟源/分频/量程按数据手册重算；RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） 常由时钟误差、预分频或晶振负载电容引起。
7. **ADC 过压保护与误差预算（定位与恢复）｜中断/DMA/标志清除边界**：RP2040：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高/走线长）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **ADC 过压保护与误差预算（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：RP2350：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能）；电源/低功耗：RP2350：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位）；电机/执行器：RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）；电池/充电管理：RP2040：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **ADC 过压保护与误差预算（定位与恢复）｜定位命令与日志**：cmake -B build -DPICO_BOARD=pico2；picotool info -a build/firmware.uf2；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **ADC 过压保护与误差预算（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **ADC 过压保护与误差预算（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 RP2040 与 RP2350；SDK/芯片升级后重新测试 RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高） 是否仍存在、cmake -B build -DPICO_BOARD=pico 参数是否变化，并对比修改前后寄存器/波形。
12. **ADC 过压保护与误差预算（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高） | 通道/参考配置不匹配（ADC 过压保护与误差预算（定位与恢复）） | 查 RP2040：ADC_RESULT 与日志；cmake -B build -DPICO_BOARD=pico2 | 先查接线与电平；RP2040：GPIO27/ADC1（A1） |
| RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） | 供电/去耦/地回流问题（ADC 过压保护与误差预算（定位与恢复）） | 查 RP2040：ADC_FCS 与日志；picotool info -a build/firmware.uf2 | 回读状态寄存器；RP2040：GPIO28/ADC2（A2） |
| RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | 时钟/预分频/采样时间误差（ADC 过压保护与误差预算（定位与恢复）） | 查 RP2040：ADC_FIFO 与日志；cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH | 重算时钟/分频；RP2040：GPIO29/ADC3（A3） |
| RP2040：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高/走线长） | 标志未清/FIFO 溢出（ADC 过压保护与误差预算（定位与恢复）） | 查 RP2350：ADC_CS 与日志；cmake -B build -DPICO_BOARD=pico | 清标志后重测；RP2350：GPIO26/ADC0（A0） |
| RP2040：ADC 输入超过 3.3V 损坏（无 5V 耐压） | 引脚复用/驱动配置错（ADC 过压保护与误差预算（定位与恢复）） | 查 RP2350：ADC_RESULT 与日志；picotool info -a build/firmware.uf2 | 对照勘误与手册；RP2350：GPIO27/ADC1（A1） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-001
// 主题: ADC 过压保护与误差预算（定位与恢复） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico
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

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R04-001
// 主题: ADC 过压保护与误差预算（定位与恢复） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico2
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

处理 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「ADC 过压保护与误差预算（定位与恢复）」时，把 RP2040：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） 作为入口、RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） 作为交叉排查项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 RP2040 与 RP2350；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-rp2040-rp2350-cross-error-adc）。

## 易错点与边界条件

- RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高）（本页 R04-001-rp2040-rp2350-cross-error-adc 观察项）。
- RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压）（本篇 R04-001-rp2040-rp2350-cross-error-adc 观察项）。
- RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错）（本页 R04-001-rp2040-rp2350-cross-error-adc 观察项）。
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 RP2040：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-001-rp2040-rp2350-cross-error-adc）
- 版本边界：R04-001-rp2040-rp2350-cross-error-adc 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 RP2040 与 RP2350；本篇 R04-001-rp2040-rp2350-cross-error-adc 迁移前先比对「ADC 过压保护与误差预算（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RP2040：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） 与 RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（RP2040 ↔ RP2350）：围绕「ADC 过压保护与误差预算（定位与恢复）」在 RP2040：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） 上搭建最小测试，记录 `cmake -B build -DPICO_BOARD=pico` 的输出，并比对 `RP2040：ADC_CS` 的读回值。
- 任务 B：以 RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） 作交叉比对，对照 `RP2040：ADC_RESULT` 与 `RP2350：GPIO28/ADC2（A2）` 比对波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-rp2040-rp2350-cross-error-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: ADC 过压保护与误差预算（定位与恢复） | 域: ADC/模拟采样 | 焦点: RP2040：读数为 0 或满量程（未 adc_gpio_init 或通道选择错）
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
cmake -B build -DPICO_BOARD=pico
picotool info -a build/firmware.uf2
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO28/ADC2（A2）；RP2350：GPIO26/ADC0（A0） | RP2040：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） / RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） 复用与电平/量程核对 | R04-001-P919 |
| 寄存器与标志 | RP2350：ADC_FCS / RP2040：ADC_CS | 示例配置值 0x31；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-001-R043 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 47%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T523 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3022 mV；RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） | 断电检查接线与极性后重试并记录波形 | R04-001-E048 |
| 复核命令与证据 | `cmake -B build -DPICO_BOARD=pico` | RP2040 ↔ RP2350；保留日志/波形/寄存器读回 | R04-001-C378 |

- 本表查验顺序：RP2040：GPIO28/ADC2（A2） → RP2350：ADC_FCS → RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） → `cmake -B build -DPICO_BOARD=pico`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-rp2040-rp2350-cross-adc-0468；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-rp2040-rp2350-cross-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RP2040：读数为 0 或满量程（未 adc_gpio_init 或通道选择错）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | RP2040：GPIO26/ADC0（A0） | RP2040：ADC_FCS | RP2350：adc_init() | RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-001-rp2040-rp2350-cross-error-adc-S1-0190 |
| 快照 2（ADC/模拟采样） | RP2040：GPIO27/ADC1（A1） | RP2040：ADC_FIFO | RP2350：adc_gpio_init() | RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-001-rp2040-rp2350-cross-error-adc-S2-1851 |
| 快照 3（ADC/模拟采样） | RP2040：GPIO28/ADC2（A2） | RP2350：ADC_CS | RP2350：adc_select_input() | RP2040：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高/走线长） | R04-001-rp2040-rp2350-cross-error-adc-S3-2641 |
| 快照 4（ADC/模拟采样） | RP2040：GPIO29/ADC3（A3） | RP2350：ADC_RESULT | RP2350：adc_read() | RP2040：ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-001-rp2040-rp2350-cross-error-adc-S4-5052 |
| 快照 5（ADC/模拟采样） | RP2350：GPIO26/ADC0（A0） | RP2350：ADC_FCS | RP2040：adc_init() | RP2040：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-001-rp2040-rp2350-cross-error-adc-S5-5187 |
| 快照 6（ADC/模拟采样） | RP2350：GPIO27/ADC1（A1） | RP2350：ADC_FIFO | RP2040：adc_gpio_init() | RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高） | R04-001-rp2040-rp2350-cross-error-adc-S6-9989 |
| 快照 7（ADC/模拟采样） | RP2350：GPIO28/ADC2（A2） | RP2040：ADC_CS | RP2040：adc_select_input() | RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-001-rp2040-rp2350-cross-error-adc-S7-4507 |
| 快照 8（ADC/模拟采样） | RP2350：GPIO29/ADC3（A3） | RP2040：ADC_RESULT | RP2040：adc_read() | RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-001-rp2040-rp2350-cross-error-adc-S8-3992 |
| 快照 9（ADC/模拟采样） | RP2040：GPIO26/ADC0（A0） | RP2040：ADC_FCS | RP2350：adc_init() | RP2040：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高/走线长） | R04-001-rp2040-rp2350-cross-error-adc-S9-7443 |
| 快照 10（ADC/模拟采样） | RP2040：GPIO27/ADC1（A1） | RP2040：ADC_FIFO | RP2350：adc_gpio_init() | RP2040：ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-001-rp2040-rp2350-cross-error-adc-S10-5358 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0x3F 0xC9 1654mV 2.52x` | ADC 通道/原始值/换算模板 | R04-001-V801 |
| V2 | `CH7 0xD0 0xF3 2462mV 2.96x` | ADC 通道/原始值/换算模板 | R04-001-V013 |
| V3 | `CH7 0x67 0x1D 784mV 2.55x` | ADC 通道/原始值/换算模板 | R04-001-V104 |
| V4 | `CH1 0xFC 0xBD 2441mV 1.3x` | ADC 通道/原始值/换算模板 | R04-001-V020 |
| V5 | `CH2 0xD9 0x92 1024mV 2.39x` | ADC 通道/原始值/换算模板 | R04-001-V658 |
| V6 | `CH1 0x52 0x4F 2111mV 2.62x` | ADC 通道/原始值/换算模板 | R04-001-V677 |
| V7 | `CH8 0xC9 0x83 1532mV 2.78x` | ADC 通道/原始值/换算模板 | R04-001-V001 |
| V8 | `CH5 0xD5 0x35 1366mV 2.3x` | ADC 通道/原始值/换算模板 | R04-001-V713 |
| V9 | `CH7 0x91 0x20 1592mV 2.62x` | ADC 通道/原始值/换算模板 | R04-001-V875 |
| V10 | `CH1 0x3F 0xFF 1058mV 3.12x` | ADC 通道/原始值/换算模板 | R04-001-V796 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-001-rp2040-rp2350-cross-error-adc）：适用 RP2040 ↔ RP2350，主题「ADC 过压保护与误差预算（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-rp2040-rp2350-cross-error-002.md)
- [上一轮同类速查表 R03](./r03-rp2040-rp2350-cross-error-001.md)
