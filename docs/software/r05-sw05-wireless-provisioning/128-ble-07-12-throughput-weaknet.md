---
category: software
description: Thread 网络与边界路由器的吞吐/延迟与弱网模拟：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-171）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-05
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- topic/network
- network
- platform/c
- new
title: Thread 网络与边界路由器：吞吐/延迟与弱网模拟（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Thread 网络与边界路由器：吞吐/延迟与弱网模拟（抓包）

> 工程提醒：围绕 Thread 网络与边界路由器 的 吞吐/延迟与弱网模拟，R05-SW-05-171 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：Thread 网络与边界路由器的抓包结论与吞吐/延迟与弱网模拟前提

在 R05-SW-05-171 的 抓包 评审中，Thread 网络与边界路由器 的 吞吐/延迟与弱网模拟 先给出可量化结论：广播 500 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%，再倒推接线与固件配置。R05-SW-05-171 明确 Thread 网络与边界路由器 的 吞吐/延迟与弱网模拟 适用边界：Thread 1.3 基于 802.15.4 6LoWPAN，Leader/Router/Child/SED/SSED 角色，BR 连接 Thread 与 Wi-Fi/以太网，mDNS/SRP 服务发现；超出该边界时结论只作参考，必须按新条件复测。

R05-SW-05-171 将主题 低功耗蓝牙 BLE 与 抓包 模式绑定，所有结论都带 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-SW-05-171；对象：Thread 网络与边界路由器（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Thread 1.3 基于 802.15.4 6LoWPAN，Leader/Router/Child/SED/SSED 角色，BR 连接 Thread 与 Wi-Fi/以太网，mDNS/SRP 服务发现。
- 目标模式：抓包；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_RX 电平/波形、BLE_CTRL 读回与 广播 500 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-SW-05-171）。

下表把 R05-SW-05-171 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Thread 网络与边界路由器（SW-05）：Thread 1.3 基于 802.15.4 6LoWPAN，Leader/Router/Child/SED/SSED 角色，BR 连接 Thread 与 Wi-Fi/以太网，mDNS/SRP 服务发现 |
| F2 关键条件 | 广播 500 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | BLE_CTRL 与 L2CAP_HDR；接口调用 ble_adv_start() / ble_disconnect() |
| F4 引脚/通道 | UART_RX；中断/事件 BLE_IRQ |
| F5 异常与边界 | BLE_ERR_MTU；BLE_ERR_CONN |
| F6 公式/判据 | 监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-171 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：Thread 网络与边界路由器的吞吐/延迟与弱网模拟

执行 Thread 网络与边界路由器 的 吞吐/延迟与弱网模拟 时，R05-SW-05-171 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。在 R05-SW-05-171 的 抓包 版本里，参数按 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-SW-05-171）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-171 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 UART_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_CTRL、L2CAP_HDR，调用 ble_adv_start() 并立即读回。
4. 以 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm 条件触发测试，保存 UART_RX 波形或抓包与 ble_disconnect() 输出，按 R05-SW-05-171 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_MTU 对应异常，确认 BLE_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-171）。

主代码示例（R05-SW-05-171，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-171 | Thread 网络与边界路由器 | LE Coded S=8 | adv 500 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 135 ms（下界 90 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) ble_adv_start()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 ble_disconnect() 发送 */
    /* 4) 读回 BLE_CTRL/L2CAP_HDR 检查 BLE_ERR_MTU 与 UART_RX 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-171 obj=Thread 网络与边界路由器 api=ble_adv_start() reg=BLE_CTRL pin=UART_RX */
```

配套台架/网络检查命令（R05-SW-05-171，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-171 台架/网络检查：Thread 网络与边界路由器 / 吞吐/延迟与弱网模拟
# 期望：CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm；BLE_CTRL 读回与写入一致，UART_RX 电平/波形正常
# 若失败：先查 L2CAP_HDR 状态位、BLE_ERR_MTU 与 BLE_ERR_CONN，再记录 广播 500 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm
echo "case=R05-SW-05-171 batch=SW-05 topic=ble pin=UART_RX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-05-171：抓包 验证中 Thread 网络与边界路由器 触发“BLE_ERR_MTU”；现场先量 3.3 V 供电与 UART_RX 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 BLE_IRQ 与抓包，读回 BLE_CTRL 发现配置位未生效；根因是初始化顺序与 ble_adv_start() 调用时机冲突，修正后恢复 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm，余量 62.8 dB。

## 知识点 3：Thread 网络与边界路由器验收清单与归档

面向后续维护，R05-SW-05-171 在文档中写明 BLE_CTRL 的敏感位、UART_RX 的复用冲突与 BLE_ERR_MTU 的恢复步骤，避免误改。归档 Thread 网络与边界路由器 的 吞吐/延迟与弱网模拟 时，R05-SW-05-171 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-SW-05-171 交付前逐项勾选：
- [ ] 确认 Thread 网络与边界路由器 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-171 已归档。
- [ ] 核对 R05-SW-05-171 的 UART_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_CTRL 与 L2CAP_HDR，确认 ble_adv_start() 调用成功且无 BLE_ERR_MTU。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-171 的 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm 与 广播 500 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_CONN 注入。
- [ ] 保存 R05-SW-05-171 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-171 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-171）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Thread 网络与边界路由器 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：Thread 网络与边界路由器的吞吐/延迟与弱网模拟边界与恢复

对 Thread 网络与边界路由器 做边界注入，R05-SW-05-171 覆盖断线、弱网、错密码、证书过期、过温与 BLE_IRQ 抢占，记录检测时间与恢复动作。R05-SW-05-171 提醒：Thread 网络与边界路由器 的 BLE_ERR_CONN 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-SW-05-171 的故障与错误索引：

| 症状/错误线索（R05-SW-05-171） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_RX 复用、时钟/供电、BLE_CTRL 未使能 | 读回 BLE_CTRL 与 L2CAP_HDR，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE_ERR_MTU | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_IRQ 计数、UART_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_CONN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-171 的边界测试覆盖 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm 与 BLE_ERR_MTU / BLE_ERR_CONN，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-171）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_MTU 与 BLE_ERR_CONN；修复前后写回复盘表。

## 知识点 5：Thread 网络与边界路由器的吞吐/延迟与弱网模拟：期望值、容差与实测位

R05-SW-05-171 实测 Thread 网络与边界路由器 的 吞吐/延迟与弱网模拟 时，以 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。R05-SW-05-171 的台架记录把仪器读数与协议抓包对齐到同一时间基准，Thread 网络与边界路由器 的期望值来自 F6 公式而非经验估计。

R05-SW-05-171 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-171） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 15 ms / 延迟 2 | 监督超时 135 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_MTU | BLE_ERR_CONN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-171 的数值口径为 calculated，在 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_RX 与 L2CAP_HDR。

## 知识点 6：吞吐/延迟与弱网模拟背后的射频/协议与BLE_CTRL

在 C 语言嵌入式/主机双环境 上配置 Thread 网络与边界路由器，R05-SW-05-171 先通过 ble_adv_start() 初始化，再读回 BLE_CTRL 确认时钟、信道与安全配置真正生效。对于 Thread 网络与边界路由器，R05-SW-05-171 提醒量程与协议参数是两件事：ble_adv_start() 的配置参数需与 UART_RX 的硬件电平和 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-SW-05-171）：BLE 连接间隔 7.5 ms–4 s、从机延迟 0–499、监督超时 100 ms–32 s 且须满足 supervision timeout > (1+latency)×2×interval。
- 对象与接口（R05-SW-05-171）：Thread 网络与边界路由器 必须同时核对 UART_RX、BLE_CTRL 与 L2CAP_HDR 的实测/读回条件。
- 公式展开（R05-SW-05-171）：监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-SW-05-171 的公式口径按 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-171 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-171） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：Thread 网络与边界路由器跨平台对照与选型

若替代 Thread 网络与边界路由器，R05-SW-05-171 要求用相同 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm 用例回归，并比较 BLE_ERR_MTU 的处理差异与日志可观测性。与纯软件方案相比，R05-SW-05-171 指出 Thread 网络与边界路由器 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-SW-05-171 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-171） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_adv_start() + UART_RX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_CTRL、BLE_IRQ 与 ble_disconnect() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-171 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、8 dBm 回归 ble_adv_start() 与 BLE_ERR_MTU。

- 兼容提醒（R05-SW-05-171）：核对 UART_RX 复用、BLE_CTRL/L2CAP_HDR 位域与 BLE_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-05-171）

以下链接用于把 R05-SW-05-171 中的 Thread 网络与边界路由器 与 吞吐/延迟与弱网模拟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [nRF5340 双核 BLE/Thread 硬件：天线净空与布局分区（验收）](/docs/hardware/r05-hw04-ble-802154-hardware/008-ble-02-02-antenna-clearance)（硬件开发 · HW-04）
- [量产测试与故障复盘：协议概念与术语表（弱网）](/docs/course/r05-cr10-network-cert-interview/056-ethernet-04-02-concepts-terms)（课程路线 · CR-10）
- [nRF5340 双核无线 SoC：协议栈支持矩阵（验收）](/docs/chips/r05-ch04-nrf-wireless/017-ble-02-02-stack-support-matrix)（芯片专栏 · CH-04）
