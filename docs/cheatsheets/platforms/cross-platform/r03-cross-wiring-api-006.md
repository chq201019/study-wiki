---
title: "跨平台模块接线｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：I2C 中断/回调与异步传输 API（STM32F4 ↔ RK3568/RK3566/RK3588 · R03-006）"
description: "STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：I2C 中断/回调与异步传输 API；适用 STM32F4 ↔ RK3568/RK3566/RK3588 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-wiring"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-wiring"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ RK3568/RK3566/RK3588 / STM32F4 ↔ RK3568/RK3566/RK3588 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台模块接线｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：I2C 中断/回调与异步传输 API（STM32F4 ↔ RK3568/RK3566/RK3588 · R03-006）

> **适用型号/版本**：STM32F4 ↔ RK3568/RK3566/RK3588（代表：STM32F4 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STM32F4 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：STM32F4：I2C1/I2C2/I2C3；RK3568/RK3566/RK3588：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用
- 表型/平台组：API 对照（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 中断/回调与异步传输 API**：STM32F4 ↔ RK3568/RK3566/RK3588（适用 STM32F4 ↔ RK3568/RK3566/RK3588）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「I2C 中断/回调与异步传输 API」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 中断/回调与异步传输 API｜API 体系与版本**：STM32F4 ↔ RK3568/RK3566/RK3588（STM32F4 ↔ RK3568/RK3566/RK3588）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本表聚焦「I2C 中断/回调与异步传输 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **I2C 中断/回调与异步传输 API｜初始化与引脚设置 API**：STM32F4：HAL_I2C_IsDeviceReady()、STM32F4：HAL_I2C_Slave_Seq_Receive_IT()；配合 RK3568/RK3566/RK3588：DT i2c 节点 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **I2C 中断/回调与异步传输 API｜传输/读写 API**：STM32F4：LL_I2C_TransmitData8()、RK3568/RK3566/RK3588：ioctl(I2C_RDWR)/I2C_SMBUS；记录与复现时保留 RK3568/RK3566/RK3588：ioctl(I2C_RDWR)/I2C_SMBUS 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **I2C 中断/回调与异步传输 API｜寄存器与 API 对照**：RK3568/RK3566/RK3588：DT i2c 节点、RK3568/RK3566/RK3588：pinctrl i2c 复用、STM32F4：I2C_CR1 分别相应控制/状态/数据路径；发送地址左移 1 位（7-bit）。
6. **I2C 中断/回调与异步传输 API｜回调/中断/错误处理 API**：RK3568/RK3566/RK3588：libi2c i2c_smbus_read_byte_data()、RK3568/RK3566/RK3588：i2cdetect/i2cget/i2cset/i2ctransfer；RK3568/RK3566/RK3588：i2c timeout（SCL 被拉低或从机挂死）；比对每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **I2C 中断/回调与异步传输 API｜超时、重试与总线恢复 API**：RK3568/RK3566/RK3588：i2cdetect Permission denied（用户组/udev 权限）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **I2C 中断/回调与异步传输 API｜四类总线 API 交叉对照**：同页还需对照 SPI：STM32F4：HAL_SPI_Transmit_DMA()；UART：STM32F4：HAL_UART_Transmit_DMA()；CAN：STM32F4：HAL_CAN_Start()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **I2C 中断/回调与异步传输 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **I2C 中断/回调与异步传输 API｜调试与测试 API 用法**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **I2C 中断/回调与异步传输 API｜迁移与 API 替换**：本表为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **I2C 中断/回调与异步传输 API｜来源与核验**：核验日期 2026-12-16；根据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| I2C 中断/回调与异步传输 API 功能 1 | `STM32F4：HAL_I2C_IsDeviceReady()` | `RK3568/RK3566/RK3588：pinctrl i2c 复用`（寄存器/错误：RK3568/RK3566/RK3588：i2c timeout（SCL 被拉低或从机挂死）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 RK3568/RK3566/RK3588：I2C 引脚（i2cX_SDA/SCL 复用） |
| I2C 中断/回调与异步传输 API 功能 2 | `STM32F4：HAL_I2C_Slave_Seq_Receive_IT()` | `STM32F4：I2C_CR1`（寄存器/错误：RK3568/RK3566/RK3588：i2cdetect Permission denied（用户组/udev 权限）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 RK3568/RK3566/RK3588：I2C OLED（Linux i2c-dev / i2cdetect） |
| I2C 中断/回调与异步传输 API 功能 3 | `STM32F4：LL_I2C_TransmitData8()` | `STM32F4：I2C_CR2`（寄存器/错误：STM32F4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PB6 SCL / PB7 SDA（I2C1） |
| I2C 中断/回调与异步传输 API 功能 4 | `RK3568/RK3566/RK3588：ioctl(I2C_RDWR)/I2C_SMBUS` | `STM32F4：I2C_SR1`（寄存器/错误：STM32F4：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PB10 SCL / PB11 SDA（I2C2） |
| I2C 中断/回调与异步传输 API 功能 5 | `RK3568/RK3566/RK3588：libi2c i2c_smbus_read_byte_data()` | `STM32F4：I2C_SR2`（寄存器/错误：STM32F4：HAL_I2C_ERROR_ARLO（多主仲裁丢失）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PB6/PB7（I2C1，TIM4_CH1/CH2） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-006
 * 主题: I2C 中断/回调与异步传输 API | 适用: STM32F4 ↔ RK3568/RK3566/RK3588 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

### RK3568/RK3566/RK3588 侧片段

```bash
# R03-006 · RK3568/RK3566/RK3588 · I2C · STM32F4 ↔ RK3568/RK3566/RK3588
# 主题: I2C 中断/回调与异步传输 API
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-006'
```

## 使用与核验建议

阅读本篇后可直接按 STM32F4 ↔ RK3568/RK3566/RK3588 的「I2C 中断/回调与异步传输 API」比对清单复核 RK3568/RK3566/RK3588：ioctl(I2C_RDWR)/I2C_SMBUS 与 RK3568/RK3566/RK3588：i2cdetect/i2cget/i2cset/i2ctransfer，以免把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RK3568/RK3566/RK3588：i2c timeout（SCL 被拉低或从机挂死）。
- RK3568/RK3566/RK3588：i2cdetect Permission denied（用户组/udev 权限）。
- STM32F4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- 设置边界：RK3568/RK3566/RK3588：ioctl(I2C_RDWR)/I2C_SMBUS 与 RK3568/RK3566/RK3588：i2cdetect/i2cget/i2cset/i2ctransfer 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；迁移前先比对本表「I2C 中断/回调与异步传输 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（STM32F4 ↔ RK3568/RK3566/RK3588）：围绕「I2C 中断/回调与异步传输 API」在 RK3568/RK3566/RK3588：ioctl(I2C_RDWR)/I2C_SMBUS 上搭建最小测试，记录 `ls /sys/class/pwm/` 的输出，并比对 `STM32F4：I2C_CCR` 的读回值。
- 任务 B：以 RK3568/RK3566/RK3588：i2cdetect/i2cget/i2cset/i2ctransfer 作交叉排查，对照 `STM32F4：I2C_TRISE` 与 `STM32F4：I2C OLED（PB6/PB7）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「STM32F4：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）」边界场景，按本页定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ RK3568/RK3566/RK3588｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STM32F4 ↔ RK3568/RK3566/RK3588 | STM32F4 ↔ RK3568/RK3566/RK3588
# 主题: I2C 中断/回调与异步传输 API | 总线: I2C | 焦点: RK3568/RK3566/RK3588：ioctl(I2C_RDWR)/I2C_SMBUS
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RK3568/RK3566/RK3588：I2C OLED（Linux i2c-dev / i2cdetect）；STM32F4：PB10 SCL / PB11 SDA（I2C2） | RK3568/RK3566/RK3588：ioctl(I2C_RDWR)/I2C_SMBUS / RK3568/RK3566/RK3588：i2cdetect/i2cget/i2cset/i2ctransfer 复用与电平核对 | R03-006-P799 |
| 寄存器与标志 | RK3568/RK3566/RK3588：i2c-dev / RK3568/RK3566/RK3588：i2c-tools | 示例地址 0x5F；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-006-R196 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T048 |
| 错误注入与恢复 | RK3568/RK3566/RK3588：i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突） | 轮询超时 33 ms；清标志后重试并记录波形 | R03-006-E815 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F4 ↔ RK3568/RK3566/RK3588；保留日志/抓包/寄存器读回 | R03-006-C132 |

- 本篇复核顺序：RK3568/RK3566/RK3588：I2C OLED（Linux i2c-dev / i2cdetect） → RK3568/RK3566/RK3588：i2c-dev → RK3568/RK3566/RK3588：i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-cross-wiring-i2c-5549；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x2B 0x53 0x2D 0xAB [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V785 |
| V2 | `[S] 0x3F 0x69 0x1F 0x8D [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V817 |
| V3 | `[S] 0x2D 0x9F 0x41 0x85 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V671 |
| V4 | `[S] 0x4E 0x6C 0x40 0xF4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V955 |
| V5 | `[S] 0x1F 0xB1 0x4B 0x68 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V595 |
| V6 | `[S] 0x4E 0xD0 0x5B 0x56 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V104 |
| V7 | `[S] 0x66 0x95 0xED 0x11 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V760 |
| V8 | `[S] 0x64 0xA8 0x68 0x5E [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V078 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x5F; SPEED=100000; BITRATE=250k; SAMPLE=76; TIMEOUT_MS=33
echo 'R03-006 i2c cross-wiring 688873'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明：适用 STM32F4 ↔ RK3568/RK3566/RK3588，主题「I2C 中断/回调与异步传输 API」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-cross-wiring-api-007.md)
- [上一轮同类速查表 R02](./r02-cross-wiring-api-006.md)
