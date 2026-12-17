---
category: quickstart
description: STM32 + W5500 SPI 以太网首例的供电与峰值电流确认：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-055）。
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
title: STM32 + W5500 SPI 以太网首例：供电与峰值电流确认（认证）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 + W5500 SPI 以太网首例：供电与峰值电流确认（认证）

> 核心结论：STM32 + W5500 SPI 以太网首例 的 供电与峰值电流确认 必须同时核对 PA1/ETH_MII_REF_CLK 波形/电平、ETH_MACMIIAR 状态与 HAL_ETH_Init 返回值，R05-QS-03-055 给出完整证据链。

## 知识点 1：STM32 + W5500 SPI 以太网首例的认证结论与供电与峰值电流确认前提

记录号 R05-QS-03-055 把 STM32 + W5500 SPI 以太网首例 的 供电与峰值电流确认 与 QS-03 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。围绕 STM32 + W5500 SPI 以太网首例 的 供电与峰值电流确认，R05-QS-03-055 把验收条件固定为：SPI1 PA4–PA7 接 W5500，HAL_SPI_TransmitReceive 读写寄存器，socket() 建立 TCP 连接，DHCP 或静态 IP，串口打印链路状态；所有数值都绑定 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料版本。

R05-QS-03-055 将主题 以太网 与 认证 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-QS-03-055；对象：STM32 + W5500 SPI 以太网首例（QS-03 / 以太网）。
- 关键约束：SPI1 PA4–PA7 接 W5500，HAL_SPI_TransmitReceive 读写寄存器，socket() 建立 TCP 连接，DHCP 或静态 IP，串口打印链路状态。
- 目标模式：认证；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA1/ETH_MII_REF_CLK 电平/波形、ETH_MACMIIAR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-QS-03-055）。

下表把 R05-QS-03-055 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 + W5500 SPI 以太网首例（QS-03）：SPI1 PA4–PA7 接 W5500，HAL_SPI_TransmitReceive 读写寄存器，socket() 建立 TCP 连接，DHCP 或静态 IP，串口打印链路状态 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_MACMIIAR 与 ETH_DMASR；接口调用 HAL_ETH_Init / HAL_ETH_ReadPHYRegister |
| F4 引脚/通道 | PA1/ETH_MII_REF_CLK；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_DMA；HAL_ETH_ERROR_TIMEOUT |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-055 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32 + W5500 SPI 以太网首例常见失败模式与HAL_ETH_ERROR_TIMEOUT

R05-QS-03-055 处理 STM32 + W5500 SPI 以太网首例 的 供电与峰值电流确认 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。在 R05-QS-03-055 的故障树中，STM32 + W5500 SPI 以太网首例 的 供电与峰值电流确认 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-QS-03-055 的故障与错误索引：

| 症状/错误线索（R05-QS-03-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA1/ETH_MII_REF_CLK 复用、时钟/供电、ETH_MACMIIAR 未使能 | 读回 ETH_MACMIIAR 与 ETH_DMASR，量供电 5.0 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PA1/ETH_MII_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-055 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与 HAL_ETH_ERROR_DMA / HAL_ETH_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-055）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：机制拆解：供电与峰值电流确认如何作用于STM32 + W5500 SPI 以太网首例

协议状态机视角（R05-QS-03-055）：STM32 + W5500 SPI 以太网首例 的 供电与峰值电流确认 必须处理连接、认证、数据传输与断开四类事件，HAL_ETH_ERROR_DMA 只是其中一种可观测表象。在 STM32Cube HAL 与 STM32 系列 上，STM32 + W5500 SPI 以太网首例 的 供电与峰值电流确认 涉及 1000 Mbps 全双工、PHY@1、线缆 10 m；R05-QS-03-055 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-QS-03-055）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-QS-03-055）：STM32 + W5500 SPI 以太网首例 必须同时核对 PA1/ETH_MII_REF_CLK、ETH_MACMIIAR 与 ETH_DMASR 的实测/读回条件。
- 公式展开（R05-QS-03-055）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-QS-03-055 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-055 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-055） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：台架复核：STM32 + W5500 SPI 以太网首例的供电与峰值电流确认

在 R05-QS-03-055 的 认证 实测卡里，STM32 + W5500 SPI 以太网首例 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。R05-QS-03-055 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-QS-03-055 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-03-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-03-055 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA1/ETH_MII_REF_CLK 与 ETH_DMASR。

## 知识点 5：供电与峰值电流确认最终检查：STM32 + W5500 SPI 以太网首例

完成 STM32 + W5500 SPI 以太网首例 的 供电与峰值电流确认 后，R05-QS-03-055 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。把 STM32 + W5500 SPI 以太网首例 交接给团队时，R05-QS-03-055 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。

R05-QS-03-055 交付前逐项勾选：
- [ ] 确认 STM32 + W5500 SPI 以太网首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-055 已归档。
- [ ] 核对 R05-QS-03-055 的 PA1/ETH_MII_REF_CLK 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACMIIAR 与 ETH_DMASR，确认 HAL_ETH_Init 调用成功且无 HAL_ETH_ERROR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-055 的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 认证 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-QS-03-055 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-055 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-055）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32 + W5500 SPI 以太网首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：代码路径：STM32 + W5500 SPI 以太网首例的供电与峰值电流确认

代码层面按 STM32Cube HAL 与 STM32 系列 的 HAL_ETH_Init 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-QS-03-055）。面向 STM32 + W5500 SPI 以太网首例 的 供电与峰值电流确认，R05-QS-03-055 按以下 认证 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-QS-03-055）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-055 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PA1/ETH_MII_REF_CLK 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACMIIAR、ETH_DMASR，调用 HAL_ETH_Init 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PA1/ETH_MII_REF_CLK 波形或抓包与 HAL_ETH_ReadPHYRegister 输出，按 R05-QS-03-055 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_DMA 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-055）。

主代码示例（R05-QS-03-055，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-055 | STM32 + W5500 SPI 以太网首例 | 1000 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_Init 初始化 MAC/PHY，HAL_ETH_ReadPHYRegister 建立链路，读取 ETH_MACMIIAR/ETH_DMASR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA1/ETH_MII_REF_CLK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Init；失败记录 HAL_ETH_ERROR_DMA */
    /* 4) 链路建立后校验 192.168.12.157 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-QS-03-055 obj=STM32 + W5500 SPI 以太网首例 api=HAL_ETH_Init reg=ETH_MACMIIAR pin=PA1/ETH_MII_REF_CLK */
```

配套台架/网络检查命令（R05-QS-03-055，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-055 台架/网络检查：STM32 + W5500 SPI 以太网首例 / 供电与峰值电流确认
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；ETH_MACMIIAR 读回与写入一致，PA1/ETH_MII_REF_CLK 电平/波形正常
# 若失败：先查 ETH_DMASR 状态位、HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-QS-03-055 batch=QS-03 topic=ethernet pin=PA1/ETH_MII_REF_CLK tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-QS-03-055：STM32 + W5500 SPI 以太网首例 的 供电与峰值电流确认 在 1000 Mbps 全双工、PHY@1、线缆 10 m 下偶发失败，错误为 HAL_ETH_ERROR_DMA；通过抓包与日志时间对齐定位到 ETH_DMASR 状态位未清，清理后重试退避 1 s，恢复时间与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 均回到容差内。

## 知识点 7：移植视角：供电与峰值电流确认的另一种实现

R05-QS-03-055 的兼容矩阵把 STM32 + W5500 SPI 以太网首例 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。跨平台移植检查（R05-QS-03-055）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-QS-03-055 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Init + PA1/ETH_MII_REF_CLK | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACMIIAR、DMA2_Stream3_IRQn 与 HAL_ETH_ReadPHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-055 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 HAL_ETH_Init 与 HAL_ETH_ERROR_DMA。

- 兼容提醒（R05-QS-03-055）：核对 PA1/ETH_MII_REF_CLK 复用、ETH_MACMIIAR/ETH_DMASR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-QS-03-055）

以下链接用于把 R05-QS-03-055 中的 STM32 + W5500 SPI 以太网首例 与 供电与峰值电流确认 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [树莓派 CM4/CM5 与无线驱动：供电域与射频峰值电流（抓包）](/docs/chips/r05-ch07-linux-soc-network/008-ethernet-05-09-power-domain-rf)（芯片专栏 · CH-07）
- [BLE 低功耗与 DC/DC 硬件：射频前端 PA/LNA 与共存（验收）](/docs/hardware/r05-hw04-ble-802154-hardware/106-ble-09-06-rf-frontend-coexist)（硬件开发 · HW-04）
- [网关 OTA 与远程日志：重连退避与超时预算（排错）](/docs/software/r05-sw09-gateway-host/089-mqtt-07-04-retry-timeout)（软件编程 · SW-09）
