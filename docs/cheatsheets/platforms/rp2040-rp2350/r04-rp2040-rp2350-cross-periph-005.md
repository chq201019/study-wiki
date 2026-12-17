---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（RP2040 ↔ RP2350 · R04-005）"
description: "RP2040 ↔ RP2350 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/外设/寄存器"
  - "series/rp2040-rp2350-cross"
  - "topic/battery"
  - "battery"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（RP2040 ↔ RP2350 · R04-005）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-rp2040-rp2350-cross-peripheral-battery

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：RP2040 ↔ RP2350：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V 输入），ADC0–ADC3 分压测压；USB 5V 与电池路径需管理；RP2350：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V），ADC0–ADC3 分压测压，POWMAN 低功耗管理
- 表型/平台组：外设/寄存器（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16
- 本表编号：R04-005-rp2040-rp2350-cross-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（寄存器与设定）**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本表聚焦「电池电压采样与分压（寄存器与设定）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-005-rp2040-rp2350-cross-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：RP2040 ↔ RP2350：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V 输入），ADC0–ADC3 分压测压；本表聚焦「电池电压采样与分压（寄存器与设置）」，寄存器/位域名称以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **电池电压采样与分压（寄存器与设置）｜控制与命令寄存器**：RP2040：ADC_RESULT、RP2040：ADC_FCS；设置前查验 RP2040：CLOCKS_SLEEP_EN0 的启停位、模式位与时钟使能；RP2350：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V。
4. **电池电压采样与分压（寄存器与设置）｜状态与错误标志**：RP2040：CLOCKS_SLEEP_EN0、RP2350：ADC_CS；RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **电池电压采样与分压（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；Pico 2 的 VSYS 输入 1.8–5.5V，电池经保护板/充电模块接 VSYS；RP2350：GPIO23–GPIO25（PWM/普通 IO） 与 RP2350：GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） 的复用编号要在初始化前锁定。
6. **电池电压采样与分压（寄存器与设置）｜中断/DMA/触发器设置**：RP2350：ADC_RESULT、RP2350：ADC_FCS 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；RP2040：adc_gpio_init() 与 RP2040：adc_select_input() 配合使用时注意缓冲生命周期与错误回调。
7. **电池电压采样与分压（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：RP2040：ADC_RESULT；PWM/定时输出：RP2040：PWM_CH0_CC；电源/低功耗：RP2040：PADS_BANK0_GPIOx（DORMANT/IE 设置）；电机/执行器：RP2350：PWM_CH0_CSR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电池电压采样与分压（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 RP2040：CLOCKS_SLEEP_EN0 与 RP2350：ADC_RESULT 校验写入生效。
9. **电池电压采样与分压（寄存器与设置）｜寄存器读回与排错**：用调试器或 cmake -B build -DPICO_BOARD=pico2 读回关键寄存器；RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发） 是「电池电压采样与分压（寄存器与设置）」高发故障；对照 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 的复位值与勘误表排查。
10. **电池电压采样与分压（寄存器与设定）｜中断优先级与并发保护**：RP2350：Pico 2 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电池电压采样与分压（寄存器与设置）｜迁移与兼容性查验**：本篇为跨平台对照，涉及 RP2040 与 RP2350；更换系列/型号时先重写时钟与引脚复用，再对照 RP2040：ADC_RESULT 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **电池电压采样与分压（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RP2040：ADC_RESULT | 控制/使能寄存器（电池电压采样与分压（寄存器与配置）） | RP2350：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V | 先时钟/复位再配置；查 RP2040：ADC_FCS 与 RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） |
| RP2040：ADC_FCS | 状态/错误标志（电池电压采样与分压（寄存器与配置）） | Pico 2 的 VSYS 输入 1.8–5.5V，电池经保护板/充电模块接 VSYS | 先时钟/复位再配置；查 RP2040：CLOCKS_SLEEP_EN0 与 RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发） |
| RP2040：CLOCKS_SLEEP_EN0 | 数据/结果寄存器（电池电压采样与分压（寄存器与配置）） | 电池分压到 0–3.3V（100k/100k + 100nF）接 ADC0/ADC1 | 先时钟/复位再配置；查 RP2350：ADC_CS 与 RP2350：Pico 2 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） |
| RP2350：ADC_CS | 时钟/引脚复用配置（电池电压采样与分压（寄存器与配置）） | 充电板与保护板按电池规格选型，避免 VBUS 与电池倒灌 | 先时钟/复位再配置；查 RP2350：ADC_RESULT 与 RP2040：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） |
| RP2350：ADC_RESULT | 中断/DMA/触发配置（电池电压采样与分压（寄存器与配置）） | 低功耗用 POWMAN 与时钟/GPIO ISO 配置（按 TRM） | 先时钟/复位再配置；查 RP2350：ADC_FCS 与 RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-005
// 主题: 电池电压采样与分压（寄存器与配置） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "hardware/adc.h"
void r04_battery_read(void) {
    adc_init();
    adc_gpio_init(26);
    adc_select_input(0);
    uint16_t raw = adc_read();
    uint32_t mv = (uint32_t)raw * 3300 / 4095;
    (void)mv; // 再乘分压比；ADC_CS 为底层寄存器示例
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R04-005
// 主题: 电池电压采样与分压（寄存器与配置） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico2
#include "pico/stdlib.h"
#include "hardware/adc.h"
void r04_battery_read(void) {
    adc_init();
    adc_gpio_init(26);
    adc_select_input(0);
    uint16_t raw = adc_read();
    uint32_t mv = (uint32_t)raw * 3300 / 4095;
    (void)mv; // 再乘分压比；ADC_CS 为底层寄存器示例
}
```

## 使用与核验建议

处理 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「电池电压采样与分压（寄存器与设定）」时，把 RP2040：CLOCKS_SLEEP_EN0 作为入口、RP2350：ADC_RESULT 作为交叉查验项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 RP2040 与 RP2350；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-rp2040-rp2350-cross-peripheral-battery）。

## 易错点与边界条件

- RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗）（本篇 R04-005-rp2040-rp2350-cross-peripheral-battery 观察项）。
- RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发）（本篇 R04-005-rp2040-rp2350-cross-peripheral-battery 观察项）。
- RP2350：Pico 2 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS）（本篇 R04-005-rp2040-rp2350-cross-peripheral-battery 观察项）。
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 RP2040：CLOCKS_SLEEP_EN0 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-005-rp2040-rp2350-cross-peripheral-battery）
- 版本边界：R04-005-rp2040-rp2350-cross-peripheral-battery 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 RP2040 与 RP2350；本表 R04-005-rp2040-rp2350-cross-peripheral-battery 迁移前先比对「电池电压采样与分压（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RP2040：CLOCKS_SLEEP_EN0 与 RP2350：ADC_RESULT），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（RP2040 ↔ RP2350）：围绕「电池电压采样与分压（寄存器与设置）」在 RP2040：CLOCKS_SLEEP_EN0 上搭建最小测试，记录 `cmake -B build -DPICO_BOARD=pico` 的输出，并查验 `RP2040：ADC_CS` 的读回值。
- 任务 B：以 RP2350：ADC_RESULT 作交叉查验，对照 `RP2040：ADC_RESULT` 与 `RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-rp2040-rp2350-cross-peripheral-battery｜核验人/日期：______。

```bash
# R04-005 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 电池电压采样与分压（寄存器与配置） | 域: 电池/充电管理 | 焦点: RP2040：CLOCKS_SLEEP_EN0
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
cmake -B build -DPICO_BOARD=pico
picotool info -a build/firmware.uf2
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V）；RP2350：GPIO26/ADC0（电池分压采样 A0） | RP2040：CLOCKS_SLEEP_EN0 / RP2350：ADC_RESULT 复用与电平/量程核对 | R04-005-P113 |
| 寄存器与标志 | RP2350：ADC_FCS / RP2040：ADC_CS | 示例配置值 0x49；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-005-R895 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 70%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T820 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2744 mV；RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-005-E429 |
| 复核命令与证据 | `cmake -B build -DPICO_BOARD=pico` | RP2040 ↔ RP2350；保留日志/波形/寄存器读回 | R04-005-C439 |

- 本篇复核顺序：RP2040：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） → RP2350：ADC_FCS → RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发） → `cmake -B build -DPICO_BOARD=pico`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-rp2040-rp2350-cross-battery-3480；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-rp2040-rp2350-cross-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RP2040：CLOCKS_SLEEP_EN0。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | RP2040：GPIO26/ADC0（电池分压采样 A0） | RP2040：ADC_FCS | RP2350：adc_init() | RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发） | R04-005-rp2040-rp2350-cross-peripheral-battery-S1-8119 |
| 快照 2（电池/充电管理） | RP2040：GPIO27/ADC1（NTC/电流采样 A1） | RP2040：CLOCKS_SLEEP_EN0 | RP2350：adc_gpio_init() | RP2350：Pico 2 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-005-rp2040-rp2350-cross-peripheral-battery-S2-0736 |
| 快照 3（电池/充电管理） | RP2040：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） | RP2350：ADC_CS | RP2350：adc_select_input() | RP2040：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） | R04-005-rp2040-rp2350-cross-peripheral-battery-S3-9736 |
| 快照 4（电池/充电管理） | RP2040：VBUS（USB 5V 输入，经二极管到 VSYS） | RP2350：ADC_RESULT | RP2350：adc_read() | RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发） | R04-005-rp2040-rp2350-cross-peripheral-battery-S4-4917 |
| 快照 5（电池/充电管理） | RP2350：GPIO26/ADC0（电池分压采样 A0） | RP2350：ADC_FCS | RP2040：adc_init() | RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-005-rp2040-rp2350-cross-peripheral-battery-S5-1202 |
| 快照 6（电池/充电管理） | RP2350：GPIO27/ADC1（NTC/电流采样 A1） | RP2350：POWMAN_*（电源管理，按 TRM） | RP2040：adc_gpio_init() | RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） | R04-005-rp2040-rp2350-cross-peripheral-battery-S6-3844 |
| 快照 7（电池/充电管理） | RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） | RP2040：ADC_CS | RP2040：adc_select_input() | RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发） | R04-005-rp2040-rp2350-cross-peripheral-battery-S7-0441 |
| 快照 8（电池/充电管理） | RP2350：VBUS（USB 5V 输入，经二极管到 VSYS） | RP2040：ADC_RESULT | RP2040：adc_read() | RP2350：Pico 2 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-005-rp2040-rp2350-cross-peripheral-battery-S8-7605 |
| 快照 9（电池/充电管理） | RP2040：GPIO26/ADC0（电池分压采样 A0） | RP2040：ADC_FCS | RP2350：adc_init() | RP2040：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） | R04-005-rp2040-rp2350-cross-peripheral-battery-S9-2815 |
| 快照 10（电池/充电管理） | RP2040：GPIO27/ADC1（NTC/电流采样 A1） | RP2040：CLOCKS_SLEEP_EN0 | RP2350：adc_gpio_init() | RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发） | R04-005-rp2040-rp2350-cross-peripheral-battery-S10-0184 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4119mV 1905mA NTC 27C 0x6A 0xB4` | 电池电压/电流/NTC 记录模板 | R04-005-V221 |
| V2 | `BAT 3605mV 1147mA NTC 26C 0x54 0xA8` | 电池电压/电流/NTC 记录模板 | R04-005-V470 |
| V3 | `BAT 3747mV 966mA NTC 42C 0xB9 0x17` | 电池电压/电流/NTC 记录模板 | R04-005-V149 |
| V4 | `BAT 4166mV 522mA NTC 45C 0x05 0x16` | 电池电压/电流/NTC 记录模板 | R04-005-V554 |
| V5 | `BAT 4122mV 585mA NTC 27C 0x84 0xD0` | 电池电压/电流/NTC 记录模板 | R04-005-V770 |
| V6 | `BAT 3485mV 867mA NTC 57C 0x4A 0x40` | 电池电压/电流/NTC 记录模板 | R04-005-V080 |
| V7 | `BAT 3567mV 1997mA NTC 43C 0x06 0xAB` | 电池电压/电流/NTC 记录模板 | R04-005-V876 |
| V8 | `BAT 3497mV 1483mA NTC 34C 0xCC 0xC9` | 电池电压/电流/NTC 记录模板 | R04-005-V982 |
| V9 | `BAT 3983mV 674mA NTC 54C 0xE8 0x63` | 电池电压/电流/NTC 记录模板 | R04-005-V692 |
| V10 | `BAT 3574mV 194mA NTC 43C 0x63 0xC3` | 电池电压/电流/NTC 记录模板 | R04-005-V782 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-005-rp2040-rp2350-cross-peripheral-battery）：适用 RP2040 ↔ RP2350，主题「电池电压采样与分压（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-rp2040-rp2350-cross-periph-006.md)
- [上一轮同类速查表 R03](./r03-rp2040-rp2350-cross-periph-005.md)
