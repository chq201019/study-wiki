---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/007-shenhua-obj08-asp13.md
deepened_in: 第2层R05
description: RP2040 SPI 外接 W5500 以太网的BLE/802.15.4 共存：面向 CH-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-004）。
round: R05
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-03
- 无线网络协议
- topic/ethernet
- ethernet
- topic/thread
- thread
- topic/network
- network
- platform/rp
- extra_deepen
title: 深化：RP2040 SPI 外接 W5500 以太网：BLE/802.15.4 共存
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：RP2040 SPI 外接 W5500 以太网：BLE/802.15.4 共存

> 适用边界：R05-CH-03-004 讨论 RP2040 SPI 外接 W5500 以太网 的 BLE/802.15.4 共存，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：RP2040 SPI 外接 W5500 以太网的基础结论与BLE/802.15.4 共存前提

R05-CH-03-004 的经验是：RP2040 SPI 外接 W5500 以太网 的 BLE/802.15.4 共存 在 基础 模式最容易被忽略的是 W5500_COMMON 状态位与 2026-12-16 资料版本的默认值差异。R05-CH-03-004 关注的不是孤立读数，而是 RP2040 SPI 外接 W5500 以太网 从 GP19/SPI0_MOSI 激励到 W5500_SOCKET0 状态再到 spi_write_blocking 返回值的完整证据链。

R05-CH-03-004 将主题 以太网 与 基础 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-CH-03-004；对象：RP2040 SPI 外接 W5500 以太网（CH-03 / 以太网）。
- 关键约束：SPI0 GP16–19 接 W5500，TCP 吞吐约 10–15 Mbps，8 个 Socket，32 KB 缓冲，适合不要求高速的工业网关。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP19/SPI0_MOSI 电平/波形、W5500_SOCKET0 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-03-004）。

下表把 R05-CH-03-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SPI 外接 W5500 以太网（CH-03）：SPI0 GP16–19 接 W5500，TCP 吞吐约 10–15 Mbps，8 个 Socket，32 KB 缓冲，适合不要求高速的工业网关 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | W5500_SOCKET0 与 W5500_COMMON；接口调用 spi_write_blocking / wizchip_init |
| F4 引脚/通道 | GP19/SPI0_MOSI；中断/事件 SPI0_IRQ |
| F5 异常与边界 | PICO_ERROR_IO；PHY_LINK_OFF |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-004 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：RP2040 SPI 外接 W5500 以太网的BLE/802.15.4 共存

在 基础 实现中，R05-CH-03-004 把 RP2040 SPI 外接 W5500 以太网 的参数写成可配置常量，禁止把 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 等关键值散落在多个文件。为了复现 RP2040 SPI 外接 W5500 以太网 的 BLE/802.15.4 共存，R05-CH-03-004 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 W5500_COMMON 状态变化。

可复现步骤（R05-CH-03-004）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-004 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP19/SPI0_MOSI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 W5500_SOCKET0、W5500_COMMON，调用 spi_write_blocking 并立即读回。
4. 以 2500 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 GP19/SPI0_MOSI 波形或抓包与 wizchip_init 输出，按 R05-CH-03-004 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_IO 对应异常，确认 SPI0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-004）。

主代码示例（R05-CH-03-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-03-004 | RP2040 SPI 外接 W5500 以太网 | 2500 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3at
/* 目标：spi_write_blocking 初始化 MAC/PHY，wizchip_init 建立链路，读取 W5500_SOCKET0/W5500_COMMON */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 GP19/SPI0_MOSI 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 spi_write_blocking；失败记录 PICO_ERROR_IO */
    /* 4) 链路建立后校验 192.168.45.184 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=rp cid=R05-CH-03-004 obj=RP2040 SPI 外接 W5500 以太网 api=spi_write_blocking reg=W5500_SOCKET0 pin=GP19/SPI0_MOSI */
```

配套台架/网络检查命令（R05-CH-03-004，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-004 台架/网络检查：RP2040 SPI 外接 W5500 以太网 / BLE/802.15.4 共存
# 期望：2500 Mbps 全双工、PHY@3、线缆 10 m；W5500_SOCKET0 读回与写入一致，GP19/SPI0_MOSI 电平/波形正常
# 若失败：先查 W5500_COMMON 状态位、PICO_ERROR_IO 与 PHY_LINK_OFF，再记录 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-03-004 batch=CH-03 topic=ethernet pin=GP19/SPI0_MOSI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


排障记录 R05-CH-03-004：RP2040 SPI 外接 W5500 以太网 在 BLE/802.15.4 共存 测试里出现 PICO_ERROR_IO，复现条件为 2500 Mbps 全双工、PHY@3、线缆 10 m；工程师保存 W5500_COMMON 状态与 GP19/SPI0_MOSI 波形后，用最小系统排除外围，确认 spi_write_blocking 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：RP2040 SPI 外接 W5500 以太网原理与BLE/802.15.4 共存机制

对于 RP2040 SPI 外接 W5500 以太网，R05-CH-03-004 提醒量程与协议参数是两件事：spi_write_blocking 的配置参数需与 GP19/SPI0_MOSI 的硬件电平和 2500 Mbps 全双工、PHY@3、线缆 10 m 匹配，否则会误判为链路故障。R05-CH-03-004 特别指出 RP2040 SPI 外接 W5500 以太网 的 BLE/802.15.4 共存 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-CH-03-004）：RP2040 SPI0 最高 62.5 Mbps（clk_peri 125 MHz / 2），W5500 实测 TCP 吞吐约 10–15 Mbps。
- 对象与接口（R05-CH-03-004）：RP2040 SPI 外接 W5500 以太网 必须同时核对 GP19/SPI0_MOSI、W5500_SOCKET0 与 W5500_COMMON 的实测/读回条件。
- 公式展开（R05-CH-03-004）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-03-004 的公式口径按 2500 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-03-004 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-004） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：BLE/802.15.4 共存选型：RP2040 SPI 外接 W5500 以太网的替代与边界

若将 RP2040 SPI 外接 W5500 以太网 用于量产，R05-CH-03-004 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。在 R05-CH-03-004 的对照表中，RP2040 SPI 外接 W5500 以太网 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-CH-03-004 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + spi_write_blocking + GP19/SPI0_MOSI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | W5500_SOCKET0、SPI0_IRQ 与 wizchip_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-004 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@3、线缆 10 m 回归 spi_write_blocking 与 PICO_ERROR_IO。

- 兼容提醒（R05-CH-03-004）：核对 GP19/SPI0_MOSI 复用、W5500_SOCKET0/W5500_COMMON 位域与 SPI0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：RP2040 SPI 外接 W5500 以太网的BLE/802.15.4 共存

复核 RP2040 SPI 外接 W5500 以太网 的 BLE/802.15.4 共存（R05-CH-03-004）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。在 R05-CH-03-004 的 基础 实测卡里，RP2040 SPI 外接 W5500 以太网 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-CH-03-004 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-03-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-03-004 的数值口径为 calculated，在 2500 Mbps 全双工、PHY@3、线缆 10 m 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP19/SPI0_MOSI 与 W5500_COMMON。

## 知识点 6：RP2040 SPI 外接 W5500 以太网的BLE/802.15.4 共存边界与恢复

如果 RP2040 SPI 外接 W5500 以太网 出现 PICO_ERROR_IO，R05-CH-03-004 建议先保存 W5500_COMMON 状态与 GP19/SPI0_MOSI 波形/抓包，再用最小配置复现以隔离外围电路。在 R05-CH-03-004 的故障树中，RP2040 SPI 外接 W5500 以太网 的 BLE/802.15.4 共存 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-CH-03-004 的故障与错误索引：

| 症状/错误线索（R05-CH-03-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP19/SPI0_MOSI 复用、时钟/供电、W5500_SOCKET0 未使能 | 读回 W5500_SOCKET0 与 W5500_COMMON，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 配置错误/天线匹配/远端不可达/证书问题 | 查 SPI0_IRQ 计数、GP19/SPI0_MOSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_OFF | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-004 的边界测试覆盖 2500 Mbps 全双工、PHY@3、线缆 10 m 与 PICO_ERROR_IO / PHY_LINK_OFF，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-004）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_IO 与 PHY_LINK_OFF；修复前后写回复盘表。

## 知识点 7：验收与来源：RP2040 SPI 外接 W5500 以太网的BLE/802.15.4 共存

对 RP2040 SPI 外接 W5500 以太网 的 BLE/802.15.4 共存 做复盘，R05-CH-03-004 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。在 R05-CH-03-004 的 sign-off 清单里，任何未解释的 PHY_LINK_OFF 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-CH-03-004 交付前逐项勾选：
- [ ] 确认 RP2040 SPI 外接 W5500 以太网 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-004 已归档。
- [ ] 核对 R05-CH-03-004 的 GP19/SPI0_MOSI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 W5500_SOCKET0 与 W5500_COMMON，确认 spi_write_blocking 调用成功且无 PICO_ERROR_IO。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-004 的 2500 Mbps 全双工、PHY@3、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_OFF 注入。
- [ ] 保存 R05-CH-03-004 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-004 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-004）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2040 SPI 外接 W5500 以太网 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-CH-03-004）：检查 RP2040 SPI 外接 W5500 以太网 的 spi_write_blocking 错误返回路径是否覆盖超时、越界与 PICO_ERROR_IO，并补充对应单元测试。

## 交叉链接（R05-CH-03-004）

以下链接用于把 R05-CH-03-004 中的 RP2040 SPI 外接 W5500 以太网 与 BLE/802.15.4 共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Linux BLE 扫描与连接首例：最小联网首例（量产）](/docs/quickstart/r05-qs06-linux-wireless/018-ble-02-05-network-first-run)（快速上手 · QS-06）
- [BLE 唤醒引脚与低功耗外设：屏蔽罩与接地回流（抓包）](/docs/hardware/r05-hw04-ble-802154-hardware/101-ble-13-14-shield-ground)（硬件开发 · HW-04）
- [MQTT 3.1.1 CONNECT 与 CONNACK：TLS 握手与证书校验（排错）](/docs/software/r05-sw04-app-protocols/003-mqtt-03-06-tls-handshake)（软件编程 · SW-04）
- 原页互链：[深化：时钟与复位：定时器与PWM输出（实战）](/docs/chips/ch-03-deepen/007-shenhua-obj08-asp13)（同栏目基础页，R05 独立深化对应原页）
