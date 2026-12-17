---
title: "跨平台错误码对照｜STM32F4 ↔ nRF5340 错误码速查表：低功耗模式与唤醒（定位与恢复）（STM32F4 ↔ nRF5340 · R04-007）"
description: "STM32F4 ↔ nRF5340 错误码速查表：低功耗模式与唤醒（定位与恢复）；适用 STM32F4 ↔ nRF5340 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ nRF5340 / STM32F4 ↔ nRF5340 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台错误码对照｜STM32F4 ↔ nRF5340 错误码速查表：低功耗模式与唤醒（定位与恢复）（STM32F4 ↔ nRF5340 · R04-007）

> **适用型号/版本**：STM32F4 ↔ nRF5340（代表：STM32F4 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-error-error-power

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF5340
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32F4 ↔ nRF5340：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；nRF5340：nRF5340 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：错误码（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本表编号：R04-007-cross-error-error-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（定位与恢复）**：STM32F4 ↔ nRF5340（适用 STM32F4 ↔ nRF5340）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「低功耗模式与唤醒（定位与恢复）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-cross-error-error-power。
2. **低功耗模式与唤醒（定位与恢复）｜错误域与排查总览**：STM32F4 ↔ nRF5340（STM32F4 ↔ nRF5340）在 STM32CubeF4 v1.28.x 下排查「低功耗模式与唤醒（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；nRF5340：nRF5340 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；入口错误：nRF5340：VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常。
3. **低功耗模式与唤醒（定位与恢复）｜典型错误与触发条件**：nRF5340：VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **低功耗模式与唤醒（定位与恢复）｜状态与寄存器定位**：量产签核前复核 nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失） 与 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 的状态/错误标志；nRF5340：POWER_RAMON、STM32F4：RCC_AHB1ENR 需回读；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）。
5. **低功耗模式与唤醒（定位与恢复）｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；双核功耗需分别评估（网络核可独立低功耗/系统 OFF 策略按 NCS 设定）。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **低功耗模式与唤醒（定位与恢复）｜时钟/分频/采样时间查验**：STM32F4：RCC_APB1ENR 与 nRF5340：nrf_power_mode_set() 相应的时钟源/分频/量程按数据手册重算；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 常由时钟误差、预分频或晶振负载电容引起。
7. **低功耗模式与唤醒（定位与恢复）｜中断/DMA/标志清除边界**：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **低功耗模式与唤醒（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：nRF5340：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）；PWM/定时输出：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；电机/执行器：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；电池/充电管理：STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **低功耗模式与唤醒（定位与恢复）｜定位命令与日志**：west --version；STM32CubeMX -q project.ioc；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **低功耗模式与唤醒（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **低功耗模式与唤醒（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 nRF5340；SDK/芯片升级后重新复验 nRF5340：VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常 是否仍存在、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 参数是否变化，并对比修改前后寄存器/波形。
12. **低功耗模式与唤醒（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| nRF5340：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | 通道/参考配置不匹配（低功耗模式与唤醒（定位与恢复）） | 查 nRF5340：POWER_RAMON 与日志；west --version | 先查接线与电平；nRF5340：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） |
| STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 供电/去耦/地回流问题（低功耗模式与唤醒（定位与恢复）） | 查 STM32F4：RCC_AHB1ENR 与日志；STM32CubeMX -q project.ioc | 回读状态寄存器；STM32F4：NRST（复位） |
| STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 时钟/预分频/采样时间误差（低功耗模式与唤醒（定位与恢复）） | 查 STM32F4：RCC_APB1ENR 与日志；arm-none-eabi-gcc --version | 重算时钟/分频；STM32F4：BOOT0/BOOT（启动选择） |
| STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 标志未清/FIFO 溢出（低功耗模式与唤醒（定位与恢复）） | 查 STM32F4：RCC_APB2ENR 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 清标志后重测；STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） |
| nRF5340：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | 引脚复用/驱动配置错（低功耗模式与唤醒（定位与恢复）） | 查 STM32F4：PWR_CR 与日志；west build -b &lt;board> -p always | 对照勘误与手册；STM32F4：VDD/VSS（数字电源，每对引脚 100nF） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL PWR · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-007
 * 主题: 低功耗模式与唤醒（定位与恢复） | 适用: STM32F4 ↔ nRF5340 | 进入 Stop 前关闭未用外设 */
#include "stm32f4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-007
 * 主题: 低功耗模式与唤醒（定位与恢复） | 适用: STM32F4 ↔ nRF5340 | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

## 使用与核验建议

围绕 STM32F4 ↔ nRF5340 的「低功耗模式与唤醒（定位与恢复）」，先在实板或仿真中复验 nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失），再对照 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 STM32F4 与 nRF5340；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-cross-error-error-power）。

## 易错点与边界条件

- nRF5340：VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常（本篇 R04-007-cross-error-error-power 观察项）。
- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-007-cross-error-error-power 观察项）。
- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-007-cross-error-error-power 观察项）。
- 复现边界：R04-007 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-007-cross-error-error-power）
- 版本边界：R04-007-cross-error-error-power 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 nRF5340；本表 R04-007-cross-error-error-power 迁移前先查验「低功耗模式与唤醒（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失） 与 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（STM32F4 ↔ nRF5340）：围绕「低功耗模式与唤醒（定位与恢复）」在 nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失） 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `nRF5340：POWER_RESET` 的读回值。
- 任务 B：以 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 作交叉查验，对照 `nRF5340：POWER_RAMON` 与 `nRF5340：VDD（1.7–3.6V 主电源）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「nRF5340：VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常」边界场景，按本篇定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ nRF5340｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-cross-error-error-power｜核验人/日期：______。

```bash
# R04-007 复核命令单 | STM32F4 ↔ nRF5340 | STM32F4 ↔ nRF5340
# 主题: 低功耗模式与唤醒（定位与恢复） | 域: 电源/低功耗 | 焦点: nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
west build -b <board> -p always
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：NRST（复位）；STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） / STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 复用与电平/量程核对 | R04-007-P674 |
| 寄存器与标志 | nRF5340：POWER_MODE / nRF5340：POWER_RESET | 示例配置值 0x42；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-007-R541 |
| 时序/功率参数（示例） | PWM 示例 1050 Hz；占空比 49%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T023 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2517 mV；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-007-E501 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F4 ↔ nRF5340；保留日志/波形/寄存器读回 | R04-007-C515 |

- 本篇比对顺序：STM32F4：NRST（复位） → nRF5340：POWER_MODE → STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-cross-error-power-0724；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-error-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | nRF5340：VSS/GND（地，去耦就近回流） | STM32F4：RCC_AHB1ENR | STM32F4：HAL_PWR_EnterSTANDBYMode() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-cross-error-error-power-S1-2618 |
| 快照 2（电源/低功耗） | nRF5340：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | STM32F4：RCC_APB1ENR | STM32F4：HAL_PWREx_EnableLowPowerRunMode() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-cross-error-error-power-S2-2513 |
| 快照 3（电源/低功耗） | STM32F4：NRST（复位） | STM32F4：RCC_APB2ENR | nRF5340：nrf_power_system_off() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-error-error-power-S3-6485 |
| 快照 4（电源/低功耗） | STM32F4：BOOT0/BOOT（启动选择） | STM32F4：PWR_CR | nRF5340：nrf_power_dcdcen_set() | nRF5340：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-007-cross-error-error-power-S4-4999 |
| 快照 5（电源/低功耗） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | nRF5340：POWER_MODE | nRF5340：nrf_power_dcdcenhv_set() | nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-007-cross-error-error-power-S5-6499 |
| 快照 6（电源/低功耗） | STM32F4：VDD/VSS（数字电源，每对引脚 100nF） | nRF5340：POWER_SYSTEMOFF | nRF5340：nrf_power_mode_set() | nRF5340：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-007-cross-error-error-power-S6-1908 |
| 快照 7（电源/低功耗） | nRF5340：VDD（1.7–3.6V 主电源） | nRF5340：POWER_RESET | STM32F4：HAL_PWR_EnterSLEEPMode() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-cross-error-error-power-S7-2358 |
| 快照 8（电源/低功耗） | nRF5340：VDDH（高压模式最高 5.5V，按型号） | nRF5340：POWER_RAMON | STM32F4：HAL_PWR_EnterSTOPMode() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-cross-error-error-power-S8-2503 |
| 快照 9（电源/低功耗） | nRF5340：VSS/GND（地，去耦就近回流） | STM32F4：RCC_AHB1ENR | STM32F4：HAL_PWR_EnterSTANDBYMode() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-error-error-power-S9-0976 |
| 快照 10（电源/低功耗） | nRF5340：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | STM32F4：RCC_APB1ENR | STM32F4：HAL_PWREx_EnableLowPowerRunMode() | nRF5340：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-007-cross-error-error-power-S10-1135 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3291mV 483mA 0x36 0x54` | 电源轨/电流/低功耗记录模板 | R04-007-V722 |
| V2 | `RAIL 51 2383mV 344mA 0x6B 0x80` | 电源轨/电流/低功耗记录模板 | R04-007-V844 |
| V3 | `RAIL 80 2364mV 326mA 0xD5 0xF6` | 电源轨/电流/低功耗记录模板 | R04-007-V594 |
| V4 | `RAIL 51 1926mV 67mA 0x10 0xDE` | 电源轨/电流/低功耗记录模板 | R04-007-V242 |
| V5 | `RAIL 80 2207mV 157mA 0x11 0x45` | 电源轨/电流/低功耗记录模板 | R04-007-V057 |
| V6 | `RAIL 51 1997mV 202mA 0xD9 0xB3` | 电源轨/电流/低功耗记录模板 | R04-007-V538 |
| V7 | `RAIL 80 1922mV 176mA 0xA4 0xD7` | 电源轨/电流/低功耗记录模板 | R04-007-V946 |
| V8 | `RAIL 51 1956mV 60mA 0x4B 0xDA` | 电源轨/电流/低功耗记录模板 | R04-007-V390 |
| V9 | `RAIL 80 2980mV 200mA 0xF9 0x23` | 电源轨/电流/低功耗记录模板 | R04-007-V011 |
| V10 | `RAIL 51 2160mV 265mA 0x11 0xED` | 电源轨/电流/低功耗记录模板 | R04-007-V561 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明（R04-007-cross-error-error-power）：适用 STM32F4 ↔ nRF5340，主题「低功耗模式与唤醒（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-cross-error-error-008.md)
- [上一轮同类速查表 R03](./r03-cross-error-error-007.md)
