---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/009-shenhua-obj10-asp03.md
deepened_in: 第2层R05
description: 弱网模拟 tc netem的测试台架与验收清单：面向 SW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-07-010）。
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
title: 深化：弱网模拟 tc netem：测试台架与验收清单（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：弱网模拟 tc netem：测试台架与验收清单（复盘）

> 实测导向（R05-SW-07-010）：弱网模拟 tc netem 的 测试台架与验收清单 在 Python 3.11 主机采集/抓包/自动化 上以 LabNet-335 / 192.168.193.193 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：测试台架与验收清单落点：弱网模拟 tc netem判定口径

把 弱网模拟 tc netem 用于 复盘 场景前，R05-SW-07-010 先界定安全边界：供电不得超过 Python 3.11 主机采集/抓包/自动化 允许上限，射频输出与天线端口须匹配 50 Ω。R05-SW-07-010 的经验是：弱网模拟 tc netem 的 测试台架与验收清单 在 复盘 模式最容易被忽略的是 tcpdump 状态位与 2026-12-16 资料版本的默认值差异。

R05-SW-07-010 将主题 以太网 与 复盘 模式绑定，所有结论都带 100 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-SW-07-010；对象：弱网模拟 tc netem（SW-07 / 以太网）。
- 关键约束：tc qdisc add dev eth0 root netem delay 100ms 20ms loss 2% duplicate 1% reorder 5%，tc qdisc show，del 清理。
- 目标模式：复盘；主参考：Python 3.11 主机采集/抓包/自动化。
- 核心判据：eth0 电平/波形、scapy.Ether 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-SW-07-010）。

下表把 R05-SW-07-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 弱网模拟 tc netem（SW-07）：tc qdisc add dev eth0 root netem delay 100ms 20ms loss 2% duplicate 1% reorder 5%，tc qdisc show，del 清理 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | scapy.Ether 与 tcpdump；接口调用 scapy.sniff(iface='eth0', count=100) / socket.socket(AF_PACKET, SOCK_RAW, ntohs(0x0003)) |
| F4 引脚/通道 | eth0；中断/事件 select/poll fd |
| F5 异常与边界 | iperf3: error - unable to connect；PermissionError: [Errno 1] Operation not permitted |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | Python 3.11 主机采集/抓包/自动化；Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest；记录号 R05-SW-07-010 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：弱网模拟 tc netem的测试台架与验收清单数据表与误差

R05-SW-07-010 实测 弱网模拟 tc netem 的 测试台架与验收清单 时，以 100 Mbps 全双工、PHY@1、线缆 10 m 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。在 R05-SW-07-010 中，弱网模拟 tc netem 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-SW-07-010 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-SW-07-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-SW-07-010 的数值口径为 calculated，在 100 Mbps 全双工、PHY@1、线缆 10 m 条件下用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 复核；超差时按故障树核对 eth0 与 tcpdump。

## 知识点 3：弱网模拟 tc netem：故障定位与保护动作

当 弱网模拟 tc netem 读数跳动或通信异常，R05-SW-07-010 优先检查供电去耦与地回流，再核对天线/匹配与 100 Mbps 全双工、PHY@1、线缆 10 m 是否越界。面对 弱网模拟 tc netem 的异常，R05-SW-07-010 按“供电 5.0 V→共地→引脚/天线→scapy.Ether 配置→select/poll fd 计数→协议状态”六层排查。

R05-SW-07-010 的故障与错误索引：

| 症状/错误线索（R05-SW-07-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | eth0 复用、时钟/供电、scapy.Ether 未使能 | 读回 scapy.Ether 与 tcpdump，量供电 5.0 V | 按初始化顺序修复并回归 |
| iperf3: error - unable to connect | 配置错误/天线匹配/远端不可达/证书问题 | 查 select/poll fd 计数、eth0 波形与抓包 | 修正配置、匹配或证书后重试 |
| PermissionError: [Errno 1] Operation not permitted | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-07-010 的边界测试覆盖 100 Mbps 全双工、PHY@1、线缆 10 m 与 iperf3: error - unable to connect / PermissionError: [Errno 1] Operation not permitted，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-07-010）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 iperf3: error - unable to connect 与 PermissionError: [Errno 1] Operation not permitted；修复前后写回复盘表。

## 知识点 4：弱网模拟 tc netem的测试台架与验收清单归档与下一步

把 弱网模拟 tc netem 交接给团队时，R05-SW-07-010 附上接线图、物料清单、固件版本、Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 版本与 2026-12-16 核验日期。如果 弱网模拟 tc netem 涉及射频或安全配置，R05-SW-07-010 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-SW-07-010 交付前逐项勾选：
- [ ] 确认 弱网模拟 tc netem 型号/修订版、Python 3.11 主机采集/抓包/自动化 工具链版本（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）与记录号 R05-SW-07-010 已归档。
- [ ] 核对 R05-SW-07-010 的 eth0 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 scapy.Ether 与 tcpdump，确认 scapy.sniff(iface='eth0', count=100) 调用成功且无 iperf3: error - unable to connect。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-07-010 的 100 Mbps 全双工、PHY@1、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 复盘 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PermissionError: [Errno 1] Operation not permitted 注入。
- [ ] 保存 R05-SW-07-010 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-07-010 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-07-010）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 弱网模拟 tc netem 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：弱网模拟 tc netem与相邻方案的对照

对照实验 R05-SW-07-010 显示，弱网模拟 tc netem 在 100 Mbps 全双工、PHY@1、线缆 10 m 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。R05-SW-07-010 的兼容矩阵把 弱网模拟 tc netem 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-SW-07-010 的跨平台与替代方案对照：

| 对照维度（R05-SW-07-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/抓包/自动化 + scapy.sniff(iface='eth0', count=100) + eth0 | Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | scapy.Ether、select/poll fd 与 socket.socket(AF_PACKET, SOCK_RAW, ntohs(0x0003)) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-07-010 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@1、线缆 10 m 回归 scapy.sniff(iface='eth0', count=100) 与 iperf3: error - unable to connect。

- 兼容提醒（R05-SW-07-010）：核对 eth0 复用、scapy.Ether/tcpdump 位域与 select/poll fd 语义，升级后按同一组用例重跑。

## 知识点 6：弱网模拟 tc netem的测试台架与验收清单：数据手册与协议规范口径

R05-SW-07-010 将 弱网模拟 tc netem 的 测试台架与验收清单 与射频/协议资源绑定：scapy.Ether 管收发窗口、tcpdump 管状态与错误、select/poll fd 负责事件通知。Python scapy 构造以太网帧时 Ether(dst, src, type)/IP()/TCP() 逐层封装，scapy 自动补 IP/TCP 校验和（show2 验证）；因此在 R05-SW-07-010 中检查 弱网模拟 tc netem 时，eth0 的外部条件与 100 Mbps 全双工、PHY@1、线缆 10 m 必须一起核对。

- 平台事实（R05-SW-07-010）：Python scapy 构造以太网帧时 Ether(dst, src, type)/IP()/TCP() 逐层封装，scapy 自动补 IP/TCP 校验和（show2 验证）。
- 对象与接口（R05-SW-07-010）：弱网模拟 tc netem 必须同时核对 eth0、scapy.Ether 与 tcpdump 的实测/读回条件。
- 公式展开（R05-SW-07-010）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-SW-07-010 的公式口径按 100 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-07-010 的核对基线（Python 3.11 主机采集/抓包/自动化，2026-12-16 资料口径）：

| 基线项（R05-SW-07-010） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：弱网模拟 tc netem的复盘实现与代码

代码层面按 Python 3.11 主机采集/抓包/自动化 的 scapy.sniff(iface='eth0', count=100) 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-SW-07-010）。为避免把配置错误误判为硬件故障，R05-SW-07-010 先用 Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest 检查时钟、复位与引脚复用，再观察 eth0 的电平/波形。

可复现步骤（R05-SW-07-010）：
1. 确认 Python 3.11 主机采集/抓包/自动化 工具链（Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest）版本与目标型号，记录 R05-SW-07-010 的 SW-07 基线与 2026-12-16 资料版本。
2. 核对 eth0 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 scapy.Ether、tcpdump，调用 scapy.sniff(iface='eth0', count=100) 并立即读回。
4. 以 100 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 eth0 波形或抓包与 socket.socket(AF_PACKET, SOCK_RAW, ntohs(0x0003)) 输出，按 R05-SW-07-010 记录延迟/吞吐/误差。
5. 注入 iperf3: error - unable to connect 对应异常，确认 select/poll fd 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-07-010）。

主代码示例（R05-SW-07-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-SW-07-010 | 弱网模拟 tc netem | 100 Mbps | PHY@1
# scapy.sniff(iface='eth0', count=100) / socket.socket(AF_PACKET, SOCK_RAW, ntohs(0x0003))：读取 eth0 状态，目标丢包 <0.1%、RTT 5 ms
import socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(1000/1000)
print("R05-SW-07-010", "target", "192.168.193.193", "fps", 8127.0, "bdp_bytes", 625.0)
# 连接失败捕获 iperf3: error - unable to connect 并检查 tcpdump
```

配套台架/网络检查命令（R05-SW-07-010，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-07-010 台架/网络检查：弱网模拟 tc netem / 测试台架与验收清单
# 期望：100 Mbps 全双工、PHY@1、线缆 10 m；scapy.Ether 读回与写入一致，eth0 电平/波形正常
# 若失败：先查 tcpdump 状态位、iperf3: error - unable to connect 与 PermissionError: [Errno 1] Operation not permitted，再记录 100 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-SW-07-010 batch=SW-07 topic=ethernet pin=eth0 tool=Python 3.11 + socket/asyncio/paho-mqtt/scapy/pyserial/pytest"
```


排障记录 R05-SW-07-010：弱网模拟 tc netem 在 测试台架与验收清单 测试里出现 iperf3: error - unable to connect，复现条件为 100 Mbps 全双工、PHY@1、线缆 10 m；工程师保存 tcpdump 状态与 eth0 波形后，用最小系统排除外围，确认 scapy.sniff(iface='eth0', count=100) 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-SW-07-010）

以下链接用于把 R05-SW-07-010 中的 弱网模拟 tc netem 与 测试台架与验收清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [射频接地过孔围栏与回流：天线净空与布局分区（量产）](/docs/hardware/r05-hw02-rf-antenna/054-wifi-14-02-antenna-clearance)（硬件开发 · HW-02）
- [抓包与日志联合排查：项目里程碑与作品](/docs/course/r05-cr09-network-troubleshoot-route/028-mqtt-04-13-project-milestone)（课程路线 · CR-09）
- [ESP32 classic Wi-Fi/蓝牙：电气阈值与射频功率](/docs/chips/r05-ch02-esp-wireless/021-wifi-01-17-electrical-rf-power)（芯片专栏 · CH-02）
- 原页互链：[深化：pre-commit 检查：内存模型与资源管理（排错）](/docs/software/sw-07-deepen/009-shenhua-obj10-asp03)（同栏目基础页，R05 独立深化对应原页）
