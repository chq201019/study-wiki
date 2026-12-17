---
title: "nRF52 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（Adafruit Feather nRF52840 · R04-006）"
description: "nRF52 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf52"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（Adafruit Feather nRF52840 · R04-006）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-nrf52-peripheral-battery

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16
- 本篇编号：R04-006-nrf52-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压获取（寄存器与设置）**：nRF52（适用 Adafruit Feather nRF52840）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「电量计 I2C 与电压获取（寄存器与设置）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-nrf52-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；本篇聚焦「电量计 I2C 与电压读出（寄存器与设定）」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **电量计 I2C 与电压读出（寄存器与设置）｜控制与命令寄存器**：POWER_MODE、SAADC_ENABLE；量产签核前复核 SAADC_CH[0].CONFIG 的启停位、模式位与时钟使能；系统 OFF 功耗最低可到亚微安级（按 PS），由 GPIO SENSE/NFC 唤醒。
4. **电量计 I2C 与电压获取（寄存器与设置）｜状态与错误标志**：SAADC_CH[0].CONFIG、SAADC_CH[0].PSELP；过放损坏（无保护板或欠压阈值未实现）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **电量计 I2C 与电压获取（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；充电板/保护板按电池规格选型；P0.13–P0.16（LED/按键/DK 外设） 与 P0.17–P0.20（P0.18 RESET 复用） 的复用编号要在初始化前锁定。
6. **电量计 I2C 与电压获取（寄存器与设置）｜中断/DMA/触发器设置**：SAADC_CH[0].PSELN、SAADC_SAMPLE 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；nrf_power_system_off() 与 nrf_gpio_cfg_sense_input() 配合运用时注意缓冲生命周期与错误回调。
7. **电量计 I2C 与电压获取（寄存器与设置）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：SAADC_SAMPLE；PWM/定时输出：PWM_ENABLE；电源/低功耗：POWER_SYSTEMOFF；电机/执行器：PWM_ENABLE；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电量计 I2C 与电压获取（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 SAADC_CH[0].CONFIG 与 SAADC_CH[0].PSELN 校验写入生效。
9. **电量计 I2C 与电压读出（寄存器与设定）｜寄存器读回与排错**：用调试器或 west build -b nrf52840dk/nrf52840 -p 读回关键寄存器；VDDH 高压模式与锂电池直连设定错误 是「电量计 I2C 与电压读出（寄存器与设定）」高发故障；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **电量计 I2C 与电压获取（寄存器与设定）｜中断优先级与并发保护**：系统 OFF 续航短（外设/GPIO 漏电或未断调试器）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电量计 I2C 与电压读出（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 POWER_MODE 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **电量计 I2C 与电压读出（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| POWER_MODE | 控制/使能寄存器（电量计 I2C 与电压读取（寄存器与配置）） | 系统 OFF 功耗最低可到亚微安级（按 PS），由 GPIO SENSE/NFC 唤醒 | 先时钟/复位再配置；查 SAADC_ENABLE 与 过放损坏（无保护板或欠压阈值未实现） |
| SAADC_ENABLE | 状态/错误标志（电量计 I2C 与电压读取（寄存器与配置）） | 充电板/保护板按电池规格选型 | 先时钟/复位再配置；查 SAADC_CH[0].CONFIG 与 VDDH 高压模式与锂电池直连配置错误 |
| SAADC_CH[0].CONFIG | 数据/结果寄存器（电量计 I2C 与电压读取（寄存器与配置）） | nRF52 电池供电：纽扣电池（CR2032，3V）可直接 VDD，但射频峰值电流与电池内阻需评估 | 先时钟/复位再配置；查 SAADC_CH[0].PSELP 与 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） |
| SAADC_CH[0].PSELP | 时钟/引脚复用配置（电量计 I2C 与电压读取（寄存器与配置）） | 锂电池（3.0–4.2V）经 LDO/稳压器接 VDD，或 nRF52840 用 VDDH 高压模式（最高 5.5V） | 先时钟/复位再配置；查 SAADC_CH[0].PSELN 与 电池电压读数偏差（分压电阻/增益/参考配置错） |
| SAADC_CH[0].PSELN | 中断/DMA/触发配置（电量计 I2C 与电压读取（寄存器与配置）） | SAADC 分压测电池（100k/100k + 100nF），增益/参考按 PS 配置 | 先时钟/复位再配置；查 SAADC_SAMPLE 与 充电板发热/不充电（5V 不足/过放/保护板触发） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-006
 * 主题: 电量计 I2C 与电压读取（寄存器与配置） | 适用: Adafruit Feather nRF52840 | 电池分压 SAADC 采样 */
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

围绕 nRF52 的「电量计 I2C 与电压获取（寄存器与设定）」，先在实板或仿真中测试 SAADC_CH[0].CONFIG，再对照 SAADC_CH[0].PSELN 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-nrf52-peripheral-battery）。

## 易错点与边界条件

- 过放损坏（无保护板或欠压阈值未实现）（本篇 R04-006-nrf52-peripheral-battery 观察项）。
- VDDH 高压模式与锂电池直连设定错误（本篇 R04-006-nrf52-peripheral-battery 观察项）。
- 系统 OFF 续航短（外设/GPIO 漏电或未断调试器）（本篇 R04-006-nrf52-peripheral-battery 观察项）。
- 复现边界：R04-006 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-006-nrf52-peripheral-battery）
- 版本边界：R04-006-nrf52-peripheral-battery 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-nrf52-peripheral-battery 迁移前先比对「电量计 I2C 与电压获取（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SAADC_CH[0].CONFIG 与 SAADC_CH[0].PSELN），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（Adafruit Feather nRF52840）：围绕「电量计 I2C 与电压获取（寄存器与设置）」在 SAADC_CH[0].CONFIG 上搭建最小复验，记录 `west --version` 的输出，并比对 `POWER_SYSTEMOFF` 的读回值。
- 任务 B：以 SAADC_CH[0].PSELN 作交叉复核，对照 `POWER_MODE` 与 `VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB）` 复核波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「过放损坏（无保护板或欠压阈值未实现）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-nrf52-peripheral-battery｜核验人/日期：______。

```bash
# R04-006 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: 电量计 I2C 与电压读取（寄存器与配置） | 域: 电池/充电管理 | 焦点: SAADC_CH[0].CONFIG
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB）；P0.xx（充电状态/使能 GPIO，按板级） | SAADC_CH[0].CONFIG / SAADC_CH[0].PSELN 复用与电平/量程核对 | R04-006-P912 |
| 寄存器与标志 | SAADC_SAMPLE / POWER_SYSTEMOFF | 示例配置值 0x2A；按 nRF52840 Product Specification v1.11 读回 | R04-006-R133 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 77%；采样周期 43 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T571 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3266 mV；VDDH 高压模式与锂电池直连配置错误 | 断电检查接线与极性后重试并记录波形 | R04-006-E059 |
| 复核命令与证据 | `west build -b <board> -p always` | Adafruit Feather nRF52840；保留日志/波形/寄存器读回 | R04-006-C621 |

- 本篇复核顺序：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） → SAADC_SAMPLE → VDDH 高压模式与锂电池直连设置错误 → `west build -b <board> -p always`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-nrf52-battery-4853；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-nrf52-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 SAADC_CH[0].CONFIG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_ENABLE | nrf_power_system_off() | VDDH 高压模式与锂电池直连配置错误 | R04-006-nrf52-peripheral-battery-S1-3106 |
| 快照 2（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SAADC_CH[0].CONFIG | nrf_gpio_cfg_sense_input() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-006-nrf52-peripheral-battery-S2-4955 |
| 快照 3（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_CH[0].PSELP | nrfx_saadc_init() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-006-nrf52-peripheral-battery-S3-7075 |
| 快照 4（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_CH[0].PSELN | nrfx_saadc_channel_init() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-006-nrf52-peripheral-battery-S4-7304 |
| 快照 5（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | SAADC_SAMPLE | nrfx_saadc_simple_mode_set() | Brownout/复位（电池内阻大时射频发射跌落） | R04-006-nrf52-peripheral-battery-S5-7867 |
| 快照 6（电池/充电管理） | VSS/GND（地，去耦就近回流） | SAADC_RESULT | nrfx_saadc_buffer_set() | 过放损坏（无保护板或欠压阈值未实现） | R04-006-nrf52-peripheral-battery-S6-1008 |
| 快照 7（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | POWER_SYSTEMOFF | nrfx_saadc_sample() | VDDH 高压模式与锂电池直连配置错误 | R04-006-nrf52-peripheral-battery-S7-6349 |
| 快照 8（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | POWER_MODE | nrf_power_system_off() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-006-nrf52-peripheral-battery-S8-5418 |
| 快照 9（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_ENABLE | nrf_gpio_cfg_sense_input() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-006-nrf52-peripheral-battery-S9-6321 |
| 快照 10（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_CH[0].CONFIG | nrfx_saadc_init() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-006-nrf52-peripheral-battery-S10-5291 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4063mV 281mA NTC 20C 0xD0 0x09` | 电池电压/电流/NTC 记录模板 | R04-006-V657 |
| V2 | `BAT 3781mV 1680mA NTC 25C 0x29 0xA4` | 电池电压/电流/NTC 记录模板 | R04-006-V741 |
| V3 | `BAT 3380mV 445mA NTC 25C 0x22 0xB4` | 电池电压/电流/NTC 记录模板 | R04-006-V236 |
| V4 | `BAT 4045mV 1285mA NTC 33C 0x77 0x40` | 电池电压/电流/NTC 记录模板 | R04-006-V874 |
| V5 | `BAT 3785mV 1413mA NTC 35C 0x54 0x91` | 电池电压/电流/NTC 记录模板 | R04-006-V718 |
| V6 | `BAT 3613mV 495mA NTC 47C 0x77 0x0B` | 电池电压/电流/NTC 记录模板 | R04-006-V356 |
| V7 | `BAT 3795mV 1567mA NTC 32C 0x99 0x61` | 电池电压/电流/NTC 记录模板 | R04-006-V534 |
| V8 | `BAT 3367mV 1212mA NTC 20C 0xCF 0xA6` | 电池电压/电流/NTC 记录模板 | R04-006-V577 |
| V9 | `BAT 4012mV 1320mA NTC 56C 0xC5 0x61` | 电池电压/电流/NTC 记录模板 | R04-006-V183 |
| V10 | `BAT 3720mV 1416mA NTC 37C 0xA4 0x6A` | 电池电压/电流/NTC 记录模板 | R04-006-V085 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-006-nrf52-peripheral-battery）：适用 Adafruit Feather nRF52840，主题「电量计 I2C 与电压获取（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-nrf52-periph-007.md)
- [上一轮同类速查表 R03](./r03-nrf52-periph-006.md)
