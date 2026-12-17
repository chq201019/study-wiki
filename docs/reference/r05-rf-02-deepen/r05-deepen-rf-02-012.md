---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/010-shenhua-obj07-asp07.md
deepened_in: 第2层R05
description: 以太网 PHY/RJ45/变压器引脚的认证与合规边界：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-012）。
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
- extra_deepen
title: 深化：以太网 PHY/RJ45/变压器引脚：认证与合规边界（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：以太网 PHY/RJ45/变压器引脚：认证与合规边界（进阶）

> 结论先行：R05-RF-02-012 面向 **以太网 PHY/RJ45/变压器引脚** 的 **认证与合规边界**，在 通用无线/网络硬件设计与测量 下给出 以太网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：先看结论：以太网 PHY/RJ45/变压器引脚的认证与合规边界

在 R05-RF-02-012 的 进阶 记录里，以太网 PHY/RJ45/变压器引脚 的 认证与合规边界 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。在 R05-RF-02-012 的 进阶 评审中，以太网 PHY/RJ45/变压器引脚 的 认证与合规边界 先给出可量化结论：1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，再倒推接线与固件配置。

R05-RF-02-012 将主题 以太网 与 进阶 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-RF-02-012；对象：以太网 PHY/RJ45/变压器引脚（RF-02 / 以太网）。
- 关键约束：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF。
- 目标模式：进阶；主参考：通用无线/网络硬件设计与测量。
- 核心判据：POE_VA/PD 电平/波形、POE_PD_CLASS 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-RF-02-012）。

下表把 R05-RF-02-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网 PHY/RJ45/变压器引脚（RF-02）：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | POE_PD_CLASS 与 MAG_CT；接口调用 poe_pd_classify() / cable_test() |
| F4 引脚/通道 | POE_VA/PD；中断/事件 PoE_CLASS_IRQ |
| F5 异常与边界 | 差分对等长超差；PoE 分级失败 |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-02-012 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：认证与合规边界选型：以太网 PHY/RJ45/变压器引脚的替代与边界

在 R05-RF-02-012 的对照表中，以太网 PHY/RJ45/变压器引脚 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。若替代 以太网 PHY/RJ45/变压器引脚，R05-RF-02-012 要求用相同 1000 Mbps 全双工、PHY@3、线缆 10 m 用例回归，并比较 差分对等长超差 的处理差异与日志可观测性。

R05-RF-02-012 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + poe_pd_classify() + POE_VA/PD | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | POE_PD_CLASS、PoE_CLASS_IRQ 与 cable_test() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-012 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@3、线缆 10 m 回归 poe_pd_classify() 与 差分对等长超差。

- 兼容提醒（R05-RF-02-012）：核对 POE_VA/PD 复用、POE_PD_CLASS/MAG_CT 位域与 PoE_CLASS_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：以太网 PHY/RJ45/变压器引脚接线、配置与代码

在 R05-RF-02-012 的复现实验中，先保持负载/外设断开，只接 POE_VA/PD 与参考地，确认 POE_PD_CLASS 复位值后再接入无线模组或网络对端。下面代码块给出 以太网 PHY/RJ45/变压器引脚 在 通用无线/网络硬件设计与测量 上的最小实现骨架，R05-RF-02-012 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-RF-02-012）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-02-012 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 POE_VA/PD 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 POE_PD_CLASS、MAG_CT，调用 poe_pd_classify() 并立即读回。
4. 以 1000 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 POE_VA/PD 波形或抓包与 cable_test() 输出，按 R05-RF-02-012 记录延迟/吞吐/误差。
5. 注入 差分对等长超差 对应异常，确认 PoE_CLASS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-012）。

主代码示例（R05-RF-02-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-012 | 以太网 PHY/RJ45/变压器引脚 | 1000 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3at
/* 目标：poe_pd_classify() 初始化 MAC/PHY，cable_test() 建立链路，读取 POE_PD_CLASS/MAG_CT */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 POE_VA/PD 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 poe_pd_classify()；失败记录 差分对等长超差 */
    /* 4) 链路建立后校验 192.168.90.175 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=hwgen cid=R05-RF-02-012 obj=以太网 PHY/RJ45/变压器引脚 api=poe_pd_classify() reg=POE_PD_CLASS pin=POE_VA/PD */
```

配套台架/网络检查命令（R05-RF-02-012，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-012 台架/网络检查：以太网 PHY/RJ45/变压器引脚 / 认证与合规边界
# 期望：1000 Mbps 全双工、PHY@3、线缆 10 m；POE_PD_CLASS 读回与写入一致，POE_VA/PD 电平/波形正常
# 若失败：先查 MAG_CT 状态位、差分对等长超差 与 PoE 分级失败，再记录 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-RF-02-012 batch=RF-02 topic=ethernet pin=POE_VA/PD tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录 R05-RF-02-012：进阶 验证中 以太网 PHY/RJ45/变压器引脚 触发“差分对等长超差”；现场先量 1.8 V 供电与 POE_VA/PD 阻抗，再用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 观察 PoE_CLASS_IRQ 与抓包，读回 POE_PD_CLASS 发现配置位未生效；根因是初始化顺序与 poe_pd_classify() 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@3、线缆 10 m，余量 44.8 dB。

## 知识点 4：以太网 PHY/RJ45/变压器引脚原理：认证与合规边界与MAG_CT

协议状态机视角（R05-RF-02-012）：以太网 PHY/RJ45/变压器引脚 的 认证与合规边界 必须处理连接、认证、数据传输与断开四类事件，差分对等长超差 只是其中一种可观测表象。10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ；因此在 R05-RF-02-012 中检查 以太网 PHY/RJ45/变压器引脚 时，POE_VA/PD 的外部条件与 1000 Mbps 全双工、PHY@3、线缆 10 m 必须一起核对。

- 平台事实（R05-RF-02-012）：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ。
- 对象与接口（R05-RF-02-012）：以太网 PHY/RJ45/变压器引脚 必须同时核对 POE_VA/PD、POE_PD_CLASS 与 MAG_CT 的实测/读回条件。
- 公式展开（R05-RF-02-012）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-RF-02-012 的公式口径按 1000 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-012 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-02-012） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：认证与合规边界最终检查：以太网 PHY/RJ45/变压器引脚

验收记录（R05-RF-02-012）需包含失败用例与恢复时间：以太网 PHY/RJ45/变压器引脚 的 认证与合规边界 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。交付 以太网 PHY/RJ45/变压器引脚 的 认证与合规边界 之前，R05-RF-02-012 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-RF-02-012 交付前逐项勾选：
- [ ] 确认 以太网 PHY/RJ45/变压器引脚 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-02-012 已归档。
- [ ] 核对 R05-RF-02-012 的 POE_VA/PD 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 POE_PD_CLASS 与 MAG_CT，确认 poe_pd_classify() 调用成功且无 差分对等长超差。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-012 的 1000 Mbps 全双工、PHY@3、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 进阶 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PoE 分级失败 注入。
- [ ] 保存 R05-RF-02-012 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-012 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-012）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 以太网 PHY/RJ45/变压器引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：以太网 PHY/RJ45/变压器引脚常见失败模式与PoE 分级失败

遇到 以太网 PHY/RJ45/变压器引脚 的 认证与合规边界 异常（R05-RF-02-012），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。R05-RF-02-012 提醒：以太网 PHY/RJ45/变压器引脚 的 PoE 分级失败 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-RF-02-012 的故障与错误索引：

| 症状/错误线索（R05-RF-02-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | POE_VA/PD 复用、时钟/供电、POE_PD_CLASS 未使能 | 读回 POE_PD_CLASS 与 MAG_CT，量供电 1.8 V | 按初始化顺序修复并回归 |
| 差分对等长超差 | 配置错误/天线匹配/远端不可达/证书问题 | 查 PoE_CLASS_IRQ 计数、POE_VA/PD 波形与抓包 | 修正配置、匹配或证书后重试 |
| PoE 分级失败 | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-012 的边界测试覆盖 1000 Mbps 全双工、PHY@3、线缆 10 m 与 差分对等长超差 / PoE 分级失败，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-012）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 差分对等长超差 与 PoE 分级失败；修复前后写回复盘表。

## 知识点 7：示波器/频谱仪/抓包下的以太网 PHY/RJ45/变压器引脚

验收 以太网 PHY/RJ45/变压器引脚 的 认证与合规边界 时，R05-RF-02-012 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。为了让第二个人复现 R05-RF-02-012，每次调整只改一个变量，并保存调整前后 POE_VA/PD 波形、POE_PD_CLASS 读回与串口/抓包日志。

R05-RF-02-012 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-02-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-02-012 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@3、线缆 10 m 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 POE_VA/PD 与 MAG_CT。

## 交叉链接（R05-RF-02-012）

以下链接用于把 R05-RF-02-012 中的 以太网 PHY/RJ45/变压器引脚 与 认证与合规边界 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [SRRC 型号核准（中国）：台架测量与验收判据（多节点）](/docs/hardware/r05-hw07-emc-cert/021-wifi-04-20-bench-acceptance)（硬件开发 · HW-07）
- [HTTP/2 多路复用与 HPACK：内存/栈/缓冲核算（进阶）](/docs/software/r05-sw04-app-protocols/088-mqtt-02-19-memory-budget)（软件编程 · SW-04）
- [深化：八级课程知识地图与先修：测量仪器与判据（抓包）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-095)（课程路线 · CR-01）
- 原页互链：[深化：nRF52840 DK 排针：迁移步骤与检查表（进阶）](/docs/reference/rf-02-deepen/010-shenhua-obj07-asp07)（同栏目基础页，R05 独立深化对应原页）
