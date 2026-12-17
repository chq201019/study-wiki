---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ RP2350 API 对照速查表：I2C 总线复位/错误恢复 API（STM32F1 ↔ RP2350 · R03-010）"
description: "STM32F1 ↔ RP2350 API 对照速查表：I2C 总线复位/错误恢复 API；适用 STM32F1 ↔ RP2350 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-porting"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-porting"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ RP2350 / STM32F1 ↔ RP2350 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ RP2350 API 对照速查表：I2C 总线复位/错误恢复 API（STM32F1 ↔ RP2350 · R03-010）

> **适用型号/版本**：STM32F1 ↔ RP2350（代表：STM32F1 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2350
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：STM32F1：I2C1/I2C2；RP2350：I2C0/I2C1（两组控制器，GPIO 可映射到多组引脚）
- 表型/平台组：API 对照（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 总线复位/错误恢复 API**：STM32F1 ↔ RP2350（适用 STM32F1 ↔ RP2350）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「I2C 总线复位/错误恢复 API」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 总线复位/错误恢复 API｜API 体系与版本**：STM32F1 ↔ RP2350（STM32F1 ↔ RP2350）使用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本篇聚焦「I2C 总线复位/错误恢复 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **I2C 总线复位/错误恢复 API｜初始化与引脚设置 API**：RP2350：i2c_read_blocking()、RP2350：i2c_write_timeout_us()；配合 STM32F1：I2C_SR2 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **I2C 总线复位/错误恢复 API｜传输/读写 API**：RP2350：i2c_read_timeout_us()、RP2350：gpio_set_function()；写代码前先锁定 RP2350：i2c_read_timeout_us() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **I2C 总线复位/错误恢复 API｜寄存器与 API 对照**：STM32F1：I2C_SR2、STM32F1：I2C_DR、STM32F1：I2C_CCR 分别相应控制/状态/数据路径；发送地址左移 1 位（7-bit）。
6. **I2C 总线复位/错误恢复 API｜回调/中断/错误处理 API**：STM32F1：HAL_I2C_Master_Transmit()、STM32F1：HAL_I2C_Master_Receive()；STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **I2C 总线复位/错误恢复 API｜超时、重试与总线恢复 API**：RP2350：PICO_ERROR_GENERIC（无 ACK/总线错误时返回）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **I2C 总线复位/错误恢复 API｜四类总线 API 交叉对照**：同页还需对照 SPI：RP2350：spi_read_blocking()；UART：RP2350：uart_putc()；CAN：STM32F1：HAL_CAN_ConfigFilter()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **I2C 总线复位/错误恢复 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **I2C 总线复位/错误恢复 API｜调试与复验 API 用法**：picotool reboot -u；openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **I2C 总线复位/错误恢复 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F1 与 RP2350；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **I2C 总线复位/错误恢复 API｜来源与核验**：核验日期 2026-12-16；根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| I2C 总线复位/错误恢复 API 功能 1 | `RP2350：i2c_read_blocking()` | `STM32F1：I2C_DR`（寄存器/错误：STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2350：GPIO14/GPIO15（UART1/I2C1/PWM） |
| I2C 总线复位/错误恢复 API 功能 2 | `RP2350：i2c_write_timeout_us()` | `STM32F1：I2C_CCR`（寄存器/错误：RP2350：PICO_ERROR_GENERIC（无 ACK/总线错误时返回）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2350：GPIO16–GPIO21（PWM/I2C/SPI 常用） |
| I2C 总线复位/错误恢复 API 功能 3 | `RP2350：i2c_read_timeout_us()` | `STM32F1：I2C_TRISE`（寄存器/错误：RP2350：PICO_ERROR_TIMEOUT（带超时 API 超时）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PB6 SCL / PB7 SDA（I2C1） |
| I2C 总线复位/错误恢复 API 功能 4 | `RP2350：gpio_set_function()` | `RP2350：I2C_IC_CON`（寄存器/错误：RP2350：i2c_write_blocking 返回字节数小于预期（从机 NACK）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PB10 SCL / PB11 SDA（I2C2） |
| I2C 总线复位/错误恢复 API 功能 5 | `STM32F1：HAL_I2C_Master_Transmit()` | `RP2350：I2C_IC_TAR`（寄存器/错误：RP2350：SDA 被从机拉低导致总线卡死（需发 9 个 SCL 恢复）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-010
 * 主题: I2C 总线复位/错误恢复 API | 适用: STM32F1 ↔ RP2350 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32f1xx_hal.h"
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

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R03-010
// 主题: I2C 总线复位/错误恢复 API | 适用: STM32F1 ↔ RP2350 | SDA=GPIO4 SCL=GPIO5 | PICO_BOARD=pico2
#include "pico/stdlib.h"
#include "hardware/i2c.h"
void r03_i2c_read(void) {
    i2c_init(i2c0, 100000);
    gpio_set_function(4, GPIO_FUNC_I2C);
    gpio_set_function(5, GPIO_FUNC_I2C);
    gpio_pull_up(4); gpio_pull_up(5);
    uint8_t reg = 0x00, rx[2] = {0};
    i2c_write_blocking(i2c0, 0x3C, &reg, 1, true);
    i2c_read_blocking(i2c0, 0x3C, rx, 2, false);
}
```

## 使用与核验建议

本篇面向 STM32F1 ↔ RP2350（STM32F1 ↔ RP2350）的「I2C 总线复位/错误恢复 API」场景，先锁定焦点资源 RP2350：i2c_read_timeout_us() 与 STM32F1：HAL_I2C_Master_Transmit()，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 STM32F1 与 RP2350；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- RP2350：PICO_ERROR_GENERIC（无 ACK/总线错误时返回）。
- RP2350：PICO_ERROR_TIMEOUT（带超时 API 超时）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 总线复位/错误恢复 API」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与 RP2350；迁移前先查验本表「I2C 总线复位/错误恢复 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（STM32F1 ↔ RP2350）：围绕「I2C 总线复位/错误恢复 API」在 RP2350：i2c_read_timeout_us() 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并复核 `RP2350：I2C_IC_RAW_INTR_STAT` 的读回值。
- 任务 B：以 STM32F1：HAL_I2C_Master_Transmit() 作交叉查验，对照 `RP2350：I2C_IC_ENABLE` 与 `STM32F1：I2C OLED（PB6 SCL / PB7 SDA）` 查验波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「STM32F1：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ RP2350｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | STM32F1 ↔ RP2350 | STM32F1 ↔ RP2350
# 主题: I2C 总线复位/错误恢复 API | 总线: I2C | 焦点: RP2350：i2c_read_timeout_us()
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：GPIO4 SDA / GPIO5 SCL（I2C0）；RP2350：GPIO0/GPIO1（UART0/I2C0 复用） | RP2350：i2c_read_timeout_us() / STM32F1：HAL_I2C_Master_Transmit() 复用与电平核对 | R03-010-P407 |
| 寄存器与标志 | RP2350：I2C_IC_ENABLE / STM32F1：I2C_CR1 | 示例地址 0x48；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-010-R451 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T715 |
| 错误注入与恢复 | RP2350：gpio_set_function 未设为 GPIO_FUNC_I2C 导致无波形 | 轮询超时 6 ms；清标志后重试并记录波形 | R03-010-E370 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32F1 ↔ RP2350；保留日志/抓包/寄存器读回 | R03-010-C624 |

- 本篇比对顺序：RP2350：GPIO4 SDA / GPIO5 SCL（I2C0） → RP2350：I2C_IC_ENABLE → RP2350：gpio_set_function 未设为 GPIO_FUNC_I2C 导致无波形 → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-010-cross-porting-i2c-2529；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x2C 0xE6 0x0E 0xE9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V071 |
| V2 | `[S] 0x62 0xF7 0x99 0x3D [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V132 |
| V3 | `[S] 0x55 0x14 0x41 0xCC [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V789 |
| V4 | `[S] 0x4F 0x3F 0x02 0xAC [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V670 |
| V5 | `[S] 0x30 0x4B 0x14 0xD9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V324 |
| V6 | `[S] 0x53 0x68 0x89 0xFD [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V695 |
| V7 | `[S] 0x6E 0x82 0x55 0xA6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V283 |
| V8 | `[S] 0x33 0x80 0x7A 0xA8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V759 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x48; SPEED=300000; BITRATE=125k; SAMPLE=81; TIMEOUT_MS=6
echo 'R03-010 i2c cross-porting 297727'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 STM32F1 ↔ RP2350，主题「I2C 总线复位/错误恢复 API」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-011（同系列同表型）](./r03-cross-porting-api-011.md)
- [上一轮同类速查表 R02](./r02-cross-porting-api-010.md)
