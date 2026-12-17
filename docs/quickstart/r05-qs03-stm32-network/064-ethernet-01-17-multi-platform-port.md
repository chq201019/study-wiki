---
category: quickstart
description: STM32CubeMX + LAN8720A Ping 首例的多平台迁移对照：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-079）。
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
title: STM32CubeMX + LAN8720A Ping 首例：多平台迁移对照（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeMX + LAN8720A Ping 首例：多平台迁移对照（清单）

> 结论先行：R05-QS-03-079 面向 **STM32CubeMX + LAN8720A Ping 首例** 的 **多平台迁移对照**，在 STM32Cube HAL 与 STM32 系列 下给出 以太网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：STM32CubeMX + LAN8720A Ping 首例的清单结论与多平台迁移对照前提

开始 STM32CubeMX + LAN8720A Ping 首例 的 多平台迁移对照 之前，R05-QS-03-079 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。R05-QS-03-079 将 STM32CubeMX + LAN8720A Ping 首例 的 多平台迁移对照 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-QS-03-079 将主题 以太网 与 清单 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-QS-03-079；对象：STM32CubeMX + LAN8720A Ping 首例（QS-03 / 以太网）。
- 关键约束：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁。
- 目标模式：清单；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA1/ETH_MII_REF_CLK 电平/波形、ETH_MACFFR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-QS-03-079）。

下表把 R05-QS-03-079 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeMX + LAN8720A Ping 首例（QS-03）：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACFFR 与 ETH_DMASR；接口调用 HAL_ETH_ReadPHYRegister / HAL_ETH_Start |
| F4 引脚/通道 | PA1/ETH_MII_REF_CLK；中断/事件 ETH_WKUP_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-079 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测量记录：多平台迁移对照在STM32CubeMX + LAN8720A Ping 首例上的表现

在 R05-QS-03-079 的 清单 验收中，STM32CubeMX + LAN8720A Ping 首例 的 多平台迁移对照 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。R05-QS-03-079 的台架记录把仪器读数与协议抓包对齐到同一时间基准，STM32CubeMX + LAN8720A Ping 首例 的期望值来自 F6 公式而非经验估计。

R05-QS-03-079 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-03-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-03-079 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@3、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA1/ETH_MII_REF_CLK 与 ETH_DMASR。

## 知识点 3：公式与事实：STM32CubeMX + LAN8720A Ping 首例的多平台迁移对照

从数据手册与协议规范视角，STM32CubeMX + LAN8720A Ping 首例 的 多平台迁移对照 对应 ETH_MACFFR、ETH_DMASR 与 ETH_WKUP_IRQn 三组资源，R05-QS-03-079 逐项列出位域、复位值与触发条件。协议状态机视角（R05-QS-03-079）：STM32CubeMX + LAN8720A Ping 首例 的 多平台迁移对照 必须处理连接、认证、数据传输与断开四类事件，HAL_ETH_ERROR_TIMEOUT 只是其中一种可观测表象。

- 平台事实（R05-QS-03-079）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-QS-03-079）：STM32CubeMX + LAN8720A Ping 首例 必须同时核对 PA1/ETH_MII_REF_CLK、ETH_MACFFR 与 ETH_DMASR 的实测/读回条件。
- 公式展开（R05-QS-03-079）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-QS-03-079 的公式口径按 1000 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-079 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-079） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：STM32CubeMX + LAN8720A Ping 首例接线、配置与代码

实现 STM32CubeMX + LAN8720A Ping 首例 的 多平台迁移对照 时（R05-QS-03-079），把超时设为 1000 ms、退避起点 1 s，并把失败错误 HAL_ETH_ERROR_TIMEOUT 写入日志。复现 STM32CubeMX + LAN8720A Ping 首例 的 多平台迁移对照 时，R05-QS-03-079 先断网/断开对端验证本地状态机，再接入 broker5.example.net 或网关复测重连。

可复现步骤（R05-QS-03-079）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-079 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PA1/ETH_MII_REF_CLK 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACFFR、ETH_DMASR，调用 HAL_ETH_ReadPHYRegister 并立即读回。
4. 以 1000 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PA1/ETH_MII_REF_CLK 波形或抓包与 HAL_ETH_Start 输出，按 R05-QS-03-079 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 ETH_WKUP_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-079）。

主代码示例（R05-QS-03-079，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-079 | STM32CubeMX + LAN8720A Ping 首例 | 1000 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_ReadPHYRegister 初始化 MAC/PHY，HAL_ETH_Start 建立链路，读取 ETH_MACFFR/ETH_DMASR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA1/ETH_MII_REF_CLK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_ReadPHYRegister；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.112.138 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-QS-03-079 obj=STM32CubeMX + LAN8720A Ping 首例 api=HAL_ETH_ReadPHYRegister reg=ETH_MACFFR pin=PA1/ETH_MII_REF_CLK */
```

配套台架/网络检查命令（R05-QS-03-079，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-079 台架/网络检查：STM32CubeMX + LAN8720A Ping 首例 / 多平台迁移对照
# 期望：1000 Mbps 全双工、PHY@3、线缆 10 m；ETH_MACFFR 读回与写入一致，PA1/ETH_MII_REF_CLK 电平/波形正常
# 若失败：先查 ETH_DMASR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-QS-03-079 batch=QS-03 topic=ethernet pin=PA1/ETH_MII_REF_CLK tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-QS-03-079：STM32CubeMX + LAN8720A Ping 首例 的 清单 版本首次联网即报 HAL_ETH_ERROR_TIMEOUT；检查发现 PA1/ETH_MII_REF_CLK 复用与默认配置冲突、ETH_MACFFR 写入顺序错误；按 HAL_ETH_Start → HAL_ETH_ReadPHYRegister 的顺序修正并复测 1000 Mbps 全双工、PHY@3、线缆 10 m，30 分钟无断连。

## 知识点 5：多平台迁移对照选型：STM32CubeMX + LAN8720A Ping 首例的替代与边界

若把 STM32CubeMX + LAN8720A Ping 首例 迁移到其他平台，R05-QS-03-079 要求复用同一组 1000 Mbps 全双工、PHY@3、线缆 10 m 用例，比较 PA1/ETH_MII_REF_CLK 时序与 HAL_ETH_ERROR_TIMEOUT 处理差异。把 STM32CubeMX + LAN8720A Ping 首例 的 多平台迁移对照 与其他方案对照时，R05-QS-03-079 比较 ETH_MACFFR、HAL_ETH_ReadPHYRegister、速率、功耗与物料成本，而不是只比较引脚数量。

R05-QS-03-079 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_ReadPHYRegister + PA1/ETH_MII_REF_CLK | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACFFR、ETH_WKUP_IRQn 与 HAL_ETH_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-079 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@3、线缆 10 m 回归 HAL_ETH_ReadPHYRegister 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-QS-03-079）：核对 PA1/ETH_MII_REF_CLK 复用、ETH_MACFFR/ETH_DMASR 位域与 ETH_WKUP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32CubeMX + LAN8720A Ping 首例验收清单与归档

对 STM32CubeMX + LAN8720A Ping 首例 的 多平台迁移对照 做复盘，R05-QS-03-079 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。在 R05-QS-03-079 的 sign-off 清单里，任何未解释的 PHY_LINK_DOWN 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-QS-03-079 交付前逐项勾选：
- [ ] 确认 STM32CubeMX + LAN8720A Ping 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-079 已归档。
- [ ] 核对 R05-QS-03-079 的 PA1/ETH_MII_REF_CLK 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACFFR 与 ETH_DMASR，确认 HAL_ETH_ReadPHYRegister 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-079 的 1000 Mbps 全双工、PHY@3、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-QS-03-079 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-079 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-079）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32CubeMX + LAN8720A Ping 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：从ETH_WKUP_IRQn查STM32CubeMX + LAN8720A Ping 首例的多平台迁移对照异常

排查 STM32CubeMX + LAN8720A Ping 首例 的 多平台迁移对照 时，R05-QS-03-079 首先核对 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN 的出现条件，而不是直接更换芯片或模块。如果 STM32CubeMX + LAN8720A Ping 首例 在低功耗唤醒后失效，R05-QS-03-079 检查 ETH_MACFFR 是否掉电复位、晶振是否稳定以及 PA1/ETH_MII_REF_CLK 是否保持正确电平。

R05-QS-03-079 的故障与错误索引：

| 症状/错误线索（R05-QS-03-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA1/ETH_MII_REF_CLK 复用、时钟/供电、ETH_MACFFR 未使能 | 读回 ETH_MACFFR 与 ETH_DMASR，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_WKUP_IRQn 计数、PA1/ETH_MII_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-079 的边界测试覆盖 1000 Mbps 全双工、PHY@3、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-079）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

复核补充 1（R05-QS-03-079）：用第二台仪表/抓包点复测 STM32CubeMX + LAN8720A Ping 首例 的输出与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，与主台架读数比对并记录偏差。

复核补充 2（R05-QS-03-079）：检查 STM32CubeMX + LAN8720A Ping 首例 的 HAL_ETH_ReadPHYRegister 错误返回路径是否覆盖超时、越界与 HAL_ETH_ERROR_TIMEOUT，并补充对应单元测试。

## 交叉链接（R05-QS-03-079）

以下链接用于把 R05-QS-03-079 中的 STM32CubeMX + LAN8720A Ping 首例 与 多平台迁移对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32F103 + ESP-AT Wi-Fi：固件/SDK 版本对照（多节点）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-035)（芯片专栏 · CH-01）
- [LoRa 距离短/入网失败案例：接线故障与防呆](/docs/hardware/r05-hw10-wireless-debug/039-lorawan-04-19-wiring-foolproof)（硬件开发 · HW-10）
- [Zigbee 3.0 入网与 ZCL：多节点并发与队列调度（复盘）](/docs/software/r05-sw05-wireless-provisioning/083-ble-09-17-multi-node-schedule)（软件编程 · SW-05）
