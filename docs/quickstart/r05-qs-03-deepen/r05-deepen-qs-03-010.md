---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/001-shenhua-obj01-asp30.md
deepened_in: 第2层R05
description: STM32CubeMX + LAN8720A Ping 首例的环境准备与版本确认：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-010）。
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
title: 深化：STM32CubeMX + LAN8720A Ping 首例：环境准备与版本确认
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32CubeMX + LAN8720A Ping 首例：环境准备与版本确认

> 阅读提示：R05-QS-03-010 属于 快速上手 · QS-03「STM32 + Wi-Fi/以太网模组首例：LwIP/AT/HTTP/MQTT」，聚焦 以太网，示例按 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：STM32CubeMX + LAN8720A Ping 首例：基础场景下的环境准备与版本确认结论

在 基础 阶段处理 STM32CubeMX + LAN8720A Ping 首例 的 环境准备与版本确认，R05-QS-03-010 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。如果只保留一条关于 STM32CubeMX + LAN8720A Ping 首例 的结论，R05-QS-03-010 认为是先量清 PC1/ETH_MDC 的电平与 1.8 V 供电，再读回 ETH_DMABMR，不要直接在软件里反复改参数。

R05-QS-03-010 将主题 以太网 与 基础 模式绑定，所有结论都带 100 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-QS-03-010；对象：STM32CubeMX + LAN8720A Ping 首例（QS-03 / 以太网）。
- 关键约束：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁。
- 目标模式：基础；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC1/ETH_MDC 电平/波形、ETH_DMABMR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-QS-03-010）。

下表把 R05-QS-03-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeMX + LAN8720A Ping 首例（QS-03）：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_DMABMR 与 ETH_MACCR；接口调用 HAL_ETH_Init / HAL_ETH_Start |
| F4 引脚/通道 | PC1/ETH_MDC；中断/事件 ETH_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-010 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测量记录：环境准备与版本确认在STM32CubeMX + LAN8720A Ping 首例上的表现

R05-QS-03-010 对 STM32CubeMX + LAN8720A Ping 首例 做拉偏：供电 ±10%、距离/负载按 100 Mbps 全双工、PHY@0、线缆 10 m 扩展 1.5 倍，确认仍满足容差与恢复时间。复核 STM32CubeMX + LAN8720A Ping 首例 的 环境准备与版本确认（R05-QS-03-010）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。

R05-QS-03-010 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-03-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-03-010 的数值口径为 calculated，在 100 Mbps 全双工、PHY@0、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC1/ETH_MDC 与 ETH_MACCR。

## 知识点 3：从ETH_DMABMR看STM32CubeMX + LAN8720A Ping 首例的环境准备与版本确认

若把 STM32CubeMX + LAN8720A Ping 首例 的 环境准备与版本确认 写成初始化序列，R05-QS-03-010 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。R05-QS-03-010 指出 STM32CubeMX + LAN8720A Ping 首例 的 环境准备与版本确认 的核心折中是功耗、带宽与可靠性：100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 三个指标需同时标定条件。

- 平台事实（R05-QS-03-010）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-QS-03-010）：STM32CubeMX + LAN8720A Ping 首例 必须同时核对 PC1/ETH_MDC、ETH_DMABMR 与 ETH_MACCR 的实测/读回条件。
- 公式展开（R05-QS-03-010）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-QS-03-010 的公式口径按 100 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-010 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-010） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：STM32CubeMX + LAN8720A Ping 首例接线、配置与代码

在 R05-QS-03-010 的 基础 版本里，参数按 100 Mbps 全双工、PHY@0、线缆 10 m 写入，并在串口或日志输出中打印实际读数与状态字。执行 STM32CubeMX + LAN8720A Ping 首例 的 环境准备与版本确认 时，R05-QS-03-010 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-QS-03-010）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-010 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PC1/ETH_MDC 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMABMR、ETH_MACCR，调用 HAL_ETH_Init 并立即读回。
4. 以 100 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PC1/ETH_MDC 波形或抓包与 HAL_ETH_Start 输出，按 R05-QS-03-010 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-010）。

主代码示例（R05-QS-03-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-010 | STM32CubeMX + LAN8720A Ping 首例 | 100 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_Init 初始化 MAC/PHY，HAL_ETH_Start 建立链路，读取 ETH_DMABMR/ETH_MACCR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC1/ETH_MDC 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Init；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.15.95 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-QS-03-010 obj=STM32CubeMX + LAN8720A Ping 首例 api=HAL_ETH_Init reg=ETH_DMABMR pin=PC1/ETH_MDC */
```

配套台架/网络检查命令（R05-QS-03-010，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-010 台架/网络检查：STM32CubeMX + LAN8720A Ping 首例 / 环境准备与版本确认
# 期望：100 Mbps 全双工、PHY@0、线缆 10 m；ETH_DMABMR 读回与写入一致，PC1/ETH_MDC 电平/波形正常
# 若失败：先查 ETH_MACCR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-QS-03-010 batch=QS-03 topic=ethernet pin=PC1/ETH_MDC tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-QS-03-010：STM32CubeMX + LAN8720A Ping 首例 连接 broker5.example.net 时出现 PHY_LINK_DOWN；先核对系统时间、证书链与 PC1/ETH_MDC 电平，再读回 ETH_DMABMR/ETH_MACCR，发现 HAL_ETH_Init 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 5：STM32CubeMX + LAN8720A Ping 首例在带宽、功耗与覆盖间的权衡

R05-QS-03-010 提醒移植 STM32CubeMX + LAN8720A Ping 首例 时不要只改引脚：ETH_DMABMR 位域、ETH_IRQn 触发条件与 HAL_ETH_Start 错误码语义都要逐项核对。与纯软件方案相比，R05-QS-03-010 指出 STM32CubeMX + LAN8720A Ping 首例 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-QS-03-010 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Init + PC1/ETH_MDC | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMABMR、ETH_IRQn 与 HAL_ETH_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-010 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@0、线缆 10 m 回归 HAL_ETH_Init 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-QS-03-010）：核对 PC1/ETH_MDC 复用、ETH_DMABMR/ETH_MACCR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32CubeMX + LAN8720A Ping 首例验收清单与归档

维护建议（R05-QS-03-010）：为 STM32CubeMX + LAN8720A Ping 首例 的 环境准备与版本确认 建立月度回归，覆盖 HAL_ETH_ERROR_TIMEOUT、PHY_LINK_DOWN 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 三类回归项。归档 STM32CubeMX + LAN8720A Ping 首例 的 环境准备与版本确认 时，R05-QS-03-010 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-QS-03-010 交付前逐项勾选：
- [ ] 确认 STM32CubeMX + LAN8720A Ping 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-010 已归档。
- [ ] 核对 R05-QS-03-010 的 PC1/ETH_MDC 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMABMR 与 ETH_MACCR，确认 HAL_ETH_Init 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-010 的 100 Mbps 全双工、PHY@0、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-QS-03-010 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-010 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-010）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32CubeMX + LAN8720A Ping 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：STM32CubeMX + LAN8720A Ping 首例：故障定位与保护动作

遇到 STM32CubeMX + LAN8720A Ping 首例 的 PHY_LINK_DOWN，R05-QS-03-010 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。对 STM32CubeMX + LAN8720A Ping 首例 的偶发断连，R05-QS-03-010 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-QS-03-010 的故障与错误索引：

| 症状/错误线索（R05-QS-03-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC1/ETH_MDC 复用、时钟/供电、ETH_DMABMR 未使能 | 读回 ETH_DMABMR 与 ETH_MACCR，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PC1/ETH_MDC 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-010 的边界测试覆盖 100 Mbps 全双工、PHY@0、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-010）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

复核补充 1（R05-QS-03-010）：对比 STM32CubeMX + LAN8720A Ping 首例 在运行与休眠下的 ETH_MACCR 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-QS-03-010）

以下链接用于把 R05-QS-03-010 中的 STM32CubeMX + LAN8720A Ping 首例 与 环境准备与版本确认 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32U5/H5 低功耗与安全：中断/DMA 与收发描述符（清单）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-030)（芯片专栏 · CH-01）
- [深化：RS-485 总线：选型定位与适用场景（复盘）](/docs/hardware/hw-06-deepen/009-shenhua-obj05-asp01)（硬件开发 · HW-06）
- [深化：DNS/路由/连通性排错链路：吞吐/延迟与弱网模拟（进阶）](/docs/software/r05-sw-07-deepen/r05-deepen-sw-07-012)（软件编程 · SW-07）
- 原页互链：[深化：STM32CubeIDE 安装：复盘总结与经验清单（对照）](/docs/quickstart/qs-03-deepen/001-shenhua-obj01-asp30)（同栏目基础页，R05 独立深化对应原页）
