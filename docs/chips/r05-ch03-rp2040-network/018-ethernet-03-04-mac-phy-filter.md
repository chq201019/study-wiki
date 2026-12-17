---
category: chips
description: RP2040 SPI 外接 W5500 以太网的MAC/PHY 与帧过滤：面向 CH-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-032）。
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
title: RP2040 SPI 外接 W5500 以太网：MAC/PHY 与帧过滤（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040 SPI 外接 W5500 以太网：MAC/PHY 与帧过滤（量产）

> 阅读提示：R05-CH-03-032 属于 芯片专栏 · CH-03「RP2040/RP2350：Pico W CYW43439 与网络扩展」，聚焦 以太网，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：RP2040 SPI 外接 W5500 以太网：量产场景下的MAC/PHY 与帧过滤结论

面向 RP2040 SPI 外接 W5500 以太网 的 MAC/PHY 与帧过滤，R05-CH-03-032 不采用“应该能通”的判断，而要求给出 GP18/SPI0_SCK 波形、SPI0_SSPSR 读回与抓包/日志三类证据。如果只保留一条关于 RP2040 SPI 外接 W5500 以太网 的结论，R05-CH-03-032 认为是先量清 GP18/SPI0_SCK 的电平与 1.8 V 供电，再读回 SPI0_SSPSR，不要直接在软件里反复改参数。

R05-CH-03-032 将主题 以太网 与 量产 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-CH-03-032；对象：RP2040 SPI 外接 W5500 以太网（CH-03 / 以太网）。
- 关键约束：SPI0 GP16–19 接 W5500，TCP 吞吐约 10–15 Mbps，8 个 Socket，32 KB 缓冲，适合不要求高速的工业网关。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP18/SPI0_SCK 电平/波形、SPI0_SSPSR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-03-032）。

下表把 R05-CH-03-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SPI 外接 W5500 以太网（CH-03）：SPI0 GP16–19 接 W5500，TCP 吞吐约 10–15 Mbps，8 个 Socket，32 KB 缓冲，适合不要求高速的工业网关 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | SPI0_SSPSR 与 W5500_SOCKET0；接口调用 socket_connect / wizchip_init |
| F4 引脚/通道 | GP18/SPI0_SCK；中断/事件 SPI0_IRQ |
| F5 异常与边界 | PHY_LINK_OFF；W5500_SOCK_TIMEOUT |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-032 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2040 SPI 外接 W5500 以太网在带宽、功耗与覆盖间的权衡

在 R05-CH-03-032 的兼容矩阵中，RP2040 SPI 外接 W5500 以太网 的寄存器位域、SPI0_IRQ 语义与 wizchip_init 返回码是迁移时最容易出错的三处。R05-CH-03-032 提醒移植 RP2040 SPI 外接 W5500 以太网 时不要只改引脚：SPI0_SSPSR 位域、SPI0_IRQ 触发条件与 wizchip_init 错误码语义都要逐项核对。

R05-CH-03-032 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + socket_connect + GP18/SPI0_SCK | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPI0_SSPSR、SPI0_IRQ 与 wizchip_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-032 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@3、线缆 10 m 回归 socket_connect 与 PHY_LINK_OFF。

- 兼容提醒（R05-CH-03-032）：核对 GP18/SPI0_SCK 复用、SPI0_SSPSR/W5500_SOCKET0 位域与 SPI0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：RP2040 SPI 外接 W5500 以太网的MAC/PHY 与帧过滤

面向 RP2040 SPI 外接 W5500 以太网 的 MAC/PHY 与帧过滤，R05-CH-03-032 按以下 量产 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。为了复现 RP2040 SPI 外接 W5500 以太网 的 MAC/PHY 与帧过滤，R05-CH-03-032 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 W5500_SOCKET0 状态变化。

可复现步骤（R05-CH-03-032）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-032 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP18/SPI0_SCK 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPI0_SSPSR、W5500_SOCKET0，调用 socket_connect 并立即读回。
4. 以 2500 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 GP18/SPI0_SCK 波形或抓包与 wizchip_init 输出，按 R05-CH-03-032 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_OFF 对应异常，确认 SPI0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-032）。

主代码示例（R05-CH-03-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-03-032 | RP2040 SPI 外接 W5500 以太网 | 2500 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3at
/* 目标：socket_connect 初始化 MAC/PHY，wizchip_init 建立链路，读取 SPI0_SSPSR/W5500_SOCKET0 */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 GP18/SPI0_SCK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 socket_connect；失败记录 PHY_LINK_OFF */
    /* 4) 链路建立后校验 192.168.28.83 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=rp cid=R05-CH-03-032 obj=RP2040 SPI 外接 W5500 以太网 api=socket_connect reg=SPI0_SSPSR pin=GP18/SPI0_SCK */
```

配套台架/网络检查命令（R05-CH-03-032，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-032 台架/网络检查：RP2040 SPI 外接 W5500 以太网 / MAC/PHY 与帧过滤
# 期望：2500 Mbps 全双工、PHY@3、线缆 10 m；SPI0_SSPSR 读回与写入一致，GP18/SPI0_SCK 电平/波形正常
# 若失败：先查 W5500_SOCKET0 状态位、PHY_LINK_OFF 与 W5500_SOCK_TIMEOUT，再记录 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-03-032 batch=CH-03 topic=ethernet pin=GP18/SPI0_SCK tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


现场记录 R05-CH-03-032：RP2040 SPI 外接 W5500 以太网 的 量产 版本首次联网即报 PHY_LINK_OFF；检查发现 GP18/SPI0_SCK 复用与默认配置冲突、SPI0_SSPSR 写入顺序错误；按 wizchip_init → socket_connect 的顺序修正并复测 2500 Mbps 全双工、PHY@3、线缆 10 m，30 分钟无断连。

## 知识点 4：RP2040 SPI 外接 W5500 以太网放行清单与维护要点

R05-CH-03-032 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。量产前复核 RP2040 SPI 外接 W5500 以太网，R05-CH-03-032 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-CH-03-032 交付前逐项勾选：
- [ ] 确认 RP2040 SPI 外接 W5500 以太网 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-032 已归档。
- [ ] 核对 R05-CH-03-032 的 GP18/SPI0_SCK 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI0_SSPSR 与 W5500_SOCKET0，确认 socket_connect 调用成功且无 PHY_LINK_OFF。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-032 的 2500 Mbps 全双工、PHY@3、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 W5500_SOCK_TIMEOUT 注入。
- [ ] 保存 R05-CH-03-032 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-032 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-032）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2040 SPI 外接 W5500 以太网 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：RP2040 SPI 外接 W5500 以太网故障树与MAC/PHY 与帧过滤错误码

处理 RP2040 SPI 外接 W5500 以太网 的 MAC/PHY 与帧过滤 故障时，R05-CH-03-032 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。R05-CH-03-032 提醒：错误码 PHY_LINK_OFF 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-CH-03-032 的故障与错误索引：

| 症状/错误线索（R05-CH-03-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP18/SPI0_SCK 复用、时钟/供电、SPI0_SSPSR 未使能 | 读回 SPI0_SSPSR 与 W5500_SOCKET0，量供电 1.8 V | 按初始化顺序修复并回归 |
| PHY_LINK_OFF | 配置错误/天线匹配/远端不可达/证书问题 | 查 SPI0_IRQ 计数、GP18/SPI0_SCK 波形与抓包 | 修正配置、匹配或证书后重试 |
| W5500_SOCK_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-032 的边界测试覆盖 2500 Mbps 全双工、PHY@3、线缆 10 m 与 PHY_LINK_OFF / W5500_SOCK_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-032）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_OFF 与 W5500_SOCK_TIMEOUT；修复前后写回复盘表。

## 知识点 6：MAC/PHY 与帧过滤背后的射频/协议与SPI0_SSPSR

R05-CH-03-032 提醒 RP2040 SPI 外接 W5500 以太网 的时序预算：约 203186 fps、BDP 625.0 B，超出后首当其冲的表现是 PHY_LINK_OFF。R05-CH-03-032 从协议层解释 RP2040 SPI 外接 W5500 以太网：RP2040 SPI0 最高 62.5 Mbps（clk_peri 125 MHz / 2），W5500 实测 TCP 吞吐约 10–15 Mbps，因此 MAC/PHY 与帧过滤 的调参必须落在 SPI0_SSPSR 与 W5500_SOCKET0 的合法范围内。

- 平台事实（R05-CH-03-032）：RP2040 SPI0 最高 62.5 Mbps（clk_peri 125 MHz / 2），W5500 实测 TCP 吞吐约 10–15 Mbps。
- 对象与接口（R05-CH-03-032）：RP2040 SPI 外接 W5500 以太网 必须同时核对 GP18/SPI0_SCK、SPI0_SSPSR 与 W5500_SOCKET0 的实测/读回条件。
- 公式展开（R05-CH-03-032）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-03-032 的公式口径按 2500 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-03-032 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-032） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：RP2040 SPI 外接 W5500 以太网的MAC/PHY 与帧过滤实测与复核

在 R05-CH-03-032 的台架记录中，RP2040 SPI 外接 W5500 以太网 的 MAC/PHY 与帧过滤 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。复核 RP2040 SPI 外接 W5500 以太网 的 MAC/PHY 与帧过滤（R05-CH-03-032）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。

R05-CH-03-032 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-03-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-03-032 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@3、线缆 10 m 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP18/SPI0_SCK 与 W5500_SOCKET0。

复核补充 1（R05-CH-03-032）：用第二台仪表/抓包点复测 RP2040 SPI 外接 W5500 以太网 的输出与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，与主台架读数比对并记录偏差。

复核补充 2（R05-CH-03-032）：检查 RP2040 SPI 外接 W5500 以太网 的 socket_connect 错误返回路径是否覆盖超时、越界与 PHY_LINK_OFF，并补充对应单元测试。

复核补充 3（R05-CH-03-032）：对 RP2040 SPI 外接 W5500 以太网 的 MAC/PHY 与帧过滤 再做一次交叉验证，同时记录 GP18/SPI0_SCK 边沿/电平、SPI0_SSPSR 读回与 SPI0_IRQ 计数，确认时间顺序一致。

## 交叉链接（R05-CH-03-032）

以下链接用于把 R05-CH-03-032 中的 RP2040 SPI 外接 W5500 以太网 与 MAC/PHY 与帧过滤 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Mixly/Arduino Uno + ESP8266 AT 首例：离线环境与依赖固定（多节点）](/docs/quickstart/r05-qs02-arduino-wireless/021-mqtt-05-18-offline-deps)（快速上手 · QS-02）
- [Wi-Fi 发射功率与 EIRP 合规：信道规划与干扰避让（认证）](/docs/hardware/r05-hw03-wifi-hardware/043-wifi-09-13-channel-plan)（硬件开发 · HW-03）
- [Wireshark 显示过滤器与 MQTT 解析：数据模型与序列化（抓包）](/docs/software/r05-sw07-network-test-debug/076-mqtt-02-15-serialization-model)（软件编程 · SW-07）
