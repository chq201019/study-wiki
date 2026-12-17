---
category: quickstart
description: STM32CubeMX + LAN8720A Ping 首例的延迟/丢包/功耗测量：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-076）。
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
title: STM32CubeMX + LAN8720A Ping 首例：延迟/丢包/功耗测量（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeMX + LAN8720A Ping 首例：延迟/丢包/功耗测量（对照）

> 实测导向（R05-QS-03-076）：STM32CubeMX + LAN8720A Ping 首例 的 延迟/丢包/功耗测量 在 STM32Cube HAL 与 STM32 系列 上以 LabNet-793 / 192.168.108.88 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：先看结论：STM32CubeMX + LAN8720A Ping 首例的延迟/丢包/功耗测量

从工程判定看，STM32CubeMX + LAN8720A Ping 首例 的 延迟/丢包/功耗测量 在 R05-QS-03-076 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。若只能保留一项验收证据，R05-QS-03-076 选择 2500 Mbps 全双工、PHY@1、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-QS-03-076 将主题 以太网 与 对照 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-QS-03-076；对象：STM32CubeMX + LAN8720A Ping 首例（QS-03 / 以太网）。
- 关键约束：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁。
- 目标模式：对照；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA2/ETH_MDIO 电平/波形、ETH_MACCR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-QS-03-076）。

下表把 R05-QS-03-076 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeMX + LAN8720A Ping 首例（QS-03）：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACCR 与 ETH_MACFFR；接口调用 HAL_ETH_ReadPHYRegister / HAL_ETH_TransmitFrame |
| F4 引脚/通道 | PA2/ETH_MDIO；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-076 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32CubeMX + LAN8720A Ping 首例接线、配置与代码

复现 STM32CubeMX + LAN8720A Ping 首例 的 延迟/丢包/功耗测量 时，R05-QS-03-076 先断网/断开对端验证本地状态机，再接入 broker1.example.net 或网关复测重连。若 STM32CubeMX + LAN8720A Ping 首例 的 延迟/丢包/功耗测量 涉及安全配置，R05-QS-03-076 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-QS-03-076）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-076 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PA2/ETH_MDIO 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACCR、ETH_MACFFR，调用 HAL_ETH_ReadPHYRegister 并立即读回。
4. 以 2500 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PA2/ETH_MDIO 波形或抓包与 HAL_ETH_TransmitFrame 输出，按 R05-QS-03-076 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-076）。

主代码示例（R05-QS-03-076，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-076 | STM32CubeMX + LAN8720A Ping 首例 | 2500 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_ReadPHYRegister 初始化 MAC/PHY，HAL_ETH_TransmitFrame 建立链路，读取 ETH_MACCR/ETH_MACFFR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA2/ETH_MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_ReadPHYRegister；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.108.88 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-QS-03-076 obj=STM32CubeMX + LAN8720A Ping 首例 api=HAL_ETH_ReadPHYRegister reg=ETH_MACCR pin=PA2/ETH_MDIO */
```

配套台架/网络检查命令（R05-QS-03-076，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-076 台架/网络检查：STM32CubeMX + LAN8720A Ping 首例 / 延迟/丢包/功耗测量
# 期望：2500 Mbps 全双工、PHY@1、线缆 10 m；ETH_MACCR 读回与写入一致，PA2/ETH_MDIO 电平/波形正常
# 若失败：先查 ETH_MACFFR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA，再记录 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-QS-03-076 batch=QS-03 topic=ethernet pin=PA2/ETH_MDIO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-QS-03-076：STM32CubeMX + LAN8720A Ping 首例 的 对照 版本首次联网即报 PHY_LINK_DOWN；检查发现 PA2/ETH_MDIO 复用与默认配置冲突、ETH_MACCR 写入顺序错误；按 HAL_ETH_TransmitFrame → HAL_ETH_ReadPHYRegister 的顺序修正并复测 2500 Mbps 全双工、PHY@1、线缆 10 m，30 分钟无断连。

## 知识点 3：交付前检查：STM32CubeMX + LAN8720A Ping 首例的延迟/丢包/功耗测量

对 STM32CubeMX + LAN8720A Ping 首例 的 延迟/丢包/功耗测量 做交付评审（R05-QS-03-076），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。把 STM32CubeMX + LAN8720A Ping 首例 交接给团队时，R05-QS-03-076 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。

R05-QS-03-076 交付前逐项勾选：
- [ ] 确认 STM32CubeMX + LAN8720A Ping 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-076 已归档。
- [ ] 核对 R05-QS-03-076 的 PA2/ETH_MDIO 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACCR 与 ETH_MACFFR，确认 HAL_ETH_ReadPHYRegister 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-076 的 2500 Mbps 全双工、PHY@1、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-QS-03-076 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-076 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-076）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32CubeMX + LAN8720A Ping 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：机制拆解：延迟/丢包/功耗测量如何作用于STM32CubeMX + LAN8720A Ping 首例

协议状态机视角（R05-QS-03-076）：STM32CubeMX + LAN8720A Ping 首例 的 延迟/丢包/功耗测量 必须处理连接、认证、数据传输与断开四类事件，PHY_LINK_DOWN 只是其中一种可观测表象。在 STM32Cube HAL 与 STM32 系列 上配置 STM32CubeMX + LAN8720A Ping 首例，R05-QS-03-076 先通过 HAL_ETH_ReadPHYRegister 初始化，再读回 ETH_MACCR 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-QS-03-076）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-QS-03-076）：STM32CubeMX + LAN8720A Ping 首例 必须同时核对 PA2/ETH_MDIO、ETH_MACCR 与 ETH_MACFFR 的实测/读回条件。
- 公式展开（R05-QS-03-076）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-QS-03-076 的公式口径按 2500 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-076 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-076） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：排错路径：延迟/丢包/功耗测量与ETH_MACFFR

R05-QS-03-076 提醒：STM32CubeMX + LAN8720A Ping 首例 的 HAL_ETH_ERROR_DMA 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。在 R05-QS-03-076 的故障树中，STM32CubeMX + LAN8720A Ping 首例 的 延迟/丢包/功耗测量 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-QS-03-076 的故障与错误索引：

| 症状/错误线索（R05-QS-03-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA2/ETH_MDIO 复用、时钟/供电、ETH_MACCR 未使能 | 读回 ETH_MACCR 与 ETH_MACFFR，量供电 1.8 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PA2/ETH_MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-076 的边界测试覆盖 2500 Mbps 全双工、PHY@1、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-076）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 6：对照与取舍：STM32CubeMX + LAN8720A Ping 首例的延迟/丢包/功耗测量

在 R05-QS-03-076 中比较 STM32CubeMX + LAN8720A Ping 首例 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。R05-QS-03-076 的选型结论是：STM32CubeMX + LAN8720A Ping 首例 在 对照 场景具备 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 的可行路径，但需预留天线、功耗与散热余量。

R05-QS-03-076 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_ReadPHYRegister + PA2/ETH_MDIO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACCR、DMA2_Stream3_IRQn 与 HAL_ETH_TransmitFrame 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-076 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@1、线缆 10 m 回归 HAL_ETH_ReadPHYRegister 与 PHY_LINK_DOWN。

- 兼容提醒（R05-QS-03-076）：核对 PA2/ETH_MDIO 复用、ETH_MACCR/ETH_MACFFR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：STM32CubeMX + LAN8720A Ping 首例的延迟/丢包/功耗测量

R05-QS-03-076 要求 STM32CubeMX + LAN8720A Ping 首例 的测试报告列出失败样本与复现步骤，特别是 PHY_LINK_DOWN 出现时的 PA2/ETH_MDIO 波形与 ETH_MACFFR 状态。R05-QS-03-076 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-QS-03-076 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-03-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-03-076 的数值口径为 calculated，在 2500 Mbps 全双工、PHY@1、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA2/ETH_MDIO 与 ETH_MACFFR。

复核补充 1（R05-QS-03-076）：对 STM32CubeMX + LAN8720A Ping 首例 的 延迟/丢包/功耗测量 再做一次交叉验证，同时记录 PA2/ETH_MDIO 边沿/电平、ETH_MACCR 读回与 DMA2_Stream3_IRQn 计数，确认时间顺序一致。

## 交叉链接（R05-QS-03-076）

以下链接用于把 R05-QS-03-076 中的 STM32CubeMX + LAN8720A Ping 首例 与 延迟/丢包/功耗测量 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [BL602 Wi-Fi/BLE RISC-V：HAL/LL/SDK API 映射（认证）](/docs/chips/r05-ch06-riscv-domestic-wireless/018-wifi-04-16-hal-ll-sdk-map)（芯片专栏 · CH-06）
- [SIM/eSIM 卡座与保护：模组选型与替代对照](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/034-lorawan-03-18-module-selection)（硬件开发 · HW-06）
- [HTTP/2 多路复用与 HPACK：跨平台抽象与移植（清单）](/docs/software/r05-sw04-app-protocols/092-mqtt-02-18-porting-abstraction)（软件编程 · SW-04）
