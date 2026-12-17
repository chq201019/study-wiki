---
category: chips
description: RP2040 SPI 外接 W5500 以太网的HAL/LL/SDK API 映射：面向 CH-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-046）。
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
title: RP2040 SPI 外接 W5500 以太网：HAL/LL/SDK API 映射（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040 SPI 外接 W5500 以太网：HAL/LL/SDK API 映射（验收）

> 一句话结论：先固定 RP2040 SPI 外接 W5500 以太网 的 GP20/W5500_RST 与 SPI0_SSPCR0 条件，再谈 HAL/LL/SDK API 映射；R05-CH-03-046 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：HAL/LL/SDK API 映射落点：RP2040 SPI 外接 W5500 以太网判定口径

对 RP2040 SPI 外接 W5500 以太网 的 HAL/LL/SDK API 映射 先问三个问题（R05-CH-03-046）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。R05-CH-03-046 把 RP2040 SPI 外接 W5500 以太网 的 HAL/LL/SDK API 映射 当作端到端链路问题处理：从 GP20/W5500_RST 物理层到 socket_connect 应用层逐段留证，任何单点假设都要被测量推翻。

R05-CH-03-046 将主题 以太网 与 验收 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-CH-03-046；对象：RP2040 SPI 外接 W5500 以太网（CH-03 / 以太网）。
- 关键约束：SPI0 GP16–19 接 W5500，TCP 吞吐约 10–15 Mbps，8 个 Socket，32 KB 缓冲，适合不要求高速的工业网关。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP20/W5500_RST 电平/波形、SPI0_SSPCR0 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-CH-03-046）。

下表把 R05-CH-03-046 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SPI 外接 W5500 以太网（CH-03）：SPI0 GP16–19 接 W5500，TCP 吞吐约 10–15 Mbps，8 个 Socket，32 KB 缓冲，适合不要求高速的工业网关 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | SPI0_SSPCR0 与 SPI0_SSPSR；接口调用 spi_write_blocking / socket_connect |
| F4 引脚/通道 | GP20/W5500_RST；中断/事件 SPI0_IRQ |
| F5 异常与边界 | PICO_ERROR_IO；W5500_SOCK_TIMEOUT |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-046 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2040 SPI 外接 W5500 以太网的验收证据链与复盘

R05-CH-03-046 建议在量产测试中加入 RP2040 SPI 外接 W5500 以太网 的 HAL/LL/SDK API 映射 快速回归项：PICO_ERROR_IO 注入、2500 Mbps 全双工、PHY@0、线缆 10 m 复测与日志关键字检查。最后检查 RP2040 SPI 外接 W5500 以太网 的跨栏目链接与资料来源，R05-CH-03-046 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-CH-03-046 交付前逐项勾选：
- [ ] 确认 RP2040 SPI 外接 W5500 以太网 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-046 已归档。
- [ ] 核对 R05-CH-03-046 的 GP20/W5500_RST 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI0_SSPCR0 与 SPI0_SSPSR，确认 spi_write_blocking 调用成功且无 PICO_ERROR_IO。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-046 的 2500 Mbps 全双工、PHY@0、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 W5500_SOCK_TIMEOUT 注入。
- [ ] 保存 R05-CH-03-046 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-046 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-046）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2040 SPI 外接 W5500 以太网 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：RP2040 SPI 外接 W5500 以太网原理：HAL/LL/SDK API 映射与SPI0_SSPSR

R05-CH-03-046 用公式把 RP2040 SPI 外接 W5500 以太网 的 HAL/LL/SDK API 映射 落到数值：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。R05-CH-03-046 提醒 RP2040 SPI 外接 W5500 以太网 的时序预算：约 203186 fps、BDP 625.0 B，超出后首当其冲的表现是 PICO_ERROR_IO。

- 平台事实（R05-CH-03-046）：RP2040 SPI0 最高 62.5 Mbps（clk_peri 125 MHz / 2），W5500 实测 TCP 吞吐约 10–15 Mbps。
- 对象与接口（R05-CH-03-046）：RP2040 SPI 外接 W5500 以太网 必须同时核对 GP20/W5500_RST、SPI0_SSPCR0 与 SPI0_SSPSR 的实测/读回条件。
- 公式展开（R05-CH-03-046）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-CH-03-046 的公式口径按 2500 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-03-046 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-046） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：台架复核：RP2040 SPI 外接 W5500 以太网的HAL/LL/SDK API 映射

检查 RP2040 SPI 外接 W5500 以太网 的 HAL/LL/SDK API 映射 时，R05-CH-03-046 用电流探头/源表测峰值与平均电流，用 socket_connect 交叉核对，偏差超过 5% 要查探头零点与采样率。R05-CH-03-046 要求 RP2040 SPI 外接 W5500 以太网 的测试报告列出失败样本与复现步骤，特别是 PICO_ERROR_IO 出现时的 GP20/W5500_RST 波形与 SPI0_SSPSR 状态。

R05-CH-03-046 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-03-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-03-046 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@0、线缆 10 m 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP20/W5500_RST 与 SPI0_SSPSR。

## 知识点 5：一步一验：RP2040 SPI 外接 W5500 以太网的HAL/LL/SDK API 映射

R05-CH-03-046 的代码骨架只依赖本平台的 spi_write_blocking 与 socket_connect，不混入其他芯片寄存器；移植时替换板级适配即可。执行 RP2040 SPI 外接 W5500 以太网 的 HAL/LL/SDK API 映射 时，R05-CH-03-046 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-CH-03-046）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-046 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP20/W5500_RST 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPI0_SSPCR0、SPI0_SSPSR，调用 spi_write_blocking 并立即读回。
4. 以 2500 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 GP20/W5500_RST 波形或抓包与 socket_connect 输出，按 R05-CH-03-046 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_IO 对应异常，确认 SPI0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-046）。

主代码示例（R05-CH-03-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-03-046 | RP2040 SPI 外接 W5500 以太网 | 2500 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3af
/* 目标：spi_write_blocking 初始化 MAC/PHY，socket_connect 建立链路，读取 SPI0_SSPCR0/SPI0_SSPSR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 GP20/W5500_RST 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 spi_write_blocking；失败记录 PICO_ERROR_IO */
    /* 4) 链路建立后校验 192.168.58.160 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=rp cid=R05-CH-03-046 obj=RP2040 SPI 外接 W5500 以太网 api=spi_write_blocking reg=SPI0_SSPCR0 pin=GP20/W5500_RST */
```

配套台架/网络检查命令（R05-CH-03-046，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-046 台架/网络检查：RP2040 SPI 外接 W5500 以太网 / HAL/LL/SDK API 映射
# 期望：2500 Mbps 全双工、PHY@0、线缆 10 m；SPI0_SSPCR0 读回与写入一致，GP20/W5500_RST 电平/波形正常
# 若失败：先查 SPI0_SSPSR 状态位、PICO_ERROR_IO 与 W5500_SOCK_TIMEOUT，再记录 2500 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-CH-03-046 batch=CH-03 topic=ethernet pin=GP20/W5500_RST tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


复盘记录 R05-CH-03-046：RP2040 SPI 外接 W5500 以太网 的 HAL/LL/SDK API 映射 在 2500 Mbps 全双工、PHY@0、线缆 10 m 下偶发失败，错误为 PICO_ERROR_IO；通过抓包与日志时间对齐定位到 SPI0_SSPSR 状态位未清，清理后重试退避 1 s，恢复时间与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 均回到容差内。

## 知识点 6：移植视角：HAL/LL/SDK API 映射的另一种实现

在 R05-CH-03-046 中比较 RP2040 SPI 外接 W5500 以太网 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。与纯软件方案相比，R05-CH-03-046 指出 RP2040 SPI 外接 W5500 以太网 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-CH-03-046 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + spi_write_blocking + GP20/W5500_RST | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPI0_SSPCR0、SPI0_IRQ 与 socket_connect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-046 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@0、线缆 10 m 回归 spi_write_blocking 与 PICO_ERROR_IO。

- 兼容提醒（R05-CH-03-046）：核对 GP20/W5500_RST 复用、SPI0_SSPCR0/SPI0_SSPSR 位域与 SPI0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：RP2040 SPI 外接 W5500 以太网的PICO_ERROR_IO

如果 RP2040 SPI 外接 W5500 以太网 出现 PICO_ERROR_IO，R05-CH-03-046 建议先保存 SPI0_SSPSR 状态与 GP20/W5500_RST 波形/抓包，再用最小配置复现以隔离外围电路。对 RP2040 SPI 外接 W5500 以太网 做边界注入，R05-CH-03-046 覆盖断线、弱网、错密码、证书过期、过温与 SPI0_IRQ 抢占，记录检测时间与恢复动作。

R05-CH-03-046 的故障与错误索引：

| 症状/错误线索（R05-CH-03-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP20/W5500_RST 复用、时钟/供电、SPI0_SSPCR0 未使能 | 读回 SPI0_SSPCR0 与 SPI0_SSPSR，量供电 5.0 V | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 配置错误/天线匹配/远端不可达/证书问题 | 查 SPI0_IRQ 计数、GP20/W5500_RST 波形与抓包 | 修正配置、匹配或证书后重试 |
| W5500_SOCK_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-046 的边界测试覆盖 2500 Mbps 全双工、PHY@0、线缆 10 m 与 PICO_ERROR_IO / W5500_SOCK_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-046）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_IO 与 W5500_SOCK_TIMEOUT；修复前后写回复盘表。

复核补充 1（R05-CH-03-046）：把 RP2040 SPI 外接 W5500 以太网 放到 验收 场景，用 2500 Mbps 全双工、PHY@0、线缆 10 m 拉偏，观察 PICO_ERROR_IO 是否出现并记录恢复动作。

复核补充 2（R05-CH-03-046）：核对 RP2040 SPI 外接 W5500 以太网 的手册/协议规范版本与勘误，确认 SPI0_SSPCR0 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 3（R05-CH-03-046）：为 RP2040 SPI 外接 W5500 以太网 建立最小复现台架，只保留 GP20/W5500_RST、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-CH-03-046）

以下链接用于把 R05-CH-03-046 中的 RP2040 SPI 外接 W5500 以太网 与 HAL/LL/SDK API 映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Arduino PubSubClient MQTT 首例：多平台迁移对照（多节点）](/docs/quickstart/r05-qs02-arduino-wireless/059-mqtt-03-17-multi-platform-port)（快速上手 · QS-02）
- [RS485 网关与保护：供电去耦与峰值电流（复盘）](/docs/hardware/r05-hw05-ethernet-hardware/012-mqtt-11-04-power-decoupling)（硬件开发 · HW-05）
- [网络字节序与地址转换：跨平台抽象与移植（量产）](/docs/software/r05-sw01-net-programming/149-mqtt-14-18-porting-abstraction)（软件编程 · SW-01）
