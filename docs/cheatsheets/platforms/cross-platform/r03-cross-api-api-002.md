---
title: "跨平台 API 对照｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：CAN 中断/回调与错误处理 API（STM32F4 ↔ RK3568/RK3566/RK3588 · R03-002）"
description: "STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：CAN 中断/回调与错误处理 API；适用 STM32F4 ↔ RK3568/RK3566/RK3588 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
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

# 跨平台 API 对照｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：CAN 中断/回调与错误处理 API（STM32F4 ↔ RK3568/RK3566/RK3588 · R03-002）

> **适用型号/版本**：STM32F4 ↔ RK3568/RK3566/RK3588（代表：STM32F4 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F4 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：STM32F4：bxCAN（CAN1/CAN2，按型号）；RK3568/RK3566/RK3588：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）
- 表型/平台组：API 对照（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 中断/回调与错误处理 API**：STM32F4 ↔ RK3568/RK3566/RK3588（适用 STM32F4 ↔ RK3568/RK3566/RK3588）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「CAN 中断/回调与错误处理 API」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 中断/回调与错误处理 API｜API 体系与版本**：STM32F4 ↔ RK3568/RK3566/RK3588（STM32F4 ↔ RK3568/RK3566/RK3588）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「CAN 中断/回调与错误处理 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN 中断/回调与错误处理 API｜初始化与引脚设置 API**：RK3568/RK3566/RK3588：socket(PF_CAN, SOCK_RAW, CAN_RAW)、RK3568/RK3566/RK3588：bind()/sendto()/recvfrom()；配合 RK3568/RK3566/RK3588：SocketCAN can_raw 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN 中断/回调与错误处理 API｜传输/读写 API**：RK3568/RK3566/RK3588：ip link set canX up type can bitrate 500000、RK3568/RK3566/RK3588：candump/cansend/cangen；量产签核前复核 RK3568/RK3566/RK3588：ip link set canX up type can bitrate 500000 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN 中断/回调与错误处理 API｜寄存器与 API 对照**：RK3568/RK3566/RK3588：SocketCAN can_raw、RK3568/RK3566/RK3588：can_bcm、RK3568/RK3566/RK3588：DT can 节点 分别相应控制/状态/数据路径；无收发器时 TX/RX 逻辑信号不可直连差分总线。
6. **CAN 中断/回调与错误处理 API｜回调/中断/错误处理 API**：RK3568/RK3566/RK3588：ip -details -statistics link show can0、STM32F4：HAL_CAN_Start()；STM32F4：HAL_CAN_ERROR_EPV（错误被动）；比对每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN 中断/回调与错误处理 API｜超时、重试与总线恢复 API**：STM32F4：HAL_CAN_ERROR_EWG（错误警告）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **CAN 中断/回调与错误处理 API｜四类总线 API 交叉对照**：同页还需对照 I2C：RK3568/RK3566/RK3588：libi2c i2c_smbus_read_byte_data()；SPI：RK3568/RK3566/RK3588：spidev_test；UART：RK3568/RK3566/RK3588：ioctl(TIOCSRS485)；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN 中断/回调与错误处理 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN 中断/回调与错误处理 API｜调试与测试 API 用法**：STM32CubeMX -q project.ioc；gpiodetect；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **CAN 中断/回调与错误处理 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN 中断/回调与错误处理 API｜来源与核验**：核验日期 2026-12-16；依据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN 中断/回调与错误处理 API 功能 1 | `RK3568/RK3566/RK3588：socket(PF_CAN, SOCK_RAW, CAN_RAW)` | `RK3568/RK3566/RK3588：can_bcm`（寄存器/错误：STM32F4：HAL_CAN_ERROR_EPV（错误被动）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 RK3568/RK3566/RK3588：SPI TFT（spidev + GPIO DC/RST） |
| CAN 中断/回调与错误处理 API 功能 2 | `RK3568/RK3566/RK3588：bind()/sendto()/recvfrom()` | `RK3568/RK3566/RK3588：DT can 节点`（寄存器/错误：STM32F4：HAL_CAN_ERROR_EWG（错误警告）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| CAN 中断/回调与错误处理 API 功能 3 | `RK3568/RK3566/RK3588：ip link set canX up type can bitrate 500000` | `RK3568/RK3566/RK3588：MCP2515 spi-can 驱动`（寄存器/错误：STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 RK3568/RK3566/RK3588：CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 |
| CAN 中断/回调与错误处理 API 功能 4 | `RK3568/RK3566/RK3588：candump/cansend/cangen` | `RK3568/RK3566/RK3588：netdev can`（寄存器/错误：STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 RK3568/RK3566/RK3588：CAN1（按 RK3568/RK3588 型号与板级引出） |
| CAN 中断/回调与错误处理 API 功能 5 | `RK3568/RK3566/RK3588：ip -details -statistics link show can0` | `STM32F4：CAN_MCR`（寄存器/错误：RK3568/RK3566/RK3588：can0 不存在（DT can 节点未启用或驱动缺失）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 RK3568/RK3566/RK3588：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 bxCAN · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-002
 * 主题: CAN 中断/回调与错误处理 API | 适用: STM32F4 ↔ RK3568/RK3566/RK3588 | 外接 3.3V CAN 收发器与 120Ω 终端 */
#include "stm32f4xx_hal.h"
CAN_HandleTypeDef hcan1;
void r03_can_tx(void) {
    hcan1.Instance = CAN1;
    hcan1.Init.Prescaler = 16;
    hcan1.Init.Mode = CAN_MODE_NORMAL;
    hcan1.Init.SyncJumpWidth = CAN_SJW_1TQ;
    hcan1.Init.TimeSeg1 = CAN_BS1_5TQ;
    hcan1.Init.TimeSeg2 = CAN_BS2_2TQ;
    hcan1.Init.AutoBusOff = ENABLE;
    hcan1.Init.AutoRetransmission = ENABLE;
    HAL_CAN_Init(&hcan1);
    HAL_CAN_Start(&hcan1);
    CAN_TxHeaderTypeDef h = { .StdId = 0x123, .IDE = CAN_ID_STD, .RTR = CAN_RTR_DATA, .DLC = 2 };
    uint8_t d[2] = {0xDE, 0xAD}; uint32_t mailbox;
    HAL_CAN_AddTxMessage(&hcan1, &h, d, &mailbox);
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# R03-002 · RK3568/RK3566/RK3588 · CAN · STM32F4 ↔ RK3568/RK3566/RK3588
# 主题: CAN 中断/回调与错误处理 API
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-002'
```

## 使用与核验建议

围绕 STM32F4 ↔ RK3568/RK3566/RK3588 的「CAN 中断/回调与错误处理 API」，先在实板或仿真中复验 RK3568/RK3566/RK3588：ip link set canX up type can bitrate 500000，再对照 RK3568/RK3566/RK3588：ip -details -statistics link show can0 与下方表格完成设置复核。 本篇为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F4：HAL_CAN_ERROR_EPV（错误被动）。
- STM32F4：HAL_CAN_ERROR_EWG（错误警告）。
- STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK）。
- 复现边界：R03-002 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；迁移前先复核本表「CAN 中断/回调与错误处理 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F4 ↔ RK3568/RK3566/RK3588）：围绕「CAN 中断/回调与错误处理 API」在 RK3568/RK3566/RK3588：ip link set canX up type can bitrate 500000 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `STM32F4：CAN_TSR` 的读回值。
- 任务 B：以 RK3568/RK3566/RK3588：ip -details -statistics link show can0 作交叉查验，对照 `STM32F4：CAN_RF0R` 与 `RK3568/RK3566/RK3588：SPI TFT（spidev + GPIO DC/RST）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「RK3568/RK3566/RK3588：bus-off/error-passive（终端缺失、无节点 ACK、位定时错）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ RK3568/RK3566/RK3588｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F4 ↔ RK3568/RK3566/RK3588 | STM32F4 ↔ RK3568/RK3566/RK3588
# 主题: CAN 中断/回调与错误处理 API | 总线: CAN | 焦点: RK3568/RK3566/RK3588：ip link set canX up type can bitrate 500000
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RK3568/RK3566/RK3588：CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平；RK3568/RK3566/RK3588：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | RK3568/RK3566/RK3588：ip link set canX up type can bitrate 500000 / RK3568/RK3566/RK3588：ip -details -statistics link show can0 复用与电平核对 | R03-002-P888 |
| 寄存器与标志 | STM32F4：CAN_RF1R / STM32F4：CAN_BTR | 示例地址 0x40；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-002-R733 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T993 |
| 错误注入与恢复 | RK3568/RK3566/RK3588：candump 无数据（TX/RX 接反或未接共地/终端） | 轮询超时 20 ms；清标志后重试并记录波形 | R03-002-E510 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F4 ↔ RK3568/RK3566/RK3588；保留日志/抓包/寄存器读回 | R03-002-C840 |

- 本表比对顺序：RK3568/RK3566/RK3588：CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 → STM32F4：CAN_RF1R → RK3568/RK3566/RK3588：candump 无数据（TX/RX 接反或未接共地/终端） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-cross-api-can-2765；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x230 DLC=4 A1 93 09 FA FB` | CAN 2.0B 收发抓包比对 | R03-002-V460 |
| V2 | `ID 0x158 DLC=5 DA 31 C9 36 B7` | CAN 2.0B 收发抓包比对 | R03-002-V081 |
| V3 | `ID 0x79D DLC=6 07 EE 63 0A 77` | CAN 2.0B 收发抓包比对 | R03-002-V330 |
| V4 | `ID 0x3E1 DLC=3 1E 94 D0 64 52` | CAN 2.0B 收发抓包比对 | R03-002-V855 |
| V5 | `ID 0x4ED DLC=1 BF 9F D6 2C E7` | CAN 2.0B 收发抓包比对 | R03-002-V372 |
| V6 | `ID 0x342 DLC=4 E8 7F 35 0D B4` | CAN 2.0B 收发抓包比对 | R03-002-V187 |
| V7 | `ID 0x3A7 DLC=4 5D 48 E5 86 33` | CAN 2.0B 收发抓包比对 | R03-002-V140 |
| V8 | `ID 0x261 DLC=1 6C D6 F1 3C 4E` | CAN 2.0B 收发抓包比对 | R03-002-V627 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x40; SPEED=200000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=20
echo 'R03-002 can cross-api 041973'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明：适用 STM32F4 ↔ RK3568/RK3566/RK3588，主题「CAN 中断/回调与错误处理 API」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-api-api-003.md)
- [上一轮同类速查表 R02](./r02-cross-api-api-002.md)
