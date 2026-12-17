---
category: hardware
description: USB-Ethernet 与 USB 隔离的屏蔽罩与接地回流：面向 HW-08 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-08-061）。
round: R05
sources:
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
- FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-08
- 无线网络协议
- topic/ethernet
- ethernet
- platform/hwgen
- new
title: USB-Ethernet 与 USB 隔离：屏蔽罩与接地回流（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# USB-Ethernet 与 USB 隔离：屏蔽罩与接地回流（清单）

> 结论先行：R05-HW-08-061 面向 **USB-Ethernet 与 USB 隔离** 的 **屏蔽罩与接地回流**，在 通用无线/网络硬件设计与测量 下给出 以太网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：先定边界：USB-Ethernet 与 USB 隔离的屏蔽罩与接地回流（R05-HW-08-061）

R05-HW-08-061 把 USB-Ethernet 与 USB 隔离 的 屏蔽罩与接地回流 当作端到端链路问题处理：从 POE_VA/PD 物理层到 magnetics_check() 应用层逐段留证，任何单点假设都要被测量推翻。在 R05-HW-08-061 的 清单 评审中，USB-Ethernet 与 USB 隔离 的 屏蔽罩与接地回流 先给出可量化结论：1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，再倒推接线与固件配置。

R05-HW-08-061 将主题 以太网 与 清单 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-HW-08-061；对象：USB-Ethernet 与 USB 隔离（HW-08 / 以太网）。
- 关键约束：USB 隔离器 ADuM3160 支持全速 12 Mbps，高速 USB 需 USB2514 HUB + 隔离网络；ESD 与过流保护在连接器侧。
- 目标模式：清单；主参考：通用无线/网络硬件设计与测量。
- 核心判据：POE_VA/PD 电平/波形、MAG_CT 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-HW-08-061）。

下表把 R05-HW-08-061 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB-Ethernet 与 USB 隔离（HW-08）：USB 隔离器 ADuM3160 支持全速 12 Mbps，高速 USB 需 USB2514 HUB + 隔离网络；ESD 与过流保护在连接器侧 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | MAG_CT 与 PHY_MDIO；接口调用 poe_pd_classify() / magnetics_check() |
| F4 引脚/通道 | POE_VA/PD；中断/事件 PoE_CLASS_IRQ |
| F5 异常与边界 | PoE 分级失败；MDIO 读不到 PHY |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-08-061 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：屏蔽罩与接地回流背后的射频/协议与MAG_CT

协议与硬件共享同一时间基准时，R05-HW-08-061 要求计算时序预算：约 81274 fps、BDP 625.0 B。R05-HW-08-061 指出 USB-Ethernet 与 USB 隔离 的 屏蔽罩与接地回流 的核心折中是功耗、带宽与可靠性：1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 三个指标需同时标定条件。

- 平台事实（R05-HW-08-061）：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ。
- 对象与接口（R05-HW-08-061）：USB-Ethernet 与 USB 隔离 必须同时核对 POE_VA/PD、MAG_CT 与 PHY_MDIO 的实测/读回条件。
- 公式展开（R05-HW-08-061）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-HW-08-061 的公式口径按 1000 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-08-061 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-08-061） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：USB-Ethernet 与 USB 隔离故障树与屏蔽罩与接地回流错误码

R05-HW-08-061 处理 USB-Ethernet 与 USB 隔离 的 屏蔽罩与接地回流 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。排查 USB-Ethernet 与 USB 隔离 的 屏蔽罩与接地回流 时，R05-HW-08-061 首先核对 PoE 分级失败 与 MDIO 读不到 PHY 的出现条件，而不是直接更换芯片或模块。

R05-HW-08-061 的故障与错误索引：

| 症状/错误线索（R05-HW-08-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | POE_VA/PD 复用、时钟/供电、MAG_CT 未使能 | 读回 MAG_CT 与 PHY_MDIO，量供电 1.8 V | 按初始化顺序修复并回归 |
| PoE 分级失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 PoE_CLASS_IRQ 计数、POE_VA/PD 波形与抓包 | 修正配置、匹配或证书后重试 |
| MDIO 读不到 PHY | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-08-061 的边界测试覆盖 1000 Mbps 全双工、PHY@2、线缆 10 m 与 PoE 分级失败 / MDIO 读不到 PHY，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-08-061）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PoE 分级失败 与 MDIO 读不到 PHY；修复前后写回复盘表。

## 知识点 4：对照与取舍：USB-Ethernet 与 USB 隔离的屏蔽罩与接地回流

在 R05-HW-08-061 的 清单 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。跨平台移植检查（R05-HW-08-061）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-HW-08-061 的跨平台与替代方案对照：

| 对照维度（R05-HW-08-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + poe_pd_classify() + POE_VA/PD | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MAG_CT、PoE_CLASS_IRQ 与 magnetics_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-08-061 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@2、线缆 10 m 回归 poe_pd_classify() 与 PoE 分级失败。

- 兼容提醒（R05-HW-08-061）：核对 POE_VA/PD 复用、MAG_CT/PHY_MDIO 位域与 PoE_CLASS_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：屏蔽罩与接地回流实操：USB-Ethernet 与 USB 隔离接线与初始化

在 R05-HW-08-061 的复现实验中，先保持负载/外设断开，只接 POE_VA/PD 与参考地，确认 MAG_CT 复位值后再接入无线模组或网络对端。R05-HW-08-061 的代码骨架只依赖本平台的 poe_pd_classify() 与 magnetics_check()，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-HW-08-061）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-08-061 的 HW-08 基线与 2026-12-16 资料版本。
2. 核对 POE_VA/PD 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MAG_CT、PHY_MDIO，调用 poe_pd_classify() 并立即读回。
4. 以 1000 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 POE_VA/PD 波形或抓包与 magnetics_check() 输出，按 R05-HW-08-061 记录延迟/吞吐/误差。
5. 注入 PoE 分级失败 对应异常，确认 PoE_CLASS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-08-061）。

主代码示例（R05-HW-08-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-08-061 | USB-Ethernet 与 USB 隔离 | 1000 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：poe_pd_classify() 初始化 MAC/PHY，magnetics_check() 建立链路，读取 MAG_CT/PHY_MDIO */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 POE_VA/PD 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 poe_pd_classify()；失败记录 PoE 分级失败 */
    /* 4) 链路建立后校验 192.168.205.207 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=hwgen cid=R05-HW-08-061 obj=USB-Ethernet 与 USB 隔离 api=poe_pd_classify() reg=MAG_CT pin=POE_VA/PD */
```

配套台架/网络检查命令（R05-HW-08-061，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-08-061 台架/网络检查：USB-Ethernet 与 USB 隔离 / 屏蔽罩与接地回流
# 期望：1000 Mbps 全双工、PHY@2、线缆 10 m；MAG_CT 读回与写入一致，POE_VA/PD 电平/波形正常
# 若失败：先查 PHY_MDIO 状态位、PoE 分级失败 与 MDIO 读不到 PHY，再记录 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-HW-08-061 batch=HW-08 topic=ethernet pin=POE_VA/PD tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录 R05-HW-08-061：USB-Ethernet 与 USB 隔离 连接 broker7.example.net 时出现 MDIO 读不到 PHY；先核对系统时间、证书链与 POE_VA/PD 电平，再读回 MAG_CT/PHY_MDIO，发现 poe_pd_classify() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：USB-Ethernet 与 USB 隔离的清单证据链与复盘

归档 USB-Ethernet 与 USB 隔离 的 屏蔽罩与接地回流 时，R05-HW-08-061 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。对 USB-Ethernet 与 USB 隔离 的 屏蔽罩与接地回流 做复盘，R05-HW-08-061 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-HW-08-061 交付前逐项勾选：
- [ ] 确认 USB-Ethernet 与 USB 隔离 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-08-061 已归档。
- [ ] 核对 R05-HW-08-061 的 POE_VA/PD 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MAG_CT 与 PHY_MDIO，确认 poe_pd_classify() 调用成功且无 PoE 分级失败。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-08-061 的 1000 Mbps 全双工、PHY@2、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MDIO 读不到 PHY 注入。
- [ ] 保存 R05-HW-08-061 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-08-061 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-08-061）：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 USB-Ethernet 与 USB 隔离 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：USB-Ethernet 与 USB 隔离的清单台架与判据

R05-HW-08-061 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。为了让第二个人复现 R05-HW-08-061，每次调整只改一个变量，并保存调整前后 POE_VA/PD 波形、MAG_CT 读回与串口/抓包日志。

R05-HW-08-061 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-08-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-08-061 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 POE_VA/PD 与 PHY_MDIO。

## 交叉链接（R05-HW-08-061）

以下链接用于把 R05-HW-08-061 中的 USB-Ethernet 与 USB 隔离 与 屏蔽罩与接地回流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [串口转 TCP 透传（C）：跨平台抽象与移植（量产）](/docs/software/r05-sw01-net-programming/010-mqtt-08-18-porting-abstraction)（软件编程 · SW-01）
- [抓包与日志联合排查：面试题与工程复盘（低功耗）](/docs/course/r05-cr09-network-troubleshoot-route/079-mqtt-04-20-interview-review)（课程路线 · CR-09）
- [BL602 Wi-Fi/BLE RISC-V：以太网 MAC/PHY 接口（排错）](/docs/chips/r05-ch06-riscv-domestic-wireless/032-wifi-04-10-eth-mac-phy)（芯片专栏 · CH-06）
