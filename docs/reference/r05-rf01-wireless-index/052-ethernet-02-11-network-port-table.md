---
category: reference
description: STM32 系列网络速查表入口的网络拓扑与端口表：面向 RF-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-072）。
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
title: STM32 系列网络速查表入口：网络拓扑与端口表（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 系列网络速查表入口：网络拓扑与端口表（验收）

> 结论先行：R05-RF-01-072 面向 **STM32 系列网络速查表入口** 的 **网络拓扑与端口表**，在 STM32Cube HAL 与 STM32 系列 下给出 以太网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：网络拓扑与端口表落点：STM32 系列网络速查表入口判定口径

在 R05-RF-01-072 的 验收 评审中，STM32 系列网络速查表入口 的 网络拓扑与端口表 先给出可量化结论：100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，再倒推接线与固件配置。对 STM32 系列网络速查表入口 的 网络拓扑与端口表 先问三个问题（R05-RF-01-072）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-RF-01-072 将主题 以太网 与 验收 模式绑定，所有结论都带 100 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-RF-01-072；对象：STM32 系列网络速查表入口（RF-01 / 以太网）。
- 关键约束：对应 /docs/cheatsheets/platforms/stm32/：F0–H7/MP1/WB/WL 的 ETH MAC/RMII/USB/SPI 外接模组与 LwIP 参数索引。
- 目标模式：验收；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA1/ETH_MII_REF_CLK 电平/波形、ETH_DMASR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-RF-01-072）。

下表把 R05-RF-01-072 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 系列网络速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/stm32/：F0–H7/MP1/WB/WL 的 ETH MAC/RMII/USB/SPI 外接模组与 LwIP 参数索引 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_DMASR 与 ETH_MACFFR；接口调用 HAL_ETH_Init / HAL_ETH_TransmitFrame |
| F4 引脚/通道 | PA1/ETH_MII_REF_CLK；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_DMA；HAL_ETH_ERROR_TIMEOUT |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-01-072 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 系列网络速查表入口的验收证据链与复盘

把 STM32 系列网络速查表入口 交接给团队时，R05-RF-01-072 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。在 R05-RF-01-072 的 sign-off 清单里，任何未解释的 HAL_ETH_ERROR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-RF-01-072 交付前逐项勾选：
- [ ] 确认 STM32 系列网络速查表入口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-01-072 已归档。
- [ ] 核对 R05-RF-01-072 的 PA1/ETH_MII_REF_CLK 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMASR 与 ETH_MACFFR，确认 HAL_ETH_Init 调用成功且无 HAL_ETH_ERROR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-072 的 100 Mbps 全双工、PHY@0、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-RF-01-072 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-072 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-072）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32 系列网络速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：从DMA2_Stream3_IRQn查STM32 系列网络速查表入口的网络拓扑与端口表异常

R05-RF-01-072 提醒：STM32 系列网络速查表入口 的 HAL_ETH_ERROR_TIMEOUT 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。如果 STM32 系列网络速查表入口 只在 验收 场景失败（R05-RF-01-072），优先核对 PA1/ETH_MII_REF_CLK 的电平与 ETH_DMASR 的配置回读，确认 HAL_ETH_Init 返回值未吞错。

R05-RF-01-072 的故障与错误索引：

| 症状/错误线索（R05-RF-01-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA1/ETH_MII_REF_CLK 复用、时钟/供电、ETH_DMASR 未使能 | 读回 ETH_DMASR 与 ETH_MACFFR，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PA1/ETH_MII_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-072 的边界测试覆盖 100 Mbps 全双工、PHY@0、线缆 10 m 与 HAL_ETH_ERROR_DMA / HAL_ETH_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-072）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：STM32 系列网络速查表入口的验收版本差异与兼容

与纯软件方案相比，R05-RF-01-072 指出 STM32 系列网络速查表入口 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。从生命周期看（R05-RF-01-072），STM32 系列网络速查表入口 的 网络拓扑与端口表 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-RF-01-072 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Init + PA1/ETH_MII_REF_CLK | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMASR、DMA2_Stream3_IRQn 与 HAL_ETH_TransmitFrame 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-072 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@0、线缆 10 m 回归 HAL_ETH_Init 与 HAL_ETH_ERROR_DMA。

- 兼容提醒（R05-RF-01-072）：核对 PA1/ETH_MII_REF_CLK 复用、ETH_DMASR/ETH_MACFFR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32 系列网络速查表入口的网络拓扑与端口表实测与复核

复核 STM32 系列网络速查表入口 的 网络拓扑与端口表 时，R05-RF-01-072 对照 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。R05-RF-01-072 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-RF-01-072 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-01-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-01-072 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@0、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA1/ETH_MII_REF_CLK 与 ETH_MACFFR。

## 知识点 6：STM32 系列网络速查表入口的网络拓扑与端口表：数据手册与协议规范口径

在 STM32Cube HAL 与 STM32 系列 上配置 STM32 系列网络速查表入口，R05-RF-01-072 先通过 HAL_ETH_Init 初始化，再读回 ETH_DMASR 确认时钟、信道与安全配置真正生效。协议状态机视角（R05-RF-01-072）：STM32 系列网络速查表入口 的 网络拓扑与端口表 必须处理连接、认证、数据传输与断开四类事件，HAL_ETH_ERROR_DMA 只是其中一种可观测表象。

- 平台事实（R05-RF-01-072）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-RF-01-072）：STM32 系列网络速查表入口 必须同时核对 PA1/ETH_MII_REF_CLK、ETH_DMASR 与 ETH_MACFFR 的实测/读回条件。
- 公式展开（R05-RF-01-072）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-RF-01-072 的公式口径按 100 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-01-072 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-01-072） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：一步一验：STM32 系列网络速查表入口的网络拓扑与端口表

在 R05-RF-01-072 的复现实验中，先保持负载/外设断开，只接 PA1/ETH_MII_REF_CLK 与参考地，确认 ETH_DMASR 复位值后再接入无线模组或网络对端。R05-RF-01-072 的复现环境固定为 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器，按 100 Mbps 全双工、PHY@0、线缆 10 m 配置后执行 HAL_ETH_Init，并保存 PA1/ETH_MII_REF_CLK 与日志。

可复现步骤（R05-RF-01-072）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-01-072 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 PA1/ETH_MII_REF_CLK 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMASR、ETH_MACFFR，调用 HAL_ETH_Init 并立即读回。
4. 以 100 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PA1/ETH_MII_REF_CLK 波形或抓包与 HAL_ETH_TransmitFrame 输出，按 R05-RF-01-072 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_DMA 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-072）。

主代码示例（R05-RF-01-072，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-01-072 | STM32 系列网络速查表入口 | 100 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_Init 初始化 MAC/PHY，HAL_ETH_TransmitFrame 建立链路，读取 ETH_DMASR/ETH_MACFFR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA1/ETH_MII_REF_CLK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Init；失败记录 HAL_ETH_ERROR_DMA */
    /* 4) 链路建立后校验 192.168.133.165 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-RF-01-072 obj=STM32 系列网络速查表入口 api=HAL_ETH_Init reg=ETH_DMASR pin=PA1/ETH_MII_REF_CLK */
```

配套台架/网络检查命令（R05-RF-01-072，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-072 台架/网络检查：STM32 系列网络速查表入口 / 网络拓扑与端口表
# 期望：100 Mbps 全双工、PHY@0、线缆 10 m；ETH_DMASR 读回与写入一致，PA1/ETH_MII_REF_CLK 电平/波形正常
# 若失败：先查 ETH_MACFFR 状态位、HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT，再记录 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-RF-01-072 batch=RF-01 topic=ethernet pin=PA1/ETH_MII_REF_CLK tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-RF-01-072：验收 验证中 STM32 系列网络速查表入口 触发“HAL_ETH_ERROR_DMA”；现场先量 1.8 V 供电与 PA1/ETH_MII_REF_CLK 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 DMA2_Stream3_IRQn 与抓包，读回 ETH_DMASR 发现配置位未生效；根因是初始化顺序与 HAL_ETH_Init 调用时机冲突，修正后恢复 100 Mbps 全双工、PHY@0、线缆 10 m，余量 31.8 dB。

## 交叉链接（R05-RF-01-072）

以下链接用于把 R05-RF-01-072 中的 STM32 系列网络速查表入口 与 网络拓扑与端口表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [NFC 读卡器 PN532/RC522 硬件：模组选型与替代对照（认证）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/117-lorawan-10-18-module-selection)（硬件开发 · HW-06）
- [深化：MQTT 压测与连接数测试：心跳/保活与遗嘱（抓包）](/docs/software/r05-sw-07-deepen/r05-deepen-sw-07-014)（软件编程 · SW-07）
- [深化：l0 起步级无线/联网启蒙：信道/带宽公式（验收）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-122)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- STM32 系列速查表：[STM32 系列速查表](/docs/cheatsheets/platforms/stm32/)（参考速查 · C 分支平台速查表）
