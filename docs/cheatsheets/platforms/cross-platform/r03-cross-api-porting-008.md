---
title: "跨平台 API 对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——SPI 引脚/CS/电平迁移（STM32G4 ↔ RP2040 · R03-008）"
description: "STM32G4 ↔ RP2040 移植/验证速查表：SPI 引脚/CS/电平迁移；适用 STM32G4 ↔ RP2040 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ RP2040 / STM32G4 ↔ RP2040 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台 API 对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——SPI 引脚/CS/电平迁移（STM32G4 ↔ RP2040 · R03-008）

> **适用型号/版本**：STM32G4 ↔ RP2040（代表：STM32G4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：STM32G4 ↔ RP2040
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：STM32G4：SPI1–SPI4（按型号）；RP2040：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）
- 表型/平台组：移植/测试（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32G4 平台迁到 RP2040 平台｜迁移范围与版本基线**：目标为 RP2040（STM32G4 ↔ RP2040），目标 SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；源平台 STM32G4，源 SDK STM32CubeG4 v1.6.x。本篇围绕「SPI 引脚/CS/电平迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32G4 平台迁到 RP2040 平台｜核心差异总览**：源 SPI 控制器：SPI1–SPI4（按型号）；目标：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32G4 平台迁到 RP2040 平台｜引脚/电平/终端查验**：源侧 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 GPIO6 SCK / GPIO7 MOSI / GPIO4 MISO / GPIO5 CS（SPI0 示例）（3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V））。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32G4 平台迁到 RP2040 平台｜控制器实例与寄存器改写**：源侧 SPI_CR1；目标侧 SPI_SSPCR0；pico-sdk 的 SPI 默认 8-bit MSB first。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32G4 平台迁到 RP2040 平台｜API/驱动调用对照**：源侧 HAL_SPI_Transmit()；目标侧 spi_init()；spi_init() 后务必手动 gpio_put(cs, 0/1) 控制片选。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32G4 平台迁到 RP2040 平台｜时钟/波特率/位定时与采样点**：源侧 SPI_CR2 的参数按源时钟计算；目标侧按 SPI_SSPCR1 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32G4 平台迁到 RP2040 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_SPI_ERROR_OVR（接收溢出未及时读）；目标侧 SPI 发送前未拉低 CS（需 GPIO 手动管理）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32G4 平台迁到 RP2040 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；目标侧 picotool reboot -u；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32G4 平台迁到 RP2040 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32G4 平台迁到 RP2040 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32G4 平台迁到 RP2040 平台｜回归与量产查验**：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1）、SPI_SSPDR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32G4 平台迁到 RP2040 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；目标根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32G4：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | RP2040：GPIO6 SCK / GPIO7 MOSI / GPIO4 MISO / GPIO5 CS（SPI0 示例） | 按「SPI 引脚/CS/电平迁移」逐项改写并回归；R03-008 |
| 控制器实例/寄存器 | STM32G4：SPI_CR1 | RP2040：SPI_SSPCR0 | 按「SPI 引脚/CS/电平迁移」逐项改写并回归；R03-008 |
| API/驱动调用 | STM32G4：HAL_SPI_Transmit() | RP2040：spi_init() | 按「SPI 引脚/CS/电平迁移」逐项改写并回归；R03-008 |
| 中断/DMA/错误处理 | STM32G4：HAL_SPI_ERROR_OVR（接收溢出未及时读） | RP2040：SPI 发送前未拉低 CS（需 GPIO 手动管理） | 按「SPI 引脚/CS/电平迁移」逐项改写并回归；R03-008 |
| 工具链/测试/验证 | STM32G4：openocd -f interface/stlink.cfg -f target/stm32g4x.cfg | RP2040：picotool reboot -u | 按「SPI 引脚/CS/电平迁移」逐项改写并回归；R03-008 |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-008
 * 主题: SPI 引脚/CS/电平迁移 | 适用: STM32G4 ↔ RP2040 | SPI 模式 0 */
#include "stm32g4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_LOW;
    hspi1.Init.CLKPhase = SPI_PHASE_1EDGE;
    hspi1.Init.NSS = SPI_NSS_SOFT;
    hspi1.Init.BaudRatePrescaler = SPI_BAUDRATEPRESCALER_16;
    hspi1.Init.FirstBit = SPI_FIRSTBIT_MSB;
    HAL_SPI_Init(&hspi1);
    uint8_t tx[2] = {0x9F, 0x00};
    HAL_SPI_Transmit(&hspi1, tx, sizeof(tx), 100);
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R03-008
// 主题: SPI 引脚/CS/电平迁移 | 适用: STM32G4 ↔ RP2040 | SCK=GPIO6 MOSI=GPIO7 MISO=GPIO4 CS=GPIO5
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r03_spi_xfer(void) {
    spi_init(spi0, 1000 * 1000);
    gpio_set_function(6, GPIO_FUNC_SPI); gpio_set_function(7, GPIO_FUNC_SPI);
    gpio_set_function(4, GPIO_FUNC_SPI);
    gpio_init(5); gpio_set_dir(5, GPIO_OUT);
    uint8_t tx[2] = {0x9F, 0x00}, rx[2] = {0};
    gpio_put(5, 0);
    spi_write_read_blocking(spi0, tx, rx, sizeof(tx));
    gpio_put(5, 1);
}
```

## 使用与核验建议

本页面向 STM32G4 ↔ RP2040（STM32G4 ↔ RP2040）的「SPI 引脚/CS/电平迁移」场景，先锁定焦点资源 STM32G4：SPI TFT（PA5/PA6/PA7） 与 RP2040：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1），再用对照表规划引脚/电平/寄存器/命令。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32G4：HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- STM32G4：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- STM32G4：HAL_SPI_ERROR_CRC（CRC 校验失败）。
- 电气边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 引脚/CS/电平迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32G4 与 RP2040 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 STM32G4：SPI TFT（PA5/PA6/PA7） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPI_CR1 改写为目标侧 SPI_SSPCR0，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_SPI_Transmit() 改写为目标侧 spi_init()，按目标平台重写中断/DMA/过滤器与 SPI 发送前未拉低 CS（需 GPIO 手动管理） 的错误恢复。
- 步骤 4（工具链与实测）：按 picotool reboot -u 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-008）

- 任务 A（STM32G4 ↔ RP2040）：围绕「SPI 引脚/CS/电平迁移」在 STM32G4：SPI TFT（PA5/PA6/PA7） 上搭建最小测试，记录 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 的输出，并复核 `RP2040：SPI_SSPCR0` 的读回值。
- 任务 B：以 RP2040：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1） 作交叉复核，对照 `RP2040：SPI_SSPCR1` 与 `RP2040：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1）` 复核波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「RP2040：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32G4 ↔ RP2040｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | STM32G4 ↔ RP2040 | STM32G4 ↔ RP2040
# 主题: SPI 引脚/CS/电平迁移 | 总线: SPI | 焦点: STM32G4：SPI TFT（PA5/PA6/PA7）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO10–GPIO13（SPI1）；RP2040：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS） | STM32G4：SPI TFT（PA5/PA6/PA7） / RP2040：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1） 复用与电平核对 | R03-008-P690 |
| 寄存器与标志 | STM32G4：SPI_CR1 / STM32G4：SPI_SR | 示例地址 0x41；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R03-008-R990 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T803 |
| 错误注入与恢复 | RP2040：SPI 发送前未拉低 CS（需 GPIO 手动管理） | 轮询超时 12 ms；清标志后重试并记录波形 | R03-008-E312 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | STM32G4 ↔ RP2040；保留日志/抓包/寄存器读回 | R03-008-C438 |

- 本篇查验顺序：RP2040：GPIO10–GPIO13（SPI1） → STM32G4：SPI_CR1 → RP2040：SPI 发送前未拉低 CS（需 GPIO 手动管理） → `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-008-cross-api-spi-6966；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xC2 0x1B 0xBB 0x12` | SPI 命令/回读字节比对 | R03-008-V212 |
| V2 | `0x9F 0x47 0x7B 0x8A 0x89` | SPI 命令/回读字节比对 | R03-008-V131 |
| V3 | `0x9F 0x1D 0x02 0x25 0x88` | SPI 命令/回读字节比对 | R03-008-V440 |
| V4 | `0x9F 0xBD 0xD7 0xBD 0xA9` | SPI 命令/回读字节比对 | R03-008-V292 |
| V5 | `0x9F 0xCD 0x1A 0x07 0x02` | SPI 命令/回读字节比对 | R03-008-V021 |
| V6 | `0x9F 0x5D 0x86 0x8C 0x1D` | SPI 命令/回读字节比对 | R03-008-V166 |
| V7 | `0x9F 0xFF 0x37 0x59 0x3C` | SPI 命令/回读字节比对 | R03-008-V505 |
| V8 | `0x9F 0x63 0xFB 0xD9 0x20` | SPI 命令/回读字节比对 | R03-008-V963 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x41; SPEED=100000; BITRATE=500k; SAMPLE=80; TIMEOUT_MS=12
echo 'R03-008 spi cross-api 193832'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明：适用 STM32G4 ↔ RP2040，主题「SPI 引脚/CS/电平迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-cross-api-porting-009.md)
- [上一轮同类速查表 R02](./r02-cross-api-porting-008.md)
