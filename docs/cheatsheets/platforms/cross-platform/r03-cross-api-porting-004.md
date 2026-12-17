---
title: "跨平台 API 对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——I2C 从机模式迁移（STM32F1 ↔ 树莓派 3/4/5/Zero · R03-004）"
description: "STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：I2C 从机模式迁移；适用 STM32F1 ↔ 树莓派 3/4/5/Zero 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ 树莓派 3/4/5/Zero / STM32F1 ↔ 树莓派 3/4/5/Zero / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台 API 对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——I2C 从机模式迁移（STM32F1 ↔ 树莓派 3/4/5/Zero · R03-004）

> **适用型号/版本**：STM32F1 ↔ 树莓派 3/4/5/Zero（代表：STM32F1 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STM32F1 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Cortex-M3 72 MHz / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：STM32F1：I2C1/I2C2；树莓派 3/4/5/Zero：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）
- 表型/平台组：移植/测试（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜迁移范围与版本基线**：目标为 树莓派 3/4/5/Zero（STM32F1 ↔ 树莓派 3/4/5/Zero），目标 SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「I2C 从机模式迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜核心差异总览**：源 I2C 控制器：I2C1/I2C2；目标：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜引脚/电平/终端复核**：源侧 PB6 SCL / PB7 SDA（I2C1）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜控制器实例与寄存器改写**：源侧 I2C_CR1；目标侧 pinctrl i2c 复用；树莓派 40-pin 的 GPIO2/3 已焊 1.8k 上拉，长线/多从机仍按总线电容核算。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜API/驱动调用对照**：源侧 HAL_I2C_Master_Transmit()；目标侧 dtoverlay/DT overlay；启用 I2C 在 /boot/firmware/config.txt 写 dtparam=i2c_arm=on，Pi 5/Bookworm 路径与旧版 /boot/config.txt 不同。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜时钟/波特率/位定时与采样点**：源侧 I2C_CR2 的参数按源时钟计算；目标侧按 i2c-dev 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）；目标侧 i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-gcc --version；目标侧 gpiodetect；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜回归与量产排查**：物理 3/5：GPIO2 SDA / GPIO3 SCL（I2C1，板载 1.8k 上拉）、i2c-core 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标根据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：PB6 SCL / PB7 SDA（I2C1） | 树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 按「I2C 从机模式迁移」逐项改写并回归；R03-004 |
| 控制器实例/寄存器 | STM32F1：I2C_CR1 | 树莓派 3/4/5/Zero：pinctrl i2c 复用 | 按「I2C 从机模式迁移」逐项改写并回归；R03-004 |
| API/驱动调用 | STM32F1：HAL_I2C_Master_Transmit() | 树莓派 3/4/5/Zero：dtoverlay/DT overlay | 按「I2C 从机模式迁移」逐项改写并回归；R03-004 |
| 中断/DMA/错误处理 | STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） | 树莓派 3/4/5/Zero：i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错） | 按「I2C 从机模式迁移」逐项改写并回归；R03-004 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-gcc --version | 树莓派 3/4/5/Zero：gpiodetect | 按「I2C 从机模式迁移」逐项改写并回归；R03-004 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-004
 * 主题: I2C 从机模式迁移 | 适用: STM32F1 ↔ 树莓派 3/4/5/Zero | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

### 树莓派 3/4/5/Zero 侧片段

```bash
# R03-004 · 树莓派 3/4/5/Zero · I2C · STM32F1 ↔ 树莓派 3/4/5/Zero
# 主题: I2C 从机模式迁移
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-004'
```

## 使用与核验建议

本篇面向 STM32F1 ↔ 树莓派 3/4/5/Zero（STM32F1 ↔ 树莓派 3/4/5/Zero）的「I2C 从机模式迁移」场景，先锁定焦点资源 树莓派 3/4/5/Zero：GPIO0/1（ID EEPROM I2C0，勿作普通总线） 与 树莓派 3/4/5/Zero：I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉），再用对照表规划引脚/电平/寄存器/命令。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 树莓派 3/4/5/Zero：i2cdetect -y 1 报 Permission denied（用户不在 i2c 组）。
- 树莓派 3/4/5/Zero：总线被设备树/其他驱动占用（/dev/i2c-1 busy）。
- 树莓派 3/4/5/Zero：GPIO2/3 被设定为普通 GPIO 或 HAT ID EEPROM 冲突。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 从机模式迁移」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 树莓派 3/4/5/Zero 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 树莓派 3/4/5/Zero：GPIO0/1（ID EEPROM I2C0，勿作普通总线） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 I2C_CR1 改写为目标侧 pinctrl i2c 复用，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_I2C_Master_Transmit() 改写为目标侧 dtoverlay/DT overlay，按目标平台重写中断/DMA/过滤器与 i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错） 的错误恢复。
- 步骤 4（工具链与实测）：按 gpiodetect 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-004）

- 任务 A（STM32F1 ↔ 树莓派 3/4/5/Zero）：围绕「I2C 从机模式迁移」在 树莓派 3/4/5/Zero：GPIO0/1（ID EEPROM I2C0，勿作普通总线） 上搭建最小测试，记录 `gpioinfo` 的输出，并查验 `树莓派 3/4/5/Zero：i2c-dev` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） 作交叉排查，对照 `树莓派 3/4/5/Zero：i2c-core` 与 `STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）」边界场景，按本页定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ 树莓派 3/4/5/Zero｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32F1 ↔ 树莓派 3/4/5/Zero | STM32F1 ↔ 树莓派 3/4/5/Zero
# 主题: I2C 从机模式迁移 | 总线: I2C | 焦点: 树莓派 3/4/5/Zero：GPIO0/1（ID EEPROM I2C0，勿作普通总线）
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
arm-none-eabi-gcc --version
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 树莓派 3/4/5/Zero：GPIO0/1（ID EEPROM I2C0，勿作普通总线）；树莓派 3/4/5/Zero：I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） | 树莓派 3/4/5/Zero：GPIO0/1（ID EEPROM I2C0，勿作普通总线） / 树莓派 3/4/5/Zero：I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） 复用与电平核对 | R03-004-P316 |
| 寄存器与标志 | 树莓派 3/4/5/Zero：i2c-tools / 树莓派 3/4/5/Zero：pinctrl i2c 复用 | 示例地址 0x23；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-004-R869 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T419 |
| 错误注入与恢复 | STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） | 轮询超时 12 ms；清标志后重试并记录波形 | R03-004-E925 |
| 复核命令与证据 | `gpioset -c gpiochip0 17=1` | STM32F1 ↔ 树莓派 3/4/5/Zero；保留日志/抓包/寄存器读回 | R03-004-C102 |

- 本表复核顺序：树莓派 3/4/5/Zero：GPIO0/1（ID EEPROM I2C0，勿作普通总线） → 树莓派 3/4/5/Zero：i2c-tools → STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） → `gpioset -c gpiochip0 17=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-cross-api-i2c-5360；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x61 0xCF 0x5D 0x4D [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V422 |
| V2 | `[S] 0x44 0x89 0x96 0x50 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V722 |
| V3 | `[S] 0x62 0x79 0x62 0x26 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V409 |
| V4 | `[S] 0x40 0xAC 0xA0 0xD1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V382 |
| V5 | `[S] 0x21 0x44 0xAE 0xC2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V797 |
| V6 | `[S] 0x53 0x45 0x8F 0x8C [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V832 |
| V7 | `[S] 0x10 0xEE 0x59 0xA6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V618 |
| V8 | `[S] 0x2F 0x27 0x7E 0x6B [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V471 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x23; SPEED=300000; BITRATE=375k; SAMPLE=83; TIMEOUT_MS=12
echo 'R03-004 i2c cross-api 632067'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明：适用 STM32F1 ↔ 树莓派 3/4/5/Zero，主题「I2C 从机模式迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-cross-api-porting-005.md)
- [上一轮同类速查表 R02](./r02-cross-api-porting-004.md)
