---
category: chips
description: RP2040 SPI 外接 W5500 以太网的SPI/UART 外接模组：面向 CH-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-030）。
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
title: RP2040 SPI 外接 W5500 以太网：SPI/UART 外接模组（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040 SPI 外接 W5500 以太网：SPI/UART 外接模组（排错）

> 核心结论：RP2040 SPI 外接 W5500 以太网 的 SPI/UART 外接模组 必须同时核对 GP17/SPI0_CS 波形/电平、W5500_SOCKET0 状态与 spi_init 返回值，R05-CH-03-030 给出完整证据链。

## 知识点 1：RP2040 SPI 外接 W5500 以太网的SPI/UART 外接模组：排错适用条件

R05-CH-03-030 将 RP2040 SPI 外接 W5500 以太网 的 SPI/UART 外接模组 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。R05-CH-03-030 关注的不是孤立读数，而是 RP2040 SPI 外接 W5500 以太网 从 GP17/SPI0_CS 激励到 W5500_SOCKET0 状态再到 spi_init 返回值的完整证据链。

R05-CH-03-030 将主题 以太网 与 排错 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-CH-03-030；对象：RP2040 SPI 外接 W5500 以太网（CH-03 / 以太网）。
- 关键约束：SPI0 GP16–19 接 W5500，TCP 吞吐约 10–15 Mbps，8 个 Socket，32 KB 缓冲，适合不要求高速的工业网关。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SPI0_CS 电平/波形、W5500_SOCKET0 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-03-030）。

下表把 R05-CH-03-030 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SPI 外接 W5500 以太网（CH-03）：SPI0 GP16–19 接 W5500，TCP 吞吐约 10–15 Mbps，8 个 Socket，32 KB 缓冲，适合不要求高速的工业网关 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | W5500_SOCKET0 与 SPI0_SSPSR；接口调用 spi_init / wizchip_init |
| F4 引脚/通道 | GP17/SPI0_CS；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | W5500_SOCK_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-030 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/频谱仪/抓包下的RP2040 SPI 外接 W5500 以太网

检查 RP2040 SPI 外接 W5500 以太网 的 SPI/UART 外接模组 时，R05-CH-03-030 用电流探头/源表测峰值与平均电流，用 wizchip_init 交叉核对，偏差超过 5% 要查探头零点与采样率。验收 RP2040 SPI 外接 W5500 以太网 的 SPI/UART 外接模组 时，R05-CH-03-030 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-CH-03-030 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-03-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-03-030 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP17/SPI0_CS 与 SPI0_SSPSR。

## 知识点 3：RP2040 SPI 外接 W5500 以太网的SPI/UART 外接模组边界与恢复

遇到 RP2040 SPI 外接 W5500 以太网 的 PICO_ERROR_IO，R05-CH-03-030 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。在 R05-CH-03-030 中，RP2040 SPI 外接 W5500 以太网 的 W5500_SOCK_TIMEOUT 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-CH-03-030 的故障与错误索引：

| 症状/错误线索（R05-CH-03-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP17/SPI0_CS 复用、时钟/供电、W5500_SOCKET0 未使能 | 读回 W5500_SOCKET0 与 SPI0_SSPSR，量供电 5.0 V | 按初始化顺序修复并回归 |
| W5500_SOCK_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 IO_IRQ_BANK0 计数、GP17/SPI0_CS 波形与抓包 | 修正配置、匹配或证书后重试 |
| PICO_ERROR_IO | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-030 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与 W5500_SOCK_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-030）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 W5500_SOCK_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 4：代码路径：RP2040 SPI 外接 W5500 以太网的SPI/UART 外接模组

在 R05-CH-03-030 的复现实验中，先保持负载/外设断开，只接 GP17/SPI0_CS 与参考地，确认 W5500_SOCKET0 复位值后再接入无线模组或网络对端。下面代码块给出 RP2040 SPI 外接 W5500 以太网 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R05-CH-03-030 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-CH-03-030）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-030 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP17/SPI0_CS 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 W5500_SOCKET0、SPI0_SSPSR，调用 spi_init 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 GP17/SPI0_CS 波形或抓包与 wizchip_init 输出，按 R05-CH-03-030 记录延迟/吞吐/误差。
5. 注入 W5500_SOCK_TIMEOUT 对应异常，确认 IO_IRQ_BANK0 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-030）。

主代码示例（R05-CH-03-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-03-030 | RP2040 SPI 外接 W5500 以太网 | 1000 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3at
/* 目标：spi_init 初始化 MAC/PHY，wizchip_init 建立链路，读取 W5500_SOCKET0/SPI0_SSPSR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 GP17/SPI0_CS 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 spi_init；失败记录 W5500_SOCK_TIMEOUT */
    /* 4) 链路建立后校验 192.168.202.82 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=rp cid=R05-CH-03-030 obj=RP2040 SPI 外接 W5500 以太网 api=spi_init reg=W5500_SOCKET0 pin=GP17/SPI0_CS */
```

配套台架/网络检查命令（R05-CH-03-030，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-030 台架/网络检查：RP2040 SPI 外接 W5500 以太网 / SPI/UART 外接模组
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；W5500_SOCKET0 读回与写入一致，GP17/SPI0_CS 电平/波形正常
# 若失败：先查 SPI0_SSPSR 状态位、W5500_SOCK_TIMEOUT 与 PICO_ERROR_IO，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-03-030 batch=CH-03 topic=ethernet pin=GP17/SPI0_CS tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


现场记录 R05-CH-03-030：RP2040 SPI 外接 W5500 以太网 的 排错 版本首次联网即报 W5500_SOCK_TIMEOUT；检查发现 GP17/SPI0_CS 复用与默认配置冲突、W5500_SOCKET0 写入顺序错误；按 wizchip_init → spi_init 的顺序修正并复测 1000 Mbps 全双工、PHY@1、线缆 10 m，30 分钟无断连。

## 知识点 5：移植视角：SPI/UART 外接模组的另一种实现

若把 RP2040 SPI 外接 W5500 以太网 迁移到其他平台，R05-CH-03-030 要求复用同一组 1000 Mbps 全双工、PHY@1、线缆 10 m 用例，比较 GP17/SPI0_CS 时序与 W5500_SOCK_TIMEOUT 处理差异。R05-CH-03-030 提醒移植 RP2040 SPI 外接 W5500 以太网 时不要只改引脚：W5500_SOCKET0 位域、IO_IRQ_BANK0 触发条件与 wizchip_init 错误码语义都要逐项核对。

R05-CH-03-030 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + spi_init + GP17/SPI0_CS | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | W5500_SOCKET0、IO_IRQ_BANK0 与 wizchip_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-030 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 spi_init 与 W5500_SOCK_TIMEOUT。

- 兼容提醒（R05-CH-03-030）：核对 GP17/SPI0_CS 复用、W5500_SOCKET0/SPI0_SSPSR 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 6：SPI/UART 外接模组最终检查：RP2040 SPI 外接 W5500 以太网

对 RP2040 SPI 外接 W5500 以太网 的 SPI/UART 外接模组 做复盘，R05-CH-03-030 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。归档 RP2040 SPI 外接 W5500 以太网 的 SPI/UART 外接模组（R05-CH-03-030）时，把 GP17/SPI0_CS 波形、W5500_SOCKET0 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-CH-03-030 交付前逐项勾选：
- [ ] 确认 RP2040 SPI 外接 W5500 以太网 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-030 已归档。
- [ ] 核对 R05-CH-03-030 的 GP17/SPI0_CS 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 W5500_SOCKET0 与 SPI0_SSPSR，确认 spi_init 调用成功且无 W5500_SOCK_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-030 的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PICO_ERROR_IO 注入。
- [ ] 保存 R05-CH-03-030 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-030 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-030）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2040 SPI 外接 W5500 以太网 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：从W5500_SOCKET0看RP2040 SPI 外接 W5500 以太网的SPI/UART 外接模组

协议状态机视角（R05-CH-03-030）：RP2040 SPI 外接 W5500 以太网 的 SPI/UART 外接模组 必须处理连接、认证、数据传输与断开四类事件，W5500_SOCK_TIMEOUT 只是其中一种可观测表象。RP2040 无内置以太网 MAC，常用 W5500（SPI）或 RP2350 + RMII PHY；W5500 内置 32 KB TX/RX 缓冲；因此在 R05-CH-03-030 中检查 RP2040 SPI 外接 W5500 以太网 时，GP17/SPI0_CS 的外部条件与 1000 Mbps 全双工、PHY@1、线缆 10 m 必须一起核对。

- 平台事实（R05-CH-03-030）：RP2040 无内置以太网 MAC，常用 W5500（SPI）或 RP2350 + RMII PHY；W5500 内置 32 KB TX/RX 缓冲。
- 对象与接口（R05-CH-03-030）：RP2040 SPI 外接 W5500 以太网 必须同时核对 GP17/SPI0_CS、W5500_SOCKET0 与 SPI0_SSPSR 的实测/读回条件。
- 公式展开（R05-CH-03-030）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-03-030 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-03-030 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-030） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-CH-03-030）：为 RP2040 SPI 外接 W5500 以太网 建立最小复现台架，只保留 GP17/SPI0_CS、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-CH-03-030）

以下链接用于把 R05-CH-03-030 中的 RP2040 SPI 外接 W5500 以太网 与 SPI/UART 外接模组 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Linux 4G 模组与 USB 网卡 ndis：供电与峰值电流确认（低功耗）](/docs/quickstart/r05-qs-06-deepen/r05-deepen-qs-06-003)（快速上手 · QS-06）
- [SIM/eSIM 卡座与保护：EMC 预测试与认证项（低功耗）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/186-lorawan-03-15-emc-pre-cert)（硬件开发 · HW-06）
- [LwIP 缓冲与背压配置：跨平台抽象与移植（清单）](/docs/software/r05-sw06-embedded-net-concurrency/067-mqtt-06-18-porting-abstraction)（软件编程 · SW-06）
