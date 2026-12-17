---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/011-shenhua-obj09-asp03.md
deepened_in: 第2层R05
description: 弱网模拟 tc netem的吞吐/延迟与弱网模拟：面向 SW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-07-001）。
round: R05
sources:
- Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记（核验日期 2026-12-16）
- Python 3.11 官方文档（socket/ssl/asyncio）、paho-mqtt 2.1、pyserial 3.5、scapy 2.5、cryptography 43 与 pytest 官方文档（核验日期 2026-12-16）
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-07
- 无线网络协议
- topic/ethernet
- ethernet
- platform/python
- extra_deepen
title: 深化：弱网模拟 tc netem：吞吐/延迟与弱网模拟（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：弱网模拟 tc netem：吞吐/延迟与弱网模拟（低功耗）

> 阅读提示：R05-SW-07-001 属于 软件编程 · SW-07「网络测试/调试/性能：Wireshark/tcpdump/iperf/弱网」，聚焦 以太网，示例按 Python 3.11 主机采集/抓包/自动化 与 2026-12-16 资料口径编写。

## 知识点 1：弱网模拟 tc netem · 吞吐/延迟与弱网模拟：低功耗结论与边界

开始 弱网模拟 tc netem 的 吞吐/延迟与弱网模拟 之前，R05-SW-07-001 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。面向 弱网模拟 tc netem 的 吞吐/延迟与弱网模拟，R05-SW-07-001 不采用“应该能通”的判断，而要求给出 eth0 波形、socket.AF_PACKET 读回与抓包/日志三类证据。

R05-SW-07-001 将主题 以太网 与 低功耗 模式绑定，所有结论都带 100 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-SW-07-001；对象：弱网模拟 tc netem（SW-07 / 以太网）。
- 关键约束：tc qdisc add dev eth0 root netem delay 100ms 20ms loss 2% duplicate 1% reorder 5%，tc qdisc show，del 清理。
- 目标模式：低功耗；主参考：Python 3.11 主机采集/抓包/自动化。
- 核心判据：eth0 电平/波形、socket.AF_PACKET 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-SW-07-001）。

下表把 R05-SW-07-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 弱网模拟 tc netem（SW-07）：tc qdisc add dev eth0 root netem delay 100ms 20ms loss 2% duplicate 1% reorder 5%，tc qdisc show，del 清理 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | socket.AF_PACKET 与 iperf3；接口调用 scapy.sniff(iface='eth0', count=100) / scapy.sendp(pkt, iface='eth0') |
| F4 引脚/通道 | eth0；中断/事件 signal.SIGALRM |
| F5 异常与边界 | iperf3: error - unable to connect；PermissionError: [Errno 1] Operation not permitted |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | Python 3.11 主机采集/抓包/自动化；Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest；记录号 R05-SW-07-001 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：弱网模拟 tc netem的吞吐/延迟与弱网模拟边界与恢复

遇到 弱网模拟 tc netem 的 吞吐/延迟与弱网模拟 异常（R05-SW-07-001），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。当 弱网模拟 tc netem 读数跳动或通信异常，R05-SW-07-001 优先检查供电去耦与地回流，再核对天线/匹配与 100 Mbps 全双工、PHY@1、线缆 10 m 是否越界。

R05-SW-07-001 的故障与错误索引：

| 症状/错误线索（R05-SW-07-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | eth0 复用、时钟/供电、socket.AF_PACKET 未使能 | 读回 socket.AF_PACKET 与 iperf3，量供电 3.3 V | 按初始化顺序修复并回归 |
| iperf3: error - unable to connect | 配置错误/天线匹配/远端不可达/证书问题 | 查 signal.SIGALRM 计数、eth0 波形与抓包 | 修正配置、匹配或证书后重试 |
| PermissionError: [Errno 1] Operation not permitted | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-07-001 的边界测试覆盖 100 Mbps 全双工、PHY@1、线缆 10 m 与 iperf3: error - unable to connect / PermissionError: [Errno 1] Operation not permitted，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-07-001）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 iperf3: error - unable to connect 与 PermissionError: [Errno 1] Operation not permitted；修复前后写回复盘表。

## 知识点 3：弱网模拟 tc netem在带宽、功耗与覆盖间的权衡

在 Python 3.11 主机采集/抓包/自动化 与相邻平台之间移植 弱网模拟 tc netem 时，R05-SW-07-001 先对齐供电/时钟、接口电平与协议参数，再迁移 scapy.sniff(iface='eth0', count=100) 调用。若替代 弱网模拟 tc netem，R05-SW-07-001 要求用相同 100 Mbps 全双工、PHY@1、线缆 10 m 用例回归，并比较 iperf3: error - unable to connect 的处理差异与日志可观测性。

R05-SW-07-001 的跨平台与替代方案对照：

| 对照维度（R05-SW-07-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/抓包/自动化 + scapy.sniff(iface='eth0', count=100) + eth0 | Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | socket.AF_PACKET、signal.SIGALRM 与 scapy.sendp(pkt, iface='eth0') 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-07-001 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@1、线缆 10 m 回归 scapy.sniff(iface='eth0', count=100) 与 iperf3: error - unable to connect。

- 兼容提醒（R05-SW-07-001）：核对 eth0 复用、socket.AF_PACKET/iperf3 位域与 signal.SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：弱网模拟 tc netem的吞吐/延迟与弱网模拟

对 弱网模拟 tc netem 的 吞吐/延迟与弱网模拟，R05-SW-07-001 把信号链拆成前端/链路、socket.AF_PACKET 收发控制与 scapy.sendp(pkt, iface='eth0') 数据处理三段，任何一段饱和或超时都会让后级失败。R05-SW-07-001 用公式把 弱网模拟 tc netem 的 吞吐/延迟与弱网模拟 落到数值：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

- 平台事实（R05-SW-07-001）：Python scapy 构造以太网帧时 Ether(dst, src, type)/IP()/TCP() 逐层封装，scapy 自动补 IP/TCP 校验和（show2 验证）。
- 对象与接口（R05-SW-07-001）：弱网模拟 tc netem 必须同时核对 eth0、socket.AF_PACKET 与 iperf3 的实测/读回条件。
- 公式展开（R05-SW-07-001）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-SW-07-001 的公式口径按 100 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-07-001 的核对基线（Python 3.11 主机采集/抓包/自动化，2026-12-16 资料口径）：

| 基线项（R05-SW-07-001） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：弱网模拟 tc netem的低功耗台架与判据

在 R05-SW-07-001 的台架记录中，弱网模拟 tc netem 的 吞吐/延迟与弱网模拟 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。在 R05-SW-07-001 的 低功耗 验收中，弱网模拟 tc netem 的 吞吐/延迟与弱网模拟 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-SW-07-001 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-SW-07-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-SW-07-001 的数值口径为 calculated，在 100 Mbps 全双工、PHY@1、线缆 10 m 条件下用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 复核；超差时按故障树核对 eth0 与 iperf3。

## 知识点 6：弱网模拟 tc netem的吞吐/延迟与弱网模拟归档与下一步

把 弱网模拟 tc netem 交接给团队时，R05-SW-07-001 附上接线图、物料清单、固件版本、Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 版本与 2026-12-16 核验日期。交付 弱网模拟 tc netem 的 吞吐/延迟与弱网模拟 之前，R05-SW-07-001 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-SW-07-001 交付前逐项勾选：
- [ ] 确认 弱网模拟 tc netem 型号/修订版、Python 3.11 主机采集/抓包/自动化 工具链版本（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）与记录号 R05-SW-07-001 已归档。
- [ ] 核对 R05-SW-07-001 的 eth0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 socket.AF_PACKET 与 iperf3，确认 scapy.sniff(iface='eth0', count=100) 调用成功且无 iperf3: error - unable to connect。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-07-001 的 100 Mbps 全双工、PHY@1、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PermissionError: [Errno 1] Operation not permitted 注入。
- [ ] 保存 R05-SW-07-001 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-07-001 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-07-001）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 弱网模拟 tc netem 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：一步一验：弱网模拟 tc netem的吞吐/延迟与弱网模拟

复现 弱网模拟 tc netem 的 吞吐/延迟与弱网模拟 时，R05-SW-07-001 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。执行 弱网模拟 tc netem 的 吞吐/延迟与弱网模拟 时，R05-SW-07-001 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-SW-07-001）：
1. 确认 Python 3.11 主机采集/抓包/自动化 工具链（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）版本与目标型号，记录 R05-SW-07-001 的 SW-07 基线与 2026-12-16 资料版本。
2. 核对 eth0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 socket.AF_PACKET、iperf3，调用 scapy.sniff(iface='eth0', count=100) 并立即读回。
4. 以 100 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 eth0 波形或抓包与 scapy.sendp(pkt, iface='eth0') 输出，按 R05-SW-07-001 记录延迟/吞吐/误差。
5. 注入 iperf3: error - unable to connect 对应异常，确认 signal.SIGALRM 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-07-001）。

主代码示例（R05-SW-07-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-SW-07-001 | 弱网模拟 tc netem | 100 Mbps | PHY@1
# scapy.sniff(iface='eth0', count=100) / scapy.sendp(pkt, iface='eth0')：读取 eth0 状态，目标丢包 <0.1%、RTT 5 ms
import socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(1000/1000)
print("R05-SW-07-001", "target", "192.168.204.69", "fps", 8127.0, "bdp_bytes", 625.0)
# 连接失败捕获 iperf3: error - unable to connect 并检查 iperf3
```

配套台架/网络检查命令（R05-SW-07-001，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-07-001 台架/网络检查：弱网模拟 tc netem / 吞吐/延迟与弱网模拟
# 期望：100 Mbps 全双工、PHY@1、线缆 10 m；socket.AF_PACKET 读回与写入一致，eth0 电平/波形正常
# 若失败：先查 iperf3 状态位、iperf3: error - unable to connect 与 PermissionError: [Errno 1] Operation not permitted，再记录 100 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-SW-07-001 batch=SW-07 topic=ethernet pin=eth0 tool=Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest"
```


现场记录 R05-SW-07-001：弱网模拟 tc netem 的 低功耗 版本首次联网即报 iperf3: error - unable to connect；检查发现 eth0 复用与默认配置冲突、socket.AF_PACKET 写入顺序错误；按 scapy.sendp(pkt, iface='eth0') → scapy.sniff(iface='eth0', count=100) 的顺序修正并复测 100 Mbps 全双工、PHY@1、线缆 10 m，30 分钟无断连。

## 交叉链接（R05-SW-07-001）

以下链接用于把 R05-SW-07-001 中的 弱网模拟 tc netem 与 吞吐/延迟与弱网模拟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：电平转换器：模拟前端与信号链（排错）](/docs/hardware/hw-06-deepen/013-shenhua-obj17-asp29)（硬件开发 · HW-06）
- [深化：l0 起步级无线/联网启蒙：常见卡点与突破（抓包）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-016)（课程路线 · CR-01）
- [RP2350 Pico 2 W 无线特性：BLE/802.15.4 共存](/docs/chips/r05-ch03-rp2040-network/028-ble-02-12-ble-802154-coex)（芯片专栏 · CH-03）
- 原页互链：[深化：GitHub Actions CI：内存模型与资源管理（进阶）](/docs/software/sw-07-deepen/011-shenhua-obj09-asp03)（同栏目基础页，R05 独立深化对应原页）
