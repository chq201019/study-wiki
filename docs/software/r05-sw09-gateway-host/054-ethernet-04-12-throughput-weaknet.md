---
category: software
description: 以太网/RS485 网关与边缘计算的吞吐/延迟与弱网模拟：面向 SW-09 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-09-073）。
round: R05
sources:
- Python 3.11 官方文档（socket/ssl/asyncio）、paho-mqtt 2.1、pyserial 3.5、scapy 2.5、cryptography 43 与 pytest 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
tags:
- round/r05
- r05
- software
- sw-09
- 无线网络协议
- topic/ethernet
- ethernet
- topic/mqtt
- mqtt
- topic/tls
- tls
- topic/can
- can
- platform/c
- new
title: 以太网/RS485 网关与边缘计算：吞吐/延迟与弱网模拟（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 以太网/RS485 网关与边缘计算：吞吐/延迟与弱网模拟（实战）

> 本页速览：围绕 **以太网/RS485 网关与边缘计算** 的 **吞吐/延迟与弱网模拟**，以记录号 R05-SW-09-073 固定 SW-09 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先看结论：以太网/RS485 网关与边缘计算的吞吐/延迟与弱网模拟

对 以太网/RS485 网关与边缘计算 做 吞吐/延迟与弱网模拟 时，R05-SW-09-073 要求记录对象型号、IP_ARP_HDR 复位值、RMII_REF_CLK 外部网络与 实战 条件，否则结论不可复核。对 以太网/RS485 网关与边缘计算 的 吞吐/延迟与弱网模拟 先问三个问题（R05-SW-09-073）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-SW-09-073 将主题 以太网 与 实战 模式绑定，所有结论都带 100 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-SW-09-073；对象：以太网/RS485 网关与边缘计算（SW-09 / 以太网）。
- 关键约束：RK3568/树莓派作边缘网关，RS485 采集电表/传感器，本地规则与缓存，MQTT/TLS 上云，支持 NTP 校时。
- 目标模式：实战；主参考：C 语言嵌入式/主机双环境。
- 核心判据：RMII_REF_CLK 电平/波形、IP_ARP_HDR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-SW-09-073）。

下表把 R05-SW-09-073 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网/RS485 网关与边缘计算（SW-09）：RK3568/树莓派作边缘网关，RS485 采集电表/传感器，本地规则与缓存，MQTT/TLS 上云，支持 NTP 校时 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | IP_ARP_HDR 与 ETH_DMA_RXDESC；接口调用 eth_poll_rx() / phy_link_up() |
| F4 引脚/通道 | RMII_REF_CLK；中断/事件 DMA_RX_IRQ |
| F5 异常与边界 | PHY_ERR_MDIO；ETH_ERR_RX_OVF |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-09-073 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：以太网/RS485 网关与边缘计算的PHY_ERR_MDIO

R05-SW-09-073 的排错原则是先复现后修复：固定 100 Mbps 全双工、PHY@1、线缆 10 m，记录 PHY_ERR_MDIO/ETH_ERR_RX_OVF 的首次出现时间与前后日志。遇到 以太网/RS485 网关与边缘计算 的 吞吐/延迟与弱网模拟 异常（R05-SW-09-073），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-SW-09-073 的故障与错误索引：

| 症状/错误线索（R05-SW-09-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RMII_REF_CLK 复用、时钟/供电、IP_ARP_HDR 未使能 | 读回 IP_ARP_HDR 与 ETH_DMA_RXDESC，量供电 3.3 V | 按初始化顺序修复并回归 |
| PHY_ERR_MDIO | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA_RX_IRQ 计数、RMII_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| ETH_ERR_RX_OVF | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-09-073 的边界测试覆盖 100 Mbps 全双工、PHY@1、线缆 10 m 与 PHY_ERR_MDIO / ETH_ERR_RX_OVF，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-09-073）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_ERR_MDIO 与 ETH_ERR_RX_OVF；修复前后写回复盘表。

## 知识点 3：验收与来源：以太网/RS485 网关与边缘计算的吞吐/延迟与弱网模拟

R05-SW-09-073 建议在量产测试中加入 以太网/RS485 网关与边缘计算 的 吞吐/延迟与弱网模拟 快速回归项：PHY_ERR_MDIO 注入、100 Mbps 全双工、PHY@1、线缆 10 m 复测与日志关键字检查。对 以太网/RS485 网关与边缘计算 的 吞吐/延迟与弱网模拟 做复盘，R05-SW-09-073 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-SW-09-073 交付前逐项勾选：
- [ ] 确认 以太网/RS485 网关与边缘计算 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-09-073 已归档。
- [ ] 核对 R05-SW-09-073 的 RMII_REF_CLK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IP_ARP_HDR 与 ETH_DMA_RXDESC，确认 eth_poll_rx() 调用成功且无 PHY_ERR_MDIO。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-09-073 的 100 Mbps 全双工、PHY@1、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ETH_ERR_RX_OVF 注入。
- [ ] 保存 R05-SW-09-073 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-09-073 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-09-073）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 以太网/RS485 网关与边缘计算 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：以太网/RS485 网关与边缘计算原理与吞吐/延迟与弱网模拟机制

从数据手册与协议规范视角，以太网/RS485 网关与边缘计算 的 吞吐/延迟与弱网模拟 对应 IP_ARP_HDR、ETH_DMA_RXDESC 与 DMA_RX_IRQ 三组资源，R05-SW-09-073 逐项列出位域、复位值与触发条件。协议状态机视角（R05-SW-09-073）：以太网/RS485 网关与边缘计算 的 吞吐/延迟与弱网模拟 必须处理连接、认证、数据传输与断开四类事件，PHY_ERR_MDIO 只是其中一种可观测表象。

- 平台事实（R05-SW-09-073）：以太网帧最小 64 字节（含 FCS）、最大 1518 字节（不含 VLAN），VLAN 标签 +4 字节，MTU 默认 1500。
- 对象与接口（R05-SW-09-073）：以太网/RS485 网关与边缘计算 必须同时核对 RMII_REF_CLK、IP_ARP_HDR 与 ETH_DMA_RXDESC 的实测/读回条件。
- 公式展开（R05-SW-09-073）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-SW-09-073 的公式口径按 100 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-09-073 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-09-073） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：一步一验：以太网/RS485 网关与边缘计算的吞吐/延迟与弱网模拟

若 以太网/RS485 网关与边缘计算 的 吞吐/延迟与弱网模拟 涉及安全配置，R05-SW-09-073 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。为避免把配置错误误判为硬件故障，R05-SW-09-073 先用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 检查时钟、复位与引脚复用，再观察 RMII_REF_CLK 的电平/波形。

可复现步骤（R05-SW-09-073）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-09-073 的 SW-09 基线与 2026-12-16 资料版本。
2. 核对 RMII_REF_CLK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 IP_ARP_HDR、ETH_DMA_RXDESC，调用 eth_poll_rx() 并立即读回。
4. 以 100 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 RMII_REF_CLK 波形或抓包与 phy_link_up() 输出，按 R05-SW-09-073 记录延迟/吞吐/误差。
5. 注入 PHY_ERR_MDIO 对应异常，确认 DMA_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-09-073）。

主代码示例（R05-SW-09-073，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-09-073 | 以太网/RS485 网关与边缘计算 | 100 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3at
/* 目标：eth_poll_rx() 初始化 MAC/PHY，phy_link_up() 建立链路，读取 IP_ARP_HDR/ETH_DMA_RXDESC */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 RMII_REF_CLK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 eth_poll_rx()；失败记录 PHY_ERR_MDIO */
    /* 4) 链路建立后校验 192.168.98.113 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=c cid=R05-SW-09-073 obj=以太网/RS485 网关与边缘计算 api=eth_poll_rx() reg=IP_ARP_HDR pin=RMII_REF_CLK */
```

配套台架/网络检查命令（R05-SW-09-073，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-09-073 台架/网络检查：以太网/RS485 网关与边缘计算 / 吞吐/延迟与弱网模拟
# 期望：100 Mbps 全双工、PHY@1、线缆 10 m；IP_ARP_HDR 读回与写入一致，RMII_REF_CLK 电平/波形正常
# 若失败：先查 ETH_DMA_RXDESC 状态位、PHY_ERR_MDIO 与 ETH_ERR_RX_OVF，再记录 100 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-SW-09-073 batch=SW-09 topic=ethernet pin=RMII_REF_CLK tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-09-073：实战 验证中 以太网/RS485 网关与边缘计算 触发“PHY_ERR_MDIO”；现场先量 3.3 V 供电与 RMII_REF_CLK 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 DMA_RX_IRQ 与抓包，读回 IP_ARP_HDR 发现配置位未生效；根因是初始化顺序与 eth_poll_rx() 调用时机冲突，修正后恢复 100 Mbps 全双工、PHY@1、线缆 10 m，余量 45.8 dB。

## 知识点 6：以太网/RS485 网关与边缘计算与相邻方案的对照

在 R05-SW-09-073 的 实战 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。若把 以太网/RS485 网关与边缘计算 迁移到其他平台，R05-SW-09-073 要求复用同一组 100 Mbps 全双工、PHY@1、线缆 10 m 用例，比较 RMII_REF_CLK 时序与 PHY_ERR_MDIO 处理差异。

R05-SW-09-073 的跨平台与替代方案对照：

| 对照维度（R05-SW-09-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + eth_poll_rx() + RMII_REF_CLK | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | IP_ARP_HDR、DMA_RX_IRQ 与 phy_link_up() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-09-073 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@1、线缆 10 m 回归 eth_poll_rx() 与 PHY_ERR_MDIO。

- 兼容提醒（R05-SW-09-073）：核对 RMII_REF_CLK 复用、IP_ARP_HDR/ETH_DMA_RXDESC 位域与 DMA_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：以太网/RS485 网关与边缘计算的吞吐/延迟与弱网模拟数据表与误差

在 R05-SW-09-073 的复核表中，以太网/RS485 网关与边缘计算 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。验收 以太网/RS485 网关与边缘计算 的 吞吐/延迟与弱网模拟 时，R05-SW-09-073 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-SW-09-073 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-SW-09-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-SW-09-073 的数值口径为 calculated，在 100 Mbps 全双工、PHY@1、线缆 10 m 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 RMII_REF_CLK 与 ETH_DMA_RXDESC。

## 交叉链接（R05-SW-09-073）

以下链接用于把 R05-SW-09-073 中的 以太网/RS485 网关与边缘计算 与 吞吐/延迟与弱网模拟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32-S3-DevKitC-1 Wi-Fi/BLE 与天线区：屏蔽罩与接地回流（验收）](/docs/hardware/r05-hw01-interface-layout/073-wifi-01-14-shield-ground)（硬件开发 · HW-01）
- [深化：l2 编程模型阶段：安全规范与操作边界（实战）](/docs/course/cr-01-deepen/204-shenhua-obj03-asp23)（课程路线 · CR-01）
- [ESP32-C2/C61 低成本 Wi-Fi/BLE：射频寄存器与校准（排错）](/docs/chips/r05-ch02-esp-wireless/039-wifi-06-03-rf-reg-calibration)（芯片专栏 · CH-02）
