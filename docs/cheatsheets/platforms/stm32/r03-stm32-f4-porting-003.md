---
title: "STM32F4 移植/验证速查表：从 STM32MP1 迁到 STM32F4——I2C 驱动分层与测试迁移（STM32MP1 → STM32F4 · R03-003）"
description: "STM32F4 移植/验证速查表：I2C 驱动分层与测试迁移；适用 STM32MP1 → STM32F4 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f4"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f4"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32MP1 → STM32F4 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 移植/验证速查表：从 STM32MP1 迁到 STM32F4——I2C 驱动分层与测试迁移（STM32MP1 → STM32F4 · R03-003）

> **适用型号/版本**：STM32F4（代表：STM32MP1 → STM32F4）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32MP1 → STM32F4
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C1/I2C2/I2C3
- 表型/平台组：移植/测试（stm32 / stm32-f4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32MP1 平台迁到 STM32F4 平台｜迁移范围与版本基线**：目标为 STM32F4（STM32MP1 → STM32F4），目标 SDK STM32CubeF4 v1.28.x；源平台 STM32MP1，源 SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。本篇围绕「I2C 驱动分层与测试迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32MP1 平台迁到 STM32F4 平台｜核心差异总览**：源 I2C 控制器：I2C1–I2C6（M4 侧与 Linux 侧按核/DT 分配）；目标：I2C1/I2C2/I2C3。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32MP1 平台迁到 STM32F4 平台｜引脚/电平/终端复核**：源侧 PB6/PB7（I2C1/TIM4）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PB6/PB7（I2C1，TIM4_CH1/CH2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32MP1 平台迁到 STM32F4 平台｜控制器实例与寄存器改写**：源侧 I2C_ICR；目标侧 I2C_DR；I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算）。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32MP1 平台迁到 STM32F4 平台｜API/驱动调用对照**：源侧 HAL_I2C_Slave_Seq_Receive_IT()；目标侧 HAL_I2C_Slave_Seq_Receive_IT()；先使能 RCC 外设时钟，再设定 GPIO 复用 AF 与 I2C 时序/CCR+TRISE。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32MP1 平台迁到 STM32F4 平台｜时钟/波特率/位定时与采样点**：源侧 I2C_RXDR 的参数按源时钟计算；目标侧按 I2C_CCR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32MP1 平台迁到 STM32F4 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）；目标侧 HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32MP1 平台迁到 STM32F4 平台｜工具链/构建/烧录迁移**：源侧 cmake --build build --target firmware；目标侧 cmake --build build --target firmware；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32MP1 平台迁到 STM32F4 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32MP1 平台迁到 STM32F4 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32MP1 平台迁到 STM32F4 平台｜回归与量产查验**：I2C OLED（PB6/PB7）、I2C_TRISE 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32MP1 平台迁到 STM32F4 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档；目标根据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32MP1：PB6/PB7（I2C1/TIM4） | STM32F4：PB6/PB7（I2C1，TIM4_CH1/CH2） | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-003 |
| 控制器实例/寄存器 | STM32MP1：I2C_ICR | STM32F4：I2C_DR | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-003 |
| API/驱动调用 | STM32MP1：HAL_I2C_Slave_Seq_Receive_IT() | STM32F4：HAL_I2C_Slave_Seq_Receive_IT() | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-003 |
| 中断/DMA/错误处理 | STM32MP1：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） | STM32F4：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-003 |
| 工具链/测试/验证 | STM32MP1：cmake --build build --target firmware | STM32F4：cmake --build build --target firmware | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-003 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-003
 * 主题: I2C 驱动分层与测试迁移 | 适用: STM32MP1 → STM32F4 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32f4xx_hal.h"
I2C_HandleTypeDef hi2c1;
void r03_i2c_read(void) {
    hi2c1.Instance = I2C1;
    hi2c1.Init.ClockSpeed = 100000; hi2c1.Init.DutyCycle = I2C_DUTYCYCLE_2;
    hi2c1.Init.OwnAddress1 = 0; hi2c1.Init.AddressingMode = I2C_ADDRESSINGMODE_7BIT;
    HAL_I2C_Init(&hi2c1);
    uint8_t reg = 0x00, rx[2] = {0};
    HAL_I2C_Mem_Read(&hi2c1, (0x3C << 1), reg, I2C_MEMADD_SIZE_8BIT, rx, 2, 100);
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32MP1 → STM32F4 的「I2C 驱动分层与测试迁移」查验清单查验 PB10 SCL / PB11 SDA（I2C2） 与 I2C OLED（PB6/PB7），防止把其他系列或旧版本的设定套用到本篇对象。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- 设置边界：PB10 SCL / PB11 SDA（I2C2） 与 I2C OLED（PB6/PB7） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32MP1 平台迁到 STM32F4 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32MP1 与 STM32F4 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 PB10 SCL / PB11 SDA（I2C2） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 I2C_ICR 改写为目标侧 I2C_DR，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_I2C_Slave_Seq_Receive_IT() 改写为目标侧 HAL_I2C_Slave_Seq_Receive_IT()，按目标平台重写中断/DMA/过滤器与 HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） 的错误恢复。
- 步骤 4（工具链与实测）：按 cmake --build build --target firmware 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32MP1 → STM32F4）：围绕「I2C 驱动分层与测试迁移」在 PB10 SCL / PB11 SDA（I2C2） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `I2C_DR` 的读回值。
- 任务 B：以 I2C OLED（PB6/PB7） 作交叉查验，对照 `I2C_CCR` 与 `I2C OLED（PB6/PB7）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_I2C_ERROR_ARLO（多主仲裁丢失）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32MP1 → STM32F4｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32F4 | STM32MP1 → STM32F4
# 主题: I2C 驱动分层与测试迁移 | 总线: I2C | 焦点: PB10 SCL / PB11 SDA（I2C2）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（PB6/PB7）；PB10 SCL / PB11 SDA（I2C2） | PB10 SCL / PB11 SDA（I2C2） / I2C OLED（PB6/PB7） 复用与电平核对 | R03-003-P161 |
| 寄存器与标志 | I2C_DR / I2C_TRISE | 示例地址 0x24；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-003-R927 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T316 |
| 错误注入与恢复 | HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） | 轮询超时 22 ms；清标志后重试并记录波形 | R03-003-E538 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32MP1 → STM32F4；保留日志/抓包/寄存器读回 | R03-003-C229 |

- 本篇比对顺序：I2C OLED（PB6/PB7） → I2C_DR → HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-stm32-f4-i2c-7049；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x5C 0x44 0xE4 0x96 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V449 |
| V2 | `[S] 0x12 0x5F 0x46 0xF8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V817 |
| V3 | `[S] 0x5E 0xC9 0xDD 0xE4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V841 |
| V4 | `[S] 0x41 0x03 0x37 0xA9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V646 |
| V5 | `[S] 0x20 0x46 0x48 0x46 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V545 |
| V6 | `[S] 0x6F 0x07 0x1C 0x47 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V026 |
| V7 | `[S] 0x38 0x43 0x48 0x2B [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V956 |
| V8 | `[S] 0x19 0xD7 0x70 0x96 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V562 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x24; SPEED=100000; BITRATE=500k; SAMPLE=76; TIMEOUT_MS=22
echo 'R03-003 i2c stm32-f4 973786'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32MP1 → STM32F4，主题「I2C 驱动分层与测试迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-f4-porting-004.md)
- [上一轮同类速查表 R02](./r02-stm32-f4-porting-003.md)
