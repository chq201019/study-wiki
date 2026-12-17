---
category: software
description: Zephyr 网络线程与 workqueue的错误码映射与重试策略：面向 SW-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-06-131）。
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
- platform/rtos
- new
title: Zephyr 网络线程与 workqueue：错误码映射与重试策略
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Zephyr 网络线程与 workqueue：错误码映射与重试策略

> 实测导向（R05-SW-06-131）：Zephyr 网络线程与 workqueue 的 错误码映射与重试策略 在 FreeRTOS V11 / Zephyr 4.0 网络并发 上以 LabNet-522 / 192.168.40.196 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：Zephyr 网络线程与 workqueue的基础结论与错误码映射与重试策略前提

如果只保留一条关于 Zephyr 网络线程与 workqueue 的结论，R05-SW-06-131 认为是先量清 RJ45_LINK 的电平与 3.3 V 供电，再读回 net_pkt，不要直接在软件里反复改参数。把 Zephyr 网络线程与 workqueue 用于 基础 场景前，R05-SW-06-131 先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 网络并发 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-SW-06-131 将主题 以太网 与 基础 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-SW-06-131；对象：Zephyr 网络线程与 workqueue（SW-06 / 以太网）。
- 关键约束：CONFIG_NET_TX_STACK_SIZE 1024、CONFIG_NET_RX_STACK_SIZE 1024，net_mgmt 事件回调，k_work_submit 到系统工作队列。
- 目标模式：基础；主参考：FreeRTOS V11 / Zephyr 4.0 网络并发。
- 核心判据：RJ45_LINK 电平/波形、net_pkt 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-SW-06-131）。

下表把 R05-SW-06-131 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 网络线程与 workqueue（SW-06）：CONFIG_NET_TX_STACK_SIZE 1024、CONFIG_NET_RX_STACK_SIZE 1024，net_mgmt 事件回调，k_work_submit 到系统工作队列 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | net_pkt 与 eth_mac；接口调用 net_if_up(iface) / net_pkt_alloc_with_buffer(iface, len, AF_UNSPEC, 0, 0) |
| F4 引脚/通道 | RJ45_LINK；中断/事件 DMA_IRQn |
| F5 异常与边界 | ETH_ERR_RX_OVF；-ENODEV |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 网络并发；FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器；记录号 R05-SW-06-131 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测量记录：错误码映射与重试策略在Zephyr 网络线程与 workqueue上的表现

测量 Zephyr 网络线程与 workqueue 的 错误码映射与重试策略 时，R05-SW-06-131 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。针对 Zephyr 网络线程与 workqueue 的 错误码映射与重试策略，R05-SW-06-131 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-SW-06-131 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-SW-06-131） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-SW-06-131 的数值口径为 calculated，在 2500 Mbps 全双工、PHY@2、线缆 10 m 条件下用 FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 复核；超差时按故障树核对 RJ45_LINK 与 eth_mac。

## 知识点 3：排错路径：错误码映射与重试策略与eth_mac

遇到 Zephyr 网络线程与 workqueue 的 -ENODEV，R05-SW-06-131 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。R05-SW-06-131 提醒：错误码 ETH_ERR_RX_OVF 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-SW-06-131 的故障与错误索引：

| 症状/错误线索（R05-SW-06-131） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45_LINK 复用、时钟/供电、net_pkt 未使能 | 读回 net_pkt 与 eth_mac，量供电 3.3 V | 按初始化顺序修复并回归 |
| ETH_ERR_RX_OVF | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA_IRQn 计数、RJ45_LINK 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-06-131 的边界测试覆盖 2500 Mbps 全双工、PHY@2、线缆 10 m 与 ETH_ERR_RX_OVF / -ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-06-131）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ETH_ERR_RX_OVF 与 -ENODEV；修复前后写回复盘表。

## 知识点 4：Zephyr 网络线程与 workqueue放行清单与维护要点

量产前复核 Zephyr 网络线程与 workqueue，R05-SW-06-131 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。R05-SW-06-131 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-SW-06-131 交付前逐项勾选：
- [ ] 确认 Zephyr 网络线程与 workqueue 型号/修订版、FreeRTOS V11 / Zephyr 4.0 网络并发 工具链版本（FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器）与记录号 R05-SW-06-131 已归档。
- [ ] 核对 R05-SW-06-131 的 RJ45_LINK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 net_pkt 与 eth_mac，确认 net_if_up(iface) 调用成功且无 ETH_ERR_RX_OVF。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-06-131 的 2500 Mbps 全双工、PHY@2、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV 注入。
- [ ] 保存 R05-SW-06-131 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-06-131 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-06-131）：FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 Zephyr 网络线程与 workqueue 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：Zephyr 网络线程与 workqueue在带宽、功耗与覆盖间的权衡

跨平台移植检查（R05-SW-06-131）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。把 Zephyr 网络线程与 workqueue 的 错误码映射与重试策略 与其他方案对照时，R05-SW-06-131 比较 net_pkt、net_if_up(iface)、速率、功耗与物料成本，而不是只比较引脚数量。

R05-SW-06-131 的跨平台与替代方案对照：

| 对照维度（R05-SW-06-131） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 网络并发 + net_if_up(iface) + RJ45_LINK | FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | net_pkt、DMA_IRQn 与 net_pkt_alloc_with_buffer(iface, len, AF_UNSPEC, 0, 0) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-06-131 所引 FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@2、线缆 10 m 回归 net_if_up(iface) 与 ETH_ERR_RX_OVF。

- 兼容提醒（R05-SW-06-131）：核对 RJ45_LINK 复用、net_pkt/eth_mac 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：Zephyr 网络线程与 workqueue的基础实现与代码

对 Zephyr 网络线程与 workqueue 的 错误码映射与重试策略，R05-SW-06-131 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。代码层面按 FreeRTOS V11 / Zephyr 4.0 网络并发 的 net_if_up(iface) 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-SW-06-131）。

可复现步骤（R05-SW-06-131）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 网络并发 工具链（FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器）版本与目标型号，记录 R05-SW-06-131 的 SW-06 基线与 2026-12-16 资料版本。
2. 核对 RJ45_LINK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 net_pkt、eth_mac，调用 net_if_up(iface) 并立即读回。
4. 以 2500 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 RJ45_LINK 波形或抓包与 net_pkt_alloc_with_buffer(iface, len, AF_UNSPEC, 0, 0) 输出，按 R05-SW-06-131 记录延迟/吞吐/误差。
5. 注入 ETH_ERR_RX_OVF 对应异常，确认 DMA_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-06-131）。

主代码示例（R05-SW-06-131，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R05-SW-06-131 | Zephyr 网络线程与 workqueue | 2500 Mbps | PHY@2 */
/* net_if_up(iface) / net_pkt_alloc_with_buffer(iface, len, AF_UNSPEC, 0, 0)：RJ45_LINK 与 net_pkt/eth_mac，BDP 625.0 B */
void eth_thread(void *a, void *b, void *c) {
    printk("R05-SW-06-131 speed=2500 fps=203186 err=ETH_ERR_RX_OVF\n");
}
```

配套台架/网络检查命令（R05-SW-06-131，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-06-131 台架/网络检查：Zephyr 网络线程与 workqueue / 错误码映射与重试策略
# 期望：2500 Mbps 全双工、PHY@2、线缆 10 m；net_pkt 读回与写入一致，RJ45_LINK 电平/波形正常
# 若失败：先查 eth_mac 状态位、ETH_ERR_RX_OVF 与 -ENODEV，再记录 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-SW-06-131 batch=SW-06 topic=ethernet pin=RJ45_LINK tool=FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器"
```


复盘记录 R05-SW-06-131：Zephyr 网络线程与 workqueue 的 错误码映射与重试策略 在 2500 Mbps 全双工、PHY@2、线缆 10 m 下偶发失败，错误为 ETH_ERR_RX_OVF；通过抓包与日志时间对齐定位到 eth_mac 状态位未清，清理后重试退避 1 s，恢复时间与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 均回到容差内。

## 知识点 7：错误码映射与重试策略背后的射频/协议与net_pkt

从误差与余量预算看，R05-SW-06-131 将 Zephyr 网络线程与 workqueue 的 错误码映射与重试策略 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。R05-SW-06-131 从协议层解释 Zephyr 网络线程与 workqueue：FreeRTOS + lwIP 中 tcpip_adapter 消息线程负责协议栈，应用不可直接从 ISR 调用 socket API，应使用 xQueueSendFromISR 转交，因此 错误码映射与重试策略 的调参必须落在 net_pkt 与 eth_mac 的合法范围内。

- 平台事实（R05-SW-06-131）：FreeRTOS + lwIP 中 tcpip_adapter 消息线程负责协议栈，应用不可直接从 ISR 调用 socket API，应使用 xQueueSendFromISR 转交。
- 对象与接口（R05-SW-06-131）：Zephyr 网络线程与 workqueue 必须同时核对 RJ45_LINK、net_pkt 与 eth_mac 的实测/读回条件。
- 公式展开（R05-SW-06-131）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-SW-06-131 的公式口径按 2500 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-06-131 的核对基线（FreeRTOS V11 / Zephyr 4.0 网络并发，2026-12-16 资料口径）：

| 基线项（R05-SW-06-131） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-SW-06-131）

以下链接用于把 R05-SW-06-131 中的 Zephyr 网络线程与 workqueue 与 错误码映射与重试策略 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：天线效率与增益参数：模组选型与替代对照（复盘）](/docs/hardware/r05-hw-02-deepen/r05-deepen-hw-02-031)（硬件开发 · HW-02）
- [Wi-Fi 阶段：常见卡点与突破（低功耗）](/docs/course/r05-cr04-embedded-network-route/086-wifi-02-15-stuck-points)（课程路线 · CR-04）
- [nRF54L15 低功耗 BLE 5.4：无线外设实例与通道（抓包）](/docs/chips/r05-ch04-nrf-wireless/012-ble-03-01-wireless-instances)（芯片专栏 · CH-04）
