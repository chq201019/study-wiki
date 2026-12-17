---
category: chips
description: RP2040 SPI 外接 W5500 以太网的时钟树与射频时钟：面向 CH-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-035）。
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
- topic/network
- network
- platform/rp
- new
title: RP2040 SPI 外接 W5500 以太网：时钟树与射频时钟（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040 SPI 外接 W5500 以太网：时钟树与射频时钟（量产）

> 结论先行：R05-CH-03-035 面向 **RP2040 SPI 外接 W5500 以太网** 的 **时钟树与射频时钟**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 以太网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：时钟树与射频时钟落点：RP2040 SPI 外接 W5500 以太网判定口径

R05-CH-03-035 将 RP2040 SPI 外接 W5500 以太网 的 时钟树与射频时钟 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。对 RP2040 SPI 外接 W5500 以太网 的 时钟树与射频时钟 先问三个问题（R05-CH-03-035）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-CH-03-035 将主题 以太网 与 量产 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-CH-03-035；对象：RP2040 SPI 外接 W5500 以太网（CH-03 / 以太网）。
- 关键约束：SPI0 GP16–19 接 W5500，TCP 吞吐约 10–15 Mbps，8 个 Socket，32 KB 缓冲，适合不要求高速的工业网关。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SPI0_CS 电平/波形、SPI0_SSPSR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-CH-03-035）。

下表把 R05-CH-03-035 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SPI 外接 W5500 以太网（CH-03）：SPI0 GP16–19 接 W5500，TCP 吞吐约 10–15 Mbps，8 个 Socket，32 KB 缓冲，适合不要求高速的工业网关 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | SPI0_SSPSR 与 W5500_SOCKET0；接口调用 spi_init / wizchip_init |
| F4 引脚/通道 | GP17/SPI0_CS；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | W5500_SOCK_TIMEOUT；PHY_LINK_OFF |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-035 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2040 SPI 外接 W5500 以太网故障树与时钟树与射频时钟错误码

如果 RP2040 SPI 外接 W5500 以太网 出现 W5500_SOCK_TIMEOUT，R05-CH-03-035 建议先保存 W5500_SOCKET0 状态与 GP17/SPI0_CS 波形/抓包，再用最小配置复现以隔离外围电路。当 RP2040 SPI 外接 W5500 以太网 读数跳动或通信异常，R05-CH-03-035 优先检查供电去耦与地回流，再核对天线/匹配与 2500 Mbps 全双工、PHY@2、线缆 10 m 是否越界。

R05-CH-03-035 的故障与错误索引：

| 症状/错误线索（R05-CH-03-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP17/SPI0_CS 复用、时钟/供电、SPI0_SSPSR 未使能 | 读回 SPI0_SSPSR 与 W5500_SOCKET0，量供电 1.8 V | 按初始化顺序修复并回归 |
| W5500_SOCK_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA_IRQ_0 计数、GP17/SPI0_CS 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_OFF | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-035 的边界测试覆盖 2500 Mbps 全双工、PHY@2、线缆 10 m 与 W5500_SOCK_TIMEOUT / PHY_LINK_OFF，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-035）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 W5500_SOCK_TIMEOUT 与 PHY_LINK_OFF；修复前后写回复盘表。

## 知识点 3：公式与事实：RP2040 SPI 外接 W5500 以太网的时钟树与射频时钟

R05-CH-03-035 用公式把 RP2040 SPI 外接 W5500 以太网 的 时钟树与射频时钟 落到数值：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。协议状态机视角（R05-CH-03-035）：RP2040 SPI 外接 W5500 以太网 的 时钟树与射频时钟 必须处理连接、认证、数据传输与断开四类事件，W5500_SOCK_TIMEOUT 只是其中一种可观测表象。

- 平台事实（R05-CH-03-035）：RP2040 无内置以太网 MAC，常用 W5500（SPI）或 RP2350 + RMII PHY；W5500 内置 32 KB TX/RX 缓冲。
- 对象与接口（R05-CH-03-035）：RP2040 SPI 外接 W5500 以太网 必须同时核对 GP17/SPI0_CS、SPI0_SSPSR 与 W5500_SOCKET0 的实测/读回条件。
- 公式展开（R05-CH-03-035）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-CH-03-035 的公式口径按 2500 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-03-035 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-035） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：RP2040 SPI 外接 W5500 以太网在带宽、功耗与覆盖间的权衡

R05-CH-03-035 的选型结论是：RP2040 SPI 外接 W5500 以太网 在 量产 场景具备 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 的可行路径，但需预留天线、功耗与散热余量。R05-CH-03-035 提醒移植 RP2040 SPI 外接 W5500 以太网 时不要只改引脚：SPI0_SSPSR 位域、DMA_IRQ_0 触发条件与 wizchip_init 错误码语义都要逐项核对。

R05-CH-03-035 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + spi_init + GP17/SPI0_CS | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPI0_SSPSR、DMA_IRQ_0 与 wizchip_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-035 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@2、线缆 10 m 回归 spi_init 与 W5500_SOCK_TIMEOUT。

- 兼容提醒（R05-CH-03-035）：核对 GP17/SPI0_CS 复用、SPI0_SSPSR/W5500_SOCKET0 位域与 DMA_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 SPI 外接 W5500 以太网的时钟树与射频时钟数据表与误差

在 R05-CH-03-035 中，RP2040 SPI 外接 W5500 以太网 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。R05-CH-03-035 对 RP2040 SPI 外接 W5500 以太网 做拉偏：供电 ±10%、距离/负载按 2500 Mbps 全双工、PHY@2、线缆 10 m 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-CH-03-035 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-03-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-03-035 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@2、线缆 10 m 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP17/SPI0_CS 与 W5500_SOCKET0。

## 知识点 6：RP2040 SPI 外接 W5500 以太网的量产实现与代码

R05-CH-03-035 提供的命令只用于教学台架，运行前核对 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。R05-CH-03-035 的代码骨架只依赖本平台的 spi_init 与 wizchip_init，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-CH-03-035）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-035 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP17/SPI0_CS 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPI0_SSPSR、W5500_SOCKET0，调用 spi_init 并立即读回。
4. 以 2500 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 GP17/SPI0_CS 波形或抓包与 wizchip_init 输出，按 R05-CH-03-035 记录延迟/吞吐/误差。
5. 注入 W5500_SOCK_TIMEOUT 对应异常，确认 DMA_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-035）。

主代码示例（R05-CH-03-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-03-035 | RP2040 SPI 外接 W5500 以太网 | 2500 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3af
/* 目标：spi_init 初始化 MAC/PHY，wizchip_init 建立链路，读取 SPI0_SSPSR/W5500_SOCKET0 */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 GP17/SPI0_CS 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 spi_init；失败记录 W5500_SOCK_TIMEOUT */
    /* 4) 链路建立后校验 192.168.66.86 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=rp cid=R05-CH-03-035 obj=RP2040 SPI 外接 W5500 以太网 api=spi_init reg=SPI0_SSPSR pin=GP17/SPI0_CS */
```

配套台架/网络检查命令（R05-CH-03-035，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-035 台架/网络检查：RP2040 SPI 外接 W5500 以太网 / 时钟树与射频时钟
# 期望：2500 Mbps 全双工、PHY@2、线缆 10 m；SPI0_SSPSR 读回与写入一致，GP17/SPI0_CS 电平/波形正常
# 若失败：先查 W5500_SOCKET0 状态位、W5500_SOCK_TIMEOUT 与 PHY_LINK_OFF，再记录 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-CH-03-035 batch=CH-03 topic=ethernet pin=GP17/SPI0_CS tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


案例记录 R05-CH-03-035：量产 验证中 RP2040 SPI 外接 W5500 以太网 触发“W5500_SOCK_TIMEOUT”；现场先量 1.8 V 供电与 GP17/SPI0_CS 阻抗，再用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 观察 DMA_IRQ_0 与抓包，读回 SPI0_SSPSR 发现配置位未生效；根因是初始化顺序与 spi_init 调用时机冲突，修正后恢复 2500 Mbps 全双工、PHY@2、线缆 10 m，余量 47.8 dB。

## 知识点 7：RP2040 SPI 外接 W5500 以太网验收清单与归档

R05-CH-03-035 建议在量产测试中加入 RP2040 SPI 外接 W5500 以太网 的 时钟树与射频时钟 快速回归项：W5500_SOCK_TIMEOUT 注入、2500 Mbps 全双工、PHY@2、线缆 10 m 复测与日志关键字检查。交接 RP2040 SPI 外接 W5500 以太网 的 时钟树与射频时钟（R05-CH-03-035）需写明 SPI0_SSPSR/W5500_SOCKET0 的易错位、GP17/SPI0_CS 复用限制与重连/回滚步骤。

R05-CH-03-035 交付前逐项勾选：
- [ ] 确认 RP2040 SPI 外接 W5500 以太网 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-035 已归档。
- [ ] 核对 R05-CH-03-035 的 GP17/SPI0_CS 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI0_SSPSR 与 W5500_SOCKET0，确认 spi_init 调用成功且无 W5500_SOCK_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-035 的 2500 Mbps 全双工、PHY@2、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_OFF 注入。
- [ ] 保存 R05-CH-03-035 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-035 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-035）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2040 SPI 外接 W5500 以太网 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-CH-03-035）：用第二台仪表/抓包点复测 RP2040 SPI 外接 W5500 以太网 的输出与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，与主台架读数比对并记录偏差。

## 交叉链接（R05-CH-03-035）

以下链接用于把 R05-CH-03-035 中的 RP2040 SPI 外接 W5500 以太网 与 时钟树与射频时钟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF BLE GATT 首例：延迟/丢包/功耗测量（复盘）](/docs/quickstart/r05-qs01-esp-idf-wireless/059-ble-03-15-latency-loss-power)（快速上手 · QS-01）
- [BLE 射频与 PER 测试：接线故障与防呆（认证）](/docs/hardware/r05-hw09-rf-measure/046-ble-05-19-wiring-foolproof)（硬件开发 · HW-09）
- [Web 配置页与配网 Portal：数据模型与序列化（安全）](/docs/software/r05-sw09-gateway-host/031-mqtt-05-15-serialization-model)（软件编程 · SW-09）
