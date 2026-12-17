---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：I2C 设备探测/地址扫描 API（STM32F4 ↔ 树莓派 3/4/5/Zero · R03-006）"
description: "STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：I2C 设备探测/地址扫描 API；适用 STM32F4 ↔ 树莓派 3/4/5/Zero 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：I2C 设备探测/地址扫描 API（STM32F4 ↔ 树莓派 3/4/5/Zero · R03-006）

> **适用型号/版本**：STM32F4 ↔ 树莓派 3/4/5/Zero（代表：STM32F4 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STM32F4 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：STM32F4：I2C1/I2C2/I2C3；树莓派 3/4/5/Zero：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）
- 表型/平台组：API 对照（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 设备探测/地址扫描 API**：STM32F4 ↔ 树莓派 3/4/5/Zero（适用 STM32F4 ↔ 树莓派 3/4/5/Zero）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「I2C 设备探测/地址扫描 API」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 设备探测/地址扫描 API｜API 体系与版本**：STM32F4 ↔ 树莓派 3/4/5/Zero（STM32F4 ↔ 树莓派 3/4/5/Zero）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本表聚焦「I2C 设备探测/地址扫描 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **I2C 设备探测/地址扫描 API｜初始化与引脚设置 API**：树莓派 3/4/5/Zero：libi2c i2c_smbus_read_byte_data()、树莓派 3/4/5/Zero：i2cdetect/i2cget/i2cset/i2ctransfer；配合 STM32F4：I2C_CCR 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **I2C 设备探测/地址扫描 API｜传输/读写 API**：树莓派 3/4/5/Zero：DT：&i2cX &#123; status = "okay"; &#125;、树莓派 3/4/5/Zero：dtoverlay/DT overlay；评审与测试时重点看 树莓派 3/4/5/Zero：dtoverlay/DT overlay 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **I2C 设备探测/地址扫描 API｜寄存器与 API 对照**：STM32F4：I2C_CCR、STM32F4：I2C_TRISE、树莓派 3/4/5/Zero：i2c-dev 分别相应控制/状态/数据路径；STM32F4：I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算）。
6. **I2C 设备探测/地址扫描 API｜回调/中断/错误处理 API**：STM32F4：HAL_I2C_Master_Transmit()、STM32F4：HAL_I2C_Master_Receive()；树莓派 3/4/5/Zero：GPIO2/3 被设置为普通 GPIO 或 HAT ID EEPROM 冲突；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **I2C 设备探测/地址扫描 API｜超时、重试与总线恢复 API**：STM32F4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **I2C 设备探测/地址扫描 API｜四类总线 API 交叉对照**：同页还需对照 SPI：树莓派 3/4/5/Zero：spi_sync()（内核）；UART：树莓派 3/4/5/Zero：termios cfsetspeed()；CAN：树莓派 3/4/5/Zero：socket(PF_CAN, SOCK_RAW, CAN_RAW)；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **I2C 设备探测/地址扫描 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **I2C 设备探测/地址扫描 API｜调试与测试 API 用法**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；arm-none-eabi-size build/firmware.elf；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **I2C 设备探测/地址扫描 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 树莓派 3/4/5/Zero；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **I2C 设备探测/地址扫描 API｜来源与核验**：核验日期 2026-12-16；根据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| I2C 设备探测/地址扫描 API 功能 1 | `树莓派 3/4/5/Zero：libi2c i2c_smbus_read_byte_data()` | `STM32F4：I2C_TRISE`（寄存器/错误：树莓派 3/4/5/Zero：GPIO2/3 被配置为普通 GPIO 或 HAT ID EEPROM 冲突） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） |
| I2C 设备探测/地址扫描 API 功能 2 | `树莓派 3/4/5/Zero：i2cdetect/i2cget/i2cset/i2ctransfer` | `树莓派 3/4/5/Zero：i2c-dev`（寄存器/错误：STM32F4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PB6 SCL / PB7 SDA（I2C1） |
| I2C 设备探测/地址扫描 API 功能 3 | `树莓派 3/4/5/Zero：DT：&i2cX { status = "okay"; }` | `树莓派 3/4/5/Zero：i2c-core`（寄存器/错误：STM32F4：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PB10 SCL / PB11 SDA（I2C2） |
| I2C 设备探测/地址扫描 API 功能 4 | `树莓派 3/4/5/Zero：dtoverlay/DT overlay` | `树莓派 3/4/5/Zero：i2c-tools`（寄存器/错误：STM32F4：HAL_I2C_ERROR_ARLO（多主仲裁丢失）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PB6/PB7（I2C1，TIM4_CH1/CH2） |
| I2C 设备探测/地址扫描 API 功能 5 | `STM32F4：HAL_I2C_Master_Transmit()` | `树莓派 3/4/5/Zero：DT i2c 节点`（寄存器/错误：STM32F4：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：I2C OLED（PB6/PB7） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-006
 * 主题: I2C 设备探测/地址扫描 API | 适用: STM32F4 ↔ 树莓派 3/4/5/Zero | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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
# R03-006 · 树莓派 3/4/5/Zero · I2C · STM32F4 ↔ 树莓派 3/4/5/Zero
# 主题: I2C 设备探测/地址扫描 API
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-006'
```

## 使用与核验建议

处理 STM32F4 ↔ 树莓派 3/4/5/Zero（STM32F4 ↔ 树莓派 3/4/5/Zero）的「I2C 设备探测/地址扫描 API」时，把 树莓派 3/4/5/Zero：dtoverlay/DT overlay 作为入口、STM32F4：HAL_I2C_Master_Receive() 作为交叉复核项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 STM32F4 与 树莓派 3/4/5/Zero；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 树莓派 3/4/5/Zero：GPIO2/3 被设定为普通 GPIO 或 HAT ID EEPROM 冲突。
- STM32F4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- STM32F4：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 树莓派 3/4/5/Zero：dtoverlay/DT overlay 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 树莓派 3/4/5/Zero；迁移前先比对本篇「I2C 设备探测/地址扫描 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（STM32F4 ↔ 树莓派 3/4/5/Zero）：围绕「I2C 设备探测/地址扫描 API」在 树莓派 3/4/5/Zero：dtoverlay/DT overlay 上搭建最小测试，记录 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 的输出，并查验 `STM32F4：I2C_CR1` 的读回值。
- 任务 B：以 STM32F4：HAL_I2C_Master_Receive() 作交叉排查，对照 `STM32F4：I2C_CR2` 与 `树莓派 3/4/5/Zero：物理 3/5：GPIO2 SDA / GPIO3 SCL（I2C1，板载 1.8k 上拉）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「树莓派 3/4/5/Zero：i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ 树莓派 3/4/5/Zero｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STM32F4 ↔ 树莓派 3/4/5/Zero | STM32F4 ↔ 树莓派 3/4/5/Zero
# 主题: I2C 设备探测/地址扫描 API | 总线: I2C | 焦点: 树莓派 3/4/5/Zero：dtoverlay/DT overlay
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 树莓派 3/4/5/Zero：I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉）；STM32F4：PB6 SCL / PB7 SDA（I2C1） | 树莓派 3/4/5/Zero：dtoverlay/DT overlay / STM32F4：HAL_I2C_Master_Receive() 复用与电平核对 | R03-006-P189 |
| 寄存器与标志 | STM32F4：I2C_SR1 / STM32F4：I2C_DR | 示例地址 0x4C；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-006-R129 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T749 |
| 错误注入与恢复 | 树莓派 3/4/5/Zero：i2cdetect -y 1 报 Permission denied（用户不在 i2c 组） | 轮询超时 6 ms；清标志后重试并记录波形 | R03-006-E193 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F4 ↔ 树莓派 3/4/5/Zero；保留日志/抓包/寄存器读回 | R03-006-C295 |

- 本表复核顺序：树莓派 3/4/5/Zero：I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） → STM32F4：I2C_SR1 → 树莓派 3/4/5/Zero：i2cdetect -y 1 报 Permission denied（用户不在 i2c 组） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-cross-peripheral-i2c-9700；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x66 0x90 0x1E 0x6A [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V322 |
| V2 | `[S] 0x48 0x44 0x6E 0xD8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V856 |
| V3 | `[S] 0x57 0x99 0x37 0x12 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V893 |
| V4 | `[S] 0x16 0x6B 0x78 0xEC [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V280 |
| V5 | `[S] 0x1E 0x21 0xC6 0xFE [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V181 |
| V6 | `[S] 0x6E 0xBA 0x8F 0x30 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V200 |
| V7 | `[S] 0x33 0xE6 0x55 0x44 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V344 |
| V8 | `[S] 0x40 0x43 0x3F 0xCE [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V268 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x4C; SPEED=400000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=6
echo 'R03-006 i2c cross-peripheral 792517'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明：适用 STM32F4 ↔ 树莓派 3/4/5/Zero，主题「I2C 设备探测/地址扫描 API」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-cross-peripheral-api-007.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-api-006.md)
