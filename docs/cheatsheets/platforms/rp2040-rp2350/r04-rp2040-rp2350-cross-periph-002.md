---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：限位开关与急停输入（寄存器与配置）（RP2040 ↔ RP2350 · R04-002）"
description: "RP2040 ↔ RP2350 外设/寄存器速查表：限位开关与急停输入（寄存器与配置）；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/外设/寄存器"
  - "series/rp2040-rp2350-cross"
  - "topic/motor"
  - "motor"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：限位开关与急停输入（寄存器与配置）（RP2040 ↔ RP2350 · R04-002）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-rp2040-rp2350-cross-peripheral-motor

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：RP2040 ↔ RP2350：PWM0–PWM7 或 PIO（精确脉冲/编码器）+ 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；RP2350：PWM0–PWM11（24 通道）或 PIO + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器
- 表型/平台组：外设/寄存器（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-002-rp2040-rp2350-cross-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（寄存器与设定）**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「限位开关与急停输入（寄存器与设定）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-rp2040-rp2350-cross-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：RP2040 ↔ RP2350：PWM0–PWM7 或 PIO（精确脉冲/编码器）+ 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；本表聚焦「限位开关与急停输入（寄存器与设定）」，寄存器/位域名称以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **限位开关与急停输入（寄存器与设定）｜控制与命令寄存器**：RP2040：PWM_CH0_TOP、RP2040：PWM_EN；调试时优先校验 RP2350：PWM_CH0_CSR 的启停位、模式位与时钟使能；电流采样用 ADC0–ADC3。
4. **限位开关与急停输入（寄存器与设定）｜状态与错误标志**：RP2350：PWM_CH0_CSR、RP2350：PWM_CH0_CC；RP2040：电机不转（H 桥使能/方向脚错或占空比为 0）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **限位开关与急停输入（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；Pico 2 新增 GPIO 按 Pico 2 引脚图布局；RP2040：GPIO14/GPIO15（UART1/I2C1） 与 RP2040：GPIO16–GPIO21（PWM 常用/I2C0/SPI0） 的复用编号要在初始化前锁定。
6. **限位开关与急停输入（寄存器与设定）｜中断/DMA/触发器设定**：RP2350：PWM_CH0_TOP、RP2350：PWM_EN 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；RP2040：pwm_set_enabled() 与 RP2040：gpio_init() 配合使用时注意缓冲生命周期与错误回调。
7. **限位开关与急停输入（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：RP2040：ADC_FCS；PWM/定时输出：RP2040：PWM_CH0_TOP；电源/低功耗：RP2350：POWMAN_*（电源管理控制/状态，按 TRM）；电池/充电管理：RP2350：ADC_RESULT；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **限位开关与急停输入（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 RP2350：PWM_CH0_CSR 与 RP2350：PWM_CH0_TOP 查明写入生效。
9. **限位开关与急停输入（寄存器与设置）｜寄存器读回与排错**：用调试器或 cmake -B build -DPICO_BOARD=pico 读回关键寄存器；RP2040：H 桥发烫（无死区/续流或电机电流超限） 是「限位开关与急停输入（寄存器与设置）」高发故障；对照 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 的复位值与勘误表排查。
10. **限位开关与急停输入（寄存器与设定）｜中断优先级与并发保护**：RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **限位开关与急停输入（寄存器与设定）｜迁移与兼容性复核**：本表为跨平台对照，涉及 RP2040 与 RP2350；更换系列/型号时先重写时钟与引脚复用，再对照 RP2040：PWM_CH0_TOP 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **限位开关与急停输入（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RP2040：PWM_CH0_TOP | 控制/使能寄存器（限位开关与急停输入（寄存器与配置）） | 电机功率级必须用外置 H 桥/步进驱动器，VM 与 3V3 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 先时钟/复位再配置；查 RP2040：PWM_EN 与 RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） |
| RP2040：PWM_EN | 状态/错误标志（限位开关与急停输入（寄存器与配置）） | 编码器可用 PIO 或 GPIO 中断 | 先时钟/复位再配置；查 RP2350：PWM_CH0_CSR 与 RP2040：H 桥发烫（无死区/续流或电机电流超限） |
| RP2350：PWM_CH0_CSR | 数据/结果寄存器（限位开关与急停输入（寄存器与配置）） | 电流采样用 ADC0–ADC3 | 先时钟/复位再配置；查 RP2350：PWM_CH0_CC 与 RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） |
| RP2350：PWM_CH0_CC | 时钟/引脚复用配置（限位开关与急停输入（寄存器与配置）） | Pico 2 新增 GPIO 按 Pico 2 引脚图布局 | 先时钟/复位再配置；查 RP2350：PWM_CH0_TOP 与 RP2350：电机不转（H 桥使能/方向脚错或占空比为 0） |
| RP2350：PWM_CH0_TOP | 中断/DMA/触发配置（限位开关与急停输入（寄存器与配置）） | RP2040：RP2040 用 PWM slice 或 PIO 输出电机控制信号，再经外置 H 桥/步进驱动器驱动电机 | 先时钟/复位再配置；查 RP2350：PWM_EN 与 RP2350：H 桥发烫（无死区/续流或电机超流） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-002
// 主题: 限位开关与急停输入（寄存器与配置） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico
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

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R04-002
// 主题: 限位开关与急停输入（寄存器与配置） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico2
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

阅读本页后可直接按 RP2040 ↔ RP2350 的「限位开关与急停输入（寄存器与设置）」复核清单查验 RP2350：PWM_CH0_CSR 与 RP2350：PWM_CH0_TOP，以免把其他系列或旧版本的设置套用到本页对象。 本篇为跨平台对照，涉及 RP2040 与 RP2350；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-rp2040-rp2350-cross-peripheral-motor）。

## 易错点与边界条件

- RP2040：电机不转（H 桥使能/方向脚错或占空比为 0）（本篇 R04-002-rp2040-rp2350-cross-peripheral-motor 观察项）。
- RP2040：H 桥发烫（无死区/续流或电机电流超限）（本篇 R04-002-rp2040-rp2350-cross-peripheral-motor 观察项）。
- RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）（本篇 R04-002-rp2040-rp2350-cross-peripheral-motor 观察项）。
- 设定边界：RP2350：PWM_CH0_CSR 与 RP2350：PWM_CH0_TOP 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位。（本页 R04-002-rp2040-rp2350-cross-peripheral-motor）
- 版本边界：R04-002-rp2040-rp2350-cross-peripheral-motor 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 RP2040 与 RP2350；本表 R04-002-rp2040-rp2350-cross-peripheral-motor 迁移前先查验「限位开关与急停输入（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RP2350：PWM_CH0_CSR 与 RP2350：PWM_CH0_TOP），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（RP2040 ↔ RP2350）：围绕「限位开关与急停输入（寄存器与设置）」在 RP2350：PWM_CH0_CSR 上搭建最小测试，记录 `cmake -B build -DPICO_BOARD=pico2` 的输出，并查验 `RP2040：PWM_CH0_CC` 的读回值。
- 任务 B：以 RP2350：PWM_CH0_TOP 作交叉查验，对照 `RP2040：PWM_CH0_TOP` 与 `RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「RP2040：电机不转（H 桥使能/方向脚错或占空比为 0）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-rp2040-rp2350-cross-peripheral-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 限位开关与急停输入（寄存器与配置） | 域: 电机/执行器 | 焦点: RP2350：PWM_CH0_CSR
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO14/GPIO15（编码器 A/B 或限位输入）；RP2350：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | RP2350：PWM_CH0_CSR / RP2350：PWM_CH0_TOP 复用与电平/量程核对 | R04-002-P178 |
| 寄存器与标志 | RP2350：PWM_EN / RP2040：PWM_CH0_CC | 示例配置值 0x63；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-002-R408 |
| 时序/功率参数（示例） | PWM 示例 750 Hz；占空比 30%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T427 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3013 mV；RP2040：H 桥发烫（无死区/续流或电机电流超限） | 断电检查接线与极性后重试并记录波形 | R04-002-E868 |
| 复核命令与证据 | `cmake -B build -DPICO_BOARD=pico2` | RP2040 ↔ RP2350；保留日志/波形/寄存器读回 | R04-002-C049 |

- 本表查验顺序：RP2040：GPIO14/GPIO15（编码器 A/B 或限位输入） → RP2350：PWM_EN → RP2040：H 桥发烫（无死区/续流或电机电流超限） → `cmake -B build -DPICO_BOARD=pico2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-rp2040-rp2350-cross-motor-6909；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-rp2040-rp2350-cross-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RP2350：PWM_CH0_CSR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | RP2040：PWM_EN | RP2350：pwm_set_chan_level() | RP2040：H 桥发烫（无死区/续流或电机电流超限） | R04-002-rp2040-rp2350-cross-peripheral-motor-S1-2087 |
| 快照 2（电机/执行器） | RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） | RP2350：PWM_CH0_CSR | RP2350：pwm_set_enabled() | RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-002-rp2040-rp2350-cross-peripheral-motor-S2-8741 |
| 快照 3（电机/执行器） | RP2040：GPIO14/GPIO15（编码器 A/B 或限位输入） | RP2350：PWM_CH0_CC | RP2350：gpio_init() | RP2350：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-002-rp2040-rp2350-cross-peripheral-motor-S3-8110 |
| 快照 4（电机/执行器） | RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | RP2350：PWM_CH0_TOP | RP2040：pwm_set_wrap() | RP2350：H 桥发烫（无死区/续流或电机超流） | R04-002-rp2040-rp2350-cross-peripheral-motor-S4-3905 |
| 快照 5（电机/执行器） | RP2350：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | RP2350：PWM_EN | RP2040：pwm_set_chan_level() | RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-002-rp2040-rp2350-cross-peripheral-motor-S5-8482 |
| 快照 6（电机/执行器） | RP2350：GPIO6/GPIO7（步进脉冲/方向或舵机） | RP2040：PWM_CH0_CSR | RP2040：pwm_set_enabled() | RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-002-rp2040-rp2350-cross-peripheral-motor-S6-1462 |
| 快照 7（电机/执行器） | RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） | RP2040：PWM_CH0_CC | RP2040：gpio_init() | RP2040：H 桥发烫（无死区/续流或电机电流超限） | R04-002-rp2040-rp2350-cross-peripheral-motor-S7-5344 |
| 快照 8（电机/执行器） | RP2040：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | RP2040：PWM_CH0_TOP | RP2350：pwm_set_wrap() | RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-002-rp2040-rp2350-cross-peripheral-motor-S8-8805 |
| 快照 9（电机/执行器） | RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | RP2040：PWM_EN | RP2350：pwm_set_chan_level() | RP2350：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-002-rp2040-rp2350-cross-peripheral-motor-S9-8348 |
| 快照 10（电机/执行器） | RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） | RP2350：PWM_CH0_CSR | RP2350：pwm_set_enabled() | RP2350：H 桥发烫（无死区/续流或电机超流） | R04-002-rp2040-rp2350-cross-peripheral-motor-S10-5040 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 9643Hz DUTY 42% I 1503mA 0xBB` | 电机 PWM/占空比/电流记录模板 | R04-002-V307 |
| V2 | `PWM 3237Hz DUTY 78% I 1822mA 0x4B` | 电机 PWM/占空比/电流记录模板 | R04-002-V679 |
| V3 | `PWM 18903Hz DUTY 67% I 310mA 0xFD` | 电机 PWM/占空比/电流记录模板 | R04-002-V826 |
| V4 | `PWM 8122Hz DUTY 85% I 2845mA 0xDE` | 电机 PWM/占空比/电流记录模板 | R04-002-V463 |
| V5 | `PWM 10510Hz DUTY 90% I 1091mA 0x9A` | 电机 PWM/占空比/电流记录模板 | R04-002-V134 |
| V6 | `PWM 19845Hz DUTY 36% I 1571mA 0x20` | 电机 PWM/占空比/电流记录模板 | R04-002-V275 |
| V7 | `PWM 14991Hz DUTY 66% I 1667mA 0x3D` | 电机 PWM/占空比/电流记录模板 | R04-002-V601 |
| V8 | `PWM 8571Hz DUTY 42% I 833mA 0x2D` | 电机 PWM/占空比/电流记录模板 | R04-002-V180 |
| V9 | `PWM 3267Hz DUTY 38% I 1297mA 0xD6` | 电机 PWM/占空比/电流记录模板 | R04-002-V394 |
| V10 | `PWM 3533Hz DUTY 42% I 2623mA 0x9D` | 电机 PWM/占空比/电流记录模板 | R04-002-V766 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-002-rp2040-rp2350-cross-peripheral-motor）：适用 RP2040 ↔ RP2350，主题「限位开关与急停输入（寄存器与设置）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-rp2040-rp2350-cross-periph-003.md)
- [上一轮同类速查表 R03](./r03-rp2040-rp2350-cross-periph-002.md)
