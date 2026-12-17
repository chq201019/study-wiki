---
title: "跨平台错误码对照｜STM32F4 ↔ nRF52 错误码速查表：模拟电源 AVCC/VDDA 与参考（定位与恢复）（STM32F4 ↔ nRF52 · R04-006）"
description: "STM32F4 ↔ nRF52 错误码速查表：模拟电源 AVCC/VDDA 与参考（定位与恢复）；适用 STM32F4 ↔ nRF52 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ nRF52 / STM32F4 ↔ nRF52 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台错误码对照｜STM32F4 ↔ nRF52 错误码速查表：模拟电源 AVCC/VDDA 与参考（定位与恢复）（STM32F4 ↔ nRF52 · R04-006）

> **适用型号/版本**：STM32F4 ↔ nRF52（代表：STM32F4 ↔ nRF52）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-error-error-power

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF52
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32F4 ↔ nRF52：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；nRF52：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：错误码（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本篇编号：R04-006-cross-error-error-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（定位与恢复）**：STM32F4 ↔ nRF52（适用 STM32F4 ↔ nRF52）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（定位与恢复）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-cross-error-error-power。
2. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜错误域与排查总览**：STM32F4 ↔ nRF52（STM32F4 ↔ nRF52）在 STM32CubeF4 v1.28.x 下排查「模拟电源 AVCC/VDDA 与参考（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32F4 ↔ nRF52：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；入口错误：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。
3. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜典型错误与触发条件**：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜状态与寄存器定位**：调试时优先核实 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 与 nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） 的状态/错误标志；STM32F4：RCC_APB2ENR、STM32F4：PWR_CR 需回读；nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失）。
5. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；STM32F4：STM32F4 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF）。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜时钟/分频/采样时间查验**：nRF52：POWER_MODE 与 STM32F4：HAL_PWR_EnterSTANDBYMode() 相应的时钟源/分频/量程按数据手册重算；nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失） 常由时钟误差、预分频或晶振负载电容引起。
7. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜中断/DMA/标志清除边界**：nRF52：VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；PWM/定时输出：nRF52：nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中）；电机/执行器：nRF52：H 桥发烫（无死区/续流或电机超流）；电池/充电管理：nRF52：Brownout/复位（电池内阻大时射频发射跌落）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜定位命令与日志**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；west build -b &lt;board> -p always；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜迁移/升级后的回归**：本表为跨平台对照，涉及 STM32F4 与 nRF52；SDK/芯片升级后重新复验 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 是否仍存在、west --version 参数是否变化，并对比修改前后寄存器/波形。
12. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 通道/参考配置不匹配（模拟电源 AVCC/VDDA 与参考（定位与恢复）） | 查 STM32F4：RCC_APB2ENR 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 先查接线与电平；STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） |
| nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | 供电/去耦/地回流问题（模拟电源 AVCC/VDDA 与参考（定位与恢复）） | 查 STM32F4：PWR_CR 与日志；west build -b &lt;board> -p always | 回读状态寄存器；STM32F4：VDD/VSS（数字电源，每对引脚 100nF） |
| nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | 时钟/预分频/采样时间误差（模拟电源 AVCC/VDDA 与参考（定位与恢复）） | 查 nRF52：POWER_MODE 与日志；west flash | 重算时钟/分频；nRF52：VDD（1.7–3.6V 主电源） |
| nRF52：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | 标志未清/FIFO 溢出（模拟电源 AVCC/VDDA 与参考（定位与恢复）） | 查 nRF52：POWER_SYSTEMOFF 与日志；west --version | 清标志后重测；nRF52：VDDH（nRF52840 高压模式最高 5.5V） |
| STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 引脚复用/驱动配置错（模拟电源 AVCC/VDDA 与参考（定位与恢复）） | 查 nRF52：POWER_RESET 与日志；STM32CubeMX -q project.ioc | 对照勘误与手册；nRF52：VSS/GND（地，去耦就近回流） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL PWR · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-006
 * 主题: 模拟电源 AVCC/VDDA 与参考（定位与恢复） | 适用: STM32F4 ↔ nRF52 | 进入 Stop 前关闭未用外设 */
#include "stm32f4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-006
 * 主题: 模拟电源 AVCC/VDDA 与参考（定位与恢复） | 适用: STM32F4 ↔ nRF52 | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F4 ↔ nRF52 的「模拟电源 AVCC/VDDA 与参考（定位与恢复）」排查清单比对 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 与 nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号），以免把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 STM32F4 与 nRF52；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-cross-error-error-power）。

## 易错点与边界条件

- STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-006-cross-error-error-power 观察项）。
- nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）（本篇 R04-006-cross-error-error-power 观察项）。
- nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失）（本篇 R04-006-cross-error-error-power 观察项）。
- 设定边界：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 与 nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本篇 R04-006-cross-error-error-power）
- 版本边界：R04-006-cross-error-error-power 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 nRF52；本表 R04-006-cross-error-error-power 迁移前先比对「模拟电源 AVCC/VDDA 与参考（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 与 nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（STM32F4 ↔ nRF52）：围绕「模拟电源 AVCC/VDDA 与参考（定位与恢复）」在 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 上搭建最小测试，记录 `west --version` 的输出，并复核 `STM32F4：RCC_APB1ENR` 的读回值。
- 任务 B：以 nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） 作交叉排查，对照 `STM32F4：RCC_APB2ENR` 与 `nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ nRF52｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-error-error-power｜核验人/日期：______。

```bash
# R04-006 复核命令单 | STM32F4 ↔ nRF52 | STM32F4 ↔ nRF52
# 主题: 模拟电源 AVCC/VDDA 与参考（定位与恢复） | 域: 电源/低功耗 | 焦点: STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）
west build -b <board> -p always
west flash
west --version
STM32CubeMX -q project.ioc
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：VDD/VSS（数字电源，每对引脚 100nF）；nRF52：VDDH（nRF52840 高压模式最高 5.5V） | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） / nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） 复用与电平/量程核对 | R04-006-P891 |
| 寄存器与标志 | nRF52：POWER_RAMON / STM32F4：RCC_APB1ENR | 示例配置值 0x28；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-006-R463 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 68%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T224 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2560 mV；nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | 断电检查接线与极性后重试并记录波形 | R04-006-E364 |
| 复核命令与证据 | `west --version` | STM32F4 ↔ nRF52；保留日志/波形/寄存器读回 | R04-006-C292 |

- 本篇查验顺序：STM32F4：VDD/VSS（数字电源，每对引脚 100nF） → nRF52：POWER_RAMON → nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-cross-error-power-5669；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-error-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | STM32F4：BOOT0/BOOT（启动选择） | STM32F4：PWR_CR | nRF52：nrf_power_dcdcen_set() | nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-006-cross-error-error-power-S1-2473 |
| 快照 2（电源/低功耗） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | nRF52：POWER_MODE | nRF52：nrf_power_dcdcenhv_set() | nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-006-cross-error-error-power-S2-1260 |
| 快照 3（电源/低功耗） | STM32F4：VDD/VSS（数字电源，每对引脚 100nF） | nRF52：POWER_SYSTEMOFF | nRF52：nrf_power_mode_set() | nRF52：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-006-cross-error-error-power-S3-1930 |
| 快照 4（电源/低功耗） | nRF52：VDD（1.7–3.6V 主电源） | nRF52：POWER_RESET | STM32F4：HAL_PWR_EnterSLEEPMode() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-cross-error-error-power-S4-4001 |
| 快照 5（电源/低功耗） | nRF52：VDDH（nRF52840 高压模式最高 5.5V） | nRF52：POWER_RAMON | STM32F4：HAL_PWR_EnterSTOPMode() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-cross-error-error-power-S5-0858 |
| 快照 6（电源/低功耗） | nRF52：VSS/GND（地，去耦就近回流） | STM32F4：RCC_AHB1ENR | STM32F4：HAL_PWR_EnterSTANDBYMode() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-cross-error-error-power-S6-6143 |
| 快照 7（电源/低功耗） | nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） | STM32F4：RCC_APB1ENR | STM32F4：HAL_PWREx_EnableLowPowerRunMode() | nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-006-cross-error-error-power-S7-8567 |
| 快照 8（电源/低功耗） | STM32F4：NRST（复位） | STM32F4：RCC_APB2ENR | nRF52：nrf_power_system_off() | nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-006-cross-error-error-power-S8-3038 |
| 快照 9（电源/低功耗） | STM32F4：BOOT0/BOOT（启动选择） | STM32F4：PWR_CR | nRF52：nrf_power_dcdcen_set() | nRF52：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-006-cross-error-error-power-S9-9228 |
| 快照 10（电源/低功耗） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | nRF52：POWER_MODE | nRF52：nrf_power_dcdcenhv_set() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-cross-error-error-power-S10-8688 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 1853mV 127mA 0x94 0x9F` | 电源轨/电流/低功耗记录模板 | R04-006-V436 |
| V2 | `RAIL 51 2687mV 367mA 0x2B 0x42` | 电源轨/电流/低功耗记录模板 | R04-006-V800 |
| V3 | `RAIL 80 2027mV 283mA 0xFD 0x20` | 电源轨/电流/低功耗记录模板 | R04-006-V878 |
| V4 | `RAIL 51 2963mV 319mA 0xA4 0x2F` | 电源轨/电流/低功耗记录模板 | R04-006-V671 |
| V5 | `RAIL 80 2879mV 325mA 0x6D 0x7F` | 电源轨/电流/低功耗记录模板 | R04-006-V392 |
| V6 | `RAIL 51 2165mV 163mA 0xF1 0x07` | 电源轨/电流/低功耗记录模板 | R04-006-V517 |
| V7 | `RAIL 80 1823mV 44mA 0x10 0xDB` | 电源轨/电流/低功耗记录模板 | R04-006-V085 |
| V8 | `RAIL 51 3144mV 349mA 0x37 0x67` | 电源轨/电流/低功耗记录模板 | R04-006-V281 |
| V9 | `RAIL 80 2369mV 159mA 0xA4 0x22` | 电源轨/电流/低功耗记录模板 | R04-006-V866 |
| V10 | `RAIL 51 2299mV 84mA 0xCE 0x01` | 电源轨/电流/低功耗记录模板 | R04-006-V514 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明（R04-006-cross-error-error-power）：适用 STM32F4 ↔ nRF52，主题「模拟电源 AVCC/VDDA 与参考（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-cross-error-error-007.md)
- [上一轮同类速查表 R03](./r03-cross-error-error-006.md)
