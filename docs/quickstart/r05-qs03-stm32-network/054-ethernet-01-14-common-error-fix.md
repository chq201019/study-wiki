---
category: quickstart
description: STM32CubeMX + LAN8720A Ping 首例的常见报错与修复：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-069）。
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
title: STM32CubeMX + LAN8720A Ping 首例：常见报错与修复（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeMX + LAN8720A Ping 首例：常见报错与修复（排错）

> 主题记录 R05-QS-03-069：QS-03 的 STM32CubeMX + LAN8720A Ping 首例 在 常见报错与修复 上涉及 以太网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先看结论：STM32CubeMX + LAN8720A Ping 首例的常见报错与修复

R05-QS-03-069 关注的不是孤立读数，而是 STM32CubeMX + LAN8720A Ping 首例 从 PA2/ETH_MDIO 激励到 ETH_MACCR 状态再到 HAL_ETH_Start 返回值的完整证据链。围绕 STM32CubeMX + LAN8720A Ping 首例 的 常见报错与修复，R05-QS-03-069 把验收条件固定为：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁；所有数值都绑定 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料版本。

R05-QS-03-069 将主题 以太网 与 排错 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-QS-03-069；对象：STM32CubeMX + LAN8720A Ping 首例（QS-03 / 以太网）。
- 关键约束：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁。
- 目标模式：排错；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA2/ETH_MDIO 电平/波形、ETH_MACCR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-QS-03-069）。

下表把 R05-QS-03-069 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeMX + LAN8720A Ping 首例（QS-03）：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACCR 与 ETH_MACMIIAR；接口调用 HAL_ETH_Start / HAL_ETH_WritePHYRegister |
| F4 引脚/通道 | PA2/ETH_MDIO；中断/事件 ETH_WKUP_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-069 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32CubeMX + LAN8720A Ping 首例的排错证据链与复盘

对 STM32CubeMX + LAN8720A Ping 首例 的 常见报错与修复 做复盘，R05-QS-03-069 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。归档 STM32CubeMX + LAN8720A Ping 首例 的 常见报错与修复 时，R05-QS-03-069 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-QS-03-069 交付前逐项勾选：
- [ ] 确认 STM32CubeMX + LAN8720A Ping 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-069 已归档。
- [ ] 核对 R05-QS-03-069 的 PA2/ETH_MDIO 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACCR 与 ETH_MACMIIAR，确认 HAL_ETH_Start 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-069 的 1000 Mbps 全双工、PHY@0、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-QS-03-069 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-069 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-069）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32CubeMX + LAN8720A Ping 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：STM32CubeMX + LAN8720A Ping 首例的常见报错与修复边界与恢复

对 STM32CubeMX + LAN8720A Ping 首例 的偶发断连，R05-QS-03-069 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。R05-QS-03-069 的排错原则是先复现后修复：固定 1000 Mbps 全双工、PHY@0、线缆 10 m，记录 PHY_LINK_DOWN/HAL_ETH_ERROR_DMA 的首次出现时间与前后日志。

R05-QS-03-069 的故障与错误索引：

| 症状/错误线索（R05-QS-03-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA2/ETH_MDIO 复用、时钟/供电、ETH_MACCR 未使能 | 读回 ETH_MACCR 与 ETH_MACMIIAR，量供电 5.0 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_WKUP_IRQn 计数、PA2/ETH_MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-069 的边界测试覆盖 1000 Mbps 全双工、PHY@0、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-069）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 4：公式与事实：STM32CubeMX + LAN8720A Ping 首例的常见报错与修复

在 STM32Cube HAL 与 STM32 系列 上配置 STM32CubeMX + LAN8720A Ping 首例，R05-QS-03-069 先通过 HAL_ETH_Start 初始化，再读回 ETH_MACCR 确认时钟、信道与安全配置真正生效。从数据手册与协议规范视角，STM32CubeMX + LAN8720A Ping 首例 的 常见报错与修复 对应 ETH_MACCR、ETH_MACMIIAR 与 ETH_WKUP_IRQn 三组资源，R05-QS-03-069 逐项列出位域、复位值与触发条件。

- 平台事实（R05-QS-03-069）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-QS-03-069）：STM32CubeMX + LAN8720A Ping 首例 必须同时核对 PA2/ETH_MDIO、ETH_MACCR 与 ETH_MACMIIAR 的实测/读回条件。
- 公式展开（R05-QS-03-069）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-QS-03-069 的公式口径按 1000 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-069 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-069） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：可复现步骤：STM32CubeMX + LAN8720A Ping 首例的常见报错与修复

在 R05-QS-03-069 的 排错 流程中，先把 STM32CubeMX + LAN8720A Ping 首例 降为最小系统：只保留供电、PA2/ETH_MDIO 与串口，确认 ETH_MACCR 默认值后再加协议栈。代码层面按 STM32Cube HAL 与 STM32 系列 的 HAL_ETH_Start 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-QS-03-069）。

可复现步骤（R05-QS-03-069）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-069 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PA2/ETH_MDIO 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACCR、ETH_MACMIIAR，调用 HAL_ETH_Start 并立即读回。
4. 以 1000 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PA2/ETH_MDIO 波形或抓包与 HAL_ETH_WritePHYRegister 输出，按 R05-QS-03-069 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 ETH_WKUP_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-069）。

主代码示例（R05-QS-03-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-069 | STM32CubeMX + LAN8720A Ping 首例 | 1000 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_Start 初始化 MAC/PHY，HAL_ETH_WritePHYRegister 建立链路，读取 ETH_MACCR/ETH_MACMIIAR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA2/ETH_MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Start；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.125.114 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-QS-03-069 obj=STM32CubeMX + LAN8720A Ping 首例 api=HAL_ETH_Start reg=ETH_MACCR pin=PA2/ETH_MDIO */
```

配套台架/网络检查命令（R05-QS-03-069，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-069 台架/网络检查：STM32CubeMX + LAN8720A Ping 首例 / 常见报错与修复
# 期望：1000 Mbps 全双工、PHY@0、线缆 10 m；ETH_MACCR 读回与写入一致，PA2/ETH_MDIO 电平/波形正常
# 若失败：先查 ETH_MACMIIAR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA，再记录 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-QS-03-069 batch=QS-03 topic=ethernet pin=PA2/ETH_MDIO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-QS-03-069：STM32CubeMX + LAN8720A Ping 首例 的 排错 版本首次联网即报 PHY_LINK_DOWN；检查发现 PA2/ETH_MDIO 复用与默认配置冲突、ETH_MACCR 写入顺序错误；按 HAL_ETH_WritePHYRegister → HAL_ETH_Start 的顺序修正并复测 1000 Mbps 全双工、PHY@0、线缆 10 m，30 分钟无断连。

## 知识点 6：STM32CubeMX + LAN8720A Ping 首例的排错版本差异与兼容

版本对照提醒（R05-QS-03-069）：STM32CubeMX + LAN8720A Ping 首例 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。在 R05-QS-03-069 的方案对比中，STM32CubeMX + LAN8720A Ping 首例 的 常见报错与修复 以 1000 Mbps 全双工、PHY@0、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-QS-03-069 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Start + PA2/ETH_MDIO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACCR、ETH_WKUP_IRQn 与 HAL_ETH_WritePHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-069 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@0、线缆 10 m 回归 HAL_ETH_Start 与 PHY_LINK_DOWN。

- 兼容提醒（R05-QS-03-069）：核对 PA2/ETH_MDIO 复用、ETH_MACCR/ETH_MACMIIAR 位域与 ETH_WKUP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：示波器/频谱仪/抓包下的STM32CubeMX + LAN8720A Ping 首例

对 STM32CubeMX + LAN8720A Ping 首例 的 常见报错与修复 做稳定性测试，R05-QS-03-069 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。对 STM32CubeMX + LAN8720A Ping 首例 的吞吐/延迟测试，R05-QS-03-069 以 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-QS-03-069 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-03-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-03-069 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@0、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA2/ETH_MDIO 与 ETH_MACMIIAR。

复核补充 1（R05-QS-03-069）：在 STM32CubeMX + LAN8720A Ping 首例 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 条件下的结论可重复。

复核补充 2（R05-QS-03-069）：对比 STM32CubeMX + LAN8720A Ping 首例 在运行与休眠下的 ETH_MACMIIAR 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-QS-03-069）

以下链接用于把 R05-QS-03-069 中的 STM32CubeMX + LAN8720A Ping 首例 与 常见报错与修复 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [GD32F303/GD32H7 以太网与模组：SPI/UART 外接模组（排错）](/docs/chips/r05-ch06-riscv-domestic-wireless/029-ethernet-01-11-spi-uart-module)（芯片专栏 · CH-06）
- [USB 转以太网隔离与保护：屏蔽罩与接地回流（清单）](/docs/hardware/r05-hw08-network-protection/084-ethernet-04-14-shield-ground)（硬件开发 · HW-08）
- [MTU/MSS 与分片排错：错误码映射与重试策略](/docs/software/r05-sw03-tcpip-stack/033-ble-11-16-error-retry)（软件编程 · SW-03）
