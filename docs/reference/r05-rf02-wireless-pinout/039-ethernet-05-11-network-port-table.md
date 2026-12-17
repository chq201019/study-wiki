---
category: reference
description: 以太网 PHY/RJ45/变压器引脚的网络拓扑与端口表：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-060）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-02
- 无线网络协议
- topic/ethernet
- ethernet
- platform/hwgen
- new
title: 以太网 PHY/RJ45/变压器引脚：网络拓扑与端口表（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 以太网 PHY/RJ45/变压器引脚：网络拓扑与端口表（验收）

> 先看结论：以太网 PHY/RJ45/变压器引脚 在 验收 场景下做 网络拓扑与端口表，关键不是单次 ping 或读数，而是 PHY_MDIO、MDC/MDIO 与 ETH_LINK_IRQ 三者同时可复现（R05-RF-02-060）。

## 知识点 1：以太网 PHY/RJ45/变压器引脚的网络拓扑与端口表：验收适用条件

R05-RF-02-060 明确 以太网 PHY/RJ45/变压器引脚 的 网络拓扑与端口表 适用边界：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF；超出该边界时结论只作参考，必须按新条件复测。面向 以太网 PHY/RJ45/变压器引脚 的 网络拓扑与端口表，R05-RF-02-060 不采用“应该能通”的判断，而要求给出 MDC/MDIO 波形、PHY_MDIO 读回与抓包/日志三类证据。

R05-RF-02-060 将主题 以太网 与 验收 模式绑定，所有结论都带 100 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-RF-02-060；对象：以太网 PHY/RJ45/变压器引脚（RF-02 / 以太网）。
- 关键约束：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF。
- 目标模式：验收；主参考：通用无线/网络硬件设计与测量。
- 核心判据：MDC/MDIO 电平/波形、PHY_MDIO 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-RF-02-060）。

下表把 R05-RF-02-060 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网 PHY/RJ45/变压器引脚（RF-02）：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | PHY_MDIO 与 MAG_CT；接口调用 poe_pd_classify() / cable_test() |
| F4 引脚/通道 | MDC/MDIO；中断/事件 ETH_LINK_IRQ |
| F5 异常与边界 | MDIO 读不到 PHY；PoE 分级失败 |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-02-060 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：以太网 PHY/RJ45/变压器引脚与相邻方案的对照

从物料与维护角度，R05-RF-02-060 建议把 以太网 PHY/RJ45/变压器引脚 的关键参数集中到配置表，换料或换平台时只改板级适配层。跨平台移植检查（R05-RF-02-060）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-RF-02-060 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + poe_pd_classify() + MDC/MDIO | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_MDIO、ETH_LINK_IRQ 与 cable_test() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-060 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@1、线缆 10 m 回归 poe_pd_classify() 与 MDIO 读不到 PHY。

- 兼容提醒（R05-RF-02-060）：核对 MDC/MDIO 复用、PHY_MDIO/MAG_CT 位域与 ETH_LINK_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：以太网 PHY/RJ45/变压器引脚的MDIO 读不到 PHY

排查 以太网 PHY/RJ45/变压器引脚 的 网络拓扑与端口表 时，R05-RF-02-060 首先核对 MDIO 读不到 PHY 与 PoE 分级失败 的出现条件，而不是直接更换芯片或模块。遇到 以太网 PHY/RJ45/变压器引脚 的 PoE 分级失败，R05-RF-02-060 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-RF-02-060 的故障与错误索引：

| 症状/错误线索（R05-RF-02-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDC/MDIO 复用、时钟/供电、PHY_MDIO 未使能 | 读回 PHY_MDIO 与 MAG_CT，量供电 3.3 V | 按初始化顺序修复并回归 |
| MDIO 读不到 PHY | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_LINK_IRQ 计数、MDC/MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| PoE 分级失败 | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-060 的边界测试覆盖 100 Mbps 全双工、PHY@1、线缆 10 m 与 MDIO 读不到 PHY / PoE 分级失败，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-060）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 MDIO 读不到 PHY 与 PoE 分级失败；修复前后写回复盘表。

## 知识点 4：验收与来源：以太网 PHY/RJ45/变压器引脚的网络拓扑与端口表

归档 以太网 PHY/RJ45/变压器引脚 的 网络拓扑与端口表 时，R05-RF-02-060 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。把 以太网 PHY/RJ45/变压器引脚 交接给团队时，R05-RF-02-060 附上接线图、物料清单、固件版本、数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本与 2026-12-16 核验日期。

R05-RF-02-060 交付前逐项勾选：
- [ ] 确认 以太网 PHY/RJ45/变压器引脚 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-02-060 已归档。
- [ ] 核对 R05-RF-02-060 的 MDC/MDIO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_MDIO 与 MAG_CT，确认 poe_pd_classify() 调用成功且无 MDIO 读不到 PHY。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-060 的 100 Mbps 全双工、PHY@1、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PoE 分级失败 注入。
- [ ] 保存 R05-RF-02-060 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-060 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-060）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 以太网 PHY/RJ45/变压器引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：从PHY_MDIO到poe_pd_classify()：以太网 PHY/RJ45/变压器引脚配置

R05-RF-02-060 建议用 cable_test() 做旁路观测，对照 PHY_MDIO 读回值判断是硬件电平、驱动配置还是会话层问题。执行 以太网 PHY/RJ45/变压器引脚 的 网络拓扑与端口表 时，R05-RF-02-060 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-RF-02-060）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-02-060 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 MDC/MDIO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_MDIO、MAG_CT，调用 poe_pd_classify() 并立即读回。
4. 以 100 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 MDC/MDIO 波形或抓包与 cable_test() 输出，按 R05-RF-02-060 记录延迟/吞吐/误差。
5. 注入 MDIO 读不到 PHY 对应异常，确认 ETH_LINK_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-060）。

主代码示例（R05-RF-02-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-060 | 以太网 PHY/RJ45/变压器引脚 | 100 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3at
/* 目标：poe_pd_classify() 初始化 MAC/PHY，cable_test() 建立链路，读取 PHY_MDIO/MAG_CT */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 MDC/MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 poe_pd_classify()；失败记录 MDIO 读不到 PHY */
    /* 4) 链路建立后校验 192.168.208.57 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=hwgen cid=R05-RF-02-060 obj=以太网 PHY/RJ45/变压器引脚 api=poe_pd_classify() reg=PHY_MDIO pin=MDC/MDIO */
```

配套台架/网络检查命令（R05-RF-02-060，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-060 台架/网络检查：以太网 PHY/RJ45/变压器引脚 / 网络拓扑与端口表
# 期望：100 Mbps 全双工、PHY@1、线缆 10 m；PHY_MDIO 读回与写入一致，MDC/MDIO 电平/波形正常
# 若失败：先查 MAG_CT 状态位、MDIO 读不到 PHY 与 PoE 分级失败，再记录 100 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-RF-02-060 batch=RF-02 topic=ethernet pin=MDC/MDIO tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录 R05-RF-02-060：以太网 PHY/RJ45/变压器引脚 在 网络拓扑与端口表 测试里出现 MDIO 读不到 PHY，复现条件为 100 Mbps 全双工、PHY@1、线缆 10 m；工程师保存 MAG_CT 状态与 MDC/MDIO 波形后，用最小系统排除外围，确认 poe_pd_classify() 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：台架复核：以太网 PHY/RJ45/变压器引脚的网络拓扑与端口表

验收 以太网 PHY/RJ45/变压器引脚 的 网络拓扑与端口表 时，R05-RF-02-060 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。复核 以太网 PHY/RJ45/变压器引脚 的 网络拓扑与端口表 时，R05-RF-02-060 对照 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-RF-02-060 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-02-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-02-060 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@1、线缆 10 m 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 MDC/MDIO 与 MAG_CT。

## 知识点 7：以太网 PHY/RJ45/变压器引脚原理：网络拓扑与端口表与MAG_CT

R05-RF-02-060 特别指出 以太网 PHY/RJ45/变压器引脚 的 网络拓扑与端口表 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。R05-RF-02-060 给出的 以太网 PHY/RJ45/变压器引脚 关键参数是：100 Mbps 全双工、PHY@1、线缆 10 m，公式口径见下方第 6 条事实。

- 平台事实（R05-RF-02-060）：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ。
- 对象与接口（R05-RF-02-060）：以太网 PHY/RJ45/变压器引脚 必须同时核对 MDC/MDIO、PHY_MDIO 与 MAG_CT 的实测/读回条件。
- 公式展开（R05-RF-02-060）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-RF-02-060 的公式口径按 100 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-060 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-02-060） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-RF-02-060）

以下链接用于把 R05-RF-02-060 中的 以太网 PHY/RJ45/变压器引脚 与 网络拓扑与端口表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32-S3-WROOM-1 Wi-Fi 模组：信道规划与干扰避让（量产）](/docs/hardware/r05-hw03-wifi-hardware/138-wifi-01-13-channel-plan)（硬件开发 · HW-03）
- [网络防火墙与端口放行：并发任务与事件循环（安全）](/docs/software/r05-sw08-security-cloud/119-mqtt-12-09-event-loop-concurrency)（软件编程 · SW-08）
- [天线布局阶段：低功耗/距离测量（进阶）](/docs/course/r05-cr05-rf-cert-route/061-wifi-03-09-power-range-lab)（课程路线 · CR-05）
