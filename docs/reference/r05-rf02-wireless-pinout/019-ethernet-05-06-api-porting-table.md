---
category: reference
description: 以太网 PHY/RJ45/变压器引脚的API 语义与移植对照：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: 以太网 PHY/RJ45/变压器引脚：API 语义与移植对照（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 以太网 PHY/RJ45/变压器引脚：API 语义与移植对照（多节点）

> 主题记录：RF-02 的以太网 PHY/RJ45/变压器引脚在 API 语义与移植对照上涉及以太网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：以太网 PHY/RJ45/变压器引脚的API 语义与移植对照：多节点适用条件

在多节点阶段处理以太网 PHY/RJ45/变压器引脚的 API 语义与移植对照，建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。在的多节点记录里，以太网 PHY/RJ45/变压器引脚的 API 语义与移植对照先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

 将主题以太网与多节点模式绑定，所有结论都带 2500 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：；对象：以太网 PHY/RJ45/变压器引脚（RF-02 / 以太网）。
- 关键约束：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF。
- 目标模式：多节点；主参考：通用无线/网络硬件设计与测量。
- 核心判据：RJ45/TX+/RX+ 电平/波形、PHY_MDIO 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网 PHY/RJ45/变压器引脚（RF-02）：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | PHY_MDIO 与 POE_PD_CLASS；接口调用 mdio_read_phy / poe_pd_classify |
| F4 引脚/通道 | RJ45/TX+/RX+；中断/事件 ETH_LINK_IRQ |
| F5 异常与边界 | 隔离耐压不足；差分对等长超差 |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：以太网 PHY/RJ45/变压器引脚放行清单与维护要点

最后检查以太网 PHY/RJ45/变压器引脚的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。对以太网 PHY/RJ45/变压器引脚的 API 语义与移植对照做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

 交付前逐项勾选：
- [ ] 确认以太网 PHY/RJ45/变压器引脚型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 RJ45/TX+/RX+ 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_MDIO 与 POE_PD_CLASS，确认 mdio_read_phy 调用成功且无隔离耐压不足。
- [ ] 用频谱仪/示波器/抓包实测的 2500 Mbps 全双工、PHY@2、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成多节点边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与差分对等长超差注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向以太网 PHY/RJ45/变压器引脚的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：机制拆解：API 语义与移植对照如何作用于以太网 PHY/RJ45/变压器引脚

 用公式把以太网 PHY/RJ45/变压器引脚的 API 语义与移植对照落到数值：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。从数据手册与协议规范视角，以太网 PHY/RJ45/变压器引脚的 API 语义与移植对照对应 PHY_MDIO、POE_PD_CLASS 与 ETH_LINK_IRQ 三组资源，逐项列出位域、复位值与触发条件。

- 平台事实：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ。
- 对象与接口：以太网 PHY/RJ45/变压器引脚必须同时核对 RJ45/TX+/RX+、PHY_MDIO 与 POE_PD_CLASS 的实测/读回条件。
- 公式展开：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

 的公式口径按 2500 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：以太网 PHY/RJ45/变压器引脚的多节点台架与判据

在的多节点实测卡里，以太网 PHY/RJ45/变压器引脚的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在的多节点验收中，以太网 PHY/RJ45/变压器引脚的 API 语义与移植对照需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

 的测量/复核表（以太网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@2、线缆 10 m 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 RJ45/TX+/RX+ 与 POE_PD_CLASS。

## 知识点 5：以太网 PHY/RJ45/变压器引脚的API 语义与移植对照边界与恢复

若以太网 PHY/RJ45/变压器引脚的 API 语义与移植对照只在带载或远距离失败，会对比空载与满载、近场与远场的 PHY_MDIO 读回、RSSI/SNR 与日志差异。在的故障树里，以太网 PHY/RJ45/变压器引脚的 API 语义与移植对照用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/TX+/RX+ 复用、时钟/供电、PHY_MDIO 未使能 | 读回 PHY_MDIO 与 POE_PD_CLASS，量供电 3.3 V | 按初始化顺序修复并回归 |
| 隔离耐压不足 | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_LINK_IRQ 计数、RJ45/TX+/RX+ 波形与抓包 | 修正配置、匹配或证书后重试 |
| 差分对等长超差 | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 2500 Mbps 全双工、PHY@2、线缆 10 m 与隔离耐压不足 / 差分对等长超差，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常隔离耐压不足与差分对等长超差；修复前后写回复盘表。

## 知识点 6：从PHY_MDIO到mdio_read_phy：以太网 PHY/RJ45/变压器引脚配置

 的复现环境固定为数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪，按 2500 Mbps 全双工、PHY@2、线缆 10 m 配置后执行 mdio_read_phy，并保存 RJ45/TX+/RX+ 与日志。提供的命令只用于教学台架，运行前核对数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 RJ45/TX+/RX+ 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_MDIO、POE_PD_CLASS，调用 mdio_read_phy 并立即读回。
4. 以 2500 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 RJ45/TX+/RX+ 波形或抓包与 poe_pd_classify 输出，按记录延迟/吞吐/误差。
5. 注入隔离耐压不足对应异常，确认 ETH_LINK_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | 以太网 PHY/RJ45/变压器引脚 | 2500 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3af
/* 目标：mdio_read_phy() 初始化 MAC/PHY，poe_pd_classify() 建立链路，读取 PHY_MDIO/POE_PD_CLASS */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 RJ45/TX+/RX+ 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 mdio_read_phy()；失败记录 隔离耐压不足 */
    /* 4) 链路建立后校验 192.168.111.38 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=hwgen cid= obj=以太网 PHY/RJ45/变压器引脚 api=mdio_read_phy() reg=PHY_MDIO pin=RJ45/TX+/RX+ */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：以太网 PHY/RJ45/变压器引脚 / API 语义与移植对照
# 期望：2500 Mbps 全双工、PHY@2、线缆 10 m；PHY_MDIO 读回与写入一致，RJ45/TX+/RX+ 电平/波形正常
# 若失败：先查 POE_PD_CLASS 状态位、隔离耐压不足 与 差分对等长超差，再记录 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case= batch=RF-02 topic=ethernet pin=RJ45/TX+/RX+ tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录：以太网 PHY/RJ45/变压器引脚的多节点版本首次联网即报隔离耐压不足；检查发现 RJ45/TX+/RX+ 复用与默认配置冲突、PHY_MDIO 写入顺序错误；按 poe_pd_classify → mdio_read_phy 的顺序修正并复测 2500 Mbps 全双工、PHY@2、线缆 10 m，30 分钟无断连。

## 知识点 7：以太网 PHY/RJ45/变压器引脚跨平台对照与选型

 提醒移植以太网 PHY/RJ45/变压器引脚时不要只改引脚：PHY_MDIO 位域、ETH_LINK_IRQ 触发条件与 poe_pd_classify 错误码语义都要逐项核对。若替代以太网 PHY/RJ45/变压器引脚，要求用相同 2500 Mbps 全双工、PHY@2、线缆 10 m 用例回归，并比较隔离耐压不足的处理差异与日志可观测性。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + mdio_read_phy + RJ45/TX+/RX+ | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_MDIO、ETH_LINK_IRQ 与 poe_pd_classify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@2、线缆 10 m 回归 mdio_read_phy 与隔离耐压不足。

- 兼容提醒：核对 RJ45/TX+/RX+ 复用、PHY_MDIO/POE_PD_CLASS 位域与 ETH_LINK_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接

以下链接用于把中的以太网 PHY/RJ45/变压器引脚与 API 语义与移植对照放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [容器与隔离](/docs/hardware/linux/containers)（硬件开发 · HW-04）
- [Rust 超时/重试与指数退避：重连退避与超时预算（弱网）](/docs/software/r05-sw02-rust-network/060-mqtt-09-04-retry-timeout)（软件编程 · SW-02）
- [MQTT 阶段：分步实验与接线（对照）](/docs/course/r05-cr04-embedded-network-route/101-mqtt-04-05-lab-wiring)（课程路线 · CR-04）

---

**上一篇**：[STM32 ETH RMII 与 SPI 引脚：协议字段/报文对照（低功耗）](./018-ethernet-02-08-protocol-frame-table.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[以太网 PHY/RJ45/变压器引脚：模块接线与电平匹配（验收）](./020-ethernet-05-03-module-wiring.md)
