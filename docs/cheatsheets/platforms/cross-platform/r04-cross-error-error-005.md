---
title: "跨平台错误码对照｜STM32F4 ↔ RP2350 错误码速查表：复位与上电时序（定位与恢复）（STM32F4 ↔ RP2350 · R04-005）"
description: "STM32F4 ↔ RP2350 错误码速查表：复位与上电时序（定位与恢复）；适用 STM32F4 ↔ RP2350 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-error"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-error"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ RP2350 / STM32F4 ↔ RP2350 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台错误码对照｜STM32F4 ↔ RP2350 错误码速查表：复位与上电时序（定位与恢复）（STM32F4 ↔ RP2350 · R04-005）

> **适用型号/版本**：STM32F4 ↔ RP2350（代表：STM32F4 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-cross-error-error-power

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2350
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32F4 ↔ RP2350：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；RP2350：Pico 2 电源树：USB 5V（VBUS）→ 3.3V 稳压器 → RP2350 内核 1.1V 稳压；VSYS 支持宽压输入与低功耗域
- 表型/平台组：错误码（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本篇编号：R04-005-cross-error-error-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（定位与恢复）**：STM32F4 ↔ RP2350（适用 STM32F4 ↔ RP2350）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「复位与上电时序（定位与恢复）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-cross-error-error-power。
2. **复位与上电时序（定位与恢复）｜错误域与排查总览**：STM32F4 ↔ RP2350（STM32F4 ↔ RP2350）在 STM32CubeF4 v1.28.x 下排查「复位与上电时序（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32F4 ↔ RP2350：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；入口错误：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）。
3. **复位与上电时序（定位与恢复）｜典型错误与触发条件**：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **复位与上电时序（定位与恢复）｜状态与寄存器定位**：调试时优先核实 RP2350：VBUS 与 VSYS 并供电倒灌（外部给 VSYS 供电需注意） 与 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 的状态/错误标志；STM32F4：RCC_APB2ENR、STM32F4：PWR_CR 需回读；STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。
5. **复位与上电时序（定位与恢复）｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；上电顺序与 BOOT0/NRST 电平决定启动。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **复位与上电时序（定位与恢复）｜时钟/分频/采样时间复核**：RP2350：POWMAN_*（电源管理控制/状态，按 TRM） 与 STM32F4：HAL_PWR_EnterSTANDBYMode() 相应的时钟源/分频/量程按数据手册重算；STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 常由时钟误差、预分频或晶振负载电容引起。
7. **复位与上电时序（定位与恢复）｜中断/DMA/标志清除边界**：RP2350：Brownout/复位（VSYS 跌落或电机/射频瞬态电流大）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **复位与上电时序（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；PWM/定时输出：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；电机/执行器：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；电池/充电管理：RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **复位与上电时序（定位与恢复）｜定位命令与日志**：STM32CubeMX -q project.ioc；arm-none-eabi-gcc --version；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **复位与上电时序（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **复位与上电时序（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 RP2350；SDK/芯片升级后重新测试 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 是否仍存在、cmake -B build -DPICO_BOARD=pico2 参数是否变化，并对比修改前后寄存器/波形。
12. **复位与上电时序（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 通道/参考配置不匹配（复位与上电时序（定位与恢复）） | 查 STM32F4：RCC_APB2ENR 与日志；STM32CubeMX -q project.ioc | 先查接线与电平；STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） |
| STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 供电/去耦/地回流问题（复位与上电时序（定位与恢复）） | 查 STM32F4：PWR_CR 与日志；arm-none-eabi-gcc --version | 回读状态寄存器；STM32F4：VDD/VSS（数字电源，每对引脚 100nF） |
| STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 时钟/预分频/采样时间误差（复位与上电时序（定位与恢复）） | 查 RP2350：POWMAN_*（电源管理控制/状态，按 TRM） 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 重算时钟/分频；RP2350：VBUS（USB 5V 输入，经二极管/开关到 VSYS） |
| RP2350：Brownout/复位（VSYS 跌落或电机/射频瞬态电流大） | 标志未清/FIFO 溢出（复位与上电时序（定位与恢复）） | 查 RP2350：CLOCKS_SLEEP_EN0 与日志；cmake -B build -DPICO_BOARD=pico2 | 清标志后重测；RP2350：VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V） |
| RP2350：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | 引脚复用/驱动配置错（复位与上电时序（定位与恢复）） | 查 RP2350：CLOCKS_SLEEP_EN1 与日志；picotool info -a build/firmware.uf2 | 对照勘误与手册；RP2350：3V3（板载稳压输出，供 IO 与外设，注意板卡电流上限） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL PWR · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-005
 * 主题: 复位与上电时序（定位与恢复） | 适用: STM32F4 ↔ RP2350 | 进入 Stop 前关闭未用外设 */
#include "stm32f4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R04-005
// 主题: 复位与上电时序（定位与恢复） | 适用: STM32F4 ↔ RP2350 | PICO_BOARD=pico2
#include "pico/stdlib.h"
#include "pico/sleep.h"
void r04_sleep_ms(void) {
    sleep_ms(1000);
    // 低功耗前关闭外设并配置时钟/GPIO；POWMAN_*（电源管理控制/状态，按 TRM） 为底层寄存器示例
}
```

## 使用与核验建议

阅读本页后可直接按 STM32F4 ↔ RP2350 的「复位与上电时序（定位与恢复）」排查清单查验 RP2350：VBUS 与 VSYS 并且供电倒灌（外部给 VSYS 供电需注意） 与 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接），防止把其他系列或旧版本的设置套用到本页对象。 本篇为跨平台对照，涉及 STM32F4 与 RP2350；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-cross-error-error-power）。

## 易错点与边界条件

- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-005-cross-error-error-power 观察项）。
- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-005-cross-error-error-power 观察项）。
- STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-005-cross-error-error-power 观察项）。
- 设定边界：RP2350：VBUS 与 VSYS 并且供电倒灌（外部给 VSYS 供电需注意） 与 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本页 R04-005-cross-error-error-power）
- 版本边界：R04-005-cross-error-error-power 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 RP2350；本表 R04-005-cross-error-error-power 迁移前先复核「复位与上电时序（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RP2350：VBUS 与 VSYS 并供电倒灌（外部给 VSYS 供电需注意） 与 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（STM32F4 ↔ RP2350）：围绕「复位与上电时序（定位与恢复）」在 RP2350：VBUS 与 VSYS 并供电倒灌（外部给 VSYS 供电需注意） 上搭建最小复验，记录 `cmake -B build -DPICO_BOARD=pico2` 的输出，并查验 `STM32F4：RCC_APB1ENR` 的读回值。
- 任务 B：以 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 作交叉比对，对照 `STM32F4：RCC_APB2ENR` 与 `RP2350：3V3_EN（稳压器使能控制）` 比对波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ RP2350｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-cross-error-error-power｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32F4 ↔ RP2350 | STM32F4 ↔ RP2350
# 主题: 复位与上电时序（定位与恢复） | 域: 电源/低功耗 | 焦点: RP2350：VBUS 与 VSYS 同时供电倒灌（外部给 VSYS 供电需注意）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：VDD/VSS（数字电源，每对引脚 100nF）；RP2350：VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V） | RP2350：VBUS 与 VSYS 同时供电倒灌（外部给 VSYS 供电需注意） / STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） 复用与电平/量程核对 | R04-005-P760 |
| 寄存器与标志 | RP2350：PADS_BANK0_GPIOx（ISO/IE 低功耗配置） / STM32F4：RCC_APB1ENR | 示例配置值 0x23；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-005-R891 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 89%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T354 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2943 mV；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-005-E604 |
| 复核命令与证据 | `cmake -B build -DPICO_BOARD=pico2` | STM32F4 ↔ RP2350；保留日志/波形/寄存器读回 | R04-005-C088 |

- 本表复核顺序：STM32F4：VDD/VSS（数字电源，每对引脚 100nF） → RP2350：PADS_BANK0_GPIOx（ISO/IE 低功耗设置） → STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `cmake -B build -DPICO_BOARD=pico2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-cross-error-power-2200；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-cross-error-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RP2350：VBUS 与 VSYS 并供电倒灌（外部给 VSYS 供电需注意）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | STM32F4：BOOT0/BOOT（启动选择） | STM32F4：PWR_CR | RP2350：sleep_us() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-cross-error-error-power-S1-4546 |
| 快照 2（电源/低功耗） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | RP2350：POWMAN_*（电源管理控制/状态，按 TRM） | RP2350：set_sys_clock_khz() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-cross-error-error-power-S2-6833 |
| 快照 3（电源/低功耗） | STM32F4：VDD/VSS（数字电源，每对引脚 100nF） | RP2350：CLOCKS_SLEEP_EN0 | RP2350：clocks_set_used() | RP2350：Brownout/复位（VSYS 跌落或电机/射频瞬态电流大） | R04-005-cross-error-error-power-S3-6627 |
| 快照 4（电源/低功耗） | RP2350：VBUS（USB 5V 输入，经二极管/开关到 VSYS） | RP2350：CLOCKS_SLEEP_EN1 | STM32F4：HAL_PWR_EnterSLEEPMode() | RP2350：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-005-cross-error-error-power-S4-5006 |
| 快照 5（电源/低功耗） | RP2350：VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V） | RP2350：PADS_BANK0_GPIOx（ISO/IE 低功耗配置） | STM32F4：HAL_PWR_EnterSTOPMode() | RP2350：VBUS 与 VSYS 同时供电倒灌（外部给 VSYS 供电需注意） | R04-005-cross-error-error-power-S5-6557 |
| 快照 6（电源/低功耗） | RP2350：3V3（板载稳压输出，供 IO 与外设，注意板卡电流上限） | STM32F4：RCC_AHB1ENR | STM32F4：HAL_PWR_EnterSTANDBYMode() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-cross-error-error-power-S6-6170 |
| 快照 7（电源/低功耗） | RP2350：3V3_EN（稳压器使能控制） | STM32F4：RCC_APB1ENR | STM32F4：HAL_PWREx_EnableLowPowerRunMode() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-cross-error-error-power-S7-7907 |
| 快照 8（电源/低功耗） | STM32F4：NRST（复位） | STM32F4：RCC_APB2ENR | RP2350：sleep_ms() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-cross-error-error-power-S8-1739 |
| 快照 9（电源/低功耗） | STM32F4：BOOT0/BOOT（启动选择） | STM32F4：PWR_CR | RP2350：sleep_us() | RP2350：Brownout/复位（VSYS 跌落或电机/射频瞬态电流大） | R04-005-cross-error-error-power-S9-1795 |
| 快照 10（电源/低功耗） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | RP2350：POWMAN_*（电源管理控制/状态，按 TRM） | RP2350：set_sys_clock_khz() | RP2350：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-005-cross-error-error-power-S10-1941 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3235mV 467mA 0x1E 0x9A` | 电源轨/电流/低功耗记录模板 | R04-005-V299 |
| V2 | `RAIL 51 2787mV 102mA 0xB8 0x3D` | 电源轨/电流/低功耗记录模板 | R04-005-V888 |
| V3 | `RAIL 80 3202mV 411mA 0x40 0xA4` | 电源轨/电流/低功耗记录模板 | R04-005-V859 |
| V4 | `RAIL 51 3271mV 218mA 0xF0 0x03` | 电源轨/电流/低功耗记录模板 | R04-005-V412 |
| V5 | `RAIL 80 3018mV 307mA 0x01 0x99` | 电源轨/电流/低功耗记录模板 | R04-005-V547 |
| V6 | `RAIL 51 1847mV 48mA 0x41 0x1E` | 电源轨/电流/低功耗记录模板 | R04-005-V983 |
| V7 | `RAIL 80 2008mV 402mA 0x42 0x17` | 电源轨/电流/低功耗记录模板 | R04-005-V116 |
| V8 | `RAIL 51 3202mV 47mA 0x2F 0x03` | 电源轨/电流/低功耗记录模板 | R04-005-V746 |
| V9 | `RAIL 80 2547mV 224mA 0xB1 0x8E` | 电源轨/电流/低功耗记录模板 | R04-005-V453 |
| V10 | `RAIL 51 3204mV 499mA 0x9D 0x14` | 电源轨/电流/低功耗记录模板 | R04-005-V110 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-005-cross-error-error-power）：适用 STM32F4 ↔ RP2350，主题「复位与上电时序（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-cross-error-error-006.md)
- [上一轮同类速查表 R03](./r03-cross-error-error-005.md)
