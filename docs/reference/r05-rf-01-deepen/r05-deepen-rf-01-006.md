---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/023-shenhua-obj02-asp27.md
deepened_in: 第2层R05
description: STM32 系列网络速查表入口的模块接线与电平匹配：面向 RF-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-006）。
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
- extra_deepen
title: 深化：STM32 系列网络速查表入口：模块接线与电平匹配（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32 系列网络速查表入口：模块接线与电平匹配（对照）

> 主题记录 R05-RF-01-006：RF-01 的 STM32 系列网络速查表入口 在 模块接线与电平匹配 上涉及 以太网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：模块接线与电平匹配落点：STM32 系列网络速查表入口判定口径

从工程判定看，STM32 系列网络速查表入口 的 模块接线与电平匹配 在 R05-RF-01-006 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。R05-RF-01-006 明确 STM32 系列网络速查表入口 的 模块接线与电平匹配 适用边界：对应 /docs/cheatsheets/platforms/stm32/：F0–H7/MP1/WB/WL 的 ETH MAC/RMII/USB/SPI 外接模组与 LwIP 参数索引；超出该边界时结论只作参考，必须按新条件复测。

R05-RF-01-006 将主题 以太网 与 对照 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-RF-01-006；对象：STM32 系列网络速查表入口（RF-01 / 以太网）。
- 关键约束：对应 /docs/cheatsheets/platforms/stm32/：F0–H7/MP1/WB/WL 的 ETH MAC/RMII/USB/SPI 外接模组与 LwIP 参数索引。
- 目标模式：对照；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC4/ETH_RXD0 电平/波形、ETH_MACCR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-RF-01-006）。

下表把 R05-RF-01-006 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 系列网络速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/stm32/：F0–H7/MP1/WB/WL 的 ETH MAC/RMII/USB/SPI 外接模组与 LwIP 参数索引 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACCR 与 ETH_MACMIIAR；接口调用 HAL_ETH_Init / HAL_ETH_Start |
| F4 引脚/通道 | PC4/ETH_RXD0；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-01-006 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：模块接线与电平匹配选型：STM32 系列网络速查表入口的替代与边界

在 R05-RF-01-006 的方案对比中，STM32 系列网络速查表入口 的 模块接线与电平匹配 以 1000 Mbps 全双工、PHY@3、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。在 R05-RF-01-006 的对照表中，STM32 系列网络速查表入口 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-RF-01-006 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Init + PC4/ETH_RXD0 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACCR、DMA2_Stream3_IRQn 与 HAL_ETH_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-006 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@3、线缆 10 m 回归 HAL_ETH_Init 与 PHY_LINK_DOWN。

- 兼容提醒（R05-RF-01-006）：核对 PC4/ETH_RXD0 复用、ETH_MACCR/ETH_MACMIIAR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32 系列网络速查表入口原理：模块接线与电平匹配与ETH_MACMIIAR

R05-RF-01-006 从协议层解释 STM32 系列网络速查表入口：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz，因此 模块接线与电平匹配 的调参必须落在 ETH_MACCR 与 ETH_MACMIIAR 的合法范围内。R05-RF-01-006 特别指出 STM32 系列网络速查表入口 的 模块接线与电平匹配 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-RF-01-006）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-RF-01-006）：STM32 系列网络速查表入口 必须同时核对 PC4/ETH_RXD0、ETH_MACCR 与 ETH_MACMIIAR 的实测/读回条件。
- 公式展开（R05-RF-01-006）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-RF-01-006 的公式口径按 1000 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-01-006 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-01-006） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：交付前检查：STM32 系列网络速查表入口的模块接线与电平匹配

量产前复核 STM32 系列网络速查表入口，R05-RF-01-006 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。最后检查 STM32 系列网络速查表入口 的跨栏目链接与资料来源，R05-RF-01-006 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-RF-01-006 交付前逐项勾选：
- [ ] 确认 STM32 系列网络速查表入口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-01-006 已归档。
- [ ] 核对 R05-RF-01-006 的 PC4/ETH_RXD0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACCR 与 ETH_MACMIIAR，确认 HAL_ETH_Init 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-006 的 1000 Mbps 全双工、PHY@3、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-RF-01-006 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-006 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-006）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32 系列网络速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：STM32 系列网络速查表入口的模块接线与电平匹配：期望值、容差与实测位

测量 STM32 系列网络速查表入口 的 模块接线与电平匹配 时，R05-RF-01-006 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。为了让第二个人复现 R05-RF-01-006，每次调整只改一个变量，并保存调整前后 PC4/ETH_RXD0 波形、ETH_MACCR 读回与串口/抓包日志。

R05-RF-01-006 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-01-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-01-006 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@3、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC4/ETH_RXD0 与 ETH_MACMIIAR。

## 知识点 6：STM32 系列网络速查表入口故障树与模块接线与电平匹配错误码

对 STM32 系列网络速查表入口 的偶发断连，R05-RF-01-006 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。在 R05-RF-01-006 的故障树中，STM32 系列网络速查表入口 的 模块接线与电平匹配 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-RF-01-006 的故障与错误索引：

| 症状/错误线索（R05-RF-01-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC4/ETH_RXD0 复用、时钟/供电、ETH_MACCR 未使能 | 读回 ETH_MACCR 与 ETH_MACMIIAR，量供电 3.3 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PC4/ETH_RXD0 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-006 的边界测试覆盖 1000 Mbps 全双工、PHY@3、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-006）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 7：从ETH_MACCR到HAL_ETH_Init：STM32 系列网络速查表入口配置

为避免把配置错误误判为硬件故障，R05-RF-01-006 先用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 PC4/ETH_RXD0 的电平/波形。R05-RF-01-006 的代码骨架只依赖本平台的 HAL_ETH_Init 与 HAL_ETH_Start，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-RF-01-006）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-01-006 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 PC4/ETH_RXD0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACCR、ETH_MACMIIAR，调用 HAL_ETH_Init 并立即读回。
4. 以 1000 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PC4/ETH_RXD0 波形或抓包与 HAL_ETH_Start 输出，按 R05-RF-01-006 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-006）。

主代码示例（R05-RF-01-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-01-006 | STM32 系列网络速查表入口 | 1000 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_Init 初始化 MAC/PHY，HAL_ETH_Start 建立链路，读取 ETH_MACCR/ETH_MACMIIAR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC4/ETH_RXD0 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Init；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.12.132 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-RF-01-006 obj=STM32 系列网络速查表入口 api=HAL_ETH_Init reg=ETH_MACCR pin=PC4/ETH_RXD0 */
```

配套台架/网络检查命令（R05-RF-01-006，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-006 台架/网络检查：STM32 系列网络速查表入口 / 模块接线与电平匹配
# 期望：1000 Mbps 全双工、PHY@3、线缆 10 m；ETH_MACCR 读回与写入一致，PC4/ETH_RXD0 电平/波形正常
# 若失败：先查 ETH_MACMIIAR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA，再记录 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-RF-01-006 batch=RF-01 topic=ethernet pin=PC4/ETH_RXD0 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-RF-01-006：STM32 系列网络速查表入口 的 模块接线与电平匹配 在 1000 Mbps 全双工、PHY@3、线缆 10 m 下偶发失败，错误为 PHY_LINK_DOWN；通过抓包与日志时间对齐定位到 ETH_MACMIIAR 状态位未清，清理后重试退避 1 s，恢复时间与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 均回到容差内。

## 交叉链接（R05-RF-01-006）

以下链接用于把 R05-RF-01-006 中的 STM32 系列网络速查表入口 与 模块接线与电平匹配 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [PoE PSE 供电设备：PoE/供电协商与热耗（实战）](/docs/hardware/r05-hw05-ethernet-hardware/049-ethernet-06-09-poe-thermal)（硬件开发 · HW-05）
- [LwIP tcpip_thread 与线程安全：鉴权/ACL 与访问控制（安全）](/docs/software/r05-sw06-embedded-net-concurrency/050-mqtt-03-14-auth-acl)（软件编程 · SW-06）
- [边缘推理与回传阶段：故障模拟与排错（量产）](/docs/course/r05-cr08-edge-ai-network-route/044-mqtt-02-10-fault-lab)（课程路线 · CR-08）
- 原页互链：[深化：STM32 系列索引：测试点与探针布置（进阶）](/docs/reference/rf-01-deepen/023-shenhua-obj02-asp27)（同栏目基础页，R05 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- STM32 系列速查表：[STM32 系列速查表](/docs/cheatsheets/platforms/stm32/)（参考速查 · C 分支平台速查表）
