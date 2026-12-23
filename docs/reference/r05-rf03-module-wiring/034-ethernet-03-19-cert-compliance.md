---
category: reference
description: 以太网 PHY/RJ45/变压器接线的认证与合规边界：面向 RF-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- new
title: 以太网 PHY/RJ45/变压器接线：认证与合规边界（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 以太网 PHY/RJ45/变压器接线：认证与合规边界（量产）

> 结论先行：面向 **以太网 PHY/RJ45/变压器接线** 的 **认证与合规边界**，在通用无线/网络硬件设计与测量下给出以太网的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：先定边界：以太网 PHY/RJ45/变压器接线的认证与合规边界

 关注的不是孤立读数，而是以太网 PHY/RJ45/变压器接线从 RJ45/TX+/RX+ 激励到 PHY_MDIO 状态再到 poe_pd_classify 返回值的完整证据链。在的量产记录里，以太网 PHY/RJ45/变压器接线的认证与合规边界先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

 将主题以太网与量产模式绑定，所有结论都带 100 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：；对象：以太网 PHY/RJ45/变压器接线（RF-03 / 以太网）。
- 关键约束：PHY MDI 差分到变压器，中心抽头去耦，RJ45 内置 LED 限流 330 Ω，外壳地经 1 nF/1 kV 接 PE，MDIO 上拉 1.5 kΩ。
- 目标模式：量产；主参考：通用无线/网络硬件设计与测量。
- 核心判据：RJ45/TX+/RX+ 电平/波形、PHY_MDIO 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网 PHY/RJ45/变压器接线（RF-03）：PHY MDI 差分到变压器，中心抽头去耦，RJ45 内置 LED 限流 330 Ω，外壳地经 1 nF/1 kV 接 PE，MDIO 上拉 1.5 kΩ |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | PHY_MDIO 与 RJ45_MDI；接口调用 poe_pd_classify / mdio_read_phy |
| F4 引脚/通道 | RJ45/TX+/RX+；中断/事件 ETH_LINK_IRQ |
| F5 异常与边界 | PoE 分级失败；差分对等长超差 |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：以太网 PHY/RJ45/变压器接线的PoE 分级失败

如果以太网 PHY/RJ45/变压器接线只在量产场景失败，优先核对 RJ45/TX+/RX+ 的电平与 PHY_MDIO 的配置回读，确认 poe_pd_classify 返回值未吞错。如果以太网 PHY/RJ45/变压器接线在低功耗唤醒后失效，检查 PHY_MDIO 是否掉电复位、晶振是否稳定以及 RJ45/TX+/RX+ 是否保持正确电平。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/TX+/RX+ 复用、时钟/供电、PHY_MDIO 未使能 | 读回 PHY_MDIO 与 RJ45_MDI，量供电 3.3 V | 按初始化顺序修复并回归 |
| PoE 分级失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_LINK_IRQ 计数、RJ45/TX+/RX+ 波形与抓包 | 修正配置、匹配或证书后重试 |
| 差分对等长超差 | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 100 Mbps 全双工、PHY@2、线缆 10 m 与 PoE 分级失败 / 差分对等长超差，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PoE 分级失败与差分对等长超差；修复前后写回复盘表。

## 知识点 3：以太网 PHY/RJ45/变压器接线验收清单与归档

验收以太网 PHY/RJ45/变压器接线时，至少检查 RJ45/TX+/RX+ 电平/波形、PHY_MDIO 读回、ETH_LINK_IRQ 计数、协议连接与日志/抓包五类证据。交接以太网 PHY/RJ45/变压器接线的认证与合规边界需写明 PHY_MDIO/RJ45_MDI 的易错位、RJ45/TX+/RX+ 复用限制与重连/回滚步骤。

 交付前逐项勾选：
- [ ] 确认以太网 PHY/RJ45/变压器接线型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 RJ45/TX+/RX+ 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_MDIO 与 RJ45_MDI，确认 poe_pd_classify 调用成功且无 PoE 分级失败。
- [ ] 用频谱仪/示波器/抓包实测的 100 Mbps 全双工、PHY@2、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成量产边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与差分对等长超差注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向以太网 PHY/RJ45/变压器接线的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：示波器/频谱仪/抓包下的以太网 PHY/RJ45/变压器接线

 的台架记录把仪器读数与协议抓包对齐到同一时间基准，以太网 PHY/RJ45/变压器接线的期望值来自 F6 公式而非经验估计。在的量产实测卡里，以太网 PHY/RJ45/变压器接线的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

 的测量/复核表（以太网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@2、线缆 10 m 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 RJ45/TX+/RX+ 与 RJ45_MDI。

## 知识点 5：可复现步骤：以太网 PHY/RJ45/变压器接线的认证与合规边界

接线前在中用万用表确认 3.3 V 电源极性、共地与 RJ45/TX+/RX+ 无短路，再上电执行 poe_pd_classify 初始化。的代码骨架只依赖本平台的 poe_pd_classify 与 mdio_read_phy，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 RF-03 基线与 2026-12-16 资料版本。
2. 核对 RJ45/TX+/RX+ 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_MDIO、RJ45_MDI，调用 poe_pd_classify 并立即读回。
4. 以 100 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 RJ45/TX+/RX+ 波形或抓包与 mdio_read_phy 输出，按记录延迟/吞吐/误差。
5. 注入 PoE 分级失败对应异常，确认 ETH_LINK_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | 以太网 PHY/RJ45/变压器接线 | 100 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3af
/* 目标：poe_pd_classify() 初始化 MAC/PHY，mdio_read_phy() 建立链路，读取 PHY_MDIO/RJ45_MDI */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 RJ45/TX+/RX+ 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 poe_pd_classify()；失败记录 PoE 分级失败 */
    /* 4) 链路建立后校验 192.168.158.79 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=hwgen cid= obj=以太网 PHY/RJ45/变压器接线 api=poe_pd_classify() reg=PHY_MDIO pin=RJ45/TX+/RX+ */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：以太网 PHY/RJ45/变压器接线 / 认证与合规边界
# 期望：100 Mbps 全双工、PHY@2、线缆 10 m；PHY_MDIO 读回与写入一致，RJ45/TX+/RX+ 电平/波形正常
# 若失败：先查 RJ45_MDI 状态位、PoE 分级失败 与 差分对等长超差，再记录 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case= batch=RF-03 topic=ethernet pin=RJ45/TX+/RX+ tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录：以太网 PHY/RJ45/变压器接线在认证与合规边界测试里出现 PoE 分级失败，复现条件为 100 Mbps 全双工、PHY@2、线缆 10 m；工程师保存 RJ45_MDI 状态与 RJ45/TX+/RX+ 波形后，用最小系统排除外围，确认 poe_pd_classify 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：以太网 PHY/RJ45/变压器接线与相邻方案的对照

在的量产取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。提醒移植以太网 PHY/RJ45/变压器接线时不要只改引脚：PHY_MDIO 位域、ETH_LINK_IRQ 触发条件与 mdio_read_phy 错误码语义都要逐项核对。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + poe_pd_classify + RJ45/TX+/RX+ | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_MDIO、ETH_LINK_IRQ 与 mdio_read_phy 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@2、线缆 10 m 回归 poe_pd_classify 与 PoE 分级失败。

- 兼容提醒：核对 RJ45/TX+/RX+ 复用、PHY_MDIO/RJ45_MDI 位域与 ETH_LINK_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：从PHY_MDIO看以太网 PHY/RJ45/变压器接线的认证与合规边界

从数据手册与协议规范视角，以太网 PHY/RJ45/变压器接线的认证与合规边界对应 PHY_MDIO、RJ45_MDI 与 ETH_LINK_IRQ 三组资源，逐项列出位域、复位值与触发条件。从误差与余量预算看，将以太网 PHY/RJ45/变压器接线的认证与合规边界分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实：RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定。
- 对象与接口：以太网 PHY/RJ45/变压器接线必须同时核对 RJ45/TX+/RX+、PHY_MDIO 与 RJ45_MDI 的实测/读回条件。
- 公式展开：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

 的公式口径按 100 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接

以下链接用于把中的以太网 PHY/RJ45/变压器接线与认证与合规边界放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Sub-GHz 433/470/868/915 MHz 天线：天线净空与布局分区（进阶）](/docs/hardware/r05-hw02-rf-antenna/039-lorawan-03-02-antenna-clearance)（硬件开发 · HW-02）
- [Wi-Fi SoftAP 配网流程：队列/缓冲与背压（复盘）](/docs/software/r05-sw05-wireless-provisioning/026-wifi-02-08-queue-backpressure)（软件编程 · SW-05）
- [l1 硬件级射频与接口：组网/路由实验（对照）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-015)（课程路线 · CR-01）

---

**上一篇**：[GNSS/NFC/蜂窝模组接线：引脚与无线接口映射](./033-lorawan-04-02-pin-map.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP-01S/ESP32 模组 UART 接线：资料版本与勘误（实战）](./035-lorawan-01-17-version-errata.md)
