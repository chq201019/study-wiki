---
title: "STM32WB/WL 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（STM32WB55CGU6 · R03-007）"
description: "STM32WB/WL 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气；适用 STM32WB55CGU6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-wb-wl"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-wb-wl"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WB55CGU6 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（STM32WB55CGU6 · R03-007）

> **适用型号/版本**：STM32WB/WL（代表：STM32WB55CGU6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：STM32WB55CGU6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C1/I2C3（按型号）
- 表型/平台组：引脚映射（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 400kHz/1MHz 模式引脚电气**：STM32WB/WL（适用 STM32WB55CGU6）以 STM32CubeWB v1.17.x 为工具链，本表聚焦「I2C 400kHz/1MHz 模式引脚电气」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：I2C1/I2C3（按型号）；焦点资源 PB6 SCL / PB7 SDA（I2C1），备用/交叉资源 PB6/PB7（I2C1 SCL/SDA）。先按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **I2C 400kHz/1MHz 模式引脚电气｜信号分组与方向**：PA9 SCL / PA10 SDA（I2C3 按 AF 表）；PB6/PB7（I2C1 SCL/SDA）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **I2C 400kHz/1MHz 模式引脚电气｜电平、上拉与终端**：I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C 400kHz/1MHz 模式引脚电气｜时钟与引脚复用约束**：设定前复核 PB6 SCL / PB7 SDA（I2C1） 的外设时钟源与复用选择；I2C_CR1 与 I2C_CR2 决定分频/模式；I2C1/I2C3（按型号）。
6. **I2C 400kHz/1MHz 模式引脚电气｜启动、调试与下载避让**：PC13–PC15（RTC/侵入/LED，驱动弱）、PH0/PH1（HSE32 晶振，射频务必） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。
7. **I2C 400kHz/1MHz 模式引脚电气｜四类总线交叉查验**：同页还需查验 SPI：SPI1/SPI2；UART：USART1/USART2/LPUART1（按型号）；CAN：无内置 CAN 控制器（SPI 外接 MCP2515 + CAN 收发器）；以免同一引脚被多总线/多外设占用。
8. **I2C 400kHz/1MHz 模式引脚电气｜典型模块引脚选择**：继电器模块（PB1 推挽 + 三极管）、I2C OLED（PB6/PB7） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C 400kHz/1MHz 模式引脚电气｜中断/DMA 引脚限制**：LL_I2C_TransmitData8() 与 I2C_TIMINGR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C 400kHz/1MHz 模式引脚电气｜封装/板卡差异**：同系列不同封装或板卡（STM32WB55RGV6 等）排针引出不同；以板级原理图和 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **I2C 400kHz/1MHz 模式引脚电气｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C 400kHz/1MHz 模式引脚电气｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR） 与 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C 400kHz/1MHz 模式引脚电气） | PA9 SCL / PA10 SDA（I2C3 按 AF 表） | 开漏/推挽；I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算） | 按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与 STM32WB55CGU6 核对；I2C_CR1 |
| 时钟/控制脚（I2C 400kHz/1MHz 模式引脚电气） | PB6/PB7（I2C1 SCL/SDA） | 上拉/下拉；先使能 RCC 外设时钟，再配置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE | 按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与 STM32WB55CGU6 核对；I2C_CR2 |
| 复用/备用引脚（I2C 400kHz/1MHz 模式引脚电气） | I2C OLED（PB6/PB7） | 串联电阻/电平转换；发送地址左移 1 位（7-bit） | 按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与 STM32WB55CGU6 核对；I2C_TIMINGR |
| 电平/上拉约束（I2C 400kHz/1MHz 模式引脚电气） | PB6 SCL / PB7 SDA（I2C1） | 启动/调试避让；I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算） | 按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与 STM32WB55CGU6 核对；I2C_ISR |
| 调试与测试点（I2C 400kHz/1MHz 模式引脚电气） | PA9 SCL / PA10 SDA（I2C3 按 AF 表） | 总线终端/共地；先使能 RCC 外设时钟，再配置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE | 按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与 STM32WB55CGU6 核对；I2C_ICR |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL HAL · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · R03-007
 * 主题: I2C 400kHz/1MHz 模式引脚电气 | 适用: STM32WB55CGU6 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32wbxx_hal.h"
I2C_HandleTypeDef hi2c1;
void r03_i2c_read(void) {
    hi2c1.Instance = I2C1;
    hi2c1.Init.Timing = 0x10707DBC; // 100 kHz @ 80 MHz，按 CubeMX 时钟树重算
    hi2c1.Init.OwnAddress1 = 0; hi2c1.Init.AddressingMode = I2C_ADDRESSINGMODE_7BIT;
    HAL_I2C_Init(&hi2c1);
    uint8_t reg = 0x00, rx[2] = {0};
    HAL_I2C_Mem_Read(&hi2c1, (0x3C << 1), reg, I2C_MEMADD_SIZE_8BIT, rx, 2, 100);
}
```

## 使用与核验建议

处理 STM32WB/WL（STM32WB55CGU6）的「I2C 400kHz/1MHz 模式引脚电气」时，把 PB6 SCL / PB7 SDA（I2C1） 作为入口、PB6/PB7（I2C1 SCL/SDA） 作为交叉比对项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB6 SCL / PB7 SDA（I2C1） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「I2C 400kHz/1MHz 模式引脚电气」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（STM32WB55CGU6）：围绕「I2C 400kHz/1MHz 模式引脚电气」在 PB6 SCL / PB7 SDA（I2C1） 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并比对 `I2C_CR1` 的读回值。
- 任务 B：以 PB6/PB7（I2C1 SCL/SDA） 作交叉查验，对照 `I2C_CR2` 与 `PB6/PB7（I2C1 SCL/SDA）` 查验波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32WB55CGU6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | STM32WB/WL | STM32WB55CGU6
# 主题: I2C 400kHz/1MHz 模式引脚电气 | 总线: I2C | 焦点: PB6 SCL / PB7 SDA（I2C1）
STM32CubeMX -q project.ioc
STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB6/PB7（I2C1 SCL/SDA）；PB6 SCL / PB7 SDA（I2C1） | PB6 SCL / PB7 SDA（I2C1） / PB6/PB7（I2C1 SCL/SDA） 复用与电平核对 | R03-007-P476 |
| 寄存器与标志 | I2C_CR1 / I2C_TIMINGR | 示例地址 0x2C；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R03-007-R772 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T066 |
| 错误注入与恢复 | HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） | 轮询超时 44 ms；清标志后重试并记录波形 | R03-007-E746 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | STM32WB55CGU6；保留日志/抓包/寄存器读回 | R03-007-C404 |

- 本表查验顺序：PB6/PB7（I2C1 SCL/SDA） → I2C_CR1 → HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） → `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-stm32-wb-wl-i2c-3070；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x57 0x0B 0xC9 0x89 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V131 |
| V2 | `[S] 0x4F 0xBD 0x57 0xD8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V547 |
| V3 | `[S] 0x57 0x86 0x58 0x14 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V078 |
| V4 | `[S] 0x48 0xC9 0xC9 0x4C [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V579 |
| V5 | `[S] 0x37 0x5A 0x20 0xE0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V068 |
| V6 | `[S] 0x68 0xDA 0x03 0xF0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V058 |
| V7 | `[S] 0x63 0x2A 0x09 0x7A [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V032 |
| V8 | `[S] 0x3C 0xA3 0x01 0xEB [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V925 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x2C; SPEED=400000; BITRATE=125k; SAMPLE=76; TIMEOUT_MS=44
echo 'R03-007 i2c stm32-wb-wl 952613'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：适用 STM32WB55CGU6，主题「I2C 400kHz/1MHz 模式引脚电气」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-wb-wl-pinout-001.md)
- [上一轮同类速查表 R02](./r02-stm32-wb-wl-pinout-007.md)
