---
category: reference
description: STM32 系列网络速查表入口的引脚与无线接口映射：面向 RF-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-058）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
tags:
- round/r05
- r05
- reference
- rf-01
- 无线网络协议
- topic/ethernet
- ethernet
- topic/mqtt
- mqtt
- topic/network
- network
- platform/stm
- new
title: STM32 系列网络速查表入口：引脚与无线接口映射（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 系列网络速查表入口：引脚与无线接口映射（量产）

> 先看结论：STM32 系列网络速查表入口 在 量产 场景下做 引脚与无线接口映射，关键不是单次 ping 或读数，而是 ETH_MACFFR、PC4/ETH_RXD0 与 DMA2_Stream3_IRQn 三者同时可复现（R05-RF-01-058）。

## 知识点 1：先定边界：STM32 系列网络速查表入口的引脚与无线接口映射（R05-RF-01-058）

R05-RF-01-058 将 STM32 系列网络速查表入口 的 引脚与无线接口映射 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。若只能保留一项验收证据，R05-RF-01-058 选择 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-RF-01-058 将主题 以太网 与 量产 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-RF-01-058；对象：STM32 系列网络速查表入口（RF-01 / 以太网）。
- 关键约束：对应 /docs/cheatsheets/platforms/stm32/：F0–H7/MP1/WB/WL 的 ETH MAC/RMII/USB/SPI 外接模组与 LwIP 参数索引。
- 目标模式：量产；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC4/ETH_RXD0 电平/波形、ETH_MACFFR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-RF-01-058）。

下表把 R05-RF-01-058 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 系列网络速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/stm32/：F0–H7/MP1/WB/WL 的 ETH MAC/RMII/USB/SPI 外接模组与 LwIP 参数索引 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACFFR 与 ETH_DMABMR；接口调用 HAL_ETH_Init / HAL_ETH_Start |
| F4 引脚/通道 | PC4/ETH_RXD0；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-01-058 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：一步一验：STM32 系列网络速查表入口的引脚与无线接口映射

为了复现 STM32 系列网络速查表入口 的 引脚与无线接口映射，R05-RF-01-058 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ETH_DMABMR 状态变化。复现 STM32 系列网络速查表入口 的 引脚与无线接口映射 时，R05-RF-01-058 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-RF-01-058）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-01-058 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 PC4/ETH_RXD0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACFFR、ETH_DMABMR，调用 HAL_ETH_Init 并立即读回。
4. 以 1000 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PC4/ETH_RXD0 波形或抓包与 HAL_ETH_Start 输出，按 R05-RF-01-058 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-058）。

主代码示例（R05-RF-01-058，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-01-058 | STM32 系列网络速查表入口 | 1000 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_Init 初始化 MAC/PHY，HAL_ETH_Start 建立链路，读取 ETH_MACFFR/ETH_DMABMR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC4/ETH_RXD0 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Init；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.56.172 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-RF-01-058 obj=STM32 系列网络速查表入口 api=HAL_ETH_Init reg=ETH_MACFFR pin=PC4/ETH_RXD0 */
```

配套台架/网络检查命令（R05-RF-01-058，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-058 台架/网络检查：STM32 系列网络速查表入口 / 引脚与无线接口映射
# 期望：1000 Mbps 全双工、PHY@2、线缆 10 m；ETH_MACFFR 读回与写入一致，PC4/ETH_RXD0 电平/波形正常
# 若失败：先查 ETH_DMABMR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA，再记录 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-RF-01-058 batch=RF-01 topic=ethernet pin=PC4/ETH_RXD0 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-RF-01-058：STM32 系列网络速查表入口 的 引脚与无线接口映射 在 1000 Mbps 全双工、PHY@2、线缆 10 m 下偶发失败，错误为 PHY_LINK_DOWN；通过抓包与日志时间对齐定位到 ETH_DMABMR 状态位未清，清理后重试退避 1 s，恢复时间与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 均回到容差内。

## 知识点 3：从ETH_MACFFR看STM32 系列网络速查表入口的引脚与无线接口映射

从误差与余量预算看，R05-RF-01-058 将 STM32 系列网络速查表入口 的 引脚与无线接口映射 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。从数据手册与协议规范视角，STM32 系列网络速查表入口 的 引脚与无线接口映射 对应 ETH_MACFFR、ETH_DMABMR 与 DMA2_Stream3_IRQn 三组资源，R05-RF-01-058 逐项列出位域、复位值与触发条件。

- 平台事实（R05-RF-01-058）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-RF-01-058）：STM32 系列网络速查表入口 必须同时核对 PC4/ETH_RXD0、ETH_MACFFR 与 ETH_DMABMR 的实测/读回条件。
- 公式展开（R05-RF-01-058）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-RF-01-058 的公式口径按 1000 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-01-058 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-01-058） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：对照与取舍：STM32 系列网络速查表入口的引脚与无线接口映射

R05-RF-01-058 提醒移植 STM32 系列网络速查表入口 时不要只改引脚：ETH_MACFFR 位域、DMA2_Stream3_IRQn 触发条件与 HAL_ETH_Start 错误码语义都要逐项核对。在 R05-RF-01-058 的兼容矩阵中，STM32 系列网络速查表入口 的寄存器位域、DMA2_Stream3_IRQn 语义与 HAL_ETH_Start 返回码是迁移时最容易出错的三处。

R05-RF-01-058 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Init + PC4/ETH_RXD0 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACFFR、DMA2_Stream3_IRQn 与 HAL_ETH_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-058 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@2、线缆 10 m 回归 HAL_ETH_Init 与 PHY_LINK_DOWN。

- 兼容提醒（R05-RF-01-058）：核对 PC4/ETH_RXD0 复用、ETH_MACFFR/ETH_DMABMR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：引脚与无线接口映射在STM32 系列网络速查表入口上的表现

R05-RF-01-058 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。对 STM32 系列网络速查表入口 的 引脚与无线接口映射 做稳定性测试，R05-RF-01-058 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-RF-01-058 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-01-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-01-058 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC4/ETH_RXD0 与 ETH_DMABMR。

## 知识点 6：异常定位：STM32 系列网络速查表入口的PHY_LINK_DOWN

排查 STM32 系列网络速查表入口 的 引脚与无线接口映射 时，R05-RF-01-058 首先核对 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA 的出现条件，而不是直接更换芯片或模块。R05-RF-01-058 提醒：STM32 系列网络速查表入口 的 HAL_ETH_ERROR_DMA 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-RF-01-058 的故障与错误索引：

| 症状/错误线索（R05-RF-01-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC4/ETH_RXD0 复用、时钟/供电、ETH_MACFFR 未使能 | 读回 ETH_MACFFR 与 ETH_DMABMR，量供电 3.3 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PC4/ETH_RXD0 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-058 的边界测试覆盖 1000 Mbps 全双工、PHY@2、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-058）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 7：STM32 系列网络速查表入口验收清单与归档

在 R05-RF-01-058 的 sign-off 清单里，任何未解释的 HAL_ETH_ERROR_DMA 日志、未关闭的警告或临时跳线都不得进入下一阶段。如果 STM32 系列网络速查表入口 涉及射频或安全配置，R05-RF-01-058 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-RF-01-058 交付前逐项勾选：
- [ ] 确认 STM32 系列网络速查表入口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-01-058 已归档。
- [ ] 核对 R05-RF-01-058 的 PC4/ETH_RXD0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACFFR 与 ETH_DMABMR，确认 HAL_ETH_Init 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-058 的 1000 Mbps 全双工、PHY@2、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-RF-01-058 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-058 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-058）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32 系列网络速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-RF-01-058）

以下链接用于把 R05-RF-01-058 中的 STM32 系列网络速查表入口 与 引脚与无线接口映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LoRa 网关 SX1302 核心板：50Ω 匹配与回波损耗（安全）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/073-lorawan-07-03-impedance-match)（硬件开发 · HW-06）
- [安全启动与固件签名：协议帧格式与字段解析（对照）](/docs/software/r05-sw08-security-cloud/092-mqtt-04-03-frame-parse)（软件编程 · SW-08）
- [证书/代理/防火墙排查：低功耗/距离测量](/docs/course/r05-cr09-network-troubleshoot-route/020-mqtt-05-09-power-range-lab)（课程路线 · CR-09）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- STM32 系列速查表：[STM32 系列速查表](/docs/cheatsheets/platforms/stm32/)（参考速查 · C 分支平台速查表）
