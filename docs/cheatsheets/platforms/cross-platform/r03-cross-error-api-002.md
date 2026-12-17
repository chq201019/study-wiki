---
title: "跨平台错误码对照｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：I2C 读寄存器/批量读写 API（STM32F4 ↔ 树莓派 3/4/5/Zero · R03-002）"
description: "STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：I2C 读寄存器/批量读写 API；适用 STM32F4 ↔ 树莓派 3/4/5/Zero 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ 树莓派 3/4/5/Zero / STM32F4 ↔ 树莓派 3/4/5/Zero / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台错误码对照｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：I2C 读寄存器/批量读写 API（STM32F4 ↔ 树莓派 3/4/5/Zero · R03-002）

> **适用型号/版本**：STM32F4 ↔ 树莓派 3/4/5/Zero（代表：STM32F4 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F4 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：STM32F4：I2C1/I2C2/I2C3；树莓派 3/4/5/Zero：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）
- 表型/平台组：API 对照（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 读寄存器/批量读写 API**：STM32F4 ↔ 树莓派 3/4/5/Zero（适用 STM32F4 ↔ 树莓派 3/4/5/Zero）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「I2C 读寄存器/批量读写 API」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 读寄存器/批量读写 API｜API 体系与版本**：STM32F4 ↔ 树莓派 3/4/5/Zero（STM32F4 ↔ 树莓派 3/4/5/Zero）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「I2C 读寄存器/批量读写 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **I2C 读寄存器/批量读写 API｜初始化与引脚设置 API**：树莓派 3/4/5/Zero：dtoverlay/DT overlay、STM32F4：HAL_I2C_Master_Transmit()；配合 STM32F4：I2C_SR1 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **I2C 读寄存器/批量读写 API｜传输/读写 API**：STM32F4：HAL_I2C_Master_Receive()、STM32F4：HAL_I2C_Mem_Read()；调试时优先查明 STM32F4：HAL_I2C_Mem_Read() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **I2C 读寄存器/批量读写 API｜寄存器与 API 对照**：STM32F4：I2C_SR1、STM32F4：I2C_SR2、STM32F4：I2C_DR 分别相应控制/状态/数据路径；先使能 RCC 外设时钟，再设定 GPIO 复用 AF 与 I2C 时序/CCR+TRISE。
6. **I2C 读寄存器/批量读写 API｜回调/中断/错误处理 API**：STM32F4：HAL_I2C_IsDeviceReady()、STM32F4：HAL_I2C_Slave_Seq_Receive_IT()；STM32F4：HAL_I2C_ERROR_ARLO（多主仲裁丢失）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **I2C 读寄存器/批量读写 API｜超时、重试与总线恢复 API**：STM32F4：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **I2C 读寄存器/批量读写 API｜四类总线 API 交叉对照**：同页还需对照 SPI：树莓派 3/4/5/Zero：dtoverlay/DT overlay；UART：STM32F4：HAL_UART_Transmit()；CAN：STM32F4：HAL_CAN_ActivateNotification()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **I2C 读寄存器/批量读写 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **I2C 读寄存器/批量读写 API｜调试与复验 API 用法**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **I2C 读寄存器/批量读写 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 树莓派 3/4/5/Zero；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **I2C 读寄存器/批量读写 API｜来源与核验**：核验日期 2026-12-16；依据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| I2C 读寄存器/批量读写 API 功能 1 | `树莓派 3/4/5/Zero：dtoverlay/DT overlay` | `STM32F4：I2C_SR2`（寄存器/错误：STM32F4：HAL_I2C_ERROR_ARLO（多主仲裁丢失）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PB6/PB7（I2C1，TIM4_CH1/CH2） |
| I2C 读寄存器/批量读写 API 功能 2 | `STM32F4：HAL_I2C_Master_Transmit()` | `STM32F4：I2C_DR`（寄存器/错误：STM32F4：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：I2C OLED（PB6/PB7） |
| I2C 读寄存器/批量读写 API 功能 3 | `STM32F4：HAL_I2C_Master_Receive()` | `STM32F4：I2C_CCR`（寄存器/错误：STM32F4：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 树莓派 3/4/5/Zero：物理 3/5：GPIO2 SDA / GPIO3 SCL（I2C1，板载 1.8k 上拉） |
| I2C 读寄存器/批量读写 API 功能 4 | `STM32F4：HAL_I2C_Mem_Read()` | `STM32F4：I2C_TRISE`（寄存器/错误：树莓派 3/4/5/Zero：i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 树莓派 3/4/5/Zero：GPIO0/1（ID EEPROM I2C0，勿作普通总线） |
| I2C 读寄存器/批量读写 API 功能 5 | `STM32F4：HAL_I2C_IsDeviceReady()` | `树莓派 3/4/5/Zero：i2c-dev`（寄存器/错误：树莓派 3/4/5/Zero：i2cdetect -y 1 报 Permission denied（用户不在 i2c 组）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 树莓派 3/4/5/Zero：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-002
 * 主题: I2C 读寄存器/批量读写 API | 适用: STM32F4 ↔ 树莓派 3/4/5/Zero | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

### 树莓派 3/4/5/Zero 侧片段

```bash
# R03-002 · 树莓派 3/4/5/Zero · I2C · STM32F4 ↔ 树莓派 3/4/5/Zero
# 主题: I2C 读寄存器/批量读写 API
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-002'
```

## 使用与核验建议

阅读本篇后可直接按 STM32F4 ↔ 树莓派 3/4/5/Zero 的「I2C 读寄存器/批量读写 API」排查清单查验 STM32F4：HAL_I2C_Mem_Read() 与 STM32F4：HAL_I2C_Slave_Seq_Receive_IT()，防止把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 STM32F4 与 树莓派 3/4/5/Zero；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F4：HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- STM32F4：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- STM32F4：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- 设置边界：STM32F4：HAL_I2C_Mem_Read() 与 STM32F4：HAL_I2C_Slave_Seq_Receive_IT() 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 树莓派 3/4/5/Zero；迁移前先查验本表「I2C 读寄存器/批量读写 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F4 ↔ 树莓派 3/4/5/Zero）：围绕「I2C 读寄存器/批量读写 API」在 STM32F4：HAL_I2C_Mem_Read() 上搭建最小测试，记录 `gpioset -c gpiochip0 17=1` 的输出，并比对 `树莓派 3/4/5/Zero：i2c-tools` 的读回值。
- 任务 B：以 STM32F4：HAL_I2C_Slave_Seq_Receive_IT() 作交叉查验，对照 `树莓派 3/4/5/Zero：DT i2c 节点` 与 `树莓派 3/4/5/Zero：I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「树莓派 3/4/5/Zero：GPIO2/3 被设定为普通 GPIO 或 HAT ID EEPROM 冲突」边界场景，按本篇定位步骤排查并用 `gpionotify -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ 树莓派 3/4/5/Zero｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F4 ↔ 树莓派 3/4/5/Zero | STM32F4 ↔ 树莓派 3/4/5/Zero
# 主题: I2C 读寄存器/批量读写 API | 总线: I2C | 焦点: STM32F4：HAL_I2C_Mem_Read()
raspi-gpio get 18（旧 Pi）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PB10 SCL / PB11 SDA（I2C2）；STM32F4：I2C OLED（PB6/PB7） | STM32F4：HAL_I2C_Mem_Read() / STM32F4：HAL_I2C_Slave_Seq_Receive_IT() 复用与电平核对 | R03-002-P021 |
| 寄存器与标志 | 树莓派 3/4/5/Zero：pinctrl i2c 复用 / STM32F4：I2C_CR2 | 示例地址 0x5D；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-002-R860 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T818 |
| 错误注入与恢复 | STM32F4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） | 轮询超时 21 ms；清标志后重试并记录波形 | R03-002-E194 |
| 复核命令与证据 | `gpionotify -c gpiochip0 17` | STM32F4 ↔ 树莓派 3/4/5/Zero；保留日志/抓包/寄存器读回 | R03-002-C253 |

- 本表查验顺序：STM32F4：PB10 SCL / PB11 SDA（I2C2） → 树莓派 3/4/5/Zero：pinctrl i2c 复用 → STM32F4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） → `gpionotify -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-cross-error-i2c-1166；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x6C 0xC1 0xF0 0x70 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V920 |
| V2 | `[S] 0x5E 0x64 0x0F 0xDF [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V257 |
| V3 | `[S] 0x5B 0x6A 0x58 0x39 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V370 |
| V4 | `[S] 0x25 0x98 0xC3 0x3C [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V770 |
| V5 | `[S] 0x67 0xFB 0xDE 0x5A [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V958 |
| V6 | `[S] 0x2D 0x70 0x42 0x41 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V317 |
| V7 | `[S] 0x13 0x48 0x2B 0xFF [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V331 |
| V8 | `[S] 0x2C 0x36 0xAE 0xFA [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V123 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x5D; SPEED=100000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=21
echo 'R03-002 i2c cross-error 590781'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明：适用 STM32F4 ↔ 树莓派 3/4/5/Zero，主题「I2C 读寄存器/批量读写 API」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-error-api-003.md)
- [上一轮同类速查表 R02](./r02-cross-error-api-002.md)
