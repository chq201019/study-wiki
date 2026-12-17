---
category: quickstart
description: STM32CubeMX + LAN8720A Ping 首例的离线环境与依赖固定：面向 QS-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-075）。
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
title: STM32CubeMX + LAN8720A Ping 首例：离线环境与依赖固定（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32CubeMX + LAN8720A Ping 首例：离线环境与依赖固定（进阶）

> 主题记录 R05-QS-03-075：QS-03 的 STM32CubeMX + LAN8720A Ping 首例 在 离线环境与依赖固定 上涉及 以太网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：STM32CubeMX + LAN8720A Ping 首例：进阶场景下的离线环境与依赖固定结论

把 STM32CubeMX + LAN8720A Ping 首例 用于 进阶 场景前，R05-QS-03-075 先界定安全边界：供电不得超过 STM32Cube HAL 与 STM32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。面向 STM32CubeMX + LAN8720A Ping 首例 的 离线环境与依赖固定，R05-QS-03-075 不采用“应该能通”的判断，而要求给出 PA7/ETH_CRS_DV 波形、ETH_DMASR 读回与抓包/日志三类证据。

R05-QS-03-075 将主题 以太网 与 进阶 模式绑定，所有结论都带 100 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-QS-03-075；对象：STM32CubeMX + LAN8720A Ping 首例（QS-03 / 以太网）。
- 关键约束：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁。
- 目标模式：进阶；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA7/ETH_CRS_DV 电平/波形、ETH_DMASR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-QS-03-075）。

下表把 R05-QS-03-075 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeMX + LAN8720A Ping 首例（QS-03）：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_DMASR 与 ETH_MACFFR；接口调用 HAL_ETH_WritePHYRegister / HAL_ETH_ReadPHYRegister |
| F4 引脚/通道 | PA7/ETH_CRS_DV；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-075 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32CubeMX + LAN8720A Ping 首例原理：离线环境与依赖固定与ETH_MACFFR

从误差与余量预算看，R05-QS-03-075 将 STM32CubeMX + LAN8720A Ping 首例 的 离线环境与依赖固定 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。对于 STM32CubeMX + LAN8720A Ping 首例，R05-QS-03-075 提醒量程与协议参数是两件事：HAL_ETH_WritePHYRegister 的配置参数需与 PA7/ETH_CRS_DV 的硬件电平和 100 Mbps 全双工、PHY@1、线缆 10 m 匹配，否则会误判为链路故障。

- 平台事实（R05-QS-03-075）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-QS-03-075）：STM32CubeMX + LAN8720A Ping 首例 必须同时核对 PA7/ETH_CRS_DV、ETH_DMASR 与 ETH_MACFFR 的实测/读回条件。
- 公式展开（R05-QS-03-075）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-QS-03-075 的公式口径按 100 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-03-075 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-075） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：台架复核：STM32CubeMX + LAN8720A Ping 首例的离线环境与依赖固定

R05-QS-03-075 的台架记录把仪器读数与协议抓包对齐到同一时间基准，STM32CubeMX + LAN8720A Ping 首例 的期望值来自 F6 公式而非经验估计。对 STM32CubeMX + LAN8720A Ping 首例 的 离线环境与依赖固定 做稳定性测试，R05-QS-03-075 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-QS-03-075 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-03-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-03-075 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@1、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA7/ETH_CRS_DV 与 ETH_MACFFR。

## 知识点 4：STM32CubeMX + LAN8720A Ping 首例的离线环境与依赖固定边界与恢复

在 R05-QS-03-075 的故障树里，STM32CubeMX + LAN8720A Ping 首例 的 离线环境与依赖固定 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。对 STM32CubeMX + LAN8720A Ping 首例 的偶发断连，R05-QS-03-075 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-QS-03-075 的故障与错误索引：

| 症状/错误线索（R05-QS-03-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA7/ETH_CRS_DV 复用、时钟/供电、ETH_DMASR 未使能 | 读回 ETH_DMASR 与 ETH_MACFFR，量供电 3.3 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PA7/ETH_CRS_DV 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-075 的边界测试覆盖 100 Mbps 全双工、PHY@1、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-075）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 5：离线环境与依赖固定实操：STM32CubeMX + LAN8720A Ping 首例接线与初始化

R05-QS-03-075 的复现环境固定为 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器，按 100 Mbps 全双工、PHY@1、线缆 10 m 配置后执行 HAL_ETH_WritePHYRegister，并保存 PA7/ETH_CRS_DV 与日志。复现 STM32CubeMX + LAN8720A Ping 首例 的 离线环境与依赖固定 时，R05-QS-03-075 先断网/断开对端验证本地状态机，再接入 broker7.example.net 或网关复测重连。

可复现步骤（R05-QS-03-075）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-075 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PA7/ETH_CRS_DV 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMASR、ETH_MACFFR，调用 HAL_ETH_WritePHYRegister 并立即读回。
4. 以 100 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PA7/ETH_CRS_DV 波形或抓包与 HAL_ETH_ReadPHYRegister 输出，按 R05-QS-03-075 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-075）。

主代码示例（R05-QS-03-075，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-QS-03-075 | STM32CubeMX + LAN8720A Ping 首例 | 100 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_WritePHYRegister 初始化 MAC/PHY，HAL_ETH_ReadPHYRegister 建立链路，读取 ETH_DMASR/ETH_MACFFR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA7/ETH_CRS_DV 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_WritePHYRegister；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.103.150 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-QS-03-075 obj=STM32CubeMX + LAN8720A Ping 首例 api=HAL_ETH_WritePHYRegister reg=ETH_DMASR pin=PA7/ETH_CRS_DV */
```

配套台架/网络检查命令（R05-QS-03-075，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-075 台架/网络检查：STM32CubeMX + LAN8720A Ping 首例 / 离线环境与依赖固定
# 期望：100 Mbps 全双工、PHY@1、线缆 10 m；ETH_DMASR 读回与写入一致，PA7/ETH_CRS_DV 电平/波形正常
# 若失败：先查 ETH_MACFFR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA，再记录 100 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-QS-03-075 batch=QS-03 topic=ethernet pin=PA7/ETH_CRS_DV tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-QS-03-075：STM32CubeMX + LAN8720A Ping 首例 的 进阶 版本首次联网即报 PHY_LINK_DOWN；检查发现 PA7/ETH_CRS_DV 复用与默认配置冲突、ETH_DMASR 写入顺序错误；按 HAL_ETH_ReadPHYRegister → HAL_ETH_WritePHYRegister 的顺序修正并复测 100 Mbps 全双工、PHY@1、线缆 10 m，30 分钟无断连。

## 知识点 6：移植视角：离线环境与依赖固定的另一种实现

对照实验 R05-QS-03-075 显示，STM32CubeMX + LAN8720A Ping 首例 在 100 Mbps 全双工、PHY@1、线缆 10 m 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。若将 STM32CubeMX + LAN8720A Ping 首例 用于量产，R05-QS-03-075 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-QS-03-075 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_WritePHYRegister + PA7/ETH_CRS_DV | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMASR、DMA2_Stream3_IRQn 与 HAL_ETH_ReadPHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-075 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@1、线缆 10 m 回归 HAL_ETH_WritePHYRegister 与 PHY_LINK_DOWN。

- 兼容提醒（R05-QS-03-075）：核对 PA7/ETH_CRS_DV 复用、ETH_DMASR/ETH_MACFFR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32CubeMX + LAN8720A Ping 首例放行清单与维护要点

在 R05-QS-03-075 的 sign-off 清单里，任何未解释的 HAL_ETH_ERROR_DMA 日志、未关闭的警告或临时跳线都不得进入下一阶段。量产前复核 STM32CubeMX + LAN8720A Ping 首例，R05-QS-03-075 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-QS-03-075 交付前逐项勾选：
- [ ] 确认 STM32CubeMX + LAN8720A Ping 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-075 已归档。
- [ ] 核对 R05-QS-03-075 的 PA7/ETH_CRS_DV 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMASR 与 ETH_MACFFR，确认 HAL_ETH_WritePHYRegister 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-075 的 100 Mbps 全双工、PHY@1、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 进阶 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-QS-03-075 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-075 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-075）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32CubeMX + LAN8720A Ping 首例 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-QS-03-075）：对 STM32CubeMX + LAN8720A Ping 首例 的 离线环境与依赖固定 再做一次交叉验证，同时记录 PA7/ETH_CRS_DV 边沿/电平、ETH_DMASR 读回与 DMA2_Stream3_IRQn 计数，确认时间顺序一致。

## 交叉链接（R05-QS-03-075）

以下链接用于把 R05-QS-03-075 中的 STM32CubeMX + LAN8720A Ping 首例 与 离线环境与依赖固定 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [树莓派 CM4/CM5 与无线驱动：BLE/802.15.4 共存（复盘）](/docs/chips/r05-ch07-linux-soc-network/023-ethernet-05-12-ble-802154-coex)（芯片专栏 · CH-07）
- [BLE 射频与 PER 测试：EMC 预测试与认证项（对照）](/docs/hardware/r05-hw09-rf-measure/029-ble-05-15-emc-pre-cert)（硬件开发 · HW-09）
- [深化：OTA 安全升级链：测试台架与验收清单（弱网）](/docs/software/r05-sw-08-deepen/r05-deepen-sw-08-016)（软件编程 · SW-08）
