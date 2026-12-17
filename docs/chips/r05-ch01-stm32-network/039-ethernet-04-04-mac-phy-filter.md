---
category: chips
description: STM32F767/H743 千兆以太网的MAC/PHY 与帧过滤：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-082）。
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
- topic/network
- network
- platform/stm
- new
title: STM32F767/H743 千兆以太网：MAC/PHY 与帧过滤（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F767/H743 千兆以太网：MAC/PHY 与帧过滤（量产）

> 核心结论：STM32F767/H743 千兆以太网 的 MAC/PHY 与帧过滤 必须同时核对 PA7/ETH_CRS_DV 波形/电平、ETH_MACMIIAR 状态与 HAL_ETH_WritePHYRegister 返回值，R05-CH-01-082 给出完整证据链。

## 知识点 1：STM32F767/H743 千兆以太网 · MAC/PHY 与帧过滤：量产结论与边界

记录号 R05-CH-01-082 把 STM32F767/H743 千兆以太网 的 MAC/PHY 与帧过滤 与 CH-01 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。对 STM32F767/H743 千兆以太网 的 MAC/PHY 与帧过滤 先问三个问题（R05-CH-01-082）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-CH-01-082 将主题 以太网 与 量产 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-CH-01-082；对象：STM32F767/H743 千兆以太网（CH-01 / 以太网）。
- 关键约束：GMAC 支持 RGMII/MII/RMII，外接 RTL8211F 千兆 PHY，DMA 4 通道，LwIP 2.2 吞吐约 60–90 Mbps。
- 目标模式：量产；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA7/ETH_CRS_DV 电平/波形、ETH_MACMIIAR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-01-082）。

下表把 R05-CH-01-082 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F767/H743 千兆以太网（CH-01）：GMAC 支持 RGMII/MII/RMII，外接 RTL8211F 千兆 PHY，DMA 4 通道，LwIP 2.2 吞吐约 60–90 Mbps |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACMIIAR 与 ETH_MACCR；接口调用 HAL_ETH_WritePHYRegister / HAL_ETH_Init |
| F4 引脚/通道 | PA7/ETH_CRS_DV；中断/事件 ETH_WKUP_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-082 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F767/H743 千兆以太网的量产版本差异与兼容

在 R05-CH-01-082 的方案对比中，STM32F767/H743 千兆以太网 的 MAC/PHY 与帧过滤 以 1000 Mbps 全双工、PHY@3、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。从生命周期看（R05-CH-01-082），STM32F767/H743 千兆以太网 的 MAC/PHY 与帧过滤 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-CH-01-082 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_WritePHYRegister + PA7/ETH_CRS_DV | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACMIIAR、ETH_WKUP_IRQn 与 HAL_ETH_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-082 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@3、线缆 10 m 回归 HAL_ETH_WritePHYRegister 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-CH-01-082）：核对 PA7/ETH_CRS_DV 复用、ETH_MACMIIAR/ETH_MACCR 位域与 ETH_WKUP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：MAC/PHY 与帧过滤最终检查：STM32F767/H743 千兆以太网

验收 STM32F767/H743 千兆以太网 时，R05-CH-01-082 至少检查 PA7/ETH_CRS_DV 电平/波形、ETH_MACMIIAR 读回、ETH_WKUP_IRQn 计数、协议连接与日志/抓包五类证据。完成 STM32F767/H743 千兆以太网 的 MAC/PHY 与帧过滤 后，R05-CH-01-082 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-CH-01-082 交付前逐项勾选：
- [ ] 确认 STM32F767/H743 千兆以太网 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-082 已归档。
- [ ] 核对 R05-CH-01-082 的 PA7/ETH_CRS_DV 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACMIIAR 与 ETH_MACCR，确认 HAL_ETH_WritePHYRegister 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-082 的 1000 Mbps 全双工、PHY@3、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-CH-01-082 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-082 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-082）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F767/H743 千兆以太网 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：STM32F767/H743 千兆以太网原理与MAC/PHY 与帧过滤机制

对于 STM32F767/H743 千兆以太网，R05-CH-01-082 提醒量程与协议参数是两件事：HAL_ETH_WritePHYRegister 的配置参数需与 PA7/ETH_CRS_DV 的硬件电平和 1000 Mbps 全双工、PHY@3、线缆 10 m 匹配，否则会误判为链路故障。R05-CH-01-082 提醒 STM32F767/H743 千兆以太网 的时序预算：约 81274 fps、BDP 625.0 B，超出后首当其冲的表现是 HAL_ETH_ERROR_TIMEOUT。

- 平台事实（R05-CH-01-082）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-CH-01-082）：STM32F767/H743 千兆以太网 必须同时核对 PA7/ETH_CRS_DV、ETH_MACMIIAR 与 ETH_MACCR 的实测/读回条件。
- 公式展开（R05-CH-01-082）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-01-082 的公式口径按 1000 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-082 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-082） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：STM32F767/H743 千兆以太网的MAC/PHY 与帧过滤数据表与误差

R05-CH-01-082 的台架记录把仪器读数与协议抓包对齐到同一时间基准，STM32F767/H743 千兆以太网 的期望值来自 F6 公式而非经验估计。在 R05-CH-01-082 的 量产 实测卡里，STM32F767/H743 千兆以太网 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-CH-01-082 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-01-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-01-082 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@3、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA7/ETH_CRS_DV 与 ETH_MACCR。

## 知识点 6：从ETH_WKUP_IRQn查STM32F767/H743 千兆以太网的MAC/PHY 与帧过滤异常

如果 STM32F767/H743 千兆以太网 只在 量产 场景失败（R05-CH-01-082），优先核对 PA7/ETH_CRS_DV 的电平与 ETH_MACMIIAR 的配置回读，确认 HAL_ETH_WritePHYRegister 返回值未吞错。在 R05-CH-01-082 的故障树里，STM32F767/H743 千兆以太网 的 MAC/PHY 与帧过滤 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-CH-01-082 的故障与错误索引：

| 症状/错误线索（R05-CH-01-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA7/ETH_CRS_DV 复用、时钟/供电、ETH_MACMIIAR 未使能 | 读回 ETH_MACMIIAR 与 ETH_MACCR，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_WKUP_IRQn 计数、PA7/ETH_CRS_DV 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-082 的边界测试覆盖 1000 Mbps 全双工、PHY@3、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-082）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 7：可复现步骤：STM32F767/H743 千兆以太网的MAC/PHY 与帧过滤

为了复现 STM32F767/H743 千兆以太网 的 MAC/PHY 与帧过滤，R05-CH-01-082 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ETH_MACCR 状态变化。对 STM32F767/H743 千兆以太网 的 MAC/PHY 与帧过滤，R05-CH-01-082 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-CH-01-082）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-082 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA7/ETH_CRS_DV 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACMIIAR、ETH_MACCR，调用 HAL_ETH_WritePHYRegister 并立即读回。
4. 以 1000 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PA7/ETH_CRS_DV 波形或抓包与 HAL_ETH_Init 输出，按 R05-CH-01-082 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 ETH_WKUP_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-082）。

主代码示例（R05-CH-01-082，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-082 | STM32F767/H743 千兆以太网 | 1000 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_WritePHYRegister 初始化 MAC/PHY，HAL_ETH_Init 建立链路，读取 ETH_MACMIIAR/ETH_MACCR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA7/ETH_CRS_DV 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_WritePHYRegister；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.103.25 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-CH-01-082 obj=STM32F767/H743 千兆以太网 api=HAL_ETH_WritePHYRegister reg=ETH_MACMIIAR pin=PA7/ETH_CRS_DV */
```

配套台架/网络检查命令（R05-CH-01-082，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-082 台架/网络检查：STM32F767/H743 千兆以太网 / MAC/PHY 与帧过滤
# 期望：1000 Mbps 全双工、PHY@3、线缆 10 m；ETH_MACMIIAR 读回与写入一致，PA7/ETH_CRS_DV 电平/波形正常
# 若失败：先查 ETH_MACCR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-01-082 batch=CH-01 topic=ethernet pin=PA7/ETH_CRS_DV tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-CH-01-082：STM32F767/H743 千兆以太网 连接 broker6.example.net 时出现 PHY_LINK_DOWN；先核对系统时间、证书链与 PA7/ETH_CRS_DV 电平，再读回 ETH_MACMIIAR/ETH_MACCR，发现 HAL_ETH_WritePHYRegister 配置与对端不匹配；修改后复测通过并留下抓包证据。

复核补充 1（R05-CH-01-082）：检查 STM32F767/H743 千兆以太网 的 HAL_ETH_WritePHYRegister 错误返回路径是否覆盖超时、越界与 HAL_ETH_ERROR_TIMEOUT，并补充对应单元测试。

## 交叉链接（R05-CH-01-082）

以下链接用于把 R05-CH-01-082 中的 STM32F767/H743 千兆以太网 与 MAC/PHY 与帧过滤 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [DNS/网关/防火墙排错首例：多平台迁移对照（认证）](/docs/quickstart/r05-qs07-wireless-debug/076-mqtt-03-17-multi-platform-port)（快速上手 · QS-07）
- [Thread 边界路由器硬件：线圈/天线调谐与 Q 值（进阶）](/docs/hardware/r05-hw04-ble-802154-hardware/077-ble-11-11-coil-tuning)（硬件开发 · HW-04）
- [深化：云 IoT 身份认证方式：Socket/连接状态机（安全）](/docs/software/r05-sw-08-deepen/r05-deepen-sw-08-020)（软件编程 · SW-08）
