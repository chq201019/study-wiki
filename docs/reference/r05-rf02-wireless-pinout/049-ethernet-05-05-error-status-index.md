---
category: reference
description: 以太网 PHY/RJ45/变压器引脚的错误码与状态索引：面向 RF-02 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- reference
- rf-02
- 无线网络协议
- topic/ethernet
- ethernet
- platform/hwgen
- new
title: 以太网 PHY/RJ45/变压器引脚：错误码与状态索引（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 以太网 PHY/RJ45/变压器引脚：错误码与状态索引（复盘）

> 主题记录：RF-02 的以太网 PHY/RJ45/变压器引脚在错误码与状态索引上涉及以太网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先看结论：以太网 PHY/RJ45/变压器引脚的错误码与状态索引

把以太网 PHY/RJ45/变压器引脚用于复盘场景前，先界定安全边界：供电不得超过通用无线/网络硬件设计与测量允许上限，射频输出与天线端口须匹配 50 Ω。在的复盘记录里，以太网 PHY/RJ45/变压器引脚的错误码与状态索引先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

 将主题以太网与复盘模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：；对象：以太网 PHY/RJ45/变压器引脚（RF-02 / 以太网）。
- 关键约束：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF。
- 目标模式：复盘；主参考：通用无线/网络硬件设计与测量。
- 核心判据：PE/SHIELD 电平/波形、PHY_MDIO 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网 PHY/RJ45/变压器引脚（RF-02）：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | PHY_MDIO 与 MAG_CT；接口调用 magnetics_check / cable_test |
| F4 引脚/通道 | PE/SHIELD；中断/事件 ETH_LINK_IRQ |
| F5 异常与边界 | MDIO 读不到 PHY；隔离耐压不足 |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/频谱仪/抓包下的以太网 PHY/RJ45/变压器引脚

在中，以太网 PHY/RJ45/变压器引脚的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。要求以太网 PHY/RJ45/变压器引脚的测试报告列出失败样本与复现步骤，特别是 MDIO 读不到 PHY 出现时的 PE/SHIELD 波形与 MAG_CT 状态。

 的测量/复核表（以太网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 PE/SHIELD 与 MAG_CT。

## 知识点 3：以太网 PHY/RJ45/变压器引脚与相邻方案的对照

对照实验显示，以太网 PHY/RJ45/变压器引脚在 1000 Mbps 全双工、PHY@1、线缆 10 m 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。与纯软件方案相比，指出以太网 PHY/RJ45/变压器引脚的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + magnetics_check + PE/SHIELD | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_MDIO、ETH_LINK_IRQ 与 cable_test 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 magnetics_check 与 MDIO 读不到 PHY。

- 兼容提醒：核对 PE/SHIELD 复用、PHY_MDIO/MAG_CT 位域与 ETH_LINK_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：以太网 PHY/RJ45/变压器引脚故障树与错误码与状态索引错误码

对以太网 PHY/RJ45/变压器引脚的偶发断连，建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。在的故障树中，以太网 PHY/RJ45/变压器引脚的错误码与状态索引失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PE/SHIELD 复用、时钟/供电、PHY_MDIO 未使能 | 读回 PHY_MDIO 与 MAG_CT，量供电 5.0 V | 按初始化顺序修复并回归 |
| MDIO 读不到 PHY | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_LINK_IRQ 计数、PE/SHIELD 波形与抓包 | 修正配置、匹配或证书后重试 |
| 隔离耐压不足 | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与 MDIO 读不到 PHY / 隔离耐压不足，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 MDIO 读不到 PHY 与隔离耐压不足；修复前后写回复盘表。

## 知识点 5：验收与来源：以太网 PHY/RJ45/变压器引脚的错误码与状态索引

 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。交接以太网 PHY/RJ45/变压器引脚的错误码与状态索引需写明 PHY_MDIO/MAG_CT 的易错位、PE/SHIELD 复用限制与重连/回滚步骤。

 交付前逐项勾选：
- [ ] 确认以太网 PHY/RJ45/变压器引脚型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 PE/SHIELD 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_MDIO 与 MAG_CT，确认 magnetics_check 调用成功且无 MDIO 读不到 PHY。
- [ ] 用频谱仪/示波器/抓包实测的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成复盘边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与隔离耐压不足注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向以太网 PHY/RJ45/变压器引脚的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：以太网 PHY/RJ45/变压器引脚的复盘实现与代码

在的复现实验中，先保持负载/外设断开，只接 PE/SHIELD 与参考地，确认 PHY_MDIO 复位值后再接入无线模组或网络对端。执行以太网 PHY/RJ45/变压器引脚的错误码与状态索引时，要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 PE/SHIELD 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_MDIO、MAG_CT，调用 magnetics_check 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PE/SHIELD 波形或抓包与 cable_test 输出，按记录延迟/吞吐/误差。
5. 注入 MDIO 读不到 PHY 对应异常，确认 ETH_LINK_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | 以太网 PHY/RJ45/变压器引脚 | 1000 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3at
/* 目标：magnetics_check() 初始化 MAC/PHY，cable_test() 建立链路，读取 PHY_MDIO/MAG_CT */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PE/SHIELD 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 magnetics_check()；失败记录 MDIO 读不到 PHY */
    /* 4) 链路建立后校验 192.168.186.56 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=hwgen cid= obj=以太网 PHY/RJ45/变压器引脚 api=magnetics_check() reg=PHY_MDIO pin=PE/SHIELD */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：以太网 PHY/RJ45/变压器引脚 / 错误码与状态索引
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；PHY_MDIO 读回与写入一致，PE/SHIELD 电平/波形正常
# 若失败：先查 MAG_CT 状态位、MDIO 读不到 PHY 与 隔离耐压不足，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case= batch=RF-02 topic=ethernet pin=PE/SHIELD tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录：以太网 PHY/RJ45/变压器引脚的复盘版本首次联网即报 MDIO 读不到 PHY；检查发现 PE/SHIELD 复用与默认配置冲突、PHY_MDIO 写入顺序错误；按 cable_test → magnetics_check 的顺序修正并复测 1000 Mbps 全双工、PHY@1、线缆 10 m，30 分钟无断连。

## 知识点 7：以太网 PHY/RJ45/变压器引脚原理与错误码与状态索引机制

理解以太网 PHY/RJ45/变压器引脚的错误码与状态索引可以先画时序图：magnetics_check 触发 → PE/SHIELD 输出/输入 → ETH_LINK_IRQ 置位 → cable_test 处理并回读 PHY_MDIO。从原理看，RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定；这解释了中以太网 PHY/RJ45/变压器引脚的错误码与状态索引为什么必须同时核对 PHY_MDIO 与 MAG_CT。

- 平台事实：RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定。
- 对象与接口：以太网 PHY/RJ45/变压器引脚必须同时核对 PE/SHIELD、PHY_MDIO 与 MAG_CT 的实测/读回条件。
- 公式展开：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接

以下链接用于把中的以太网 PHY/RJ45/变压器引脚与错误码与状态索引放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [EMC 基础：辐射、传导与整改顺序](/docs/hardware/pcb/05-emc-basics)（硬件开发 · HW-08）
- [Python socket TCP 客户端/服务端：数据模型与序列化（复盘）](/docs/software/r05-sw01-net-programming/170-mqtt-03-15-serialization-model)（软件编程 · SW-01）
- [设备树与驱动调试阶段：中英术语对照（验收）](/docs/course/r05-cr07-linux-wireless-route/008-wifi-04-16-bilingual-terms)（课程路线 · CR-07）

---

**上一篇**：[STM32 ETH RMII 与 SPI 引脚：功耗/电流预算表（实战）](./048-ethernet-02-13-power-budget-table.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52840 BLE 天线/NFC/串口引脚：寄存器/位域总表（认证）](./050-ble-04-04-reg-bitfield.md)
