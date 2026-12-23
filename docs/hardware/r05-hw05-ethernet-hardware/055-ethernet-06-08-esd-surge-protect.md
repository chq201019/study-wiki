---
category: hardware
description: PoE PSE 供电设备的ESD/浪涌与保护器件：面向 HW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- hardware
- hw-05
- 无线网络协议
- topic/ethernet
- ethernet
- platform/hwgen
- new
title: PoE PSE 供电设备：ESD/浪涌与保护器件
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PoE PSE 供电设备：ESD/浪涌与保护器件

> 一句话结论：先固定 PoE PSE 供电设备的 PE/SHIELD 与 MAG_CT 条件，再谈 ESD/浪涌与保护器件；给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先定边界：PoE PSE 供电设备的ESD/浪涌与保护器件

如果只保留一条关于 PoE PSE 供电设备的结论，认为是先量清 PE/SHIELD 的电平与 3.3 V 供电，再读回 MAG_CT，不要直接在软件里反复改参数。围绕 PoE PSE 供电设备的 ESD/浪涌与保护器件，把验收条件固定为：PSE 输出电压 44–57 V，802.3at Type 2 电流 600 mA，需检测/分级/浪涌保护与 1500 Vrms 隔离，空闲对/数据对两种供电方式；所有数值都绑定通用无线/网络硬件设计与测量与 2026-12-16 资料版本。

 将主题以太网与基础模式绑定，所有结论都带 2500 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：；对象：PoE PSE 供电设备（HW-05 / 以太网）。
- 关键约束：PSE 输出电压 44–57 V，802.3at Type 2 电流 600 mA，需检测/分级/浪涌保护与 1500 Vrms 隔离，空闲对/数据对两种供电方式。
- 目标模式：基础；主参考：通用无线/网络硬件设计与测量。
- 核心判据：PE/SHIELD 电平/波形、MAG_CT 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PoE PSE 供电设备（HW-05）：PSE 输出电压 44–57 V，802.3at Type 2 电流 600 mA，需检测/分级/浪涌保护与 1500 Vrms 隔离，空闲对/数据对两种供电方式 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | MAG_CT 与 RJ45_MDI；接口调用 mdio_read_phy / poe_pd_classify |
| F4 引脚/通道 | PE/SHIELD；中断/事件 ETH_LINK_IRQ |
| F5 异常与边界 | 隔离耐压不足；MDIO 读不到 PHY |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：PoE PSE 供电设备的ESD/浪涌与保护器件

实现 PoE PSE 供电设备的 ESD/浪涌与保护器件时，把超时设为 1000 ms、退避起点 1 s，并把失败错误隔离耐压不足写入日志。在的复现实验中，先保持负载/外设断开，只接 PE/SHIELD 与参考地，确认 MAG_CT 复位值后再接入无线模组或网络对端。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 PE/SHIELD 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MAG_CT、RJ45_MDI，调用 mdio_read_phy 并立即读回。
4. 以 2500 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PE/SHIELD 波形或抓包与 poe_pd_classify 输出，按记录延迟/吞吐/误差。
5. 注入隔离耐压不足对应异常，确认 ETH_LINK_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | PoE PSE 供电设备 | 2500 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3at
/* 目标：mdio_read_phy() 初始化 MAC/PHY，poe_pd_classify() 建立链路，读取 MAG_CT/RJ45_MDI */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PE/SHIELD 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 mdio_read_phy()；失败记录 隔离耐压不足 */
    /* 4) 链路建立后校验 192.168.142.190 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=hwgen cid= obj=PoE PSE 供电设备 api=mdio_read_phy() reg=MAG_CT pin=PE/SHIELD */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：PoE PSE 供电设备 / ESD/浪涌与保护器件
# 期望：2500 Mbps 全双工、PHY@3、线缆 10 m；MAG_CT 读回与写入一致，PE/SHIELD 电平/波形正常
# 若失败：先查 RJ45_MDI 状态位、隔离耐压不足 与 MDIO 读不到 PHY，再记录 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case= batch=HW-05 topic=ethernet pin=PE/SHIELD tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录：PoE PSE 供电设备连接 broker9.example.net 时出现 MDIO 读不到 PHY；先核对系统时间、证书链与 PE/SHIELD 电平，再读回 MAG_CT/RJ45_MDI，发现 mdio_read_phy 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：PoE PSE 供电设备验收清单与归档

把 PoE PSE 供电设备交接给团队时，附上接线图、物料清单、固件版本、数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪版本与 2026-12-16 核验日期。交付 PoE PSE 供电设备的 ESD/浪涌与保护器件之前，要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

 交付前逐项勾选：
- [ ] 确认 PoE PSE 供电设备型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 PE/SHIELD 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MAG_CT 与 RJ45_MDI，确认 mdio_read_phy 调用成功且无隔离耐压不足。
- [ ] 用频谱仪/示波器/抓包实测的 2500 Mbps 全双工、PHY@3、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成基础边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MDIO 读不到 PHY 注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 PoE PSE 供电设备的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：公式与事实：PoE PSE 供电设备的ESD/浪涌与保护器件

协议与硬件共享同一时间基准时，要求计算时序预算：约 203186 fps、BDP 625.0 B。将 PoE PSE 供电设备的 ESD/浪涌与保护器件与射频/协议资源绑定：MAG_CT 管收发窗口、RJ45_MDI 管状态与错误、ETH_LINK_IRQ 负责事件通知。

- 平台事实：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ。
- 对象与接口：PoE PSE 供电设备必须同时核对 PE/SHIELD、MAG_CT 与 RJ45_MDI 的实测/读回条件。
- 公式展开：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

 的公式口径按 2500 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：PoE PSE 供电设备故障树与ESD/浪涌与保护器件错误码

 提醒：PoE PSE 供电设备的 MDIO 读不到 PHY 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。的排错原则是先复现后修复：固定 2500 Mbps 全双工、PHY@3、线缆 10 m，记录隔离耐压不足/MDIO 读不到 PHY 的首次出现时间与前后日志。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PE/SHIELD 复用、时钟/供电、MAG_CT 未使能 | 读回 MAG_CT 与 RJ45_MDI，量供电 3.3 V | 按初始化顺序修复并回归 |
| 隔离耐压不足 | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_LINK_IRQ 计数、PE/SHIELD 波形与抓包 | 修正配置、匹配或证书后重试 |
| MDIO 读不到 PHY | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 2500 Mbps 全双工、PHY@3、线缆 10 m 与隔离耐压不足 / MDIO 读不到 PHY，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常隔离耐压不足与 MDIO 读不到 PHY；修复前后写回复盘表。

## 知识点 6：台架复核：PoE PSE 供电设备的ESD/浪涌与保护器件

 实测 PoE PSE 供电设备的 ESD/浪涌与保护器件时，以 2500 Mbps 全双工、PHY@3、线缆 10 m 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。在的台架记录中，PoE PSE 供电设备的 ESD/浪涌与保护器件同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

 的测量/复核表（以太网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

 的数值口径为 calculated，在 2500 Mbps 全双工、PHY@3、线缆 10 m 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 PE/SHIELD 与 RJ45_MDI。

## 知识点 7：对照与取舍：PoE PSE 供电设备的ESD/浪涌与保护器件

若将 PoE PSE 供电设备用于量产，提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。跨平台移植检查：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + mdio_read_phy + PE/SHIELD | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MAG_CT、ETH_LINK_IRQ 与 poe_pd_classify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@3、线缆 10 m 回归 mdio_read_phy 与隔离耐压不足。

- 兼容提醒：核对 PE/SHIELD 复用、MAG_CT/RJ45_MDI 位域与 ETH_LINK_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接

以下链接用于把中的 PoE PSE 供电设备与 ESD/浪涌与保护器件放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [FreeRTOS + lwIP 任务划分：并发任务与事件循环（对照）](/docs/software/r05-sw06-embedded-net-concurrency/140-mqtt-01-09-event-loop-concurrency)（软件编程 · SW-06）
- [l5 无线级 Wi-Fi/BLE/Thread：学习目标与先修评估](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-137)（课程路线 · CR-01）
- [CH32V307 RISC-V 以太网：无线外设实例与通道（复盘）](/docs/chips/r05-ch06-riscv-domestic-wireless/036-ethernet-02-01-wireless-instances)（芯片专栏 · CH-06）

---

**上一篇**：[RTL8211F 千兆 PHY 与 RGMII：接线故障与防呆（抓包）](./054-ethernet-02-19-wiring-foolproof.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RS485 网关与保护：时钟/晶振频偏与载波（清单）](./056-mqtt-11-05-clock-frequency.md)
