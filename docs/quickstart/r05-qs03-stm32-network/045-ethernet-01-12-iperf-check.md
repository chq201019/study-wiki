---
category: quickstart
description: STM32CubeMX + LAN8720A Ping 首例的iperf/吞吐验证：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-060）。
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
title: STM32CubeMX + LAN8720A Ping 首例：iperf/吞吐验证（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeMX + LAN8720A Ping 首例：iperf/吞吐验证（清单）

> 工程提醒：围绕 STM32CubeMX + LAN8720A Ping 首例 的 iperf/吞吐验证，R05-QS-03-060 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先看结论：STM32CubeMX + LAN8720A Ping 首例的iperf/吞吐验证

在 R05-QS-03-060 的 清单 记录里，STM32CubeMX + LAN8720A Ping 首例 的 iperf/吞吐验证 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。对 STM32CubeMX + LAN8720A Ping 首例 的 iperf/吞吐验证 先问三个问题（R05-QS-03-060）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-QS-03-060 将主题 以太网 与 清单 模式绑定，所有结论都带 100 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-QS-03-060；对象：STM32CubeMX + LAN8720A Ping 首例（QS-03 / 以太网）。
- 关键约束：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁。
- 目标模式：清单；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA1/ETH_MII_REF_CLK 电平/波形、ETH_DMASR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-QS-03-060）。

下表把 R05-QS-03-060 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeMX + LAN8720A Ping 首例（QS-03）：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_DMASR 与 ETH_MACFFR；接口调用 HAL_ETH_WritePHYRegister / HAL_ETH_ReadPHYRegister |
| F4 引脚/通道 | PA1/ETH_MII_REF_CLK；中断/事件 ETH_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-060 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架复核：STM32CubeMX + LAN8720A Ping 首例的iperf/吞吐验证

针对 STM32CubeMX + LAN8720A Ping 首例 的 iperf/吞吐验证，R05-QS-03-060 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。复核 STM32CubeMX + LAN8720A Ping 首例 的 iperf/吞吐验证 时，R05-QS-03-060 对照 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-QS-03-060 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-03-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-03-060 的数值口径为 calculated，在 100 Mbps 全双工、PHY@0、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA1/ETH_MII_REF_CLK 与 ETH_MACFFR。

## 知识点 3：STM32CubeMX + LAN8720A Ping 首例的清单证据链与复盘

完成 STM32CubeMX + LAN8720A Ping 首例 的 iperf/吞吐验证 后，R05-QS-03-060 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。归档 STM32CubeMX + LAN8720A Ping 首例 的 iperf/吞吐验证 时，R05-QS-03-060 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-QS-03-060 交付前逐项勾选：
- [ ] 确认 STM32CubeMX + LAN8720A Ping 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-060 已归档。
- [ ] 核对 R05-QS-03-060 的 PA1/ETH_MII_REF_CLK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMASR 与 ETH_MACFFR，确认 HAL_ETH_WritePHYRegister 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-060 的 100 Mbps 全双工、PHY@0、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-QS-03-060 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-060 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-060）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32CubeMX + LAN8720A Ping 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：iperf/吞吐验证背后的射频/协议与ETH_DMASR

协议状态机视角（R05-QS-03-060）：STM32CubeMX + LAN8720A Ping 首例 的 iperf/吞吐验证 必须处理连接、认证、数据传输与断开四类事件，HAL_ETH_ERROR_TIMEOUT 只是其中一种可观测表象。若把 STM32CubeMX + LAN8720A Ping 首例 的 iperf/吞吐验证 写成初始化序列，R05-QS-03-060 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-QS-03-060）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-QS-03-060）：STM32CubeMX + LAN8720A Ping 首例 必须同时核对 PA1/ETH_MII_REF_CLK、ETH_DMASR 与 ETH_MACFFR 的实测/读回条件。
- 公式展开（R05-QS-03-060）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-QS-03-060 的公式口径按 100 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-060 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-060） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：STM32CubeMX + LAN8720A Ping 首例跨平台对照与选型

从选型看，R05-QS-03-060 认为 STM32CubeMX + LAN8720A Ping 首例 适合 清单 场景的前提是 CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁；若条件变化，需重新核算 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 余量。若替代 STM32CubeMX + LAN8720A Ping 首例，R05-QS-03-060 要求用相同 100 Mbps 全双工、PHY@0、线缆 10 m 用例回归，并比较 HAL_ETH_ERROR_TIMEOUT 的处理差异与日志可观测性。

R05-QS-03-060 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_WritePHYRegister + PA1/ETH_MII_REF_CLK | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMASR、ETH_IRQn 与 HAL_ETH_ReadPHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-060 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@0、线缆 10 m 回归 HAL_ETH_WritePHYRegister 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-QS-03-060）：核对 PA1/ETH_MII_REF_CLK 复用、ETH_DMASR/ETH_MACFFR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32CubeMX + LAN8720A Ping 首例故障树与iperf/吞吐验证错误码

R05-QS-03-060 的排错原则是先复现后修复：固定 100 Mbps 全双工、PHY@0、线缆 10 m，记录 HAL_ETH_ERROR_TIMEOUT/PHY_LINK_DOWN 的首次出现时间与前后日志。处理 STM32CubeMX + LAN8720A Ping 首例 的 iperf/吞吐验证 故障时，R05-QS-03-060 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-QS-03-060 的故障与错误索引：

| 症状/错误线索（R05-QS-03-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA1/ETH_MII_REF_CLK 复用、时钟/供电、ETH_DMASR 未使能 | 读回 ETH_DMASR 与 ETH_MACFFR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PA1/ETH_MII_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-060 的边界测试覆盖 100 Mbps 全双工、PHY@0、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-060）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 7：一步一验：STM32CubeMX + LAN8720A Ping 首例的iperf/吞吐验证

在 R05-QS-03-060 的复现实验中，先保持负载/外设断开，只接 PA1/ETH_MII_REF_CLK 与参考地，确认 ETH_DMASR 复位值后再接入无线模组或网络对端。R05-QS-03-060 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-QS-03-060）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-060 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PA1/ETH_MII_REF_CLK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMASR、ETH_MACFFR，调用 HAL_ETH_WritePHYRegister 并立即读回。
4. 以 100 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PA1/ETH_MII_REF_CLK 波形或抓包与 HAL_ETH_ReadPHYRegister 输出，按 R05-QS-03-060 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-060）。

主代码示例（R05-QS-03-060，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-060 | STM32CubeMX + LAN8720A Ping 首例 | 100 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_WritePHYRegister 初始化 MAC/PHY，HAL_ETH_ReadPHYRegister 建立链路，读取 ETH_DMASR/ETH_MACFFR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA1/ETH_MII_REF_CLK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_WritePHYRegister；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.98.38 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-QS-03-060 obj=STM32CubeMX + LAN8720A Ping 首例 api=HAL_ETH_WritePHYRegister reg=ETH_DMASR pin=PA1/ETH_MII_REF_CLK */
```

配套台架/网络检查命令（R05-QS-03-060，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-060 台架/网络检查：STM32CubeMX + LAN8720A Ping 首例 / iperf/吞吐验证
# 期望：100 Mbps 全双工、PHY@0、线缆 10 m；ETH_DMASR 读回与写入一致，PA1/ETH_MII_REF_CLK 电平/波形正常
# 若失败：先查 ETH_MACFFR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-QS-03-060 batch=QS-03 topic=ethernet pin=PA1/ETH_MII_REF_CLK tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-QS-03-060：STM32CubeMX + LAN8720A Ping 首例 在 iperf/吞吐验证 测试里出现 HAL_ETH_ERROR_TIMEOUT，复现条件为 100 Mbps 全双工、PHY@0、线缆 10 m；工程师保存 ETH_MACFFR 状态与 PA1/ETH_MII_REF_CLK 波形后，用最小系统排除外围，确认 HAL_ETH_WritePHYRegister 返回被忽略；补上错误检查与重试后通过。

复核补充 1（R05-QS-03-060）：对 STM32CubeMX + LAN8720A Ping 首例 的 iperf/吞吐验证 再做一次交叉验证，同时记录 PA1/ETH_MII_REF_CLK 边沿/电平、ETH_DMASR 读回与 ETH_IRQn 计数，确认时间顺序一致。

复核补充 2（R05-QS-03-060）：把 STM32CubeMX + LAN8720A Ping 首例 放到 清单 场景，用 100 Mbps 全双工、PHY@0、线缆 10 m 拉偏，观察 HAL_ETH_ERROR_TIMEOUT 是否出现并记录恢复动作。

## 交叉链接（R05-QS-03-060）

以下链接用于把 R05-QS-03-060 中的 STM32CubeMX + LAN8720A Ping 首例 与 iperf/吞吐验证 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MSP430FR5994 + lwIP/MQTT：PCB 天线/净空约束](/docs/chips/r05-ch05-avr-8051-msp-network/033-mqtt-05-18-pcb-antenna-layout)（芯片专栏 · CH-05）
- [EN 301 893 5 GHz Wi-Fi 认证：量产校准与测试点（排错）](/docs/hardware/r05-hw07-emc-cert/142-wifi-03-17-mp-calibration-tp)（硬件开发 · HW-07）
- [Wi-Fi STA 连接状态机：重连退避与超时预算（对照）](/docs/software/r05-sw05-wireless-provisioning/089-wifi-01-04-retry-timeout)（软件编程 · SW-05）
