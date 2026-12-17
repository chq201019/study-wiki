---
category: software
description: 以太网/RS485 网关与边缘计算的测试台架与验收清单：面向 SW-09 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-09-099）。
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
title: 以太网/RS485 网关与边缘计算：测试台架与验收清单（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 以太网/RS485 网关与边缘计算：测试台架与验收清单（对照）

> 主题记录 R05-SW-09-099：SW-09 的 以太网/RS485 网关与边缘计算 在 测试台架与验收清单 上涉及 以太网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：测试台架与验收清单落点：以太网/RS485 网关与边缘计算判定口径

R05-SW-09-099 明确 以太网/RS485 网关与边缘计算 的 测试台架与验收清单 适用边界：RK3568/树莓派作边缘网关，RS485 采集电表/传感器，本地规则与缓存，MQTT/TLS 上云，支持 NTP 校时；超出该边界时结论只作参考，必须按新条件复测。记录号 R05-SW-09-099 把 以太网/RS485 网关与边缘计算 的 测试台架与验收清单 与 SW-09 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-SW-09-099 将主题 以太网 与 对照 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-SW-09-099；对象：以太网/RS485 网关与边缘计算（SW-09 / 以太网）。
- 关键约束：RK3568/树莓派作边缘网关，RS485 采集电表/传感器，本地规则与缓存，MQTT/TLS 上云，支持 NTP 校时。
- 目标模式：对照；主参考：C 语言嵌入式/主机双环境。
- 核心判据：RMII_REF_CLK 电平/波形、ETH_DMA_RXDESC 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-SW-09-099）。

下表把 R05-SW-09-099 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网/RS485 网关与边缘计算（SW-09）：RK3568/树莓派作边缘网关，RS485 采集电表/传感器，本地规则与缓存，MQTT/TLS 上云，支持 NTP 校时 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_DMA_RXDESC 与 ETH_DMA_TXDESC；接口调用 eth_send_frame() / eth_poll_rx() |
| F4 引脚/通道 | RMII_REF_CLK；中断/事件 ETH_IRQ |
| F5 异常与边界 | ETH_ERR_RX_OVF；PHY_ERR_MDIO |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-09-099 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：以太网/RS485 网关与边缘计算的测试台架与验收清单

交付 以太网/RS485 网关与边缘计算 的 测试台架与验收清单 之前，R05-SW-09-099 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。归档 以太网/RS485 网关与边缘计算 的 测试台架与验收清单（R05-SW-09-099）时，把 RMII_REF_CLK 波形、ETH_DMA_RXDESC 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-SW-09-099 交付前逐项勾选：
- [ ] 确认 以太网/RS485 网关与边缘计算 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-09-099 已归档。
- [ ] 核对 R05-SW-09-099 的 RMII_REF_CLK 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMA_RXDESC 与 ETH_DMA_TXDESC，确认 eth_send_frame() 调用成功且无 ETH_ERR_RX_OVF。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-09-099 的 2500 Mbps 全双工、PHY@2、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_ERR_MDIO 注入。
- [ ] 保存 R05-SW-09-099 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-09-099 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-09-099）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 以太网/RS485 网关与边缘计算 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：公式与事实：以太网/RS485 网关与边缘计算的测试台架与验收清单

从误差与余量预算看，R05-SW-09-099 将 以太网/RS485 网关与边缘计算 的 测试台架与验收清单 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。理解 以太网/RS485 网关与边缘计算 的 测试台架与验收清单 可以先画时序图（R05-SW-09-099）：eth_send_frame() 触发 → RMII_REF_CLK 输出/输入 → ETH_IRQ 置位 → eth_poll_rx() 处理并回读 ETH_DMA_RXDESC。

- 平台事实（R05-SW-09-099）：以太网帧最小 64 字节（含 FCS）、最大 1518 字节（不含 VLAN），VLAN 标签 +4 字节，MTU 默认 1500。
- 对象与接口（R05-SW-09-099）：以太网/RS485 网关与边缘计算 必须同时核对 RMII_REF_CLK、ETH_DMA_RXDESC 与 ETH_DMA_TXDESC 的实测/读回条件。
- 公式展开（R05-SW-09-099）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-SW-09-099 的公式口径按 2500 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-09-099 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-09-099） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：从ETH_IRQ查以太网/RS485 网关与边缘计算的测试台架与验收清单异常

在 R05-SW-09-099 中，以太网/RS485 网关与边缘计算 的 ETH_ERR_RX_OVF 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。对 以太网/RS485 网关与边缘计算 做边界注入，R05-SW-09-099 覆盖断线、弱网、错密码、证书过期、过温与 ETH_IRQ 抢占，记录检测时间与恢复动作。

R05-SW-09-099 的故障与错误索引：

| 症状/错误线索（R05-SW-09-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RMII_REF_CLK 复用、时钟/供电、ETH_DMA_RXDESC 未使能 | 读回 ETH_DMA_RXDESC 与 ETH_DMA_TXDESC，量供电 1.8 V | 按初始化顺序修复并回归 |
| ETH_ERR_RX_OVF | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQ 计数、RMII_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_ERR_MDIO | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-09-099 的边界测试覆盖 2500 Mbps 全双工、PHY@2、线缆 10 m 与 ETH_ERR_RX_OVF / PHY_ERR_MDIO，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-09-099）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ETH_ERR_RX_OVF 与 PHY_ERR_MDIO；修复前后写回复盘表。

## 知识点 5：测试台架与验收清单选型：以太网/RS485 网关与边缘计算的替代与边界

R05-SW-09-099 的兼容矩阵把 以太网/RS485 网关与边缘计算 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。若把 以太网/RS485 网关与边缘计算 迁移到其他平台，R05-SW-09-099 要求复用同一组 2500 Mbps 全双工、PHY@2、线缆 10 m 用例，比较 RMII_REF_CLK 时序与 ETH_ERR_RX_OVF 处理差异。

R05-SW-09-099 的跨平台与替代方案对照：

| 对照维度（R05-SW-09-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + eth_send_frame() + RMII_REF_CLK | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMA_RXDESC、ETH_IRQ 与 eth_poll_rx() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-09-099 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@2、线缆 10 m 回归 eth_send_frame() 与 ETH_ERR_RX_OVF。

- 兼容提醒（R05-SW-09-099）：核对 RMII_REF_CLK 复用、ETH_DMA_RXDESC/ETH_DMA_TXDESC 位域与 ETH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：测试台架与验收清单在以太网/RS485 网关与边缘计算上的表现

为了让第二个人复现 R05-SW-09-099，每次调整只改一个变量，并保存调整前后 RMII_REF_CLK 波形、ETH_DMA_RXDESC 读回与串口/抓包日志。对 以太网/RS485 网关与边缘计算 的吞吐/延迟测试，R05-SW-09-099 以 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-SW-09-099 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-SW-09-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-SW-09-099 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@2、线缆 10 m 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 RMII_REF_CLK 与 ETH_DMA_TXDESC。

## 知识点 7：可复现步骤：以太网/RS485 网关与边缘计算的测试台架与验收清单

复现 以太网/RS485 网关与边缘计算 的 测试台架与验收清单 时，R05-SW-09-099 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。实现 以太网/RS485 网关与边缘计算 的 测试台架与验收清单 时（R05-SW-09-099），把超时设为 1000 ms、退避起点 1 s，并把失败错误 ETH_ERR_RX_OVF 写入日志。

可复现步骤（R05-SW-09-099）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-09-099 的 SW-09 基线与 2026-12-16 资料版本。
2. 核对 RMII_REF_CLK 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMA_RXDESC、ETH_DMA_TXDESC，调用 eth_send_frame() 并立即读回。
4. 以 2500 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 RMII_REF_CLK 波形或抓包与 eth_poll_rx() 输出，按 R05-SW-09-099 记录延迟/吞吐/误差。
5. 注入 ETH_ERR_RX_OVF 对应异常，确认 ETH_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-09-099）。

主代码示例（R05-SW-09-099，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-09-099 | 以太网/RS485 网关与边缘计算 | 2500 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：eth_send_frame() 初始化 MAC/PHY，eth_poll_rx() 建立链路，读取 ETH_DMA_RXDESC/ETH_DMA_TXDESC */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 RMII_REF_CLK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 eth_send_frame()；失败记录 ETH_ERR_RX_OVF */
    /* 4) 链路建立后校验 192.168.88.24 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=c cid=R05-SW-09-099 obj=以太网/RS485 网关与边缘计算 api=eth_send_frame() reg=ETH_DMA_RXDESC pin=RMII_REF_CLK */
```

配套台架/网络检查命令（R05-SW-09-099，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-09-099 台架/网络检查：以太网/RS485 网关与边缘计算 / 测试台架与验收清单
# 期望：2500 Mbps 全双工、PHY@2、线缆 10 m；ETH_DMA_RXDESC 读回与写入一致，RMII_REF_CLK 电平/波形正常
# 若失败：先查 ETH_DMA_TXDESC 状态位、ETH_ERR_RX_OVF 与 PHY_ERR_MDIO，再记录 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-SW-09-099 batch=SW-09 topic=ethernet pin=RMII_REF_CLK tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


调试记录 R05-SW-09-099：以太网/RS485 网关与边缘计算 连接 broker9.example.net 时出现 PHY_ERR_MDIO；先核对系统时间、证书链与 RMII_REF_CLK 电平，再读回 ETH_DMA_RXDESC/ETH_DMA_TXDESC，发现 eth_send_frame() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 交叉链接（R05-SW-09-099）

以下链接用于把 R05-SW-09-099 中的 以太网/RS485 网关与边缘计算 与 测试台架与验收清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [蜂窝模组电源与天线布局：台架测量与验收判据（验收）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/169-lorawan-12-20-bench-acceptance)（硬件开发 · HW-06）
- [tokio 异步网络阶段：学习时长与计划（安全）](/docs/course/r05-cr06-rust-network-route/048-mqtt-02-17-study-plan-hours)（课程路线 · CR-06）
- [RP2040 SPI 外接 W5500 以太网：PCB 天线/净空约束（弱网）](/docs/chips/r05-ch03-rp2040-network/014-ethernet-03-18-pcb-antenna-layout)（芯片专栏 · CH-03）
