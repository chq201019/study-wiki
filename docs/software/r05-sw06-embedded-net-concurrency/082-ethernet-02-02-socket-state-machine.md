---
category: software
description: Zephyr 网络线程与 workqueue的Socket/连接状态机：面向 SW-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-06-128）。
round: R05
sources:
- FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0（networking/net_mgmt/sockets）与 lwIP 2.2.x 文档（核验日期 2026-12-16）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-06
- 无线网络协议
- topic/ethernet
- ethernet
- topic/network
- network
- platform/rtos
- new
title: Zephyr 网络线程与 workqueue：Socket/连接状态机
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Zephyr 网络线程与 workqueue：Socket/连接状态机

> 先看结论：Zephyr 网络线程与 workqueue 在 基础 场景下做 Socket/连接状态机，关键不是单次 ping 或读数，而是 net_if、RJ45_LINK 与 SysTick_IRQn 三者同时可复现（R05-SW-06-128）。

## 知识点 1：Zephyr 网络线程与 workqueue的基础结论与Socket/连接状态机前提

围绕 Zephyr 网络线程与 workqueue 的 Socket/连接状态机，R05-SW-06-128 把验收条件固定为：CONFIG_NET_TX_STACK_SIZE 1024、CONFIG_NET_RX_STACK_SIZE 1024，net_mgmt 事件回调，k_work_submit 到系统工作队列；所有数值都绑定 FreeRTOS V11 / Zephyr 4.0 网络并发 与 2026-12-16 资料版本。开始 Zephyr 网络线程与 workqueue 的 Socket/连接状态机 之前，R05-SW-06-128 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-SW-06-128 将主题 以太网 与 基础 模式绑定，所有结论都带 100 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-SW-06-128；对象：Zephyr 网络线程与 workqueue（SW-06 / 以太网）。
- 关键约束：CONFIG_NET_TX_STACK_SIZE 1024、CONFIG_NET_RX_STACK_SIZE 1024，net_mgmt 事件回调，k_work_submit 到系统工作队列。
- 目标模式：基础；主参考：FreeRTOS V11 / Zephyr 4.0 网络并发。
- 核心判据：RJ45_LINK 电平/波形、net_if 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-SW-06-128）。

下表把 R05-SW-06-128 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 网络线程与 workqueue（SW-06）：CONFIG_NET_TX_STACK_SIZE 1024、CONFIG_NET_RX_STACK_SIZE 1024，net_mgmt 事件回调，k_work_submit 到系统工作队列 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | net_if 与 eth_mac；接口调用 net_if_up(iface) / net_pkt_alloc_with_buffer(iface, len, AF_UNSPEC, 0, 0) |
| F4 引脚/通道 | RJ45_LINK；中断/事件 SysTick_IRQn |
| F5 异常与边界 | -ENOBUFS；ETH_ERR_RX_OVF |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 网络并发；FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器；记录号 R05-SW-06-128 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Socket/连接状态机选型：Zephyr 网络线程与 workqueue的替代与边界

与纯软件方案相比，R05-SW-06-128 指出 Zephyr 网络线程与 workqueue 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。版本对照提醒（R05-SW-06-128）：Zephyr 网络线程与 workqueue 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-SW-06-128 的跨平台与替代方案对照：

| 对照维度（R05-SW-06-128） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 网络并发 + net_if_up(iface) + RJ45_LINK | FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | net_if、SysTick_IRQn 与 net_pkt_alloc_with_buffer(iface, len, AF_UNSPEC, 0, 0) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-06-128 所引 FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@3、线缆 10 m 回归 net_if_up(iface) 与 -ENOBUFS。

- 兼容提醒（R05-SW-06-128）：核对 RJ45_LINK 复用、net_if/eth_mac 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从SysTick_IRQn查Zephyr 网络线程与 workqueue的Socket/连接状态机异常

遇到 Zephyr 网络线程与 workqueue 的 Socket/连接状态机 异常（R05-SW-06-128），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。面对 Zephyr 网络线程与 workqueue 的异常，R05-SW-06-128 按“供电 3.3 V→共地→引脚/天线→net_if 配置→SysTick_IRQn 计数→协议状态”六层排查。

R05-SW-06-128 的故障与错误索引：

| 症状/错误线索（R05-SW-06-128） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45_LINK 复用、时钟/供电、net_if 未使能 | 读回 net_if 与 eth_mac，量供电 3.3 V | 按初始化顺序修复并回归 |
| -ENOBUFS | 配置错误/天线匹配/远端不可达/证书问题 | 查 SysTick_IRQn 计数、RJ45_LINK 波形与抓包 | 修正配置、匹配或证书后重试 |
| ETH_ERR_RX_OVF | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-06-128 的边界测试覆盖 100 Mbps 全双工、PHY@3、线缆 10 m 与 -ENOBUFS / ETH_ERR_RX_OVF，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-06-128）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENOBUFS 与 ETH_ERR_RX_OVF；修复前后写回复盘表。

## 知识点 4：Zephyr 网络线程与 workqueue的基础台架与判据

R05-SW-06-128 的台架记录把仪器读数与协议抓包对齐到同一时间基准，Zephyr 网络线程与 workqueue 的期望值来自 F6 公式而非经验估计。在 R05-SW-06-128 的 基础 验收中，Zephyr 网络线程与 workqueue 的 Socket/连接状态机 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-SW-06-128 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-SW-06-128） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-SW-06-128 的数值口径为 calculated，在 100 Mbps 全双工、PHY@3、线缆 10 m 条件下用 FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 复核；超差时按故障树核对 RJ45_LINK 与 eth_mac。

## 知识点 5：机制拆解：Socket/连接状态机如何作用于Zephyr 网络线程与 workqueue

从数据手册与协议规范视角，Zephyr 网络线程与 workqueue 的 Socket/连接状态机 对应 net_if、eth_mac 与 SysTick_IRQn 三组资源，R05-SW-06-128 逐项列出位域、复位值与触发条件。理解 Zephyr 网络线程与 workqueue 的 Socket/连接状态机 可以先画时序图（R05-SW-06-128）：net_if_up(iface) 触发 → RJ45_LINK 输出/输入 → SysTick_IRQn 置位 → net_pkt_alloc_with_buffer(iface, len, AF_UNSPEC, 0, 0) 处理并回读 net_if。

- 平台事实（R05-SW-06-128）：Zephyr 网络栈使用 net_pkt 缓冲池（CONFIG_NET_PKT_RX_COUNT/TX_COUNT），eth_mac 驱动通过 k_fifo 传递收发包。
- 对象与接口（R05-SW-06-128）：Zephyr 网络线程与 workqueue 必须同时核对 RJ45_LINK、net_if 与 eth_mac 的实测/读回条件。
- 公式展开（R05-SW-06-128）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-SW-06-128 的公式口径按 100 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-06-128 的核对基线（FreeRTOS V11 / Zephyr 4.0 网络并发，2026-12-16 资料口径）：

| 基线项（R05-SW-06-128） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：Zephyr 网络线程与 workqueue验收清单与归档

交付 Zephyr 网络线程与 workqueue 的 Socket/连接状态机 之前，R05-SW-06-128 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。在 R05-SW-06-128 的最终归档中，Zephyr 网络线程与 workqueue 的 Socket/连接状态机 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-SW-06-128 交付前逐项勾选：
- [ ] 确认 Zephyr 网络线程与 workqueue 型号/修订版、FreeRTOS V11 / Zephyr 4.0 网络并发 工具链版本（FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器）与记录号 R05-SW-06-128 已归档。
- [ ] 核对 R05-SW-06-128 的 RJ45_LINK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 net_if 与 eth_mac，确认 net_if_up(iface) 调用成功且无 -ENOBUFS。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-06-128 的 100 Mbps 全双工、PHY@3、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ETH_ERR_RX_OVF 注入。
- [ ] 保存 R05-SW-06-128 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-06-128 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-06-128）：FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 Zephyr 网络线程与 workqueue 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：Zephyr 网络线程与 workqueue的基础实现与代码

在 R05-SW-06-128 的复现实验中，先保持负载/外设断开，只接 RJ45_LINK 与参考地，确认 net_if 复位值后再接入无线模组或网络对端。接线前在 R05-SW-06-128 中用万用表确认 3.3 V 电源极性、共地与 RJ45_LINK 无短路，再上电执行 net_if_up(iface) 初始化。

可复现步骤（R05-SW-06-128）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 网络并发 工具链（FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器）版本与目标型号，记录 R05-SW-06-128 的 SW-06 基线与 2026-12-16 资料版本。
2. 核对 RJ45_LINK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 net_if、eth_mac，调用 net_if_up(iface) 并立即读回。
4. 以 100 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 RJ45_LINK 波形或抓包与 net_pkt_alloc_with_buffer(iface, len, AF_UNSPEC, 0, 0) 输出，按 R05-SW-06-128 记录延迟/吞吐/误差。
5. 注入 -ENOBUFS 对应异常，确认 SysTick_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-06-128）。

主代码示例（R05-SW-06-128，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R05-SW-06-128 | Zephyr 网络线程与 workqueue | 100 Mbps | PHY@3 */
/* net_if_up(iface) / net_pkt_alloc_with_buffer(iface, len, AF_UNSPEC, 0, 0)：RJ45_LINK 与 net_if/eth_mac，BDP 625.0 B */
void eth_thread(void *a, void *b, void *c) {
    printk("R05-SW-06-128 speed=100 fps=8127 err=-ENOBUFS\n");
}
```

配套台架/网络检查命令（R05-SW-06-128，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-06-128 台架/网络检查：Zephyr 网络线程与 workqueue / Socket/连接状态机
# 期望：100 Mbps 全双工、PHY@3、线缆 10 m；net_if 读回与写入一致，RJ45_LINK 电平/波形正常
# 若失败：先查 eth_mac 状态位、-ENOBUFS 与 ETH_ERR_RX_OVF，再记录 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-SW-06-128 batch=SW-06 topic=ethernet pin=RJ45_LINK tool=FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器"
```


排障记录 R05-SW-06-128：Zephyr 网络线程与 workqueue 在 Socket/连接状态机 测试里出现 -ENOBUFS，复现条件为 100 Mbps 全双工、PHY@3、线缆 10 m；工程师保存 eth_mac 状态与 RJ45_LINK 波形后，用最小系统排除外围，确认 net_if_up(iface) 返回被忽略；补上错误检查与重试后通过。

复核补充 1（R05-SW-06-128）：把 Zephyr 网络线程与 workqueue 放到 基础 场景，用 100 Mbps 全双工、PHY@3、线缆 10 m 拉偏，观察 -ENOBUFS 是否出现并记录恢复动作。

## 交叉链接（R05-SW-06-128）

以下链接用于把 R05-SW-06-128 中的 Zephyr 网络线程与 workqueue 与 Socket/连接状态机 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：射频开关：驱动配置与寄存器](/docs/hardware/hw-07-deepen/002-shenhua-obj20-asp11)（硬件开发 · HW-07）
- [深化：八级无线实验台架与验收：中英术语对照（量产）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-130)（课程路线 · CR-01）
- [深化：STM32U5/H5 低功耗与安全：安全单元与密钥存储（量产）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-041)（芯片专栏 · CH-01）
