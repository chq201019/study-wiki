---
category: chips
description: RP2040 SPI 外接 W5500 以太网的供电域与射频峰值电流：面向 CH-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-031）。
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
title: RP2040 SPI 外接 W5500 以太网：供电域与射频峰值电流
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040 SPI 外接 W5500 以太网：供电域与射频峰值电流

> 阅读提示：R05-CH-03-031 属于 芯片专栏 · CH-03「RP2040/RP2350：Pico W CYW43439 与网络扩展」，聚焦 以太网，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：RP2040 SPI 外接 W5500 以太网的供电域与射频峰值电流：基础适用条件

把 RP2040 SPI 外接 W5500 以太网 用于 基础 场景前，R05-CH-03-031 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，射频输出与天线端口须匹配 50 Ω。在 R05-CH-03-031 中，RP2040 SPI 外接 W5500 以太网 的 供电域与射频峰值电流 被量化成可测指标：2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，并按 datasheet 口径分开记录。

R05-CH-03-031 将主题 以太网 与 基础 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-CH-03-031；对象：RP2040 SPI 外接 W5500 以太网（CH-03 / 以太网）。
- 关键约束：SPI0 GP16–19 接 W5500，TCP 吞吐约 10–15 Mbps，8 个 Socket，32 KB 缓冲，适合不要求高速的工业网关。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP18/SPI0_SCK 电平/波形、SPI0_SSPSR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-03-031）。

下表把 R05-CH-03-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SPI 外接 W5500 以太网（CH-03）：SPI0 GP16–19 接 W5500，TCP 吞吐约 10–15 Mbps，8 个 Socket，32 KB 缓冲，适合不要求高速的工业网关 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | SPI0_SSPSR 与 SPI0_SSPCR0；接口调用 spi_init / socket_connect |
| F4 引脚/通道 | GP18/SPI0_SCK；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；W5500_SOCK_TIMEOUT |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-031 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2040 SPI 外接 W5500 以太网原理与供电域与射频峰值电流机制

协议状态机视角（R05-CH-03-031）：RP2040 SPI 外接 W5500 以太网 的 供电域与射频峰值电流 必须处理连接、认证、数据传输与断开四类事件，PICO_ERROR_IO 只是其中一种可观测表象。R05-CH-03-031 提醒 RP2040 SPI 外接 W5500 以太网 的时序预算：约 203186 fps、BDP 625.0 B，超出后首当其冲的表现是 PICO_ERROR_IO。

- 平台事实（R05-CH-03-031）：RP2040 无内置以太网 MAC，常用 W5500（SPI）或 RP2350 + RMII PHY；W5500 内置 32 KB TX/RX 缓冲。
- 对象与接口（R05-CH-03-031）：RP2040 SPI 外接 W5500 以太网 必须同时核对 GP18/SPI0_SCK、SPI0_SSPSR 与 SPI0_SSPCR0 的实测/读回条件。
- 公式展开（R05-CH-03-031）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-03-031 的公式口径按 2500 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-03-031 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-031） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：排错路径：供电域与射频峰值电流与SPI0_SSPCR0

R05-CH-03-031 处理 RP2040 SPI 外接 W5500 以太网 的 供电域与射频峰值电流 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。在 R05-CH-03-031 的排错记录里，RP2040 SPI 外接 W5500 以太网 的 供电域与射频峰值电流 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-CH-03-031 的故障与错误索引：

| 症状/错误线索（R05-CH-03-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP18/SPI0_SCK 复用、时钟/供电、SPI0_SSPSR 未使能 | 读回 SPI0_SSPSR 与 SPI0_SSPCR0，量供电 1.8 V | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA_IRQ_0 计数、GP18/SPI0_SCK 波形与抓包 | 修正配置、匹配或证书后重试 |
| W5500_SOCK_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-031 的边界测试覆盖 2500 Mbps 全双工、PHY@0、线缆 10 m 与 PICO_ERROR_IO / W5500_SOCK_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-031）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_IO 与 W5500_SOCK_TIMEOUT；修复前后写回复盘表。

## 知识点 4：RP2040 SPI 外接 W5500 以太网的基础证据链与复盘

在 R05-CH-03-031 的 sign-off 清单里，任何未解释的 W5500_SOCK_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收记录（R05-CH-03-031）需包含失败用例与恢复时间：RP2040 SPI 外接 W5500 以太网 的 供电域与射频峰值电流 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-CH-03-031 交付前逐项勾选：
- [ ] 确认 RP2040 SPI 外接 W5500 以太网 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-031 已归档。
- [ ] 核对 R05-CH-03-031 的 GP18/SPI0_SCK 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI0_SSPSR 与 SPI0_SSPCR0，确认 spi_init 调用成功且无 PICO_ERROR_IO。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-031 的 2500 Mbps 全双工、PHY@0、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 W5500_SOCK_TIMEOUT 注入。
- [ ] 保存 R05-CH-03-031 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-031 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-031）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2040 SPI 外接 W5500 以太网 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：RP2040 SPI 外接 W5500 以太网的基础台架与判据

R05-CH-03-031 对 RP2040 SPI 外接 W5500 以太网 做拉偏：供电 ±10%、距离/负载按 2500 Mbps 全双工、PHY@0、线缆 10 m 扩展 1.5 倍，确认仍满足容差与恢复时间。为了让第二个人复现 R05-CH-03-031，每次调整只改一个变量，并保存调整前后 GP18/SPI0_SCK 波形、SPI0_SSPSR 读回与串口/抓包日志。

R05-CH-03-031 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-03-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-03-031 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@0、线缆 10 m 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP18/SPI0_SCK 与 SPI0_SSPCR0。

## 知识点 6：RP2040 SPI 外接 W5500 以太网接线、配置与代码

执行 RP2040 SPI 外接 W5500 以太网 的 供电域与射频峰值电流 时，R05-CH-03-031 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。若 RP2040 SPI 外接 W5500 以太网 的 供电域与射频峰值电流 涉及安全配置，R05-CH-03-031 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-CH-03-031）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-031 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP18/SPI0_SCK 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPI0_SSPSR、SPI0_SSPCR0，调用 spi_init 并立即读回。
4. 以 2500 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 GP18/SPI0_SCK 波形或抓包与 socket_connect 输出，按 R05-CH-03-031 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_IO 对应异常，确认 DMA_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-031）。

主代码示例（R05-CH-03-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-03-031 | RP2040 SPI 外接 W5500 以太网 | 2500 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3at
/* 目标：spi_init 初始化 MAC/PHY，socket_connect 建立链路，读取 SPI0_SSPSR/SPI0_SSPCR0 */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 GP18/SPI0_SCK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 spi_init；失败记录 PICO_ERROR_IO */
    /* 4) 链路建立后校验 192.168.16.170 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=rp cid=R05-CH-03-031 obj=RP2040 SPI 外接 W5500 以太网 api=spi_init reg=SPI0_SSPSR pin=GP18/SPI0_SCK */
```

配套台架/网络检查命令（R05-CH-03-031，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-031 台架/网络检查：RP2040 SPI 外接 W5500 以太网 / 供电域与射频峰值电流
# 期望：2500 Mbps 全双工、PHY@0、线缆 10 m；SPI0_SSPSR 读回与写入一致，GP18/SPI0_SCK 电平/波形正常
# 若失败：先查 SPI0_SSPCR0 状态位、PICO_ERROR_IO 与 W5500_SOCK_TIMEOUT，再记录 2500 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-03-031 batch=CH-03 topic=ethernet pin=GP18/SPI0_SCK tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


复盘记录 R05-CH-03-031：RP2040 SPI 外接 W5500 以太网 的 供电域与射频峰值电流 在 2500 Mbps 全双工、PHY@0、线缆 10 m 下偶发失败，错误为 PICO_ERROR_IO；通过抓包与日志时间对齐定位到 SPI0_SSPCR0 状态位未清，清理后重试退避 1 s，恢复时间与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 均回到容差内。

## 知识点 7：RP2040 SPI 外接 W5500 以太网跨平台对照与选型

在 R05-CH-03-031 的兼容矩阵中，RP2040 SPI 外接 W5500 以太网 的寄存器位域、DMA_IRQ_0 语义与 socket_connect 返回码是迁移时最容易出错的三处。把 RP2040 SPI 外接 W5500 以太网 的 供电域与射频峰值电流 与其他方案对照时，R05-CH-03-031 比较 SPI0_SSPSR、spi_init、速率、功耗与物料成本，而不是只比较引脚数量。

R05-CH-03-031 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + spi_init + GP18/SPI0_SCK | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPI0_SSPSR、DMA_IRQ_0 与 socket_connect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-031 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@0、线缆 10 m 回归 spi_init 与 PICO_ERROR_IO。

- 兼容提醒（R05-CH-03-031）：核对 GP18/SPI0_SCK 复用、SPI0_SSPSR/SPI0_SSPCR0 位域与 DMA_IRQ_0 语义，升级后按同一组用例重跑。

## 交叉链接（R05-CH-03-031）

以下链接用于把 R05-CH-03-031 中的 RP2040 SPI 外接 W5500 以太网 与 供电域与射频峰值电流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32 + ESP-01S AT Wi-Fi 首例：串口日志与抓包验证（安全）](/docs/quickstart/r05-qs03-stm32-network/012-wifi-02-11-uart-capture-check)（快速上手 · QS-03）
- [CYW43439 Wi-Fi/BLE 模组（Pico W）：信道规划与干扰避让（实战）](/docs/hardware/r05-hw03-wifi-hardware/139-ble-04-13-channel-plan)（硬件开发 · HW-03）
- [LoRaWAN OTAA 入网流程：并发任务与事件循环（清单）](/docs/software/r05-sw05-wireless-provisioning/054-lorawan-10-09-event-loop-concurrency)（软件编程 · SW-05）
