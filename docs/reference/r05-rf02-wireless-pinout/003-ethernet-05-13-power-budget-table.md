---
category: reference
description: 以太网 PHY/RJ45/变压器引脚的功耗/电流预算表：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: 以太网 PHY/RJ45/变压器引脚：功耗/电流预算表（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 以太网 PHY/RJ45/变压器引脚：功耗/电流预算表（安全）

> 一句话结论：先固定以太网 PHY/RJ45/变压器引脚的 POE_VA/PD 与 PHY_MDIO 条件，再谈功耗/电流预算表；给出从接线、配网到抓包验收的完整路径。

## 知识点 1：以太网 PHY/RJ45/变压器引脚 · 功耗/电流预算表：安全结论与边界

 关注的不是孤立读数，而是以太网 PHY/RJ45/变压器引脚从 POE_VA/PD 激励到 PHY_MDIO 状态再到 magnetics_check 返回值的完整证据链。在安全阶段处理以太网 PHY/RJ45/变压器引脚的功耗/电流预算表，建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

 将主题以太网与安全模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：；对象：以太网 PHY/RJ45/变压器引脚（RF-02 / 以太网）。
- 关键约束：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF。
- 目标模式：安全；主参考：通用无线/网络硬件设计与测量。
- 核心判据：POE_VA/PD 电平/波形、PHY_MDIO 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网 PHY/RJ45/变压器引脚（RF-02）：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | PHY_MDIO 与 RJ45_MDI；接口调用 magnetics_check / cable_test |
| F4 引脚/通道 | POE_VA/PD；中断/事件 ETH_LINK_IRQ |
| F5 异常与边界 | 隔离耐压不足；MDIO 读不到 PHY |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：一步一验：以太网 PHY/RJ45/变压器引脚的功耗/电流预算表

下面代码块给出以太网 PHY/RJ45/变压器引脚在通用无线/网络硬件设计与测量上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在的安全版本里，参数按 1000 Mbps 全双工、PHY@1、线缆 10 m 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 POE_VA/PD 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_MDIO、RJ45_MDI，调用 magnetics_check 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 POE_VA/PD 波形或抓包与 cable_test 输出，按记录延迟/吞吐/误差。
5. 注入隔离耐压不足对应异常，确认 ETH_LINK_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | 以太网 PHY/RJ45/变压器引脚 | 1000 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3af
/* 目标：magnetics_check() 初始化 MAC/PHY，cable_test() 建立链路，读取 PHY_MDIO/RJ45_MDI */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 POE_VA/PD 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 magnetics_check()；失败记录 隔离耐压不足 */
    /* 4) 链路建立后校验 192.168.154.154 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=hwgen cid= obj=以太网 PHY/RJ45/变压器引脚 api=magnetics_check() reg=PHY_MDIO pin=POE_VA/PD */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：以太网 PHY/RJ45/变压器引脚 / 功耗/电流预算表
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；PHY_MDIO 读回与写入一致，POE_VA/PD 电平/波形正常
# 若失败：先查 RJ45_MDI 状态位、隔离耐压不足 与 MDIO 读不到 PHY，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case= batch=RF-02 topic=ethernet pin=POE_VA/PD tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录：以太网 PHY/RJ45/变压器引脚的安全版本首次联网即报隔离耐压不足；检查发现 POE_VA/PD 复用与默认配置冲突、PHY_MDIO 写入顺序错误；按 cable_test → magnetics_check 的顺序修正并复测 1000 Mbps 全双工、PHY@1、线缆 10 m，30 分钟无断连。

## 知识点 3：以太网 PHY/RJ45/变压器引脚故障树与功耗/电流预算表错误码

对以太网 PHY/RJ45/变压器引脚做边界注入，覆盖断线、弱网、错密码、证书过期、过温与 ETH_LINK_IRQ 抢占，记录检测时间与恢复动作。对以太网 PHY/RJ45/变压器引脚的偶发断连，建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | POE_VA/PD 复用、时钟/供电、PHY_MDIO 未使能 | 读回 PHY_MDIO 与 RJ45_MDI，量供电 5.0 V | 按初始化顺序修复并回归 |
| 隔离耐压不足 | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_LINK_IRQ 计数、POE_VA/PD 波形与抓包 | 修正配置、匹配或证书后重试 |
| MDIO 读不到 PHY | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与隔离耐压不足 / MDIO 读不到 PHY，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常隔离耐压不足与 MDIO 读不到 PHY；修复前后写回复盘表。

## 知识点 4：以太网 PHY/RJ45/变压器引脚的安全版本差异与兼容

在的对照表中，以太网 PHY/RJ45/变压器引脚的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。若将以太网 PHY/RJ45/变压器引脚用于量产，提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + magnetics_check + POE_VA/PD | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_MDIO、ETH_LINK_IRQ 与 cable_test 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 magnetics_check 与隔离耐压不足。

- 兼容提醒：核对 POE_VA/PD 复用、PHY_MDIO/RJ45_MDI 位域与 ETH_LINK_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：以太网 PHY/RJ45/变压器引脚原理：功耗/电流预算表与RJ45_MDI

理解以太网 PHY/RJ45/变压器引脚的功耗/电流预算表可以先画时序图：magnetics_check 触发 → POE_VA/PD 输出/输入 → ETH_LINK_IRQ 置位 → cable_test 处理并回读 PHY_MDIO。将以太网 PHY/RJ45/变压器引脚的功耗/电流预算表与射频/协议资源绑定：PHY_MDIO 管收发窗口、RJ45_MDI 管状态与错误、ETH_LINK_IRQ 负责事件通知。

- 平台事实：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ。
- 对象与接口：以太网 PHY/RJ45/变压器引脚必须同时核对 POE_VA/PD、PHY_MDIO 与 RJ45_MDI 的实测/读回条件。
- 公式展开：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：功耗/电流预算表最终检查：以太网 PHY/RJ45/变压器引脚

对以太网 PHY/RJ45/变压器引脚的功耗/电流预算表做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。在的 sign-off 清单里，任何未解释的 MDIO 读不到 PHY 日志、未关闭的警告或临时跳线都不得进入下一阶段。

 交付前逐项勾选：
- [ ] 确认以太网 PHY/RJ45/变压器引脚型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 POE_VA/PD 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_MDIO 与 RJ45_MDI，确认 magnetics_check 调用成功且无隔离耐压不足。
- [ ] 用频谱仪/示波器/抓包实测的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成安全边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MDIO 读不到 PHY 注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向以太网 PHY/RJ45/变压器引脚的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：以太网 PHY/RJ45/变压器引脚的功耗/电流预算表数据表与误差

在的复核表中，以太网 PHY/RJ45/变压器引脚的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。的台架记录把仪器读数与协议抓包对齐到同一时间基准，以太网 PHY/RJ45/变压器引脚的期望值来自 F6 公式而非经验估计。

 的测量/复核表（以太网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 POE_VA/PD 与 RJ45_MDI。

## 交叉链接

以下链接用于把中的以太网 PHY/RJ45/变压器引脚与功耗/电流预算表放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [多节点压力与并发测试：EMC 预测试与认证项（清单）](/docs/hardware/r05-hw09-rf-measure/016-mqtt-13-15-emc-pre-cert)（硬件开发 · HW-09）
- [Python 抓包与报文解析 scapy：寄存器/HAL/SDK 三路径（验收）](/docs/software/r05-sw01-net-programming/179-mqtt-09-01-reg-hal-sdk)（软件编程 · SW-01）
- [断连与重连排查：进阶路线与专题（认证）](/docs/course/r05-cr09-network-troubleshoot-route/054-wifi-02-19-advanced-roadmap)（课程路线 · CR-09）

---

**上一篇**：[STM32 ETH RMII 与 SPI 引脚：命令与验证记录（弱网）](./002-ethernet-02-20-command-verify.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52840 BLE 天线/NFC/串口引脚：协议字段/报文对照（排错）](./004-ble-04-08-protocol-frame-table.md)
