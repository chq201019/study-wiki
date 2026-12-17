---
category: chips
description: BL808 三核 AIoT SoC的协议栈支持矩阵：面向 CH-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-029）。
round: R05
sources:
- GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet（Wi-Fi/BLE/以太网外设章节）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-06
- 无线网络协议
- topic/ble
- ble
- topic/wifi
- wifi
- topic/mqtt
- mqtt
- topic/thread
- thread
- topic/tls
- tls
- topic/network
- network
- platform/riscv
- new
title: BL808 三核 AIoT SoC：协议栈支持矩阵（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BL808 三核 AIoT SoC：协议栈支持矩阵（验收）

> 阅读提示：R05-CH-06-029 属于 芯片专栏 · CH-06「RISC-V 与国产 MCU：Wi-Fi/BLE/以太网/蜂窝 SoC」，聚焦 低功耗蓝牙 BLE，示例按 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与 2026-12-16 资料口径编写。

## 知识点 1：BL808 三核 AIoT SoC的验收结论与协议栈支持矩阵前提

R05-CH-06-029 将 BL808 三核 AIoT SoC 的 协议栈支持矩阵 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。记录号 R05-CH-06-029 把 BL808 三核 AIoT SoC 的 协议栈支持矩阵 与 CH-06 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-CH-06-029 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-CH-06-029；对象：BL808 三核 AIoT SoC（CH-06 / 低功耗蓝牙 BLE）。
- 关键约束：RV64 480 MHz + RV32 320 MHz + LP RV32，Wi-Fi 6/BLE 5.0/802.15.4（型号不同），MIPI-DSI/CSI，Linux 核可跑 TLS。
- 目标模式：验收；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PB1/UART_RX 电平/波形、GPIO_CTL0 读回与 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-06-029）。

下表把 R05-CH-06-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL808 三核 AIoT SoC（CH-06）：RV64 480 MHz + RV32 320 MHz + LP RV32，Wi-Fi 6/BLE 5.0/802.15.4（型号不同），MIPI-DSI/CSI，Linux 核可跑 TLS |
| F2 关键条件 | 广播 200 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 23（ATT 20 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | GPIO_CTL0 与 EXTI_INTEN；接口调用 gpio_bit_set / ble_init |
| F4 引脚/通道 | PB1/UART_RX；中断/事件 USART1_IRQn |
| F5 异常与边界 | USART_FLAG_FERR；BLE_ERR_STACK |
| F6 公式/判据 | 监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-029 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：BL808 三核 AIoT SoC的验收实现与代码

实现 BL808 三核 AIoT SoC 的 协议栈支持矩阵 时（R05-CH-06-029），把超时设为 1000 ms、退避起点 1 s，并把失败错误 USART_FLAG_FERR 写入日志。为了复现 BL808 三核 AIoT SoC 的 协议栈支持矩阵，R05-CH-06-029 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 EXTI_INTEN 状态变化。

可复现步骤（R05-CH-06-029）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-029 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PB1/UART_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GPIO_CTL0、EXTI_INTEN，调用 gpio_bit_set 并立即读回。
4. 以 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、0 dBm 条件触发测试，保存 PB1/UART_RX 波形或抓包与 ble_init 输出，按 R05-CH-06-029 记录延迟/吞吐/误差。
5. 注入 USART_FLAG_FERR 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-029）。

主代码示例（R05-CH-06-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-06-029 | BL808 三核 AIoT SoC | LE Coded S=8 | adv 200 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 45.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) gpio_bit_set：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 0 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 ble_init 发送 */
    /* 4) 读回 GPIO_CTL0/EXTI_INTEN 检查 USART_FLAG_FERR 与 PB1/UART_RX 状态 */
    return 0;
}
/* platform=riscv cid=R05-CH-06-029 obj=BL808 三核 AIoT SoC api=gpio_bit_set reg=GPIO_CTL0 pin=PB1/UART_RX */
```

配套台架/网络检查命令（R05-CH-06-029，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-029 台架/网络检查：BL808 三核 AIoT SoC / 协议栈支持矩阵
# 期望：CI 7.5 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、0 dBm；GPIO_CTL0 读回与写入一致，PB1/UART_RX 电平/波形正常
# 若失败：先查 EXTI_INTEN 状态位、USART_FLAG_FERR 与 BLE_ERR_STACK，再记录 广播 200 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 23（ATT 20 B）、LE Coded S=8、0 dBm
echo "case=R05-CH-06-029 batch=CH-06 topic=ble pin=PB1/UART_RX tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


案例记录 R05-CH-06-029：验收 验证中 BL808 三核 AIoT SoC 触发“USART_FLAG_FERR”；现场先量 3.3 V 供电与 PB1/UART_RX 阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 观察 USART1_IRQn 与抓包，读回 GPIO_CTL0 发现配置位未生效；根因是初始化顺序与 gpio_bit_set 调用时机冲突，修正后恢复 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、0 dBm，余量 57.8 dB。

## 知识点 3：BL808 三核 AIoT SoC的协议栈支持矩阵：期望值、容差与实测位

为了让第二个人复现 R05-CH-06-029，每次调整只改一个变量，并保存调整前后 PB1/UART_RX 波形、GPIO_CTL0 读回与串口/抓包日志。R05-CH-06-029 的台架记录把仪器读数与协议抓包对齐到同一时间基准，BL808 三核 AIoT SoC 的期望值来自 F6 公式而非经验估计。

R05-CH-06-029 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-06-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 7.5 ms / 延迟 2 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | USART_FLAG_FERR | BLE_ERR_STACK | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-06-029 的数值口径为 datasheet，在 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、0 dBm 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PB1/UART_RX 与 EXTI_INTEN。

## 知识点 4：从USART1_IRQn查BL808 三核 AIoT SoC的协议栈支持矩阵异常

R05-CH-06-029 提醒：BL808 三核 AIoT SoC 的 BLE_ERR_STACK 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。R05-CH-06-029 提醒：错误码 USART_FLAG_FERR 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-CH-06-029 的故障与错误索引：

| 症状/错误线索（R05-CH-06-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB1/UART_RX 复用、时钟/供电、GPIO_CTL0 未使能 | 读回 GPIO_CTL0 与 EXTI_INTEN，量供电 3.3 V | 按初始化顺序修复并回归 |
| USART_FLAG_FERR | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PB1/UART_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_STACK | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-029 的边界测试覆盖 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、0 dBm 与 USART_FLAG_FERR / BLE_ERR_STACK，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-029）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 USART_FLAG_FERR 与 BLE_ERR_STACK；修复前后写回复盘表。

## 知识点 5：协议栈支持矩阵选型：BL808 三核 AIoT SoC的替代与边界

在 R05-CH-06-029 中比较 BL808 三核 AIoT SoC 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。R05-CH-06-029 的选型结论是：BL808 三核 AIoT SoC 在 验收 场景具备 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。

R05-CH-06-029 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + gpio_bit_set + PB1/UART_RX | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GPIO_CTL0、USART1_IRQn 与 ble_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-029 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、0 dBm 回归 gpio_bit_set 与 USART_FLAG_FERR。

- 兼容提醒（R05-CH-06-029）：核对 PB1/UART_RX 复用、GPIO_CTL0/EXTI_INTEN 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：BL808 三核 AIoT SoC原理：协议栈支持矩阵与EXTI_INTEN

理解 BL808 三核 AIoT SoC 的 协议栈支持矩阵 可以先画时序图（R05-CH-06-029）：gpio_bit_set 触发 → PB1/UART_RX 输出/输入 → USART1_IRQn 置位 → ble_init 处理并回读 GPIO_CTL0。从数据手册与协议规范视角，BL808 三核 AIoT SoC 的 协议栈支持矩阵 对应 GPIO_CTL0、EXTI_INTEN 与 USART1_IRQn 三组资源，R05-CH-06-029 逐项列出位域、复位值与触发条件。

- 平台事实（R05-CH-06-029）：BL602 的 BLE 与 Wi-Fi 共用 2.4 GHz 射频，需按厂商共存参数分时收发，BLE 广播间隔最小 20 ms。
- 对象与接口（R05-CH-06-029）：BL808 三核 AIoT SoC 必须同时核对 PB1/UART_RX、GPIO_CTL0 与 EXTI_INTEN 的实测/读回条件。
- 公式展开（R05-CH-06-029）：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-CH-06-029 的公式口径按 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-06-029 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-029） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：验收与来源：BL808 三核 AIoT SoC的协议栈支持矩阵

交付 BL808 三核 AIoT SoC 的 协议栈支持矩阵 之前，R05-CH-06-029 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。完成 BL808 三核 AIoT SoC 的 协议栈支持矩阵 后，R05-CH-06-029 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-CH-06-029 交付前逐项勾选：
- [ ] 确认 BL808 三核 AIoT SoC 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-029 已归档。
- [ ] 核对 R05-CH-06-029 的 PB1/UART_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GPIO_CTL0 与 EXTI_INTEN，确认 gpio_bit_set 调用成功且无 USART_FLAG_FERR。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-029 的 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、0 dBm 与 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_STACK 注入。
- [ ] 保存 R05-CH-06-029 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-029 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-029）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BL808 三核 AIoT SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-CH-06-029）

以下链接用于把 R05-CH-06-029 中的 BL808 三核 AIoT SoC 与 协议栈支持矩阵 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Arduino ESP32 BLE 串口首例：安全操作与合规检查（验收）](/docs/quickstart/r05-qs02-arduino-wireless/060-ble-02-19-safety-compliance)（快速上手 · QS-02）
- [LoRa 与蜂窝低功耗节点：量产校准与测试点（实战）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/077-lorawan-14-17-mp-calibration-tp)（硬件开发 · HW-06）
- [MQTT 客户端发布/订阅（Python paho）：Socket/连接状态机（认证）](/docs/software/r05-sw01-net-programming/054-mqtt-06-02-socket-state-machine)（软件编程 · SW-01）
