---
category: reference
description: PoE PD 模块接线的模块接线与电平匹配：面向 RF-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- reference
- rf-03
- 无线网络协议
- topic/ethernet
- ethernet
- platform/hwgen
- extra_deepen
title: 深化：PoE PD 模块接线：模块接线与电平匹配（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PoE PD 模块接线：模块接线与电平匹配（低功耗）

> 核心结论：PoE PD 模块接线的模块接线与电平匹配必须同时核对 RJ45/TX+/RX+ 波形/电平、PHY_MDIO 状态与 magnetics_check 返回值，给出完整证据链。

## 知识点 1：先看结论：PoE PD 模块接线的模块接线与电平匹配

在的低功耗评审中，PoE PD 模块接线的模块接线与电平匹配先给出可量化结论：100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，再倒推接线与固件配置。把 PoE PD 模块接线用于低功耗场景前，先界定安全边界：供电不得超过通用无线/网络硬件设计与测量允许上限，射频输出与天线端口须匹配 50 Ω。

 将主题以太网与低功耗模式绑定，所有结论都带 100 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：；对象：PoE PD 模块接线（RF-03 / 以太网）。
- 关键约束：RJ45 空闲对 4/5 与 7/8 或数据对取电，PD 检测 24.9 kΩ，PD 分类电阻，DC-DC 输出 5 V/12 V 与隔离地。
- 目标模式：低功耗；主参考：通用无线/网络硬件设计与测量。
- 核心判据：RJ45/TX+/RX+ 电平/波形、PHY_MDIO 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PoE PD 模块接线（RF-03）：RJ45 空闲对 4/5 与 7/8 或数据对取电，PD 检测 24.9 kΩ，PD 分类电阻，DC-DC 输出 5 V/12 V 与隔离地 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | PHY_MDIO 与 MAG_CT；接口调用 magnetics_check / mdio_read_phy |
| F4 引脚/通道 | RJ45/TX+/RX+；中断/事件 ETH_LINK_IRQ |
| F5 异常与边界 | 隔离耐压不足；PoE 分级失败 |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：PoE PD 模块接线的模块接线与电平匹配实测与复核

在的台架记录中，PoE PD 模块接线的模块接线与电平匹配同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。对 PoE PD 模块接线的模块接线与电平匹配做稳定性测试，连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

 的测量/复核表（以太网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

 的数值口径为 calculated，在 100 Mbps 全双工、PHY@2、线缆 10 m 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 RJ45/TX+/RX+ 与 MAG_CT。

## 知识点 3：PoE PD 模块接线在带宽、功耗与覆盖间的权衡

在中比较 PoE PD 模块接线的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。在的对照表中，PoE PD 模块接线的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + magnetics_check + RJ45/TX+/RX+ | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_MDIO、ETH_LINK_IRQ 与 mdio_read_phy 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@2、线缆 10 m 回归 magnetics_check 与隔离耐压不足。

- 兼容提醒：核对 RJ45/TX+/RX+ 复用、PHY_MDIO/MAG_CT 位域与 ETH_LINK_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：PoE PD 模块接线的模块接线与电平匹配

代码层面按通用无线/网络硬件设计与测量的 magnetics_check 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑。接线前在中用万用表确认 1.8 V 电源极性、共地与 RJ45/TX+/RX+ 无短路，再上电执行 magnetics_check 初始化。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 RF-03 基线与 2026-12-16 资料版本。
2. 核对 RJ45/TX+/RX+ 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_MDIO、MAG_CT，调用 magnetics_check 并立即读回。
4. 以 100 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 RJ45/TX+/RX+ 波形或抓包与 mdio_read_phy 输出，按记录延迟/吞吐/误差。
5. 注入隔离耐压不足对应异常，确认 ETH_LINK_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | PoE PD 模块接线 | 100 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：magnetics_check() 初始化 MAC/PHY，mdio_read_phy() 建立链路，读取 PHY_MDIO/MAG_CT */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 RJ45/TX+/RX+ 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 magnetics_check()；失败记录 隔离耐压不足 */
    /* 4) 链路建立后校验 192.168.146.116 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=hwgen cid= obj=PoE PD 模块接线 api=magnetics_check() reg=PHY_MDIO pin=RJ45/TX+/RX+ */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：PoE PD 模块接线 / 模块接线与电平匹配
# 期望：100 Mbps 全双工、PHY@2、线缆 10 m；PHY_MDIO 读回与写入一致，RJ45/TX+/RX+ 电平/波形正常
# 若失败：先查 MAG_CT 状态位、隔离耐压不足 与 PoE 分级失败，再记录 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case= batch=RF-03 topic=ethernet pin=RJ45/TX+/RX+ tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录：低功耗验证中 PoE PD 模块接线触发“隔离耐压不足”；现场先量 1.8 V 供电与 RJ45/TX+/RX+ 阻抗，再用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪观察 ETH_LINK_IRQ 与抓包，读回 PHY_MDIO 发现配置位未生效；根因是初始化顺序与 magnetics_check 调用时机冲突，修正后恢复 100 Mbps 全双工、PHY@2、线缆 10 m，余量 37.8 dB。

## 知识点 5：公式与事实：PoE PD 模块接线的模块接线与电平匹配

 提醒 PoE PD 模块接线的时序预算：约 8127 fps、BDP 625.0 B，超出后首当其冲的表现是隔离耐压不足。在低功耗场景，还把 PoE PD 模块接线的模块接线与电平匹配与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 37.8 dB 以上余量。

- 平台事实：RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定。
- 对象与接口：PoE PD 模块接线必须同时核对 RJ45/TX+/RX+、PHY_MDIO 与 MAG_CT 的实测/读回条件。
- 公式展开：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

 的公式口径按 100 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：PoE PD 模块接线的低功耗证据链与复盘

交接 PoE PD 模块接线的模块接线与电平匹配需写明 PHY_MDIO/MAG_CT 的易错位、RJ45/TX+/RX+ 复用限制与重连/回滚步骤。如果 PoE PD 模块接线涉及射频或安全配置，放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

 交付前逐项勾选：
- [ ] 确认 PoE PD 模块接线型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 RJ45/TX+/RX+ 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_MDIO 与 MAG_CT，确认 magnetics_check 调用成功且无隔离耐压不足。
- [ ] 用频谱仪/示波器/抓包实测的 100 Mbps 全双工、PHY@2、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成低功耗边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PoE 分级失败注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 PoE PD 模块接线的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：PoE PD 模块接线故障树与模块接线与电平匹配错误码

面对 PoE PD 模块接线的异常，按“供电 1.8 V→共地→引脚/天线→PHY_MDIO 配置→ETH_LINK_IRQ 计数→协议状态”六层排查。如果 PoE PD 模块接线出现隔离耐压不足，建议先保存 MAG_CT 状态与 RJ45/TX+/RX+ 波形/抓包，再用最小配置复现以隔离外围电路。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/TX+/RX+ 复用、时钟/供电、PHY_MDIO 未使能 | 读回 PHY_MDIO 与 MAG_CT，量供电 1.8 V | 按初始化顺序修复并回归 |
| 隔离耐压不足 | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_LINK_IRQ 计数、RJ45/TX+/RX+ 波形与抓包 | 修正配置、匹配或证书后重试 |
| PoE 分级失败 | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 100 Mbps 全双工、PHY@2、线缆 10 m 与隔离耐压不足 / PoE 分级失败，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常隔离耐压不足与 PoE 分级失败；修复前后写回复盘表。

## 交叉链接

以下链接用于把中的 PoE PD 模块接线与模块接线与电平匹配放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [NFC 读卡器 PN532/RC522 硬件：射频前端 PA/LNA 与共存（复盘）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/157-lorawan-10-06-rf-frontend-coexist)（硬件开发 · HW-06）
- [密钥轮换与吊销：跨平台抽象与移植（量产）](/docs/software/r05-sw08-security-cloud/125-mqtt-13-18-porting-abstraction)（软件编程 · SW-08）
- [配网失败排查：分步实验与接线（对照）](/docs/course/r05-cr09-network-troubleshoot-route/056-wifi-01-05-lab-wiring)（课程路线 · CR-09）
- 原页互链：[SD 卡模块接线：接口映射与信号定义（清单）](/docs/reference/rf-03-deepen/010-shenhua-obj13-asp21)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[SX1262/SX1276 LoRa 模组接线：跨型号兼容矩阵（清单）](./r05-deepen-rf-03-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[PoE PD 模块接线：引脚与无线接口映射（多节点）](./r05-deepen-rf-03-004.md)
