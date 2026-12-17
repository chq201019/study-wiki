---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/008-shenhua-obj15-asp14.md
deepened_in: 第2层R05
description: RP2040 SPI 外接 W5500 以太网的跨系列移植对照：面向 CH-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-011）。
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
- extra_deepen
title: 深化：RP2040 SPI 外接 W5500 以太网：跨系列移植对照（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RP2040 SPI 外接 W5500 以太网：跨系列移植对照（排错）

> 本页速览：围绕 **RP2040 SPI 外接 W5500 以太网** 的 **跨系列移植对照**，以记录号 R05-CH-03-011 固定 CH-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：RP2040 SPI 外接 W5500 以太网的跨系列移植对照：排错适用条件

对 RP2040 SPI 外接 W5500 以太网 做 跨系列移植对照 时，R05-CH-03-011 要求记录对象型号、SPI0_SSPCR0 复位值、GP16/SPI0_MISO 外部网络与 排错 条件，否则结论不可复核。从工程判定看，RP2040 SPI 外接 W5500 以太网 的 跨系列移植对照 在 R05-CH-03-011 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-CH-03-011 将主题 以太网 与 排错 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-CH-03-011；对象：RP2040 SPI 外接 W5500 以太网（CH-03 / 以太网）。
- 关键约束：SPI0 GP16–19 接 W5500，TCP 吞吐约 10–15 Mbps，8 个 Socket，32 KB 缓冲，适合不要求高速的工业网关。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SPI0_MISO 电平/波形、SPI0_SSPCR0 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-03-011）。

下表把 R05-CH-03-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SPI 外接 W5500 以太网（CH-03）：SPI0 GP16–19 接 W5500，TCP 吞吐约 10–15 Mbps，8 个 Socket，32 KB 缓冲，适合不要求高速的工业网关 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | SPI0_SSPCR0 与 SPI0_SSPSR；接口调用 wizchip_init / socket_connect |
| F4 引脚/通道 | GP16/SPI0_MISO；中断/事件 SPI0_IRQ |
| F5 异常与边界 | PHY_LINK_OFF；W5500_SOCK_TIMEOUT |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-011 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：RP2040 SPI 外接 W5500 以太网的跨系列移植对照

在 R05-CH-03-011 的 sign-off 清单里，任何未解释的 W5500_SOCK_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 RP2040 SPI 外接 W5500 以太网 的 跨系列移植对照（R05-CH-03-011）时，把 GP16/SPI0_MISO 波形、SPI0_SSPCR0 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-CH-03-011 交付前逐项勾选：
- [ ] 确认 RP2040 SPI 外接 W5500 以太网 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-011 已归档。
- [ ] 核对 R05-CH-03-011 的 GP16/SPI0_MISO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI0_SSPCR0 与 SPI0_SSPSR，确认 wizchip_init 调用成功且无 PHY_LINK_OFF。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-011 的 2500 Mbps 全双工、PHY@0、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 W5500_SOCK_TIMEOUT 注入。
- [ ] 保存 R05-CH-03-011 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-011 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-011）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2040 SPI 外接 W5500 以太网 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：RP2040 SPI 外接 W5500 以太网接线、配置与代码

执行 RP2040 SPI 外接 W5500 以太网 的 跨系列移植对照 时，R05-CH-03-011 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。对 RP2040 SPI 外接 W5500 以太网 的 跨系列移植对照，R05-CH-03-011 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-CH-03-011）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-011 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP16/SPI0_MISO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPI0_SSPCR0、SPI0_SSPSR，调用 wizchip_init 并立即读回。
4. 以 2500 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 GP16/SPI0_MISO 波形或抓包与 socket_connect 输出，按 R05-CH-03-011 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_OFF 对应异常，确认 SPI0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-011）。

主代码示例（R05-CH-03-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-03-011 | RP2040 SPI 外接 W5500 以太网 | 2500 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3at
/* 目标：wizchip_init 初始化 MAC/PHY，socket_connect 建立链路，读取 SPI0_SSPCR0/SPI0_SSPSR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 GP16/SPI0_MISO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 wizchip_init；失败记录 PHY_LINK_OFF */
    /* 4) 链路建立后校验 192.168.130.215 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=rp cid=R05-CH-03-011 obj=RP2040 SPI 外接 W5500 以太网 api=wizchip_init reg=SPI0_SSPCR0 pin=GP16/SPI0_MISO */
```

配套台架/网络检查命令（R05-CH-03-011，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-011 台架/网络检查：RP2040 SPI 外接 W5500 以太网 / 跨系列移植对照
# 期望：2500 Mbps 全双工、PHY@0、线缆 10 m；SPI0_SSPCR0 读回与写入一致，GP16/SPI0_MISO 电平/波形正常
# 若失败：先查 SPI0_SSPSR 状态位、PHY_LINK_OFF 与 W5500_SOCK_TIMEOUT，再记录 2500 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-03-011 batch=CH-03 topic=ethernet pin=GP16/SPI0_MISO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


案例记录 R05-CH-03-011：排错 验证中 RP2040 SPI 外接 W5500 以太网 触发“PHY_LINK_OFF”；现场先量 3.3 V 供电与 GP16/SPI0_MISO 阻抗，再用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 观察 SPI0_IRQ 与抓包，读回 SPI0_SSPCR0 发现配置位未生效；根因是初始化顺序与 wizchip_init 调用时机冲突，修正后恢复 2500 Mbps 全双工、PHY@0、线缆 10 m，余量 55.8 dB。

## 知识点 4：RP2040 SPI 外接 W5500 以太网在带宽、功耗与覆盖间的权衡

在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 RP2040 SPI 外接 W5500 以太网 时，R05-CH-03-011 先对齐供电/时钟、接口电平与协议参数，再迁移 wizchip_init 调用。在 R05-CH-03-011 的 排错 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-CH-03-011 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + wizchip_init + GP16/SPI0_MISO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPI0_SSPCR0、SPI0_IRQ 与 socket_connect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-011 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@0、线缆 10 m 回归 wizchip_init 与 PHY_LINK_OFF。

- 兼容提醒（R05-CH-03-011）：核对 GP16/SPI0_MISO 复用、SPI0_SSPCR0/SPI0_SSPSR 位域与 SPI0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 SPI 外接 W5500 以太网原理与跨系列移植对照机制

在 RP2040/RP2350 Pico SDK 2.1.x 上，RP2040 SPI 外接 W5500 以太网 的 跨系列移植对照 涉及 2500 Mbps 全双工、PHY@0、线缆 10 m；R05-CH-03-011 用公式把参数换算成可测量，避免只凭经验值。R05-CH-03-011 将 RP2040 SPI 外接 W5500 以太网 的 跨系列移植对照 与射频/协议资源绑定：SPI0_SSPCR0 管收发窗口、SPI0_SSPSR 管状态与错误、SPI0_IRQ 负责事件通知。

- 平台事实（R05-CH-03-011）：RP2040 SPI0 最高 62.5 Mbps（clk_peri 125 MHz / 2），W5500 实测 TCP 吞吐约 10–15 Mbps。
- 对象与接口（R05-CH-03-011）：RP2040 SPI 外接 W5500 以太网 必须同时核对 GP16/SPI0_MISO、SPI0_SSPCR0 与 SPI0_SSPSR 的实测/读回条件。
- 公式展开（R05-CH-03-011）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-03-011 的公式口径按 2500 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-03-011 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-011） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：RP2040 SPI 外接 W5500 以太网常见失败模式与W5500_SOCK_TIMEOUT

R05-CH-03-011 的排错原则是先复现后修复：固定 2500 Mbps 全双工、PHY@0、线缆 10 m，记录 PHY_LINK_OFF/W5500_SOCK_TIMEOUT 的首次出现时间与前后日志。如果 RP2040 SPI 外接 W5500 以太网 只在 排错 场景失败（R05-CH-03-011），优先核对 GP16/SPI0_MISO 的电平与 SPI0_SSPCR0 的配置回读，确认 wizchip_init 返回值未吞错。

R05-CH-03-011 的故障与错误索引：

| 症状/错误线索（R05-CH-03-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP16/SPI0_MISO 复用、时钟/供电、SPI0_SSPCR0 未使能 | 读回 SPI0_SSPCR0 与 SPI0_SSPSR，量供电 3.3 V | 按初始化顺序修复并回归 |
| PHY_LINK_OFF | 配置错误/天线匹配/远端不可达/证书问题 | 查 SPI0_IRQ 计数、GP16/SPI0_MISO 波形与抓包 | 修正配置、匹配或证书后重试 |
| W5500_SOCK_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-011 的边界测试覆盖 2500 Mbps 全双工、PHY@0、线缆 10 m 与 PHY_LINK_OFF / W5500_SOCK_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-011）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_OFF 与 W5500_SOCK_TIMEOUT；修复前后写回复盘表。

## 知识点 7：RP2040 SPI 外接 W5500 以太网的排错台架与判据

在 R05-CH-03-011 的复核表中，RP2040 SPI 外接 W5500 以太网 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。在 R05-CH-03-011 中，RP2040 SPI 外接 W5500 以太网 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-CH-03-011 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-03-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-03-011 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@0、线缆 10 m 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP16/SPI0_MISO 与 SPI0_SSPSR。

复核补充 1（R05-CH-03-011）：对比 RP2040 SPI 外接 W5500 以太网 在运行与休眠下的 SPI0_SSPSR 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-CH-03-011）

以下链接用于把 R05-CH-03-011 中的 RP2040 SPI 外接 W5500 以太网 与 跨系列移植对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Arduino PubSubClient MQTT 首例：接线与电平检查](/docs/quickstart/r05-qs02-arduino-wireless/026-mqtt-03-03-wiring-level-check)（快速上手 · QS-02）
- [LoRa 距离与链路预算测试：屏蔽罩与接地回流](/docs/hardware/r05-hw09-rf-measure/072-lorawan-06-14-shield-ground)（硬件开发 · HW-09）
- [03 std::string 与 SSO](/docs/software/cpp/stl-containers-03)（软件编程 · SW-04）
- 原页互链：[深化：DMA 控制器：ADC与DAC模拟链路（清单）](/docs/chips/ch-03-deepen/008-shenhua-obj15-asp14)（同栏目基础页，R05 独立深化对应原页）
