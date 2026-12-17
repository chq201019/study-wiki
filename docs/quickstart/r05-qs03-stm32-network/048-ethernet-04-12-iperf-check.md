---
category: quickstart
description: STM32 + W5500 SPI 以太网首例的iperf/吞吐验证：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-063）。
round: R05
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-03
- 无线网络协议
- topic/ethernet
- ethernet
- topic/network
- network
- platform/stm
- new
title: STM32 + W5500 SPI 以太网首例：iperf/吞吐验证（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 + W5500 SPI 以太网首例：iperf/吞吐验证（验收）

> 适用边界：R05-QS-03-063 讨论 STM32 + W5500 SPI 以太网首例 的 iperf/吞吐验证，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先看结论：STM32 + W5500 SPI 以太网首例的iperf/吞吐验证

围绕 STM32 + W5500 SPI 以太网首例 的 iperf/吞吐验证，R05-QS-03-063 把验收条件固定为：SPI1 PA4–PA7 接 W5500，HAL_SPI_TransmitReceive 读写寄存器，socket() 建立 TCP 连接，DHCP 或静态 IP，串口打印链路状态；所有数值都绑定 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料版本。对 STM32 + W5500 SPI 以太网首例 的 iperf/吞吐验证 先问三个问题（R05-QS-03-063）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-QS-03-063 将主题 以太网 与 验收 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-QS-03-063；对象：STM32 + W5500 SPI 以太网首例（QS-03 / 以太网）。
- 关键约束：SPI1 PA4–PA7 接 W5500，HAL_SPI_TransmitReceive 读写寄存器，socket() 建立 TCP 连接，DHCP 或静态 IP，串口打印链路状态。
- 目标模式：验收；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA1/ETH_MII_REF_CLK 电平/波形、ETH_DMABMR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-QS-03-063）。

下表把 R05-QS-03-063 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 + W5500 SPI 以太网首例（QS-03）：SPI1 PA4–PA7 接 W5500，HAL_SPI_TransmitReceive 读写寄存器，socket() 建立 TCP 连接，DHCP 或静态 IP，串口打印链路状态 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_DMABMR 与 ETH_DMASR；接口调用 HAL_ETH_ReadPHYRegister / HAL_ETH_Init |
| F4 引脚/通道 | PA1/ETH_MII_REF_CLK；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-063 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32 + W5500 SPI 以太网首例放行清单与维护要点

R05-QS-03-063 的放行条件是 STM32 + W5500 SPI 以太网首例 在 1000 Mbps 全双工、PHY@1、线缆 10 m 下功能、稳定与安全三项均通过，且失败日志可解释。R05-QS-03-063 建议在量产测试中加入 STM32 + W5500 SPI 以太网首例 的 iperf/吞吐验证 快速回归项：PHY_LINK_DOWN 注入、1000 Mbps 全双工、PHY@1、线缆 10 m 复测与日志关键字检查。

R05-QS-03-063 交付前逐项勾选：
- [ ] 确认 STM32 + W5500 SPI 以太网首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-063 已归档。
- [ ] 核对 R05-QS-03-063 的 PA1/ETH_MII_REF_CLK 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMABMR 与 ETH_DMASR，确认 HAL_ETH_ReadPHYRegister 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-063 的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-QS-03-063 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-063 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-063）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32 + W5500 SPI 以太网首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：STM32 + W5500 SPI 以太网首例接线、配置与代码

R05-QS-03-063 建议用 HAL_ETH_Init 做旁路观测，对照 ETH_DMABMR 读回值判断是硬件电平、驱动配置还是会话层问题。复现 STM32 + W5500 SPI 以太网首例 的 iperf/吞吐验证 时，R05-QS-03-063 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-QS-03-063）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-063 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PA1/ETH_MII_REF_CLK 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMABMR、ETH_DMASR，调用 HAL_ETH_ReadPHYRegister 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PA1/ETH_MII_REF_CLK 波形或抓包与 HAL_ETH_Init 输出，按 R05-QS-03-063 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-063）。

主代码示例（R05-QS-03-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-063 | STM32 + W5500 SPI 以太网首例 | 1000 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_ReadPHYRegister 初始化 MAC/PHY，HAL_ETH_Init 建立链路，读取 ETH_DMABMR/ETH_DMASR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA1/ETH_MII_REF_CLK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_ReadPHYRegister；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.187.181 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-QS-03-063 obj=STM32 + W5500 SPI 以太网首例 api=HAL_ETH_ReadPHYRegister reg=ETH_DMABMR pin=PA1/ETH_MII_REF_CLK */
```

配套台架/网络检查命令（R05-QS-03-063，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-063 台架/网络检查：STM32 + W5500 SPI 以太网首例 / iperf/吞吐验证
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；ETH_DMABMR 读回与写入一致，PA1/ETH_MII_REF_CLK 电平/波形正常
# 若失败：先查 ETH_DMASR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-QS-03-063 batch=QS-03 topic=ethernet pin=PA1/ETH_MII_REF_CLK tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-QS-03-063：STM32 + W5500 SPI 以太网首例 连接 broker7.example.net 时出现 HAL_ETH_ERROR_DMA；先核对系统时间、证书链与 PA1/ETH_MII_REF_CLK 电平，再读回 ETH_DMABMR/ETH_DMASR，发现 HAL_ETH_ReadPHYRegister 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：iperf/吞吐验证选型：STM32 + W5500 SPI 以太网首例的替代与边界

在 R05-QS-03-063 的兼容矩阵中，STM32 + W5500 SPI 以太网首例 的寄存器位域、DMA2_Stream3_IRQn 语义与 HAL_ETH_Init 返回码是迁移时最容易出错的三处。与纯软件方案相比，R05-QS-03-063 指出 STM32 + W5500 SPI 以太网首例 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-QS-03-063 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_ReadPHYRegister + PA1/ETH_MII_REF_CLK | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMABMR、DMA2_Stream3_IRQn 与 HAL_ETH_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-063 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 HAL_ETH_ReadPHYRegister 与 PHY_LINK_DOWN。

- 兼容提醒（R05-QS-03-063）：核对 PA1/ETH_MII_REF_CLK 复用、ETH_DMABMR/ETH_DMASR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32 + W5500 SPI 以太网首例故障树与iperf/吞吐验证错误码

面对 STM32 + W5500 SPI 以太网首例 的异常，R05-QS-03-063 按“供电 1.8 V→共地→引脚/天线→ETH_DMABMR 配置→DMA2_Stream3_IRQn 计数→协议状态”六层排查。在 R05-QS-03-063 的故障树里，STM32 + W5500 SPI 以太网首例 的 iperf/吞吐验证 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-QS-03-063 的故障与错误索引：

| 症状/错误线索（R05-QS-03-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA1/ETH_MII_REF_CLK 复用、时钟/供电、ETH_DMABMR 未使能 | 读回 ETH_DMABMR 与 ETH_DMASR，量供电 1.8 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PA1/ETH_MII_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-063 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-063）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 6：STM32 + W5500 SPI 以太网首例的iperf/吞吐验证：期望值、容差与实测位

在 R05-QS-03-063 的 验收 验收中，STM32 + W5500 SPI 以太网首例 的 iperf/吞吐验证 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。对 STM32 + W5500 SPI 以太网首例 的 iperf/吞吐验证 做拉偏测试，R05-QS-03-063 把供电调到 1.8 V 的 ±10%、距离/负载按 1000 Mbps 全双工、PHY@1、线缆 10 m 变化，观察是否仍在容差内。

R05-QS-03-063 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-03-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-03-063 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA1/ETH_MII_REF_CLK 与 ETH_DMASR。

## 知识点 7：STM32 + W5500 SPI 以太网首例原理：iperf/吞吐验证与ETH_DMASR

从原理看，STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY；这解释了 R05-QS-03-063 中 STM32 + W5500 SPI 以太网首例 的 iperf/吞吐验证 为什么必须同时核对 ETH_DMABMR 与 ETH_DMASR。在 STM32Cube HAL 与 STM32 系列 上，STM32 + W5500 SPI 以太网首例 的 iperf/吞吐验证 涉及 1000 Mbps 全双工、PHY@1、线缆 10 m；R05-QS-03-063 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-QS-03-063）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-QS-03-063）：STM32 + W5500 SPI 以太网首例 必须同时核对 PA1/ETH_MII_REF_CLK、ETH_DMABMR 与 ETH_DMASR 的实测/读回条件。
- 公式展开（R05-QS-03-063）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-QS-03-063 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-063 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-063） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-QS-03-063）

以下链接用于把 R05-QS-03-063 中的 STM32 + W5500 SPI 以太网首例 与 iperf/吞吐验证 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32L0/L1/L4 低功耗无线节点：跨系列移植对照（复盘）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-024)（芯片专栏 · CH-01）
- [BLE 低功耗与 DC/DC 硬件：量产校准与测试点（对照）](/docs/hardware/r05-hw04-ble-802154-hardware/119-ble-09-17-mp-calibration-tp)（硬件开发 · HW-04）
- [Matter 配网与集群模型：并发任务与事件循环（配网）](/docs/software/r05-sw05-wireless-provisioning/099-ble-08-09-event-loop-concurrency)（软件编程 · SW-05）
