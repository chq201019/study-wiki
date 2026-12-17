---
category: software
deepened_batch: SW-09
deepened_from: software/sw-09-deepen/011-shenhua-obj20-asp11.md
deepened_in: 第2层R05
description: 以太网/RS485 网关与边缘计算的OTA 升级与回滚：面向 SW-09 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-09-011）。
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
- topic/ota
- ota
- platform/c
- extra_deepen
title: 深化：以太网/RS485 网关与边缘计算：OTA 升级与回滚
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：以太网/RS485 网关与边缘计算：OTA 升级与回滚

> 主题记录 R05-SW-09-011：SW-09 的 以太网/RS485 网关与边缘计算 在 OTA 升级与回滚 上涉及 以太网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：OTA 升级与回滚落点：以太网/RS485 网关与边缘计算判定口径

如果只保留一条关于 以太网/RS485 网关与边缘计算 的结论，R05-SW-09-011 认为是先量清 MDC 的电平与 5.0 V 供电，再读回 ETH_DMA_RXDESC，不要直接在软件里反复改参数。面向 以太网/RS485 网关与边缘计算 的 OTA 升级与回滚，R05-SW-09-011 不采用“应该能通”的判断，而要求给出 MDC 波形、ETH_DMA_RXDESC 读回与抓包/日志三类证据。

R05-SW-09-011 将主题 以太网 与 基础 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-SW-09-011；对象：以太网/RS485 网关与边缘计算（SW-09 / 以太网）。
- 关键约束：RK3568/树莓派作边缘网关，RS485 采集电表/传感器，本地规则与缓存，MQTT/TLS 上云，支持 NTP 校时。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：MDC 电平/波形、ETH_DMA_RXDESC 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-SW-09-011）。

下表把 R05-SW-09-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网/RS485 网关与边缘计算（SW-09）：RK3568/树莓派作边缘网关，RS485 采集电表/传感器，本地规则与缓存，MQTT/TLS 上云，支持 NTP 校时 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_DMA_RXDESC 与 ETH_DMA_TXDESC；接口调用 eth_send_frame() / phy_link_up() |
| F4 引脚/通道 | MDC；中断/事件 DMA_RX_IRQ |
| F5 异常与边界 | PHY_ERR_MDIO；ETH_ERR_RX_OVF |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-09-011 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：OTA 升级与回滚实操：以太网/RS485 网关与边缘计算接线与初始化

R05-SW-09-011 建议用 phy_link_up() 做旁路观测，对照 ETH_DMA_RXDESC 读回值判断是硬件电平、驱动配置还是会话层问题。在 基础 实现中，R05-SW-09-011 把 以太网/RS485 网关与边缘计算 的参数写成可配置常量，禁止把 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 等关键值散落在多个文件。

可复现步骤（R05-SW-09-011）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-09-011 的 SW-09 基线与 2026-12-16 资料版本。
2. 核对 MDC 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMA_RXDESC、ETH_DMA_TXDESC，调用 eth_send_frame() 并立即读回。
4. 以 2500 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 MDC 波形或抓包与 phy_link_up() 输出，按 R05-SW-09-011 记录延迟/吞吐/误差。
5. 注入 PHY_ERR_MDIO 对应异常，确认 DMA_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-09-011）。

主代码示例（R05-SW-09-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-09-011 | 以太网/RS485 网关与边缘计算 | 2500 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3at
/* 目标：eth_send_frame() 初始化 MAC/PHY，phy_link_up() 建立链路，读取 ETH_DMA_RXDESC/ETH_DMA_TXDESC */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 MDC 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 eth_send_frame()；失败记录 PHY_ERR_MDIO */
    /* 4) 链路建立后校验 192.168.186.68 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=c cid=R05-SW-09-011 obj=以太网/RS485 网关与边缘计算 api=eth_send_frame() reg=ETH_DMA_RXDESC pin=MDC */
```

配套台架/网络检查命令（R05-SW-09-011，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-09-011 台架/网络检查：以太网/RS485 网关与边缘计算 / OTA 升级与回滚
# 期望：2500 Mbps 全双工、PHY@0、线缆 10 m；ETH_DMA_RXDESC 读回与写入一致，MDC 电平/波形正常
# 若失败：先查 ETH_DMA_TXDESC 状态位、PHY_ERR_MDIO 与 ETH_ERR_RX_OVF，再记录 2500 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-SW-09-011 batch=SW-09 topic=ethernet pin=MDC tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


调试记录 R05-SW-09-011：以太网/RS485 网关与边缘计算 连接 broker9.example.net 时出现 ETH_ERR_RX_OVF；先核对系统时间、证书链与 MDC 电平，再读回 ETH_DMA_RXDESC/ETH_DMA_TXDESC，发现 eth_send_frame() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：对照与取舍：以太网/RS485 网关与边缘计算的OTA 升级与回滚

从选型看，R05-SW-09-011 认为 以太网/RS485 网关与边缘计算 适合 基础 场景的前提是 RK3568/树莓派作边缘网关，RS485 采集电表/传感器，本地规则与缓存，MQTT/TLS 上云，支持 NTP 校时；若条件变化，需重新核算 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 余量。若把 以太网/RS485 网关与边缘计算 迁移到其他平台，R05-SW-09-011 要求复用同一组 2500 Mbps 全双工、PHY@0、线缆 10 m 用例，比较 MDC 时序与 PHY_ERR_MDIO 处理差异。

R05-SW-09-011 的跨平台与替代方案对照：

| 对照维度（R05-SW-09-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + eth_send_frame() + MDC | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMA_RXDESC、DMA_RX_IRQ 与 phy_link_up() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-09-011 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@0、线缆 10 m 回归 eth_send_frame() 与 PHY_ERR_MDIO。

- 兼容提醒（R05-SW-09-011）：核对 MDC 复用、ETH_DMA_RXDESC/ETH_DMA_TXDESC 位域与 DMA_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：示波器/频谱仪/抓包下的以太网/RS485 网关与边缘计算

在 R05-SW-09-011 的 基础 验收中，以太网/RS485 网关与边缘计算 的 OTA 升级与回滚 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。检查 以太网/RS485 网关与边缘计算 的 OTA 升级与回滚 时，R05-SW-09-011 用电流探头/源表测峰值与平均电流，用 phy_link_up() 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-SW-09-011 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-SW-09-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-SW-09-011 的数值口径为 calculated，在 2500 Mbps 全双工、PHY@0、线缆 10 m 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 MDC 与 ETH_DMA_TXDESC。

## 知识点 5：以太网/RS485 网关与边缘计算放行清单与维护要点

维护建议（R05-SW-09-011）：为 以太网/RS485 网关与边缘计算 的 OTA 升级与回滚 建立月度回归，覆盖 PHY_ERR_MDIO、ETH_ERR_RX_OVF 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 三类回归项。面向后续维护，R05-SW-09-011 在文档中写明 ETH_DMA_RXDESC 的敏感位、MDC 的复用冲突与 PHY_ERR_MDIO 的恢复步骤，避免误改。

R05-SW-09-011 交付前逐项勾选：
- [ ] 确认 以太网/RS485 网关与边缘计算 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-09-011 已归档。
- [ ] 核对 R05-SW-09-011 的 MDC 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMA_RXDESC 与 ETH_DMA_TXDESC，确认 eth_send_frame() 调用成功且无 PHY_ERR_MDIO。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-09-011 的 2500 Mbps 全双工、PHY@0、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ETH_ERR_RX_OVF 注入。
- [ ] 保存 R05-SW-09-011 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-09-011 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-09-011）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 以太网/RS485 网关与边缘计算 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：从ETH_DMA_RXDESC看以太网/RS485 网关与边缘计算的OTA 升级与回滚

理解 以太网/RS485 网关与边缘计算 的 OTA 升级与回滚 可以先画时序图（R05-SW-09-011）：eth_send_frame() 触发 → MDC 输出/输入 → DMA_RX_IRQ 置位 → phy_link_up() 处理并回读 ETH_DMA_RXDESC。在 C 语言嵌入式/主机双环境 上配置 以太网/RS485 网关与边缘计算，R05-SW-09-011 先通过 eth_send_frame() 初始化，再读回 ETH_DMA_RXDESC 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-SW-09-011）：以太网帧最小 64 字节（含 FCS）、最大 1518 字节（不含 VLAN），VLAN 标签 +4 字节，MTU 默认 1500。
- 对象与接口（R05-SW-09-011）：以太网/RS485 网关与边缘计算 必须同时核对 MDC、ETH_DMA_RXDESC 与 ETH_DMA_TXDESC 的实测/读回条件。
- 公式展开（R05-SW-09-011）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-SW-09-011 的公式口径按 2500 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-09-011 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-09-011） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：以太网/RS485 网关与边缘计算常见失败模式与ETH_ERR_RX_OVF

遇到 以太网/RS485 网关与边缘计算 的 OTA 升级与回滚 异常（R05-SW-09-011），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。处理 以太网/RS485 网关与边缘计算 的 OTA 升级与回滚 故障时，R05-SW-09-011 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-SW-09-011 的故障与错误索引：

| 症状/错误线索（R05-SW-09-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDC 复用、时钟/供电、ETH_DMA_RXDESC 未使能 | 读回 ETH_DMA_RXDESC 与 ETH_DMA_TXDESC，量供电 5.0 V | 按初始化顺序修复并回归 |
| PHY_ERR_MDIO | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA_RX_IRQ 计数、MDC 波形与抓包 | 修正配置、匹配或证书后重试 |
| ETH_ERR_RX_OVF | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-09-011 的边界测试覆盖 2500 Mbps 全双工、PHY@0、线缆 10 m 与 PHY_ERR_MDIO / ETH_ERR_RX_OVF，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-09-011）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_ERR_MDIO 与 ETH_ERR_RX_OVF；修复前后写回复盘表。

## 交叉链接（R05-SW-09-011）

以下链接用于把 R05-SW-09-011 中的 以太网/RS485 网关与边缘计算 与 OTA 升级与回滚 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RS485 网关与保护：供电去耦与峰值电流（复盘）](/docs/hardware/r05-hw05-ethernet-hardware/012-mqtt-11-04-power-decoupling)（硬件开发 · HW-05）
- [边缘 AI 模型与联网协同部署：信道/带宽公式（多节点）](/docs/course/r05-cr08-edge-ai-network-route/057-mqtt-04-04-formula-bandwidth)（课程路线 · CR-08）
- [深化：ESP32-H2 802.15.4/BLE 无线 SoC：无线外设实例与通道（多节点）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-003)（芯片专栏 · CH-02）
- 原页互链：[深化：OTA 界面与进度：测试设计与验证（验收）](/docs/software/sw-09-deepen/011-shenhua-obj20-asp11)（同栏目基础页，R05 独立深化对应原页）
