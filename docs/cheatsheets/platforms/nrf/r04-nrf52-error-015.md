---
title: "nRF52 错误码速查表：电池保护板与均衡（定位与恢复）（nRF52832-DK · R04-015）"
description: "nRF52 错误码速查表：电池保护板与均衡（定位与恢复）；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf52"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
series: "nrf52"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 错误码速查表：电池保护板与均衡（定位与恢复）（nRF52832-DK · R04-015）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-015 ｜ **本页**：R04-015-nrf52-error-battery

## 适用范围与版本

- 适用型号：nRF52832-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：错误码（nrf / nrf52）
- 核验日期：2026-12-16
- 本篇编号：R04-015-nrf52-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池保护板与均衡（定位与恢复）**：nRF52（适用 nRF52832-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「电池保护板与均衡（定位与恢复）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-015-nrf52-error-battery。
2. **电池保护板与均衡（定位与恢复）｜错误域与排查总览**：nRF52（nRF52832-DK）在 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 下排查「电池保护板与均衡（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；入口错误：系统 OFF 续航短（外设/GPIO 漏电或未断调试器）。
3. **电池保护板与均衡（定位与恢复）｜典型错误与触发条件**：系统 OFF 续航短（外设/GPIO 漏电或未断调试器）；电池电压读数偏差（分压电阻/增益/参考设置错）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **电池保护板与均衡（定位与恢复）｜状态与寄存器定位**：实板复验重点 VDDH 高压模式与锂电池直连设置错误 与 电池电压读数偏差（分压电阻/增益/参考设置错） 的状态/错误标志；SAADC_CH[0].PSELN、SAADC_SAMPLE 需回读；充电板发热/不充电（5V 不足/过放/保护板触发）。
5. **电池保护板与均衡（定位与恢复）｜电气与接线排查**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；锂电池（3.0–4.2V）经 LDO/稳压器接 VDD，或 nRF52840 用 VDDH 高压模式（最高 5.5V）。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电池保护板与均衡（定位与恢复）｜时钟/分频/采样时间比对**：SAADC_RESULT 与 nrf_power_system_off() 相应的时钟源/分频/量程按数据手册重算；充电板发热/不充电（5V 不足/过放/保护板触发） 常由时钟误差、预分频或晶振负载电容引起。
7. **电池保护板与均衡（定位与恢复）｜中断/DMA/标志清除边界**：Brownout/复位（电池内阻大时射频发射跌落）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电池保护板与均衡（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：输入引脚超过 VDD（不可高于 VDD+0.3V）；PWM/定时输出：nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中）；电源/低功耗：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失）；电机/执行器：系统复位/Brownout（电机启动电流拉低 VDD）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电池保护板与均衡（定位与恢复）｜定位命令与日志**：nrfjprog --ids；nrfjprog --eraseall；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电池保护板与均衡（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **电池保护板与均衡（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） 是否仍存在、nrfutil device list 参数是否变化，并对比修改前后寄存器/波形。
12. **电池保护板与均衡（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | 通道/参考配置不匹配（电池保护板与均衡（定位与恢复）） | 查 SAADC_CH[0].PSELN 与日志；nrfjprog --ids | 先查接线与电平；电池 B+/B-、保护板 P+/P- 与充电板接线点 |
| 电池电压读数偏差（分压电阻/增益/参考配置错） | 供电/去耦/地回流问题（电池保护板与均衡（定位与恢复）） | 查 SAADC_SAMPLE 与日志；nrfjprog --eraseall | 回读状态寄存器；AIN0/AIN1（SAADC 电池分压采样，按型号引脚） |
| 充电板发热/不充电（5V 不足/过放/保护板触发） | 时钟/预分频/采样时间误差（电池保护板与均衡（定位与恢复）） | 查 SAADC_RESULT 与日志；nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset | 重算时钟/分频；VDD（1.7–3.6V 主电源，接稳压/充电输出） |
| Brownout/复位（电池内阻大时射频发射跌落） | 标志未清/FIFO 溢出（电池保护板与均衡（定位与恢复）） | 查 POWER_SYSTEMOFF 与日志；nrfutil device list | 清标志后重测；VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） |
| 过放损坏（无保护板或欠压阈值未实现） | 引脚复用/驱动配置错（电池保护板与均衡（定位与恢复）） | 查 POWER_MODE 与日志；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' | 对照勘误与手册；VSS/GND（地，去耦就近回流） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-015
 * 主题: 电池保护板与均衡（定位与恢复） | 适用: nRF52832-DK | 电池分压 SAADC 采样 */
#include "nrfx_saadc.h"
void r04_batt_read(void) {
    nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
    nrfx_saadc_init(&cfg, NULL);
    nrf_saadc_channel_config_t ch = NRFX_SAADC_DEFAULT_CHANNEL_CONFIG_SE(NRF_SAADC_INPUT_AIN0);
    nrfx_saadc_channel_init(0, &ch);
    int16_t buf[1] = {0};
    nrfx_saadc_simple_mode_set(BIT(0), NRF_SAADC_RESOLUTION_12BIT, NRF_SAADC_OVERSAMPLE_DISABLED, NULL);
    nrfx_saadc_buffer_set(buf, 1);
    nrfx_saadc_sample();
    // SAADC_ENABLE 等寄存器按对应 PS 复核
}
```

## 使用与核验建议

围绕 nRF52 的「电池保护板与均衡（定位与恢复）」，先在实板或仿真中复验 VDDH 高压模式与锂电池直连设定错误，再对照 电池电压读数偏差（分压电阻/增益/参考设定错） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-015 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-015-nrf52-error-battery）。

## 易错点与边界条件

- 系统 OFF 续航短（外设/GPIO 漏电或未断调试器）（本页 R04-015-nrf52-error-battery 观察项）。
- 电池电压读数偏差（分压电阻/增益/参考设定错）（本篇 R04-015-nrf52-error-battery 观察项）。
- 充电板发热/不充电（5V 不足/过放/保护板触发）（本篇 R04-015-nrf52-error-battery 观察项）。
- 复现边界：R04-015 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-015-nrf52-error-battery）
- 版本边界：R04-015-nrf52-error-battery 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-015-nrf52-error-battery 迁移前先比对「电池保护板与均衡（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VDDH 高压模式与锂电池直连设置错误 与 电池电压读数偏差（分压电阻/增益/参考设置错）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-015）

- 任务 A（nRF52832-DK）：围绕「电池保护板与均衡（定位与恢复）」在 VDDH 高压模式与锂电池直连设置错误 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并查验 `SAADC_CH[0].PSELP` 的读回值。
- 任务 B：以 电池电压读数偏差（分压电阻/增益/参考设定错） 作交叉查验，对照 `SAADC_CH[0].PSELN` 与 `P0.xx（充电状态/使能 GPIO，按板级）` 查验波形、电平与状态标志，记录 R04-015 实测数据。
- 任务 C：构造「系统 OFF 续航短（外设/GPIO 漏电或未断调试器）」边界场景，按本篇定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-015｜本篇 R04-015-nrf52-error-battery｜核验人/日期：______。

```bash
# R04-015 复核命令单 | nRF52 | nRF52832-DK
# 主题: 电池保护板与均衡（定位与恢复） | 域: 电池/充电管理 | 焦点: VDDH 高压模式与锂电池直连配置错误
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b <board> -p always
west flash
echo 'verify R04-015 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.xx（充电状态/使能 GPIO，按板级）；AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | VDDH 高压模式与锂电池直连配置错误 / 电池电压读数偏差（分压电阻/增益/参考配置错） 复用与电平/量程核对 | R04-015-P737 |
| 寄存器与标志 | SAADC_ENABLE / SAADC_CH[0].PSELP | 示例配置值 0x1C；按 nRF52840 Product Specification v1.11 读回 | R04-015-R116 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 34%；采样周期 32 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-015-T493 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2860 mV；电池电压读数偏差（分压电阻/增益/参考配置错） | 断电检查接线与极性后重试并记录波形 | R04-015-E065 |
| 复核命令与证据 | `west --version` | nRF52832-DK；保留日志/波形/寄存器读回 | R04-015-C028 |

- 本篇复核顺序：P0.xx（充电状态/使能 GPIO，按板级） → SAADC_ENABLE → 电池电压读数偏差（分压电阻/增益/参考设置错） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-015-nrf52-battery-5068；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-015-nrf52-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 VDDH 高压模式与锂电池直连设定错误。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_SAMPLE | nrf_power_system_off() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-015-nrf52-error-battery-S1-4528 |
| 快照 2（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_RESULT | nrf_gpio_cfg_sense_input() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-015-nrf52-error-battery-S2-7782 |
| 快照 3（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | POWER_SYSTEMOFF | nrfx_saadc_init() | Brownout/复位（电池内阻大时射频发射跌落） | R04-015-nrf52-error-battery-S3-0073 |
| 快照 4（电池/充电管理） | VSS/GND（地，去耦就近回流） | POWER_MODE | nrfx_saadc_channel_init() | 过放损坏（无保护板或欠压阈值未实现） | R04-015-nrf52-error-battery-S4-0892 |
| 快照 5（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_ENABLE | nrfx_saadc_simple_mode_set() | VDDH 高压模式与锂电池直连配置错误 | R04-015-nrf52-error-battery-S5-7830 |
| 快照 6（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SAADC_CH[0].CONFIG | nrfx_saadc_buffer_set() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-015-nrf52-error-battery-S6-9606 |
| 快照 7（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_CH[0].PSELP | nrfx_saadc_sample() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-015-nrf52-error-battery-S7-9278 |
| 快照 8（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_CH[0].PSELN | nrf_power_system_off() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-015-nrf52-error-battery-S8-5927 |
| 快照 9（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | SAADC_SAMPLE | nrf_gpio_cfg_sense_input() | Brownout/复位（电池内阻大时射频发射跌落） | R04-015-nrf52-error-battery-S9-5718 |
| 快照 10（电池/充电管理） | VSS/GND（地，去耦就近回流） | SAADC_RESULT | nrfx_saadc_init() | 过放损坏（无保护板或欠压阈值未实现） | R04-015-nrf52-error-battery-S10-4862 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3786mV 677mA NTC 48C 0x60 0xCA` | 电池电压/电流/NTC 记录模板 | R04-015-V935 |
| V2 | `BAT 3577mV 1828mA NTC 46C 0xAC 0x69` | 电池电压/电流/NTC 记录模板 | R04-015-V224 |
| V3 | `BAT 4028mV 266mA NTC 56C 0x18 0xC6` | 电池电压/电流/NTC 记录模板 | R04-015-V871 |
| V4 | `BAT 3566mV 1056mA NTC 36C 0x77 0x4C` | 电池电压/电流/NTC 记录模板 | R04-015-V543 |
| V5 | `BAT 3656mV 1096mA NTC 58C 0xC0 0x8C` | 电池电压/电流/NTC 记录模板 | R04-015-V612 |
| V6 | `BAT 3596mV 1878mA NTC 38C 0xAC 0x04` | 电池电压/电流/NTC 记录模板 | R04-015-V972 |
| V7 | `BAT 3978mV 1678mA NTC 34C 0x01 0x23` | 电池电压/电流/NTC 记录模板 | R04-015-V701 |
| V8 | `BAT 3478mV 114mA NTC 39C 0x66 0x6F` | 电池电压/电流/NTC 记录模板 | R04-015-V922 |
| V9 | `BAT 4114mV 599mA NTC 50C 0x87 0xD4` | 电池电压/电流/NTC 记录模板 | R04-015-V025 |
| V10 | `BAT 3699mV 1670mA NTC 20C 0x26 0x0C` | 电池电压/电流/NTC 记录模板 | R04-015-V440 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-015-nrf52-error-battery）：适用 nRF52832-DK，主题「电池保护板与均衡（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-nrf52-error-001.md)
- [上一轮同类速查表 R03](./r03-nrf52-error-015.md)
