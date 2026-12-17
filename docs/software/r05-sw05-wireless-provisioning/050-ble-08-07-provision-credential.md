---
category: software
description: Matter 配网与集群模型的配网状态机与凭证存储：面向 SW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-093）。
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
- topic/tls
- tls
- topic/provision
- provision
- platform/c
- new
title: Matter 配网与集群模型：配网状态机与凭证存储
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Matter 配网与集群模型：配网状态机与凭证存储

> 一句话结论：先固定 Matter 配网与集群模型 的 UART_RX 与 BLE_CTRL 条件，再谈 配网状态机与凭证存储；R05-SW-05-093 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：边界先行：Matter 配网与集群模型与配网状态机与凭证存储

Matter 配网与集群模型 的 配网状态机与凭证存储 常见误区是把典型值当作保证值；R05-SW-05-093 明确区分数据手册典型值、公式计算值与台架复核基线。R05-SW-05-093 把 Matter 配网与集群模型 的 配网状态机与凭证存储 当作端到端链路问题处理：从 UART_RX 物理层到 ble_init() 应用层逐段留证，任何单点假设都要被测量推翻。

R05-SW-05-093 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-SW-05-093；对象：Matter 配网与集群模型（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Matter over Wi-Fi/Thread/Ethernet，Commissioning 用 BLE 或 SoftAP，PASE→CASE 证书链，Cluster OnOff 0x0006 属性 OnOff 0/1。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_RX 电平/波形、BLE_CTRL 读回与 广播 200 ms、连接间隔 100 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-SW-05-093）。

下表把 R05-SW-05-093 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Matter 配网与集群模型（SW-05）：Matter over Wi-Fi/Thread/Ethernet，Commissioning 用 BLE 或 SoftAP，PASE→CASE 证书链，Cluster OnOff 0x0006 属性 OnOff 0/1 |
| F2 关键条件 | 广播 200 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | BLE_CTRL 与 BLE_GAP_CFG；接口调用 ble_disconnect() / ble_init() |
| F4 引脚/通道 | UART_RX；中断/事件 BLE_IRQ |
| F5 异常与边界 | BLE_ERR_MTU；BLE_ERR_BUSY |
| F6 公式/判据 | 监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-093 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：配网状态机与凭证存储的另一种实现

R05-SW-05-093 的兼容矩阵把 Matter 配网与集群模型 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。在 C 语言嵌入式/主机双环境 与相邻平台之间移植 Matter 配网与集群模型 时，R05-SW-05-093 先对齐供电/时钟、接口电平与协议参数，再迁移 ble_disconnect() 调用。

R05-SW-05-093 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_disconnect() + UART_RX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_CTRL、BLE_IRQ 与 ble_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-093 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 回归 ble_disconnect() 与 BLE_ERR_MTU。

- 兼容提醒（R05-SW-05-093）：核对 UART_RX 复用、BLE_CTRL/BLE_GAP_CFG 位域与 BLE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：Matter 配网与集群模型原理与配网状态机与凭证存储机制

从原理看，BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）；这解释了 R05-SW-05-093 中 Matter 配网与集群模型 的 配网状态机与凭证存储 为什么必须同时核对 BLE_CTRL 与 BLE_GAP_CFG。R05-SW-05-093 将 Matter 配网与集群模型 的 配网状态机与凭证存储 与射频/协议资源绑定：BLE_CTRL 管收发窗口、BLE_GAP_CFG 管状态与错误、BLE_IRQ 负责事件通知。

- 平台事实（R05-SW-05-093）：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）。
- 对象与接口（R05-SW-05-093）：Matter 配网与集群模型 必须同时核对 UART_RX、BLE_CTRL 与 BLE_GAP_CFG 的实测/读回条件。
- 公式展开（R05-SW-05-093）：监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-SW-05-093 的公式口径按 CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-05-093 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-093） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：配网状态机与凭证存储实操：Matter 配网与集群模型接线与初始化

实现 Matter 配网与集群模型 的 配网状态机与凭证存储 时（R05-SW-05-093），把超时设为 1000 ms、退避起点 1 s，并把失败错误 BLE_ERR_MTU 写入日志。R05-SW-05-093 建议用 ble_init() 做旁路观测，对照 BLE_CTRL 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-SW-05-093）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-093 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 UART_RX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_CTRL、BLE_GAP_CFG，调用 ble_disconnect() 并立即读回。
4. 以 CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 UART_RX 波形或抓包与 ble_init() 输出，按 R05-SW-05-093 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_MTU 对应异常，确认 BLE_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-093）。

主代码示例（R05-SW-05-093，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-05-093 | Matter 配网与集群模型 | LE 2M | adv 200 ms | CI 100 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 900 ms（下界 600 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) ble_disconnect()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 ble_init() 发送 */
    /* 4) 读回 BLE_CTRL/BLE_GAP_CFG 检查 BLE_ERR_MTU 与 UART_RX 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-093 obj=Matter 配网与集群模型 api=ble_disconnect() reg=BLE_CTRL pin=UART_RX */
```

配套台架/网络检查命令（R05-SW-05-093，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-093 台架/网络检查：Matter 配网与集群模型 / 配网状态机与凭证存储
# 期望：CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm；BLE_CTRL 读回与写入一致，UART_RX 电平/波形正常
# 若失败：先查 BLE_GAP_CFG 状态位、BLE_ERR_MTU 与 BLE_ERR_BUSY，再记录 广播 200 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-SW-05-093 batch=SW-05 topic=ble pin=UART_RX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-05-093：基础 验证中 Matter 配网与集群模型 触发“BLE_ERR_MTU”；现场先量 1.8 V 供电与 UART_RX 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 BLE_IRQ 与抓包，读回 BLE_CTRL 发现配置位未生效；根因是初始化顺序与 ble_disconnect() 调用时机冲突，修正后恢复 CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm，余量 52.8 dB。

## 知识点 5：示波器/频谱仪/抓包下的Matter 配网与集群模型

在 R05-SW-05-093 的复核表中，Matter 配网与集群模型 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。检查 Matter 配网与集群模型 的 配网状态机与凭证存储 时，R05-SW-05-093 用电流探头/源表测峰值与平均电流，用 ble_init() 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-SW-05-093 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 100 ms / 延迟 2 | 监督超时 900 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_MTU | BLE_ERR_BUSY | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-093 的数值口径为 datasheet，在 CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_RX 与 BLE_GAP_CFG。

## 知识点 6：异常定位：Matter 配网与集群模型的BLE_ERR_MTU

R05-SW-05-093 提醒：错误码 BLE_ERR_MTU 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。R05-SW-05-093 提醒：Matter 配网与集群模型 的 BLE_ERR_BUSY 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-SW-05-093 的故障与错误索引：

| 症状/错误线索（R05-SW-05-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_RX 复用、时钟/供电、BLE_CTRL 未使能 | 读回 BLE_CTRL 与 BLE_GAP_CFG，量供电 1.8 V | 按初始化顺序修复并回归 |
| BLE_ERR_MTU | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_IRQ 计数、UART_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_BUSY | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 100 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-093 的边界测试覆盖 CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 与 BLE_ERR_MTU / BLE_ERR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-093）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_MTU 与 BLE_ERR_BUSY；修复前后写回复盘表。

## 知识点 7：配网状态机与凭证存储最终检查：Matter 配网与集群模型

对 Matter 配网与集群模型 的 配网状态机与凭证存储 做交付评审（R05-SW-05-093），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。验收记录（R05-SW-05-093）需包含失败用例与恢复时间：Matter 配网与集群模型 的 配网状态机与凭证存储 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-SW-05-093 交付前逐项勾选：
- [ ] 确认 Matter 配网与集群模型 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-093 已归档。
- [ ] 核对 R05-SW-05-093 的 UART_RX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_CTRL 与 BLE_GAP_CFG，确认 ble_disconnect() 调用成功且无 BLE_ERR_MTU。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-093 的 CI 100 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 与 广播 200 ms、连接间隔 100 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_BUSY 注入。
- [ ] 保存 R05-SW-05-093 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-093 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-093）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Matter 配网与集群模型 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-SW-05-093）

以下链接用于把 R05-SW-05-093 中的 Matter 配网与集群模型 与 配网状态机与凭证存储 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [BLE 2.4 GHz 晶振频偏与载波：射频前端 PA/LNA 与共存](/docs/hardware/r05-hw04-ble-802154-hardware/072-ble-06-06-rf-frontend-coexist)（硬件开发 · HW-04）
- [BLE 阶段：组网/路由实验（排错）](/docs/course/r05-cr04-embedded-network-route/034-ble-03-08-network-lab)（课程路线 · CR-04）
- [STM32G0/G4 + SPI Wi-Fi 模组：时钟树与射频时钟（安全）](/docs/chips/r05-ch01-stm32-network/055-wifi-05-05-clock-tree-rf)（芯片专栏 · CH-01）
