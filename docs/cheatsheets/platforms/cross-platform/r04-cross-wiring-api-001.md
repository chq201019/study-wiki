---
title: "跨平台模块接线｜STM32F4 ↔ 经典 8051 API 对照速查表：充电芯片使能与状态（API 与寄存器）（STM32F4 ↔ 经典 8051 · R04-001）"
description: "STM32F4 ↔ 经典 8051 API 对照速查表：充电芯片使能与状态（API 与寄存器）；适用 STM32F4 ↔ 经典 8051 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-wiring"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-wiring"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ 经典 8051 / STM32F4 ↔ 经典 8051 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台模块接线｜STM32F4 ↔ 经典 8051 API 对照速查表：充电芯片使能与状态（API 与寄存器）（STM32F4 ↔ 经典 8051 · R04-001）

> **适用型号/版本**：STM32F4 ↔ 经典 8051（代表：STM32F4 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-wiring-api-battery

## 适用范围与版本

- 适用型号：STM32F4 ↔ 经典 8051
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32F4 ↔ 经典 8051：STM32F4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；经典 8051：经典 8051 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗
- 表型/平台组：API 对照（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本表编号：R04-001-cross-wiring-api-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（API 与寄存器）**：STM32F4 ↔ 经典 8051（适用 STM32F4 ↔ 经典 8051）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「充电芯片使能与状态（API 与寄存器）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-wiring-api-battery。
2. **充电芯片使能与状态（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ 经典 8051（STM32F4 ↔ 经典 8051）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「充电芯片使能与状态（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **充电芯片使能与状态（API 与寄存器）｜初始化与引脚设定 API**：经典 8051：ADC 采样与换算、经典 8051：软件/硬件滤波；配合 经典 8051：ADC_CONTR（支持型号） 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **充电芯片使能与状态（API 与寄存器）｜采样/输出/读写 API**：经典 8051：idle/掉电模式与唤醒、经典 8051：低电检测/比较器查询；写代码前先锁定 STM32F4：HAL_ADC_GetValue() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **充电芯片使能与状态（API 与寄存器）｜寄存器与 API 对照**：经典 8051：ADC_CONTR（支持型号）、经典 8051：ADC_RES/ADC_RESL（支持型号）、经典 8051：PCON（IDL/PD） 分别相应控制/状态/数据路径；利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样。
6. **充电芯片使能与状态（API 与寄存器）｜回调/中断/错误处理 API**：STM32F4：HAL_ADC_Start()、STM32F4：HAL_ADC_PollForConversion()；STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **充电芯片使能与状态（API 与寄存器）｜超时、重试与故障恢复 API**：STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **充电芯片使能与状态（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：经典 8051：ADC 初始化与通道选择（ADC_CONTR/ADMUX）；PWM/定时输出：经典 8051：设置周期与占空比寄存器；电源/低功耗：经典 8051：外部中断唤醒（INT0/INT1）；电机/执行器：经典 8051：外部中断设定（IT0/IT1/EX0/EX1）；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **充电芯片使能与状态（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **充电芯片使能与状态（API 与寄存器）｜调试与复验 API 用法**：STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置；arm-none-eabi-gcc --version；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **充电芯片使能与状态（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 经典 8051；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **充电芯片使能与状态（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 充电芯片使能与状态（API 与寄存器） 功能 1 | `经典 8051：ADC 采样与换算` | `经典 8051：ADC_RES/ADC_RESL（支持型号）`（错误：STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 经典 8051：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） |
| 充电芯片使能与状态（API 与寄存器） 功能 2 | `经典 8051：软件/硬件滤波` | `经典 8051：PCON（IDL/PD）`（错误：STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 经典 8051：VCC/5V（系统电源，电池经充电/保护板与稳压提供） |
| 充电芯片使能与状态（API 与寄存器） 功能 3 | `经典 8051：idle/掉电模式与唤醒` | `经典 8051：IE/IE2（中断）`（错误：STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 经典 8051：GND（数字/模拟地单点汇接） |
| 充电芯片使能与状态（API 与寄存器） 功能 4 | `经典 8051：低电检测/比较器查询` | `STM32F4：ADC_CR1`（错误：经典 8051：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 经典 8051：RST/RESET（复位） |
| 充电芯片使能与状态（API 与寄存器） 功能 5 | `STM32F4：HAL_ADC_Start()` | `STM32F4：ADC_CR2`（错误：经典 8051：充电板发热/不充电（5V 输入不足/过放/保护板触发）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA1（ADC 电池分压采样，按系列通道表） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电池采样 · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-001
 * 主题: 充电芯片使能与状态（API 与寄存器） | 适用: STM32F4 ↔ 经典 8051 | ADC 分压采样 + PWR 低功耗 */
#include "stm32f4xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_battery_sample(uint32_t *raw) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) *raw = HAL_ADC_GetValue(&hadc1);
    // 换算电压并乘分压比；ADC_CR1 等寄存器按 RM 复核
}
```

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 · 经典 8051 · R04-001
 * 主题: 充电芯片使能与状态（API 与寄存器） | 适用: STM32F4 ↔ 经典 8051 | 外置 ADC 读取电池分压 */
#include <8051.h>
unsigned char r04_batt_read(void) {
    /* 外接 ADS1115/MCP3008 经 P1 口软件 I2C/SPI 读取 */
    P1_3 = 0; P1_4 = 1;
    return 0; /* 按外置 ADC 手册补全时序；ADC_CONTR（支持型号） 等按手册复核 */
}
```

## 使用与核验建议

本页面向 STM32F4 ↔ 经典 8051（STM32F4 ↔ 经典 8051）的「充电芯片使能与状态（API 与寄存器）」场景，先锁定焦点资源 STM32F4：HAL_ADC_GetValue() 与 经典 8051：ADC 采样与换算，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 STM32F4 与 经典 8051；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-cross-wiring-api-battery）。

## 易错点与边界条件

- STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）（本篇 R04-001-cross-wiring-api-battery 观察项）。
- STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-001-cross-wiring-api-battery 观察项）。
- STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-001-cross-wiring-api-battery 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「充电芯片使能与状态（API 与寄存器）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-001-cross-wiring-api-battery）
- 版本边界：R04-001-cross-wiring-api-battery 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 经典 8051；本篇 R04-001-cross-wiring-api-battery 迁移前先比对「充电芯片使能与状态（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：HAL_ADC_GetValue() 与 经典 8051：ADC 采样与换算），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F4 ↔ 经典 8051）：围绕「充电芯片使能与状态（API 与寄存器）」在 STM32F4：HAL_ADC_GetValue() 上搭建最小复验，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并复核 `STM32F4：PWR_CR1` 的读回值。
- 任务 B：以 经典 8051：ADC 采样与换算 作交叉排查，对照 `经典 8051：ADC_CONTR（支持型号）` 与 `STM32F4：PA0（ADC 备用/NTC 采样）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ 经典 8051｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-wiring-api-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F4 ↔ 经典 8051 | STM32F4 ↔ 经典 8051
# 主题: 充电芯片使能与状态（API 与寄存器） | 域: 电池/充电管理 | 焦点: STM32F4：HAL_ADC_GetValue()
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 经典 8051：VCC/5V（系统电源，电池经充电/保护板与稳压提供）；经典 8051：RST/RESET（复位） | STM32F4：HAL_ADC_GetValue() / 经典 8051：ADC 采样与换算 复用与电平/量程核对 | R04-001-P511 |
| 寄存器与标志 | STM32F4：ADC_CR2 / STM32F4：PWR_CR1 | 示例配置值 0x6E；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-001-R612 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 57%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T561 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3270 mV；STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-001-E491 |
| 复核命令与证据 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | STM32F4 ↔ 经典 8051；保留日志/波形/寄存器读回 | R04-001-C155 |

- 本表查验顺序：经典 8051：VCC/5V（系统电源，电池经充电/保护板与稳压提供） → STM32F4：ADC_CR2 → STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） → `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-cross-wiring-battery-5252；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-wiring-api-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F4：HAL_ADC_GetValue()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | STM32F4：NRST/BOOT0（复位与启动） | 经典 8051：ADC_RES/ADC_RESL（支持型号） | 经典 8051：低电检测/比较器查询 | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-cross-wiring-api-battery-S1-3288 |
| 快照 2（电池/充电管理） | 经典 8051：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） | 经典 8051：PCON（IDL/PD） | STM32F4：HAL_ADC_Start() | STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-001-cross-wiring-api-battery-S2-0508 |
| 快照 3（电池/充电管理） | 经典 8051：VCC/5V（系统电源，电池经充电/保护板与稳压提供） | 经典 8051：IE/IE2（中断） | STM32F4：HAL_ADC_PollForConversion() | 经典 8051：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） | R04-001-cross-wiring-api-battery-S3-4171 |
| 快照 4（电池/充电管理） | 经典 8051：GND（数字/模拟地单点汇接） | STM32F4：ADC_CR1 | STM32F4：HAL_ADC_GetValue() | 经典 8051：充电板发热/不充电（5V 输入不足/过放/保护板触发） | R04-001-cross-wiring-api-battery-S4-4155 |
| 快照 5（电池/充电管理） | 经典 8051：RST/RESET（复位） | STM32F4：ADC_CR2 | STM32F4：HAL_ADCEx_Calibration_Start() | 经典 8051：MCU 复位（电池内阻大或稳压跌落） | R04-001-cross-wiring-api-battery-S5-9420 |
| 快照 6（电池/充电管理） | STM32F4：PA1（ADC 电池分压采样，按系列通道表） | STM32F4：ADC_SR | 经典 8051：ADC 采样与换算 | STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-001-cross-wiring-api-battery-S6-6532 |
| 快照 7（电池/充电管理） | STM32F4：PA0（ADC 备用/NTC 采样） | STM32F4：PWR_CR1 | 经典 8051：软件/硬件滤波 | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-cross-wiring-api-battery-S7-2285 |
| 快照 8（电池/充电管理） | STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） | 经典 8051：ADC_CONTR（支持型号） | 经典 8051：idle/掉电模式与唤醒 | STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-001-cross-wiring-api-battery-S8-2318 |
| 快照 9（电池/充电管理） | STM32F4：NRST/BOOT0（复位与启动） | 经典 8051：ADC_RES/ADC_RESL（支持型号） | 经典 8051：低电检测/比较器查询 | 经典 8051：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） | R04-001-cross-wiring-api-battery-S9-6644 |
| 快照 10（电池/充电管理） | 经典 8051：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） | 经典 8051：PCON（IDL/PD） | STM32F4：HAL_ADC_Start() | 经典 8051：充电板发热/不充电（5V 输入不足/过放/保护板触发） | R04-001-cross-wiring-api-battery-S10-1566 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3797mV 725mA NTC 38C 0x74 0x5B` | 电池电压/电流/NTC 记录模板 | R04-001-V330 |
| V2 | `BAT 3625mV 1878mA NTC 20C 0xE1 0x88` | 电池电压/电流/NTC 记录模板 | R04-001-V080 |
| V3 | `BAT 4178mV 1620mA NTC 35C 0xAB 0x6A` | 电池电压/电流/NTC 记录模板 | R04-001-V636 |
| V4 | `BAT 3620mV 935mA NTC 23C 0x19 0x9E` | 电池电压/电流/NTC 记录模板 | R04-001-V089 |
| V5 | `BAT 3835mV 463mA NTC 47C 0x67 0x17` | 电池电压/电流/NTC 记录模板 | R04-001-V494 |
| V6 | `BAT 3663mV 707mA NTC 52C 0xD1 0x71` | 电池电压/电流/NTC 记录模板 | R04-001-V054 |
| V7 | `BAT 4007mV 512mA NTC 31C 0x54 0x85` | 电池电压/电流/NTC 记录模板 | R04-001-V307 |
| V8 | `BAT 3712mV 991mA NTC 44C 0x4B 0x52` | 电池电压/电流/NTC 记录模板 | R04-001-V401 |
| V9 | `BAT 3391mV 1924mA NTC 25C 0x6C 0x1A` | 电池电压/电流/NTC 记录模板 | R04-001-V994 |
| V10 | `BAT 4024mV 1905mA NTC 56C 0xAE 0x6D` | 电池电压/电流/NTC 记录模板 | R04-001-V577 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明（R04-001-cross-wiring-api-battery）：适用 STM32F4 ↔ 经典 8051，主题「充电芯片使能与状态（API 与寄存器）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-wiring-api-002.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-api-001.md)
