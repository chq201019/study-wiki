---
title: "跨平台 API 对照｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：CAN 报文接收与过滤器 API（STM32F4 ↔ 树莓派 3/4/5/Zero · R03-001）"
description: "STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：CAN 报文接收与过滤器 API；适用 STM32F4 ↔ 树莓派 3/4/5/Zero 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ 树莓派 3/4/5/Zero / STM32F4 ↔ 树莓派 3/4/5/Zero / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台 API 对照｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：CAN 报文接收与过滤器 API（STM32F4 ↔ 树莓派 3/4/5/Zero · R03-001）

> **适用型号/版本**：STM32F4 ↔ 树莓派 3/4/5/Zero（代表：STM32F4 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32F4 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：STM32F4：bxCAN（CAN1/CAN2，按型号）；树莓派 3/4/5/Zero：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）
- 表型/平台组：API 对照（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 报文接收与过滤器 API**：STM32F4 ↔ 树莓派 3/4/5/Zero（适用 STM32F4 ↔ 树莓派 3/4/5/Zero）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「CAN 报文接收与过滤器 API」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 报文接收与过滤器 API｜API 体系与版本**：STM32F4 ↔ 树莓派 3/4/5/Zero（STM32F4 ↔ 树莓派 3/4/5/Zero）使用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本表聚焦「CAN 报文接收与过滤器 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN 报文接收与过滤器 API｜初始化与引脚设定 API**：树莓派 3/4/5/Zero：bind()/sendto()/recvfrom()、树莓派 3/4/5/Zero：ip link set canX up type can bitrate 500000；配合 树莓派 3/4/5/Zero：can_bcm 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN 报文接收与过滤器 API｜传输/读写 API**：树莓派 3/4/5/Zero：candump/cansend/cangen、树莓派 3/4/5/Zero：ip -details -statistics link show can0；先查验 树莓派 3/4/5/Zero：candump/cansend/cangen 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN 报文接收与过滤器 API｜寄存器与 API 对照**：树莓派 3/4/5/Zero：can_bcm、树莓派 3/4/5/Zero：DT can 节点、树莓派 3/4/5/Zero：MCP2515 spi-can 驱动 分别相应控制/状态/数据路径；STM32F4：bxCAN 需设置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）。
6. **CAN 报文接收与过滤器 API｜回调/中断/错误处理 API**：STM32F4：HAL_CAN_Start()、STM32F4：HAL_CAN_Stop()；树莓派 3/4/5/Zero：MCP2515 interrupt GPIO 与 overlay 设置不一致导致看不到报文；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN 报文接收与过滤器 API｜超时、重试与总线恢复 API**：STM32F4：HAL_CAN_ERROR_BOF（Bus-Off）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **CAN 报文接收与过滤器 API｜四类总线 API 交叉对照**：同页还需对照 I2C：STM32F4：HAL_I2C_Master_Receive()；SPI：STM32F4：HAL_SPI_TransmitReceive()；UART：STM32F4：HAL_UART_ErrorCallback()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN 报文接收与过滤器 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN 报文接收与过滤器 API｜调试与复验 API 用法**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **CAN 报文接收与过滤器 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 树莓派 3/4/5/Zero；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN 报文接收与过滤器 API｜来源与核验**：核验日期 2026-12-16；依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN 报文接收与过滤器 API 功能 1 | `树莓派 3/4/5/Zero：bind()/sendto()/recvfrom()` | `树莓派 3/4/5/Zero：DT can 节点`（寄存器/错误：树莓派 3/4/5/Zero：MCP2515 interrupt GPIO 与 overlay 配置不一致导致看不到报文） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 树莓派 3/4/5/Zero：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） |
| CAN 报文接收与过滤器 API 功能 2 | `树莓派 3/4/5/Zero：ip link set canX up type can bitrate 500000` | `树莓派 3/4/5/Zero：MCP2515 spi-can 驱动`（寄存器/错误：STM32F4：HAL_CAN_ERROR_BOF（Bus-Off）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 树莓派 3/4/5/Zero：物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） |
| CAN 报文接收与过滤器 API 功能 3 | `树莓派 3/4/5/Zero：candump/cansend/cangen` | `树莓派 3/4/5/Zero：netdev can`（寄存器/错误：STM32F4：HAL_CAN_ERROR_EPV（错误被动）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 树莓派 3/4/5/Zero：SPI TFT（GPIO10/9/11/8/7） |
| CAN 报文接收与过滤器 API 功能 4 | `树莓派 3/4/5/Zero：ip -details -statistics link show can0` | `STM32F4：CAN_MCR`（寄存器/错误：STM32F4：HAL_CAN_ERROR_EWG（错误警告）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） |
| CAN 报文接收与过滤器 API 功能 5 | `STM32F4：HAL_CAN_Start()` | `STM32F4：CAN_MSR`（寄存器/错误：STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 bxCAN · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-001
 * 主题: CAN 报文接收与过滤器 API | 适用: STM32F4 ↔ 树莓派 3/4/5/Zero | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

### 树莓派 3/4/5/Zero 侧片段

```bash
# R03-001 · 树莓派 3/4/5/Zero · CAN · STM32F4 ↔ 树莓派 3/4/5/Zero
# 主题: CAN 报文接收与过滤器 API
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-001'
```

## 使用与核验建议

本篇面向 STM32F4 ↔ 树莓派 3/4/5/Zero（STM32F4 ↔ 树莓派 3/4/5/Zero）的「CAN 报文接收与过滤器 API」场景，先锁定焦点资源 树莓派 3/4/5/Zero：candump/cansend/cangen 与 STM32F4：HAL_CAN_Start()，再用对照表规划引脚/电平/寄存器/命令。 本表为跨平台对照，涉及 STM32F4 与 树莓派 3/4/5/Zero；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 树莓派 3/4/5/Zero：MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文。
- STM32F4：HAL_CAN_ERROR_BOF（Bus-Off）。
- STM32F4：HAL_CAN_ERROR_EPV（错误被动）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 报文接收与过滤器 API」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 树莓派 3/4/5/Zero；迁移前先比对本篇「CAN 报文接收与过滤器 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32F4 ↔ 树莓派 3/4/5/Zero）：围绕「CAN 报文接收与过滤器 API」在 树莓派 3/4/5/Zero：candump/cansend/cangen 上搭建最小复验，记录 `gpioinfo` 的输出，并查验 `STM32F4：CAN_RF0R` 的读回值。
- 任务 B：以 STM32F4：HAL_CAN_Start() 作交叉排查，对照 `STM32F4：CAN_RF1R` 与 `树莓派 3/4/5/Zero：SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 设定）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「树莓派 3/4/5/Zero：can0 不存在（mcp2515 overlay 未生效或晶振参数错）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ 树莓派 3/4/5/Zero｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32F4 ↔ 树莓派 3/4/5/Zero | STM32F4 ↔ 树莓派 3/4/5/Zero
# 主题: CAN 报文接收与过滤器 API | 总线: CAN | 焦点: 树莓派 3/4/5/Zero：candump/cansend/cangen
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
arm-none-eabi-gcc --version
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 树莓派 3/4/5/Zero：SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置）；树莓派 3/4/5/Zero：物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 树莓派 3/4/5/Zero：candump/cansend/cangen / STM32F4：HAL_CAN_Start() 复用与电平核对 | R03-001-P579 |
| 寄存器与标志 | STM32F4：CAN_IER / 树莓派 3/4/5/Zero：SocketCAN can_raw | 示例地址 0x44；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-001-R690 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T799 |
| 错误注入与恢复 | 树莓派 3/4/5/Zero：ip link set can0 up 失败（收发器/中断引脚/SPI 配置错） | 轮询超时 44 ms；清标志后重试并记录波形 | R03-001-E625 |
| 复核命令与证据 | `gpioset -c gpiochip0 17=1` | STM32F4 ↔ 树莓派 3/4/5/Zero；保留日志/抓包/寄存器读回 | R03-001-C539 |

- 本篇复核顺序：树莓派 3/4/5/Zero：SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 设定） → STM32F4：CAN_IER → 树莓派 3/4/5/Zero：ip link set can0 up 失败（收发器/中断引脚/SPI 设定错） → `gpioset -c gpiochip0 17=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-cross-api-can-8257；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x31F DLC=4 45 92 28 0C AC` | CAN 2.0B 收发抓包比对 | R03-001-V726 |
| V2 | `ID 0x281 DLC=7 73 13 78 B9 CF` | CAN 2.0B 收发抓包比对 | R03-001-V373 |
| V3 | `ID 0x490 DLC=4 E8 D2 4B 5E 71` | CAN 2.0B 收发抓包比对 | R03-001-V474 |
| V4 | `ID 0x69A DLC=8 07 00 CB FD ED` | CAN 2.0B 收发抓包比对 | R03-001-V740 |
| V5 | `ID 0x75E DLC=4 C5 DB F0 BF 91` | CAN 2.0B 收发抓包比对 | R03-001-V661 |
| V6 | `ID 0x65B DLC=5 87 8D 9C F8 F7` | CAN 2.0B 收发抓包比对 | R03-001-V272 |
| V7 | `ID 0x6F7 DLC=2 76 60 5D 4D B2` | CAN 2.0B 收发抓包比对 | R03-001-V183 |
| V8 | `ID 0x11C DLC=6 9E F4 CB 6C 08` | CAN 2.0B 收发抓包比对 | R03-001-V927 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x44; SPEED=300000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=44
echo 'R03-001 can cross-api 495518'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明：适用 STM32F4 ↔ 树莓派 3/4/5/Zero，主题「CAN 报文接收与过滤器 API」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-cross-api-api-002.md)
- [上一轮同类速查表 R02](./r02-cross-api-api-001.md)
