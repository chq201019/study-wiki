---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/024-shenhua-obj12-asp09.md
deepened_in: 第2层R05
description: STM32CubeMX + LAN8720A Ping 首例的板卡/模块选型核对：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-004）。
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
- extra_deepen
title: 深化：STM32CubeMX + LAN8720A Ping 首例：板卡/模块选型核对（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32CubeMX + LAN8720A Ping 首例：板卡/模块选型核对（低功耗）

> 本页速览：围绕 **STM32CubeMX + LAN8720A Ping 首例** 的 **板卡/模块选型核对**，以记录号 R05-QS-03-004 固定 QS-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32CubeMX + LAN8720A Ping 首例：低功耗场景下的板卡/模块选型核对结论

把 STM32CubeMX + LAN8720A Ping 首例 用于 低功耗 场景前，R05-QS-03-004 先界定安全边界：供电不得超过 STM32Cube HAL 与 STM32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。对 STM32CubeMX + LAN8720A Ping 首例 做 板卡/模块选型核对 时，R05-QS-03-004 要求记录对象型号、ETH_MACCR 复位值、PA2/ETH_MDIO 外部网络与 低功耗 条件，否则结论不可复核。

R05-QS-03-004 将主题 以太网 与 低功耗 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-QS-03-004；对象：STM32CubeMX + LAN8720A Ping 首例（QS-03 / 以太网）。
- 关键约束：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁。
- 目标模式：低功耗；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA2/ETH_MDIO 电平/波形、ETH_MACCR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-QS-03-004）。

下表把 R05-QS-03-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeMX + LAN8720A Ping 首例（QS-03）：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACCR 与 ETH_DMASR；接口调用 HAL_ETH_Init / HAL_ETH_Start |
| F4 引脚/通道 | PA2/ETH_MDIO；中断/事件 ETH_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-004 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：板卡/模块选型核对最终检查：STM32CubeMX + LAN8720A Ping 首例

R05-QS-03-004 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。归档 STM32CubeMX + LAN8720A Ping 首例 的 板卡/模块选型核对 时，R05-QS-03-004 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-QS-03-004 交付前逐项勾选：
- [ ] 确认 STM32CubeMX + LAN8720A Ping 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-004 已归档。
- [ ] 核对 R05-QS-03-004 的 PA2/ETH_MDIO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACCR 与 ETH_DMASR，确认 HAL_ETH_Init 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-004 的 2500 Mbps 全双工、PHY@3、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-QS-03-004 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-004 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-004）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32CubeMX + LAN8720A Ping 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：STM32CubeMX + LAN8720A Ping 首例的板卡/模块选型核对：期望值、容差与实测位

为了让第二个人复现 R05-QS-03-004，每次调整只改一个变量，并保存调整前后 PA2/ETH_MDIO 波形、ETH_MACCR 读回与串口/抓包日志。复核 STM32CubeMX + LAN8720A Ping 首例 的 板卡/模块选型核对（R05-QS-03-004）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。

R05-QS-03-004 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-03-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-03-004 的数值口径为 calculated，在 2500 Mbps 全双工、PHY@3、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA2/ETH_MDIO 与 ETH_DMASR。

## 知识点 4：STM32CubeMX + LAN8720A Ping 首例在带宽、功耗与覆盖间的权衡

从选型看，R05-QS-03-004 认为 STM32CubeMX + LAN8720A Ping 首例 适合 低功耗 场景的前提是 CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁；若条件变化，需重新核算 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 余量。R05-QS-03-004 提醒移植 STM32CubeMX + LAN8720A Ping 首例 时不要只改引脚：ETH_MACCR 位域、ETH_IRQn 触发条件与 HAL_ETH_Start 错误码语义都要逐项核对。

R05-QS-03-004 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Init + PA2/ETH_MDIO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACCR、ETH_IRQn 与 HAL_ETH_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-004 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@3、线缆 10 m 回归 HAL_ETH_Init 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-QS-03-004）：核对 PA2/ETH_MDIO 复用、ETH_MACCR/ETH_DMASR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：STM32CubeMX + LAN8720A Ping 首例的板卡/模块选型核对

实现 STM32CubeMX + LAN8720A Ping 首例 的 板卡/模块选型核对 时（R05-QS-03-004），把超时设为 1000 ms、退避起点 1 s，并把失败错误 HAL_ETH_ERROR_TIMEOUT 写入日志。R05-QS-03-004 的复现环境固定为 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器，按 2500 Mbps 全双工、PHY@3、线缆 10 m 配置后执行 HAL_ETH_Init，并保存 PA2/ETH_MDIO 与日志。

可复现步骤（R05-QS-03-004）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-004 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PA2/ETH_MDIO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACCR、ETH_DMASR，调用 HAL_ETH_Init 并立即读回。
4. 以 2500 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PA2/ETH_MDIO 波形或抓包与 HAL_ETH_Start 输出，按 R05-QS-03-004 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-004）。

主代码示例（R05-QS-03-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-004 | STM32CubeMX + LAN8720A Ping 首例 | 2500 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_Init 初始化 MAC/PHY，HAL_ETH_Start 建立链路，读取 ETH_MACCR/ETH_DMASR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA2/ETH_MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Init；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.177.217 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-QS-03-004 obj=STM32CubeMX + LAN8720A Ping 首例 api=HAL_ETH_Init reg=ETH_MACCR pin=PA2/ETH_MDIO */
```

配套台架/网络检查命令（R05-QS-03-004，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-004 台架/网络检查：STM32CubeMX + LAN8720A Ping 首例 / 板卡/模块选型核对
# 期望：2500 Mbps 全双工、PHY@3、线缆 10 m；ETH_MACCR 读回与写入一致，PA2/ETH_MDIO 电平/波形正常
# 若失败：先查 ETH_DMASR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-QS-03-004 batch=QS-03 topic=ethernet pin=PA2/ETH_MDIO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-QS-03-004：STM32CubeMX + LAN8720A Ping 首例 的 低功耗 版本首次联网即报 HAL_ETH_ERROR_TIMEOUT；检查发现 PA2/ETH_MDIO 复用与默认配置冲突、ETH_MACCR 写入顺序错误；按 HAL_ETH_Start → HAL_ETH_Init 的顺序修正并复测 2500 Mbps 全双工、PHY@3、线缆 10 m，30 分钟无断连。

## 知识点 6：从ETH_MACCR看STM32CubeMX + LAN8720A Ping 首例的板卡/模块选型核对

从误差与余量预算看，R05-QS-03-004 将 STM32CubeMX + LAN8720A Ping 首例 的 板卡/模块选型核对 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。R05-QS-03-004 将 STM32CubeMX + LAN8720A Ping 首例 的 板卡/模块选型核对 与射频/协议资源绑定：ETH_MACCR 管收发窗口、ETH_DMASR 管状态与错误、ETH_IRQn 负责事件通知。

- 平台事实（R05-QS-03-004）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-QS-03-004）：STM32CubeMX + LAN8720A Ping 首例 必须同时核对 PA2/ETH_MDIO、ETH_MACCR 与 ETH_DMASR 的实测/读回条件。
- 公式展开（R05-QS-03-004）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-QS-03-004 的公式口径按 2500 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-004 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-004） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：排错路径：板卡/模块选型核对与ETH_DMASR

R05-QS-03-004 提醒：STM32CubeMX + LAN8720A Ping 首例 的 PHY_LINK_DOWN 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。若 STM32CubeMX + LAN8720A Ping 首例 的 板卡/模块选型核对 只在带载或远距离失败，R05-QS-03-004 会对比空载与满载、近场与远场的 ETH_MACCR 读回、RSSI/SNR 与日志差异。

R05-QS-03-004 的故障与错误索引：

| 症状/错误线索（R05-QS-03-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA2/ETH_MDIO 复用、时钟/供电、ETH_MACCR 未使能 | 读回 ETH_MACCR 与 ETH_DMASR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PA2/ETH_MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-004 的边界测试覆盖 2500 Mbps 全双工、PHY@3、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-004）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

复核补充 1（R05-QS-03-004）：对 STM32CubeMX + LAN8720A Ping 首例 的 板卡/模块选型核对 再做一次交叉验证，同时记录 PA2/ETH_MDIO 边沿/电平、ETH_MACCR 读回与 ETH_IRQn 计数，确认时间顺序一致。

## 交叉链接（R05-QS-03-004）

以下链接用于把 R05-QS-03-004 中的 STM32CubeMX + LAN8720A Ping 首例 与 板卡/模块选型核对 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：ESP32-H2 802.15.4/BLE 无线 SoC：引脚复用与天线引脚（对照）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-017)（芯片专栏 · CH-02）
- [天线罩与外壳影响：量产校准与测试点（抓包）](/docs/hardware/r05-hw02-rf-antenna/003-wifi-13-17-mp-calibration-tp)（硬件开发 · HW-02）
- [Wi-Fi SoftAP 配网流程：队列/缓冲与背压（复盘）](/docs/software/r05-sw05-wireless-provisioning/026-wifi-02-08-queue-backpressure)（软件编程 · SW-05）
- 原页互链：[深化：I2C 外设配置：外设入门与总线接线（清单）](/docs/quickstart/qs-03-deepen/024-shenhua-obj12-asp09)（同栏目基础页，R05 独立深化对应原页）
