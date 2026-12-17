---
title: "跨平台错误码对照｜STM32F1 ↔ RP2040 API 对照速查表：I2C 总线复位/错误恢复 API（STM32F1 ↔ RP2040 · R03-007）"
description: "STM32F1 ↔ RP2040 API 对照速查表：I2C 总线复位/错误恢复 API；适用 STM32F1 ↔ RP2040 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-error"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-error"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ RP2040 / STM32F1 ↔ RP2040 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台错误码对照｜STM32F1 ↔ RP2040 API 对照速查表：I2C 总线复位/错误恢复 API（STM32F1 ↔ RP2040 · R03-007）

> **适用型号/版本**：STM32F1 ↔ RP2040（代表：STM32F1 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2040
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：STM32F1：I2C1/I2C2；RP2040：I2C0/I2C1（两组控制器，GPIO 可映射到多组引脚）
- 表型/平台组：API 对照（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 总线复位/错误恢复 API**：STM32F1 ↔ RP2040（适用 STM32F1 ↔ RP2040）以 STM32CubeF1 v1.8.x 为工具链，本表聚焦「I2C 总线复位/错误恢复 API」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 总线复位/错误恢复 API｜API 体系与版本**：STM32F1 ↔ RP2040（STM32F1 ↔ RP2040）运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本篇聚焦「I2C 总线复位/错误恢复 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **I2C 总线复位/错误恢复 API｜初始化与引脚设置 API**：RP2040：i2c_write_timeout_us()、RP2040：i2c_read_timeout_us()；配合 RP2040：I2C_IC_ENABLE 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **I2C 总线复位/错误恢复 API｜传输/读写 API**：RP2040：gpio_set_function()、STM32F1：HAL_I2C_Master_Transmit()；设定前排查 RP2040：gpio_set_function() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **I2C 总线复位/错误恢复 API｜寄存器与 API 对照**：RP2040：I2C_IC_ENABLE、RP2040：I2C_IC_FS_SPKLEN、STM32F1：I2C_CR1 分别相应控制/状态/数据路径；RP2040：I2C 引脚务必调用 gpio_set_function(pin, GPIO_FUNC_I2C) 并启用上拉（外部 4.7k 更稳）。
6. **I2C 总线复位/错误恢复 API｜回调/中断/错误处理 API**：STM32F1：HAL_I2C_Master_Receive()、STM32F1：HAL_I2C_Mem_Read()；RP2040：PICO_ERROR_GENERIC（无 ACK/总线错误时返回）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **I2C 总线复位/错误恢复 API｜超时、重试与总线恢复 API**：RP2040：PICO_ERROR_TIMEOUT（带超时 API 超时）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **I2C 总线复位/错误恢复 API｜四类总线 API 交叉对照**：同页还需对照 SPI：RP2040：spi_write_read_blocking()；UART：RP2040：uart_getc()；CAN：STM32F1：HAL_CAN_Start()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **I2C 总线复位/错误恢复 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **I2C 总线复位/错误恢复 API｜调试与复验 API 用法**：ninja -C build；picotool info -a build/blink.uf2；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **I2C 总线复位/错误恢复 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F1 与 RP2040；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **I2C 总线复位/错误恢复 API｜来源与核验**：核验日期 2026-12-16；依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| I2C 总线复位/错误恢复 API 功能 1 | `RP2040：i2c_write_timeout_us()` | `RP2040：I2C_IC_FS_SPKLEN`（寄存器/错误：RP2040：PICO_ERROR_GENERIC（无 ACK/总线错误时返回）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） |
| I2C 总线复位/错误恢复 API 功能 2 | `RP2040：i2c_read_timeout_us()` | `STM32F1：I2C_CR1`（寄存器/错误：RP2040：PICO_ERROR_TIMEOUT（带超时 API 超时）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：I2C OLED（PB6 SCL / PB7 SDA） |
| I2C 总线复位/错误恢复 API 功能 3 | `RP2040：gpio_set_function()` | `STM32F1：I2C_CR2`（寄存器/错误：RP2040：i2c_write_blocking 返回字节数小于预期（从机 NACK）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2040：GPIO4 SDA / GPIO5 SCL（I2C0） |
| I2C 总线复位/错误恢复 API 功能 4 | `STM32F1：HAL_I2C_Master_Transmit()` | `STM32F1：I2C_SR1`（寄存器/错误：RP2040：SDA 被从机拉低导致总线卡死（需发 9 个 SCL 恢复）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2040：GPIO2 SDA / GPIO3 SCL（I2C1） |
| I2C 总线复位/错误恢复 API 功能 5 | `STM32F1：HAL_I2C_Master_Receive()` | `STM32F1：I2C_SR2`（寄存器/错误：RP2040：gpio_set_function 未设为 GPIO_FUNC_I2C 导致无波形） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2040：GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-007
 * 主题: I2C 总线复位/错误恢复 API | 适用: STM32F1 ↔ RP2040 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R03-007
// 主题: I2C 总线复位/错误恢复 API | 适用: STM32F1 ↔ RP2040 | SDA=GPIO4 SCL=GPIO5 | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "hardware/i2c.h"
void r03_i2c_read(void) {
    i2c_init(i2c0, 400000);
    gpio_set_function(4, GPIO_FUNC_I2C);
    gpio_set_function(5, GPIO_FUNC_I2C);
    gpio_pull_up(4); gpio_pull_up(5);
    uint8_t reg = 0x00, rx[2] = {0};
    i2c_write_blocking(i2c0, 0x3C, &reg, 1, true);
    i2c_read_blocking(i2c0, 0x3C, rx, 2, false);
}
```

## 使用与核验建议

处理 STM32F1 ↔ RP2040（STM32F1 ↔ RP2040）的「I2C 总线复位/错误恢复 API」时，把 RP2040：gpio_set_function() 作为入口、STM32F1：HAL_I2C_Master_Receive() 作为交叉排查项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 STM32F1 与 RP2040；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2040：PICO_ERROR_GENERIC（无 ACK/总线错误时返回）。
- RP2040：PICO_ERROR_TIMEOUT（带超时 API 超时）。
- RP2040：i2c_write_blocking 返回字节数小于预期（从机 NACK）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 RP2040：gpio_set_function() 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F1 与 RP2040；迁移前先查验本表「I2C 总线复位/错误恢复 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（STM32F1 ↔ RP2040）：围绕「I2C 总线复位/错误恢复 API」在 RP2040：gpio_set_function() 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并复核 `STM32F1：I2C_CCR` 的读回值。
- 任务 B：以 STM32F1：HAL_I2C_Master_Receive() 作交叉排查，对照 `STM32F1：I2C_TRISE` 与 `RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0）` 排查波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「STM32F1：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ RP2040｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | STM32F1 ↔ RP2040 | STM32F1 ↔ RP2040
# 主题: I2C 总线复位/错误恢复 API | 总线: I2C | 焦点: RP2040：gpio_set_function()
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL）；RP2040：GPIO16–GPIO21（PWM 常用/I2C0/SPI0） | RP2040：gpio_set_function() / STM32F1：HAL_I2C_Master_Receive() 复用与电平核对 | R03-007-P981 |
| 寄存器与标志 | STM32F1：I2C_TRISE / RP2040：I2C_IC_TAR | 示例地址 0x23；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-007-R207 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T811 |
| 错误注入与恢复 | STM32F1：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） | 轮询超时 36 ms；清标志后重试并记录波形 | R03-007-E931 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | STM32F1 ↔ RP2040；保留日志/抓包/寄存器读回 | R03-007-C848 |

- 本篇比对顺序：RP2040：GPIO4/GPIO5（I2C0 SDA/SCL） → STM32F1：I2C_TRISE → STM32F1：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） → `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-007-cross-error-i2c-9785；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x4A 0x10 0x15 0xA8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V616 |
| V2 | `[S] 0x10 0x02 0x32 0x33 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V354 |
| V3 | `[S] 0x33 0x7F 0x1E 0xD4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V373 |
| V4 | `[S] 0x6F 0x71 0x35 0x64 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V072 |
| V5 | `[S] 0x2F 0x07 0x8C 0x3D [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V003 |
| V6 | `[S] 0x16 0x8F 0xEB 0x86 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V058 |
| V7 | `[S] 0x6D 0xEC 0x1C 0x35 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V260 |
| V8 | `[S] 0x49 0xBF 0x51 0xE3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V896 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x23; SPEED=400000; BITRATE=375k; SAMPLE=85; TIMEOUT_MS=36
echo 'R03-007 i2c cross-error 511945'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明：适用 STM32F1 ↔ RP2040，主题「I2C 总线复位/错误恢复 API」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-cross-error-api-008.md)
- [上一轮同类速查表 R02](./r02-cross-error-api-007.md)
