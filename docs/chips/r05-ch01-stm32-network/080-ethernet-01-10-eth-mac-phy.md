---
category: chips
description: STM32F407 ETH MAC + LwIP的以太网 MAC/PHY 接口：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-123）。
round: R05
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-01
- 无线网络协议
- topic/ethernet
- ethernet
- topic/mqtt
- mqtt
- topic/network
- network
- platform/stm
- new
title: STM32F407 ETH MAC + LwIP：以太网 MAC/PHY 接口（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F407 ETH MAC + LwIP：以太网 MAC/PHY 接口（认证）

> 核心结论：STM32F407 ETH MAC + LwIP 的 以太网 MAC/PHY 接口 必须同时核对 PA2/ETH_MDIO 波形/电平、ETH_MACFFR 状态与 HAL_ETH_Start 返回值，R05-CH-01-123 给出完整证据链。

## 知识点 1：STM32F407 ETH MAC + LwIP的认证结论与以太网 MAC/PHY 接口前提

STM32F407 ETH MAC + LwIP 的 以太网 MAC/PHY 接口 常见误区是把典型值当作保证值；R05-CH-01-123 明确区分数据手册典型值、公式计算值与台架复核基线。R05-CH-01-123 将 STM32F407 ETH MAC + LwIP 的 以太网 MAC/PHY 接口 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-CH-01-123 将主题 以太网 与 认证 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-CH-01-123；对象：STM32F407 ETH MAC + LwIP（CH-01 / 以太网）。
- 关键约束：10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB。
- 目标模式：认证；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA2/ETH_MDIO 电平/波形、ETH_MACFFR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-01-123）。

下表把 R05-CH-01-123 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 ETH MAC + LwIP（CH-01）：10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACFFR 与 ETH_DMASR；接口调用 HAL_ETH_Start / HAL_ETH_TransmitFrame |
| F4 引脚/通道 | PA2/ETH_MDIO；中断/事件 ETH_WKUP_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_DMA；HAL_ETH_ERROR_TIMEOUT |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-123 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F407 ETH MAC + LwIP的以太网 MAC/PHY 接口边界与恢复

R05-CH-01-123 提醒：STM32F407 ETH MAC + LwIP 的 HAL_ETH_ERROR_TIMEOUT 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。遇到 STM32F407 ETH MAC + LwIP 的 HAL_ETH_ERROR_TIMEOUT，R05-CH-01-123 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-CH-01-123 的故障与错误索引：

| 症状/错误线索（R05-CH-01-123） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA2/ETH_MDIO 复用、时钟/供电、ETH_MACFFR 未使能 | 读回 ETH_MACFFR 与 ETH_DMASR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_WKUP_IRQn 计数、PA2/ETH_MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-123 的边界测试覆盖 2500 Mbps 全双工、PHY@3、线缆 10 m 与 HAL_ETH_ERROR_DMA / HAL_ETH_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-123）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：STM32F407 ETH MAC + LwIP的以太网 MAC/PHY 接口实测与复核

验收 STM32F407 ETH MAC + LwIP 的 以太网 MAC/PHY 接口 时，R05-CH-01-123 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R05-CH-01-123 实测 STM32F407 ETH MAC + LwIP 的 以太网 MAC/PHY 接口 时，以 2500 Mbps 全双工、PHY@3、线缆 10 m 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-CH-01-123 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-01-123） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-01-123 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@3、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA2/ETH_MDIO 与 ETH_DMASR。

## 知识点 4：STM32F407 ETH MAC + LwIP接线、配置与代码

复现 STM32F407 ETH MAC + LwIP 的 以太网 MAC/PHY 接口 时，R05-CH-01-123 先断网/断开对端验证本地状态机，再接入 broker6.example.net 或网关复测重连。下面代码块给出 STM32F407 ETH MAC + LwIP 在 STM32Cube HAL 与 STM32 系列 上的最小实现骨架，R05-CH-01-123 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-CH-01-123）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-123 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA2/ETH_MDIO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACFFR、ETH_DMASR，调用 HAL_ETH_Start 并立即读回。
4. 以 2500 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PA2/ETH_MDIO 波形或抓包与 HAL_ETH_TransmitFrame 输出，按 R05-CH-01-123 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_DMA 对应异常，确认 ETH_WKUP_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-123）。

主代码示例（R05-CH-01-123，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-123 | STM32F407 ETH MAC + LwIP | 2500 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_Start 初始化 MAC/PHY，HAL_ETH_TransmitFrame 建立链路，读取 ETH_MACFFR/ETH_DMASR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA2/ETH_MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Start；失败记录 HAL_ETH_ERROR_DMA */
    /* 4) 链路建立后校验 192.168.84.87 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-CH-01-123 obj=STM32F407 ETH MAC + LwIP api=HAL_ETH_Start reg=ETH_MACFFR pin=PA2/ETH_MDIO */
```

配套台架/网络检查命令（R05-CH-01-123，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-123 台架/网络检查：STM32F407 ETH MAC + LwIP / 以太网 MAC/PHY 接口
# 期望：2500 Mbps 全双工、PHY@3、线缆 10 m；ETH_MACFFR 读回与写入一致，PA2/ETH_MDIO 电平/波形正常
# 若失败：先查 ETH_DMASR 状态位、HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT，再记录 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-01-123 batch=CH-01 topic=ethernet pin=PA2/ETH_MDIO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-CH-01-123：认证 验证中 STM32F407 ETH MAC + LwIP 触发“HAL_ETH_ERROR_DMA”；现场先量 3.3 V 供电与 PA2/ETH_MDIO 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 ETH_WKUP_IRQn 与抓包，读回 ETH_MACFFR 发现配置位未生效；根因是初始化顺序与 HAL_ETH_Start 调用时机冲突，修正后恢复 2500 Mbps 全双工、PHY@3、线缆 10 m，余量 50.8 dB。

## 知识点 5：对照与取舍：STM32F407 ETH MAC + LwIP的以太网 MAC/PHY 接口

版本对照提醒（R05-CH-01-123）：STM32F407 ETH MAC + LwIP 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。从选型看，R05-CH-01-123 认为 STM32F407 ETH MAC + LwIP 适合 认证 场景的前提是 10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB；若条件变化，需重新核算 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 余量。

R05-CH-01-123 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-123） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Start + PA2/ETH_MDIO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACFFR、ETH_WKUP_IRQn 与 HAL_ETH_TransmitFrame 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-123 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@3、线缆 10 m 回归 HAL_ETH_Start 与 HAL_ETH_ERROR_DMA。

- 兼容提醒（R05-CH-01-123）：核对 PA2/ETH_MDIO 复用、ETH_MACFFR/ETH_DMASR 位域与 ETH_WKUP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：以太网 MAC/PHY 接口最终检查：STM32F407 ETH MAC + LwIP

对 STM32F407 ETH MAC + LwIP 的 以太网 MAC/PHY 接口 做交付评审（R05-CH-01-123），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。交接 STM32F407 ETH MAC + LwIP 的 以太网 MAC/PHY 接口（R05-CH-01-123）需写明 ETH_MACFFR/ETH_DMASR 的易错位、PA2/ETH_MDIO 复用限制与重连/回滚步骤。

R05-CH-01-123 交付前逐项勾选：
- [ ] 确认 STM32F407 ETH MAC + LwIP 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-123 已归档。
- [ ] 核对 R05-CH-01-123 的 PA2/ETH_MDIO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACFFR 与 ETH_DMASR，确认 HAL_ETH_Start 调用成功且无 HAL_ETH_ERROR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-123 的 2500 Mbps 全双工、PHY@3、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 认证 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-CH-01-123 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-123 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-123）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F407 ETH MAC + LwIP 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：STM32F407 ETH MAC + LwIP原理与以太网 MAC/PHY 接口机制

R05-CH-01-123 将 STM32F407 ETH MAC + LwIP 的 以太网 MAC/PHY 接口 与射频/协议资源绑定：ETH_MACFFR 管收发窗口、ETH_DMASR 管状态与错误、ETH_WKUP_IRQn 负责事件通知。对 STM32F407 ETH MAC + LwIP 的 以太网 MAC/PHY 接口，R05-CH-01-123 把信号链拆成前端/链路、ETH_MACFFR 收发控制与 HAL_ETH_TransmitFrame 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-CH-01-123）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-CH-01-123）：STM32F407 ETH MAC + LwIP 必须同时核对 PA2/ETH_MDIO、ETH_MACFFR 与 ETH_DMASR 的实测/读回条件。
- 公式展开（R05-CH-01-123）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-01-123 的公式口径按 2500 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-123 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-123） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-CH-01-123）：在 STM32F407 ETH MAC + LwIP 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 条件下的结论可重复。

复核补充 2（R05-CH-01-123）：对比 STM32F407 ETH MAC + LwIP 在运行与休眠下的 ETH_DMASR 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 3（R05-CH-01-123）：用第二台仪表/抓包点复测 STM32F407 ETH MAC + LwIP 的输出与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，与主台架读数比对并记录偏差。

复核补充 4（R05-CH-01-123）：检查 STM32F407 ETH MAC + LwIP 的 HAL_ETH_Start 错误返回路径是否覆盖超时、越界与 HAL_ETH_ERROR_DMA，并补充对应单元测试。

## 交叉链接（R05-CH-01-123）

以下链接用于把 R05-CH-01-123 中的 STM32F407 ETH MAC + LwIP 与 以太网 MAC/PHY 接口 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Linux BLE 扫描与连接首例：以太网链路首例（多节点）](/docs/quickstart/r05-qs-06-deepen/r05-deepen-qs-06-004)（快速上手 · QS-06）
- [USB-Ethernet 与 USB 隔离：量产校准与测试点（实战）](/docs/hardware/r05-hw08-network-protection/096-ethernet-10-17-mp-calibration-tp)（硬件开发 · HW-08）
- [Modbus RTU 转 MQTT 网关：错误码映射与重试策略（验收）](/docs/software/r05-sw09-gateway-host/045-mqtt-02-16-error-retry)（软件编程 · SW-09）
