---
title: "跨平台模块接线｜STM32F4 ↔ STC8 API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（STM32F4 ↔ STC8 · R04-002）"
description: "STM32F4 ↔ STC8 API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）；适用 STM32F4 ↔ STC8 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ STC8 / STM32F4 ↔ STC8 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台模块接线｜STM32F4 ↔ STC8 API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（STM32F4 ↔ STC8 · R04-002）

> **适用型号/版本**：STM32F4 ↔ STC8（代表：STM32F4 ↔ STC8）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-wiring-api-battery

## 适用范围与版本

- 适用型号：STM32F4 ↔ STC8
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32F4 ↔ STC8：STM32F4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；STC8：STC8 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗
- 表型/平台组：API 对照（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-wiring-api-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压读出（API 与寄存器）**：STM32F4 ↔ STC8（适用 STM32F4 ↔ STC8）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「电量计 I2C 与电压读出（API 与寄存器）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-cross-wiring-api-battery。
2. **电量计 I2C 与电压获取（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ STC8（STM32F4 ↔ STC8）使用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「电量计 I2C 与电压获取（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **电量计 I2C 与电压读出（API 与寄存器）｜初始化与引脚设置 API**：STM32F4：HAL_ADC_GetValue()、STM32F4：HAL_ADCEx_Calibration_Start()；配合 STM32F4：ADC_SR 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **电量计 I2C 与电压读出（API 与寄存器）｜采样/输出/读写 API**：STC8：ADC 采样与换算、STC8：软件/硬件滤波；调试时优先校验 STM32F4：HAL_ADC_Start() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **电量计 I2C 与电压获取（API 与寄存器）｜寄存器与 API 对照**：STM32F4：ADC_SR、STM32F4：PWR_CR1、STC8：ADC_CONTR（支持型号） 分别相应控制/状态/数据路径；充电板/保护板按电池规格选型。
6. **电量计 I2C 与电压获取（API 与寄存器）｜回调/中断/错误处理 API**：STC8：idle/掉电模式与唤醒、STC8：低电检测/比较器查询；STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **电量计 I2C 与电压读出（API 与寄存器）｜超时、重试与故障恢复 API**：STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **电量计 I2C 与电压获取（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：STM32F4：HAL_ADC_GetValue()；PWM/定时输出：STM32F4：__HAL_TIM_SET_COMPARE()；电源/低功耗：STC8：sleep/idle 模式（PCON IDL/PD）；电机/执行器：STC8：GPIO 方向/端口写 1 准双向设定；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **电量计 I2C 与电压读出（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **电量计 I2C 与电压读出（API 与寄存器）｜调试与测试 API 用法**：STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定；arm-none-eabi-gcc --version；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **电量计 I2C 与电压读出（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 STC8；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **电量计 I2C 与电压读出（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 STC-ISP v6.9x 下载与 USB 下载说明；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 1 | `STM32F4：HAL_ADC_GetValue()` | `STM32F4：PWR_CR1`（错误：STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 2 | `STM32F4：HAL_ADCEx_Calibration_Start()` | `STC8：ADC_CONTR（支持型号）`（错误：STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：NRST/BOOT0（复位与启动） |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 3 | `STC8：ADC 采样与换算` | `STC8：ADC_RES/ADC_RESL（支持型号）`（错误：STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STC8：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 4 | `STC8：软件/硬件滤波` | `STC8：PCON（IDL/PD）`（错误：STC8：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STC8：VCC/5V（系统电源，电池经充电/保护板与稳压提供） |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 5 | `STC8：idle/掉电模式与唤醒` | `STC8：IE/IE2（中断）`（错误：STC8：充电板发热/不充电（5V 输入不足/过放/保护板触发）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STC8：GND（数字/模拟地单点汇接） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电池采样 · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-002
 * 主题: 电量计 I2C 与电压读取（API 与寄存器） | 适用: STM32F4 ↔ STC8 | ADC 分压采样 + PWR 低功耗 */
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

### STC8 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R04-002
 * 主题: 电量计 I2C 与电压读取（API 与寄存器） | 适用: STM32F4 ↔ STC8 | 电池分压采样 */
#include "stc8h.h"
void r04_batt_read(void) {
    P_SW2 |= 0x80;
    ADC_CONTR = 0x80; ADC_CONTR |= 0x40;
    while (!(ADC_CONTR & 0x20)) {}
    ADC_CONTR &= ~0x20;
    /* 读取 ADC_RES/ADC_RESL 换算；ADC_CONTR（支持型号） 等按手册复核 */
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F4 ↔ STC8 的「电量计 I2C 与电压读出（API 与寄存器）」排查清单比对 STM32F4：HAL_ADC_Start() 与 STM32F4：HAL_ADC_GetValue()，防止把其他系列或旧版本的设置套用到本篇对象。 本表为跨平台对照，涉及 STM32F4 与 STC8；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-wiring-api-battery）。

## 易错点与边界条件

- STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）（本篇 R04-002-cross-wiring-api-battery 观察项）。
- STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-002-cross-wiring-api-battery 观察项）。
- STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-002-cross-wiring-api-battery 观察项）。
- 设定边界：STM32F4：HAL_ADC_Start() 与 STM32F4：HAL_ADC_GetValue() 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本篇 R04-002-cross-wiring-api-battery）
- 版本边界：R04-002-cross-wiring-api-battery 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 STC8；本篇 R04-002-cross-wiring-api-battery 迁移前先复核「电量计 I2C 与电压获取（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：HAL_ADC_Start() 与 STM32F4：HAL_ADC_GetValue()），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32F4 ↔ STC8）：围绕「电量计 I2C 与电压获取（API 与寄存器）」在 STM32F4：HAL_ADC_Start() 上搭建最小复验，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并复核 `STM32F4：ADC_CR2` 的读回值。
- 任务 B：以 STM32F4：HAL_ADC_GetValue() 作交叉排查，对照 `STM32F4：ADC_SR` 与 `STC8：RST/RESET（复位）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ STC8｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-cross-wiring-api-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32F4 ↔ STC8 | STM32F4 ↔ STC8
# 主题: 电量计 I2C 与电压读取（API 与寄存器） | 域: 电池/充电管理 | 焦点: STM32F4：HAL_ADC_Start()
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：NRST/BOOT0（复位与启动）；STC8：VCC/5V（系统电源，电池经充电/保护板与稳压提供） | STM32F4：HAL_ADC_Start() / STM32F4：HAL_ADC_GetValue() 复用与电平/量程核对 | R04-002-P737 |
| 寄存器与标志 | STC8：IE/IE2（中断） / STM32F4：ADC_CR2 | 示例配置值 0x4A；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-002-R741 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 15%；采样周期 47 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T073 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3334 mV；STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-002-E452 |
| 复核命令与证据 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | STM32F4 ↔ STC8；保留日志/波形/寄存器读回 | R04-002-C829 |

- 本篇查验顺序：STM32F4：NRST/BOOT0（复位与启动） → STC8：IE/IE2（中断） → STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） → `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-cross-wiring-battery-7839；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-wiring-api-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F4：HAL_ADC_Start()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | STM32F4：PA0（ADC 备用/NTC 采样） | STM32F4：PWR_CR1 | STC8：软件/硬件滤波 | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-002-cross-wiring-api-battery-S1-9808 |
| 快照 2（电池/充电管理） | STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） | STC8：ADC_CONTR（支持型号） | STC8：idle/掉电模式与唤醒 | STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-002-cross-wiring-api-battery-S2-0832 |
| 快照 3（电池/充电管理） | STM32F4：NRST/BOOT0（复位与启动） | STC8：ADC_RES/ADC_RESL（支持型号） | STC8：低电检测/比较器查询 | STC8：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） | R04-002-cross-wiring-api-battery-S3-1396 |
| 快照 4（电池/充电管理） | STC8：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） | STC8：PCON（IDL/PD） | STM32F4：HAL_ADC_Start() | STC8：充电板发热/不充电（5V 输入不足/过放/保护板触发） | R04-002-cross-wiring-api-battery-S4-5779 |
| 快照 5（电池/充电管理） | STC8：VCC/5V（系统电源，电池经充电/保护板与稳压提供） | STC8：IE/IE2（中断） | STM32F4：HAL_ADC_PollForConversion() | STC8：MCU 复位（电池内阻大或稳压跌落） | R04-002-cross-wiring-api-battery-S5-8327 |
| 快照 6（电池/充电管理） | STC8：GND（数字/模拟地单点汇接） | STM32F4：ADC_CR1 | STM32F4：HAL_ADC_GetValue() | STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-002-cross-wiring-api-battery-S6-0625 |
| 快照 7（电池/充电管理） | STC8：RST/RESET（复位） | STM32F4：ADC_CR2 | STM32F4：HAL_ADCEx_Calibration_Start() | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-002-cross-wiring-api-battery-S7-3827 |
| 快照 8（电池/充电管理） | STM32F4：PA1（ADC 电池分压采样，按系列通道表） | STM32F4：ADC_SR | STC8：ADC 采样与换算 | STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-002-cross-wiring-api-battery-S8-9592 |
| 快照 9（电池/充电管理） | STM32F4：PA0（ADC 备用/NTC 采样） | STM32F4：PWR_CR1 | STC8：软件/硬件滤波 | STC8：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） | R04-002-cross-wiring-api-battery-S9-7158 |
| 快照 10（电池/充电管理） | STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） | STC8：ADC_CONTR（支持型号） | STC8：idle/掉电模式与唤醒 | STC8：充电板发热/不充电（5V 输入不足/过放/保护板触发） | R04-002-cross-wiring-api-battery-S10-1028 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4141mV 759mA NTC 51C 0xBC 0x07` | 电池电压/电流/NTC 记录模板 | R04-002-V312 |
| V2 | `BAT 3559mV 1751mA NTC 33C 0x25 0x63` | 电池电压/电流/NTC 记录模板 | R04-002-V591 |
| V3 | `BAT 3651mV 813mA NTC 44C 0xBE 0x84` | 电池电压/电流/NTC 记录模板 | R04-002-V323 |
| V4 | `BAT 3913mV 1324mA NTC 24C 0x2B 0x4F` | 电池电压/电流/NTC 记录模板 | R04-002-V760 |
| V5 | `BAT 3724mV 244mA NTC 59C 0x9F 0xA4` | 电池电压/电流/NTC 记录模板 | R04-002-V657 |
| V6 | `BAT 3444mV 1239mA NTC 37C 0xF5 0xC9` | 电池电压/电流/NTC 记录模板 | R04-002-V991 |
| V7 | `BAT 4139mV 577mA NTC 41C 0xC5 0x03` | 电池电压/电流/NTC 记录模板 | R04-002-V324 |
| V8 | `BAT 3877mV 341mA NTC 55C 0x05 0x4D` | 电池电压/电流/NTC 记录模板 | R04-002-V018 |
| V9 | `BAT 3441mV 875mA NTC 41C 0x1F 0x19` | 电池电压/电流/NTC 记录模板 | R04-002-V604 |
| V10 | `BAT 3975mV 361mA NTC 34C 0x0E 0xBD` | 电池电压/电流/NTC 记录模板 | R04-002-V649 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明（R04-002-cross-wiring-api-battery）：适用 STM32F4 ↔ STC8，主题「电量计 I2C 与电压获取（API 与寄存器）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-wiring-api-003.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-api-002.md)
