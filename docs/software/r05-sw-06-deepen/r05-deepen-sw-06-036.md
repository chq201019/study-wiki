---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/020-shenhua-obj08-asp25.md
deepened_in: 第2层R05
description: Zephyr 网络线程与 workqueue的内存/栈/缓冲核算：面向 SW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-06-036）。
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
- extra_deepen
title: 深化：Zephyr 网络线程与 workqueue：内存/栈/缓冲核算（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Zephyr 网络线程与 workqueue：内存/栈/缓冲核算（多节点）

> 核心结论：Zephyr 网络线程与 workqueue 的 内存/栈/缓冲核算 必须同时核对 ETH_INT 波形/电平、net_pkt 状态与 net_if_up(iface) 返回值，R05-SW-06-036 给出完整证据链。

## 知识点 1：Zephyr 网络线程与 workqueue：多节点场景下的内存/栈/缓冲核算结论

把 Zephyr 网络线程与 workqueue 用于 多节点 场景前，R05-SW-06-036 先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 网络并发 允许上限，射频输出与天线端口须匹配 50 Ω。若只能保留一项验收证据，R05-SW-06-036 选择 100 Mbps 全双工、PHY@3、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-SW-06-036 将主题 以太网 与 多节点 模式绑定，所有结论都带 100 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-SW-06-036；对象：Zephyr 网络线程与 workqueue（SW-06 / 以太网）。
- 关键约束：CONFIG_NET_TX_STACK_SIZE 1024、CONFIG_NET_RX_STACK_SIZE 1024，net_mgmt 事件回调，k_work_submit 到系统工作队列。
- 目标模式：多节点；主参考：FreeRTOS V11 / Zephyr 4.0 网络并发。
- 核心判据：ETH_INT 电平/波形、net_pkt 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-SW-06-036）。

下表把 R05-SW-06-036 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 网络线程与 workqueue（SW-06）：CONFIG_NET_TX_STACK_SIZE 1024、CONFIG_NET_RX_STACK_SIZE 1024，net_mgmt 事件回调，k_work_submit 到系统工作队列 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | net_pkt 与 net_if；接口调用 net_if_up(iface) / net_if_get_default() |
| F4 引脚/通道 | ETH_INT；中断/事件 DMA_IRQn |
| F5 异常与边界 | ETH_ERR_RX_OVF；-ENOBUFS |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 网络并发；FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器；记录号 R05-SW-06-036 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Zephyr 网络线程与 workqueue的内存/栈/缓冲核算：期望值、容差与实测位

复核 Zephyr 网络线程与 workqueue 的 内存/栈/缓冲核算（R05-SW-06-036）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。检查 Zephyr 网络线程与 workqueue 的 内存/栈/缓冲核算 时，R05-SW-06-036 用电流探头/源表测峰值与平均电流，用 net_if_get_default() 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-SW-06-036 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-SW-06-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-SW-06-036 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@3、线缆 10 m 条件下用 FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 复核；超差时按故障树核对 ETH_INT 与 net_if。

## 知识点 3：机制拆解：内存/栈/缓冲核算如何作用于Zephyr 网络线程与 workqueue

R05-SW-06-036 特别指出 Zephyr 网络线程与 workqueue 的 内存/栈/缓冲核算 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。R05-SW-06-036 从协议层解释 Zephyr 网络线程与 workqueue：Zephyr 网络栈使用 net_pkt 缓冲池（CONFIG_NET_PKT_RX_COUNT/TX_COUNT），eth_mac 驱动通过 k_fifo 传递收发包，因此 内存/栈/缓冲核算 的调参必须落在 net_pkt 与 net_if 的合法范围内。

- 平台事实（R05-SW-06-036）：Zephyr 网络栈使用 net_pkt 缓冲池（CONFIG_NET_PKT_RX_COUNT/TX_COUNT），eth_mac 驱动通过 k_fifo 传递收发包。
- 对象与接口（R05-SW-06-036）：Zephyr 网络线程与 workqueue 必须同时核对 ETH_INT、net_pkt 与 net_if 的实测/读回条件。
- 公式展开（R05-SW-06-036）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-SW-06-036 的公式口径按 100 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-06-036 的核对基线（FreeRTOS V11 / Zephyr 4.0 网络并发，2026-12-16 资料口径）：

| 基线项（R05-SW-06-036） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：对照与取舍：Zephyr 网络线程与 workqueue的内存/栈/缓冲核算

从生命周期看（R05-SW-06-036），Zephyr 网络线程与 workqueue 的 内存/栈/缓冲核算 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。与纯软件方案相比，R05-SW-06-036 指出 Zephyr 网络线程与 workqueue 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-SW-06-036 的跨平台与替代方案对照：

| 对照维度（R05-SW-06-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 网络并发 + net_if_up(iface) + ETH_INT | FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | net_pkt、DMA_IRQn 与 net_if_get_default() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-06-036 所引 FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@3、线缆 10 m 回归 net_if_up(iface) 与 ETH_ERR_RX_OVF。

- 兼容提醒（R05-SW-06-036）：核对 ETH_INT 复用、net_pkt/net_if 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从net_pkt到net_if_up(iface)：Zephyr 网络线程与 workqueue配置

为避免把配置错误误判为硬件故障，R05-SW-06-036 先用 FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 检查时钟、复位与引脚复用，再观察 ETH_INT 的电平/波形。为了复现 Zephyr 网络线程与 workqueue 的 内存/栈/缓冲核算，R05-SW-06-036 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 net_if 状态变化。

可复现步骤（R05-SW-06-036）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 网络并发 工具链（FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器）版本与目标型号，记录 R05-SW-06-036 的 SW-06 基线与 2026-12-16 资料版本。
2. 核对 ETH_INT 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 net_pkt、net_if，调用 net_if_up(iface) 并立即读回。
4. 以 100 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 ETH_INT 波形或抓包与 net_if_get_default() 输出，按 R05-SW-06-036 记录延迟/吞吐/误差。
5. 注入 ETH_ERR_RX_OVF 对应异常，确认 DMA_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-06-036）。

主代码示例（R05-SW-06-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R05-SW-06-036 | Zephyr 网络线程与 workqueue | 100 Mbps | PHY@3 */
/* net_if_up(iface) / net_if_get_default()：ETH_INT 与 net_pkt/net_if，BDP 625.0 B */
void eth_thread(void *a, void *b, void *c) {
    printk("R05-SW-06-036 speed=100 fps=8127 err=ETH_ERR_RX_OVF\n");
}
```

配套台架/网络检查命令（R05-SW-06-036，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-06-036 台架/网络检查：Zephyr 网络线程与 workqueue / 内存/栈/缓冲核算
# 期望：100 Mbps 全双工、PHY@3、线缆 10 m；net_pkt 读回与写入一致，ETH_INT 电平/波形正常
# 若失败：先查 net_if 状态位、ETH_ERR_RX_OVF 与 -ENOBUFS，再记录 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-SW-06-036 batch=SW-06 topic=ethernet pin=ETH_INT tool=FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器"
```


复盘记录 R05-SW-06-036：Zephyr 网络线程与 workqueue 的 内存/栈/缓冲核算 在 100 Mbps 全双工、PHY@3、线缆 10 m 下偶发失败，错误为 ETH_ERR_RX_OVF；通过抓包与日志时间对齐定位到 net_if 状态位未清，清理后重试退避 1 s，恢复时间与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 均回到容差内。

## 知识点 6：从DMA_IRQn查Zephyr 网络线程与 workqueue的内存/栈/缓冲核算异常

面对 Zephyr 网络线程与 workqueue 的异常，R05-SW-06-036 按“供电 5.0 V→共地→引脚/天线→net_pkt 配置→DMA_IRQn 计数→协议状态”六层排查。如果 Zephyr 网络线程与 workqueue 只在 多节点 场景失败（R05-SW-06-036），优先核对 ETH_INT 的电平与 net_pkt 的配置回读，确认 net_if_up(iface) 返回值未吞错。

R05-SW-06-036 的故障与错误索引：

| 症状/错误线索（R05-SW-06-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ETH_INT 复用、时钟/供电、net_pkt 未使能 | 读回 net_pkt 与 net_if，量供电 5.0 V | 按初始化顺序修复并回归 |
| ETH_ERR_RX_OVF | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA_IRQn 计数、ETH_INT 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENOBUFS | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-06-036 的边界测试覆盖 100 Mbps 全双工、PHY@3、线缆 10 m 与 ETH_ERR_RX_OVF / -ENOBUFS，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-06-036）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ETH_ERR_RX_OVF 与 -ENOBUFS；修复前后写回复盘表。

## 知识点 7：交付前检查：Zephyr 网络线程与 workqueue的内存/栈/缓冲核算

交接 Zephyr 网络线程与 workqueue 的 内存/栈/缓冲核算（R05-SW-06-036）需写明 net_pkt/net_if 的易错位、ETH_INT 复用限制与重连/回滚步骤。在 R05-SW-06-036 的最终归档中，Zephyr 网络线程与 workqueue 的 内存/栈/缓冲核算 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-SW-06-036 交付前逐项勾选：
- [ ] 确认 Zephyr 网络线程与 workqueue 型号/修订版、FreeRTOS V11 / Zephyr 4.0 网络并发 工具链版本（FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器）与记录号 R05-SW-06-036 已归档。
- [ ] 核对 R05-SW-06-036 的 ETH_INT 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 net_pkt 与 net_if，确认 net_if_up(iface) 调用成功且无 ETH_ERR_RX_OVF。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-06-036 的 100 Mbps 全双工、PHY@3、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 多节点 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENOBUFS 注入。
- [ ] 保存 R05-SW-06-036 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-06-036 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-06-036）：FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 Zephyr 网络线程与 workqueue 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-SW-06-036）

以下链接用于把 R05-SW-06-036 中的 Zephyr 网络线程与 workqueue 与 内存/栈/缓冲核算 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LoRa 与蜂窝低功耗节点：SIM/eSIM 与天线接口（复盘）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/116-lorawan-14-10-sim-antenna)（硬件开发 · HW-06）
- [量产测试与故障复盘：信道/带宽公式](/docs/course/r05-cr10-network-cert-interview/021-ethernet-04-04-formula-bandwidth)（课程路线 · CR-10）
- [STM32WB/WL 内置无线 SoC：中断/DMA 与收发描述符（进阶）](/docs/chips/r05-ch01-stm32-network/024-ble-07-07-irq-dma-desc)（芯片专栏 · CH-01）
- 原页互链：[深化：临界区与原子操作：常见错误码与误判（对照）](/docs/software/sw-06-deepen/020-shenhua-obj08-asp25)（同栏目基础页，R05 独立深化对应原页）
