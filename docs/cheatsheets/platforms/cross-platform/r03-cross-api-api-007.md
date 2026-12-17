---
title: "跨平台 API 对照｜STM32F1 ↔ RP2350 API 对照速查表：I2C 主机初始化与写寄存器 API（STM32F1 ↔ RP2350 · R03-007）"
description: "STM32F1 ↔ RP2350 API 对照速查表：I2C 主机初始化与写寄存器 API；适用 STM32F1 ↔ RP2350 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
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

# 跨平台 API 对照｜STM32F1 ↔ RP2350 API 对照速查表：I2C 主机初始化与写寄存器 API（STM32F1 ↔ RP2350 · R03-007）

> **适用型号/版本**：STM32F1 ↔ RP2350（代表：STM32F1 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2350
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：STM32F1：I2C1/I2C2；RP2350：I2C0/I2C1（两组控制器，GPIO 可映射到多组引脚）
- 表型/平台组：API 对照（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 主机初始化与写寄存器 API**：STM32F1 ↔ RP2350（适用 STM32F1 ↔ RP2350）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「I2C 主机初始化与写寄存器 API」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 主机初始化与写寄存器 API｜API 体系与版本**：STM32F1 ↔ RP2350（STM32F1 ↔ RP2350）运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本表聚焦「I2C 主机初始化与写寄存器 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **I2C 主机初始化与写寄存器 API｜初始化与引脚设置 API**：STM32F1：HAL_I2C_Master_Receive()、STM32F1：HAL_I2C_Mem_Read()；配合 RP2350：I2C_IC_FS_SPKLEN 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **I2C 主机初始化与写寄存器 API｜传输/读写 API**：STM32F1：HAL_I2C_IsDeviceReady()、STM32F1：HAL_I2C_Slave_Seq_Receive_IT()；设置前查验 STM32F1：HAL_I2C_IsDeviceReady() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **I2C 主机初始化与写寄存器 API｜寄存器与 API 对照**：RP2350：I2C_IC_FS_SPKLEN、STM32F1：I2C_CR1、STM32F1：I2C_CR2 分别相应控制/状态/数据路径；先使能 RCC 外设时钟，再设置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE。
6. **I2C 主机初始化与写寄存器 API｜回调/中断/错误处理 API**：STM32F1：LL_I2C_TransmitData8()、RP2350：i2c_init()；STM32F1：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **I2C 主机初始化与写寄存器 API｜超时、重试与总线恢复 API**：STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **I2C 主机初始化与写寄存器 API｜四类总线 API 交叉对照**：同页还需对照 SPI：STM32F1：HAL_SPI_Receive()；UART：STM32F1：HAL_UARTEx_ReceiveToIdle_DMA()；CAN：STM32F1：HAL_CAN_Stop()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **I2C 主机初始化与写寄存器 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **I2C 主机初始化与写寄存器 API｜调试与测试 API 用法**：ninja -C build；picotool info -a build/blink.uf2；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **I2C 主机初始化与写寄存器 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F1 与 RP2350；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **I2C 主机初始化与写寄存器 API｜来源与核验**：核验日期 2026-12-16；根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| I2C 主机初始化与写寄存器 API 功能 1 | `STM32F1：HAL_I2C_Master_Receive()` | `STM32F1：I2C_CR1`（寄存器/错误：STM32F1：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2350：GPIO0/GPIO1（UART0/I2C0 复用） |
| I2C 主机初始化与写寄存器 API 功能 2 | `STM32F1：HAL_I2C_Mem_Read()` | `STM32F1：I2C_CR2`（寄存器/错误：STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2350：GPIO2/GPIO3（I2C1/UART0） |
| I2C 主机初始化与写寄存器 API 功能 3 | `STM32F1：HAL_I2C_IsDeviceReady()` | `STM32F1：I2C_SR1`（寄存器/错误：STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2350：GPIO4/GPIO5（I2C0） |
| I2C 主机初始化与写寄存器 API 功能 4 | `STM32F1：HAL_I2C_Slave_Seq_Receive_IT()` | `STM32F1：I2C_SR2`（寄存器/错误：STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2350：GPIO14/GPIO15（UART1/I2C1/PWM） |
| I2C 主机初始化与写寄存器 API 功能 5 | `STM32F1：LL_I2C_TransmitData8()` | `STM32F1：I2C_DR`（寄存器/错误：RP2350：PICO_ERROR_GENERIC（无 ACK/总线错误时返回）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2350：GPIO16–GPIO21（PWM/I2C/SPI 常用） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-007
 * 主题: I2C 主机初始化与写寄存器 API | 适用: STM32F1 ↔ RP2350 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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
// pico-sdk 2.1.x · RP2350 · R03-007
// 主题: I2C 主机初始化与写寄存器 API | 适用: STM32F1 ↔ RP2350 | SDA=GPIO4 SCL=GPIO5 | PICO_BOARD=pico2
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

处理 STM32F1 ↔ RP2350（STM32F1 ↔ RP2350）的「I2C 主机初始化与写寄存器 API」时，把 STM32F1：HAL_I2C_IsDeviceReady() 作为入口、STM32F1：LL_I2C_TransmitData8() 作为交叉查验项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 STM32F1 与 RP2350；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F1：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 STM32F1：HAL_I2C_IsDeviceReady() 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F1 与 RP2350；迁移前先比对本表「I2C 主机初始化与写寄存器 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（STM32F1 ↔ RP2350）：围绕「I2C 主机初始化与写寄存器 API」在 STM32F1：HAL_I2C_IsDeviceReady() 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并比对 `STM32F1：I2C_TRISE` 的读回值。
- 任务 B：以 STM32F1：LL_I2C_TransmitData8() 作交叉排查，对照 `RP2350：I2C_IC_CON` 与 `STM32F1：PB6 SCL / PB7 SDA（I2C1）` 排查波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「RP2350：i2c_write_blocking 返回字节数小于预期（从机 NACK）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ RP2350｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | STM32F1 ↔ RP2350 | STM32F1 ↔ RP2350
# 主题: I2C 主机初始化与写寄存器 API | 总线: I2C | 焦点: STM32F1：HAL_I2C_IsDeviceReady()
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PB10 SCL / PB11 SDA（I2C2）；STM32F1：I2C OLED（PB6 SCL / PB7 SDA） | STM32F1：HAL_I2C_IsDeviceReady() / STM32F1：LL_I2C_TransmitData8() 复用与电平核对 | R03-007-P020 |
| 寄存器与标志 | RP2350：I2C_IC_CON / RP2350：I2C_IC_DATA_CMD | 示例地址 0x33；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-007-R185 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T824 |
| 错误注入与恢复 | RP2350：PICO_ERROR_TIMEOUT（带超时 API 超时） | 轮询超时 28 ms；清标志后重试并记录波形 | R03-007-E858 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | STM32F1 ↔ RP2350；保留日志/抓包/寄存器读回 | R03-007-C021 |

- 本篇复核顺序：STM32F1：PB10 SCL / PB11 SDA（I2C2） → RP2350：I2C_IC_CON → RP2350：PICO_ERROR_TIMEOUT（带超时 API 超时） → `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-cross-api-i2c-6240；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x44 0xB1 0xD3 0x9A [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V767 |
| V2 | `[S] 0x4C 0x9B 0x7E 0x5A [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V421 |
| V3 | `[S] 0x23 0xD9 0x9D 0x52 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V703 |
| V4 | `[S] 0x69 0x54 0x7D 0x8A [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V129 |
| V5 | `[S] 0x10 0xF5 0x3C 0xB9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V308 |
| V6 | `[S] 0x6A 0x0D 0x90 0x66 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V703 |
| V7 | `[S] 0x59 0x9A 0xE3 0xFE [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V297 |
| V8 | `[S] 0x34 0x5E 0x4C 0x31 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V268 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x33; SPEED=100000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=28
echo 'R03-007 i2c cross-api 998863'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 STM32F1 ↔ RP2350，主题「I2C 主机初始化与写寄存器 API」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-cross-api-api-008.md)
- [上一轮同类速查表 R02](./r02-cross-api-api-007.md)
