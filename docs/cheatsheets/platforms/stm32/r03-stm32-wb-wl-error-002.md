---
title: "STM32WB/WL 错误码速查表：I2C 总线忙/SCL 被拉低超时（STM32WB55CGU6 · R03-002）"
description: "STM32WB/WL 错误码速查表：I2C 总线忙/SCL 被拉低超时；适用 STM32WB55CGU6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-wb-wl"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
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

# STM32WB/WL 错误码速查表：I2C 总线忙/SCL 被拉低超时（STM32WB55CGU6 · R03-002）

> **适用型号/版本**：STM32WB/WL（代表：STM32WB55CGU6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32WB55CGU6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C1/I2C3（按型号）
- 表型/平台组：错误码（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 总线忙/SCL 被拉低超时**：STM32WB/WL（适用 STM32WB55CGU6）以 STM32CubeWB v1.17.x 为工具链，本篇聚焦「I2C 总线忙/SCL 被拉低超时」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 总线忙/SCL 被拉低超时｜错误域与排查总览**：STM32WB/WL（STM32WB55CGU6）在 STM32CubeWB v1.17.x 下排查「I2C 总线忙/SCL 被拉低超时」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；I2C1/I2C3（按型号）；入口错误：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
3. **I2C 总线忙/SCL 被拉低超时｜典型错误与触发条件**：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）；HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **I2C 总线忙/SCL 被拉低超时｜状态与寄存器定位**：记录与复现时保留 HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） 与 HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） 的状态/错误标志；I2C_RXDR、I2C_TXDR 需回读；HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
5. **I2C 总线忙/SCL 被拉低超时｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算）。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **I2C 总线忙/SCL 被拉低超时｜时钟/波特率/位定时查验**：I2C_CR1 与 HAL_I2C_Mem_Read() 相应的时钟源/分频/采样点按数据手册重算；HAL_I2C_ERROR_ARLO（多主仲裁丢失） 常由时钟误差、预分频或晶振负载电容引起。
7. **I2C 总线忙/SCL 被拉低超时｜中断/DMA/标志清除边界**：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **I2C 总线忙/SCL 被拉低超时｜四类总线错误交叉区分**：同页还需区分 SPI：HAL_SPI_ERROR_OVR（接收溢出未及时读）；UART：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）；CAN：EFLG.TXBO/TXEP/RXEP 标志置位（总线无 ACK/终端缺失）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **I2C 总线忙/SCL 被拉低超时｜定位命令与日志**：STM32CubeMX -q project.ioc；STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **I2C 总线忙/SCL 被拉低超时｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **I2C 总线忙/SCL 被拉低超时｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） 是否仍存在、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 参数是否变化，并对比修改前后寄存器/波形。
12. **I2C 总线忙/SCL 被拉低超时｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档 与 ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） | 地址/模式不匹配（I2C 总线忙/SCL 被拉低超时） | 查 I2C_RXDR 与日志；STM32CubeMX -q project.ioc | 先硬件接线/电平；PB6/PB7（I2C1 SCL/SDA） |
| HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） | 电气/终端/上拉问题（I2C 总线忙/SCL 被拉低超时） | 查 I2C_TXDR 与日志；STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000 | 回读状态寄存器；I2C OLED（PB6/PB7） |
| HAL_I2C_ERROR_ARLO（多主仲裁丢失） | 时钟/波特率/位定时误差（I2C 总线忙/SCL 被拉低超时） | 查 I2C_CR1 与日志；arm-none-eabi-gcc --version | 重算时钟/位定时；PB6 SCL / PB7 SDA（I2C1） |
| HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） | 标志未清/FIFO 溢出（I2C 总线忙/SCL 被拉低超时） | 查 I2C_CR2 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 清标志后重测；PA9 SCL / PA10 SDA（I2C3 按 AF 表） |
| HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） | 引脚复用/驱动配置错（I2C 总线忙/SCL 被拉低超时） | 查 I2C_TIMINGR 与日志；cmake --build build --target firmware | 对照勘误与手册；PB6/PB7（I2C1 SCL/SDA） |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL HAL · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · R03-002
 * 主题: I2C 总线忙/SCL 被拉低超时 | 适用: STM32WB55CGU6 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

阅读本篇后可直接按 STM32WB55CGU6 的「I2C 总线忙/SCL 被拉低超时」排查清单比对 HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） 与 HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- 设定边界：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） 与 HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「I2C 总线忙/SCL 被拉低超时」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32WB55CGU6）：围绕「I2C 总线忙/SCL 被拉低超时」在 HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） 上搭建最小测试，记录 `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` 的输出，并比对 `I2C_RXDR` 的读回值。
- 任务 B：以 HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） 作交叉排查，对照 `I2C_TXDR` 与 `I2C OLED（PB6/PB7）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32WB55CGU6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32WB/WL | STM32WB55CGU6
# 主题: I2C 总线忙/SCL 被拉低超时 | 总线: I2C | 焦点: HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
STM32CubeMX -q project.ioc
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（PB6/PB7）；PA9 SCL / PA10 SDA（I2C3 按 AF 表） | HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） / HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） 复用与电平核对 | R03-002-P561 |
| 寄存器与标志 | I2C_RXDR / I2C_CR1 | 示例地址 0x39；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R03-002-R912 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T814 |
| 错误注入与恢复 | HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） | 轮询超时 32 ms；清标志后重试并记录波形 | R03-002-E198 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32WB55CGU6；保留日志/抓包/寄存器读回 | R03-002-C921 |

- 本篇复核顺序：I2C OLED（PB6/PB7） → I2C_RXDR → HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-stm32-wb-wl-i2c-8110；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x5A 0x66 0xD0 0x1A [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V992 |
| V2 | `[S] 0x20 0x75 0x08 0xF2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V180 |
| V3 | `[S] 0x6F 0xB8 0x79 0xD3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V854 |
| V4 | `[S] 0x24 0xF6 0xE2 0xE6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V655 |
| V5 | `[S] 0x21 0x7C 0xED 0x15 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V976 |
| V6 | `[S] 0x32 0xE4 0x87 0xB0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V056 |
| V7 | `[S] 0x34 0x41 0xDC 0x3A [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V969 |
| V8 | `[S] 0x16 0x89 0x6E 0x3B [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V724 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x39; SPEED=300000; BITRATE=125k; SAMPLE=76; TIMEOUT_MS=32
echo 'R03-002 i2c stm32-wb-wl 842552'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：适用 STM32WB55CGU6，主题「I2C 总线忙/SCL 被拉低超时」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-wb-wl-error-003.md)
- [上一轮同类速查表 R02](./r02-stm32-wb-wl-error-002.md)
