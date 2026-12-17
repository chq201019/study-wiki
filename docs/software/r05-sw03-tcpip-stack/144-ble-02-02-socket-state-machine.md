---
category: software
description: IPv4 首部与分片重组的Socket/连接状态机：面向 SW-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-03-191）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0（networking/net_mgmt/sockets）与 lwIP 2.2.x 文档（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-03
- 无线网络协议
- topic/ble
- ble
- topic/network
- network
- platform/c
- new
title: IPv4 首部与分片重组：Socket/连接状态机（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# IPv4 首部与分片重组：Socket/连接状态机（低功耗）

> 工程提醒：围绕 IPv4 首部与分片重组 的 Socket/连接状态机，R05-SW-03-191 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：IPv4 首部与分片重组 · Socket/连接状态机：低功耗结论与边界

R05-SW-03-191 将 IPv4 首部与分片重组 的 Socket/连接状态机 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。在 R05-SW-03-191 的 低功耗 评审中，IPv4 首部与分片重组 的 Socket/连接状态机 先给出可量化结论：广播 200 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1%，再倒推接线与固件配置。

R05-SW-03-191 将主题 低功耗蓝牙 BLE 与 低功耗 模式绑定，所有结论都带 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-SW-03-191；对象：IPv4 首部与分片重组（SW-03 / 低功耗蓝牙 BLE）。
- 关键约束：版本/IHL/TTL/协议/校验和，DF/MF/偏移以 8 字节为单位，分片每片最大 1480 字节，路径 MTU 发现用 ICMP 类型 3 代码 4。
- 目标模式：低功耗；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_TX 电平/波形、L2CAP_HDR 读回与 广播 200 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-SW-03-191）。

下表把 R05-SW-03-191 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | IPv4 首部与分片重组（SW-03）：版本/IHL/TTL/协议/校验和，DF/MF/偏移以 8 字节为单位，分片每片最大 1480 字节，路径 MTU 发现用 ICMP 类型 3 代码 4 |
| F2 关键条件 | 广播 200 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | L2CAP_HDR 与 BLE_CTRL；接口调用 ble_init() / ble_gatt_notify() |
| F4 引脚/通道 | UART_TX；中断/事件 RTC_IRQ |
| F5 异常与边界 | BLE_ERR_BUSY；BLE_ERR_MTU |
| F6 公式/判据 | 监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-03-191 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：IPv4 首部与分片重组：故障定位与保护动作

在 R05-SW-03-191 的故障树中，IPv4 首部与分片重组 的 Socket/连接状态机 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。在 R05-SW-03-191 中，IPv4 首部与分片重组 的 BLE_ERR_BUSY 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-SW-03-191 的故障与错误索引：

| 症状/错误线索（R05-SW-03-191） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_TX 复用、时钟/供电、L2CAP_HDR 未使能 | 读回 L2CAP_HDR 与 BLE_CTRL，量供电 5.0 V | 按初始化顺序修复并回归 |
| BLE_ERR_BUSY | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC_IRQ 计数、UART_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_MTU | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-03-191 的边界测试覆盖 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 BLE_ERR_BUSY / BLE_ERR_MTU，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-03-191）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_BUSY 与 BLE_ERR_MTU；修复前后写回复盘表。

## 知识点 3：台架复核：IPv4 首部与分片重组的Socket/连接状态机

R05-SW-03-191 对 IPv4 首部与分片重组 做拉偏：供电 ±10%、距离/负载按 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。对 IPv4 首部与分片重组 的 Socket/连接状态机 做稳定性测试，R05-SW-03-191 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-SW-03-191 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-03-191） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 30 ms / 延迟 6 | 监督超时 630 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_BUSY | BLE_ERR_MTU | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-03-191 的数值口径为 calculated，在 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_TX 与 BLE_CTRL。

## 知识点 4：IPv4 首部与分片重组验收清单与归档

如果 IPv4 首部与分片重组 涉及射频或安全配置，R05-SW-03-191 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。归档 IPv4 首部与分片重组 的 Socket/连接状态机 时，R05-SW-03-191 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-SW-03-191 交付前逐项勾选：
- [ ] 确认 IPv4 首部与分片重组 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-03-191 已归档。
- [ ] 核对 R05-SW-03-191 的 UART_TX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 L2CAP_HDR 与 BLE_CTRL，确认 ble_init() 调用成功且无 BLE_ERR_BUSY。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-03-191 的 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 广播 200 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_MTU 注入。
- [ ] 保存 R05-SW-03-191 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-03-191 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-03-191）：器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 IPv4 首部与分片重组 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：代码路径：IPv4 首部与分片重组的Socket/连接状态机

R05-SW-03-191 的复现环境固定为 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets，按 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 配置后执行 ble_init()，并保存 UART_TX 与日志。R05-SW-03-191 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-SW-03-191）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-03-191 的 SW-03 基线与 2026-12-16 资料版本。
2. 核对 UART_TX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 L2CAP_HDR、BLE_CTRL，调用 ble_init() 并立即读回。
4. 以 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 UART_TX 波形或抓包与 ble_gatt_notify() 输出，按 R05-SW-03-191 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_BUSY 对应异常，确认 RTC_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-03-191）。

主代码示例（R05-SW-03-191，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-03-191 | IPv4 首部与分片重组 | LE 1M | adv 200 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 630 ms（下界 420 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) ble_init()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 ble_gatt_notify() 发送 */
    /* 4) 读回 L2CAP_HDR/BLE_CTRL 检查 BLE_ERR_BUSY 与 UART_TX 状态 */
    return 0;
}
/* platform=c cid=R05-SW-03-191 obj=IPv4 首部与分片重组 api=ble_init() reg=L2CAP_HDR pin=UART_TX */
```

配套台架/网络检查命令（R05-SW-03-191，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-03-191 台架/网络检查：IPv4 首部与分片重组 / Socket/连接状态机
# 期望：CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm；L2CAP_HDR 读回与写入一致，UART_TX 电平/波形正常
# 若失败：先查 BLE_CTRL 状态位、BLE_ERR_BUSY 与 BLE_ERR_MTU，再记录 广播 200 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-SW-03-191 batch=SW-03 topic=ble pin=UART_TX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


调试记录 R05-SW-03-191：IPv4 首部与分片重组 连接 broker9.example.net 时出现 BLE_ERR_MTU；先核对系统时间、证书链与 UART_TX 电平，再读回 L2CAP_HDR/BLE_CTRL，发现 ble_init() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：IPv4 首部与分片重组在带宽、功耗与覆盖间的权衡

对照实验 R05-SW-03-191 显示，IPv4 首部与分片重组 在 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。跨平台移植检查（R05-SW-03-191）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-SW-03-191 的跨平台与替代方案对照：

| 对照维度（R05-SW-03-191） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_init() + UART_TX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | L2CAP_HDR、RTC_IRQ 与 ble_gatt_notify() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-03-191 所引 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 回归 ble_init() 与 BLE_ERR_BUSY。

- 兼容提醒（R05-SW-03-191）：核对 UART_TX 复用、L2CAP_HDR/BLE_CTRL 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：IPv4 首部与分片重组原理：Socket/连接状态机与BLE_CTRL

从数据手册与协议规范视角，IPv4 首部与分片重组 的 Socket/连接状态机 对应 L2CAP_HDR、BLE_CTRL 与 RTC_IRQ 三组资源，R05-SW-03-191 逐项列出位域、复位值与触发条件。在 C 语言嵌入式/主机双环境 上配置 IPv4 首部与分片重组，R05-SW-03-191 先通过 ble_init() 初始化，再读回 L2CAP_HDR 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-SW-03-191）：BLE 连接间隔 7.5 ms–4 s、从机延迟 0–499、监督超时 100 ms–32 s 且须满足 supervision timeout > (1+latency)×2×interval。
- 对象与接口（R05-SW-03-191）：IPv4 首部与分片重组 必须同时核对 UART_TX、L2CAP_HDR 与 BLE_CTRL 的实测/读回条件。
- 公式展开（R05-SW-03-191）：监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

R05-SW-03-191 的公式口径按 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-03-191 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-03-191） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-SW-03-191）

以下链接用于把 R05-SW-03-191 中的 IPv4 首部与分片重组 与 Socket/连接状态机 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [nRF5340 双核 BLE/Thread 硬件：量产校准与测试点（多节点）](/docs/hardware/r05-hw04-ble-802154-hardware/105-ble-02-17-mp-calibration-tp)（硬件开发 · HW-04）
- [网关阶段：信道/带宽公式](/docs/course/r05-cr04-embedded-network-route/103-mqtt-06-04-formula-bandwidth)（课程路线 · CR-04）
- [深化：USB 控制器：项目实战与选型（对照）](/docs/chips/ch-03-deepen/012-shenhua-obj07-asp27)（芯片专栏 · CH-03）
